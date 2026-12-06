#!/usr/bin/env python3
"""Resolve strong EAC signature-DB hits using the matched kernel public PDB."""
from __future__ import annotations

import hashlib
import json
import struct
import subprocess
import uuid
from pathlib import Path

import pefile

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
KERNEL = Path(r"C:\Windows\System32\ntoskrnl.exe")
PDB = Path(r"C:\symbols\ntkrnlmp.pdb\F57E740B088E5056E8AF0772F1CC5BEB1\ntkrnlmp.pdb")
DBH = Path(r"C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\dbh.exe")
MODBASE = 0x1000000  # dbh's reported default base for this module.

# Offsets below are FILE offsets in ntoskrnl.exe, as used by the source dossier.
HITS = [
    (1, 0x23E3AB, ".text", 14, "unique"),
    (4, 0x651AD4, "PAGE", 23, "unique_ntos"),
    (6, 0x85EF08, "PAGE", 15, "paired"),
    (6, 0x85EF82, "PAGE", 15, "paired"),
    (13, 0x6B7CA5, "PAGE", 13, "unique"),
    (16, 0x4E66E8, ".text", 18, "unique_text"),
    (22, 0x465B24, ".text", 32, "unique"),
    (23, 0x908428, "PAGEKD", 9, "unique_pagekd"),
    (26, 0x8855DE, "PAGE", 9, "unique"),
    (27, 0x6CE08E, "PAGE", 9, "unique"),
    (31, 0x4181F3, ".text", 10, "unique"),
    (34, 0x46B3AA, ".text", 10, "unique"),
    (35, 0x2CD0B0, ".text", 17, "unique_gs_load"),
    (36, 0x5EF240, "PAGE", 26, "unique"),
    (38, 0x7F6698, "PAGE", 11, "unique_page"),
    (40, 0x46BA95, ".text", 9, "unique"),
    (41, 0x456DDB, ".text", 13, "unique_text"),
]

DB_FILE_OFFSETS = {
    1: 0x2DD040, 4: 0x2DD0F0, 6: 0x2DD158, 13: 0x2DF5A8,
    16: 0x2E06D2, 22: 0x2FC9B8, 23: 0x2FCA10, 26: 0x3023D0,
    27: 0x302400, 31: 0x3034B8, 34: 0x309872, 35: 0x3103D0,
    36: 0x3110A8, 38: 0x311130, 40: 0x3111D8, 41: 0x311208,
}


def verify_pdb_identity() -> None:
    pe = pefile.PE(str(KERNEL))
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_DEBUG"]])
    raw = KERNEL.read_bytes()
    rsds = None
    for entry in pe.DIRECTORY_ENTRY_DEBUG:
        record = entry.struct
        data = raw[record.PointerToRawData:record.PointerToRawData + record.SizeOfData]
        if data[:4] == b"RSDS":
            rsds = data
            break
    assert rsds is not None
    guid = uuid.UUID(bytes_le=rsds[4:20]).hex.upper()
    age = struct.unpack_from("<I", rsds, 20)[0]
    assert PDB.parent.name == guid + "1", (PDB.parent.name, guid, age)
    assert PDB.name.encode() in rsds


def verify_masked_hit(driver: bytes, kernel_pe: pefile.PE, subpattern: int,
                      file_offset: int, rva: int, section: str, size: int) -> None:
    db = DB_FILE_OFFSETS[subpattern]
    tag = driver[db:db + 8].rstrip(b"\x00").decode("ascii")
    actual_size = struct.unpack_from("<I", driver, db + 8)[0]
    assert tag == section and actual_size == size
    pattern = driver[db + 16:db + 16 + size]
    mask = driver[db + 16 + size:db + 16 + 2 * size]
    actual = kernel_pe.get_data(rva, size)
    assert len(actual) == size
    assert all((actual_byte ^ pattern_byte) & mask_byte == 0
               for actual_byte, pattern_byte, mask_byte in zip(actual, pattern, mask))
    owner = next((s for s in kernel_pe.sections
                  if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData)),
                 None)
    assert owner is not None
    assert owner.Name.rstrip(b"\x00").decode("ascii") == section


def resolve(rva: int) -> tuple[str, int]:
    command = [str(DBH), f"-s:{PDB.parents[2]}", str(KERNEL), "addr", f"{MODBASE + rva:X}"]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    name = None
    symbol_address = None
    for line in result.stdout.splitlines():
        stripped = line.strip()
        if stripped.startswith("name :"):
            name = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("addr :"):
            symbol_address = int(stripped.split(":", 1)[1].strip(), 16)
    if not name or symbol_address is None:
        raise RuntimeError(f"dbh could not resolve {rva:#x}: {result.stdout!r} {result.stderr!r}")
    return name, symbol_address - MODBASE


def main() -> None:
    verify_pdb_identity()
    driver = DRIVER.read_bytes()
    kernel_pe = pefile.PE(str(KERNEL))
    kernel_pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]
    ])
    functions = [(entry.struct.BeginAddress, entry.struct.EndAddress)
                 for entry in kernel_pe.DIRECTORY_ENTRY_EXCEPTION]
    rows = []
    excluded = []
    for subpattern, file_offset, section, size, selector in HITS:
        rva = kernel_pe.get_rva_from_offset(file_offset)
        verify_masked_hit(driver, kernel_pe, subpattern, file_offset, rva, section, size)
        name, symbol_rva = resolve(rva)
        function = next(((begin, end) for begin, end in functions if begin <= rva < end), None)
        same_function = function is not None and function[0] <= symbol_rva <= rva
        adjacent_fragment = (function is not None and 0 <= function[0] - symbol_rva <= 0x1000
                             and 0 <= rva - symbol_rva <= 0x1000)
        accepted = (same_function or adjacent_fragment) and not name.startswith("??")
        row = {
            "subpattern": subpattern,
            "file_offset": file_offset,
            "rva": rva,
            "section": section,
            "size": size,
            "selector": selector,
            "masked_bytes_verified": True,
            "symbol": name,
            "symbol_rva": symbol_rva,
            "offset_in_symbol": rva - symbol_rva,
            "function_rva": function[0] if function else None,
            "function_end_rva": function[1] if function else None,
        }
        if accepted:
            rows.append(row)
            print(f"[{subpattern:02d}] foff={file_offset:#x} rva={rva:#x} -> {name}+0x{rva - symbol_rva:x}")
        else:
            excluded.append(row)
            print(f"[{subpattern:02d}] foff={file_offset:#x} rva={rva:#x} -> unresolved ({name} fails function consistency)")

    payload = {
        "kernel_sha256": hashlib.sha256(KERNEL.read_bytes()).hexdigest().upper(),
        "pdb": str(PDB),
        "pdb_identity_verified": True,
        "rows": rows,
        "excluded": excluded,
    }
    (ROOT / "extract" / "signature_symbol_map.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# EAC Signature DB — Matched Kernel Symbol Map",
        "",
        f"Kernel SHA256: `{payload['kernel_sha256']}`",
        f"PDB: `{PDB}`",
        "PDB identity verified against the installed kernel's RSDS GUID and age.",
        "Every candidate is first verified against the DB pattern and mask at its",
        "PE-converted kernel RVA, including the expected section name.",
        "",
        "Only distinctive, section-matching hits are included. Generic short",
        "anchors and mismatched-section matches are intentionally excluded.",
        "A public symbol must belong to the hit's RUNTIME_FUNCTION or begin within",
        "0x1000 bytes before that function fragment. Other nearest-symbol results",
        "remain unresolved in the JSON `excluded` list. No row proves a triggering",
        "predicate or live hit.",
        "",
        "| Subpattern | Kernel file offset | RVA | Rule section | Size | Public symbol | Offset |",
        "|---:|---:|---:|---|---:|---|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['subpattern']} | `0x{row['file_offset']:X}` | `0x{row['rva']:X}` | "
            f"`{row['section']}` | {row['size']} | `{row['symbol']}` | "
            f"`0x{row['offset_in_symbol']:X}` |"
        )
    lines += [
        "",
        "Reproduce: `python extract/map_signature_symbols.py`.",
        "Machine-readable output: `extract/signature_symbol_map.json`.",
        "",
    ]
    (ROOT / "DRIVER_SIGNATURE_SYMBOL_MAP.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] verified {len(HITS)} masked hits; resolved {len(rows)} symbols; wrote DRIVER_SIGNATURE_SYMBOL_MAP.md")


if __name__ == "__main__":
    main()
