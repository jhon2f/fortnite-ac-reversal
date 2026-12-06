#!/usr/bin/env python3
"""
cpuid_leafs.py — scan every PE for `mov eax, imm32; cpuid` sequences to
catalogue which CPUID leaves EAC queries.
"""

from __future__ import annotations

import os, struct, sys, time
from collections import Counter, defaultdict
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
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
PE_MODE = {"svc": CS_MODE_32}
OUT_MD = os.path.join(EACDIR, "CPUID_LEAFS.md")
IMAGE_SCN_MEM_EXECUTE = 0x20000000

LEAF_NAMES = {
    0x00000000: "Basic Info (vendor + max leaf)",
    0x00000001: "Feature Info (ECX/EDX flags)",
    0x00000002: "Cache descriptors",
    0x00000003: "Processor serial (removed post-P3)",
    0x00000004: "Deterministic cache params",
    0x00000005: "MONITOR/MWAIT params",
    0x00000006: "Thermal + power management",
    0x00000007: "Extended features (SGX/CET/AVX/etc)",
    0x0000000A: "Architectural Perf Mon",
    0x0000000B: "Extended topology",
    0x0000000D: "Processor extended state (XSAVE)",
    0x0000000F: "RDT monitoring",
    0x00000010: "RDT allocation",
    0x00000012: "SGX capabilities",
    0x00000015: "TSC + Core crystal freq",
    0x00000016: "Processor base/max freq",
    0x00000017: "SoC vendor attributes",
    0x00000018: "Deterministic address translation",
    0x0000001A: "Hybrid info",
    0x0000001B: "PCONFIG",
    0x0000001F: "V2 Extended topology",
    0x00000024: "AVX-10 support",
    0x40000000: "**Hypervisor** vendor leaf",
    0x40000001: "Hypervisor interface signature",
    0x40000002: "Hypervisor version",
    0x80000000: "Extended max leaf",
    0x80000001: "Extended features (long-mode, NX, etc)",
    0x80000002: "Processor brand string 1",
    0x80000003: "Processor brand string 2",
    0x80000004: "Processor brand string 3",
    0x80000005: "L1 cache + TLB (AMD)",
    0x80000006: "L2 cache + TLB",
    0x80000007: "Power management",
    0x80000008: "Virt/phys addr sizes",
    0x8000000A: "SVM features (AMD)",
    0x8000001E: "Topology extensions (AMD)",
}


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Counter] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        mode = PE_MODE.get(b, CS_MODE_64)
        md = Cs(CS_ARCH_X86, mode)
        md.detail = False
        counts = Counter()
        for s in pe.sections:
            if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE): continue
            va_s = base + s.VirtualAddress
            sz = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
            if sz <= 0: continue
            data = raw[s.PointerToRawData:s.PointerToRawData + sz]
            insns = list(md.disasm(data, va_s))
            for idx, i in enumerate(insns):
                if i.mnemonic == "cpuid":
                    # Walk back a few insns to find most recent mov eax,imm
                    for j in range(max(0, idx - 5), idx):
                        ji = insns[j]
                        if ji.mnemonic == "mov" and ji.op_str.startswith("eax, 0x"):
                            try:
                                leaf = int(ji.op_str.split("0x")[1], 16)
                                counts[leaf] += 1
                                break
                            except Exception:
                                pass
                        if ji.mnemonic == "xor" and ji.op_str == "eax, eax":
                            counts[0] += 1
                            break
        per_bin[b] = counts
        print(f"[cpu] {b}: {sum(counts.values()):,} resolved CPUID calls, {len(counts)} distinct leaves", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC CPUID Leaves Queried\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every `cpuid` instruction in every PE, resolved the "
                 "preceding `mov eax, imm32` (or `xor eax,eax`) to get the "
                 "CPUID leaf queried.\n\n")
        fh.write("| binary | cpuid w/ resolved leaf | distinct leaves |\n|---|---:|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {sum(per_bin[b].values()):,} | {len(per_bin[b])} |\n")
        fh.write("\n")

        combined: Counter = Counter()
        for c in per_bin.values(): combined.update(c)
        fh.write("## Union of all distinct CPUID leaves across EAC\n\n")
        fh.write("| leaf | total count across EAC | known meaning |\n|---|---:|---|\n")
        for leaf, cnt in sorted(combined.items(), key=lambda kv: -kv[1]):
            name = LEAF_NAMES.get(leaf, "")
            fh.write(f"| `0x{leaf:x}` | {cnt} | {name} |\n")
        fh.write("\n")

        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {sum(per_bin[b].values()):,} CPUID calls\n\n")
            fh.write("| leaf | count | meaning |\n|---|---:|---|\n")
            for leaf, cnt in sorted(per_bin[b].items(), key=lambda kv: -kv[1]):
                fh.write(f"| `0x{leaf:x}` | {cnt} | {LEAF_NAMES.get(leaf, '')} |\n")
            fh.write("\n")
    print(f"[cpu] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
