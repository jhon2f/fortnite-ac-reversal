import pefile, struct, re, sys
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
pe.parse_data_directories()
ib = pe.OPTIONAL_HEADER.ImageBase
print("ImageBase=0x%x" % ib)
for s in pe.sections:
    print("%-8s VA=0x%x VSize=0x%x RawOff=0x%x RawSize=0x%x" % (
        s.Name.rstrip(b'\x00').decode(errors='ignore'),
        s.VirtualAddress, s.Misc_VirtualSize, s.PointerToRawData, s.SizeOfRawData))

data = pe.get_memory_mapped_image()
print("size mapped=0x%x" % len(data))

# Find "game.bin" wide and ascii
needles = [
    b'g\x00a\x00m\x00e\x00.\x00b\x00i\x00n\x00\x00\x00',
    b'game.bin\x00',
    b'Easy Anti-Cheat Hash Catalogue not found',
    b'Corrupt Easy Anti-Cheat Hash Catalogue',
    b'Could not locate game executable entry in the catalogue',
    b'EAC index certificate revoked',
    b'EAC index certificate',
    b'Unknown game file',
    b'Untrusted system file',
    b'Forbidden module',
    b'Forbidden tool',
    b'Unknown file version',
    b'Missing required',
    b'executable_not_hashed',
]
for n in needles:
    i = 0
    hits = []
    while True:
        j = data.find(n, i)
        if j < 0: break
        hits.append(j)
        i = j+1
    print("%r @ %s" % (n[:30], ["0x%x" % (h+ib) for h in hits]))
