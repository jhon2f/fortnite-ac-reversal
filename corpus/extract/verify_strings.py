import struct

BDLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll"
with open(BDLL,"rb") as f: data = f.read()
pe_off = struct.unpack_from("<I", data, 0x3C)[0]
image_base = struct.unpack_from("<Q", data, pe_off+24+24)[0]
nsec = struct.unpack_from("<H", data, pe_off+6)[0]
szOptHdr = struct.unpack_from("<H", data, pe_off+20)[0]
sections_off = pe_off + 24 + szOptHdr
secs=[]
for i in range(nsec):
    e = sections_off + i*40
    name = data[e:e+8].rstrip(b'\x00').decode(errors='replace')
    vsize = struct.unpack_from("<I", data, e+8)[0]
    vaddr = struct.unpack_from("<I", data, e+12)[0]
    rsize = struct.unpack_from("<I", data, e+16)[0]
    raddr = struct.unpack_from("<I", data, e+20)[0]
    secs.append((name,vaddr,vsize,raddr,rsize))

def va_to_off(va):
    rva = va - image_base
    for name,vaddr,vsize,raddr,rsize in secs:
        if vaddr <= rva < vaddr + max(vsize,rsize):
            return raddr + (rva - vaddr)
    return None

for label, va in [
    ("game.bin", 0x180304524),
    ("base",     0x1803047f6),
    (".bin",     0x18030452c),
    ("File not found",0x1803049b4),
    ("hash_catalogue_name_candidate",0x1802EE300),
]:
    off = va_to_off(va)
    if off is None: 
        print(f"{label}: {va:x} not in section"); continue
    raw = data[off:off+120]
    # Try wide
    try:
        s = raw.decode("utf-16-le", errors="replace")
        # trim at double null
        cut = s.find("\x00")
        wide_str = s[:cut] if cut >= 0 else s
    except: wide_str = ""
    try:
        s2 = raw.split(b"\x00",1)[0].decode("ascii", errors="replace")
    except: s2 = ""
    print(f"{label} @ va=0x{va:x} off=0x{off:x}")
    print(f"  bytes[0:32]={raw[:32].hex()}")
    print(f"  as-wide     ={wide_str!r}")
    print(f"  as-ascii    ={s2!r}")
