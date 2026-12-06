import re, struct, pefile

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

# Find UTF-16LE strings: pattern = bytes where even positions are printable ASCII and odd are 0x00
# Limit: starts with '.', len 2..12 chars + trailing 00 00
pat = re.compile(rb'\.\x00[A-Za-z0-9_]\x00[A-Za-z0-9_]\x00([A-Za-z0-9_]\x00){0,10}\x00\x00')
seen = {}
for m in pat.finditer(data):
    start = m.start()
    raw = m.group()
    s = raw[:-2].decode('utf-16-le', errors='replace')
    va = off2va(start)
    seen[s] = seen.get(s, (va, 0))
    seen[s] = (seen[s][0], seen[s][1] + 1)

# Dump all short dot-prefixed wide strings
for k in sorted(seen.keys(), key=lambda x: (-seen[x][1], x)):
    va, cnt = seen[k]
    print(f"  {k!r:25s} count={cnt} first_va={hex(va) if va else '?'}")
