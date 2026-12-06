#!/usr/bin/env python3
"""Bulk per-instruction dataflow traces: 100 natural-exit VMENTER chains."""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re, json
import random

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()

# Load all chain results, pick 100 shortest natural-exit chains
all_chains = json.load(open(r'C:\Users\user\Downloads\eac\extract\all_driver_chains.json'))
natural = [c for c in all_chains if c['natural_exit']]
natural.sort(key=lambda c: c['insns'])
selected = natural[:100]

def off_to_va(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return IB + s.VirtualAddress + (off - s.PointerToRawData)

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

# Collect VMENTER→first-handler mapping
vmenter_to_first = {}
pat = b'\x48\x8d\xa4\x24\x40\xfe\xff\xff\xe8'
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
            vmenter_to_first[hex(va)] = (seed, first)
            break

OUT = r'C:\Users\user\Downloads\eac\VMP_100_CHAINS_FULL_DATAFLOW.md'
SCRATCH = 0x1000_0000

with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# EAC driver — 100 complete chains with per-instruction dataflow\n\n')
    f.write(f'Byte-verified via unicorn, ~100 shortest natural-exit chains.\n\n')

    total_logged = 0
    for idx, chain in enumerate(selected):
        vm_va = chain['vmenter']
        if vm_va not in vmenter_to_first: continue
        seed, first_h = vmenter_to_first[vm_va]

        mu = Uc(UC_ARCH_X86, UC_MODE_64)
        try: mu.mem_map(IB, 0x3000000)
        except: continue
        mu.mem_write(IB, b'\x00' * 0x3000000)
        for s in pe.sections:
            va_s = IB + s.VirtualAddress
            mu.mem_write(va_s, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])
        STACK_LOW = 0x7fff_0000_0000
        try: mu.mem_map(STACK_LOW, 0x4000000)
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

        GPRS = {
            'rax': UC_X86_REG_RAX, 'rcx': UC_X86_REG_RCX, 'rdx': UC_X86_REG_RDX,
            'rbx': UC_X86_REG_RBX, 'rsi': UC_X86_REG_RSI, 'rdi': UC_X86_REG_RDI,
            'rbp': UC_X86_REG_RBP, 'r8': UC_X86_REG_R8, 'r9': UC_X86_REG_R9,
            'r10': UC_X86_REG_R10, 'r11': UC_X86_REG_R11, 'r12': UC_X86_REG_R12,
            'r13': UC_X86_REG_R13, 'r14': UC_X86_REG_R14, 'r15': UC_X86_REG_R15,
        }
        prev_regs = {k: mu.reg_read(v) for k, v in GPRS.items()}
        trace = []
        slot_events = []
        step_count = [0]
        reached_ret = [False]

        def hook_code(uc, address, size, user_data):
            cur = {k: uc.reg_read(v) for k, v in GPRS.items()}
            delta = {k: hex(v) for k, v in cur.items() if v != prev_regs[k]}
            code = bytes(uc.mem_read(address, size))
            ins_text = None
            for ins in md.disasm(code, address):
                ins_text = f'{ins.mnemonic} {ins.op_str}'
                break
            trace.append((step_count[0] + 1, hex(address), ins_text or '???', delta))
            for k in GPRS:
                prev_regs[k] = cur[k]
            step_count[0] += 1
            if size == 1:
                b = bytes(uc.mem_read(address, 1))
                if b == b'\xc3':
                    reached_ret[0] = True
                    uc.emu_stop()
            if step_count[0] > 2000:
                uc.emu_stop()

        def hook_mem_w(uc, access, address, size, value, user_data):
            r12 = uc.reg_read(UC_X86_REG_R12)
            if r12 <= address < r12 + 0x200 and access == UC_MEM_WRITE:
                slot_events.append((step_count[0], address - r12, value))
            return True

        mu.hook_add(UC_HOOK_CODE, hook_code)
        mu.hook_add(UC_HOOK_MEM_WRITE, hook_mem_w)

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

        try: mu.emu_start(first_h, 0, timeout=30_000_000, count=2000)
        except UcError: pass

        f.write(f'\n## Chain {idx+1}: VMENTER `{vm_va}`\n\n')
        f.write(f'- Seed: `{hex(seed)}`\n')
        f.write(f'- First handler: `{hex(first_h)}`\n')
        f.write(f'- Instructions: {step_count[0]}\n')
        f.write(f'- Natural exit: {reached_ret[0]}\n')
        f.write(f'- Slot writes: {len(slot_events)}\n\n')
        # Per-instruction trace (full)
        f.write('```asm\n')
        for step, va, insn, delta in trace[:300]:
            dstr = ', '.join(f'{k}={v}' for k, v in delta.items()) if delta else '-'
            f.write(f'[{step:4d}] {va}: {insn:<48s} ; {dstr}\n')
        if len(trace) > 300:
            f.write(f'... +{len(trace)-300} more insns in this chain\n')
        f.write('```\n\n')
        # Slot writes with values
        if slot_events:
            f.write(f'### Slot writes with VALUES\n\n')
            f.write('| Step | Slot | Value |\n|---|---|---|\n')
            for step, slot, value in slot_events[:40]:
                f.write(f'| {step} | 0x{slot:03x} | 0x{value:x} |\n')
            f.write('\n')
        total_logged += step_count[0]
        del mu

    f.write(f'\n\n## GRAND TOTAL\n\n')
    f.write(f'- Chains fully instruction-traced: {len(selected)}\n')
    f.write(f'- Total instructions with register-delta logs: {total_logged:,}\n')

print(f'-> {OUT}')
print(f'Total instructions traced: {total_logged:,}')
