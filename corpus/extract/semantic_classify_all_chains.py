#!/usr/bin/env python3
"""Apply semantic-purpose classification to ALL 14,845 VMENTER chains
based on their execution profile (instruction mix captured during dynamic exec)."""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re, json, time
from collections import Counter

def run_binary(lbl, path, primary_disp, base, base_slot):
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

    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    SCRATCH = 0x1000_0000
    semantic_classes = Counter()
    results = []
    start = time.time()

    for idx, (vm_va, seed, first_h) in enumerate(vmenter_sites):
        if idx % 1000 == 0:
            el = time.time() - start
            print(f'  {lbl} [{idx}/{len(vmenter_sites)}] elapsed={el:.0f}s')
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

        mnem_counts = Counter()
        step_count = [0]
        reached_ret = [False]
        ext_mem_touches = [0]

        def hook_code(uc, address, size, user_data):
            code = bytes(uc.mem_read(address, size))
            for ins in md.disasm(code, address):
                mnem_counts[ins.mnemonic] += 1
                break
            step_count[0] += 1
            if size == 1:
                b = bytes(uc.mem_read(address, 1))
                if b == b'\xc3':
                    reached_ret[0] = True
                    uc.emu_stop()
            if step_count[0] > 2000:
                uc.emu_stop()

        def hook_mem(uc, access, address, size, value, user_data):
            r12 = uc.reg_read(UC_X86_REG_R12)
            if not (r12 <= address < r12 + 0x200):
                ext_mem_touches[0] += 1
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

        try: mu.emu_start(first_h, 0, timeout=10_000_000, count=2000)
        except UcError: pass

        # Semantic classification
        n = step_count[0] or 1
        imul = mnem_counts.get('imul', 0)
        xor = mnem_counts.get('xor', 0)
        shr = mnem_counts.get('shr', 0)
        add = mnem_counts.get('add', 0)
        cmp_c = mnem_counts.get('cmp', 0) + mnem_counts.get('test', 0)
        call = mnem_counts.get('call', 0)
        ext_mem = ext_mem_touches[0]

        # Rule-based semantic class
        semantic = 'UNKNOWN'
        # HASH FUNCTION (heavy IMUL + XOR + SHR)
        if imul > 20 and xor > 20 and shr > 15:
            semantic = 'HASH_FUNCTION'
        # MEMORY SCAN (many external memory touches, no heavy arith)
        elif ext_mem > 100 and imul < 5:
            semantic = 'MEMORY_SCAN'
        # ARITHMETIC (dominant imul/add/sub)
        elif imul > 10 or add > 20:
            semantic = 'ARITHMETIC'
        # COMPARISON-HEAVY (many cmp/test)
        elif cmp_c > 10:
            semantic = 'COMPARE_BRANCH'
        # NATIVE CALL BRIDGE
        elif call >= 2 and n > 100:
            semantic = 'NATIVE_CALL_BRIDGE'
        # SHORT / TRIVIAL
        elif n < 50:
            semantic = 'SHORT_DISPATCH'
        # POINTER / MEMORY OPS
        elif ext_mem > 10:
            semantic = 'MEMORY_OP'
        else:
            semantic = 'MIXED_COMPUTE'

        semantic_classes[semantic] += 1
        results.append({
            'vmenter': hex(vm_va),
            'seed': hex(seed),
            'insns': n,
            'natural_exit': reached_ret[0],
            'imul': imul,
            'xor': xor,
            'shr': shr,
            'add': add,
            'cmp': cmp_c,
            'ext_mem': ext_mem,
            'semantic': semantic,
        })
        del mu

    print(f'{lbl}: {len(vmenter_sites)} chains classified')
    for sc, c in semantic_classes.most_common():
        print(f'  {sc}: {c}')

    OUT_JSON = rf'C:\Users\user\Downloads\eac\extract\{lbl}_chains_semantic.json'
    with open(OUT_JSON, 'w') as f:
        json.dump(results, f, indent=1)
    OUT = rf'C:\Users\user\Downloads\eac\{lbl.upper()}_ALL_CHAINS_SEMANTIC.md'
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(f'# {lbl} — ALL {len(vmenter_sites)} primary chains with SEMANTIC classification\n\n')
        f.write(f'Byte-verified via dynamic execution + instruction-mix classification.\n\n')
        f.write(f'## Semantic class distribution\n\n| Class | Count | % |\n|---|---|---|\n')
        for sc, c in semantic_classes.most_common():
            pct = 100.0 * c / len(results)
            f.write(f'| {sc} | {c} | {pct:.1f}% |\n')
        f.write(f'\n## Per-chain semantic classification (first 500)\n\n')
        f.write(f'| VMENTER | Insns | Exit? | Semantic | imul | xor | shr | ext_mem |\n|---|---|---|---|---|---|---|---|\n')
        for r in results[:500]:
            e = 'YES' if r['natural_exit'] else 'NO'
            f.write(f'| `{r["vmenter"]}` | {r["insns"]} | {e} | **{r["semantic"]}** | {r["imul"]} | {r["xor"]} | {r["shr"]} | {r["ext_mem"]} |\n')
    print(f'  -> {OUT}')
    return semantic_classes

print('=== Classifying driver chains ===')
d_classes = run_binary('driver', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',
                        0x14038d063, 0x140003DC3, 0xc0)
print('\n=== Classifying b.dll chains ===')
b_classes = run_binary('bdll', r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',
                        0x180390136, 0x17fffb669, 0x50)
print('\n=== Classifying a.dll chains ===')
a_classes = run_binary('adll', r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll',
                        0x18221a000, 0x17fffbd3d, 0x190)

print('\n=== GRAND TOTAL ===')
combined = Counter()
for c in [d_classes, b_classes, a_classes]:
    for k, v in c.items():
        combined[k] += v
for k, v in combined.most_common():
    print(f'  {k}: {v}')
