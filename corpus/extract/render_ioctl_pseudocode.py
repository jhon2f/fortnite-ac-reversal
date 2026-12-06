#!/usr/bin/env python3
"""Convert a VMPLift operation stream into a readable state-transition listing."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IN = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "extract" / "vmplift_ioctl_devirt" / "devirt.vasm"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "IOCTL_DISPATCHER_PSEUDOCODE.md"
TITLE = sys.argv[3] if len(sys.argv) > 3 else "EAC VMP Path — Recovered State-Transition Pseudocode"

lines = IN.read_text().splitlines()
ops = []
for line in lines:
    m = re.match(r"\s+(\w+)(?:\s+imm=(0x[0-9a-f]+))?(?:\s+vip=(0x[0-9a-f]+))?\s+@((?:0x)?[0-9a-fA-F]+)", line)
    if m:
        ops.append({"op": m.group(1), "imm": m.group(2), "vip": m.group(3), "handler": m.group(4)})

out = [
    f"# {TITLE}",
    "",
    f"This is a readable reconstruction of the {len(ops)} classified operations in the current concrete path.",
    "",
    "| Step | Operation | Immediate / State | Handler |",
    "|---:|---|---|---|",
]
for i, op in enumerate(ops):
    state = op["imm"] or op["vip"] or "—"
    out.append(f"| {i} | `{op['op']}` | `{state}` | `{op['handler']}` |")

out += [
    "",
    "## C-like reconstruction",
    "",
    "The operation stream is the VM's state machine, not ordinary x64. A close pseudocode rendering is:",
    "",
    "```c",
    "void ioctl_dispatcher_vm(void) {",
]
for i, op in enumerate(ops):
    state = op["imm"] or op["vip"] or "0"
    switch = {
        "add": f"    state = state + {state};",
        "sub": f"    state = state - {state};",
        "xor": f"    state = state ^ {state};",
        "nor": f"    state = ~(state | {state});",
        "calc_jmp": "    // compute next handler from current state",
        "vmexit": "    return;",
        "fetch": f"    // fetch immediate {state}",
    }
    out.append(f"    // step {i} @ {op['handler']}")
    out.append(switch.get(op["op"], f"    // {op['op']} {state}"))
out += ["}", "```", "", "**Limit:** this is a single concrete path. It does not describe other IOCTL-specific inputs."]

OUT.write_text("\n".join(out), encoding="utf-8")
print(f"[+] wrote {OUT} with {len(ops)} operations")
