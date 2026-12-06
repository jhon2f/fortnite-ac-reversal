#!/usr/bin/env python3
"""Lift the current outer-loop handler with full captured stack and +0x1B0 symbolic."""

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
ENTRY = 0x140BFC0CD
FINAL_JMP = 0x140BFE06C
STATE_PATH = ROOT / "extract" / "driverentry_loop_stack_state.bin"
STACK_PATH = Path(str(STATE_PATH) + ".stack.bin")
OUTPUT_PATH = ROOT / "extract" / "driverentry_loop_stack_formula.json"
EXPECTED = {
    "slot_198": 0xE683095232CE7390,
    "slot_1b0": 0xFA2D175FA22EB841,
    "next": 0x1403C595C,
}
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
    EXPECTED["slot_1b0"] - 1,
    EXPECTED["slot_1b0"] + 1,
)


def lift(state: bytes, stack: bytes) -> tuple[dict[str, Any], dict[str, z3.BitVecRef]]:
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

    accesses = {
        "slot_198": ctx.getMemoryAst(MemoryAccess(context_address + 0x198, 8)),
        "slot_1b0": ctx.getMemoryAst(MemoryAccess(context_address + 0x1B0, 8)),
        "next": ctx.getRegisterAst(ctx.registers.rax),
    }
    expressions: dict[str, z3.BitVecRef] = {}
    result: dict[str, Any] = {
        "entry": f"0x{ENTRY:X}",
        "final_jmp": f"0x{FINAL_JMP:X}",
        "instructions_before_final_jmp": steps,
        "input": "qword [captured_r12+0x1B0]",
        "stack_capture": str(STACK_PATH),
        "baseline": {"input0": f"0x{struct.unpack_from('<Q', context, 0x1B0)[0]:016X}"},
        "outputs": {},
    }
    for name, ast in accesses.items():
        concrete = (
            int(ctx.getConcreteRegisterValue(ctx.registers.rax))
            if name == "next"
            else struct.unpack(
                "<Q",
                bytes(
                    ctx.getConcreteMemoryAreaValue(
                        context_address + (0x198 if name == "slot_198" else 0x1B0), 8
                    )
                ),
            )[0]
        )
        if concrete != EXPECTED[name]:
            raise ValueError(f"baseline {name}=0x{concrete:X}, expected 0x{EXPECTED[name]:X}")
        text = str(ctx.getAstContext().unroll(ast))
        expression = parse_expression(text, f"{name}_result")
        expressions[name] = expression
        result["baseline"][name] = f"0x{concrete:X}"
        result["outputs"][name] = {
            "smt": text,
            "z3_simplified": str(z3.simplify(expression)),
        }
    return result, expressions


def main() -> int:
    state = STATE_PATH.read_bytes()
    stack = STACK_PATH.read_bytes()
    baseline_input = struct.unpack_from("<Q", state, 0x1B0)[0]
    result, expressions = lift(state, stack)
    replayer = HandlerReplayer(ENTRY, FINAL_JMP)
    differentials = []
    mismatches = []
    validated = 0
    for test_value in TEST_VALUES:
        actual_value = baseline_input if test_value is None else test_value
        mutations = None if test_value is None else {0x1B0: test_value}
        replay = replayer.run(state, mutations, stack=stack)
        row: dict[str, Any] = {
            "input0": f"0x{actual_value:016X}",
            "predicted": {
                name: f"0x{evaluate(expression, actual_value):X}"
                for name, expression in expressions.items()
            },
            "unicorn": {
                key: (f"0x{value:X}" if isinstance(value, int) else value)
                for key, value in replay.items()
            },
        }
        if replay["error"] is None:
            validated += 1
            for name, expression in expressions.items():
                if replay[name] != evaluate(expression, actual_value):
                    mismatches.append(f"{name} mismatch at input 0x{actual_value:X}")
        else:
            row["comparison"] = "not evaluated: Unicorn faulted before final jump"
        differentials.append(row)

    result["differentials"] = differentials
    result["validated_nonfaulting_comparisons"] = validated
    result["faulting_comparisons"] = len(differentials) - validated
    result["mismatches"] = mismatches
    result["formula_scope"] = (
        "Current captured outer-loop path with context, GPRs, and full synthetic stack. "
        "Only initial +0x1B0 varies. Faulting mutations are not valid formula comparisons; "
        "no other paths or live-driver coverage is claimed."
    )
    OUTPUT_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if mismatches:
        print("FAIL " + "; ".join(mismatches))
        print(f"wrote {OUTPUT_PATH}")
        return 1
    print(
        f"PASS steps={result['instructions_before_final_jmp']} validated={validated} "
        f"faulting={len(differentials) - validated} outputs={len(expressions)}"
    )
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
