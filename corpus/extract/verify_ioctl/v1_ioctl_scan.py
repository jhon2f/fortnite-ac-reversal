import pefile, struct, sys

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
image_base = pe.OPTIONAL_HEADER.ImageBase

# Build full image byte map (RVA->byte)
image = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
for s in pe.sections:
    data = s.get_data()
    rva = s.VirtualAddress
    image[rva:rva+len(data)] = data

# 15 IOCTLs from prior analysis
ioctls = [0x22E007, 0x22E00F, 0x22E017, 0x22E01B, 0x22E01F, 0x22E023,
          0x22E043, 0x22E047, 0x22E04B, 0x22E04F, 0x22E053, 0x22E05B,
          0x22E063, 0x22E067, 0x22E06B]

# Decode CTL_CODE: dev=hi16, acc=bits15-14, func=bits13-2, meth=bits1-0
print("=== CTL_CODE decode ===")
for c in ioctls:
    dev = (c >> 16) & 0xFFFF
    acc = (c >> 14) & 3
    func = (c >> 2) & 0xFFF
    meth = c & 3
    print(f"0x{c:08X}: dev=0x{dev:04X} acc={acc} func=0x{func:03X} meth={meth}")

# Scan for raw ioctl constants
print("\n=== Raw IOCTL byte search ===")
for c in ioctls:
    pat = struct.pack('<I', c)
    hits = []
    pos = 0
    while True:
        i = image.find(pat, pos)
        if i < 0: break
        hits.append(i)
        pos = i + 1
    print(f"0x{c:08X}: {len(hits)} hits" + (f" @ {','.join(f'0x{h:X}' for h in hits[:5])}" if hits else ""))

