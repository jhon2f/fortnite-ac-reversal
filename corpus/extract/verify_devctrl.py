import pefile, capstone

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
image_base = p.OPTIONAL_HEADER.ImageBase
print(f"ImageBase = 0x{image_base:x}")
print(f"AddressOfEntryPoint = 0x{image_base+p.OPTIONAL_HEADER.AddressOfEntryPoint:x}")

def rva_to_off(rva):
    for s in p.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + s.Misc_VirtualSize:
            return s.PointerToRawData + (rva - s.VirtualAddress), s.Name.decode(errors='replace').strip('\x00')
    return None, None

def va_to_off(va):
    rva = va - image_base
    return rva_to_off(rva)

for s in p.sections:
    print(f"  section {s.Name}: VA 0x{image_base+s.VirtualAddress:x}-0x{image_base+s.VirtualAddress+s.Misc_VirtualSize:x} raw 0x{s.PointerToRawData:x}")

# Check devctrl candidate
va = 0x1400877c5
off, sect = va_to_off(va)
print(f"\n0x{va:x} -> file offset 0x{off:x} ({sect})")

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True
with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", "rb") as f:
    data = f.read()

code = data[off:off+0x400]
print("First 40 instructions of claimed devctrl dispatcher 0x1400877c5:")
for i, ins in enumerate(md.disasm(code, va)):
    if i >= 40:
        break
    print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
