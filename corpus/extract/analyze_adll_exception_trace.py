#!/usr/bin/env python3
"""Verify the terminal instruction and zero divisor in adll exception traces."""

from __future__ import annotations

import json
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

from replay_driverentry_states import REG_NAMES

ROOT = Path(__file__).resolve().parent.parent
TRACE_PATHS = [
    ROOT / "extract" / "adll_a2_exception_state.bin.trace.txt",
    ROOT / "extract" / "adll_e0_exception_state.bin.trace.txt",
]
OUTPUT_PATH = ROOT / "extract" / "adll_exception_trace_proof.json"
EXPECTED_RIP = 0x180006220
COLUMNS = ["rip", *REG_NAMES, "eflags"]


def analyze(path: Path, pe: pefile.PE, raw: bytes, md: Cs) -> dict[str, object]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        raise ValueError(f"empty trace {path}")
    rows = [[int(value, 16) for value in line.split()] for line in lines]
    for row in rows:
        if len(row) != len(COLUMNS):
            raise ValueError(f"bad trace column count in {path}")
    terminal = dict(zip(COLUMNS, rows[-1]))
    if terminal["rip"] != EXPECTED_RIP or terminal["r11"] != 0:
        raise ValueError(f"unexpected terminal state in {path}: {terminal}")
    offset = pe.get_offset_from_rva(EXPECTED_RIP - pe.OPTIONAL_HEADER.ImageBase)
    instruction = next(md.disasm(raw[offset : offset + 16], EXPECTED_RIP))
    disassembly = f"{instruction.mnemonic} {instruction.op_str}"
    if disassembly != "div r11":
        raise ValueError(f"unexpected terminal instruction {disassembly}")
    return {
        "trace": str(path),
        "rows": len(rows),
        "terminal_rip": f"0x{EXPECTED_RIP:X}",
        "terminal_instruction": disassembly,
        "r11": "0x0",
        "terminal_state": {name: f"0x{value:X}" for name, value in terminal.items()},
    }


def main() -> int:
    raw = (ROOT / "EasyAntiCheat.packed (1).dll").read_bytes()
    pe = pefile.PE(data=raw, fast_load=True)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    try:
        results = [analyze(path, pe, raw, md) for path in TRACE_PATHS]
    finally:
        pe.close()
    report = {
        "results": results,
        "conclusion": (
            "Both captured VMPLift exception paths terminate at div r11 with r11=0. "
            "This is a zero-divisor exception at 0x180006220, not evidence of a detection verdict."
        ),
        "scope": "Captured synthetic VMPLift executions only; no live exception is claimed.",
    }
    OUTPUT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS traces={len(results)} terminal=0x{EXPECTED_RIP:X}: div r11, r11=0")
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
