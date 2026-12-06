#!/usr/bin/env python3
"""
chain_body_dedup.py — for each DEVIRT_CHAIN_*.md, extract the live-
pseudocode block, strip per-chain noise (VMENTER VA, seed, timestamps),
and SHA-256 the result.  Group chains by identical SHA = byte-literal
semantic duplicates.
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
import time
from collections import defaultdict
from typing import Any, Dict, List

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
CHAIN_ROOTS = {
    "driver": os.path.join(EACDIR, "devirt_chains", "driver"),
    "bdll":   os.path.join(EACDIR, "devirt_chains", "bdll"),
    "adll":   os.path.join(EACDIR, "devirt_chains", "adll"),
}
OUT_MD = os.path.join(EACDIR, "CHAIN_BODY_DEDUP.md")

_VMENTER_FILE = re.compile(r"DEVIRT_CHAIN_([0-9a-f]+)\.md$", re.IGNORECASE)


def normalize(text: str) -> str:
    """Strip per-chain noise from the pseudocode body."""
    # Remove the metadata table (everything before the pseudocode block)
    i = text.find("## Pseudocode")
    if i < 0:
        return ""
    body = text[i:]
    # Strip concrete VAs — replace with <VA>
    body = re.sub(r"0x[0-9a-f]{8,}", "<VA>", body)
    # Strip exact seed references
    body = re.sub(r"[0-9a-f]{15,}", "<CONST>", body)
    return body


def main() -> int:
    t0 = time.time()
    chain_hashes: Dict[str, Dict[str, List[int]]] = {}
    total_chains = 0
    for binary, root in CHAIN_ROOTS.items():
        chain_hashes[binary] = defaultdict(list)
        if not os.path.isdir(root):
            continue
        for name in sorted(os.listdir(root)):
            m = _VMENTER_FILE.search(name)
            if not m:
                continue
            vm = int(m.group(1), 16)
            try:
                text = open(os.path.join(root, name), "r", encoding="utf-8").read()
            except OSError:
                continue
            if len(text) < 500:
                continue
            total_chains += 1
            norm = normalize(text)
            h = hashlib.sha256(norm.encode("utf-8")).hexdigest()
            chain_hashes[binary][h].append(vm)
        print(f"[dedup] {binary}: {sum(len(v) for v in chain_hashes[binary].values())} chains, {len(chain_hashes[binary])} unique body hashes", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Devirt Chain Body Dedup — SHA-256 of normalized pseudocode\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every devirtualized chain, extracted the pseudocode block, "
                 "normalized away per-chain noise (concrete VAs/constants → `<VA>`/`<CONST>`), "
                 "and SHA-256'd the result.  Chains with identical hashes have "
                 "**byte-literal-identical pseudocode after normalization** = true semantic duplicates.\n\n")

        fh.write("## Summary\n\n")
        fh.write("| binary | chains | unique body hashes | dedup ratio |\n")
        fh.write("|---|---:|---:|---:|\n")
        grand_total = 0
        grand_unique = 0
        for binary, hashes in chain_hashes.items():
            n = sum(len(v) for v in hashes.values())
            u = len(hashes)
            if n:
                ratio = f"{n/u:.2f}x"
            else:
                ratio = "—"
            fh.write(f"| {binary} | {n} | {u} | {ratio} |\n")
            grand_total += n
            grand_unique += u
        if grand_total and grand_unique:
            fh.write(f"| **TOTAL** | **{grand_total}** | **{grand_unique}** | **{grand_total/grand_unique:.2f}x** |\n")
        fh.write("\n")

        for binary, hashes in chain_hashes.items():
            if not hashes:
                continue
            fh.write(f"## {binary} — top-20 largest duplicate groups\n\n")
            sorted_groups = sorted(hashes.items(), key=lambda kv: -len(kv[1]))
            fh.write("| body SHA-256 (first 16) | member chains | sample VMENTER VAs |\n")
            fh.write("|---|---:|---|\n")
            for h, vms in sorted_groups[:20]:
                sample = ", ".join(f"`0x{v:x}`" for v in vms[:5])
                if len(vms) > 5:
                    sample += f"<br>_(…+{len(vms)-5} more)_"
                fh.write(f"| `{h[:16]}` | {len(vms)} | {sample} |\n")
            fh.write("\n")

    print(f"[dedup] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
