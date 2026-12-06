#!/usr/bin/env python3
"""
device_paths.py — byte-grep every PE for DOS-device-path strings
(`\\\\.\\XXX` form) and kernel-object-namespace paths (`\\Device\\XXX`,
`\\DosDevices\\XXX`, `\\GLOBAL??\\XXX`, `\\BaseNamedObjects\\XXX`).
"""

from __future__ import annotations

import os, sys, time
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
OUT_MD = os.path.join(EACDIR, "DEVICE_PATHS.md")

PREFIXES = [
    "\\\\.\\",              # DOS device (user-mode CreateFileW)
    "\\Device\\",           # NT kernel object manager
    "\\DosDevices\\",       # NT DOS-device symbolic link namespace
    "\\GLOBAL??\\",         # Windows XP+ global object namespace
    "\\BaseNamedObjects\\", # named event/mutex/section objects
    "\\??\\",               # NT drive-letter device path
    "Global\\",             # cross-session named-object prefix
    "Local\\",              # per-session named-object prefix
    "\\\\?\\",              # long-path device prefix
]

_PATH_CHARS = set(range(0x20, 0x7F))


def scan(raw: bytes, prefix: str) -> Set[str]:
    out = set()
    narrow = prefix.encode("latin-1", errors="ignore")
    wide = prefix.encode("utf-16-le", errors="ignore")
    if narrow:
        start = 0
        while True:
            pos = raw.find(narrow, start)
            if pos < 0: break
            end = pos
            while end < len(raw) and raw[end] in _PATH_CHARS and end - pos < 200:
                end += 1
            s = raw[pos:end].decode("latin-1", errors="ignore")
            if 5 < len(s) < 200:
                out.add(s)
            start = pos + 1
    if wide:
        start = 0
        while True:
            pos = raw.find(wide, start)
            if pos < 0: break
            end = pos
            while end + 1 < len(raw) and raw[end] in _PATH_CHARS and raw[end+1] == 0 and end - pos < 400:
                end += 2
            try:
                s = raw[pos:end].decode("utf-16-le", errors="ignore")
                if 5 < len(s) < 200:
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
        print(f"[dev] {b}: {len(found)} unique device-path strings", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Device-Path Reference\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for DOS-device and kernel-object namespace paths.\n\n")
        all_s: Set[str] = set()
        for v in per_bin.values():
            all_s.update(v)
        fh.write("| binary | unique device paths |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write(f"| **union** | **{len(all_s)}** |\n\n")

        for b in PE_PATHS:
            if not per_bin[b]:
                continue
            fh.write(f"## {b} — {len(per_bin[b])} device paths\n\n")
            for s in sorted(per_bin[b]):
                safe = s.replace("|", "\\|")[:180]
                fh.write(f"- `{safe}`\n")
            fh.write("\n")

    print(f"[dev] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
