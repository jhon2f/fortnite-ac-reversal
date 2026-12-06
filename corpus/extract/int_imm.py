#!/usr/bin/env python3
"""
int_imm.py — enumerate every `int <imm8>` instruction across every PE.
Common vectors:
  int 0x29 = RtlFailFast2 (anti-tamper bugcheck)
  int 0x2d = kernel debugger prompt
  int 0x2e = NT legacy syscall
  int 0x3  = debugger break
  int 0x80 = Linux syscall (shouldn't appear in Windows PEs)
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
OUT_MD = os.path.join(EACDIR, "INT_IMM.md")
IMAGE_SCN_MEM_EXECUTE = 0x20000000

INT_NAMES = {
    0x00: "divide-by-zero fault",
    0x01: "debug exception",
    0x02: "NMI",
    0x03: "breakpoint",
    0x04: "overflow",
    0x05: "BOUND check",
    0x06: "invalid opcode (UD2)",
    0x07: "FP unavailable",
    0x08: "double fault",
    0x0d: "GP fault",
    0x0e: "page fault",
    0x11: "alignment check",
    0x18: "machine check",
    0x29: "RtlFailFast2 (Windows anti-tamper)",
    0x2a: "GetTickCount? (legacy Win)",
    0x2b: "legacy user syscall",
    0x2c: "legacy user syscall",
    0x2d: "kernel debugger prompt (DbgPrompt)",
    0x2e: "legacy NT syscall",
    0x2f: "APC dispatcher",
    0x80: "Linux syscall gate (SHOULDN'T appear in Windows)",
}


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
        hits: List[Dict[str, Any]] = []
        for s in pe.sections:
            if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
                continue
            va_s = base + s.VirtualAddress
            sz = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
            if sz <= 0: continue
            data = raw[s.PointerToRawData:s.PointerToRawData + sz]
            for i in md.disasm(data, va_s):
                if i.mnemonic == "int" and i.op_str.startswith("0x"):
                    try:
                        vec = int(i.op_str, 16)
                        hits.append({"va": i.address, "vector": vec})
                    except ValueError:
                        pass
                elif i.mnemonic in ("int3", "int1"):
                    vec = 3 if i.mnemonic == "int3" else 1
                    hits.append({"va": i.address, "vector": vec, "mnem": i.mnemonic})
        reports.append({"binary": b, "hits": hits})
        print(f"[int] {b}: {len(hits)} int sites", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every `int <imm8>` Interrupt Trap\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every INT instruction across every EAC PE.  Interrupt vectors "
                 "are system-level traps: int3=debug-break, int 0x29=RtlFailFast2, "
                 "int 0x2d=kernel debugger prompt, int 0x2e=legacy NT syscall.\n\n")
        fh.write("| binary | total int sites | int3 | int 0x29 | int 0x2d | int 0x2e | other |\n")
        fh.write("|---|---:|---:|---:|---:|---:|---:|\n")
        gtotal = 0
        for r in reports:
            v = Counter(h["vector"] for h in r["hits"])
            total = sum(v.values())
            other = total - v.get(3,0) - v.get(0x29,0) - v.get(0x2d,0) - v.get(0x2e,0)
            fh.write(f"| {r['binary']} | {total:,} | {v.get(3,0):,} | {v.get(0x29,0):,} | {v.get(0x2d,0):,} | {v.get(0x2e,0):,} | {other:,} |\n")
            gtotal += total
        fh.write(f"| **TOTAL** | **{gtotal:,}** | — | — | — | — | — |\n\n")

        # Per-PE distinct vectors
        for r in reports:
            v = Counter(h["vector"] for h in r["hits"])
            if not v: continue
            fh.write(f"## {r['binary']} — {sum(v.values()):,} int sites\n\n")
            fh.write("| vector | count | semantic |\n|---|---:|---|\n")
            for vec, cnt in sorted(v.items(), key=lambda kv: -kv[1])[:30]:
                sem = INT_NAMES.get(vec, "unknown")
                fh.write(f"| `0x{vec:x}` | {cnt:,} | {sem} |\n")
            # Sample int 0x29 sites
            int29 = [h for h in r["hits"] if h["vector"] == 0x29]
            if int29:
                fh.write(f"\n### int 0x29 sites (RtlFailFast2 — anti-tamper bugcheck)\n\n")
                fh.write("| VA |\n|---|\n")
                for h in int29[:30]:
                    fh.write(f"| `0x{h['va']:x}` |\n")
            int2d = [h for h in r["hits"] if h["vector"] == 0x2d]
            if int2d:
                fh.write(f"\n### int 0x2d sites (kernel debugger prompt)\n\n")
                fh.write("| VA |\n|---|\n")
                for h in int2d[:30]:
                    fh.write(f"| `0x{h['va']:x}` |\n")
            fh.write("\n")
    print(f"[int] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
