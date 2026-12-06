#!/usr/bin/env python3
"""
driver_dispatcher_tables.py - locate + decode driver's top dispatcher
tables (byte-verified in §5cr: driver has 943 .text dispatchers, top
cluster 38 entries).
"""

from __future__ import annotations

import os, struct, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = os.path.join(EACDIR, "DRIVER_DISPATCHER_TABLES.md")


def main() -> int:
    pe = pefile.PE(P, fast_load=True)
    raw = open(P, "rb").read()
    base = pe.OPTIONAL_HEADER.ImageBase
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False

    # Scan .text only (real dispatchers)
    text_sec = None
    for s in pe.sections:
        if s.Name.startswith(b".text"):
            text_sec = s
            break
    sec_start = text_sec.PointerToRawData
    sec_end = sec_start + text_sec.SizeOfRawData
    sec_va = base + text_sec.VirtualAddress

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
                rel = struct.unpack_from("<i", raw, i+1)[0]
                va = sec_va + (i - sec_start)
                matches.append({"va": va, "off": i, "target": va + 5 + rel})
                i += 25
                continue
        i += 1

    # Cluster
    matches.sort(key=lambda m: m["va"])
    clusters = []
    current = []
    for d in matches:
        if not current: current = [d]
        elif d["va"] - current[-1]["va"] <= 0x80: current.append(d)
        else:
            if len(current) >= 2: clusters.append(current)
            current = [d]
    if len(current) >= 2: clusters.append(current)

    # Sort by size
    clusters.sort(key=lambda c: -len(c))

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(f"# driver Dispatcher Tables - Top Clusters\n\n")
        fh.write(f"Total .text matches: {len(matches)}\n")
        fh.write(f"Total clusters (>=2): {len(clusters)}\n\n")

        fh.write("## Top-10 cluster sizes\n\n")
        fh.write("| rank | span | entries |\n|---:|---|---:|\n")
        for n, c in enumerate(clusters[:10]):
            fh.write(f"| {n+1} | `0x{c[0]['va']:x}..0x{c[-1]['va']:x}` | {len(c)} |\n")
        fh.write("\n")

        # Decode top cluster
        top = clusters[0]
        fh.write(f"## Top cluster byte-decoded: `0x{top[0]['va']:x}..0x{top[-1]['va']:x}` ({len(top)} dispatchers)\n\n")
        fh.write("| # | VA | jmp -> | subtype | setup head |\n|---:|---|---|---|---|\n")
        for n, d in enumerate(top):
            off = d["off"]
            head = raw[off:off + 96]
            subtype = "-"
            setup = []
            for insn in md.disasm(head, d["va"]):
                if "jmp" in insn.mnemonic and insn.address > d["va"]: break
                s = f"{insn.mnemonic} {insn.op_str}"[:50]
                setup.append(s)
                if "r12 + 0x190" in insn.op_str and "mov" in insn.mnemonic:
                    if ", 0x" in insn.op_str:
                        try:
                            v = int(insn.op_str.split(", 0x")[-1], 16)
                            if v > 0x7fffffffffffffff: v = v - 0x10000000000000000
                            subtype = f"`0x{v:x}`"
                        except ValueError: pass
                if len(setup) >= 4: break
            setup_s = " ; ".join(setup[:3]).replace("|", "\\|")
            fh.write(f"| {n+1} | `0x{d['va']:x}` | `0x{d['target']:x}` | {subtype} | `{setup_s}` |\n")
        fh.write("\n")

        # Target-section histogram
        fh.write(f"## Top-cluster jmp-target distribution\n\n")
        target_bucket = {}
        for d in top:
            k = d["target"] & ~0xfffff
            target_bucket[k] = target_bucket.get(k, 0) + 1
        fh.write("| region | count |\n|---|---:|\n")
        for b in sorted(target_bucket.keys()):
            fh.write(f"| `0x{b:x}..0x{b+0xfffff:x}` | {target_bucket[b]} |\n")
        fh.write("\n")

    pe.close()
    print(f"wrote {OUT}, top cluster {len(top)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
