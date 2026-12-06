#!/usr/bin/env python3
"""Lift handler 230's slot-198 and next-target formulas from its full captured state."""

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
from replay_driverentry_states import HandlerReplayer, REG_NAMES

ROOT = Path(__file__).resolve().parent.parent
ENTRY = 0x141B3533F
FINAL_JMP = 0x141B36D6F
STATE_PATH = ROOT / "extract" / "driverentry_dispatch230_state.bin"
OUTPUT_PATH = ROOT / "extract" / "driverentry_handler230_formula.json"
STACK_BASE = 0x7FE00000
STACK_SIZE = 0x200000
EXPECTED_SLOT_198 = 0xD7A2BD917B619159
EXPECTED_NEXT = 0x14040FECD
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


def parse_expression(expression: str, result_name: str) -> z3.BitVecRef:
    result = z3.BitVec(result_name, 64)
    input0 = z3.BitVec("input0", 64)
    formula = z3.parse_smt2_string(
        f"(assert (= {result_name} {expression}))",
        decls={"input0": input0, result_name: result},
    )[0]
    return formula.arg(1)


def evaluate(expression: z3.BitVecRef, value: int) -> int:
    input0 = z3.BitVec("input0", 64)
    evaluated = z3.simplify(z3.substitute(expression, (input0, z3.BitVecVal(value, 64))))
    if not z3.is_bv_value(evaluated):
        raise ValueError(f"expression did not evaluate to a constant: {evaluated}")
    return evaluated.as_long()


def lift(state: bytes) -> dict[str, Any]:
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
    simplified_slot = z3.simplify(slot_expression)
    simplified_next = z3.simplify(next_expression)

    return {
        "entry": f"0x{ENTRY:X}",
        "final_jmp": f"0x{FINAL_JMP:X}",
        "instructions_before_final_jmp": steps,
        "input": "qword [captured_r12+0x00]",
        "baseline": {
            "input0": f"0x{values['r12'] and struct.unpack_from('<Q', context, 0)[0]:016X}",
            "slot_198": f"0x{concrete_slot:016X}",
            "next": f"0x{concrete_next:X}",
        },
        "slot_198_smt": slot_text,
        "next_smt": next_text,
        "slot_198_z3_simplified": str(simplified_slot),
        "next_z3_simplified": str(simplified_next),
    }, slot_expression, next_expression


def main() -> int:
    state = STATE_PATH.read_bytes()
    baseline_input = struct.unpack_from("<Q", state, 0)[0]
    result, slot_expression, next_expression = lift(state)
    replayer = HandlerReplayer(ENTRY, FINAL_JMP)
    differentials = []
    mismatches = []
    for test_value in TEST_VALUES:
        actual_value = baseline_input if test_value is None else test_value
        mutations = None if test_value is None else {0: test_value}
        replay = replayer.run(state, mutations)
        row: dict[str, Any] = {
            "input0": f"0x{actual_value:016X}",
            "predicted_slot_198": f"0x{evaluate(slot_expression, actual_value):016X}",
            "predicted_next": f"0x{evaluate(next_expression, actual_value):X}",
            "unicorn": {
                key: (f"0x{value:X}" if isinstance(value, int) else value)
                for key, value in replay.items()
            },
        }
        if replay["error"] is None:
            if replay["slot_198"] != evaluate(slot_expression, actual_value):
                mismatches.append(f"slot mismatch at input 0x{actual_value:X}")
            if replay["next"] != evaluate(next_expression, actual_value):
                mismatches.append(f"next mismatch at input 0x{actual_value:X}")
        else:
            row["comparison"] = "not evaluated: Unicorn faulted before final jump"
        differentials.append(row)

    result["differentials"] = differentials
    result["mismatches"] = mismatches
    result["formula_scope"] = (
        "Concrete branch path captured at ENTRY. Constants and all non-input0 state are fixed "
        "to the captured synthetic state; formulas are not a proof of other paths or live state."
    )
    OUTPUT_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if mismatches:
        print("FAIL " + "; ".join(mismatches))
        print(f"wrote {OUTPUT_PATH}")
        return 1
    print(
        f"PASS steps={result['instructions_before_final_jmp']} "
        f"differentials={len(differentials)} slot198=0x{EXPECTED_SLOT_198:016X} "
        f"next=0x{EXPECTED_NEXT:X}"
    )
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
