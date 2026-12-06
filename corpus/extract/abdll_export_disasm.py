#!/usr/bin/env python3
"""
abdll_export_disasm.py - disassemble the first 30 instructions at every
export in bdll (a.dll) and adll (b.dll). Direct follow-up to §5cd.
"""

from __future__ import annotations

import os, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
OUT_MD = os.path.join(EACDIR, "ABDLL_EXPORT_DISASM.md")

TARGETS = [
    ("bdll", r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"),
    ("adll", r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"),
]


def rva_to_offset(pe: pefile.PE, rva: int) -> int:
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def main() -> int:
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# bdll + adll Export Disassembly\n\n")
        for b, p in TARGETS:
            pe = pefile.PE(p, fast_load=True)
            raw = open(p, "rb").read()
            pe.parse_data_directories(directories=[
                pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]
            ])
            if not hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
                continue
            base = pe.OPTIONAL_HEADER.ImageBase
            exp = pe.DIRECTORY_ENTRY_EXPORT
            dll_name = exp.name.decode("latin-1", "replace") if exp.name else ""
            fh.write(f"## {b} - internal DLL `{dll_name}`\n\n")
            for sym in exp.symbols:
                name = sym.name.decode("latin-1", "replace") if sym.name else "(by ordinal)"
                rva = sym.address
                off = rva_to_offset(pe, rva)
                va = base + rva
                # Find host section
                host = "?"
                for s in pe.sections:
                    if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                        host = s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
                        break
                fh.write(f"### ord {sym.ordinal} `{name}` -> `0x{va:x}` (section `{host}`)\n\n")
                if off < 0:
                    fh.write("_(RVA outside sections)_\n\n")
                    continue
                head = raw[off:off + 256]
                # If host is .data, dump bytes not disasm
                if host == ".data":
                    fh.write(f"Data bytes (first 64): `{head[:64].hex()}`\n\n")
                    continue
                fh.write("```asm\n")
                for i, insn in enumerate(md.disasm(head, va)):
                    if i >= 30: break
                    fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
                fh.write("```\n\n")
            pe.close()

    print(f"wrote {OUT_MD}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
