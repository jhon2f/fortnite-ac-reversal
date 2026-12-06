#!/usr/bin/env python3
"""Extract 6-mnemonic window ending at the E8 call-to-context-save (inner call
of the exit trampoline) to match prior 103-class taxonomy.
"""
import pefile, re, struct, json, sys
from collections import Counter, defaultdict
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

records = []
for s in pe.sections:
    if not (s.Characteristics & 0x20000000):
        continue
    data = s.get_data()
    sec_va = IB + s.VirtualAddress
    for m in pat.finditer(data):
        off = m.start()
        # The call E8 is at off+8, instruction address = sec_va+off+8
        call_va = sec_va + off + 8
        # Disassemble backwards: walk back roughly 60 bytes and find 6 insns ending at call_va
        start_off = max(0, off - 60)
        window = data[start_off : off + 13]  # include lea(8) + call(5)
        base_va = sec_va + start_off
        insns = list(md.disasm(window, base_va))
        if not insns:
            continue
        # Find call_va insn
        idx = None
        for i, ins in enumerate(insns):
            if ins.address == call_va and ins.mnemonic == "call":
                idx = i
                break
        if idx is None or idx < 5:
            # Fallback: try to align
            continue
        tail = insns[idx - 5 : idx + 1]
        mn_sig = " ".join(ins.mnemonic for ins in tail)
        # Also normalized operand signature
        full_parts = []
        for ins in tail:
            op = ins.op_str
            # Normalize all absolute/large addresses
            op_norm = re.sub(r"0x[0-9a-fA-F]{5,}", "REL", op)
            op_norm = re.sub(r"0x[0-9a-fA-F]{3,4}", "IMM", op_norm)
            full_parts.append(f"{ins.mnemonic} {op_norm}".strip())
        full_sig = " | ".join(full_parts)
        records.append({
            "va": hex(sec_va + off),
            "call_va": hex(call_va),
            "mn_sig": mn_sig,
            "full_sig": full_sig,
        })

print(f"records = {len(records)}")

mn_counter = Counter(r["mn_sig"] for r in records)
full_counter = Counter(r["full_sig"] for r in records)
print(f"unique MN sigs = {len(mn_counter)}")
print(f"unique FULL sigs = {len(full_counter)}")

examples_mn = {}
examples_full = {}
for r in records:
    examples_mn.setdefault(r["mn_sig"], r["va"])
    examples_full.setdefault(r["full_sig"], r["va"])

# Dump
total = len(records)
print("\n=== Full MN table (all unique) ===")
for i, (s, c) in enumerate(mn_counter.most_common(), 1):
    print(f"{i:4d} {c:6d} {100*c/total:6.2f}%  {s}   ex={examples_mn[s]}")

out = {
    "total_hits": total,
    "unique_mn": len(mn_counter),
    "unique_full": len(full_counter),
    "mn_table": [
        {"rank": i+1, "count": c, "pct": round(100*c/total, 3),
         "sig": s, "example_va": examples_mn[s]}
        for i, (s, c) in enumerate(mn_counter.most_common())
    ],
    "full_table": [
        {"rank": i+1, "count": c, "pct": round(100*c/total, 3),
         "sig": s, "example_va": examples_full[s]}
        for i, (s, c) in enumerate(full_counter.most_common())
    ],
}
with open(r"C:/Users/user/Downloads/eac/extract/driver_exit_sigs_v3.json", "w") as f:
    json.dump(out, f, indent=2)
