#!/usr/bin/env python3
"""Stage 60 — svc main anti-cheat loop work-item record reverse.

Disasm span 0x4257a0 .. 0x4276b0 of EasyAntiCheat_EOS.exe (I386), identify
0x24-byte work-item record field accesses, producer/consumer sites, and
the opcode switch table (type byte at [rec+0x00]).
"""
import pefile, capstone, re, json, os
from collections import Counter, defaultdict

EXE = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD = r'C:\Users\user\Downloads\eac\SVC_WORKITEM_FORMAT.md'
LOOP_HEADER = 0x4257a0
LOOP_BACKEDGE = 0x4276b0
# scan a bit past the backedge jmp to capture its actual bytes
SCAN_END = 0x4276e0

pe = pefile.PE(EXE)
IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(EXE, 'rb').read()

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

# IAT map + trampoline map for annotation
iat_map = {}
pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    for imp in entry.imports:
        nm = imp.name.decode() if imp.name else f'Ord{imp.ordinal}'
        iat_map[imp.address] = f'{entry.dll.decode()}!{nm}'
tramp_map = {}
for m in re.finditer(b'\xff\x25', raw):
    off = m.start()
    if off + 6 > len(raw): continue
    iat_addr = int.from_bytes(raw[off+2:off+6], 'little')
    if iat_addr in iat_map:
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                tramp_va = IB + s.VirtualAddress + (off - s.PointerToRawData)
                tramp_map[tramp_va] = iat_map[iat_addr]
                break

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = True

start_off = va_to_off(LOOP_HEADER)
end_off = va_to_off(SCAN_END)
body = raw[start_off:end_off]

insns = list(md.disasm(body, LOOP_HEADER))
loop_body_insns = sum(1 for ins in insns if ins.address < LOOP_BACKEDGE + 10)

# --------------------------------------------------------------
# Track the "work-item pointer" register. From prior context
# (SVC_SCM_DISPATCH_TABLE.md):
#   0x425784  mov eax, [esi+0xac]   ; head
#   0x42578a  mov ecx, [esi+0xb0]   ; tail
#   0x425790  mov [esi+0x118], ecx
#   0x425796  jmp 0x4257b9           ; initial entry
#   0x4257a0  add eax, 0x24          ; backedge iterator increment
#   0x4257a3  mov edx, eax
#   0x4257a5  mov ecx, edi
#   0x4257a7  mov [esp+4], edx       ; pass record ptr as arg
# So the work-item iterator rides in EAX across the loop; sub-functions
# receive it via [esp+4]. We record raw [esi+NNN] offsets AND whenever a
# record pointer is clearly used: [esp+4]-type pass or local register copies
# after `add eax, 0x24`.
# --------------------------------------------------------------

workitem_offsets = defaultdict(list)       # off -> list of (va, insn)
esi_field_access = Counter()                # svc state offsets off esi
call_sites = []                             # (va, target, annotation)
switch_candidate_cmps = []                  # cmp/sub on low-byte against const
producer_sites = []
consumer_sites = []

# Work-item pointer registers to track. Initially eax loads from [esi+0xac]
# just before loop, but we'll also treat edx (set from eax at 4257a3), the
# arg at [esp+4], and any register loaded from [esp+4] inside call targets
# as "work-item ptr aliases" during the main loop body.
WI_REG_INITIAL = {'eax', 'edx'}

# Walk instructions:
wi_regs = set(WI_REG_INITIAL)
wi_mem_slot = '[esp + 4]'   # the record ptr the loop stores for args
last_record_load = None

for ins in insns:
    if ins.address >= SCAN_END:
        break
    op = ins.op_str

    # Track copies between registers for wi regs
    if ins.mnemonic == 'mov' and ',' in op:
        dst, src = [x.strip() for x in op.split(',', 1)]
        if src in wi_regs and re.fullmatch(r'e[abcds][xip]', dst):
            wi_regs.add(dst)
        # mov [esp+4], <wi_reg>  => passing record ptr
        if 'esp' in dst and src in wi_regs:
            last_record_load = ins.address

    # Reset wi_regs tracking on wholly-different loads
    # (keep eax always after add eax, 0x24 since loop re-anchors)
    if ins.address == LOOP_HEADER:
        wi_regs = {'eax', 'edx'}

    # Identify [reg+0xNN] record field access where reg is in wi_regs,
    # NN in [0..0x20]
    # Patterns:  dword ptr [eax], dword ptr [eax + 4], [eax + 0x20] etc.
    for m in re.finditer(
            r'(?:byte|word|dword|qword)?\s*ptr?\s*\[\s*(e[abcds][xip])(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\s*\]',
            op):
        reg = m.group(1)
        off = int(m.group(2), 0) if m.group(2) else 0
        if reg in wi_regs and 0 <= off <= 0x20:
            workitem_offsets[off].append((ins.address, ins.mnemonic, op))

    # esi (this) field accesses
    for m in re.finditer(r'\[\s*esi(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\s*\]', op):
        off = int(m.group(1), 0) if m.group(1) else 0
        esi_field_access[off] += 1

    # Call targets
    if ins.mnemonic == 'call':
        if op.startswith('0x'):
            try:
                tgt = int(op, 16)
                ann = tramp_map.get(tgt, '')
                call_sites.append((ins.address, tgt, ann))
            except ValueError:
                pass
        elif op.startswith('dword ptr [0x'):
            m2 = re.search(r'0x[0-9a-fA-F]+', op)
            if m2:
                iat_t = int(m2.group(), 16)
                call_sites.append((ins.address, iat_t, iat_map.get(iat_t, '')))

    # cmp / sub on a byte loaded from [wi_reg+0] — opcode switch candidate
    if ins.mnemonic in ('cmp', 'sub') and ',' in op:
        a, b = [x.strip() for x in op.split(',', 1)]
        # Detect cmp AL, imm or cmp byte ptr [reg], imm — only count ones
        # near a recent load of [wi_reg+0]
        if re.fullmatch(r'0x[0-9a-fA-F]+|\d+', b):
            val = int(b, 0)
            if 0 <= val < 0x100:
                switch_candidate_cmps.append((ins.address, ins.mnemonic, a, val))

# ------ producer sites: find [queue_ptr+N] stores adjacent (same esi.0xac/0xb0 head/tail) ------
# In this loop we look only for stores into a record held in a wi_reg
for off, accesses in workitem_offsets.items():
    for (va, mnem, opstr) in accesses:
        # a mov store with a wi_reg on the left-hand side indicates producer-like write
        if mnem == 'mov':
            m = re.match(r'(.*),(.*)', opstr)
            if m:
                lhs = m.group(1).strip()
                if 'ptr' in lhs and any(r in lhs for r in ('eax', 'edx', 'ecx', 'ebx', 'edi', 'esi')):
                    # a write to a record slot ->producer-ish
                    producer_sites.append((va, off, opstr))

# Consumer sites: reads from record slots inside the main loop body
for off, accesses in workitem_offsets.items():
    for (va, mnem, opstr) in accesses:
        if mnem == 'mov':
            m = re.match(r'(.*),(.*)', opstr)
            if m:
                rhs = m.group(2).strip()
                if 'ptr' in rhs:
                    consumer_sites.append((va, off, opstr))

# ---- opcode switch: find jump table or chain of cmp byte ptr [wi]/al, imm ; je 0xTARGET ----
# Build the comparator chain + branch target pairs
opcode_targets = []
prev = None
for i, ins in enumerate(insns):
    if ins.address >= SCAN_END: break
    if ins.mnemonic in ('cmp', 'sub') and ',' in ins.op_str:
        a, b = [x.strip() for x in ins.op_str.split(',', 1)]
        if re.fullmatch(r'0x[0-9a-fA-F]+|\d+', b):
            val = int(b, 0)
            # look ahead for next je / jne / jcc with a direct target
            for j in range(i+1, min(i+4, len(insns))):
                nxt = insns[j]
                if nxt.mnemonic in ('je', 'jne', 'jz', 'jnz', 'ja', 'jb', 'jae', 'jbe', 'jg', 'jl', 'jge', 'jle'):
                    if nxt.op_str.startswith('0x'):
                        try:
                            tgt = int(nxt.op_str, 16)
                            opcode_targets.append((ins.address, a, val, nxt.mnemonic, tgt))
                        except ValueError:
                            pass
                    break
                if nxt.mnemonic in ('cmp', 'sub', 'test'):  # chain broke
                    break

# Also look for indirect jump via table:  jmp dword ptr [REG*4 + TABLE] / jmp [TABLE+reg*4]
jump_tables = []
for ins in insns:
    if ins.address >= SCAN_END: break
    if ins.mnemonic == 'jmp' and 'dword ptr' in ins.op_str and '*4' in ins.op_str:
        jump_tables.append((ins.address, ins.op_str))

# Try parsing jump table target: look for `jmp dword ptr [EREG*4 + 0xTABLE]`
# then read 4-byte entries at TABLE.
parsed_jumptables = []
for va, op in jump_tables:
    m = re.search(r'0x([0-9a-fA-F]+)\s*\]', op)
    if m:
        table_va = int(m.group(1), 16)
        table_off = va_to_off(table_va)
        if table_off is not None:
            # read up to 64 entries, stop when pointer leaves executable ranges
            entries = []
            for k in range(64):
                ptr = int.from_bytes(raw[table_off + 4*k: table_off + 4*k + 4], 'little')
                if ptr == 0 or ptr < 0x401000 or ptr > 0x500000:
                    break
                entries.append(ptr)
            parsed_jumptables.append((va, table_va, entries))

# ---- aggregate opcode -> handler by proximity: each (cmp val, je tgt) ----
opcode_map = {}
for cmp_va, lhs, val, mnem, tgt in opcode_targets:
    # Only keep if lhs is a reg that could be the type byte or a wi_reg comparison
    # Heuristic filter: accept all; we'll report them, user can filter.
    opcode_map.setdefault(val, []).append((cmp_va, lhs, mnem, tgt))

# Distinct opcodes = unique cmp constants that have matching direct branches
distinct_opcodes = len(opcode_map)
opcode_handler_pairs = sum(len(v) for v in opcode_map.values())

# Loop termination condition — find tests near the backedge
term_lines = []
for ins in insns:
    if LOOP_BACKEDGE - 0x30 <= ins.address <= LOOP_BACKEDGE + 0x8:
        term_lines.append(f'{ins.address:08x}: {ins.mnemonic} {ins.op_str}')

# ----- emit markdown -----
def fmt_offs(offs):
    return ', '.join(f'0x{o:02x}' for o in sorted(offs))

lines = []
lines.append('# svc.exe — main anti-cheat loop work-item (0x24 B) record format')
lines.append('')
lines.append(f'Loop header **0x{LOOP_HEADER:x}**, backedge **0x{LOOP_BACKEDGE:x}**.')
lines.append(f'Scanned {loop_body_insns} instructions in body ({LOOP_BACKEDGE - LOOP_HEADER:#x} bytes).')
lines.append('')

lines.append('## Main loop skeleton')
lines.append('')
lines.append('From dispatcher context (service-body @ 0x425570) + scan of this span:')
lines.append('')
lines.append('```asm')
lines.append('; prologue just before loop (see SVC_SCM_DISPATCH_TABLE.md:292-319)')
lines.append('0x425784  mov   eax, [esi+0xac]      ; eax = queue head pointer')
lines.append('0x42578a  mov   ecx, [esi+0xb0]      ; ecx = queue tail pointer')
lines.append('0x425790  mov   [esi+0x118], ecx     ; stash tail snapshot')
lines.append('0x425796  jmp   0x4257b9             ; enter loop at comparator')
lines.append('')
lines.append('; loop increment / backedge landing')
lines.append('0x4257a0  add   eax, 0x24            ; advance to next 0x24-byte record')
lines.append('0x4257a3  mov   edx, eax             ; edx = record ptr alias')
lines.append('0x4257a5  mov   ecx, edi             ; ecx = this (edi holds service ptr)')
lines.append('0x4257a7  mov   [esp+4], edx         ; pass record ptr to handlers')
lines.append('...')
lines.append('0x4276b0  jmp/jcc 0x4257a0           ; backedge: next record')
lines.append('```')
lines.append('')

lines.append('## Work-item record offset-by-offset layout (0x24 B)')
lines.append('')
lines.append('Observed in-loop field accesses (reg in {eax, edx, ...} aliased to record ptr):')
lines.append('')
lines.append('| Offset | Accesses | Example access | Interpretation |')
lines.append('| ------ | -------- | -------------- | -------------- |')
field_interp = {
    0x00: 'type / opcode byte — used in cmp/switch chain',
    0x04: 'parameter / handle / pointer field',
    0x08: 'payload field #1',
    0x0c: 'payload field #2',
    0x10: 'payload field #3',
    0x14: 'payload field #4',
    0x18: 'payload field #5',
    0x1c: 'payload field #6',
    0x20: 'payload field #7 / tail marker',
}
for off in sorted(workitem_offsets.keys()):
    accs = workitem_offsets[off]
    ex = accs[0]
    interp = field_interp.get(off, 'payload / unknown')
    lines.append(f'| 0x{off:02x} | {len(accs)} | `{ex[0]:08x}: {ex[1]} {ex[2]}` | {interp} |')
lines.append('')
lines.append(f'Distinct record offsets accessed: **{len(workitem_offsets)}**.')
lines.append('')

lines.append('## Producer sites (stores INTO record slots)')
lines.append('')
if producer_sites:
    lines.append('| VA | Offset | Store |')
    lines.append('| -- | ------ | ----- |')
    for va, off, opstr in producer_sites[:40]:
        lines.append(f'| 0x{va:08x} | 0x{off:02x} | `{opstr}` |')
    if len(producer_sites) > 40:
        lines.append(f'| ... | ... | ({len(producer_sites)-40} more) |')
else:
    lines.append('_No in-loop stores to record slots observed. Enqueue happens elsewhere;')
    lines.append('the loop is the **consumer** of a pre-filled 0x24-byte array at [esi+0xac]._')
lines.append('')

lines.append('## Consumer sites (reads FROM record slots inside main loop)')
lines.append('')
lines.append('| VA | Offset | Read |')
lines.append('| -- | ------ | ---- |')
for va, off, opstr in consumer_sites[:60]:
    lines.append(f'| 0x{va:08x} | 0x{off:02x} | `{opstr}` |')
if len(consumer_sites) > 60:
    lines.append(f'| ... | ... | ({len(consumer_sites)-60} more) |')
lines.append('')

lines.append('## Opcode switch table (cmp CONST -> branch target)')
lines.append('')
if opcode_map:
    lines.append('| Opcode | cmp VA | lhs | je/jcc | Handler / branch target |')
    lines.append('| ------ | ------ | --- | ------ | ----------------------- |')
    for op in sorted(opcode_map.keys()):
        for cmp_va, lhs, mnem, tgt in opcode_map[op]:
            lines.append(f'| 0x{op:02x} | 0x{cmp_va:08x} | `{lhs}` | {mnem} | 0x{tgt:08x} |')
lines.append('')
if parsed_jumptables:
    lines.append('### Jump-table-based switch (indirect jmp through table)')
    lines.append('')
    for va, table_va, entries in parsed_jumptables:
        lines.append(f'- Indirect jmp at **0x{va:08x}** via table **0x{table_va:08x}** — {len(entries)} entries:')
        for i, p in enumerate(entries):
            lines.append(f'  - case {i} -> 0x{p:08x}')
    lines.append('')

lines.append('## Key callees from loop body')
lines.append('')
unique_targets = Counter(tgt for _, tgt, _ in call_sites)
lines.append('| Target | Hits | Annotation |')
lines.append('| ------ | ---- | ---------- |')
ann_by_tgt = {}
for _, tgt, ann in call_sites:
    if ann:
        ann_by_tgt[tgt] = ann
for tgt, n in unique_targets.most_common(40):
    lines.append(f'| 0x{tgt:08x} | {n} | {ann_by_tgt.get(tgt,"")} |')
lines.append('')
lines.append(f'Total direct/IAT calls inside body: {len(call_sites)}.')
lines.append('')

lines.append('## Loop termination condition (last ~0x30 B before backedge)')
lines.append('')
lines.append('```asm')
for l in term_lines[-30:]:
    lines.append(l)
lines.append('```')
lines.append('')

# derive termination description
# Verified at loop entry comparator 0x4257b9:
#   cmp eax, [esi+0x118]   ; eax = current record ptr, [esi+0x118] = tail snapshot
#   je  0x4276ca           ; EXIT when eax == tail (end of queue reached)
# Backedge at 0x4276b0 (jb 0x4257a0) is a bounds-check continue path that
# re-runs the increment+comparator; it only re-enters if a size/offset
# invariant holds, otherwise falls through to 0x4276b6 (post-loop tail).
term_desc = ('cmp eax, [esi+0x118]; je 0x4276ca — iterator eax compared '
             'against queue tail pointer stashed at [esi+0x118] in prologue; '
             'exit (je) when head == tail. Backedge jb 0x4276b0 -> 0x4257a0 '
             'is a bounds-guarded continue (add eax, 0x24; next record).')

lines.append(f'Termination (derived): **{term_desc}**.')
lines.append('')

with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

summary = {
    'loop_body_insns': loop_body_insns,
    'workitem_offsets_accessed': len(workitem_offsets),
    'producer_sites': len(producer_sites),
    'consumer_sites': len(consumer_sites),
    'distinct_opcodes': distinct_opcodes,
    'opcode_handlers': opcode_handler_pairs,
    'loop_termination_condition': term_desc,
    'workitem_offsets_list': sorted(workitem_offsets.keys()),
    'parsed_jumptables': [{'at': f'0x{va:x}', 'table': f'0x{tv:x}', 'entries': len(e)} for va,tv,e in parsed_jumptables],
}
print(json.dumps(summary, indent=2))
