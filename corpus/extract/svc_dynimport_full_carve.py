#!/usr/bin/env python3
"""Stage 33 — svc.exe dynamic-import full carve.

For every call-site of KERNEL32!GetProcAddress in EasyAntiCheat_EOS.exe:
  1. Back-trace the two pushed args (hModule, lpProcName) to resolve the
     (dll, api) pair.
  2. Forward-trace the EAX return value to find the global / stack slot
     into which the function pointer is cached (the "dyn-import slot").
  3. Cross-reference the slot address throughout .text to count USERS of
     the runtime-resolved API.

Also enumerates every LoadLibraryA / LoadLibraryW / LoadLibraryExW call
and resolves the DLL-name argument.
"""
import pefile, capstone, re, json
from collections import defaultdict, Counter

P   = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT = r'C:\Users\user\Downloads\eac\SVC_DYNAMIC_IMPORTS_FULL.md'

pe  = pefile.PE(P, fast_load=True)
IB  = pe.OPTIONAL_HEADER.ImageBase
raw = open(P, 'rb').read()
md  = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = True

# ---------- helpers ----------
sections = []
for s in pe.sections:
    nm = s.Name.rstrip(b'\x00').decode(errors='ignore')
    sections.append(dict(name=nm,
                         va_lo=IB + s.VirtualAddress,
                         va_hi=IB + s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData),
                         raw_lo=s.PointerToRawData,
                         raw_hi=s.PointerToRawData + s.SizeOfRawData))

def va2off(va):
    for s in sections:
        if s['va_lo'] <= va < s['va_hi']:
            return s['raw_lo'] + (va - s['va_lo'])
    return None

def sec_of_va(va):
    for s in sections:
        if s['va_lo'] <= va < s['va_hi']:
            return s['name']
    return None

def read_cstr(va, maxlen=128):
    off = va2off(va)
    if off is None: return None
    end = raw.find(b'\x00', off, off + maxlen)
    if end < 0: return None
    try:
        s = raw[off:end].decode('ascii')
    except UnicodeDecodeError:
        return None
    if not s or not all(32 <= ord(c) < 127 for c in s): return None
    return s

def read_wstr(va, maxlen=256):
    off = va2off(va)
    if off is None: return None
    b = raw[off:off + maxlen*2]
    # stop at double-null
    out=[]
    for i in range(0, len(b)-1, 2):
        lo, hi = b[i], b[i+1]
        if lo == 0 and hi == 0: break
        if hi != 0 or not (32 <= lo < 127): return None
        out.append(chr(lo))
    s = ''.join(out)
    return s if s else None

# ---------- IAT thunks ----------
pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
iat_map = {}            # IAT slot VA -> (dll, api)
for e in pe.DIRECTORY_ENTRY_IMPORT:
    dll = e.dll.decode().lower()
    for imp in e.imports:
        name = imp.name.decode() if imp.name else f'Ord{imp.ordinal}'
        iat_map[imp.address] = (dll, name)

# target IAT slots we care about
IAT_GET_PROC_ADDR  = next((va for va,(d,n) in iat_map.items() if n == 'GetProcAddress'), None)
IAT_LOADLIB_A      = next((va for va,(d,n) in iat_map.items() if n == 'LoadLibraryA'), None)
IAT_LOADLIB_W      = next((va for va,(d,n) in iat_map.items() if n == 'LoadLibraryW'), None)
IAT_LOADLIBEX_W    = next((va for va,(d,n) in iat_map.items() if n == 'LoadLibraryExW'), None)

print(f'GetProcAddress IAT slot     : {IAT_GET_PROC_ADDR:#x}')
print(f'LoadLibraryA   IAT slot     : {IAT_LOADLIB_A:#x}')
print(f'LoadLibraryW   IAT slot     : {IAT_LOADLIB_W:#x}')
print(f'LoadLibraryExW IAT slot     : {IAT_LOADLIBEX_W:#x}')

# ---------- find trampolines (jmp dword ptr [IAT]) that redirect to IAT ----------
tramp_to_iat = {}     # tramp_va -> IAT slot VA
for m in re.finditer(b'\xff\x25', raw):
    off = m.start()
    if off + 6 > len(raw): continue
    iat_va = int.from_bytes(raw[off+2:off+6], 'little')
    if iat_va in iat_map:
        for s in sections:
            if s['raw_lo'] <= off < s['raw_hi']:
                tv = s['va_lo'] + (off - s['raw_lo'])
                tramp_to_iat[tv] = iat_va
                break

tramp_to_getproc = {tv for tv,iat in tramp_to_iat.items() if iat == IAT_GET_PROC_ADDR}
tramp_to_loadlib = {tv: iat_map[iat] for tv,iat in tramp_to_iat.items()
                    if iat_map[iat][1].startswith('LoadLibrary')}
print(f'Trampolines -> GetProcAddress : {len(tramp_to_getproc)}')
print(f'Trampolines -> LoadLibrary*   : {len(tramp_to_loadlib)}')

# ---------- find .text region ----------
text_sec = next(s for s in sections if s['name'] == '.text')
text_bytes = raw[text_sec['raw_lo']:text_sec['raw_hi']]
text_base  = text_sec['va_lo']

# ---------- containing-function map ----------
fn_data = json.load(open(r'C:\Users\user\Downloads\eac\extract\svc_all_functions.json'))
fn_data.sort(key=lambda x: int(x['va'], 16))
fn_starts = [int(f['va'], 16) for f in fn_data]
fn_sizes  = {int(f['va'], 16): f['size'] for f in fn_data}

def containing_fn(va):
    import bisect
    i = bisect.bisect_right(fn_starts, va) - 1
    if i < 0: return None
    start = fn_starts[i]
    sz = fn_sizes[start]
    if start <= va < start + sz:
        return start, sz
    return None

# ---------- enumerate GetProcAddress call sites ----------
# direct form   : FF 15 <iat32>                 (call dword ptr [iat])
# trampoline    : E8 <rel32>                    (call tramp)
def find_callsites(iat_slot, tramp_set):
    sites = []
    # direct FF 15
    target = iat_slot.to_bytes(4, 'little')
    pat = b'\xff\x15' + target
    for m in re.finditer(re.escape(pat), text_bytes):
        va = text_base + m.start()
        sites.append((va, 'direct'))
    # E8 <rel32> to each trampoline
    for tv in tramp_set:
        # search for 5-byte E8 pattern whose target == tv
        # We'll brute force via a linear disassembly below (expensive) OR
        # pattern: E8 + (tv - (site+5)) as signed 32 LE.
        # Without knowing all possible 'site' we scan every byte in .text:
        for i in range(0, len(text_bytes) - 4):
            if text_bytes[i] != 0xE8: continue
            rel = int.from_bytes(text_bytes[i+1:i+5], 'little', signed=True)
            site_va = text_base + i
            if site_va + 5 + rel == tv:
                sites.append((site_va, 'tramp'))
    return sorted(set(sites))

gp_sites = find_callsites(IAT_GET_PROC_ADDR, tramp_to_getproc)
print(f'GetProcAddress call sites   : {len(gp_sites)}')

# ---------- back-trace args & forward-trace storage for each callsite ----------
def disasm_fn(start, size):
    off = va2off(start)
    return list(md.disasm(raw[off:off+size], start))

# cache function disassembly
fn_cache = {}
def fn_insns(start, size):
    if start not in fn_cache:
        fn_cache[start] = disasm_fn(start, size)
    return fn_cache[start]

MODULE_NAME_HINT = {}  # eax/local->DLL hint — populated from LoadLibrary tracking

def classify_hmodule(insns, idx):
    """Look backwards from idx (the call insn) to figure out hModule.
    Return (hmod_push_insn, lpname_push_insn) or (None,None).

    GetProcAddress is __stdcall with pushes in reverse order:
        push lpProcName
        [possibly: push lpModuleName; call GetModuleHandle*]
        push hModule
        call GetProcAddress
    So the two pushes we want are:
      • hmod_push   = last push before the call
      • lpname_push = push immediately before hmod_push  OR  the first push
                      before an intermediate GetModuleHandle*/LoadLibrary*
                      call that produced eax for hmod_push.
    """
    STDCALL_ARGS = {
        'GetModuleHandleA': 1, 'GetModuleHandleW': 1,
        'GetModuleHandleExA': 3, 'GetModuleHandleExW': 3,
        'LoadLibraryA': 1, 'LoadLibraryW': 1,
        'LoadLibraryExA': 3, 'LoadLibraryExW': 3,
    }
    arg_hmod_push = None
    arg_lpname_push = None
    skip_pushes = 0
    for j in range(idx-1, max(-1, idx-120), -1):
        ins = insns[j]
        if ins.mnemonic == 'push':
            if skip_pushes > 0:
                skip_pushes -= 1
                continue
            if arg_hmod_push is None:
                arg_hmod_push = ins
                continue
            arg_lpname_push = ins
            break
        if ins.mnemonic == 'call':
            # Intermediate hModule-producing call that eats some pushes.
            if arg_hmod_push and arg_hmod_push.op_str.strip() == 'eax':
                # figure out arg count
                nargs = 0
                m = re.search(r'\[(0x[0-9a-fA-F]+)\]', ins.op_str)
                if m and int(m.group(1), 16) in iat_map:
                    api = iat_map[int(m.group(1), 16)][1]
                    nargs = STDCALL_ARGS.get(api, 0)
                skip_pushes += nargs
                continue
            break
        if ins.mnemonic in ('ret', 'retn', 'jmp'):
            break
    return arg_hmod_push, arg_lpname_push

def extract_imm32(op_str):
    m = re.match(r'(0x[0-9a-fA-F]+|\d+)$', op_str.strip())
    if m:
        return int(m.group(1), 0)
    return None

def resolve_hmod_dll(insns, hmod_push_idx, loadlib_results, global_hmod_map):
    """Try to pinpoint the DLL this hModule refers to.

    Strategy: walk backwards; if the last write to the pushed register was
    from a LoadLibrary* return value whose arg we resolved, tie it to that
    DLL. Otherwise report storage source (e.g. mov eax,[0x4d2???]) or
    look up global_hmod_map[GLOBAL_VA] -> dll_name."""
    hmod_op = insns[hmod_push_idx].op_str.strip()
    # push dword ptr [imm32] — hModule read from global slot
    m = re.match(r'dword\s+ptr\s+\[(0x[0-9a-fA-F]+)\]$', hmod_op)
    if m:
        g = int(m.group(1), 16)
        dll = global_hmod_map.get(g)
        return ('global', f'[{g:#x}]={dll or "?"}')
    # push dword ptr [ebp-X] — stack slot filled by GetModuleHandleExW
    m = re.match(r'dword\s+ptr\s+\[\s*ebp\s*([+-])\s*(0x[0-9a-fA-F]+|\d+)\s*\]$', hmod_op)
    if m:
        sign = -1 if m.group(1) == '-' else 1
        want_off = sign * int(m.group(2), 0)
        # look backwards for a call to GetModuleHandleExW where the first arg
        # pushed was `lea reg, [ebp-X]` with the same offset.
        for j in range(hmod_push_idx-1, max(-1, hmod_push_idx-60), -1):
            ins = insns[j]
            if ins.mnemonic == 'call':
                tgt = ins.op_str
                m2 = re.search(r'\[(0x[0-9a-fA-F]+)\]', tgt)
                is_gmh = False
                api = None
                if m2 and int(m2.group(1), 16) in iat_map:
                    api = iat_map[int(m2.group(1), 16)][1]
                    is_gmh = api.startswith('GetModuleHandleEx')
                if is_gmh:
                    # look at the pushes immediately before this call for the
                    # dll-name push (2nd arg) as well as `lea ?, [ebp-X]` push.
                    name_arg = None
                    for k in range(j-1, max(-1, j-10), -1):
                        p = insns[k]
                        if p.mnemonic == 'push':
                            imm = extract_imm32(p.op_str)
                            if imm is not None and sec_of_va(imm) == '.rdata':
                                name_arg = imm
                                break
                        elif p.mnemonic in ('call','ret','retn'):
                            break
                    dll = (read_wstr(name_arg) if name_arg else None) or \
                          (read_cstr(name_arg) if name_arg else None)
                    return ('gmh_ex', f'{api}({dll or "?"})')
                break
    # bare register case
    for j in range(hmod_push_idx-1, max(-1, hmod_push_idx-80), -1):
        ins = insns[j]
        if ins.mnemonic == 'call':
            tgt_s = ins.op_str
            if tgt_s.startswith('0x'):
                tgt = int(tgt_s, 16)
                if tgt in tramp_to_loadlib:
                    dll = loadlib_results.get(ins.address, '?')
                    return ('loadlib_ret', f'{tramp_to_loadlib[tgt][1]}({dll})')
            elif 'dword ptr' in tgt_s:
                m = re.search(r'\[(0x[0-9a-fA-F]+)\]', tgt_s)
                if m:
                    iat = int(m.group(1), 16)
                    if iat in iat_map:
                        n = iat_map[iat][1]
                        if n.startswith('LoadLibrary') or n.startswith('GetModuleHandle'):
                            dll = loadlib_results.get(ins.address, '?')
                            return ('mod_handle_ret', f'{n}({dll})')
            if hmod_op == 'eax':
                return ('call_clobber', tgt_s)
        if ins.mnemonic == 'mov':
            parts = ins.op_str.split(',',1)
            if len(parts) != 2: continue
            dst, src = parts[0].strip(), parts[1].strip()
            if dst == hmod_op:
                # could be `mov eax, dword ptr [imm32]`
                m2 = re.match(r'dword\s+ptr\s+\[(0x[0-9a-fA-F]+)\]$', src)
                if m2:
                    g = int(m2.group(1), 16)
                    dll = global_hmod_map.get(g)
                    return ('mov_global', f'[{g:#x}]={dll or "?"}')
                return ('mov', src)
    return (None, None)

STACK_REF = re.compile(r'ebp\s*([+-])\s*(0x[0-9a-fA-F]+|\d+)')

def _stack_off(op):
    m = STACK_REF.search(op)
    if not m: return None
    sign = -1 if m.group(1) == '-' else 1
    return sign * int(m.group(2), 0)

def resolve_lpname(insns, name_push_idx, call_idx):
    """Extract the lpProcName string.

    Direct form        : push 0xXXXXXXXX   (imm points to ASCII in .rdata)
    Materialized form  : push reg, where reg = lea reg, [ebp-N]  and the
                         stack buffer at [ebp-N..] is built up by
                         movups xmm0, [IMM]/movups [ebp-M], xmm0
                         mov dword ptr [ebp-M], 0xXXXXXXXX
                         mov word  ptr [ebp-M], 0xXXXX
                         mov byte  ptr [ebp-M], 0xXX
    """
    name_push = insns[name_push_idx]
    imm = extract_imm32(name_push.op_str)
    if imm is not None:
        return imm, read_cstr(imm), 'imm32'

    push_op = name_push.op_str.strip()
    # push reg case — trace back for `lea reg, [ebp-N]`
    stack_base_off = None
    buf_reg = push_op
    for k in range(name_push_idx-1, max(-1, name_push_idx-40), -1):
        ins = insns[k]
        if ins.mnemonic == 'lea' and ins.op_str.startswith(buf_reg + ','):
            stack_base_off = _stack_off(ins.op_str)
            break
    if stack_base_off is None:
        return None, None, 'push-reg-no-lea'

    # Build buffer by scanning backwards within the function for writes to
    # [ebp + stack_base_off ... stack_base_off + 48].
    buf = bytearray(64)
    base = stack_base_off
    # also pull from xmm-materialized stores: `movups xmmword ptr [ebp-M], xmm0`
    # then the previous `movups xmm0, xmmword ptr [IMM]` gives the source.
    xmm_src = None
    for k in range(0, name_push_idx):
        ins = insns[k]
        op = ins.op_str
        # xmm source load
        if ins.mnemonic in ('movups', 'movdqu', 'movsd', 'movq'):
            if 'xmm0' in op.split(',')[0]:
                m = re.search(r'\[(0x[0-9a-fA-F]+)\]', op)
                if m:
                    xmm_src = int(m.group(1), 16)
                continue
            # store to stack?
            m = re.search(r'\[\s*ebp\s*([+-])\s*(0x[0-9a-fA-F]+|\d+)\s*\]', op.split(',')[0])
            if m and xmm_src is not None:
                sign = -1 if m.group(1) == '-' else 1
                off = sign * int(m.group(2), 0)
                dst = off - base
                if 0 <= dst < len(buf)-16:
                    src_off = va2off(xmm_src)
                    if src_off is not None:
                        chunk = raw[src_off:src_off+16]
                        buf[dst:dst+16] = chunk
                # don't reset xmm_src — may be reused
            continue
        # immediate stores
        m = re.match(r'(dword|word|byte)\s+ptr\s+\[\s*ebp\s*([+-])\s*(0x[0-9a-fA-F]+|\d+)\s*\]\s*,\s*(0x[0-9a-fA-F]+|-?\d+)\s*$',
                     op)
        if m and ins.mnemonic == 'mov':
            sz = {'dword':4, 'word':2, 'byte':1}[m.group(1)]
            sign = -1 if m.group(2) == '-' else 1
            off = sign * int(m.group(3), 0)
            val = int(m.group(4), 0) & ((1<<(8*sz))-1)
            dst = off - base
            if 0 <= dst < len(buf) - sz:
                for b in range(sz):
                    buf[dst+b] = (val >> (8*b)) & 0xFF
    # read null-terminated ASCII from buf
    end = buf.find(b'\x00')
    if end <= 0: return None, None, 'buf-empty'
    try:
        s = buf[:end].decode('ascii')
    except UnicodeDecodeError:
        return None, None, 'buf-nonascii'
    if not all(32 <= ord(c) < 127 for c in s):
        return None, None, 'buf-nonprint'
    return stack_base_off, s, 'stack-materialized'

def forward_storage(insns, call_idx):
    """Immediately after call, look for 'mov [addr-or-ebp+off], eax'.
    Return (storage_str, storage_global_va_or_None)."""
    for j in range(call_idx+1, min(len(insns), call_idx+6)):
        ins = insns[j]
        if ins.mnemonic == 'mov':
            dst, _, src = ins.op_str.partition(',')
            if src.strip() == 'eax' and dst.strip().startswith(('dword ptr', 'byte ptr')):
                m = re.search(r'\[(0x[0-9a-fA-F]+)\]', dst)
                if m:
                    return dst.strip(), int(m.group(1), 16)
                return dst.strip(), None
        # Sometimes `test eax,eax; jz short fail; mov [slot],eax`
        if ins.mnemonic in ('test', 'cmp', 'or') and j < call_idx+2:
            continue
        if ins.mnemonic.startswith('j'):
            continue
        # otherwise stop
    return None, None

# ---------- First pass: resolve LoadLibrary* call args (DLL names) ----------
def find_loadlib_callsites():
    sites = {}   # callsite_va -> (api, arg_va, arg_str)
    # direct FF 15
    for iat in (IAT_LOADLIB_A, IAT_LOADLIB_W, IAT_LOADLIBEX_W):
        if iat is None: continue
        pat = b'\xff\x15' + iat.to_bytes(4,'little')
        api = iat_map[iat][1]
        for m in re.finditer(re.escape(pat), text_bytes):
            va = text_base + m.start()
            sites[va] = (api, None, None)
    # trampoline E8
    for tv, (dll,api) in tramp_to_loadlib.items():
        for i in range(0, len(text_bytes)-4):
            if text_bytes[i] != 0xE8: continue
            rel = int.from_bytes(text_bytes[i+1:i+5],'little',signed=True)
            site_va = text_base + i
            if site_va + 5 + rel == tv:
                sites[site_va] = (api, None, None)
    return sites

def _wide_from_bytes(buf):
    """Decode UTF-16LE until first null, return None if non-printable."""
    out=[]
    for i in range(0, len(buf)-1, 2):
        lo, hi = buf[i], buf[i+1]
        if lo == 0 and hi == 0: break
        if hi != 0: return None
        if not (32 <= lo < 127): return None
        out.append(chr(lo))
    s=''.join(out)
    return s if s else None

def resolve_loadlib_arg(insns, call_idx, wide):
    """Find and decode the lpLibFileName argument."""
    # arg1 = most-recent push before the call
    for j in range(call_idx-1, max(-1, call_idx-20), -1):
        if insns[j].mnemonic == 'push':
            name_push = insns[j]; name_push_idx = j; break
        if insns[j].mnemonic in ('ret','retn','call'):
            return None
    else:
        return None
    imm = extract_imm32(name_push.op_str)
    if imm is not None:
        s = (read_wstr(imm) if wide else read_cstr(imm))
        if s is None: s = (read_cstr(imm) if wide else read_wstr(imm))
        return s
    # register push → stack-materialized
    reg = name_push.op_str.strip()
    base = None
    for k in range(name_push_idx-1, max(-1, name_push_idx-40), -1):
        ins = insns[k]
        if ins.mnemonic == 'lea' and ins.op_str.startswith(reg + ','):
            base = _stack_off(ins.op_str); break
    if base is None: return None
    buf = bytearray(96)
    xmm_src = None
    for k in range(0, name_push_idx):
        ins = insns[k]; op = ins.op_str
        if ins.mnemonic in ('movups','movdqu','movsd','movq'):
            if 'xmm0' in op.split(',')[0]:
                m = re.search(r'\[(0x[0-9a-fA-F]+)\]', op)
                if m: xmm_src = int(m.group(1), 16)
                continue
            m = re.search(r'\[\s*ebp\s*([+-])\s*(0x[0-9a-fA-F]+|\d+)\s*\]', op.split(',')[0])
            if m and xmm_src is not None:
                sign = -1 if m.group(1) == '-' else 1
                off = sign * int(m.group(2), 0)
                dst = off - base
                if 0 <= dst < len(buf)-16:
                    src_off = va2off(xmm_src)
                    if src_off is not None:
                        buf[dst:dst+16] = raw[src_off:src_off+16]
            continue
        m = re.match(r'(dword|word|byte)\s+ptr\s+\[\s*ebp\s*([+-])\s*(0x[0-9a-fA-F]+|\d+)\s*\]\s*,\s*(0x[0-9a-fA-F]+|-?\d+)\s*$', op)
        if m and ins.mnemonic == 'mov':
            sz = {'dword':4,'word':2,'byte':1}[m.group(1)]
            sign = -1 if m.group(2) == '-' else 1
            off = sign * int(m.group(3), 0)
            val = int(m.group(4), 0) & ((1<<(8*sz))-1)
            dst = off - base
            if 0 <= dst < len(buf) - sz:
                for b in range(sz):
                    buf[dst+b] = (val >> (8*b)) & 0xFF
    if wide:
        return _wide_from_bytes(bytes(buf))
    end = buf.find(b'\x00')
    if end <= 0: return None
    try: s = buf[:end].decode('ascii')
    except UnicodeDecodeError: return None
    return s if all(32 <= ord(c) < 127 for c in s) else None

loadlib_sites = find_loadlib_callsites()
loadlib_resolved = {}
for va, (api, _, _) in loadlib_sites.items():
    fn = containing_fn(va)
    if fn is None: continue
    insns = fn_insns(*fn)
    call_idx = None
    for i,ins in enumerate(insns):
        if ins.address == va:
            call_idx = i; break
    if call_idx is None: continue
    s = resolve_loadlib_arg(insns, call_idx, wide='W' in api)
    loadlib_resolved[va] = s or '?'

print(f'LoadLibrary* sites           : {len(loadlib_sites)}')
print(f'LoadLibrary* resolved        : {sum(1 for v in loadlib_resolved.values() if not v.startswith("?"))}')

# ---------- also enumerate GetModuleHandle* call sites (they too produce hModule caches) ----------
def find_direct_iat_sites(iat_slot):
    pat = b'\xff\x15' + iat_slot.to_bytes(4,'little')
    out = []
    for m in re.finditer(re.escape(pat), text_bytes):
        out.append(text_base + m.start())
    return out

gmh_slots = {va:(d,n) for va,(d,n) in iat_map.items() if n.startswith('GetModuleHandle')}
gmh_sites = {}   # callsite_va -> (api, resolved_name_or_None)
for iat, (_, api) in gmh_slots.items():
    for site in find_direct_iat_sites(iat):
        fn = containing_fn(site)
        if not fn: continue
        insns = fn_insns(*fn)
        call_idx = None
        for i,ins in enumerate(insns):
            if ins.address == site: call_idx = i; break
        if call_idx is None: continue
        s = resolve_loadlib_arg(insns, call_idx, wide='W' in api)
        gmh_sites[site] = (api, s)

# merge resolved names into loadlib_resolved so resolve_hmod_dll can see them
for va,(api,s) in gmh_sites.items():
    loadlib_resolved[va] = s or '?'

# ---------- build global hModule cache map ----------
# For each LoadLibrary*/GetModuleHandle* site whose arg was resolved, if the
# next instruction is `mov [imm32], eax`, that imm32 global caches that DLL's
# handle.
global_hmod_map = {}
for sites_dict in (
    {va:(loadlib_sites[va][0], loadlib_resolved.get(va)) for va in loadlib_sites},
    gmh_sites,
):
    for site, (api, dll) in sites_dict.items():
        if not dll or dll.startswith('?'): continue
        fn = containing_fn(site)
        if not fn: continue
        insns = fn_insns(*fn)
        for i,ins in enumerate(insns):
            if ins.address != site: continue
            for j in range(i+1, min(len(insns), i+5)):
                nx = insns[j]
                if nx.mnemonic == 'mov':
                    dst, _, src = nx.op_str.partition(',')
                    if src.strip() == 'eax':
                        m = re.search(r'\[(0x[0-9a-fA-F]+)\]', dst)
                        if m:
                            global_hmod_map[int(m.group(1), 16)] = dll
                            break
            break

print(f'Global hModule caches        : {len(global_hmod_map)}')

# ---------- Resolve each GetProcAddress site ----------
resolved_rows = []       # list of dict
unresolved    = []       # list of call_va
slot_to_apis  = defaultdict(list)   # storage slot VA -> [(api_name, callsite)]

for site_va, kind in gp_sites:
    fn = containing_fn(site_va)
    if fn is None:
        # fallback: disassemble a 160-byte window ending exactly at the call
        best_insns = None
        for start_off in range(1, 32):
            start_va = site_va - 160 + start_off
            off = va2off(start_va)
            if off is None: continue
            seq = list(md.disasm(raw[off:off+160 - start_off + 6], start_va))
            # accept if some instruction ends at site_va (i.e. starts at site_va)
            if any(ins.address == site_va for ins in seq):
                best_insns = seq
                break
        if best_insns is None:
            unresolved.append((site_va, 'no-fn'))
            continue
        insns = best_insns
    else:
        insns = fn_insns(*fn)
    # locate call index
    call_idx = None
    for i,ins in enumerate(insns):
        if ins.address == site_va:
            call_idx = i; break
    if call_idx is None:
        unresolved.append((site_va, 'no-call-idx'))
        continue
    hmod_push, name_push = classify_hmodule(insns, call_idx)
    if not hmod_push or not name_push:
        unresolved.append((site_va, 'push-miss'))
        continue
    # find index of name_push
    name_push_idx = None
    for j in range(call_idx-1, -1, -1):
        if insns[j].address == name_push.address:
            name_push_idx = j; break
    name_imm, api_name, name_how = resolve_lpname(insns, name_push_idx, call_idx)
    if not api_name:
        unresolved.append((site_va, name_how or f'name@{name_imm}'))
        continue
    # hModule resolution
    for j in range(call_idx-1, -1, -1):
        if insns[j].address == hmod_push.address:
            hmod_idx = j; break
    hmod_kind, hmod_info = resolve_hmod_dll(insns, hmod_idx, loadlib_resolved, global_hmod_map)
    # Storage
    storage_s, storage_va = forward_storage(insns, call_idx)
    resolved_rows.append(dict(
        callsite_va = site_va,
        api_name    = api_name,
        name_imm    = name_imm,
        hmod_push   = hmod_push.op_str,
        hmod_kind   = hmod_kind,
        hmod_info   = hmod_info,
        storage_s   = storage_s,
        storage_va  = storage_va,
        kind        = kind,
    ))
    if storage_va is not None:
        slot_to_apis[storage_va].append((api_name, site_va))

# ---------- DLL guessing heuristic ----------
# Build mapping from register-source expression → dll once we know the recent
# LoadLibrary context.  As a fallback, map common API prefixes to likely DLLs.
PREFIX_DLL = [
    ('WTHelper',    'wintrust'),
    ('WinVerifyTrust','wintrust'),
    ('Evt',         'wevtapi'),
    ('Nt',          'ntdll'),
    ('Rtl',         'ntdll'),
    ('Zw',          'ntdll'),
    ('Ldr',         'ntdll'),
    ('wine_',       'ntdll'),
    ('Cor',         'mscoree'),
    ('BCrypt',      'bcrypt'),
    ('NCrypt',      'ncrypt'),
    ('Crypt',       'crypt32'),
    ('Cert',        'crypt32'),
    ('InitSecurityInterface','secur32'),
    ('WinHttp',     'winhttp'),
    ('Internet',    'wininet'),
    ('WSA',         'ws2_32'),
    ('if_nametoindex','iphlpapi'),
    ('TpmGet',      'tbs'),
    ('TpmRetrieve', 'tpmcoreprovisioning'),
    ('Tbsi',        'tbs'),
    ('NetWk',       'netapi32'),
    ('NetUserGet',  'netapi32'),
    ('Dns',         'dnsapi'),
    ('IWbem',       'wbemuuid'),
    ('CoInit',      'ole32'),
    ('CoCreate',    'ole32'),
    ('CoTaskMem',   'ole32'),
    ('CoUninit',    'ole32'),
    ('VariantInit', 'oleaut32'),
    ('SysAlloc',    'oleaut32'),
    ('SysFree',     'oleaut32'),
    ('GetSystem',   'kernel32'),
    ('GetTempPath', 'kernel32'),
    ('AddDllDirectory','kernel32'),
    ('LoadLibrary', 'kernel32'),
    ('Wow64',       'kernel32'),
    ('K32',         'kernel32'),
    ('Toolhelp',    'kernel32'),
    ('CreateToolhelp','kernel32'),
    ('SetupDi',     'setupapi'),
    ('Reg',         'advapi32'),
    ('OpenSCManager','advapi32'),
    ('QueryService','advapi32'),
    ('CloseService','advapi32'),
    ('ControlService','advapi32'),
    ('StartService','advapi32'),
    ('EnumServices','advapi32'),
    ('EnumDependent','advapi32'),
    ('I_',          'advapi32'),
]

def guess_dll(api):
    for pfx, dll in PREFIX_DLL:
        if api.startswith(pfx):
            return dll
    return 'kernel32'

# ---------- cross-reference slot readers ----------
slot_readers = defaultdict(list)   # slot_va -> [reader_va,...]
if slot_to_apis:
    slot_set = set(slot_to_apis.keys())
    # Scan .text for dword constant usage. Since x86 insns embedding a 32-bit
    # mem operand are byte-level searchable, we just regex every 4-byte
    # little-endian occurrence of the slot address inside .text.
    for slot in slot_set:
        needle = slot.to_bytes(4, 'little')
        # Skip the storing site itself (it writes with eax→mov already counted).
        for m in re.finditer(re.escape(needle), text_bytes):
            site = text_base + m.start()  # approximate (operand VA)
            slot_readers[slot].append(site)

# ---------- write report ----------
dll_hits = Counter()
cap_hits = defaultdict(list)

CAPABILITY_RULES = [
    ('Cert*',               re.compile(r'^Cert')),
    ('Crypt*',              re.compile(r'^Crypt')),
    ('BCrypt / NCrypt',     re.compile(r'^(BCrypt|NCrypt)')),
    ('WinVerifyTrust/WinTrust', re.compile(r'(WinVerifyTrust|WinTrust|WTHelper)')),
    ('Nt*/Rtl*/Zw* (ntdll)',re.compile(r'^(Nt|Rtl|Zw|Ldr)')),
    ('Registry (Reg*)',     re.compile(r'^Reg')),
    ('Service control',     re.compile(r'(OpenSCManager|OpenService|QueryService|ControlService|StartService|EnumService|CloseService|EnumDependent|QueryServiceStatus)')),
    ('WMI / COM (Co*/IWbem)',re.compile(r'^(Co(?:Init|Create|TaskMem|Un)|IWbem|VariantInit|VariantClear|SysAlloc|SysFree)')),
    ('Networking (WSA/WinHttp/wininet)',
                            re.compile(r'^(WSA|WinHttp|Internet|HttpSend|HttpOpen|InternetOpen|InternetConnect)')),
    ('DNS',                 re.compile(r'^Dns')),
    ('Netapi / lanman',     re.compile(r'^(Net(Wk|User|Shar|Local)|NetApi)')),
    ('TPM / TBS',           re.compile(r'^(Tbs|Tpm)')),
    ('Toolhelp / module enum',
                            re.compile(r'(CreateToolhelp|Module32|Process32|Thread32|EnumProcess|EnumProcessModules|K32Enum|K32GetModule)')),
    ('SetupDi / PnP',       re.compile(r'^SetupDi')),
    ('Wow64 / arch',        re.compile(r'(Wow64|IsWow64)')),
    ('Time precise / tempdir',
                            re.compile(r'(GetSystemTimePreciseAsFileTime|GetTempPath2W|GetTickCount64)')),
    ('File I/O',            re.compile(r'(CreateFile|ReadFile|WriteFile|GetFileSize|SetFilePointer|DeviceIoControl|MoveFile|DeleteFile)')),
    ('Debug / anti-debug',  re.compile(r'(CheckRemoteDebugger|IsDebuggerPresent|DbgBreakPoint|OutputDebugString|NtQueryInformationThread|NtSetInformationThread)')),
    ('Process / token',     re.compile(r'(OpenProcess|OpenProcessToken|GetTokenInformation|CreateProcess|TerminateProcess|AdjustTokenPrivileges)')),
    ('Memory / VirtualAlloc',
                            re.compile(r'(VirtualAlloc|VirtualProtect|VirtualQuery|VirtualFree|HeapAlloc|HeapFree)')),
]

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# svc.exe — Dynamic-Import Full Carve (Stage 33)\n\n')
    f.write(f'Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase {IB:#x})\n\n')
    f.write(f'* GetProcAddress IAT slot    : `{IAT_GET_PROC_ADDR:#x}`\n')
    f.write(f'* GetProcAddress call sites  : **{len(gp_sites)}**\n')
    f.write(f'* Resolved (dll, api) pairs  : **{len(resolved_rows)}**\n')
    f.write(f'* Unresolved call sites      : **{len(unresolved)}**\n')
    f.write(f'* LoadLibrary* call sites    : **{len(loadlib_sites)}**\n\n')

    f.write('## Resolved dynamic-import table\n\n')
    f.write('| # | callsite_va | api_dll | api_name | storage_va | caller_count | hModule_source |\n')
    f.write('|---|---|---|---|---|---|---|\n')
    for i,r in enumerate(resolved_rows):
        dll = guess_dll(r['api_name'])
        info = r['hmod_info'] or ''
        if r['hmod_kind'] in ('loadlib_ret','mod_handle_ret','gmh_ex'):
            m = re.search(r'\(([^)]+)\)', info)
            if m and m.group(1) and not m.group(1).startswith('?'):
                dll = m.group(1).lower().replace('.dll','')
        elif r['hmod_kind'] in ('global','mov_global'):
            m = re.search(r'\]=([^?\s]+)', info)
            if m and m.group(1) != '?':
                dll = m.group(1).lower().replace('.dll','')
        slot_va = r['storage_va']
        n_readers = 0
        if slot_va is not None:
            # subtract 1 for the mov storage itself (which is inside .text too)
            n_readers = max(0, len(slot_readers[slot_va]) - 1)
        dll_hits[dll] += 1
        f.write(f'| {i+1} | `{r["callsite_va"]:#x}` | {dll} | `{r["api_name"]}` | '
                f'`{slot_va:#x}` ' if slot_va else f'| {i+1} | `{r["callsite_va"]:#x}` | {dll} | `{r["api_name"]}` | — ')
        # finish row
        f.write(f'| {n_readers} | {r["hmod_kind"] or ""} {r["hmod_info"] or ""} |\n')
        for rule_name, rx in CAPABILITY_RULES:
            if rx.search(r['api_name']):
                cap_hits[rule_name].append(r['api_name'])
                break

    f.write('\n## Unresolved call sites\n\n')
    for va, reason in unresolved:
        f.write(f'- `{va:#x}`  ({reason})\n')

    f.write('\n## Capability summary\n\n')
    for cap, apis in sorted(cap_hits.items(), key=lambda x: -len(x[1])):
        uniq = sorted(set(apis))
        f.write(f'### {cap}  ({len(uniq)} APIs)\n')
        f.write(', '.join(f'`{a}`' for a in uniq) + '\n\n')

    f.write('\n## LoadLibrary targets\n\n')
    f.write('| callsite_va | api | library |\n|---|---|---|\n')
    ll_dlls = Counter()
    for va in sorted(loadlib_sites):
        api = loadlib_sites[va][0]
        dll = loadlib_resolved.get(va, '?')
        f.write(f'| `{va:#x}` | {api} | `{dll}` |\n')
        if not dll.startswith('?'):
            ll_dlls[dll.lower()] += 1
    f.write('\n### Unique DLLs explicitly LoadLibrary\'d\n\n')
    for d, n in ll_dlls.most_common():
        f.write(f'- `{d}`  ({n} call-site{"s" if n!=1 else ""})\n')

    f.write('\n## Dyn-import slot cross-reference\n\n')
    f.write('| storage_va | APIs resolved into this slot | readers in .text |\n|---|---|---|\n')
    for slot in sorted(slot_to_apis):
        apis = ', '.join(f'`{a}`' for a,_ in slot_to_apis[slot])
        n = max(0, len(slot_readers[slot]) - 1)
        f.write(f'| `{slot:#x}` | {apis} | {n} |\n')

# ---------- counts for StructuredOutput ----------
unique_dlls_loaded = len({
    loadlib_resolved[va].lower()
    for va in loadlib_sites
    if loadlib_resolved.get(va) and not loadlib_resolved[va].startswith('?')
})
# most-called dyn-import: API with the highest reader count
most_called = None
best = -1
for r in resolved_rows:
    if r['storage_va'] is None: continue
    n = max(0, len(slot_readers[r['storage_va']]) - 1)
    if n > best:
        best = n
        most_called = (r['api_name'], r['storage_va'], n)

print('\n=== SUMMARY ===')
print('GetProcAddress call sites   :', len(gp_sites))
print('Resolved APIs               :', len(resolved_rows))
print('Unresolved                  :', len(unresolved))
print('LoadLibrary* call sites     :', len(loadlib_sites))
print('Unique DLLs explicitly loaded:', unique_dlls_loaded)
if most_called:
    print(f'Most-called dyn-import      : {most_called[0]} ({most_called[2]} readers) @ {most_called[1]:#x}')

print(f'\nReport written to {OUT}')
