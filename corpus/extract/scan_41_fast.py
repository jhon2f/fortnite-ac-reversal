import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

code_ranges = []
all_ranges = []
for s in p.sections:
    va = IB + s.VirtualAddress
    size = s.Misc_VirtualSize
    if s.Characteristics & 0x20000000:
        code_ranges.append((va, va + size))
    all_ranges.append((va, va + size))

code_lo = min(r[0] for r in code_ranges)
code_hi = max(r[1] for r in code_ranges)

def is_code_fast(va):
    if not (code_lo <= va < code_hi):
        return False
    for lo, hi in code_ranges:
        if lo <= va < hi:
            return True
    return False

# Just scan .rdata (and unnamed data sections) for 41 consecutive qwords all in code range
for s in p.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    if name.startswith('.text'): continue
    va = IB + s.VirtualAddress
    data = s.get_data()
    n = len(data) // 8
    if n < 41: continue
    # Build qword array
    qs = struct.unpack("<" + "Q"*n, data[:n*8])
    # Rolling window
    valid = [1 if (code_lo <= q < code_hi) and is_code_fast(q) else 0 for q in qs]
    i = 0
    while i < len(valid) - 41:
        if sum(valid[i:i+41]) == 41:
            start_va = va + i*8
            print(f"{name:10s} @ {hex(start_va)}: first=", [hex(qs[i+j]) for j in range(3)], " last=", [hex(qs[i+40])])
            i += 41
        else:
            i += 1

# Also search for 41*16 (pair of qwords, each pair starts with code-ptr)
print("\n--- stride 16 (pairs) ---")
for s in p.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    if name.startswith('.text'): continue
    va = IB + s.VirtualAddress
    data = s.get_data()
    n = len(data) // 8
    if n < 82: continue
    qs = struct.unpack("<" + "Q"*n, data[:n*8])
    # Check runs where qs[i], qs[i+2], ..., qs[i+80] are all code
    i = 0
    while i < len(qs) - 82:
        ok = True
        for j in range(41):
            if not (code_lo <= qs[i+j*2] < code_hi) or not is_code_fast(qs[i+j*2]):
                ok = False; break
        if ok:
            print(f"  {name} @ {hex(va+i*8)}: first_pair=({hex(qs[i])},{hex(qs[i+1])})")
            i += 82
        else:
            i += 1
