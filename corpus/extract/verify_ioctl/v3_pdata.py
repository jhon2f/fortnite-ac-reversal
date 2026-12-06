import pefile, struct

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
image_base = pe.OPTIONAL_HEADER.ImageBase

# Build image byte map
image = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
for s in pe.sections:
    data = s.get_data()
    rva = s.VirtualAddress
    image[rva:rva+len(data)] = data

# Exception data directory
exc = pe.OPTIONAL_HEADER.DATA_DIRECTORY[3]
pdata_rva = exc.VirtualAddress
pdata_size = exc.Size
print(f"pdata: RVA 0x{pdata_rva:x} size 0x{pdata_size:x}  ({pdata_size//12} entries)")

# Parse pdata into list of (begin, end, unwind)
entries = []
for off in range(pdata_rva, pdata_rva+pdata_size, 12):
    b,e,u = struct.unpack("<III", image[off:off+12])
    if b == 0 and e == 0: break
    entries.append((b,e,u))
print(f"Parsed {len(entries)} entries")

# Handler RVAs from prior
handlers = {
    0x22E007: 0xc79c0,
    0x22E00F: 0xca4a3,
    0x22E017: 0xcaec2,
    0x22E01B: 0xcb391,
    0x22E01F: 0xcb637,
    0x22E023: 0xcc32f,
    0x22E043: 0xcc7f2,  # might be inline per other findings
    0x22E047: 0xcc987,
    0x22E04B: 0x576e6,
    0x22E04F: 0xcccbb,
    0x22E053: 0xccb88,
    0x22E05B: 0xccda2,
    0x22E063: 0xcdc67,
    0x22E067: 0xcde8e,
    0x22E06B: 0xce06f,
}

# Not sure these are right - lookup each
# Try to derive from offsets claimed:
# 0x22E007 +0x238 in [0xc7788..0xcb129] -> RVA = 0xc79c0
# 0x22E00F +0x2d1b -> 0xc7788+0x2d1b = 0xca4a3
# 0x22E017 +0x373a -> 0xc7788+0x373a = 0xcaec2  but 0xcaec2 > 0xcb129? let's check
print(f"0xc7788+0x373a = 0x{0xc7788+0x373a:x}  (end 0xcb129, so {'in' if 0xc7788+0x373a < 0xcb129 else 'OUT'})")
# 0xcaec2 > 0xcb129?  0xcaec2 < 0xcb129 -> yes inside
# but wait: 0xcb129 - 0xc7788 = 0x39a1, so offsets < 0x39a1 are valid
# offset 0x373a < 0x39a1 ok

def find_pdata(rva):
    for b,e,u in entries:
        if b <= rva < e:
            return (b,e,u, rva-b)
    return None

print("\n=== Handler pdata lookup ===")
for ioctl, rva in handlers.items():
    r = find_pdata(rva)
    if r is None:
        print(f"IOCTL 0x{ioctl:X} RVA 0x{rva:x}: NO PDATA")
    else:
        b,e,u,off = r
        print(f"IOCTL 0x{ioctl:X} RVA 0x{rva:x}: begin 0x{b:x} end 0x{e:x} size {e-b} off +0x{off:x}")

