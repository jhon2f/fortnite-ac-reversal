import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

# Get executable section ranges to identify code pointers
code_ranges = []
rdata_ranges = []
all_data_ranges = []
for s in p.sections:
    va = IB + s.VirtualAddress
    size = s.Misc_VirtualSize
    if s.Characteristics & 0x20000000:
        code_ranges.append((va, va + size, s.Name.rstrip(b'\x00')))
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    if name in ('.rdata', '.data', ''):
        rdata_ranges.append((va, va + size, s.Name.rstrip(b'\x00')))
    all_data_ranges.append((va, va + size, s.Name.rstrip(b'\x00')))

def is_code(va):
    for lo, hi, _ in code_ranges:
        if lo <= va < hi:
            return True
    return False
def is_data(va):
    for lo, hi, _ in all_data_ranges:
        if lo <= va < hi:
            return True
    return False

# Scan .rdata-ish sections for sequences of 41 qwords that point into code (code_ptr array)
targets = []
for s in p.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    va = IB + s.VirtualAddress
    data = s.get_data()
    if len(data) < 41*8: continue
    # Scan with 8-byte stride for 41-ptr runs where every pointer is code
    for i in range(0, len(data) - 41*8, 8):
        ok = True
        ptrs = []
        for j in range(41):
            v = struct.unpack("<Q", data[i + j*8:i + j*8+8])[0]
            ptrs.append(v)
            if not is_code(v):
                ok = False
                break
        if ok:
            targets.append((va + i, ptrs[:3]))

print(f"Found {len(targets)} 41-pointer code arrays")
for va, head in targets[:20]:
    print("  @", hex(va), "first:", [hex(x) for x in head])

# Also look for 41-stride struct arrays; sweep strides 8..64
print("\n--- stride sweep ---")
for s in p.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    va = IB + s.VirtualAddress
    data = s.get_data()
    for stride in (8, 16, 24, 32, 40):
        total = 41 * stride
        if len(data) < total: continue
        # Check "all first-field qwords are code ptrs" OR "all are hash-like (high bits nonzero, not addresses)"
        for i in range(0, len(data) - total, 8):
            code_ptr_run = True
            hash_run = True
            data_ptr_run = True
            vals = []
            for j in range(41):
                v = struct.unpack("<Q", data[i + j*stride:i + j*stride+8])[0]
                vals.append(v)
                if not is_code(v):
                    code_ptr_run = False
                if v < 0x10000 or v > 0xFFFFFFFFFFFF:
                    hash_run = False
                if not is_data(v):
                    data_ptr_run = False
            if code_ptr_run or data_ptr_run:
                label = "CODE" if code_ptr_run else "DATA"
                print(f"  stride={stride} {label} @ {hex(va+i)} head={[hex(x) for x in vals[:3]]}")
