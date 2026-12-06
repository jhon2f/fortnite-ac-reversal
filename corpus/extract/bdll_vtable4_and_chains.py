#!/usr/bin/env python3
"""
bdll_vtable4_and_chains.py - disasm (a) the 4th pointer in bdll ord 3's
vtable (0x18022de00) and (b) the 3 VMP chain targets that the trap
dispatchers jump into: 0x1803d5cb4, 0x18039e0d2, 0x1803a0690.
"""

from __future__ import annotations

import os, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
OUT = os.path.join(EACDIR, "BDLL_VTABLE4_AND_CHAINS.md")

TARGETS = [
    ("vtable ord3 entry #4 (non-MACHFRAME)", 0x18022de00),
    ("VMP chain target from dispatcher #1 (DR0 path dest)", 0x1803d5cb4),
    ("VMP chain target from dispatcher #2 (CR access path dest)", 0x18039e0d2),
    ("VMP chain target from dispatcher #3 (RAX stash path dest)", 0x1803a0690),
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
        fh.write("# bdll Vtable Entry #4 + VMP Chain Targets\n\n")
        for label, va in TARGETS:
            off = va_to_offset(pe, va)
            # Find host section
            host = "?"
            if off >= 0:
                for s in pe.sections:
                    rva = va - pe.OPTIONAL_HEADER.ImageBase
                    if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                        host = s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
                        break
            fh.write(f"## {label}\n\n")
            fh.write(f"- VA: `0x{va:x}`\n")
            fh.write(f"- File offset: `0x{off:x}`\n")
            fh.write(f"- Host section: `{host}`\n\n")
            if off < 0:
                fh.write("_(VA outside sections)_\n\n")
                continue
            head = raw[off:off + 512]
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
