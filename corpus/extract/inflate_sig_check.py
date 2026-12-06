#!/usr/bin/env python
"""Confirm no direct xrefs, check IOCTL / entry handler locations for inflate dispatch."""
import struct
DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
with open(DRV,"rb") as f: data=f.read()

# Check that the function uses the LEN_BASE/DIST_BASE tables
# Look for rel32 reference from .text inside 0xbb97..0xe5ab to 0x1402db2f0 and 0x1402db3f0
LEN_VA = 0x1402db2f0
DIST_VA = 0x1402db3f0
TEXT_RAW, TEXT_VA, TEXT_SIZE = 0x400, 0x1000, 0x27b464
tbase = 0x140000000 + TEXT_VA
text = data[TEXT_RAW:TEXT_RAW+TEXT_SIZE]
FN_LO, FN_HI = 0xbb97, 0xe5ab

refs_to_lenbase = []
refs_to_distbase = []
for il in (6, 7):  # typical lea/mov sizes
    for i in range(0, len(text)-il):
        disp = struct.unpack_from("<i", text, i+il-4)[0]
        src_va = tbase + i
        dst = (src_va + il + disp) & 0xFFFFFFFFFFFFFFFF
        if dst == LEN_VA and FN_LO <= (src_va - 0x140000000) <= FN_HI:
            refs_to_lenbase.append(src_va)
        if dst == DIST_VA and FN_LO <= (src_va - 0x140000000) <= FN_HI:
            refs_to_distbase.append(src_va)
print(f"RIP-rel refs to LEN_BASE from inflate body: {len(refs_to_lenbase)}  {[hex(x) for x in refs_to_lenbase]}")
print(f"RIP-rel refs to DIST_BASE from inflate body: {len(refs_to_distbase)}  {[hex(x) for x in refs_to_distbase]}")
