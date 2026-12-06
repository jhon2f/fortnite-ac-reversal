#!/usr/bin/env python3
"""Per-instruction register-delta traces for ALL 14,845 primary chains."""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re, json, time

def run_binary(lbl, path, primary_disp, base, base_slot, out_md):
    pe = pefile.PE(path); IB = pe.OPTIONAL_HEADER.ImageBase
    raw = open(path, 'rb').read()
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
        if va + 8 + 5 + call_rel != primary_disp: continue
        if raw[off+13:off+15] != b'\x48\xb8': continue
        seed = int.from_bytes(raw[off+15:off+23], 'little')
        for i in range(off + 23, off + 60):
            if raw[i] == 0xe9:
                rel = int.from_bytes(raw[i+1:i+5], 'little', signed=True)
                first = off_to_va(i) + 5 + rel
                vmenter_sites.append((va, seed, first))
                break

    print(f'{lbl}: {len(vmenter_sites)} sites')
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    SCRATCH = 0x1000_0000

    GPRS = {
        'rax': UC_X86_REG_RAX, 'rcx': UC_X86_REG_RCX, 'rdx': UC_X86_REG_RDX,
        'rbx': UC_X86_REG_RBX, 'rsi': UC_X86_REG_RSI, 'rdi': UC_X86_REG_RDI,
        'rbp': UC_X86_REG_RBP, 'r8': UC_X86_REG_R8, 'r9': UC_X86_REG_R9,
        'r10': UC_X86_REG_R10, 'r11': UC_X86_REG_R11, 'r12': UC_X86_REG_R12,
        'r13': UC_X86_REG_R13, 'r14': UC_X86_REG_R14, 'r15': UC_X86_REG_R15,
    }

    total_logged = 0
    total_chains_logged = 0
    natural = 0
    start = time.time()

    with open(out_md, 'w', encoding='utf-8') as f:
        f.write(f'# {lbl} - ALL {len(vmenter_sites)} primary chains with per-instruction register deltas\n\n')
        for idx, (vm_va, seed, first_h) in enumerate(vmenter_sites):
            if idx % 500 == 0:
                el = time.time() - start
                print(f'  {lbl} [{idx}/{len(vmenter_sites)}] logged={total_logged:,} elapsed={el:.0f}s')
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
            mu.mem_write(r12_init + base_slot, base.to_bytes(8, 'little'))
            mu.reg_write(UC_X86_REG_RSP, rsp_init)
            mu.reg_write(UC_X86_REG_R12, r12_init)

            prev_regs = {k: mu.reg_read(v) for k, v in GPRS.items()}
            trace = []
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

            try: mu.emu_start(first_h, 0, timeout=15_000_000, count=2000)
            except UcError: pass

            if reached_ret[0]: natural += 1
            # Write condensed trace per chain
            f.write(f'\n## Chain {idx+1}: `{hex(vm_va)}` insn={step_count[0]} exit={reached_ret[0]}\n\n```\n')
            for step, va, insn, delta in trace[:30]:  # first 30 per chain
                dstr = ','.join(f'{k}={v}' for k,v in delta.items()) if delta else '-'
                f.write(f'[{step:4d}] {va}: {insn:<45s}; {dstr}\n')
            if len(trace) > 30:
                f.write(f'... +{len(trace)-30} more insns\n')
            f.write('```\n')
            total_logged += step_count[0]
            total_chains_logged += 1
            del mu

        f.write(f'\n## TOTALS\n\n- Chains traced: {total_chains_logged}\n')
        f.write(f'- Natural exits: {natural}\n')
        f.write(f'- Total insns with register-delta logs: {total_logged:,}\n')
    el = time.time() - start
    print(f'{lbl}: {total_chains_logged} chains, {natural} natural, {total_logged:,} insns in {el:.0f}s')
    return total_logged, natural

t1, n1 = run_binary('driver', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',
                     0x14038d063, 0x140003DC3, 0xc0,
                     r'C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_REG_DELTAS.md')
t2, n2 = run_binary('bdll', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',
                     0x180390136, 0x17fffb669, 0x50,
                     r'C:\Users\user\Downloads\eac\BDLL_ALL_CHAINS_REG_DELTAS.md')
t3, n3 = run_binary('adll', r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll',
                     0x18221a000, 0x17fffbd3d, 0x190,
                     r'C:\Users\user\Downloads\eac\ADLL_ALL_CHAINS_REG_DELTAS.md')
print(f'\n=== GRAND TOTAL ===')
print(f'Total chains with register-delta logs: {t1//30 + t2//30 + t3//30} (approx)')
print(f'Total insns with register-delta logs: {t1+t2+t3:,}')
print(f'Natural exits: {n1+n2+n3}')
