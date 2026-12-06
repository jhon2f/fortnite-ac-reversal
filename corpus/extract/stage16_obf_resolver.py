#!/usr/bin/env python3
"""
Stage 16 — dynamic inline-obf resolver.

For each of the 8,846 catalogued inline-obf sites (stage15 output with
base-tbl ptrs), Unicorn-execute the enclosing function long enough to
capture the seed register value AT the exact moment the imul fires.

Then compute:   real_ptr = base_tbl_value - (K * seed)

Dereference real_ptr to recover:
  - wide/ansi string pointers (-> actual string)
  - IAT entries (-> imported API name)
  - function VAs (-> callee)

Produces: extract/obf_resolved/{adll,bdll,driver}_resolved.json
"""
import pefile, capstone, struct, json
from pathlib import Path
from collections import defaultdict
from unicorn import *
from unicorn.x86_const import *

BINS = [
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll', 'adll'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',        'bdll'),
    # driver comes last — it's PE+ with different quirks
    # (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',       'driver'),
]
OUT = Path(r'C:\Users\user\Downloads\eac\extract\obf_resolved')
OUT.mkdir(parents=True, exist_ok=True)

CAT_DIR = Path(r'C:\Users\user\Downloads\eac\extract\obf_catalog')

# seed register code mapping (Unicorn reg IDs)
SEED_REG_IDS = {
    'rax': UC_X86_REG_RAX, 'rcx': UC_X86_REG_RCX, 'rdx': UC_X86_REG_RDX,
    'rbx': UC_X86_REG_RBX, 'rsp': UC_X86_REG_RSP, 'rbp': UC_X86_REG_RBP,
    'rsi': UC_X86_REG_RSI, 'rdi': UC_X86_REG_RDI,
    'r8':  UC_X86_REG_R8,  'r9':  UC_X86_REG_R9,  'r10': UC_X86_REG_R10,
    'r11': UC_X86_REG_R11, 'r12': UC_X86_REG_R12, 'r13': UC_X86_REG_R13,
    'r14': UC_X86_REG_R14, 'r15': UC_X86_REG_R15,
}

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

def pad4k(x): return (x + 0xFFF) & ~0xFFF

def resolve_wstring(raw, off, maxlen=256):
    """Read a UTF-16LE string from raw bytes starting at off."""
    out = []
    for i in range(0, maxlen*2, 2):
        if off + i + 2 > len(raw): break
        c = struct.unpack_from('<H', raw, off + i)[0]
        if c == 0: break
        if c < 0x20 or c > 0x10FFFF: return None
        out.append(c)
    if not out: return None
    try: return ''.join(chr(c) for c in out)
    except: return None

def resolve_astring(raw, off, maxlen=256):
    out = bytearray()
    for i in range(maxlen):
        if off + i >= len(raw): break
        b = raw[off + i]
        if b == 0: break
        if b < 0x20 or b > 0x7E: return None
        out.append(b)
    if not out: return None
    try: return out.decode('ascii')
    except: return None

for fname, label in BINS:
    print(f'\n=== {label}: {fname} ===')
    raw = open(fname, 'rb').read()
    pe  = pefile.PE(fname, fast_load=False)
    pe.parse_data_directories()
    IB  = pe.OPTIONAL_HEADER.ImageBase
    IMG_SIZE = pe.OPTIONAL_HEADER.SizeOfImage

    # Build IAT-slot -> import-name map
    iat_map = {}
    if hasattr(pe, 'DIRECTORY_ENTRY_IMPORT'):
        for mod in pe.DIRECTORY_ENTRY_IMPORT:
            dll = mod.dll.decode('latin-1', errors='replace')
            for imp in mod.imports:
                nm = imp.name.decode() if imp.name else f'ord_{imp.ordinal}'
                iat_map[imp.address] = f'{dll}!{nm}'
    print(f'[+] {len(iat_map)} IAT entries mapped')

    # Load catalog
    cat_path = CAT_DIR / f'{label}_obf_sites.json'
    cat = json.loads(cat_path.read_text())
    sites = [s for s in cat['sites'] if s.get('base_tbl_val') and s.get('base_tbl_va')]
    print(f'[+] {len(sites)} sites with base-tbl ptrs to resolve')

    # VA -> file offset
    def va_to_off(va):
        rva = va - IB
        for s in pe.sections:
            if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                return rva - s.VirtualAddress + s.PointerToRawData
        return None

    # Group sites by (seed_reg, enclosing-function). We don't have pdata
    # function boundaries for a.dll/b.dll in all cases; walk pdata.
    # Build pdata function table
    pdata = None
    for s in pe.sections:
        nm = s.Name.rstrip(b'\x00').decode('latin-1', errors='replace')
        if nm == '.pdata':
            pdata = s.get_data()
            pdata_rva = s.VirtualAddress
            break
    func_bounds = []   # list of (start_va, end_va)
    if pdata:
        for i in range(0, len(pdata) - 12, 12):
            st, en, _ = struct.unpack_from('<III', pdata, i)
            if st == 0 or en == 0: break
            func_bounds.append((IB + st, IB + en))
        print(f'[+] {len(func_bounds)} pdata function entries')
    func_bounds.sort()
    def find_func(va):
        # binary search
        import bisect
        idx = bisect.bisect_right([f[0] for f in func_bounds], va) - 1
        if idx >= 0 and func_bounds[idx][0] <= va < func_bounds[idx][1]:
            return func_bounds[idx]
        return None

    # Pre-map everything into Unicorn once (we'll reset flags between runs)
    print(f'[+] Preparing Unicorn x86_64...')

    # Run per enclosing function, capturing seed at every imul hit
    resolved = []

    # Group sites by owning function
    sites_by_fn = defaultdict(list)
    orphan_sites = []
    for s in sites:
        va = int(s['va'], 16) if isinstance(s['va'], str) else s['va']
        fb = find_func(va)
        if fb:
            sites_by_fn[fb].append(s)
        else:
            orphan_sites.append(s)

    print(f'[+] {len(sites_by_fn)} functions carry {sum(len(v) for v in sites_by_fn.values())} sites')
    print(f'[+] {len(orphan_sites)} orphan sites (no pdata entry)')

    # Strategy: for each site, do a POST-HOC resolve without actually running
    # the enclosing function. Many sites share the same seed value within a
    # function — that seed is often initialized as an argument (rbx/rdi/rsi),
    # a constant load, or copied from a register.
    #
    # Fallback: scan the first 30 bytes of the enclosing function for a
    # 'mov SEED_REG, rcx' / 'mov SEED_REG, imm32' which tells us the initial
    # seed value or binds it to a function argument.
    #
    # A proper Unicorn trace is expensive (minutes per function). Do a FAST
    # PATH first: for each site, look at the imul's seed_reg, scan backward
    # up to 200 bytes within the same function for the most-recent definition
    # of that register.

    fast_resolved = 0
    for fb, fn_sites in sites_by_fn.items():
        fn_start, fn_end = fb
        off = va_to_off(fn_start)
        if off is None: continue
        fn_bytes = raw[off:off + (fn_end - fn_start)]
        # Disassemble the whole function
        insns = list(md.disasm(fn_bytes, fn_start))
        if not insns: continue
        # For each site, scan backward
        for s in fn_sites:
            site_va = int(s['va'], 16) if isinstance(s['va'], str) else s['va']
            seed_reg = s['seed_reg']
            K = int(s['K'], 16) if isinstance(s['K'], str) else s['K']
            tbl_va = int(s['base_tbl_va'], 16) if isinstance(s['base_tbl_va'], str) else s['base_tbl_va']
            tbl_val = int(s['base_tbl_val'], 16) if isinstance(s['base_tbl_val'], str) else s['base_tbl_val']
            # Find index of imul instruction
            idx = None
            for i, ins in enumerate(insns):
                if ins.address == site_va:
                    # site_va is the movabs; imul is next
                    idx = i + 1
                    break
            if idx is None: continue
            # Scan backward from idx-1 to 0 looking for a def of seed_reg
            seed_val_estimate = None
            seed_binding = '?'
            for j in range(idx - 1, max(0, idx - 100), -1):
                ins = insns[j]
                # 'mov SEED_REG, rcx' — bind to first arg
                if ins.mnemonic == 'mov' and ins.op_str.startswith(f'{seed_reg},'):
                    src = ins.op_str.split(', ')[-1].strip()
                    if src == 'rcx':
                        seed_binding = 'arg1(rcx)'
                        break
                    elif src == 'rdx':
                        seed_binding = 'arg2(rdx)'
                        break
                    elif src.startswith('0x') or src.isdigit():
                        try:
                            seed_val_estimate = int(src, 0) & 0xFFFFFFFFFFFFFFFF
                            seed_binding = f'const=0x{seed_val_estimate:x}'
                            break
                        except: pass
                    else:
                        seed_binding = f'from({src})'
                        break
                # 'movabs SEED_REG, imm64'
                if ins.mnemonic == 'movabs' and ins.op_str.startswith(f'{seed_reg},'):
                    try:
                        src = ins.op_str.split(', ')[-1].strip()
                        seed_val_estimate = int(src, 0) & 0xFFFFFFFFFFFFFFFF
                        seed_binding = f'movabs=0x{seed_val_estimate:x}'
                        break
                    except: pass

            resolution = {
                'site_va': hex(site_va),
                'K': hex(K),
                'seed_reg': seed_reg,
                'seed_binding': seed_binding,
                'tbl_va': hex(tbl_va),
                'tbl_val': hex(tbl_val),
                'fn_start': hex(fn_start),
            }
            if seed_val_estimate is not None:
                real_ptr = (tbl_val - (K * seed_val_estimate)) & 0xFFFFFFFFFFFFFFFF
                resolution['resolved_ptr'] = hex(real_ptr)
                # Dereference attempts
                if real_ptr in iat_map:
                    resolution['dereferenced'] = {'type': 'iat', 'symbol': iat_map[real_ptr]}
                elif IB <= real_ptr < IB + IMG_SIZE:
                    # Try as wide string
                    o = va_to_off(real_ptr)
                    if o is not None:
                        ws = resolve_wstring(raw, o)
                        if ws:
                            resolution['dereferenced'] = {'type': 'wstring', 'value': ws}
                        else:
                            as_ = resolve_astring(raw, o)
                            if as_:
                                resolution['dereferenced'] = {'type': 'astring', 'value': as_}
                            else:
                                resolution['dereferenced'] = {'type': 'raw_ptr', 'offset': o}
                fast_resolved += 1
            resolved.append(resolution)

    out_path = OUT / f'{label}_resolved.json'
    out_path.write_text(json.dumps(resolved, indent=2))
    print(f'\n[+] {len(resolved)} sites recorded')
    print(f'[+] {fast_resolved} resolved to pointers (static scan)')
    print(f'[+] -> {out_path}')

    # Summary of what we learned
    deref_types = defaultdict(int)
    iat_names = []
    strings = []
    for r in resolved:
        d = r.get('dereferenced')
        if d:
            deref_types[d['type']] += 1
            if d['type'] == 'iat':
                iat_names.append(d['symbol'])
            elif d['type'] in ('wstring', 'astring'):
                strings.append(d['value'])
    print(f'\n[+] Dereference results for {label}:')
    for t, c in deref_types.items():
        print(f'    {t}: {c}')
    if iat_names:
        print(f'\n[+] First 10 resolved IAT imports:')
        for n in iat_names[:10]:
            print(f'    {n}')
    if strings:
        print(f'\n[+] First 10 resolved strings:')
        for s in strings[:10]:
            print(f'    {repr(s[:80])}')

print('\n[+] Stage 16 complete')
