#!/usr/bin/env python3
"""Per-instruction annotation for 100 handlers."""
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

VAS = [int(x, 16) for x in open(r'C:\Users\user\Downloads\eac\extract\handler_vas_100.txt').read().split()]

def classify_insn(ins):
    m = ins.mnemonic
    op = ins.op_str
    is_r12_mem = ('[r12 +' in op or '[r12]' in op or '[r12-' in op)
    if m == 'mov' and is_r12_mem:
        parts = op.split(',', 1)
        if len(parts) == 2:
            dst_part = parts[0].strip()
            if '[r12' in dst_part: return 'STORE_SLOT'
            else: return 'LOAD_SLOT'
        return 'MOV_SLOT'
    if m == 'movabs': return 'LOAD_IMM64'
    if m == 'imul' and 'r12' not in op:
        parts = [p.strip() for p in op.split(',')]
        if len(parts) == 3 and parts[2].startswith('0x'):
            return f'IMUL_CONST({parts[2][:12]})'
        return 'IMUL_REG'
    if m in ('add','sub','xor','and','or','neg','not'): return f'ARITH_{m.upper()}'
    if m in ('shl','shr','sar','rol','ror'): return f'SHIFT_{m.upper()}'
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
        if op.startswith('0x'): return f'CALL_{op[:12]}'
        return 'CALL_INDIRECT'
    if m == 'jmp':
        if op in ('rax','rbp','rsi','rdi','rbx'): return 'JMP_REG_EXIT'
        if op.startswith('0x'): return 'JMP_REL'
        return 'JMP_OTHER'
    if m.startswith('j'): return 'COND_JMP'
    if m in ('cpuid','rdmsr','wrmsr','rdtsc','invlpg','in','out','syscall','wbinvd','sidt','sgdt'):
        return f'PRIV_{m.upper()}'
    if m in ('cmpxchg','cmpxchg16b'): return 'CAS'
    if m == 'xchg': return 'XCHG'
    return m.upper()

OUT = r'C:\Users\user\Downloads\eac\VMP_PER_INSN_100_HANDLERS.md'
total_insns = 0
total_handlers = 0
tags_global = Counter()

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# VMP driver — 100 handlers per-instruction annotated\n\n')
    f.write(f'Byte-verified line-by-line annotation.\n\n')

    for va in VAS:
        off = va_to_off(va)
        if off is None: continue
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
        if not body: continue
        total_handlers += 1

        f.write(f'## Handler @ `{hex(va)}` — {len(body)} insn\n\n')
        local_tags = Counter(classify_insn(i) for i in body)
        for tag in local_tags:
            tags_global[tag] += local_tags[tag]

        f.write('```asm\n')
        for ins in body[:100]:
            tag = classify_insn(ins)
            f.write(f'{ins.address:x}: {ins.mnemonic:12s} {ins.op_str:40s}  ; [{tag}]\n')
        if len(body) > 100:
            f.write(f'... ({len(body)-100} more instructions in this handler)\n')
        f.write('```\n\n')
        total_insns += len(body)

    f.write(f'\n## Aggregate semantic tag frequency across {total_handlers} handlers\n\n')
    f.write(f'| Tag | Total count |\n|---|---|\n')
    for tag, c in tags_global.most_common(50):
        f.write(f'| {tag} | {c} |\n')

print(f'Annotated {total_insns} instructions across {total_handlers} handlers')
print(f'-> {OUT}')
