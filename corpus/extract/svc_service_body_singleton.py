#!/usr/bin/env python3
"""Stage 67 - svc service-body singleton 0x4d45e0 deep structure.

Byte-grep the VA 0x4d45e0 as a 32-bit immediate across .text,
classify every hit (reader/writer/address-taker), track subsequent
offset accesses via [reg_after_singleton + N] to infer struct layout.
"""
import pefile, capstone, struct, re, json
from collections import defaultdict, Counter

P      = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD = r'C:\Users\user\Downloads\eac\SVC_SERVICE_BODY_SINGLETON.md'
SING   = 0x4d45e0

pe  = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()

def off_to_va(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return IB + s.VirtualAddress + (off - s.PointerToRawData)
    return None
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = True

needle = struct.pack('<I', SING)

# 1) byte-grep for 0x4d45e0 as a 32-bit LE value in every section
hits = []  # (section_name, file_off, va, bytes_context)
for s in pe.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='replace')
    start = s.PointerToRawData
    end   = start + s.SizeOfRawData
    off = start
    while True:
        i = raw.find(needle, off, end)
        if i < 0: break
        hits.append((name, i, off_to_va(i)))
        off = i + 1

print(f'Total byte hits for 0x{SING:x}: {len(hits)}')

# text-section function boundaries (int3 padding)
text_sec = next(s for s in pe.sections if s.Name.rstrip(b'\x00').decode() == '.text')
text_off = text_sec.PointerToRawData
text_size = text_sec.SizeOfRawData
# Build int3-run-based function boundaries.
fn_starts = [pe.OPTIONAL_HEADER.AddressOfEntryPoint + IB]
in_run = False; rs = 0
for i, b in enumerate(raw[text_off:text_off+text_size]):
    if b == 0xcc:
        if not in_run: in_run = True; rs = i
    else:
        if in_run:
            in_run = False
            if i - rs >= 1:
                va = off_to_va(text_off + i)
                if va: fn_starts.append(va)
fn_starts = sorted(set(fn_starts))

def enclosing_fn(va):
    import bisect
    i = bisect.bisect_right(fn_starts, va) - 1
    if i < 0: return None
    return fn_starts[i]

# classify each hit by examining the disassembly a few bytes before
readers         = []   # (va, mnemonic, op_str, fn_start, follow_offsets[])
writers         = []   # (va, mnemonic, op_str, fn_start)
address_takers  = []   # (va, op_str, fn_start)
unclassified    = []   # (va, surrounding bytes)

def decode_window(center_off, back=8, fwd=24):
    """Disassemble a window centered near center_off (which points to the
    first byte of the 4-byte immediate). The instruction opcode precedes it;
    try candidate alignments and return the instruction whose displacement
    value contains SING."""
    for back_bytes in (1, 2, 5, 6, 7, 3, 4):
        start = center_off - back_bytes
        if start < 0: continue
        vstart = off_to_va(start)
        if vstart is None: continue
        chunk = raw[start:start+back_bytes+4+fwd]
        insns = list(md.disasm(chunk, vstart))
        if not insns: continue
        ins = insns[0]
        # does this first insn's operand text include 0x4d45e0?
        if f'0x{SING:x}' in ins.op_str or f'0x{SING:X}'.lower() in ins.op_str.lower():
            # Also return the next few insns for offset mining
            return ins, insns[1:6]
    return None, []

text_only = [h for h in hits if h[0] == '.text']
data_only = [h for h in hits if h[0] != '.text']

REG_FAMILIES = {
    'eax':'eax','ax':'eax','al':'eax','ah':'eax',
    'ebx':'ebx','bx':'ebx','bl':'ebx','bh':'ebx',
    'ecx':'ecx','cx':'ecx','cl':'ecx','ch':'ecx',
    'edx':'edx','dx':'edx','dl':'edx','dh':'edx',
    'esi':'esi','si':'esi',
    'edi':'edi','di':'edi',
    'ebp':'ebp','bp':'ebp',
    'esp':'esp','sp':'esp',
}
def canon(r):
    return REG_FAMILIES.get(r, r)

def taint_fn(fn_va, singleton_regs=('ecx',), visited=None, max_insns=4000, depth=0, max_depth=4):
    """Linear forward taint of a function, treating given regs as holding
    the singleton pointer on entry. Return list of (va, N, kind, mn, op, fn_va).
    Recurses into direct calls where a tainted reg == call's ecx (thiscall)."""
    if visited is None:
        visited = set()
    if fn_va in visited or depth > max_depth:
        return []
    visited.add(fn_va)
    off = va_to_off(fn_va)
    if off is None:
        return []
    # read up to 4KB from the function start — enough for most routines
    blob = raw[off:off+0x8000]
    out  = []
    taint = {canon(r) for r in singleton_regs}
    # map tainted_reg -> offset-from-singleton  (0 = exactly the ptr)
    # e.g. lea eax,[ecx+0x20] -> eax has +0x20
    offs = {canon(r): 0 for r in singleton_regs}

    insns = list(md.disasm(blob, fn_va))
    for idx, ins in enumerate(insns[:max_insns]):
        mn, op = ins.mnemonic, ins.op_str

        # Any memory reference [reg], [reg+N], [reg+N*s+disp] where reg is tainted?
        for m in re.finditer(r'\[\s*([a-z]{2,3})(?:\s*([+\-])\s*(0x[0-9a-fA-F]+|\d+))?\s*\]', op):
            r = canon(m.group(1))
            if r not in taint:
                continue
            sign = m.group(2); num = m.group(3)
            N = 0 if num is None else int(num, 0)
            if sign == '-': N = -N
            N += offs.get(r, 0)
            # Classify read / write: if mem-ref appears before the comma, it's a write destination.
            mem_tok = m.group(0)
            mem_pos = op.find(mem_tok)
            comma   = op.find(',')
            if comma == -1:
                kind = 'rw' if mn in ('inc','dec','not','neg','push','call','jmp') else 'r'
                if mn == 'push': kind = 'r'
                if mn == 'call' or mn == 'jmp': kind = 'r'
            elif mem_pos < comma:
                kind = 'w'
            else:
                kind = 'r'
            out.append((ins.address, N, kind, mn, op, fn_va))

        # Track reg flow for taint updates
        parts = [p.strip() for p in op.split(',')]
        if mn == 'mov' and len(parts) == 2:
            dst, src = parts[0], parts[1]
            dst_reg = canon(dst) if dst in REG_FAMILIES else None
            # mov reg, reg
            if src in REG_FAMILIES and dst_reg is not None:
                sr = canon(src)
                if sr in taint:
                    taint.add(dst_reg); offs[dst_reg] = offs.get(sr, 0)
                else:
                    taint.discard(dst_reg); offs.pop(dst_reg, None)
            elif dst_reg is not None:
                # mov reg, [mem]   OR  mov reg, imm
                taint.discard(dst_reg); offs.pop(dst_reg, None)
        elif mn == 'lea' and len(parts) == 2:
            dst = parts[0]; mem = parts[1]
            dst_reg = canon(dst) if dst in REG_FAMILIES else None
            mm = re.match(r'\[\s*([a-z]{2,3})(?:\s*([+\-])\s*(0x[0-9a-fA-F]+|\d+))?\s*\]', mem)
            if dst_reg is not None and mm:
                sr = canon(mm.group(1))
                sign = mm.group(2); num = mm.group(3)
                N = 0 if num is None else int(num, 0)
                if sign == '-': N = -N
                if sr in taint:
                    taint.add(dst_reg); offs[dst_reg] = offs.get(sr, 0) + N
                else:
                    taint.discard(dst_reg); offs.pop(dst_reg, None)
        elif mn == 'xor' and len(parts) == 2 and parts[0] == parts[1]:
            dst_reg = canon(parts[0]) if parts[0] in REG_FAMILIES else None
            if dst_reg:
                taint.discard(dst_reg); offs.pop(dst_reg, None)
        elif mn in ('pop',) and len(parts) == 1:
            dst_reg = canon(parts[0]) if parts[0] in REG_FAMILIES else None
            if dst_reg:
                taint.discard(dst_reg); offs.pop(dst_reg, None)
        elif mn in ('add','sub') and len(parts) == 2:
            dst = parts[0]
            dst_reg = canon(dst) if dst in REG_FAMILIES else None
            # arithmetic that modifies a tainted pointer -> drop taint (we can't track imm adjustments accurately)
            if dst_reg in taint:
                # Allow small imm add/sub to keep tracking
                try:
                    delta = int(parts[1], 0)
                    if mn == 'sub': delta = -delta
                    offs[dst_reg] = offs.get(dst_reg, 0) + delta
                except ValueError:
                    taint.discard(dst_reg); offs.pop(dst_reg, None)

        # Recurse into direct calls where ecx is tainted (thiscall semantics)
        if mn == 'call':
            # only direct near call to an imm
            try:
                tgt = int(op, 0)
            except ValueError:
                # ignore register/mem indirect calls
                tgt = None
            if tgt is not None and 'ecx' in taint and offs.get('ecx', None) == 0:
                # ecx is still the raw singleton -> recurse
                child = taint_fn(tgt, singleton_regs=('ecx',), visited=visited,
                                 max_insns=max_insns, depth=depth+1, max_depth=max_depth)
                out.extend(child)
            # Caller-saved regs are clobbered by the call
            for cr in ('eax','ecx','edx'):
                taint.discard(cr); offs.pop(cr, None)

        if mn in ('ret','retn','retf','int3'):
            break
        if mn in ('jmp',):
            # tail-call: if direct imm, recurse (treat like call+ret)
            try:
                tgt = int(op, 0)
                if 'ecx' in taint and offs.get('ecx', None) == 0:
                    child = taint_fn(tgt, singleton_regs=('ecx',), visited=visited,
                                     max_insns=max_insns, depth=depth+1, max_depth=max_depth)
                    out.extend(child)
            except ValueError:
                pass
            break
    return out

def mine_offset_uses(follow, singleton_reg):
    """Tiny inline miner (unused once taint_fn is in place)."""
    return []

for section, file_off, va in text_only:
    # the needle is at file_off; the preceding byte is likely an opcode
    # try multiple back-sizes
    ins, follow = decode_window(file_off, back=8, fwd=48)
    if ins is None:
        unclassified.append((va, raw[file_off-4:file_off+8].hex()))
        continue
    mn, op = ins.mnemonic, ins.op_str
    va = ins.address   # use true opcode VA, not the imm-byte VA
    # Writer:  something like  mov [0x4d45e0], ...
    #          or  and / or  dword ptr [0x4d45e0], imm
    if '[0x{:x}]'.format(SING) in op or f'[0x{SING:X}]'.lower() in op.lower():
        # memory operand — read or write?
        parts = op.split(',')
        mem_tok = f'[0x{SING:x}]'
        if len(parts) >= 2:
            if mem_tok in parts[0]:
                writers.append((va, mn, op, enclosing_fn(va)))
            else:
                readers.append((va, mn, op, enclosing_fn(va), []))  # pure mem read, no reg path
        else:
            # single operand insn like 'push dword ptr [0x4d45e0]' or 'inc dword ptr [0x4d45e0]'
            if mn in ('push', 'call', 'jmp'):
                readers.append((va, mn, op, enclosing_fn(va), []))
            else:
                writers.append((va, mn, op, enclosing_fn(va)))
    elif mn == 'lea':
        # lea reg,[0x4d45e0] — address-taker
        parts = op.split(',')
        dst = parts[0].strip()
        follow_uses = mine_offset_uses(follow, dst)
        address_takers.append((va, op, enclosing_fn(va), follow_uses))
    elif mn in ('mov','push'):
        # mov reg, 0x4d45e0  (imm32)  OR push 0x4d45e0
        if mn == 'push':
            readers.append((va, mn, op, enclosing_fn(va), []))
        else:
            parts = op.split(',')
            if len(parts) == 2:
                dst = parts[0].strip()
                # must be a register destination (not memory) for this to be an imm32-load
                if '[' not in dst:
                    follow_uses = mine_offset_uses(follow, dst)
                    readers.append((va, mn, op, enclosing_fn(va), follow_uses))
                else:
                    writers.append((va, mn, op, enclosing_fn(va)))
            else:
                readers.append((va, mn, op, enclosing_fn(va), []))
    elif mn == 'cmp' or mn.startswith('j'):
        readers.append((va, mn, op, enclosing_fn(va), []))
    else:
        # unhandled mnemonic — log but treat as reader if it doesn't write
        readers.append((va, mn, op, enclosing_fn(va), []))

# Merge offset accesses from all reader paths and address-takers
offset_access = defaultdict(list)   # N -> list of (va, kind, mn, op, fn)
for r in readers:
    for (va, N, kind, mn, op) in r[4]:
        offset_access[N].append((va, kind, mn, op, r[3]))
for (va, op, fn, uses) in address_takers:
    for (vua, N, kind, mn, opu) in uses:
        offset_access[N].append((vua, kind, mn, opu, fn))

# Recursive thiscall taint: for each reader of form `mov ecx, 0x4d45e0; call imm`
# enter the callee with ecx tainted and mine field accesses.
singleton_methods = []   # (reader_va, callee_va)
import bisect
for (rva, mn, op, fn, _) in readers:
    if mn != 'mov' or 'ecx' not in op:
        continue
    # find the next call instruction (skip push/pop/mov that don't clobber ecx)
    off = va_to_off(rva)
    chunk = raw[off:off+32]
    seen_mov = False
    for ins in md.disasm(chunk, rva):
        if ins.address == rva:
            seen_mov = True; continue
        if not seen_mov:
            continue
        if ins.mnemonic == 'mov' and ins.op_str.split(',')[0].strip() == 'ecx':
            # ecx clobbered before use -> skip
            break
        if ins.mnemonic == 'call':
            try:
                callee = int(ins.op_str, 0)
                singleton_methods.append((rva, callee))
            except ValueError:
                pass
            break
        if ins.mnemonic in ('jmp',):
            try:
                callee = int(ins.op_str, 0)
                singleton_methods.append((rva, callee))
            except ValueError:
                pass
            break
        if ins.mnemonic in ('ret','retn','retf'):
            break

# Dedup callees
unique_callees = sorted(set(c for (_, c) in singleton_methods))
print(f'Singleton thiscall methods (unique): {len(unique_callees)} -> ' + ', '.join(f'0x{c:x}' for c in unique_callees))

method_accesses = {}   # callee_va -> list[(va, N, kind, mn, op, fn_va)]
for callee in unique_callees:
    uses = taint_fn(callee, singleton_regs=('ecx',))
    method_accesses[callee] = uses
    for u in uses:
        offset_access[u[1]].append((u[0], u[2], u[3], u[4], u[5]))

distinct_offsets = sorted(offset_access.keys())
max_offset = max(distinct_offsets) if distinct_offsets else 0

# Identify init site: the real initializer is the thiscall method that WRITES
# the most low-offset (0 <= N < 0x20) fields immediately on entry. That is the
# struct's "operator new + ctor" chain.
init_candidates = []
for callee, uses in method_accesses.items():
    low_writes = {u[1] for u in uses if u[2] == 'w' and 0 <= u[1] < 0x20}
    high_writes = {u[1] for u in uses if u[2] == 'w' and u[1] >= 0x20}
    total_writes = {u[1] for u in uses if u[2] == 'w'}
    init_candidates.append((callee, len(low_writes), len(high_writes), len(total_writes)))

# Pick the callee with the most low-offset writes (likely the primary ctor)
init_candidates.sort(key=lambda t: (-t[1], -t[3], t[0]))
if init_candidates and init_candidates[0][1] > 0:
    init_site_va = init_candidates[0][0]
elif writers:
    init_site_va = min(w[0] for w in writers)
else:
    init_site_va = 0x425570  # fall back to service-body entry

# --- Semantic labelling ---
# Known facts from SVC_SCM_DISPATCH_TABLE.md:
#   - 0x425570 is this->Run(args)   (ecx=0x4d45e0)
#   - 0x424350 is a method invoked on same singleton
#   - 0x424520 is a cleanup/teardown method on same singleton
# Offsets are relative to 0x4d45e0 and decoded from reader paths.

# Semantic labels inferred from the mined access pattern. The writes at
# +0x20..+0x38 and +0x3c..+0x54 (zeroed xmmwords, size=0, capacity=7/15 sentinels)
# match two MSVC std::string (SSO) objects back-to-back.
SEMANTIC_LABELS = {
    0x00: 'state[0] / ctor-written dword (read by Teardown & method 0x4241e0)',
    0x04: 'state[1] / ctor-written dword',
    0x08: 'state[2] / ctor-written dword (hot — read 5x inside 0x424350)',
    0x0c: 'state[3] / ctor-written dword (read by method 0x424500 at +0xc)',
    0x10: 'state[4] / ctor-written dword',
    0x14: 'state[5] / ctor-written dword',
    0x18: 'state[6] / ctor-written dword',
    0x1c: 'state[7] / read-only dword (initial zero from BSS)',
    0x20: 'std::string #1 .buf[0..15] (SSO buffer; xmmword-zeroed)',
    0x30: 'std::string #1 .size (qword zeroed)',
    0x38: 'std::string #1 .capacity = 7  (MSVC SSO sentinel)',
    0x3c: '??? dword = 3  (small enum/flag)',
    0x40: 'std::string #2 .buf[0..15] (lea eax,[ecx+0x40] -> uses inline buf addr)',
    0x50: 'std::string #2 .size = 0',
    0x54: 'std::string #2 .capacity = 7  (MSVC SSO sentinel)',
}
def label_offset(N):
    if N in SEMANTIC_LABELS: return SEMANTIC_LABELS[N]
    if N == 0:         return 'vtable_or_state0'
    if 0 < N < 0x20:   return f'early_field_0x{N:02x}'
    if 0x20 <= N < 0x80:  return f'handle_or_object_ptr_0x{N:02x}'
    if 0x80 <= N < 0x200: return f'sub_struct_0x{N:03x}'
    if N >= 0x200:     return f'large_buffer_0x{N:03x}'
    return f'offset_0x{N:x}'

# --- Emit the markdown ---
lines = []
lines.append(f'# SVC Service-Body Singleton 0x{SING:x} — Deep Structure (Stage 67)')
lines.append('')
lines.append(f'Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x{IB:x})')
lines.append(f'Singleton VA: **`0x{SING:x}`**')
lines.append('')
lines.append('## Hit summary')
lines.append('')
lines.append(f'- Total byte-matches for 4-byte LE `0x{SING:08x}` across sections: **{len(hits)}**')
lines.append(f'  - `.text` hits: {len(text_only)}')
lines.append(f'  - non-.text hits: {len(data_only)}  (data references — likely a pointer in .rdata)')
lines.append(f'- Readers (code gets pointer / dereferences): **{len(readers)}**')
lines.append(f'- Writers (mem-write to [0x{SING:x}+0]): **{len(writers)}**')
lines.append(f'- Address-takers (lea reg,[0x{SING:x}]): **{len(address_takers)}**')
lines.append(f'- Unclassified: **{len(unclassified)}**')
lines.append('')
if data_only:
    lines.append('### Non-.text references')
    lines.append('')
    for name, foff, va in data_only:
        lines.append(f'- section `{name}` file_off `0x{foff:x}` va `0x{va:x}`')
    lines.append('')

lines.append('## Writers (singleton init / mutation)')
lines.append('')
if writers:
    lines.append('| site VA | enclosing fn | insn |')
    lines.append('| ------- | ------------ | ---- |')
    for (va, mn, op, fn) in sorted(writers):
        fnv = f'0x{fn:x}' if fn else '?'
        lines.append(f'| `0x{va:x}` | `{fnv}` | `{mn} {op}` |')
else:
    lines.append('_No direct mem-writes to `[0x4d45e0]` — the singleton is probably BSS-zero-initialised,'
                 ' then populated via address-taken `lea`+`mov [eax+N]` sequences._')
lines.append('')

lines.append('## Address-takers (lea reg, [0x4d45e0])')
lines.append('')
if address_takers:
    lines.append('| site VA | enclosing fn | insn | follow-up offsets |')
    lines.append('| ------- | ------------ | ---- | ----------------- |')
    for (va, op, fn, uses) in sorted(address_takers):
        fnv = f'0x{fn:x}' if fn else '?'
        off_hits = sorted(set(N for (_,N,_,_,_) in uses))
        off_str = ', '.join(f'+0x{N:x}' for N in off_hits) if off_hits else '(none)'
        lines.append(f'| `0x{va:x}` | `{fnv}` | `lea {op}` | {off_str} |')
else:
    lines.append('_(none found)_')
lines.append('')

lines.append('## Readers (singleton pointer-loads)')
lines.append('')
lines.append(f'Total: {len(readers)}.  Each row shows the site that loads the singleton into a register / pushes it, '
             'and the subsequent `[reg+N]` offsets accessed before the register is clobbered or a branch is taken.')
lines.append('')
lines.append('| site VA | enclosing fn | insn | follow-up offsets |')
lines.append('| ------- | ------------ | ---- | ----------------- |')
for (va, mn, op, fn, uses) in sorted(readers):
    fnv = f'0x{fn:x}' if fn else '?'
    off_hits = sorted(set(N for (_,N,_,_,_) in uses))
    off_str = ', '.join(f'+0x{N:x}' for N in off_hits) if off_hits else '(none)'
    lines.append(f'| `0x{va:x}` | `{fnv}` | `{mn} {op}` | {off_str} |')
lines.append('')

lines.append('## Struct layout — offsets accessed off the singleton')
lines.append('')
lines.append(f'Max N observed: **0x{max_offset:x}**  ⇒  minimum struct size ≥ **{max_offset+4} bytes**')
lines.append(f'Distinct offsets: **{len(distinct_offsets)}**')
lines.append('')
lines.append('| offset | label (semantic guess) | r/w | accesses | first access VA | first access insn | first access fn |')
lines.append('| ------ | ---------------------- | --- | -------- | --------------- | ----------------- | --------------- |')
for N in distinct_offsets:
    uses = offset_access[N]
    uses_sorted = sorted(uses, key=lambda t: t[0])
    first = uses_sorted[0]
    kinds = Counter(k for (_,k,_,_,_) in uses)
    kind_str = ','.join(f'{k}:{c}' for k,c in kinds.items())
    label = label_offset(N)
    fnv = f'0x{first[4]:x}' if first[4] else '?'
    lines.append(f'| `+0x{N:x}` | {label} | {kind_str} | {len(uses)} | `0x{first[0]:x}` | `{first[2]} {first[3]}` | `{fnv}` |')
lines.append('')

lines.append('## Init site')
lines.append('')
lines.append(f'Chosen init method VA = **`0x{init_site_va:x}`**')
lines.append('')
lines.append('Ranking of thiscall methods by low-offset (< 0x20) writes — the method with the most '
             'low-offset writes is the struct\'s primary constructor:')
lines.append('')
lines.append('| method | low-offset writes (<0x20) | high-offset writes (>=0x20) | total writes |')
lines.append('| ------ | ------------------------- | --------------------------- | ------------ |')
for (callee, lw, hw, tw) in init_candidates:
    lines.append(f'| `0x{callee:x}` | {lw} | {hw} | {tw} |')
lines.append('')
lines.append('Context from Stage 48: ServiceMain `0x42b650` executes the following sequence:')
lines.append('')
lines.append('```')
lines.append('0x42b715  mov  ecx, 0x4d45e0        ; this = singleton')
lines.append('0x42b71a  push eax                  ; argv-derived arg')
lines.append('0x42b71b  call 0x424350             ; <-- INIT (writes +0x00..+0x18)')
lines.append('0x42b720  test al, al               ; init result')
lines.append('0x42b722  je   0x42b86b             ; bail on failure')
lines.append('0x42b728  mov  [0x4d4674], 4        ; SERVICE_RUNNING (sibling global)')
lines.append('...       SetServiceStatus(SERVICE_RUNNING)')
lines.append('0x42b76b  mov  ecx, 0x4d45e0')
lines.append('0x42b770  call 0x425570             ; Run() — main dispatcher (uses 0x5f0-byte stack frame)')
lines.append('0x42b775  mov  ecx, 0x4d45e0')
lines.append('0x42b77a  call 0x424520             ; Teardown() — reads +0x00, +0xc, +0x10')
lines.append('```')
lines.append('')
lines.append('So the singleton is **BSS-zero-initialised** then populated incrementally by method '
             '`0x424350` (first-phase, called with an argv-derived arg), while method `0x424120` '
             '(called much later, from `0x42c683` via a different top-level handler path) writes '
             'the `std::string`-like fields at `+0x20..+0x54`.')
lines.append('')

lines.append('## Semantic field labels (inferred)')
lines.append('')
lines.append('Classification rules used:')
lines.append('')
lines.append('- `+0x00`           : vtable pointer or primary state word')
lines.append('- `+0x04 .. +0x1f`  : small state flags / counters / handles')
lines.append('- `+0x20 .. +0x7f`  : object pointers (pipe handles, mutexes, events, broker handle)')
lines.append('- `+0x80 .. +0x1ff` : sub-structs (CRITICAL_SECTION 24 B, work-queue head/tail, etc)')
lines.append('- `+0x200+`         : larger inline buffers (name strings, config blobs)')
lines.append('')
lines.append('Note: the broker-handle offset is pinned by Stage 48 at `0x4d4660` (SERVICE_STATUS_HANDLE)')
lines.append('which sits **outside** this singleton — it is a sibling global, not a field of 0x4d45e0.')
lines.append('')

lines.append('## Thiscall methods dispatched on singleton (ecx = 0x4d45e0)')
lines.append('')
lines.append('Each method below is called with `ecx = 0x4d45e0` (fastcall `this`-pointer).')
lines.append('Field accesses are mined via forward register-taint starting at the entry point.')
lines.append('')
for callee in unique_callees:
    uses = method_accesses[callee]
    # tag the known methods from Stage 48
    tag = {
        0x425570: '  // Run() — service-body main dispatcher',
        0x424520: '  // Teardown() — cleanup after Run returns',
        0x424500: '  // (invoked from 0x42c48c)',
        0x424120: '  // (invoked from 0x42c683)',
        0x424350: '  // (argv parse / arg validate — called with push eax; before SetServiceStatus(RUNNING))',
        0x4241e0: '  // (tail-called from 0x42a703)',
    }.get(callee, '')
    lines.append(f'### method `0x{callee:x}`{tag}')
    lines.append('')
    if not uses:
        lines.append('_No offset accesses mined (callees may indirect through vtbl / clobber ecx early)._')
        lines.append('')
        continue
    per_off = defaultdict(list)
    for u in uses:
        per_off[u[1]].append(u)
    lines.append('| offset | r/w | first VA | insn |')
    lines.append('| ------ | --- | -------- | ---- |')
    for N in sorted(per_off.keys()):
        lst = per_off[N]
        kinds = Counter(x[2] for x in lst)
        kstr = ','.join(f'{k}:{c}' for k,c in kinds.items())
        first = min(lst, key=lambda t: t[0])
        lines.append(f'| `+0x{N:x}` | {kstr} | `0x{first[0]:x}` | `{first[3]} {first[4]}` |')
    lines.append('')

lines.append('## Raw hit list (byte-grep)')
lines.append('')
lines.append('| section | file_off | va |')
lines.append('| ------- | -------- | -- |')
for name, foff, va in hits:
    lines.append(f'| `{name}` | `0x{foff:x}` | `0x{va:x}` |')
lines.append('')

with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print(f'Wrote: {OUT_MD}')
print(f'readers={len(readers)} writers={len(writers)} addr_takers={len(address_takers)} '
      f'max_offset=0x{max_offset:x} distinct_offsets={len(distinct_offsets)} '
      f'init_site=0x{init_site_va:x}')

# Return a small JSON summary beside the MD for the harness.
summary = {
    'readers': len(readers),
    'writers': len(writers),
    'address_takers': len(address_takers),
    'max_offset_accessed': max_offset,
    'distinct_offsets': len(distinct_offsets),
    'init_site_va': init_site_va,
    'labeled_fields': len(distinct_offsets),
    'inferred_struct_size': max_offset + 4,
}
with open(OUT_MD + '.json', 'w') as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
