#!/usr/bin/env python3
"""
pe_header_full.py — dump every PE's complete header (IMAGE_FILE_HEADER
+ IMAGE_OPTIONAL_HEADER + section table) with every field byte-exact.
"""

from __future__ import annotations

import os, sys, time
from typing import Any, Dict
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
OUT_MD = os.path.join(EACDIR, "PE_HEADER_FULL.md")

MACHINE_NAMES = {0x14c: "I386 (x86 32-bit)", 0x8664: "AMD64 (x64)", 0xAA64: "ARM64"}
SUBSYSTEM_NAMES = {
    1: "NATIVE (driver)", 2: "WINDOWS_GUI", 3: "WINDOWS_CUI",
    5: "OS/2", 7: "POSIX", 9: "WINDOWS_CE_GUI",
    10: "EFI_APPLICATION", 11: "EFI_BOOT_SERVICE_DRIVER",
    12: "EFI_RUNTIME_DRIVER", 13: "EFI_ROM", 14: "XBOX",
    16: "WINDOWS_BOOT_APPLICATION",
}
FILE_CHARS = {
    0x0001: "RELOCS_STRIPPED", 0x0002: "EXECUTABLE_IMAGE",
    0x0004: "LINE_NUMS_STRIPPED", 0x0008: "LOCAL_SYMS_STRIPPED",
    0x0010: "AGGRESIVE_WS_TRIM", 0x0020: "LARGE_ADDRESS_AWARE",
    0x0100: "32BIT_MACHINE", 0x0200: "DEBUG_STRIPPED",
    0x0400: "REMOVABLE_RUN_FROM_SWAP", 0x0800: "NET_RUN_FROM_SWAP",
    0x1000: "SYSTEM", 0x2000: "DLL", 0x4000: "UP_SYSTEM_ONLY",
    0x8000: "BYTES_REVERSED_HI",
}
DLL_CHARS = {
    0x0020: "HIGH_ENTROPY_VA", 0x0040: "DYNAMIC_BASE",
    0x0080: "FORCE_INTEGRITY", 0x0100: "NX_COMPAT",
    0x0200: "NO_ISOLATION", 0x0400: "NO_SEH",
    0x0800: "NO_BIND", 0x1000: "APPCONTAINER",
    0x2000: "WDM_DRIVER", 0x4000: "GUARD_CF",
    0x8000: "TERMINAL_SERVER_AWARE",
}
SEC_CHARS = {
    0x00000020: "CODE", 0x00000040: "INITIALIZED_DATA",
    0x00000080: "UNINITIALIZED_DATA", 0x00000200: "LNK_INFO",
    0x00000800: "LNK_REMOVE", 0x00001000: "LNK_COMDAT",
    0x02000000: "DISCARDABLE", 0x04000000: "NOT_CACHED",
    0x08000000: "NOT_PAGED", 0x10000000: "SHARED",
    0x20000000: "EXECUTE", 0x40000000: "READ", 0x80000000: "WRITE",
}


def decode(val, table):
    return ", ".join(name for bit, name in table.items() if val & bit) or "(none)"


def main() -> int:
    t0 = time.time()
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every PE Header — Byte-Exact Dump\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        for b, p in PE_PATHS.items():
            pe = pefile.PE(p, fast_load=True)
            fh.write(f"## {b}\n\n")
            fh.write(f"### IMAGE_FILE_HEADER\n\n")
            fh.write(f"| field | value |\n|---|---|\n")
            fh.write(f"| Machine | `0x{pe.FILE_HEADER.Machine:x}` ({MACHINE_NAMES.get(pe.FILE_HEADER.Machine, '?')}) |\n")
            fh.write(f"| NumberOfSections | {pe.FILE_HEADER.NumberOfSections} |\n")
            fh.write(f"| TimeDateStamp | `0x{pe.FILE_HEADER.TimeDateStamp:x}` ({time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(pe.FILE_HEADER.TimeDateStamp))} UTC) |\n")
            fh.write(f"| PointerToSymbolTable | `0x{pe.FILE_HEADER.PointerToSymbolTable:x}` |\n")
            fh.write(f"| NumberOfSymbols | {pe.FILE_HEADER.NumberOfSymbols} |\n")
            fh.write(f"| SizeOfOptionalHeader | `0x{pe.FILE_HEADER.SizeOfOptionalHeader:x}` |\n")
            fh.write(f"| Characteristics | `0x{pe.FILE_HEADER.Characteristics:x}` → {decode(pe.FILE_HEADER.Characteristics, FILE_CHARS)} |\n\n")

            oh = pe.OPTIONAL_HEADER
            fh.write(f"### IMAGE_OPTIONAL_HEADER\n\n")
            fh.write(f"| field | value |\n|---|---|\n")
            fh.write(f"| Magic | `0x{oh.Magic:x}` ({'PE32+' if oh.Magic == 0x20b else 'PE32' if oh.Magic == 0x10b else '?'}) |\n")
            fh.write(f"| MajorLinkerVersion | {oh.MajorLinkerVersion} |\n")
            fh.write(f"| MinorLinkerVersion | {oh.MinorLinkerVersion} |\n")
            fh.write(f"| SizeOfCode | `0x{oh.SizeOfCode:x}` ({oh.SizeOfCode:,} bytes) |\n")
            fh.write(f"| SizeOfInitializedData | `0x{oh.SizeOfInitializedData:x}` |\n")
            fh.write(f"| SizeOfUninitializedData | `0x{oh.SizeOfUninitializedData:x}` |\n")
            fh.write(f"| AddressOfEntryPoint | `0x{oh.AddressOfEntryPoint:x}` |\n")
            fh.write(f"| BaseOfCode | `0x{oh.BaseOfCode:x}` |\n")
            fh.write(f"| ImageBase | `0x{oh.ImageBase:x}` |\n")
            fh.write(f"| SectionAlignment | `0x{oh.SectionAlignment:x}` |\n")
            fh.write(f"| FileAlignment | `0x{oh.FileAlignment:x}` |\n")
            fh.write(f"| Subsystem | {oh.Subsystem} ({SUBSYSTEM_NAMES.get(oh.Subsystem,'?')}) |\n")
            fh.write(f"| DllCharacteristics | `0x{oh.DllCharacteristics:x}` → {decode(oh.DllCharacteristics, DLL_CHARS)} |\n")
            fh.write(f"| SizeOfStackReserve | `0x{oh.SizeOfStackReserve:x}` |\n")
            fh.write(f"| SizeOfStackCommit | `0x{oh.SizeOfStackCommit:x}` |\n")
            fh.write(f"| SizeOfHeapReserve | `0x{oh.SizeOfHeapReserve:x}` |\n")
            fh.write(f"| SizeOfHeapCommit | `0x{oh.SizeOfHeapCommit:x}` |\n")
            fh.write(f"| Checksum | `0x{oh.CheckSum:x}` |\n\n")

            fh.write(f"### Sections ({pe.FILE_HEADER.NumberOfSections})\n\n")
            fh.write("| section | VA | raw off | raw size | virt size | Characteristics |\n|---|---|---:|---:|---:|---|\n")
            for s in pe.sections:
                name = s.Name.rstrip(b"\x00").decode("ascii","ignore") or "<anon>"
                va = oh.ImageBase + s.VirtualAddress
                chars = decode(s.Characteristics, SEC_CHARS)
                fh.write(f"| `.{name}` | `0x{va:x}` | 0x{s.PointerToRawData:x} | {s.SizeOfRawData:,} | {s.Misc_VirtualSize:,} | `0x{s.Characteristics:x}` → {chars} |\n")
            fh.write("\n")
            print(f"[peh] {b}: dumped", flush=True)
    print(f"[peh] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
