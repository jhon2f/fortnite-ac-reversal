#!/usr/bin/env python3
"""
rich_header.py — extract every PE's Rich header.  The Rich header is a
Microsoft linker-written manifest of every compiler/tool version that
contributed to building the image.  LLVM lld-link typically omits it
entirely, which byte-confirms the LLD finding.
"""

from __future__ import annotations

import os
import struct
import sys
import time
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
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "RICH_HEADER.md")


# Known product IDs (not exhaustive; enough for common recognition).
PRODID_NAMES = {
    0x00: "Unknown",
    0x01: "Import0",
    0x02: "Linker510",
    0x03: "Cvtomf510",
    0x04: "Linker600",
    0x05: "Cvtomf600",
    0x06: "Cvtres500",
    0x07: "Utc11_Basic",
    0x08: "Utc11_C",
    0x09: "Utc12_Basic",
    0x0A: "Utc12_C",
    0x0B: "Utc12_CPP",
    0x0C: "AliasObj600",
    0x0D: "VisualBasic600",
    0x0E: "Masm613",
    0x0F: "Masm710",
    0x10: "Linker511",
    0x11: "Cvtomf511",
    0x12: "Masm614",
    0x13: "Linker512",
    0x14: "Cvtomf512",
    0x15: "Utc12_C_Std",
    0x16: "Utc12_CPP_Std",
    0x17: "Utc12_C_Book",
    0x18: "Utc12_CPP_Book",
    0x19: "Implib700",
    0x1A: "Cvtomf700",
    0x1B: "Utc13_Basic",
    0x1C: "Utc13_C",
    0x1D: "Utc13_CPP",
    0x1E: "Linker610",
    0x1F: "Cvtomf610",
    0x20: "Linker601",
    0x21: "Cvtomf601",
    0x22: "Utc12_1_Basic",
    0x23: "Utc12_1_C",
    0x24: "Utc12_1_CPP",
    0x25: "Linker620",
    0x26: "Cvtomf620",
    0x27: "AliasObj700",
    0x28: "Linker621",
    0x29: "Cvtomf621",
    0x2A: "Masm615",
    0x2B: "Utc13_LTCG_C",
    0x2C: "Utc13_LTCG_CPP",
    0x2D: "Masm620",
    0x2E: "ILAsm100",
    0x2F: "Utc12_2_Basic",
    0x30: "Utc12_2_C",
    0x31: "Utc12_2_CPP",
    0x32: "Utc12_2_C_Std",
    0x33: "Utc12_2_CPP_Std",
    0x34: "Utc12_2_C_Book",
    0x35: "Utc12_2_CPP_Book",
    0x36: "Implib622",
    0x37: "Cvtomf622",
    0x38: "Cvtres501",
    0x39: "Utc13_C_Std",
    0x3A: "Utc13_CPP_Std",
    0x3B: "Cvtpgd1300",
    0x3C: "Linker622",
    0x3D: "Linker700",
    0x3E: "Export622",
    0x3F: "Export700",
    0x40: "Masm700",
    0x41: "Utc13_POGO_I_C",
    0x42: "Utc13_POGO_I_CPP",
    0x43: "Utc13_POGO_O_C",
    0x44: "Utc13_POGO_O_CPP",
    0x45: "Cvtres700",
    0x46: "Cvtres710p",
    0x47: "Linker710p",
    0x48: "Cvtomf710p",
    0x49: "Export710p",
    0x4A: "Implib710p",
    0x4B: "Masm710p",
    0x4C: "Utc1310p_C",
    0x4D: "Utc1310p_CPP",
    0x4E: "Utc1310p_C_Std",
    0x4F: "Utc1310p_CPP_Std",
    0x50: "Utc1310p_LTCG_C",
    0x51: "Utc1310p_LTCG_CPP",
    0x52: "Utc1310p_POGO_I_C",
    0x53: "Utc1310p_POGO_I_CPP",
    0x54: "Utc1310p_POGO_O_C",
    0x55: "Utc1310p_POGO_O_CPP",
    0x56: "Linker624",
    0x57: "Cvtomf624",
    0x58: "Export624",
    0x59: "Implib624",
    0x5A: "Linker710",
    0x5B: "Cvtomf710",
    0x5C: "Export710",
    0x5D: "Implib710",
    0x5E: "Cvtres710",
    0x5F: "Utc1310_C",
    0x60: "Utc1310_CPP",
    0x61: "Utc1310_C_Std",
    0x62: "Utc1310_CPP_Std",
    0x63: "Utc1310_LTCG_C",
    0x64: "Utc1310_LTCG_CPP",
    0x65: "Utc1310_POGO_I_C",
    0x66: "Utc1310_POGO_I_CPP",
    0x67: "Utc1310_POGO_O_C",
    0x68: "Utc1310_POGO_O_CPP",
    0x69: "AliasObj710",
    0x6A: "AliasObj710p",
    0x6B: "Cvtpgd1310",
    0x6C: "Cvtpgd1310p",
    0x6D: "Utc1400_C",
    0x6E: "Utc1400_CPP",
    0x6F: "Utc1400_C_Std",
    0x70: "Utc1400_CPP_Std",
    0x71: "Utc1400_LTCG_C",
    0x72: "Utc1400_LTCG_CPP",
    0x73: "Utc1400_POGO_I_C",
    0x74: "Utc1400_POGO_I_CPP",
    0x75: "Utc1400_POGO_O_C",
    0x76: "Utc1400_POGO_O_CPP",
    0x77: "Cvtpgd1400",
    0x78: "Linker800",
    0x79: "Cvtomf800",
    0x7A: "Export800",
    0x7B: "Implib800",
    0x7C: "Cvtres800",
    0x7D: "Masm800",
    0x7E: "AliasObj800",
    0x7F: "PhoenixPrerelease",
    0x80: "Utc1400_CVTCIL_C",
    0x81: "Utc1400_CVTCIL_CPP",
    0x82: "Utc1400_LTCG_MSIL",
    0x83: "Utc1500_C",
    0x84: "Utc1500_CPP",
    0x85: "Utc1500_C_Std",
    0x86: "Utc1500_CPP_Std",
    0x87: "Utc1500_CVTCIL_C",
    0x88: "Utc1500_CVTCIL_CPP",
    0x89: "Utc1500_LTCG_C",
    0x8A: "Utc1500_LTCG_CPP",
    0x8B: "Utc1500_LTCG_MSIL",
    0x8C: "Utc1500_POGO_I_C",
    0x8D: "Utc1500_POGO_I_CPP",
    0x8E: "Utc1500_POGO_O_C",
    0x8F: "Utc1500_POGO_O_CPP",
    0x90: "Cvtpgd1500",
    0x91: "Linker900",
    0x92: "Export900",
    0x93: "Implib900",
    0x94: "Cvtres900",
    0x95: "Masm900",
    0x96: "AliasObj900",
    0x97: "Resource",
    0x98: "AliasObj1000",
    0x99: "Cvtpgd1600",
    0x9A: "Cvtres1000",
    0x9B: "Export1000",
    0x9C: "Implib1000",
    0x9D: "Linker1000",
    0x9E: "Masm1000",
    0x9F: "Phx1600_C",
    0xA0: "Phx1600_CPP",
    0xA1: "Phx1600_CVTCIL_C",
    0xA2: "Phx1600_CVTCIL_CPP",
    0xA3: "Phx1600_LTCG_C",
    0xA4: "Phx1600_LTCG_CPP",
    0xA5: "Phx1600_LTCG_MSIL",
    0xA6: "Phx1600_POGO_I_C",
    0xA7: "Phx1600_POGO_I_CPP",
    0xA8: "Phx1600_POGO_O_C",
    0xA9: "Phx1600_POGO_O_CPP",
    0xAA: "Utc1600_C",
    0xAB: "Utc1600_CPP",
    0xAC: "Utc1600_CVTCIL_C",
    0xAD: "Utc1600_CVTCIL_CPP",
    0xAE: "Utc1600_LTCG_C",
    0xAF: "Utc1600_LTCG_CPP",
    0xB0: "Utc1600_LTCG_MSIL",
    0xB1: "Utc1600_POGO_I_C",
    0xB2: "Utc1600_POGO_I_CPP",
    0xB3: "Utc1600_POGO_O_C",
    0xB4: "Utc1600_POGO_O_CPP",
    0xB5: "AliasObj1010",
    0xB6: "Cvtpgd1610",
    0xB7: "Cvtres1010",
    0xB8: "Export1010",
    0xB9: "Implib1010",
    0xBA: "Linker1010",
    0xBB: "Masm1010",
    0xBC: "Utc1700_C",
    0xBD: "Utc1700_CPP",
    0xBE: "Utc1700_CVTCIL_C",
    0xBF: "Utc1700_CVTCIL_CPP",
    0xC0: "Utc1700_LTCG_C",
    0xC1: "Utc1700_LTCG_CPP",
    0xC2: "Utc1700_LTCG_MSIL",
    0xC3: "Utc1700_POGO_I_C",
    0xC4: "Utc1700_POGO_I_CPP",
    0xC5: "Utc1700_POGO_O_C",
    0xC6: "Utc1700_POGO_O_CPP",
    0xC7: "AliasObj1100",
    0xC8: "Cvtpgd1700",
    0xC9: "Cvtres1100",
    0xCA: "Export1100",
    0xCB: "Implib1100",
    0xCC: "Linker1100",
    0xCD: "Masm1100",
    # modern ids
    0xFF: "Unknown-FF",
}


def extract_rich(path: str) -> Dict[str, Any]:
    """Locate Rich header manually: read DOS stub bytes 0x80 up to PE sig."""
    raw = open(path, "rb").read()
    # Find 'Rich' marker
    rich_pos = raw.find(b"Rich", 0x40, 0x400)
    if rich_pos < 0:
        return {"has_rich": False}
    # XOR key is the 4 bytes after 'Rich'
    xor_key = raw[rich_pos+4:rich_pos+8]
    # Walk backwards to find DanS (encrypted "DanS" that XORs to this key)
    # The Rich header is everything from 'DanS' (encrypted) to 'Rich'.
    # DanS encrypted = 'DanS' XOR xor_key
    dans_enc = bytes(b ^ k for b, k in zip(b"DanS", xor_key))
    dans_pos = raw.rfind(dans_enc, 0x40, rich_pos)
    if dans_pos < 0:
        return {"has_rich": False, "rich_pos": rich_pos}
    # Decode entries: pairs of u32 starting after DanS+16 (3 padding zeros)
    body = raw[dans_pos:rich_pos]
    # First 16 bytes = DanS + 3 zeros (all XOR'd)
    entries = []
    for i in range(16, len(body), 8):
        if i + 8 > len(body):
            break
        comp = struct.unpack_from("<II", body, i)
        decoded_a = comp[0] ^ struct.unpack("<I", xor_key)[0]
        decoded_b = comp[1] ^ struct.unpack("<I", xor_key)[0]
        prodid = (decoded_a >> 16) & 0xFFFF
        build  = decoded_a & 0xFFFF
        count  = decoded_b
        entries.append({"prodid": prodid, "build": build, "count": count,
                        "prodid_name": PRODID_NAMES.get(prodid, f"UNK_0x{prodid:x}")})
    return {"has_rich": True, "xor_key": xor_key.hex(), "entries": entries}


def main() -> int:
    t0 = time.time()
    reports = []
    for b, p in PE_PATHS.items():
        r = extract_rich(p)
        r["binary"] = b
        reports.append(r)
        print(f"[rich] {b}: has_rich={r.get('has_rich')}  entries={len(r.get('entries',[]))}", flush=True)
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Rich Header — every PE's compiler/linker fingerprint\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Microsoft's `link.exe` writes a Rich header in the DOS stub "
                 "of every PE listing every @comp.id a compiler/tool contributed.  "
                 "**LLVM's `lld-link` historically omits the Rich header entirely** — "
                 "so presence/absence byte-confirms the toolchain used.\n\n")
        fh.write("## Summary\n\n")
        fh.write("| binary | has Rich header | distinct product IDs | likely linker |\n")
        fh.write("|---|---|---:|---|\n")
        for r in reports:
            has = "✓" if r.get("has_rich") else "**✗ (LLD / packed / stripped)**"
            n = len(r.get("entries", []))
            if r.get("has_rich"):
                linker = "Microsoft link.exe (byte-verified via Rich)"
            else:
                linker = "**LLVM lld-link OR stripped** (no Rich header present)"
            fh.write(f"| {r['binary']} | {has} | {n} | {linker} |\n")
        fh.write("\n")
        for r in reports:
            fh.write(f"## {r['binary']}\n\n")
            if not r.get("has_rich"):
                fh.write("**No Rich header found** — consistent with LLVM lld-link output or stripped/packed PE.\n\n")
                continue
            fh.write(f"XOR key: `{r['xor_key']}`\n\n")
            fh.write("| prodid | name | build | count |\n")
            fh.write("|---:|---|---:|---:|\n")
            for e in r["entries"]:
                fh.write(f"| 0x{e['prodid']:x} | {e['prodid_name']} | {e['build']} | {e['count']} |\n")
            fh.write("\n")
    print(f"[rich] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
