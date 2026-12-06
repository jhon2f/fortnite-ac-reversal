#!/usr/bin/env python3
"""
guid_grep.py — byte-grep every PE for GUID strings in canonical form
{xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx} or without braces, ASCII + UTF-16LE.
"""

from __future__ import annotations

import os, re, sys, time
from typing import Any, Dict, Set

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
OUT_MD = os.path.join(EACDIR, "GUIDS.md")

GUID_RE = re.compile(rb"\{?[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\}?")


def wide_to_narrow(raw: bytes) -> bytes:
    out = bytearray()
    for i in range(0, len(raw) - 1, 2):
        if raw[i+1] == 0 and 0x20 <= raw[i] <= 0x7e:
            out.append(raw[i])
        else:
            out.append(0)
    return bytes(out)


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Set[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        found = set()
        for m in GUID_RE.finditer(raw):
            try:
                found.add(m.group(0).decode("ascii"))
            except UnicodeDecodeError:
                pass
        wnarrow = wide_to_narrow(raw)
        for m in GUID_RE.finditer(wnarrow):
            try:
                found.add(m.group(0).decode("ascii") + " (UTF-16)")
            except UnicodeDecodeError:
                pass
        # Normalize to lowercase, strip braces for dedup
        norm: Dict[str, str] = {}
        for g in found:
            core = g.strip("{}").replace(" (UTF-16)", "").lower()
            if core not in norm:
                norm[core] = g
        per_bin[b] = set(norm.values())
        print(f"[guid] {b}: {len(per_bin[b])} unique GUIDs", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every GUID Reference\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for canonical GUID strings (both forms, ASCII+UTF-16LE).\n\n")
        total: Set[str] = set()
        for v in per_bin.values():
            total.update(g.strip("{}").replace(" (UTF-16)","").lower() for g in v)
        fh.write("| binary | unique GUIDs |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write(f"| **union (normalized)** | **{len(total)}** |\n\n")

        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {len(per_bin[b])} GUIDs\n\n")
            for g in sorted(per_bin[b])[:100]:
                fh.write(f"- `{g}`\n")
            if len(per_bin[b]) > 100:
                fh.write(f"\n_(…+{len(per_bin[b])-100} more)_\n")
            fh.write("\n")

    print(f"[guid] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
