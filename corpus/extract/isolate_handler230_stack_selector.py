#!/usr/bin/env python3
"""Isolate handler 230's path-selecting stack bytes with independent replay."""

from __future__ import annotations

import json
import struct
from pathlib import Path
from typing import Any

from replay_driverentry_states import HandlerReplayer, STACK_BASE, STACK_SIZE

ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = ROOT / "extract" / "driverentry_stack229_state.bin"
STACK_PATH = Path(str(STATE_PATH) + ".stack.bin")
OUTPUT_PATH = ROOT / "extract" / "driverentry_handler230_stack_selector.json"
ENTRY = 0x141B3533F
FINAL_JMP = 0x141B36D6F
LOOP_NEXT = 0x14043164D
EXIT_NEXT = 0x14040FECD
PAGE_START = 0x1FF000
PAGE_END = 0x200000


def replay(state: bytes, stack: bytes) -> dict[str, Any]:
    result = HandlerReplayer(ENTRY, FINAL_JMP).run(state, stack=stack)
    return {
        key: (f"0x{value:X}" if isinstance(value, int) else value)
        for key, value in result.items()
    }


def zero_range(stack: bytes, start: int, end: int) -> bytes:
    mutated = bytearray(stack)
    mutated[start:end] = b"\x00" * (end - start)
    return bytes(mutated)


def main() -> int:
    state = STATE_PATH.read_bytes()
    stack = STACK_PATH.read_bytes()
    baseline = replay(state, stack)
    zeroed = replay(state, bytes(STACK_SIZE))
    if baseline["next"] != f"0x{LOOP_NEXT:X}" or zeroed["next"] != f"0x{EXIT_NEXT:X}":
        raise ValueError(f"unexpected baseline/zeroed results: {baseline} / {zeroed}")

    trials: list[dict[str, Any]] = [
        {"operation": "captured baseline", **baseline},
        {"operation": "zero full stack", **zeroed},
    ]
    lo = PAGE_START
    hi = PAGE_END
    while hi - lo > 8:
        mid = (lo + hi) // 2
        result = replay(state, zero_range(stack, lo, mid))
        next_value = int(result["next"], 16)
        trials.append(
            {
                "operation": "zero left half",
                "start": f"0x{lo:X}",
                "end": f"0x{mid:X}",
                **result,
            }
        )
        if next_value == LOOP_NEXT:
            lo = mid
        elif next_value == EXIT_NEXT:
            hi = mid
        else:
            raise ValueError(
                f"non-monotone selector search at 0x{lo:X}/0x{mid:X}: {result}"
            )

    candidate_offset = lo
    candidate_address = STACK_BASE + candidate_offset
    candidate_bytes = stack[candidate_offset : candidate_offset + 8]
    candidate_value = struct.unpack("<Q", candidate_bytes)[0]
    qword_result = replay(state, zero_range(stack, candidate_offset, candidate_offset + 8))
    trials.append(
        {
            "operation": "zero candidate qword",
            "offset": f"0x{candidate_offset:X}",
            **qword_result,
        }
    )
    if int(qword_result["next"], 16) != EXIT_NEXT:
        raise ValueError(f"candidate qword does not reproduce exit: {qword_result}")

    byte_results = []
    for index in range(8):
        result = replay(state, zero_range(stack, candidate_offset + index, candidate_offset + index + 1))
        byte_results.append(
            {
                "address": f"0x{candidate_address + index:X}",
                "original": f"0x{candidate_bytes[index]:02X}",
                "next": result["next"],
                "slot_198": result["slot_198"],
                "error": result["error"],
            }
        )

    exit_bytes = [index for index, row in enumerate(byte_results) if row["next"] == f"0x{EXIT_NEXT:X}"]
    if exit_bytes != [2]:
        raise ValueError(f"unexpected single-byte exit set: {exit_bytes}")
    selector_offset = candidate_offset + exit_bytes[0]
    selector_sweep = []
    for value in (0, 1, 0x61, 0x64, 0x65, 0x66, 0x78, 0xFF):
        mutated = bytearray(stack)
        mutated[selector_offset] = value
        result = replay(state, bytes(mutated))
        selector_sweep.append(
            {
                "value": f"0x{value:02X}",
                "next": result["next"],
                "slot_198": result["slot_198"],
                "error": result["error"],
            }
        )

    report = {
        "entry": f"0x{ENTRY:X}",
        "selector_address": f"0x{STACK_BASE + selector_offset:X}",
        "selector_value_sweep": selector_sweep,
        "loop_next": f"0x{LOOP_NEXT:X}",
        "exit_next": f"0x{EXIT_NEXT:X}",
        "candidate_address": f"0x{candidate_address:X}",
        "candidate_offset": f"0x{candidate_offset:X}",
        "candidate_original_bytes_le": candidate_bytes.hex(),
        "candidate_original_qword": f"0x{candidate_value:016X}",
        "qword_zero_result": qword_result,
        "single_byte_results": byte_results,
        "trials": trials,
        "scope": (
            "Synthetic captured VMPLift state only. Binary search assumes the observed "
            "loop/exit monotonicity seen in each recorded trial; it is not a live-memory claim."
        ),
    }
    OUTPUT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(
        f"PASS candidate=0x{candidate_address:X} original=0x{candidate_value:016X} "
        f"qword_zero_next={qword_result['next']} trials={len(trials) + len(byte_results)}"
    )
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
