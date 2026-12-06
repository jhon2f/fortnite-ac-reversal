#!/usr/bin/env python3
"""
conditional_jumps.py — enumerate every conditional-jump instruction
(je, jne, ja, jae, jb, jbe, jg, jge, jl, jle, jo, jno, js, jns, jc, jnc,
jp, jnp, jcxz, jecxz, jrcxz, loop, loope, loopne) in every x64 EAC PE.

Each conditional branch is a decision point.  The complete count + per-
mnemonic distribution is a byte-level fingerprint of the control-flow
density.
"""

from __future__ import annotations

import os
import sys
import time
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
OUT_MD = os.path.join(EACDIR, "CONDITIONAL_JUMPS.md")

COND = frozenset((
    "je","jz","jne","jnz",
    "ja","jae","jb","jbe","jnc","jc","jnb","jna",
    "jg","jge","jl","jle","jng","jnl",
    "jo","jno","js","jns",
    "jp","jnp","jpe","jpo",
    "jcxz","jecxz","jrcxz",
    "loop","loope","loopne","loopz","loopnz",
))
IMAGE_SCN_MEM_EXECUTE = 0x20000000


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        print(f"[cjmp] {b}...", flush=True)
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        mode = PE_MODE.get(b, CS_MODE_64)
        md = Cs(CS_ARCH_X86, mode)
        md.detail = False
        per_mnem: Counter = Counter()
        total = 0
        for s in pe.sections:
            if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
                continue
            va_s = base + s.VirtualAddress
            sz = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
            if sz <= 0: continue
            data = raw[s.PointerToRawData:s.PointerToRawData + sz]
            for i in md.disasm(data, va_s):
                mn = i.mnemonic.lower()
                if mn in COND:
                    total += 1
                    per_mnem[mn] += 1
        reports.append({"binary": b, "total": total, "per_mnem": dict(per_mnem)})
        print(f"[cjmp]   {b}: {total:,} conditional jumps", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Conditional Jump — Control-Flow Decision Surface\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every conditional-jump instruction across every exec "
                 "section of every EAC PE.  Capstone linear-sweep.\n\n")
        fh.write("| binary | total conditional jumps |\n|---|---:|\n")
        gtotal = 0
        for r in reports:
            fh.write(f"| {r['binary']} | {r['total']:,} |\n")
            gtotal += r['total']
        fh.write(f"| **TOTAL** | **{gtotal:,}** |\n\n")

        # Combined top mnemonics
        combined: Counter = Counter()
        for r in reports:
            combined.update(r['per_mnem'])
        fh.write("## Top-20 conditional-jump mnemonics across all PEs\n\n")
        fh.write("| mnemonic | count |\n|---|---:|\n")
        for mn, cnt in combined.most_common(20):
            fh.write(f"| `{mn}` | {cnt:,} |\n")
        fh.write("\n")

        for r in reports:
            if not r['per_mnem']:
                continue
            fh.write(f"## {r['binary']} — {r['total']:,} conditional jumps\n\n")
            fh.write("| mnemonic | count |\n|---|---:|\n")
            for mn, cnt in sorted(r['per_mnem'].items(), key=lambda kv: -kv[1]):
                fh.write(f"| `{mn}` | {cnt:,} |\n")
            fh.write("\n")
    print(f"[cjmp] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
