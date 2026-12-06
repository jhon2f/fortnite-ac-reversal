#!/usr/bin/env python3
"""
indirect_jumps.py — enumerate every indirect jmp/call in every x64 EAC PE.
These are the dispatcher instructions that implement VMP's handler-chain
and runtime API resolution.

Classifies by:
  jmp rax / jmp rcx / etc  -> register-indirect
  jmp qword ptr [rax+...]  -> memory-indirect (dispatch table)
  jmp qword ptr [rip+disp] -> IAT-like tail-call
  call rax / call rcx etc  -> register-indirect call
  call qword ptr [rbp-..]  -> stack-indirect call

Output: INDIRECT_JUMPS.md
"""

from __future__ import annotations

import os
import re
import sys
import time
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
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
PE_MODE = {"svc": CS_MODE_32}
OUT_MD = os.path.join(EACDIR, "INDIRECT_JUMPS.md")

IMAGE_SCN_MEM_EXECUTE = 0x20000000


def enumerate_indirects(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    mode = PE_MODE.get(binary, CS_MODE_64)
    md = Cs(CS_ARCH_X86, mode)
    md.detail = False

    reg_jmp: Counter = Counter()        # reg -> count
    mem_jmp_reg_base: Counter = Counter()  # base-reg -> count (memory-indirect)
    mem_jmp_rip: int = 0                # RIP-relative count
    reg_call: Counter = Counter()
    mem_call_reg_base: Counter = Counter()
    total_jmp = 0
    total_call = 0

    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = base + s.VirtualAddress
        size = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
        if size <= 0:
            continue
        data = raw[s.PointerToRawData:s.PointerToRawData + size]
        for i in md.disasm(data, va_s):
            if i.mnemonic == "jmp":
                total_jmp += 1
                op = i.op_str.strip()
                # register-indirect: jmp rax / r11 / etc
                if re.fullmatch(r"[a-z0-9]+", op) and op not in ("rip",):
                    reg_jmp[op] += 1
                elif op.startswith("qword ptr "):
                    inner = op[len("qword ptr "):].strip()
                    if inner.startswith("[rip"):
                        mem_jmp_rip += 1
                    elif inner.startswith("["):
                        # extract base reg
                        m = re.match(r"\[([a-z0-9]+)", inner)
                        if m:
                            mem_jmp_reg_base[m.group(1)] += 1
            elif i.mnemonic == "call":
                total_call += 1
                op = i.op_str.strip()
                if re.fullmatch(r"[a-z0-9]+", op) and op not in ("rip",):
                    reg_call[op] += 1
                elif op.startswith("qword ptr "):
                    inner = op[len("qword ptr "):].strip()
                    if inner.startswith("[rip"):
                        pass  # already counted in CALL_GRAPH
                    elif inner.startswith("["):
                        m = re.match(r"\[([a-z0-9]+)", inner)
                        if m:
                            mem_call_reg_base[m.group(1)] += 1
    return {
        "binary": binary,
        "total_jmp": total_jmp, "total_call": total_call,
        "reg_jmp": dict(reg_jmp),
        "mem_jmp_reg_base": dict(mem_jmp_reg_base),
        "mem_jmp_rip": mem_jmp_rip,
        "reg_call": dict(reg_call),
        "mem_call_reg_base": dict(mem_call_reg_base),
    }


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        print(f"[ijmp] {b}...", flush=True)
        r = enumerate_indirects(b, p)
        reports.append(r)
        reg_total = sum(r["reg_jmp"].values())
        mem_total = sum(r["mem_jmp_reg_base"].values()) + r["mem_jmp_rip"]
        call_reg = sum(r["reg_call"].values())
        call_mem = sum(r["mem_call_reg_base"].values())
        print(f"[ijmp]   {r['total_jmp']:,} jmp total, {reg_total:,} reg-indirect, {mem_total:,} mem-indirect, "
              f"{call_reg:,} reg-call, {call_mem:,} stack-call", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Indirect Jump/Call — Dispatcher Surface Byte-Enumerated\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every indirect-branch instruction in every EAC PE, by kind "
                 "and register.  These are the instructions that implement "
                 "VMP's dispatcher-chain and runtime API resolution — the "
                 "control-flow surface no static disassembler can follow.\n\n")

        fh.write("## Per-PE summary\n\n")
        fh.write("| binary | total jmp | reg-jmp | mem-jmp | RIP-jmp | reg-call | stack-call |\n")
        fh.write("|---|---:|---:|---:|---:|---:|---:|\n")
        tot = {"j":0,"rj":0,"mj":0,"rpj":0,"rc":0,"mc":0}
        for r in reports:
            rj = sum(r["reg_jmp"].values())
            mj = sum(r["mem_jmp_reg_base"].values())
            rpj = r["mem_jmp_rip"]
            rc = sum(r["reg_call"].values())
            mc = sum(r["mem_call_reg_base"].values())
            fh.write(f"| {r['binary']} | {r['total_jmp']:,} | {rj:,} | {mj:,} | {rpj:,} | {rc:,} | {mc:,} |\n")
            tot["j"] += r["total_jmp"]; tot["rj"] += rj; tot["mj"] += mj; tot["rpj"] += rpj; tot["rc"] += rc; tot["mc"] += mc
        fh.write(f"| **TOTAL** | **{tot['j']:,}** | **{tot['rj']:,}** | **{tot['mj']:,}** | **{tot['rpj']:,}** | **{tot['rc']:,}** | **{tot['mc']:,}** |\n\n")

        # Per-binary dispatcher-register breakdown
        for r in reports:
            if not any([r["reg_jmp"], r["mem_jmp_reg_base"], r["reg_call"], r["mem_call_reg_base"]]):
                continue
            fh.write(f"## {r['binary']}\n\n")
            if r["reg_jmp"]:
                fh.write("### Register-indirect jmp (VMP dispatcher)\n\n")
                fh.write("| reg | count |\n|---|---:|\n")
                for reg, cnt in sorted(r["reg_jmp"].items(), key=lambda kv: -kv[1]):
                    fh.write(f"| `{reg}` | {cnt:,} |\n")
                fh.write("\n")
            if r["mem_jmp_reg_base"] or r["mem_jmp_rip"]:
                fh.write("### Memory-indirect jmp (dispatch table)\n\n")
                fh.write("| base reg | count |\n|---|---:|\n")
                for reg, cnt in sorted(r["mem_jmp_reg_base"].items(), key=lambda kv: -kv[1]):
                    fh.write(f"| `[{reg} + …]` | {cnt:,} |\n")
                if r["mem_jmp_rip"]:
                    fh.write(f"| `[rip + disp]` | {r['mem_jmp_rip']:,} |\n")
                fh.write("\n")
            if r["reg_call"]:
                fh.write("### Register-indirect call (dynamic API resolution)\n\n")
                fh.write("| reg | count |\n|---|---:|\n")
                for reg, cnt in sorted(r["reg_call"].items(), key=lambda kv: -kv[1]):
                    fh.write(f"| `{reg}` | {cnt:,} |\n")
                fh.write("\n")
            if r["mem_call_reg_base"]:
                fh.write("### Stack/base-indirect call\n\n")
                fh.write("| base reg | count |\n|---|---:|\n")
                for reg, cnt in sorted(r["mem_call_reg_base"].items(), key=lambda kv: -kv[1]):
                    fh.write(f"| `[{reg} + …]` | {cnt:,} |\n")
                fh.write("\n")

    print(f"[ijmp] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
