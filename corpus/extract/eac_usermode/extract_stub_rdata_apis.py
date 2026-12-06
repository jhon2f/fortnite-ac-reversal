#!/usr/bin/env python3
# Resolve the xmm xmmword loads in DllMain, concat with movabs tails,
# yield the full API name strings.

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

STUB = r"C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll"
pe = pefile.PE(STUB, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase

# Build VA→bytes lookup via a flat image
image = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
for s in pe.sections:
    image[s.VirtualAddress:s.VirtualAddress + len(s.get_data())] = s.get_data()

def at(va, n):
    rva = va - ib
    return bytes(image[rva:rva+n])

# DllMain: rip-relative xmm loads with their rsp dest and the movabs/mov-dword tails
# Format: (insn_rip_after, disp, rsp_dest, tail_bytes_at_offset)
#   insn_rip_after = address of next instruction after the xmm load
pairs = [
    # xmm payload + optional tail write(s)
    (0x180001b54, 0x14ac, 0x120, [(0x10, b'\x6c\x00\x00\x00')]),              # +0x6c = 'l'
    (0x180001b6d, 0x1553, 0xe0, [(0x10, int.to_bytes(0x79726f6d654d6c,8,'little'))]),  # lMemory\0
    (0x180001b8e, 0x1552, 0x40, [(0x10, int.to_bytes(0x79726f,4,'little'))]),          # ory\0
    (0x180001ba3, 0x155d, 0xa0, [(0x0d, int.to_bytes(0x79726f6d654d6c,8,'little'))]),  # lMemory\0 at +0x0d
    (0x180001bc2, 0x149e, 0xc0, [(0x0f, int.to_bytes(0x79726f6d654d6c,8,'little'))]),  # lMemory at +0xf
    (0x180001bd9, 0x1547, 0x80, [(0x0d, int.to_bytes(0x79726f6d654d6c,8,'little'))]),  # lMemory at +0xd
    (0x180001bec, 0x1554, 0x20, [(0x10, int.to_bytes(0x79726f,4,'little'))]),          # ory at +0x10
    (0x180001bfd, 0x1563, 0x60, [(0x0d, int.to_bytes(0x79726f6d654d6c,8,'little'))]),  # lMemory at +0xd
    (0x180001c09, 0x1585, 0x100 + 0x0e, [(None, None)]),                                # upper half of last
    (0x180001c18, 0x1568, 0x100, []),                                                   # last API
]

print("=== API-name reconstruction from xmm + tail writes ===\n")
reconstructed = []
for (rip_after, disp, rsp_dest, tails) in pairs:
    payload_va = rip_after + disp
    payload = at(payload_va, 16)
    print(f"  xmm @ .rdata {payload_va:#x}  →  rsp+{rsp_dest:#x}")
    print(f"    16-byte xmm : {payload.hex()}  {bytes(b if 0x20<=b<=0x7e else 0x2e for b in payload).decode()!r}")
    buf = bytearray(payload)
    for (off, tail) in tails:
        if off is None or tail is None:
            continue
        while len(buf) < off + len(tail):
            buf.append(0)
        buf[off:off+len(tail)] = tail
        print(f"    tail @ +{off:#x} : {tail.hex()}  {bytes(b if 0x20<=b<=0x7e else 0x2e for b in tail).decode()!r}")
    # Trim at first NUL
    nul = buf.find(0)
    if nul >= 0:
        name = buf[:nul].decode('ascii', errors='replace')
    else:
        name = buf.decode('ascii', errors='replace')
    reconstructed.append(name)
    print(f"    → RESOLVED  : {name!r}\n")

print("\n=== Final kernel32/user APIs resolved by DllMain ===")
for i, n in enumerate(reconstructed):
    print(f"  [{i}]  {n}")

# Now the ntdll companion set from fn 0x180001e19
# payload addrs come from rip-relative loads at 0x180001e54, 0x180001e75, ...
print("\n\n=== fn 0x180001e19 — ntdll-side API names ===\n")
pairs2 = [
    (0x180001e54, 0x126c, 0x120, [(0x10, int.to_bytes(0x79726f6d654d6c,8,'little'))]),
    (0x180001e75, 0x126b, 0xa0, [(0x10, int.to_bytes(0x79726f,4,'little'))]),
    (0x180001e91, 0x126f, 0xe0, [(0x0d, int.to_bytes(0x79726f6d654d6c,8,'little'))]),
    (0x180001eb4, 0x11ac, 0x100, [(0x0f, int.to_bytes(0x79726f6d654d6c,8,'little'))]),
    (0x180001ec8, 0x1258, 0x40, [(0x0d, int.to_bytes(0x79726f6d654d6c,8,'little'))]),
    (0x180001ede, 0x1262, 0x80, [(0x10, int.to_bytes(0x79726f,4,'little'))]),
    (0x180001ef7, 0x1269, 0xc0, [(0x0d, int.to_bytes(0x79726f6d654d6c,8,'little'))]),
    (0x180001f03, 0x128b, 0x60 + 0x0e, [(None, None)]),
    (0x180001f13, 0x126d, 0x60, []),
]
nt_names = []
for (rip_after, disp, rsp_dest, tails) in pairs2:
    payload_va = rip_after + disp
    payload = at(payload_va, 16)
    buf = bytearray(payload)
    for (off, tail) in tails:
        if off is None or tail is None:
            continue
        while len(buf) < off + len(tail):
            buf.append(0)
        buf[off:off+len(tail)] = tail
    nul = buf.find(0)
    name = (buf[:nul] if nul>=0 else buf).decode('ascii', errors='replace')
    print(f"  .rdata {payload_va:#x}  →  {name!r}")
    nt_names.append(name)

# Plus the one at top of function:  ntdll.dll
print(f"\n  (module name constant: 'ntdll.dll')")
print(f"\n=== ntdll-side APIs ===")
for n in nt_names:
    print(f"  {n}")
