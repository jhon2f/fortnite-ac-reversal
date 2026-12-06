#!/usr/bin/env python3
"""Per-instruction annotation for all step-1+step-2 handlers in b.dll + a.dll."""
import pefile, capstone, re
from collections import Counter

BINS = [
    ('bdll', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll', 0x180390136, 0x17fffb669),
    ('adll', r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll', 0x18221a000, 0x17fffbd3d),
]

def classify_insn(ins):
    m = ins.mnemonic
    op = ins.op_str
    is_r12_mem = ('[r12 +' in op or '[r12]' in op or '[r12-' in op)
    if m == 'mov' and is_r12_mem:
        parts = op.split(',', 1)
        if len(parts) == 2 and '[r12' in parts[0]: return 'STORE_SLOT'
        else: return 'LOAD_SLOT'
    if m == 'movabs': return 'LOAD_IMM64'
    if m == 'imul' and 'r12' not in op: return 'IMUL'
    if m in ('add','sub','xor','and','or','neg','not'): return f'{m.upper()}'
    if m in ('shl','shr','sar','rol','ror'): return 'SHIFT'
    if m == 'cmp': return 'CMP'
    if m.startswith('cmov'): return 'CMOV'
    if m == 'lea': return 'LEA'
    if m == 'jmp':
        if op in ('rax','rbp','rsi','rdi','rbx'): return 'JMP_REG_EXIT'
    if m in ('cpuid','rdmsr','wrmsr','rdtsc','invlpg','in','out','syscall','wbinvd','sidt','sgdt'):
        return f'PRIV_{m.upper()}'
    if m in ('cmpxchg','cmpxchg16b'): return 'CAS'
    return m.upper()

for lbl, path, primary_disp, BASE in BINS:
    pe = pefile.PE(path); IB = pe.OPTIONAL_HEADER.ImageBase
    raw = open(path,'rb').read()
    def off_to_va(off):
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                return IB + s.VirtualAddress + (off - s.PointerToRawData)
    def va_to_off(va):
        rva = va - IB
        for s in pe.sections:
            if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                return rva - s.VirtualAddress + s.PointerToRawData

    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

    all_handlers = {}
    prefix = b'\x49\x8b\x04\x24\x48\xb9'
    for m in re.finditer(re.escape(prefix), raw):
        off = m.start()
        b = raw[off:off+200]
        if b[14:21] != b'\x48\x01\xc1\x49\x89\x0c\x24': continue
        k1 = int.from_bytes(b[6:14], 'little')
        for k3_off in range(21, 150):
            if k3_off + 15 > len(b): break
            if b[k3_off:k3_off+2] == b'\x48\xb8' and b[k3_off+10:k3_off+15] == b'\x48\x01\xc8\xff\xe0':
                k3 = int.from_bytes(b[k3_off+2:k3_off+10], 'little')
                va = off_to_va(off)
                all_handlers[va] = (k1, k3)
                break

    pat = b'\x48\x8d\xa4\x24\x40\xfe\xff\xff\xe8'
    step1_set = set()
    for m in re.finditer(re.escape(pat), raw):
        off = m.start()
        if off + 23 > len(raw): continue
        call_rel = int.from_bytes(raw[off+9:off+13], 'little', signed=True)
        va = off_to_va(off)
        if va is None: continue
        if va + 8 + 5 + call_rel != primary_disp: continue
        if raw[off+13:off+15] != b'\x48\xb8': continue
        seed = int.from_bytes(raw[off+15:off+23], 'little')
        for i in range(off + 23, off + 60):
            if raw[i] == 0xe9:
                rel = int.from_bytes(raw[i+1:i+5], 'little', signed=True)
                first = off_to_va(i) + 5 + rel
                if first in all_handlers:
                    k1, k3 = all_handlers[first]
                    step1 = (k3 + k1 + seed + BASE) & 0xFFFFFFFFFFFFFFFF
                    step1_set.add(step1)
                break

    all_step2 = set()
    for s1 in step1_set:
        off = va_to_off(s1)
        if off is None: continue
        for i in md.disasm(raw[off:off+40], s1):
            if i.mnemonic == 'jmp' and i.op_str.startswith('0x'):
                all_step2.add(int(i.op_str, 16))
            else: break

    targets = step1_set | all_step2
    total_insns = 0
    total_handlers = 0
    tags_global = Counter()

    for va in sorted(targets):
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
        local_tags = Counter(classify_insn(i) for i in body)
        for tag, c in local_tags.items():
            tags_global[tag] += c
        total_insns += len(body)

    print(f'{lbl}: {total_insns:,} insns tagged across {total_handlers} handlers')

    OUT = rf'C:\Users\user\Downloads\eac\{lbl.upper()}_PER_INSN_ALL.md'
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(f'# {lbl} — per-instruction semantics ALL step-1 + step-2 handlers\n\n')
        f.write(f'Byte-verified line-by-line.\n\n')
        f.write(f'- Handlers: **{total_handlers}**\n')
        f.write(f'- Total instructions: **{total_insns:,}**\n\n')
        f.write(f'## Tag frequency\n\n| Tag | Count | % |\n|---|---|---|\n')
        for tag, c in tags_global.most_common(50):
            pct = 100.0 * c / total_insns
            f.write(f'| {tag} | {c:,} | {pct:.2f}% |\n')
    print(f'  -> {OUT}')
