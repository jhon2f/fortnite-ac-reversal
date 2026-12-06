#!/usr/bin/env python
"""Analyze the high-entropy .rdata region 0x1402e3000..0x1402f3000 for compressed payload structure."""
import struct, math, zlib

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000
RDATA_RAW, RDATA_VA, RDATA_SIZE = 0x27ba00, 0x27d000, 0xa9834
with open(DRV,"rb") as f: data=f.read()
rd = data[RDATA_RAW:RDATA_RAW+RDATA_SIZE]

# Dump first/last 64 bytes of the high-entropy region
HI_START = 0x2e3000
HI_END = 0x2f4000
start_off = HI_START - RDATA_VA
end_off = HI_END - RDATA_VA
blob = rd[start_off:end_off]
print(f"High-entropy block: VA 0x{IMG_BASE+HI_START:x}..0x{IMG_BASE+HI_END:x} size={len(blob)}")
print(f"first 64 bytes: {blob[:64].hex()}")
print(f"last 64 bytes:  {blob[-64:].hex()}")

# Look for structure: is this a DER-encoded cert chain? RSA key? Big table?
# Test: try zlib.decompress on various offsets
print("\n=== Try zlib.decompress at candidate offsets ===")
# Also try raw deflate (wbits=-15) and gzip (wbits=31)
candidates = []
for i in range(0, min(len(blob), 0x4000), 1):
    b0, b1 = blob[i], blob[i+1] if i+1<len(blob) else 0
    # try zlib wrapper
    if (b0 & 0x0F)==8 and (b0>>4)<=7 and ((b0*256+b1)%31)==0:
        try:
            d = zlib.decompress(blob[i:], bufsize=1024)
            candidates.append((i, "zlib", len(d), d[:40]))
            print(f"  OK zlib@+0x{i:x} -> {len(d)} bytes, head={d[:40].hex()}")
        except Exception:
            pass

# Also try scanning file sections for gzip magic 1f 8b
print("\n=== gzip magic 1f 8b positions and surroundings ===")
GZIP = b"\x1f\x8b"
off=0; cnt=0
while cnt < 15:
    p = data.find(GZIP, off)
    if p<0: break
    cnt+=1
    # Classify region
    if 0x400 <= p < 0x27ba00: region=".text"
    elif 0x27ba00 <= p < 0x325400: region=".rdata"
    elif 0x325400 <= p < 0x327600: region=".data"
    else: region="?"
    print(f"  file@0x{p:x} ({region}) ctx={data[p:p+16].hex()}")
    off=p+1

# Count bytes per 16-byte block in high-entropy region — are they truly compressed-looking or encrypted-looking?
# Compressed data typically has run-lengths at bit level; RC4/AES has uniform random look.
# Compute Chi-square for uniform distribution across the whole block
freq=[0]*256
for b in blob: freq[b]+=1
exp = len(blob)/256
chi = sum((c-exp)**2/exp for c in freq)
print(f"\nchi-square vs uniform: {chi:.1f} (expected ~255 for random, >>300 means non-uniform)")

# Also try to find whether this looks like a serialized VM bytecode table (prior analysis mentioned VM dispatchers at 0x14038d*).
# Print lead/tail samples decoded as structured elements (dwords aligned)
print("\nfirst 32 dwords at HI_START:")
for i in range(32):
    v = struct.unpack_from("<I", blob, i*4)[0]
    print(f"  +0x{i*4:04x}: 0x{v:08x}", end='  ')
    if (i+1)%4==0: print()
