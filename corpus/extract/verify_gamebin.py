import struct, os, re

ADLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat.packed (1).dll"
BDLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll"
SYS  = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
EXE  = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.exe"

def read(p):
    with open(p,"rb") as f: return f.read()

def pe_sections(data):
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    assert data[pe_off:pe_off+4] == b'PE\x00\x00'
    nsec = struct.unpack_from("<H", data, pe_off+6)[0]
    szOptHdr = struct.unpack_from("<H", data, pe_off+20)[0]
    image_base = struct.unpack_from("<Q", data, pe_off+24+24)[0]
    sections_off = pe_off + 24 + szOptHdr
    secs = []
    for i in range(nsec):
        e = sections_off + i*40
        name = data[e:e+8].rstrip(b'\x00').decode(errors='replace')
        vsize = struct.unpack_from("<I", data, e+8)[0]
        vaddr = struct.unpack_from("<I", data, e+12)[0]
        rsize = struct.unpack_from("<I", data, e+16)[0]
        raddr = struct.unpack_from("<I", data, e+20)[0]
        secs.append((name,vaddr,vsize,raddr,rsize))
    return image_base, secs

def rva_to_off(secs, rva):
    for name,vaddr,vsize,raddr,rsize in secs:
        if vaddr <= rva < vaddr + max(vsize, rsize):
            return raddr + (rva - vaddr)
    return None

def off_to_rva(secs, off):
    for name,vaddr,vsize,raddr,rsize in secs:
        if raddr <= off < raddr + rsize:
            return vaddr + (off - raddr)
    return None

# --- Claim 1: wide 'game.bin\0' search in all four binaries ---
needle_w = "game.bin\x00".encode("utf-16-le")
needle_a = b"game.bin\x00"
for label, path in [("a.dll",ADLL),("b.dll",BDLL),("driver",SYS),("exe",EXE)]:
    data = read(path)
    ib, secs = pe_sections(data)
    print(f"=== {label} base=0x{ib:x} size=0x{len(data):x}")
    offs_w = [m.start() for m in re.finditer(re.escape(needle_w), data)]
    offs_a = [m.start() for m in re.finditer(re.escape(needle_a), data)]
    for o in offs_w:
        rva = off_to_rva(secs,o)
        va = ib + rva if rva else None
        print(f"  W 'game.bin' @ file=0x{o:x} va=0x{va:x}" if va else f"  W 'game.bin' @ file=0x{o:x} (not in section)")
    for o in offs_a:
        rva = off_to_rva(secs,o)
        va = ib + rva if rva else None
        print(f"  A 'game.bin' @ file=0x{o:x} va=0x{va:x}" if va else f"  A 'game.bin' @ file=0x{o:x} (not in section)")
