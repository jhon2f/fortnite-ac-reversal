#!/usr/bin/env python3
"""Robust 6-mn extraction with multi-offset alignment. Disasm from each possible
start offset and pick the alignment that lands exactly at the known endpoint
AND produces the longest valid insn stream ending there.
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

def align_to_endpoint(data, sec_va, off, endpoint_va, endpoint_mn, start_range=60):
    """Try many starting offsets, return list of instructions ending at endpoint."""
    best = None
    for shift in range(start_range, 4, -1):
        start_off = max(0, off - shift)
        window = data[start_off:off + 26]
        insns = list(md.disasm(window, sec_va + start_off))
        # Does the stream include endpoint?
        for i, ins in enumerate(insns):
            if ins.address == endpoint_va and ins.mnemonic == endpoint_mn:
                # count how many valid insns preceded
                if best is None or i > best[1]:
                    best = (insns[:i+1], i)
                break
    return best[0] if best else None

records = []
for va, sec, off in hits:
    data = sec.get_data()
    sec_va = IB + sec.VirtualAddress
    endpoint_va = sec_va + off + 8  # the inner call to context-save
    insns = align_to_endpoint(data, sec_va, off, endpoint_va, "call")
    if insns is None or len(insns) < 6:
        continue
    tail = insns[-6:]
    # Normalize operands: replace rel addresses but keep reg structure
    parts = []
    for ins in tail:
        op = ins.op_str
        op = re.sub(r"0x[0-9a-fA-F]{5,}", "REL", op)
        op = re.sub(r"0x[0-9a-fA-F]{3,4}", "IMM", op)
        parts.append(f"{ins.mnemonic} {op}".strip())
    full_sig = " | ".join(parts)
    mn_sig = " ".join(ins.mnemonic for ins in tail)
    records.append({
        "va": hex(va),
        "mn_sig": mn_sig,
        "full_sig": full_sig,
    })

print(f"records = {len(records)}")

mn_c = Counter(r["mn_sig"] for r in records)
full_c = Counter(r["full_sig"] for r in records)
print(f"unique MN = {len(mn_c)}")
print(f"unique FULL = {len(full_c)}")

ex_mn = {}
ex_full = {}
for r in records:
    ex_mn.setdefault(r["mn_sig"], r["va"])
    ex_full.setdefault(r["full_sig"], r["va"])

total = len(records)
print("\n=== MN signatures (all) ===")
for i, (s, c) in enumerate(mn_c.most_common(), 1):
    print(f"{i:4d} {c:6d} {100*c/total:6.2f}%  {s}   ex={ex_mn[s]}")

print(f"\n=== FULL signatures (all; {len(full_c)}) ===")
for i, (s, c) in enumerate(full_c.most_common(), 1):
    print(f"{i:4d} {c:6d} {100*c/total:6.2f}%  {s[:150]}   ex={ex_full[s]}")

out = {
    "total_hits": len(hits),
    "records": total,
    "unique_mn": len(mn_c),
    "unique_full": len(full_c),
    "mn_table": [
        {"rank": i+1, "count": c, "pct": round(100*c/total, 3),
         "sig": s, "example_va": ex_mn[s]}
        for i, (s, c) in enumerate(mn_c.most_common())
    ],
    "full_table": [
        {"rank": i+1, "count": c, "pct": round(100*c/total, 3),
         "sig": s, "example_va": ex_full[s]}
        for i, (s, c) in enumerate(full_c.most_common())
    ],
}
with open(r"C:/Users/user/Downloads/eac/extract/driver_exit_sigs_v5.json", "w") as f:
    json.dump(out, f, indent=2)
