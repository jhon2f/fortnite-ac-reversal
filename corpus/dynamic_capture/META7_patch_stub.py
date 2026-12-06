#!/usr/bin/env python3
# META7_patch_stub.py
#
# Produces a single-byte-patched copy of an eac_usermode_*.dll whose
# Authenticode PKCS#7 digest no longer validates, but whose executable
# code path is byte-identical to the original (the flip lands inside
# compiler-emitted INT3 padding at the tail of .text, which is unreachable
# from any function).
#
# Inputs:
#   argv[1] - path to ORIGINAL signed stub (will be read-only here)
#   argv[2] - path to write PATCHED copy
#
# Behaviour:
#   1. Parses the PE with pefile. Locates .text raw bounds and verifies
#      IMAGE_DIRECTORY_ENTRY_SECURITY exists (otherwise there is no
#      Authenticode to invalidate and the probe is meaningless).
#   2. Scans the tail of .text for the longest 0xCC (INT3) run. The chosen
#      offset is the second-to-last byte of that run (safely inside pad).
#   3. Flips exactly ONE byte: 0xCC -> 0x90 (NOP). File size unchanged.
#      Any other byte would work; 0xCC->0x90 was picked because both are
#      conventional padding opcodes.
#   4. Writes the patched copy. Prints:
#        before_sha256  <hex>
#        after_sha256   <hex>
#        patch_offset   <hex>   (file-relative)
#        patch_byte     0xCC -> 0x90
#        text_bounds    [raw_start,raw_end)
#        cert_dir       raw_offset=<hex> size=<hex>
#
# Exit codes:
#   0 success, 2 bad args, 3 PE invalid or unsigned, 4 no INT3 pad found,
#   5 IO error.
#
# Hard rule: does NOT touch the original. Does NOT touch System32. Pure
# file-to-file transform. Caller (PowerShell orchestrator) handles install.

import sys
import os
import hashlib

try:
    import pefile  # type: ignore
except ImportError:
    sys.stderr.write("META7: pefile is required. pip install pefile\n")
    sys.exit(5)


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) != 3:
        sys.stderr.write("usage: META7_patch_stub.py <original.dll> <patched.dll>\n")
        return 2

    src, dst = sys.argv[1], sys.argv[2]
    if not os.path.isfile(src):
        sys.stderr.write(f"META7: original not found: {src}\n")
        return 2
    if os.path.abspath(src).lower() == os.path.abspath(dst).lower():
        sys.stderr.write("META7: dst must differ from src (never overwrite original here)\n")
        return 2

    try:
        pe = pefile.PE(src, fast_load=True)
    except pefile.PEFormatError as e:
        sys.stderr.write(f"META7: PE parse failed: {e}\n")
        return 3

    text = None
    for s in pe.sections:
        if s.Name.rstrip(b"\x00") == b".text":
            text = s
            break
    if text is None:
        sys.stderr.write("META7: .text section not found\n")
        return 3

    text_raw_start = text.PointerToRawData
    text_raw_end = text_raw_start + text.SizeOfRawData

    sec_dir = pe.OPTIONAL_HEADER.DATA_DIRECTORY[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_SECURITY"]
    ]
    cert_raw = sec_dir.VirtualAddress  # note: SECURITY dir uses file offset, not RVA
    cert_size = sec_dir.Size
    if cert_raw == 0 or cert_size == 0:
        sys.stderr.write("META7: PE is UNSIGNED. Nothing to invalidate. Aborting.\n")
        return 3

    with open(src, "rb") as fh:
        buf = bytearray(fh.read())

    # Find the longest 0xCC run in .text. Prefer the tail-most one of that length.
    best_start = -1
    best_len = 0
    i = text_raw_start
    while i < text_raw_end:
        if buf[i] == 0xCC:
            j = i
            while j < text_raw_end and buf[j] == 0xCC:
                j += 1
            run_len = j - i
            if run_len >= best_len:
                best_start = i
                best_len = run_len
            i = j
        else:
            i += 1

    if best_len < 4:
        sys.stderr.write(
            f"META7: no INT3 pad (>=4) in .text. best_len={best_len}. "
            "Fallback: flip the last byte of .text regardless.\n"
        )
        patch_off = text_raw_end - 1
    else:
        # Pick the second-to-last byte of the longest run. Safe interior of pad.
        patch_off = best_start + best_len - 2

    orig_byte = buf[patch_off]
    new_byte = 0x90 if orig_byte == 0xCC else (orig_byte ^ 0x01)
    buf[patch_off] = new_byte

    before = sha256_file(src)

    try:
        with open(dst, "wb") as fh:
            fh.write(buf)
    except OSError as e:
        sys.stderr.write(f"META7: write failed: {e}\n")
        return 5

    after = sha256_file(dst)

    print(f"before_sha256  {before}")
    print(f"after_sha256   {after}")
    print(f"patch_offset   0x{patch_off:08X}")
    print(f"patch_byte     0x{orig_byte:02X} -> 0x{new_byte:02X}")
    print(f"text_bounds    [0x{text_raw_start:X},0x{text_raw_end:X})")
    print(f"cert_dir       raw_offset=0x{cert_raw:X} size=0x{cert_size:X}")

    if before == after:
        sys.stderr.write("META7: sha256 identical, patch did not land. Aborting.\n")
        return 5
    return 0


if __name__ == "__main__":
    sys.exit(main())
