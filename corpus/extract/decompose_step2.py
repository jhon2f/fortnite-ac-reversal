#!/usr/bin/env python3
"""Full decomposition of a large step-2 handler."""
import pefile, capstone, re
from collections import Counter

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
off = va_to_off(0x141daf25c)
asm = list(md.disasm(raw[off:off+3000], 0x141daf25c))

# Find end
end_idx = None
for i, ins in enumerate(asm):
    if ins.mnemonic == 'jmp' and ins.op_str in ('rbp', 'rax', 'rsi', 'rdi'):
        end_idx = i
        break
    if ins.mnemonic == 'ret':
        end_idx = i
        break
if end_idx is None: end_idx = len(asm) - 1

body = asm[:end_idx+1]
mnem_counts = Counter(i.mnemonic for i in body)

# Extract 64-bit constants
constants = set()
for i in body:
    for m in re.finditer(r'0x[0-9a-fA-F]{8,}', i.op_str):
        v = int(m.group(), 16)
        if v > 0xFFFFFFFF:
            constants.add(v)

# Categorize instruction into functional blocks
blocks = []
current_block = []
current_block_type = None

def classify_insn(ins):
    m = ins.mnemonic
    op = ins.op_str
    if m == 'mov':
        if 'r12' in op and '[r12' in op:
            # Load from context slot
            return 'LOAD_SLOT'
        elif 'r12' in op and 'qword ptr [r12' in op and op.startswith('qword'):
            return 'STORE_SLOT'
        elif 'r12' in op:
            return 'STORE_SLOT'
        elif 'rbp' in op:
            return 'STACK_FRAME'
        else:
            return 'MOV'
    if m == 'movabs':
        return 'LOAD_IMM64'
    if m == 'imul':
        return 'MUL'
    if m in ('add', 'sub'):
        return m.upper()
    if m in ('xor', 'and', 'or', 'not', 'neg'):
        return m.upper()
    if m in ('shl', 'shr', 'sar', 'rol', 'ror'):
        return 'SHIFT'
    if m == 'cmp': return 'CMP'
    if m == 'test': return 'TEST'
    if m.startswith('cmov'): return 'CMOV'
    if m.startswith('set'): return 'SETxx'
    if m == 'push': return 'PUSH'
    if m == 'pop': return 'POP'
    if m == 'call': return 'CALL'
    if m == 'jmp': return 'JMP'
    if m.startswith('j'): return 'COND_JMP'
    if m == 'lea': return 'LEA'
    return m.upper()

for ins in body:
    kind = classify_insn(ins)
    if kind != current_block_type:
        if current_block:
            blocks.append((current_block_type, current_block))
        current_block = []
        current_block_type = kind
    current_block.append(ins)
if current_block:
    blocks.append((current_block_type, current_block))

# Summary
block_type_counts = Counter(bt for bt, _ in blocks)

OUT = r'C:\Users\user\Downloads\eac\VMP_STEP2_460INSN_FULL_DECOMP.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# Full decomposition of large step-2 handler @ 0x141daf25c\n\n')
    f.write(f'Byte-verified per-instruction disassembly and semantic grouping.\n\n')
    f.write(f'- Total instructions: {len(body)}\n')
    f.write(f'- Unique mnemonics: {len(mnem_counts)}\n')
    f.write(f'- 64-bit arithmetic constants: {len(constants)}\n')
    f.write(f'- Functional blocks: {len(blocks)}\n\n')

    f.write('## Instruction frequency\n\n')
    f.write('| Mnemonic | Count |\n|---|---|\n')
    for m, c in mnem_counts.most_common(30):
        f.write(f'| {m} | {c} |\n')

    f.write('\n## Semantic block distribution\n\n')
    f.write('| Block type | Occurrence count |\n|---|---|\n')
    for bt, c in block_type_counts.most_common():
        f.write(f'| {bt} | {c} |\n')

    f.write(f'\n## 64-bit constants used ({len(constants)})\n\n')
    for c in sorted(constants):
        f.write(f'- `{hex(c)}`\n')

    f.write('\n## Semantic block flow\n\n')
    for i, (bt, b) in enumerate(blocks):
        f.write(f'\n### Block {i+1}: `{bt}` ({len(b)} insn) — 0x{b[0].address:x}..0x{b[-1].address:x}\n\n')
        f.write('```asm\n')
        for ins in b[:20]:
            f.write(f'{ins.address:x}: {ins.mnemonic:12s} {ins.op_str}\n')
        if len(b) > 20:
            f.write(f'... +{len(b)-20} more similar insns\n')
        f.write('```\n')

print(f'Decomposed {len(body)} instructions into {len(blocks)} semantic blocks')
print(f'-> {OUT}')
