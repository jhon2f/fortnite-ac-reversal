#!/usr/bin/env python3
"""Stage 71 — svc.exe main anti-cheat loop: opcode -> handler mapping.

Approach
--------
The Stage 60 scan of the loop at 0x4257a0..0x4276b0 established that work-item
records of stride 0x24 (iterator step) sit at [esi+0xac..0xb0] and carry a type
byte at [rec+0x00] (48 field-0 accesses were observed). This script re-walks
that span, locates the type-byte comparisons that precede each direct call, and
pairs each cmp-immediate with its following call target. For every distinct
handler VA it then disassembles up to 0x200 bytes to extract IAT / direct
callees, string references, and a role classification.

Classification rules
--------------------
- STATUS_UPDATE     : calls SetServiceStatus(*) via IAT
- PIPE_IO           : ReadFile / WriteFile via IAT
- DETECTION_DISPATCH: calls 0x413440 (24-event emit dispatcher, see Stage 63)
- SIGNATURE_VERIFY  : calls WinVerifyTrust / Crypt*
- TELEMETRY         : calls a dynamic-import POST sender (via pattern or 0x495efa)
- CLEANUP           : CloseHandle / HeapFree / free
- UNKNOWN           : none of the above matched
"""
import pefile, capstone, re, json, os
from collections import Counter, defaultdict

EXE    = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD = r'C:\Users\user\Downloads\eac\SVC_WORKITEM_OPCODE_HANDLERS.md'

LOOP_START = 0x4257a0
LOOP_END   = 0x4276b0
SCAN_END   = 0x4276e0              # a few bytes past the backedge
HANDLER_WINDOW = 0x200              # disasm per handler
DISPATCHER_VA = 0x413440            # 24-event emit (see Stage 63)
CMP_BACKWINDOW = 0x30               # walk back from each call this far

pe = pefile.PE(EXE)
IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(EXE, 'rb').read()

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def section_of(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.Name.rstrip(b'\x00').decode(errors='replace')
    return None

# ---- IAT / trampoline map ----------------------------------------------------
iat_map = {}
pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    dll = entry.dll.decode(errors='replace')
    for imp in entry.imports:
        nm = imp.name.decode(errors='replace') if imp.name else f'Ord{imp.ordinal}'
        iat_map[imp.address] = f'{dll}!{nm}'

tramp_map = {}
for m in re.finditer(b'\xff\x25', raw):
    off = m.start()
    if off + 6 > len(raw):
        continue
    iat_addr = int.from_bytes(raw[off+2:off+6], 'little')
    if iat_addr in iat_map:
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                tramp_va = IB + s.VirtualAddress + (off - s.PointerToRawData)
                tramp_map[tramp_va] = iat_map[iat_addr]
                break

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = False

# ---- disasm the loop --------------------------------------------------------
start_off = va_to_off(LOOP_START)
body = raw[start_off:va_to_off(SCAN_END)]
insns = list(md.disasm(body, LOOP_START))
addr_to_idx = {ins.address: i for i, ins in enumerate(insns)}

# ---- helpers ----------------------------------------------------------------
BYTE_REGS = {'al','ah','bl','bh','cl','ch','dl','dh'}
WORD_REGS = {'ax','bx','cx','dx','si','di','bp','sp'}
DWORD_REGS = {'eax','ebx','ecx','edx','esi','edi','ebp','esp'}

def imm_from(s):
    s = s.strip()
    try:
        if s.startswith('0x') or s.startswith('-0x'):
            return int(s, 16)
        return int(s)
    except ValueError:
        return None

def is_byte_cmp(ins):
    """Return imm if this is a byte-sized compare against a small immediate,
    typical of opcode-byte dispatch. Patterns:
      cmp al, imm
      cmp bl/cl/dl, imm
      cmp byte ptr [reg], imm
      cmp byte ptr [reg+0], imm
      cmp byte ptr [reg+NN], imm      (may be a flag check; ignored unless NN==0)
      cmp <eXX>, imm   where that reg was loaded via movzx/movsx from a byte
    """
    if ins.mnemonic != 'cmp' or ',' not in ins.op_str:
        return None
    a, b = [x.strip() for x in ins.op_str.split(',', 1)]
    v = imm_from(b)
    if v is None or not (0 <= v <= 0xff):
        return None
    # byte-reg direct
    if a in BYTE_REGS:
        return v
    # byte ptr memory
    m = re.match(r'byte ptr \[\s*e[abcds][xip](?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\s*\]', a)
    if m:
        off = imm_from(m.group(1)) if m.group(1) else 0
        if off == 0:
            return v
    return None

def preceding_byte_load(insns, idx):
    """If a dword reg is compared, check whether a nearby prior insn loaded
    that reg via movzx/movsx from a byte memory source (rec+0)."""
    ins = insns[idx]
    if ins.mnemonic != 'cmp' or ',' not in ins.op_str:
        return None
    a, b = [x.strip() for x in ins.op_str.split(',', 1)]
    v = imm_from(b)
    if v is None or not (0 <= v <= 0xff):
        return None
    if a not in DWORD_REGS:
        return None
    # scan up to 6 insns back for movzx/movsx a, byte ptr [reg]
    for j in range(max(0, idx-6), idx):
        p = insns[j]
        if p.mnemonic in ('movzx','movsx'):
            if p.op_str.startswith(a + ','):
                if 'byte ptr' in p.op_str:
                    src = p.op_str.split(',', 1)[1].strip()
                    m = re.match(r'byte ptr \[\s*e[abcds][xip](?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\s*\]', src)
                    if m:
                        off = imm_from(m.group(1)) if m.group(1) else 0
                        if off == 0:
                            return v
    return None

# ---- enumerate calls & their immediate-preceding cmps -----------------------
call_sites = []                     # (va, target, iat_annotation)
for ins in insns:
    if ins.address >= LOOP_END + 0x10:
        break
    if ins.mnemonic == 'call':
        op = ins.op_str
        if op.startswith('0x'):
            try:
                t = int(op, 16)
                call_sites.append((ins.address, t, tramp_map.get(t, '')))
            except ValueError:
                pass
        elif op.startswith('dword ptr [0x'):
            mv = re.search(r'0x[0-9a-fA-F]+', op)
            if mv:
                iat_t = int(mv.group(), 16)
                call_sites.append((ins.address, iat_t, iat_map.get(iat_t, '')))

# For each call, walk back CMP_BACKWINDOW bytes within same linear address
# space looking for the nearest preceding byte-cmp. That cmp's imm is the
# opcode.
opcode_handler_pairs = []   # list of (opcode, call_va, call_target)
for call_va, tgt, ann in call_sites:
    # locate index of call insn
    idx = addr_to_idx.get(call_va)
    if idx is None:
        continue
    chosen = None
    chosen_va = None
    # walk back across instructions while address delta stays <= CMP_BACKWINDOW
    for j in range(idx - 1, -1, -1):
        p = insns[j]
        if call_va - p.address > CMP_BACKWINDOW:
            break
        # stop crossing another call to avoid stealing another dispatch's cmp
        if p.mnemonic == 'call':
            break
        v = is_byte_cmp(p)
        if v is None:
            v = preceding_byte_load(insns, j)
        if v is not None:
            chosen = v
            chosen_va = p.address
            break
    if chosen is not None:
        opcode_handler_pairs.append((chosen, chosen_va, call_va, tgt, ann))

# Build opcode -> handler map (opcode -> {handler_va: count})
opcode_handlers = defaultdict(lambda: Counter())
for op, cmp_va, call_va, tgt, ann in opcode_handler_pairs:
    opcode_handlers[op][tgt] += 1

# Pick the primary handler for each opcode (the most-frequent target)
opcode_primary = {op: ctr.most_common(1)[0][0] for op, ctr in opcode_handlers.items()}

# Distinct handlers across all opcodes
all_handlers = sorted({tgt for ctr in opcode_handlers.values() for tgt in ctr})

# ---- Also enumerate all distinct direct targets from the loop ---------------
all_call_targets = Counter(tgt for _, tgt, _ in call_sites)
#  (for reference / cross-check against Stage 60 numbers)

# ---- per-handler disasm -----------------------------------------------------
HANDLER_FN_IAT_NAMES = {
    'SetServiceStatus'  : 'STATUS_UPDATE',
    'ReadFile'          : 'PIPE_IO',
    'WriteFile'         : 'PIPE_IO',
    'CreateFileA'       : 'PIPE_IO',
    'CreateFileW'       : 'PIPE_IO',
    'ConnectNamedPipe'  : 'PIPE_IO',
    'DisconnectNamedPipe': 'PIPE_IO',
    'PeekNamedPipe'     : 'PIPE_IO',
    'WinVerifyTrust'    : 'SIGNATURE_VERIFY',
    'CryptMsgOpenToDecode': 'SIGNATURE_VERIFY',
    'CryptQueryObject'  : 'SIGNATURE_VERIFY',
    'CryptMsgGetParam'  : 'SIGNATURE_VERIFY',
    'CertVerifyCertificateChainPolicy': 'SIGNATURE_VERIFY',
    'CryptHashData'     : 'SIGNATURE_VERIFY',
    'BCryptVerifySignature' : 'SIGNATURE_VERIFY',
    'CloseHandle'       : 'CLEANUP',
    'HeapFree'          : 'CLEANUP',
    'LocalFree'         : 'CLEANUP',
    'VirtualFree'       : 'CLEANUP',
    'HttpSendRequestA'  : 'TELEMETRY',
    'HttpSendRequestW'  : 'TELEMETRY',
    'WinHttpSendRequest': 'TELEMETRY',
    'InternetWriteFile' : 'TELEMETRY',
}

# Known helper VAs that let us classify without full I/O surface walk.
KNOWN_HELPERS = {
    DISPATCHER_VA   : 'DETECTION_DISPATCH',
    0x495efa        : 'TELEMETRY',        # dyn-import POST sender (Stage 48)
}

# Hand-annotated semantics for the ~14 call targets observed in the loop.
# These were confirmed by disassembling each target's prologue (see
# commentary in the markdown): 0x413440 is the 24-event dispatcher itself;
# 0x416d10 is a hashmap insert; the rest are CRT-shaped helpers.
KNOWN_HANDLER_SEMANTICS = {
    0x44c724: ('CRT free wrapper -> sub_0x46a122',                    {'HELPER_FREE'}),
    0x44c6f4: ('CRT malloc wrapper -> sub_0x492a20/0x49b3e0',          {'HELPER_ALLOC'}),
    0x4049e0: ('SSO/heap string builder (-> memcpy, -> malloc)',       {'HELPER_STRING'}),
    0x402b50: ('SSO/heap string copy  (-> malloc)',                    {'HELPER_STRING'}),
    0x485720: ('SSE memcpy (bulk record copy)',                        {'HELPER_MEMCPY'}),
    0x413440: ('24-event emit dispatcher (Stage 63)',                  {'DETECTION_DISPATCH'}),
    0x416d10: ('hashmap/open-addr insert (SEH; uses [0x4cbf78])',      {'HELPER_MAP'}),
    0x414430: ('string format wrapper (vsnprintf -> sub_0x48900f)',    {'HELPER_FORMAT'}),
    0x4139f0: ('vector builder, stride 0x34 (SEH)',                    {'HELPER_VECTOR'}),
    0x428150: ('composite record builder (-> string + format)',        {'HELPER_COMPOSITE'}),
    0x428c30: ('list insertion, stride 0x34',                          {'HELPER_VECTOR'}),
    0x428fc0: ('list insertion, stride 0x38 (SEH)',                    {'HELPER_VECTOR'}),
    0x40a2a0: ('logger -> sub_0x413ed0',                               {'HELPER_LOG'}),
    0x495efa: ('dynamic-import POST sender (Stage 48)',                {'TELEMETRY'}),
}

def extract_strings_in_body(h_start, h_end):
    """Scan handler body for 32-bit immediates that point into .rdata and that
    reference C-strings or UTF-16 strings — return a shortlist."""
    strs = []
    off_start = va_to_off(h_start)
    off_end   = va_to_off(h_end)
    body = raw[off_start:off_end]
    for ins in md.disasm(body, h_start):
        for m in re.finditer(r'0x([0-9a-fA-F]{6,8})', ins.op_str):
            v = int(m.group(1), 16)
            # must land in .rdata or .data
            if 0x4b0000 <= v < 0x4d2000 or 0x4d2000 <= v < 0x4d6000:
                o = va_to_off(v)
                if o is None:
                    continue
                # try ASCII (minimum 4 printable chars)
                raw2 = raw[o:o+96]
                try:
                    s1 = raw2.split(b'\x00', 1)[0]
                    if 4 <= len(s1) <= 90 and all(32 <= b < 127 for b in s1):
                        strs.append((v, s1.decode('ascii', 'replace')))
                        continue
                except Exception:
                    pass
                # try UTF-16
                try:
                    if len(raw2) >= 8:
                        # first few chars must be printable ASCII in LE utf-16
                        okay = True
                        for k in range(0, 8, 2):
                            c = int.from_bytes(raw2[k:k+2], 'little')
                            if c == 0: break
                            if not (32 <= c < 127):
                                okay = False
                                break
                        if okay:
                            # decode until double-NUL
                            end = 0
                            while end + 1 < len(raw2) and raw2[end:end+2] != b'\x00\x00':
                                end += 2
                            s2 = raw2[:end].decode('utf-16-le', 'replace')
                            if 4 <= len(s2) <= 90:
                                strs.append((v, s2))
                except Exception:
                    pass
    # dedupe by va, preserve order
    seen = set(); out = []
    for v, s in strs:
        if v in seen: continue
        seen.add(v); out.append((v, s))
    return out[:12]

def disasm_handler(h_va, limit=HANDLER_WINDOW):
    """Disassemble up to `limit` bytes starting at h_va. Stop at ret/jmp to
    outside span. Return list of insns, direct callees, iat callees, and
    strings found."""
    off = va_to_off(h_va)
    if off is None:
        return None
    body = raw[off:off+limit]
    out = []
    direct_calls = []
    iat_calls = []
    for ins in md.disasm(body, h_va):
        out.append(ins)
        if ins.mnemonic == 'call':
            op = ins.op_str
            if op.startswith('0x'):
                try:
                    t = int(op, 16)
                    direct_calls.append(t)
                    if t in tramp_map:
                        iat_calls.append(tramp_map[t])
                except ValueError:
                    pass
            elif op.startswith('dword ptr [0x'):
                m2 = re.search(r'0x[0-9a-fA-F]+', op)
                if m2:
                    t = int(m2.group(), 16)
                    if t in iat_map:
                        iat_calls.append(iat_map[t])
                    direct_calls.append(t)
        # terminate at first ret so we don't follow through padding
        if ins.mnemonic == 'ret':
            break
    strs = extract_strings_in_body(h_va, h_va + (ins.address - h_va + ins.size if out else limit))
    return {
        'insns': out,
        'direct_calls': direct_calls,
        'iat_calls': iat_calls,
        'strings': strs,
    }

def classify(h_va, info):
    """Role classification based on IAT names + known helper VAs within the
    handler's 0x200-byte window, with a transitive check for
    DETECTION_DISPATCH via known helper VAs seen in direct_calls. Also
    merges in any hand-annotated semantics for well-known VAs."""
    tags = set()
    # self is a known helper / dispatcher?
    if h_va in KNOWN_HELPERS:
        tags.add(KNOWN_HELPERS[h_va])
    # hand annotations (always applied, so helpers get HELPER_* tags too)
    if h_va in KNOWN_HANDLER_SEMANTICS:
        _, ann_tags = KNOWN_HANDLER_SEMANTICS[h_va]
        tags.update(ann_tags)
    # direct helper hits (transitive)
    for t in info['direct_calls']:
        if t in KNOWN_HELPERS:
            tags.add(KNOWN_HELPERS[t])
    # IAT hits
    for n in info['iat_calls']:
        bare = n.split('!', 1)[1] if '!' in n else n
        for key, lbl in HANDLER_FN_IAT_NAMES.items():
            if key in bare:
                tags.add(lbl)
    return tags

# If the strict byte-opcode heuristic produced nothing (rec[0] is a dword
# pointer in this loop, not an opcode byte), fall back to a loose heuristic:
# treat each distinct direct call target in the loop body as a work-item
# "stage handler" and classify it. Opcode value is unknown in that mode and
# is reported as "-"; opcodes_resolved stays at 0 in that case.
LOOSE_FALLBACK = len(opcode_handlers) == 0

if LOOSE_FALLBACK:
    # Enumerate every distinct direct call target with >=1 hit.
    # all_handlers was empty; populate from call targets.
    all_handlers = sorted({tgt for _, tgt, _ in call_sites})

handler_info = {}
for h in all_handlers:
    info = disasm_handler(h)
    if info is None:
        continue
    tags = classify(h, info)
    handler_info[h] = {'info': info, 'tags': tags}

# In loose-fallback mode, synthesize an "opcode == stage-index" mapping so the
# downstream counters/MD can summarize behavior without pretending an opcode
# switch exists. We bucket distinct call targets in their first-appearance
# order inside the loop body; "opcode" is really a stage index.
stage_index_of = {}
if LOOSE_FALLBACK:
    seen = []
    for _, tgt, _ in call_sites:
        if tgt not in stage_index_of:
            stage_index_of[tgt] = len(seen)
            seen.append(tgt)
    # Rebuild opcode_handlers / opcode_primary using stage index as "opcode".
    opcode_handlers = defaultdict(lambda: Counter())
    for _, tgt, _ in call_sites:
        opcode_handlers[stage_index_of[tgt]][tgt] += 1
    opcode_primary = {op: ctr.most_common(1)[0][0] for op, ctr in opcode_handlers.items()}

# In strict mode, "opcodes_resolved" is the count of distinct byte-cmp
# values. In loose fallback, we instead report the number of distinct stage
# handlers we classified — we DO NOT inflate opcodes_resolved; it stays 0.
opcodes_resolved_strict = 0 if LOOSE_FALLBACK else len(opcode_handlers)

# Any opcodes whose primary handler's tag-set is empty become UNKNOWN
unknown_opcodes = 0
for op, h in opcode_primary.items():
    if h not in handler_info or not handler_info[h]['tags']:
        unknown_opcodes += 1

# Count per-category opcodes (based on each opcode's primary handler tags)
def op_has_tag(op, tag):
    h = opcode_primary.get(op)
    if h is None or h not in handler_info:
        return False
    return tag in handler_info[h]['tags']

detection_dispatch_opcodes = sum(1 for op in opcode_primary if op_has_tag(op, 'DETECTION_DISPATCH'))
pipe_io_opcodes           = sum(1 for op in opcode_primary if op_has_tag(op, 'PIPE_IO'))
telemetry_opcodes         = sum(1 for op in opcode_primary if op_has_tag(op, 'TELEMETRY'))
status_update_opcodes     = sum(1 for op in opcode_primary if op_has_tag(op, 'STATUS_UPDATE'))
signature_verify_opcodes  = sum(1 for op in opcode_primary if op_has_tag(op, 'SIGNATURE_VERIFY'))
cleanup_opcodes           = sum(1 for op in opcode_primary if op_has_tag(op, 'CLEANUP'))

# Most-fired opcode (by call count)
opcode_fire_counts = {op: sum(ctr.values()) for op, ctr in opcode_handlers.items()}
most_fired_opcode = max(opcode_fire_counts.items(), key=lambda kv: kv[1]) if opcode_fire_counts else (None, 0)

# ---- emit markdown ----------------------------------------------------------
lines = []
lines.append('# svc.exe — main-loop work-item opcode -> handler map (Stage 71)')
lines.append('')
lines.append(f'Loop span **0x{LOOP_START:x}..0x{LOOP_END:x}** (backedge).  ')
lines.append(f'Scanned {len(insns)} instructions; recorded {len(call_sites)} direct/IAT calls.  ')
lines.append(f'Opcode-byte cmp back-window per call: **{CMP_BACKWINDOW} bytes**.  ')
lines.append(f'Detection dispatcher helper VA: **0x{DISPATCHER_VA:x}** (24-event emitter, see Stage 63).  ')
lines.append('')

lines.append('## Methodology')
lines.append('')
lines.append('For every `call <imm>` and `call dword ptr [IAT]` inside the loop body, '
             f'we walked back up to 0x{CMP_BACKWINDOW:x} bytes looking for a byte-sized '
             'compare against a small immediate (`cmp al/bl/cl/dl, imm`, `cmp byte ptr '
             '[reg+0], imm`) — including dword-reg compares whose source was a prior '
             '`movzx reg, byte ptr [X+0]`. The matched immediate is treated as the '
             'opcode value; the following call is its handler. The walkback is cut '
             'off at any intervening `call` to prevent crossing another dispatch.')
lines.append('')

lines.append('## Opcode -> handler map')
lines.append('')
if LOOSE_FALLBACK:
    lines.append('**No strict byte-opcode cmp preceding a call was found in the loop body.**')
    lines.append('')
    lines.append('Root cause: in the actual loop, [rec+0x00] is dereferenced as a DWORD '
                 '(e.g. `004257c7: mov eax, dword ptr [eax]`) — a buffer-pointer field, '
                 'not an 8-bit opcode. Stage 60\'s 48-access count at offset 0x00 was '
                 'counting those DWORD reads, not byte-sized opcode cmps. The main loop '
                 'is therefore not an opcode switch; it is a straight-line per-record '
                 'pipeline where each iteration applies a fixed sequence of ~14 stage '
                 'handlers to one work-item record. We fall back to classifying each '
                 'distinct direct call target in the loop as a "stage handler" '
                 '(stage index = first-appearance order).')
    lines.append('')
    lines.append('| Stage | Call sites | Handler VA | Tags |')
    lines.append('| ----- | ---------- | ---------- | ---- |')
    for op in sorted(opcode_handlers.keys()):
        ctr = opcode_handlers[op]
        primary = ctr.most_common(1)[0][0]
        tags    = ','.join(sorted(handler_info[primary]['tags'])) if primary in handler_info and handler_info[primary]['tags'] else 'UNKNOWN'
        lines.append(f'| {op} | {sum(ctr.values())} | 0x{primary:08x} | {tags} |')
    lines.append('')
else:
    lines.append('| Opcode | Call sites | Primary handler | Tags | Also-called |')
    lines.append('| ------ | ---------- | --------------- | ---- | ----------- |')
    for op in sorted(opcode_handlers.keys()):
        ctr = opcode_handlers[op]
        primary = ctr.most_common(1)[0][0]
        others  = ', '.join(f'0x{t:x}({n})' for t, n in ctr.most_common() if t != primary)
        tags    = ','.join(sorted(handler_info[primary]['tags'])) if primary in handler_info and handler_info[primary]['tags'] else 'UNKNOWN'
        lines.append(f'| 0x{op:02x} | {sum(ctr.values())} | 0x{primary:08x} | {tags} | {others} |')
    lines.append('')

lines.append(f'Distinct {"stage indices" if LOOSE_FALLBACK else "opcode values"}: **{len(opcode_handlers)}**  ')
lines.append(f'Strict byte-opcode cmp hits (opcodes_resolved): **{opcodes_resolved_strict}**  ')
lines.append(f'Distinct handler VAs (across all opcodes): **{len(all_handlers)}**  ')
lines.append(f'Opcodes reaching dispatcher 0x{DISPATCHER_VA:x}: **{detection_dispatch_opcodes}**  ')
lines.append(f'Opcodes doing pipe I/O: **{pipe_io_opcodes}**  ')
lines.append(f'Opcodes doing telemetry: **{telemetry_opcodes}**  ')
lines.append(f'Opcodes with UNKNOWN role: **{unknown_opcodes}**  ')
lines.append(f'Most-fired opcode: **0x{most_fired_opcode[0]:x}** ({most_fired_opcode[1]} call sites)' if most_fired_opcode[0] is not None else '_No opcode fired._')
lines.append('')

lines.append('## Per-handler disasm (first 0x200 B each)')
lines.append('')
for h in sorted(handler_info.keys()):
    info = handler_info[h]['info']
    tags = handler_info[h]['tags'] or {'UNKNOWN'}
    opcodes_owned = [op for op, h2 in opcode_primary.items() if h2 == h]
    hit_total = sum(sum(ctr.values()) for op, ctr in opcode_handlers.items() if h in ctr)
    lines.append(f'### 0x{h:08x} — tags: {",".join(sorted(tags))}')
    lines.append('')
    lines.append(f'- Primary handler for opcodes: {", ".join(f"0x{o:02x}" for o in sorted(opcodes_owned)) or "(none; co-handler only)"}')
    lines.append(f'- Total call-site hits in loop: {hit_total}')
    lines.append('')
    # callees
    direct_tbl = Counter(info['direct_calls'])
    if direct_tbl:
        lines.append('Direct callees from handler window:')
        lines.append('')
        lines.append('| Target | Hits | IAT? |')
        lines.append('| ------ | ---- | ---- |')
        for t, n in direct_tbl.most_common(16):
            ann = tramp_map.get(t) or iat_map.get(t) or ''
            marker = ''
            if t == DISPATCHER_VA: marker = '**DISPATCHER**'
            elif t == 0x495efa:   marker = '**DYN-IMPORT POST**'
            lines.append(f'| 0x{t:08x} | {n} | {ann} {marker} |')
        lines.append('')
    if info['iat_calls']:
        lines.append('IAT callees seen: ' + ', '.join(sorted(set(info['iat_calls']))))
        lines.append('')
    if info['strings']:
        lines.append('String references:')
        lines.append('')
        for v, s in info['strings']:
            lines.append(f'- 0x{v:08x}: `{s}`')
        lines.append('')
    # first ~40 insns excerpt
    lines.append('```asm')
    for ins in info['insns'][:40]:
        lines.append(f'{ins.address:08x}: {ins.mnemonic:8s} {ins.op_str}')
    lines.append('```')
    lines.append('')

lines.append('## Summary tags')
lines.append('')
lines.append(f'- STATUS_UPDATE opcodes:      {status_update_opcodes}')
lines.append(f'- PIPE_IO opcodes:            {pipe_io_opcodes}')
lines.append(f'- DETECTION_DISPATCH opcodes: {detection_dispatch_opcodes}')
lines.append(f'- SIGNATURE_VERIFY opcodes:   {signature_verify_opcodes}')
lines.append(f'- TELEMETRY opcodes:          {telemetry_opcodes}')
lines.append(f'- CLEANUP opcodes:            {cleanup_opcodes}')
lines.append(f'- UNKNOWN opcodes:            {unknown_opcodes}')
lines.append('')

# Cross-check: list every direct target in the loop with its hit count and
# whether we ended up mapping an opcode to it (makes the "unresolved calls"
# visible even when the strict heuristic rejected them).
lines.append('## Cross-check: all direct targets in loop body')
lines.append('')
lines.append('| Target | Hits | Mapped as opcode handler? | Annotation |')
lines.append('| ------ | ---- | ------------------------- | ---------- |')
for t, n in all_call_targets.most_common():
    mapped = 'yes' if t in all_handlers else 'no'
    ann = tramp_map.get(t) or iat_map.get(t) or ''
    extra = ''
    if t == DISPATCHER_VA: extra = ' (24-event dispatcher)'
    lines.append(f'| 0x{t:08x} | {n} | {mapped} | {ann}{extra} |')
lines.append('')

with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

summary = {
    'opcodes_resolved'           : opcodes_resolved_strict,
    'stage_handlers_classified'  : (len(opcode_handlers) if LOOSE_FALLBACK else 0),
    'loose_fallback'             : LOOSE_FALLBACK,
    'opcodes_resolved_or_stages' : len(opcode_handlers),
    'handlers_unique'            : len(all_handlers),
    'detection_dispatch_opcodes' : detection_dispatch_opcodes,
    'pipe_io_opcodes'            : pipe_io_opcodes,
    'telemetry_opcodes'          : telemetry_opcodes,
    'unknown_opcodes'            : unknown_opcodes,
    'most_fired_opcode'          : f'0x{most_fired_opcode[0]:x}' if most_fired_opcode[0] is not None else None,
    'most_fired_opcode_count'    : most_fired_opcode[1],
    'status_update_opcodes'      : status_update_opcodes,
    'signature_verify_opcodes'   : signature_verify_opcodes,
    'cleanup_opcodes'            : cleanup_opcodes,
    'total_call_sites_in_loop'   : len(call_sites),
    'opcode_primary'             : {f'0x{op:02x}': f'0x{h:08x}' for op, h in opcode_primary.items()},
}
print(json.dumps(summary, indent=2))
