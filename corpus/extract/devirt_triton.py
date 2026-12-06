#!/usr/bin/env python3
"""
devirt_triton.py — Triton-based symbolic lifter for EAC VMENTER prologues.

Fuse's approach:
  1. Load the driver PE into TritonContext memory (all sections).
  2. Set DriverEntry-shaped symbolic inputs (rcx/rdx/r8/r9) + rsp + r12.
  3. Symbolically execute from the VMENTER address, following jumps/calls.
  4. Record every memory + register write as symbolic expressions.
  5. Dump a JSON trace so an SSA / optimization pass can run over it.

Run:
    python devirt_triton.py <vmenter_va_hex>
or, with no args, exercise all scout targets.
"""

from __future__ import annotations

import json
import os
import struct
import sys
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import pefile
from triton import (
    ARCH,
    CPUSIZE,
    EXCEPTION,
    MODE,
    MemoryAccess,
    Instruction,
    OPCODE,
    TritonContext,
)

DRIVER_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT_DIR     = r"C:\Users\user\Downloads\eac\extract"

# Scout targets (from Scout's JSON).  Natural-exit chains from all_driver_chains.json.
SCOUT_TARGETS: List[Dict[str, Any]] = [
    {"name": "shortest_natural", "vmenter_va": 0x14041BF98, "seed": 0x950CD9E11932A8F7,
     "first_handler": 0x140095216, "insns_expected": 271},
    {"name": "medium_natural",   "vmenter_va": 0x1403C5386, "seed": 0x9281B3F79BCD726C,
     "first_handler": 0x142680F2E, "insns_expected": 1000},
    {"name": "driver_entry",     "vmenter_va": 0x14046E812, "seed": 0x43DFAAD29144AE98,
     "first_handler": 0x142517718, "insns_expected": 1973},
]

STACK_BASE  = 0x7FFF_0000_0000      # top of synthetic stack
STACK_SIZE  = 0x200000              # 2 MiB
RSP_INIT    = STACK_BASE + STACK_SIZE - 0x1000
HEAP_BASE   = 0x6000_0000_0000      # synthetic heap for symbolic ptrs
HEAP_SIZE   = 0x100000

# Step limits per target.
GLOBAL_STEP_LIMIT = 4000


# ──────────────────────────────────────────────────────────────────────────────
# PE mapping
# ──────────────────────────────────────────────────────────────────────────────

@dataclass
class PEImage:
    path: str
    base: int
    end:  int
    sections: List[Tuple[int, int, bytes, str]] = field(default_factory=list)  # (va, size, data, name)

    @classmethod
    def load(cls, path: str) -> "PEImage":
        pe = pefile.PE(path, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        end  = base
        sections = []
        for s in pe.sections:
            va   = base + s.VirtualAddress
            vsz  = s.Misc_VirtualSize
            raw  = bytes(s.get_data())
            if len(raw) < vsz:
                raw = raw + b"\x00" * (vsz - len(raw))
            else:
                raw = raw[:vsz]
            name = s.Name.rstrip(b"\x00").decode(errors="replace") or "<unnamed>"
            sections.append((va, vsz, raw, name))
            if va + vsz > end:
                end = va + vsz
        return cls(path=path, base=base, end=end, sections=sections)

    def read(self, va: int, size: int) -> Optional[bytes]:
        for sva, ssz, data, _name in self.sections:
            if sva <= va and va + size <= sva + ssz:
                off = va - sva
                return data[off:off + size]
        return None

    def section_for(self, va: int) -> Optional[str]:
        for sva, ssz, _data, name in self.sections:
            if sva <= va < sva + ssz:
                return name
        return None


# ──────────────────────────────────────────────────────────────────────────────
# Triton driver
# ──────────────────────────────────────────────────────────────────────────────

class Emulator:
    def __init__(self, img: PEImage, *, step_limit: int = GLOBAL_STEP_LIMIT) -> None:
        self.img = img
        self.step_limit = step_limit
        self.ctx = TritonContext(ARCH.X86_64)
        # Modes
        self.ctx.setMode(MODE.ALIGNED_MEMORY, True)
        self.ctx.setMode(MODE.CONSTANT_FOLDING, True)
        self.ctx.setMode(MODE.AST_OPTIMIZATIONS, True)
        # NOTE: ONLY_ON_SYMBOLIZED is intentionally OFF so every write
        # (including concrete constant loads like `movabs rax, k1`) gets a
        # symbolic expression — that way the k1/k2 obfuscation constants
        # show up in the trace and later folding passes can collapse them.
        # Writes we observed during this run:
        self.reg_writes: List[Dict[str, Any]] = []
        self.mem_writes: List[Dict[str, Any]] = []
        self.insn_log:   List[Dict[str, Any]] = []
        self.sym_vars:   Dict[str, str] = {}      # var name → tag
        self.unknown_mem_vars: Dict[int, str] = {}  # addr → var name, for lazy symbolic memory

        self._map_pe()
        self._map_stack_and_heap()

    # ---------------------------------------------------------------- memory

    def _map_pe(self) -> None:
        for sva, _sz, data, _name in self.img.sections:
            self.ctx.setConcreteMemoryAreaValue(sva, data)

    def _map_stack_and_heap(self) -> None:
        # Pre-zero stack range and heap range so loads from them are defined.
        self.ctx.setConcreteMemoryAreaValue(STACK_BASE, b"\x00" * STACK_SIZE)
        self.ctx.setConcreteMemoryAreaValue(HEAP_BASE,  b"\x00" * HEAP_SIZE)
        # Make the VIP-context region symbolic so handler loads from [r12+K]
        # produce symbolic expressions (otherwise ALIGNED_MEMORY resolves them
        # to concrete 0 bytes and the trace loses handler data-flow).
        vip_base = HEAP_BASE + 0x400     # r12 points here
        vip_span = 0x400                 # covers [r12 .. r12+0x3ff], plenty for VM ctx
        for off in range(vip_span):
            addr = vip_base - 0x200 + off  # 0x200 below and 0x200 above r12
            sv = self.ctx.symbolizeMemory(MemoryAccess(addr, 1), f"vip_ctx_{off:03x}")
            self.sym_vars[sv.getName()] = f"vip_ctx[0x{addr - vip_base:+#x}]"

    # ------------------------------------------------------------- registers

    def _reg(self, name: str):
        return getattr(self.ctx.registers, name)

    def set_initial_state(self, vmenter_va: int) -> None:
        # Concrete rsp (so the stack lives in mapped memory).
        self.ctx.setConcreteRegisterValue(self._reg("rsp"), RSP_INIT)
        # RIP at VMENTER
        self.ctx.setConcreteRegisterValue(self._reg("rip"), vmenter_va)

        # Symbolize DriverEntry args + r12 (VIP pointer) + a few callee-saved.
        for rname, tag in [
            ("rcx", "arg0_DriverObject"),
            ("rdx", "arg1_RegistryPath"),
            ("r8",  "arg2"),
            ("r9",  "arg3"),
            ("r12", "r12_VIP_pointer"),
            ("r13", "r13"),
            ("r14", "r14"),
            ("r15", "r15"),
            ("rbx", "rbx"),
            ("rbp", "rbp"),
            ("rsi", "rsi"),
            ("rdi", "rdi"),
        ]:
            sv = self.ctx.symbolizeRegister(self._reg(rname), tag)
            self.sym_vars[sv.getName()] = tag

        # Point r12 somewhere valid in the heap so when VMENTER does
        # `mov [r12], rax` the write lands in mapped memory.  We *also*
        # keep r12 symbolic above, but for memory addressing Triton needs a
        # concrete fallback — setConcreteRegisterValue + symbolizeRegister
        # yields a symbolic value whose concrete evaluation is the number we
        # picked.  That lets store/load addresses be concrete while the *value*
        # remains symbolic in the expressions.
        self.ctx.setConcreteRegisterValue(self._reg("r12"), HEAP_BASE + 0x400)
        # Same trick for rsp: concrete evaluates to RSP_INIT while uses of rsp
        # in address math stay concrete.  (We leave rsp non-symbolic entirely.)

    # ------------------------------------------------------------- stepping

    def _fetch(self, va: int, size: int = 16) -> Optional[bytes]:
        # Try the PE map first.
        data = self.img.read(va, size)
        if data is not None:
            return data
        # Fall back to Triton concrete memory (handles cross-section fetches).
        try:
            return bytes(self.ctx.getConcreteMemoryAreaValue(va, size))
        except Exception:
            return None

    def run(self, vmenter_va: int) -> Dict[str, Any]:
        self.set_initial_state(vmenter_va)

        halt_reason = "step_limit"
        last_va = vmenter_va
        steps = 0
        call_depth = 0        # +1 on CALL, −1 on RET; exit when < 0
        start_wall = time.time()

        while steps < self.step_limit:
            rip = int(self.ctx.getConcreteRegisterValue(self._reg("rip")))
            last_va = rip
            section = self.img.section_for(rip)
            opcode  = self._fetch(rip, 16)
            if opcode is None:
                halt_reason = f"unmapped_rip=0x{rip:x}"
                break

            insn = Instruction()
            insn.setOpcode(opcode)
            insn.setAddress(rip)

            is_call = False
            is_ret  = False

            try:
                exc_code = self.ctx.processing(insn)
            except Exception as exc:
                halt_reason = f"processing_exception={type(exc).__name__}: {exc}"
                break
            if exc_code != EXCEPTION.NO_FAULT:
                halt_reason = (
                    f"cpu_fault={exc_code} "
                    f"(disasm='{insn.getDisassembly()}' va=0x{rip:x})"
                )
                self._record(insn, section)
                break

            itype = insn.getType()
            if itype == OPCODE.X86.CALL:
                is_call = True
            elif itype in (OPCODE.X86.RET, OPCODE.X86.RETF, OPCODE.X86.RETFQ):
                is_ret = True
            elif itype == OPCODE.X86.HLT:
                self._record(insn, section)
                halt_reason = "hlt"
                steps += 1
                break

            # Record instruction effects.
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

            # Watchdog on wall time.
            if time.time() - start_wall > 60.0:
                halt_reason = "wall_timeout_60s"
                break

        final = self._dump_final(halt_reason, steps, last_va)
        final["wall_seconds"] = round(time.time() - start_wall, 3)
        final["final_call_depth"] = call_depth
        return final

    # ------------------------------------------------------------- recording

    def _record(self, insn: Instruction, section: Optional[str]) -> None:
        entry: Dict[str, Any] = {
            "va":   insn.getAddress(),
            "size": insn.getSize(),
            "disasm": insn.getDisassembly(),
            "section": section,
            "regs":   [],
            "mem":    [],
        }
        for sym_expr in insn.getSymbolicExpressions():
            dest = sym_expr.getOrigin()
            ast  = sym_expr.getAst()
            if ast is None:
                continue
            ast_str = self._ast_to_str(ast)
            kind = "reg" if hasattr(dest, "getName") else "mem"
            if kind == "reg":
                try:
                    rname = dest.getName()
                except Exception:
                    rname = "?"
                # Skip rip & flag housekeeping in the per-insn log to keep
                # the trace focused on data flow.
                if rname in {"rip"} or rname in {"cf", "pf", "af", "zf", "sf", "tf", "if", "df", "of", "nt", "rf", "vm", "ac", "vif", "vip", "id"}:
                    continue
                entry["regs"].append({"name": rname, "ast": ast_str})
                self.reg_writes.append({"va": insn.getAddress(), "reg": rname, "ast": ast_str})
            else:
                try:
                    addr = dest.getAddress()
                    size = dest.getSize()
                except Exception:
                    addr, size = None, None
                entry["mem"].append({"addr": addr, "size": size, "ast": ast_str})
                self.mem_writes.append({"va": insn.getAddress(), "addr": addr, "size": size, "ast": ast_str})
        self.insn_log.append(entry)

    @staticmethod
    def _ast_to_str(ast) -> str:
        try:
            s = str(ast)
        except Exception:
            s = "<ast>"
        # cap each AST string so JSON stays usable
        if len(s) > 1500:
            s = s[:1500] + " …<truncated>"
        return s

    def _dump_final(self, halt_reason: str, steps: int, last_va: int) -> Dict[str, Any]:
        final: Dict[str, Any] = {
            "halt_reason": halt_reason,
            "steps": steps,
            "last_va": last_va,
        }
        for rname in ("rax", "rcx", "rdx", "r12", "r13", "rsp", "rip"):
            r = self._reg(rname)
            try:
                conc = int(self.ctx.getConcreteRegisterValue(r))
            except Exception:
                conc = None
            ast = self.ctx.getRegisterAst(r)
            final[rname] = {
                "concrete": (hex(conc) if conc is not None else None),
                "ast":      self._ast_to_str(ast) if ast is not None else None,
            }
        # VIP slot (r12 points into heap, VMENTER writes seed to [r12])
        try:
            r12_val = int(self.ctx.getConcreteRegisterValue(self._reg("r12")))
            vip_bytes = bytes(self.ctx.getConcreteMemoryAreaValue(r12_val, 8))
            final["r12_target_qword"] = hex(struct.unpack("<Q", vip_bytes)[0])
        except Exception as exc:
            final["r12_target_qword_error"] = str(exc)
        return final


# ──────────────────────────────────────────────────────────────────────────────
# Target runner
# ──────────────────────────────────────────────────────────────────────────────

def run_target(img: PEImage, target: Dict[str, Any], step_limit: int) -> Dict[str, Any]:
    emu = Emulator(img, step_limit=step_limit)
    t0 = time.time()
    result = emu.run(target["vmenter_va"])
    elapsed = time.time() - t0

    # Measure how far past the VMENTER prologue (40 bytes) + first_handler
    # we actually travelled.
    visited_handlers: List[int] = []
    in_handler = False
    first_handler_va = target["first_handler"]
    for row in emu.insn_log:
        if row["va"] == first_handler_va:
            in_handler = True
        if in_handler:
            visited_handlers.append(row["va"])

    summary = {
        "target":   target["name"],
        "vmenter":  hex(target["vmenter_va"]),
        "seed":     hex(target["seed"]),
        "first_handler": hex(first_handler_va),
        "expected_insns": target["insns_expected"],
        "emulated_insns": result["steps"],
        "reached_first_handler": any(r["va"] == first_handler_va for r in emu.insn_log),
        "halt_reason": result["halt_reason"],
        "last_va":    hex(result["last_va"]),
        "rax_final":  result["rax"],
        "r12_final":  result["r12"],
        "r12_target_qword": result.get("r12_target_qword"),
        "wall_seconds": result.get("wall_seconds"),
        "mem_writes_count": len(emu.mem_writes),
        "reg_writes_count": len(emu.reg_writes),
        "elapsed_sec": round(elapsed, 2),
    }

    # Dump full trace per target.
    trace_path = os.path.join(
        OUT_DIR,
        f"trace_{target['name']}_{target['vmenter_va']:x}.json",
    )
    trace_payload = {
        "meta":    summary,
        "insns":   emu.insn_log,
        "reg_writes": emu.reg_writes,
        "mem_writes": emu.mem_writes,
    }
    with open(trace_path, "w", encoding="utf-8") as fp:
        json.dump(trace_payload, fp, indent=1, default=str)
    summary["trace_path"] = trace_path

    return summary


def main(argv: List[str]) -> int:
    img = PEImage.load(DRIVER_PATH)

    if len(argv) > 1:
        # Allow ad-hoc VA invocation.
        va = int(argv[1], 16)
        targets = [{
            "name": f"adhoc_{va:x}",
            "vmenter_va": va,
            "seed": 0,
            "first_handler": 0,
            "insns_expected": GLOBAL_STEP_LIMIT,
        }]
    else:
        targets = SCOUT_TARGETS

    summaries = []
    for tgt in targets:
        # Per-target step limit = 2× expected insns (room to breathe), floored at 400.
        step_limit = max(400, min(GLOBAL_STEP_LIMIT, tgt["insns_expected"] * 2))
        s = run_target(img, tgt, step_limit)
        summaries.append(s)
        print(json.dumps(s, indent=2))

    summary_path = os.path.join(OUT_DIR, "devirt_triton_summary.json")
    with open(summary_path, "w", encoding="utf-8") as fp:
        json.dump(summaries, fp, indent=2, default=str)
    print(f"\n[saved summary] {summary_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
