#!/usr/bin/env python3
"""
comprehensive_string_index.py - extract all ASCII + UTF-16LE strings
(len >=6) from every EAC PE, deduplicate, and build a master index for
cross-module reference.
"""
from __future__ import annotations
import os, re, sys
from collections import defaultdict

PES = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT = r"C:\Users\user\Downloads\eac\COMPREHENSIVE_STRING_INDEX.md"

ASCII_RE = re.compile(rb"([\x20-\x7e]{8,200})")
UTF16_RE = re.compile(rb"((?:[\x20-\x7e][\x00]){4,100})")


def main() -> int:
    # map: string -> set of PE names containing it
    index = defaultdict(set)
    per_pe_counts = {}
    for name, path in PES.items():
        if not os.path.exists(path):
            per_pe_counts[name] = 0; continue
        raw = open(path, "rb").read()
        count = 0
        for m in ASCII_RE.finditer(raw):
            s = m.group(1).decode("ascii", "ignore")
            # Skip pure numeric or pure punctuation
            if not any(c.isalpha() for c in s): continue
            index[s].add(name)
            count += 1
        for m in UTF16_RE.finditer(raw):
            try: s = m.group(1).decode("utf-16le")
            except UnicodeDecodeError: continue
            if not any(c.isalpha() for c in s): continue
            index[s].add(name)
            count += 1
        per_pe_counts[name] = count
        print(f"  {name}: {count:,} strings extracted (cumulative unique {len(index):,})", flush=True)

    # Top strings by presence breadth
    multi_pe = [(s, pes) for s, pes in index.items() if len(pes) >= 2]
    print(f"\nTotal unique strings: {len(index):,}")
    print(f"Strings in 2+ PEs: {len(multi_pe):,}")
    print(f"Strings in 3+ PEs: {sum(1 for _, p in index.items() if len(p) >= 3):,}")
    print(f"Strings in 4+ PEs: {sum(1 for _, p in index.items() if len(p) >= 4):,}")
    print(f"Strings in 5+ PEs: {sum(1 for _, p in index.items() if len(p) >= 5):,}")
    print(f"Strings in all 6 PEs: {sum(1 for _, p in index.items() if len(p) == 6):,}")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# EAC Comprehensive Cross-PE String Index\n\n")
        fh.write(f"Extracted strings (ASCII + UTF-16LE, len>=8, must contain alpha) from all 6 PEs.\n\n")
        fh.write("## Per-PE string counts\n\n")
        fh.write("| PE | strings |\n|---|---:|\n")
        for n, c in per_pe_counts.items():
            fh.write(f"| {n} | {c:,} |\n")
        fh.write(f"\n**Total unique strings across all PEs**: {len(index):,}\n\n")

        # Strings present in all 6 PEs — likely Windows standard names
        all6 = sorted(s for s, pes in index.items() if len(pes) == 6)
        fh.write(f"## Strings in ALL 6 PEs ({len(all6):,}) — Windows standard / shared infra\n\n")
        for s in all6[:100]:
            safe = s[:100].replace("|", "\\|").replace("\n", " ")
            fh.write(f"- `{safe}`\n")
        if len(all6) > 100:
            fh.write(f"\n_(...+{len(all6)-100} more)_\n\n")

        # Strings UNIQUE to driver (byte-grep baseline for kernel-specific)
        driver_only = sorted(s for s, pes in index.items() if pes == {"driver"})
        fh.write(f"\n## Strings UNIQUE to driver ({len(driver_only):,}) — kernel-only vocabulary\n\n")
        for s in driver_only[:100]:
            safe = s[:100].replace("|", "\\|").replace("\n", " ")
            fh.write(f"- `{safe}`\n")
        if len(driver_only) > 100:
            fh.write(f"\n_(...+{len(driver_only)-100} more)_\n\n")

        # Strings in driver+bdll+adll (EAC-internal, excluding Oodle/public)
        eac_internal = sorted(s for s, pes in index.items() if pes == {"driver", "bdll", "adll"})
        fh.write(f"\n## Strings in driver + bdll + adll only ({len(eac_internal):,}) — EAC-internal shared\n\n")
        for s in eac_internal[:100]:
            safe = s[:100].replace("|", "\\|").replace("\n", " ")
            fh.write(f"- `{safe}`\n")
        if len(eac_internal) > 100:
            fh.write(f"\n_(...+{len(eac_internal)-100} more)_\n")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
