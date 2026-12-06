#!/usr/bin/env python3
"""Exhaustive 6-mnemonic signature extraction with multiple window/norm choices.
Goal: match prior '103 unique classes' taxonomy.
"""
import pefile, re, struct, json
from collections import Counter
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase

pat = re.compile(
    rb"\x48\x8D\xA4\x24\x40\xFE\xFF\xFF"
    rb"\xE8.{4}"
    rb"\x48\x83\xE4\xF0"
    rb"\x48\x83\xEC\x08"
    rb"\xE9.{4}",
    re.DOTALL,
)

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False

hits = []
for s in pe.sections:
    if not (s.Characteristics & 0x20000000):
        continue
    data = s.get_data()
    sec_va = IB + s.VirtualAddress
    for m in pat.finditer(data):
        hits.append((sec_va + m.start(), s, m.start()))

print(f"Pattern hits: {len(hits)}")

# Try multiple normalization/window combos
def gen_sigs(endpoint, norm_level):
    """endpoint: 'call' (inner E8) or 'jmp' (final E9); norm_level: 0..3"""
    sigs = []
    for va, sec, off in hits:
        data = sec.get_data()
        sec_va = IB + sec.VirtualAddress
        if endpoint == "call":
            end_va = sec_va + off + 8
            end_mn = "call"
            window_end = off + 13
        else:
            end_va = sec_va + off + 21
            end_mn = "jmp"
            window_end = off + 26
        start_off = max(0, off - 80)
        window = data[start_off:window_end]
        base_va = sec_va + start_off
        insns = list(md.disasm(window, base_va))
        idx = None
        for i, ins in enumerate(insns):
            if ins.address == end_va and ins.mnemonic == end_mn:
                idx = i
                break
        if idx is None or idx < 5:
            continue
        tail = insns[idx - 5 : idx + 1]
        parts = []
        for ins in tail:
            op = ins.op_str
            if norm_level >= 3:
                # keep raw
                pass
            if norm_level >= 2:
                # replace long addresses with REL
                op = re.sub(r"0x[0-9a-fA-F]{5,}", "REL", op)
            if norm_level >= 1:
                # replace short immediates too
                op = re.sub(r"0x[0-9a-fA-F]{3,4}", "IMM", op)
                op = re.sub(r"\b\d{3,}\b", "IMM", op)
            if norm_level == 0:
                # MN-only
                parts.append(ins.mnemonic)
            else:
                parts.append(f"{ins.mnemonic} {op}".strip())
        sigs.append(" | ".join(parts))
    return sigs

for endpoint in ("call", "jmp"):
    for lvl in (0, 1, 2, 3):
        sigs = gen_sigs(endpoint, lvl)
        c = Counter(sigs)
        print(f"endpoint={endpoint} norm_lvl={lvl}: records={len(sigs)} unique={len(c)}")

# Zoom into endpoint=jmp lvl=3 raw
print("\n=== endpoint=jmp lvl=3 (no norm) — top 15 ===")
sigs = gen_sigs("jmp", 3)
c = Counter(sigs)
for s, cc in c.most_common(15):
    print(f"{cc:6d}  {s[:150]}")
print(f"\nTotal unique: {len(c)}")
