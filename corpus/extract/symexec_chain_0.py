#!/usr/bin/env python3
"""
symexec_chain_0.py — Run Triton-based symbolic executor on target chain index 0
from `all_driver_chains.json` and dump the full symbolic state at natural exit
or step limit to symtrace_chain_0.json.

Reuses the Emulator class from `devirt_triton.py`.

Chain #0:
  vmenter_va:  0x14038d288
  seed:        0xcb588fdc8c7fd61
  insns:       940
  transitions: 2
  natural_exit: True
"""
from __future__ import annotations

import json
import os
import struct
import sys
import time
from typing import Any, Dict, List

# Reuse Emulator/PEImage from devirt_triton.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import devirt_triton as DT  # noqa: E402

from triton import MemoryAccess, Instruction, OPCODE, EXCEPTION  # noqa: E402

CHAIN_INDEX = 0
EXTRACT_DIR = DT.OUT_DIR
CHAINS_JSON = os.path.join(EXTRACT_DIR, "all_driver_chains.json")
OUT_JSON    = os.path.join(EXTRACT_DIR, "symtrace_chain_0.json")

# Step limit: ~3x expected insns so we have head-room past natural exit if the
# accounting is off, floor 2000.  Chain 0 is 940 insns → 3000 limit.
STEP_LIMIT_FACTOR = 3
STEP_LIMIT_FLOOR  = 2000


def ast_size(ast) -> int:
    """Count nodes in a Triton AST (best-effort, iterative to avoid recursion)."""
    if ast is None:
        return 0
    seen = 0
    stack = [ast]
    while stack:
        node = stack.pop()
        seen += 1
        try:
            children = list(node.getChildren())
        except Exception:
            children = []
        stack.extend(children)
    return seen


def ast_to_str(ast) -> str:
    if ast is None:
        return "<null>"
    try:
        s = str(ast)
    except Exception:
        return "<str-fail>"
    return s


def main() -> int:
    with open(CHAINS_JSON, "r", encoding="utf-8") as fp:
        chains = json.load(fp)
    chain = chains[CHAIN_INDEX]

    vmenter_va = int(chain["vmenter"], 16)
    seed       = int(chain["seed"],    16)
    expected   = int(chain["insns"])
    natural    = bool(chain["natural_exit"])

    step_limit = max(STEP_LIMIT_FLOOR, expected * STEP_LIMIT_FACTOR)

    print(f"[chain 0] vmenter=0x{vmenter_va:x} seed=0x{seed:x} "
          f"expected_insns={expected} natural_exit={natural} "
          f"step_limit={step_limit}", flush=True)

    img = DT.PEImage.load(DT.DRIVER_PATH)
    emu = DT.Emulator(img, step_limit=step_limit)

    # Patch Emulator.run to also abort when execution leaves PE sections
    # (otherwise the trace runs away into zero-filled heap after a bad call).
    t0 = time.time()
    result = _run_with_pe_bound(emu, vmenter_va)
    elapsed = time.time() - t0

    print(f"[chain 0] halt_reason={result['halt_reason']} steps={result['steps']} "
          f"wall={result.get('wall_seconds')}s elapsed={elapsed:.2f}s", flush=True)

    ctx = emu.ctx

    # ------------------------------------------------------------- final state
    final_regs: Dict[str, Any] = {}
    reg_names = [
        "rax", "rbx", "rcx", "rdx", "rsi", "rdi", "rbp", "rsp",
        "r8", "r9", "r10", "r11", "r12", "r13", "r14", "r15",
        "rip",
    ]
    for rname in reg_names:
        r = getattr(ctx.registers, rname)
        try:
            conc = int(ctx.getConcreteRegisterValue(r))
        except Exception:
            conc = None
        ast = ctx.getRegisterAst(r)
        final_regs[rname] = {
            "concrete": (hex(conc) if conc is not None else None),
            "ast_size": ast_size(ast),
            "ast_str":  ast_to_str(ast),
        }

    # ------------------------------------------------- primary operand [r12+0x198]
    r12_conc = int(ctx.getConcreteRegisterValue(ctx.registers.r12))
    primary_addr = r12_conc + 0x198
    primary_bytes_bits: List[int] = []
    primary_asts: List[Any] = []
    for i in range(8):
        mem = MemoryAccess(primary_addr + i, 1)
        byte_ast = ctx.getMemoryAst(mem)
        primary_asts.append(byte_ast)
    # Build a full 8-byte AST via concat of individual byte ASTs.
    # Triton also has getMemoryAst(MemoryAccess(addr, 8)) which gives a clean expr.
    primary_qword_ast = ctx.getMemoryAst(MemoryAccess(primary_addr, 8))
    try:
        primary_qword_conc = int(ctx.getConcreteMemoryValue(MemoryAccess(primary_addr, 8)))
    except Exception:
        primary_qword_conc = None

    # Check whether any memory write touched the primary slot
    primary_touched = any(
        (w.get("addr") is not None and
         primary_addr <= int(w["addr"]) < primary_addr + 8)
        for w in emu.mem_writes
    )

    primary_slot = {
        "addr":          hex(primary_addr),
        "r12_concrete":  hex(r12_conc),
        "offset":        "+0x198",
        "ast_size":      ast_size(primary_qword_ast),
        "ast_str":       ast_to_str(primary_qword_ast),
        "concrete":      (hex(primary_qword_conc) if primary_qword_conc is not None else None),
        "touched_by_trace": primary_touched,
        "per_byte": [
            {
                "addr":     hex(primary_addr + i),
                "ast_size": ast_size(primary_asts[i]),
                "ast_str":  ast_to_str(primary_asts[i]),
            }
            for i in range(8)
        ],
    }

    # ---------------------- symbolic expression / AST size aggregate statistics
    sym_exprs = ctx.getSymbolicExpressions()
    try:
        num_sym_exprs = len(sym_exprs)
    except TypeError:
        # Some triton versions return dict, some list
        num_sym_exprs = sum(1 for _ in sym_exprs)
    sym_vars = ctx.getSymbolicVariables()
    try:
        num_sym_vars = len(sym_vars)
    except TypeError:
        num_sym_vars = sum(1 for _ in sym_vars)

    # ----------- AST size of the register writes in emu.reg_writes (string lens)
    reg_write_ast_lens  = [len(r["ast"]) for r in emu.reg_writes]
    mem_write_ast_lens  = [len(r["ast"]) for r in emu.mem_writes]

    # ---------------------------------------------- also dump a 0x200-wide VIP window
    vip_dump = []
    for off in range(-0x40, 0x200, 8):
        addr = r12_conc + off
        try:
            qast  = ctx.getMemoryAst(MemoryAccess(addr, 8))
            qconc = int(ctx.getConcreteMemoryValue(MemoryAccess(addr, 8)))
        except Exception:
            continue
        vip_dump.append({
            "addr":     hex(addr),
            "offset":   f"{off:+#x}",
            "concrete": hex(qconc),
            "ast_size": ast_size(qast),
            "ast_str":  ast_to_str(qast),
        })

    summary = {
        "chain_index": CHAIN_INDEX,
        "chain_meta":  chain,
        "vmenter_va":  hex(vmenter_va),
        "seed":        hex(seed),
        "step_limit":  step_limit,
        "halt_reason": result["halt_reason"],
        "insns_emulated": result["steps"],
        "expected_insns": expected,
        "natural_exit_flag_from_chain": natural,
        "last_va":     hex(result["last_va"]),
        "final_call_depth": result.get("final_call_depth"),
        "wall_seconds":  result.get("wall_seconds"),
        "elapsed_sec":   round(elapsed, 2),
        "reg_writes_count": len(emu.reg_writes),
        "mem_writes_count": len(emu.mem_writes),
        "num_sym_vars":     num_sym_vars,
        "num_sym_exprs":    num_sym_exprs,
        "reg_write_ast_len_total": sum(reg_write_ast_lens),
        "mem_write_ast_len_total": sum(mem_write_ast_lens),
        "reg_write_ast_len_max":   max(reg_write_ast_lens) if reg_write_ast_lens else 0,
        "mem_write_ast_len_max":   max(mem_write_ast_lens) if mem_write_ast_lens else 0,
        "final_regs":    final_regs,
        "primary_slot":  primary_slot,
        "vip_window":    vip_dump,
    }

    payload = {
        "meta":       summary,
        "insns":      emu.insn_log,
        "reg_writes": emu.reg_writes,
        "mem_writes": emu.mem_writes,
    }

    with open(OUT_JSON, "w", encoding="utf-8") as fp:
        json.dump(payload, fp, indent=1, default=str)

    print(f"[chain 0] wrote {OUT_JSON}  size={os.path.getsize(OUT_JSON)} bytes", flush=True)

    # ---- print the compact structured status that the caller reads
    status = {
        "chain_index":        CHAIN_INDEX,
        "vmenter":            hex(vmenter_va),
        "seed":               hex(seed),
        "insns_emulated":     result["steps"],
        "expected_insns":     expected,
        "halt_reason":        result["halt_reason"],
        "exit_kind":          _classify_halt(result["halt_reason"]),
        "last_va":            hex(result["last_va"]),
        "final_call_depth":   result.get("final_call_depth"),
        "wall_seconds":       result.get("wall_seconds"),
        "reg_writes_count":   len(emu.reg_writes),
        "mem_writes_count":   len(emu.mem_writes),
        "num_sym_vars":       num_sym_vars,
        "num_sym_exprs":      num_sym_exprs,
        "primary_slot_r12_plus_0x198": {
            "addr":     primary_slot["addr"],
            "concrete": primary_slot["concrete"],
            "ast_size": primary_slot["ast_size"],
            "ast_str":  primary_slot["ast_str"],
            "touched_by_trace": primary_slot["touched_by_trace"],
            "per_byte_vars": [b["ast_str"] for b in primary_slot["per_byte"]],
        },
        "out_path":           OUT_JSON,
    }
    print("STATUS:")
    print(json.dumps(status, indent=2))
    return 0


def _run_with_pe_bound(emu, vmenter_va: int) -> Dict[str, Any]:
    """Clone of Emulator.run that aborts the moment RIP falls outside any
    mapped PE section (otherwise a bad [rsp+8] call drives us into zero-
    filled heap and the recorded trace fills with bogus `add [rax], al`)."""
    emu.set_initial_state(vmenter_va)
    halt_reason = "step_limit"
    last_va = vmenter_va
    steps = 0
    call_depth = 0
    start_wall = time.time()

    while steps < emu.step_limit:
        rip = int(emu.ctx.getConcreteRegisterValue(emu.ctx.registers.rip))
        last_va = rip
        section = emu.img.section_for(rip)
        if section is None:
            halt_reason = f"outside_pe=0x{rip:x}"
            break
        opcode  = emu._fetch(rip, 16)
        if opcode is None:
            halt_reason = f"unmapped_rip=0x{rip:x}"
            break

        insn = Instruction()
        insn.setOpcode(opcode)
        insn.setAddress(rip)

        is_call = False
        is_ret  = False

        try:
            exc_code = emu.ctx.processing(insn)
        except Exception as exc:
            halt_reason = f"processing_exception={type(exc).__name__}: {exc}"
            break
        if exc_code != EXCEPTION.NO_FAULT:
            halt_reason = (
                f"cpu_fault={exc_code} "
                f"(disasm='{insn.getDisassembly()}' va=0x{rip:x})"
            )
            emu._record(insn, section)
            break

        itype = insn.getType()
        if itype == OPCODE.X86.CALL:
            is_call = True
        elif itype in (OPCODE.X86.RET, OPCODE.X86.RETF, OPCODE.X86.RETFQ):
            is_ret = True
        elif itype == OPCODE.X86.HLT:
            emu._record(insn, section)
            halt_reason = "hlt"
            steps += 1
            break

        emu._record(insn, section)

        if is_call:
            call_depth += 1
        if is_ret:
            call_depth -= 1
            if call_depth < 0:
                halt_reason = "top_level_ret"
                steps += 1
                break

        steps += 1
        if time.time() - start_wall > 120.0:
            halt_reason = "wall_timeout_120s"
            break

    final = emu._dump_final(halt_reason, steps, last_va)
    final["wall_seconds"] = round(time.time() - start_wall, 3)
    final["final_call_depth"] = call_depth
    return final


def _classify_halt(reason: str) -> str:
    r = reason.lower()
    if r.startswith("top_level_ret"):
        return "ret"
    if r == "hlt":
        return "hlt"
    if r.startswith("step_limit"):
        return "limit"
    if r.startswith("wall_timeout"):
        return "limit_walltime"
    if r.startswith("unmapped_rip") or r.startswith("outside_pe"):
        return "crash_unmapped"
    if r.startswith("cpu_fault") or r.startswith("processing_exception"):
        return "crash"
    return "unknown"


if __name__ == "__main__":
    sys.exit(main())
