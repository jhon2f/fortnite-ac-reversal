#!/usr/bin/env python3
"""
eac_identifiers.py — byte-grep every EAC_* / EasyAntiCheat* / easyanticheat*
identifier across every PE.  Catalogs EAC's own symbol/config namespace.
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
OUT_MD = os.path.join(EACDIR, "EAC_IDENTIFIERS.md")

RES = [
    re.compile(rb"\bEAC_[A-Za-z0-9_]{2,80}\b"),
    re.compile(rb"\bEasyAntiCheat[_A-Za-z0-9]{0,80}\b"),
    re.compile(rb"\beasyanticheat[_a-z0-9]{0,80}\b", re.IGNORECASE),
    re.compile(rb"\bAntiCheat[A-Za-z0-9_]{2,80}\b"),
]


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
        found: Set[str] = set()
        for rx in RES:
            for m in rx.finditer(raw):
                try:
                    s = m.group(0).decode("latin-1", errors="ignore")
                    found.add(s)
                except UnicodeDecodeError:
                    pass
        wnarrow = wide_to_narrow(raw)
        for rx in RES:
            for m in rx.finditer(wnarrow):
                try:
                    s = m.group(0).decode("latin-1", errors="ignore")
                    found.add(s + " (UTF-16)")
                except UnicodeDecodeError:
                    pass
        per_bin[b] = found
        print(f"[eac] {b}: {len(found)} unique EAC/AntiCheat identifiers", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every `EAC_*` / `EasyAntiCheat*` / `AntiCheat*` Identifier\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every EAC-specific identifier across every PE.\n\n")
        fh.write("| binary | unique identifiers |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write("\n")

        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {len(per_bin[b])} identifiers\n\n")
            for s in sorted(per_bin[b])[:60]:
                safe = s.replace("|", "\\|")[:150]
                fh.write(f"- `{safe}`\n")
            if len(per_bin[b]) > 60:
                fh.write(f"\n_(…+{len(per_bin[b])-60} more)_\n")
            fh.write("\n")

    print(f"[eac] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
