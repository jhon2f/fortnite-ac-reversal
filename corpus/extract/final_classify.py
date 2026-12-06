#!/usr/bin/env python3
"""Final total classification of all driver VMP step-1 + step-2 handlers."""
import pefile, re, capstone
from collections import Counter

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()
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
BASE = 0x140003DC3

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
    if va + 8 + 5 + call_rel != 0x14038d063: continue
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

PRIV = {'cpuid','rdtsc','rdtscp','rdmsr','wrmsr','invlpg','in','out','syscall','rdpmc','wbinvd','invd','clts','ltr','str','sidt','sgdt','sldt','lidt','lgdt','lldt','vmcall','vmlaunch','vmresume','vmxon','vmxoff'}
ARITH = {'add','sub','imul','mul','idiv','div','and','or','xor','not','neg','shl','shr','sar','sal','rol','ror','rcl','rcr'}

def classify(va):
    off = va_to_off(va)
    if off is None: return ['INVALID']
    body = raw[off:off+500]
    asm = list(md.disasm(body, va))
    mnems = Counter(i.mnemonic for i in asm[:60])
    tags = []
    for p in PRIV:
        if p in mnems: tags.append(p.upper())
    cas_insn = [i for i in asm if 'cmpxchg' in i.mnemonic]
    for i in cas_insn:
        if '16b' in i.mnemonic: tags.append('CAS128')
        elif 'qword' in i.op_str: tags.append('CAS64')
        elif 'dword' in i.op_str: tags.append('CAS32')
        elif 'word' in i.op_str and 'qword' not in i.op_str and 'dword' not in i.op_str: tags.append('CAS16')
        elif 'byte' in i.op_str: tags.append('CAS8')
    if 'xchg' in mnems: tags.append('XCHG')
    if 'imul' in mnems or mnems.get('mul', 0): tags.append('MUL')
    if 'idiv' in mnems or 'div' in mnems: tags.append('DIV')
    if mnems.get('xor', 0) >= 2: tags.append('XOR')
    if mnems.get('and', 0) >= 2: tags.append('AND')
    if mnems.get('or', 0) >= 2: tags.append('OR')
    if mnems.get('add', 0) >= 3: tags.append('ADD')
    if mnems.get('sub', 0) >= 2: tags.append('SUB')
    if 'shl' in mnems or 'shr' in mnems or 'sar' in mnems: tags.append('SHIFT')
    if 'rol' in mnems or 'ror' in mnems: tags.append('ROTATE')
    if mnems.get('cmp', 0) + mnems.get('test', 0) >= 2: tags.append('COMPARE')
    if any(m.startswith('cmov') for m in mnems): tags.append('CMOV')
    for i in asm[:20]:
        if i.mnemonic == 'call' and i.op_str in ('0x14038d3d8','0x14038d18e','0x14038e90f'):
            tags.append('VMEXIT_GATEWAY')
            break
    if any(i.mnemonic == 'call' and 'qword ptr [rsp' in i.op_str for i in asm[:30]):
        tags.append('CALL_NATIVE')
    non_r12 = sum(1 for i in asm[:30] if any(f'[{r}' in i.op_str for r in ['rax','rbx','rcx','rdx','rsi','rdi','r8','r9','r10','r11','r13','r14','r15']) and 'r12' not in i.op_str and 'rip' not in i.op_str)
    if non_r12 >= 2: tags.append('MEM_DEREF')
    if 'pushfq' in mnems: tags.append('PUSHFQ')
    if 'popfq' in mnems: tags.append('POPFQ')
    if 'neg' in mnems: tags.append('NEG')
    if 'not' in mnems: tags.append('NOT')
    if 'bswap' in mnems: tags.append('BSWAP')
    if any(m.startswith('movss') or m.startswith('movsd') or m.startswith('addss') for m in mnems): tags.append('FP_SSE')
    return tags if tags else ['PURE_CTRL']

all_targets = step1_set | all_step2
op_counter = Counter()
unclassified = []
tagged_by_va = {}
for v in all_targets:
    tags = classify(v)
    tagged_by_va[v] = tags
    for t in tags:
        op_counter[t] += 1
    if tags == ['PURE_CTRL']:
        unclassified.append(v)

total = len(all_targets)
classified = total - len(unclassified)
print(f'Total targets: {total}')
print(f'Classified: {classified} ({100.0*classified/total:.1f}%)')
print(f'Unclassified (pure ctrl flow): {len(unclassified)}')
print(f'\nTop 40 operation tags:')
for t, c in op_counter.most_common(40):
    print(f'  {t}: {c}')

OUT = r'C:\Users\user\Downloads\eac\VMP_FINAL_TOTAL_CLASSIFICATION.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# EAC driver - FINAL total VM opcode classification\n\n')
    f.write(f'Byte-verified across ALL step-1 + step-2 handlers.\n\n')
    f.write(f'## Summary\n\n')
    f.write(f'- Step-1 handlers: {len(step1_set)}\n')
    f.write(f'- Step-2 handlers: {len(all_step2)}\n')
    f.write(f'- Total unique handlers: {total}\n')
    f.write(f'- Classification coverage: **{100.0*classified/total:.1f}%** ({classified}/{total})\n')
    f.write(f'- Pure control-flow (gateway only): {len(unclassified)}\n\n')
    f.write(f'## Operation tag frequency\n\n| Tag | Handler count |\n|---|---|\n')
    for t, c in op_counter.most_common():
        f.write(f'| {t} | {c} |\n')
print(f'\n-> {OUT}')
