#!/usr/bin/env python3
"""
section_hashes.py — SHA-256 every section of every EAC PE.  Produces
byte-exact receipts so every file layout can be compared / audited /
re-verified independently.
"""

from __future__ import annotations

import hashlib
import os
import sys
import time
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
OUT_MD = os.path.join(EACDIR, "SECTION_HASHES.md")


def main() -> int:
    t0 = time.time()
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Section SHA-256 Hashes\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("SHA-256 of every file-raw-size section of every EAC PE.  "
                 "These are byte-exact receipts: anyone with the PE on disk "
                 "can independently recompute these and verify every byte of "
                 "this file inventory.\n\n")
        for binary, path in PE_PATHS.items():
            raw = open(path, "rb").read()
            whole = hashlib.sha256(raw).hexdigest()
            pe = pefile.PE(path, fast_load=True)
            base = pe.OPTIONAL_HEADER.ImageBase
            fh.write(f"## {binary}\n\n")
            fh.write(f"- Path: `{path}`\n")
            fh.write(f"- File size: {len(raw):,} bytes\n")
            fh.write(f"- Image base: `0x{base:x}`\n")
            fh.write(f"- **SHA-256 of entire file**: `{whole}`\n\n")
            fh.write("| section | VA start | raw off | raw size | virt size | exec | writable | SHA-256 |\n")
            fh.write("|---|---|---:|---:|---:|---|---|---|\n")
            IMAGE_SCN_MEM_EXECUTE = 0x20000000
            IMAGE_SCN_MEM_WRITE = 0x80000000
            for s in pe.sections:
                data = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
                h = hashlib.sha256(data).hexdigest()
                name = s.Name.rstrip(b"\x00").decode("ascii", "ignore") or "<anon>"
                ex = "yes" if (s.Characteristics & IMAGE_SCN_MEM_EXECUTE) else "no"
                wr = "yes" if (s.Characteristics & IMAGE_SCN_MEM_WRITE) else "no"
                fh.write(f"| `.{name}` | `0x{base + s.VirtualAddress:x}` | 0x{s.PointerToRawData:x} | "
                         f"{s.SizeOfRawData:,} | {s.Misc_VirtualSize:,} | {ex} | {wr} | `{h}` |\n")
            fh.write("\n")
            print(f"[hashes] {binary}: {len(pe.sections)} sections hashed", flush=True)
    print(f"[hashes] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
