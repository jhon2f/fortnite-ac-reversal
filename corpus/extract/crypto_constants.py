#!/usr/bin/env python3
"""
crypto_constants.py — byte-grep every EAC PE for every well-known crypto
constant sequence.  No searching of literature, no AI inference: just
raw-byte needle matching on the on-disk files.

Each constant is defined by its first N bytes as little-endian.  Any hit
locates a crypto primitive EAC embeds.

Output: CRYPTO_CONSTANTS.md
"""

from __future__ import annotations

import os
import struct
import sys
import time
from typing import Any, Dict, List, Tuple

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
OUT_MD = os.path.join(EACDIR, "CRYPTO_CONSTANTS.md")


def _le32(*vals):
    return b"".join(struct.pack("<I", v) for v in vals)


def _le64(*vals):
    return b"".join(struct.pack("<Q", v) for v in vals)


# Each entry: (name, needle_bytes, note).  Needle is 16 or more bytes of
# the constant table so false-positive risk is near zero.
CONSTANTS: List[Tuple[str, bytes, str]] = [
    # SHA-256: K[0..7] = 0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5,
    #                     0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5
    ("SHA-256 K[0..7]",
     _le32(0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5),
     "FIPS 180-4; proves SHA-256 implementation present"),

    # SHA-256 initial hash H[0..7] = 0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
    #                                 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
    ("SHA-256 initial H[0..7]",
     _le32(0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19),
     "FIPS 180-4; may appear as a const or built on stack"),

    # SHA-512 K[0..3] first 64-bit values:
    ("SHA-512 K[0..3]",
     _le64(0x428a2f98d728ae22, 0x7137449123ef65cd, 0xb5c0fbcfec4d3b2f, 0xe9b5dba58189dbbc),
     "SHA-512 round constants"),

    # SHA-1 initial H[0..4]
    ("SHA-1 initial H[0..4]",
     _le32(0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476, 0xc3d2e1f0),
     "SHA-1 — also used by MD4/MD5 variants"),

    # MD5 constants (Round 1 T values start with 0xd76aa478)
    ("MD5 T[0..3]",
     _le32(0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee),
     "MD5 round-1 precomputed table"),

    # AES S-box first 16 bytes: 63 7c 77 7b f2 6b 6f c5 30 01 67 2b fe d7 ab 76
    ("AES S-box (first 16 bytes)",
     bytes.fromhex("637c777bf26b6fc53001672b"),   # first 12 are strongly unique
     "AES-128/192/256 forward S-box"),

    # AES inverse S-box first 16 bytes: 52 09 6a d5 30 36 a5 38 bf 40 a3 9e 81 f3 d7 fb
    ("AES inv S-box (first 16 bytes)",
     bytes.fromhex("52096ad53036a538bf40a39e"),
     "AES inverse S-box"),

    # xxHash64 prime constants
    ("xxHash64 PRIME1",
     _le64(0x9E3779B185EBCA87),
     "xxHash64 PRIME1 (0x9e3779b185ebca87); most common"),
    ("xxHash64 PRIME2",
     _le64(0xC2B2AE3D27D4EB4F),
     "xxHash64 PRIME2"),
    ("xxHash64 PRIME3",
     _le64(0x165667B19E3779F9),
     "xxHash64 PRIME3"),

    # xxHash32 primes
    ("xxHash32 PRIME1",
     _le32(0x9E3779B1),
     "xxHash32 PRIME1 (0x9e3779b1)"),

    # MurmurHash3 x64 c1/c2 (as 8-byte cost):
    ("MurmurHash3 x64 c1",
     _le64(0x87C37B91114253D5),
     "MurmurHash3 128-bit x64 mixing constant c1"),
    ("MurmurHash3 x64 c2",
     _le64(0x4CF5AD432745937F),
     "MurmurHash3 128-bit x64 mixing constant c2"),
    # MurmurHash3 fmix64 constants
    ("MurmurHash3 fmix64 M1",
     _le64(0xFF51AFD7ED558CCD),
     "fmix64 first magic (0xff51afd7ed558ccd)"),
    ("MurmurHash3 fmix64 M2",
     _le64(0xC4CEB9FE1A85EC53),
     "fmix64 second magic (0xc4ceb9fe1a85ec53)"),

    # CRC32 polynomial table[0..3] (standard 0xedb88320 reflected polynomial)
    ("CRC32 reflected table[0..3]",
     _le32(0x00000000, 0x77073096, 0xee0e612c, 0x990951ba),
     "zlib / PNG CRC32 reflected polynomial table"),

    # ChaCha20 / Salsa20 "expand 32-byte k" constant
    ("ChaCha20 'expand 32-byte k'",
     b"expand 32-byte k",
     "ChaCha20/Salsa20 state initializer"),

    # Curve25519 base point 9
    ("Curve25519 base point (first 8 bytes)",
     bytes.fromhex("0900000000000000"),
     "Curve25519 base scalar 9 — weak needle, high false-positive"),

    # Ed25519 L (order of base point) prefix
    ("Ed25519 L prefix",
     bytes.fromhex("edd3f55c1a631258d69cf7a2def9de14"),
     "Ed25519 group order first 16 bytes"),

    # Zlib RFC1951 static code length prefix (90 bytes)
    ("Zlib static codes prefix",
     bytes.fromhex("0000000001000000010000000200000003000000030000000400000004000000"),
     "zlib fixed Huffman table seed — weak, often data"),

    # Polynomial 0xC96C5795D7870F42 (CRC-64 ISO)
    ("CRC-64 ISO polynomial",
     _le64(0xC96C5795D7870F42),
     "CRC-64 ISO/ECMA"),

    # SipHash k0/k1 placeholder is runtime; no fixed table — skip.

    # Noise XX protocol name
    ("Noise XX protocol name",
     b"Noise_XX_25519",
     "Noise protocol handshake"),

    # NIST P-256 base point x coordinate first 16 bytes (standard)
    ("NIST P-256 Gx first 16 bytes",
     bytes.fromhex("6b17d1f2e12c4247f8bce6e563a440f2"),
     "secp256r1 base point X"),
]


def main() -> int:
    t0 = time.time()
    results: List[Dict[str, Any]] = []
    for binary, path in PE_PATHS.items():
        raw = open(path, "rb").read()
        pe = pefile.PE(path, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        sec_map = []
        for s in pe.sections:
            va_s = base + s.VirtualAddress
            size = max(s.Misc_VirtualSize, s.SizeOfRawData)
            sec_map.append((s.PointerToRawData, s.PointerToRawData + size, va_s,
                             s.Name.rstrip(b"\x00").decode("ascii","ignore")))
        def off_to_va(off: int) -> Tuple[int, str]:
            for raw_s, raw_e, va_s, name in sec_map:
                if raw_s <= off < raw_e:
                    return va_s + (off - raw_s), name
            return 0, "?"
        for name, needle, note in CONSTANTS:
            hits = []
            start = 0
            while True:
                pos = raw.find(needle, start)
                if pos < 0:
                    break
                va, section = off_to_va(pos)
                hits.append({"offset": pos, "va": va, "section": section})
                start = pos + 1
            if hits:
                results.append({
                    "binary": binary, "constant": name,
                    "needle_hex": needle.hex(), "note": note, "hits": hits,
                })
        print(f"[crypto] {binary}: scanned", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Crypto Constants — byte-grep across every PE\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep of every well-known crypto constant across every "
                 "EAC PE.  Each row is a raw-byte match of a known pattern "
                 "in an on-disk binary.  No interpretation, no inference — "
                 "just needle-matching.\n\n")
        # Group by constant
        from collections import defaultdict
        by_const: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for r in results:
            for h in r["hits"]:
                by_const[r["constant"]].append(dict(h, binary=r["binary"], note=r["note"]))
        fh.write("## Summary\n\n")
        fh.write("| constant | total hits | binaries with hits | note |\n")
        fh.write("|---|---:|---|---|\n")
        for const, items in sorted(by_const.items(), key=lambda kv: -len(kv[1])):
            bins = sorted({h['binary'] for h in items})
            fh.write(f"| `{const}` | {len(items)} | {', '.join(bins)} | {items[0]['note']} |\n")
        fh.write("\n## Per-constant hits\n\n")
        for const, items in sorted(by_const.items(), key=lambda kv: -len(kv[1])):
            fh.write(f"### `{const}` ({len(items)} hits)\n\n")
            fh.write("| binary | file offset | VA | section |\n|---|---|---|---|\n")
            for h in items[:50]:
                fh.write(f"| {h['binary']} | `0x{h['offset']:x}` | `0x{h['va']:x}` | `.{h['section']}` |\n")
            if len(items) > 50:
                fh.write(f"\n_(…+{len(items)-50} more)_\n")
            fh.write("\n")
        if not by_const:
            fh.write("## No crypto constants found in any PE\n\n"
                     "Byte-grep returned zero hits across every needle.  This "
                     "suggests EAC either (a) uses only crypto implementations "
                     "whose tables are VMP-encrypted or runtime-generated, or "
                     "(b) relies on OS-provided CryptoAPI / bcrypt for all "
                     "crypto work.\n")

    print(f"[crypto] wrote {OUT_MD} ({time.time()-t0:.1f}s)  — {len(results)} (binary, const) hits", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
