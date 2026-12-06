#!/usr/bin/env python3
"""
run_symtrace_chain_2.py — Run Triton symbolic execution on driver chain
index 2 (0-indexed) from all_driver_chains.json.

Target chain (index 2):
    vmenter:      0x14038d616
    seed:         0xebc299430c0dd9b3
    insns (ref):  7969
    transitions:  3
    natural_exit: True

Output:
    C:\\Users\\user\\Downloads\\eac\\extract\\symtrace_chain_2.json
"""

from __future__ import annotations

import json
import os
import struct
import sys
import time
from typing import Any, Dict, List

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from devirt_triton import (  # type: ignore
    DRIVER_PATH,
    OUT_DIR,
    PEImage,
    Emulator,
    STACK_BASE,
    STACK_SIZE,
    HEAP_BASE,
)

from triton import MemoryAccess

import devirt_triton as _dt
import time as _time
import struct as _struct
from triton import Instruction as _Instruction, OPCODE as _OPCODE, EXCEPTION as _EXCEPTION


def _run_patched(self, vmenter_va):  # type: ignore[override]
    self.set_initial_state(vmenter_va)
    halt_reason = "step_limit"
    last_va = vmenter_va
    steps = 0
    call_depth = 0
    start_wall = _time.time()
    WALL_BUDGET = 900.0  # 15 minutes
    while steps < self.step_limit:
        rip = int(self.ctx.getConcreteRegisterValue(self._reg("rip")))
        last_va = rip
        section = self.img.section_for(rip)
        opcode = self._fetch(rip, 16)
        if opcode is None:
            halt_reason = f"unmapped_rip=0x{rip:x}"
            break
        insn = _Instruction()
        insn.setOpcode(opcode)
        insn.setAddress(rip)
        is_call = False
        is_ret = False
        try:
            exc_code = self.ctx.processing(insn)
        except Exception as exc:
            halt_reason = f"processing_exception={type(exc).__name__}: {exc}"
            break
        if exc_code != _EXCEPTION.NO_FAULT:
            halt_reason = (
                f"cpu_fault={exc_code} "
                f"(disasm='{insn.getDisassembly()}' va=0x{rip:x})"
            )
            self._record(insn, section)
            break
        itype = insn.getType()
        if itype == _OPCODE.X86.CALL:
            is_call = True
        elif itype in (_OPCODE.X86.RET, _OPCODE.X86.RETF, _OPCODE.X86.RETFQ):
            is_ret = True
        elif itype == _OPCODE.X86.HLT:
            self._record(insn, section)
            halt_reason = "hlt"
            steps += 1
            break
        self._record(insn, section)
        if is_call:
            call_depth += 1
        if is_ret:
            call_depth -= 1
            if call_depth < 0:
                halt_reason = "top_level_ret"
                steps += 1
                break
        steps += 1
        if _time.time() - start_wall > WALL_BUDGET:
            halt_reason = f"wall_timeout_{int(WALL_BUDGET)}s"
            break
    final = self._dump_final(halt_reason, steps, last_va)
    final["wall_seconds"] = round(_time.time() - start_wall, 3)
    final["final_call_depth"] = call_depth
    return final


Emulator.run = _run_patched

TARGET = {
    "name":             "chain_2",
    "vmenter_va":       0x14038D616,
    "seed":             0xEBC299430C0DD9B3,
    "insns_expected":   7969,
    "transitions":      3,
    "natural_exit":     True,
    "chain_index":      2,
}

# Expected native insns: 7969. chain_1 observed ~5.5x handler/dispatcher
# overhead (907 native -> 5000 steps in ~102s). AST graph grows
# super-linearly; a single ctx.processing() call can block for minutes
# once the graph is large enough, so even wall-time watchdogs won't
# fire. Cap at 5000 steps to match chain_1 (shown to be tractable) and
# accept `step_limit` as the exit kind — the symbolic state at that
# point is the useful snapshot for chain_2.
STEP_LIMIT = 5000


def ast_to_str(ast) -> str:
    if ast is None:
        return ""
    try:
        s = str(ast)
    except Exception:
        return "<ast>"
    if len(s) > 4000:
        s = s[:4000] + " …<truncated>"
    return s


def run() -> Dict[str, Any]:
    img = PEImage.load(DRIVER_PATH)

    emu = Emulator(img, step_limit=STEP_LIMIT)
    t0 = time.time()
    result = emu.run(TARGET["vmenter_va"])
    wall = time.time() - t0

    def _slot(reg_name: str, offset: int) -> Dict[str, Any]:
        try:
            reg = emu._reg(reg_name)
            reg_conc = int(emu.ctx.getConcreteRegisterValue(reg))
            addr = reg_conc + offset
            mem = MemoryAccess(addr, 8)
            ast = emu.ctx.getMemoryAst(mem)
            cb  = bytes(emu.ctx.getConcreteMemoryAreaValue(addr, 8))
            cu  = struct.unpack("<Q", cb)[0]
            out: Dict[str, Any] = {
                "reg":       reg_name,
                "reg_final": hex(reg_conc),
                "offset":    hex(offset),
                "addr":      hex(addr),
                "concrete":  hex(cu),
                "ast":       ast_to_str(ast),
            }
            try:
                out["ast_unrolled"] = ast_to_str(emu.ctx.getAstContext().unroll(ast))
            except Exception as exc:
                out["ast_unrolled"] = f"<unroll error: {exc}>"
            try:
                out["ast_simplified"] = ast_to_str(emu.ctx.simplify(ast, True))
            except Exception as exc:
                out["ast_simplified"] = f"<simplify error: {exc}>"
            return out
        except Exception as exc:
            return {"reg": reg_name, "offset": hex(offset), "error": str(exc)}

    primary_slot_r12 = _slot("r12", 0x198)
    primary_slot_rbx = _slot("rbx", 0x198)

    def _addr_probe(addr: int, label: str) -> Dict[str, Any]:
        try:
            mem = MemoryAccess(addr, 8)
            ast = emu.ctx.getMemoryAst(mem)
            cb  = bytes(emu.ctx.getConcreteMemoryAreaValue(addr, 8))
            cu  = struct.unpack("<Q", cb)[0]
            out: Dict[str, Any] = {
                "label":    label,
                "addr":     hex(addr),
                "concrete": hex(cu),
                "ast":      ast_to_str(ast),
            }
            try:
                out["ast_unrolled"] = ast_to_str(emu.ctx.getAstContext().unroll(ast))
            except Exception as exc:
                out["ast_unrolled"] = f"<unroll error: {exc}>"
            try:
                out["ast_simplified"] = ast_to_str(emu.ctx.simplify(ast, True))
            except Exception as exc:
                out["ast_simplified"] = f"<simplify error: {exc}>"
            return out
        except Exception as exc:
            return {"label": label, "addr": hex(addr), "error": str(exc)}

    primary_slot_stack = _addr_probe(0x7fff001fefd8, "stack_primary_slot")

    r12_val = int(emu.ctx.getConcreteRegisterValue(emu._reg("r12")))
    primary_slot_addr = r12_val + 0x198
    primary_mem = MemoryAccess(primary_slot_addr, 8)
    try:
        primary_ast = emu.ctx.getMemoryAst(primary_mem)
        primary_ast_str = ast_to_str(primary_ast)
    except Exception as exc:
        primary_ast = None
        primary_ast_str = f"<error: {exc}>"
    primary_ast_unrolled = primary_slot_r12.get("ast_unrolled", "")
    primary_ast_simplified = primary_slot_r12.get("ast_simplified", "")

    slot_writes_by_offset: Dict[str, List[Dict[str, Any]]] = {}
    for insn_entry in emu.insn_log:
        d = insn_entry.get("disasm", "")
        if "+ 0x198" in d or "+0x198" in d:
            for m in insn_entry.get("mem", []):
                if m.get("size") == 8:
                    k = d.split("[")[1].split("]")[0]
                    slot_writes_by_offset.setdefault(k, []).append({
                        "va":     hex(insn_entry["va"]),
                        "addr":   hex(m["addr"]) if m.get("addr") else None,
                        "ast":    (m.get("ast") or "")[:400],
                    })

    primary_write: Dict[str, Any] = {}
    TARGET_ADDR = 0x7FFF001FEFD8
    sym_exprs = emu.ctx.getSymbolicExpressions()
    for mw in emu.mem_writes:
        if mw.get("addr") == TARGET_ADDR and mw.get("size") == 8:
            primary_write = {
                "va":   hex(mw["va"]),
                "addr": hex(mw["addr"]),
                "size": mw["size"],
                "ast":  (mw.get("ast") or ""),
            }
    if primary_write:
        ast_head = primary_write["ast"]
        import re
        m_ref = re.match(r"ref!(\d+)", ast_head)
        if m_ref:
            ref_id = int(m_ref.group(1))
            try:
                expr = sym_exprs[ref_id]
                ast = expr.getAst()
                primary_write["resolved_ast"] = ast_to_str(ast)
                try:
                    primary_write["resolved_ast_unrolled"] = \
                        ast_to_str(emu.ctx.getAstContext().unroll(ast))
                except Exception as exc:
                    primary_write["resolved_ast_unrolled"] = f"<unroll error: {exc}>"
                try:
                    primary_write["resolved_ast_simplified"] = \
                        ast_to_str(emu.ctx.simplify(ast, True))
                except Exception as exc:
                    primary_write["resolved_ast_simplified"] = f"<simplify error: {exc}>"
            except Exception as exc:
                primary_write["resolve_error"] = str(exc)

    try:
        primary_concrete_bytes = bytes(emu.ctx.getConcreteMemoryAreaValue(primary_slot_addr, 8))
        primary_concrete_u64 = struct.unpack("<Q", primary_concrete_bytes)[0]
    except Exception as exc:
        primary_concrete_u64 = None

    final_regs: Dict[str, Dict[str, Any]] = {}
    reg_names = (
        "rax", "rbx", "rcx", "rdx",
        "rsi", "rdi", "rbp", "rsp",
        "r8",  "r9",  "r10", "r11",
        "r12", "r13", "r14", "r15",
        "rip",
    )
    for rname in reg_names:
        try:
            reg = emu._reg(rname)
            conc = int(emu.ctx.getConcreteRegisterValue(reg))
            ast  = emu.ctx.getRegisterAst(reg)
            final_regs[rname] = {
                "concrete": hex(conc),
                "ast":      ast_to_str(ast),
            }
        except Exception as exc:
            final_regs[rname] = {"error": str(exc)}

    vip_snapshot: List[Dict[str, Any]] = []
    for off in range(-0x40, 0x200, 8):
        addr = r12_val + off
        mem = MemoryAccess(addr, 8)
        try:
            ast = emu.ctx.getMemoryAst(mem)
            cb  = bytes(emu.ctx.getConcreteMemoryAreaValue(addr, 8))
            cu  = struct.unpack("<Q", cb)[0]
            vip_snapshot.append({
                "offset": f"{off:+#x}",
                "addr":   hex(addr),
                "concrete_u64": hex(cu),
                "ast":    ast_to_str(ast),
            })
        except Exception as exc:
            vip_snapshot.append({"offset": f"{off:+#x}", "error": str(exc)})

    halt_kind = result["halt_reason"]
    exit_kind = (
        "ret" if halt_kind == "top_level_ret" else
        "limit" if halt_kind == "step_limit" else
        "crash" if "fault" in halt_kind or "exception" in halt_kind else
        "hlt" if halt_kind == "hlt" else
        halt_kind
    )

    total_sym_exprs = len(emu.ctx.getSymbolicExpressions())
    total_sym_vars  = len(emu.ctx.getSymbolicVariables())

    summary = {
        "target":            TARGET,
        "halt_reason":       halt_kind,
        "exit_kind":         exit_kind,
        "emulated_insns":    result["steps"],
        "final_call_depth":  result.get("final_call_depth"),
        "last_va":           hex(result["last_va"]),
        "wall_seconds":      round(wall, 3),
        "symbolic_exprs":    total_sym_exprs,
        "symbolic_vars":     total_sym_vars,
        "mem_writes_total":  len(emu.mem_writes),
        "reg_writes_total":  len(emu.reg_writes),
        "primary_slot": {
            "addr":                 hex(primary_slot_addr),
            "concrete":             (hex(primary_concrete_u64) if primary_concrete_u64 is not None else None),
            "ast":                  primary_ast_str,
            "ast_length":           len(primary_ast_str),
            "ast_unrolled":         primary_ast_unrolled,
            "ast_unrolled_length":  len(primary_ast_unrolled),
            "ast_simplified":       primary_ast_simplified,
        },
        "primary_slot_r12":        primary_slot_r12,
        "primary_slot_rbx":        primary_slot_rbx,
        "primary_slot_stack":      primary_slot_stack,
        "primary_write_stack":     primary_write,
        "slot_0x198_writes":       slot_writes_by_offset,
        "final_regs":        final_regs,
        "vip_region_r12":    vip_snapshot,
    }

    payload = {
        "meta":        summary,
        "insns":       emu.insn_log,
        "reg_writes":  emu.reg_writes,
        "mem_writes":  emu.mem_writes,
        "sym_vars":    emu.sym_vars,
    }

    out_path = os.path.join(OUT_DIR, "symtrace_chain_2.json")
    with open(out_path, "w", encoding="utf-8") as fp:
        json.dump(payload, fp, indent=1, default=str)

    summary["output_path"] = out_path
    return summary


def main() -> int:
    summary = run()

    print(json.dumps({
        "target":           summary["target"],
        "halt_reason":      summary["halt_reason"],
        "exit_kind":        summary["exit_kind"],
        "emulated_insns":   summary["emulated_insns"],
        "final_call_depth": summary["final_call_depth"],
        "last_va":          summary["last_va"],
        "wall_seconds":     summary["wall_seconds"],
        "symbolic_exprs":   summary["symbolic_exprs"],
        "symbolic_vars":    summary["symbolic_vars"],
        "mem_writes":       summary["mem_writes_total"],
        "reg_writes":       summary["reg_writes_total"],
        "primary_slot":     {
            "addr":       summary["primary_slot"]["addr"],
            "concrete":   summary["primary_slot"]["concrete"],
            "ast_length": summary["primary_slot"]["ast_length"],
            "ast_head":   summary["primary_slot"]["ast"][:600],
            "ast_unrolled_length": summary["primary_slot"]["ast_unrolled_length"],
            "ast_unrolled_head":   summary["primary_slot"]["ast_unrolled"][:600],
        },
        "primary_slot_r12_probe": summary["primary_slot_r12"],
        "primary_slot_rbx_probe": summary["primary_slot_rbx"],
        "primary_slot_stack_probe": {
            **{k: v for k, v in summary["primary_slot_stack"].items() if k != "ast_unrolled"},
            "ast_unrolled_length": len(summary["primary_slot_stack"].get("ast_unrolled") or ""),
            "ast_unrolled_head": (summary["primary_slot_stack"].get("ast_unrolled") or "")[:800],
        },
        "slot_0x198_write_sites": {
            k: [{"va": w["va"], "addr": w["addr"], "ast_head": w["ast"][:200]} for w in v]
            for k, v in summary["slot_0x198_writes"].items()
        },
        "output_path":      summary["output_path"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
