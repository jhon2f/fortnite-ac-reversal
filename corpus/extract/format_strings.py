#!/usr/bin/env python3
"""
format_strings.py — byte-grep every PE for printf-style format strings
containing at least 2 `%` specifiers.  Each reveals a log / error /
template line.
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
OUT_MD = os.path.join(EACDIR, "FORMAT_STRINGS.md")

# Format string with at least 2 % specifiers, 10-200 chars
FMT_RE = re.compile(rb"[ -~]{10,200}")   # printable ASCII
SPEC_RE = re.compile(rb"%[0-9\.\-\+ #hlLjztq]*[dsxufgcpenioXEGCSAPzZ]")


def wide_to_narrow(raw: bytes) -> bytes:
    out = bytearray()
    for i in range(0, len(raw) - 1, 2):
        if raw[i+1] == 0 and 0x20 <= raw[i] <= 0x7e:
            out.append(raw[i])
        else:
            out.append(0)
    return bytes(out)


def extract(raw: bytes) -> Set[str]:
    out = set()
    for m in FMT_RE.finditer(raw):
        s = m.group(0)
        specs = SPEC_RE.findall(s)
        if len(specs) >= 2:
            try:
                out.add(s.decode("latin-1", errors="ignore"))
            except Exception:
                pass
    return out


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Set[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        found = extract(raw)
        # Also wide
        wnarrow = wide_to_narrow(raw)
        wfound = extract(wnarrow)
        per_bin[b] = found | {f"[UTF-16] {s}" for s in wfound - found}
        print(f"[fmt] {b}: {len(per_bin[b])} unique format strings", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Format-String Template\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for printf-style strings with ≥2 format specifiers.  "
                 "Each reveals a log/error/template line.\n\n")
        fh.write("| binary | unique fmt strings |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write("\n")

        # Only dump the small-count PEs in full
        for b in PE_PATHS:
            if not per_bin[b] or len(per_bin[b]) > 60:
                continue
            fh.write(f"## {b} — {len(per_bin[b])} format strings\n\n")
            for s in sorted(per_bin[b]):
                safe = s.replace("|", "\\|").replace("\n", " ")[:200]
                fh.write(f"- `{safe}`\n")
            fh.write("\n")
        # Large PEs: just note count
        for b in PE_PATHS:
            if len(per_bin[b]) > 60:
                fh.write(f"## {b} — {len(per_bin[b])} format strings (large; see raw PE)\n\n")

    print(f"[fmt] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
