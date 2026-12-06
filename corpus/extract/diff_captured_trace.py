#!/usr/bin/env python3
"""Diff VMPLift and captured-state Unicorn pre-instruction register traces."""

from __future__ import annotations

import argparse
import json
import struct
import sys
from pathlib import Path

from unicorn import UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_EFLAGS

from lift_captured_handler import load_extra, load_image, load_stack
from replay_driverentry_states import HandlerReplayer, REG_IDS, REG_NAMES

COLUMNS = ["rip", *REG_NAMES, "eflags"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entry", type=lambda value: int(value, 0), required=True)
    parser.add_argument("--final-jmp", type=lambda value: int(value, 0), required=True)
    parser.add_argument("--state", type=Path, required=True)
    parser.add_argument("--expected-next", type=lambda value: int(value, 0))
    parser.add_argument("--output", type=Path)
    return parser.parse_args()


def read_trace(path: Path) -> list[list[int]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        values = [int(value, 16) for value in line.split()]
        if len(values) != len(COLUMNS):
            raise ValueError(f"bad trace row in {path}: {len(values)} columns")
        rows.append(values)
    return rows


def main() -> int:
    args = parse_args()
    state = args.state.read_bytes()
    loader_args = argparse.Namespace(
        state=args.state,
        stack=None,
        zero_stack=False,
        image=None,
        static_image=False,
    )
    stack, _stack_mode, _stack_path = load_stack(loader_args)
    image, image_mode, _image_path = load_image(loader_args)
    extra, _extra_path = load_extra(loader_args, image_mode)
    replay_trace_path = Path(str(args.state) + ".replay.trace.txt")

    replayer = HandlerReplayer(args.entry, args.final_jmp)
    with replay_trace_path.open("w", encoding="utf-8") as trace_file:
        def on_code(uc, address, _size, _user_data) -> None:
            values = [uc.reg_read(reg_id) for reg_id in REG_IDS]
            flags = uc.reg_read(UC_X86_REG_EFLAGS)
            trace_file.write(
                f"{address:x} " + " ".join(f"{value:x}" for value in values) + f" {flags:x}\n"
            )

        replayer.uc.hook_add(UC_HOOK_CODE, on_code)
        result = replayer.run(state, stack=stack, image=image, extra_memory=extra)

    actual = read_trace(Path(str(args.state) + ".trace.txt"))
    replay = read_trace(replay_trace_path)
    first = None
    for index in range(min(len(actual), len(replay))):
        differences = [
            {
                "field": COLUMNS[column],
                "vmplift": f"0x{actual[index][column]:X}",
                "replay": f"0x{replay[index][column]:X}",
            }
            for column in range(len(COLUMNS))
            if actual[index][column] != replay[index][column]
        ]
        if differences:
            first = {"instruction_index": index, "differences": differences}
            break
    if first is None and len(actual) != len(replay):
        first = {
            "instruction_index": min(len(actual), len(replay)),
            "differences": [{"field": "trace_length", "vmplift": len(actual), "replay": len(replay)}],
        }

    report = {
        "entry": f"0x{args.entry:X}",
        "vmplift_trace_rows": len(actual),
        "replay_trace_rows": len(replay),
        "first_divergence": first,
        "replay_result": {
            key: f"0x{value:X}" if isinstance(value, int) else value
            for key, value in result.items()
        },
        "expected_next": (
            None if args.expected_next is None else f"0x{args.expected_next:X}"
        ),
        "vmplift_trace": str(Path(str(args.state) + ".trace.txt")),
        "replay_trace": str(replay_trace_path),
    }
    output = args.output or Path(str(args.state) + ".trace_diff.json")
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if first is not None:
        print(f"DIVERGENCE index={first['instruction_index']}")
        for difference in first["differences"]:
            print(
                f"  {difference['field']}: vmplift={difference['vmplift']} "
                f"replay={difference['replay']}"
            )
    else:
        print("PASS traces identical")
    print(f"wrote {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
