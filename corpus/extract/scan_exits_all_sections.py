#!/usr/bin/env python3
"""Scan ALL executable sections of driver.sys for the VM handler-exit pattern.
Also enumerate section layout."""
import pefile, re, struct, json, sys
from collections import Counter, defaultdict
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(PATH, "rb").read()

print(f"ImageBase = {hex(IB)}")
print(f"File size = {len(raw)} bytes")
print("\nSections:")
for s in pe.sections:
    name = s.Name.rstrip(b"\x00").decode(errors="ignore")
    char = s.Characteristics
    exec_ = "X" if char & 0x20000000 else "-"
    rd = "R" if char & 0x40000000 else "-"
    wr = "W" if char & 0x80000000 else "-"
    print(f"  {name:12s} VA={hex(IB+s.VirtualAddress):>14}  "
          f"VSize={s.Misc_VirtualSize:>8}  RSize={s.SizeOfRawData:>8}  "
          f"ROff={s.PointerToRawData:>8}  {rd}{wr}{exec_}")

pat = re.compile(
    rb"\x48\x8D\xA4\x24\x40\xFE\xFF\xFF"
    rb"\xE8.{4}"
    rb"\x48\x83\xE4\xF0"
    rb"\x48\x83\xEC\x08"
    rb"\xE9.{4}",
    re.DOTALL,
)

all_hits = []
for s in pe.sections:
    if not (s.Characteristics & 0x20000000):
        continue
    data = s.get_data()
    sec_va = IB + s.VirtualAddress
    hits = list(pat.finditer(data))
    name = s.Name.rstrip(b"\x00").decode(errors="ignore")
    print(f"\n{name}: {len(hits)} hits")
    for m in hits:
        all_hits.append((sec_va + m.start(), s, m.start()))

print(f"\nTotal hits across all exec sections: {len(all_hits)}")

# Now extract 6-mnemonic exit tail from each hit
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False

records = []
for va, sec, off in all_hits:
    data = sec.get_data()
    sec_va = IB + sec.VirtualAddress
    # Disassemble window: 24 bytes before + 26 bytes pattern
    start_off = max(0, off - 24)
    end_off = off + 26
    window = data[start_off:end_off]
    base_va = sec_va + start_off
    insns = list(md.disasm(window, base_va))
    if not insns:
        continue
    # Find E9 at off+21 within pattern
    jmp_va = sec_va + off + 21
    idx = None
    for i, ins in enumerate(insns):
        if ins.address == jmp_va and ins.mnemonic == "jmp":
            idx = i
            break
    if idx is None or idx < 5:
        continue
    tail = insns[idx - 5 : idx + 1]
    mn_sig = " ".join(ins.mnemonic for ins in tail)
    # Also keep normalized operand sig
    full_parts = []
    for ins in tail:
        op = ins.op_str
        op_norm = re.sub(r"0x[0-9a-f]{5,}", "REL", op)
        op_norm = re.sub(r"\b\d{5,}\b", "IMM", op_norm)
        full_parts.append(f"{ins.mnemonic} {op_norm}".strip())
    full_sig = " | ".join(full_parts)
    # Find jump target
    jmp_insn = insns[idx]
    records.append({
        "va": hex(va),
        "jmp_va": hex(jmp_va),
        "mn_sig": mn_sig,
        "full_sig": full_sig,
        "jmp_tgt": jmp_insn.op_str,
    })

print(f"Records with 6-tail: {len(records)}")

mn_counter = Counter(r["mn_sig"] for r in records)
full_counter = Counter(r["full_sig"] for r in records)
print(f"Unique MN-only sigs: {len(mn_counter)}")
print(f"Unique FULL sigs: {len(full_counter)}")

examples_mn = {}
examples_full = {}
for r in records:
    examples_mn.setdefault(r["mn_sig"], r["va"])
    examples_full.setdefault(r["full_sig"], r["va"])

# Build full MN table (expect 103)
out = {
    "total_hits": len(all_hits),
    "total_records": len(records),
    "unique_mn": len(mn_counter),
    "unique_full": len(full_counter),
    "mn_table": [
        {"rank": i+1, "count": c, "pct": round(100*c/len(records), 3),
         "sig": s, "example_va": examples_mn[s]}
        for i, (s, c) in enumerate(mn_counter.most_common())
    ],
    "full_table_top50": [
        {"rank": i+1, "count": c, "pct": round(100*c/len(records), 3),
         "sig": s, "example_va": examples_full[s]}
        for i, (s, c) in enumerate(full_counter.most_common(50))
    ],
}
with open(r"C:/Users/user/Downloads/eac/extract/driver_exit_signatures_v2.json", "w") as f:
    json.dump(out, f, indent=2)

# Also print the full MN table
print("\n=== FULL MN-only signature table (all) ===")
for i, (s, c) in enumerate(mn_counter.most_common(), 1):
    print(f"{i:4d} {c:6d} {c*100/len(records):6.2f}%  {s}   ex={examples_mn[s]}")
