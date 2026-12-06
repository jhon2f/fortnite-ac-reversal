#!/usr/bin/env python3
"""
hresult_codes.py — byte-grep 4-byte LE HRESULT codes (0x80000000..0x8FFFFFFF)
in non-exec sections of every PE.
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
OUT_MD = os.path.join(EACDIR, "HRESULT_CODES.md")

HRESULT_NAMES = {
    0x80004001: "E_NOTIMPL",
    0x80004002: "E_NOINTERFACE",
    0x80004003: "E_POINTER",
    0x80004004: "E_ABORT",
    0x80004005: "E_FAIL",
    0x80070005: "E_ACCESSDENIED",
    0x80070006: "E_HANDLE",
    0x8007000E: "E_OUTOFMEMORY",
    0x80070057: "E_INVALIDARG",
    0x80070490: "E_NOT_FOUND",
    0x8007064D: "E_UNEXPECTED",
    0x800401E4: "MK_E_SYNTAX",
    0x8007007B: "ERROR_INVALID_NAME",
    0x80090016: "NTE_BAD_KEYSET",
    0x80090029: "NTE_FAIL",
    0x800B0003: "TRUST_E_SUBJECT_FORM_UNKNOWN",
    0x800B0100: "TRUST_E_NOSIGNATURE",
    0x800B0109: "CERT_E_UNTRUSTEDROOT",
    0x80112722: "FVE_E_OS_NOT_PROTECTED (BitLocker)",
    0x80286001: "NCRYPT_E_NOT_FOUND",
    0x80284001: "TBS_E_INTERNAL_ERROR",
}


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Counter] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        IMAGE_SCN_MEM_EXECUTE = 0x20000000
        counter: Counter = Counter()
        for s in pe.sections:
            if s.Characteristics & IMAGE_SCN_MEM_EXECUTE:
                continue
            raw_off = s.PointerToRawData
            size = min(s.SizeOfRawData, len(raw) - raw_off)
            if size < 4: continue
            for i in range(0, size - 3, 4):
                v = struct.unpack_from("<I", raw, raw_off + i)[0]
                if 0x80000000 <= v < 0x90000000:
                    counter[v] += 1
        per_bin[b] = counter
        print(f"[hr] {b}: {sum(counter.values()):,} HRESULT candidates ({len(counter)} distinct)", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC HRESULT / COM Error Code Byte-Scan\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("4-byte LE scan in non-exec sections for 0x80000000-0x8FFFFFFF HRESULT codes.\n\n")
        fh.write("| binary | total | distinct |\n|---|---:|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {sum(per_bin[b].values()):,} | {len(per_bin[b])} |\n")
        fh.write("\n")
        combined: Counter = Counter()
        for c in per_bin.values(): combined.update(c)
        fh.write("## Top-30 HRESULT values across EAC (annotated)\n\n")
        fh.write("| code | hits | known name |\n|---|---:|---|\n")
        for code, cnt in combined.most_common(30):
            name = HRESULT_NAMES.get(code, "")
            fh.write(f"| `0x{code:08x}` | {cnt} | {name} |\n")
        fh.write("\n")

    print(f"[hr] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
