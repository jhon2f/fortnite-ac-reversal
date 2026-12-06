#!/usr/bin/env python3
"""
rich_header_full.py - byte-decode the DOS/Rich header of every PE,
extract every `@comp.id` tuple (ProductID, BuildNumber, Count).
"""

from __future__ import annotations

import os, struct, sys, time
from typing import Dict, List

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
OUT_MD = os.path.join(EACDIR, "RICH_HEADER_FULL.md")

# @comp.id ProductID map (partial, well-known values)
PRODUCT_ID_NAMES = {
    0x0000: "Unknown (Legacy)",
    0x0001: "Import (Linker 2.5)",
    0x0002: "Linker 5.10 (pre-VC5)",
    0x0004: "Cvtomf 7.00",
    0x0006: "Masm 6.14",
    0x000A: "Cvtomf 8.00",
    0x000F: "Masm 7.00",
    0x0019: "C 11.00 (pre-C9)",
    0x001C: "Masm 7.10",
    0x0036: "Linker 8.00",
    0x0038: "Linker 9.00 (VC2008)",
    0x003D: "Linker 10.00 (VC2010)",
    0x005D: "Linker 11.00 (VC2012)",
    0x0060: "MASM 11.00 (VC2012)",
    0x0083: "Linker 12.00 (VC2013)",
    0x009C: "LTCG 14.00",
    0x009D: "LTCG C 14.00",
    0x009E: "LTCG C++ 14.00",
    0x009F: "ASM 14.00",
    0x00AB: "Linker 14.00 (VC2015)",
    0x00B0: "Masm 14.00",
    0x00C9: "Linker 14.10 (VC2017)",
    0x00CA: "C 14.10",
    0x00CB: "C++ 14.10",
    0x00CC: "LTCG C 14.10",
    0x00CD: "LTCG C++ 14.10",
    0x00CE: "Masm 14.10",
    0x00CF: "Import 14.10",
    0x00DB: "LTCG 14.20",
    0x00DC: "Linker 14.20 (VC2019)",
    0x00DD: "C 14.20",
    0x00DE: "C++ 14.20",
    0x00DF: "LTCG C 14.20",
    0x00E0: "LTCG C++ 14.20",
    0x00E1: "Masm 14.20",
    0x00E2: "Import 14.20",
    0x00FF: "Linker 14.30 (VC2022)",
    0x0100: "C 14.30",
    0x0101: "C++ 14.30",
    0x0102: "LTCG C 14.30",
    0x0103: "LTCG C++ 14.30",
    0x0104: "Masm 14.30",
    0x0105: "Import 14.30",
}


def main() -> int:
    t0 = time.time()
    results = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        e_lfanew = struct.unpack_from("<I", raw, 0x3c)[0]
        # Look for 'Rich' marker between 0x80 and e_lfanew
        rich_pos = raw.find(b"Rich", 0x80, e_lfanew)
        info = {"has_rich": False}
        if rich_pos >= 0:
            # XOR key is 4 bytes after 'Rich'
            xor_key = struct.unpack_from("<I", raw, rich_pos + 4)[0]
            # Scan backward for 'DanS' (XOR-encoded 0x536E6144)
            rich_start = -1
            for scan in range(rich_pos - 4, 0x80 - 4, -4):
                v = struct.unpack_from("<I", raw, scan)[0] ^ xor_key
                if v == 0x536E6144:  # 'DanS'
                    rich_start = scan
                    break
            if rich_start > 0:
                # Entries start at rich_start + 16 (DanS + 3 padding dwords)
                # Each entry is 2 dwords: @comp.id | count
                entries = []
                pos = rich_start + 16
                while pos < rich_pos:
                    d1 = struct.unpack_from("<I", raw, pos)[0] ^ xor_key
                    d2 = struct.unpack_from("<I", raw, pos + 4)[0] ^ xor_key
                    pid = d1 >> 16
                    build = d1 & 0xFFFF
                    count = d2
                    entries.append((pid, build, count))
                    pos += 8
                info["has_rich"] = True
                info["xor_key"] = xor_key
                info["rich_start"] = rich_start
                info["rich_end"] = rich_pos + 8  # Includes 'Rich' + xor key
                info["entries"] = entries
                info["entry_count"] = len(entries)
        results[b] = info
        if info["has_rich"]:
            print(f"[rh] {b}: {info['entry_count']} @comp.id entries, xor key 0x{info['xor_key']:08x}", flush=True)
        else:
            print(f"[rh] {b}: no Rich header", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Rich Header Full Byte-Decode\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("| binary | present | entries | xor key | span |\n|---|:-:|---:|---|---|\n")
        for b in PE_PATHS:
            r = results[b]
            if not r["has_rich"]:
                fh.write(f"| {b} | - | - | - | - |\n")
            else:
                fh.write(f"| {b} | YES | {r['entry_count']} | `0x{r['xor_key']:08x}` | "
                         f"`0x{r['rich_start']:x}..0x{r['rich_end']:x}` |\n")
        fh.write("\n")

        for b in PE_PATHS:
            r = results[b]
            if not r["has_rich"]: continue
            fh.write(f"## {b} - {r['entry_count']} @comp.id tuples\n\n")
            fh.write("| # | ProductID | Build | Count | Decoded |\n|---:|---|---:|---:|---|\n")
            for i, (pid, build, count) in enumerate(r["entries"]):
                name = PRODUCT_ID_NAMES.get(pid, f"Unknown (0x{pid:04x})")
                fh.write(f"| {i} | `0x{pid:04x}` | {build} | {count} | {name} |\n")
            fh.write("\n")

    print(f"[rh] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
