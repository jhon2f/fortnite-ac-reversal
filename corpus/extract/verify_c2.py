import struct, re

BDLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll"
with open(BDLL,"rb") as f: data = f.read()
pe_off = struct.unpack_from("<I", data, 0x3C)[0]
nsec = struct.unpack_from("<H", data, pe_off+6)[0]
szOptHdr = struct.unpack_from("<H", data, pe_off+20)[0]
image_base = struct.unpack_from("<Q", data, pe_off+24+24)[0]
sections_off = pe_off + 24 + szOptHdr
secs=[]
for i in range(nsec):
    e = sections_off + i*40
    name = data[e:e+8].rstrip(b'\x00').decode(errors='replace')
    vsize = struct.unpack_from("<I", data, e+8)[0]
    vaddr = struct.unpack_from("<I", data, e+12)[0]
    rsize = struct.unpack_from("<I", data, e+16)[0]
    raddr = struct.unpack_from("<I", data, e+20)[0]
    secs.append((name,vaddr,vsize,raddr,rsize))
    print(name, hex(vaddr), hex(vsize), hex(raddr), hex(rsize))

def rva_to_off(rva):
    for name,vaddr,vsize,raddr,rsize in secs:
        if vaddr <= rva < vaddr + max(vsize, rsize):
            return raddr + (rva - vaddr)
    return None

# Target VA for game.bin wide string
target_va = 0x180304524

# Scan .text for LEA/MOV RIP-relative refs matching target_va
# Instruction forms: 48 8d XX disp32, 4c 8d XX disp32 (LEA REX.W)
# Check each occurrence: instr_end = base_offset + instr_len; next_rip = va + instr_len; absolute = next_rip + disp32
# We will find .text section
text = [s for s in secs if s[0] == ".text"][0]
tname, tv, tvs, tr, trs = text
print(f"\ntext: vaddr=0x{tv:x} rsize=0x{trs:x}")

# Brute-force scan every byte offset for LEA REX.W instructions
found = []
for off in range(tr, tr + trs - 7):
    b0 = data[off]
    b1 = data[off+1]
    b2 = data[off+2]
    if b0 in (0x48, 0x4C, 0x49, 0x4D) and b1 == 0x8D:
        # ModRM byte - RIP-relative is mod=00, rm=101 -> 0x05, 0x0D, 0x15, 0x1D, 0x25, 0x2D, 0x35, 0x3D
        mod = b2 >> 6
        rm = b2 & 7
        if mod == 0 and rm == 5:
            disp32 = struct.unpack_from("<i", data, off+3)[0]
            instr_len = 7
            next_rip_rva = (off - tr) + tv + instr_len
            target_rva = next_rip_rva + disp32
            target_va_calc = image_base + target_rva
            if target_va_calc == target_va:
                this_va = image_base + tv + (off - tr)
                found.append((off, this_va, disp32))

print(f"\nFound {len(found)} LEA xrefs to game.bin wide string")
for off, va, disp in found:
    print(f"  file=0x{off:x} va=0x{va:x} disp=0x{disp:x}")

# Also scan MOV reg, [rip+disp] = 48 8B XX / 4C 8B XX with modrm mod=00 rm=5
print("\nAlso checking MOV reg,[rip+disp] variants...")
found2 = []
for off in range(tr, tr + trs - 7):
    b0 = data[off]
    b1 = data[off+1]
    b2 = data[off+2]
    if b0 in (0x48, 0x4C, 0x49, 0x4D) and b1 in (0x8B,):
        mod = b2 >> 6
        rm = b2 & 7
        if mod == 0 and rm == 5:
            disp32 = struct.unpack_from("<i", data, off+3)[0]
            instr_len = 7
            next_rip_rva = (off - tr) + tv + instr_len
            target_rva = next_rip_rva + disp32
            target_va_calc = image_base + target_rva
            if target_va_calc == target_va:
                this_va = image_base + tv + (off - tr)
                found2.append((off, this_va, disp32))
print(f"MOV refs: {len(found2)}")
for off, va, disp in found2:
    print(f"  file=0x{off:x} va=0x{va:x} disp=0x{disp:x}")

# Verify the claim about containing function 0x1801cc138-0x1801cdcb8
print("\n0x1801cdbdd falls inside 0x1801cc138-0x1801cdcb8?", 0x1801cc138 <= 0x1801cdbdd <= 0x1801cdcb8)
