#!/usr/bin/env python3
"""
nt_api_names.py — byte-grep every PE for Nt*/Zw*/Ke*/Mm*/Ps*/Ob*/Io*
kernel API names (ASCII + UTF-16).  Reveals which kernel APIs are
referenced BY NAME statically (vs resolved via hash through VMP).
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
OUT_MD = os.path.join(EACDIR, "NT_API_NAMES.md")

# Regex: Nt/Zw/Ke/Mm/Ps/Ob/Io/Se/Hal/Cm/Ex/Rtl/Ki prefix + 4-40 chars PascalCase
NT_RE = re.compile(rb"\b(?:Nt|Zw|Ke|Mm|Ps|Ob|Io|Se|Hal|Cm|Ex|Rtl|Ki|Flt|Fs)[A-Z][A-Za-z0-9_]{3,40}\b")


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
        for m in NT_RE.finditer(raw):
            try:
                found.add(m.group(0).decode("ascii"))
            except UnicodeDecodeError:
                pass
        wnarrow = wide_to_narrow(raw)
        for m in NT_RE.finditer(wnarrow):
            try:
                found.add(m.group(0).decode("ascii") + " (UTF-16)")
            except UnicodeDecodeError:
                pass
        per_bin[b] = found
        print(f"[nt] {b}: {len(found)} unique Nt/Zw/etc names", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Nt* / Zw* / Ke* etc Kernel-API Name Byte-Grep\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for kernel API names with prefix "
                 "Nt/Zw/Ke/Mm/Ps/Ob/Io/Se/Hal/Cm/Ex/Rtl/Ki/Flt/Fs.\n\n")
        all_s: Set[str] = set()
        for v in per_bin.values():
            all_s.update(x.replace(" (UTF-16)","") for x in v)
        fh.write("| binary | unique kernel-API names |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write(f"| **union** | **{len(all_s)}** |\n\n")

        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {len(per_bin[b])} names\n\n")
            for s in sorted(per_bin[b])[:100]:
                safe = s.replace("|", "\\|")[:150]
                fh.write(f"- `{safe}`\n")
            if len(per_bin[b]) > 100:
                fh.write(f"\n_(…+{len(per_bin[b])-100} more)_\n")
            fh.write("\n")

    print(f"[nt] wrote {OUT_MD} ({time.time()-t0:.1f}s), {len(all_s)} union", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
