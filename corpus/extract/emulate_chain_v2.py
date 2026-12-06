#!/usr/bin/env python3
"""Emulate DriverEntry VM chain with large pre-mapped memory."""
from unicorn import *
from unicorn.x86_const import *
import pefile

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()

mu = Uc(UC_ARCH_X86, UC_MODE_64)

# Pre-map image area
IMAGE_SIZE = 0x3000000
mu.mem_map(IB, IMAGE_SIZE)
mu.mem_write(IB, b'\x00' * IMAGE_SIZE)
for s in pe.sections:
    va = IB + s.VirtualAddress
    sec_bytes = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    mu.mem_write(va, sec_bytes)

# Pre-map a wide stack + scratch region
STACK_LOW = 0x7fff_0000_0000
STACK_SIZE = 0x4000_0000  # 1GB
mu.mem_map(STACK_LOW, STACK_SIZE)
# Fill scratch stub
SCRATCH = 0x1000_0000
mu.mem_map(SCRATCH, 0x10000)
mu.mem_write(SCRATCH, b'\xc3' * 0x10000)  # RET fills

rsp_init = STACK_LOW + STACK_SIZE // 2
r12_init = rsp_init + 8

# Fill stack region with SCRATCH pointers so any call [rsp+X] returns via RET
scratch_le = SCRATCH.to_bytes(8, 'little')
# Write in chunks within the mapped stack range
fill_chunk = scratch_le * 10000  # 80KB chunk
fill_pos = rsp_init - 0x1000000
while fill_pos < rsp_init + 0x1000000:
    if fill_pos >= STACK_LOW and fill_pos + len(fill_chunk) <= STACK_LOW + STACK_SIZE:
        mu.mem_write(fill_pos, fill_chunk)
    fill_pos += len(fill_chunk)

# Also pre-map other regions that might be read
# Low kernel-mode region around 0x140003DC3 (dispatcher base targets)
# Already mapped as part of IB region

VIP_SEED = 0x43dfaad29144ae98
mu.mem_write(r12_init, VIP_SEED.to_bytes(8, 'little'))
BASE = 0x140003DC3
mu.mem_write(r12_init + 0xc0, BASE.to_bytes(8, 'little'))

mu.reg_write(UC_X86_REG_RSP, rsp_init)
mu.reg_write(UC_X86_REG_R12, r12_init)

trace = []
step_count = 0
MAX_STEPS = 500000
unique_insns = set()

def hook_code(uc, address, size, user_data):
    global step_count
    step_count += 1
    unique_insns.add(address)
    if size == 2:
        b = bytes(uc.mem_read(address, 2))
        if b == b'\xff\xe0':
            rax = uc.reg_read(UC_X86_REG_RAX)
            trace.append((address, rax))
    if step_count > MAX_STEPS:
        uc.emu_stop()

mu.hook_add(UC_HOOK_CODE, hook_code)

def hook_mem_unmapped(uc, access, address, size, value, user_data):
    """Lazy-map any accessed page."""
    page = address & ~0xFFF
    page_size = (((size + (address - page)) + 0xFFF) & ~0xFFF)
    try:
        uc.mem_map(page, max(0x1000, page_size))
        # Fill with SCRATCH pointers for stack-like reads
        if access in (UC_MEM_READ_UNMAPPED, UC_MEM_FETCH_UNMAPPED):
            fill = SCRATCH.to_bytes(8, 'little') * (max(0x1000, page_size) // 8)
            uc.mem_write(page, fill)
    except UcError:
        pass
    return True

mu.hook_add(UC_HOOK_MEM_READ_UNMAPPED | UC_HOOK_MEM_WRITE_UNMAPPED | UC_HOOK_MEM_FETCH_UNMAPPED, hook_mem_unmapped)

try:
    mu.emu_start(0x142517718, 0, timeout=600_000_000, count=MAX_STEPS)
except UcError as e:
    print(f'UC stopped: {e} after {step_count} instructions')

print(f'\nExecuted {step_count} instructions')
print(f'Unique instruction addresses visited: {len(unique_insns)}')
print(f'Handler transitions (jmp rax): {len(trace)}')

unique_handlers = set()
for src, dst in trace:
    unique_handlers.add(dst)
print(f'Unique handler entries visited: {len(unique_handlers)}')

print(f'\nFirst 30 transitions:')
for i, (src, dst) in enumerate(trace[:30]):
    print(f'  Step {i+1}: {hex(src)} -> {hex(dst)}')

OUT = r'C:\Users\user\Downloads\eac\DRIVER_ENTRY_DYNAMIC_EXEC.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# DriverEntry VMP chain — DYNAMIC EMULATION (unicorn, extended)\n\n')
    f.write(f'- Instructions executed: {step_count}\n')
    f.write(f'- Unique instruction addresses: {len(unique_insns)}\n')
    f.write(f'- Handler transitions: {len(trace)}\n')
    f.write(f'- Unique handler entries: {len(unique_handlers)}\n\n')
    f.write(f'## Handler transition trace\n\n| # | From | → | To |\n|---|---|---|---|\n')
    for i, (src, dst) in enumerate(trace):
        f.write(f'| {i+1} | `{hex(src)}` | → | `{hex(dst)}` |\n')
print(f'\n-> {OUT}')
