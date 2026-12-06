#!/usr/bin/env python3
"""
Per-instruction semantic annotation for multiple step-2 handlers.
Picks 20 representative handlers and annotates every instruction with
its semantic class (LOAD_SLOT, ARITH_IMUL, XOR, STORE_SLOT, etc.).
"""
import pefile, capstone, re, json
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

# Representative handlers to annotate (from top-opcode classes + DriverEntry trace)
targets = [
    (0x141daf25c, 'DriverEntry_step2_chain1'),
    (0x1403ca54b, 'DriverEntry_memory_scan'),
    (0x14049adb2, 'DriverEntry_arith'),
    (0x140493bf5, 'DriverEntry_complex_ctx'),
    (0x14038efb6, 'DriverEntry_full_ctx_update'),
    (0x14049f96a, 'DriverEntry_ctx_rewrite'),
    (0x14043afc9, 'DriverEntry_multi_operand'),
    (0x1403c3632, 'DriverEntry_arith2'),
    (0x140466247, 'DriverEntry_loop_body_4iter'),
    (0x1403e3289, 'DriverEntry_loop_body_10iter'),
    (0x1404486ed, 'DriverEntry_mid_chain'),
    (0x14041c88e, 'DriverEntry_mid_chain2'),
    (0x140392047, 'DriverEntry_mid_chain3'),
    (0x1403a41b6, 'DriverEntry_mid_chain4'),
    (0x1400ad87,  'opcode_class_1_top'),       # from VMP_OPCODE_CLASSES
    (0x14000aedd, 'opcode_class_2_top_multi_write'),
    (0x14000ee06, 'opcode_class_slot_0x1b0'),
    (0x14000af5b, 'opcode_quad_write'),
    (0x14000b7d7, 'opcode_class_7'),
    (0x14000f00e, 'opcode_101b_triple'),
]

def classify_insn(ins):
    """Return semantic tag for a single instruction."""
    m = ins.mnemonic
    op = ins.op_str
    # Context-slot operations
    is_r12_mem = ('[r12 +' in op or '[r12]' in op or '[r12-' in op)
    if m == 'mov' and is_r12_mem:
        # Determine read vs write by operand order
        parts = op.split(',', 1)
        if len(parts) == 2:
            dst_part = parts[0].strip()
            if '[r12' in dst_part:
                return 'STORE_SLOT'
            else:
                return 'LOAD_SLOT'
        return 'MOV_SLOT'
    if m == 'movabs':
        return 'LOAD_IMM64'
    if m == 'imul' and 'r12' not in op:
        # Extract constant if present
        parts = [p.strip() for p in op.split(',')]
        if len(parts) == 3 and parts[2].startswith('0x'):
            return f'IMUL_CONST({parts[2]})'
        return 'IMUL_REG'
    if m in ('add', 'sub', 'xor', 'and', 'or', 'neg', 'not'):
        return f'ARITH_{m.upper()}'
    if m in ('shl', 'shr', 'sar', 'rol', 'ror'):
        return f'SHIFT_{m.upper()}'
    if m == 'cmp': return 'CMP'
    if m == 'test': return 'TEST'
    if m.startswith('cmov'): return 'CMOV'
    if m.startswith('set'): return 'SETxx'
    if m == 'push': return 'PUSH'
    if m == 'pop': return 'POP'
    if m == 'pushfq': return 'PUSHFQ'
    if m == 'popfq': return 'POPFQ'
    if m == 'lea': return 'LEA'
    if m == 'call':
        if 'qword ptr [rsp' in op: return 'CALL_NATIVE_VIA_STACK'
        if op.startswith('0x'): return f'CALL_{op}'
        return 'CALL_INDIRECT'
    if m == 'jmp':
        if op in ('rax','rbp','rsi','rdi','rbx'): return 'JMP_REG_EXIT'
        if op.startswith('0x'): return 'JMP_REL'
        return 'JMP_OTHER'
    if m.startswith('j'): return 'COND_JMP'
    if m in ('cpuid','rdmsr','wrmsr','rdtsc','invlpg','in','out','syscall','wbinvd','sidt','sgdt'):
        return f'PRIV_{m.upper()}'
    if m in ('cmpxchg','cmpxchg16b'):
        return 'CAS'
    if m == 'xchg': return 'XCHG'
    return m.upper()

OUT = r'C:\Users\user\Downloads\eac\VMP_PER_INSN_SEMANTICS_20_HANDLERS.md'
total_insns = 0
total_blocks = 0

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# VMP handlers — per-instruction semantic annotation\n\n')
    f.write(f'Byte-verified line-by-line. {len(targets)} representative step-2 handlers.\n\n')

    for va, name in targets:
        off = va_to_off(va)
        if off is None:
            f.write(f'## {name} @ `{hex(va)}` — INVALID\n\n')
            continue
        # Disasm until jmp rax/rbp or ret
        asm = list(md.disasm(raw[off:off+2000], va))
        end_idx = len(asm)
        for i, ins in enumerate(asm):
            if ins.mnemonic == 'jmp' and ins.op_str in ('rax','rbp','rsi','rdi','rbx'):
                end_idx = i + 1
                break
            if ins.mnemonic == 'ret':
                end_idx = i + 1
                break
        body = asm[:end_idx]

        f.write(f'## {name} @ `{hex(va)}` — {len(body)} insn\n\n')

        # Semantic tag distribution
        tags = Counter(classify_insn(i) for i in body)
        f.write(f'### Semantic tag frequency\n\n| Tag | Count |\n|---|---|\n')
        for t, c in tags.most_common():
            f.write(f'| {t} | {c} |\n')

        f.write(f'\n### Per-instruction annotation\n\n```asm\n')
        for ins in body:
            tag = classify_insn(ins)
            f.write(f'{ins.address:x}: {ins.mnemonic:12s} {ins.op_str:40s}  ; [{tag}]\n')
        f.write('```\n\n')

        total_insns += len(body)
        total_blocks += 1

    f.write(f'\n## Grand totals\n\n')
    f.write(f'- Handlers decomposed: {total_blocks}\n')
    f.write(f'- Total instructions annotated: {total_insns:,}\n')

print(f'Annotated {total_insns} instructions across {total_blocks} handlers')
print(f'-> {OUT}')
