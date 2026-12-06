#!/usr/bin/env python3
"""
runtime_functions.py — enumerate every RUNTIME_FUNCTION entry in the
.pdata directory of every x64 EAC PE.  This is the PE's authoritative
list of function boundaries: every (BeginAddress, EndAddress, UnwindInfo)
triple is a real function recognized by the Windows exception unwinder.

Only x64 PEs have .pdata; 32-bit svc.exe uses SAFESEH + .pdata-less
layout, so it's skipped.

Output: RUNTIME_FUNCTIONS.md + per-PE RUNTIME_FUNCTIONS_<binary>.txt
"""

from __future__ import annotations

import os
import struct
import sys
import time
from typing import Any, Dict, List, Tuple

import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "RUNTIME_FUNCTIONS.md")


def enumerate_pdata(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    # Exception directory (DIRECTORY_ENTRY_EXCEPTION == index 3)
    try:
        pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_EXCEPTION']])
    except Exception:
        pass
    runtime = []
    if hasattr(pe, "DIRECTORY_ENTRY_EXCEPTION") and pe.DIRECTORY_ENTRY_EXCEPTION:
        for e in pe.DIRECTORY_ENTRY_EXCEPTION:
            runtime.append({
                "begin_rva":  e.struct.BeginAddress,
                "end_rva":    e.struct.EndAddress,
                "unwind_rva": e.struct.UnwindData,
                "begin_va":   base + e.struct.BeginAddress,
                "end_va":     base + e.struct.EndAddress,
                "size":       e.struct.EndAddress - e.struct.BeginAddress,
            })
    return {"binary": binary, "base": base, "runtime": runtime, "raw_len": len(raw)}


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        try:
            r = enumerate_pdata(b, p)
            reports.append(r)
            n = len(r["runtime"])
            print(f"[pdata] {b}: {n:,} RUNTIME_FUNCTION entries", flush=True)
            # Per-binary dump
            with open(os.path.join(EACDIR, f"RUNTIME_FUNCTIONS_{b}.txt"), "w", encoding="utf-8") as fh:
                fh.write(f"# {b} RUNTIME_FUNCTION entries (begin_va, end_va, size, unwind_va)\n")
                for e in r["runtime"]:
                    fh.write(f"0x{e['begin_va']:x}  0x{e['end_va']:x}  "
                             f"size=0x{e['size']:x}  unwind=0x{r['base']+e['unwind_rva']:x}\n")
        except Exception as exc:
            print(f"[pdata] FAILED {b}: {exc!r}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Function Boundaries — every RUNTIME_FUNCTION entry\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("The PE Exception Directory (`.pdata`) lists every function the "
                 "compiler recognized with structured exception / unwind "
                 "information.  **This is the authoritative function-boundary "
                 "list for every x64 PE** — the real boundaries the Windows "
                 "unwinder uses at runtime.  Every entry below is the pair "
                 "(BeginAddress, EndAddress) of a real function recognized "
                 "by the PE.\n\n")
        fh.write("| binary | RUNTIME_FUNCTION entries | smallest | largest | mean size | bytes covered |\n")
        fh.write("|---|---:|---:|---:|---:|---:|\n")
        total_fns = 0
        for r in reports:
            runs = r["runtime"]
            if not runs:
                fh.write(f"| {r['binary']} | 0 | — | — | — | — |\n")
                continue
            sizes = [e["size"] for e in runs]
            total_fns += len(runs)
            fh.write(f"| {r['binary']} | {len(runs):,} | {min(sizes)} | {max(sizes):,} | "
                     f"{sum(sizes)//len(sizes):,} | {sum(sizes):,} |\n")
        fh.write(f"| **TOTAL** | **{total_fns:,}** | — | — | — | — |\n\n")

        # Function-size distribution bands
        fh.write("## Function-size distribution per PE\n\n")
        bands = [
            (0, 32, "tiny (≤32 B)"),
            (33, 128, "small (33-128 B)"),
            (129, 512, "medium (129-512 B)"),
            (513, 2048, "large (513-2048 B)"),
            (2049, 16384, "big (2k-16k B)"),
            (16385, 10**9, "huge (≥16k B)"),
        ]
        fh.write("| binary | " + " | ".join(b for _,_,b in bands) + " |\n")
        fh.write("|---|" + "|".join("---:" for _ in bands) + "|\n")
        for r in reports:
            runs = r["runtime"]
            counts = [sum(1 for e in runs if lo <= e["size"] <= hi) for lo,hi,_ in bands]
            fh.write(f"| {r['binary']} | " + " | ".join(str(c) for c in counts) + " |\n")
        fh.write("\n")

        # Top-5 largest functions per PE
        fh.write("## Top-5 largest functions per PE (potential dispatcher / VMP region)\n\n")
        for r in reports:
            if not r["runtime"]:
                continue
            runs = sorted(r["runtime"], key=lambda e: -e["size"])[:5]
            fh.write(f"### {r['binary']}\n\n")
            fh.write("| rank | begin VA | end VA | size |\n|---:|---|---|---:|\n")
            for i, e in enumerate(runs, 1):
                fh.write(f"| {i} | `0x{e['begin_va']:x}` | `0x{e['end_va']:x}` | {e['size']:,} |\n")
            fh.write("\n")

        for r in reports:
            n = len(r["runtime"])
            fh.write(f"Full list for `{r['binary']}`: `RUNTIME_FUNCTIONS_{r['binary']}.txt` ({n:,} entries)\n\n")

    print(f"[pdata] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
