#!/usr/bin/env python3
"""
bdll_global_dispatcher_scan.py - scan ALL of bdll's .text + unnamed R-X
section for dispatcher-shaped entries (e9 rel32 + r12-indexed access).
Group them by region to find every dispatcher table in the module.
"""

from __future__ import annotations

import os, struct, sys
import pefile
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
OUT = os.path.join(EACDIR, "BDLL_GLOBAL_DISPATCHERS.md")


def main() -> int:
    pe = pefile.PE(P, fast_load=True)
    raw = open(P, "rb").read()
    base = pe.OPTIONAL_HEADER.ImageBase

    # Scan all executable sections
    dispatchers = []
    for sec in pe.sections:
        if not (sec.Characteristics & 0x20000000):
            continue
        name = sec.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
        sec_base = sec.PointerToRawData
        sec_size = sec.SizeOfRawData
        sec_va = base + sec.VirtualAddress
        sec_start = sec_base
        sec_end = sec_base + sec_size

        i = sec_start
        while i < sec_end - 16:
            # Must start with e9 rel32 (jmp near)
            if raw[i] == 0xe9:
                nxt = raw[i+5:i+13]
                is_disp = False
                if len(nxt) >= 5 and nxt[0] == 0x49 and nxt[1] == 0x8b:
                    # mov rax, [r12+disp] variants
                    if nxt[2] in (0x44,) and nxt[3] == 0x24:
                        is_disp = True   # [r12+disp8]
                    elif nxt[2] in (0x84, 0x8c, 0x94, 0x9c, 0xa4, 0xb4, 0xbc) and nxt[3] == 0x24:
                        is_disp = True   # [r12+disp32]
                    elif nxt[2] == 0x04 and nxt[3] == 0x24:
                        is_disp = True   # [r12]
                elif len(nxt) >= 5 and nxt[0] in (0xb8, 0xb9, 0xba, 0xbb, 0xbe, 0xbf):
                    # mov e_x, imm32
                    is_disp = True
                elif len(nxt) >= 1 and nxt[0] == 0xfc:
                    # cld prefix
                    is_disp = True

                if is_disp:
                    rel = struct.unpack_from("<i", raw, i + 1)[0]
                    this_va = sec_va + (i - sec_base)
                    jmp_target = this_va + 5 + rel
                    dispatchers.append({
                        "va": this_va,
                        "jmp_target": jmp_target,
                        "section": name,
                    })
                    i += 25
                    continue
            i += 1
        print(f"[gd] {name}: scanned, running total {len(dispatchers)}", flush=True)

    # Group by proximity: dispatchers within 0x80 of each other = same table
    dispatchers.sort(key=lambda d: d["va"])
    tables = []
    current = []
    for d in dispatchers:
        if not current:
            current = [d]
        elif d["va"] - current[-1]["va"] <= 0x80:
            current.append(d)
        else:
            if len(current) >= 2: tables.append(current)
            current = [d]
    if len(current) >= 2:
        tables.append(current)

    # Group by target VMP region
    target_regions = defaultdict(int)
    for d in dispatchers:
        t = d["jmp_target"] & ~0xFFFFF  # 1 MB region
        target_regions[t] += 1

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# bdll Global Dispatcher Scan\n\n")
        fh.write(f"Scanned every executable section. Found "
                 f"{len(dispatchers)} dispatcher-shaped entries.\n\n")
        fh.write(f"Grouped into {len(tables)} contiguous tables "
                 f"(entries within 0x80 bytes of each other).\n\n")

        fh.write("## Dispatcher tables (clusters of ≥2 entries)\n\n")
        fh.write("| table # | span | count | section |\n|---:|---|---:|---|\n")
        for n, t in enumerate(tables[:40]):
            start = t[0]["va"]
            end = t[-1]["va"]
            fh.write(f"| {n+1} | `0x{start:x}..0x{end:x}` | {len(t)} | "
                     f"`{t[0]['section']}` |\n")
        if len(tables) > 40:
            fh.write(f"\n_(...+{len(tables)-40} more tables)_\n")
        fh.write("\n")

        fh.write("## Jump-target region distribution (1 MB buckets)\n\n")
        fh.write("| 1 MB region | count |\n|---|---:|\n")
        for region, cnt in sorted(target_regions.items(), key=lambda kv: -kv[1])[:20]:
            fh.write(f"| `0x{region:x}..0x{region+0xFFFFF:x}` | {cnt} |\n")
        fh.write("\n")

        fh.write("## Top-10 largest tables (detailed)\n\n")
        sorted_tables = sorted(tables, key=lambda t: -len(t))
        for n, t in enumerate(sorted_tables[:10]):
            fh.write(f"### Table {n+1}: `0x{t[0]['va']:x}..0x{t[-1]['va']:x}` ({len(t)} entries)\n\n")
            fh.write("| # | VA | jmp -> |\n|---:|---|---|\n")
            for i, d in enumerate(t[:40]):
                fh.write(f"| {i+1} | `0x{d['va']:x}` | `0x{d['jmp_target']:x}` |\n")
            if len(t) > 40:
                fh.write(f"\n_(...+{len(t)-40} more)_\n\n")

    pe.close()
    print(f"[gd] total {len(dispatchers)} dispatchers, {len(tables)} tables, wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
