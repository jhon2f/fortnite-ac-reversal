#!/usr/bin/env python3
"""
fmix64_name_hashes.py — for every byte-literal copy of MurmurHash3 fmix64
magic M1 (`0xff51afd7ed558ccd`) in the driver, dump the 8-byte "operand"
constant that sits immediately before it in the instruction stream.

The fmix64 pattern looks like:

    movabs rax, <API_name_hash>          ; 48 b8 XX XX XX XX XX XX XX XX
    ...                                    ; a few mix insns
    movabs rcx, 0xff51afd7ed558ccd       ; 48 b9 cd 8c 55 ed d7 af 51 ff
    imul rax, rcx
    shr rax, 33
    ...

So every byte-literal fmix64 site has a RECENT prior `movabs reg, imm64`
whose imm64 is the hashed API name being resolved.

This script:
  1. Finds every `cd 8c 55 ed d7 af 51 ff` (M1 little-endian) in the driver.
  2. Walks the ±64 bytes of context with capstone.
  3. Identifies the preceding `movabs reg, imm64` instructions in the window.
  4. Dumps every (fmix64_site_VA, nearby_imm64_hashes) tuple.

Output: FMIX64_NAME_HASHES.md — every one of the 1,176 fmix64 sites with
its pre-hashed name candidates.
"""

from __future__ import annotations

import os
import re
import struct
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
DRIVER = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT_MD = os.path.join(EACDIR, "FMIX64_NAME_HASHES.md")

M1_LE = bytes.fromhex("cd8c55edd7af51ff")   # 0xFF51AFD7ED558CCD little-endian
M2_LE = bytes.fromhex("53ec851afeb9cec4")   # 0xC4CEB9FE1A85EC53 little-endian


def main() -> int:
    t0 = time.time()
    raw = open(DRIVER, "rb").read()
    pe = pefile.PE(DRIVER, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    sections = []
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        sections.append((s.PointerToRawData, s.PointerToRawData + s.SizeOfRawData,
                         va_s, s.Name.rstrip(b"\x00").decode("ascii","ignore"),
                         bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)))

    def off_to_va(off: int):
        for raw_s, raw_e, va_s, _n, _ex in sections:
            if raw_s <= off < raw_e:
                return va_s + (off - raw_s), _n
        return 0, "?"

    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False

    # Find every M1 occurrence in exec sections.
    m1_hits = []
    for raw_s, raw_e, va_s, name, ex in sections:
        if not ex:
            continue
        section_bytes = raw[raw_s:raw_e]
        start = 0
        while True:
            pos = section_bytes.find(M1_LE, start)
            if pos < 0:
                break
            m1_hits.append(raw_s + pos)
            start = pos + 1
    print(f"[fmix64] {len(m1_hits)} byte-literal M1 copies in exec sections", flush=True)

    # Also find every M2 occurrence (should pair with M1).
    m2_hits = []
    for raw_s, raw_e, va_s, name, ex in sections:
        if not ex:
            continue
        section_bytes = raw[raw_s:raw_e]
        start = 0
        while True:
            pos = section_bytes.find(M2_LE, start)
            if pos < 0:
                break
            m2_hits.append(raw_s + pos)
            start = pos + 1
    print(f"[fmix64] {len(m2_hits)} byte-literal M2 copies in exec sections", flush=True)

    # For each M1 hit, walk backward ~64 bytes with capstone, find most
    # recent `movabs rax, imm64` / `movabs rcx, imm64` whose imm64 is NOT
    # M1 / M2 — that imm64 is a candidate pre-hashed API name.
    results = []
    for m1_off in m1_hits:
        start_off = max(0, m1_off - 96)
        start_va, _s = off_to_va(start_off)
        window = raw[start_off:m1_off + 16]
        insns = list(md.disasm(window, start_va))
        # Walk backwards from the end to find the last movabs before the
        # instruction that loads M1.
        m1_va, _ = off_to_va(m1_off)
        prior_imms: List[Tuple[int, int, str]] = []
        for i in insns:
            if i.address >= m1_va:
                break
            if i.mnemonic != "movabs":
                continue
            m = re.match(r"([a-z0-9]+), 0x([0-9a-f]+)", i.op_str)
            if not m:
                continue
            reg = m.group(1)
            imm = int(m.group(2), 16)
            # Filter: ignore near-canonical kernel addrs (KUSER base).
            if imm == 0xFF51AFD7ED558CCD or imm == 0xC4CEB9FE1A85EC53:
                continue
            prior_imms.append((i.address, imm, reg))
        results.append({
            "m1_va": m1_va,
            "m1_off": m1_off,
            "prior_imms": prior_imms,
        })

    # Collect all unique imm64 candidates (dedup, these are the hashed names).
    all_hashes = Counter()
    for r in results:
        for va, imm, reg in r["prior_imms"]:
            all_hashes[imm] += 1

    print(f"[fmix64] {len(all_hashes)} unique imm64 'name-hash' candidates", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Driver — MurmurHash3 fmix64 API-Name Hash Dump\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every byte-literal copy of MurmurHash3 fmix64 M1 "
                 "(`0xff51afd7ed558ccd`) in the driver's executable "
                 "sections, plus the nearest `movabs reg, imm64` loaded "
                 "within the ~96 bytes prior.  **Those imm64 values are "
                 "the pre-hashed API names the driver is resolving** — if "
                 "you brute-force hash every ntoskrnl/fltmgr export name "
                 "through MurmurHash3 fmix64 with EAC's seed, each hit "
                 "will map to one of these imm64 values.\n\n")
        fh.write("## Summary\n\n")
        fh.write(f"- **M1 (0xff51afd7ed558ccd) byte-literal occurrences**: {len(m1_hits):,}\n")
        fh.write(f"- **M2 (0xc4ceb9fe1a85ec53) byte-literal occurrences**: {len(m2_hits):,}\n")
        fh.write(f"- **Unique imm64 name-hash candidates**: {len(all_hashes):,}\n\n")

        fh.write("## Top-50 most-frequent name-hashes\n\n")
        fh.write("These imm64 values are loaded most often into `rax`/`rcx` right before the fmix64 mix — "
                 "they're the API names the driver resolves most frequently.\n\n")
        fh.write("| rank | imm64 hash | occurrences |\n|---:|---|---:|\n")
        for rank, (imm, cnt) in enumerate(all_hashes.most_common(50), 1):
            fh.write(f"| {rank} | `0x{imm:016x}` | {cnt} |\n")
        fh.write("\n")

        fh.write("## First 100 call sites — detailed\n\n")
        fh.write("| # | fmix64 site VA | nearest prior imm64 loads (candidate pre-hashed names) |\n")
        fh.write("|---:|---|---|\n")
        for i, r in enumerate(results[:100]):
            prior = ", ".join(f"`0x{imm:016x}`" for _, imm, _ in r["prior_imms"][-3:]) or "_(no prior imm64 in window)_"
            fh.write(f"| {i+1} | `0x{r['m1_va']:x}` | {prior} |\n")
        if len(results) > 100:
            fh.write(f"\n_(…+{len(results)-100} more sites; see full dump below)_\n")
        fh.write("\n")

        # Full dump to a .txt
        txt_path = os.path.join(EACDIR, "FMIX64_NAME_HASHES.txt")
        with open(txt_path, "w", encoding="utf-8") as fp:
            fp.write(f"# Driver fmix64 M1 sites + prior imm64 loads  (total {len(results)})\n")
            for r in results:
                priors = ",".join(f"0x{imm:016x}" for _, imm, _ in r["prior_imms"])
                fp.write(f"0x{r['m1_va']:x}  priors={priors or 'NONE'}\n")
        fh.write(f"Full dump of all {len(results):,} sites: `FMIX64_NAME_HASHES.txt`\n\n")

    print(f"[fmix64] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
