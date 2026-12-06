#!/usr/bin/env python
"""Extract prologue of 0x14000bb97, scan for RFC1951 constants (length/distance base arrays), identify compressed blobs in .rdata."""
import struct, math

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000
TEXT_RAW, TEXT_VA = 0x400, 0x1000
RDATA_RAW, RDATA_VA, RDATA_SIZE = 0x27ba00, 0x27d000, 0xa9834
DATA_RAW, DATA_VA, DATA_SIZE = 0x325400, 0x327000, 0x50d30

with open(DRV,"rb") as f: data=f.read()

# Prologue of inflate fn
fn_off = TEXT_RAW + (0xbb97 - TEXT_VA)
print("Prologue of 0x14000bb97 (first 48 bytes):")
print(data[fn_off:fn_off+48].hex())

# Check for RFC1951 constants typical in inflate:
# LENGTH_BASE[29] = {3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258}
# DIST_BASE[30] = {1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577}
# Build byte patterns and search:
LEN_BASE = [3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258]
DIST_BASE = [1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577]
# 16-bit encoding (typical)
lenbase_bytes = b"".join(struct.pack("<H", v) for v in LEN_BASE)
distbase_bytes = b"".join(struct.pack("<H", v) for v in DIST_BASE)
# 32-bit encoding
lenbase_bytes32 = b"".join(struct.pack("<I", v) for v in LEN_BASE)
distbase_bytes32 = b"".join(struct.pack("<I", v) for v in DIST_BASE)

for name, pat in [("LEN_BASE 16b", lenbase_bytes[:40]), ("DIST_BASE 16b", distbase_bytes[:40]),
                  ("LEN_BASE 32b", lenbase_bytes32[:40]), ("DIST_BASE 32b", distbase_bytes32[:40])]:
    off=0; hits=[]
    while True:
        p = data.find(pat, off)
        if p<0: break
        hits.append(p)
        off=p+1
    print(f"{name}: {len(hits)} hits" + (f" -> file offsets {[hex(h) for h in hits[:4]]}" if hits else ""))

# Compressed blob candidates in .rdata: look for zlib magic byte pairs at reasonable offsets (not inside strings)
print("\n=== zlib/deflate candidates in .rdata ===")
rd = data[RDATA_RAW:RDATA_RAW+RDATA_SIZE]
candidates = []
# zlib headers: first byte CMF, bits 0-3=CM (8 for deflate), bits 4-7=CINFO (<=7); second byte FLG with check-bit
# For CM=8 & CINFO 0..7, CMF can be 0x08, 0x18, 0x28, 0x38, 0x48, 0x58, 0x68, 0x78 (most common 0x78 for 32K window)
# FLG: (CMF*256 + FLG) must be a multiple of 31
for i in range(0, len(rd) - 128):
    cmf = rd[i]; flg = rd[i+1]
    if (cmf & 0x0f) != 8: continue
    if (cmf >> 4) > 7: continue
    if ((cmf*256 + flg) % 31) != 0: continue
    # Also check that bytes following look random (high entropy) — rough check: non-zero and not ascii
    sample = rd[i+2:i+2+256]
    nonzero = sum(1 for b in sample if b!=0)
    ascii_cnt = sum(1 for b in sample if 32<=b<127)
    if nonzero < 200: continue  # expect compressed data to have very few zeros
    if ascii_cnt > 128: continue  # not mostly ascii
    candidates.append((RDATA_VA + i, cmf, flg))

print(f"Found {len(candidates)} zlib-header candidates in .rdata")
for va, cmf, flg in candidates[:30]:
    print(f"  @ 0x{IMG_BASE+va:x}  CMF=0x{cmf:02x} FLG=0x{flg:02x}")

# Also look for aPLib header "AP32" or any obvious compression magics
for magic, name in [(b"AP32","aPLib"), (b"LZMA","LZMA"), (b"PA30","PA30 CAB"),
                    (b"PK\x03\x04","ZIP"),(b"7z\xbc\xaf\x27\x1c","7zip"),(b"\x1f\x8b","gzip")]:
    off=0; hits=[]
    while True:
        p = data.find(magic, off)
        if p<0: break
        hits.append(p)
        off=p+1
        if len(hits)>5: break
    if hits:
        print(f"magic {name}: offsets {[hex(h) for h in hits[:6]]}")

# Entropy sweep of .rdata in 4KB windows to find high-entropy blocks
print("\n=== high-entropy blocks in .rdata (4KB windows, H>7.5) ===")
WIN=0x1000
for i in range(0, len(rd)-WIN, WIN):
    b = rd[i:i+WIN]
    freq=[0]*256
    for v in b: freq[v]+=1
    H = -sum((c/WIN)*math.log2(c/WIN) for c in freq if c)
    if H > 7.5:
        print(f"  .rdata @ 0x{IMG_BASE+RDATA_VA+i:x} H={H:.3f}")
