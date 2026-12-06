#!/usr/bin/env python3
"""
sys_names.py — byte-grep every PE for strings ending in `.sys` (ASCII +
UTF-16LE).  Each is a kernel-driver filename EAC may specifically check for.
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
OUT_MD = os.path.join(EACDIR, "SYS_NAMES.md")

_NAME_CHARS = set(range(ord('A'), ord('Z')+1)) | set(range(ord('a'), ord('z')+1)) \
               | set(range(ord('0'), ord('9')+1)) | {ord('_'), ord('-'), ord('.'), ord('\\'), ord('/'), ord(':')}


def find_names(raw: bytes, suffix: bytes, wide: bool = False) -> Set[str]:
    out: Set[str] = set()
    start = 0
    while True:
        pos = raw.find(suffix, start)
        if pos < 0: break
        # Walk backward collecting chars
        if not wide:
            end = pos + len(suffix)
            # Make sure next char is NUL or non-name
            if end < len(raw) and raw[end] in _NAME_CHARS:
                start = pos + 1
                continue
            name = []
            i = pos - 1
            while i >= 0 and raw[i] in _NAME_CHARS:
                name.append(chr(raw[i]))
                i -= 1
                if len(name) > 64: break
            name.reverse()
            s = "".join(name) + suffix.decode("latin-1")
            if len(s) >= 5:
                out.add(s)
            start = pos + 1
        else:
            # UTF-16LE: suffix is "s" byte, "\x00" then "y" ...
            end = pos + len(suffix)
            if end + 1 < len(raw) and raw[end] in _NAME_CHARS and raw[end+1] == 0:
                start = pos + 1
                continue
            name = []
            i = pos - 2
            while i >= 0 and raw[i] in _NAME_CHARS and raw[i+1] == 0:
                name.append(chr(raw[i]))
                i -= 2
                if len(name) > 64: break
            name.reverse()
            s = "".join(name) + ".sys"
            if len(s) >= 5:
                out.add(s)
            start = pos + 1
    return out


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Set[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        narrow = find_names(raw, b".sys")
        wide = find_names(raw, b"s\x00y\x00s\x00", wide=True)
        per_bin[b] = narrow | wide
        print(f"[sys] {b}: {len(per_bin[b])} .sys names found", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every `.sys` Filename Reference\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for `.sys` filename substrings (ASCII + UTF-16LE).\n\n")
        all_names: Set[str] = set()
        for names in per_bin.values():
            all_names.update(names)
        fh.write("| binary | unique .sys names found |\n|---|---:|\n")
        for b, names in per_bin.items():
            fh.write(f"| {b} | {len(names)} |\n")
        fh.write(f"| **union** | **{len(all_names)}** |\n\n")

        for b, names in per_bin.items():
            if not names: continue
            fh.write(f"## {b}\n\n")
            for n in sorted(names):
                fh.write(f"- `{n}`\n")
            fh.write("\n")

    print(f"[sys] wrote {OUT_MD} ({time.time()-t0:.1f}s), {len(all_names)} unique union", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
