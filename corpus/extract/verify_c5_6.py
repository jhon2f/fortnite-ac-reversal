import struct

SYS = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
with open(SYS,"rb") as f: data = f.read()
print(f"driver size=0x{len(data):x}")

# Claim 5: OID table at file offset 0x303F8E
off = 0x303F8E
print(f"\n[0x303F8E bytes:60]: {data[off:off+60].hex()}")

# secp256r1: 06 08 2A 86 48 CE 3D 03 01 07
# secp384r1: 06 05 2B 81 04 00 22
# secp521r1: 06 05 2B 81 04 00 23
# ecdsa-SHA1:    06 07 2A 86 48 CE 3D 04 01
# ecdsa-SHA224:  06 08 2A 86 48 CE 3D 04 03 01
# ecdsa-SHA256:  06 08 2A 86 48 CE 3D 04 03 02
# ecdsa-SHA384:  06 08 2A 86 48 CE 3D 04 03 03
# ecdsa-SHA512:  06 08 2A 86 48 CE 3D 04 03 04
for needle, name in [
    (bytes.fromhex("06082a8648ce3d030107"),"secp256r1"),
    (bytes.fromhex("06052b81040022"),"secp384r1"),
    (bytes.fromhex("06052b81040023"),"secp521r1"),
    (bytes.fromhex("06082a8648ce3d040302"),"ecdsa-sha256"),
    (bytes.fromhex("06082a8648ce3d040301"),"ecdsa-sha224"),
    (bytes.fromhex("06082a8648ce3d040303"),"ecdsa-sha384"),
    (bytes.fromhex("06082a8648ce3d040304"),"ecdsa-sha512"),
    (bytes.fromhex("06072a8648ce3d0401"),"ecdsa-sha1"),
]:
    p = data.find(needle, 0x303F80, 0x3042FF)
    print(f"{name}: search in 0x303F80..0x3042FF -> {hex(p) if p>=0 else 'NOT FOUND'}")

# P-256 constants
# n  = FFFFFFFF 00000000 FFFFFFFF FFFFFFFF BCE6FAAD A7179E84 F3B9CAC2 FC632551
# Gx = 6B17D1F2 E12C4247 F8BCE6E5 63A440F2 77037D81 2DEB33A0 F4A13945 D898C296
# Gy = 4FE342E2 FE1A7F9B 8EE7EB4A 7C0F9E16 2BCE3357 6B315ECE CBB64068 37BF51F5
n_bytes  = bytes.fromhex("FFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551")
gx_bytes = bytes.fromhex("6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296")
gy_bytes = bytes.fromhex("4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5")

for name, nb, claimed in [("P256 n",n_bytes,0x2FF5A0),("P256 Gx",gx_bytes,0x2FF5C1),("P256 Gy",gy_bytes,0x2FF5E1)]:
    hits = []
    s = 0
    while True:
        p = data.find(nb, s)
        if p < 0: break
        hits.append(p); s = p+1
    print(f"{name}: hits={[hex(h) for h in hits]}  claim=0x{claimed:x}")

# Little-endian variants
for name, nb in [("P256 n LE",n_bytes[::-1]),("P256 Gx LE",gx_bytes[::-1]),("P256 Gy LE",gy_bytes[::-1])]:
    hits = []
    s = 0
    while True:
        p = data.find(nb, s)
        if p < 0: break
        hits.append(p); s = p+1
    print(f"{name}: hits={[hex(h) for h in hits]}")

# Claim 6: RSA SPKI at 0x2C035B6
print("\n--- Claim 6: RSA SPKI at 0x2C035B6 ---")
off = 0x2C035B6
print(f"[bytes:60]: {data[off:off+60].hex()}")
# Expected prefix: 30 0D 06 09 2A 86 48 86 F7 0D 01 01 01 05 00  03 82 02 0F 00  30 82 02 0A 02 82 02 01 00
expected = bytes.fromhex("300d06092a864886f70d01010105000382020f003082020a0282020100")
actual = data[off:off+len(expected)]
print(f"Expected prefix: {expected.hex()}")
print(f"Actual prefix:   {actual.hex()}")
print(f"Match: {expected == actual}")
# Full modulus prefix from claim
mod_prefix = bytes.fromhex("d5b42f42d028ad78b75dd539591bb18842f5338ceb3d819770c5bbc48526309fa48e68")
pos = data.find(mod_prefix)
print(f"Modulus prefix d5 b4 2f 42... found at: {hex(pos) if pos>=0 else 'NO'}")

# OID counts in driver 0x2C03000..0x2C08000
print("\n--- Claim 7: OID counts in driver [0x2C03000..0x2C08000) ---")
sha256_oid = bytes.fromhex("0609608648016503040201")  # id-sha256
rsaenc_oid = bytes.fromhex("06092a864886f70d010101")  # rsaEncryption
sha256wrsa = bytes.fromhex("06092a864886f70d01010b")  # sha256WithRSAEncryption
lo, hi = 0x2C03000, 0x2C08000
for n, nb in [("sha256",sha256_oid),("rsaEncryption",rsaenc_oid),("sha256WithRSA",sha256wrsa)]:
    cnt_in = 0; cnt_total = 0
    pos = 0
    while True:
        p = data.find(nb, pos)
        if p < 0: break
        cnt_total += 1
        if lo <= p < hi: cnt_in += 1
        pos = p+1
    print(f"{n}: in-range={cnt_in} total_driver={cnt_total}")
