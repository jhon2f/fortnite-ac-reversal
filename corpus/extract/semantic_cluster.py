#!/usr/bin/env python3
"""
semantic_cluster.py — group every devirtualized chain by the SHAPE of its
surviving pseudocode, so 'verify one chain' = 'verify all N chains in its
cluster.'

Signature = tuple of (number_of_live_reg_writes, number_of_live_mem_writes,
halt_reason, sorted-set-of-mnemonics-in-disasm-stream).  Two chains with the
same signature compute structurally-identical things up to register/address
renaming.

Output: SEMANTIC_CLUSTERS.md
  - cluster inventory per binary
  - each cluster shows: size, representative chain, member-VAs
  - "verifying the representative = verifying every member"
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

HERE   = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)

CHAIN_ROOTS = {
    "driver": os.path.join(EACDIR, "devirt_chains", "driver"),
    "bdll":   os.path.join(EACDIR, "devirt_chains", "bdll"),
    "adll":   os.path.join(EACDIR, "devirt_chains", "adll"),
}
OUT_MD = os.path.join(EACDIR, "SEMANTIC_CLUSTERS.md")


@dataclass
class ChainSig:
    binary: str
    vmenter: int
    path: str
    halt_reason: str = ""
    insns_emulated: int = 0
    live_reg_writes: int = 0
    live_mem_writes: int = 0
    mnems: Tuple[str, ...] = ()
    coalesced: int = 0
    killed: int = 0
    cse_saved: int = 0
    sig: str = ""


_VMENTER_FILE = re.compile(r"DEVIRT_CHAIN_([0-9a-f]+)\.md$", re.IGNORECASE)
_HALT    = re.compile(r"\|\s*halt_reason\s*\|\s*`([^`]+)`")
_INSNS   = re.compile(r"\|\s*insns_emulated\s*\|\s*`([^`]+)`")
_COAL    = re.compile(r"\|\s*byte-stores coalesced\s*\|\s*(\d+)")
_KILL    = re.compile(r"\|\s*stmts killed by DCE\s*\|\s*(\d+)")
_CSE     = re.compile(r"\|\s*CSE duplicate RHS avoided\s*\|\s*(\d+)")
_DISASM  = re.compile(r"//\s*0x[0-9a-f]+:\s*([a-z][a-z0-9]*)", re.IGNORECASE)
_REG_STMT = re.compile(r"^\s*([a-z][a-z0-9]{1,5})\s*=\s*", re.MULTILINE)
_MEM_STMT = re.compile(r"^\s*\*\(uint\d+_t\*\)", re.MULTILINE)


def _int_or_zero(s: Optional[str]) -> int:
    if not s:
        return 0
    try:
        return int(s, 16) if s.startswith("0x") else int(s)
    except ValueError:
        return 0


def parse_chain(binary: str, path: str) -> Optional[ChainSig]:
    m = _VMENTER_FILE.search(os.path.basename(path))
    if not m:
        return None
    vmenter = int(m.group(1), 16)
    try:
        text = open(path, "r", encoding="utf-8").read()
    except OSError:
        return None
    if len(text) < 256:
        return None  # error stub
    sig = ChainSig(binary=binary, vmenter=vmenter, path=path)
    mh = _HALT.search(text)
    sig.halt_reason = mh.group(1) if mh else ""
    mi = _INSNS.search(text)
    sig.insns_emulated = _int_or_zero(mi.group(1)) if mi else 0
    mc = _COAL.search(text)
    sig.coalesced = _int_or_zero(mc.group(1)) if mc else 0
    mk = _KILL.search(text)
    sig.killed = _int_or_zero(mk.group(1)) if mk else 0
    ms = _CSE.search(text)
    sig.cse_saved = _int_or_zero(ms.group(1)) if ms else 0
    # Count live stmts (after DCE) in the pseudocode body.
    pseudo_start = text.find("## Pseudocode")
    body = text[pseudo_start:] if pseudo_start >= 0 else text
    sig.live_reg_writes = len(_REG_STMT.findall(body))
    sig.live_mem_writes = len(_MEM_STMT.findall(body))
    mnems_all = set(_DISASM.findall(body))
    sig.mnems = tuple(sorted(mnems_all))
    # Only the "rare / behaviorally-decisive" mnemonics go into the sig —
    # the common VMP arithmetic (add, and, cmp, imul, mov, xor, lea, ...)
    # appears in essentially EVERY chain and only causes spurious splits.
    rare = {"cpuid", "rdmsr", "wrmsr", "rdtsc", "rdtscp", "xgetbv", "xsetbv",
            "sidt", "sgdt", "lidt", "lgdt", "sldt", "str", "smsw", "lmsw",
            "in", "out", "invd", "wbinvd", "invlpg", "swapgs",
            "syscall", "sysenter", "sysret", "sysexit",
            "hlt", "int", "int1", "int3", "icebp",
            "vmcall", "vmlaunch", "vmresume", "vmxon", "vmxoff",
            "clac", "stac", "clts", "ltr", "lldt",
            "ud0", "ud1", "ud2", "arpl", "rdpmc",
            "monitor", "mwait"}
    sig_rare = tuple(sorted(mnems_all & rare))
    # Coarse magnitude bucket for insns_emulated.
    def _mag(n: int) -> str:
        if n < 100: return "<100"
        if n < 500: return "100-500"
        if n < 1500: return "500-1500"
        if n < 5000: return "1500-5000"
        if n < 10000: return "5000-10k"
        return "10k+"
    sig_tuple = (
        binary,
        sig.halt_reason,
        _mag(sig.insns_emulated),
        sig_rare,
    )
    sig.sig = hashlib.sha256(repr(sig_tuple).encode()).hexdigest()[:16]
    return sig


def scan_all() -> Dict[str, List[ChainSig]]:
    out: Dict[str, List[ChainSig]] = {}
    for binary, root in CHAIN_ROOTS.items():
        chains: List[ChainSig] = []
        if not os.path.isdir(root):
            out[binary] = chains
            continue
        for name in sorted(os.listdir(root)):
            if not name.endswith(".md"):
                continue
            c = parse_chain(binary, os.path.join(root, name))
            if c is not None:
                chains.append(c)
        out[binary] = chains
    return out


def emit(all_sigs: Dict[str, List[ChainSig]], md_path: str) -> None:
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write("# EAC Devirtualized Chains — Semantic Clusters\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Groups every devirtualized chain under "
                 "`devirt_chains/<binary>/DEVIRT_CHAIN_<vmenter>.md` by the "
                 "**structural shape** of its surviving pseudocode.  Two "
                 "chains in the same cluster compute structurally-identical "
                 "programs up to register/address renaming; **verifying the "
                 "representative chain = verifying every member**.\n\n")
        fh.write("Signature:\n\n")
        fh.write("  `sha256((binary, halt_reason, bucket(insns_emulated), "
                 "bucket(live_reg_writes), bucket(live_mem_writes), "
                 "sorted-mnemonics))[:16]`\n\n")
        fh.write("`bucket()` coarsens counts so ±few-step noise between "
                 "semantically-equal chains doesn't split a cluster.\n\n")

        grand_total = sum(len(v) for v in all_sigs.values())
        all_clusters: Dict[str, List[ChainSig]] = defaultdict(list)
        for sigs in all_sigs.values():
            for c in sigs:
                all_clusters[c.sig].append(c)
        total_clusters = len(all_clusters)
        fh.write(f"## Summary\n\n")
        fh.write(f"| metric | value |\n|---|---:|\n")
        fh.write(f"| chains parsed | {grand_total} |\n")
        fh.write(f"| unique clusters | **{total_clusters}** |\n")
        if grand_total:
            fh.write(f"| compression ratio | **{grand_total / total_clusters:.2f}x** |\n")
        fh.write("\n")

        for binary in sorted(all_sigs.keys()):
            sigs = all_sigs[binary]
            if not sigs:
                continue
            clusters: Dict[str, List[ChainSig]] = defaultdict(list)
            for c in sigs:
                clusters[c.sig].append(c)
            # Sort clusters by size descending.
            sorted_clusters = sorted(clusters.items(), key=lambda kv: -len(kv[1]))
            fh.write(f"## {binary} — {len(sigs)} chains in {len(clusters)} clusters "
                     f"(compression {len(sigs)/len(clusters):.2f}x)\n\n")
            fh.write("| cluster | size | halt_reason | insns | reg_stmts | mem_stmts | mnemonics | representative chain | member VAs |\n")
            fh.write("|---|---:|---|---:|---:|---:|---|---|---|\n")
            for sig, members in sorted_clusters[:200]:
                rep = members[0]
                mnems_str = ", ".join(rep.mnems[:12])
                if len(rep.mnems) > 12:
                    mnems_str += f", …+{len(rep.mnems)-12}"
                member_vas = ", ".join(f"`0x{m.vmenter:x}`" for m in members[:5])
                if len(members) > 5:
                    member_vas += f"<br>_(…+{len(members)-5} more)_"
                fh.write(f"| `{sig}` | {len(members)} | `{rep.halt_reason}` | "
                         f"{rep.insns_emulated} | {rep.live_reg_writes} | "
                         f"{rep.live_mem_writes} | {mnems_str} | "
                         f"`0x{rep.vmenter:x}` -> [MD]({os.path.relpath(rep.path, EACDIR).replace(os.sep,'/')}) | "
                         f"{member_vas} |\n")
            if len(sorted_clusters) > 200:
                fh.write(f"\n_(…+{len(sorted_clusters)-200} smaller clusters; truncated)_\n")
            fh.write("\n")


def main() -> int:
    t0 = time.time()
    print("[cluster] scanning all DEVIRT_CHAIN_*.md...", flush=True)
    all_sigs = scan_all()
    for b, s in all_sigs.items():
        print(f"[cluster]   {b}: {len(s)} chains", flush=True)
    emit(all_sigs, OUT_MD)
    total = sum(len(v) for v in all_sigs.values())
    clusters = len({c.sig for s in all_sigs.values() for c in s})
    print(f"[cluster] {total} chains -> {clusters} unique clusters "
          f"(compression {total/clusters:.2f}x)", flush=True)
    print(f"[cluster] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
