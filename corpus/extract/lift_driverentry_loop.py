#!/usr/bin/env python3
"""Lift the DriverEntry loop handler with +0x1B0 symbolic and fault-aware checks."""

from __future__ import annotations

import json
import struct
from pathlib import Path
from typing import Any

import z3
from triton import (
    ARCH,
    EXCEPTION,
    MODE,
    Instruction,
    MemoryAccess,
    TritonContext,
)

from devirt_triton import PEImage
from lift_driverentry_handler230 import evaluate, parse_expression
from replay_driverentry_states import HandlerReplayer, REG_NAMES

ROOT = Path(__file__).resolve().parent.parent
ENTRY = 0x140BFC0CD
FINAL_JMP = 0x140BFE06C
STATE_PATH = ROOT / "extract" / "driverentry_loop_state.bin"
OUTPUT_PATH = ROOT / "extract" / "driverentry_loop_formula.json"
STACK_BASE = 0x7FE00000
STACK_SIZE = 0x200000
EXPECTED_CONTROL = 0xFA2D175FA22EB841
EXPECTED_NEXT = 0x1403C595C
TEST_VALUES = (
    None,
    0,
    1,
    2,
    0xFF,
    0x10000,
    0x100000000,
    0x7FFFFFFFFFFFFFFF,
    0x8000000000000000,
    0xFFFFFFFFFFFFFFFF,
    0x795DEE658E7DB536,
    0x795DEE658E7DB537,
    0x795DEE658E7DB538,
    0xCA885DB977BA783C,
    0xCA885DB977BA783D,
    0xCA885DB977BA783E,
    EXPECTED_CONTROL - 1,
    EXPECTED_CONTROL + 1,
)


def lift(state: bytes) -> tuple[dict[str, Any], z3.BitVecRef, z3.BitVecRef]:
    if len(state) != 0x240:
        raise ValueError(f"unexpected state size {len(state)}")
    context = state[:0x1C0]
    registers = struct.unpack("<16Q", state[0x1C0:])
    values = dict(zip(REG_NAMES, registers))
    context_address = values["r12"]

    image = PEImage.load(str(ROOT / "EasyAntiCheat_EOS.sys"))
    ctx = TritonContext(ARCH.X86_64)
    ctx.setMode(MODE.ALIGNED_MEMORY, True)
    ctx.setMode(MODE.CONSTANT_FOLDING, True)
    ctx.setMode(MODE.AST_OPTIMIZATIONS, True)
    for section_va, _size, data, _name in image.sections:
        ctx.setConcreteMemoryAreaValue(section_va, data)
    ctx.setConcreteMemoryAreaValue(STACK_BASE, b"\x00" * STACK_SIZE)
    ctx.setConcreteMemoryAreaValue(context_address, context)
    for name, value in values.items():
        ctx.setConcreteRegisterValue(getattr(ctx.registers, name), value)
    ctx.setConcreteRegisterValue(ctx.registers.rip, ENTRY)
    ctx.symbolizeMemory(MemoryAccess(context_address + 0x1B0, 8), "input0")

    steps = 0
    while steps < 4096:
        rip = int(ctx.getConcreteRegisterValue(ctx.registers.rip))
        if rip == FINAL_JMP:
            break
        opcode = image.read(rip, 16)
        if opcode is None:
            opcode = bytes(ctx.getConcreteMemoryAreaValue(rip, 16))
        instruction = Instruction()
        instruction.setOpcode(opcode)
        instruction.setAddress(rip)
        exception = ctx.processing(instruction)
        if exception != EXCEPTION.NO_FAULT:
            raise ValueError(
                f"Triton fault {exception} at 0x{rip:X}: {instruction.getDisassembly()}"
            )
        steps += 1
    else:
        raise ValueError("Triton step limit reached")

    control_access = MemoryAccess(context_address + 0x1B0, 8)
    control_ast = ctx.getAstContext().unroll(ctx.getMemoryAst(control_access))
    next_ast = ctx.getAstContext().unroll(ctx.getRegisterAst(ctx.registers.rax))
    concrete_control = struct.unpack(
        "<Q", bytes(ctx.getConcreteMemoryAreaValue(context_address + 0x1B0, 8))
    )[0]
    concrete_next = int(ctx.getConcreteRegisterValue(ctx.registers.rax))
    if concrete_control != EXPECTED_CONTROL or concrete_next != EXPECTED_NEXT:
        raise ValueError(
            f"baseline mismatch: control=0x{concrete_control:X} next=0x{concrete_next:X}"
        )

    control_text = str(control_ast)
    next_text = str(next_ast)
    control_expression = parse_expression(control_text, "control_after")
    next_expression = parse_expression(next_text, "next_target")
    result = {
        "entry": f"0x{ENTRY:X}",
        "final_jmp": f"0x{FINAL_JMP:X}",
        "instructions_before_final_jmp": steps,
        "input": "qword [captured_r12+0x1B0]",
        "baseline": {
            "input0": f"0x{struct.unpack_from('<Q', context, 0x1B0)[0]:016X}",
            "control_after": f"0x{concrete_control:016X}",
            "next": f"0x{concrete_next:X}",
        },
        "control_after_smt": control_text,
        "next_smt": next_text,
        "control_after_z3_simplified": str(z3.simplify(control_expression)),
        "next_z3_simplified": str(z3.simplify(next_expression)),
    }
    return result, control_expression, next_expression


def main() -> int:
    state = STATE_PATH.read_bytes()
    baseline_input = struct.unpack_from("<Q", state, 0x1B0)[0]
    result, control_expression, next_expression = lift(state)
    replayer = HandlerReplayer(ENTRY, FINAL_JMP)
    differentials = []
    mismatches = []
    validated = 0
    for test_value in TEST_VALUES:
        actual_value = baseline_input if test_value is None else test_value
        mutations = None if test_value is None else {0x1B0: test_value}
        replay = replayer.run(state, mutations)
        predicted_control = evaluate(control_expression, actual_value)
        predicted_next = evaluate(next_expression, actual_value)
        row: dict[str, Any] = {
            "input0": f"0x{actual_value:016X}",
            "predicted_control_after": f"0x{predicted_control:016X}",
            "predicted_next": f"0x{predicted_next:X}",
            "unicorn": {
                key: (f"0x{value:X}" if isinstance(value, int) else value)
                for key, value in replay.items()
            },
        }
        if replay["error"] is None:
            validated += 1
            if replay["slot_1b0"] != predicted_control:
                mismatches.append(f"control-after mismatch at input 0x{actual_value:X}")
            if replay["next"] != predicted_next:
                mismatches.append(f"next mismatch at input 0x{actual_value:X}")
        else:
            row["comparison"] = "not evaluated: Unicorn faulted before final jump"
        differentials.append(row)

    result["differentials"] = differentials
    result["validated_nonfaulting_comparisons"] = validated
    result["faulting_comparisons"] = len(differentials) - validated
    result["mismatches"] = mismatches
    result["formula_scope"] = (
        "Concrete branch path captured at ENTRY. Constants and all non-+0x1B0 state are fixed "
        "to the captured synthetic state. Faulting Unicorn mutations are reported, not treated "
        "as valid formula comparisons. No untaken-path or live-state coverage is claimed."
    )
    OUTPUT_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if mismatches:
        print("FAIL " + "; ".join(mismatches))
        print(f"wrote {OUTPUT_PATH}")
        return 1
    print(
        f"PASS steps={result['instructions_before_final_jmp']} validated={validated} "
        f"faulting={len(differentials) - validated} next=0x{EXPECTED_NEXT:X}"
    )
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
