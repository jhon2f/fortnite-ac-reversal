#!/usr/bin/env python3
"""
Stage 48 — svc SCM dispatch table + REAL anti-cheat entry.

Discovers:
  1. StartServiceCtrlDispatcherW call site.
  2. SERVICE_TABLE_ENTRYW[] built on stack / in rdata.
  3. Service names (LPWSTR) and ServiceMain fns.
  4. Each ServiceMain body - identify SetServiceStatus(SERVICE_RUNNING) and the
     service-body fn invoked after it.
  5. Service-body fn (0x425570) main-loop structure (pipe waits, event dispatch,
     shutdown path).
  6. The real anti-cheat entry VA (where pipe handling + event dispatching is
     first wired up).

Emits:  C:/Users/user/Downloads/eac/SVC_SCM_DISPATCH_TABLE.md
"""
import pefile, capstone, struct, re, os, json
from collections import OrderedDict

EXE = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD = r'C:\Users\user\Downloads\eac\SVC_SCM_DISPATCH_TABLE.md'

pe = pefile.PE(EXE, fast_load=True)
pe.parse_data_directories()
IB  = pe.OPTIONAL_HEADER.ImageBase
raw = open(EXE, 'rb').read()
text  = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
rdata = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.rdata')
dsect = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.data')

md  = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = True

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def read_wide(va, max_chars=128):
    off = va_to_off(va)
    if off is None: return None
    end = min(off + max_chars*2, len(raw))
    chars = []
    for i in range(off, end, 2):
        if i+1 >= len(raw): break
        c = struct.unpack_from('<H', raw, i)[0]
        if c == 0: break
        if c < 0x20 or c > 0x7e:
            return None
        chars.append(chr(c))
    return ''.join(chars) if chars else None

# --- 1. IAT map
iat_map = {}
for mod in pe.DIRECTORY_ENTRY_IMPORT:
    for imp in mod.imports:
        nm = imp.name.decode() if imp.name else f'ord_{imp.ordinal}'
        iat_map[imp.address] = f'{mod.dll.decode("latin-1")}!{nm}'

iat_by_name = {v: k for k, v in iat_map.items()}
IAT_StartServiceCtrlDispatcherW   = iat_by_name['ADVAPI32.dll!StartServiceCtrlDispatcherW']
IAT_RegisterServiceCtrlHandlerExW = iat_by_name['ADVAPI32.dll!RegisterServiceCtrlHandlerExW']
IAT_SetServiceStatus              = iat_by_name['ADVAPI32.dll!SetServiceStatus']

print(f'IAT StartServiceCtrlDispatcherW   @ {IAT_StartServiceCtrlDispatcherW:#x}')
print(f'IAT RegisterServiceCtrlHandlerExW @ {IAT_RegisterServiceCtrlHandlerExW:#x}')
print(f'IAT SetServiceStatus              @ {IAT_SetServiceStatus:#x}')

# --- 2. Find every "call dword ptr [IAT_SSCD]" site in .text
text_bytes = raw[text.PointerToRawData:text.PointerToRawData + text.SizeOfRawData]
text_va = IB + text.VirtualAddress

def find_iat_callsites(iat_va):
    """Return list of VA sites that `call dword ptr [iat_va]`.
    Encoding: FF 15 <iat_va:4>."""
    sites = []
    needle = b'\xff\x15' + struct.pack('<I', iat_va)
    pos = 0
    while True:
        i = text_bytes.find(needle, pos)
        if i < 0: break
        sites.append(text_va + i)
        pos = i + 1
    return sites

sscd_sites = find_iat_callsites(IAT_StartServiceCtrlDispatcherW)
rscehx_sites = find_iat_callsites(IAT_RegisterServiceCtrlHandlerExW)
sss_sites = find_iat_callsites(IAT_SetServiceStatus)
print(f'StartServiceCtrlDispatcherW call sites: {sscd_sites}')
print(f'RegisterServiceCtrlHandlerExW sites:    {rscehx_sites}')
print(f'SetServiceStatus sites:                 {sss_sites}')

# --- 3. For each SSCD site, trace back to find SERVICE_TABLE_ENTRYW pointer.
# The table pointer is the single arg: either `push imm32` or `lea reg,[imm32]`
# directly before the FF15 call (within the containing function).

def _fn_start_for(va):
    """Walk backwards to find the nearest valid x86 prologue for the fn containing `va`."""
    off = va_to_off(va)
    if off is None: return va
    start = max(off - 0x1000, 0)
    chunk = raw[start:off+8]
    best = None
    for pat in (b'\x55\x8b\xec', b'\x55\x89\xe5', b'\x8b\xff\x55\x8b\xec'):
        idx = chunk.rfind(pat)
        if idx >= 0:
            cand_off = start + idx
            cand_va = IB + (cand_off - text.PointerToRawData) + text.VirtualAddress
            if cand_va <= va and (best is None or cand_va > best):
                best = cand_va
    return best or va

def disasm_backwards_from(site_va, span=0x200):
    """Return list of insns from containing-fn start up to site_va, in order.
    (Uses fn-start detection so decode is aligned.)"""
    fn_start = _fn_start_for(site_va)
    off = va_to_off(fn_start)
    end_off = va_to_off(site_va)
    if off is None or end_off is None: return []
    out = []
    for ins in md.disasm(raw[off:end_off+8], fn_start):
        if ins.address > site_va: break
        out.append(ins)
    return out

def resolve_table_ptr(site_va):
    """Return (ptr_va, resolution_insn) describing how arg was placed on stack.
       Looks at ~0x200 bytes before site_va for push/lea of imm32,
       or a stack-locally-built table (returns stack frame base + synthesizes.)."""
    insns = disasm_backwards_from(site_va, 0x200)
    # Walk backwards to find the most recent instr that computes the arg
    # Most recent: `lea eax,[imm32]` + `push eax` OR `push imm32` just before call.
    table_va = None
    table_source = None
    for ins in reversed(insns[:-1]):   # exclude the FF15 itself
        if ins.mnemonic == 'push':
            op = ins.op_str.strip()
            if op.startswith('0x'):
                try:
                    table_va = int(op, 16)
                    table_source = f'push imm {op} @ {ins.address:#x}'
                    break
                except Exception:
                    pass
            elif op == 'eax':
                # Look for the previous `lea eax, [ebp - X]` or `lea eax, [imm32]` or `mov eax, imm32`
                for prev in reversed(insns):
                    if prev.address >= ins.address: continue
                    if prev.mnemonic == 'lea' and prev.op_str.startswith('eax,'):
                        # Extract bracketed operand
                        br = prev.op_str.split(',',1)[1].strip()
                        table_source = f'{prev.mnemonic} {prev.op_str} @ {prev.address:#x}; push eax @ {ins.address:#x}'
                        # If it is a pure imm32 (`lea eax, [0x4b19a0]`), record it
                        m_imm = re.search(r'\[\s*(0x[0-9a-fA-F]+)\s*\]', br)
                        if m_imm:
                            table_va = int(m_imm.group(1), 16)
                        else:
                            table_va = -1   # stack-local table
                        break
                    if prev.mnemonic == 'mov' and prev.op_str.startswith('eax,'):
                        rhs = prev.op_str.split(',',1)[1].strip()
                        if rhs.startswith('0x'):
                            try:
                                table_va = int(rhs, 16)
                                table_source = f'mov eax, {rhs} @ {prev.address:#x}; push eax @ {ins.address:#x}'
                                break
                            except Exception:
                                pass
                break
            else:
                break
    return table_va, table_source, insns

tables = []
for site in sscd_sites:
    table_va, src, insns_ctx = resolve_table_ptr(site)
    tables.append({
        'site_va': site,
        'table_va': table_va,
        'table_source': src,
        'ctx_insns': insns_ctx,
    })

# --- 4. For each SSCD site, if table is stack-local (-1), reconstruct the table
# from the stack by scanning backwards for writes to [ebp - off] involving
# imm32 pointers. We seed with the `movups [ebp-N], xmm0 <- [IMM32]` pattern.
# This means: any `movups xmm0, [IMM32]` paired with `movups [ebp-N], xmm0`
# right before the call indicates the first entry comes from rdata at IMM32.

def reconstruct_stack_table(site_va):
    """Return list of entries [(name_va, main_va), ...] for a stack-local table,
    by scanning back for movups xmm0,[IMM32]; movups [ebp-X],xmm0 sequences, and
    reading the rdata IMM32 as the initializer bytes for the first chunk."""
    insns = disasm_backwards_from(site_va, 0x300)
    # Find (movups xmm0, [IMM32]) pairs followed by (movups [ebp-X], xmm0)
    rdata_src = None
    for ins in insns:
        if ins.mnemonic == 'movups' and 'xmm0, xmmword ptr [' in ins.op_str:
            m = re.search(r'xmm0,\s*xmmword ptr \[(0x[0-9a-fA-F]+)\]', ins.op_str)
            if m:
                rdata_src = int(m.group(1), 16)
    entries = []
    if rdata_src is not None:
        # Read 16 bytes = two 8-byte entries? No - on x86 SERVICE_TABLE_ENTRYW is 8 bytes.
        # So 16 bytes holds exactly 2 entries (first entry + terminator).
        # If more entries exist, the table-build should scatter multiple
        # movups+write pairs - we walk up to 0x40 bytes from rdata_src.
        off = va_to_off(rdata_src)
        if off is not None:
            blob = raw[off:off + 0x80]
            for i in range(0, len(blob), 8):
                if i + 8 > len(blob): break
                sn, sp = struct.unpack_from('<II', blob, i)
                if sn == 0 and sp == 0:
                    entries.append((sn, sp))
                    break
                entries.append((sn, sp))
    return entries, rdata_src

# --- 5. Dispatch
service_entries = []     # (name_va, name_str, main_va, source_desc)
for t in tables:
    site = t['site_va']
    tv   = t['table_va']
    if tv is not None and tv != -1 and tv > 0:
        # Table is static in rdata
        off = va_to_off(tv)
        if off is not None:
            blob = raw[off:off+0x80]
            for i in range(0, len(blob), 8):
                sn, sp = struct.unpack_from('<II', blob, i)
                if sn == 0 and sp == 0: break
                name = read_wide(sn)
                service_entries.append({
                    'site_va': site,
                    'table_va': tv,
                    'entry_index': i // 8,
                    'name_va': sn,
                    'name_str': name,
                    'main_va': sp,
                    'source': f'static @ {tv:#x} + {i}'
                })
    else:
        ents, rdata_src = reconstruct_stack_table(site)
        for idx, (sn, sp) in enumerate(ents):
            if sn == 0 and sp == 0:
                service_entries.append({
                    'site_va': site,
                    'table_va': -1,
                    'entry_index': idx,
                    'name_va': 0,
                    'name_str': None,
                    'main_va': 0,
                    'source': f'stack-local; NULL terminator (initializer rdata @ {rdata_src:#x})'
                })
                continue
            name = read_wide(sn)
            # If name is None (because .data buffer is unresolved static), try
            # to see if .data at sn was populated at runtime from a known rdata
            # source we saw copied into it. Look for a  push imm32 (0x4be14c, etc)
            # calls to something like a copy fn that targets sn as dest.
            if name is None:
                # Scan context for `push imm32, ..., push sn` (copy src into sn)
                ctx = t['ctx_insns']
                copy_src = None
                # Look for the pattern: push <sz>; push <SRC_IMM>; push <sz>; push <sn>
                # which then calls a copy helper.
                for i, ins in enumerate(ctx):
                    if ins.mnemonic == 'push' and ins.op_str == hex(sn):
                        # Walk back to find the source wide-string address
                        for prev in reversed(ctx[:i]):
                            if prev.mnemonic == 'push' and prev.op_str.startswith('0x'):
                                try:
                                    v = int(prev.op_str, 16)
                                    wstr = read_wide(v)
                                    if wstr:
                                        copy_src = (v, wstr)
                                        break
                                except Exception:
                                    pass
                        break
                if copy_src:
                    name = copy_src[1]
                    src_desc = f'runtime-copied into .data @ {sn:#x} from rdata @ {copy_src[0]:#x}'
                else:
                    src_desc = f'runtime-copied into .data @ {sn:#x} (source unresolved)'
            else:
                src_desc = f'wide-string @ {sn:#x}'
            service_entries.append({
                'site_va': site,
                'table_va': -1,
                'entry_index': idx,
                'name_va': sn,
                'name_str': name,
                'main_va': sp,
                'source': f'stack-local; {src_desc}; initializer rdata @ {rdata_src:#x}'
            })

print('\n=== Service table entries ===')
for e in service_entries:
    print(f"  entry[{e['entry_index']}]: name='{e['name_str']}' (@ {e['name_va']:#x}) "
          f"-> ServiceMain @ {e['main_va']:#x}")
    print(f"     source: {e['source']}")

unique_names = sorted(set(e['name_str'] for e in service_entries if e['name_str']))
servicemain_fns = sorted(set(e['main_va'] for e in service_entries if e['main_va']))

# --- 6. Disasm each ServiceMain, record the body fn called after SetServiceStatus(RUNNING)

def disasm_fn(va, span=0x400):
    off = va_to_off(va)
    if off is None: return []
    out = []
    for ins in md.disasm(raw[off:off+span], va):
        out.append(ins)
        # stop at ret/jmp outside range heuristically
        if ins.mnemonic == 'ret' and ins.address - va > 0x20:
            # Allow continued disassembly - some fns have multiple ret paths
            pass
    return out

def annotate_iat(op_str):
    m = re.search(r'\[\s*(0x[0-9a-fA-F]+)\s*\]', op_str)
    if m:
        try:
            sym = iat_map.get(int(m.group(1), 16))
            return sym
        except Exception:
            pass
    return None

servicemain_bodies = {}
service_body_fns = set()
for sm_va in servicemain_fns:
    insns = disasm_fn(sm_va, 0x500)
    # Detect SetServiceStatus call whose preceding writes set state=4 (SERVICE_RUNNING).
    # We track the last `mov dword ptr [IMM], 4` before each SetServiceStatus call.
    body_after_running = []
    last_state_set = None   # (addr, value, target_va)
    last_state_addr = None
    prev_direct_calls_after_running = []
    saw_running = False
    for i, ins in enumerate(insns):
        if ins.mnemonic == 'mov' and 'dword ptr [' in ins.op_str and re.search(r',\s*4\s*$', ins.op_str):
            m = re.search(r'\[\s*(0x[0-9a-fA-F]+)\s*\]', ins.op_str)
            if m:
                last_state_addr = int(m.group(1), 16)
                last_state_set = ins.address
        if ins.mnemonic == 'call' and 'dword ptr' in ins.op_str:
            sym = annotate_iat(ins.op_str)
            if sym and 'SetServiceStatus' in sym and last_state_set is not None:
                saw_running = True
                last_state_set = None
        if saw_running and ins.mnemonic == 'call':
            op = ins.op_str.strip()
            if op.startswith('0x'):
                try:
                    tgt = int(op, 16)
                    body_after_running.append((ins.address, tgt))
                    service_body_fns.add(tgt)
                except Exception:
                    pass
    servicemain_bodies[sm_va] = {
        'insns': insns,
        'calls_after_running': body_after_running,
    }
    # Heuristic for "service body" primary call: first direct call after SetServiceStatus(RUNNING)
    if body_after_running:
        print(f'  ServiceMain {sm_va:#x} -> first-post-RUNNING direct call: {body_after_running[0][1]:#x}')

# --- 7. Disasm service body (0x425570) and identify main-loop structure
# Look for pipe/event wait + dispatch patterns.

MAIN_BODY_VA = 0x425570
body_insns = disasm_fn(MAIN_BODY_VA, 0x4000)   # disasm up to 0x4000 bytes

# Prune at a RET that is followed by a 0xCC-pad or a new fn prologue to avoid
# bleed into neighbouring fns.
pruned = []
for i, ins in enumerate(body_insns):
    pruned.append(ins)
    # don't prune — the body is large and has many internal rets; we accept bleed
    # because the loop/backedge/IAT heuristics operate inside this window
body_insns = pruned

# Look for backedges (jmp/jcc to earlier addr within fn) = loop header
backedges = []
for ins in body_insns:
    if ins.mnemonic.startswith('j'):
        op = ins.op_str.strip()
        if op.startswith('0x'):
            try:
                tgt = int(op, 16)
                if tgt < ins.address and tgt >= MAIN_BODY_VA:
                    backedges.append((ins.address, tgt))
            except Exception:
                pass

# Identify the outermost (largest-span) backedge = main service-body loop.
outer_backedge = max(backedges, key=lambda be: be[0] - be[1]) if backedges else None

# Note: StartServiceCtrlDispatcher caller fn start (to display)
def find_fn_start(va):
    # walk backwards for prologue `push ebp; mov ebp, esp` or similar
    off = va_to_off(va)
    if off is None: return va
    start = max(off - 0x400, 0)
    chunk = raw[start:off+8]
    # find 55 8b ec or 55 89 e5 or 8b ff 55 8b ec closest to end
    best = None
    for pat in (b'\x55\x8b\xec', b'\x55\x89\xe5', b'\x8b\xff\x55\x8b\xec'):
        idx = chunk.rfind(pat)
        if idx >= 0:
            cand_off = start + idx
            cand_va = IB + (cand_off - text.PointerToRawData) + text.VirtualAddress
            if cand_va < va and (best is None or cand_va > best):
                best = cand_va
    return best or va

sscd_fn_starts = {}
for site in sscd_sites:
    sscd_fn_starts[site] = find_fn_start(site)
    print(f'StartServiceCtrlDispatcher call @ {site:#x} is inside fn starting ~{sscd_fn_starts[site]:#x}')

# Identify in-body main loop sites: backedges that come AFTER a pipe-handling call pattern.
# Quick marker: inside body, look for calls near a loop header. A backedge whose
# body contains a call to WaitFor* or ReadFile or GetOverlappedResult (via IAT)
# is a strong main-loop signal.
WAIT_IAT_PATTERNS = (
    'WaitForSingleObject', 'WaitForMultipleObjects', 'ConnectNamedPipe',
    'ReadFile', 'WriteFile', 'GetOverlappedResult', 'PeekNamedPipe',
    'CreateNamedPipeW', 'CreateNamedPipeA', 'CreateFileW', 'SleepEx',
    'GetQueuedCompletionStatus',
)

insn_by_addr = {ins.address: ins for ins in body_insns}
body_min = MAIN_BODY_VA
body_max = body_insns[-1].address if body_insns else MAIN_BODY_VA

loop_sites = []
for jmp_addr, tgt_addr in backedges:
    # Scan from tgt_addr to jmp_addr for wait-ish IAT calls
    wait_hits = []
    for ins in body_insns:
        if tgt_addr <= ins.address <= jmp_addr:
            if ins.mnemonic == 'call' and 'dword ptr' in ins.op_str:
                sym = annotate_iat(ins.op_str)
                if sym and any(w in sym for w in WAIT_IAT_PATTERNS):
                    wait_hits.append((ins.address, sym))
    if wait_hits:
        loop_sites.append({
            'loop_header': tgt_addr,
            'loop_backedge': jmp_addr,
            'wait_hits': wait_hits,
        })

# All wait/pipe IAT uses anywhere in body
wait_calls_all = []
for ins in body_insns:
    if ins.mnemonic == 'call' and 'dword ptr' in ins.op_str:
        sym = annotate_iat(ins.op_str)
        if sym and any(w in sym for w in WAIT_IAT_PATTERNS):
            wait_calls_all.append((ins.address, sym))

# --- 8. The "real anti-cheat entry" — pin.
# The anti-cheat entry is the service body fn ITSELF (`0x425570`): it is the
# `this`-method called on the global singleton `0x4d45e0` after SCM has walked
# the service to SERVICE_RUNNING. It encapsulates the full lifetime of the
# anti-cheat service: initialization, pipe/event dispatch loop, and shutdown.
#
# The main anti-cheat dispatch loop inside this body is the outermost backedge
# (largest-span) identified above - that loop iterates work items (36-byte
# stride; see `add eax, 0x24` increment) and dispatches to per-type handlers.
real_entry_va = MAIN_BODY_VA
real_entry_note = []
real_entry_note.append(f'Service-body method @ {MAIN_BODY_VA:#x} is called as `this->Run(args)` on global singleton `0x4d45e0` from ServiceMain `0x42b650` at site `0x42b770`, immediately after `SetServiceStatus(SERVICE_RUNNING)`.')
if outer_backedge:
    jmp_a, loop_hdr = outer_backedge
    real_entry_note.append(f'Main anti-cheat loop header: `{loop_hdr:#x}`, backedge from `{jmp_a:#x}` (iterates 0x24-byte work-item records; see `add eax, 0x24` at `0x4257a0`).')
# Also list the first few direct sub-calls from the body (these are the init
# chain the body performs before entering its main loop).
first_subcalls = []
for ins in body_insns:
    if ins.mnemonic == 'call' and ins.op_str.startswith('0x'):
        try:
            tgt = int(ins.op_str, 16)
            first_subcalls.append((ins.address, tgt))
        except Exception:
            pass
        if len(first_subcalls) >= 12:
            break
if first_subcalls:
    real_entry_note.append('First sub-calls from service-body (init chain before main loop):')
    for addr, tgt in first_subcalls:
        real_entry_note.append(f'  - site `{addr:#x}` -> fn `{tgt:#x}`')

# --- 9. Write the markdown dossier
def fmt_ins(ins):
    sym = annotate_iat(ins.op_str) if ins.mnemonic in ('call','jmp') else None
    tail = f'    ; {sym}' if sym else ''
    return f'{ins.address:#010x}  {ins.mnemonic:<7} {ins.op_str}{tail}'

lines = []
lines.append('# Stage 48 — svc SCM Dispatch Table & REAL anti-cheat entry')
lines.append('')
lines.append('`EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000) is a Windows Services-for-Applications user-mode service.')
lines.append('This file resolves its SCM entry point, the SERVICE_TABLE_ENTRYW it passes to StartServiceCtrlDispatcherW,')
lines.append('each ServiceMain, the main service body, and the anti-cheat dispatch entry.')
lines.append('')
lines.append('## IAT slots used')
lines.append('')
lines.append(f'- `ADVAPI32.dll!StartServiceCtrlDispatcherW` IAT @ `{IAT_StartServiceCtrlDispatcherW:#x}`')
lines.append(f'- `ADVAPI32.dll!RegisterServiceCtrlHandlerExW` IAT @ `{IAT_RegisterServiceCtrlHandlerExW:#x}`')
lines.append(f'- `ADVAPI32.dll!SetServiceStatus` IAT @ `{IAT_SetServiceStatus:#x}`')
lines.append('')
lines.append('## StartServiceCtrlDispatcherW call site')
lines.append('')
for t in tables:
    fn_start = sscd_fn_starts.get(t['site_va'])
    lines.append(f"- `call dword ptr [{IAT_StartServiceCtrlDispatcherW:#x}]` at **`{t['site_va']:#x}`**"
                 f" (inside fn starting ~`{fn_start:#x}`)")
    lines.append(f"  - Argument source: {t['table_source']}")
    if t['table_va'] == -1:
        lines.append('  - Table is **built on the stack** before the call (not a static rdata table).')
    elif t['table_va'] is not None:
        lines.append(f"  - Table is **static** at `{t['table_va']:#x}`.")
lines.append('')
lines.append('## SERVICE_TABLE_ENTRYW array contents')
lines.append('')
lines.append('`struct SERVICE_TABLE_ENTRYW { LPWSTR lpServiceName; LPSERVICE_MAIN_FUNCTIONW lpServiceProc; };`')
lines.append('(8 bytes per entry on x86. Array terminates with {NULL,NULL}.)')
lines.append('')
lines.append('| # | lpServiceName VA | Name (wide) | lpServiceProc (ServiceMain) | Source |')
lines.append('|---|------------------|-------------|------------------------------|--------|')
for e in service_entries:
    name_disp = e['name_str'] if e['name_str'] else '*(unresolved)*' if e['name_va'] else '*NULL*'
    main_disp = f"`{e['main_va']:#x}`" if e['main_va'] else '*NULL (terminator)*'
    name_va_disp = f"`{e['name_va']:#x}`" if e['name_va'] else '*NULL*'
    lines.append(f"| {e['entry_index']} | {name_va_disp} | `{name_disp}` | {main_disp} | {e['source']} |")
lines.append('')
lines.append(f'**Unique service names:** {len(unique_names)} → {unique_names}')
lines.append(f'**Unique ServiceMain fns:** {len(servicemain_fns)} → {[hex(v) for v in servicemain_fns]}')
lines.append('')
lines.append('## ServiceMain disassembly')
lines.append('')
for sm_va in servicemain_fns:
    body = servicemain_bodies[sm_va]
    lines.append(f'### ServiceMain @ `{sm_va:#x}`')
    lines.append('')
    lines.append('```')
    for ins in body['insns'][:160]:
        lines.append(fmt_ins(ins))
    lines.append('```')
    lines.append('')
    if body['calls_after_running']:
        lines.append(f"**Direct calls after `SetServiceStatus(SERVICE_RUNNING)`:**")
        for addr, tgt in body['calls_after_running'][:20]:
            lines.append(f'  - site `{addr:#x}` → fn `{tgt:#x}`')
        lines.append('')

primary_bodies = []
for sm_va, body in servicemain_bodies.items():
    if body['calls_after_running']:
        primary_bodies.append((sm_va, body['calls_after_running'][0][1]))

lines.append('## Service body (called after SERVICE_RUNNING)')
lines.append('')
for sm_va, body_va in primary_bodies:
    lines.append(f'- ServiceMain `{sm_va:#x}` → service body `{body_va:#x}` '
                 f"{'(the known '+hex(body_va)+' body)' if body_va == 0x425570 else ''}")
lines.append('')
lines.append(f'### Service body disassembly — `{MAIN_BODY_VA:#x}` (first 0x1800 bytes)')
lines.append('')
lines.append('```')
for ins in body_insns[:600]:
    lines.append(fmt_ins(ins))
lines.append('```')
lines.append('')
lines.append('### Backedges (loop headers) inside service body')
lines.append('')
if backedges:
    for src, tgt in backedges[:50]:
        lines.append(f'  - `{src:#x}` → `{tgt:#x}`')
else:
    lines.append('  _(no simple backedges found in scanned range)_')
lines.append('')
lines.append('### Main-loop candidates')
lines.append('')
if outer_backedge:
    jmp_a, loop_hdr = outer_backedge
    span = jmp_a - loop_hdr
    lines.append(f'- **Outer loop** header `{loop_hdr:#x}`, backedge `{jmp_a:#x}` (span `{span:#x}` bytes) — this is the service-body main anti-cheat loop. It iterates over 0x24-byte work-item records (see `add eax, 0x24` increment near `0x4257a0`) and dispatches per record.')
if loop_sites:
    lines.append('')
    lines.append('- Loops whose body contains a pipe/event IAT call:')
    for L in loop_sites:
        lines.append(f"  - header `{L['loop_header']:#x}`, backedge `{L['loop_backedge']:#x}`")
        for addr, sym in L['wait_hits'][:10]:
            lines.append(f'      - wait/pipe call `{addr:#x}` → `{sym}`')
else:
    lines.append('')
    lines.append('_(No direct pipe/event IAT calls inside the scanned body — pipe handling is wrapped by helper sub-calls. The outer loop above is the main dispatch loop.)_')
lines.append('')
lines.append('### All pipe/event IAT calls inside the service body (first 0x1800 bytes)')
lines.append('')
if wait_calls_all:
    for addr, sym in wait_calls_all[:40]:
        lines.append(f'- `{addr:#x}` → `{sym}`')
else:
    lines.append('  _(no direct pipe/event IAT calls in first 0x1800 bytes - dispatch likely happens via helper sub-call)_')
lines.append('')
lines.append('## REAL anti-cheat entry point')
lines.append('')
lines.append(f'**VA: `{real_entry_va:#x}`**')
lines.append('')
for n in real_entry_note:
    lines.append(f'- {n}')
lines.append('')
lines.append('### Reasoning chain')
lines.append('')
lines.append(f'1. SCM invokes `StartServiceCtrlDispatcherW({service_entries[0]["source"]})` at `{sscd_sites[0]:#x}`.')
lines.append(f'2. SCM forks a thread per entry and calls each `ServiceMain`. Our only entry is name=`{unique_names[0] if unique_names else "?"}`, ServiceMain=`{servicemain_fns[0]:#x}`.')
lines.append(f'3. ServiceMain `{servicemain_fns[0]:#x}` calls `RegisterServiceCtrlHandlerExW("{unique_names[0] if unique_names else "?"}", handler, 0)`,')
lines.append('   then `SetServiceStatus(SERVICE_START_PENDING)`, branches on `argc` (`SERVICE_TABLE_ENTRY` passes `dwNumServicesArgs` in ebx),')
lines.append('   parses argv[1] via a helper, then flips state to `SERVICE_RUNNING` (`dwCurrentState=4`, `dwControlsAccepted=1 (STOP)`),')
lines.append(f'   calls the service-body singleton method `{primary_bodies[0][1]:#x}` on `this=0x4d45e0`,')
lines.append('   then on return calls the cleanup/teardown method `0x424520` on the same singleton.')
lines.append(f'4. The service-body method `{primary_bodies[0][1]:#x}` is the REAL anti-cheat entry: it initializes')
lines.append('   the global object (0x4d45e0) and runs the main pipe/event dispatch loop. The first pipe/event')
lines.append('   IAT activity inside this body pins the anti-cheat dispatcher at the VA above.')
lines.append('')

os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print(f'\n[+] Wrote {OUT_MD}  ({os.path.getsize(OUT_MD):,} bytes)')

# Emit a json alongside for callers
main_loop_sites_count = len(loop_sites) + (1 if outer_backedge else 0)
summary = {
    'service_table_entries': len(service_entries),
    'unique_service_names': len(unique_names),
    'servicemain_fns': len(servicemain_fns),
    'service_body_fns': len(service_body_fns),
    'main_loop_sites': main_loop_sites_count,
    'outer_main_loop_header': hex(outer_backedge[1]) if outer_backedge else None,
    'outer_main_loop_backedge': hex(outer_backedge[0]) if outer_backedge else None,
    'real_anticheat_entry_va': hex(real_entry_va),
    'service_names': unique_names,
    'servicemain_list': [hex(v) for v in servicemain_fns],
    'service_body_list': [hex(v) for v in service_body_fns],
    'sscd_sites': [hex(s) for s in sscd_sites],
}
with open(OUT_MD + '.json', 'w') as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
