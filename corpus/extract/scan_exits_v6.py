#!/usr/bin/env python3
"""Extract 6 handler-body insns ending IMMEDIATELY BEFORE the lea rsp,[rsp-0x1C0].
Multi-offset alignment + prefer longest valid stream ending at (off-1)."""
import pefile, re, json
from collections import Counter
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase

pat = re.compile(
    rb"\x48\x8D\xA4\x24\x40\xFE\xFF\xFF\xE8.{4}\x48\x83\xE4\xF0\x48\x83\xEC\x08\xE9.{4}",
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

def align_end(data, sec_va, off, endpoint_va, start_range=80):
    """Find longest valid disasm ending at endpoint_va."""
    best_insns = None
    best_len = 0
    for shift in range(start_range, 4, -1):
        start_off = max(0, off - shift)
        window = data[start_off:off]
        insns = list(md.disasm(window, sec_va + start_off))
        if not insns:
            continue
        # Check if last insn ends exactly at off (i.e., its address + size == sec_va + off)
        last = insns[-1]
        if last.address + last.size == endpoint_va:
            if len(insns) > best_len:
                best_insns = insns
                best_len = len(insns)
    return best_insns

records = []
for va, sec, off in hits:
    data = sec.get_data()
    sec_va = IB + sec.VirtualAddress
    endpoint_va = sec_va + off  # immediately before lea
    insns = align_end(data, sec_va, off, endpoint_va)
    if insns is None or len(insns) < 6:
        continue
    tail = insns[-6:]
    parts = []
    for ins in tail:
        op = ins.op_str
        op = re.sub(r"0x[0-9a-fA-F]{5,}", "REL", op)
        op = re.sub(r"0x[0-9a-fA-F]{3,4}", "IMM", op)
        parts.append(f"{ins.mnemonic} {op}".strip())
    full_sig = " | ".join(parts)
    mn_sig = " ".join(ins.mnemonic for ins in tail)
    records.append({"va": hex(va), "mn_sig": mn_sig, "full_sig": full_sig})

print(f"records = {len(records)}")

mn_c = Counter(r["mn_sig"] for r in records)
full_c = Counter(r["full_sig"] for r in records)
print(f"unique MN = {len(mn_c)}")
print(f"unique FULL = {len(full_c)}")

ex_mn, ex_full = {}, {}
for r in records:
    ex_mn.setdefault(r["mn_sig"], r["va"])
    ex_full.setdefault(r["full_sig"], r["va"])

total = len(records)
print("\n=== MN signatures (all) ===")
for i, (s, c) in enumerate(mn_c.most_common(), 1):
    print(f"{i:4d} {c:6d} {100*c/total:6.2f}%  {s}   ex={ex_mn[s]}")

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
with open(r"C:/Users/user/Downloads/eac/extract/driver_exit_sigs_v6.json", "w") as f:
    json.dump(out, f, indent=2)
