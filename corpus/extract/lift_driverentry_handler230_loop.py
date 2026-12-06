#!/usr/bin/env python3
"""Lift handler 230's observed looping path using captured context, GPRs, and stack."""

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
from replay_driverentry_states import (
    HandlerReplayer,
    REG_NAMES,
    STACK_BASE,
    STACK_SIZE,
)

ROOT = Path(__file__).resolve().parent.parent
ENTRY = 0x141B3533F
FINAL_JMP = 0x141B36D6F
STATE_PATH = ROOT / "extract" / "driverentry_stack229_state.bin"
STACK_PATH = Path(str(STATE_PATH) + ".stack.bin")
OUTPUT_PATH = ROOT / "extract" / "driverentry_handler230_loop_formula.json"
EXPECTED_SLOT_198 = 0xA25E9ABDACB3E7BA
EXPECTED_NEXT = 0x14043164D
TEST_VALUES = (
    None,
    0,
    1,
    2,
    0x0102030405060708,
    0x7FFFFFFFFFFFFFFF,
    0x8000000000000000,
    0xFFFFFFFFFFFFFFFF,
)


def lift(
    state: bytes, stack: bytes
) -> tuple[dict[str, Any], z3.BitVecRef, z3.BitVecRef]:
    if len(state) != 0x240 or len(stack) != STACK_SIZE:
        raise ValueError(f"unexpected state/stack sizes {len(state)}/{len(stack)}")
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
    ctx.setConcreteMemoryAreaValue(STACK_BASE, stack)
    ctx.setConcreteMemoryAreaValue(context_address, context)
    for name, value in values.items():
        ctx.setConcreteRegisterValue(getattr(ctx.registers, name), value)
    ctx.setConcreteRegisterValue(ctx.registers.rip, ENTRY)
    ctx.symbolizeMemory(MemoryAccess(context_address, 8), "input0")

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

    slot_access = MemoryAccess(context_address + 0x198, 8)
    slot_ast = ctx.getAstContext().unroll(ctx.getMemoryAst(slot_access))
    next_ast = ctx.getAstContext().unroll(ctx.getRegisterAst(ctx.registers.rax))
    concrete_slot = struct.unpack(
        "<Q", bytes(ctx.getConcreteMemoryAreaValue(context_address + 0x198, 8))
    )[0]
    concrete_next = int(ctx.getConcreteRegisterValue(ctx.registers.rax))
    if concrete_slot != EXPECTED_SLOT_198 or concrete_next != EXPECTED_NEXT:
        raise ValueError(
            f"baseline mismatch: slot=0x{concrete_slot:X} next=0x{concrete_next:X}"
        )

    slot_text = str(slot_ast)
    next_text = str(next_ast)
    slot_expression = parse_expression(slot_text, "slot198")
    next_expression = parse_expression(next_text, "next_target")
    result = {
        "entry": f"0x{ENTRY:X}",
        "final_jmp": f"0x{FINAL_JMP:X}",
        "instructions_before_final_jmp": steps,
        "input": "qword [captured_r12+0x00]",
        "stack_capture": str(STACK_PATH),
        "baseline": {
            "input0": f"0x{struct.unpack_from('<Q', context, 0)[0]:016X}",
            "slot_198": f"0x{concrete_slot:016X}",
            "next": f"0x{concrete_next:X}",
        },
        "slot_198_smt": slot_text,
        "next_smt": next_text,
        "slot_198_z3_simplified": str(z3.simplify(slot_expression)),
        "next_z3_simplified": str(z3.simplify(next_expression)),
    }
    return result, slot_expression, next_expression


def main() -> int:
    state = STATE_PATH.read_bytes()
    stack = STACK_PATH.read_bytes()
    baseline_input = struct.unpack_from("<Q", state, 0)[0]
    result, slot_expression, next_expression = lift(state, stack)
    replayer = HandlerReplayer(ENTRY, FINAL_JMP)
    differentials = []
    mismatches = []
    validated = 0
    for test_value in TEST_VALUES:
        actual_value = baseline_input if test_value is None else test_value
        mutations = None if test_value is None else {0: test_value}
        replay = replayer.run(state, mutations, stack=stack)
        predicted_slot = evaluate(slot_expression, actual_value)
        predicted_next = evaluate(next_expression, actual_value)
        row: dict[str, Any] = {
            "input0": f"0x{actual_value:016X}",
            "predicted_slot_198": f"0x{predicted_slot:016X}",
            "predicted_next": f"0x{predicted_next:X}",
            "unicorn": {
                key: (f"0x{value:X}" if isinstance(value, int) else value)
                for key, value in replay.items()
            },
        }
        if replay["error"] is None:
            validated += 1
            if replay["slot_198"] != predicted_slot:
                mismatches.append(f"slot mismatch at input 0x{actual_value:X}")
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
        "Observed looping path with captured context, GPRs, and full synthetic stack. "
        "Only initial context +0x00 varies. No other paths or live-driver coverage is claimed."
    )
    OUTPUT_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if mismatches:
        print("FAIL " + "; ".join(mismatches))
        print(f"wrote {OUTPUT_PATH}")
        return 1
    print(
        f"PASS steps={result['instructions_before_final_jmp']} validated={validated} "
        f"faulting={len(differentials) - validated} slot198=0x{EXPECTED_SLOT_198:016X} "
        f"next=0x{EXPECTED_NEXT:X}"
    )
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
