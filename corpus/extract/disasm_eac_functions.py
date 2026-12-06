#!/usr/bin/env python3
"""Disassemble EAC driver functions by RVA."""
import sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"

RVAS = {
    "IOCTL_HANDLER": 0x1D4985,
    "MJ_CREATE_CLOSE": 0x1D48EE,
    "FLT_PREOP_CREATE_SETINFO": 0x24809A,
    "FLT_PREOP_CUSTOM_FF": 0x2480E4,
    "FLT_FILTER_UNLOAD": 0x248068,
    "DRIVER_INIT": 0x27C438,
}

pe = pefile.PE(DRIVER, fast_load=True)
image_base = pe.OPTIONAL_HEADER.ImageBase
md = Cs(CS_ARCH_X86, CS_MODE_64)

for name, rva in RVAS.items():
    print(f"\n{'='*60}")
    print(f"{name}  RVA=0x{rva:X}")
    print('='*60)
    try:
        off = pe.get_offset_from_rva(rva)
        with open(DRIVER, "rb") as f:
            f.seek(off)
            code = f.read(0x400)
        for insn in md.disasm(code, image_base + rva):
            print(f"0x{insn.address:X}: {insn.mnemonic:10} {insn.op_str}")
            if insn.mnemonic == "ret":
                break
    except Exception as e:
        print(f"ERROR: {e}")
