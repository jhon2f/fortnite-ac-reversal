#!/usr/bin/env python3
"""
compiler_strings.py — byte-grep every compiler-identification banner across
every PE.
"""

from __future__ import annotations

import os, re, sys, time
from typing import Any, Dict, List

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
OUT_MD = os.path.join(EACDIR, "COMPILER_STRINGS.md")

PATTERNS = [
    re.compile(rb"Microsoft (?:\(R\) )?[A-Za-z0-9 \.\-\(\)]{5,100} Compiler[A-Za-z0-9 \.\-\(\)]{0,50}"),
    re.compile(rb"Visual (?:C\+\+|C) [A-Za-z0-9 \.\-\(\)]{5,80}"),
    re.compile(rb"clang version [0-9\.]+"),
    re.compile(rb"LLVM [A-Za-z0-9 \.\-\(\)]{3,60}"),
    re.compile(rb"GCC[A-Za-z0-9 \.\-\(\)]{3,60}"),
    re.compile(rb"\brustc [0-9\.]+[A-Za-z0-9\-]{0,30}"),
    re.compile(rb"go1\.[0-9]+(?:\.[0-9]+)?"),
    re.compile(rb"\.NET [A-Za-z0-9 \.\-\(\)]{3,30}"),
    re.compile(rb"PDB[0-9]+\.[0-9]+"),
    re.compile(rb"compiled on [A-Za-z0-9 :,\-/]{8,40}"),
    re.compile(rb"\b(?:MSVC|msvc)[0-9\.]{3,20}"),
    re.compile(rb"\$Rev[a-z]*: ?[0-9]{3,8} ?\$"),
    re.compile(rb"\$Date[a-z]*: ?[0-9\-\: \+]{5,30}\$"),
]


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, List[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        found = set()
        for rx in PATTERNS:
            for m in rx.finditer(raw):
                try:
                    s = m.group(0).decode("latin-1", errors="ignore").strip()
                    if 5 <= len(s) < 150:
                        found.add(s)
                except UnicodeDecodeError:
                    pass
        per_bin[b] = sorted(found)
        print(f"[cc] {b}: {len(per_bin[b])} compiler-id strings", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Compiler-Identification String Byte-Grep\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("| binary | unique compiler-id strings |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write("\n")
        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {len(per_bin[b])} strings\n\n")
            for s in per_bin[b][:50]:
                safe = s.replace("|", "\\|")[:150]
                fh.write(f"- `{safe}`\n")
            fh.write("\n")
    print(f"[cc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
