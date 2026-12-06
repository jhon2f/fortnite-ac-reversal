#!/usr/bin/env python3
"""Find handler exits: E9 (jmp rel32) or E8 (call rel32) to dispatcher addresses."""
import pefile, struct, re
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from collections import Counter, defaultdict

PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase
text = next(s for s in pe.sections if s.Name.rstrip(b"\x00") == b".text")
td = text.get_data()
tva = IB + text.VirtualAddress

# Dispatcher targets
DISPATCHERS = [0x14038d576, 0x14038f00f, 0x14038d171, 0x14038d3bb]  # include helpers called

# Scan for 5-byte E9 or E8 whose target is in dispatchers (or in dispatcher region)
hits_e9 = defaultdict(list)  # target -> [callsite_va]
hits_e8 = defaultdict(list)
# Any E9/E8 landing in 0x14038d000-0x14038f500 (big dispatcher block)
DISP_LO, DISP_HI = 0x14038c000, 0x14038ffff

for i in range(len(td) - 5):
    b = td[i]
    if b not in (0xE9, 0xE8):
        continue
    rel = struct.unpack("<i", td[i+1:i+5])[0]
    callsite = tva + i
    tgt = callsite + 5 + rel
    if DISP_LO <= tgt <= DISP_HI:
        (hits_e9 if b == 0xE9 else hits_e8)[tgt].append(callsite)

print("=== E9 jmp into dispatcher region (top targets) ===")
for tgt, sites in sorted(hits_e9.items(), key=lambda x: -len(x[1]))[:40]:
    print(f"  {hex(tgt)}  {len(sites)} callsites")

print("\n=== E8 call into dispatcher region (top targets) ===")
for tgt, sites in sorted(hits_e8.items(), key=lambda x: -len(x[1]))[:40]:
    print(f"  {hex(tgt)}  {len(sites)} callsites")

# Total handler-exit tally
total_e9 = sum(len(v) for v in hits_e9.values())
total_e8 = sum(len(v) for v in hits_e8.values())
print(f"\nTotal E9->disp = {total_e9}; Total E8->disp = {total_e8}")
