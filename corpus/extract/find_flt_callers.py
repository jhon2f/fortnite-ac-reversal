import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

# Stub at 0x14027c400
STUB = 0x14027c400

hits = []
for s in p.sections:
    if not (s.Characteristics & 0x20000000):
        continue
    va = IB + s.VirtualAddress
    data = s.get_data()
    # E8 xx xx xx xx  call rel32
    # E9 xx xx xx xx  jmp rel32
    # Also search for any 32-bit absolute offset to STUB in .text/.rdata (via mov imm32 or lea rip+disp)
    for i in range(len(data) - 5):
        op = data[i]
        if op in (0xE8, 0xE9):
            disp = struct.unpack("<i", data[i+1:i+5])[0]
            target = va + i + 5 + disp
            if target == STUB:
                hits.append((va + i, op))
    # lea rax,[rip+disp] -> 48 8D 05 disp32; mov reg64,[rip+disp] -> 48 8B ?? disp32
    for i in range(len(data) - 7):
        if data[i] == 0x48 and data[i+1] == 0x8D and (data[i+2] & 0xC7) == 0x05:
            disp = struct.unpack("<i", data[i+3:i+7])[0]
            target = va + i + 7 + disp
            if target == STUB:
                hits.append((va + i, 0x8D))

print(len(hits), "hits")
for h in hits[:60]:
    print("  @", hex(h[0]), "op", hex(h[1]))
