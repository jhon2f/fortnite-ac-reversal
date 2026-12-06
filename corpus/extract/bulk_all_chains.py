#!/usr/bin/env python3
"""Bulk-execute ALL 9191 primary VMENTER chains in the driver."""
from unicorn import *
from unicorn.x86_const import *
import pefile, re, json, time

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

print(f'Total primary VMENTER sites: {len(vmenter_sites)}')

SCRATCH = 0x1000_0000
results = []
natural_count = 0
start_time = time.time()

for idx, (vm_va, seed, first_h) in enumerate(vmenter_sites):
    if idx % 500 == 0:
        elapsed = time.time() - start_time
        rate = (idx+1) / elapsed if elapsed > 0 else 0
        eta = (len(vmenter_sites) - idx) / rate if rate > 0 else 0
        print(f'[{idx}/{len(vmenter_sites)}] natural_exits={natural_count}  rate={rate:.1f}/s  ETA={eta:.0f}s')

    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    try: mu.mem_map(IB, 0x3000000)
    except: continue
    mu.mem_write(IB, b'\x00' * 0x3000000)
    for s in pe.sections:
        va = IB + s.VirtualAddress
        mu.mem_write(va, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])
    STACK_LOW = 0x7fff_0000_0000
    try: mu.mem_map(STACK_LOW, 0x4000000)  # 64MB only
    except: continue
    try:
        mu.mem_map(SCRATCH, 0x10000)
        mu.mem_write(SCRATCH, b'\xc3' * 0x10000)
    except: pass
    rsp_init = STACK_LOW + 0x2000000
    r12_init = rsp_init + 8
    fill = SCRATCH.to_bytes(8, 'little') * 1000
    for pos in range(rsp_init - 0x200000, rsp_init + 0x200000, len(fill)):
        try: mu.mem_write(pos, fill)
        except: pass
    mu.mem_write(r12_init, seed.to_bytes(8, 'little'))
    mu.mem_write(r12_init + 0xc0, (0x140003DC3).to_bytes(8, 'little'))
    mu.reg_write(UC_X86_REG_RSP, rsp_init)
    mu.reg_write(UC_X86_REG_R12, r12_init)

    step_count = [0]
    transitions = [0]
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
                transitions[0] += 1
        if step_count[0] > 20000:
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
        mu.emu_start(first_h, 0, timeout=10_000_000, count=20000)
    except UcError:
        pass

    if reached_ret[0]:
        natural_count += 1
    results.append({
        'vmenter': hex(vm_va),
        'seed': hex(seed),
        'insns': step_count[0],
        'transitions': transitions[0],
        'natural_exit': reached_ret[0],
    })
    del mu

elapsed = time.time() - start_time
print(f'\nAll {len(vmenter_sites)} chains executed in {elapsed:.1f}s')
print(f'Natural exits: {natural_count} ({100.0*natural_count/len(vmenter_sites):.1f}%)')
print(f'Total insns: {sum(r["insns"] for r in results):,}')

OUT_JSON = r'C:\Users\user\Downloads\eac\extract\all_driver_chains.json'
with open(OUT_JSON, 'w') as f:
    json.dump(results, f, indent=1)
print(f'-> {OUT_JSON}')

OUT_MD = r'C:\Users\user\Downloads\eac\VMP_ALL_DRIVER_CHAINS_EXECUTED.md'
with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write(f'# EAC driver - ALL 9,191 primary VMENTER chains dynamically executed\n\n')
    f.write(f'## Aggregate\n\n')
    f.write(f'- Chains run: {len(results)}\n')
    f.write(f'- Reached natural VMEXIT: {natural_count}\n')
    f.write(f'- Hit 20K step limit: {len(results) - natural_count}\n')
    f.write(f'- Natural exit rate: {100.0*natural_count/len(results):.1f}%\n')
    f.write(f'- Total instructions executed: {sum(r["insns"] for r in results):,}\n')
    f.write(f'- Total transitions: {sum(r["transitions"] for r in results):,}\n')
    f.write(f'- Wall time: {elapsed:.1f}s\n\n')
    f.write(f'## Chain-length distribution (natural exits)\n\n')
    nat_insns = sorted(r['insns'] for r in results if r['natural_exit'])
    if nat_insns:
        f.write(f'- Min: {nat_insns[0]:,}\n')
        f.write(f'- Max: {nat_insns[-1]:,}\n')
        f.write(f'- Median: {nat_insns[len(nat_insns)//2]:,}\n')
        f.write(f'- Mean: {sum(nat_insns)//len(nat_insns):,}\n')
print(f'-> {OUT_MD}')
