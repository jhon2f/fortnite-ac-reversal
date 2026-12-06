#!/usr/bin/env python3
"""Prove the state dependency of the DriverEntry VMP self-loop.

Builds the next-target expression for the 2,075-instruction handler at
0x140BFC0CD, then evaluates it with the concrete context captured by the
instrumented VMPLift run. Only offline emulation and SMT evaluation are used.
"""
from __future__ import annotations

import re
from pathlib import Path

import z3

from devirt_triton import Emulator, PEImage, HEAP_BASE, RSP_INIT

ROOT = Path(__file__).resolve().parent.parent
HANDLER = 0x140BFC0CD
FINAL_JMP = 0x140BFE06C
LOOP_TRAMPOLINE = 0x1403C595C
CONTEXT_LOG = ROOT / "extract" / "vmplift_driver_entry_ctx.log"
OUT = ROOT / "DRIVERENTRY_LOOP_STATE.md"
OFFSETS = (0x00, 0xC0, 0xF0, 0x128, 0x1A8, 0x1B0)


def build_expression() -> str:
    emu = Emulator(PEImage.load(str(ROOT / "EasyAntiCheat_EOS.sys")), step_limit=2075)

    def init(va: int) -> None:
        # Only VM-context bytes remain symbolic. Native scratch registers are
        # concrete zero so the expression does not depend on unrelated inputs.
        for name in ("rax", "rbx", "rcx", "rdx", "rsi", "rdi", "rbp", "r8",
                     "r9", "r10", "r11", "r13", "r14", "r15"):
            emu.ctx.setConcreteRegisterValue(emu._reg(name), 0)
        emu.ctx.setConcreteRegisterValue(emu._reg("r12"), HEAP_BASE + 0x400)
        emu.ctx.setConcreteRegisterValue(emu._reg("rsp"), RSP_INIT)
        emu.ctx.setConcreteRegisterValue(emu._reg("rip"), va)

    emu.set_initial_state = init
    result = emu.run(HANDLER)
    assert result["steps"] == 2075, result
    assert result["last_va"] == FINAL_JMP, result
    return str(emu.ctx.getAstContext().unroll(emu.ctx.getRegisterAst(emu._reg("rax"))))


def read_context() -> dict[int, int]:
    values: dict[int, int] = {}
    for line in CONTEXT_LOG.read_text(encoding="utf-8", errors="replace").splitlines():
        match = re.search(r"\[loop_ctx\].*off=0x([0-9a-f]+) value=0x([0-9a-f]+)", line)
        if match:
            offset = int(match.group(1), 16)
            if offset in OFFSETS and offset not in values:
                values[offset] = int(match.group(2), 16)
        if len(values) == len(OFFSETS):
            break
    assert len(values) == len(OFFSETS), values
    return values


def main() -> None:
    expression = build_expression()
    variables = sorted(set(re.findall(r"vip_ctx_[0-9a-f]+", expression)))
    target = z3.BitVec("target", 64)
    declarations = "\n".join(f"(declare-const {name} (_ BitVec 8))" for name in variables)
    formula = z3.parse_smt2_string(
        declarations + "\n(assert (= target " + expression + "))",
        decls={"target": target},
    )[0]
    rhs = z3.simplify(formula.arg(1))
    actual = read_context()

    def evaluate(values: dict[int, int]) -> int:
        substitutions = []
        for offset, value in values.items():
            for byte_index in range(8):
                name = f"vip_ctx_{offset + 0x200 + byte_index:x}"
                substitutions.append((
                    z3.BitVec(name, 8),
                    z3.BitVecVal((value >> (8 * byte_index)) & 0xFF, 8),
                ))
        return z3.simplify(z3.substitute(rhs, *substitutions)).as_long()

    actual_target = evaluate(actual)
    assert actual_target == LOOP_TRAMPOLINE, hex(actual_target)

    perturbations = []
    for offset in OFFSETS:
        zero_target = evaluate({**actual, offset: 0})
        one_target = evaluate({**actual, offset: 1})
        perturbations.append((offset, zero_target, one_target))

    lines = [
        "# DriverEntry VMP Loop-State Proof",
        "",
        "Driver SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`",
        "",
        "## Result",
        "",
        "The repeated `0x140BFC0CD -> 0x1403C595C -> 0x140BFC0CD` transition is",
        "a stable self-loop under the captured synthetic state. The handler has",
        "2,075 native instructions and ends at `0x140BFE06C: jmp rax`.",
        "",
        "Triton produced a next-target AST; Z3 evaluated that AST against the",
        "first concrete loop context from `extract/vmplift_driver_entry_ctx.log`.",
        f"The recovered target is `{actual_target:#x}`, exactly matching the emulator.",
        "",
        "| Context slot | Actual value | AST-only target with slot=0 | AST-only target with slot=1 |",
        "|---:|---:|---:|---:|",
    ]
    for offset, zero_target, one_target in perturbations:
        lines.append(
            f"| `r12+0x{offset:X}` | `0x{actual[offset]:016X}` | "
            f"`0x{zero_target:X}` | `0x{one_target:X}` |"
        )
    lines += [
        "",
        "## Interpretation and mutation boundary",
        "",
        "- `[r12+0x1B0]` is a controlling input in the baseline AST. The earlier",
        "  prediction that zero/one cleanly selects `0x140492618` is **retracted**:",
        "  full-state Unicorn replay faults at `0x140BFC3A5` for those inputs.",
        "  Triton does not enforce Unicorn's mapped-memory fault boundary here.",
        "- `[r12+0xF0]` changes between traced iterations but does not affect the",
        "  AST target. The junk-looking `[r12+0x128]` also does not affect it.",
        "- `[r12+0x00]` is the rolling dispatch key. `[r12+0xC0]` is the",
        "  dispatcher base. Its hardcoded value is correct: the VMENTER nested",
        "  helper at `0x14038D171` computes `0x14038D0D7 - 0x389314 =",
        "  0x140003DC3` and writes it to the context slot.",
        "- The final pre-loop write to `+0x1B0` is at `0x141646A3D`, in the",
        "  handler beginning at `0x141644A01`; the write value is the recorded",
        "  `0xFA2D175FA22EB841`.",
        "",
        "The older context-only AST above is retained as historical analysis. A newer",
        "full-state lift covers both `control_after` and `next_target`: ten completed",
        "Unicorn comparisons match exactly, while eight low/equal-threshold mutations",
        "fault before dispatch and are not valid exits. See `DRIVERENTRY_LOOP_FORMULA.md`",
        "and `DRIVERENTRY_STATE_REPLAY.md`. The valid DriverObject/RegistryPath A/B run",
        "still reached the same loop, ruling out missing native argument pointers.",
        "",
        "Reproduce: `python extract/analyze_driverentry_loop.py`.",
        "",
    ]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] wrote {OUT.name}")
    print(f"[+] actual_target={actual_target:#x}; controlling_slot=r12+0x1B0")


if __name__ == "__main__":
    main()
