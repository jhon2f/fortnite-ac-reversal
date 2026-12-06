#!/usr/bin/env python3
"""
cross_pe_dispatcher_scan.py - run the §5cq dispatcher-shape scan across
every PE's executable sections. Builds cross-PE dispatcher-population
matrix to cross-verify which PEs use VMP's dispatcher pattern.
"""

from __future__ import annotations

import os, struct, sys, time
from collections import defaultdict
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
OUT_MD = os.path.join(EACDIR, "CROSS_PE_DISPATCHER_SCAN.md")


def scan(raw: bytes, pe: pefile.PE):
    """Return {section: {total_matches, cluster_count, top_table_size}}."""
    base = pe.OPTIONAL_HEADER.ImageBase
    per_section = {}
    for sec in pe.sections:
        if not (sec.Characteristics & 0x20000000): continue
        name = sec.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
        sec_start = sec.PointerToRawData
        sec_size = sec.SizeOfRawData
        sec_end = min(sec_start + sec_size, len(raw))
        matches = []
        i = sec_start
        while i < sec_end - 16:
            if raw[i] == 0xe9:
                nxt = raw[i+5:i+13]
                is_disp = False
                if len(nxt) >= 5 and nxt[0] == 0x49 and nxt[1] == 0x8b:
                    if nxt[2] in (0x44,) and nxt[3] == 0x24: is_disp = True
                    elif nxt[2] in (0x84, 0x8c, 0x94, 0x9c, 0xa4, 0xb4, 0xbc) and nxt[3] == 0x24: is_disp = True
                    elif nxt[2] == 0x04 and nxt[3] == 0x24: is_disp = True
                elif len(nxt) >= 5 and nxt[0] in (0xb8, 0xb9, 0xba, 0xbb, 0xbe, 0xbf): is_disp = True
                elif len(nxt) >= 1 and nxt[0] == 0xfc: is_disp = True
                if is_disp:
                    va = base + sec.VirtualAddress + (i - sec_start)
                    matches.append(va)
                    i += 25
                    continue
            i += 1
        matches.sort()
        clusters = []
        current = []
        for va in matches:
            if not current: current = [va]
            elif va - current[-1] <= 0x80: current.append(va)
            else:
                if len(current) >= 2: clusters.append(current)
                current = [va]
        if len(current) >= 2: clusters.append(current)
        top_cluster = max((len(c) for c in clusters), default=0)
        per_section[name] = {
            "matches": len(matches),
            "clusters": len(clusters),
            "top_cluster_size": top_cluster,
            "size_bytes": sec_size,
        }
    return per_section


def main() -> int:
    t0 = time.time()
    results = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        results[b] = scan(raw, pe)
        pe.close()
        tot = sum(v["matches"] for v in results[b].values())
        print(f"[cs] {b}: {tot} total matches across executable sections", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Cross-PE Dispatcher-Shape Scan\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-shape scan (`e9 rel32 + 49 8b ..` r12-indexed access) "
                 "across every executable section of every PE.\n\n")

        fh.write("## Per-PE totals\n\n")
        fh.write("| binary | total matches | across sections |\n|---|---:|---|\n")
        for b in PE_PATHS:
            tot = sum(v["matches"] for v in results[b].values())
            secs = ", ".join(f"`{n}`={v['matches']}" for n, v in results[b].items())
            fh.write(f"| {b} | {tot:,} | {secs} |\n")
        fh.write("\n")

        fh.write("## Per-section detail (code sections only)\n\n")
        for b in PE_PATHS:
            fh.write(f"### {b}\n\n")
            fh.write("| section | size | matches | clusters | top cluster size |\n")
            fh.write("|---|---:|---:|---:|---:|\n")
            for n, v in results[b].items():
                fh.write(f"| `{n}` | {v['size_bytes']:,} | {v['matches']} | "
                         f"{v['clusters']} | {v['top_cluster_size']} |\n")
            fh.write("\n")

    print(f"[cs] wrote {OUT_MD} ({time.time()-t0:.1f}s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
