#!/usr/bin/env python3
"""
relocations.py — enumerate every entry in every EAC PE's base-relocation
table.  Each entry = a constant address the loader has to fix up when the
image loads at a non-preferred base.  The totals and type breakdown give
a byte-level inventory of the "every constant address" surface.

Output: RELOCATIONS.md
"""

from __future__ import annotations

import os
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List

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
OUT_MD = os.path.join(EACDIR, "RELOCATIONS.md")

RELOC_TYPE_NAMES = {
    0: "ABSOLUTE",
    1: "HIGH",
    2: "LOW",
    3: "HIGHLOW",
    4: "HIGHADJ",
    5: "MIPS_JMPADDR / ARM_MOV32 / RISCV_HI20",
    6: "RESERVED6",
    7: "THUMB_MOV32 / RISCV_LOW12I",
    8: "RISCV_LOW12S",
    9: "LOONGARCH32_MARK_LA / MIPS_JMPADDR16",
    10: "DIR64",
    11: "RESERVED11",
}


def enumerate_relocs(binary: str, path: str) -> Dict[str, Any]:
    pe = pefile.PE(path, fast_load=False)
    base = pe.OPTIONAL_HEADER.ImageBase
    total = 0
    by_type: Counter = Counter()
    by_section: Counter = Counter()
    per_block = []
    if hasattr(pe, "DIRECTORY_ENTRY_BASERELOC") and pe.DIRECTORY_ENTRY_BASERELOC:
        for block in pe.DIRECTORY_ENTRY_BASERELOC:
            page_rva = block.struct.VirtualAddress
            page_va = base + page_rva
            for entry in block.entries:
                total += 1
                by_type[entry.type] += 1
                # Which section
                for s in pe.sections:
                    if s.VirtualAddress <= entry.rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                        sec = s.Name.rstrip(b"\x00").decode("ascii","ignore")
                        by_section[sec] += 1
                        break
            per_block.append({
                "page_va":  page_va,
                "entries":  len(block.entries),
            })
    return {
        "binary": binary, "total_relocs": total,
        "by_type": dict(by_type), "by_section": dict(by_section),
        "blocks": per_block, "base": base,
    }


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        try:
            r = enumerate_relocs(b, p)
            reports.append(r)
            print(f"[reloc] {b}: {r['total_relocs']:,} relocs across {len(r['blocks']):,} blocks", flush=True)
        except Exception as exc:
            print(f"[reloc] FAILED {b}: {exc!r}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Relocation Entry — Byte-Level Fixup Inventory\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every entry in every EAC PE's base-relocation directory.  "
                 "Each entry is a constant address the Windows loader has to "
                 "fix up when the image is mapped at a non-preferred base.  "
                 "Totals bound the 'every constant address' surface at byte level.\n\n")

        fh.write("## Per-PE totals\n\n")
        fh.write("| binary | total relocations | blocks |\n|---|---:|---:|\n")
        gtotal = 0; gblocks = 0
        for r in reports:
            fh.write(f"| {r['binary']} | {r['total_relocs']:,} | {len(r['blocks']):,} |\n")
            gtotal += r['total_relocs']; gblocks += len(r['blocks'])
        fh.write(f"| **TOTAL** | **{gtotal:,}** | **{gblocks:,}** |\n\n")

        fh.write("## Type distribution (combined)\n\n")
        combined_types: Counter = Counter()
        for r in reports:
            combined_types.update(r['by_type'])
        fh.write("| type | count | meaning |\n|---:|---:|---|\n")
        for t, cnt in combined_types.most_common():
            fh.write(f"| {t} | {cnt:,} | {RELOC_TYPE_NAMES.get(t, '?')} |\n")
        fh.write("\n")

        fh.write("## Per-binary section breakdown\n\n")
        for r in reports:
            fh.write(f"### {r['binary']} — {r['total_relocs']:,} relocs\n\n")
            if r['by_section']:
                fh.write("| section | relocs |\n|---|---:|\n")
                for sec, cnt in sorted(r['by_section'].items(), key=lambda kv: -kv[1]):
                    fh.write(f"| `.{sec}` | {cnt:,} |\n")
            else:
                fh.write("_(no relocation directory)_\n")
            fh.write("\n")

    print(f"[reloc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
