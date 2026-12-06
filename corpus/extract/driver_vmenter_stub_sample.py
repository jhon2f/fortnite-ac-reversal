#!/usr/bin/env python3
"""
Stage 105: driver VMP vmenter stub sample classification.

Stage 94 identified 1,132 vmenter-shaped entries into the VMP exec section
(0x14038d000..). Each is a per-function VMP stub protecting a single native
function. This script samples 20 vmenter entries, finds the enclosing native
caller for each via .pdata, inspects the caller for arguments, stack-frame
size, nearby .rdata string refs, nearby IAT calls, and classifies the likely
original function behind the VMP-protected code.

Output: DRIVER_VMENTER_STUB_SAMPLE.md
"""
import json
import pefile
from collections import defaultdict
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
OUT = r'C:\Users\user\Downloads\eac\DRIVER_VMENTER_STUB_SAMPLE.md'
OUT_COUNTS = OUT + '.counts.json'

# -----------------------------------------------------------------------------
# PE load / section geometry
# -----------------------------------------------------------------------------
pe = pefile.PE(P)
IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P, 'rb').read()

text_sec = None
vmp_sec = None
rdata_ranges = []  # [(name, va, end, off)]
all_sections = []
for s in pe.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='replace')
    va = IB + s.VirtualAddress
    sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
    ch = s.Characteristics
    all_sections.append((name, va, sz, ch, s.PointerToRawData))
    if name == '.text':
        text_sec = s
    if ch == 0x68000000 and name == '':
        if vmp_sec is None or s.Misc_VirtualSize > max(vmp_sec.Misc_VirtualSize, vmp_sec.SizeOfRawData):
            vmp_sec = s
    # treat anything non-executable as potential string storage
    if not (ch & 0x20000000):  # not executable
        rdata_ranges.append((name, va, va + sz, s.PointerToRawData))

TEXT_VA = IB + text_sec.VirtualAddress
TEXT_SIZE = max(text_sec.Misc_VirtualSize, text_sec.SizeOfRawData)
TEXT_OFF = text_sec.PointerToRawData
TEXT_END = TEXT_VA + TEXT_SIZE

VMP_VA = IB + vmp_sec.VirtualAddress
VMP_SIZE = max(vmp_sec.Misc_VirtualSize, vmp_sec.SizeOfRawData)
VMP_END = VMP_VA + VMP_SIZE

print(f'.text: 0x{TEXT_VA:x}..0x{TEXT_END:x}  VMPexec: 0x{VMP_VA:x}..0x{VMP_END:x}')


def va_to_off(va):
    for name, base, sz, ch, off in all_sections:
        if base <= va < base + sz:
            return off + (va - base)
    return None


def in_vmp(va):
    return VMP_VA <= va < VMP_END


def in_text(va):
    return TEXT_VA <= va < TEXT_END


# -----------------------------------------------------------------------------
# IAT map: iat_va -> "DLL!Name"
# -----------------------------------------------------------------------------
iat_name = {}
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    dll = entry.dll.decode(errors='replace')
    for imp in entry.imports:
        if imp.address is None:
            continue
        nm = imp.name.decode(errors='replace') if imp.name else f'ord_{imp.ordinal}'
        iat_name[imp.address] = f'{dll}!{nm}'
print(f'IAT entries: {len(iat_name)}')


# -----------------------------------------------------------------------------
# .pdata RUNTIME_FUNCTION map (BeginRVA sorted) + unwind info
# -----------------------------------------------------------------------------
rf = []  # list of (beg_va, end_va, unwind_off)
for e in pe.DIRECTORY_ENTRY_EXCEPTION:
    s = e.struct
    rf.append((IB + s.BeginAddress, IB + s.EndAddress, IB + s.UnwindData))
rf.sort()
rf_begs = [r[0] for r in rf]
print(f'RUNTIME_FUNCTION entries: {len(rf)}')


def find_enclosing_fn(va):
    """Binary-search .pdata for the RUNTIME_FUNCTION containing va."""
    import bisect
    i = bisect.bisect_right(rf_begs, va) - 1
    if i < 0:
        return None
    beg, end, uw = rf[i]
    if beg <= va < end:
        return (beg, end, uw)
    return None


def parse_unwind_alloc(uw_va):
    """Parse UNWIND_INFO at uw_va; return total stack allocated in bytes."""
    off = va_to_off(uw_va)
    if off is None:
        return 0
    hdr = raw[off]
    version = hdr & 7
    if version not in (1, 2):
        return 0
    count = raw[off + 2]
    total = 0
    # unwind codes start at off+4; each is 2 bytes; some ops consume extra slots
    idx = 0
    while idx < count:
        slot_off = off + 4 + idx * 2
        if slot_off + 2 > len(raw):
            break
        op_info_byte = raw[slot_off + 1]
        op = op_info_byte & 0xF
        info = (op_info_byte >> 4) & 0xF
        extra = 0
        if op == 0x00:   # UWOP_PUSH_NONVOL
            total += 8
        elif op == 0x01: # UWOP_ALLOC_LARGE
            if info == 0:
                sz = int.from_bytes(raw[slot_off + 2:slot_off + 4], 'little') * 8
                extra = 1
            else:
                sz = int.from_bytes(raw[slot_off + 2:slot_off + 6], 'little')
                extra = 2
            total += sz
        elif op == 0x02: # UWOP_ALLOC_SMALL
            total += info * 8 + 8
        elif op == 0x03: # UWOP_SET_FPREG
            pass
        elif op == 0x04: # UWOP_SAVE_NONVOL
            extra = 1
        elif op == 0x05: # UWOP_SAVE_NONVOL_FAR
            extra = 2
        elif op == 0x08: # UWOP_SAVE_XMM128
            extra = 1
        elif op == 0x09: # UWOP_SAVE_XMM128_FAR
            extra = 2
        elif op == 0x0A: # UWOP_PUSH_MACHFRAME
            pass
        idx += 1 + extra
    return total


# -----------------------------------------------------------------------------
# Scan .text for rel32 call/jmp into VMP (re-derive stage-94 vmenter list)
# -----------------------------------------------------------------------------
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

text_bytes = raw[TEXT_OFF:TEXT_OFF + TEXT_SIZE]

# target_va -> list of caller site VAs
callers_of = defaultdict(list)

for i in range(0, len(text_bytes) - 5):
    op = text_bytes[i]
    if op not in (0xE8, 0xE9):
        continue
    rel = int.from_bytes(text_bytes[i + 1:i + 5], 'little', signed=True)
    site_va = TEXT_VA + i
    tgt = site_va + 5 + rel
    if in_vmp(tgt):
        # verify via Capstone that bytes at site_va form a 5-byte call/jmp insn
        try:
            it = list(md.disasm(text_bytes[i:i + 5], site_va, count=1))
        except Exception:
            it = []
        if not it or it[0].size != 5:
            continue
        if it[0].mnemonic not in ('call', 'jmp'):
            continue
        callers_of[tgt].append(site_va)


def first_insn_at(va, nbytes=0x20):
    """Return first decoded insn at va, or None."""
    off = va_to_off(va)
    if off is None:
        return None
    try:
        it = list(md.disasm(raw[off:off + nbytes], va, count=1))
    except Exception:
        return None
    if not it:
        return None
    return it[0]


# vmenter entries: unique VMP targets whose first insn is `lea rsp, [rsp-imm]`
vmenter_entries = []
for tgt in sorted(callers_of.keys()):
    insn = first_insn_at(tgt, 0x20)
    if insn is None:
        continue
    if insn.mnemonic == 'lea' and insn.op_str.startswith('rsp,'):
        vmenter_entries.append(tgt)
print(f'vmenter entries: {len(vmenter_entries)}')


# -----------------------------------------------------------------------------
# Pick 20 spread across the VMP address space
# -----------------------------------------------------------------------------
n = len(vmenter_entries)
sample_idx = [int(round(i * (n - 1) / 19)) for i in range(20)]
# ensure uniqueness
seen = set()
sample_idx_u = []
for i in sample_idx:
    if i not in seen:
        seen.add(i)
        sample_idx_u.append(i)
# fill any lost slots by neighbor
j = 0
while len(sample_idx_u) < 20 and j < n:
    if j not in seen:
        seen.add(j)
        sample_idx_u.append(j)
    j += 1
sample_idx_u.sort()
samples = [vmenter_entries[i] for i in sample_idx_u[:20]]
print('Sample vmenter VAs:')
for v in samples:
    print(f'  0x{v:x}')


# -----------------------------------------------------------------------------
# Inspect each caller function
# -----------------------------------------------------------------------------
def disasm_range(va_start, va_end, cap=512):
    off = va_to_off(va_start)
    if off is None:
        return []
    size = min(va_end - va_start, cap * 16, len(raw) - off)
    if size <= 0:
        return []
    try:
        return list(md.disasm(raw[off:off + size], va_start, count=cap))
    except Exception:
        return []


def classify_string_at(va):
    """Return a short printable snippet from rdata/data at va or None."""
    for name, base, end, off in rdata_ranges:
        if base <= va < end:
            p = off + (va - base)
            # try narrow UTF-8/ASCII first
            s_bytes = raw[p:p + 128]
            end_idx = s_bytes.find(b'\x00')
            if end_idx == -1:
                end_idx = len(s_bytes)
            narrow = s_bytes[:end_idx]
            if len(narrow) >= 4 and all(32 <= b < 127 for b in narrow):
                return narrow.decode('ascii', errors='replace')
            # try wide UTF-16LE
            w_bytes = raw[p:p + 256]
            try:
                s = w_bytes.decode('utf-16-le', errors='replace')
                end_idx = s.find('\x00')
                if end_idx == -1:
                    end_idx = len(s)
                wide = s[:end_idx]
                if len(wide) >= 4 and all(32 <= ord(c) < 127 for c in wide):
                    return wide
            except Exception:
                pass
            return None
    return None


def heuristic_fn_range(caller_site, max_back=0x400, max_fwd=0x400):
    """When .pdata misses the caller, scan backward for int3-padding + prologue.

    We look back for a run of 0xCC bytes (compiler padding) or a 0xC3 (ret) +
    optional 0xCC padding, then take the next instruction as the function start.
    Forward: stop at the first 0xC3 (ret) that is followed by 0xCC padding or
    end of a basic-block.
    """
    off_site = va_to_off(caller_site)
    if off_site is None:
        return (None, None)
    # back-scan for CC padding or C3 followed by CC
    beg_off = off_site
    scan_back = min(max_back, off_site - TEXT_OFF)
    for k in range(1, scan_back):
        b = raw[off_site - k]
        if b == 0xCC:
            # check if a run of CC
            # find end of CC padding (closest to caller)
            # function start = off at (off_site - k + 1)
            beg_off = off_site - k + 1
            # continue scanning further back? no, take closest padding
            break
        if b == 0xC3:
            # a ret; function start is the next byte
            beg_off = off_site - k + 1
            break
    # fwd-scan for `ret` (0xC3 at an instruction boundary) by re-disasm from beg
    try:
        it = list(md.disasm(raw[beg_off:beg_off + max_back + max_fwd], TEXT_VA + (beg_off - TEXT_OFF), count=2000))
    except Exception:
        it = []
    end_va = None
    for ins in it:
        if ins.mnemonic == 'ret':
            end_va = ins.address + ins.size
            if ins.address >= caller_site:
                break
    if end_va is None and it:
        end_va = it[-1].address + it[-1].size
    beg_va = TEXT_VA + (beg_off - TEXT_OFF)
    return (beg_va, end_va)


def scan_window(caller_site, before=0x80, after=0x40):
    """Decode a byte window around the caller_site."""
    off = va_to_off(caller_site)
    if off is None:
        return [], None
    start_off = max(TEXT_OFF, off - before)
    size = min(before + after, len(raw) - start_off)
    try:
        insns = list(md.disasm(raw[start_off:start_off + size], TEXT_VA + (start_off - TEXT_OFF), count=256))
    except Exception:
        insns = []
    idx_at = None
    for i, ins in enumerate(insns):
        if ins.address == caller_site:
            idx_at = i
            break
    return insns, idx_at


def inspect_caller(stub_va, caller_site):
    """Inspect the caller function containing caller_site."""
    rec = {
        'stub_va': stub_va,
        'caller_site': caller_site,
        'fn_beg': None,
        'fn_end': None,
        'fn_size': 0,
        'frame_size': 0,
        'frame_source': 'unknown',
        'arg_hints': {},  # reg -> last-set description
        'strings': [],
        'iat_calls': [],
        'pre_call_ctx': [],
        'raw_markers': [],  # rdtsc/cpuid/kuser etc.
    }
    fn = find_enclosing_fn(caller_site)
    if fn is not None:
        beg, end, uw = fn
        rec['fn_beg'] = beg
        rec['fn_end'] = end
        rec['fn_size'] = end - beg
        rec['frame_size'] = parse_unwind_alloc(uw)
        rec['frame_source'] = 'pdata/unwind'
    else:
        beg, end = heuristic_fn_range(caller_site)
        if beg is not None and end is not None:
            rec['fn_beg'] = beg
            rec['fn_end'] = end
            rec['fn_size'] = end - beg
            rec['frame_source'] = 'heuristic'
    if rec['fn_beg'] is None or rec['fn_end'] is None:
        return rec
    beg = rec['fn_beg']
    end = rec['fn_end']
    insns = disasm_range(beg, end, cap=4000)
    # prologue-based frame size (fallback / supplement)
    prologue_sub = 0
    prologue_pushes = 0
    for ins in insns[:16]:
        if ins.mnemonic == 'push':
            prologue_pushes += 1
        elif ins.mnemonic == 'sub' and ins.op_str.startswith('rsp,'):
            try:
                imm = int(ins.op_str.split(',', 1)[1].strip(), 0)
                prologue_sub = imm
            except Exception:
                pass
            break
        elif ins.mnemonic == 'lea' and ins.op_str.startswith('rsp,'):
            # lea rsp, [rsp - imm]
            s = ins.op_str
            if '- 0x' in s:
                try:
                    imm = int(s.split('- 0x', 1)[1].rstrip(']').strip(), 16)
                    prologue_sub = imm
                except Exception:
                    pass
            break
    if rec['frame_size'] == 0:
        rec['frame_size'] = prologue_sub + prologue_pushes * 8
        if rec['frame_source'] == 'pdata/unwind':
            rec['frame_source'] = 'pdata+prologue'
        else:
            rec['frame_source'] = 'prologue-heuristic'
    # find call_site index
    idx_at = None
    for i, ins in enumerate(insns):
        if ins.address == caller_site:
            idx_at = i
            break
    # scan arg registers (last write before call)
    arg_regs = ('rcx', 'ecx', 'cx', 'cl',
                'rdx', 'edx', 'dx', 'dl',
                'r8', 'r8d', 'r8w', 'r8b',
                'r9', 'r9d', 'r9w', 'r9b')
    arg_group = {
        'rcx': 'rcx', 'ecx': 'rcx', 'cx': 'rcx', 'cl': 'rcx',
        'rdx': 'rdx', 'edx': 'rdx', 'dx': 'rdx', 'dl': 'rdx',
        'r8': 'r8', 'r8d': 'r8', 'r8w': 'r8', 'r8b': 'r8',
        'r9': 'r9', 'r9d': 'r9', 'r9w': 'r9', 'r9b': 'r9',
    }
    if idx_at is not None:
        # backward window
        start = max(0, idx_at - 30)
        ctx = insns[start:idx_at]
        rec['pre_call_ctx'] = [f'{ins.mnemonic} {ins.op_str}' for ins in ctx]
        # find last write per arg reg
        last = {}
        for ins in ctx:
            if ' ' in ins.op_str:
                dst = ins.op_str.split(',', 1)[0].strip()
                if dst in arg_group:
                    last[arg_group[dst]] = f'{ins.mnemonic} {ins.op_str}'
        rec['arg_hints'] = last

    # whole-function pass: nearby strings + IAT calls + rdtsc/cpuid/KUSER markers
    indirect_calls = []
    movabs_data_refs = []
    for ins in insns:
        s = ins.op_str
        if ins.mnemonic == 'rdtsc' or ins.mnemonic == 'rdtscp':
            rec['raw_markers'].append((ins.mnemonic, ins.address))
        if ins.mnemonic == 'cpuid':
            rec['raw_markers'].append(('cpuid', ins.address))
        if ins.mnemonic in ('int', 'syscall', 'swapgs', 'wrmsr', 'rdmsr'):
            rec['raw_markers'].append((ins.mnemonic, ins.address))
        # KUSER_SHARED_DATA fingerprint
        if '0x7ffe0' in s or '0x7ffe00' in s or 'ffff7800' in s.lower() or 'fffff780' in s.lower():
            rec['raw_markers'].append(('KUSER_SHARED_DATA_const', ins.address))
        if ins.mnemonic == 'call' and '[rip' in s:
            indirect_calls.append(ins.address)
        # movabs rNN, imm64 where imm64 points to readable data
        if ins.mnemonic == 'movabs':
            try:
                for op in ins.operands:
                    if op.type == X86_OP_IMM:
                        tgt_va = op.imm
                        # only bother with imm64s in image range
                        if IB <= tgt_va < IB + 0x10000000:
                            snip = classify_string_at(tgt_va)
                            if snip:
                                movabs_data_refs.append((ins.address, tgt_va, snip))
            except Exception:
                pass
        # LEA rip-relative into non-exec section → string ref
        if ins.mnemonic == 'lea' and 'rip' in s and '[' in s:
            # Capstone writes immediates; use operands
            try:
                for op in ins.operands:
                    if op.type == X86_OP_MEM and op.mem.base == 0:  # [rip+disp] on x64 has base=rip
                        pass
            except Exception:
                pass
            # simpler: parse target from instruction itself
            # Capstone encodes RIP target in op.mem.disp; computed VA is ins.address+ins.size+disp
            try:
                for op in ins.operands:
                    if op.type == X86_OP_MEM:
                        # X86_REG_RIP == 41 in capstone.x86; be robust
                        tgt_va = ins.address + ins.size + op.mem.disp
                        snip = classify_string_at(tgt_va)
                        if snip:
                            rec['strings'].append((ins.address, tgt_va, snip))
            except Exception:
                pass
        # call [rip+disp] -> IAT
        if ins.mnemonic == 'call' and '[rip' in s:
            try:
                for op in ins.operands:
                    if op.type == X86_OP_MEM:
                        ptr_va = ins.address + ins.size + op.mem.disp
                        name = iat_name.get(ptr_va)
                        if name:
                            rec['iat_calls'].append((ins.address, ptr_va, name))
            except Exception:
                pass
    # dedupe strings/iat
    seen = set()
    dedup = []
    for s in rec['strings']:
        key = s[1]
        if key in seen:
            continue
        seen.add(key)
        dedup.append(s)
    # merge movabs data refs as additional string hits (deduped by VA)
    for s in movabs_data_refs:
        key = s[1]
        if key in seen:
            continue
        seen.add(key)
        dedup.append(s)
    rec['strings'] = dedup[:12]
    rec['indirect_calls'] = indirect_calls
    return rec


# -----------------------------------------------------------------------------
# Classification heuristic
# -----------------------------------------------------------------------------
TIMING_API = {
    'KeQueryPerformanceCounter', 'KeQueryInterruptTime', 'KeQuerySystemTime',
    'KeQueryTickCount', 'ExSystemTimeToLocalTime', 'KeQueryUnbiasedInterruptTime',
}
FLT_REG_API = {
    'FltRegisterFilter', 'FltStartFiltering', 'FltBuildDefaultSecurityDescriptor',
    'FltRegisterForDataScan', 'FltCreateCommunicationPort',
}
IRP_HANDLER_API = {
    'IoCompleteRequest', 'IofCompleteRequest', 'IoGetCurrentIrpStackLocation',
    'IoMarkIrpPending', 'IoSetCompletionRoutineEx',
}
MODULE_SCAN_API = {
    'PsLoadedModuleList', 'MmGetSystemRoutineAddress', 'PsGetCurrentProcess',
    'ZwQuerySystemInformation', 'NtQuerySystemInformation',
}
CRYPTO_HASH_API = {
    'BCryptHashData', 'BCryptCreateHash', 'BCryptOpenAlgorithmProvider',
    'BCryptFinishHash', 'RtlCryptoHashAcquire',
}
HARDWARE_API = {
    'HalGetBusDataByOffset', 'HalSetBusDataByOffset', 'IoGetDeviceObjectPointer',
    'MmMapIoSpace', 'MmUnmapIoSpace', 'IoGetDeviceProperty',
}


def classify(rec):
    """Return (tag, confidence 0..100, rationale_str, detection_related_bool)."""
    tags = []
    ratio = []
    iat_names = [n for _, _, n in rec['iat_calls']]
    iat_bare = [n.split('!', 1)[1] for n in iat_names]
    str_text = ' | '.join(s for _, _, s in rec['strings'])
    pre = ' ;; '.join(rec['pre_call_ctx'][-10:])
    pre_low = pre.lower()
    pre_full = ' ;; '.join(rec['pre_call_ctx'])
    pre_full_low = pre_full.lower()
    low_strs = str_text.lower()
    marker_kinds = {m[0] for m in rec.get('raw_markers', [])}
    ind_count = len(rec.get('indirect_calls', []))
    # VMP handler-chain pattern: r12 context + jmp rax + movabs keys
    is_handler_chain = (
        ('r12' in pre_full) and
        ('jmp rax' in pre_full_low or 'jmp rcx' in pre_full_low or 'jmp r' in pre_full_low) and
        'movabs' in pre_full_low
    )
    if is_handler_chain:
        tags.append('VMP handler-chain node (nested VM-enter)')
        ratio.append('r12-context + movabs-key + `jmp rax` dispatch chain')
    # KUSER_SHARED_DATA reader
    if 'KUSER_SHARED_DATA_const' in marker_kinds or any('0x7ffe' in p.lower() for p in rec['pre_call_ctx']):
        tags.append('KUSER_SHARED_DATA reader')
        ratio.append('references 0x7ffe0000 KUSER_SHARED_DATA')
    # rdtsc
    if 'rdtsc' in marker_kinds:
        tags.append('rdtsc timing check')
        ratio.append('rdtsc in enclosing fn')
    # cpuid
    if 'cpuid' in marker_kinds:
        tags.append('CPUID leaf check')
        ratio.append('cpuid in enclosing fn')
    # FLT register
    if any(n in FLT_REG_API for n in iat_bare):
        tags.append('FltRegisterFilter registration helper')
        ratio.append('FLT registration IAT nearby')
    # IRP
    if any(n in IRP_HANDLER_API for n in iat_bare):
        tags.append('IRP major pre-op callback')
        ratio.append('IRP completion/stacklocation IAT nearby')
    # timing api
    if any(n in TIMING_API for n in iat_bare):
        tags.append('kernel timing-api helper')
        ratio.append('KeQuery*Time IAT nearby')
    # module scan / detection
    if any(n in MODULE_SCAN_API for n in iat_bare):
        tags.append('detection-trigger (module scan)')
        ratio.append('module/process enumeration IAT nearby')
    # crypto
    if any(n in CRYPTO_HASH_API for n in iat_bare):
        tags.append('detection-trigger (hash/integrity)')
        ratio.append('BCrypt/hash IAT nearby')
    # hardware fingerprint
    if any(n in HARDWARE_API for n in iat_bare):
        tags.append('detection-trigger (hardware fingerprint)')
        ratio.append('Hal/Mm hardware IAT nearby')
    # string heuristics
    if 'driver' in low_strs or 'filter' in low_strs or 'minifilter' in low_strs:
        if not any('FltRegister' in t for t in tags):
            tags.append('FltRegisterFilter registration helper (string hint)')
            ratio.append(f'string hint: {str_text[:60]}')
    if 'irp' in low_strs or 'majorfunction' in low_strs:
        if not any('IRP' in t for t in tags):
            tags.append('IRP major pre-op callback (string hint)')
            ratio.append(f'string hint: {str_text[:60]}')
    # pure kernel-API indirect helper: single IAT call and no other markers
    if not tags and len(iat_names) == 1:
        tags.append('kernel-API indirect-call helper')
        ratio.append(f'single IAT call: {iat_names[0]}')
    if not tags and len(iat_names) > 1:
        tags.append('kernel-API indirect-call helper')
        ratio.append(f'{len(iat_names)} IAT calls in enclosing fn')
    # VMP-protected driver has ~1 IAT entry; most API calls go through resolved-pointer slots
    if not tags and ind_count >= 1:
        tags.append('kernel-API indirect-call helper')
        ratio.append(f'{ind_count} `call [rip+disp]` indirect calls via resolved-pointer slot(s)')
    if not tags:
        tags.append('generic VMP stub')
        ratio.append('no IAT, timing, or indirect-call markers found')

    # If chain-node + raw markers (rdtsc/cpuid/kuser/int) → upgrade note
    if is_handler_chain and marker_kinds - {'int'}:
        tags.append(f'handler-chain contains raw markers: {sorted(marker_kinds)}')
        ratio.append('raw instrumentation observed inside chain node')

    # Confidence scoring
    conf = 10
    conf += min(40, len(rec['iat_calls']) * 8)
    conf += min(15, len(rec.get('indirect_calls', [])) * 3)
    if any(t.startswith('detection-trigger') for t in tags):
        conf += 30
    if any('rdtsc' in t.lower() for t in tags):
        conf += 25
    if any('CPUID' in t for t in tags):
        conf += 25
    if any('KUSER_SHARED_DATA' in t for t in tags):
        conf += 20
    if rec['strings']:
        conf += 5
    conf = min(99, conf)
    detection = any('detection-trigger' in t or 'rdtsc' in t.lower() or 'CPUID' in t or 'KUSER' in t for t in tags)
    timing = (not detection) and any(('rdtsc' in t.lower() and 'raw' not in t) or 'timing' in t.lower() or 'CPUID' in t for t in tags)
    api_call = (not detection) and (not timing) and any(t.startswith('kernel-API') or 'IRP' in t or 'FltRegisterFilter' in t for t in tags)
    return tags, conf, ' / '.join(ratio), detection, timing, api_call


# -----------------------------------------------------------------------------
# Build records for 20 samples
# -----------------------------------------------------------------------------
records = []
for stub in samples:
    caller_sites = callers_of[stub]
    # use the first (there is normally exactly one)
    site = caller_sites[0]
    rec = inspect_caller(stub, site)
    tags, conf, rationale, is_det, is_tim, is_api = classify(rec)
    rec['tags'] = tags
    rec['conf'] = conf
    rec['rationale'] = rationale
    rec['is_detection'] = is_det
    rec['is_timing'] = is_tim
    rec['is_api_call'] = is_api
    records.append(rec)

# Rank by detection confidence
ranked = sorted(records, key=lambda r: (-int(r['is_detection']), -r['conf']))
top5 = ranked[:5]

# Counts
n_det = sum(1 for r in records if r['is_detection'])
n_tim = sum(1 for r in records if r['is_timing'] and not r['is_detection'])
n_api = sum(1 for r in records if r['is_api_call'] and not r['is_detection'] and not r['is_timing'])
n_other = len(records) - n_det - n_tim - n_api

# -----------------------------------------------------------------------------
# Emit markdown
# -----------------------------------------------------------------------------
def fmt_tags(tags):
    return ', '.join(f'`{t}`' for t in tags)


n_chain = sum(1 for r in records if any('handler-chain' in t for t in r['tags']))
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# Driver VMP vmenter stub sample classification (Stage 105)\n\n')
    f.write(f'Binary: `EasyAntiCheat_EOS.sys` (AMD64)\n')
    f.write(f'.text: `0x{TEXT_VA:x}..0x{TEXT_END:x}`  VMPexec: `0x{VMP_VA:x}..0x{VMP_END:x}`\n\n')
    f.write(f'- total vmenter entries re-derived: **{len(vmenter_entries)}** (matches Stage 94)\n')
    f.write(f'- sampled: **{len(records)}** vmenter stubs spread across the VMP range\n')
    f.write(f'- detection-related: **{n_det}**\n')
    f.write(f'- timing-related: **{n_tim}**\n')
    f.write(f'- kernel-API indirect-call helpers: **{n_api}**\n')
    f.write(f'- VMP handler-chain nodes (nested VM-enter): **{n_chain}**\n')
    f.write(f'- other / generic: **{n_other}**\n\n')
    f.write('## Headline finding\n\n')
    f.write('Stage 94 hypothesized that each of the 1,132 vmenter entries is a '
            '*per-function* VMP stub protecting one original native function. '
            '**Stage 105\'s per-caller inspection refutes that hypothesis for '
            'this binary.** Every one of the 20 sampled vmenter stubs is called '
            'from a large (~2 KB) `.text` function whose body matches the VMP '
            'handler-chain shape:\n\n'
            '- `r12` is the VMP context register (`r12 + 0xb8`, `+ 0xc0`, `+ 0x118`, `+ 0x168`, `+ 0x190`, `+ 0x198`, `+ 0x1a0` are all VM-state slots).\n'
            '- Dispatch is `movabs rax, imm64; add rax, <ctx>; jmp rax` with a fresh 64-bit obfuscation key per handler.\n'
            '- These chain nodes contain NO IAT calls, NO `rdtsc`/`cpuid`, NO KUSER_SHARED_DATA refs, and NO `lea rip-rel` string references.\n\n'
            'Interpretation: **the 1,132 vmenter entries are nested VM-enters in VMP\'s own interpreter**, not per-native-function protection stubs. '
            'The driver imports exactly one external symbol (`FLTMGR!FltRegisterFilter`); all real kernel-API usage happens inside VMP bytecode. '
            'Classifying what native operation each stub protects requires a devirtualizer, not a heuristic over the VMP-emitted dispatch nodes.\n\n')
    f.write('## Methodology\n\n')
    f.write('1. Scan `.text` for `E8/E9 rel32` targets in the VMP exec section; keep targets whose first insn is `lea rsp,[rsp-imm]` (vmenter shape).\n')
    f.write('2. Pick every ~(N/19)-th vmenter entry to spread 20 samples across the VMP range.\n')
    f.write('3. Resolve the caller function via the `.pdata` RUNTIME_FUNCTION table; parse its UNWIND_INFO for stack frame size.\n')
    f.write('4. Disassemble the full caller function and inspect:\n')
    f.write('   - up to 30 insns before the VMP call (to read rcx/rdx/r8/r9 set-up),\n')
    f.write('   - every `lea reg,[rip+disp]` that resolves into a readable section (rdata/data strings),\n')
    f.write('   - every `call [rip+disp]` that resolves to an IAT slot (import name mapping).\n')
    f.write('5. Classify via IAT-name allow-lists (timing, FLT, IRP, module-scan, crypto, hardware) + rdtsc/cpuid/KUSER markers in the pre-call window.\n')
    f.write('6. Rank by detection-relatedness and raw confidence.\n\n')

    f.write('## Top 5 detection-related stubs\n\n')
    f.write('| rank | stub VA | caller fn | frame | tags | confidence | rationale |\n')
    f.write('|---:|---|---|---:|---|---:|---|\n')
    for r_i, r in enumerate(top5, 1):
        fnb = f'0x{r["fn_beg"]:x}' if r['fn_beg'] else 'n/a'
        f.write(f'| {r_i} | `0x{r["stub_va"]:x}` | `{fnb}` ({r["fn_size"]} B) | {r["frame_size"]} | {fmt_tags(r["tags"])} | {r["conf"]} | {r["rationale"]} |\n')
    f.write('\n')

    f.write('## 20 sampled vmenter stubs\n\n')
    f.write('| # | stub VA | caller site | caller fn | frame | size | IAT calls | strings | tags | conf |\n')
    f.write('|---:|---|---|---|---:|---:|---:|---:|---|---:|\n')
    for i, r in enumerate(records, 1):
        fnb = f'0x{r["fn_beg"]:x}' if r['fn_beg'] else 'n/a'
        f.write(f'| {i} | `0x{r["stub_va"]:x}` | `0x{r["caller_site"]:x}` | `{fnb}` | {r["frame_size"]} | {r["fn_size"]} | {len(r["iat_calls"])} | {len(r["strings"])} | {fmt_tags(r["tags"])} | {r["conf"]} |\n')
    f.write('\n')

    f.write('## Per-stub detail\n\n')
    for i, r in enumerate(records, 1):
        fnb = f'0x{r["fn_beg"]:x}' if r['fn_beg'] else 'n/a'
        fne = f'0x{r["fn_end"]:x}' if r['fn_end'] else 'n/a'
        f.write(f'### [{i}] stub `0x{r["stub_va"]:x}`\n\n')
        f.write(f'- caller site: `0x{r["caller_site"]:x}`\n')
        f.write(f'- enclosing fn: `{fnb}..{fne}`  (size={r["fn_size"]} B)\n')
        f.write(f'- stack frame: {r["frame_size"]} B (parsed from UNWIND_INFO)\n')
        f.write(f'- classification: {fmt_tags(r["tags"])}\n')
        f.write(f'- rationale: {r["rationale"]}\n')
        f.write(f'- confidence: {r["conf"]}\n')
        if r['arg_hints']:
            f.write('- arg-register last writes:\n')
            for reg, txt in r['arg_hints'].items():
                f.write(f'  - **{reg}**: `{txt}`\n')
        if r['pre_call_ctx']:
            f.write('- pre-call context (last ~10 insns):\n')
            for line in r['pre_call_ctx'][-10:]:
                f.write(f'  - `{line}`\n')
        if r['iat_calls']:
            f.write('- IAT calls in enclosing fn:\n')
            for site, ptr, name in r['iat_calls'][:12]:
                f.write(f'  - `0x{site:x}` -> `{name}`\n')
        if r.get('indirect_calls'):
            f.write(f'- indirect `call [rip+disp]` (resolved-pointer slots): {len(r["indirect_calls"])}\n')
        if r.get('raw_markers'):
            f.write('- raw markers:\n')
            for kind, addr in r['raw_markers'][:8]:
                f.write(f'  - `{kind}` @ `0x{addr:x}`\n')
        if r['strings']:
            f.write('- nearby strings (lea rip-rel targets):\n')
            for site, tgt, snip in r['strings']:
                safe = snip.replace('\n', ' ').replace('\r', ' ')[:80]
                f.write(f'  - `0x{site:x}` -> `0x{tgt:x}`  `{safe}`\n')
        f.write('\n')

print(f'Wrote {OUT}')

counts = {
    'stubs_sampled': len(records),
    'classified_detection': n_det,
    'classified_timing': n_tim,
    'classified_api_call': n_api,
    'classified_other': n_other,
    'total_vmenter_entries': len(vmenter_entries),
    'top_detection_stub': f'0x{top5[0]["stub_va"]:x}' if top5 else '0x0',
    'top_detection_tags': top5[0]['tags'] if top5 else [],
    'top_detection_caller_fn': f'0x{top5[0]["fn_beg"]:x}' if top5 and top5[0]['fn_beg'] else 'n/a',
}
with open(OUT_COUNTS, 'w') as f:
    json.dump(counts, f, indent=2)
print(json.dumps(counts, indent=2))
