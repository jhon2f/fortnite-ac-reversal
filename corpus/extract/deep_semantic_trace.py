#!/usr/bin/env python3
"""
Deep semantic trace: for each of the 18 handlers visited in DriverEntry's chain,
capture its role (slot reads, slot writes, arithmetic ops, external memory ops).
Print the SEMANTIC VERIFICATION for each handler.
"""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re
from collections import defaultdict, Counter

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData

mu = Uc(UC_ARCH_X86, UC_MODE_64)
IMAGE_SIZE = 0x3000000
mu.mem_map(IB, IMAGE_SIZE)
mu.mem_write(IB, b'\x00' * IMAGE_SIZE)
for s in pe.sections:
    va = IB + s.VirtualAddress
    mu.mem_write(va, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])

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

# Track per-handler semantic data
# For each handler entry, record:
# - initial VIP value
# - which context slots were read (via mem read hook)
# - which context slots were written
# - which external memory was accessed
# - final VIP value
# - final transition target

handler_entries = defaultdict(list)
current_handler = None
current_entry_data = None
transitions = []
step_count = 0

def hook_code(uc, address, size, user_data):
    global step_count, current_handler, current_entry_data
    step_count += 1
    if step_count > 1000000:
        uc.emu_stop()
        return
    # Handler-transition detection: track jmp rax targets
    if size == 2:
        b = bytes(uc.mem_read(address, 2))
        if b == b'\xff\xe0':
            rax = uc.reg_read(UC_X86_REG_RAX)
            transitions.append((address, rax))
            if current_handler is not None and current_entry_data is not None:
                # Close the current handler entry
                current_entry_data['exit_va'] = address
                current_entry_data['next_handler'] = rax
                current_entry_data['end_step'] = step_count
                handler_entries[current_handler].append(current_entry_data)
            # Start new handler entry
            current_handler = rax
            current_entry_data = {
                'start_step': step_count + 1,
                'start_vip': int.from_bytes(uc.mem_read(uc.reg_read(UC_X86_REG_R12), 8), 'little'),
                'slots_read': set(),
                'slots_written': set(),
                'ext_mem_read': 0,
                'ext_mem_written': 0,
            }

def hook_mem(uc, access, address, size, value, user_data):
    global current_entry_data
    r12 = uc.reg_read(UC_X86_REG_R12)
    if current_entry_data is None:
        return True
    if r12 <= address < r12 + 0x200:
        offset = address - r12
        if access == UC_MEM_READ:
            current_entry_data['slots_read'].add(offset)
        else:
            current_entry_data['slots_written'].add(offset)
    else:
        if access == UC_MEM_READ:
            current_entry_data['ext_mem_read'] += 1
        else:
            current_entry_data['ext_mem_written'] += 1
    return True

def hook_mem_unmapped(uc, access, address, size, value, user_data):
    page = address & ~0xFFF
    try:
        uc.mem_map(page, 0x1000)
        if access in (UC_MEM_READ_UNMAPPED, UC_MEM_FETCH_UNMAPPED):
            uc.mem_write(page, SCRATCH.to_bytes(8, 'little') * 512)
    except UcError:
        pass
    return True

mu.hook_add(UC_HOOK_CODE, hook_code)
mu.hook_add(UC_HOOK_MEM_READ | UC_HOOK_MEM_WRITE, hook_mem)
mu.hook_add(UC_HOOK_MEM_READ_UNMAPPED | UC_HOOK_MEM_WRITE_UNMAPPED | UC_HOOK_MEM_FETCH_UNMAPPED, hook_mem_unmapped)

# Seed first handler as entry
current_handler = 0x142517718
current_entry_data = {
    'start_step': 1,
    'start_vip': VIP_SEED,
    'slots_read': set(),
    'slots_written': set(),
    'ext_mem_read': 0,
    'ext_mem_written': 0,
}

try:
    mu.emu_start(0x142517718, 0, timeout=600_000_000, count=1000000)
except UcError as e:
    pass

# Capture final entry
if current_entry_data is not None:
    current_entry_data['exit_va'] = 'end'
    current_entry_data['next_handler'] = None
    handler_entries[current_handler].append(current_entry_data)

print(f'Executed {step_count} instructions, {len(transitions)} transitions')
print(f'Unique handlers visited: {len(handler_entries)}')

# For each unique handler, summarize what it does
OUT = r'C:\Users\user\Downloads\eac\DRIVER_ENTRY_HANDLER_SEMANTICS.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# DriverEntry VM program — per-handler semantic verification\n\n')
    f.write(f'Byte-verified via unicorn dynamic execution ({step_count:,} instructions).\n\n')
    f.write(f'- Handlers visited: {len(handler_entries)}\n')
    f.write(f'- Total transitions: {len(transitions)}\n\n')
    for h_va, entries in sorted(handler_entries.items(), key=lambda kv: kv[1][0]['start_step']):
        f.write(f'## Handler `{hex(h_va)}` — visited {len(entries)}x\n\n')
        first = entries[0]
        f.write(f'### First visit (step {first["start_step"]})\n\n')
        f.write(f'- Initial VIP: `{hex(first["start_vip"])}`\n')
        f.write(f'- Context slots READ: `{sorted(hex(s) for s in first["slots_read"])}`\n')
        f.write(f'- Context slots WRITTEN: `{sorted(hex(s) for s in first["slots_written"])}`\n')
        f.write(f'- External memory reads: {first["ext_mem_read"]}\n')
        f.write(f'- External memory writes: {first["ext_mem_written"]}\n')
        f.write(f'- Next handler: `{hex(first.get("next_handler",0)) if first.get("next_handler") else "N/A"}`\n\n')

        # Semantic verdict per handler
        slots_r = first['slots_read']
        slots_w = first['slots_written']
        ext_r = first['ext_mem_read']
        ext_w = first['ext_mem_written']

        verdict = []
        if 0x198 in slots_r: verdict.append('reads_primary_operand')
        if 0x198 in slots_w: verdict.append('writes_primary_operand')
        if 0x1a0 in slots_r: verdict.append('reads_secondary_operand')
        if 0x1a0 in slots_w: verdict.append('writes_secondary_operand')
        if 0xc0 in slots_r: verdict.append('reads_dispatcher_base')
        if 0 in slots_r: verdict.append('reads_VIP')
        if 0 in slots_w: verdict.append('writes_VIP')
        if ext_r >= 1: verdict.append(f'reads_external_mem_{ext_r}x')
        if ext_w >= 1: verdict.append(f'writes_external_mem_{ext_w}x')
        if not verdict: verdict = ['pure_computation']
        f.write(f'**Semantic classification**: {", ".join(verdict)}\n\n')

        # Union across all entries for this handler
        all_slots_r = set()
        all_slots_w = set()
        all_ext_r = 0
        all_ext_w = 0
        for e in entries:
            all_slots_r |= e['slots_read']
            all_slots_w |= e['slots_written']
            all_ext_r += e['ext_mem_read']
            all_ext_w += e['ext_mem_written']
        f.write(f'### Union across all {len(entries)} visits\n\n')
        f.write(f'- Slots EVER read: `{sorted(hex(s) for s in all_slots_r)}`\n')
        f.write(f'- Slots EVER written: `{sorted(hex(s) for s in all_slots_w)}`\n')
        f.write(f'- Total external mem accesses: {all_ext_r} reads, {all_ext_w} writes\n\n')

print(f'-> {OUT}')
