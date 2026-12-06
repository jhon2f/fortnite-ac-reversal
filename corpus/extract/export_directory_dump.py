#!/usr/bin/env python3
"""
export_directory_dump.py - full IMAGE_EXPORT_DIRECTORY byte-dump per PE.
Lists every export ordinal/name/RVA/forwarded-name for every PE that has
a populated EXPORT data-directory.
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
OUT_MD = os.path.join(EACDIR, "EXPORT_DIRECTORY_DUMP.md")


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, dict] = {}
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]
        ])
        info = {"has_export": False, "name": "", "base": 0, "nfunctions": 0,
                "nnames": 0, "entries": []}
        if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
            info["has_export"] = True
            exp = pe.DIRECTORY_ENTRY_EXPORT
            info["name"] = exp.name.decode("latin-1", errors="replace") if exp.name else ""
            info["base"] = exp.struct.Base
            info["nfunctions"] = exp.struct.NumberOfFunctions
            info["nnames"] = exp.struct.NumberOfNames
            info["timestamp"] = exp.struct.TimeDateStamp
            info["ordinal_base"] = exp.struct.Base
            for sym in exp.symbols:
                name = sym.name.decode("latin-1", errors="replace") if sym.name else ""
                fwd = sym.forwarder.decode("latin-1", errors="replace") if sym.forwarder else ""
                info["entries"].append({
                    "ordinal": sym.ordinal,
                    "name": name,
                    "rva": sym.address,
                    "forwarded": fwd,
                })
        per_bin[b] = info
        pe.close()
        if info["has_export"]:
            print(f"[xd] {b}: {len(info['entries'])} exports (NumberOfFunctions="
                  f"{info['nfunctions']}, DLL name='{info['name']}')", flush=True)
        else:
            print(f"[xd] {b}: no EXPORT directory", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC IMAGE_EXPORT_DIRECTORY Full Byte-Dump\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("| binary | has EXPORT | DLL name | ordinal base | NumberOfFunctions | NumberOfNames | TimeDateStamp |\n")
        fh.write("|---|:-:|---|---:|---:|---:|---|\n")
        for b in PE_PATHS:
            r = per_bin[b]
            if not r["has_export"]:
                fh.write(f"| {b} | - | - | - | - | - | - |\n")
            else:
                fh.write(f"| {b} | YES | `{r['name']}` | {r['ordinal_base']} | "
                         f"{r['nfunctions']} | {r['nnames']} | "
                         f"`0x{r.get('timestamp',0):x}` |\n")
        fh.write("\n")

        for b in PE_PATHS:
            r = per_bin[b]
            if not r["has_export"]: continue
            fh.write(f"## {b} - DLL name `{r['name']}`\n\n")
            fh.write(f"- Ordinal base: {r['ordinal_base']}\n")
            fh.write(f"- NumberOfFunctions: {r['nfunctions']}\n")
            fh.write(f"- NumberOfNames:     {r['nnames']}\n")
            fh.write(f"- TimeDateStamp:     `0x{r.get('timestamp',0):x}`\n\n")

            entries = r["entries"]
            # Dump first 200 rows + any forwarded + any unnamed
            fh.write(f"### All {len(entries)} exports\n\n")
            fh.write("| ord | name | RVA | forwarded |\n|---:|---|---|---|\n")
            lim = 400 if len(entries) > 400 else len(entries)
            for e in entries[:lim]:
                nm = (e["name"] or "(by ordinal)")[:120].replace("|", "\\|")
                rva = f"`0x{e['rva']:x}`" if e["rva"] else "-"
                fwd = (e["forwarded"] or "")[:80].replace("|", "\\|")
                fh.write(f"| {e['ordinal']} | `{nm}` | {rva} | {fwd} |\n")
            if len(entries) > lim:
                fh.write(f"\n_(...+{len(entries)-lim} more; full list elsewhere)_\n")
            fh.write("\n")

            # Forwarded summary
            fwded = [e for e in entries if e["forwarded"]]
            if fwded:
                fh.write(f"### Forwarded exports ({len(fwded)})\n\n")
                for e in fwded:
                    fh.write(f"- ord {e['ordinal']} `{e['name']}` -> `{e['forwarded']}`\n")
                fh.write("\n")

    print(f"[xd] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
