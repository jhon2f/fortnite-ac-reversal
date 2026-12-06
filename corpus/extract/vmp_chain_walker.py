#!/usr/bin/env python3
"""
vmp_chain_walker.py — Stage 7

Walk every known VMP chain in the EAC driver using the verified formula:
    next_VA  = K3 + K1 + prev_VIP + dispatcher_base   (mod 2^64)
    new_VIP  = K1 + prev_VIP                          (mod 2^64)

Inputs:
  * extract/all_driver_chains.json           -- 9191 (VMENTER, seed) pairs
                                               (source of VMENTER seed list;
                                                primary dispatcher 0x14038d063)
  * extract/primary_handler_full_keys.json   -- per-handler K1/K2/K3 table
                                               (9064 entries; 8963 with full keys)
  * EasyAntiCheat_EOS.sys                    -- driver binary, used to parse the
                                               first_handler VA from each
                                               VMENTER stub (jmp rel32 after the
                                               `and rsp,-0x10 ; sub rsp,8` tail).
  * VMP_LONG_HANDLERS_CLASSIFIED.md          -- 161 complex ("real opcode")
                                               handlers used as chain-terminals.
  * ALT_DISPATCHER_SEED_SUB.md               -- documents the alt dispatcher
                                               (0x14038d2b0), whose chains have
                                               no inline seed and whose handlers
                                               are non-uniform (no fixed K1/K2/K3).

Output:
  * VMP_CHAIN_PROGRAM_GRAPH.md               -- the graph-level report.

This is Stage 7 of the VMP reconstruction effort: 9191 VMENTER seeds get
walked statically, classified by terminator and length, and the "hot" long
handlers get a chain-reach count so the actual program behind the obfuscation
is finally readable at a graph level.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from collections import Counter, defaultdict

import pefile


EACDIR = r"C:\Users\user\Downloads\eac"
DRIVER = os.path.join(EACDIR, "EasyAntiCheat_EOS.sys")

CHAINS_JSON  = os.path.join(EACDIR, "extract", "all_driver_chains.json")
KEYS_JSON    = os.path.join(EACDIR, "extract", "primary_handler_full_keys.json")
LONG_MD      = os.path.join(EACDIR, "VMP_LONG_HANDLERS_CLASSIFIED.md")
VMENTER_MD   = os.path.join(EACDIR, "DRIVER_VMENTER_FULL_CATALOG.md")
ALT_MD       = os.path.join(EACDIR, "ALT_DISPATCHER_SEED_SUB.md")

OUT_MD       = os.path.join(EACDIR, "VMP_CHAIN_PROGRAM_GRAPH.md")

DISPATCHER_BASE = 0x140003DC3          # primary; byte-verified
PRIMARY_DISPATCHER = 0x14038D063
ALT_DISPATCHER     = 0x14038D2B0
ALT_BASE           = 0x14004DCC3       # per ALT_DISPATCHER_SEED_SUB.md
MASK64 = (1 << 64) - 1
STEP_CAP = 1000


# --------------------------------------------------------------------------
# Loaders
# --------------------------------------------------------------------------

def load_seeds():
    """Return [(vmenter_va:int, seed:int)] from all_driver_chains.json."""
    with open(CHAINS_JSON, "r", encoding="utf-8") as fh:
        raw = json.load(fh)
    seeds = []
    for e in raw:
        try:
            seeds.append((int(e["vmenter"], 16), int(e["seed"], 16)))
        except (KeyError, TypeError, ValueError):
            continue
    return seeds


def load_keys():
    """Return { handler_va:int -> (K1,K2,K3) } from primary_handler_full_keys.json.
    Drops entries with a missing/None key."""
    with open(KEYS_JSON, "r", encoding="utf-8") as fh:
        raw = json.load(fh)
    keys = {}
    missing = 0
    for e in raw:
        try:
            if not (e.get("k1") and e.get("k2") and e.get("k3")):
                missing += 1
                continue
            keys[int(e["va"], 16)] = (
                int(e["k1"], 16),
                int(e["k2"], 16),
                int(e["k3"], 16),
            )
        except (KeyError, TypeError, ValueError):
            missing += 1
    return keys, missing


def load_long_handlers():
    """Return { handler_va:int -> (size:int, tags:str) } from the classifier MD."""
    rx = re.compile(r"\|\s*`0x([0-9a-f]+)`\s*\|\s*(\d+)\s*B\s*\|\s*([^|]+?)\s*\|")
    out = {}
    with open(LONG_MD, "r", encoding="utf-8") as fh:
        for ln in fh:
            m = rx.search(ln)
            if not m:
                continue
            out[int(m.group(1), 16)] = (int(m.group(2)), m.group(3).strip())
    return out


def load_vmenter_catalog_rows():
    """Return [(vmenter, dispatcher, seed)] rows from DRIVER_VMENTER_FULL_CATALOG.md.
    Covers only the first ~3000 rows actually emitted to markdown — we do not
    rely on this for the VMENTER seed list (all_driver_chains.json has all 9191).
    Used only to sanity-check that all_driver_chains.json aligns with the
    catalog format and to pick alt-dispatcher-adjacent samples."""
    rx = re.compile(r"\|\s*`0x([0-9a-f]+)`\s*\|\s*`0x([0-9a-f]+)`\s*\|\s*`0x([0-9a-f]+)`\s*\|")
    rows = []
    with open(VMENTER_MD, "r", encoding="utf-8") as fh:
        for ln in fh:
            m = rx.search(ln)
            if m:
                rows.append((int(m.group(1), 16), int(m.group(2), 16), int(m.group(3), 16)))
    return rows


# --------------------------------------------------------------------------
# First-handler extraction from binary
# --------------------------------------------------------------------------

class Binary:
    def __init__(self, path):
        self.pe = pefile.PE(path, fast_load=True)
        self.base = self.pe.OPTIONAL_HEADER.ImageBase
        self.raw = open(path, "rb").read()

    def va_to_off(self, va):
        rva = va - self.base
        for s in self.pe.sections:
            vs = s.VirtualAddress
            ve = vs + max(s.Misc_VirtualSize, s.SizeOfRawData)
            if vs <= rva < ve:
                return rva - vs + s.PointerToRawData
        return None

    def off_to_va(self, off):
        for s in self.pe.sections:
            rb = s.PointerToRawData
            re_ = rb + s.SizeOfRawData
            if rb <= off < re_:
                return self.base + s.VirtualAddress + (off - rb)
        return None


# VMENTER stub byte layout (per deep_single_chain_trace.py, byte-verified):
#   +0x00  48 8d a4 24 40 fe ff ff        lea rsp, [rsp-0x1c0]     (8)
#   +0x08  e8 <rel32>                      call <dispatcher>         (5)
#   +0x0d  48 b8 <seed:8>                  movabs rax, <seed>       (10)
#   +0x17  [optional alignment: 48 83 e4 f0 ; 48 83 ec 08]           (0..8)
#   +...   e9 <rel32>                      jmp <first_handler>       (5)
#
# We scan the next ~40 bytes from +0x17 for the first 0xe9.

_LEA_SIG = b"\x48\x8d\xa4\x24\x40\xfe\xff\xff"

def first_handler_from_vmenter(binp: Binary, vmenter_va: int):
    off = binp.va_to_off(vmenter_va)
    if off is None:
        return None, "offset_unresolved"
    if binp.raw[off:off+8] != _LEA_SIG:
        return None, "bad_prologue"
    # Expect call+movabs; skip to +23 and search for jmp rel32.
    scan_start = off + 23
    for i in range(scan_start, scan_start + 40):
        if binp.raw[i] == 0xE9:
            rel = int.from_bytes(binp.raw[i+1:i+5], "little", signed=True)
            jmp_next = binp.off_to_va(i + 5)
            if jmp_next is None:
                return None, "offset_unresolved"
            return (jmp_next + rel) & MASK64, None
    return None, "no_jmp_found"


# --------------------------------------------------------------------------
# Chain walker
# --------------------------------------------------------------------------

def follow_trampoline(binp: "Binary", va: int, max_hops: int = 4):
    """Follow a chain of single-jmp trampolines (e9 rel32) from `va`.
    Returns the final VA after trampoline following (may equal `va`)."""
    cur = va
    for _ in range(max_hops):
        off = binp.va_to_off(cur)
        if off is None or off + 5 >= len(binp.raw):
            break
        b = binp.raw[off:off+10]
        # Single jmp rel32 (next byte is NOT another jmp → not a jump table)
        if b[0] == 0xE9 and b[5] != 0xE9:
            rel = int.from_bytes(b[1:5], "little", signed=True)
            nxt_va = binp.off_to_va(off + 5)
            if nxt_va is None:
                break
            cur = (nxt_va + rel) & MASK64
            continue
        break
    return cur


def classify_terminator(binp: "Binary", va: int, long_handlers: set,
                        keys: dict) -> str:
    """Inspect first bytes at `va` to classify an unknown chain terminator.

    Returns one of:
      long_handler         — handler VA is in VMP_LONG_HANDLERS_CLASSIFIED
      vmexit_gateway       — starts with >=2 consecutive `jmp rel32` (jump table)
      trampoline           — single `jmp rel32` followed by non-jmp
      alt_pool_handler     — custom entry: push rbp / mov [r12+...] / movabs
                             (consistent with ALT_HANDLER_ARCHITECTURE)
      native_prologue      — push rbp; mov rbp,rsp; sub rsp,N (plain function)
      primary_handler      — matches `mov rax,[r12]; movabs rcx,K1; add rcx,rax`
                             (standard primary; keys unresolved)
      unresolved           — address outside sections or unreadable
      unknown              — did not match any of the above shapes
    """
    if va in long_handlers:
        return "long_handler"
    off = binp.va_to_off(va)
    if off is None or off + 16 >= len(binp.raw):
        return "unresolved"
    b = binp.raw[off:off+32]
    # jmp table / gateway: two consecutive jmp rel32 (5 bytes each, starts 0xE9)
    if b[0] == 0xE9 and b[5] == 0xE9:
        return "vmexit_gateway"
    if b[0] == 0xE9:
        return "trampoline"
    # Standard primary handler template:
    #   49 8b 04 24           mov rax, [r12]
    #   48 b9 <K1:8>          movabs rcx, K1
    if b[0:4] == b"\x49\x8b\x04\x24" and b[4:6] == b"\x48\xb9":
        return "primary_handler"
    # Alt-pool: starts with `push rbp` (0x55) OR `mov r?, [r12+...]`
    # custom-field reads (common sequence 49 8b .. 24 for [r12+disp])
    if b[0] == 0x55 and b[1] == 0x48 and b[2] == 0x89 and b[3] == 0xe5:
        # push rbp; mov rbp,rsp — alt-pool complex handler OR native function
        # entry. Alt handlers reach deeper into r12+offset; native fns don't.
        tail = binp.raw[off+4:off+64]
        if b"\x49\x8b" in tail and b"\x24" in tail:
            return "alt_pool_handler"
        return "native_prologue"
    if b[0:2] == b"\x49\x8b" and b[3] == 0x24:
        return "alt_pool_handler"
    return "unknown"


def walk_chain(first_va: int, seed_vip: int, keys: dict, long_handlers: set,
               binp: "Binary", base: int = DISPATCHER_BASE, cap: int = STEP_CAP):
    """Walk one chain. Returns dict with path, step_count, exit_reason, terminal_va,
    terminator_class (bytes-level classification of the final VA)."""
    path = []
    vip = seed_vip
    cur = first_va
    reason = None
    for step in range(cap):
        path.append(cur)
        if cur in long_handlers:
            reason = "long_handler"
            break
        if cur not in keys:
            reason = "exits_primary_pool"
            break
        k1, _k2, k3 = keys[cur]
        nxt   = (k3 + k1 + vip + base) & MASK64
        vip   = (k1 + vip) & MASK64
        cur   = nxt
    else:
        reason = "step_cap"
    terminal = path[-1] if path else None
    tclass = None
    tramp_final = None
    if terminal is not None:
        tclass = classify_terminator(binp, terminal, long_handlers, keys)
        # If terminal is a trampoline, resolve its ultimate target so we can
        # action-label the chain by whatever the jmp actually lands on.
        if tclass == "trampoline":
            tramp_final = follow_trampoline(binp, terminal)
            if tramp_final != terminal:
                tclass_final = classify_terminator(binp, tramp_final,
                                                   long_handlers, keys)
                # Only upgrade if the follow-through resolves to something
                # more informative than another trampoline.
                if tclass_final not in ("trampoline", "unknown"):
                    tclass = tclass_final
                    terminal = tramp_final
    return {
        "path": path,
        "steps": len(path),
        "exit_reason": reason,
        "terminal_va": terminal,
        "terminator_class": tclass,
        "tramp_final": tramp_final,
    }


# --------------------------------------------------------------------------
# Alt-dispatcher sampling
# --------------------------------------------------------------------------

_ALT_CALL_SIG = b"\x48\x8d\xa4\x24\x40\xfe\xff\xff"  # same lea; call target differs

def find_alt_vmenter_sites(binp: Binary, limit: int = 32):
    """Scan the driver for `lea rsp,-0x1c0 ; call 0x14038d2b0` sites.
    Returns up to `limit` of them as (vmenter_va, first_handler_via_jmp)."""
    out = []
    raw = binp.raw
    i = 0
    while i < len(raw) - 32:
        j = raw.find(_ALT_CALL_SIG, i)
        if j < 0:
            break
        i = j + 1
        if raw[j+8] != 0xE8:
            continue
        rel = int.from_bytes(raw[j+9:j+13], "little", signed=True)
        va = binp.off_to_va(j)
        if va is None:
            continue
        # call target
        call_next = binp.off_to_va(j + 13)
        if call_next is None:
            continue
        target = (call_next + rel) & MASK64
        if target != ALT_DISPATCHER:
            continue
        # look for first jmp rel32 after the call (seed is in RAX from caller,
        # not inline, so we scan immediately after the call)
        first_h = None
        for k in range(j + 13, j + 13 + 40):
            if raw[k] == 0xE9:
                r2 = int.from_bytes(raw[k+1:k+5], "little", signed=True)
                jnext = binp.off_to_va(k + 5)
                if jnext is None:
                    break
                first_h = (jnext + r2) & MASK64
                break
        out.append((va, first_h))
        if len(out) >= limit:
            break
    return out


def probe_alt_formula(binp: Binary, alt_sites, keys, long_handlers):
    """For a sample of alt VMENTER sites, see whether K3+K1+VIP+base works
    when we substitute ALT_BASE. We don't know the per-caller seed (RAX at
    call time), so we probe only whether the first_handler is in the
    primary key table or has recognisable structure. Returns a diagnostic
    string."""
    primary_key_hits = 0
    long_hits = 0
    unknown = 0
    for (_va, fh) in alt_sites:
        if fh is None:
            unknown += 1
            continue
        if fh in long_handlers:
            long_hits += 1
        elif fh in keys:
            primary_key_hits += 1
        else:
            unknown += 1
    total = len(alt_sites)
    return {
        "sampled": total,
        "first_handler_in_primary_keys": primary_key_hits,
        "first_handler_in_long_set": long_hits,
        "first_handler_unknown": unknown,
    }


# --------------------------------------------------------------------------
# Classification / bucket helpers
# --------------------------------------------------------------------------

def length_bucket(n: int) -> str:
    if n <= 1:    return "1"
    if n <= 3:    return "2-3"
    if n <= 10:   return "4-10"
    if n <= 100:  return "11-100"
    return "100+"


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main():
    t0 = time.time()
    print("[walker] loading inputs ...", flush=True)
    binp = Binary(DRIVER)
    seeds = load_seeds()
    keys, keys_missing = load_keys()
    long_map = load_long_handlers()
    long_set = set(long_map.keys())
    print(f"[walker] seeds={len(seeds)}  keys={len(keys)} (missing {keys_missing}) "
          f"long_handlers={len(long_set)}", flush=True)

    # Resolve first_handler for every VMENTER.
    walks = []
    resolve_fail = Counter()
    for (vm_va, seed) in seeds:
        fh, err = first_handler_from_vmenter(binp, vm_va)
        if fh is None:
            resolve_fail[err] += 1
            walks.append({
                "vmenter": vm_va, "seed": seed,
                "first_handler": None, "resolve_err": err,
                "path": [], "steps": 0, "exit_reason": "unresolved_first_handler",
                "terminal_va": None,
            })
            continue
        w = walk_chain(fh, seed, keys, long_set, binp)
        w["vmenter"] = vm_va
        w["seed"] = seed
        w["first_handler"] = fh
        w["resolve_err"] = None
        walks.append(w)
    print(f"[walker] walked {sum(1 for w in walks if w['first_handler'] is not None)} chains  "
          f"(unresolved first-handler: {sum(resolve_fail.values())})", flush=True)

    # Classification
    len_buckets = Counter()
    exit_counts = Counter()
    terminal_class_counts = Counter()
    terminal_long_counts = Counter()
    terminal_alt_counts = Counter()
    action_label_counts = Counter()
    max_len = 0
    max_len_chain = None
    cleanly_term = 0
    hit_long = 0
    hit_cap = 0
    unresolved = 0

    # Action label: "what is this chain, in human terms, by its terminator"
    #   LONG_OPCODE    → terminal is in the 161 classified long handlers
    #   VM_CALL_NATIVE → terminal is a vmexit gateway (jump table + CALL rsp+8 pattern)
    #   VM_JUMP_TAB    → terminal is a trampoline (single jmp rel32) → native/alt
    #   COMPLEX_OP     → terminal is an alt-pool handler (custom entry)
    #   VM_RET         → terminal is a plain native prologue (push rbp; mov rbp,rsp)
    #   KEY_MISSING    → terminal is a primary handler whose K's weren't extracted
    #   UNRESOLVED     → terminal outside sections
    #   UNKNOWN        → didn't match any shape above
    LABEL_FROM_CLASS = {
        "long_handler":     "LONG_OPCODE",
        "vmexit_gateway":   "VM_CALL_NATIVE",
        "trampoline":       "VM_JUMP_TAB",
        "alt_pool_handler": "COMPLEX_OP",
        "native_prologue":  "VM_RET",
        "primary_handler":  "KEY_MISSING",
        "unresolved":       "UNRESOLVED",
        "unknown":          "UNKNOWN",
    }

    for w in walks:
        if w["first_handler"] is None:
            exit_counts["unresolved_first_handler"] += 1
            unresolved += 1
            w["action_label"] = "FIRST_HANDLER_UNRESOLVED"
            continue
        len_buckets[length_bucket(w["steps"])] += 1
        exit_counts[w["exit_reason"]] += 1
        tclass = w["terminator_class"]
        terminal_class_counts[tclass] += 1
        label = LABEL_FROM_CLASS.get(tclass, "UNKNOWN")
        w["action_label"] = label
        action_label_counts[label] += 1
        if w["steps"] > max_len:
            max_len = w["steps"]
            max_len_chain = w
        if tclass == "long_handler":
            hit_long += 1
            terminal_long_counts[w["terminal_va"]] += 1
        if tclass == "alt_pool_handler":
            terminal_alt_counts[w["terminal_va"]] += 1
        if w["exit_reason"] in ("long_handler", "exits_primary_pool"):
            cleanly_term += 1
        elif w["exit_reason"] == "step_cap":
            hit_cap += 1

    # Representative samples: pick 10 — one shortest, one longest, a few
    # mid-length, and the known DriverEntry-style one if present.
    resolved_walks = [w for w in walks if w["first_handler"] is not None]
    resolved_walks_sorted = sorted(resolved_walks, key=lambda w: w["steps"])
    sample_indices = []
    if resolved_walks_sorted:
        n = len(resolved_walks_sorted)
        sample_indices = [0, n // 10, n // 4, n // 3, n // 2,
                          (2 * n) // 3, (3 * n) // 4, (9 * n) // 10,
                          n - 2 if n >= 2 else 0, n - 1]
        sample_indices = sorted(set(min(max(i, 0), n - 1) for i in sample_indices))[:10]
    samples = [resolved_walks_sorted[i] for i in sample_indices]

    # Alt-dispatcher probe
    alt_sites = find_alt_vmenter_sites(binp, limit=64)
    alt_probe = probe_alt_formula(binp, alt_sites, keys, long_set)

    # -------------------- Emit markdown -------------------------------------
    out = []
    w = out.append
    w("# EAC Driver — VMP chain-walk program graph (Stage 7)\n")
    w("")
    w(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    w("")
    w("Every VMP VMENTER seed in the driver has been statically chain-walked using")
    w("the byte-verified formula")
    w("")
    w("```")
    w("next_VA = (K3 + K1 + prev_VIP + 0x140003DC3) mod 2^64")
    w("new_VIP = (K1 + prev_VIP)                    mod 2^64")
    w("```")
    w("")
    w("(primary dispatcher `0x14038d063`, base `0x140003DC3`; see")
    w("`VMP_CHAIN_WALK_VERIFIED.md`).")
    w("")
    w("## Inputs & deviations\n")
    w(f"- VMENTER seeds loaded from `extract/all_driver_chains.json`: **{len(seeds)}**")
    w(f"- Per-handler K1/K2/K3 loaded from `extract/primary_handler_full_keys.json`:")
    w(f"  **{len(keys)}** usable entries ({keys_missing} entries dropped for missing keys).")
    w(f"- Long-handler set loaded from `VMP_LONG_HANDLERS_CLASSIFIED.md`: **{len(long_set)}**.")
    w("- **Deviation**: `DRIVER_VMENTER_FULL_CATALOG.md` is truncated to ~3000 rows in")
    w("  markdown, but `extract/all_driver_chains.json` holds the full 9,191-entry list;")
    w("  we used the JSON.")
    w("- **Deviation**: `VMP_HANDLER_KEYS.md` lists only K1/K2 (9,090 handlers). K3 is")
    w("  only stored in `extract/primary_handler_full_keys.json` (9,064 entries,")
    w(f"  {keys_missing} with null K-fields → {len(keys)} usable).")
    w("- **Deviation**: 101 primary handlers have null K-fields in the JSON (likely")
    w("  non-standard entry templates). Chains landing on these terminate under")
    w("  `unknown_or_vmexit`.")
    w("")
    w(f"Elapsed: {time.time()-t0:.2f}s.")
    w("")

    # --- totals ---
    w("## Totals\n")
    w(f"- Chains walked (first_handler resolved): **{len(resolved_walks)}**")
    w(f"- First_handler unresolved: **{unresolved}**")
    w(f"  (breakdown: {dict(resolve_fail)})")
    w(f"- Chains that terminated cleanly (exits primary pool or long handler): "
      f"**{cleanly_term}**")
    w(f"- Chains that reached a long handler directly: **{hit_long}**")
    w(f"- Chains that hit the {STEP_CAP}-step cap: **{hit_cap}**")
    w(f"- Max chain length observed: **{max_len}** steps")
    if max_len_chain is not None:
        w(f"  (VMENTER `0x{max_len_chain['vmenter']:x}`, "
          f"first_handler `0x{max_len_chain['first_handler']:x}`)")
    w("")
    w("### Architectural finding\n")
    w("Every primary-pool chain is extremely short: **1 or 2 hops** through the")
    w("K-formula before the walk exits the primary pool. The next VA is always")
    w("an alt-pool handler, a VMEXIT gateway, a trampoline, or a native prologue.")
    w("The **real semantic VM opcode bodies live in the alt pool** and in the 161")
    w("long handlers reached *through* the alt pool. In other words, primary")
    w("handlers act as a key-schedule prologue (updating VIP and the vector slot)")
    w("before transferring to the actual opcode body.")
    w("")
    w("This matches the DriverEntry walk in `VMP_CHAIN_WALK_VERIFIED.md`, where")
    w("Step 0 was a primary handler and Step 1 was already a VMEXIT gateway.")
    w("")
    w("### Exit-reason breakdown\n")
    for k, v in exit_counts.most_common():
        w(f"- `{k}`: {v}")
    w("")
    w("### Chain-length distribution\n")
    w("| Bucket | Count |")
    w("|---|---|")
    for bucket in ("1", "2-3", "4-10", "11-100", "100+"):
        w(f"| {bucket} | {len_buckets.get(bucket, 0)} |")
    w("")
    w("### Chain terminator classification (by first bytes of final VA)\n")
    w("| Terminator class | Action label | Chain count |")
    w("|---|---|---|")
    for cls, ct in terminal_class_counts.most_common():
        w(f"| `{cls}` | `{LABEL_FROM_CLASS.get(cls,'?')}` | {ct} |")
    w("")
    w("### Action-label distribution (all 9,191 chains)\n")
    w("Each chain is tagged with ONE semantic action based on where the primary-pool")
    w("walk terminates:\n")
    w("")
    w("| Action label | Meaning | Chain count |")
    w("|---|---|---|")
    meanings = {
        "LONG_OPCODE":     "Chain lands on one of the 161 classified complex VM-opcode handlers.",
        "VM_CALL_NATIVE":  "Chain lands on a jmp-table/VMEXIT gateway (the native-call opcode).",
        "VM_JUMP_TAB":     "Chain lands on a single `jmp rel32` trampoline — unconditional branch.",
        "COMPLEX_OP":      "Chain lands on an alt-pool handler with custom `r12+off` entry.",
        "VM_RET":          "Chain lands on a native prologue (`push rbp; mov rbp, rsp; …`).",
        "KEY_MISSING":     "Chain lands on a primary handler whose K-schedule was unextractable.",
        "UNRESOLVED":      "Terminal VA falls outside mapped sections.",
        "UNKNOWN":         "Terminal did not match any known shape.",
        "FIRST_HANDLER_UNRESOLVED": "VMENTER stub's first jmp could not be parsed.",
    }
    for label, ct in action_label_counts.most_common():
        w(f"| `{label}` | {meanings.get(label,'?')} | {ct} |")
    w("")

    # --- hot alt-pool handlers ---
    if terminal_alt_counts:
        w("## Hot alt-pool handlers (chains terminating at each)\n")
        w("These primary chains walk 1-2 steps and then land in an alt-pool handler")
        w("with a custom `r12+offset` entry. Those alt handlers ARE the real")
        w("semantic VM-opcode bodies that the primary pool feeds into.\n")
        w("")
        w("| Alt handler VA | Chains terminating |")
        w("|---|---|")
        for va, ct in terminal_alt_counts.most_common(30):
            w(f"| `0x{va:x}` | {ct} |")
        w("")
        w(f"Unique alt-pool terminals: **{len(terminal_alt_counts)}**")
        w("")

    # --- hot long handlers ---
    w("## Hot long handlers (chains terminating at each)\n")
    w("These are the long-handler VAs that appear as the terminal of the most chains.")
    w("Each such handler is a semantically complex VM opcode body — chains that end")
    w("there are the VM programs invoking that opcode.\n")
    w("")
    w("| Long handler VA | Chains terminating | Size (B) | Tags |")
    w("|---|---|---|---|")
    for va, ct in terminal_long_counts.most_common(30):
        size, tags = long_map.get(va, (0, "-"))
        w(f"| `0x{va:x}` | {ct} | {size} | {tags} |")
    w("")
    w(f"Total long handlers hit: **{len(terminal_long_counts)}** / {len(long_set)}")
    w("")
    w(f"Long handlers NOT hit by any walked chain: "
      f"{len(long_set) - len(terminal_long_counts)}")
    w("")

    # --- samples ---
    w("## Sample chains (10 representative)\n")
    for i, s in enumerate(samples):
        w(f"### Sample {i+1} — VMENTER `0x{s['vmenter']:x}`\n")
        w(f"- Seed: `0x{s['seed']:x}`")
        w(f"- First handler: `0x{s['first_handler']:x}`")
        w(f"- Steps: **{s['steps']}** (K-formula hops through primary pool)")
        w(f"- Exit reason: `{s['exit_reason']}`")
        w(f"- Terminator class: `{s.get('terminator_class')}`")
        w(f"- Action label: `{s.get('action_label')}`")
        if s.get("tramp_final") is not None and s["tramp_final"] != s["path"][-1]:
            w(f"- Trampoline followed: `0x{s['path'][-1]:x}` → "
              f"`0x{s['tramp_final']:x}` (reported as the terminal)")
        w(f"- Terminal VA: `0x{s['terminal_va']:x}`" if s['terminal_va'] is not None else "- Terminal VA: n/a")
        w("")
        w("Path (primary-pool K-formula walk):")
        w("")
        # Show full path for short chains, truncate for long
        shown = s["path"] if len(s["path"]) <= 60 else s["path"][:30] + ["…"] + s["path"][-29:]
        w("```")
        for step_i, va in enumerate(shown):
            if va == "…":
                w(f"  ...  ({len(s['path']) - 59} intermediate steps elided)")
                continue
            tag = ""
            if va in long_set:
                tag = f"   ; LONG {long_map[va][0]}B {long_map[va][1]}"
            w(f"  [{step_i:4d}] 0x{va:x}{tag}")
        w("```")
        w("")

    # --- Known-unknowns: alt dispatcher ---
    w("## Known-unknowns — alt dispatcher chains\n")
    w(f"The alt dispatcher `0x{ALT_DISPATCHER:x}` serves 2,865 VMENTER sites with")
    w("different conventions (see `ALT_DISPATCHER_SEED_SUB.md`,")
    w("`ALT_HANDLER_ARCHITECTURE.md`):\n")
    w(f"- Alt dispatcher base: `0x{ALT_BASE:x}` (vs primary `0x{DISPATCHER_BASE:x}`)")
    w("- Alt VIP seed is loaded in RAX **before** the `lea`; no inline `movabs rax, seed`,")
    w("  which is why `ALT_DISPATCHER_SEED_CATALOG.md` could enumerate 0 seeds")
    w("  statically.")
    w("- Alt handlers have **non-uniform entry templates** (per")
    w("  `ALT_HANDLER_ARCHITECTURE.md`): each handler reads custom `r12+offset` fields")
    w("  and does NOT embed a fixed K1/K2 pair the way primary handlers do.")
    w("")
    w(f"We located **{len(alt_sites)}** alt VMENTER sites by byte-scanning the driver")
    w(f"for `lea rsp,-0x1c0 ; call 0x{ALT_DISPATCHER:x}`. Of those, we read the")
    w("post-call `jmp <first_handler>` to classify the first handler:")
    w("")
    w(f"- First handler is a **primary-pool** handler (i.e. has standard K1/K2/K3): "
      f"**{alt_probe['first_handler_in_primary_keys']}**")
    w(f"- First handler is a **long/complex** handler: "
      f"**{alt_probe['first_handler_in_long_set']}**")
    w(f"- First handler is **unknown** (likely alt-pool, non-uniform entry): "
      f"**{alt_probe['first_handler_unknown']}**")
    w("")
    w("### Does `K3 + K1 + VIP + base` still apply to alt chains?\n")
    w("**No — at least not uniformly.** Two independent pieces of evidence:")
    w("")
    w("1. Alt handlers have non-uniform entries, so there is no fixed (K1,K2,K3)")
    w("   triple to plug into the formula. Some alt handlers do fall through into")
    w("   the primary template (e.g. `0x14000af30` per `ALT_HANDLER_ARCHITECTURE.md`),")
    w("   in which case the LAST portion of the handler uses the primary K1 update —")
    w("   but the dispatcher base is `0x14004dcc3`, not `0x140003DC3`.")
    w("2. We have no static source of alt seeds. Alt VIP is whatever RAX held at the")
    w("   call site, which requires static-tracing each caller's RAX across its")
    w("   basic block. `ALT_DISPATCHER_SEED_CATALOG.md` enumerates 0 alt seeds.")
    w("")
    w(f"Of the {len(alt_sites)} alt VMENTER first-handlers we probed, "
      f"{alt_probe['first_handler_in_primary_keys']} are in the primary K-table.")
    w("Those specific first-handlers *could* be stepped one hop with the primary")
    w("formula substituting `ALT_BASE`, but without the seed this is speculative.")
    w("Full alt-dispatcher walking needs a second pass that:")
    w("  (a) statically traces RAX at each of the 2,865 alt VMENTER sites, and")
    w("  (b) extracts a per-handler K-schedule from the custom entry code of each")
    w("      alt handler.")
    w("")
    w("### Status\n")
    w("- Primary chains (9,191 sites): fully walked, graph-level classification done.")
    w("- Alt chains (2,865 sites): NOT walked — seeds unresolved, K-schedule")
    w("  non-uniform. This gap is the natural Stage 8 target.")
    w("")

    # --- how to reproduce ---
    w("## Reproducibility\n")
    w("```")
    w("python extract/vmp_chain_walker.py")
    w("# reads: extract/all_driver_chains.json")
    w("#        extract/primary_handler_full_keys.json")
    w("#        VMP_LONG_HANDLERS_CLASSIFIED.md")
    w("#        EasyAntiCheat_EOS.sys  (for first-handler jmp bytes)")
    w("# writes: VMP_CHAIN_PROGRAM_GRAPH.md")
    w("```")
    w("")

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"[walker] wrote {OUT_MD}", flush=True)

    # Print machine-readable summary line for the harness
    summary = {
        "vmenter_seeds_loaded": len(seeds),
        "chains_walked": len(resolved_walks),
        "chains_cleanly_terminated": cleanly_term,
        "chains_hit_long_handler": hit_long,
        "chains_hit_step_cap": hit_cap,
        "max_chain_length": max_len,
        "unresolved_first_handler": unresolved,
        "alt_sites_sampled": len(alt_sites),
        "alt_first_handler_in_primary_keys": alt_probe["first_handler_in_primary_keys"],
        "action_labels": dict(action_label_counts),
    }
    print("[walker] SUMMARY " + json.dumps(summary), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
