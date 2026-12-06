#!/usr/bin/env python3
"""Stage 32 - alt-pool K-schedule walk simulation.

Stage 18 established:
  * 12,674 unique alt first-handler VAs (from 9-byte post-call anchor).
  * 9,566 handlers yielded a terminal three-movabs K-triple.
  * The K-formula SHAPE is believed to be `next = K3 + K1 + VIP + base`
    (inherited from the primary pool) but the alt BASE is unknown.

This stage simulates chain-walks under a small enumerative search over
  * candidate dispatcher BASE  (5 values)
  * candidate K-formula shape  (7 shapes)
  * candidate initial VIP      (0 or seed_va - base)

and ranks by how many chains terminate at a VMP LONG handler.

Outputs C:/Users/user/Downloads/eac/VMP_ALT_K_WALK_SIMULATION.md.
"""
import json
import re
import struct
from pathlib import Path
from collections import Counter, defaultdict

import pefile
import capstone
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG

PE_PATH   = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_PATH  = r"C:/Users/user/Downloads/eac/VMP_ALT_K_WALK_SIMULATION.md"
LONG_MD   = r"C:/Users/user/Downloads/eac/VMP_LONG_HANDLERS_CLASSIFIED.md"

IMAGE_BASE = 0x140000000
ANCHOR     = bytes.fromhex("4883e4f04883ec08e9")
PAT_LEN    = 13
MAX_INSNS  = 2500
MASK64     = (1 << 64) - 1

MAX_HOPS_SAMPLE = 50   # deep walk for winning combo
MAX_HOPS_SEARCH = 10   # cheaper walk during enumeration


# ========= PE helpers =========

def exec_sections(pe):
    out = []
    for s in pe.sections:
        if s.Characteristics & 0x20000000:
            vstart = s.VirtualAddress
            vsize  = max(s.Misc_VirtualSize, s.SizeOfRawData)
            out.append((vstart, vstart + vsize,
                        s.PointerToRawData, s.SizeOfRawData,
                        s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "<unnamed>"))
    return out


def va_to_off(pe, va):
    rva = va - IMAGE_BASE
    for s in pe.sections:
        a = s.VirtualAddress
        b = a + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if a <= rva < b:
            return s.PointerToRawData + (rva - a)
    return None


def is_exec_va(pe, va):
    rva = va - IMAGE_BASE
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            continue
        a = s.VirtualAddress
        b = a + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if a <= rva < b:
            return True
    return False


# ========= post-call anchor scan (yields alt seed VAs) =========

def scan_pattern_sites(pe, raw):
    sites = []
    for vstart, vend, poff, rsize, _name in exec_sections(pe):
        size = min(vend - vstart, rsize)
        data = raw[poff:poff + size]
        i = 0
        while True:
            p = data.find(ANCHOR, i)
            if p < 0:
                break
            rel = struct.unpack_from("<i", data, p + 9)[0]
            site_va = IMAGE_BASE + vstart + p
            tgt_va  = site_va + PAT_LEN + rel
            sites.append((site_va, tgt_va))
            i = p + 1
    return sites


# ========= LONG handler VA set =========

def parse_long_handlers_md(path):
    vas = set()
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = re.match(r"\|\s*`?0x([0-9a-fA-F]+)`?\s*\|\s*\d+\s*B\s*\|", line)
            if m:
                vas.add(int(m.group(1), 16))
    return vas


# ========= handler-body K-triple extraction (same as Stage 18) =========

def _is_r12_mem(ins, op):
    if op.type != X86_OP_MEM:
        return False
    try:
        base_name = ins.reg_name(op.mem.base) if op.mem.base != 0 else ""
    except Exception:
        base_name = ""
    return base_name == "r12"


def classify_body(md, raw, pe, handler_va):
    off = va_to_off(pe, handler_va)
    if off is None:
        return None
    data = raw[off:off + MAX_INSNS * 16]
    insns = []
    for ins in md.disasm(data, handler_va):
        insns.append(ins)
        if len(insns) >= MAX_INSNS:
            break
        m = ins.mnemonic.lower()
        if m in ("ret", "retf", "iret", "iretd", "iretq"):
            break
        if m == "jmp":
            break
    if not insns:
        return None

    last = insns[-1]
    last_mnem = last.mnemonic.lower()
    last_op0 = last.operands[0] if last.operands else None

    if last_mnem == "jmp" and last_op0 is not None:
        if last_op0.type == X86_OP_REG:
            exit_kind, exit_target = "jmp_reg", None
        elif last_op0.type == X86_OP_IMM:
            exit_kind = "jmp_rel"
            exit_target = last_op0.imm & MASK64
        elif last_op0.type == X86_OP_MEM:
            exit_kind, exit_target = "jmp_mem", None
        else:
            exit_kind, exit_target = "jmp_other", None
    elif last_mnem in ("ret", "retf"):
        exit_kind, exit_target = "ret", None
    else:
        exit_kind, exit_target = "truncated", None

    movabs_imm64_insns = []
    for idx, ins in enumerate(insns):
        m = ins.mnemonic.lower()
        ops = ins.operands
        if (m in ("movabs", "mov")
                and len(ops) == 2
                and ops[0].type == X86_OP_REG
                and ops[1].type == X86_OP_IMM
                and ins.size >= 9):
            movabs_imm64_insns.append((idx, ops[1].imm & MASK64))

    k_triple = None
    if exit_kind == "jmp_reg" and len(movabs_imm64_insns) >= 3:
        tail_start = max(0, len(insns) - 24)
        tail_movabs = [(i, k) for (i, k) in movabs_imm64_insns if i >= tail_start]
        if len(tail_movabs) >= 3:
            k_triple = tuple(k for (_i, k) in tail_movabs[-3:])
        else:
            k_triple = tuple(k for (_i, k) in movabs_imm64_insns[-3:])

    return {
        "va": handler_va,
        "k_triple": k_triple,
        "exit_kind": exit_kind,
        "exit_target": exit_target,
    }


# ========= K-formula candidates =========

def formula_add_k3_k1(k1, k2, k3, vip, base):
    return (k3 + k1 + vip + base) & MASK64

def formula_add_k3_k2(k1, k2, k3, vip, base):
    return (k3 + k2 + vip + base) & MASK64

def formula_add_k1_k2(k1, k2, k3, vip, base):
    return (k1 + k2 + vip + base) & MASK64

def formula_all(k1, k2, k3, vip, base):
    return (k1 + k2 + k3 + vip + base) & MASK64

def formula_mul_k1(k1, k2, k3, vip, base):
    return (k3 + ((k1 * vip) & MASK64) + base) & MASK64

def formula_xor(k1, k2, k3, vip, base):
    return (k3 ^ k1 ^ vip ^ base) & MASK64

def formula_xor_all(k1, k2, k3, vip, base):
    return (k1 ^ k2 ^ k3 ^ vip ^ base) & MASK64


FORMULAS = [
    ("K3+K1+VIP+base",       formula_add_k3_k1),
    ("K3+K2+VIP+base",       formula_add_k3_k2),
    ("K1+K2+VIP+base",       formula_add_k1_k2),
    ("K1+K2+K3+VIP+base",    formula_all),
    ("K3+(K1*VIP)+base",     formula_mul_k1),
    ("K3^K1^VIP^base",       formula_xor),
    ("K1^K2^K3^VIP^base",    formula_xor_all),
]

CANDIDATE_BASES = [
    ("alt_dispatcher_0x14038d2b0", 0x14038d2b0),
    ("alt_sub_dispatcher_0x14038d3bb", 0x14038d3bb),
    ("primary_dispatcher_0x140003dc3", 0x140003dc3),
    ("anon_exec_section_0x14038d000", 0x14038d000),
    ("image_base_0x140000000",         0x140000000),
]

# VIP mode: 0 -> use 0; 1 -> use (seed_va - base)
VIP_MODES = [("vip=0", 0), ("vip=seed_va-base", 1)]


# ========= chain walking =========

def walk_chain(classified, alt_set, long_set, seed_va, base, formula_fn,
               vip_mode, max_hops):
    """Walk chain by computing next_va = formula(K1,K2,K3,VIP,base).

    classified[va]['k_triple'] must be present.
    Returns (chain_list, termination_reason, reached_long_bool).
    """
    chain = [seed_va]
    seen = {seed_va}
    cur = seed_va

    if vip_mode == 0:
        vip = 0
    else:
        vip = (seed_va - base) & MASK64

    reached_long = seed_va in long_set

    for _ in range(max_hops):
        info = classified.get(cur)
        if info is None or info.get("k_triple") is None:
            return chain, "no_k_triple", reached_long
        k1, k2, k3 = info["k_triple"]
        nxt = formula_fn(k1, k2, k3, vip, base)

        in_alt  = nxt in alt_set
        in_long = nxt in long_set

        if not (in_alt or in_long):
            return chain, "off_graph", reached_long

        chain.append(nxt)
        if in_long:
            reached_long = True
        if nxt in seen:
            return chain, "cycle", reached_long
        seen.add(nxt)
        cur = nxt
        # update VIP: simplest assumption VIP += 1 would be arbitrary;
        # keep VIP constant across hops (per Stage 18 shape where VIP is a
        # loop variable updated by the handler body, not by the K formula).
        # If vip_mode==1 we recompute VIP from current cur so it evolves.
        if vip_mode == 1:
            vip = (cur - base) & MASK64

    return chain, "max_hops", reached_long


# ========= main =========

def main():
    pe = pefile.PE(PE_PATH, fast_load=True)
    raw = open(PE_PATH, "rb").read()
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True

    print("[+] loading VMP LONG handler list")
    long_vas = parse_long_handlers_md(LONG_MD)
    print(f"    long handler VAs: {len(long_vas)}")

    print("[+] scanning for 9-byte anchor pattern in exec sections")
    sites = scan_pattern_sites(pe, raw)
    print(f"    pattern sites: {len(sites)}")

    unique_targets = sorted({tgt for _s, tgt in sites})
    unique_targets = [v for v in unique_targets if is_exec_va(pe, v)]
    print(f"    unique alt first-handler VAs: {len(unique_targets)}")

    print(f"[+] classifying each unique handler body (<= {MAX_INSNS} insns)")
    classified = {}
    for i, va in enumerate(unique_targets):
        info = classify_body(md, raw, pe, va)
        if info is None:
            continue
        classified[va] = info
        if (i + 1) % 2000 == 0:
            print(f"    ... {i+1}/{len(unique_targets)}")
    print(f"    classified: {len(classified)}")

    with_k = {va: info for va, info in classified.items()
              if info.get("k_triple") is not None}
    print(f"[+] handlers with K-triple: {len(with_k)}")

    alt_set = set(classified.keys())
    seeds = sorted(with_k.keys())

    # ---------- enumerative search ----------
    results = []          # per (base_name, formula_name, vip_mode) summary
    best_key = None
    best_score = -1

    total_combos = len(CANDIDATE_BASES) * len(FORMULAS) * len(VIP_MODES)
    print(f"[+] enumerative search: {len(CANDIDATE_BASES)} bases x "
          f"{len(FORMULAS)} formulas x {len(VIP_MODES)} vip-modes = {total_combos} combos")

    for base_name, base_val in CANDIDATE_BASES:
        for fname, ffn in FORMULAS:
            for vmode_name, vmode_val in VIP_MODES:
                reached = 0
                off_graph = 0
                in_alt_hop = 0
                cycles = 0
                max_hops_hit = 0
                chain_lens = Counter()
                reached_lens = []
                # limit how deep for the search phase
                for seed in seeds:
                    chain, reason, hit_long = walk_chain(
                        with_k, alt_set, long_vas,
                        seed, base_val, ffn, vmode_val,
                        max_hops=MAX_HOPS_SEARCH)
                    chain_lens[len(chain)] += 1
                    if hit_long:
                        reached += 1
                        reached_lens.append(len(chain))
                    # count hops that stayed inside alt set
                    if len(chain) > 1:
                        in_alt_hop += 1
                    if reason == "off_graph":
                        off_graph += 1
                    elif reason == "cycle":
                        cycles += 1
                    elif reason == "max_hops":
                        max_hops_hit += 1

                key = (base_name, fname, vmode_name)
                summary = {
                    "base_name": base_name,
                    "base_val": base_val,
                    "formula":   fname,
                    "vip_mode":  vmode_name,
                    "chains_reaching_long": reached,
                    "chains_off_graph":     off_graph,
                    "chains_cycled":        cycles,
                    "chains_max_hops":      max_hops_hit,
                    "chains_hopped_at_least_once": in_alt_hop,
                    "mean_reached_len": (sum(reached_lens)/len(reached_lens))
                                        if reached_lens else 0.0,
                    "chain_len_hist":   dict(chain_lens),
                }
                results.append(summary)
                # score = chains_reaching_long is primary; in_alt_hop is tiebreak
                score = reached * 10_000_000 + in_alt_hop
                if score > best_score:
                    best_score = score
                    best_key = key
                print(f"    base={base_name:34s} formula={fname:24s} {vmode_name:18s} "
                      f"-> long={reached:5d}  stepped={in_alt_hop:5d}  "
                      f"offgraph={off_graph:5d}")

    print(f"\n[+] winning combo: {best_key}  score={best_score}")

    # ---------- deep walk for winner ----------
    # find the winner's base_val and ffn
    best_summary = None
    for r in results:
        if (r["base_name"], r["formula"], r["vip_mode"]) == best_key:
            best_summary = r
            break
    assert best_summary is not None

    win_base = best_summary["base_val"]
    win_fname = best_summary["formula"]
    win_ffn = dict(FORMULAS)[win_fname]
    win_vmode = 0 if "vip=0" in best_summary["vip_mode"] else 1

    print(f"[+] re-walking all seeds under winner with depth {MAX_HOPS_SAMPLE}")
    deep_chain_lens = Counter()
    deep_reached = 0
    deep_max_len = 0
    sample_paths = []  # 100 sample chains
    # Prefer sample paths that reach LONG, else just first 100
    reached_paths = []
    all_paths = []
    for seed in seeds:
        chain, reason, hit = walk_chain(
            with_k, alt_set, long_vas,
            seed, win_base, win_ffn, win_vmode,
            max_hops=MAX_HOPS_SAMPLE)
        deep_chain_lens[len(chain)] += 1
        if hit:
            deep_reached += 1
            reached_paths.append((seed, chain, reason, hit))
        all_paths.append((seed, chain, reason, hit))
        if len(chain) > deep_max_len:
            deep_max_len = len(chain)

    sample_paths = reached_paths[:100]
    if len(sample_paths) < 100:
        sample_paths += all_paths[:100 - len(sample_paths)]

    # ---------- emit md ----------
    lines = []
    lines.append("# EAC driver — alt-pool K-schedule walk simulation (Stage 32)")
    lines.append("")
    lines.append("Static simulation of chain-walks over the 9,566 alt-pool "
                 "(K1,K2,K3) triples extracted in Stage 18. We enumerate over "
                 "candidate dispatcher base values, K-formula shapes, and "
                 "initial-VIP assumptions and rank each combination by how "
                 "many chains terminate at a VMP LONG handler.")
    lines.append("")
    lines.append("## Inputs")
    lines.append("")
    lines.append(f"- Alt first-handler seed VAs (unique post-call anchor targets): "
                 f"**{len(unique_targets)}**")
    lines.append(f"- Alt handlers with K-triple extracted: **{len(with_k)}**")
    lines.append(f"- VMP LONG handler VAs: **{len(long_vas)}**")
    lines.append(f"- Candidate bases: {len(CANDIDATE_BASES)}")
    lines.append(f"- Candidate K-formula shapes: {len(FORMULAS)}")
    lines.append(f"- Candidate VIP initializers: {len(VIP_MODES)}")
    lines.append(f"- Total combinations searched: "
                 f"{len(CANDIDATE_BASES) * len(FORMULAS) * len(VIP_MODES)}")
    lines.append(f"- Search depth (hops): {MAX_HOPS_SEARCH}")
    lines.append(f"- Winner re-walk depth: {MAX_HOPS_SAMPLE}")
    lines.append("")

    lines.append("## Candidate-base × formula × termination matrix")
    lines.append("")
    lines.append("For each triple (base, formula, VIP-mode):")
    lines.append("")
    lines.append("- **long**      = seed chains that touch a VMP LONG handler")
    lines.append("- **stepped**   = seed chains that advanced at least one hop")
    lines.append("  (i.e. formula produced a VA inside the alt or LONG set)")
    lines.append("- **off_graph** = chains terminated because computed next_va "
                 "was NOT in alt or LONG set")
    lines.append("")
    lines.append("| Base | Formula | VIP | chains_long | chains_stepped | "
                 "chains_off_graph | chains_cycled | chains_max_hops |")
    lines.append("|---|---|---|---:|---:|---:|---:|---:|")

    results_sorted = sorted(results,
                            key=lambda r: (-r["chains_reaching_long"],
                                           -r["chains_hopped_at_least_once"]))
    for r in results_sorted:
        lines.append(f"| `{r['base_name']}` | `{r['formula']}` | "
                     f"`{r['vip_mode']}` | {r['chains_reaching_long']} | "
                     f"{r['chains_hopped_at_least_once']} | "
                     f"{r['chains_off_graph']} | {r['chains_cycled']} | "
                     f"{r['chains_max_hops']} |")
    lines.append("")

    lines.append("## Winning combination")
    lines.append("")
    lines.append(f"- **base**:    `{best_key[0]}` = `0x{win_base:x}`")
    lines.append(f"- **formula**: `{best_key[1]}`")
    lines.append(f"- **VIP mode**: `{best_key[2]}`")
    lines.append(f"- chains reaching LONG (depth {MAX_HOPS_SEARCH}): "
                 f"{best_summary['chains_reaching_long']} "
                 f"of {len(with_k)}")
    lines.append(f"- chains reaching LONG (depth {MAX_HOPS_SAMPLE}): "
                 f"{deep_reached} of {len(with_k)}")
    lines.append(f"- max chain length observed at depth {MAX_HOPS_SAMPLE}: "
                 f"{deep_max_len}")
    lines.append("")

    lines.append("## Chain-length distribution (winner, deep walk)")
    lines.append("")
    lines.append("| Chain length | Count |")
    lines.append("|---:|---:|")
    for L in sorted(deep_chain_lens.keys()):
        lines.append(f"| {L} | {deep_chain_lens[L]} |")
    lines.append("")

    lines.append(f"## 100 sample chains (winner, max {MAX_HOPS_SAMPLE} hops)")
    lines.append("")
    lines.append("Each row: seed VA, termination reason, reached_LONG, path.")
    lines.append("Paths marked `[LONG]` for VAs in the 161-LONG set.")
    lines.append("")
    for i, (seed, chain, reason, hit) in enumerate(sample_paths[:100]):
        path_str = " -> ".join(
            f"0x{v:x}{'[LONG]' if v in long_vas else ''}" for v in chain)
        lines.append(f"- **seed #{i+1}** `0x{seed:x}` | reason=`{reason}` | "
                     f"reached_LONG=`{hit}` | len={len(chain)}")
        lines.append(f"    - path: {path_str}")
    lines.append("")

    lines.append("## Methodology notes")
    lines.append("")
    lines.append("1. Alt first-handler seed VAs come from the 9-byte anchor "
                 "`48 83 e4 f0 48 83 ec 08 e9 rel32` observed universally at "
                 "alt-dispatcher call-sites (Stage 8).")
    lines.append("2. (K1,K2,K3) are the LAST three `movabs r64, imm64` "
                 "immediates in each handler body preceding `jmp reg`. This "
                 "mirrors the primary-pool K-formula shape documented in "
                 "`PRIMARY_K_FORMULA_SOLVED.md`.")
    lines.append("3. `next_va` is computed for each candidate (base,formula) "
                 "and checked against the alt-set (9566) ∪ LONG-set (161). "
                 "If neither, the chain terminates `off_graph`.")
    lines.append("4. VIP is either 0 (static) or `cur_va - base` (dynamic — "
                 "re-derived from the current handler VA each hop).")
    lines.append("5. Score = chains-reaching-LONG × 1e7 + chains-stepped. "
                 "Winner is the top (base,formula,vip) by that score.")
    lines.append("")

    Path(OUT_PATH).write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] wrote {OUT_PATH}")

    out_summary = {
        "k_triples":                 len(with_k),
        "bases_tried":               len(CANDIDATE_BASES),
        "formulas_tried":            len(FORMULAS),
        "vip_modes_tried":           len(VIP_MODES),
        "combos_tried":              len(results),
        "best_base":                 best_key[0],
        "best_base_val":             f"0x{win_base:x}",
        "best_formula":              best_key[1],
        "best_vip_mode":             best_key[2],
        "best_chains_reaching_long": deep_reached,
        "best_chains_reaching_long_shallow": best_summary["chains_reaching_long"],
        "best_max_chain_length":     deep_max_len,
    }
    print("[+] summary:", json.dumps(out_summary, indent=2))
    # Save summary json next to md for callers
    Path(OUT_PATH + ".summary.json").write_text(
        json.dumps(out_summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
