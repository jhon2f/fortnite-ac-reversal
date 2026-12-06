#!/usr/bin/env python3
"""Symbolize handler 230's UTF-16 selector and validate its exact contribution."""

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
from replay_driverentry_states import (
    HandlerReplayer,
    REG_NAMES,
    STACK_BASE,
    STACK_SIZE,
)

ROOT = Path(__file__).resolve().parent.parent
ENTRY = 0x141B3533F
FINAL_JMP = 0x141B36D6F
SELECTOR = 0x7FFFFA32
STATE_PATH = ROOT / "extract" / "driverentry_stack229_state.bin"
STACK_PATH = Path(str(STATE_PATH) + ".stack.bin")
OUTPUT_PATH = ROOT / "extract" / "driverentry_handler230_selector_formula.json"
EXPECTED_SLOT_198 = 0xA25E9ABDACB3E7BA
EXPECTED_NEXT = 0x14043164D
TEST_VALUES = (0, 1, 0x61, 0x64, 0x65, 0x66, 0x78, 0xFF, 0x100, 0xFFFF)


def parse_expression(expression: str, result_name: str) -> z3.BitVecRef:
    selector = z3.BitVec("selector", 16)
    result = z3.BitVec(result_name, 64)
    formula = z3.parse_smt2_string(
        f"(assert (= {result_name} {expression}))",
        decls={"selector": selector, result_name: result},
    )[0]
    return formula.arg(1)


def evaluate(expression: z3.BitVecRef, value: int) -> int:
    selector = z3.BitVec("selector", 16)
    evaluated = z3.simplify(z3.substitute(expression, (selector, z3.BitVecVal(value, 16))))
    if not z3.is_bv_value(evaluated):
        raise ValueError(f"expression did not evaluate to a constant: {evaluated}")
    return evaluated.as_long()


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
    ctx.symbolizeMemory(MemoryAccess(SELECTOR, 2), "selector")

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
        "input": "uint16 selector at 0x7FFFFA32 in the captured synthetic stack",
        "baseline": {
            "selector": "0x0065",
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
    result, slot_expression, next_expression = lift(state, stack)
    replayer = HandlerReplayer(ENTRY, FINAL_JMP)
    differentials = []
    mismatches = []
    validated = 0
    for value in TEST_VALUES:
        mutated = bytearray(stack)
        struct.pack_into("<H", mutated, SELECTOR - STACK_BASE, value)
        replay = replayer.run(state, stack=bytes(mutated))
        predicted_slot = evaluate(slot_expression, value)
        predicted_next = evaluate(next_expression, value)
        row: dict[str, Any] = {
            "selector": f"0x{value:04X}",
            "predicted_slot_198": f"0x{predicted_slot:016X}",
            "predicted_next": f"0x{predicted_next:X}",
            "unicorn": {
                key: (f"0x{item}:X" if isinstance(item, int) else item)
                for key, item in replay.items()
            },
        }
        if replay["error"] is None:
            validated += 1
            if replay["slot_198"] != predicted_slot:
                mismatches.append(f"slot mismatch at selector 0x{value:X}")
            if replay["next"] != predicted_next:
                mismatches.append(f"next mismatch at selector 0x{value:X}")
        else:
            row["comparison"] = "not evaluated: Unicorn faulted before final jump"
        differentials.append(row)

    result["differentials"] = differentials
    result["validated_nonfaulting_comparisons"] = validated
    result["faulting_comparisons"] = len(differentials) - validated
    result["mismatches"] = mismatches
    result["formula_scope"] = (
        "Triton follows the captured nonzero-selector path. Differential zero/nonzero Unicorn "
        "checks deliberately test whether the expressions remain valid outside that path. "
        "Synthetic capture only; no live-driver coverage is claimed."
    )
    OUTPUT_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if mismatches:
        print("FAIL " + "; ".join(mismatches))
        print(f"wrote {OUTPUT_PATH}")
        return 1
    print(
        f"PASS steps={result['instructions_before_final_jmp']} validated={validated} "
        f"faulting={len(differentials) - validated}"
    )
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
