#!/usr/bin/env python3
"""
function_prologues.py — count every function-prologue byte-pattern per PE.
Common x64 prologues:
  push rbp; mov rbp, rsp                  (55 48 89 e5)   — gcc-like
  sub rsp, 0x??                           (48 83 ec ??)   — MSVC
  push rbx; sub rsp, 0x??                 (53 48 83 ec)
  mov [rsp+?], rbx; push rbx               (48 89 5c 24 ??; 53)
  push rbp; mov rbp, rsp; sub rsp, ??      — gcc frame
"""

from __future__ import annotations

import os, sys, time
from collections import Counter
from typing import Any, Dict
import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "FUNCTION_PROLOGUES.md")
IMAGE_SCN_MEM_EXECUTE = 0x20000000

PROLOGUES = [
    ("push rbp; mov rbp, rsp",            bytes.fromhex("554889e5")),
    ("mov [rsp+8], rbx; push rbx",         bytes.fromhex("48895c240853")),
    ("mov [rsp+8], rbx; push rdi",         bytes.fromhex("48895c240857")),
    ("push rbx; sub rsp, 0x20",            bytes.fromhex("534883ec20")),
    ("push rbx; sub rsp, 0x30",            bytes.fromhex("534883ec30")),
    ("push rbx; sub rsp, 0x40",            bytes.fromhex("534883ec40")),
    ("push rbp; push rdi; push rsi",       bytes.fromhex("555755")),
    ("push rbp; push rdi",                 bytes.fromhex("5557")),
    ("sub rsp, 0x28 (jmp thunk)",          bytes.fromhex("4883ec28")),
    ("push rbx; push rbp; push rsi",       bytes.fromhex("5355")),
    ("push r12; push rbp",                 bytes.fromhex("415455")),
    ("push r14; push rbx",                 bytes.fromhex("415653")),
    ("mov [rsp+?], rbx (saveregs-style)",  bytes.fromhex("48895c24")),
]


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Counter] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        counts: Counter = Counter()
        for s in pe.sections:
            if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE): continue
            raw_off = s.PointerToRawData
            size = min(s.SizeOfRawData, len(raw) - raw_off)
            if size <= 0: continue
            data = raw[raw_off:raw_off + size]
            for label, needle in PROLOGUES:
                start = 0
                c = 0
                while True:
                    pos = data.find(needle, start)
                    if pos < 0: break
                    c += 1
                    start = pos + 1
                counts[label] += c
        per_bin[b] = counts
        print(f"[fp] {b}: {sum(counts.values()):,} prologue hits", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Function-Prologue Byte-Pattern Count\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep common x64 function-prologue sequences per PE.  "
                 "Each hit = a candidate function start.  Lower bound on function count.\n\n")
        fh.write("| binary | total prologue hits |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {sum(per_bin[b].values()):,} |\n")
        fh.write("\n")
        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b}\n\n")
            fh.write("| prologue pattern | count |\n|---|---:|\n")
            for lbl, cnt in sorted(per_bin[b].items(), key=lambda kv: -kv[1]):
                fh.write(f"| `{lbl}` | {cnt:,} |\n")
            fh.write("\n")
    print(f"[fp] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
