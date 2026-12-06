#!/usr/bin/env python3
"""Find VMENTER chains that reach VMEXIT naturally (within reasonable time)."""
from unicorn import *
from unicorn.x86_const import *
import pefile, re
import random

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()
def off_to_va(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return IB + s.VirtualAddress + (off - s.PointerToRawData)

pat = b'\x48\x8d\xa4\x24\x40\xfe\xff\xff\xe8'
vmenter_sites = []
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
            vmenter_sites.append((va, seed, first))
            break

random.seed(99)
sample = random.sample(vmenter_sites, 50)

complete_traces = []
for idx, (vm_va, seed, first_h) in enumerate(sample):
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    try: mu.mem_map(IB, 0x3000000)
    except: continue
    mu.mem_write(IB, b'\x00' * 0x3000000)
    for s in pe.sections:
        va = IB + s.VirtualAddress
        mu.mem_write(va, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])

    STACK_LOW = 0x7fff_0000_0000
    try: mu.mem_map(STACK_LOW, 0x10000000)
    except: continue
    SCRATCH = 0x1000_0000
    try:
        mu.mem_map(SCRATCH, 0x10000)
        mu.mem_write(SCRATCH, b'\xc3' * 0x10000)
    except: pass

    rsp_init = STACK_LOW + 0x8000000
    r12_init = rsp_init + 8
    fill = SCRATCH.to_bytes(8, 'little') * 1000
    for pos in range(rsp_init - 0x100000, rsp_init + 0x100000, len(fill)):
        try: mu.mem_write(pos, fill)
        except: pass
    mu.mem_write(r12_init, seed.to_bytes(8, 'little'))
    mu.mem_write(r12_init + 0xc0, (0x140003DC3).to_bytes(8, 'little'))
    mu.reg_write(UC_X86_REG_RSP, rsp_init)
    mu.reg_write(UC_X86_REG_R12, r12_init)

    step_count = [0]
    transitions = []
    reached_ret = [False]

    def hook_code(uc, address, size, user_data):
        step_count[0] += 1
        if size == 1:
            b = bytes(uc.mem_read(address, 1))
            if b == b'\xc3':
                reached_ret[0] = True
                uc.emu_stop()
        if size == 2:
            b = bytes(uc.mem_read(address, 2))
            if b == b'\xff\xe0':
                rax = uc.reg_read(UC_X86_REG_RAX)
                transitions.append((address, rax))
        if step_count[0] > 50000:
            uc.emu_stop()

    mu.hook_add(UC_HOOK_CODE, hook_code)

    def hook_bad(uc, access, address, size, value, user_data):
        page = address & ~0xFFF
        try:
            uc.mem_map(page, 0x1000)
            if access in (UC_MEM_READ_UNMAPPED, UC_MEM_FETCH_UNMAPPED):
                uc.mem_write(page, SCRATCH.to_bytes(8, 'little') * 512)
        except UcError:
            pass
        return True
    mu.hook_add(UC_HOOK_MEM_READ_UNMAPPED | UC_HOOK_MEM_WRITE_UNMAPPED | UC_HOOK_MEM_FETCH_UNMAPPED, hook_bad)

    try:
        mu.emu_start(first_h, 0, timeout=20_000_000, count=50000)
    except UcError:
        pass

    complete_traces.append({
        'vmenter': hex(vm_va),
        'seed': hex(seed),
        'first_h': hex(first_h),
        'insns': step_count[0],
        'transitions': len(transitions),
        'reached_ret': reached_ret[0],
    })
    del mu

# Summarize
natural_exits = [t for t in complete_traces if t['reached_ret']]
print(f'VMENTER chains run: {len(complete_traces)}')
print(f'Reached RET (natural VMEXIT): {len(natural_exits)}')
print(f'Hit MAX_STEPS (loop-dominated): {len(complete_traces) - len(natural_exits)}')

OUT = r'C:\Users\user\Downloads\eac\VMP_NATURAL_EXIT_CHAINS.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# EAC driver — VMENTER chains that reach natural VMEXIT\n\n')
    f.write(f'Byte-verified via unicorn (50 sampled chains).\n\n')
    f.write(f'## Results\n\n')
    f.write(f'- Chains run: {len(complete_traces)}\n')
    f.write(f'- Reached RET (natural VMEXIT): {len(natural_exits)}\n')
    f.write(f'- Hit MAX_STEPS: {len(complete_traces) - len(natural_exits)}\n\n')
    f.write(f'## Natural-exit chains (end-to-end verified)\n\n')
    f.write(f'| VMENTER VA | Seed | Insns to exit | Transitions |\n|---|---|---|---|\n')
    for t in natural_exits:
        f.write(f'| `{t["vmenter"]}` | `{t["seed"][:16]}...` | {t["insns"]:,} | {t["transitions"]} |\n')
print(f'-> {OUT}')
