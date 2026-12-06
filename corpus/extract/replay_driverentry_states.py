#!/usr/bin/env python3
"""Replay DriverEntry producer/loop handlers from complete VMPLift states."""
from __future__ import annotations

import json
import struct
from pathlib import Path

import pefile
from unicorn import Uc, UcError, UC_ARCH_X86, UC_MODE_64, UC_HOOK_CODE
from unicorn.x86_const import (
    UC_X86_REG_RAX, UC_X86_REG_RBX, UC_X86_REG_RCX, UC_X86_REG_RDX,
    UC_X86_REG_RSI, UC_X86_REG_RDI, UC_X86_REG_RBP, UC_X86_REG_RSP,
    UC_X86_REG_R8, UC_X86_REG_R9, UC_X86_REG_R10, UC_X86_REG_R11,
    UC_X86_REG_R12, UC_X86_REG_R13, UC_X86_REG_R14, UC_X86_REG_R15,
    UC_X86_REG_RIP, UC_X86_REG_EFLAGS,
)

ROOT = Path(__file__).resolve().parent.parent
REG_NAMES = ["rax", "rbx", "rcx", "rdx", "rsi", "rdi", "rbp", "rsp",
             "r8", "r9", "r10", "r11", "r12", "r13", "r14", "r15"]
REG_IDS = [UC_X86_REG_RAX, UC_X86_REG_RBX, UC_X86_REG_RCX, UC_X86_REG_RDX,
           UC_X86_REG_RSI, UC_X86_REG_RDI, UC_X86_REG_RBP, UC_X86_REG_RSP,
           UC_X86_REG_R8, UC_X86_REG_R9, UC_X86_REG_R10, UC_X86_REG_R11,
           UC_X86_REG_R12, UC_X86_REG_R13, UC_X86_REG_R14, UC_X86_REG_R15]
STACK_BASE = 0x7FE00000
STACK_SIZE = 0x200000


class HandlerReplayer:
    def __init__(self, entry: int, final_jmp: int, next_reg=UC_X86_REG_RAX,
                 binary_path: Path | None = None) -> None:
        self.entry = entry
        self.final_jmp = final_jmp
        self.next_reg = next_reg
        pe = pefile.PE(str(binary_path or ROOT / "EasyAntiCheat_EOS.sys"))
        self.image_base = pe.OPTIONAL_HEADER.ImageBase
        self.image_size = pe.OPTIONAL_HEADER.SizeOfImage
        self.uc = Uc(UC_ARCH_X86, UC_MODE_64)
        self.uc.mem_map(self.image_base, (self.image_size + 0xFFF) & ~0xFFF)
        for section in pe.sections:
            self.uc.mem_write(self.image_base + section.VirtualAddress, bytes(section.get_data()))
        self.uc.mem_map(STACK_BASE, STACK_SIZE)
        self.uc.hook_add(UC_HOOK_CODE, self._on_code)
        self.extra_mapped: set[int] = set()

    def _on_code(self, uc: Uc, address: int, size: int, user_data) -> None:
        if address == self.final_jmp:
            uc.emu_stop()

    def run(self, state: bytes, mutations: dict[int, int] | None = None,
            stack: bytes | None = None, image: bytes | None = None,
            extra_memory: dict[int, bytes] | None = None) -> dict[str, object]:
        assert len(state) in (0x240, 0x248)
        context = bytearray(state[:0x1C0])
        registers = list(struct.unpack("<16Q", state[0x1C0:0x240]))
        if len(state) == 0x248:
            self.uc.reg_write(UC_X86_REG_EFLAGS, struct.unpack_from("<Q", state, 0x240)[0])
        if mutations:
            for offset, value in mutations.items():
                struct.pack_into("<Q", context, offset, value)
        for reg_id, value in zip(REG_IDS, registers):
            self.uc.reg_write(reg_id, value)
        if stack is not None:
            assert len(stack) == STACK_SIZE
        if image is not None:
            assert len(image) == self.image_size
            self.uc.mem_write(self.image_base, image)
        if extra_memory is not None:
            for base, data in extra_memory.items():
                assert base % 0x1000 == 0 and len(data) % 0x1000 == 0
                if base not in self.extra_mapped:
                    self.uc.mem_map(base, len(data))
                    self.extra_mapped.add(base)
                self.uc.mem_write(base, data)
        self.uc.mem_write(STACK_BASE, b"\x00" * STACK_SIZE if stack is None else stack)
        ctx = registers[REG_NAMES.index("r12")]
        self.uc.mem_write(ctx, bytes(context))
        error = None
        try:
            self.uc.emu_start(self.entry, 0, count=4096)
        except UcError as exc:
            error = str(exc)
        rip = self.uc.reg_read(UC_X86_REG_RIP)
        if not mutations:
            assert error is None, error
            assert rip == self.final_jmp, hex(rip)
        return {
            "slot_198": struct.unpack_from("<Q", self.uc.mem_read(ctx + 0x198, 8))[0],
            "slot_1b0": struct.unpack_from("<Q", self.uc.mem_read(ctx + 0x1B0, 8))[0],
            "next": self.uc.reg_read(self.next_reg),
            "rip": rip,
            "error": error,
        }


def main() -> None:
    producer_state = (ROOT / "extract" / "driverentry_producer_state.bin").read_bytes()
    loop_state = (ROOT / "extract" / "driverentry_loop_state.bin").read_bytes()
    dispatch230_state = (ROOT / "extract" / "driverentry_dispatch230_state.bin").read_bytes()
    producer = HandlerReplayer(0x141644A01, 0x141646AC6)
    loop = HandlerReplayer(0x140BFC0CD, 0x140BFE06C)
    dispatch230 = HandlerReplayer(0x141B3533F, 0x141B36D6F)

    producer_baseline = producer.run(producer_state)
    assert producer_baseline["slot_1b0"] == 0xFA2D175FA22EB841
    assert producer_baseline["next"] == 0x1403C595C
    loop_baseline = loop.run(loop_state)
    assert loop_baseline["next"] == 0x1403C595C
    dispatch230_baseline = dispatch230.run(dispatch230_state)
    assert dispatch230_baseline["slot_198"] == 0xD7A2BD917B619159
    assert dispatch230_baseline["next"] == 0x14040FECD

    producer_mutations = []
    for offset in (0x00, 0x158, 0x198):
        for value in (0, 1):
            result = producer.run(producer_state, {offset: value})
            producer_mutations.append({"offset": offset, "value": value, **result})

    dispatch230_mutations = []
    dispatch230_inputs = (0x00, 0x08, 0x50, 0x88, 0x90, 0xC0, 0xF0, 0x100,
                          0x120, 0x128, 0x150, 0x158, 0x170, 0x198, 0x1A8, 0x1B0)
    for offset in dispatch230_inputs:
        result = dispatch230.run(dispatch230_state, {offset: 0})
        dispatch230_mutations.append({"offset": offset, "value": 0, **result})

    loop_values = (0, 1, 2, 3, 0xFF, 0x100, 0x10000, 0x100000000,
                   0x7FFFFFFFFFFFFFFF, 0x8000000000000000, 0xFFFFFFFFFFFFFFFF,
                   0xFA2D175FA22EB841)
    loop_mutations = []
    for value in loop_values:
        result = loop.run(loop_state, {0x1B0: value})
        loop_mutations.append({"value": value, **result})

    payload = {
        "producer_baseline": producer_baseline,
        "loop_baseline": loop_baseline,
        "dispatch230_baseline": dispatch230_baseline,
        "producer_mutations": producer_mutations,
        "dispatch230_mutations": dispatch230_mutations,
        "loop_mutations": loop_mutations,
    }
    (ROOT / "extract" / "driverentry_state_replay.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# DriverEntry Producer and Loop — Full-State Replay",
        "",
        "States captured by instrumented VMPLift at the first producer/loop entry.",
        "Each legacy row uses complete context/GPR state but a zero-initialized stack.",
        "Optional captured-stack replay is now supported; handler 230 demonstrates that",
        "stack bytes can change path selection. See `DRIVERENTRY_HANDLER230_STACK_PATHS.md`.",
        "Current full-stack producer/loop lifts are in `DRIVERENTRY_PRODUCER_STACK_FORMULA.md`",
        "and `DRIVERENTRY_LOOP_STACK_FORMULA.md`; the loop control/next SMT matches legacy.",
        "",
        "## Baseline validation",
        "",
        f"- Producer wrote `r12+0x1B0 = 0x{producer_baseline['slot_1b0']:X}` and selected `0x{producer_baseline['next']:X}`.",
        f"- Loop handler selected `0x{loop_baseline['next']:X}`.",
        f"- Handler 230 wrote `+0x198 = 0x{dispatch230_baseline['slot_198']:X}` and selected `0x{dispatch230_baseline['next']:X}`.",
        "All three exactly match the original VMPLift trace.",
        "",
        "The loop handler now has exact full-state `control_after` and next-target "
        "bitvector expressions. Ten completed Unicorn comparisons match; eight low "
        "or threshold-equal mutations fault before final dispatch and are not exits. "
        "See `DRIVERENTRY_LOOP_FORMULA.md`.",
        "",
        "The producer is semantically lifted on its captured path: "
        "`+0x1B0 = input0 + 0x29622B1EBC25E053` and "
        "`next = input0 + 0x2F3513C05A33816E` modulo 2^64. Both formulas match "
        "Unicorn on all eight tested inputs. Consequently "
        "`+0x1B0 = next + 0xFA2D175E61F25EE5`; changing loop control while "
        "preserving the same successor is impossible on this path. See "
        "`DRIVERENTRY_PRODUCER_FORMULA.md`.",
        "",
        "Handler 230 is semantically lifted on the captured path: "
        "`+0x198 = input0 + 0x8B0035CBF584168C` and "
        "`next = input0 + 0xB35D783BBA638400` modulo 2^64, where `input0` is "
        "initial context qword `+0x00`. Both formulas match Unicorn on all eight "
        "tested inputs. See `DRIVERENTRY_HANDLER230_FORMULA.md`.",
        "",
        "## Handler 230 input mutations",
        "",
        "Handler `0x141B3533F` writes `+0x198` at `0x141B36B2B` and ends at",
        "`0x141B36D6F: jmp rax`. Each row replaces one direct context input with zero.",
        "",
        "| Input slot | Produced +0x198 | Next/status |",
        "|---:|---:|---:|",
    ]
    for row in dispatch230_mutations:
        status = (f"`0x{row['next']:X}`" if row["error"] is None else
                  f"FAULT at `0x{row['rip']:X}`: {row['error']}")
        lines.append(f"| `+0x{row['offset']:X}` | `0x{row['slot_198']:X}` | {status} |")
    lines += [
        "",
        "Only the rolling-key input `+0x00` changes both output and dispatch without",
        "faulting. Several other inputs are required as valid pointers/state.",
        "",
        "## Producer one-slot mutations",
        "",
        "| Input slot | Replacement | Produced +0x1B0 | Next/status |",
        "|---:|---:|---:|---:|",
    ]
    for row in producer_mutations:
        status = (f"`0x{row['next']:X}`" if row["error"] is None else
                  f"FAULT at `0x{row['rip']:X}`: {row['error']}")
        lines.append(
            f"| `+0x{row['offset']:X}` | `0x{row['value']:X}` | "
            f"`0x{row['slot_1b0']:X}` | {status} |"
        )
    lines += [
        "",
        "## Loop-control mutations",
        "",
        "| r12+0x1B0 | Next/status |",
        "|---:|---:|",
    ]
    for row in loop_mutations:
        status = (f"`0x{row['next']:X}`" if row["error"] is None else
                  f"FAULT at `0x{row['rip']:X}`: {row['error']}")
        lines.append(f"| `0x{row['value']:X}` | {status} |")
    lines += [
        "",
        "These are differential probes around the captured synthetic state, not a",
        "claim that the replacement values occur in a live driver.",
        "",
        "Reproduce: `python extract/replay_driverentry_states.py`.",
        "",
    ]
    (ROOT / "DRIVERENTRY_STATE_REPLAY.md").write_text("\n".join(lines), encoding="utf-8")
    print("[+] baseline producer and loop replay match VMPLift")
    print("[+] wrote DRIVERENTRY_STATE_REPLAY.md and extract/driverentry_state_replay.json")


if __name__ == "__main__":
    main()
