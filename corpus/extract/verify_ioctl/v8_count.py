import pefile, struct

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
image_base = pe.OPTIONAL_HEADER.ImageBase
image = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
for s in pe.sections:
    image[s.VirtualAddress:s.VirtualAddress+len(s.get_data())] = s.get_data()

# Exact count for jmp table
tbl_rva = 0x31cb30
targets = []
for i in range(0x73):
    disp = struct.unpack("<i", image[tbl_rva+4*i:tbl_rva+4*i+4])[0]
    targets.append(image_base+tbl_rva+disp)

from collections import Counter
c = Counter(targets)
print(f"Total entries: {len(targets)}")
print(f"Unique targets: {len(c)}")
default = max(c.values())
print(f"Default count: {default}")
print(f"Non-default positions: {len(targets)-default}")
non_default_unique = len(c) - 1
print(f"Non-default unique targets: {non_default_unique}")

# Enumerate pdata entries in 0xc7000-0xcf000
exc = pe.OPTIONAL_HEADER.DATA_DIRECTORY[3]
pdata_rva = exc.VirtualAddress
pdata_size = exc.Size

funcs_in_cluster = []
for off in range(pdata_rva, pdata_rva+pdata_size, 12):
    b,e,u = struct.unpack("<III", image[off:off+12])
    if b == 0 and e == 0: break
    if 0xc7000 <= b < 0xcf000:
        funcs_in_cluster.append((b,e,e-b))

print(f"\npdata functions in 0xc7000-0xcf000: {len(funcs_in_cluster)}")
for b,e,sz in funcs_in_cluster:
    print(f"  0x{b:x}..0x{e:x} ({sz}B)")
