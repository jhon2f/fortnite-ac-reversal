#!/usr/bin/env python3
"""
every_imm64.py — enumerate every `movabs reg, imm64` instruction in every
EAC PE.  Each imm64 is a 64-bit constant the code uses: a VMP key, a
seed, a target VA, a KUSER_SHARED_DATA offset, a kernel address, etc.

Output: EVERY_IMM64.md + per-PE EVERY_IMM64_<binary>.txt
"""

from __future__ import annotations

import os
import re
import sys
import time
import struct
from collections import Counter
from typing import Any, Dict, List

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_MODE_32

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "EVERY_IMM64.md")

# Well-known kernel-space addresses for annotation
KUSER_RANGE = (0xFFFFF78000000000, 0xFFFFF78000001000)
TEB_PCR_HIGH = 0xFFFFF78000000000
MASK64 = (1 << 64) - 1


def annotate(imm: int) -> str:
    if KUSER_RANGE[0] <= imm < KUSER_RANGE[1]:
        return f"KUSER_SHARED_DATA+0x{imm - KUSER_RANGE[0]:x}"
    if 0xFFFFF80000000000 <= imm < 0xFFFFFFFFFFFFFFFF:
        return "kernel-space ptr"
    if 0x140000000 <= imm < 0x180000000:
        return "image base (driver-ish) area"
    if 0x180000000 <= imm < 0x181000000:
        return "bdll image area"
    if 0x182000000 <= imm < 0x183000000:
        return "adll image area"
    if 0x181000000 <= imm < 0x182000000:
        return "eossdk image area"
    if imm == 0xFF51AFD7ED558CCD:
        return "MurmurHash3 fmix64 M1"
    if imm == 0xC4CEB9FE1A85EC53:
        return "MurmurHash3 fmix64 M2"
    if imm == 0x9E3779B185EBCA87:
        return "xxHash64 PRIME1"
    if imm == 0x6A09E667F3BCC908:
        return "SHA-512 initial H[0]"
    if imm == 0x428A2F98D728AE22:
        return "SHA-512 K[0]"
    if imm == 0x9E3779B9:
        return "golden ratio 32-bit"
    if imm == 0:
        return "ZERO"
    if imm == MASK64:
        return "all-ones"
    if (imm & 0xFFFF000000000000) == 0:
        return "48-bit"
    return ""


def enumerate_imm64(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    mode = CS_MODE_64
    md = Cs(CS_ARCH_X86, mode)
    md.detail = False
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    per_imm: Counter = Counter()
    sample_va_per_imm: Dict[int, int] = {}
    total = 0
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = base + s.VirtualAddress
        size = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
        if size <= 0:
            continue
        data = raw[s.PointerToRawData:s.PointerToRawData + size]
        for i in md.disasm(data, va_s):
            if i.mnemonic != "movabs":
                continue
            m = re.match(r"([a-z0-9]+), 0x([0-9a-f]+)", i.op_str)
            if not m:
                continue
            reg = m.group(1)
            # Only look at 64-bit register targets
            if reg not in {"rax","rbx","rcx","rdx","rsi","rdi","rbp","rsp",
                            "r8","r9","r10","r11","r12","r13","r14","r15"}:
                continue
            try:
                imm = int(m.group(2), 16)
            except ValueError:
                continue
            if imm == 0:
                continue  # noisy
            total += 1
            per_imm[imm] += 1
            if imm not in sample_va_per_imm:
                sample_va_per_imm[imm] = i.address
    return {"binary": binary, "total_imm64": total,
            "per_imm": per_imm, "sample_va": sample_va_per_imm}


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        print(f"[imm64] {b}...", flush=True)
        r = enumerate_imm64(b, p)
        reports.append(r)
        print(f"[imm64]   {r['total_imm64']:,} movabs reg,imm64 insns  "
              f"({len(r['per_imm']):,} unique imm64 values)", flush=True)

    # Per-binary .txt dumps
    for r in reports:
        with open(os.path.join(EACDIR, f"EVERY_IMM64_{r['binary']}.txt"), "w", encoding="utf-8") as fh:
            fh.write(f"# {r['binary']} every unique imm64 loaded via movabs (with sample VA + annotation)\n")
            for imm, cnt in sorted(r['per_imm'].items(), key=lambda kv: -kv[1]):
                va = r['sample_va'].get(imm, 0)
                ann = annotate(imm)
                fh.write(f"0x{imm:016x}  count={cnt:<6}  sample_va=0x{va:x}  {ann}\n")

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every `movabs reg, imm64` — Complete Immediate-64 Inventory\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every `movabs reg, imm64` instruction in every x64 EAC PE "
                 "(capstone linear-sweep over all exec sections).  Each imm64 is "
                 "a 64-bit constant the code loads for VMP keys, seeds, target "
                 "VAs, KUSER_SHARED_DATA offsets, kernel addresses, etc.\n\n")
        fh.write("## Per-PE totals\n\n")
        fh.write("| binary | total movabs insns | unique imm64 values |\n|---|---:|---:|\n")
        gtotal = 0
        gunique = 0
        for r in reports:
            fh.write(f"| {r['binary']} | {r['total_imm64']:,} | {len(r['per_imm']):,} |\n")
            gtotal += r['total_imm64']; gunique += len(r['per_imm'])
        fh.write(f"| **TOTAL** | **{gtotal:,}** | — (unique-per-PE; union is smaller) |\n\n")

        # Union of top-imm64 values
        global_counter: Counter = Counter()
        for r in reports:
            global_counter.update(r['per_imm'])
        fh.write("## Top-50 imm64 values across all EAC PEs (frequency ≥ 2)\n\n")
        fh.write("| rank | imm64 | occurrences | annotation |\n|---:|---|---:|---|\n")
        for rank, (imm, cnt) in enumerate(global_counter.most_common(50), 1):
            fh.write(f"| {rank} | `0x{imm:016x}` | {cnt} | {annotate(imm)} |\n")
        fh.write("\n")

        # Per-PE top-20
        for r in reports:
            top = r['per_imm'].most_common(20)
            fh.write(f"## {r['binary']} — top-20 imm64 (by frequency)\n\n")
            fh.write("| rank | imm64 | occurrences | sample VA | annotation |\n")
            fh.write("|---:|---|---:|---|---|\n")
            for rank, (imm, cnt) in enumerate(top, 1):
                va = r['sample_va'].get(imm, 0)
                fh.write(f"| {rank} | `0x{imm:016x}` | {cnt} | `0x{va:x}` | {annotate(imm)} |\n")
            fh.write(f"\nFull list: `EVERY_IMM64_{r['binary']}.txt`\n\n")

    print(f"[imm64] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
