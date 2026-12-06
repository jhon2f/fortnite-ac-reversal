#!/usr/bin/env python3
"""
devirt_miasm.py — miasm symbolic lifter for EAC VMENTER chains.

Backup path per fuse's approach:
  1. Load driver PE via miasm Container.
  2. Disassemble from VMENTER, following calls (dispatcher inlined).
  3. Build IRCFG with the plain Lifter_X86_64 (not the model_call variant,
     so dispatcher semantics are emitted inline).
  4. Fire a SymbolicExecutionEngine starting at VMENTER with every GPR
     and flag symbolized (RSP = concrete symbolic base so the stack is
     addressable; r12 = VIP pointer, symbolic).
  5. Step by repeatedly disassembling/lifting newly-reachable concrete
     addresses after each `run_at` return — the VM uses indirect jumps
     which miasm cannot resolve statically, so we incrementally extend
     the IRCFG until the PC becomes symbolic (= first VM-opaque dispatch).
  6. Dump symbolic equations for key registers + sample memory writes.
  7. Also emit the raw (pre-SE) IR of all reached blocks and, where
     possible, run miasm's dead-code removal pass.

Usage:  python devirt_miasm.py [shortest_natural|medium_natural|driver_entry]
"""
from __future__ import annotations

import sys
import os
import warnings
import json
import traceback
from collections import OrderedDict

warnings.filterwarnings("ignore")

from miasm.core.locationdb import LocationDB
from miasm.analysis.binary import Container
from miasm.analysis.machine import Machine
from miasm.ir.symbexec import SymbolicExecutionEngine
from miasm.expression.expression import (
    ExprInt, ExprId, ExprMem, ExprLoc, ExprOp, ExprSlice, ExprCond, ExprCompose, Expr,
)
from miasm.expression.simplifications import expr_simp
from miasm.analysis.data_flow import DeadRemoval

DRIVER_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"

TARGETS = {
    "shortest_natural": {
        "vmenter_va": 0x14041BF98,
        "seed":       0x950CD9E11932A8F7,
        "first_handler": 0x140095216,
        "insns_expected": 271,
    },
    "medium_natural": {
        "vmenter_va": 0x1403C5386,
        "seed":       0x9281B3F79BCD726C,
        "first_handler": 0x142680F2E,
        "insns_expected": 1000,
    },
    "driver_entry": {
        "vmenter_va": 0x14046E812,
        "seed":       0x43DFAAD29144AE98,
        "first_handler": 0x142517718,
        "insns_expected": 1973,
    },
}

GPR_NAMES = ("RAX","RBX","RCX","RDX","RSI","RDI","RBP",
             "R8","R9","R10","R11","R12","R13","R14","R15")
FLAG_NAMES = ("zf","nf","pf","of","cf","af","df","tf","i_f")


def build_initial_state(lifter, keep_rsp_concrete=True):
    """Every GPR symbolic; RSP optionally concretized to a safe stack base.

    Flags symbolic too. Returns dict[ExprId -> Expr] suitable for SE engine.
    """
    state = {}
    # GPR = symbolic
    for name in GPR_NAMES:
        reg = lifter.arch.regs.all_regs_ids_byname[name]
        state[reg] = ExprId("init_" + name, 64)
    # RSP: symbolic too, but with stable name so writes look sane
    rsp = lifter.arch.regs.all_regs_ids_byname["RSP"]
    if keep_rsp_concrete:
        # Concrete symbolic base so stack slot addressing resolves to a
        # single stable form (otherwise [init_RSP + N] vs [init_RSP + M]
        # gets confusing in the dump). Pick a page-aligned magic value.
        state[rsp] = ExprInt(0x7FFF0000, 64)
    else:
        state[rsp] = ExprId("init_RSP", 64)
    # RIP symbolic placeholder — SE overrides it per block.
    rip = lifter.arch.regs.all_regs_ids_byname["RIP"]
    state[rip] = ExprId("init_RIP", 64)
    # flags
    for fname in FLAG_NAMES:
        if fname in lifter.arch.regs.all_regs_ids_byname:
            flag = lifter.arch.regs.all_regs_ids_byname[fname]
            state[flag] = ExprId("init_" + fname, flag.size)
    return state


def addr_from_expr(e):
    """If e is a concrete integer (possibly LocKey), return its int; else None."""
    e = expr_simp(e)
    if isinstance(e, ExprInt):
        return int(e)
    if isinstance(e, ExprLoc):
        return None  # will be resolved by caller via loc_db
    return None


def extend_ircfg(mdis, lifter, ircfg, addr):
    """Disassemble more code starting at addr and merge into existing IRCFG."""
    try:
        sub_asm = mdis.dis_multiblock(addr)
    except Exception as e:
        return 0, f"disasm failed: {e}"
    before = len(ircfg.blocks)
    for asm_block in sub_asm.blocks:
        try:
            lifter.add_asmblock_to_ircfg(asm_block, ircfg)
        except Exception as e:
            # Skip blocks that fail to lift (e.g. truncated / ill-formed)
            # but keep going so the SE can decide if it still has a path.
            continue
    after = len(ircfg.blocks)
    return after - before, None


def run_one_target(name, cfg, insn_limit=4000):
    print(f"\n{'='*72}")
    print(f"TARGET: {name}  VMENTER={cfg['vmenter_va']:#x}  seed={cfg['seed']:#x}")
    print(f"        first_handler={cfg['first_handler']:#x}  expected={cfg['insns_expected']} insns")
    print("="*72)

    loc_db = LocationDB()
    with open(DRIVER_PATH, "rb") as fh:
        cont = Container.from_stream(fh, loc_db)
    machine = Machine(cont.arch)
    mdis = machine.dis_engine(cont.bin_stream, loc_db=loc_db)
    mdis.follow_call = True
    # Expand how far disasm will chase.
    try:
        mdis.dis_block_callback = None
    except Exception:
        pass

    # Pre-disasm from VMENTER
    asmcfg = mdis.dis_multiblock(cfg["vmenter_va"])
    initial_blocks = len(asmcfg.blocks)
    initial_ins = sum(len(b.lines) for b in asmcfg.blocks)
    print(f"[disasm] initial AsmCFG: {initial_blocks} blocks / {initial_ins} insns reachable")

    # Plain lifter — emits full concrete semantics for CALL/RET.
    lifter = machine.lifter(loc_db)
    ircfg = lifter.new_ircfg_from_asmcfg(asmcfg)
    print(f"[lift]  initial IRCFG: {len(ircfg.blocks)} blocks")

    # Initial symbolic state
    state = build_initial_state(lifter, keep_rsp_concrete=True)
    sb = SymbolicExecutionEngine(lifter, state)

    # Resolve start loc_key
    start_loc = loc_db.get_offset_location(cfg["vmenter_va"])
    if start_loc is None:
        print("[err] no loc_key for VMENTER VA")
        return {"name": name, "ok": False, "error": "no loc for vmenter"}

    cur = start_loc
    steps = 0
    extended_rounds = 0
    stop_reason = "clean"
    while steps < insn_limit:
        prev = cur
        try:
            cur = sb.run_at(ircfg, cur)
        except Exception as e:
            stop_reason = f"SE raised {type(e).__name__}: {e}"
            break
        steps += 1

        if cur is None:
            stop_reason = "run_at returned None"
            break
        # cur may be a LocKey (ExprLoc) or an ExprInt (new concrete addr)
        cur_simpl = expr_simp(cur) if isinstance(cur, Expr) else cur
        if isinstance(cur_simpl, ExprLoc):
            loc = cur_simpl.loc_key
            # Already in ircfg?
            blk = ircfg.get_block(loc)
            if blk is not None:
                cur = loc
                continue
            # Try to find its address and extend
            off = loc_db.get_location_offset(loc)
            if off is None:
                stop_reason = f"LocKey {loc} has no offset"
                break
            added, err = extend_ircfg(mdis, lifter, ircfg, off)
            extended_rounds += 1
            if err:
                stop_reason = f"extend failed at {off:#x}: {err}"
                break
            if added == 0:
                stop_reason = f"no new blocks lifted at {off:#x}"
                break
            cur = loc
            continue
        if isinstance(cur_simpl, ExprInt):
            addr = int(cur_simpl)
            loc = loc_db.get_offset_location(addr)
            if loc is None or ircfg.get_block(loc) is None:
                added, err = extend_ircfg(mdis, lifter, ircfg, addr)
                extended_rounds += 1
                if err:
                    stop_reason = f"extend failed at {addr:#x}: {err}"
                    break
                if added == 0:
                    stop_reason = f"no new blocks at {addr:#x}"
                    break
                loc = loc_db.get_offset_location(addr)
            cur = loc
            continue
        # Symbolic address — VM-opaque dispatch
        stop_reason = f"symbolic PC: {cur_simpl}"
        break

    print(f"[SE]    stopped after {steps} run_at iterations, "
          f"{extended_rounds} CFG extensions; IRCFG now {len(ircfg.blocks)} blocks")
    print(f"[SE]    stop_reason: {stop_reason}")

    # --- Dump simplified state ---
    print("\n--- Simplified register state ---")
    lines = []
    reg_dump = {}
    sym_items = list(sb.symbols.items())
    sym_map = {k: v for k, v in sym_items}
    for name_ in GPR_NAMES + ("RSP","RIP"):
        reg = lifter.arch.regs.all_regs_ids_byname[name_]
        v = sym_map.get(reg, None)
        if v is None:
            continue
        v_s = expr_simp(v)
        s = f"  {name_:5s} = {v_s}"
        reg_dump[name_] = str(v_s)
        lines.append(s)
    for l in lines[:20]:
        print(l)

    # --- Dump memory writes (modified cells) ---
    print("\n--- Memory writes (first 30) ---")
    mem_dump = []
    mem_items = []
    for mem_expr, val in sym_items:
        if isinstance(mem_expr, ExprMem):
            mem_items.append((mem_expr, expr_simp(val)))
    # sort by stringified addr for stable output
    mem_items.sort(key=lambda kv: str(kv[0].ptr))
    for i, (m, v) in enumerate(mem_items[:30]):
        print(f"  {m} = {v}")
        mem_dump.append((str(m), str(v)))

    # --- Raw IR dump (first 20 lines) ---
    print("\n--- Raw IR (pre-SE) -- first 20 assignments ---")
    raw_lines = []
    for loc_key in ircfg.walk_depth_first_forward(start_loc):
        blk = ircfg.get_block(loc_key)
        if blk is None:
            continue
        off = loc_db.get_location_offset(loc_key)
        tag = f"{off:#x}" if off is not None else str(loc_key)
        raw_lines.append(f"[{tag}]")
        for ab in blk.assignblks:
            for dst, src in ab.iteritems():
                raw_lines.append(f"  {dst} = {src}")
            raw_lines.append("  ---")
        if len(raw_lines) >= 24:
            break
    for l in raw_lines[:20]:
        print(l)

    # --- Try dead-code removal via a model_call-flavoured IRCFG ---
    # DeadRemoval needs lifter.get_out_regs which only the model_call
    # variant provides. Rebuild an IRCFG with that lifter for DCE.
    dce_status = "skipped"
    try:
        lifter_mc = machine.lifter_model_call(loc_db)
        ircfg_mc = lifter_mc.new_ircfg_from_asmcfg(asmcfg)
        dce = DeadRemoval(lifter_mc)
        before = sum(len(b.assignblks) for b in ircfg_mc.blocks.values())
        dce(ircfg_mc)
        after = sum(len(b.assignblks) for b in ircfg_mc.blocks.values())
        dce_status = f"ran on model_call ircfg: assignblks {before} -> {after}"
    except Exception as e:
        dce_status = f"failed: {type(e).__name__}: {e}"
    print(f"\n[dce]   {dce_status}")

    return {
        "name": name,
        "ok": True,
        "initial_blocks": initial_blocks,
        "initial_insns": initial_ins,
        "se_iters": steps,
        "cfg_extensions": extended_rounds,
        "final_blocks": len(ircfg.blocks),
        "stop_reason": stop_reason,
        "dce_status": dce_status,
        "regs": reg_dump,
        "mem_sample": mem_dump[:10],
        "raw_ir_first20": raw_lines[:20],
    }


def main():
    want = sys.argv[1] if len(sys.argv) > 1 else "shortest_natural"
    if want == "all":
        results = []
        for n, cfg in TARGETS.items():
            try:
                r = run_one_target(n, cfg)
            except Exception as e:
                r = {"name": n, "ok": False, "error": f"{type(e).__name__}: {e}",
                     "trace": traceback.format_exc()}
            results.append(r)
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "devirt_miasm_results.json")
        with open(out, "w") as f:
            json.dump(results, f, indent=2, default=str)
        print(f"\n[saved] {out}")
    else:
        if want not in TARGETS:
            print(f"Unknown target '{want}'. Choices: {list(TARGETS.keys())} or 'all'")
            sys.exit(2)
        r = run_one_target(want, TARGETS[want])
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           f"devirt_miasm_{want}.json")
        with open(out, "w") as f:
            json.dump(r, f, indent=2, default=str)
        print(f"\n[saved] {out}")


if __name__ == "__main__":
    main()
