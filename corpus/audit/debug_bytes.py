import struct
from pathlib import Path

ROOT = Path(r"C:\Users\user\Downloads\eac")
raw = (ROOT / "EasyAntiCheat_EOS.sys").read_bytes()
e_lfanew = struct.unpack_from("<I", raw, 0x3C)[0]
coff = e_lfanew + 4
nsec = struct.unpack_from("<H", raw, coff + 2)[0]
opt_size = struct.unpack_from("<H", raw, coff + 16)[0]
opt = coff + 20
image_base = struct.unpack_from("<Q", raw, opt + 24)[0]
print(f"image_base {image_base:#x}, sections {nsec}")
secs = []
sh = opt + opt_size
for i in range(nsec):
    o = sh + i * 40
    name = raw[o:o + 8].rstrip(b"\x00").decode(errors="replace")
    vsize, va, rawsize, rawptr = struct.unpack_from("<IIII", raw, o + 8)
    secs.append((name, va, vsize, rawsize, rawptr))
    print(f"  {name:10} va={va:#010x} vsize={vsize:#010x} rawsize={rawsize:#010x} rawptr={rawptr:#010x}")

for va in (0x14038D171, 0x14038D3BB, 0x14038D063, 0x14038D2B0):
    rva = va - image_base
    print(f"\nVA {va:#x} rva {rva:#x}")
    for name, sva, vsize, rawsize, rawptr in secs:
        if sva <= rva < sva + max(vsize, rawsize):
            o = rva - sva + rawptr
            in_raw = rva - sva < rawsize
            b = raw[o:o + 40] if in_raw else b"(beyond raw data)"
            print(f"  via {name}: off={o:#x} in_raw={in_raw}")
            if isinstance(b, bytes):
                print(f"    {b.hex(' ')}")
