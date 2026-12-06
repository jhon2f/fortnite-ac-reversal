#!/usr/bin/env python3
"""Disassemble IPC dispatcher at 0x180002902 in eac_usermode stub."""
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL = r"binaries\eac_usermode\eac_usermode_485212454814.dll"
TARGET_RVA = 0x2902

pe = pefile.PE(DLL, fast_load=True)
image_base = pe.OPTIONAL_HEADER.ImageBase
print(f"ImageBase: 0x{image_base:X}")

with open(DLL, "rb") as f:
    data = f.read()

off = pe.get_offset_from_rva(TARGET_RVA)
code = data[off:off + 0x400]

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False

print(f"\nDisassembly at RVA 0x{TARGET_RVA:X} (VA 0x{image_base + TARGET_RVA:X}):")
for insn in md.disasm(code, image_base + TARGET_RVA):
    print(f"0x{insn.address:X}: {insn.mnemonic:10} {insn.op_str}")
    if insn.mnemonic == "ret":
        break
