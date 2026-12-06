#!/usr/bin/env python3
"""
rep_ops.py — enumerate every `rep <string-op>` across every PE.
VMP generally avoids rep-prefixed instructions (they're hard to
split across handlers); their presence in VMP code indicates either
pre-VMP compiler output or fall-through to native primitives.
"""

from __future__ import annotations

import os, sys, time
from collections import Counter
from typing import Any, Dict, List

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_MODE_32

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
PE_MODE = {"svc": CS_MODE_32}
OUT_MD = os.path.join(EACDIR, "REP_OPS.md")
IMAGE_SCN_MEM_EXECUTE = 0x20000000


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        mode = PE_MODE.get(b, CS_MODE_64)
        md = Cs(CS_ARCH_X86, mode)
        md.detail = False
        counts: Counter = Counter()
        sample_vas: Dict[str, int] = {}
        for s in pe.sections:
            if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
                continue
            va_s = base + s.VirtualAddress
            sz = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
            if sz <= 0: continue
            data = raw[s.PointerToRawData:s.PointerToRawData + sz]
            for i in md.disasm(data, va_s):
                mn = i.mnemonic.lower()
                if mn.startswith("rep") or mn.startswith("lods") or mn.startswith("stos") or mn.startswith("scas") or mn.startswith("movs") or mn.startswith("cmps") or mn.startswith("ins ") or mn.startswith("outs"):
                    counts[mn] += 1
                    if mn not in sample_vas:
                        sample_vas[mn] = i.address
        reports.append({"binary": b, "counts": dict(counts), "sample_vas": sample_vas})
        print(f"[rep] {b}: {sum(counts.values()):,} rep/string-op instructions", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every `rep` + String-Op Prefix\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every `rep movs/stos/scas/cmps/lods/ins/outs` and bare "
                 "string-op instruction across every PE.  VMP typically "
                 "avoids these; their presence indicates native code paths.\n\n")
        fh.write("## Summary\n\n")
        fh.write("| binary | total rep/string-op insns |\n|---|---:|\n")
        gtotal = 0
        for r in reports:
            total = sum(r["counts"].values())
            fh.write(f"| {r['binary']} | {total:,} |\n")
            gtotal += total
        fh.write(f"| **TOTAL** | **{gtotal:,}** |\n\n")

        for r in reports:
            if not r["counts"]:
                continue
            fh.write(f"## {r['binary']}\n\n")
            fh.write("| mnemonic | count | sample VA |\n|---|---:|---|\n")
            for mn, cnt in sorted(r["counts"].items(), key=lambda kv: -kv[1]):
                fh.write(f"| `{mn}` | {cnt:,} | `0x{r['sample_vas'][mn]:x}` |\n")
            fh.write("\n")
    print(f"[rep] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
