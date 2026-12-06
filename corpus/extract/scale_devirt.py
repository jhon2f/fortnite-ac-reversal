#!/usr/bin/env python3
"""
scale_devirt.py — process-pool scale-out of the devirtualization pipeline.

For each natural-exit VMP chain in the driver/bdll/adll inventories, this:
  1. Loads the host PE into a TritonContext (per-worker, cached across chains).
  2. Runs `devirt_triton.Emulator` from the chain's VMENTER with step_limit=10000.
  3. Writes the trace JSON to devirt_traces/<binary>/trace_<vmenter>.json.
  4. Runs `opt_passes.optimize_trace` over it → devirt_chains/<binary>/DEVIRT_CHAIN_<vmenter>.md.
  5. Appends a one-line result record to the global index.

Resumable:
  - Skips chains whose pseudocode .md already exists and is nonzero.
  - Progress printed every N chains via `print(..., flush=True)`.

Design notes:
  - Driver-only in phase 1 (8,406 chains). bdll/adll in a follow-up pass once
    the bdll/adll emulator paths are confirmed to share the same Emulator
    class.  The `--binary` CLI flag selects the target.
  - ProcessPoolExecutor with (cpu_count - 2) workers.  Triton is C-backed +
    GIL-releasing but we still get best scaling on separate processes.
  - A failing chain emits a stub .md with the exception repr and moves on —
    no worker dies.
  - Global step_limit raised to 10000 per EAC_DEVIRTUALIZATION_RESULT.md
    §4 "Honest assessment" TODO.

Usage:
    python scale_devirt.py --binary driver          # default
    python scale_devirt.py --binary driver --limit 500   # smoke test 500 chains
    python scale_devirt.py --binary driver --workers 8
"""

from __future__ import annotations

import argparse
import json
import os
import re
import signal
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from typing import Any, Dict, List, Optional, Tuple

HERE   = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)   # C:\Users\user\Downloads\eac
TRACE_ROOT = os.path.join(EACDIR, "devirt_traces")
MD_ROOT    = os.path.join(EACDIR, "devirt_chains")

BIN_PATHS = {
    "driver": r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":   r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
}

CHAIN_JSONS = {
    "driver": "all_driver_chains.json",
    "bdll":   "all_bdll_chains.json",
    "adll":   "all_adll_chains.json",
}

STEP_LIMIT = 4_000   # reduced from 10k — BrokenProcessPool from OOM at 10k on big chains


# ──────────────────────────────────────────────────────────────────────────────
# Worker: loads the PE once, processes a batch of chains
# ──────────────────────────────────────────────────────────────────────────────

_WORKER_IMG = None
_WORKER_BINARY = None


def _worker_init(binary: str) -> None:
    """ProcessPool initializer: pre-load the PE into this worker's memory."""
    global _WORKER_IMG, _WORKER_BINARY
    sys.path.insert(0, HERE)
    import devirt_triton as DT   # noqa: F401
    _WORKER_IMG = DT.PEImage.load(BIN_PATHS[binary])
    _WORKER_BINARY = binary
    # Ignore SIGINT in workers — let the parent handle Ctrl+C.
    try:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
    except Exception:
        pass


def _worker_run_one(chain: Dict[str, Any]) -> Dict[str, Any]:
    """Process a single chain in this worker.  Returns a result record."""
    global _WORKER_IMG, _WORKER_BINARY
    import devirt_triton as DT
    import opt_passes as OP

    vmenter = int(chain["vmenter"], 16) if isinstance(chain["vmenter"], str) else chain["vmenter"]
    seed    = int(chain["seed"], 16)    if isinstance(chain["seed"], str)    else chain["seed"]
    expected = int(chain.get("insns", STEP_LIMIT))

    trace_dir = os.path.join(TRACE_ROOT, _WORKER_BINARY)
    md_dir    = os.path.join(MD_ROOT, _WORKER_BINARY)
    os.makedirs(trace_dir, exist_ok=True)
    os.makedirs(md_dir, exist_ok=True)

    trace_path = os.path.join(trace_dir, f"trace_{vmenter:x}.json")
    md_path    = os.path.join(md_dir, f"DEVIRT_CHAIN_{vmenter:x}.md")

    # Resumable: skip if we already have a non-empty .md
    if os.path.exists(md_path) and os.path.getsize(md_path) > 256:
        return {"vmenter": hex(vmenter), "status": "skipped-cached", "md": md_path}

    t0 = time.time()
    try:
        emu = DT.Emulator(_WORKER_IMG, step_limit=STEP_LIMIT)
        result = emu.run(vmenter)
        # Harvest the per-register final state keys into a final_regs dict
        # (opt_passes expects {reg: {concrete, ast}} map).
        final_regs = {k: v for k, v in result.items()
                      if isinstance(v, dict) and "concrete" in v}
        trace_payload = {
            "meta": {
                "chain_index":  f"{_WORKER_BINARY}_{vmenter:x}",
                "vmenter_va":   hex(vmenter),
                "seed":         hex(seed),
                "insns_emulated": result["steps"],
                "expected_insns": expected,
                "halt_reason":  result["halt_reason"],
                "last_va":      hex(result["last_va"]),
                "natural_exit_flag_from_chain": chain.get("natural_exit", False),
                "final_regs":   final_regs,
                "target": {
                    "chain_index":  f"{_WORKER_BINARY}_{vmenter:x}",
                    "vmenter_va":   vmenter,
                    "seed":         seed,
                    "insns_expected": expected,
                    "natural_exit": chain.get("natural_exit", False),
                },
            },
            "insns":      emu.insn_log,
            "reg_writes": emu.reg_writes,
            "mem_writes": emu.mem_writes,
        }
        with open(trace_path, "w", encoding="utf-8") as fp:
            json.dump(trace_payload, fp, default=str)

        # Reset per-chain MBA stats so the opt pass summary is accurate.
        OP._MBA_STATS["applied"] = 0
        OP._MBA_STATS["failed"] = 0
        opt_result = OP.optimize_trace(trace_path, md_path)
        opt_result.update({
            "status": "ok",
            "wall_sec_total": round(time.time() - t0, 3),
            "vmenter": hex(vmenter),
            "insns_emulated": result["steps"],
            "halt_reason": result["halt_reason"],
        })
        # Trace files are large — delete now that pseudocode is written.
        try:
            os.remove(trace_path)
        except OSError:
            pass
        return opt_result
    except Exception as exc:
        err_md = (
            f"# Devirtualization FAILED — {_WORKER_BINARY} vmenter 0x{vmenter:x}\n\n"
            f"```\n{traceback.format_exc()}\n```\n"
        )
        try:
            with open(md_path, "w", encoding="utf-8") as fp:
                fp.write(err_md)
        except OSError:
            pass
        return {
            "vmenter": hex(vmenter),
            "status": "error",
            "error": repr(exc),
            "wall_sec_total": round(time.time() - t0, 3),
        }


# ──────────────────────────────────────────────────────────────────────────────
# Parent: schedule all chains, aggregate, write master index
# ──────────────────────────────────────────────────────────────────────────────

def _load_natural_exit_chains(binary: str) -> List[Dict[str, Any]]:
    path = os.path.join(HERE, CHAIN_JSONS[binary])
    with open(path, "r", encoding="utf-8") as fp:
        all_chains = json.load(fp)
    return [c for c in all_chains if c.get("natural_exit") is True]


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--binary", choices=list(BIN_PATHS.keys()), default="driver")
    ap.add_argument("--workers", type=int, default=max(1, os.cpu_count() - 2 if os.cpu_count() else 4))
    ap.add_argument("--limit", type=int, default=0, help="process only the first N chains (0 = all)")
    ap.add_argument("--progress-every", type=int, default=50)
    args = ap.parse_args(argv[1:])

    chains = _load_natural_exit_chains(args.binary)
    if args.limit:
        chains = chains[:args.limit]
    total = len(chains)

    print(f"[scale_devirt] binary={args.binary} chains={total} workers={args.workers} step_limit={STEP_LIMIT}", flush=True)

    os.makedirs(os.path.join(TRACE_ROOT, args.binary), exist_ok=True)
    os.makedirs(os.path.join(MD_ROOT, args.binary),    exist_ok=True)

    index_path = os.path.join(EACDIR, f"DEVIRT_SCALE_INDEX_{args.binary}.json")
    index: List[Dict[str, Any]] = []
    t0 = time.time()
    done = 0
    errors = 0
    skipped = 0

    # Switch to multiprocessing.Pool with maxtasksperchild=1 so each worker
    # process dies cleanly after one chain — prevents cascading pool
    # breakage when a single chain hits OOM / segv in Triton.
    import multiprocessing as _mp
    pool = _mp.Pool(
        processes=args.workers,
        initializer=_worker_init,
        initargs=(args.binary,),
        maxtasksperchild=1,
    )
    try:
        it = pool.imap_unordered(_worker_run_one, chains, chunksize=1)
        for rec in it:
            if not isinstance(rec, dict):
                rec = {"status": "pool-error", "error": repr(rec)}
            index.append(rec)
            done += 1
            if rec.get("status") == "error":
                errors += 1
            elif rec.get("status") == "skipped-cached":
                skipped += 1

            if done % args.progress_every == 0 or done == total:
                elapsed = time.time() - t0
                rate = done / elapsed if elapsed else 0
                eta = (total - done) / rate if rate else 0
                print(
                    f"[progress] {done}/{total}  "
                    f"ok={done - errors - skipped} err={errors} cached={skipped}  "
                    f"rate={rate:.1f}/s  elapsed={elapsed:.0f}s  eta={eta:.0f}s",
                    flush=True,
                )
                # Save index incrementally so progress survives a crash.
                with open(index_path, "w", encoding="utf-8") as fp:
                    json.dump({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                               "binary": args.binary,
                               "done": done, "total": total,
                               "errors": errors, "skipped": skipped,
                               "results": index}, fp, default=str)
    finally:
        pool.close()
        pool.join()

    with open(index_path, "w", encoding="utf-8") as fp:
        json.dump({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                   "binary": args.binary,
                   "done": done, "total": total,
                   "errors": errors, "skipped": skipped,
                   "results": index}, fp, default=str)

    print(f"\n[done] binary={args.binary} total={total} errors={errors} skipped={skipped} "
          f"wall={time.time()-t0:.0f}s index={index_path}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
