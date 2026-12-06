#!/usr/bin/env python3
"""Map all explicitly listed securekernel signature-DB offsets."""
from __future__ import annotations

import hashlib
import json
import re
import struct
import subprocess
import uuid
from pathlib import Path

import pefile

from map_all_signature_symbols import parse_rules
from map_signature_symbols import DRIVER

ROOT = Path(__file__).resolve().parent.parent
IMAGE = Path(r"C:\Windows\System32\securekernel.exe")
PDB = ROOT / "symbols" / "securekernel.pdb" / "799E002BF9CA575389A5288B27EEF70A1" / "securekernel.pdb"
DBH = Path(r"C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\dbh.exe")
MODBASE = 0x1000000


def verify_identity() -> None:
    pe = pefile.PE(str(IMAGE))
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_DEBUG"]])
    raw = IMAGE.read_bytes()
    for entry in pe.DIRECTORY_ENTRY_DEBUG:
        record = entry.struct
        data = raw[record.PointerToRawData:record.PointerToRawData + record.SizeOfData]
        if data[:4] != b"RSDS":
            continue
        guid = uuid.UUID(bytes_le=data[4:20]).hex.upper()
        age = struct.unpack_from("<I", data, 20)[0]
        assert PDB.parent.name == guid + "1"
        assert PDB.name.encode() in data
        return
    raise AssertionError("No RSDS record")


def main() -> None:
    verify_identity()
    driver = DRIVER.read_bytes()
    pe = pefile.PE(str(IMAGE))
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]])
    functions = [(entry.struct.BeginAddress, entry.struct.EndAddress)
                 for entry in pe.DIRECTORY_ENTRY_EXCEPTION]
    rules = parse_rules("securekernel")
    cache: dict[int, tuple[str, int]] = {}
    rows = []

    def resolve(rva: int) -> tuple[str, int]:
        if rva in cache:
            return cache[rva]
        command = [str(DBH), f"-s:{PDB.parents[2]}", str(IMAGE), "addr", f"{MODBASE + rva:X}"]
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        name = None
        address = None
        modbase = None
        for line in result.stdout.splitlines():
            stripped = line.strip()
            if stripped.startswith("name :"):
                name = stripped.split(":", 1)[1].strip()
            elif stripped.startswith("addr :"):
                address = int(stripped.split(":", 1)[1].strip(), 16)
            elif stripped.startswith("modbase :"):
                modbase = int(stripped.split(":", 1)[1].strip(), 16)
        assert modbase == MODBASE, (modbase, MODBASE)
        if not name or address is None:
            raise RuntimeError(f"Cannot resolve {rva:#x}: {result.stdout!r} {result.stderr!r}")
        cache[rva] = (name, address - MODBASE)
        return cache[rva]

    for rule in rules:
        db = rule["db_file_offset"]
        size = rule["size"]
        tag = driver[db:db + 8].rstrip(b"\x00").decode("ascii")
        actual_size = int.from_bytes(driver[db + 8:db + 12], "little")
        assert tag == rule["rule_section"] and actual_size == size
        pattern = driver[db + 16:db + 16 + size]
        mask = driver[db + 16 + size:db + 16 + 2 * size]

        for file_offset in rule["file_offsets"]:
            rva = pe.get_rva_from_offset(file_offset)
            actual = pe.get_data(rva, size)
            assert len(actual) == size
            assert all((a ^ p) & m == 0 for a, p, m in zip(actual, pattern, mask))
            owner = next(s for s in pe.sections
                         if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData))
            actual_section = owner.Name.rstrip(b"\x00").decode("ascii")
            name, symbol_rva = resolve(rva)
            function = next(((begin, end) for begin, end in functions if begin <= rva < end), None)
            same_function = function is not None and function[0] <= symbol_rva <= rva
            adjacent_fragment = (function is not None and 0 <= function[0] - symbol_rva <= 0x1000
                                 and 0 <= rva - symbol_rva <= 0x1000)
            symbol_valid = (same_function or adjacent_fragment) and not name.startswith("??")
            generic = size < 6 or rule["ntos_hits"] > 10
            if actual_section != rule["rule_section"]:
                status = "section_mismatch"
            elif not symbol_valid:
                status = "unresolved_symbol"
            elif generic:
                status = "weak_generic"
            else:
                status = "mapped"
            row = {
                "subpattern": rule["subpattern"], "file_offset": file_offset, "rva": rva,
                "rule_section": rule["rule_section"], "actual_section": actual_section,
                "size": size, "masked_bytes_verified": True, "symbol": name,
                "symbol_rva": symbol_rva, "offset_in_symbol": rva - symbol_rva,
                "status": status,
            }
            rows.append(row)
            print(f"[{rule['subpattern']:02d}] foff={file_offset:#x} rva={rva:#x} {status}: {name}+0x{rva - symbol_rva:x}")

    counts = {status: sum(row["status"] == status for row in rows)
              for status in ("mapped", "weak_generic", "section_mismatch", "unresolved_symbol")}
    payload = {
        "image_sha256": hashlib.sha256(IMAGE.read_bytes()).hexdigest().upper(),
        "pdb": str(PDB), "pdb_identity_verified": True,
        "listed_offset_count": len(rows), "counts": counts, "rows": rows,
        "rules_without_listed_offsets": [rule["subpattern"] for rule in rules if not rule["file_offsets"]],
        "hypervisor_symbols": "unavailable: symchk found no matching public hvix64/hvax64 PDB",
    }
    (ROOT / "extract" / "signature_securekernel_hits.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# EAC Signature DB — Listed Securekernel Hits",
        "",
        f"Securekernel SHA256: `{payload['image_sha256']}`",
        f"Matched PDB: `{PDB}`",
        "Every listed securekernel file offset is PE-converted and masked-byte",
        "verified before symbol lookup. Static location is not a live-trigger proof.",
        "",
        f"- Listed offsets: **{len(rows)}**",
        f"- Mapped distinctive: **{counts['mapped']}**",
        f"- Weak/generic: **{counts['weak_generic']}**",
        f"- Section mismatches: **{counts['section_mismatch']}**",
        f"- Unresolved symbols: **{counts['unresolved_symbol']}**",
        "",
        "| Rule | File offset | RVA | Rule/actual section | Symbol+offset | Status |",
        "|---:|---:|---:|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['subpattern']} | `0x{row['file_offset']:X}` | `0x{row['rva']:X}` | "
            f"`{row['rule_section']}` / `{row['actual_section']}` | "
            f"`{row['symbol']}+0x{row['offset_in_symbol']:X}` | `{row['status']}` |"
        )
    lines += [
        "",
        "Matching public hvix64/hvax64 PDBs were not available from Microsoft's",
        "symbol server for the installed builds, so those offsets are not named.",
        "",
        "Reproduce: `python extract/map_securekernel_signatures.py`.",
        "Machine-readable output: `extract/signature_securekernel_hits.json`.",
        "",
    ]
    (ROOT / "DRIVER_SIGNATURE_SECUREKERNEL_HITS.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] {len(rows)} listed securekernel hits; counts={counts}")


if __name__ == "__main__":
    main()
