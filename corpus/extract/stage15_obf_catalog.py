#!/usr/bin/env python3
"""
Stage 15 — catalog EVERY inline-obf (movabs rax, K; imul rax, rSEED;
mov rDST, [rip+T]; sub rDST, rax) site across all 3 PEs.

Produces a JSON per binary with: site_va, const64, seed_reg, table_va,
table_value. Later stages can plug in captured seed values to resolve
each site to its real string/import pointer.
"""
import pefile, capstone, struct, re, json
from pathlib import Path

OUT = Path(r'C:\Users\user\Downloads\eac\extract\obf_catalog')
OUT.mkdir(parents=True, exist_ok=True)

BINS = [
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll', 'adll'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',        'bdll'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',        'driver'),
]

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

for fname, label in BINS:
    print(f'\n=== {label}: {fname} ===')
    raw = open(fname, 'rb').read()
    pe  = pefile.PE(fname, fast_load=True)
    IB  = pe.OPTIONAL_HEADER.ImageBase
    text = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
    tva  = IB + text.VirtualAddress
    tbytes = text.get_data()

    def va_to_off(va):
        rva = va - IB
        for s in pe.sections:
            if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                return rva - s.VirtualAddress + s.PointerToRawData
        return None
    def read_q(va):
        o = va_to_off(va)
        if o is None or o + 8 > len(raw): return None
        return struct.unpack('<Q', raw[o:o+8])[0]

    # Byte pattern:
    #  48 B8 KK KK KK KK KK KK KK KK     movabs rax, K       (10)
    #  48 0F AF C? / 49 0F AF C?         imul rax, r??       (4)
    #  48/4C 8B ?? d0 d1 d2 d3           mov rDST, [rip+disp](7)
    #  48/49 29 C?                       sub rDST, rax       (3)
    # Total 24 bytes - pattern walker
    prelude = re.compile(
        rb'\x48\xb8(?P<K>.{8})\x48\x0f\xaf(?P<imul_mr>[\xc0-\xcf])',
        re.DOTALL
    )

    IMUL_REGS = {
        0xC0:'rax', 0xC1:'rcx', 0xC2:'rdx', 0xC3:'rbx',
        0xC4:'rsp', 0xC5:'rbp', 0xC6:'rsi', 0xC7:'rdi',
    }
    IMUL_REGS_EXT = {
        0xC0:'r8', 0xC1:'r9', 0xC2:'r10', 0xC3:'r11',
        0xC4:'r12', 0xC5:'r13', 0xC6:'r14', 0xC7:'r15',
    }

    sites = []
    for m in prelude.finditer(tbytes):
        off = m.start()
        va  = tva + off
        K   = struct.unpack('<Q', m.group('K'))[0]
        imul_mr = m.group('imul_mr')[0]
        # Two byte sequences: 48 0F AF Cx (reg 0-7) or 49 0F AF Cx (r8-15)
        # We matched 48 0F AF only, so this is the non-REX.B form (rax, rax-rdi)
        seed_reg = IMUL_REGS.get(imul_mr, '?')
        sites.append({
            'va': va, 'K': K, 'seed_reg': seed_reg,
            'imul_variant': 'low',
        })
    # Also match the 49 0F AF Cx (REX.B set, seed is r8-r15) variant
    prelude2 = re.compile(
        rb'\x48\xb8(?P<K>.{8})\x49\x0f\xaf(?P<imul_mr>[\xc0-\xcf])',
        re.DOTALL
    )
    for m in prelude2.finditer(tbytes):
        off = m.start()
        va  = tva + off
        K   = struct.unpack('<Q', m.group('K'))[0]
        imul_mr = m.group('imul_mr')[0]
        seed_reg = IMUL_REGS_EXT.get(imul_mr, '?')
        sites.append({
            'va': va, 'K': K, 'seed_reg': seed_reg,
            'imul_variant': 'high',
        })

    # For each site, disassemble forward 20 bytes to try to extract
    # the base-table RIP-relative mov that follows.
    enriched = 0
    for s in sites:
        off = va_to_off(s['va'])
        if off is None: continue
        chunk = raw[off:off + 40]
        try:
            insns = list(md.disasm(chunk, s['va']))
        except: continue
        # Look at insn[2] (after movabs + imul)
        if len(insns) < 3: continue
        n3 = insns[2]
        if n3.mnemonic != 'mov' or '[rip' not in n3.op_str: continue
        mm = re.search(r'rip\s*([-+])\s*(0x[0-9a-fA-F]+)', n3.op_str)
        if not mm: continue
        sign = 1 if mm.group(1) == '+' else -1
        disp = int(mm.group(2), 16) * sign
        base_va = n3.address + n3.size + disp
        base_val = read_q(base_va)
        s['base_tbl_va']  = base_va
        s['base_tbl_val'] = base_val
        s['dst_reg']      = n3.op_str.split(',')[0].strip()
        enriched += 1

    out = OUT / f'{label}_obf_sites.json'
    out.write_text(json.dumps({
        'binary': label,
        'total_sites': len(sites),
        'enriched_with_table_ptr': enriched,
        'sites': [{k: (hex(v) if isinstance(v, int) else v) for k, v in s.items()} for s in sites]
    }, indent=2))
    print(f'  Sites found : {len(sites)}')
    print(f'  With base-tbl: {enriched}')
    print(f'  -> {out}')

    # Also print seed-register histogram
    from collections import Counter
    sreg = Counter(s['seed_reg'] for s in sites)
    print(f'  Seed-register distribution: {dict(sreg)}')

print('\n[+] Catalog complete')
