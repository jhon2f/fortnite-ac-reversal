#!/usr/bin/env python3
"""Trace the second synthetic IOCTL native target to its captured VM producer."""
from __future__ import annotations

import json
import struct
from pathlib import Path
from types import SimpleNamespace

from unicorn import UC_HOOK_MEM_WRITE
from unicorn.x86_const import UC_X86_REG_RIP

from lift_captured_handler import load_extra
from replay_driverentry_states import HandlerReplayer

ROOT = Path(__file__).resolve().parent.parent
PRODUCER_STATE = ROOT / "extract" / "ioctl_slot_probe.bin"  # internal index 14
BRIDGE_STATE = ROOT / "extract" / "ioctl_bridge15_state.bin"  # internal index 15
OUT = ROOT / "extract" / "ioctl_second_bridge_trace.json"
SLOT = 0x7FFFFB58
TARGET = 0x8962BFAF5BB97D89
FIRST_BRIDGE = 0x14014FF6F
A = 0xCCAD7D10F7A01D2D
B = 0xA86E27F28AC9DCF1


def capture_parts(path: Path) -> tuple[bytes, bytes, bytes, dict[int, bytes]]:
    extra, _ = load_extra(SimpleNamespace(state=path), "captured")
    return (
        path.read_bytes(),
        Path(str(path) + ".stack.bin").read_bytes(),
        Path(str(path) + ".image.bin").read_bytes(),
        extra,
    )


def main() -> None:
    # In the tracer's kGprs order, RSP is field 8 including the address field.
    bridge_trace = Path(str(BRIDGE_STATE) + ".trace.txt").read_text().splitlines()
    call_row = next(row for row in bridge_trace if row.startswith("14039ffdb "))
    rsp = int(call_row.split()[8], 16)
    assert rsp + 8 == SLOT
    bridge_stack = Path(str(BRIDGE_STATE) + ".stack.bin").read_bytes()
    assert struct.unpack_from("<Q", bridge_stack, SLOT - 0x7FE00000)[0] == TARGET

    state, stack, image, extra = capture_parts(PRODUCER_STATE)
    baseline_input = struct.unpack_from("<Q", state, 0x1A8)[0]
    assert baseline_input == 0xBB5C03405A2DB1D5

    replayer = HandlerReplayer(0x140EA3788, 0x140EA4409)
    writes = []

    def watch(uc, _access, address: int, size: int, value: int, _user) -> None:
        if address < SLOT + 8 and address + size > SLOT:
            writes.append({
                "writer": uc.reg_read(UC_X86_REG_RIP),
                "address": address,
                "size": size,
                "value": value & ((1 << (size * 8)) - 1),
            })

    replayer.uc.hook_add(UC_HOOK_MEM_WRITE, watch)
    baseline = replayer.run(state, {0x1A8: baseline_input}, stack=stack,
                            image=image, extra_memory=extra)
    assert baseline["error"] is None and baseline["next"] == 0x14039FFCB
    assert len(writes) == 1
    assert writes[0]["writer"] == 0x140EA4008
    assert writes[0]["address"] == SLOT and writes[0]["size"] == 8
    assert writes[0]["value"] == TARGET
    print(f"PASS writer 0x140EA4008 -> {SLOT:#x} = {TARGET:#x}")

    # value: (target, next, error substring or None)
    expected = {
        baseline_input: (TARGET, 0x14039FFCB, None),
        0: (FIRST_BRIDGE, 0x1404757EE, None),
        1: (FIRST_BRIDGE, 0x1404757EE, None),
        B - 1: (FIRST_BRIDGE, 0x1404757EE, None),
        B: (FIRST_BRIDGE, 0x1404757EE, None),
        B + 1: (FIRST_BRIDGE, None, "UC_ERR_WRITE_UNMAPPED"),
        A - 1: (FIRST_BRIDGE, None, "UC_ERR_WRITE_UNMAPPED"),
        A: (FIRST_BRIDGE, None, "UC_ERR_WRITE_UNMAPPED"),
        A + 1: (FIRST_BRIDGE, 0x1404757EE, None),
        0xFFFFFFFFFFFFFFFF: (FIRST_BRIDGE, 0x1403AEACC, None),
    }
    rows = []
    for value, (expected_target, expected_next, expected_error) in expected.items():
        run = HandlerReplayer(0x140EA3788, 0x140EA4409)
        result = run.run(state, {0x1A8: value}, stack=stack,
                         image=image, extra_memory=extra)
        target = struct.unpack("<Q", run.uc.mem_read(SLOT, 8))[0]
        error = result["error"]
        assert target == expected_target, (hex(value), hex(target))
        if expected_next is not None:
            assert result["next"] == expected_next, (hex(value), result)
        if expected_error is None:
            assert error is None, (hex(value), error)
        else:
            assert error and expected_error in error, (hex(value), error)
        rows.append({
            "input_1a8": f"0x{value:016X}",
            "target": f"0x{target:016X}",
            "next": f"0x{result['next']:X}",
            "error": error,
        })
        print(f"PASS +1A8={value:#x} target={target:#x} error={error}")

    report = {
        "scope": "captured synthetic top-level IOCTL handler 14 and bridge 15",
        "bridge_call": "0x14039FFDB",
        "target_slot": f"0x{SLOT:X}",
        "producer": {
            "handler": "0x140EA3788",
            "local_writer": "0x140EA38D7: mov [rbp-0x58], rdx",
            "stack_writer": "0x140EA4008: mov [rcx+rsi], rax",
            "source_local": "[rbp-0x58]",
            "baseline_input_1a8": f"0x{baseline_input:016X}",
            "baseline_target": f"0x{TARGET:016X}",
        },
        "thresholds": {"A": f"0x{A:X}", "B": f"0x{B:X}", "B_plus_1": f"0x{B + 1:X}"},
        "passed": len(rows) + 1,
        "failed": 0,
        "mutations": rows,
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"[+] {len(rows) + 1}/{len(rows) + 1} PASS; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
