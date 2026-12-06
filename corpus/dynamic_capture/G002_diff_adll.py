#!/usr/bin/env python
# -*- coding: utf-8 -*-
# =============================================================================
# G002_diff_adll.py
# -----------------------------------------------------------------------------
# Byte-level diff between the on-disk packed DLL and the live-carved image.
# Reports first N differing bytes with VA + RVA + file-offset + section name.
#
# Mapping model:
#   * Live image (--live)  : SizeOfImage-length buffer. Indexing is by RVA.
#   * On-disk DLL (--disk) : pefile loads it, we rebuild a virtual image by
#                            copying each section's raw bytes into its VA slot,
#                            and the PE headers into the first SizeOfHeaders
#                            bytes. The result is a SizeOfImage-length buffer
#                            addressable by RVA — directly comparable to
#                            --live, no section-offset arithmetic.
#   * A .mask sidecar next to --live (same path + ".mask", written by the
#     extractor) marks which live bytes are real vs placeholder-zero. We skip
#     unmapped-placeholder bytes to avoid flooding the diff with "zeros."
#
# Usage:
#   python G002_diff_adll.py \
#       --disk "C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll" \
#       --live  adll_live_YYYYMMDD_HHMMSS.image.bin \
#       --out   adll_live_YYYYMMDD_HHMMSS.diff.txt \
#       --max-report 256
# =============================================================================

import argparse
import os
import sys
from pathlib import Path


def build_disk_virtual_image(disk_path: str):
    """
    Rebuild the on-disk DLL as a SizeOfImage-length virtual image, addressable
    by RVA. Also return (image_base, size_of_image, sections).

    sections: list of (name, va, vsize, rsize, rptr, chars)
    """
    import pefile
    pe = pefile.PE(disk_path, fast_load=True)
    size_image   = pe.OPTIONAL_HEADER.SizeOfImage
    size_headers = pe.OPTIONAL_HEADER.SizeOfHeaders
    image_base   = pe.OPTIONAL_HEADER.ImageBase
    buf = bytearray(size_image)

    # Headers region [0, SizeOfHeaders).
    with open(disk_path, 'rb') as f:
        hdr = f.read(size_headers)
    buf[:len(hdr)] = hdr

    sections = []
    for s in pe.sections:
        name = s.Name.rstrip(b'\x00').decode('ascii', 'replace')
        va   = s.VirtualAddress
        vsz  = s.Misc_VirtualSize
        rsz  = s.SizeOfRawData
        rptr = s.PointerToRawData
        chars= s.Characteristics
        sections.append((name, va, vsz, rsz, rptr, chars))
        # Copy raw bytes into VA. Loader zero-fills tail up to vsize.
        copy_len = min(rsz, vsz, size_image - va)
        if copy_len > 0:
            raw = s.get_data()[:copy_len]
            buf[va:va + copy_len] = raw
    return bytes(buf), image_base, size_image, sections


def find_section_for_rva(sections, rva):
    for name, va, vsz, _rsz, _rptr, _c in sections:
        if va <= rva < va + max(vsz, 1):
            return name
    return '<header_or_gap>'


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--disk',       required=True, help='on-disk packed DLL path')
    ap.add_argument('--live',       required=True, help='live carved image (.image.bin)')
    ap.add_argument('--out',        required=True, help='diff report path (.diff.txt)')
    ap.add_argument('--mask',       default=None,
                    help='mapped-mask sidecar; default <live>.mask')
    ap.add_argument('--max-report', type=int, default=256,
                    help='max differing bytes to print inline (default 256)')
    ap.add_argument('--include-unmapped', action='store_true',
                    help='DO count live bytes that came from unmapped pages')
    args = ap.parse_args()

    for p in (args.disk, args.live):
        if not Path(p).is_file():
            print(f'[diff] missing: {p}', file=sys.stderr)
            return 2

    mask_path = args.mask or (args.live + '.mask')
    mask = None
    if os.path.isfile(mask_path):
        with open(mask_path, 'rb') as f:
            mask = f.read()

    with open(args.live, 'rb') as f:
        live = f.read()

    disk_virt, image_base, size_image, sections = build_disk_virtual_image(args.disk)

    n = min(len(live), len(disk_virt))
    # ------------------------- summary accounting ----------------------------
    differences = []           # list of (rva, disk_byte, live_byte, section)
    diff_by_section = {}
    total_compared = 0
    total_unmapped_skipped = 0

    # First-pass: bytewise sweep. We do a chunked scan: when a chunk is equal,
    # skip in O(len). When not equal, walk byte-by-byte within the chunk.
    CHUNK = 4096
    i = 0
    while i < n:
        end = min(i + CHUNK, n)
        if disk_virt[i:end] == live[i:end]:
            # All equal (mask doesn't matter — equal is equal).
            total_compared += (end - i)
            i = end
            continue
        # Byte-level walk through this differing chunk.
        for j in range(i, end):
            if mask is not None and not args.include_unmapped and j < len(mask) and mask[j] == 0:
                total_unmapped_skipped += 1
                continue
            total_compared += 1
            d = disk_virt[j]
            l = live[j]
            if d != l:
                sec = find_section_for_rva(sections, j)
                diff_by_section[sec] = diff_by_section.get(sec, 0) + 1
                if len(differences) < args.max_report:
                    differences.append((j, d, l, sec))
        i = end

    # Size mismatch — bytes past min(n) counted as differences (first 256 at most).
    size_delta_bytes = []
    if len(live) != len(disk_virt):
        longer = live if len(live) > len(disk_virt) else disk_virt
        src = 'live' if longer is live else 'disk'
        start = min(len(live), len(disk_virt))
        for j in range(start, min(len(longer), start + 64)):
            size_delta_bytes.append((j, src, longer[j]))

    # ------------------------- write report ---------------------------------
    out = []
    out.append('=== G002 live-vs-disk byte diff ===')
    out.append(f'disk          : {args.disk}')
    out.append(f'live          : {args.live}')
    out.append(f'mask          : {mask_path if mask is not None else "(not present — include_all_bytes)"}')
    out.append(f'image_base    : {hex(image_base)}')
    out.append(f'size_of_image : {hex(size_image)}')
    out.append(f'disk  len     : {len(disk_virt)}')
    out.append(f'live  len     : {len(live)}')
    out.append(f'mask  len     : {len(mask) if mask else 0}')
    out.append(f'bytes compared: {total_compared}')
    out.append(f'unmapped skip : {total_unmapped_skipped}')
    out.append(f'differences   : {sum(diff_by_section.values())}')
    out.append('')
    out.append('--- diff by section ---')
    if diff_by_section:
        for sec, cnt in sorted(diff_by_section.items(), key=lambda x: -x[1]):
            out.append(f'  {sec:20s} {cnt}')
    else:
        out.append('  (none)')
    out.append('')
    out.append(f'--- first {min(args.max_report, len(differences))} differing bytes ---')
    out.append('  RVA         VA               disk  live  section')
    for rva, d, l, sec in differences:
        va = image_base + rva
        out.append(f'  {rva:#010x}  {va:#018x}  {d:02x}    {l:02x}    {sec}')

    if size_delta_bytes:
        out.append('')
        out.append(f'--- size-mismatch tail bytes (first {len(size_delta_bytes)}) ---')
        for j, src, b in size_delta_bytes:
            out.append(f'  {src}@{j:#010x}  {b:02x}')

    report = '\n'.join(out) + '\n'
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write(report)

    # Console summary
    print(f'[diff] bytes compared : {total_compared}')
    print(f'[diff] unmapped skip  : {total_unmapped_skipped}')
    print(f'[diff] differences    : {sum(diff_by_section.values())}')
    for sec, cnt in sorted(diff_by_section.items(), key=lambda x: -x[1]):
        print(f'[diff]   {sec:20s} {cnt}')
    print(f'[diff] report         : {args.out}')
    return 0 if sum(diff_by_section.values()) == 0 and len(live) == len(disk_virt) else 1


if __name__ == '__main__':
    sys.exit(main())
