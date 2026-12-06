import pefile, capstone, struct, re

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
image_base = p.OPTIONAL_HEADER.ImageBase
aoep = image_base+p.OPTIONAL_HEADER.AddressOfEntryPoint

def va_to_off(va):
    rva = va - image_base
    for s in p.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + s.Misc_VirtualSize:
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return None

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", "rb") as f:
    data = f.read()

# Dump entry stub at 0x14027c438
off = va_to_off(aoep)
print(f"Entry stub @ 0x{aoep:x} (offset 0x{off:x}):")
for i, ins in enumerate(md.disasm(data[off:off+64], aoep)):
    if i >= 10: break
    print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")

# Dump 0x14017d881
va = 0x14017d881
off = va_to_off(va)
print(f"\n0x{va:x} first 30 insns (offset 0x{off:x}):")
for i, ins in enumerate(md.disasm(data[off:off+400], va)):
    if i >= 30: break
    print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")

# Check pdata for coverage of 0x1400877c5 and 0x1400576e6
pdata_sect = [s for s in p.sections if b'.pdata' in s.Name][0]
pd = data[pdata_sect.PointerToRawData:pdata_sect.PointerToRawData+pdata_sect.SizeOfRawData]

for target_rva in [0x877c5, 0x576e6]:
    hit = None
    for i in range(0, len(pd)-12, 12):
        start, end, unw = struct.unpack("<III", pd[i:i+12])
        if start == 0 and end == 0: break
        if start <= target_rva < end:
            hit = (start, end, unw)
            break
    print(f"\npdata for RVA 0x{target_rva:x}: {hit}")

# Count gs:188 reads in .text
text_sect = [s for s in p.sections if s.Name.startswith(b'.text')][0]
text = data[text_sect.PointerToRawData:text_sect.PointerToRawData+text_sect.SizeOfRawData]
pat = re.compile(b'\x65\x48\x8b[\x04-\x3c]\x25\x88\x01\x00\x00')
hits = [m.start() for m in pat.finditer(text)]
print(f"\ngs:[0x188] reads in .text: {len(hits)}")

# Check follow-up for +0xB8 within 4 instructions
within_B8 = 0
within_other = []
for h in hits:
    va_h = text_sect.VirtualAddress + h + image_base
    insns = list(md.disasm(text[h:h+64], va_h))
    if len(insns) < 2: continue
    # first instruction is the gs load, extract destination reg
    first = insns[0]
    for ins in insns[1:5]:
        # look for [rXX+0xB8] load
        if '+ 0xb8' in ins.op_str or '+ 0xB8' in ins.op_str or '0xb8]' in ins.op_str:
            within_B8 += 1
            break

print(f"gs:[0x188] followed by [+0xB8] load within 4 insns: {within_B8}")
