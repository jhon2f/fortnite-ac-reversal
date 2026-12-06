#!/usr/bin/env python3
"""
debug_dir.py — extract the Debug Directory from every EAC PE.  Check for
CodeView (PDB path), POGO, ILTCG, VC Feature, Reproducible-build info.

Output: DEBUG_DIR.md
"""

from __future__ import annotations

import os
import struct
import sys
import time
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
OUT_MD = os.path.join(EACDIR, "DEBUG_DIR.md")

DEBUG_TYPE_NAMES = {
    0:  "UNKNOWN", 1:  "COFF", 2:  "CODEVIEW", 3:  "FPO",
    4:  "MISC",    5:  "EXCEPTION", 6:  "FIXUP", 7:  "OMAP_TO_SRC",
    8:  "OMAP_FROM_SRC", 9:  "BORLAND", 10: "RESERVED10",
    11: "CLSID",  12: "VC_FEATURE", 13: "POGO", 14: "ILTCG",
    15: "MPX",    16: "REPRO",  20: "EX_DLLCHARACTERISTICS",
}


def dump_codeview(data: bytes) -> Dict[str, Any]:
    """Parse CodeView debug record (RSDS/NB10 format)."""
    if len(data) < 24:
        return {"error": "too short"}
    magic = data[:4]
    out: Dict[str, Any] = {"magic": magic.decode("ascii", "ignore")}
    if magic == b"RSDS":
        guid_raw = data[4:20]
        age = struct.unpack_from("<I", data, 20)[0]
        # Path is NUL-terminated ASCII after offset 24
        path = data[24:].split(b"\x00", 1)[0].decode("ascii", "ignore")
        # Format GUID as {xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}
        d1, d2, d3 = struct.unpack_from("<IHH", guid_raw)
        d4 = guid_raw[8:16].hex()
        guid = f"{{{d1:08x}-{d2:04x}-{d3:04x}-{d4[:4]}-{d4[4:]}}}"
        out["guid"] = guid
        out["age"] = age
        out["pdb_path"] = path
    elif magic == b"NB10":
        offset, sig, age = struct.unpack_from("<III", data, 4)
        path = data[16:].split(b"\x00", 1)[0].decode("ascii", "ignore")
        out["sig"] = sig
        out["age"] = age
        out["pdb_path"] = path
    return out


def dump_pe(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=False)
    out: Dict[str, Any] = {"binary": binary, "has_debug_dir": False, "entries": []}
    if hasattr(pe, "DIRECTORY_ENTRY_DEBUG") and pe.DIRECTORY_ENTRY_DEBUG:
        out["has_debug_dir"] = True
        for e in pe.DIRECTORY_ENTRY_DEBUG:
            s = e.struct
            dtype = s.Type
            addr = s.PointerToRawData
            size = s.SizeOfData
            entry: Dict[str, Any] = {
                "type": dtype,
                "type_name": DEBUG_TYPE_NAMES.get(dtype, f"UNKNOWN_{dtype}"),
                "size": size,
                "timestamp": s.TimeDateStamp,
                "pointer_to_raw_data": addr,
            }
            data = raw[addr:addr + size] if size > 0 else b""
            if dtype == 2 and data:   # CODEVIEW
                entry.update(dump_codeview(data))
            elif dtype == 12 and len(data) >= 12:  # VC_FEATURE
                pre, c, dyncc, dynccpp = struct.unpack_from("<IIII", data[:16] + b"\x00"*4)
                entry["pre_vc_count"] = pre
                entry["c_count"] = c
            entry["raw_hex_first32"] = data[:32].hex()
            out["entries"].append(entry)
    return out


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        r = dump_pe(b, p)
        reports.append(r)
        n = len(r.get("entries", []))
        print(f"[dbg] {b}: {n} debug entries", flush=True)
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every PE Debug Directory\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every EAC PE, extracted the Debug Directory records.  "
                 "CodeView entries contain the PDB path and GUID the compiler "
                 "embedded at link time — byte-verified from the PE itself.\n\n")

        fh.write("| binary | has_debug_dir | entry count | PDB path (if any) |\n")
        fh.write("|---|---|---:|---|\n")
        for r in reports:
            pdb = ""
            for e in r.get("entries", []):
                if e.get("pdb_path"):
                    pdb = e["pdb_path"]
                    break
            fh.write(f"| {r['binary']} | {'✓' if r['has_debug_dir'] else '—'} | "
                     f"{len(r.get('entries', []))} | `{pdb}` |\n")
        fh.write("\n")
        for r in reports:
            fh.write(f"## {r['binary']}\n\n")
            if not r.get("has_debug_dir"):
                fh.write("_(no debug directory)_\n\n")
                continue
            for i, e in enumerate(r["entries"]):
                fh.write(f"### Entry {i+1} — type {e['type']} ({e['type_name']})\n\n")
                fh.write(f"- Size: {e.get('size',0):,}\n")
                fh.write(f"- Timestamp: `0x{e.get('timestamp',0):08x}`\n")
                fh.write(f"- First 32 bytes hex: `{e.get('raw_hex_first32','')}`\n")
                if e.get("pdb_path"):
                    fh.write(f"- **PDB path**: `{e['pdb_path']}`\n")
                    fh.write(f"- GUID: `{e.get('guid','')}`\n")
                    fh.write(f"- Age: {e.get('age',0)}\n")
                fh.write("\n")
    print(f"[dbg] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
