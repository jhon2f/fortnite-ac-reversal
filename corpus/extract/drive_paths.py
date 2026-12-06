#!/usr/bin/env python3
"""
drive_paths.py — byte-grep every `<DriveLetter>:\...` filesystem path
across every PE.  Reveals EAC's reference to specific OS filesystem paths.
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
OUT_MD = os.path.join(EACDIR, "DRIVE_PATHS.md")

# Match <letter>:\... up to 200 printable chars
PATH_RE_ASCII = re.compile(rb"[A-Z]:\\[\x20-\x7e]{3,200}")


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
        for m in PATH_RE_ASCII.finditer(raw):
            s = m.group(0).decode("latin-1", errors="ignore")
            # Truncate at whitespace or NUL-equiv
            end = min(len(s), 180)
            s = s[:end]
            # Trim trailing non-path chars
            s = re.sub(r"[^\\\w\s\-\._\(\):/\\]+.*$", "", s)
            if 5 < len(s) < 200 and "\\" in s:
                found.add(s)
        wnarrow = wide_to_narrow(raw)
        for m in PATH_RE_ASCII.finditer(wnarrow):
            s = m.group(0).decode("latin-1", errors="ignore")[:180]
            s = re.sub(r"[^\\\w\s\-\._\(\):/\\]+.*$", "", s)
            if 5 < len(s) < 200 and "\\" in s:
                found.add(s + " (UTF-16)")
        per_bin[b] = found
        print(f"[dp] {b}: {len(found)} unique drive-letter paths", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Drive-Letter Filesystem Path\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every `<DriveLetter>:\\...` filesystem path across every PE.\n\n")
        fh.write("| binary | unique paths |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write("\n")
        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {len(per_bin[b])} paths\n\n")
            for s in sorted(per_bin[b])[:50]:
                safe = s.replace("|", "\\|")[:180]
                fh.write(f"- `{safe}`\n")
            if len(per_bin[b]) > 50:
                fh.write(f"\n_(…+{len(per_bin[b])-50} more)_\n")
            fh.write("\n")
    print(f"[dp] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
