import struct, re

BDLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll"
with open(BDLL,"rb") as f: data = f.read()
pe_off = struct.unpack_from("<I", data, 0x3C)[0]
image_base = struct.unpack_from("<Q", data, pe_off+24+24)[0]  # 0x180000000

# Find .pdata section
nsec = struct.unpack_from("<H", data, pe_off+6)[0]
szOptHdr = struct.unpack_from("<H", data, pe_off+20)[0]
sections_off = pe_off + 24 + szOptHdr
pdata_vaddr = pdata_raddr = pdata_size = None
for i in range(nsec):
    e = sections_off + i*40
    name = data[e:e+8].rstrip(b'\x00').decode(errors='replace')
    if name == ".pdata":
        pdata_vaddr = struct.unpack_from("<I", data, e+12)[0]
        pdata_raddr = struct.unpack_from("<I", data, e+20)[0]
        pdata_size = struct.unpack_from("<I", data, e+16)[0]

# Look for entry containing 0x1cdbdd (RVA)
target_rva = 0x1cdbdd
target_rva_fb = 0x0fb2d2
hits = []
for off in range(pdata_raddr, pdata_raddr + pdata_size - 11, 12):
    start = struct.unpack_from("<I", data, off)[0]
    end = struct.unpack_from("<I", data, off+4)[0]
    uw = struct.unpack_from("<I", data, off+8)[0]
    if start <= target_rva < end:
        hits.append(("game_bin_fn", off, start, end, uw))
    if start <= target_rva_fb < end:
        hits.append(("err_dispatch", off, start, end, uw))
    if start == 0xfb2d2:
        hits.append(("err_dispatch_exact", off, start, end, uw))
    if start == 0x1cc138:
        hits.append(("game_bin_fn_exact", off, start, end, uw))

for t, off, s, e, uw in hits:
    print(f"{t}: pdata_off=0x{off:x} start_rva=0x{s:x} end_rva=0x{e:x} unwind=0x{uw:x}  size=0x{e-s:x}")
