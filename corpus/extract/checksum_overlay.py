#!/usr/bin/env python3
"""
checksum_overlay.py - validate PE CheckSum against bytes + scan for overlay
data (bytes after last section) + inter-section slack-space. Any discrepancy
or unaccounted bytes get surfaced.
"""

from __future__ import annotations

import os, struct, sys, time
from typing import Dict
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
OUT_MD = os.path.join(EACDIR, "CHECKSUM_OVERLAY.md")


def compute_checksum(raw: bytes, checksum_offset: int) -> int:
    """Microsoft PE CheckSum algorithm."""
    s = 0
    # Zero the checksum field for computation
    data = bytearray(raw)
    data[checksum_offset:checksum_offset+4] = b"\x00\x00\x00\x00"
    # Sum as 16-bit words
    size = len(data)
    pad = size % 2
    if pad: data.append(0)
    for i in range(0, len(data), 2):
        w = data[i] | (data[i+1] << 8)
        s = (s + w) & 0xFFFFFFFF
        s = ((s & 0xFFFF) + (s >> 16)) & 0xFFFFFFFF
    s = ((s & 0xFFFF) + (s >> 16)) & 0xFFFF
    return (s + size) & 0xFFFFFFFF


def main() -> int:
    t0 = time.time()
    results: Dict[str, dict] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        # Find CheckSum offset in OptionalHeader
        e_lfanew = struct.unpack_from("<I", raw, 0x3c)[0]
        # OptionalHeader starts at e_lfanew + 24; CheckSum is at offset 0x40 into OH
        checksum_off = e_lfanew + 24 + 0x40
        stored = pe.OPTIONAL_HEADER.CheckSum
        computed = compute_checksum(raw, checksum_off)

        # Last section end on disk
        last_raw_end = 0
        gaps = []
        prev_end = 0
        sections = sorted(pe.sections, key=lambda s: s.PointerToRawData)
        for s in sections:
            start = s.PointerToRawData
            end = start + s.SizeOfRawData
            if prev_end > 0 and start > prev_end:
                gap_size = start - prev_end
                if gap_size > 32:  # Ignore trivial alignment gaps
                    gaps.append((prev_end, start, gap_size))
            if end > last_raw_end: last_raw_end = end
            prev_end = max(prev_end, end)

        # Overlay = bytes after last section on disk
        file_size = len(raw)
        overlay_size = max(0, file_size - last_raw_end)
        overlay_hash = ""
        if overlay_size > 0:
            overlay = raw[last_raw_end:last_raw_end + min(overlay_size, 64)]
            overlay_hash = overlay.hex()

        results[b] = {
            "file_size": file_size,
            "last_raw_end": last_raw_end,
            "overlay_size": overlay_size,
            "overlay_head_hex": overlay_hash,
            "stored_checksum": stored,
            "computed_checksum": computed,
            "checksum_valid": stored == computed,
            "gaps": gaps,
        }
        pe.close()
        print(f"[cs] {b}: checksum {'MATCH' if stored==computed else 'MISMATCH'}, "
              f"overlay={overlay_size} B, {len(gaps)} notable section gaps", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC PE CheckSum Validation + Overlay / Slack-Space Scan\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-level validation of IMAGE_OPTIONAL_HEADER.CheckSum and "
                 "scan for bytes after the last section or gaps between sections.\n\n")

        fh.write("## Checksum validation\n\n")
        fh.write("| binary | stored | computed | match | file size | last section end | overlay |\n")
        fh.write("|---|---|---|:-:|---:|---:|---:|\n")
        for b in PE_PATHS:
            r = results[b]
            mark = "YES" if r["checksum_valid"] else "**NO**"
            fh.write(f"| {b} | `0x{r['stored_checksum']:x}` | `0x{r['computed_checksum']:x}` | "
                     f"{mark} | {r['file_size']:,} | {r['last_raw_end']:,} | {r['overlay_size']:,} |\n")
        fh.write("\n")

        fh.write("## Overlay data (bytes after last section)\n\n")
        for b in PE_PATHS:
            r = results[b]
            if r["overlay_size"] > 0:
                fh.write(f"### {b} - {r['overlay_size']:,} bytes overlay\n\n")
                fh.write(f"First 64 bytes: `{r['overlay_head_hex']}`\n\n")
            else:
                pass
        fh.write("\n")

        fh.write("## Inter-section gaps > 32 bytes\n\n")
        for b in PE_PATHS:
            r = results[b]
            if r["gaps"]:
                fh.write(f"### {b}\n\n")
                fh.write("| from | to | size |\n|---|---|---:|\n")
                for start, end, sz in r["gaps"]:
                    fh.write(f"| `0x{start:x}` | `0x{end:x}` | {sz:,} |\n")
                fh.write("\n")
        fh.write("\n")

    print(f"[cs] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
