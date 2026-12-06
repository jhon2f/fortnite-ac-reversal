import pefile, struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(p, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = Cs(CS_ARCH_X86, CS_MODE_64)
print("sys ImageBase=0x%x"%ib)
for s in pe.sections:
    print(f"  {s.Name.rstrip(b'00').decode(errors='ignore')} VA=0x{s.VirtualAddress:x} RawOff=0x{s.PointerToRawData:x} Size=0x{s.Misc_VirtualSize:x}")

# Examine bytes at absolute RVAs 0x303F8E (secp256r1) and 0x2C035B6 (RSA PKCS)
for off in [0x303F8E, 0x2C035B6]:
    # Treat as file offset (not VA)
    # read file directly
    with open(p,'rb') as f:
        f.seek(off); b=f.read(64)
    print(f"\nfile@0x{off:x}: {b.hex()}")

# Common ECDSA P-256 curve OIDs/parameter blobs we might find:
# secp256r1 OID: 1.2.840.10045.3.1.7 = 06 08 2A 86 48 CE 3D 03 01 07
# ecPublicKey OID: 1.2.840.10045.2.1 = 06 07 2A 86 48 CE 3D 02 01
needles = {
    "ecPublicKey_OID"   : bytes.fromhex("06072A8648CE3D0201"),
    "secp256r1_OID"     : bytes.fromhex("06082A8648CE3D030107"),
    "sha256_OID"        : bytes.fromhex("0609608648016503040201"),
    "rsaEncryption_OID" : bytes.fromhex("06092A864886F70D010101"),
    "sha256withRSA_OID" : bytes.fromhex("06092A864886F70D01010B"),
    "P-256_Gx_big"      : bytes.fromhex("6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296"),
    "P-256_Gy_big"      : bytes.fromhex("4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5"),
    "P-256_n_big"       : bytes.fromhex("FFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551"),
    "P-256_p_big"       : bytes.fromhex("FFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF"),
}
print("\n=== Needle search in .sys ===")
with open(p,'rb') as f:
    raw = f.read()
for name,n in needles.items():
    i=0; hits=[]
    while True:
        j = raw.find(n, i)
        if j<0: break
        hits.append(j); i = j+1
    if hits:
        print(f"  {name} hits: {[hex(h) for h in hits]}")
    else:
        print(f"  {name} NONE")

print("\n=== Needle search in b.dll ===")
with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",'rb') as f:
    rawb = f.read()
for name,n in needles.items():
    i=0; hits=[]
    while True:
        j = rawb.find(n, i)
        if j<0: break
        hits.append(j); i = j+1
    if hits:
        print(f"  {name} hits: {[hex(h) for h in hits]}")
