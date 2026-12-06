#!/usr/bin/env python3
"""Line-by-line narrative walkthroughs for b.dll + a.dll chains."""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re, json

SCRATCH = 0x1000_0000

def interpret_instruction(ins_text, rax_before, rax_after, step):
    parts = ins_text.split(None, 1)
    m = parts[0]
    op = parts[1] if len(parts) > 1 else ''
    if m == 'mov' and op.startswith('rax, qword ptr [r12]'):
        return f"LOAD VIP from VM context[0x0] into rax (rax now = {hex(rax_after)})"
    if m == 'movabs':
        parts2 = op.split(',', 1)
        if len(parts2) == 2:
            reg = parts2[0].strip()
            try:
                v = int(parts2[1].strip(), 16)
                role = ''
                if step <= 15:
                    if reg == 'rcx': role = ' (K1 — VIP advancement constant)'
                    elif reg == 'rdx': role = ' (K2 — operand mixing constant)'
                    elif reg == 'rax': role = ' (K3 — next-handler jump delta)'
                return f"LOAD 64-bit constant {hex(v)} into {reg}{role}"
            except: pass
    if m == 'add': return f"ARITHMETIC ADD — {op}"
    if m == 'xor': return f"XOR MIX — {op} (hash avalanche step)"
    if m in ('shr','shl','sar','rol','ror'): return f"BIT SHIFT — {op}"
    if m == 'imul': return f"MULTIPLY — {op} (hash mixing)"
    if m == 'mov' and 'qword ptr [r12 +' in op:
        parts2 = op.split(',', 1)
        if len(parts2) == 2:
            dst = parts2[0].strip(); src = parts2[1].strip()
            if '[r12' in dst:
                sm = re.search(r'r12 \+ (0x[0-9a-fA-F]+)', dst)
                if sm:
                    slot = sm.group(1); role = ''
                    if slot == '0x198': role = ' (primary operand slot)'
                    elif slot == '0x1a0': role = ' (secondary operand slot)'
                    return f"STORE {src} to VM context[{slot}]{role}"
    if m == 'jmp' and op in ('rax','rbp'):
        return f"JUMP TO COMPUTED ADDRESS — {op} = {hex(rax_before if op=='rax' else 0)}"
    if m == 'ret': return f"RETURN — natural VMEXIT"
    return f"{m.upper()} — {op}"

def run(lbl, path, primary_disp, base, base_slot, chains_json, out_md):
    pe = pefile.PE(path); IB = pe.OPTIONAL_HEADER.ImageBase
    raw = open(path, 'rb').read()
    def off_to_va(off):
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                return IB + s.VirtualAddress + (off - s.PointerToRawData)

    all_chains = json.load(open(chains_json))
    natural = [c for c in all_chains if c['natural_exit']]
    natural.sort(key=lambda c: c['insns'])
    print(f'{lbl}: {len(natural)}')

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
        f.write(f'# {lbl} — ALL {len(natural)} natural-exit chains line-by-line interpreted\n\n')
        for idx, chain in enumerate(natural):
            if idx % 500 == 0: print(f'  [{idx}/{len(natural)}]')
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
                    interp = interpret_instruction(ins_text or '', rax_before, rax_after, step_count[0])
                    trace.append((step_count[0], hex(address), ins_text or '???', interp))
                prev_rax[0] = rax_after
                if size == 1 and bytes(uc.mem_read(address, 1)) == b'\xc3':
                    uc.emu_stop()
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

            f.write(f'\n## Chain {idx+1}: `{vm_va}` (seed={hex(seed)})\n\n')
            for step, va, ins, interp in trace:
                f.write(f'`[{step:3d}] {va}: {ins}`\n> {interp}\n\n')
            del mu

run('bdll', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',
    0x180390136, 0x17fffb669, 0x50,
    r'C:\Users\user\Downloads\eac\extract\all_bdll_chains.json',
    r'C:\Users\user\Downloads\eac\BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md')
run('adll', r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll',
    0x18221a000, 0x17fffbd3d, 0x190,
    r'C:\Users\user\Downloads\eac\extract\all_adll_chains.json',
    r'C:\Users\user\Downloads\eac\ADLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md')
