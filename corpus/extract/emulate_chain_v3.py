#!/usr/bin/env python3
"""Emulate DriverEntry chain and capture all unique handlers visited."""
from unicorn import *
from unicorn.x86_const import *
import pefile

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()

mu = Uc(UC_ARCH_X86, UC_MODE_64)
IMAGE_SIZE = 0x3000000
mu.mem_map(IB, IMAGE_SIZE)
mu.mem_write(IB, b'\x00' * IMAGE_SIZE)
for s in pe.sections:
    va = IB + s.VirtualAddress
    sec_bytes = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    mu.mem_write(va, sec_bytes)

STACK_LOW = 0x7fff_0000_0000
STACK_SIZE = 0x4000_0000
mu.mem_map(STACK_LOW, STACK_SIZE)
SCRATCH = 0x1000_0000
mu.mem_map(SCRATCH, 0x10000)
mu.mem_write(SCRATCH, b'\xc3' * 0x10000)

rsp_init = STACK_LOW + STACK_SIZE // 2
r12_init = rsp_init + 8

scratch_le = SCRATCH.to_bytes(8, 'little')
fill_chunk = scratch_le * 10000
fill_pos = rsp_init - 0x1000000
while fill_pos < rsp_init + 0x1000000:
    if fill_pos >= STACK_LOW and fill_pos + len(fill_chunk) <= STACK_LOW + STACK_SIZE:
        mu.mem_write(fill_pos, fill_chunk)
    fill_pos += len(fill_chunk)

VIP_SEED = 0x43dfaad29144ae98
mu.mem_write(r12_init, VIP_SEED.to_bytes(8, 'little'))
BASE = 0x140003DC3
mu.mem_write(r12_init + 0xc0, BASE.to_bytes(8, 'little'))

mu.reg_write(UC_X86_REG_RSP, rsp_init)
mu.reg_write(UC_X86_REG_R12, r12_init)

trace = []
step_count = 0
MAX_STEPS = 1_000_000
unique_handlers = set()
first_time_seen = {}

def hook_code(uc, address, size, user_data):
    global step_count
    step_count += 1
    if size == 2:
        b = bytes(uc.mem_read(address, 2))
        if b == b'\xff\xe0':
            rax = uc.reg_read(UC_X86_REG_RAX)
            trace.append((address, rax))
            if rax not in first_time_seen:
                first_time_seen[rax] = len(trace)
            unique_handlers.add(rax)
    if step_count > MAX_STEPS:
        uc.emu_stop()

mu.hook_add(UC_HOOK_CODE, hook_code)

def hook_mem_unmapped(uc, access, address, size, value, user_data):
    page = address & ~0xFFF
    page_size = (((size + (address - page)) + 0xFFF) & ~0xFFF)
    try:
        uc.mem_map(page, max(0x1000, page_size))
        if access in (UC_MEM_READ_UNMAPPED, UC_MEM_FETCH_UNMAPPED):
            fill = SCRATCH.to_bytes(8, 'little') * (max(0x1000, page_size) // 8)
            uc.mem_write(page, fill)
    except UcError:
        pass
    return True

mu.hook_add(UC_HOOK_MEM_READ_UNMAPPED | UC_HOOK_MEM_WRITE_UNMAPPED | UC_HOOK_MEM_FETCH_UNMAPPED, hook_mem_unmapped)

try:
    mu.emu_start(0x142517718, 0, timeout=1_200_000_000, count=MAX_STEPS)
except UcError as e:
    print(f'UC stopped: {e} after {step_count} instructions')

print(f'Executed {step_count} instructions')
print(f'Handler transitions: {len(trace)}')
print(f'Unique handlers visited: {len(unique_handlers)}')

# Write final doc
OUT = r'C:\Users\user\Downloads\eac\DRIVER_ENTRY_FULL_HANDLER_SET.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# DriverEntry VM program — ALL reachable handlers (dynamic emulation)\n\n')
    f.write(f'- Instructions executed: {step_count:,}\n')
    f.write(f'- Handler transitions: {len(trace)}\n')
    f.write(f'- Unique handlers visited: {len(unique_handlers)}\n\n')
    f.write(f'## All unique handlers in DriverEntry VM program\n\n')
    f.write(f'| Handler VA | First visited at transition # | Visit count |\n|---|---|---|\n')
    from collections import Counter
    visit_counts = Counter(dst for _, dst in trace)
    for h in sorted(unique_handlers, key=lambda x: first_time_seen[x]):
        f.write(f'| `{hex(h)}` | step {first_time_seen[h]} | {visit_counts[h]}x |\n')
print(f'-> {OUT}')
