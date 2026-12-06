#!/usr/bin/env python
# -*- coding: utf-8 -*-
# =============================================================================
# G002_extract_adll_from_dump.py
# -----------------------------------------------------------------------------
# Carve the EasyAntiCheat.packed.dll module region out of a full minidump
# (procdump -ma -r output) into a flat SizeOfImage-length buffer and compute
# its SHA256. Also emits a JSON manifest tying dump -> image -> section map.
#
# Usage:
#   python G002_extract_adll_from_dump.py \
#       --dump   adll_live_YYYYMMDD_HHMMSS.dmp \
#       --module EasyAntiCheat.packed.dll \
#       --out    adll_live_YYYYMMDD_HHMMSS.image.bin \
#       --manifest adll_live_YYYYMMDD_HHMMSS.manifest.json \
#       [--dmp-sha256 XX] [--procdump-sha256 YY] \
#       [--target-pid NN] [--target-name EXE] [--capture-stamp STAMP]
#
# Depends on:  minidump, pefile
#
# Verification strategy:
#   1. Parse the minidump, locate the module by basename substring match.
#   2. Build a flat buffer of module.size, initialised to 0x00.
#   3. For every memory64 segment overlapping [base, base+size), copy bytes
#      at the correct in-buffer offset. Gaps (unmapped pages — e.g. .data
#      pages never touched) stay zero.
#   4. Sanity-check the first 2 bytes == "MZ" and the PE header at e_lfanew
#      == "PE\0\0".
#   5. Enumerate section headers from the carved image itself (not from the
#      on-disk DLL) — if the live image has an added section (say, unpacked
#      by VMProtect at runtime) we want the manifest to reflect the live
#      layout.
#   6. Hash image bytes, write JSON manifest.
# =============================================================================

import argparse
import hashlib
import io
import json
import os
import struct
import sys
import time
from pathlib import Path


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(buf: bytes) -> str:
    return hashlib.sha256(buf).hexdigest()


def parse_pe_header(image: bytes):
    """
    Return (dict_of_optional_header_fields, list_of_section_dicts) parsed
    directly from the in-memory image. Pure struct walk — no pefile needed.
    Raises ValueError on malformed input.
    """
    if len(image) < 0x40:
        raise ValueError('image too small for DOS stub')
    if image[:2] != b'MZ':
        raise ValueError('MZ signature missing')
    e_lfanew = struct.unpack_from('<I', image, 0x3C)[0]
    if e_lfanew + 0x18 > len(image):
        raise ValueError('e_lfanew out of range')
    if image[e_lfanew:e_lfanew + 4] != b'PE\x00\x00':
        raise ValueError('PE signature missing')
    coff = e_lfanew + 4
    machine, n_sections, timedate, _p_sym, _n_sym, opt_hdr_size, _char = \
        struct.unpack_from('<HHIIIHH', image, coff)
    opt = coff + 20
    magic = struct.unpack_from('<H', image, opt)[0]
    is_pe32_plus = (magic == 0x20b)
    # PE32+: BaseOfCode offset 20, ImageBase at 24 (8 bytes),
    # SizeOfImage at 56, SizeOfHeaders at 60.
    if is_pe32_plus:
        image_base   = struct.unpack_from('<Q', image, opt + 24)[0]
        size_image   = struct.unpack_from('<I', image, opt + 56)[0]
        size_headers = struct.unpack_from('<I', image, opt + 60)[0]
        entry_rva    = struct.unpack_from('<I', image, opt + 16)[0]
    else:
        image_base   = struct.unpack_from('<I', image, opt + 28)[0]
        size_image   = struct.unpack_from('<I', image, opt + 56)[0]
        size_headers = struct.unpack_from('<I', image, opt + 60)[0]
        entry_rva    = struct.unpack_from('<I', image, opt + 16)[0]

    sect_table = opt + opt_hdr_size
    sections = []
    for i in range(n_sections):
        off = sect_table + i * 40
        name = image[off:off + 8].rstrip(b'\x00').decode('ascii', 'replace')
        vsz, va, rsz, rptr = struct.unpack_from('<IIII', image, off + 8)
        chars = struct.unpack_from('<I', image, off + 36)[0]
        sections.append({
            'name': name,
            'virtual_address': va,
            'virtual_size': vsz,
            'raw_size_in_file': rsz,
            'raw_ptr_in_file': rptr,
            'characteristics': chars,
        })
    return ({
        'machine': machine,
        'number_of_sections': n_sections,
        'timedate_stamp': timedate,
        'image_base': image_base,
        'size_of_image': size_image,
        'size_of_headers': size_headers,
        'entry_point_rva': entry_rva,
        'pe32_plus': is_pe32_plus,
    }, sections)


def carve_module(dump_path: str, module_substring: str):
    """
    Parse minidump, return (base_va, size, flat_bytes, mapped_mask_bytes,
    chosen_module_name).

    mapped_mask_bytes is a byte-array same length as flat_bytes:
        1 where the byte came from a real memory segment
        0 where the byte is a placeholder for an unmapped page
    """
    from minidump.minidumpfile import MinidumpFile  # imported lazily

    mf = MinidumpFile.parse(dump_path)
    reader = mf.get_reader()
    mod = reader.get_module_by_name(module_substring)
    if mod is None:
        # Try unloaded modules as a fallback.
        mod = reader.get_unloaded_by_name(module_substring)
    if mod is None:
        # Print every module to help the operator diagnose.
        avail = [os.path.basename(m.name) for m in reader.modules]
        raise RuntimeError(
            f'module containing "{module_substring}" not found in dump.\n'
            f'available modules ({len(avail)}): {avail[:40]}{" ..." if len(avail) > 40 else ""}'
        )

    base, size = mod.baseaddress, mod.size
    end = base + size
    image = bytearray(size)
    mapped = bytearray(size)  # all zero

    fh = reader.file_handle
    seg_count = 0
    bytes_mapped = 0
    for seg in reader.memory_segments:
        s = seg.start_virtual_address
        e = s + seg.size
        if e <= base or s >= end:
            continue
        ov_s = max(s, base)
        ov_e = min(e, end)
        n = ov_e - ov_s
        # Seek directly; MinidumpMemorySegment.read refuses cross-boundary.
        off_in_file = seg.start_file_address + (ov_s - s)
        pos = fh.tell()
        fh.seek(off_in_file, 0)
        chunk = fh.read(n)
        fh.seek(pos, 0)
        if len(chunk) != n:
            raise RuntimeError(f'short read at {hex(ov_s)}: wanted {n}, got {len(chunk)}')
        off_in_image = ov_s - base
        image[off_in_image:off_in_image + n] = chunk
        for i in range(off_in_image, off_in_image + n):
            mapped[i] = 1
        seg_count += 1
        bytes_mapped += n

    return {
        'module_name': str(mod.name),
        'base_va': base,
        'size': size,
        'timestamp': getattr(mod, 'timestamp', None),
        'checksum': getattr(mod, 'checksum', None),
        'image': bytes(image),
        'mapped_mask': bytes(mapped),
        'segments_overlapping': seg_count,
        'bytes_from_segments': bytes_mapped,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--dump',     required=True, help='path to procdump -ma -r output')
    ap.add_argument('--module',   required=True, help='module name substring (case-insensitive)')
    ap.add_argument('--out',      required=True, help='output flat image path (.image.bin)')
    ap.add_argument('--manifest', required=True, help='output JSON manifest')
    ap.add_argument('--dmp-sha256',      default=None)
    ap.add_argument('--procdump-sha256', default=None)
    ap.add_argument('--target-pid',      default=None, type=int)
    ap.add_argument('--target-name',     default=None)
    ap.add_argument('--capture-stamp',   default=None)
    args = ap.parse_args()

    if not Path(args.dump).is_file():
        print(f'[extract] dump not found: {args.dump}', file=sys.stderr)
        return 2

    t0 = time.time()
    carved = carve_module(args.dump, args.module)
    t_carve = time.time() - t0

    image = carved['image']
    # Sanity checks.
    header_info = None
    header_err  = None
    sections    = []
    try:
        header_info, sections = parse_pe_header(image)
    except Exception as e:
        header_err = str(e)

    # Mapped-mask stats.
    mm = carved['mapped_mask']
    total = len(mm)
    mapped_bytes = sum(mm)
    unmapped_bytes = total - mapped_bytes

    # Write flat image.
    with open(args.out, 'wb') as f:
        f.write(image)
    img_sha = sha256_bytes(image)

    # Mapped-mask sidecar (useful for the diff to ignore unmapped holes).
    mask_path = args.out + '.mask'
    with open(mask_path, 'wb') as f:
        f.write(mm)

    manifest = {
        'gap_id': 'G002',
        'tool': 'G002_extract_adll_from_dump.py',
        'generated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'capture_stamp': args.capture_stamp,
        'target': {
            'pid':  args.target_pid,
            'name': args.target_name,
        },
        'dump': {
            'path':   os.path.abspath(args.dump),
            'size':   os.path.getsize(args.dump),
            'sha256': args.dmp_sha256 or sha256_file(args.dump),
        },
        'procdump_sha256': args.procdump_sha256,
        'module': {
            'name_in_dump': carved['module_name'],
            'requested':    args.module,
            'base_va':      hex(carved['base_va']),
            'size':         carved['size'],
            'size_hex':     hex(carved['size']),
            'timestamp':    (hex(carved['timestamp']) if carved['timestamp'] is not None else None),
            'checksum':     (hex(carved['checksum'])  if carved['checksum']  is not None else None),
            'segments_overlapping': carved['segments_overlapping'],
            'bytes_from_segments':  carved['bytes_from_segments'],
            'bytes_mapped':         mapped_bytes,
            'bytes_unmapped':       unmapped_bytes,
            'coverage_ratio':       round(mapped_bytes / total, 6) if total else 0.0,
        },
        'image_bin': {
            'path':   os.path.abspath(args.out),
            'size':   len(image),
            'sha256': img_sha,
        },
        'image_mask': {
            'path':   os.path.abspath(mask_path),
            'size':   len(mm),
            'note':   '1 = byte came from a real memory segment; 0 = placeholder (unmapped)',
        },
        'pe_header': header_info or {'error': header_err},
        'sections':  sections,
        'timings_sec': {
            'carve': round(t_carve, 3),
        },
    }
    with open(args.manifest, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)

    # Human-readable summary on stdout.
    print(f'[extract] module      : {carved["module_name"]}')
    print(f'[extract] base_va     : {hex(carved["base_va"])}')
    print(f'[extract] size        : {carved["size"]} ({hex(carved["size"])})')
    print(f'[extract] mapped      : {mapped_bytes} / {total} '
          f'({100.0 * mapped_bytes / max(1, total):.2f}%)')
    print(f'[extract] image sha256: {img_sha}')
    print(f'[extract] pe magic    : MZ={image[:2]==b"MZ"} PE={header_info is not None}')
    if header_info:
        print(f'[extract] image_base  : {hex(header_info["image_base"])}')
        print(f'[extract] size_of_img : {hex(header_info["size_of_image"])}')
        print(f'[extract] entry_rva   : {hex(header_info["entry_point_rva"])}')
        print(f'[extract] sections    : {len(sections)}')
        for s in sections:
            print(f'[extract]   {s["name"]:10s} va={s["virtual_address"]:#010x} '
                  f'vsz={s["virtual_size"]:#010x} chars={s["characteristics"]:#010x}')
    elif header_err:
        print(f'[extract] pe parse err: {header_err}', file=sys.stderr)
    print(f'[extract] manifest    : {args.manifest}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
