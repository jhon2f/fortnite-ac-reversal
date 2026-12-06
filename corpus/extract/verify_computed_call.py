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

va_start = 0x1400877c5
off_start = va_to_off(va_start)
# Dump 200-220 instructions to see around 0x140087b84
ins_list = list(md.disasm(data[off_start:off_start+0xE00], va_start))
print(f"Total insns decoded: {len(ins_list)}")
# look for call rax / call rcx etc and anything near 0x140087b84
for i, ins in enumerate(ins_list):
    if ins.address >= 0x140087b50 and ins.address <= 0x140087bd0:
        print(f"  [{i}] 0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")

# find first call near 0x140087b84
print("\nFirst 5 call instructions:")
ncalls = 0
for ins in ins_list:
    if ins.mnemonic == 'call':
        print(f"  insn#{ins_list.index(ins)} 0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
        ncalls += 1
        if ncalls >= 10: break

# check for __security_check_cookie at the end
print("\nLast 5 instructions in function:")
for ins in ins_list[-5:]:
    print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
