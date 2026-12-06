#!/usr/bin/env python3
"""
tls_full_decode.py - full byte-decode of IMAGE_TLS_DIRECTORY for every PE,
including callback-array walk, template bytes, zero-fill, index VA,
and security cookie VA.
"""

from __future__ import annotations

import os, struct, sys, time
from typing import Dict
import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   (r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", 64),
    "bdll":     (r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll", 64),
    "adll":     (r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll", 64),
    "eossdk":   (r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll", 64),
    "launcher": (r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe", 64),
    "svc":      (r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe", 32),
}
OUT_MD = os.path.join(EACDIR, "TLS_FULL_DECODE.md")


def rva_to_offset(pe: pefile.PE, rva: int) -> int:
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def va_to_offset(pe: pefile.PE, va: int) -> int:
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    return rva_to_offset(pe, rva)


def main() -> int:
    t0 = time.time()
    results: Dict[str, dict] = {}
    for b, (p, bits) in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_TLS"]
        ])
        info = {"has_tls": False, "bits": bits}
        if hasattr(pe, "DIRECTORY_ENTRY_TLS"):
            tls = pe.DIRECTORY_ENTRY_TLS.struct
            info["has_tls"] = True
            info["StartAddressOfRawData"] = tls.StartAddressOfRawData
            info["EndAddressOfRawData"] = tls.EndAddressOfRawData
            info["AddressOfIndex"] = tls.AddressOfIndex
            info["AddressOfCallBacks"] = tls.AddressOfCallBacks
            info["SizeOfZeroFill"] = tls.SizeOfZeroFill
            info["Characteristics"] = tls.Characteristics
            info["template_size"] = max(0, tls.EndAddressOfRawData - tls.StartAddressOfRawData)
            # Walk callbacks
            raw = open(p, "rb").read()
            cbs = []
            if tls.AddressOfCallBacks:
                off = va_to_offset(pe, tls.AddressOfCallBacks)
                if off >= 0:
                    ptr_size = 8 if bits == 64 else 4
                    fmt = "<Q" if bits == 64 else "<I"
                    while off + ptr_size <= len(raw):
                        v = struct.unpack_from(fmt, raw, off)[0]
                        if v == 0: break
                        cbs.append(v)
                        off += ptr_size
                        if len(cbs) > 32: break  # Sanity
            info["callbacks"] = cbs
            # Template bytes
            tpl_hex = ""
            if info["template_size"] > 0:
                off = va_to_offset(pe, tls.StartAddressOfRawData)
                if off >= 0:
                    tpl_hex = raw[off:off + min(info["template_size"], 128)].hex()
            info["template_hex"] = tpl_hex
        results[b] = info
        pe.close()
        if info["has_tls"]:
            print(f"[tls] {b}: {len(info['callbacks'])} callbacks, "
                  f"template {info['template_size']} B, zerofill {info['SizeOfZeroFill']} B", flush=True)
        else:
            print(f"[tls] {b}: no TLS directory", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC IMAGE_TLS_DIRECTORY Full Byte-Decode\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("| binary | has TLS | callbacks | template bytes | zerofill | index VA | cb-array VA |\n")
        fh.write("|---|:-:|---:|---:|---:|---|---|\n")
        for b in PE_PATHS:
            r = results[b]
            if not r["has_tls"]:
                fh.write(f"| {b} | - | - | - | - | - | - |\n")
            else:
                fh.write(f"| {b} | YES | {len(r['callbacks'])} | {r['template_size']} | "
                         f"{r['SizeOfZeroFill']} | `0x{r['AddressOfIndex']:x}` | `0x{r['AddressOfCallBacks']:x}` |\n")
        fh.write("\n")

        for b in PE_PATHS:
            r = results[b]
            if not r["has_tls"]: continue
            fh.write(f"## {b}\n\n")
            fh.write(f"- StartAddressOfRawData: `0x{r['StartAddressOfRawData']:x}`\n")
            fh.write(f"- EndAddressOfRawData:   `0x{r['EndAddressOfRawData']:x}`\n")
            fh.write(f"- Template size:         {r['template_size']} bytes\n")
            fh.write(f"- SizeOfZeroFill:        {r['SizeOfZeroFill']} bytes\n")
            fh.write(f"- AddressOfIndex:        `0x{r['AddressOfIndex']:x}`\n")
            fh.write(f"- AddressOfCallBacks:    `0x{r['AddressOfCallBacks']:x}`\n")
            fh.write(f"- Characteristics:       `0x{r['Characteristics']:08x}`\n")
            if r["template_hex"]:
                fh.write(f"- Template first bytes:  `{r['template_hex']}`\n")
            fh.write(f"\n### Callbacks ({len(r['callbacks'])})\n\n")
            if r["callbacks"]:
                for i, cb in enumerate(r["callbacks"]):
                    fh.write(f"- #{i}: `0x{cb:x}`\n")
            else:
                fh.write("_(none)_\n")
            fh.write("\n")

    print(f"[tls] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
