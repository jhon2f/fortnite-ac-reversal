#!/usr/bin/env python3
"""Map every explicitly listed ntoskrnl offset in the 41-rule signature dossier."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

import pefile

from map_signature_symbols import (
    DBH, DRIVER, KERNEL, MODBASE, PDB, verify_pdb_identity,
)

ROOT = Path(__file__).resolve().parent.parent
DOSSIER = ROOT / "DRIVER_24_RULE_SIG_DB.md"


def parse_rules(image_name: str = "ntoskrnl_exe") -> list[dict]:
    text = DOSSIER.read_text(encoding="utf-8")
    parts = re.split(r"^#### Subpat (\d+)", text, flags=re.MULTILINE)
    assert len(parts) == 1 + 41 * 2, len(parts)
    rules = []
    for index in range(1, len(parts), 2):
        number = int(parts[index])
        block = parts[index + 1].split("#### Subpat ", 1)[0]
        foff_match = re.search(r"\*\*foff:\*\*\s*`0x([0-9A-Fa-f]+)`", block)
        size_match = re.search(r"\*\*size:\*\*\s*(\d+)", block)
        tag_match = re.search(r"(?:tag=|tag\s+)`([^`]+)`", block)
        assert foff_match and size_match and tag_match, number
        lines = block.splitlines()
        image_hits = 0
        offsets = []
        hit_pattern = rf"\s*- `{re.escape(image_name)}` x \*\*(\d+)\*\*"
        for line_index, line in enumerate(lines):
            hit = re.match(hit_pattern, line)
            if not hit:
                continue
            image_hits = int(hit.group(1))
            for following in lines[line_index + 1:]:
                if re.match(r"\s*- `[^`]+` x", following) or "attribution verdict" in following:
                    break
                offset_line = re.search(r"offsets:\s*(.*)", following)
                if offset_line:
                    offsets += [int(value, 16) for value in
                                re.findall(r"0x[0-9A-Fa-f]+", offset_line.group(1))]
        rules.append({
            "subpattern": number,
            "db_file_offset": int(foff_match.group(1), 16),
            "size": int(size_match.group(1)),
            "rule_section": tag_match.group(1),
            "ntos_hits": image_hits,
            "file_offsets": offsets,
        })
    return rules


def resolve_cached(rva: int, cache: dict[int, tuple[str, int]]) -> tuple[str, int]:
    if rva in cache:
        return cache[rva]
    command = [str(DBH), f"-s:{PDB.parents[2]}", str(KERNEL), "addr", f"{MODBASE + rva:X}"]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    name = None
    address = None
    for line in result.stdout.splitlines():
        stripped = line.strip()
        if stripped.startswith("name :"):
            name = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("addr :"):
            address = int(stripped.split(":", 1)[1].strip(), 16)
    if not name or address is None:
        raise RuntimeError(f"Cannot resolve {rva:#x}: {result.stdout!r} {result.stderr!r}")
    cache[rva] = (name, address - MODBASE)
    return cache[rva]


def main() -> None:
    verify_pdb_identity()
    driver = DRIVER.read_bytes()
    pe = pefile.PE(str(KERNEL))
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]])
    functions = [(entry.struct.BeginAddress, entry.struct.EndAddress)
                 for entry in pe.DIRECTORY_ENTRY_EXCEPTION]
    rules = parse_rules()
    rows = []
    cache: dict[int, tuple[str, int]] = {}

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
            name, symbol_rva = resolve_cached(rva, cache)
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
            rows.append({
                "subpattern": rule["subpattern"],
                "file_offset": file_offset,
                "rva": rva,
                "rule_section": rule["rule_section"],
                "actual_section": actual_section,
                "size": size,
                "ntos_hits": rule["ntos_hits"],
                "masked_bytes_verified": True,
                "symbol": name,
                "symbol_rva": symbol_rva,
                "offset_in_symbol": rva - symbol_rva,
                "status": status,
            })
            print(f"[{rule['subpattern']:02d}] foff={file_offset:#x} rva={rva:#x} {status}: {name}+0x{rva - symbol_rva:x}")

    counts = {status: sum(row["status"] == status for row in rows)
              for status in ("mapped", "weak_generic", "section_mismatch", "unresolved_symbol")}
    payload = {
        "kernel_sha256": hashlib.sha256(KERNEL.read_bytes()).hexdigest().upper(),
        "pdb": str(PDB),
        "pdb_identity_verified": True,
        "rule_count": len(rules),
        "listed_ntos_offset_count": len(rows),
        "counts": counts,
        "rows": rows,
        "rules_without_listed_ntos_offsets": [
            rule["subpattern"] for rule in rules if not rule["file_offsets"]
        ],
    }
    (ROOT / "extract" / "signature_all_ntos_hits.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# EAC Signature DB — All Listed Ntoskrnl Hits",
        "",
        f"Kernel SHA256: `{payload['kernel_sha256']}`",
        "The 41-rule dossier explicitly lists 33 ntoskrnl file offsets. Every one",
        "is converted to RVA and revalidated against the rule's pattern and mask.",
        "Offsets belonging to securekernel/hypervisor images are not misattributed.",
        "",
        f"- Rules: **{len(rules)}**",
        f"- Listed ntoskrnl offsets: **{len(rows)}**",
        f"- Mapped distinctive: **{counts['mapped']}**",
        f"- Weak/generic anchors: **{counts['weak_generic']}**",
        f"- Section mismatches: **{counts['section_mismatch']}**",
        f"- Unresolved symbols: **{counts['unresolved_symbol']}**",
        "",
        "A mapped name is a function-validated static location, not proof of a live",
        "hit or detection decision. Generic anchors remain labeled weak even when",
        "their nearest symbol is function-consistent.",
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
        "Rules without explicitly listed ntoskrnl offsets: "
        + ", ".join(str(n) for n in payload["rules_without_listed_ntos_offsets"]) + ".",
        "These may have no hit or may omit offsets in the source dossier; neither",
        "condition is silently treated as resolved.",
        "",
        "Reproduce: `python extract/map_all_signature_symbols.py`.",
        "Machine-readable output: `extract/signature_all_ntos_hits.json`.",
        "",
    ]
    (ROOT / "DRIVER_SIGNATURE_ALL_NTOS_HITS.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] {len(rows)} listed hits; counts={counts}; wrote DRIVER_SIGNATURE_ALL_NTOS_HITS.md")


if __name__ == "__main__":
    main()
