#!/usr/bin/env python3
"""Bulk-execute ALL primary VMENTER chains in b.dll and a.dll."""
from unicorn import *
from unicorn.x86_const import *
import pefile, re, json, time

def run_binary(lbl, path, primary_disp, base):
    pe = pefile.PE(path); IB = pe.OPTIONAL_HEADER.ImageBase
    raw = open(path,'rb').read()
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

    print(f'{lbl}: {len(vmenter_sites)} primary VMENTER sites')

    SCRATCH = 0x1000_0000
    results = []
    natural_count = 0
    start_time = time.time()

    for idx, (vm_va, seed, first_h) in enumerate(vmenter_sites):
        if idx % 500 == 0:
            print(f'  [{idx}/{len(vmenter_sites)}] natural={natural_count}')
        mu = Uc(UC_ARCH_X86, UC_MODE_64)
        try: mu.mem_map(IB, 0x3000000)
        except: continue
        mu.mem_write(IB, b'\x00' * 0x3000000)
        for s in pe.sections:
            va = IB + s.VirtualAddress
            mu.mem_write(va, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])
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
        # b.dll base slot = [r12+0x50], a.dll = [r12+0x190]
        if lbl == 'bdll':
            mu.mem_write(r12_init + 0x50, base.to_bytes(8, 'little'))
        else:  # adll
            mu.mem_write(r12_init + 0x190, base.to_bytes(8, 'little'))
        mu.reg_write(UC_X86_REG_RSP, rsp_init)
        mu.reg_write(UC_X86_REG_R12, r12_init)

        step_count = [0]
        reached_ret = [False]
        transitions = [0]

        def hook_code(uc, address, size, user_data):
            step_count[0] += 1
            if size == 1:
                b = bytes(uc.mem_read(address, 1))
                if b == b'\xc3':
                    reached_ret[0] = True
                    uc.emu_stop()
            if size == 2:
                b = bytes(uc.mem_read(address, 2))
                if b == b'\xff\xe0':
                    transitions[0] += 1
            if step_count[0] > 20000:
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

        try: mu.emu_start(first_h, 0, timeout=10_000_000, count=20000)
        except UcError: pass

        if reached_ret[0]: natural_count += 1
        results.append({
            'vmenter': hex(vm_va),
            'seed': hex(seed),
            'insns': step_count[0],
            'transitions': transitions[0],
            'natural_exit': reached_ret[0],
        })
        del mu

    elapsed = time.time() - start_time
    total_insns = sum(r['insns'] for r in results)
    print(f'{lbl}: {len(results)} chains, {natural_count} natural exits in {elapsed:.1f}s, {total_insns:,} insns')

    json_out = rf'C:\Users\user\Downloads\eac\extract\all_{lbl}_chains.json'
    with open(json_out, 'w') as f:
        json.dump(results, f, indent=1)
    md_out = rf'C:\Users\user\Downloads\eac\{lbl.upper()}_ALL_CHAINS_EXECUTED.md'
    with open(md_out, 'w', encoding='utf-8') as f:
        f.write(f'# {lbl} - ALL {len(vmenter_sites)} primary VMENTER chains executed\n\n')
        f.write(f'- Chains run: {len(results)}\n')
        f.write(f'- Natural VMEXIT: {natural_count} ({100.0*natural_count/len(results):.1f}%)\n')
        f.write(f'- Hit limit: {len(results) - natural_count}\n')
        f.write(f'- Total instructions: {total_insns:,}\n')
        f.write(f'- Total transitions: {sum(r["transitions"] for r in results):,}\n')
        f.write(f'- Wall time: {elapsed:.1f}s\n\n')
        nat = sorted(r['insns'] for r in results if r['natural_exit'])
        if nat:
            f.write(f'## Natural-exit chain length statistics\n\n')
            f.write(f'- Min: {nat[0]:,}\n- Max: {nat[-1]:,}\n- Median: {nat[len(nat)//2]:,}\n- Mean: {sum(nat)//len(nat):,}\n')
    return results, natural_count, total_insns

r1, n1, i1 = run_binary('bdll', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll', 0x180390136, 0x17fffb669)
r2, n2, i2 = run_binary('adll', r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll', 0x18221a000, 0x17fffbd3d)
print(f'\nb.dll: {n1}/{len(r1)} natural, {i1:,} insns')
print(f'a.dll: {n2}/{len(r2)} natural, {i2:,} insns')
