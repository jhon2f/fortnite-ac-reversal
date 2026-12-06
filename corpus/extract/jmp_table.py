#!/usr/bin/env python
import struct

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000
RDATA_RAW, RDATA_VA = 0x27ba00, 0x27d000
with open(DRV,"rb") as f: data=f.read()

# dump around 0x1402d1570 (showed db35, da90, d9ed)
# Also search for all dwords in .rdata that fall within [0xbb97 .. 0xe5ab]
LO, HI = 0xbb97, 0xe5ab
# .rdata size: 0xa9834 ; raw 0x27ba00
RDATA_SIZE = 0xa9834
rd = data[RDATA_RAW:RDATA_RAW+RDATA_SIZE]
print("Scan .rdata for dword RVAs inside inflate range 0xbb97..0xe5ab:")
hits=[]
for i in range(0, len(rd)-3, 1):
    v = struct.unpack_from("<I", rd, i)[0]
    if LO <= v <= HI:
        hits.append((RDATA_VA + i, v))
# group by proximity (consecutive dwords)
print(f"Total: {len(hits)} dword occurrences")
# Find contiguous runs (consecutive 4-byte aligned, all in range)
runs=[]
cur=[]
for (off,v) in hits:
    if cur and off == cur[-1][0] + 4:
        cur.append((off,v))
    else:
        if len(cur)>=3:
            runs.append(cur)
        cur=[(off,v)]
if len(cur)>=3: runs.append(cur)
print(f"Contiguous runs (>=3 dwords in range): {len(runs)}")
for r in runs[:20]:
    start_va = IMG_BASE + r[0][0]
    print(f"  TABLE@0x{start_va:x}  len={len(r)}  first 8 entries:")
    for (o,v) in r[:12]:
        print(f"    +0x{o - r[0][0]:x}: 0x{v:x} -> 0x{IMG_BASE + v:x}")
