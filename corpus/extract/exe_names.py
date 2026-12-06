#!/usr/bin/env python3
"""
exe_names.py — byte-grep every PE for strings ending in `.exe` (ASCII +
UTF-16LE).  Each is a process filename EAC may blacklist or check for.
"""

from __future__ import annotations

import os, re, sys, time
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
OUT_MD = os.path.join(EACDIR, "EXE_NAMES.md")

_NAME_CHARS = set(range(ord('A'), ord('Z')+1)) | set(range(ord('a'), ord('z')+1)) \
               | set(range(ord('0'), ord('9')+1)) | {ord('_'), ord('-'), ord('.'), ord(' ')}


def find_narrow(raw: bytes) -> Set[str]:
    out: Set[str] = set()
    start = 0
    while True:
        pos = raw.find(b".exe", start)
        if pos < 0: break
        end = pos + 4
        if end < len(raw) and raw[end] in _NAME_CHARS and raw[end] != 0:
            start = pos + 1
            continue
        name = []
        i = pos - 1
        while i >= 0 and raw[i] in _NAME_CHARS:
            name.append(chr(raw[i]))
            i -= 1
            if len(name) > 100: break
        name.reverse()
        s = "".join(name) + ".exe"
        if len(s) >= 5:
            out.add(s)
        start = pos + 1
    return out


def find_wide(raw: bytes) -> Set[str]:
    out: Set[str] = set()
    suffix = b"e\x00x\x00e\x00"  # ".exe" UTF-16 ends with 'e''x''e'; search ".exe" wide
    # Actually we want to match the whole ".exe" wide = b".\x00e\x00x\x00e\x00"
    suffix = b".\x00e\x00x\x00e\x00"
    start = 0
    while True:
        pos = raw.find(suffix, start)
        if pos < 0: break
        end = pos + len(suffix)
        if end + 1 < len(raw) and raw[end] in _NAME_CHARS and raw[end+1] == 0:
            start = pos + 1
            continue
        # Walk backward 2 bytes at a time
        name = []
        i = pos - 2
        while i >= 0 and raw[i] in _NAME_CHARS and raw[i+1] == 0:
            name.append(chr(raw[i]))
            i -= 2
            if len(name) > 100: break
        name.reverse()
        s = "".join(name) + ".exe"
        if len(s) >= 5:
            out.add(s)
        start = pos + 1
    return out


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Set[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        names = find_narrow(raw) | find_wide(raw)
        per_bin[b] = names
        print(f"[exe] {b}: {len(names)} .exe names found", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every `.exe` Filename Reference\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for `.exe` filename substrings (ASCII + UTF-16LE).\n\n")
        all_names: Set[str] = set()
        for v in per_bin.values():
            all_names.update(v)
        fh.write("| binary | unique .exe names |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write(f"| **union** | **{len(all_names)}** |\n\n")

        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b}\n\n")
            for n in sorted(per_bin[b]):
                fh.write(f"- `{n}`\n")
            fh.write("\n")

    print(f"[exe] wrote {OUT_MD} ({time.time()-t0:.1f}s), {len(all_names)} unique union", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
