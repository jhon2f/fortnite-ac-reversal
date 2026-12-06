#!/usr/bin/env python3
"""Lift three outputs from a captured EAC handler with context, GPRs, and stack."""

from __future__ import annotations

import argparse
import hashlib
import json
import struct
import sys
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
    REG_IDS,
    REG_NAMES,
    STACK_BASE,
    STACK_SIZE,
)

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEST_VALUES = (
    0,
    1,
    2,
    0x0102030405060708,
    0x7FFFFFFFFFFFFFFF,
    0x8000000000000000,
    0xFFFFFFFFFFFFFFFF,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entry", type=lambda value: int(value, 0), required=True)
    parser.add_argument("--final-jmp", type=lambda value: int(value, 0), required=True)
    parser.add_argument("--state", type=Path, required=True)
    parser.add_argument("--binary", type=Path, default=ROOT / "EasyAntiCheat_EOS.sys")
    parser.add_argument("--stack", type=Path)
    parser.add_argument("--zero-stack", action="store_true")
    parser.add_argument("--image", type=Path)
    parser.add_argument("--static-image", action="store_true")
    parser.add_argument("--expected-next", type=lambda value: int(value, 0))
    parser.add_argument("--next-reg", choices=REG_NAMES, default="rax")
    parser.add_argument("--input-offset", type=lambda value: int(value, 0), default=0)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--max-steps", type=int, default=4096)
    parser.add_argument(
        "--test-values",
        help="comma-separated integer values; baseline is always included",
    )
    return parser.parse_args()


def load_stack(args: argparse.Namespace) -> tuple[bytes, str, str | None]:
    if args.zero_stack and args.stack is not None:
        raise ValueError("--zero-stack and --stack are mutually exclusive")
    if args.zero_stack:
        return bytes(STACK_SIZE), "zero-initialized", None
    path = args.stack or Path(str(args.state) + ".stack.bin")
    stack = path.read_bytes()
    if len(stack) != STACK_SIZE:
        raise ValueError(f"stack size {len(stack)} != {STACK_SIZE}")
    return stack, "captured", str(path)


def load_image(args: argparse.Namespace) -> tuple[bytes | None, str, str | None]:
    if args.static_image and args.image is not None:
        raise ValueError("--static-image and --image are mutually exclusive")
    if args.static_image:
        return None, "static", None
    path = args.image or Path(str(args.state) + ".image.bin")
    return path.read_bytes(), "captured", str(path)


def load_extra(args: argparse.Namespace, image_mode: str) -> tuple[dict[int, bytes], str]:
    path = Path(str(args.state) + ".extra.bin")
    if not path.is_file() and image_mode == "static":
        return {}, str(path)
    raw = path.read_bytes()
    if len(raw) < 16 or raw[:8] != b"EACXTR1\0":
        raise ValueError(f"invalid extra-page capture {path}")
    count = struct.unpack_from("<Q", raw, 8)[0]
    offset = 16
    pages: dict[int, bytes] = {}
    for _ in range(count):
        if offset + 16 > len(raw):
            raise ValueError("truncated extra-page record header")
        base, size, reserved = struct.unpack_from("<QII", raw, offset)
        offset += 16
        if base % 0x1000 or size != 0x1000 or reserved != 0:
            raise ValueError(f"invalid extra-page record at 0x{base:X}")
        if offset + size > len(raw) or base in pages:
            raise ValueError(f"truncated or duplicate extra page 0x{base:X}")
        pages[base] = raw[offset : offset + size]
        offset += size
    if offset != len(raw):
        raise ValueError("trailing bytes in extra-page capture")
    return pages, str(path)


def lift(
    args: argparse.Namespace,
    state: bytes,
    stack: bytes,
    captured_image: bytes | None,
    extra_memory: dict[int, bytes],
    expected: dict[str, int],
) -> tuple[dict[str, Any], dict[str, z3.BitVecRef]]:
    if len(state) not in (0x240, 0x248):
        raise ValueError(f"state size {len(state)} is neither 0x240 nor 0x248")
    if not 0 <= args.input_offset <= 0x1B8:
        raise ValueError("input offset must be within the captured 0x1C0-byte context")
    context = state[:0x1C0]
    registers = struct.unpack("<16Q", state[0x1C0:0x240])
    values = dict(zip(REG_NAMES, registers))
    context_address = values["r12"]
    captured_flags = struct.unpack_from("<Q", state, 0x240)[0] if len(state) == 0x248 else None

    image = PEImage.load(str(args.binary))
    ctx = TritonContext(ARCH.X86_64)
    ctx.setMode(MODE.ALIGNED_MEMORY, True)
    ctx.setMode(MODE.CONSTANT_FOLDING, True)
    ctx.setMode(MODE.AST_OPTIMIZATIONS, True)
    for section_va, _size, data, _name in image.sections:
        ctx.setConcreteMemoryAreaValue(section_va, data)
    if captured_image is not None:
        expected_size = image.end - image.base
        if len(captured_image) != expected_size:
            raise ValueError(f"image size {len(captured_image)} != {expected_size}")
        ctx.setConcreteMemoryAreaValue(image.base, captured_image)
    for base, data in extra_memory.items():
        ctx.setConcreteMemoryAreaValue(base, data)
    ctx.setConcreteMemoryAreaValue(STACK_BASE, stack)
    ctx.setConcreteMemoryAreaValue(context_address, context)
    for name, value in values.items():
        ctx.setConcreteRegisterValue(getattr(ctx.registers, name), value)
    if captured_flags is not None:
        ctx.setConcreteRegisterValue(ctx.registers.eflags, captured_flags)
    ctx.setConcreteRegisterValue(ctx.registers.rip, args.entry)
    ctx.symbolizeMemory(MemoryAccess(context_address + args.input_offset, 8), "input0")

    steps = 0
    while steps < args.max_steps:
        rip = int(ctx.getConcreteRegisterValue(ctx.registers.rip))
        if rip == args.final_jmp:
            break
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
        raise ValueError(f"Triton step limit {args.max_steps} reached")

    accesses = {
        "slot_198": ctx.getMemoryAst(MemoryAccess(context_address + 0x198, 8)),
        "slot_1b0": ctx.getMemoryAst(MemoryAccess(context_address + 0x1B0, 8)),
        "next": ctx.getRegisterAst(getattr(ctx.registers, args.next_reg)),
    }
    expressions: dict[str, z3.BitVecRef] = {}
    result: dict[str, Any] = {
        "entry": f"0x{args.entry:X}",
        "final_jmp": f"0x{args.final_jmp:X}",
        "instructions_before_final_jmp": steps,
        "input": f"qword [captured_r12+0x{args.input_offset:X}]",
        "next_register": args.next_reg,
        "baseline": {
            "input0": f"0x{struct.unpack_from('<Q', context, args.input_offset)[0]:016X}"
        },
        "outputs": {},
    }
    for name, ast in accesses.items():
        concrete = (
            int(ctx.getConcreteRegisterValue(getattr(ctx.registers, args.next_reg)))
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
        if concrete != expected[name]:
            raise ValueError(
                f"Triton/Unicorn baseline {name}=0x{concrete:X} != 0x{expected[name]:X}"
            )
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
    args = parse_args()
    try:
        state = args.state.read_bytes()
        stack, stack_mode, stack_path = load_stack(args)
        captured_image, image_mode, image_path = load_image(args)
        extra_memory, extra_path = load_extra(args, image_mode)
        baseline_input = struct.unpack_from("<Q", state, args.input_offset)[0]
        baseline = HandlerReplayer(
            args.entry, args.final_jmp, next_reg=REG_IDS[REG_NAMES.index(args.next_reg)],
            binary_path=args.binary
        ).run(
            state, stack=stack, image=captured_image, extra_memory=extra_memory
        )
        if baseline["error"] is not None or baseline["rip"] != args.final_jmp:
            raise ValueError(f"Unicorn baseline failed: {baseline}")
        if args.expected_next is not None and baseline["next"] != args.expected_next:
            raise ValueError(
                f"Unicorn/VMPLift successor mismatch: 0x{baseline['next']:X} != "
                f"0x{args.expected_next:X}"
            )
        expected = {name: int(baseline[name]) for name in ("slot_198", "slot_1b0", "next")}
        result, expressions = lift(args, state, stack, captured_image, extra_memory, expected)
        result["binary_path"] = str(args.binary)
        result["binary_sha256"] = hashlib.sha256(
            args.binary.read_bytes()
        ).hexdigest().upper()
        result["state_path"] = str(args.state)
        result["state_sha256"] = hashlib.sha256(state).hexdigest().upper()
        result["stack_mode"] = stack_mode
        result["stack_path"] = stack_path
        result["stack_sha256"] = hashlib.sha256(stack).hexdigest().upper()
        result["image_mode"] = image_mode
        result["image_path"] = image_path
        result["image_sha256"] = hashlib.sha256(
            captured_image
            if captured_image is not None
            else args.binary.read_bytes()
        ).hexdigest().upper()
        result["extra_path"] = extra_path
        result["extra_page_count"] = len(extra_memory)
        if args.expected_next is not None:
            result["verified_vmplift_next"] = f"0x{args.expected_next:X}"

        test_values = DEFAULT_TEST_VALUES
        if args.test_values:
            test_values = tuple(int(value.strip(), 0) for value in args.test_values.split(","))
        replayer = HandlerReplayer(
            args.entry, args.final_jmp, next_reg=REG_IDS[REG_NAMES.index(args.next_reg)],
            binary_path=args.binary
        )
        differentials = []
        mismatches = []
        validated = 0
        for test_value in (None, *test_values):
            actual_value = baseline_input if test_value is None else test_value
            mutations = (
                None if test_value is None else {args.input_offset: test_value}
            )
            replay = replayer.run(
                state, mutations, stack=stack, image=captured_image, extra_memory=extra_memory
            )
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
            "Captured synthetic context/GPR/stack/image path. Only the selected context "
            "qword varies. Faulting mutations are excluded; no other memory states or "
            "live-driver coverage are claimed."
        )
        output = args.output or ROOT / "extract" / f"captured_handler_{args.entry:X}.json"
        output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, z3.Z3Exception) as error:
        print(f"lift failed: {error}", file=sys.stderr)
        return 1

    if mismatches:
        print("FAIL " + "; ".join(mismatches))
        print(f"wrote {output}")
        return 1
    print(
        f"PASS steps={result['instructions_before_final_jmp']} validated={validated} "
        f"faulting={len(differentials) - validated} outputs={len(expressions)}"
    )
    print(f"wrote {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
