#!/usr/bin/env python3
"""
cluster_to_detection.py — map each semantic cluster to a detection
category based on the hardware primitives in its representative chain's
disasm.

Taxonomy:
  CPUID + XGETBV     -> HW_FINGERPRINT     (vendor + extended state)
  CPUID only         -> CPU_FINGERPRINT    (feature flags)
  RDMSR / WRMSR      -> MSR_PROBE          (model-specific regs; hypervisor detect)
  SIDT / SGDT / LIDT -> HYPERVISOR_DETECT  (interrupt / GDT descriptors)
  XGETBV only        -> EXTENDED_STATE
  RDTSC / RDTSCP     -> TIMING_PROBE       (used for VM detect bracketing)
  SYSCALL            -> SYSCALL_SITE       (direct syscall, bypass hooking)
  SWAPGS             -> KERNEL_CONTEXT     (kernel-side ring transition)
  IN / OUT           -> PORT_IO            (hardware port access)
  MOV CR, / MOV DR,  -> CR_DR_ACCESS       (control / debug registers)
  (none of above)    -> ARITHMETIC_ONLY    (likely VMP-hash primitive w/o HW access)
"""

from __future__ import annotations

import os
import re
import sys
import time
from collections import defaultdict
from typing import Any, Dict, List, Set, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semantic_cluster import scan_all

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
OUT_MD = os.path.join(EACDIR, "CLUSTER_TO_DETECTION.md")


def classify(mnems: Set[str]) -> List[str]:
    tags: List[str] = []
    if "cpuid" in mnems and "xgetbv" in mnems:
        tags.append("HW_FINGERPRINT (CPUID+XGETBV)")
    elif "cpuid" in mnems:
        tags.append("CPU_FINGERPRINT (CPUID)")
    elif "xgetbv" in mnems or "xsetbv" in mnems:
        tags.append("EXTENDED_STATE (XGETBV/XSETBV)")
    if "rdmsr" in mnems or "wrmsr" in mnems:
        tags.append("MSR_PROBE (RDMSR/WRMSR)")
    if "sidt" in mnems or "sgdt" in mnems or "lidt" in mnems or "lgdt" in mnems:
        tags.append("HYPERVISOR_DETECT (SIDT/SGDT)")
    if "rdtsc" in mnems or "rdtscp" in mnems:
        tags.append("TIMING_PROBE (RDTSC)")
    if "syscall" in mnems or "sysenter" in mnems:
        tags.append("SYSCALL_SITE")
    if "swapgs" in mnems:
        tags.append("KERNEL_CONTEXT (SWAPGS)")
    if "in" in mnems or "out" in mnems:
        tags.append("PORT_IO (IN/OUT)")
    if "hlt" in mnems or "ud2" in mnems or "int3" in mnems:
        tags.append("TRAP_HLT (HLT/UD2)")
    if not tags:
        tags.append("ARITHMETIC_ONLY (VMP hash primitive, no HW access)")
    return tags


def main() -> int:
    t0 = time.time()
    print("[clust-det] scanning chains...", flush=True)
    all_sigs = scan_all()
    clusters: Dict[str, List] = defaultdict(list)
    for binary, sigs in all_sigs.items():
        for c in sigs:
            clusters[c.sig].append(c)
    sorted_clusters = sorted(clusters.items(), key=lambda kv: -len(kv[1]))

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Semantic Clusters → Detection Category Mapping\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Each of the semantic clusters gets a detection-category tag "
                 "based on which hardware primitives its representative chain's "
                 "disasm contains.  Tags are composable (one chain can touch "
                 "multiple categories).\n\n")

        fh.write("## Cluster-category index\n\n")
        fh.write("| cluster sig | size | binary | halt | insns | mnemonics in body | detection category tag(s) |\n")
        fh.write("|---|---:|---|---|---:|---|---|\n")
        category_counts: Dict[str, int] = defaultdict(int)
        chain_counts: Dict[str, int] = defaultdict(int)  # chains covered per category
        for sig, members in sorted_clusters:
            rep = members[0]
            mnems = set(rep.mnems)
            tags = classify(mnems)
            # Keep only "rare" mnems for compactness
            rare = sorted(m for m in rep.mnems if m in {"cpuid","rdmsr","wrmsr","sidt","sgdt","lidt","lgdt","xgetbv","xsetbv","rdtsc","rdtscp","in","out","syscall","sysenter","swapgs","hlt","ud2","int3","iretq","rdpmc"})
            tag_s = ", ".join(tags)
            rare_s = ", ".join(rare) or "(none)"
            fh.write(f"| `{sig}` | {len(members)} | {rep.binary} | `{rep.halt_reason}` | {rep.insns_emulated} | {rare_s} | {tag_s} |\n")
            for t in tags:
                category_counts[t] += 1
                chain_counts[t] += len(members)
        fh.write("\n")

        fh.write("## Totals by detection category\n\n")
        fh.write("| category | # clusters | # member chains |\n|---|---:|---:|\n")
        for cat in sorted(category_counts.keys(), key=lambda c: -chain_counts[c]):
            fh.write(f"| {cat} | {category_counts[cat]} | {chain_counts[cat]:,} |\n")
        total_chains_counted = sum(chain_counts.values())
        fh.write(f"\n(Some chains are counted in multiple categories; sum of member chains = {total_chains_counted:,}.)\n")

    print(f"[clust-det] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    for cat, n in sorted(category_counts.items(), key=lambda kv: -chain_counts[kv[0]]):
        print(f"[clust-det]   {cat}: {n} clusters, {chain_counts[cat]:,} chains", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
