#!/usr/bin/env python3
"""Summarize instruction-level semantics for handlers in VMPLift traces."""
import json
import re
import sys
from collections import Counter
from pathlib import Path
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
TRACE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "extract" / "vmplift_ioctl_dispatcher" / "vip_trace.json"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "VMP_HANDLER_SEMANTICS.md"

pe = pefile.PE(str(DRIVER), fast_load=True)
base = pe.OPTIONAL_HEADER.ImageBase
raw = DRIVER.read_bytes()
md = Cs(CS_ARCH_X86, CS_MODE_64)

trace = json.loads(TRACE.read_text())
handlers = []
for step in trace.get("trace", []):
    va = int(step["handler"], 16) if isinstance(step["handler"], str) else step["handler"]
    if va not in handlers:
        handlers.append(va)


def summarize(va):
    rva = va - base
    try:
        off = pe.get_offset_from_rva(rva)
    except Exception:
        return {"va": va, "error": "unmapped"}
    insns = []
    for ins in md.disasm(raw[off:off + 512], va):
        insns.append(ins)
        if ins.mnemonic in ("ret", "jmp") or ins.mnemonic.startswith("call"):
            # Keep calls in the trace but stop at unconditional control flow.
            if ins.mnemonic in ("ret", "jmp"):
                break
    ops = Counter(i.mnemonic for i in insns)
    calls = [f"0x{i.address:X}: {i.mnemonic} {i.op_str}" for i in insns if i.mnemonic == "call"]
    privileged = [f"0x{i.address:X}: {i.mnemonic} {i.op_str}" for i in insns
                  if i.mnemonic in ("rdtsc", "rdtscp", "rdmsr", "wrmsr", "cpuid", "invd", "wbinvd",
                                    "sidt", "sgdt", "sldt", "smsw", "rdpmc", "swapgs", "syscall")]
    mem_reads = [i for i in insns if "[" in i.op_str and i.mnemonic.startswith("mov")]
    return {
        "va": va,
        "count": len(insns),
        "ops": dict(ops.most_common()),
        "calls": calls,
        "privileged": privileged,
        "first": [f"0x{i.address:X}: {i.mnemonic} {i.op_str}" for i in insns[:8]],
    }

summaries = [summarize(va) for va in handlers]

lines = [
    "# EAC VMP Handler Semantics — IOCTL Dispatcher Path",
    "",
    f"Handlers traced: {len(handlers)}",
    "",
]
for s in summaries:
    lines += [f"## `0x{s['va']:X}`", ""]
    if "error" in s:
        lines += [s["error"], ""]
        continue
    lines += [
        f"- Instructions decoded: {s['count']}",
        f"- Opcode histogram: {', '.join(f'{k}={v}' for k, v in s['ops'].items())}",
        "",
        "First instructions:",
        "```asm",
        *s["first"],
        "```",
        "",
    ]
    if s["calls"]:
        lines += ["Calls:", "```asm", *s["calls"], "```", ""]
    if s["privileged"]:
        lines += ["Privileged/timing instructions:", "```asm", *s["privileged"], "```", ""]

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"[+] wrote {OUT} with {len(handlers)} handlers")
