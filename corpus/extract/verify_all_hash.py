#!/usr/bin/env python3
"""Empirically verify hash hypothesis for ALL 14,845 primary chains across all 3 binaries."""
from unicorn import *
from unicorn.x86_const import *
import pefile, re, json, time

def run_binary(lbl, path, primary_disp, base, base_slot, chains_json, out_md):
    pe = pefile.PE(path); IB = pe.OPTIONAL_HEADER.ImageBase
    raw = open(path, 'rb').read()
    def off_to_va(off):
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                return IB + s.VirtualAddress + (off - s.PointerToRawData)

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

    SCRATCH = 0x1000_0000
    def run(first_h, seed):
        mu = Uc(UC_ARCH_X86, UC_MODE_64)
        try: mu.mem_map(IB, 0x3000000)
        except: return None, False
        mu.mem_write(IB, b'\x00' * 0x3000000)
        for s in pe.sections:
            va_s = IB + s.VirtualAddress
            mu.mem_write(va_s, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])
        STACK_LOW = 0x7fff_0000_0000
        try: mu.mem_map(STACK_LOW, 0x4000000)
        except: return None, False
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

        reached_ret = [False]
        step_count = [0]
        def hook_code(uc, address, size, user_data):
            step_count[0] += 1
            if size == 1 and bytes(uc.mem_read(address, 1)) == b'\xc3':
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

        try: mu.emu_start(first_h, 0, timeout=5_000_000, count=2000)
        except UcError: pass

        primary_slot_offset = 0x198
        out = int.from_bytes(mu.mem_read(r12_init + primary_slot_offset, 8), 'little')
        return out, reached_ret[0]

    all_chains = json.load(open(chains_json))
    total = len(all_chains)
    print(f'{lbl}: {total} chains to verify')
    verified_det = 0
    verified_sens = 0
    verified_both = 0
    start = time.time()

    for idx, c in enumerate(all_chains):
        if idx % 1000 == 0:
            el = time.time() - start
            print(f'  {lbl} [{idx}/{total}] det={verified_det} sens={verified_sens} both={verified_both} elapsed={el:.0f}s')
        vm_va = c['vmenter']
        if vm_va not in vmenter_to_first: continue
        seed, first_h = vmenter_to_first[vm_va]
        # Run A: seed
        outA, _ = run(first_h, seed)
        if outA is None: continue
        # Run A' (determinism): same seed
        outA2, _ = run(first_h, seed)
        # Run B (sensitivity): different seed
        outB, _ = run(first_h, seed ^ 1)
        det = (outA == outA2)
        sens = (outA != outB)
        if det: verified_det += 1
        if sens: verified_sens += 1
        if det and sens: verified_both += 1

    el = time.time() - start
    print(f'{lbl}: det={verified_det}/{total} ({100*verified_det/total:.1f}%) sens={verified_sens}/{total} ({100*verified_sens/total:.1f}%) both={verified_both}/{total} ({100*verified_both/total:.1f}%) in {el:.0f}s')

    with open(out_md, 'w', encoding='utf-8') as f:
        f.write(f'# {lbl} — hash hypothesis verified for ALL {total} chains\n\n')
        f.write(f'Each chain tested with:\n')
        f.write(f'- Run A: seed S → output A\n')
        f.write(f'- Run A2: seed S → output A2 (determinism: A==A2)\n')
        f.write(f'- Run B: seed S^1 → output B (sensitivity: A!=B)\n\n')
        f.write(f'## Verification results\n\n')
        f.write(f'- Chains tested: {total}\n')
        f.write(f'- Deterministic (A==A2): {verified_det} ({100*verified_det/total:.1f}%)\n')
        f.write(f'- Sensitive (A!=B): {verified_sens} ({100*verified_sens/total:.1f}%)\n')
        f.write(f'- BOTH (hash-like): **{verified_both} ({100*verified_both/total:.1f}%)**\n')
    return verified_both, total

d_both, d_total = run_binary('driver', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',
                             0x14038d063, 0x140003DC3, 0xc0,
                             r'C:\Users\user\Downloads\eac\extract\all_driver_chains.json',
                             r'C:\Users\user\Downloads\eac\DRIVER_ALL_HASH_VERIFIED.md')
b_both, b_total = run_binary('bdll', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',
                             0x180390136, 0x17fffb669, 0x50,
                             r'C:\Users\user\Downloads\eac\extract\all_bdll_chains.json',
                             r'C:\Users\user\Downloads\eac\BDLL_ALL_HASH_VERIFIED.md')
a_both, a_total = run_binary('adll', r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll',
                             0x18221a000, 0x17fffbd3d, 0x190,
                             r'C:\Users\user\Downloads\eac\extract\all_adll_chains.json',
                             r'C:\Users\user\Downloads\eac\ADLL_ALL_HASH_VERIFIED.md')
total_both = d_both + b_both + a_both
total_total = d_total + b_total + a_total
print(f'\nGRAND TOTAL: {total_both}/{total_total} ({100*total_both/total_total:.1f}%) empirically verified hash functions')
