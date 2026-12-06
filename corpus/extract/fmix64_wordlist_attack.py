#!/usr/bin/env python3
"""
fmix64_wordlist_attack.py - preimage attack on EAC driver's 1,490 fmix64
hashes using 23,234 local Windows kernel symbols as the wordlist.

Tests multiple plausible name-to-input encodings since the exact
name->k->fmix64(k) scheme isn't byte-verified yet. Any hit in ANY encoding
tells us WHICH scheme EAC uses.
"""
from __future__ import annotations
import os, sys, time, struct
from collections import defaultdict

EACDIR = r"C:\Users\user\Downloads\eac"
HASHES_TXT = os.path.join(EACDIR, "fmix64_hashes.txt")
NAMES_TXT = os.path.join(EACDIR, "windows_kernel_symbols.txt")
OUT_MD = os.path.join(EACDIR, "FMIX64_WORDLIST_ATTACK.md")

M1 = 0xff51afd7ed558ccd
M2 = 0xc4ceb9fe1a85ec53
MASK = (1 << 64) - 1


def fmix64_full(k: int) -> int:
    """Canonical MurmurHash3 fmix64: xor-shift-mul-xor-shift-mul-xor-shift."""
    k &= MASK
    k ^= k >> 33
    k = (k * M1) & MASK
    k ^= k >> 33
    k = (k * M2) & MASK
    k ^= k >> 33
    return k


def fmix64_half(k: int) -> int:
    """§71 byte-verified variant — only M1 (M2 absent in driver)."""
    k &= MASK
    k ^= k >> 33
    k = (k * M1) & MASK
    k ^= k >> 33
    return k


def murmurhash3_x64_128(data: bytes, seed: int = 0) -> tuple[int, int]:
    """Canonical MurmurHash3 x64 128-bit. Returns (h1, h2)."""
    C1 = 0x87c37b91114253d5
    C2 = 0x4cf5ad432745937f
    h1, h2 = seed & MASK, seed & MASK
    nblocks = len(data) // 16
    for i in range(nblocks):
        k1 = struct.unpack_from("<Q", data, i*16)[0]
        k2 = struct.unpack_from("<Q", data, i*16+8)[0]
        k1 = (k1 * C1) & MASK
        k1 = ((k1 << 31) | (k1 >> 33)) & MASK
        k1 = (k1 * C2) & MASK
        h1 ^= k1
        h1 = ((h1 << 27) | (h1 >> 37)) & MASK
        h1 = (h1 + h2) & MASK
        h1 = (h1 * 5 + 0x52dce729) & MASK
        k2 = (k2 * C2) & MASK
        k2 = ((k2 << 33) | (k2 >> 31)) & MASK
        k2 = (k2 * C1) & MASK
        h2 ^= k2
        h2 = ((h2 << 31) | (h2 >> 33)) & MASK
        h2 = (h2 + h1) & MASK
        h2 = (h2 * 5 + 0x38495ab5) & MASK
    tail_start = nblocks * 16
    tail = data[tail_start:]
    k1, k2 = 0, 0
    tail_len = len(tail)
    if tail_len >= 15: k2 ^= tail[14] << 48
    if tail_len >= 14: k2 ^= tail[13] << 40
    if tail_len >= 13: k2 ^= tail[12] << 32
    if tail_len >= 12: k2 ^= tail[11] << 24
    if tail_len >= 11: k2 ^= tail[10] << 16
    if tail_len >= 10: k2 ^= tail[9] << 8
    if tail_len >= 9:
        k2 ^= tail[8]
        k2 = (k2 * C2) & MASK
        k2 = ((k2 << 33) | (k2 >> 31)) & MASK
        k2 = (k2 * C1) & MASK
        h2 ^= k2
    if tail_len >= 8: k1 ^= tail[7] << 56
    if tail_len >= 7: k1 ^= tail[6] << 48
    if tail_len >= 6: k1 ^= tail[5] << 40
    if tail_len >= 5: k1 ^= tail[4] << 32
    if tail_len >= 4: k1 ^= tail[3] << 24
    if tail_len >= 3: k1 ^= tail[2] << 16
    if tail_len >= 2: k1 ^= tail[1] << 8
    if tail_len >= 1:
        k1 ^= tail[0]
        k1 = (k1 * C1) & MASK
        k1 = ((k1 << 31) | (k1 >> 33)) & MASK
        k1 = (k1 * C2) & MASK
        h1 ^= k1
    h1 ^= len(data)
    h2 ^= len(data)
    h1 = (h1 + h2) & MASK
    h2 = (h2 + h1) & MASK
    h1 = fmix64_full(h1)
    h2 = fmix64_full(h2)
    h1 = (h1 + h2) & MASK
    h2 = (h2 + h1) & MASK
    return h1, h2


def enc_first8(name: str) -> int:
    """First 8 ASCII bytes right-padded with 0."""
    b = name.encode("ascii", "ignore")
    b = (b + b"\x00" * 8)[:8]
    return struct.unpack("<Q", b)[0]


def enc_first8_null(name: str) -> int:
    """Name + null terminator, then first 8 bytes."""
    b = (name + "\x00").encode("ascii", "ignore")
    b = (b + b"\x00" * 8)[:8]
    return struct.unpack("<Q", b)[0]


def enc_strhash_additive(name: str) -> int:
    """Simple additive hash: sum of (byte * 31^i) mod 2^64."""
    h = 0
    for ch in name.encode("ascii", "ignore"):
        h = (h * 31 + ch) & MASK
    return h


def enc_strhash_fnv(name: str) -> int:
    """FNV-1a 64-bit."""
    h = 0xcbf29ce484222325
    for ch in name.encode("ascii", "ignore"):
        h = ((h ^ ch) * 0x100000001b3) & MASK
    return h


def main() -> int:
    t0 = time.time()
    with open(HASHES_TXT) as fh:
        targets = {int(line.strip(), 16) for line in fh if line.strip()}
    # Remove the M1 self-constant - that's always loaded for the mix, not a name hash
    targets.discard(M1)
    targets.discard(0x0000ffffffffffff)  # degenerate pattern
    print(f"targets: {len(targets)} unique hash values to find preimages for")

    with open(NAMES_TXT) as fh:
        names = [line.strip() for line in fh if line.strip()]
    print(f"wordlist: {len(names)} candidate symbol names")

    schemes = {
        # (name, pre-transform, post-fmix function)
        "first8 -> fmix64_half":       (enc_first8, fmix64_half),
        "first8 -> fmix64_full":       (enc_first8, fmix64_full),
        "first8_null -> fmix64_half":  (enc_first8_null, fmix64_half),
        "first8_null -> fmix64_full":  (enc_first8_null, fmix64_full),
        "strhash_mul31 -> fmix64_half":(enc_strhash_additive, fmix64_half),
        "strhash_mul31 -> fmix64_full":(enc_strhash_additive, fmix64_full),
        "fnv1a64 -> fmix64_half":      (enc_strhash_fnv, fmix64_half),
        "fnv1a64 -> fmix64_full":      (enc_strhash_fnv, fmix64_full),
        "fnv1a64 identity":            (enc_strhash_fnv, lambda k: k),
        "strhash_mul31 identity":      (enc_strhash_additive, lambda k: k),
        "murmur3_x64_128 h1":          (lambda n: murmurhash3_x64_128(n.encode("ascii","ignore"))[0], lambda k: k),
        "murmur3_x64_128 h2":          (lambda n: murmurhash3_x64_128(n.encode("ascii","ignore"))[1], lambda k: k),
        "murmur3_x64_128 h1 null":     (lambda n: murmurhash3_x64_128((n+"\x00").encode("ascii","ignore"))[0], lambda k: k),
    }

    results = defaultdict(list)
    for scheme_name, (pre_fn, post_fn) in schemes.items():
        for nm in names:
            try:
                k = pre_fn(nm)
                h = post_fn(k)
                if h in targets:
                    results[scheme_name].append((nm, h))
            except Exception:
                pass
        print(f"  {scheme_name}: {len(results[scheme_name])} hits ({time.time()-t0:.1f}s elapsed)", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC fmix64 Preimage Wordlist Attack\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write(f"- Targets: {len(targets)} unique fmix64 hash values from driver\n")
        fh.write(f"- Wordlist: {len(names)} Windows kernel symbol names\n")
        fh.write(f"- Encoding schemes tested: {len(schemes)}\n\n")
        fh.write("## Summary per scheme\n\n")
        fh.write("| scheme | hits |\n|---|---:|\n")
        for sn, hits in results.items():
            fh.write(f"| `{sn}` | {len(hits)} |\n")
        fh.write("\n")

        total_unique_names = set()
        for hits in results.values():
            total_unique_names.update(nm for nm, _ in hits)
        fh.write(f"**Total unique symbol names resolved**: {len(total_unique_names)}\n\n")

        for sn, hits in results.items():
            if not hits: continue
            fh.write(f"## {sn}\n\n")
            fh.write("| name | hash |\n|---|---|\n")
            for nm, h in hits[:50]:
                fh.write(f"| `{nm}` | `0x{h:016x}` |\n")
            if len(hits) > 50:
                fh.write(f"\n_(...+{len(hits)-50} more)_\n")
            fh.write("\n")

    print(f"wrote {OUT_MD} ({time.time()-t0:.1f}s total)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
