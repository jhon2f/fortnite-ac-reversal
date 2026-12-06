#!/usr/bin/env python3
"""
entry_point_dump.py - dump the first 128 bytes at IMAGE_OPTIONAL_HEADER
.AddressOfEntryPoint for every PE and disassemble the first 32 instructions.
Shows the entry-point byte-identity of each binary.
"""

from __future__ import annotations

import os, sys, time
from typing import Dict
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_MODE_32

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   (r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", 64),
    "bdll":     (r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll", 64),
    "adll":     (r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll", 64),
    "eossdk":   (r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll", 64),
    "launcher": (r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe", 64),
    "svc":      (r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe", 32),
}
OUT_MD = os.path.join(EACDIR, "ENTRY_POINT_DUMP.md")


def rva_to_offset(pe: pefile.PE, rva: int) -> int:
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + s.Misc_VirtualSize:
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def main() -> int:
    t0 = time.time()
    results: Dict[str, dict] = {}
    for b, (p, bits) in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        ep_rva = pe.OPTIONAL_HEADER.AddressOfEntryPoint
        image_base = pe.OPTIONAL_HEADER.ImageBase
        ep_va = image_base + ep_rva
        ep_off = rva_to_offset(pe, ep_rva)
        head = raw[ep_off:ep_off + 128] if ep_off >= 0 else b""

        md = Cs(CS_ARCH_X86, CS_MODE_64 if bits == 64 else CS_MODE_32)
        md.detail = False
        insns = []
        for i, insn in enumerate(md.disasm(head, ep_va)):
            if i >= 32: break
            insns.append((insn.address, insn.bytes.hex(), insn.mnemonic, insn.op_str))

        # Find which section the EP falls in
        ep_section = "?"
        for s in pe.sections:
            if s.VirtualAddress <= ep_rva < s.VirtualAddress + s.Misc_VirtualSize:
                ep_section = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or "(unnamed)"
                break

        results[b] = {
            "bits": bits,
            "ep_rva": ep_rva,
            "ep_va": ep_va,
            "ep_off": ep_off,
            "ep_section": ep_section,
            "image_base": image_base,
            "head_hex": head.hex(),
            "insns": insns,
        }
        pe.close()
        print(f"[ep] {b}: EP VA 0x{ep_va:x} in `{ep_section}`, {len(insns)} insns", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Entry-Point Byte-Dump + Disassembly\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-dump of 128 bytes at IMAGE_OPTIONAL_HEADER.AddressOfEntryPoint + "
                 "first 32 instructions disassembled.\n\n")

        fh.write("## Entry-point summary\n\n")
        fh.write("| binary | bits | ImageBase | EP RVA | EP VA | EP section |\n")
        fh.write("|---|---:|---|---|---|---|\n")
        for b in PE_PATHS:
            r = results[b]
            fh.write(f"| {b} | {r['bits']} | `0x{r['image_base']:x}` | `0x{r['ep_rva']:x}` | "
                     f"`0x{r['ep_va']:x}` | `{r['ep_section']}` |\n")
        fh.write("\n")

        for b in PE_PATHS:
            r = results[b]
            fh.write(f"## {b}\n\n")
            fh.write(f"- EP VA: `0x{r['ep_va']:x}`\n")
            fh.write(f"- EP section: `{r['ep_section']}`\n")
            fh.write(f"- First 128 bytes (hex): `{r['head_hex'][:256]}`\n\n")
            fh.write("### First 32 instructions\n\n")
            fh.write("```asm\n")
            for addr, bhex, mnem, ops in r["insns"]:
                fh.write(f"0x{addr:x}  {bhex:<24}  {mnem:<8} {ops}\n")
            fh.write("```\n\n")

    print(f"[ep] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
