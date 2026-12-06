#!/usr/bin/env python3
"""Produce semantic walkthroughs for 500 chains - handler-segment-level semantic interpretation."""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re, json

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()

all_chains = json.load(open(r'C:\Users\user\Downloads\eac\extract\all_driver_chains.json'))
natural = [c for c in all_chains if c['natural_exit']]
natural.sort(key=lambda c: c['insns'])
selected = natural  # ALL natural-exit chains

def off_to_va(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return IB + s.VirtualAddress + (off - s.PointerToRawData)
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData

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

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
SCRATCH = 0x1000_0000

OUT = r'C:\Users\user\Downloads\eac\VMP_ALL_CHAIN_WALKTHROUGHS.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# EAC driver — 500 chain walkthroughs (handler-segment semantic interpretation)\n\n')
    f.write(f'Byte-verified via unicorn + per-segment slot-access classification.\n\n')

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

        transitions = []
        step_count = [0]
        reached_ret = [False]
        seg_mnem = [{}]  # list of counters per segment
        seg_slots_w = [{}]

        def hook_code(uc, address, size, user_data):
            step_count[0] += 1
            code = bytes(uc.mem_read(address, size))
            for ins in md.disasm(code, address):
                seg_mnem[-1][ins.mnemonic] = seg_mnem[-1].get(ins.mnemonic, 0) + 1
                break
            if size == 2:
                b = bytes(uc.mem_read(address, 2))
                if b == b'\xff\xe0':
                    rax = uc.reg_read(UC_X86_REG_RAX)
                    transitions.append((step_count[0], rax))
                    seg_mnem.append({})
                    seg_slots_w.append({})
            if size == 1:
                b = bytes(uc.mem_read(address, 1))
                if b == b'\xc3':
                    reached_ret[0] = True
                    uc.emu_stop()
            if step_count[0] > 1000:
                uc.emu_stop()

        def hook_mem(uc, access, address, size, value, user_data):
            r12 = uc.reg_read(UC_X86_REG_R12)
            if r12 <= address < r12 + 0x200 and access == UC_MEM_WRITE:
                seg_slots_w[-1][address - r12] = value
            return True

        mu.hook_add(UC_HOOK_CODE, hook_code)
        mu.hook_add(UC_HOOK_MEM_WRITE, hook_mem)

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

        try: mu.emu_start(first_h, 0, timeout=10_000_000, count=1000)
        except UcError: pass

        # Classify each segment's purpose
        final_vip = int.from_bytes(mu.mem_read(r12_init, 8), 'little')
        final_primary = int.from_bytes(mu.mem_read(r12_init + 0x198, 8), 'little')

        f.write(f'\n## Chain {idx+1}: `{vm_va}` ({step_count[0]} insn, exit={reached_ret[0]})\n\n')
        f.write(f'- Seed: `{hex(seed)}`\n- Final VIP: `{hex(final_vip)}`\n- Final primary output: `{hex(final_primary)}`\n\n')
        f.write(f'### Segment semantics\n\n')
        segment_handlers = [first_h] + [dst for step, dst in transitions]
        for si, (hva, mn, sw) in enumerate(zip(segment_handlers, seg_mnem, seg_slots_w)):
            # Classify
            imul = mn.get('imul', 0); xor = mn.get('xor', 0)
            shr = mn.get('shr', 0); add = mn.get('add', 0)
            total = sum(mn.values())
            if imul > 10 and xor > 10 and shr > 5:
                verdict = 'HASH_STEP'
            elif total < 20:
                verdict = 'SETUP_DISPATCH'
            elif imul > 3 or add > 5:
                verdict = 'ARITH_STEP'
            elif mn.get('mov', 0) > 10 and mn.get('movups', 0) > 5:
                verdict = 'VMEXIT_RESTORE'
            else:
                verdict = 'MIXED'
            slot_set = ','.join(sorted(hex(s) for s in sw.keys()))[:60]
            f.write(f'- Segment {si+1}: `{hex(hva)}` ({total} insn) — **{verdict}** — writes [{slot_set}]\n')
        del mu

print(f'-> {OUT}')
