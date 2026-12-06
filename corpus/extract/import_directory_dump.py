#!/usr/bin/env python3
"""
import_directory_dump.py - full IMAGE_IMPORT_DIRECTORY byte-dump per PE.
Lists every imported DLL and every function (name or ordinal) in each.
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
OUT_MD = os.path.join(EACDIR, "IMPORT_DIRECTORY_DUMP.md")


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, list] = {}
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]
        ])
        entries = []
        if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
            for mod in pe.DIRECTORY_ENTRY_IMPORT:
                dll = mod.dll.decode("latin-1", "replace") if mod.dll else ""
                funcs = []
                for imp in mod.imports:
                    nm = imp.name.decode("latin-1", "replace") if imp.name else ""
                    funcs.append({
                        "ordinal": imp.ordinal,
                        "name": nm,
                        "iat_slot": imp.address,
                        "hint": imp.hint,
                    })
                entries.append({"dll": dll, "funcs": funcs, "n": len(funcs)})
        per_bin[b] = entries
        pe.close()
        total = sum(e["n"] for e in entries)
        print(f"[im] {b}: {len(entries)} DLLs, {total} functions", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC IMAGE_IMPORT_DIRECTORY Full Byte-Dump\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("| binary | DLLs imported | total funcs |\n|---|---:|---:|\n")
        for b in PE_PATHS:
            tot = sum(e["n"] for e in per_bin[b])
            fh.write(f"| {b} | {len(per_bin[b])} | {tot} |\n")
        fh.write("\n")

        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b}\n\n")
            for e in per_bin[b]:
                fh.write(f"### `{e['dll']}` - {e['n']} imports\n\n")
                fh.write("| ord/hint | name | IAT slot |\n|---:|---|---|\n")
                for f in e["funcs"][:300]:
                    nm = (f["name"] or f"(ord_{f['ordinal']})")[:140].replace("|", "\\|")
                    oh = str(f["ordinal"]) if f["name"] else f"ord {f['ordinal']}"
                    if f["name"] and f["hint"] is not None:
                        oh = f"h{f['hint']}"
                    slot = f"`0x{f['iat_slot']:x}`" if f["iat_slot"] else "-"
                    fh.write(f"| {oh} | `{nm}` | {slot} |\n")
                if e["n"] > 300:
                    fh.write(f"\n_(...+{e['n']-300} more)_\n")
                fh.write("\n")

    print(f"[im] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
