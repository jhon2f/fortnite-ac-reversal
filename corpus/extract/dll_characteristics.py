#!/usr/bin/env python3
"""
dll_characteristics.py - byte-decode IMAGE_FILE_HEADER.Characteristics and
IMAGE_OPTIONAL_HEADER.DllCharacteristics for every PE. Security-posture
matrix: CFG, NX, ASLR, Integrity, SEH, TS-aware, etc.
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
OUT_MD = os.path.join(EACDIR, "DLL_CHARACTERISTICS.md")

IMAGE_FILE_FLAGS = [
    (0x0001, "RELOCS_STRIPPED"),
    (0x0002, "EXECUTABLE_IMAGE"),
    (0x0004, "LINE_NUMS_STRIPPED"),
    (0x0008, "LOCAL_SYMS_STRIPPED"),
    (0x0010, "AGGRESSIVE_WS_TRIM"),
    (0x0020, "LARGE_ADDRESS_AWARE"),
    (0x0080, "BYTES_REVERSED_LO"),
    (0x0100, "32BIT_MACHINE"),
    (0x0200, "DEBUG_STRIPPED"),
    (0x0400, "REMOVABLE_RUN_FROM_SWAP"),
    (0x0800, "NET_RUN_FROM_SWAP"),
    (0x1000, "SYSTEM"),
    (0x2000, "DLL"),
    (0x4000, "UP_SYSTEM_ONLY"),
    (0x8000, "BYTES_REVERSED_HI"),
]

DLL_CHARACTERISTICS = [
    (0x0020, "HIGH_ENTROPY_VA"),
    (0x0040, "DYNAMIC_BASE (ASLR)"),
    (0x0080, "FORCE_INTEGRITY"),
    (0x0100, "NX_COMPAT (DEP)"),
    (0x0200, "NO_ISOLATION"),
    (0x0400, "NO_SEH"),
    (0x0800, "NO_BIND"),
    (0x1000, "APPCONTAINER"),
    (0x2000, "WDM_DRIVER"),
    (0x4000, "GUARD_CF (Control Flow Guard)"),
    (0x8000, "TERMINAL_SERVER_AWARE"),
]


def decode(val: int, table) -> list:
    return [name for mask, name in table if val & mask]


def main() -> int:
    t0 = time.time()
    results: Dict[str, dict] = {}
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        fh = pe.FILE_HEADER
        oh = pe.OPTIONAL_HEADER
        results[b] = {
            "FileCharacteristics_raw": fh.Characteristics,
            "FileCharacteristics_decoded": decode(fh.Characteristics, IMAGE_FILE_FLAGS),
            "DllCharacteristics_raw": oh.DllCharacteristics,
            "DllCharacteristics_decoded": decode(oh.DllCharacteristics, DLL_CHARACTERISTICS),
            "ImageBase": oh.ImageBase,
            "SizeOfImage": oh.SizeOfImage,
            "SizeOfStackReserve": oh.SizeOfStackReserve,
            "SizeOfStackCommit": oh.SizeOfStackCommit,
            "SizeOfHeapReserve": oh.SizeOfHeapReserve,
            "SizeOfHeapCommit": oh.SizeOfHeapCommit,
            "Subsystem": oh.Subsystem,
            "SubsystemVersion": f"{oh.MajorSubsystemVersion}.{oh.MinorSubsystemVersion}",
            "LinkerVersion": f"{oh.MajorLinkerVersion}.{oh.MinorLinkerVersion}",
            "OSVersion": f"{oh.MajorOperatingSystemVersion}.{oh.MinorOperatingSystemVersion}",
            "ImageVersion": f"{oh.MajorImageVersion}.{oh.MinorImageVersion}",
            "Machine": fh.Machine,
            "TimeDateStamp": fh.TimeDateStamp,
            "CheckSum": oh.CheckSum,
        }
        pe.close()
        print(f"[dc] {b}: file=0x{fh.Characteristics:04x} dll=0x{oh.DllCharacteristics:04x}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh_out:
        fh_out.write("# EAC DLL Characteristics / Security-Posture Matrix\n\n")
        fh_out.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh_out.write("Byte-decoded from IMAGE_FILE_HEADER.Characteristics and "
                     "IMAGE_OPTIONAL_HEADER.DllCharacteristics.\n\n")

        fh_out.write("## DllCharacteristics raw values\n\n")
        fh_out.write("| binary | DllCharacteristics (hex) | FileCharacteristics (hex) |\n")
        fh_out.write("|---|---|---|\n")
        for b in PE_PATHS:
            r = results[b]
            fh_out.write(f"| {b} | `0x{r['DllCharacteristics_raw']:04x}` | `0x{r['FileCharacteristics_raw']:04x}` |\n")
        fh_out.write("\n")

        fh_out.write("## DllCharacteristics flag matrix\n\n")
        all_flags = [name for _, name in DLL_CHARACTERISTICS]
        header = "| flag | " + " | ".join(PE_PATHS.keys()) + " |"
        fh_out.write(header + "\n")
        fh_out.write("|---|" + "---|"*len(PE_PATHS) + "\n")
        for name in all_flags:
            row = [("YES" if name in results[b]["DllCharacteristics_decoded"] else "-") for b in PE_PATHS]
            fh_out.write(f"| {name} | " + " | ".join(row) + " |\n")
        fh_out.write("\n")

        fh_out.write("## FileCharacteristics flag matrix\n\n")
        all_ff = [name for _, name in IMAGE_FILE_FLAGS]
        fh_out.write("| flag | " + " | ".join(PE_PATHS.keys()) + " |\n")
        fh_out.write("|---|" + "---|"*len(PE_PATHS) + "\n")
        for name in all_ff:
            row = [("YES" if name in results[b]["FileCharacteristics_decoded"] else "-") for b in PE_PATHS]
            fh_out.write(f"| {name} | " + " | ".join(row) + " |\n")
        fh_out.write("\n")

        fh_out.write("## Image sizing and linker metadata\n\n")
        fh_out.write("| binary | ImageBase | SizeOfImage | StackRes | StackCom | HeapRes | HeapCom | Linker | Subsys | OSVer |\n")
        fh_out.write("|---|---|---:|---:|---:|---:|---:|---|---:|---|\n")
        for b in PE_PATHS:
            r = results[b]
            fh_out.write(
                f"| {b} | `0x{r['ImageBase']:x}` | {r['SizeOfImage']:,} | {r['SizeOfStackReserve']:,} | "
                f"{r['SizeOfStackCommit']:,} | {r['SizeOfHeapReserve']:,} | {r['SizeOfHeapCommit']:,} | "
                f"{r['LinkerVersion']} | {r['Subsystem']} | {r['OSVersion']} |\n"
            )
        fh_out.write("\n")

    print(f"[dc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
