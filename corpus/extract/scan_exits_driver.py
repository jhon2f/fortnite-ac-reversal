#!/usr/bin/env python3
"""Scan driver.sys for VM handler-exit trampoline pattern:
   48 8D A4 24 40 FE FF FF    lea rsp, [rsp-0x1C0]
   E8 rel32                   call <helper>
   48 83 E4 F0                and rsp, -16
   48 83 EC 08                sub rsp, 8
   E9 rel32                   jmp <next>

Then extract 6-mnemonic exit tail (6 instructions ending at final E9).
"""
import pefile, re, struct, sys, json
from collections import Counter, defaultdict

try:
    from capstone import Cs, CS_ARCH_X86, CS_MODE_64
except Exception as e:
    print("need capstone", e); sys.exit(1)

PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"

pe = pefile.PE(PATH, fast_load=True)
image_base = pe.OPTIONAL_HEADER.ImageBase

# collect .text
text = None
for s in pe.sections:
    name = s.Name.rstrip(b"\0").decode(errors="ignore")
    if name == ".text":
        text = s
        break

data = text.get_data()
sec_rva = text.VirtualAddress
sec_va = image_base + sec_rva

pat = re.compile(
    rb"\x48\x8D\xA4\x24\x40\xFE\xFF\xFF"   # lea rsp,[rsp-0x1C0]
    rb"\xE8[\s\S]{4}"                        # call rel32
    rb"\x48\x83\xE4\xF0"                    # and rsp, -16
    rb"\x48\x83\xEC\x08"                    # sub rsp, 8
    rb"\xE9[\s\S]{4}",                      # jmp rel32
    re.DOTALL,
)

hits = []
for m in pat.finditer(data):
    off = m.start()
    hits.append(off)
print(f"Pattern hits in .text: {len(hits)}")

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False

# Need exit tail = 6 instructions ending AT the final E9.
# The exit tail is the 6-instruction pattern ending at the final jmp.
# That is 3 instructions (lea, call, and/sub combined? check) - let's actually
# compute by disassembling backwards is hard. Instead: the pattern is fixed:
#   1: lea rsp,[rsp-0x1C0]       8 bytes
#   2: call helper                 5 bytes
#   3: and rsp,-16                4 bytes
#   4: sub rsp,8                  4 bytes
#   5: jmp rel32                  5 bytes
# That is 5 instructions. The task says 6-mnemonic exit tail (6 instr ending at E9).
# So we need the instruction BEFORE the lea too.
#
# We'll disassemble a window ending at the jmp and take the last 6 insns.

records = []
for off in hits:
    start = max(0, off - 32)
    end = off + 26  # full pattern length = 8+5+4+4+5 = 26
    window = data[start:end]
    base_va = sec_va + start
    insns = list(md.disasm(window, base_va))
    if not insns:
        continue
    # Find insn whose address == sec_va+off+21 (that's the E9 jmp offset within pattern)
    jmp_va = sec_va + off + 21
    # find index of jmp insn
    idx = None
    for i, ins in enumerate(insns):
        if ins.address == jmp_va and ins.mnemonic == "jmp":
            idx = i
            break
    if idx is None or idx < 5:
        continue
    tail = insns[idx - 5 : idx + 1]
    # Build signature: 6 mnemonics + normalized operands (hide absolute addrs but keep regs & immediates)
    sig_parts = []
    for ins in tail:
        op = ins.op_str
        # Mask rel addrs by replacing hex > 6 chars with REL
        op_norm = re.sub(r"0x[0-9a-f]{6,}", "REL", op)
        sig_parts.append(f"{ins.mnemonic} {op_norm}".strip())
    sig = " | ".join(sig_parts)
    # Also a mnemonic-only signature
    mn_sig = " ".join(ins.mnemonic for ins in tail)
    records.append({
        "va": hex(sec_va + off),
        "jmp_va": hex(jmp_va),
        "sig": sig,
        "mn_sig": mn_sig,
        "tail": [f"{ins.mnemonic} {ins.op_str}" for ins in tail],
    })

print(f"Records with 6-tail: {len(records)}")

# Cluster by full sig
full_counter = Counter(r["sig"] for r in records)
mn_counter = Counter(r["mn_sig"] for r in records)
print(f"Unique full signatures: {len(full_counter)}")
print(f"Unique mnemonic-only signatures: {len(mn_counter)}")

# Dump top of each
print("\n=== Top 30 FULL signatures ===")
for s, c in full_counter.most_common(30):
    print(f"{c:6d}  {s}")

print("\n=== Top 30 MN signatures ===")
for s, c in mn_counter.most_common(30):
    print(f"{c:6d}  {s}")

# Keep an example VA per cluster
examples_full = {}
for r in records:
    examples_full.setdefault(r["sig"], r["va"])

# Save
out = {
    "total_hits": len(hits),
    "total_records": len(records),
    "unique_full": len(full_counter),
    "unique_mn": len(mn_counter),
    "full_signatures": [
        {"rank": i+1, "count": c, "sig": s, "example_va": examples_full[s]}
        for i, (s, c) in enumerate(full_counter.most_common())
    ],
    "mn_signatures": [
        {"rank": i+1, "count": c, "sig": s}
        for i, (s, c) in enumerate(mn_counter.most_common())
    ],
}
with open(r"C:/Users/user/Downloads/eac/extract/driver_exit_signatures.json", "w") as f:
    json.dump(out, f, indent=2)
print(f"\nSaved to driver_exit_signatures.json")
