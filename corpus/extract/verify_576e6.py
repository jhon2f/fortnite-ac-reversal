import pefile, capstone

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
image_base = p.OPTIONAL_HEADER.ImageBase

def va_to_off(va):
    rva = va - image_base
    for s in p.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + s.Misc_VirtualSize:
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return None

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", "rb") as f:
    data = f.read()

for va in (0x1400576e6, 0x14046e812):
    off = va_to_off(va)
    print(f"\n0x{va:x} (file offset 0x{off:x}):")
    for i, ins in enumerate(md.disasm(data[off:off+200], va)):
        if i >= 20: break
        print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")

# Check IRP dereference pattern at claimed sites
sites = [0x1400881b3, 0x1400881de, 0x1400881f4, 0x1400881ff, 0x14008845f, 0x14008848a, 0x1400884a0, 0x1400884ab]
print("\nClaimed IRP->CurrentStackLocation->IoControlCode sites:")
for va in sites:
    off = va_to_off(va)
    for i, ins in enumerate(md.disasm(data[off:off+32], va)):
        if i >= 2: break
        print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
    print()
