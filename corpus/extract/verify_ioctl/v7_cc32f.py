import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
image_base = pe.OPTIONAL_HEADER.ImageBase
image = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
for s in pe.sections:
    image[s.VirtualAddress:s.VirtualAddress+len(s.get_data())] = s.get_data()

va = 0x1400cc32f
rva = va - image_base
data = bytes(image[rva:rva+80])
print(f"Bytes at 0x{va:x}: {data[:20].hex()}")

md = Cs(CS_ARCH_X86, CS_MODE_64)
for ins in md.disasm(data, va):
    print(f"0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
    if ins.address > va + 60: break

# Check 0x1400cc33a
print()
va = 0x1400cc33a
rva = va - image_base
data = bytes(image[rva:rva+80])
print(f"At claimed real start 0x{va:x}:")
for ins in md.disasm(data, va):
    print(f"0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
    if ins.address > va + 60: break
