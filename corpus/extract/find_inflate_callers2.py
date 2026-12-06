#!/usr/bin/env python
"""Scan .text + .rdata for any 64-bit occurrences of 0x14000bb97 / db50 / da90 (data tables / ptr refs)."""
import struct

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000

SECS = [
    (".text",  0x1000,   0x27b464, 0x400),
    (".rdata", 0x27d000, 0xa9834,  0x27ba00),
    (".data",  0x327000, 0x50d30,  0x325400),
    ("sec4",   0x378000, 0x7d4c,   0x327600),
]

TARGETS = [0x14000bb97, 0x14000db50, 0x14000da90, 0x140004ef0, 0x14027bdd0, 0x14027bf40]

with open(DRV,"rb") as f:
    data = f.read()

for name, va, vsize, raw in SECS:
    sec = data[raw:raw+min(vsize, len(data)-raw)]
    for t in TARGETS:
        packed = struct.pack("<Q", t)
        off = 0
        hits = []
        while True:
            p = sec.find(packed, off)
            if p<0: break
            hits.append(IMG_BASE + va + p)
            off = p + 1
        if hits:
            print(f"[{name}] qword 0x{t:x}: {len(hits)} occurrences -> " + ", ".join(f"0x{h:x}" for h in hits[:8]))

# also check rel32 inside .text that lands anywhere within body of fn (0x14000bb97 .. 0x14000e693)
print("\n=== rel32 call/jmp into inflate BODY 0x14000bb97..0x14000e693 ===")
text_raw = 0x400; text_va = 0x1000; text_size = 0x27b464
text = data[text_raw:text_raw+text_size]
tbase = IMG_BASE + text_va
FN_LO=0x14000bb97; FN_HI=0x14000e693
from collections import Counter
cnt = Counter()
for i in range(0, len(text)-5):
    b = text[i]
    if b==0xE8 or b==0xE9:
        rel = struct.unpack_from("<i", text, i+1)[0]
        src_va = tbase + i
        dst = (src_va + 5 + rel) & 0xFFFFFFFFFFFFFFFF
        if FN_LO <= dst <= FN_HI:
            cnt[dst] += 1
print("rel32 destinations within inflate range:")
for d,c in sorted(cnt.items()):
    print(f"  0x{d:x} <- {c} calls")
