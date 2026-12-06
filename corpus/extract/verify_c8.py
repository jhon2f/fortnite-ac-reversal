import struct

BDLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll"
with open(BDLL,"rb") as f: data = f.read()

sha256_oid  = bytes.fromhex("0609608648016503040201")
rsaenc_oid  = bytes.fromhex("06092a864886f70d010101")
sha256wrsa  = bytes.fromhex("06092a864886f70d01010b")

for n, nb in [("sha256",sha256_oid),("rsaEncryption",rsaenc_oid),("sha256WithRSA",sha256wrsa)]:
    hits = []
    pos = 0
    while True:
        p = data.find(nb, pos)
        if p < 0: break
        hits.append(p); pos = p+1
    print(f"{n}: count={len(hits)} offsets={[hex(h) for h in hits]}")

# Claim: rsaEncryption at 0x2F482F; sha256WithRSA at 0x2F43CC/0x2F44A2/0x2F46D9/0x2F4A95
# Also: embedded Intermediate CA1 DER cert near 0x2F46C0.
print("\nContext around 0x2F46C0..0x2F46D0:")
print(data[0x2F46B0:0x2F46D0].hex())
# Look for 30 82 ?? ?? (SEQUENCE with 2-byte length) within 0x2F4300..0x2F4B00
print("\nTLV 30 82 markers in 0x2F4300..0x2F4B00:")
for off in range(0x2F4300, 0x2F4B00):
    if data[off] == 0x30 and data[off+1] == 0x82:
        ln = (data[off+2]<<8)|data[off+3]
        print(f"  @0x{off:x} length=0x{ln:x} next={data[off:off+16].hex()}")
