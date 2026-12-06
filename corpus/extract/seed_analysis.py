#!/usr/bin/env python3
"""
seed_analysis.py — for every devirtualized chain, extract the imm64 from
its `movabs rax, <seed>` prologue instruction (the 3rd insn of every
VMENTER prologue), then analyze the full seed distribution:
  - uniqueness
  - bit-count distribution (Hamming weight)
  - prefix / suffix patterns
  - entropy of the seed byte stream

Output: SEED_ANALYSIS.md
"""

from __future__ import annotations

import math
import os
import re
import struct
import sys
import time
from collections import Counter
from typing import Any, Dict, List

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
}
CHAIN_ROOTS = {
    "driver": os.path.join(EACDIR, "devirt_chains", "driver"),
    "bdll":   os.path.join(EACDIR, "devirt_chains", "bdll"),
    "adll":   os.path.join(EACDIR, "devirt_chains", "adll"),
}
OUT_MD = os.path.join(EACDIR, "SEED_ANALYSIS.md")


def load_pe(path: str):
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    secs = []
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        secs.append((va_s, va_e, s.PointerToRawData,
                     bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)))
    return raw, base, secs


def resolve(va: int, secs):
    for va_s, va_e, off, _ex in secs:
        if va_s <= va < va_e:
            return off + (va - va_s)
    return None


_VMENTER_FILE = re.compile(r"DEVIRT_CHAIN_([0-9a-f]+)\.md$", re.IGNORECASE)


def extract_seed(raw: bytes, secs, vmenter: int):
    off = resolve(vmenter, secs)
    if off is None:
        return None
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    insns = list(md.disasm(raw[off:off + 40], vmenter))
    if len(insns) < 3:
        return None
    third = insns[2]
    if third.mnemonic != "movabs":
        return None
    m = re.match(r"([a-z0-9]+), 0x([0-9a-f]+)", third.op_str)
    if not m or m.group(1) != "rax":
        return None
    return int(m.group(2), 16)


def main() -> int:
    t0 = time.time()
    all_seeds: Dict[str, List[int]] = {}
    for b, p in PE_PATHS.items():
        raw, base, secs = load_pe(p)
        root = CHAIN_ROOTS[b]
        seeds: List[int] = []
        for name in sorted(os.listdir(root)):
            m = _VMENTER_FILE.search(name)
            if not m:
                continue
            vm = int(m.group(1), 16)
            s = extract_seed(raw, secs, vm)
            if s is not None:
                seeds.append(s)
        all_seeds[b] = seeds
        print(f"[seed] {b}: {len(seeds)} seeds extracted", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC VMP Chain Seeds — Every Seed Byte-Extracted and Analyzed\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every devirtualized chain, extracted the imm64 loaded by "
                 "the `movabs rax, <seed>` instruction at VMENTER+16.  This is "
                 "the per-chain VMP seed — a 64-bit value unique to each chain "
                 "that drives its handler keystream.\n\n")

        for b, seeds in all_seeds.items():
            if not seeds:
                continue
            fh.write(f"## {b} — {len(seeds):,} seeds extracted\n\n")
            unique_seeds = set(seeds)
            fh.write(f"- **Total seeds**: {len(seeds):,}\n")
            fh.write(f"- **Unique seeds**: {len(unique_seeds):,}\n")
            fh.write(f"- **Collision rate**: {100 * (1 - len(unique_seeds)/len(seeds)):.2f}%\n")
            # Hamming weight distribution
            hw_counter = Counter(bin(s).count("1") for s in seeds)
            mean_hw = sum(bin(s).count("1") for s in seeds) / len(seeds)
            fh.write(f"- **Mean Hamming weight**: {mean_hw:.2f} / 64 "
                     f"(uniform random → 32.0; EAC → {mean_hw:.2f})\n")
            # Byte-level entropy of the concatenated seed bytes
            seed_bytes = b"".join(struct.pack("<Q", s) for s in seeds)
            if seed_bytes:
                bc = Counter(seed_bytes)
                n = len(seed_bytes)
                e = 0.0
                for v in bc.values():
                    p = v / n
                    e -= p * math.log2(p)
                fh.write(f"- **Byte-level Shannon entropy**: {e:.4f} bits/byte (uniform random → 8.0)\n")

            # Top-5 prefix bytes
            prefix_counter = Counter((s >> 56) & 0xFF for s in seeds)
            fh.write("\n**Top-8 high-byte prefix distribution** (uniform random → ~{:.1f}/256 each):\n\n".format(len(seeds)/256))
            fh.write("| high-byte | count | % |\n|---:|---:|---:|\n")
            for byte, cnt in prefix_counter.most_common(8):
                fh.write(f"| 0x{byte:02x} | {cnt} | {100*cnt/len(seeds):.1f}% |\n")
            fh.write("\n")

            # Sample first 10 seeds
            fh.write(f"**First 10 seeds** (byte-verified from PE):\n\n")
            for i, s in enumerate(seeds[:10]):
                fh.write(f"- `0x{s:016x}`\n")
            fh.write("\n")

    print(f"[seed] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
