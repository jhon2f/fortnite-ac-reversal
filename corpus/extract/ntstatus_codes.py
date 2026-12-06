#!/usr/bin/env python3
"""
ntstatus_codes.py — byte-scan every PE for 4-byte little-endian NTSTATUS
codes in the 0xC0000xxx range (common error codes).  Each hit = EAC
references that specific NT error code.
"""

from __future__ import annotations

import os, struct, sys, time
from collections import Counter
from typing import Any, Dict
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
OUT_MD = os.path.join(EACDIR, "NTSTATUS_CODES.md")

# Subset of common NTSTATUS codes
NTSTATUS_NAMES = {
    0xC0000001: "STATUS_UNSUCCESSFUL",
    0xC0000002: "STATUS_NOT_IMPLEMENTED",
    0xC0000005: "STATUS_ACCESS_VIOLATION",
    0xC0000008: "STATUS_INVALID_HANDLE",
    0xC000000D: "STATUS_INVALID_PARAMETER",
    0xC0000011: "STATUS_END_OF_FILE",
    0xC0000017: "STATUS_NO_MEMORY",
    0xC000001F: "STATUS_INVALID_CID",
    0xC0000022: "STATUS_ACCESS_DENIED",
    0xC000003A: "STATUS_OBJECT_PATH_NOT_FOUND",
    0xC000003B: "STATUS_OBJECT_PATH_SYNTAX_BAD",
    0xC000003C: "STATUS_DATA_OVERRUN",
    0xC0000043: "STATUS_SHARING_VIOLATION",
    0xC0000061: "STATUS_PRIVILEGE_NOT_HELD",
    0xC0000064: "STATUS_INVALID_PAGE_PROTECTION",
    0xC0000121: "STATUS_CANNOT_DELETE",
    0xC00000BB: "STATUS_NOT_SUPPORTED",
    0xC00000BE: "STATUS_BAD_NETWORK_PATH",
    0xC00000F0: "STATUS_FILE_INVALID",
    0xC00000FD: "STATUS_STACK_OVERFLOW",
    0xC0000120: "STATUS_CANCELLED",
    0xC0000135: "STATUS_DLL_NOT_FOUND",
    0xC0000142: "STATUS_DLL_INIT_FAILED",
    0xC0000225: "STATUS_NOT_FOUND",
    0xC000028A: "STATUS_INVALID_IMAGE_HASH",
    0xC000028B: "STATUS_INVALID_IMAGE_WIN_32",
    0xC000028D: "STATUS_SIGNATURE_MISMATCH",
    0xC00002BF: "STATUS_INVALID_SIGNATURE",
    0xC00002C8: "STATUS_UNFINISHED_CONTEXT_DELETED",
    0xC0000350: "STATUS_PORT_CLOSED",
    0xC0000355: "STATUS_BAD_IMPERSONATION_LEVEL",
    0xC0000428: "STATUS_INVALID_IMAGE_HASH",
    0xC00005AF: "STATUS_WRONG_INHERITANCE_ACL",
    0xC0000602: "STATUS_HASH_NOT_PRESENT",
    0xC0000603: "STATUS_HASH_NOT_SUPPORTED",
    0xC0000604: "STATUS_UNDEFINED_SCOPE",
    0xC0000605: "STATUS_INVALID_CAP",
    0xC0000A3C: "STATUS_INTEGRITY_FAILED",
    0xC0000A40: "STATUS_HYPERVISOR_FEATURE_UNAVAILABLE",
    0xC01A001D: "STATUS_LOG_METADATA_CORRUPT",
    # FAST_FAIL codes (used by int 0x29)
    0x00000001: "FAST_FAIL_LEGACY_GS_VIOLATION",
    0x00000002: "FAST_FAIL_VTGUARD_CHECK_FAILURE",
    0x00000003: "FAST_FAIL_STACK_COOKIE_CHECK_FAILURE",
    0x00000005: "FAST_FAIL_CORRUPT_LIST_ENTRY",
    0x00000007: "FAST_FAIL_INVALID_FIBER_SWITCH",
    0x00000008: "FAST_FAIL_INVALID_SET_OF_CONTEXT",
    0x00000009: "FAST_FAIL_INVALID_REFERENCE_COUNT",
    0x0000000D: "FAST_FAIL_UNSAFE_REGISTRY_ACCESS",
    0x0000000E: "FAST_FAIL_GUARD_ICALL_CHECK_FAILURE",
}


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Counter] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        # Look for 4-byte little-endian NTSTATUS codes in the 0xC0000000..0xC0004FFF range
        # Only scan non-executable sections (where data constants usually live).
        pe = pefile.PE(p, fast_load=True)
        IMAGE_SCN_MEM_EXECUTE = 0x20000000
        counter: Counter = Counter()
        for s in pe.sections:
            raw_off = s.PointerToRawData
            size = min(s.SizeOfRawData, len(raw) - raw_off)
            if size <= 0: continue
            # Scan 4-byte aligned
            for i in range(0, size - 3, 4):
                v = struct.unpack_from("<I", raw, raw_off + i)[0]
                # NTSTATUS: 0xC0000xxx range is most common for errors
                if 0xC0000000 <= v < 0xC0010000:
                    counter[v] += 1
        per_bin[b] = counter
        print(f"[nts] {b}: {sum(counter.values()):,} NTSTATUS hits, {len(counter)} distinct", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC NTSTATUS Code References\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("4-byte little-endian scan of every PE for NTSTATUS codes in the "
                 "0xC0000000–0xC0010000 range (common error codes).  Counted at "
                 "aligned offsets only; some hits will be coincidental 4-byte data.\n\n")

        fh.write("## Totals\n\n")
        fh.write("| binary | total NTSTATUS hits | distinct codes |\n|---|---:|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {sum(per_bin[b].values()):,} | {len(per_bin[b])} |\n")
        fh.write("\n")

        # Union of codes referenced
        all_codes: Counter = Counter()
        for c in per_bin.values(): all_codes.update(c)

        fh.write("## Top-30 most-referenced NTSTATUS codes across EAC (with annotation)\n\n")
        fh.write("| code | total hits | known name |\n|---|---:|---|\n")
        for code, cnt in all_codes.most_common(30):
            name = NTSTATUS_NAMES.get(code, "")
            fh.write(f"| `0x{code:08x}` | {cnt} | {name} |\n")
        fh.write("\n")

        # Integrity / signature / hash status codes specifically
        INTEGRITY_CODES = {0xC000028A, 0xC000028D, 0xC00002BF, 0xC0000428,
                           0xC0000602, 0xC0000603, 0xC0000A3C, 0xC0000A40,
                           0xC000028B}
        fh.write("## Integrity / signature / hash NTSTATUS hits\n\n")
        fh.write("| binary | STATUS_INVALID_IMAGE_HASH (0xC000028A) | STATUS_SIGNATURE_MISMATCH (0xC000028D) | STATUS_INVALID_SIGNATURE (0xC00002BF) | STATUS_HASH_NOT_PRESENT (0xC0000602) | STATUS_INTEGRITY_FAILED (0xC0000A3C) | STATUS_INVALID_IMAGE_HASH (0xC0000428) |\n")
        fh.write("|---|---:|---:|---:|---:|---:|---:|\n")
        for b in PE_PATHS:
            c = per_bin[b]
            fh.write(f"| {b} | "
                     f"{c.get(0xC000028A,0)} | "
                     f"{c.get(0xC000028D,0)} | "
                     f"{c.get(0xC00002BF,0)} | "
                     f"{c.get(0xC0000602,0)} | "
                     f"{c.get(0xC0000A3C,0)} | "
                     f"{c.get(0xC0000428,0)} |\n")
        fh.write("\n")
    print(f"[nts] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
