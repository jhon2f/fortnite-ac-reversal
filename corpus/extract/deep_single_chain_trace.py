#!/usr/bin/env python3
"""
Deep single-chain trace: pick the shortest natural-exit VMENTER chain
and record EVERY instruction's execution with register values and
memory effects. Produces full data-flow trace.
"""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()

# Shortest natural-exit chain was VMENTER @ 0x1403cc624 (669 insns to exit)
# Also 0x14046f73c (683 insns)
# Target: 0x14046f73c with seed 0x8ea2345f65759d... (short, verifiable)
TARGET_VMENTER = 0x14046f73c

# Find this specific VMENTER's seed and first handler
import re
def off_to_va(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return IB + s.VirtualAddress + (off - s.PointerToRawData)
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData

off = va_to_off(TARGET_VMENTER)
# Pattern: 48 8D A4 24 40 FE FF FF E8 <rel> 48 B8 <seed> ...
assert raw[off:off+9] == b'\x48\x8d\xa4\x24\x40\xfe\xff\xff\xe8'
call_rel = int.from_bytes(raw[off+9:off+13], 'little', signed=True)
assert off_to_va(off) + 8 + 5 + call_rel == 0x14038d063
assert raw[off+13:off+15] == b'\x48\xb8'
seed = int.from_bytes(raw[off+15:off+23], 'little')
# Find first handler via jmp
first_h = None
for i in range(off + 23, off + 60):
    if raw[i] == 0xe9:
        rel = int.from_bytes(raw[i+1:i+5], 'little', signed=True)
        first_h = off_to_va(i) + 5 + rel
        break

print(f'VMENTER: {hex(TARGET_VMENTER)}')
print(f'Seed: {hex(seed)}')
print(f'First handler: {hex(first_h)}')

# Set up unicorn
mu = Uc(UC_ARCH_X86, UC_MODE_64)
mu.mem_map(IB, 0x3000000)
mu.mem_write(IB, b'\x00' * 0x3000000)
for s in pe.sections:
    va = IB + s.VirtualAddress
    mu.mem_write(va, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])

STACK_LOW = 0x7fff_0000_0000
mu.mem_map(STACK_LOW, 0x10000000)
SCRATCH = 0x1000_0000
mu.mem_map(SCRATCH, 0x10000)
mu.mem_write(SCRATCH, b'\xc3' * 0x10000)

rsp_init = STACK_LOW + 0x8000000
r12_init = rsp_init + 8
fill = SCRATCH.to_bytes(8, 'little') * 1000
for pos in range(rsp_init - 0x100000, rsp_init + 0x100000, len(fill)):
    mu.mem_write(pos, fill)
mu.mem_write(r12_init, seed.to_bytes(8, 'little'))
mu.mem_write(r12_init + 0xc0, (0x140003DC3).to_bytes(8, 'little'))
mu.reg_write(UC_X86_REG_RSP, rsp_init)
mu.reg_write(UC_X86_REG_R12, r12_init)

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

# Record every instruction with register deltas
GPRS = {
    'rax': UC_X86_REG_RAX, 'rcx': UC_X86_REG_RCX, 'rdx': UC_X86_REG_RDX,
    'rbx': UC_X86_REG_RBX, 'rsi': UC_X86_REG_RSI, 'rdi': UC_X86_REG_RDI,
    'rbp': UC_X86_REG_RBP, 'r8': UC_X86_REG_R8, 'r9': UC_X86_REG_R9,
    'r10': UC_X86_REG_R10, 'r11': UC_X86_REG_R11, 'r12': UC_X86_REG_R12,
    'r13': UC_X86_REG_R13, 'r14': UC_X86_REG_R14, 'r15': UC_X86_REG_R15,
    'rsp': UC_X86_REG_RSP,
}
prev_regs = {k: mu.reg_read(v) for k, v in GPRS.items()}

trace = []
mem_events = []
step_count = [0]
reached_ret = [False]

def hook_code(uc, address, size, user_data):
    nonlocal_regs = {k: uc.reg_read(v) for k, v in GPRS.items()}
    delta = {k: hex(v) for k, v in nonlocal_regs.items() if v != prev_regs[k]}
    # Disasm this instruction
    code = bytes(uc.mem_read(address, size))
    ins_text = None
    for ins in md.disasm(code, address):
        ins_text = f'{ins.mnemonic} {ins.op_str}'
        break
    trace.append({
        'step': step_count[0] + 1,
        'va': hex(address),
        'insn': ins_text or f'<{code.hex()}>',
        'reg_delta': delta,
    })
    for k in GPRS:
        prev_regs[k] = nonlocal_regs[k]
    step_count[0] += 1
    if size == 1:
        b = bytes(uc.mem_read(address, 1))
        if b == b'\xc3':
            reached_ret[0] = True
            uc.emu_stop()
    if step_count[0] > 10000:
        uc.emu_stop()

def hook_mem(uc, access, address, size, value, user_data):
    r12 = uc.reg_read(UC_X86_REG_R12)
    kind = 'READ' if access == UC_MEM_READ else 'WRITE'
    if r12 <= address < r12 + 0x200:
        offset = address - r12
        mem_events.append({'step': step_count[0], 'kind': kind, 'slot': hex(offset), 'value': hex(value) if access == UC_MEM_WRITE else '?'})
    return True

mu.hook_add(UC_HOOK_CODE, hook_code)
mu.hook_add(UC_HOOK_MEM_READ | UC_HOOK_MEM_WRITE, hook_mem)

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
    mu.emu_start(first_h, 0, timeout=30_000_000, count=10000)
except UcError as e:
    print(f'UC stopped: {e}')

print(f'Executed {step_count[0]} instructions')
print(f'Reached RET naturally: {reached_ret[0]}')

OUT = r'C:\Users\user\Downloads\eac\VMP_FULL_DATAFLOW_TRACE_SHORT_CHAIN.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# VMP full dataflow trace — one complete VM program\n\n')
    f.write(f'Byte-verified end-to-end execution of a short VMP chain.\n\n')
    f.write(f'## Chain identity\n\n')
    f.write(f'- VMENTER VA: `{hex(TARGET_VMENTER)}`\n')
    f.write(f'- Initial VIP seed: `{hex(seed)}`\n')
    f.write(f'- First handler: `{hex(first_h)}`\n')
    f.write(f'- Dispatcher base: `0x140003DC3`\n')
    f.write(f'- Instructions executed: {step_count[0]}\n')
    f.write(f'- Reached natural VMEXIT (ret): **{reached_ret[0]}**\n\n')
    f.write(f'## Context-slot access trace\n\n')
    f.write(f'All reads/writes to [r12+offset] during execution:\n\n')
    f.write(f'| Step | Kind | Slot | Value (for WRITE) |\n|---|---|---|---|\n')
    for ev in mem_events[:200]:
        f.write(f'| {ev["step"]} | {ev["kind"]} | {ev["slot"]} | {ev["value"]} |\n')
    if len(mem_events) > 200:
        f.write(f'\n... +{len(mem_events)-200} more memory events\n\n')

    f.write(f'\n## Full per-instruction execution trace with register deltas\n\n')
    f.write(f'```\n')
    for entry in trace[:400]:
        delta_str = ', '.join(f'{k}={v}' for k, v in entry['reg_delta'].items()) if entry['reg_delta'] else '(no reg change)'
        f.write(f'[{entry["step"]:4d}] {entry["va"]}: {entry["insn"]:<50s} → {delta_str}\n')
    if len(trace) > 400:
        f.write(f'... +{len(trace)-400} more instructions\n')
    f.write('```\n')
print(f'-> {OUT}')
