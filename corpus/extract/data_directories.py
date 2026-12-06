#!/usr/bin/env python3
"""
data_directories.py - enumerate all 16 IMAGE_DATA_DIRECTORY entries per PE.
Maps each directory's RVA/size and identifies which section hosts it.
Follow-up to CHECKSUM_OVERLAY.md to locate bdll's Authenticode cert.
"""

from __future__ import annotations

import os, sys, time
from typing import Dict
import pefile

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
OUT_MD = os.path.join(EACDIR, "DATA_DIRECTORIES.md")

DIR_NAMES = [
    "EXPORT", "IMPORT", "RESOURCE", "EXCEPTION",
    "SECURITY", "BASERELOC", "DEBUG", "ARCHITECTURE",
    "GLOBALPTR", "TLS", "LOAD_CONFIG", "BOUND_IMPORT",
    "IAT", "DELAY_IMPORT", "COM_DESCRIPTOR", "RESERVED",
]


def section_for_rva(pe: pefile.PE, rva: int) -> str:
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            name = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
            return name or "(unnamed)"
    return "(outside sections)"


def main() -> int:
    t0 = time.time()
    results: Dict[str, list] = {}
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        raw = open(p, "rb").read()
        rows = []
        for i, name in enumerate(DIR_NAMES):
            d = pe.OPTIONAL_HEADER.DATA_DIRECTORY[i]
            sec = "-"
            location = "-"
            if d.VirtualAddress != 0 and d.Size != 0:
                # SECURITY directory's VirtualAddress is a FILE OFFSET, not RVA
                if name == "SECURITY":
                    # VirtualAddress = raw file offset
                    file_size = os.path.getsize(p)
                    if d.VirtualAddress + d.Size <= file_size:
                        location = f"file offset 0x{d.VirtualAddress:x}"
                        # Decide: overlay or inside section?
                        last_raw_end = max(s.PointerToRawData + s.SizeOfRawData for s in pe.sections)
                        if d.VirtualAddress >= last_raw_end:
                            sec = "OVERLAY"
                        else:
                            # Find which section contains this file offset
                            for s in pe.sections:
                                if s.PointerToRawData <= d.VirtualAddress < s.PointerToRawData + s.SizeOfRawData:
                                    sname = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
                                    sec = f"INSIDE `{sname or '(unnamed)'}`"
                                    break
                            else:
                                sec = "?"
                    else:
                        location = f"OUT-OF-FILE @ 0x{d.VirtualAddress:x}"
                else:
                    sec = section_for_rva(pe, d.VirtualAddress)
                    location = f"RVA 0x{d.VirtualAddress:x}"
            rows.append({
                "name": name,
                "rva": d.VirtualAddress,
                "size": d.Size,
                "section": sec,
                "location": location,
            })
        results[b] = rows
        pe.close()
        populated = sum(1 for r in rows if r["rva"] or r["size"])
        print(f"[dd] {b}: {populated}/16 directories populated", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC IMAGE_DATA_DIRECTORY Full Byte-Enumeration\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("All 16 data directories per PE. SECURITY's VirtualAddress is a "
                 "RAW FILE OFFSET, not an RVA.\n\n")

        for b in PE_PATHS:
            fh.write(f"## {b}\n\n")
            fh.write("| # | directory | RVA / FileOff | size | location | host section |\n")
            fh.write("|---:|---|---|---:|---|---|\n")
            for i, r in enumerate(results[b]):
                mark = "**" if r["size"] else ""
                fh.write(f"| {i} | {mark}{r['name']}{mark} | `0x{r['rva']:x}` | "
                         f"{r['size']:,} | {r['location']} | `{r['section']}` |\n")
            fh.write("\n")

    print(f"[dd] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
