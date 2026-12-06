#!/usr/bin/env python3
"""Per-insn semantic walkthroughs for the 1,071 loop-dominated chains."""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re, json

def classify_insn(ins_text):
    if not ins_text: return 'UNKNOWN'
    parts = ins_text.split(None, 1)
    m = parts[0]; op = parts[1] if len(parts) > 1 else ''
    if m == 'mov' and '[r12]' in op: return 'load_VIP' if 'rax' in op.split(',')[0] else 'store_VIP'
    if m == 'mov' and '[r12 +' in op:
        if op.strip().startswith('qword ptr [r12'): return 'store_slot'
        return 'load_slot'
    if m == 'movabs': return 'load_imm64_constant'
    if m == 'add': return 'add_arith'
    if m == 'sub': return 'sub_arith'
    if m == 'imul': return 'multiply_arith'
    if m == 'xor': return 'xor_mix'
    if m in ('shr','shl'): return 'shift_mix'
    if m == 'and': return 'bit_mask'
    if m == 'or': return 'bit_combine'
    if m in ('cmp','test'): return 'compare'
    if m.startswith('set'): return 'set_flag_byte'
    if m.startswith('cmov'): return 'conditional_move'
    if m == 'jmp' and op in ('rax','rbp'): return 'jump_to_computed_address'
    if m == 'lea': return 'compute_effective_address'
    if m == 'ret': return 'return_VMEXIT'
    if m in ('push','pop'): return 'stack_op'
    if m == 'call': return 'call_subroutine'
    return m

def run_binary(lbl, path, primary_disp, base, base_slot, chains_json, out_md):
    pe = pefile.PE(path); IB = pe.OPTIONAL_HEADER.ImageBase
    raw = open(path, 'rb').read()
    def off_to_va(off):
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                return IB + s.VirtualAddress + (off - s.PointerToRawData)

    all_chains = json.load(open(chains_json))
    loop_dom = [c for c in all_chains if not c['natural_exit']]
    print(f'{lbl}: {len(loop_dom)} loop-dominated chains')

    pat = b'\x48\x8d\xa4\x24\x40\xfe\xff\xff\xe8'
    vmenter_to_first = {}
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
                vmenter_to_first[hex(va)] = (seed, first)
                break

    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    SCRATCH = 0x1000_0000
    total_insns = 0

    with open(out_md, 'w', encoding='utf-8') as f:
        f.write(f'# {lbl} — {len(loop_dom)} LOOP-DOMINATED chains per-insn semantic walkthrough\n\n')
        f.write(f'These chains contain internal loops. Traced with 500-insn limit per chain.\n\n')
        for idx, chain in enumerate(loop_dom):
            if idx % 100 == 0: print(f'  [{idx}/{len(loop_dom)}]')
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
            mu.mem_write(r12_init + base_slot, base.to_bytes(8, 'little'))
            mu.reg_write(UC_X86_REG_RSP, rsp_init)
            mu.reg_write(UC_X86_REG_R12, r12_init)

            trace = []
            step_count = [0]

            def hook_code(uc, address, size, user_data):
                code = bytes(uc.mem_read(address, size))
                ins_text = None
                for ins in md.disasm(code, address):
                    ins_text = f'{ins.mnemonic} {ins.op_str}'
                    break
                tag = classify_insn(ins_text)
                rax = uc.reg_read(UC_X86_REG_RAX)
                trace.append((step_count[0]+1, hex(address), ins_text or '???', tag, hex(rax)))
                step_count[0] += 1
                if step_count[0] > 500:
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

            try: mu.emu_start(first_h, 0, timeout=15_000_000, count=500)
            except UcError: pass

            f.write(f'\n## Chain {idx+1}: `{vm_va}` ({step_count[0]} insn, loop-dominated)\n\n```\n')
            for step, va, ins, tag, rax in trace[:40]:
                f.write(f'[{step:4d}] {va}: {ins[:48]:48s} ; {tag} rax={rax}\n')
            if len(trace) > 40:
                f.write(f'... +{len(trace)-40}\n')
            f.write('```\n')
            total_insns += step_count[0]
            del mu
    print(f'{lbl}: {total_insns:,} insns tagged')
    return total_insns

t1 = run_binary('driver', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',
                0x14038d063, 0x140003DC3, 0xc0,
                r'C:\Users\user\Downloads\eac\extract\all_driver_chains.json',
                r'C:\Users\user\Downloads\eac\DRIVER_LOOP_CHAINS_PER_INSN_SEMANTIC.md')
t2 = run_binary('bdll', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',
                0x180390136, 0x17fffb669, 0x50,
                r'C:\Users\user\Downloads\eac\extract\all_bdll_chains.json',
                r'C:\Users\user\Downloads\eac\BDLL_LOOP_CHAINS_PER_INSN_SEMANTIC.md')
t3 = run_binary('adll', r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll',
                0x18221a000, 0x17fffbd3d, 0x190,
                r'C:\Users\user\Downloads\eac\extract\all_adll_chains.json',
                r'C:\Users\user\Downloads\eac\ADLL_LOOP_CHAINS_PER_INSN_SEMANTIC.md')
print(f'\nTotal loop-chain insns tagged: {t1+t2+t3:,}')
