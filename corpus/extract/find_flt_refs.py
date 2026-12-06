import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

# Find xrefs to IAT slot 0x14031de78 - need "call qword ptr [rip+disp]" where target == IAT
IAT_VA = 0x14031de78

# Find all sections
for s in p.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    va = IB + s.VirtualAddress
    sz = s.SizeOfRawData
    data = s.get_data()
    print(f"Section {name} VA={hex(va)} size={hex(sz)}")

# Find call qword ptr [rip+disp32] -> IAT_VA
# Patterns: FF 15 xx xx xx xx  (call indirect), FF 25 xx xx xx xx (jmp indirect)
hits = []
for s in p.sections:
    if not (s.Characteristics & 0x20000000):
        continue
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    va = IB + s.VirtualAddress
    data = s.get_data()
    for i in range(len(data) - 6):
        if data[i] == 0xFF and data[i+1] in (0x15, 0x25):
            disp = struct.unpack("<i", data[i+2:i+6])[0]
            target = va + i + 6 + disp
            if target == IAT_VA:
                hits.append((va + i, data[i+1]))
                
for h in hits:
    print("call/jmp FltRegisterFilter @ VA", hex(h[0]), "op:", hex(h[1]))
