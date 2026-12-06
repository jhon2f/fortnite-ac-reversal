#!/usr/bin/env python3
"""
adll_divtrap_decode.py — byte-decode the two adll divide-by-register
anti-debug trap sites (0x18005c69d div r8, 0x180006220 div r11).
Shows the preceding instructions that set up the trap.
"""

from __future__ import annotations

import os, struct, sys, time
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
ADLL = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
OUT_MD = os.path.join(EACDIR, "ADLL_DIVTRAP_DECODE.md")

TRAP_VAS = [
    (0x18005c69d, "div r8"),
    (0x180006220, "div r11"),
]


def main() -> int:
    raw = open(ADLL, "rb").read()
    pe = pefile.PE(ADLL, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    sections = []
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        sections.append((va_s, va_e, s.PointerToRawData,
                         bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE),
                         s.Name.rstrip(b"\x00").decode("ascii","ignore")))

    def resolve(va):
        for va_s, va_e, off, ex, _ in sections:
            if va_s <= va < va_e:
                return off + (va - va_s)
        return None

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# adll Divide-Trap Anti-Debug Sites — byte-decoded\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Two adll divide-by-register sites halt 99 of 627 chains with "
                 "`#DE` divide-by-zero.  Byte-decode the surrounding "
                 "instructions to see the anti-debug setup.\n\n")

        for va, insn_name in TRAP_VAS:
            off = resolve(va)
            if off is None:
                fh.write(f"## {insn_name} @ `0x{va:x}` — outside sections\n\n")
                continue
            start = max(0, off - 128)
            data = raw[start:off + 16]
            md = Cs(CS_ARCH_X86, CS_MODE_64)
            md.detail = False
            insns = list(md.disasm(data, va - 128))
            fh.write(f"## `{insn_name}` @ `0x{va:x}`\n\n")
            fh.write(f"Raw bytes at VA (first 16): `{raw[off:off+16].hex()}`\n\n")
            fh.write("Preceding + trap insns (byte-decoded):\n\n```asm\n")
            for i in insns[-30:]:
                marker = "  → TRAP" if i.address == va else ""
                fh.write(f"  {i.address:#x}: {i.mnemonic} {i.op_str}{marker}\n")
            fh.write("```\n\n")

            # Try to read the divisor register's recent setter
            divisor_reg = insn_name.split()[1]  # "r8" or "r11"
            fh.write(f"### What sets `{divisor_reg}` before the trap\n\n")
            import re
            for i in reversed(insns):
                if i.address >= va:
                    continue
                if i.mnemonic in {"mov", "movabs", "xor"} and i.op_str.lower().startswith(f"{divisor_reg},"):
                    fh.write(f"Most recent writer: `{i.address:#x}: {i.mnemonic} {i.op_str}`\n\n")
                    break

    print(f"[divtrap] wrote {OUT_MD}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
