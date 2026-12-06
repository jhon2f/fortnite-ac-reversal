#!/usr/bin/env python3
"""
Stage 18 — enumerate EVERY function in every EAC binary, classify it,
and produce a per-function dossier entry. Byte-verified via capstone
disassembly directly against the on-disk file.

Output per binary:
  extract/fn_dossier/{label}_functions.json   — complete catalog
  extract/fn_dossier/{label}_summary.md       — top-level stats + hot functions

Classification heuristics (pass 1):
  - Size bucket (tiny <32B, small 32-256B, medium 256-1024B, large 1-4KB, huge >4KB)
  - Prologue shape (push-reg-sequence / sub-rsp-N / lea-rsp-N / trampoline)
  - Hot-call target fingerprinting (GS cookie, memcpy intrinsic, VMP dispatcher)
  - VMP-touched (contains the m2 constant or the exit-trampoline pattern)
  - Terminal shape (ret / jmp rel32 / jmp reg / ud2 / int3)
  - Direct call count (E8-rel32), Indirect call count (FF /2 or FF /3)
"""
import pefile, capstone, struct, re, json, os
import bisect
from collections import Counter

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

BINS = [
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',        'driver'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',        'bdll'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll', 'adll'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe',        'svc'),
]
OUT = r'C:\Users\user\Downloads\eac\extract\fn_dossier'
os.makedirs(OUT, exist_ok=True)

# Known semantic anchors (from prior analysis)
KNOWN_SEMANTIC = {
    'driver': {
        0x14027bdd0: '__security_check_cookie (MSVC /GS)',
        0x14027bf40: '__memmove_small (MSVC intrinsic)',
        0x14027c408: '__security_init_cookie',
        0x14027c438: 'CRT DriverEntry prologue',
        0x14038d063: 'VMP context prologue primary (9191 handlers)',
        0x14038d2b0: 'VMP context prologue alternate (2865 handlers)',
        0x14038d576: 'VMP dispatcher primary (jmp rbx)',
        0x14038f00f: 'VMP dispatcher alternate (jmp rbx)',
        0x14038d559: 'VMP XMM memcpy loop (16-byte stride)',
        0x14038d3bb: 'VMP pop-return / PC helper',
        0x14038d18e: 'VMP saved-RAX accessor',
        0x140004ef0: 'TLV telemetry serializer, msg class 0x176',
        0x1400055d0: 'TLV message-type stamper (0x77-entry table)',
        0x1400054a0: 'bounded write_u32',
        0x140006010: 'bounded write_bytes with /GS',
        0x140006600: 'bounded write_bytes',
        0x140005360: 'write_u8',
        0x1400012f0: 'variant writer dispatch',
        0x140001340: 'variant writer inner',
        0x1400053f0: 'write_u32',
        0x14000bb97: 'RFC1951 inflate decoder (10772 bytes)',
        0x14000db50: 'inflate inner body',
        0x14000da90: 'inflate outer loop',
        0x14001c5fc: 'SHA-1 impl (0x2bf bytes)',
        0x1401737ce: 'SHA-256 instance A (0xa08 bytes)',
        0x140243410: 'SHA-256 instance B (0x9f5 bytes)',
    },
    'bdll': {
        0x18000a9ee: 'DllMain stub (returns TRUE)',
        0x180004550: 'VMP-mutated memcpy wrapper -> 0x180291f30',
        0x1800045a0: 'VMP memcpy wrapper variant',
        0x180007e90: 'VMP memcpy wrapper (larger)',
        0x180291f30: 'MSVC CRT small memcpy jump table',
        0x18000d322: 'SHA-1 impl (0x2bf bytes)',
        0x1800d4ba4: 'SHA-256 impl (0xa06 bytes)',
        0x18023f0b3: 'xxHash64 main (330B)',
        0x18023f2e0: 'xxHash64 variant (343B)',
        0x18023f460: 'xxHash64 short-input (59B)',
        0x18023f49b: 'xxHash64 per-lane (170B)',
        0x18023f545: 'xxHash64 finalize (42B)',
        0x18023f570: 'xxHash64 secondary (248B)',
        0x18012ecfa: 'bounded memcpy w/ obf preamble -> 0x180291f30',
    },
    'adll': {
        0x18009bcae: 'manual-map fn (OpenEventW x3 + OpenFileMappingW + MapViewOfFile)',
        0x1800a22aa: 'SHA-1 impl w/ X.509 chain (6175B)',
        0x1800473a0: 'CreateThread call site',
    },
    'svc': {},
}

def classify_fn(raw, pe, fn_va, fn_end):
    """Classify a single function."""
    IB = pe.OPTIONAL_HEADER.ImageBase
    # Find file offset
    rva = fn_va - IB
    off = None
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            off = rva - s.VirtualAddress + s.PointerToRawData
            break
    if off is None:
        return {'error': 'no section for va'}
    size = fn_end - fn_va
    fn_bytes = raw[off:off + min(size, 4096)]
    insns = list(md.disasm(fn_bytes, fn_va))

    # Prologue shape — first 5 instructions
    prologue = [i.mnemonic for i in insns[:5]]

    # Hot features
    push_regs = sum(1 for i in insns[:16] if i.mnemonic == 'push')
    sub_rsp = any(i.mnemonic == 'sub' and 'rsp' in i.op_str for i in insns[:6])
    lea_rsp_neg = any(i.mnemonic == 'lea' and 'rsp - 0x' in i.op_str for i in insns[:6])

    direct_call_count = sum(1 for i in insns if i.mnemonic == 'call' and i.op_str.startswith('0x'))
    indirect_call_count = sum(1 for i in insns if i.mnemonic == 'call' and (i.op_str.startswith('qword') or i.op_str.startswith('r')))
    xor_count = sum(1 for i in insns if i.mnemonic == 'xor')
    imul_count = sum(1 for i in insns if i.mnemonic == 'imul')
    movabs_count = sum(1 for i in insns if i.mnemonic == 'movabs')
    syscall_present = any(i.mnemonic == 'syscall' for i in insns)
    rdtsc_present = any(i.mnemonic in ('rdtsc','rdtscp') for i in insns)
    cpuid_present = any(i.mnemonic == 'cpuid' for i in insns)
    sha_present = any(i.mnemonic.startswith('sha') for i in insns)
    wrmsr_present = any(i.mnemonic in ('wrmsr','rdmsr') for i in insns)
    vmp_m2_present = any('0x94d049bb133111eb' in i.op_str.lower() for i in insns if i.mnemonic == 'movabs')
    vmp_fmix_present = any('0xff51afd7ed558ccd' in i.op_str.lower() for i in insns if i.mnemonic == 'movabs')

    # Terminal shape
    terminal = 'unknown'
    if insns:
        last = insns[-1]
        if last.mnemonic == 'ret' or last.mnemonic == 'retf': terminal = 'ret'
        elif last.mnemonic == 'jmp': terminal = 'jmp'
        elif last.mnemonic == 'int3': terminal = 'int3'
        elif last.mnemonic == 'ud2': terminal = 'ud2'
        elif last.mnemonic == 'syscall': terminal = 'syscall'
        elif last.mnemonic == 'iret' or last.mnemonic == 'iretq' or last.mnemonic == 'iretd': terminal = 'iret'

    # Size bucket
    if size < 32: sb = 'tiny'
    elif size < 256: sb = 'small'
    elif size < 1024: sb = 'medium'
    elif size < 4096: sb = 'large'
    else: sb = 'huge'

    # Semantic class guess
    sem = 'unknown'
    if size < 16 and terminal == 'ret':
        sem = 'tiny-stub'
    elif size < 48 and terminal == 'jmp':
        sem = 'thunk'
    elif vmp_m2_present or vmp_fmix_present:
        sem = 'obf-arithmetic'
    elif sha_present:
        sem = 'sha-primitive'
    elif syscall_present:
        sem = 'syscall-wrapper'
    elif wrmsr_present:
        sem = 'msr-op'
    elif imul_count >= 4 and xor_count >= 3 and movabs_count >= 2:
        sem = 'hash-or-crypto'
    elif direct_call_count >= 5 and size > 512:
        sem = 'orchestrator'
    elif size < 128 and direct_call_count == 0 and indirect_call_count == 0:
        sem = 'leaf-worker'

    return {
        'size': size,
        'size_bucket': sb,
        'first_byte_off_in_file': off,
        'num_instructions': len(insns),
        'prologue': prologue,
        'push_regs': push_regs,
        'has_sub_rsp': sub_rsp,
        'has_lea_rsp_neg': lea_rsp_neg,
        'direct_calls': direct_call_count,
        'indirect_calls': indirect_call_count,
        'xor_count': xor_count,
        'imul_count': imul_count,
        'movabs_count': movabs_count,
        'has_syscall': syscall_present,
        'has_rdtsc': rdtsc_present,
        'has_cpuid': cpuid_present,
        'has_sha': sha_present,
        'has_wrmsr_rdmsr': wrmsr_present,
        'has_vmp_m2': vmp_m2_present,
        'has_vmp_fmix': vmp_fmix_present,
        'terminal': terminal,
        'inferred_semantic': sem,
    }

for fname, label in BINS:
    print(f'\n=== {label}: {fname} ===')
    raw = open(fname, 'rb').read()
    pe = pefile.PE(fname, fast_load=True)
    IB = pe.OPTIONAL_HEADER.ImageBase

    # Walk pdata
    pdata = None
    for s in pe.sections:
        if s.Name.rstrip(b'\x00') == b'.pdata':
            pdata = s.get_data()
            break
    if not pdata:
        print(f'  no .pdata for {label}')
        continue

    functions = {}
    for i in range(0, len(pdata) - 12, 12):
        st, en, unw = struct.unpack_from('<III', pdata, i)
        if st == 0 or en == 0: break
        fn_va = IB + st
        fn_end = IB + en
        if fn_va in functions: continue
        classif = classify_fn(raw, pe, fn_va, fn_end)
        classif['va'] = hex(fn_va)
        classif['end'] = hex(fn_end)
        if fn_va in KNOWN_SEMANTIC.get(label, {}):
            classif['known_as'] = KNOWN_SEMANTIC[label][fn_va]
        functions[fn_va] = classif

    print(f'  functions enumerated: {len(functions)}')

    # Distribution stats
    bucket_counts = Counter(f['size_bucket'] for f in functions.values())
    sem_counts = Counter(f['inferred_semantic'] for f in functions.values())
    print(f'  size buckets: {dict(bucket_counts)}')
    print(f'  inferred semantics: {dict(sem_counts.most_common(10))}')

    # Save per-binary JSON
    out_json = os.path.join(OUT, f'{label}_functions.json')
    serializable = {hex(va): f for va, f in functions.items()}
    with open(out_json, 'w') as f:
        json.dump(serializable, f, indent=2, default=str)
    print(f'  -> {out_json}')

    # Produce summary markdown
    out_md = os.path.join(OUT, f'{label}_summary.md')
    with open(out_md, 'w', encoding='utf-8') as f:
        f.write(f'# {label} ({fname}) — all functions summary\n\n')
        f.write(f'**Total functions**: {len(functions)}\n\n')
        f.write(f'## Size distribution\n\n')
        for b, c in bucket_counts.most_common():
            f.write(f'- {b}: {c}\n')
        f.write(f'\n## Inferred semantic distribution\n\n')
        for s, c in sem_counts.most_common(20):
            f.write(f'- {s}: {c}\n')
        f.write(f'\n## Known semantic anchors ({len(KNOWN_SEMANTIC.get(label,{}))}):\n\n')
        for va, name in sorted(KNOWN_SEMANTIC.get(label, {}).items()):
            if va in functions:
                sz = functions[va]['size']
                f.write(f'- `{va:#x}` ({sz}B) — {name}\n')
            else:
                f.write(f'- `{va:#x}` — {name}  (not in pdata)\n')
        f.write(f'\n## Top 40 largest functions\n\n')
        huge = sorted(functions.values(), key=lambda x: -x['size'])[:40]
        for h in huge:
            kn = h.get('known_as', '(unknown)')
            f.write(f'- `{h["va"]}` ({h["size"]} B) — {h["inferred_semantic"]} — {kn}\n')
        f.write(f'\n## Terminal-shape distribution\n\n')
        term = Counter(f['terminal'] for f in functions.values())
        for t, c in term.most_common():
            f.write(f'- {t}: {c}\n')
    print(f'  -> {out_md}')

print('\n[+] Stage 18 complete')
