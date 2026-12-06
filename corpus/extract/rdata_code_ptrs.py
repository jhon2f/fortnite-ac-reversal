#!/usr/bin/env python3
"""
rdata_code_ptrs.py — for every PE, scan `.rdata` (and other non-exec
sections) for 8-byte little-endian values that land inside an exec
section.  Each hit is a static function pointer / vtable entry /
callback-array entry.
"""

from __future__ import annotations

import os, struct, sys, time
from collections import Counter, defaultdict
from typing import Any, Dict, List
import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "RDATA_CODE_PTRS.md")
IMAGE_SCN_MEM_EXECUTE = 0x20000000


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Dict[str, Any]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        exec_ranges = []
        data_sections = []
        for s in pe.sections:
            va_s = base + s.VirtualAddress
            va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.Characteristics & IMAGE_SCN_MEM_EXECUTE:
                exec_ranges.append((va_s, va_e))
            else:
                data_sections.append((s.Name.rstrip(b"\x00").decode("ascii","ignore"),
                                       s.PointerToRawData,
                                       min(s.SizeOfRawData, len(raw) - s.PointerToRawData),
                                       va_s))
        def is_exec_va(va):
            for va_s, va_e in exec_ranges:
                if va_s <= va < va_e:
                    return True
            return False

        hits_by_section: Dict[str, List[Any]] = defaultdict(list)
        total = 0
        for sec_name, off, size, va_s in data_sections:
            if size < 8: continue
            for i in range(0, size - 7, 8):
                v = struct.unpack_from("<Q", raw, off + i)[0]
                if v >= 0x10000 and is_exec_va(v):
                    hits_by_section[sec_name].append({"ptr_va": va_s + i, "target_va": v})
                    total += 1
        per_bin[b] = {"total": total, "by_section": {k: v for k,v in hits_by_section.items()}}
        print(f"[rcp] {b}: {total:,} rdata->code pointers", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC `.rdata` → Code Pointer Byte-Scan\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every 8-byte little-endian value in each non-executable section "
                 "that points to an address inside an executable section = a "
                 "static function-pointer / vtable-entry / callback-array-entry.\n\n")
        fh.write("| binary | total rdata->code pointers |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {per_bin[b]['total']:,} |\n")
        fh.write("\n")
        for b in PE_PATHS:
            if not per_bin[b]["by_section"]: continue
            fh.write(f"## {b}\n\n")
            fh.write("| section | pointer count | sample ptrs (first 5) |\n|---|---:|---|\n")
            for sec, lst in per_bin[b]["by_section"].items():
                sample = "<br>".join(f"`0x{h['ptr_va']:x}` → `0x{h['target_va']:x}`" for h in lst[:5])
                fh.write(f"| `.{sec}` | {len(lst):,} | {sample} |\n")
            fh.write("\n")
    print(f"[rcp] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
