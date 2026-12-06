#!/usr/bin/env python3
"""
bdll_trap_dispatchers.py - disassemble the 3 VMP dispatchers that bdll's
MACHFRAME trampolines (§5ck) tail-call into: 0x180228f6e, 0x180228f9a,
0x180228ff5. Each disassembled to first 40 instructions.
"""

from __future__ import annotations

import os, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
OUT = os.path.join(EACDIR, "BDLL_TRAP_DISPATCHERS.md")

TARGETS = [0x180228f6e, 0x180228f9a, 0x180228ff5]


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
        fh.write("# bdll Trap-Resume Dispatcher Disassembly\n\n")
        fh.write("Byte-decode of the 3 VMP dispatchers that bdll's "
                 "MACHFRAME trampolines tail-call (§5ck follow-up).\n\n")
        for va in TARGETS:
            off = va_to_offset(pe, va)
            if off < 0:
                fh.write(f"## `0x{va:x}` - RVA outside sections\n\n")
                continue
            head = raw[off:off + 512]
            fh.write(f"## Dispatcher at `0x{va:x}` (file offset `0x{off:x}`)\n\n")
            fh.write("```asm\n")
            for i, insn in enumerate(md.disasm(head, va)):
                if i >= 40: break
                fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
            fh.write("```\n\n")
    pe.close()
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
