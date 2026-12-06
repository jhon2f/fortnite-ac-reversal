#!/usr/bin/env python3
"""
entry_prologues.py — for every PE, byte-decode the first 24 instructions
at AddressOfEntryPoint.
"""

from __future__ import annotations

import os, sys, time
from typing import Any, Dict, List
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_MODE_32

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
PE_MODE = {"svc": CS_MODE_32}
OUT_MD = os.path.join(EACDIR, "ENTRY_PROLOGUES.md")


def main() -> int:
    t0 = time.time()
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every PE Entry-Point Prologue (byte-decoded)\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every PE, decoded the first 24 instructions at "
                 "`AddressOfEntryPoint` — what the binary executes first.\n\n")
        for b, p in PE_PATHS.items():
            raw = open(p, "rb").read()
            pe = pefile.PE(p, fast_load=True)
            base = pe.OPTIONAL_HEADER.ImageBase
            ep_rva = pe.OPTIONAL_HEADER.AddressOfEntryPoint
            ep_va = base + ep_rva
            ep_off = None
            section_name = "?"
            for s in pe.sections:
                if s.VirtualAddress <= ep_rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                    ep_off = s.PointerToRawData + (ep_rva - s.VirtualAddress)
                    section_name = s.Name.rstrip(b"\x00").decode("ascii","ignore")
                    break
            fh.write(f"## {b}\n\n")
            fh.write(f"- `AddressOfEntryPoint` RVA: `0x{ep_rva:x}`\n")
            fh.write(f"- Entry VA: `0x{ep_va:x}`\n")
            fh.write(f"- Resides in `.{section_name}`\n")
            if ep_off is None:
                fh.write("- **ERROR: entry point outside any section.**\n\n")
                continue
            fh.write(f"- Raw file offset: `0x{ep_off:x}`\n\n")
            data = raw[ep_off:ep_off + 128]
            md = Cs(CS_ARCH_X86, PE_MODE.get(b, CS_MODE_64))
            md.detail = False
            fh.write("Byte-decoded first 24 instructions:\n\n```asm\n")
            for i in md.disasm(data, ep_va):
                fh.write(f"  {i.address:#x}: {bytes(i.bytes).hex():<18}  {i.mnemonic} {i.op_str}\n")
                if i.address - ep_va > 100:
                    break
            fh.write("```\n\n")
            print(f"[ep] {b}: entry at 0x{ep_va:x} in .{section_name}", flush=True)
    print(f"[ep] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
