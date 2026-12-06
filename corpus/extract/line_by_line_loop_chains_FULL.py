#!/usr/bin/env python3
"""Line-by-line narrative for the 1,071 loop-dominated chains."""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re, json

SCRATCH = 0x1000_0000

def interpret_insn(ins_text, rax_before, rax_after, step):
    parts = ins_text.split(None, 1)
    m = parts[0]
    op = parts[1] if len(parts) > 1 else ''
    if m == 'mov' and op.startswith('rax, qword ptr [r12]'):
        return f"LOAD VIP into rax (rax = {hex(rax_after)})"
    if m == 'movabs':
        parts2 = op.split(',', 1)
        if len(parts2) == 2:
            reg = parts2[0].strip()
            try:
                v = int(parts2[1].strip(), 16)
                role = ''
                if step <= 15:
                    if reg == 'rcx': role = ' (K1 — VIP advancement)'
                    elif reg == 'rdx': role = ' (K2 — operand mixing)'
                    elif reg == 'rax': role = ' (K3 — jump delta)'
                return f"LOAD {hex(v)} into {reg}{role}"
            except: pass
    if m == 'add': return f"ADD — {op}"
    if m == 'xor': return f"XOR mix — {op} (hash avalanche)"
    if m in ('shr','shl','sar','rol','ror'): return f"SHIFT — {op}"
    if m == 'imul': return f"MULTIPLY — {op} (hash step)"
    if m == 'jmp' and op in ('rax','rbp'):
        return f"JMP to {hex(rax_before if op=='rax' else 0)}"
    if m == 'ret': return f"RETURN — VMEXIT"
    return f"{m.upper()} — {op}"

def run(lbl, path, primary_disp, base, base_slot, chains_json, out_md):
    pe = pefile.PE(path); IB = pe.OPTIONAL_HEADER.ImageBase
    raw = open(path, 'rb').read()
    def off_to_va(off):
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                return IB + s.VirtualAddress + (off - s.PointerToRawData)

    all_chains = json.load(open(chains_json))
    loop = [c for c in all_chains if not c['natural_exit']]
    print(f'{lbl}: {len(loop)} loop-dominated')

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
    with open(out_md, 'w', encoding='utf-8') as f:
        f.write(f'# {lbl} — {len(loop)} loop-dominated chains line-by-line narrated\n\n')
        for idx, chain in enumerate(loop):
            if idx % 100 == 0: print(f'  [{idx}/{len(loop)}]')
            vm_va = chain['vmenter']
            if vm_va not in vmenter_to_first: continue
            seed, first_h = vmenter_to_first[vm_va]
            mu = Uc(UC_ARCH_X86, UC_MODE_64)
            mu.mem_map(IB, 0x3000000)
            mu.mem_write(IB, b'\x00' * 0x3000000)
            for s in pe.sections:
                va_s = IB + s.VirtualAddress
                mu.mem_write(va_s, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])
            STACK_LOW = 0x7fff_0000_0000
            mu.mem_map(STACK_LOW, 0x4000000)
            mu.mem_map(SCRATCH, 0x10000)
            mu.mem_write(SCRATCH, b'\xc3' * 0x10000)
            rsp_init = STACK_LOW + 0x2000000
            r12_init = rsp_init + 8
            fill = SCRATCH.to_bytes(8, 'little') * 1000
            for pos in range(rsp_init - 0x200000, rsp_init + 0x200000, len(fill)):
                mu.mem_write(pos, fill)
            mu.mem_write(r12_init, seed.to_bytes(8, 'little'))
            mu.mem_write(r12_init + base_slot, base.to_bytes(8, 'little'))
            mu.reg_write(UC_X86_REG_RSP, rsp_init)
            mu.reg_write(UC_X86_REG_R12, r12_init)

            trace = []; step_count = [0]; prev_rax = [0]
            def hook_code(uc, address, size, user_data):
                rax_before = prev_rax[0]
                code = bytes(uc.mem_read(address, size))
                ins_text = None
                for ins in md.disasm(code, address):
                    ins_text = f'{ins.mnemonic} {ins.op_str}'
                    break
                step_count[0] += 1
                rax_after = uc.reg_read(UC_X86_REG_RAX)
                if step_count[0] <= 2000:
                    interp = interpret_insn(ins_text or '', rax_before, rax_after, step_count[0])
                    trace.append((step_count[0], hex(address), ins_text or '???', interp))
                prev_rax[0] = rax_after
                if step_count[0] > 2000: uc.emu_stop()
            mu.hook_add(UC_HOOK_CODE, hook_code)
            def hook_bad(uc, access, address, size, value, user_data):
                page = address & ~0xFFF
                try:
                    uc.mem_map(page, 0x1000)
                    if access in (UC_MEM_READ_UNMAPPED, UC_MEM_FETCH_UNMAPPED):
                        uc.mem_write(page, SCRATCH.to_bytes(8, 'little') * 512)
                except UcError: pass
                return True
            mu.hook_add(UC_HOOK_MEM_READ_UNMAPPED | UC_HOOK_MEM_WRITE_UNMAPPED | UC_HOOK_MEM_FETCH_UNMAPPED, hook_bad)
            try: mu.emu_start(first_h, 0, timeout=15_000_000, count=2000)
            except UcError: pass

            f.write(f'\n## Chain {idx+1}: `{vm_va}` (loop-dominated, seed={hex(seed)})\n\n')
            for step, va, ins, interp in trace:
                f.write(f'`[{step:3d}] {va}: {ins}`\n> {interp}\n\n')
            del mu

run('driver', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',
    0x14038d063, 0x140003DC3, 0xc0,
    r'C:\Users\user\Downloads\eac\extract\all_driver_chains.json',
    r'C:\Users\user\Downloads\eac\DRIVER_LOOP_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md')
run('bdll', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',
    0x180390136, 0x17fffb669, 0x50,
    r'C:\Users\user\Downloads\eac\extract\all_bdll_chains.json',
    r'C:\Users\user\Downloads\eac\BDLL_LOOP_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md')
run('adll', r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll',
    0x18221a000, 0x17fffbd3d, 0x190,
    r'C:\Users\user\Downloads\eac\extract\all_adll_chains.json',
    r'C:\Users\user\Downloads\eac\ADLL_LOOP_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md')
