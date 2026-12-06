#!/usr/bin/env python3
"""Prove handler 230's zero/nonzero selector formulas over the full uint16 domain."""

from __future__ import annotations

import json
import time
from pathlib import Path

import z3

import lift_handler230_selector as lifter

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = ROOT / "extract" / "driverentry_handler230_selector_proof.json"


def prove(
    name: str,
    expression: z3.BitVecRef,
    zero_value: int,
    nonzero_value: int,
) -> dict[str, object]:
    selector = z3.BitVec("selector", 16)
    expected = z3.If(
        selector == 0,
        z3.BitVecVal(zero_value, 64),
        z3.BitVecVal(nonzero_value, 64),
    )
    solver = z3.SolverFor("QF_BV")
    solver.set(timeout=240_000)
    solver.add(expression != expected)
    started = time.monotonic()
    answer = solver.check()
    elapsed = time.monotonic() - started
    record: dict[str, object] = {
        "output": name,
        "domain": "all 65,536 uint16 selector values",
        "zero_result": f"0x{zero_value:X}",
        "nonzero_result": f"0x{nonzero_value:X}",
        "negated_equivalence_check": str(answer),
        "seconds": round(elapsed, 3),
    }
    if answer == z3.unsat:
        record["proven"] = True
    else:
        record["proven"] = False
        record["reason_or_model"] = (
            str(solver.model()) if answer == z3.sat else solver.reason_unknown()
        )
    print(f"{name}: {answer} in {elapsed:.3f}s", flush=True)
    return record


def main() -> int:
    state = lifter.STATE_PATH.read_bytes()
    stack = lifter.STACK_PATH.read_bytes()
    formula, slot_expression, next_expression = lifter.lift(state, stack)
    records = [
        prove(
            "slot_198",
            slot_expression,
            0xD7A2BD917B619159,
            0xA25E9ABDACB3E7BA,
        ),
        prove("next_target", next_expression, 0x14040FECD, 0x14043164D),
    ]
    report = {
        "entry": lifter.ENTRY and f"0x{lifter.ENTRY:X}",
        "selector_address": f"0x{lifter.SELECTOR:X}",
        "baseline": formula["baseline"],
        "method": (
            "For each output, QF_BV solver checks expression != "
            "If(selector == 0, zero_result, nonzero_result). UNSAT proves equivalence."
        ),
        "results": records,
        "scope": (
            "Exact for the Triton expression derived from the captured synthetic context, "
            "GPRs, and stack. Ten Unicorn samples independently match. Other memory states "
            "and live-driver execution are outside this proof."
        ),
    }
    passed = all(record["proven"] for record in records)
    report["passed"] = passed
    OUTPUT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"{'PASS' if passed else 'FAIL'} wrote {OUTPUT_PATH}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
