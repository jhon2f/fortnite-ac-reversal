#!/usr/bin/env python3
"""
dos_stub.py — extract every PE's DOS stub.  Each linker writes its own
default stub + message; byte-exact dump cross-confirms the toolchain.
"""

from __future__ import annotations

import os
import struct
import sys
import time
from typing import Any, Dict, List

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
OUT_MD = os.path.join(EACDIR, "DOS_STUB.md")


def dump_stub(path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    if raw[:2] != b"MZ":
        return {"error": "no MZ"}
    # DWORD at 0x3C = offset to PE header
    pe_off = struct.unpack_from("<I", raw, 0x3C)[0]
    # Stub = bytes [0 .. pe_off), minus MZ header (first 0x40 bytes).
    stub = raw[:pe_off]
    stub_hex = stub.hex()
    # Extract ASCII strings in stub
    strings = []
    cur = b""
    for byte in stub[0x40:]:
        if 0x20 <= byte <= 0x7e:
            cur += bytes([byte])
        else:
            if len(cur) >= 5:
                strings.append(cur.decode("latin-1"))
            cur = b""
    if len(cur) >= 5:
        strings.append(cur.decode("latin-1"))
    return {
        "pe_header_offset": pe_off,
        "stub_size": pe_off,
        "stub_sha256_prefix": __import__("hashlib").sha256(stub).hexdigest()[:32],
        "stub_strings": strings,
        "stub_hex_first_128": stub_hex[:256],
    }


def main() -> int:
    t0 = time.time()
    results: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        r = dump_stub(p)
        r["binary"] = b
        results.append(r)
        print(f"[stub] {b}: stub_size={r.get('stub_size','?')}  "
              f"strings={len(r.get('stub_strings',[]))}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every PE's DOS Stub\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Each PE begins with a 16-bit DOS stub containing a short "
                 "DOS program that prints a message when the EXE is run under "
                 "DOS.  Different linkers write different stubs/messages — "
                 "byte-level toolchain fingerprint.\n\n")

        fh.write("## Summary\n\n")
        fh.write("| binary | stub_size | SHA-256 prefix | strings found |\n")
        fh.write("|---|---:|---|---|\n")
        for r in results:
            if "error" in r:
                continue
            s = ", ".join(repr(s)[:60] for s in r["stub_strings"][:2])
            fh.write(f"| {r['binary']} | {r['stub_size']} | `{r['stub_sha256_prefix']}` | {s} |\n")
        fh.write("\n")

        # Compare SHA-256 prefixes: if N PEs share a prefix, they share a stub.
        prefix_counts = {}
        for r in results:
            if "error" in r: continue
            prefix_counts.setdefault(r['stub_sha256_prefix'], []).append(r['binary'])
        fh.write("## Stub-SHA grouping (PEs sharing a byte-identical DOS stub)\n\n")
        fh.write("| SHA-256 prefix | PEs with this stub | distinct strings |\n")
        fh.write("|---|---|---|\n")
        for prefix, bins in prefix_counts.items():
            strs = next((r['stub_strings'] for r in results if r.get('stub_sha256_prefix') == prefix), [])
            strs_s = " · ".join(repr(s)[:40] for s in strs[:3])
            fh.write(f"| `{prefix}` | {', '.join(bins)} | {strs_s} |\n")
        fh.write("\n")

        for r in results:
            if "error" in r:
                continue
            fh.write(f"## {r['binary']}\n\n")
            fh.write(f"- PE header offset: `0x{r['pe_header_offset']:x}`\n")
            fh.write(f"- Stub size: {r['stub_size']} bytes\n")
            fh.write(f"- SHA-256 prefix: `{r['stub_sha256_prefix']}`\n")
            if r["stub_strings"]:
                fh.write(f"- Strings in stub:\n")
                for s in r["stub_strings"]:
                    fh.write(f"  - `{s}`\n")
            fh.write(f"\nFirst 128 bytes hex:\n\n```\n{r['stub_hex_first_128']}\n```\n\n")

    print(f"[stub] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
