#!/usr/bin/env python3
"""
simd_count.py — count every SSE/SSE2/SSE3/SSSE3/SSE4/AVX/AVX2/AVX-512
instruction in every PE.  SIMD in anti-cheat matters because many
emulators and sandboxes don't support the newer vector extensions.
"""

from __future__ import annotations

import os, sys, time
from collections import Counter, defaultdict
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
OUT_MD = os.path.join(EACDIR, "SIMD_COUNT.md")

IMAGE_SCN_MEM_EXECUTE = 0x20000000

# Prefix classes for SSE/AVX detection via mnemonic string
SSE_PREFIXES = ("movd", "movq", "movdq", "movup", "movap", "movnt",
                 "pmul", "paddd", "paddw", "paddq", "paddb", "psubd",
                 "psubw", "psubq", "psubb", "psll", "psrl", "psra",
                 "pand", "por", "pxor", "pmin", "pmax", "pext", "pshuf",
                 "punpck", "pack", "cmp", "addps", "addpd", "mulps",
                 "mulpd", "divps", "divpd", "sqrtps", "sqrtpd", "rcpps",
                 "rcppd", "rsqrtps", "rsqrtpd", "subps", "subpd", "cvt",
                 "shufp", "unpckl", "unpckh", "haddps", "haddpd", "hsubps",
                 "hsubpd", "ptest", "roundp", "insertp", "extractp", "pshufb",
                 "palignr", "pblendw", "pinsrw", "pextrw", "aesenc",
                 "aesdec", "aeskeygenassist", "pclmulqdq",
                 "vaddp", "vmulp", "vsubp", "vmovup", "vmovap", "vmovdq",
                 "vmovd", "vmovq", "vpshuf", "vpaddd", "vpaddw", "vpaddb",
                 "vpxor", "vpor", "vpand", "vpcmp", "vextract", "vinsert",
                 "vpermq", "vbroadcast", "vfmadd", "vfmsub", "vfnmadd",
                 "vfnmsub", "vzeroupper", "vzeroall",
                 # AVX-512 prefix hints
                 "vpcompress", "vexpand", "vpermd", "vpscatter", "vpgather",
                 "kmov", "kand", "kor", "kxor", "knot",
                 # SHA extensions
                 "sha1rnd", "sha1nexte", "sha1msg", "sha256rnds2",
                 "sha256msg",
                )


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
                if any(mn.startswith(p) for p in SSE_PREFIXES):
                    counts[mn] += 1
                    total += 1
        reports.append({"binary": b, "total": total, "mnems": counts})
        print(f"[simd] {b}: {total:,} SIMD insns", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC SIMD Instruction Count per PE\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Count every SSE/AVX/AVX-512/SHA-ext SIMD instruction across "
                 "each PE.  SIMD code in anti-cheat matters because many "
                 "emulators/sandboxes don't support newer vector extensions.\n\n")
        fh.write("| binary | total SIMD insns |\n|---|---:|\n")
        gtotal = 0
        for r in reports:
            fh.write(f"| {r['binary']} | {r['total']:,} |\n")
            gtotal += r['total']
        fh.write(f"| **TOTAL** | **{gtotal:,}** |\n\n")

        for r in reports:
            if not r["mnems"]: continue
            fh.write(f"## {r['binary']} — {r['total']:,} SIMD insns\n\n")
            fh.write("| mnemonic | count |\n|---|---:|\n")
            for mn, cnt in r["mnems"].most_common(20):
                fh.write(f"| `{mn}` | {cnt:,} |\n")
            fh.write("\n")
    print(f"[simd] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
