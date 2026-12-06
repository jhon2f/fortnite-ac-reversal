#!/usr/bin/env python3
"""
reg_keys.py — byte-grep every PE for registry-key-path strings.  Covers
HKLM/HKCU, Software\\..., System\\CurrentControlSet\\..., and other
canonical registry prefixes.
"""

from __future__ import annotations

import os, sys, time, re
from collections import defaultdict
from typing import Any, Dict, List, Set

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
OUT_MD = os.path.join(EACDIR, "REG_KEYS.md")

# Canonical registry prefixes to search for (both ASCII + UTF-16).
PREFIXES = [
    "HKLM\\", "HKCU\\", "HKEY_",
    "Software\\",
    "SOFTWARE\\",
    "System\\CurrentControlSet",
    "SYSTEM\\CurrentControlSet",
    "\\Registry\\",
    "Services\\",
    "SERVICES\\",
]

# Path chars acceptable in a registry key
_PATH_CHARS = set(range(0x20, 0x7F))


def scan(raw: bytes, prefix: str) -> Set[str]:
    out = set()
    narrow = prefix.encode("ascii", errors="ignore")
    wide = prefix.encode("utf-16-le", errors="ignore")
    # narrow
    if narrow:
        start = 0
        while True:
            pos = raw.find(narrow, start)
            if pos < 0: break
            end = pos
            while end < len(raw) and raw[end] in _PATH_CHARS and end - pos < 256:
                end += 1
            s = raw[pos:end].decode("ascii", errors="ignore")
            if 5 < len(s) < 256:
                out.add(s)
            start = pos + 1
    # wide
    if wide:
        start = 0
        while True:
            pos = raw.find(wide, start)
            if pos < 0: break
            # walk 2 bytes at a time
            end = pos
            while end + 1 < len(raw) and raw[end] in _PATH_CHARS and raw[end+1] == 0 and end - pos < 512:
                end += 2
            try:
                s = raw[pos:end].decode("utf-16-le", errors="ignore")
                if 5 < len(s) < 256:
                    out.add(s)
            except Exception:
                pass
            start = pos + 1
    return out


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Set[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        found: Set[str] = set()
        for pfx in PREFIXES:
            found.update(scan(raw, pfx))
        per_bin[b] = found
        print(f"[reg] {b}: {len(found)} unique registry-key strings", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Registry-Key-Path Reference\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for registry-key-path substrings (ASCII + UTF-16LE).\n\n")
        all_s: Set[str] = set()
        for v in per_bin.values():
            all_s.update(v)
        fh.write("| binary | unique registry keys |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write(f"| **union** | **{len(all_s)}** |\n\n")

        for b in PE_PATHS:
            if not per_bin[b]:
                continue
            fh.write(f"## {b} — {len(per_bin[b])} registry keys\n\n")
            for s in sorted(per_bin[b]):
                safe = s.replace("|", "\\|")[:200]
                fh.write(f"- `{safe}`\n")
            fh.write("\n")

    print(f"[reg] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
