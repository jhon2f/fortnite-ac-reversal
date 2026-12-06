#!/usr/bin/env python3
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

raw = open(PATH, "rb").read()

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False

# dispatcher 0x14038d576 — disasm next ~80 bytes
for va in [0x14038d063, 0x14038d2b0, 0x14038d576, 0x14038f00f]:
    off = va_to_off(va)
    if off is None:
        print("no off"); continue
    print(f"\n=== {hex(va)} ===")
    for ins in md.disasm(raw[off:off+120], va):
        print(f"{hex(ins.address):>12}  {ins.mnemonic:<8} {ins.op_str}")
        if ins.mnemonic in ("ret", "jmp") and len(ins.op_str.split()) <= 2:
            break
