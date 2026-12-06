#!/usr/bin/env python
"""Final confirmation checks: RFC1951 arrays VA, check for deflate counterpart (encode half), check driver imports for RtlCompress*."""
import struct
DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000
RDATA_RAW, RDATA_VA = 0x27ba00, 0x27d000
with open(DRV,"rb") as f: data=f.read()

# LEN_BASE at file offset 0x2d9cf0 → VA
lenbase_va = IMG_BASE + 0x2d9cf0 - RDATA_RAW + RDATA_VA
distbase_va = IMG_BASE + 0x2d9df0 - RDATA_RAW + RDATA_VA
print(f"LEN_BASE[29]  file=0x2d9cf0 -> VA 0x{lenbase_va:x}")
print(f"DIST_BASE[30] file=0x2d9df0 -> VA 0x{distbase_va:x}")

# Verify values
print("LEN_BASE values (first 10):")
for i in range(10):
    v = struct.unpack_from("<I", data, 0x2d9cf0 + i*4)[0]
    print(f"  [{i}] = {v}")

# Check for the LEN_BITS / DIST_BITS arrays which usually follow
# LEN_BITS[29] = {0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0}
print("\nbytes right after LEN_BASE (32 bytes):")
print(data[0x2d9cf0+29*4:0x2d9cf0+29*4+32].hex())

# Check driver imports for compression functions
# Look for strings "RtlDecompressBuffer", "RtlCompressBuffer"
for s in [b"RtlDecompressBuffer", b"RtlCompressBuffer", b"RtlGetCompressionWorkSpaceSize"]:
    off=0; hits=[]
    while True:
        p = data.find(s, off)
        if p<0: break
        hits.append(p); off=p+1
    print(f"  '{s.decode()}' hits: {[hex(h) for h in hits]}")

# Search for 'EasyAntiCheat' / 'EOS' / 'hash' / 'catalog' strings near the compressed blob
for s in [b"catalog", b"hash", b"ruleset", b"scanner", b"module", b"signed", b"manifest", b"blob"]:
    off=0; hits=[]
    while True:
        p = data.find(s, off)
        if p<0: break
        hits.append(p); off=p+1
    if 0 < len(hits) < 30:
        print(f"  '{s.decode()}' count={len(hits)} first={[hex(h) for h in hits[:5]]}")

# TOC region VA range
MAGIC = struct.pack("<I", 0x74ee6298)
first_in_rdata = data.find(MAGIC, 0x27ba00)
# Compute TOC start VA (first record starts 4 before first magic)
toc_start_file = first_in_rdata - 4
toc_start_va = IMG_BASE + toc_start_file - RDATA_RAW + RDATA_VA
print(f"\nTOC start file=0x{toc_start_file:x} -> VA 0x{toc_start_va:x}")
# 28 records of 28 bytes = 784 bytes
# After that, bulk blob
blob_start_va = toc_start_va + 28 * 28
print(f"Blob (after TOC) start VA ~0x{blob_start_va:x}")

# Also ensure our chi-square area: show entropy over a bigger window
import math
rd = data[RDATA_RAW:]
WIN = 0x4000  # 16KB
best = []
for i in range(0, len(rd) - WIN, WIN // 4):
    b = rd[i:i+WIN]
    freq=[0]*256
    for v in b: freq[v]+=1
    H = -sum((c/WIN)*math.log2(c/WIN) for c in freq if c)
    if H > 7.95:
        best.append((RDATA_VA+i, H))
if best:
    print(f"\nHigh-entropy windows >7.95 (16KB):")
    for va,H in best[:20]:
        print(f"  VA 0x{IMG_BASE+va:x}  H={H:.4f}")
