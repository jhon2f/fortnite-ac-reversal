#!/usr/bin/env python3
"""
call_graph.py — enumerate every `call` instruction in every EAC PE,
record (caller_VA, target_VA, kind) for each.  Direct calls get their
target computed.  Indirect calls (call rax / call [rip+disp]) record
the operand text.

Output: CALL_GRAPH.md
  - per-PE stats (direct vs indirect vs IAT)
  - top call-target hotspots (VAs called by the most sites)
  - complete edge list dumped to CALL_GRAPH_<binary>.txt
"""

from __future__ import annotations

import os
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List, Tuple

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
OUT_MD = os.path.join(EACDIR, "CALL_GRAPH.md")

IMAGE_SCN_MEM_EXECUTE = 0x20000000


def enumerate_calls(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    mode = PE_MODE.get(binary, CS_MODE_64)
    md = Cs(CS_ARCH_X86, mode)
    md.detail = True

    # Build IAT-VA → "dll!name" map
    iat_lookup: Dict[int, str] = {}
    if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        for entry in pe.DIRECTORY_ENTRY_IMPORT:
            dll = entry.dll.decode("ascii","replace") if entry.dll else "?"
            for imp in entry.imports:
                nm = imp.name.decode("ascii","replace") if imp.name else f"ord_{imp.ordinal}"
                iat_lookup[imp.address] = f"{dll}!{nm}"

    direct_calls: List[Tuple[int,int]] = []   # (caller_VA, target_VA)
    indirect_calls: List[Tuple[int,str]] = []  # (caller_VA, op_str)
    iat_calls: List[Tuple[int,int,str]] = []   # (caller_VA, iat_va, resolved_name)
    reg_indirect = 0
    total_calls = 0
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = base + s.VirtualAddress
        size = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
        if size <= 0:
            continue
        data = raw[s.PointerToRawData:s.PointerToRawData + size]
        for i in md.disasm(data, va_s):
            if i.mnemonic != "call":
                continue
            total_calls += 1
            if len(i.operands) != 1:
                continue
            op = i.operands[0]
            # X86_OP_IMM (direct)
            if op.type == 2:   # CS_OP_IMM
                direct_calls.append((i.address, op.imm))
                continue
            # X86_OP_REG (register indirect)
            if op.type == 1:   # CS_OP_REG
                reg_indirect += 1
                indirect_calls.append((i.address, i.op_str))
                continue
            # X86_OP_MEM (memory indirect, like [rip+disp])
            if op.type == 3:   # CS_OP_MEM
                mem = op.mem
                if mem.base == 0 and mem.index == 0:
                    # absolute ptr
                    target = mem.disp
                    if target in iat_lookup:
                        iat_calls.append((i.address, target, iat_lookup[target]))
                    else:
                        indirect_calls.append((i.address, i.op_str))
                elif mem.base != 0 and i.op_str.lower().startswith("qword ptr [rip"):
                    # RIP-relative
                    try:
                        target = i.address + i.size + mem.disp
                        if target in iat_lookup:
                            iat_calls.append((i.address, target, iat_lookup[target]))
                        else:
                            indirect_calls.append((i.address, i.op_str))
                    except Exception:
                        indirect_calls.append((i.address, i.op_str))
                else:
                    indirect_calls.append((i.address, i.op_str))
    return {
        "binary": binary,
        "total_calls": total_calls,
        "direct_calls": direct_calls,
        "indirect_calls": indirect_calls,
        "iat_calls": iat_calls,
        "reg_indirect_count": reg_indirect,
    }


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        print(f"[callgraph] {b}...", flush=True)
        r = enumerate_calls(b, p)
        reports.append(r)
        print(f"[callgraph]   total={r['total_calls']:,}  direct={len(r['direct_calls']):,}  "
              f"indirect={len(r['indirect_calls']):,}  IAT={len(r['iat_calls']):,}", flush=True)
        # Dump per-PE edge list
        with open(os.path.join(EACDIR, f"CALL_GRAPH_{b}.txt"), "w", encoding="utf-8") as fh:
            fh.write(f"# {b} call edges (caller_VA -> target_VA or indirect operand)\n")
            for caller, target in r["direct_calls"]:
                fh.write(f"direct  0x{caller:x} -> 0x{target:x}\n")
            for caller, iat_va, name in r["iat_calls"]:
                fh.write(f"IAT     0x{caller:x} -> 0x{iat_va:x} ({name})\n")
            for caller, ops in r["indirect_calls"]:
                fh.write(f"indir   0x{caller:x} -> {ops}\n")

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Call Graph — every `call` instruction in every PE\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Capstone linear-sweep over every exec section of every EAC PE.  "
                 "Every `call` instruction is recorded as direct / IAT (import-table-indirect) / indirect.\n\n")
        fh.write("| binary | total calls | direct | IAT-indirect | indirect (reg / mem) |\n")
        fh.write("|---|---:|---:|---:|---:|\n")
        tot = {"calls":0,"dir":0,"iat":0,"ind":0}
        for r in reports:
            dc, ic, ii = len(r["direct_calls"]), len(r["iat_calls"]), len(r["indirect_calls"])
            fh.write(f"| {r['binary']} | {r['total_calls']:,} | {dc:,} | {ic:,} | {ii:,} |\n")
            tot["calls"] += r["total_calls"]; tot["dir"] += dc; tot["iat"] += ic; tot["ind"] += ii
        fh.write(f"| **TOTAL** | **{tot['calls']:,}** | **{tot['dir']:,}** | **{tot['iat']:,}** | **{tot['ind']:,}** |\n\n")

        for r in reports:
            fh.write(f"## {r['binary']}\n\n")
            # Top call-target hotspots
            tgt_count = Counter(t for _, t in r["direct_calls"])
            fh.write(f"### Top-20 direct call-target hotspots (VAs called by the most distinct sites)\n\n")
            fh.write("| rank | target VA | callers |\n|---:|---|---:|\n")
            for rank, (va, n) in enumerate(tgt_count.most_common(20), 1):
                fh.write(f"| {rank} | `0x{va:x}` | {n} |\n")
            fh.write("\n")
            if r["iat_calls"]:
                # Which IAT entries get called most
                iat_count = Counter(name for _, _, name in r["iat_calls"])
                fh.write(f"### Top-20 IAT-called externals\n\n")
                fh.write("| rank | import | call sites |\n|---:|---|---:|\n")
                for rank, (name, n) in enumerate(iat_count.most_common(20), 1):
                    fh.write(f"| {rank} | `{name}` | {n} |\n")
                fh.write("\n")
            fh.write(f"Full edge list: `CALL_GRAPH_{r['binary']}.txt`  "
                     f"({len(r['direct_calls'])+len(r['iat_calls'])+len(r['indirect_calls']):,} total edges)\n\n")

    print(f"[callgraph] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
