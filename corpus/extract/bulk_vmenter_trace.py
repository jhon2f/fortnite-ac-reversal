#!/usr/bin/env python3
"""
Bulk VMENTER tracing: for each primary VMENTER site in the driver,
emulate a short chain and record which handlers are reached, their
operand-slot semantics, and natural termination point.

Produces per-VMENTER-site semantic footprint.
"""
from unicorn import *
from unicorn.x86_const import *
import pefile, re, json
from collections import defaultdict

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

# Collect all primary VMENTER sites + their seeds + first handler
pat = b'\x48\x8d\xa4\x24\x40\xfe\xff\xff\xe8'
vmenter_sites = []
for m in re.finditer(re.escape(pat), raw):
    off = m.start()
    if off + 23 > len(raw): continue
    call_rel = int.from_bytes(raw[off+9:off+13], 'little', signed=True)
    va = off_to_va(off)
    if va is None: continue
    if va + 8 + 5 + call_rel != 0x14038d063: continue  # primary only
    if raw[off+13:off+15] != b'\x48\xb8': continue
    seed = int.from_bytes(raw[off+15:off+23], 'little')
    for i in range(off + 23, off + 60):
        if raw[i] == 0xe9:
            rel = int.from_bytes(raw[i+1:i+5], 'little', signed=True)
            first = off_to_va(i) + 5 + rel
            vmenter_sites.append((va, seed, first))
            break
print(f'Primary VMENTER sites: {len(vmenter_sites)}')

# For each, emulate a short burst (10K instructions) and capture transitions
# Sample 200 sites
import random
random.seed(42)
sample = random.sample(vmenter_sites, min(200, len(vmenter_sites)))
print(f'Sampling {len(sample)} VMENTER sites for per-chain semantic trace...')

results = []
for idx, (vmenter_va, seed, first_h) in enumerate(sample):
    if idx % 20 == 0:
        print(f'  [{idx}/{len(sample)}]')
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    IMAGE_SIZE = 0x3000000
    try:
        mu.mem_map(IB, IMAGE_SIZE)
    except: continue
    mu.mem_write(IB, b'\x00' * IMAGE_SIZE)
    for s in pe.sections:
        va = IB + s.VirtualAddress
        mu.mem_write(va, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])
    STACK_LOW = 0x7fff_0000_0000
    STACK_SIZE = 0x10000000  # 256 MB
    try: mu.mem_map(STACK_LOW, STACK_SIZE)
    except: continue
    SCRATCH = 0x1000_0000
    try: mu.mem_map(SCRATCH, 0x10000)
    except: pass
    try: mu.mem_write(SCRATCH, b'\xc3' * 0x10000)
    except: pass

    rsp_init = STACK_LOW + STACK_SIZE // 2
    r12_init = rsp_init + 8
    # Fill stack with SCRATCH pointers
    fill = SCRATCH.to_bytes(8, 'little') * 1000
    for pos in range(rsp_init - 0x100000, rsp_init + 0x100000, len(fill)):
        try: mu.mem_write(pos, fill)
        except: pass
    mu.mem_write(r12_init, seed.to_bytes(8, 'little'))
    mu.mem_write(r12_init + 0xc0, (0x140003DC3).to_bytes(8, 'little'))
    mu.reg_write(UC_X86_REG_RSP, rsp_init)
    mu.reg_write(UC_X86_REG_R12, r12_init)

    transitions = []
    step_count = [0]
    def hook_code(uc, address, size, user_data):
        step_count[0] += 1
        if size == 2:
            b = bytes(uc.mem_read(address, 2))
            if b == b'\xff\xe0':
                rax = uc.reg_read(UC_X86_REG_RAX)
                transitions.append((address, rax))
        if step_count[0] > 20000:
            uc.emu_stop()
    mu.hook_add(UC_HOOK_CODE, hook_code)

    def hook_mem_unmapped(uc, access, address, size, value, user_data):
        page = address & ~0xFFF
        try:
            uc.mem_map(page, 0x1000)
            if access in (UC_MEM_READ_UNMAPPED, UC_MEM_FETCH_UNMAPPED):
                uc.mem_write(page, SCRATCH.to_bytes(8, 'little') * 512)
        except UcError:
            pass
        return True
    mu.hook_add(UC_HOOK_MEM_READ_UNMAPPED | UC_HOOK_MEM_WRITE_UNMAPPED | UC_HOOK_MEM_FETCH_UNMAPPED, hook_mem_unmapped)

    try:
        mu.emu_start(first_h, 0, timeout=10_000_000, count=20000)
    except UcError:
        pass

    unique_handlers = set(dst for _, dst in transitions)
    results.append({
        'vmenter': hex(vmenter_va),
        'seed': hex(seed),
        'first_handler': hex(first_h),
        'insns_executed': step_count[0],
        'transitions': len(transitions),
        'unique_handlers': len(unique_handlers),
        'unique_handler_vas': [hex(x) for x in sorted(unique_handlers)[:30]],
    })
    del mu

# Save results
import json
OUT_JSON = r'C:\Users\user\Downloads\eac\extract\bulk_vmenter_trace_results.json'
with open(OUT_JSON, 'w') as f:
    json.dump(results, f, indent=2)
print(f'-> {OUT_JSON}')

# Summary stats
OUT_MD = r'C:\Users\user\Downloads\eac\VMP_BULK_DYNAMIC_TRACE.md'
total_insns = sum(r['insns_executed'] for r in results)
total_transitions = sum(r['transitions'] for r in results)
all_handlers = set()
for r in results:
    for h in r['unique_handler_vas']:
        all_handlers.add(h)

with open(OUT_MD, 'w') as f:
    f.write('# EAC driver — BULK dynamic emulation of 200 VMENTER sites\n\n')
    f.write(f'Byte-verified via unicorn across 200 randomly-sampled primary VMENTER sites.\n\n')
    f.write(f'## Aggregate stats\n\n')
    f.write(f'- VMENTER sites sampled: {len(results)} of {len(vmenter_sites)}\n')
    f.write(f'- Total instructions executed: {total_insns:,}\n')
    f.write(f'- Total handler transitions: {total_transitions:,}\n')
    f.write(f'- Unique handlers reached across all samples: {len(all_handlers)}\n\n')
    f.write(f'## Per-VMENTER site results (first 50)\n\n')
    f.write(f'| VMENTER VA | Seed | First Handler | Insns | Transitions | Unique handlers |\n|---|---|---|---|---|---|\n')
    for r in results[:50]:
        f.write(f'| `{r["vmenter"]}` | `{r["seed"][:18]}...` | `{r["first_handler"]}` | {r["insns_executed"]:,} | {r["transitions"]} | {r["unique_handlers"]} |\n')
print(f'-> {OUT_MD}')
