import re, pefile, struct

with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", "rb") as f:
    data = f.read()

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
IB = p.OPTIONAL_HEADER.ImageBase
def off2va(off):
    for s in p.sections:
        lo = s.PointerToRawData
        hi = lo + s.SizeOfRawData
        if lo <= off < hi:
            return IB + s.VirtualAddress + (off - lo)
    return None

# 1. Prove: every plaintext ".ext" wide hit
pat_w = re.compile(rb'\.\x00([A-Za-z]\x00){2,8}\x00\x00')
print("=== wide (UTF-16LE) dot-prefixed strings (whole file) ===")
for m in pat_w.finditer(data):
    s = m.group()[:-2].decode('utf-16-le')
    print(f"  @ off={hex(m.start())} va={hex(off2va(m.start()))}: {s!r}")

# 2. Prove: every plaintext ".ext" narrow hit excluding section-name noise
pat_n = re.compile(rb'(?<![A-Za-z0-9_.])\.([a-z]{2,8})(?![A-Za-z0-9_])')
candidates = {}
for m in pat_n.finditer(data):
    s = '.' + m.group(1).decode('ascii')
    va = off2va(m.start())
    if va is None: continue
    if s in ('.text','.rdata','.data','.pdata','.rsrc','.reloc','.pdb'): continue
    candidates.setdefault(s, []).append(va)

print("\n=== narrow dot-ext strings (excl section names) ===")
for k in sorted(candidates):
    vas = candidates[k]
    print(f"  {k!r:12s} count={len(vas)} vas={','.join(hex(v) for v in vas[:3])}")

# 3. Verify FltRegisterFilter import stub location
exec_sections = []
for s in p.sections:
    if s.Characteristics & 0x20000000:
        va_s = IB + s.VirtualAddress
        exec_sections.append((va_s, va_s + s.Misc_VirtualSize, s.get_data(), s.Name.rstrip(b'\x00').decode(errors='ignore')))

# Confirm FF 25 at 0x14027c400
for va_lo, va_hi, sd, nm in exec_sections:
    if va_lo <= 0x14027c400 < va_hi:
        off = 0x14027c400 - va_lo
        stub = sd[off:off+8]
        print(f"\n=== Import stub @ 0x14027c400 ({nm}) ===")
        print(f"  raw bytes: {stub.hex()}")
        if stub[0] == 0xFF and stub[1] == 0x25:
            disp = struct.unpack("<i", stub[2:6])[0]
            tgt = 0x14027c400 + 6 + disp
            print(f"  jmp qword ptr [rip+disp] -> IAT {hex(tgt)}")
        break
