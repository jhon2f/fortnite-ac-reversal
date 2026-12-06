import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
image_base = pe.OPTIONAL_HEADER.ImageBase

# Build image mapping (VA -> bytes)
def rva_to_data(rva, length):
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + s.Misc_VirtualSize:
            off = rva - s.VirtualAddress
            data = s.get_data()
            return data[off:off+length]
    return None

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

# Finding 3: 0x1400576e6 handler disasm
va = 0x1400576e6
rva = va - image_base
data = rva_to_data(rva, 128)
print(f"=== Bytes at VA 0x{va:x} (RVA 0x{rva:x}) ===")
print(data[:40].hex())
print("=== Disasm ===")
for ins in md.disasm(bytes(data), va):
    print(f"0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
    if ins.mnemonic == "jmp" and "rax" in ins.op_str.lower():
        break

