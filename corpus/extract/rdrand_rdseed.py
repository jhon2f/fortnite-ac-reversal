#!/usr/bin/env python3
"""
rdrand_rdseed.py — byte-grep every RDRAND/RDSEED instruction across every
PE.  Hardware RNG usage indicates cryptographic nonce/key generation
without relying on OS PRNG.
"""

from __future__ import annotations

import os, sys, time
from collections import Counter
from typing import Any, Dict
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
OUT_MD = os.path.join(EACDIR, "RDRAND_RDSEED.md")
IMAGE_SCN_MEM_EXECUTE = 0x20000000


def main() -> int:
    t0 = time.time()
    per_bin = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        mode = PE_MODE.get(b, CS_MODE_64)
        md = Cs(CS_ARCH_X86, mode)
        md.detail = False
        hits = []
        for s in pe.sections:
            if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE): continue
            va_s = base + s.VirtualAddress
            sz = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
            if sz <= 0: continue
            data = raw[s.PointerToRawData:s.PointerToRawData + sz]
            for i in md.disasm(data, va_s):
                mn = i.mnemonic.lower()
                if mn in {"rdrand", "rdseed"}:
                    hits.append({"va": i.address, "mnem": mn, "op": i.op_str})
        per_bin[b] = hits
        print(f"[rng] {b}: {len(hits)} rdrand/rdseed hits", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Hardware RNG (`rdrand` / `rdseed`) Usage\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every RDRAND / RDSEED instruction across every PE.\n\n")
        fh.write("| binary | rdrand | rdseed |\n|---|---:|---:|\n")
        for b in PE_PATHS:
            c = Counter(h["mnem"] for h in per_bin[b])
            fh.write(f"| {b} | {c.get('rdrand',0)} | {c.get('rdseed',0)} |\n")
        fh.write("\n")
        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {len(per_bin[b])} hits\n\n")
            fh.write("| VA | mnem | operand |\n|---|---|---|\n")
            for h in per_bin[b][:20]:
                fh.write(f"| `0x{h['va']:x}` | `{h['mnem']}` | `{h['op']}` |\n")
            if len(per_bin[b]) > 20:
                fh.write(f"\n_(…+{len(per_bin[b])-20} more)_\n")
            fh.write("\n")
    print(f"[rng] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
