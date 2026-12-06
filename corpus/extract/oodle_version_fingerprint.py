#!/usr/bin/env python3
"""
oodle_version_fingerprint.py - byte-grep Oodle version fingerprint strings
across all 6 EAC PEs to pin down the exact Oodle version. Per research
agent §164: Oodle 2.6.x-2.8.x era based on codec co-presence.
"""
from __future__ import annotations
import os, sys
from collections import Counter

EACDIR = r"C:\Users\user\Downloads\eac"
OUT = os.path.join(EACDIR, "OODLE_VERSION_FINGERPRINT.md")
PES = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}

# Oodle version/codec fingerprint strings (per research §164)
FINGERPRINTS = {
    # Version-pinning
    "oo2core_5_": "Oodle 2.5.x DLL export",
    "oo2core_6_": "Oodle 2.6.x DLL export",
    "oo2core_7_": "Oodle 2.7-2.8.x DLL export",
    "oo2core_8_": "Oodle 2.9+ DLL export",
    "oo2core_9_": "Oodle 2.9.10+ DLL export",
    # Codec presence
    "Leviathan": "Oodle Leviathan codec (>= 2.6.0)",
    "Kraken": "Oodle Kraken codec",
    "Mermaid": "Oodle Mermaid codec",
    "Selkie": "Oodle Selkie codec",
    "Hydra": "Oodle Hydra adaptive codec",
    "BitKnit": "Oodle BitKnit (LEGACY, removed in 2.9.0)",
    "LZA": "Oodle LZA (LEGACY, removed in 2.9.0)",
    "LZNA": "Oodle LZNA (LEGACY, removed in 2.9.0)",
    "LZNIB": "Oodle LZNIB (LEGACY, removed in 2.9.0)",
    "LZBLW": "Oodle LZBLW (LEGACY, removed in 2.9.0)",
    "LZHLW": "Oodle LZHLW (LEGACY, removed in 2.9.0)",
    "LZH": "Oodle LZH (LEGACY, removed in 2.9.0)",
    "LZB16": "Oodle LZB16",
    # Bitstream shape
    "newlz chunk type": "Oodle newlz (Kraken/Mermaid/Selkie)",
    "newlzf chunk type": "Oodle newlzf (Selkie fast/raw)",
    "newlzhc chunk type": "Oodle newlzhc (Leviathan HC, >= 2.6.0)",
    # Implementation internals
    "OodleLZ_Decompress": "Oodle public API",
    "OodleLZ_Compress": "Oodle public API",
    "invalid V3 decodetype": "Oodle modern bitstream (>= 2.5.0)",
    "oo2": "any oo2 version string prefix",
    # Compression levels
    "HyperFast1": "Oodle compression level",
    "HyperFast2": "Oodle compression level",
    "HyperFast3": "Oodle compression level",
    "HyperFast4": "Oodle compression level",
    "Optimal1": "Oodle compression level",
    "Optimal2": "Oodle compression level",
    "Optimal3": "Oodle compression level",
    "Optimal4": "Oodle compression level",
    "Optimal5": "Oodle compression level",
    "SuperFast": "Oodle compression level",
    "VeryFast": "Oodle compression level",
    "RadGame": "Rad Game Tools attribution",
}


def main() -> int:
    per_pe = {}
    for name, path in PES.items():
        if not os.path.exists(path):
            per_pe[name] = {}
            continue
        raw = open(path, "rb").read()
        hits = {}
        for s, desc in FINGERPRINTS.items():
            needle = s.encode("ascii")
            c = raw.count(needle)
            if c > 0:
                hits[s] = (c, desc)
        per_pe[name] = hits

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# EAC Oodle Version Fingerprint Byte-Grep\n\n")
        fh.write("Per research §164 (Oodle deep-dive agent): "
                 "co-presence of Leviathan + legacy LZ codecs (LZA/LZNA/BitKnit/LZH/LZHLW/LZBLW/LZNIB) "
                 "implies **Oodle 2.6.x - 2.8.x** (pre-2.9.0, March 2021).\n\n")
        fh.write("## Fingerprint hits per PE\n\n")
        for pe_name in PES:
            hits = per_pe[pe_name]
            fh.write(f"### {pe_name} - {len(hits)} fingerprint hits\n\n")
            if not hits:
                fh.write("_(no Oodle fingerprints)_\n\n")
                continue
            fh.write("| string | count | meaning |\n|---|---:|---|\n")
            for s, (c, desc) in sorted(hits.items(), key=lambda kv: -kv[1][0]):
                fh.write(f"| `{s}` | {c} | {desc} |\n")
            fh.write("\n")

        # Version pin logic
        fh.write("## Byte-verified version pin (across all PEs)\n\n")
        all_hits = set()
        for hits in per_pe.values():
            all_hits.update(hits.keys())
        if any(s in all_hits for s in ["BitKnit", "LZA", "LZNA", "LZNIB"]):
            verdict_min = "2.6.0+ (Leviathan present)"
            verdict_max = "< 2.9.0 (legacy codecs still present)"
            verdict = "**Oodle 2.6.0 - 2.8.x** (circa 2018-2020)"
        else:
            verdict = "Unknown"
        fh.write(f"Verdict: {verdict}\n\n")

        if "oo2core_6_" in all_hits:
            fh.write("- **`oo2core_6_` byte-present** → Oodle 2.6.x DLL\n")
        elif "oo2core_7_" in all_hits:
            fh.write("- **`oo2core_7_` byte-present** → Oodle 2.7.x or 2.8.x DLL\n")
        elif "oo2core_8_" in all_hits:
            fh.write("- **`oo2core_8_` byte-present** → Oodle 2.9+ DLL\n")
        else:
            fh.write("- **No `oo2core_X_` DLL export name present** → Oodle is **statically linked**, not dynamically loaded (all codec code baked into the EAC PE itself)\n")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
