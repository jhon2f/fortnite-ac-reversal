#!/usr/bin/env python3
"""
cluster_pseudocode_dump.py — for each semantic cluster (from
semantic_cluster.py), emit the CANONICAL pseudocode: the top N live
statements from the cluster's representative DEVIRT_CHAIN_*.md.

Because a cluster's members are structurally-identical, one pseudocode
digest represents behavior across all N member chains.  Verifying the
digest = verifying the cluster.
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
CHAIN_ROOTS = {
    "driver": os.path.join(EACDIR, "devirt_chains", "driver"),
    "bdll":   os.path.join(EACDIR, "devirt_chains", "bdll"),
    "adll":   os.path.join(EACDIR, "devirt_chains", "adll"),
}
OUT_MD = os.path.join(EACDIR, "CLUSTER_PSEUDOCODES.md")

sys.path.insert(0, HERE)
from semantic_cluster import parse_chain, scan_all


def extract_pseudocode_block(md_text: str, max_lines: int = 60) -> List[str]:
    """Pull the first max_lines of live pseudocode statements."""
    # Find the pseudocode fence.
    start = md_text.find("## Pseudocode")
    if start < 0:
        return []
    body = md_text[start:]
    code_start = body.find("```c")
    if code_start < 0:
        return []
    code = body[code_start + 4:]
    code_end = code.find("```")
    if code_end > 0:
        code = code[:code_end]
    lines = [l for l in code.split("\n") if l.strip()]
    return lines[:max_lines]


def extract_cse_block(md_text: str, max_lines: int = 20) -> List[str]:
    """Pull the top N lines from the CSE common-subexpr table."""
    cse_start = md_text.find("## CSE common sub-expressions")
    if cse_start < 0:
        return []
    body = md_text[cse_start:]
    code_start = body.find("```")
    if code_start < 0:
        return []
    code = body[code_start + 3:]
    code_end = code.find("```")
    if code_end > 0:
        code = code[:code_end]
    lines = [l for l in code.split("\n") if l.strip()]
    return lines[:max_lines]


def main() -> int:
    t0 = time.time()
    print("[clusterpc] scanning chains...", flush=True)
    all_sigs = scan_all()
    # Group into clusters
    clusters: Dict[str, List] = defaultdict(list)
    for binary, sigs in all_sigs.items():
        for c in sigs:
            clusters[c.sig].append(c)
    sorted_clusters = sorted(clusters.items(), key=lambda kv: -len(kv[1]))
    print(f"[clusterpc] {len(sorted_clusters)} clusters", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Semantic-Cluster Canonical Pseudocodes\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every semantic cluster identified by `semantic_cluster.py`, "
                 "this file dumps the CSE sub-expression table + first 60 live "
                 "statements of the cluster's representative chain.  Because "
                 "cluster members are structurally identical, these snippets "
                 "represent the behavior of **every member chain**.\n\n")

        fh.write("## Cluster size distribution\n\n")
        fh.write("| rank | cluster | size | binary | halt | insns |\n|---:|---|---:|---|---|---:|\n")
        for idx, (sig, members) in enumerate(sorted_clusters[:40]):
            rep = members[0]
            fh.write(f"| {idx+1} | `{sig}` | {len(members)} | {rep.binary} | "
                     f"`{rep.halt_reason}` | {rep.insns_emulated} |\n")
        fh.write("\n---\n\n")

        for idx, (sig, members) in enumerate(sorted_clusters):
            rep = members[0]
            try:
                text = open(rep.path, "r", encoding="utf-8").read()
            except OSError:
                continue
            pc = extract_pseudocode_block(text, max_lines=60)
            cse = extract_cse_block(text, max_lines=20)
            if not pc and not cse:
                continue
            fh.write(f"## Cluster `{sig}` — size {len(members)}  ({rep.binary})\n\n")
            fh.write(f"Representative VA: `0x{rep.vmenter:x}`  —  "
                     f"[chain MD]({os.path.relpath(rep.path, EACDIR).replace(os.sep,'/')})\n\n")
            fh.write(f"- Halt: `{rep.halt_reason}`\n")
            fh.write(f"- Insns emulated: {rep.insns_emulated}\n")
            fh.write(f"- Live reg stmts: {rep.live_reg_writes}\n")
            fh.write(f"- Live mem stmts: {rep.live_mem_writes}\n")
            fh.write(f"- Rare mnemonics in body: `{', '.join(m for m in rep.mnems if m in {'cpuid','rdmsr','sidt','sgdt','xgetbv','syscall','swapgs','rdtsc','rdtscp','in','out'}) or '(none)'}`\n")
            fh.write(f"- Member chains ({len(members)}):\n")
            for m in members[:10]:
                fh.write(f"  - `0x{m.vmenter:x}`\n")
            if len(members) > 10:
                fh.write(f"  - _(+{len(members)-10} more)_\n")
            if cse:
                fh.write("\n### CSE common sub-expressions (first 20)\n\n```\n")
                fh.write("\n".join(cse))
                fh.write("\n```\n")
            if pc:
                fh.write("\n### Live pseudocode (first 60 statements)\n\n```c\n")
                fh.write("\n".join(pc))
                fh.write("\n```\n\n")
            # Stop at 25 clusters to keep file manageable; remaining clusters
            # are small (size <= 2) and reading their chain MDs directly is
            # sufficient.
            if idx >= 25:
                remaining = len(sorted_clusters) - idx - 1
                if remaining > 0:
                    fh.write(f"\n_(…+{remaining} smaller clusters, read their representative chain MDs directly)_\n")
                break

    print(f"[clusterpc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
