#!/usr/bin/env python3
"""
bdll_vmp_enter_exit.py - disasm the shared VMP enter helper (0x180390136)
and exit helper (0x180390039) identified in §5cm. Every bdll VMP chain
calls these; they are the hot core of the dispatch machinery.
"""

from __future__ import annotations

import os, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
OUT = os.path.join(EACDIR, "BDLL_VMP_ENTER_EXIT.md")

TARGETS = [
    ("VMP enter helper", 0x180390136),
    ("VMP exit helper", 0x180390039),
]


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
        fh.write("# bdll VMP Shared Enter / Exit Helper Disassembly\n\n")
        fh.write("Called by every VMP chain in bdll (§5cm). Dumping first 80 "
                 "instructions of each.\n\n")
        for label, va in TARGETS:
            off = va_to_offset(pe, va)
            host = "?"
            if off >= 0:
                for s in pe.sections:
                    rva = va - pe.OPTIONAL_HEADER.ImageBase
                    if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                        host = s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
                        break
            fh.write(f"## {label} at `0x{va:x}`\n\n")
            fh.write(f"- File offset: `0x{off:x}`\n")
            fh.write(f"- Host section: `{host}`\n\n")
            if off < 0:
                fh.write("_(outside sections)_\n\n")
                continue
            head = raw[off:off + 1024]
            fh.write("```asm\n")
            for i, insn in enumerate(md.disasm(head, va)):
                if i >= 80: break
                fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
            fh.write("```\n\n")
    pe.close()
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
