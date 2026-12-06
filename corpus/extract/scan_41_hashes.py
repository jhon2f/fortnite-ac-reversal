import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

# Look for 41 consecutive 32-bit or 64-bit "hash" values: non-zero, non-pointer, high-entropy
# Pointers are in 0x14... range; hashes are typically other values

# Scan .rdata and unnamed sections
ptr_lo = IB
ptr_hi = IB + 0x5000000  # loose range

sects = []
for s in p.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    va = IB + s.VirtualAddress
    data = s.get_data()
    sects.append((name, va, data))

# 4-byte hash arrays of 41 entries, all non-zero, all with top bit set (high entropy)
print("--- 32-bit uint arrays of 41 entries with non-zero diverse values ---")
for name, va, data in sects:
    if name.startswith('.text'): continue
    if len(data) < 41*4: continue
    n = len(data) // 4
    arr = struct.unpack("<" + "I"*n, data[:n*4])
    for i in range(n - 41):
        vals = arr[i:i+41]
        if 0 in vals: continue
        # no values look like pointers (0x14xx xxxx)
        if any((v & 0xFFF00000) == 0x14000000 for v in vals): continue
        # Diverse values (set size > 35)
        if len(set(vals)) < 38: continue
        # First and last differ by a lot
        print(f"  {name:10s} @ {hex(va+i*4)}: first={hex(vals[0])} last={hex(vals[40])}")
        break  # only show first hit per section
