#!/usr/bin/env python
"""Test the 'record stride 28' hypothesis across the whole 69KB high-entropy blob.
Also look for the magic 0x74ee6298 elsewhere."""
import struct
DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000
RDATA_RAW, RDATA_VA, RDATA_SIZE = 0x27ba00, 0x27d000, 0xa9834
with open(DRV,"rb") as f: data=f.read()

MAGIC = struct.pack("<I", 0x74ee6298)
off=0; positions=[]
while True:
    p = data.find(MAGIC, off)
    if p<0: break
    positions.append(p)
    off=p+1
print(f"Magic 0x74ee6298 occurrences in whole driver: {len(positions)}")

# Classify by section
def region(p):
    if 0x400 <= p < 0x27ba00: return ".text"
    if 0x27ba00 <= p < 0x325400: return ".rdata"
    if 0x325400 <= p < 0x327600: return ".data"
    return "?"
from collections import Counter
cnt = Counter(region(p) for p in positions)
print("by region:", dict(cnt))
print("first 10 positions:", [hex(p) for p in positions[:10]])
print("last  10 positions:", [hex(p) for p in positions[-10:]])

# Check strides between consecutive positions
strides = Counter()
for a,b in zip(positions, positions[1:]):
    strides[b-a] += 1
print("\nTop 20 strides:")
for s,c in strides.most_common(20):
    print(f"  stride=0x{s:x} ({s})  count={c}")

# Does it align to a specific file offset base?
print("\n First 5 positions - 0x4 (if magic is 2nd dword of a record):")
for p in positions[:5]:
    rec_start = p-4
    hdr = struct.unpack_from("<I", data, rec_start)[0]
    print(f"  pos=0x{p:x} rec_start=0x{rec_start:x} prev_dword=0x{hdr:08x}")
