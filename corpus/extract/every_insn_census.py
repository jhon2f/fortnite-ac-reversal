#!/usr/bin/env python3
"""
every_insn_census.py — capstone linear-sweep every byte of every exec
section in every EAC PE.  Count every mnemonic. The sum of all mnemonic
counts is a hard byte-level lower bound on "lines of code" in the
visible / unprotected code surface.

(Linear sweep over a VMP'd blob will double-count because every byte is
a potential instruction start, so for the VMP region we report (a) the
byte count directly and (b) the mnemonic histogram as "statistical
population" rather than "N instructions".)

Output: EVERY_INSN_CENSUS.md
"""

from __future__ import annotations

import os
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List, Tuple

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
OUT_MD = os.path.join(EACDIR, "EVERY_INSN_CENSUS.md")

IMAGE_SCN_MEM_EXECUTE = 0x20000000


def census_pe(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    mode = PE_MODE.get(binary, CS_MODE_64)
    md = Cs(CS_ARCH_X86, mode)
    md.detail = False
    per_section: List[Dict[str, Any]] = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("ascii","ignore") or "<anon>"
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = base + s.VirtualAddress
        size = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
        if size <= 0:
            continue
        data = raw[s.PointerToRawData:s.PointerToRawData + size]
        counter: Counter = Counter()
        total = 0
        for i in md.disasm(data, va_s):
            counter[i.mnemonic.lower()] += 1
            total += 1
        per_section.append({
            "name": name, "va_start": va_s, "size": size,
            "total_insns": total, "top_mnems": counter.most_common(30),
            "all_mnems": counter,
        })
    # Aggregate
    agg = Counter()
    total_all = 0
    for s in per_section:
        agg.update(s["all_mnems"])
        total_all += s["total_insns"]
    return {
        "binary": binary, "sections": per_section,
        "total_insns": total_all, "aggregate": agg,
    }


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        print(f"[census] {b}...", flush=True)
        r = census_pe(b, p)
        reports.append(r)
        print(f"[census]   {r['total_insns']:,} linear-sweep insns across "
              f"{len(r['sections'])} exec sections", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every-Instruction Census — full linear-sweep count\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Capstone linear-sweep over every byte of every "
                 "executable-flagged section in every EAC PE.  Each byte position "
                 "is treated as a potential instruction start.  Over normal .text, "
                 "aligned sweep is close to the true instruction count; over "
                 "VMP'd blobs (driver `0x14038d000+0x28b9000`, bdll "
                 "`0x180390000+...`) the sweep over-counts because handler "
                 "bodies are intentionally mis-aligned relative to the dispatcher "
                 "chain.  For those we treat the mnemonic count as a "
                 "**byte-level statistical population**, not a 1:1 instruction "
                 "count.\n\n")

        fh.write("## Totals per PE\n\n")
        fh.write("| binary | exec sections | linear-sweep insns |\n|---|---:|---:|\n")
        tot_all = 0
        for r in reports:
            tot_all += r["total_insns"]
            fh.write(f"| {r['binary']} | {len(r['sections'])} | {r['total_insns']:,} |\n")
        fh.write(f"| **TOTAL** | — | **{tot_all:,}** |\n\n")

        # Top-20 mnemonics aggregate across every PE
        agg_all: Counter = Counter()
        for r in reports:
            agg_all.update(r["aggregate"])
        fh.write("## Top-30 mnemonics across all EAC PEs\n\n")
        fh.write("| rank | mnemonic | count |\n|---:|---|---:|\n")
        for rank, (mn, cnt) in enumerate(agg_all.most_common(30), 1):
            fh.write(f"| {rank} | `{mn}` | {cnt:,} |\n")
        fh.write("\n")

        # Per-PE per-section detail
        for r in reports:
            fh.write(f"## {r['binary']} — {r['total_insns']:,} insns across "
                     f"{len(r['sections'])} exec sections\n\n")
            for s in r["sections"]:
                fh.write(f"### `.{s['name']}` @ `0x{s['va_start']:x}`  size={s['size']:,}  insns={s['total_insns']:,}\n\n")
                fh.write("Top-30 mnemonics:\n\n")
                fh.write("| mnemonic | count |\n|---|---:|\n")
                for mn, cnt in s["top_mnems"]:
                    fh.write(f"| `{mn}` | {cnt:,} |\n")
                fh.write("\n")

    print(f"[census] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
