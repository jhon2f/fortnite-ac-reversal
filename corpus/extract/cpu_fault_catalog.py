#!/usr/bin/env python3
"""
cpu_fault_catalog.py — enumerate every DEVIRT_CHAIN_*.md whose halt_reason
is a `cpu_fault` (Triton hit an instruction it can't emulate).  For each,
extract the actual native instruction that broke.  Builds a catalog of
every native primitive EAC's VMP "escapes to" from the handler chain.
"""

from __future__ import annotations

import os
import re
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
CHAIN_ROOTS = {
    "driver": os.path.join(EACDIR, "devirt_chains", "driver"),
    "bdll":   os.path.join(EACDIR, "devirt_chains", "bdll"),
    "adll":   os.path.join(EACDIR, "devirt_chains", "adll"),
}
OUT_MD = os.path.join(EACDIR, "CPU_FAULT_CATALOG.md")

_VMENTER_FILE = re.compile(r"DEVIRT_CHAIN_([0-9a-f]+)\.md$", re.IGNORECASE)
_HALT_FAULT = re.compile(r"\|\s*halt_reason\s*\|\s*`cpu_fault=\d+ \(disasm='([^']+)' va=(0x[0-9a-f]+)\)`")


def main() -> int:
    t0 = time.time()
    all_faults: Dict[str, List[Dict[str, Any]]] = {}
    for binary, root in CHAIN_ROOTS.items():
        faults: List[Dict[str, Any]] = []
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
            mf = _HALT_FAULT.search(text)
            if mf:
                faults.append({
                    "vmenter": vm,
                    "disasm":  mf.group(1),
                    "fault_va": int(mf.group(2), 16),
                })
        all_faults[binary] = faults
        print(f"[fault] {binary}: {len(faults)} cpu_fault halts", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC VMP Chain cpu_fault Catalog — native escape primitives\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every devirtualized chain whose halt_reason is `cpu_fault` — "
                 "Triton hit a native instruction it cannot symbolically "
                 "emulate.  This happens when the VMP chain transfers control "
                 "to a real hardware-dependent instruction that requires "
                 "actual CPU state.  These are **EAC's escape primitives** "
                 "— instructions the VMP body pivots to for real detection work.\n\n")
        fh.write("## Summary\n\n")
        fh.write("| binary | total chains | cpu_fault chains | % fault |\n")
        fh.write("|---|---:|---:|---:|\n")
        for binary in CHAIN_ROOTS:
            total = len([n for n in os.listdir(CHAIN_ROOTS[binary]) if n.endswith(".md")]) if os.path.isdir(CHAIN_ROOTS[binary]) else 0
            faults = all_faults.get(binary, [])
            pct = 100 * len(faults) / total if total else 0
            fh.write(f"| {binary} | {total} | {len(faults)} | {pct:.1f}% |\n")
        fh.write("\n")

        # Unique native instructions that caused faults
        for binary, faults in all_faults.items():
            if not faults:
                continue
            by_insn: Counter = Counter()
            by_va:   Counter = Counter()
            for f in faults:
                by_insn[f["disasm"]] += 1
                by_va[f["fault_va"]] += 1
            fh.write(f"## {binary} — {len(faults)} cpu_fault chains\n\n")
            fh.write(f"### Top-20 distinct fault instructions\n\n")
            fh.write("| disasm | occurrences | fault VA(s) |\n|---|---:|---|\n")
            for insn, cnt in by_insn.most_common(20):
                vas = sorted({f['fault_va'] for f in faults if f['disasm'] == insn})
                vas_s = ", ".join(f"`0x{v:x}`" for v in vas[:5])
                if len(vas) > 5:
                    vas_s += f"<br>_(…+{len(vas)-5})_"
                fh.write(f"| `{insn}` | {cnt} | {vas_s} |\n")
            fh.write("\n")
            fh.write(f"### Top-10 fault VAs (instruction sites EAC pivots to most)\n\n")
            fh.write("| fault VA | chains hitting it | representative disasm |\n|---|---:|---|\n")
            for va, cnt in by_va.most_common(10):
                rep_insn = next((f['disasm'] for f in faults if f['fault_va'] == va), "?")
                fh.write(f"| `0x{va:x}` | {cnt} | `{rep_insn}` |\n")
            fh.write("\n")

    print(f"[fault] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
