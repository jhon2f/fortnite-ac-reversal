#!/usr/bin/env python3
"""
bdll_normal_dispatchers.py - disasm the 2 bdll dispatchers that are
called from NORMAL function paths (not trap-resume paths):
  0x180229021 - called by vtable entry #4 (§5cm)
  0x180229050 - called by bdll ord 2's full-context prologue (§5ce)
"""

from __future__ import annotations

import os, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
OUT = os.path.join(EACDIR, "BDLL_NORMAL_DISPATCHERS.md")

TARGETS = [
    ("vtable[3] call-shim dispatcher", 0x180229021),
    ("ord 2 full-context dispatcher", 0x180229050),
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
        fh.write("# bdll Normal-Path Dispatcher Disassembly\n\n")
        fh.write("The 2 bdll dispatchers called from NORMAL function paths "
                 "(not trap-resume). Complements §5cl (trap dispatchers).\n\n")
        for label, va in TARGETS:
            off = va_to_offset(pe, va)
            fh.write(f"## {label} at `0x{va:x}`\n\n")
            fh.write(f"- File offset: `0x{off:x}`\n\n")
            if off < 0:
                fh.write("_(outside sections)_\n\n")
                continue
            head = raw[off:off + 512]
            fh.write("```asm\n")
            for i, insn in enumerate(md.disasm(head, va)):
                if i >= 50: break
                fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
            fh.write("```\n\n")
    pe.close()
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
