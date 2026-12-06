#!/usr/bin/env python3
"""
eos_api_names.py — byte-grep every EOS_* SDK API name across every PE.
EOS = Epic Online Services; reveals which binaries interact with Epic's SDK.
"""

from __future__ import annotations

import os, re, sys, time
from collections import Counter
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
OUT_MD = os.path.join(EACDIR, "EOS_API_NAMES.md")

EOS_RE = re.compile(rb"\bEOS_[A-Za-z0-9_]{2,80}\b")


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
        for m in EOS_RE.finditer(raw):
            try:
                found.add(m.group(0).decode("ascii"))
            except UnicodeDecodeError:
                pass
        wnarrow = wide_to_narrow(raw)
        for m in EOS_RE.finditer(wnarrow):
            try:
                found.add(m.group(0).decode("ascii") + " (UTF-16)")
            except UnicodeDecodeError:
                pass
        per_bin[b] = found
        print(f"[eos] {b}: {len(found)} unique EOS_* names", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every `EOS_*` SDK API Name\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep for identifiers starting with `EOS_` across every PE.\n\n")
        all_s: Set[str] = set()
        for v in per_bin.values():
            all_s.update(x.replace(" (UTF-16)","") for x in v)
        fh.write("| binary | unique EOS_* names |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write(f"| **union** | **{len(all_s)}** |\n\n")

        # Categorize by family prefix
        categories: Dict[str, Counter] = {}
        for b in per_bin:
            cat: Counter = Counter()
            for s in per_bin[b]:
                core = s.replace(" (UTF-16)","")
                # Family = EOS_<Family>_...
                parts = core.split("_", 2)
                if len(parts) >= 2:
                    cat[parts[1]] += 1
            categories[b] = cat

        fh.write("## Top family prefixes per binary\n\n")
        all_fams = sorted(set(f for c in categories.values() for f in c.keys()))
        for b in per_bin:
            if not per_bin[b]: continue
            fh.write(f"### {b}\n\n")
            fh.write("| family | count |\n|---|---:|\n")
            for fam, cnt in categories[b].most_common(15):
                fh.write(f"| `EOS_{fam}_*` | {cnt} |\n")
            fh.write("\n")

        # Dump small sets in full
        for b in per_bin:
            if 0 < len(per_bin[b]) <= 40:
                fh.write(f"## {b} — full list ({len(per_bin[b])} names)\n\n")
                for s in sorted(per_bin[b]):
                    safe = s.replace("|", "\\|")[:150]
                    fh.write(f"- `{safe}`\n")
                fh.write("\n")

    print(f"[eos] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
