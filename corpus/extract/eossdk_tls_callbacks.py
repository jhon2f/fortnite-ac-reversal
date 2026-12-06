#!/usr/bin/env python3
"""
eossdk_tls_callbacks.py - disassemble eossdk's two TLS callback functions
first 40 instructions each, byte-level.
"""

from __future__ import annotations

import os, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
OUT = os.path.join(EACDIR, "EOSSDK_TLS_CALLBACKS.md")
P = r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll"

CALLBACKS = [0x181a6d630, 0x181a6dd40]


def va_to_offset(pe: pefile.PE, va: int) -> int:
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def main() -> int:
    pe = pefile.PE(P, fast_load=True)
    raw = open(P, "rb").read()
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# eossdk TLS Callback Disassembly\n\n")
        for cb in CALLBACKS:
            off = va_to_offset(pe, cb)
            head = raw[off:off + 256]
            fh.write(f"## Callback VA `0x{cb:x}`\n\n")
            fh.write("```asm\n")
            for i, insn in enumerate(md.disasm(head, cb)):
                if i >= 40: break
                fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
            fh.write("```\n\n")
    pe.close()
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
