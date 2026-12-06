import pefile, struct

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
image_base = pe.OPTIONAL_HEADER.ImageBase
image = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
for s in pe.sections:
    image[s.VirtualAddress:s.VirtualAddress+len(s.get_data())] = s.get_data()

tbl_rva = 0x31cb30
tbl_base_va = image_base + tbl_rva
# Range 0x297..0x309 = 0x72, +1 = 0x73 entries
# key -> target
for i in range(0x73):
    key = 0x297 + i
    disp = struct.unpack("<i", image[tbl_rva+4*i:tbl_rva+4*i+4])[0]
    tgt = tbl_base_va + disp
    print(f"0x{key:03x} -> 0x{tgt:x}")
