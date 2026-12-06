#!/usr/bin/env python3
"""
section_characteristics.py - byte-decode IMAGE_SECTION_HEADER.Characteristics
for every section of every PE. Reveals RWX permission posture + section-type
flags per binary. Also flags any W+X sections (red flag for self-modifying code).
"""

from __future__ import annotations

import os, sys, time
from typing import Dict, List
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
OUT_MD = os.path.join(EACDIR, "SECTION_CHARACTERISTICS.md")

SEC_FLAGS = [
    (0x00000020, "CODE"),
    (0x00000040, "INIT_DATA"),
    (0x00000080, "UNINIT_DATA"),
    (0x00000200, "LNK_INFO"),
    (0x00000800, "LNK_REMOVE"),
    (0x00001000, "COMDAT"),
    (0x00008000, "GPREL"),
    (0x02000000, "DISCARDABLE"),
    (0x04000000, "NOT_CACHED"),
    (0x08000000, "NOT_PAGED"),
    (0x10000000, "SHARED"),
    (0x20000000, "EXECUTE"),
    (0x40000000, "READ"),
    (0x80000000, "WRITE"),
]


def rwx(ch: int) -> str:
    r = "R" if ch & 0x40000000 else "-"
    w = "W" if ch & 0x80000000 else "-"
    x = "X" if ch & 0x20000000 else "-"
    return r + w + x


def decode(ch: int) -> List[str]:
    return [name for mask, name in SEC_FLAGS if ch & mask]


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, list] = {}
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        rows = []
        for s in pe.sections:
            name = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
            rows.append({
                "name": name,
                "vaddr": s.VirtualAddress,
                "vsize": s.Misc_VirtualSize,
                "praw": s.PointerToRawData,
                "sraw": s.SizeOfRawData,
                "char": s.Characteristics,
                "rwx": rwx(s.Characteristics),
                "flags": decode(s.Characteristics),
            })
        per_bin[b] = rows
        pe.close()
        wx_count = sum(1 for r in rows if (r["char"] & 0x80000000) and (r["char"] & 0x20000000))
        print(f"[sc] {b}: {len(rows)} sections, {wx_count} W+X", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Section Characteristics / RWX Matrix\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-decoded from IMAGE_SECTION_HEADER.Characteristics per PE.\n\n")
        for b in PE_PATHS:
            rows = per_bin[b]
            fh.write(f"## {b} - {len(rows)} sections\n\n")
            fh.write("| # | name | RWX | Characteristics | VA | VirtSize | RawOff | RawSize | flags |\n")
            fh.write("|---:|---|---|---|---|---:|---|---:|---|\n")
            for i, r in enumerate(rows):
                flags_s = " ".join(r["flags"][:6])
                fh.write(
                    f"| {i} | `{r['name']}` | **{r['rwx']}** | `0x{r['char']:08x}` | "
                    f"`0x{r['vaddr']:x}` | {r['vsize']:,} | `0x{r['praw']:x}` | "
                    f"{r['sraw']:,} | {flags_s} |\n"
                )
            fh.write("\n")

        # W+X summary
        fh.write("## W+X section summary (security red-flag)\n\n")
        fh.write("| binary | W+X sections |\n|---|---|\n")
        any_wx = False
        for b in PE_PATHS:
            wx = [r["name"] for r in per_bin[b]
                  if (r["char"] & 0x80000000) and (r["char"] & 0x20000000)]
            if wx: any_wx = True
            fh.write(f"| {b} | {', '.join(wx) if wx else '(none)'} |\n")
        fh.write(f"\n_Any W+X anywhere: {'YES' if any_wx else 'NO'}_\n")

    print(f"[sc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
