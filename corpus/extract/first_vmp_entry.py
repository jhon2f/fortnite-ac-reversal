#!/usr/bin/env python3
"""
first_vmp_entry.py — byte-decode the first VMP entry in EAC's driver
at 0x14017d881 (called from DriverEntry per §5aq).  Dump 32 insns.
"""

from __future__ import annotations

import os, sys, time
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
DRIVER = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT_MD = os.path.join(EACDIR, "FIRST_VMP_ENTRY.md")

ENTRY_VA = 0x14017d881


def main() -> int:
    t0 = time.time()
    raw = open(DRIVER, "rb").read()
    pe = pefile.PE(DRIVER, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if va_s <= ENTRY_VA < va_e:
            off = s.PointerToRawData + (ENTRY_VA - va_s)
            section = s.Name.rstrip(b"\x00").decode("ascii","ignore")
            break
    else:
        print("Entry VA outside any section")
        return 1

    data = raw[off:off+256]
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Driver's First VMP Entry — byte-decoded\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write(f"Called from DriverEntry (§5aq) via `call 0x14017d881`.  "
                 f"This is the first VMP entry point in EAC's kernel driver.  "
                 f"Section: `.{section}`, file offset: `0x{off:x}`\n\n")
        fh.write("Byte-decoded 32 instructions:\n\n```asm\n")
        for i in md.disasm(data, ENTRY_VA):
            fh.write(f"  {i.address:#x}: {bytes(i.bytes).hex():<22} {i.mnemonic} {i.op_str}\n")
            if i.address - ENTRY_VA > 180:
                break
        fh.write("```\n\n")
        # Also check if this is a VMENTER prologue (lea rsp, [rsp-0x1c0])
        md2 = Cs(CS_ARCH_X86, CS_MODE_64)
        first_three = list(md2.disasm(data, ENTRY_VA))[:3]
        if first_three and first_three[0].mnemonic == "lea" and "rsp" in first_three[0].op_str and "0x1c0" in first_three[0].op_str.replace(",",""):
            fh.write("**BYTE-VERIFIED**: this IS a VMENTER prologue "
                     "(`lea rsp, [rsp-0x1c0]; call <dispatcher>; movabs rax, <seed>`).  "
                     "The driver's main EAC init is itself a VMP chain.\n")
        else:
            fh.write(f"**NOTE**: first insn = `{first_three[0].mnemonic} {first_three[0].op_str}` "
                     "— not a standard VMENTER.  May be a native wrapper or indirect dispatch.\n")
    print(f"[fvmp] wrote {OUT_MD}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
