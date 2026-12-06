#!/usr/bin/env python3
"""Minimal PE triage: hash, imports, and per-section entropy.

Point it at your own EasyAntiCheat_EOS.sys to reproduce the two observations
the write-up leans on: a single static import, and a large high-entropy
executable section (the virtualized blob). Works on any PE.

    python pe_triage.py <path-to.exe-or.sys>

Needs `pefile` (pip install pefile).
"""

import hashlib
import math
import sys

import pefile


def entropy(data):
    if not data:
        return 0.0
    counts = [0] * 256
    for b in data:
        counts[b] += 1
    n = len(data)
    return -sum((c / n) * math.log2(c / n) for c in counts if c)


def main(path):
    with open(path, "rb") as f:
        raw = f.read()
    print(f"file    {path}")
    print(f"size    {len(raw):,} bytes")
    print(f"sha256  {hashlib.sha256(raw).hexdigest()}")

    pe = pefile.PE(data=raw, fast_load=True)
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]]
    )

    imports = []
    for entry in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
        dll = entry.dll.decode(errors="replace")
        for imp in entry.imports:
            name = imp.name.decode(errors="replace") if imp.name else f"ord#{imp.ordinal}"
            imports.append(f"{dll}!{name}")
    print(f"\nimports ({len(imports)}):")
    for i in imports:
        print(f"  {i}")
    if len(imports) <= 1:
        print("  ^ a near-empty import table means the rest is resolved at runtime")

    print("\nsections:")
    print(f"  {'name':<10}{'raw size':>14}  {'entropy':>7}  flags")
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode(errors="replace") or "<unnamed>"
        e = entropy(s.get_data())
        exec_flag = "X" if s.Characteristics & 0x20000000 else "-"
        note = "  <- packed/virtualized" if exec_flag == "X" and e > 6.2 and s.SizeOfRawData > 1 << 20 else ""
        print(f"  {name:<10}{s.SizeOfRawData:>14,}  {e:>7.2f}  {exec_flag}{note}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
