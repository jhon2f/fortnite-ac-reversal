#!/usr/bin/env python3
"""
vmp_entropy_map.py — Shannon entropy of every 4 KB page in every exec
section of every EAC PE.  High entropy (≥7.5 bits/byte) → encrypted /
compressed data.  Mid entropy (5.5-7.5) → code.  Low entropy (<5.5) →
padding or structured data.

Output: VMP_ENTROPY_MAP.md — per-PE per-section histogram + top-high-entropy
page list.
"""

from __future__ import annotations

import math
import os
import sys
import time
from collections import Counter
from typing import Any, Dict, List

import pefile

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
OUT_MD = os.path.join(EACDIR, "VMP_ENTROPY_MAP.md")
PAGE_SIZE = 4096
IMAGE_SCN_MEM_EXECUTE = 0x20000000


def shannon(block: bytes) -> float:
    if not block:
        return 0.0
    c = Counter(block)
    n = len(block)
    e = 0.0
    for v in c.values():
        p = v / n
        e -= p * math.log2(p)
    return e


def analyze_pe(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    per_section: List[Dict[str, Any]] = []
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = base + s.VirtualAddress
        off = s.PointerToRawData
        size = min(s.SizeOfRawData, len(raw) - off)
        if size <= 0:
            continue
        data = raw[off:off + size]
        pages: List[float] = []
        for i in range(0, len(data), PAGE_SIZE):
            page = data[i:i + PAGE_SIZE]
            if len(page) < 1024:
                continue  # too small for meaningful entropy
            pages.append(shannon(page))
        bands = [
            (0.0, 1.0, "padding (≤1.0)"),
            (1.0, 4.0, "very-low (1-4)"),
            (4.0, 5.5, "low (4-5.5)"),
            (5.5, 6.5, "mid (5.5-6.5) ← typical code"),
            (6.5, 7.5, "high (6.5-7.5) ← dense code / mild compression"),
            (7.5, 8.0, "very-high (≥7.5) ← encrypted / compressed"),
        ]
        hist = [sum(1 for e in pages if lo <= e < hi) for lo,hi,_ in bands]
        per_section.append({
            "name": s.Name.rstrip(b"\x00").decode("ascii","ignore") or "<anon>",
            "va_start": va_s,
            "size": size,
            "pages": len(pages),
            "hist": hist,
            "bands": [b for _,_,b in bands],
            "mean_entropy": sum(pages) / len(pages) if pages else 0.0,
            "max_entropy": max(pages) if pages else 0.0,
            "min_entropy": min(pages) if pages else 0.0,
            "high_entropy_pages_vas": [va_s + i*PAGE_SIZE
                                        for i, e in enumerate(pages) if e >= 7.5][:20],
        })
    return {"binary": binary, "sections": per_section}


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        print(f"[entropy] {b}...", flush=True)
        r = analyze_pe(b, p)
        reports.append(r)
        for s in r["sections"]:
            print(f"[entropy]   .{s['name']}: {s['pages']} pages, mean={s['mean_entropy']:.2f} bits, high-entropy pages={s['hist'][-1]}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Exec-Section Byte Entropy Map\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every executable section of every EAC PE, compute Shannon "
                 "entropy of every 4 KB page.  Pages are classified by their "
                 "entropy band:\n\n")
        fh.write("- **padding** (≤1.0 bits/byte): aligned zeros / 0xCC padding\n")
        fh.write("- **very-low** (1-4): simple repetition\n")
        fh.write("- **low** (4-5.5): structured data\n")
        fh.write("- **mid** (5.5-6.5): typical x86 code\n")
        fh.write("- **high** (6.5-7.5): dense code or mild compression\n")
        fh.write("- **very-high** (≥7.5): encrypted or compressed blobs\n\n")

        for r in reports:
            fh.write(f"## {r['binary']}\n\n")
            for s in r["sections"]:
                fh.write(f"### `.{s['name']}` — {s['size']:,} bytes "
                         f"({s['pages']} pages of 4 KB), mean entropy = {s['mean_entropy']:.3f} bits/byte\n\n")
                fh.write("| band | pages |\n|---|---:|\n")
                for band, cnt in zip(s["bands"], s["hist"]):
                    fh.write(f"| {band} | {cnt:,} |\n")
                if s["high_entropy_pages_vas"]:
                    fh.write(f"\n**First 20 high-entropy (≥7.5) page VAs**:\n")
                    for va in s["high_entropy_pages_vas"]:
                        fh.write(f"- `0x{va:x}`\n")
                fh.write(f"\n- min entropy: {s['min_entropy']:.3f}\n")
                fh.write(f"- max entropy: {s['max_entropy']:.3f}\n\n")

    print(f"[entropy] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
