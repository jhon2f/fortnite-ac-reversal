#!/usr/bin/env python3
"""
delay_imports.py - enumerate IMAGE_DELAY_IMPORT_DESCRIPTOR across every PE.
Delay-load imports are DLLs loaded lazily on first-use rather than at process
start; often used for optional functionality.
"""

from __future__ import annotations

import os, sys, time
from typing import Dict, List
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
OUT_MD = os.path.join(EACDIR, "DELAY_IMPORTS.md")


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, List[dict]] = {}
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_DELAY_IMPORT"]
        ])
        entries: List[dict] = []
        if hasattr(pe, "DIRECTORY_ENTRY_DELAY_IMPORT"):
            for mod in pe.DIRECTORY_ENTRY_DELAY_IMPORT:
                dll = mod.dll.decode("latin-1", errors="replace") if mod.dll else ""
                funcs = []
                for imp in mod.imports:
                    name = imp.name.decode("latin-1", errors="replace") if imp.name else f"ord_{imp.ordinal}"
                    funcs.append((name, imp.ordinal, imp.address))
                entries.append({"dll": dll, "funcs": funcs, "n": len(funcs)})
        per_bin[b] = entries
        pe.close()
        total = sum(e["n"] for e in entries)
        print(f"[dl] {b}: {len(entries)} delay-load DLLs, {total} functions", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Delay-Load Import Directory Byte-Enumeration\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Parsed from IMAGE_DIRECTORY_ENTRY_DELAY_IMPORT. Delay-load "
                 "imports are DLLs resolved lazily at first-use.\n\n")
        fh.write("| binary | delay-load DLLs | total delay-load functions |\n|---|---:|---:|\n")
        for b in PE_PATHS:
            tot = sum(e["n"] for e in per_bin[b])
            fh.write(f"| {b} | {len(per_bin[b])} | {tot} |\n")
        fh.write("\n")
        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b}\n\n")
            for e in per_bin[b]:
                fh.write(f"### `{e['dll']}` ({e['n']} imports)\n\n")
                fh.write("| ordinal | name | IAT slot |\n|---:|---|---|\n")
                for name, ordv, addr in e["funcs"][:200]:
                    ord_s = str(ordv) if ordv is not None else "-"
                    addr_s = f"0x{addr:x}" if addr else "-"
                    safe = name.replace("|", "\\|")
                    fh.write(f"| {ord_s} | `{safe}` | {addr_s} |\n")
                if e["n"] > 200:
                    fh.write(f"\n_(...+{e['n']-200} more)_\n")
                fh.write("\n")

    print(f"[dl] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
