#!/usr/bin/env python3
"""Stage 62 — alt-pool ADD-chain static simulation.

Stage 51 established that the alt-pool handler decrypt is ADD-based (not XOR)
and that the canonical handler template is:

    VIP = [r12]
    K1 += VIP
    [r12] = K1               ; new VIP
    K2 += VIP
    [r12+0x198] = K2
    K1 += [r12+0xc0]         ; dispatcher ctx base
    K3 += K1
    jmp K3

so the shape of `next_handler_va` is:

    next_va = K3 + K1 + VIP + ctx[0xc0]

This stage re-simulates the 9,566 alt-pool chains under that ADD formula with
various candidate values for `ctx[0xc0]` (the dispatcher ctx base) and VIP
initializers, and ranks each combination by how many chains reach a VMP LONG
handler.

Outputs:
    C:/Users/user/Downloads/eac/VMP_ALT_ADD_CHAIN_SIMULATION.md
    C:/Users/user/Downloads/eac/VMP_ALT_ADD_CHAIN_SIMULATION.summary.json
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
OUT_PATH  = r"C:/Users/user/Downloads/eac/VMP_ALT_ADD_CHAIN_SIMULATION.md"
SUM_PATH  = r"C:/Users/user/Downloads/eac/VMP_ALT_ADD_CHAIN_SIMULATION.summary.json"
LONG_MD   = r"C:/Users/user/Downloads/eac/VMP_LONG_HANDLERS_CLASSIFIED.md"

IMAGE_BASE = 0x140000000
ANCHOR     = bytes.fromhex("4883e4f04883ec08e9")
PAT_LEN    = 13
MAX_INSNS  = 2500
MASK64     = (1 << 64) - 1

MAX_HOPS_SAMPLE = 50
MAX_HOPS_SEARCH = 10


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


def all_sections(pe):
    out = []
    for s in pe.sections:
        vstart = s.VirtualAddress
        vsize  = max(s.Misc_VirtualSize, s.SizeOfRawData)
        out.append((vstart, vstart + vsize,
                    s.PointerToRawData, s.SizeOfRawData,
                    s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "<unnamed>",
                    s.Characteristics))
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


def is_data_va(pe, va):
    rva = va - IMAGE_BASE
    for s in pe.sections:
        a = s.VirtualAddress
        b = a + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if a <= rva < b:
            # non-executable OR .data name
            name = s.Name.rstrip(b"\x00").decode("latin-1", "replace")
            if (not (s.Characteristics & 0x20000000)) or name in (".data", ".rdata"):
                return True
    return False


# ========= post-call anchor scan =========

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


# ========= LONG handler set =========

def parse_long_handlers_md(path):
    vas = set()
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = re.match(r"\|\s*`?0x([0-9a-fA-F]+)`?\s*\|\s*\d+\s*B\s*\|", line)
            if m:
                vas.add(int(m.group(1), 16))
    return vas


# ========= handler-body K-triple extraction =========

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
            exit_kind = "jmp_reg"
        elif last_op0.type == X86_OP_IMM:
            exit_kind = "jmp_rel"
        elif last_op0.type == X86_OP_MEM:
            exit_kind = "jmp_mem"
        else:
            exit_kind = "jmp_other"
    elif last_mnem in ("ret", "retf"):
        exit_kind = "ret"
    else:
        exit_kind = "truncated"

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
    }


# ========= scan for mov [r12+0xc0], reg writes =========

def scan_ctx_c0_writers(md, raw, pe):
    """Scan all exec sections for `mov qword ptr [r12 + 0xc0], reg` and, when
    the preceding instruction is a `lea reg, [rip+disp]` with the same reg, return
    the resolved RIP-relative address as a candidate dispatcher base."""
    candidates = Counter()  # resolved VA -> occurrences
    sites = []  # list of (site_va, src_va)
    for vstart, vend, poff, rsize, _name in exec_sections(pe):
        size = min(vend - vstart, rsize)
        data = raw[poff:poff + size]
        va_start = IMAGE_BASE + vstart
        # Fast byte scan: look for "mov [r12+0xc0], reg" encodings.
        # REX.W + 0x89 /r with modrm selecting [r12 + disp32] = 0x84 + sib 0x24
        # Encoding for mov qword ptr [r12+disp32], r64:
        #   49 89 84 24 <disp32>  (lower-8 regs) or
        #   4d 89 84 24 <disp32>  (upper-8 regs)
        i = 0
        while i < len(data) - 8:
            if data[i] in (0x49, 0x4d) and data[i+1] == 0x89 and data[i+2] == 0x84 and data[i+3] == 0x24:
                disp = struct.unpack_from("<i", data, i+4)[0]
                if disp == 0xc0:
                    site_va = va_start + i
                    # try to disassemble a small window ending at site_va to find preceding insn
                    look_back = min(i, 32)
                    win = data[i-look_back:i+8]
                    win_va = site_va - look_back
                    prev = None
                    for ins in md.disasm(win, win_va):
                        if ins.address >= site_va:
                            break
                        prev = ins
                    src_va = None
                    if prev is not None and prev.mnemonic.lower() == "lea" and len(prev.operands) == 2:
                        o0, o1 = prev.operands
                        if o1.type == X86_OP_MEM and o1.mem.base != 0:
                            try:
                                bn = prev.reg_name(o1.mem.base)
                            except Exception:
                                bn = ""
                            if bn == "rip":
                                src_va = (prev.address + prev.size + o1.mem.disp) & MASK64
                                candidates[src_va] += 1
                    sites.append((site_va, src_va))
                    i += 8
                    continue
            i += 1
    return candidates, sites


# ========= chain walking =========

def walk_chain(classified, alt_set, long_set, seed_va, base, vip_mode, max_hops):
    """Walk using the known ADD formula: next_va = K3 + K1 + VIP + base.

    vip_mode:
      0 -> VIP starts at 0 (static), is set to K1+VIP after each hop? no — in
           the template VIP after step1 = K1_imm+VIP_prev, which equals the
           "new [r12]" value. But [r12] is the next VIP. We approximate by
           setting VIP := K3_eff (the jmp target) each hop? no — template
           stores K1 into [r12], so VIP_next = K1 + VIP_prev.
      1 -> VIP starts at seed_va (dynamic).
    After each hop: VIP := (K1 + VIP) & MASK64  (per [r12] = K1+VIP store).
    """
    chain = [seed_va]
    seen = {seed_va}
    cur = seed_va

    if vip_mode == 0:
        vip = 0
    elif vip_mode == 1:
        vip = seed_va & MASK64
    elif vip_mode == 2:
        # mode 2: VIP starts at seed_va - IMAGE_BASE (offset within image)
        vip = (seed_va - IMAGE_BASE) & MASK64

    reached_long = seed_va in long_set

    for _ in range(max_hops):
        info = classified.get(cur)
        if info is None or info.get("k_triple") is None:
            return chain, "no_k_triple", reached_long
        k1, k2, k3 = info["k_triple"]
        k1_eff = (k1 + vip) & MASK64              # K1 += VIP
        new_vip = k1_eff                          # [r12] = K1_eff
        k1_eff2 = (k1_eff + base) & MASK64        # K1 += [r12+0xc0]
        nxt = (k3 + k1_eff2) & MASK64             # K3 += K1; jmp K3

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
        vip = new_vip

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

    print("[+] scanning for 9-byte anchor pattern (alt first-handler seeds)")
    sites = scan_pattern_sites(pe, raw)
    unique_targets = sorted({tgt for _s, tgt in sites})
    unique_targets = [v for v in unique_targets if is_exec_va(pe, v)]
    print(f"    unique alt first-handler VAs: {len(unique_targets)}")

    print("[+] classifying handler bodies / extracting K-triples")
    classified = {}
    for i, va in enumerate(unique_targets):
        info = classify_body(md, raw, pe, va)
        if info is None:
            continue
        classified[va] = info
        if (i + 1) % 2000 == 0:
            print(f"    ... {i+1}/{len(unique_targets)}")
    with_k = {va: info for va, info in classified.items()
              if info.get("k_triple") is not None}
    print(f"    handlers with K-triple: {len(with_k)}")

    alt_set = set(classified.keys())
    seeds = sorted(with_k.keys())

    # ---------- scan for ctx[0xc0] writer leas ----------
    print("[+] scanning for `mov [r12+0xc0], reg` and preceding lea rip+disp")
    ctx_candidates, ctx_sites = scan_ctx_c0_writers(md, raw, pe)
    print(f"    ctx[0xc0] write sites found: {len(ctx_sites)}")
    print(f"    distinct preceding-lea VAs:  {len(ctx_candidates)}")
    for va, n in ctx_candidates.most_common(10):
        print(f"      0x{va:x}  x{n}")

    # ---------- base candidates ----------
    scanned_bases = [(f"scanned_lea_0x{va:x}", va) for va, _n in ctx_candidates.most_common(10)]
    FIXED_BASES = [
        ("NO_TERM_base=0",                       0),
        ("alt_dispatcher_0x14038d2b0",           0x14038d2b0),
        ("primary_dispatcher_0x140003dc3",       0x140003dc3),
        ("anon_exec_section_0x14038d000",        0x14038d000),
        ("image_base_0x140000000",               0x140000000),
    ]
    CANDIDATE_BASES = FIXED_BASES + scanned_bases
    # dedupe by value
    seen_vals = set()
    dedup_bases = []
    for n, v in CANDIDATE_BASES:
        if v in seen_vals:
            continue
        seen_vals.add(v)
        dedup_bases.append((n, v))
    CANDIDATE_BASES = dedup_bases
    print(f"[+] total base candidates: {len(CANDIDATE_BASES)}")

    VIP_MODES = [
        ("vip=0",                  0),
        ("vip=seed_va",            1),
        ("vip=seed_va-IMAGE_BASE", 2),
    ]

    # ---------- enumerate ----------
    total_combos = len(CANDIDATE_BASES) * len(VIP_MODES)
    print(f"[+] enumerative search: {len(CANDIDATE_BASES)} bases x "
          f"{len(VIP_MODES)} vip-modes = {total_combos} combos")

    results = []
    best_key = None
    best_score = -1
    for base_name, base_val in CANDIDATE_BASES:
        for vmode_name, vmode_val in VIP_MODES:
            reached = 0
            off_graph = 0
            stepped = 0
            cycles = 0
            max_hits = 0
            chain_lens = Counter()
            reached_lens = []
            for seed in seeds:
                chain, reason, hit_long = walk_chain(
                    with_k, alt_set, long_vas,
                    seed, base_val, vmode_val,
                    max_hops=MAX_HOPS_SEARCH)
                chain_lens[len(chain)] += 1
                if hit_long:
                    reached += 1
                    reached_lens.append(len(chain))
                if len(chain) > 1:
                    stepped += 1
                if reason == "off_graph":
                    off_graph += 1
                elif reason == "cycle":
                    cycles += 1
                elif reason == "max_hops":
                    max_hits += 1
            key = (base_name, vmode_name)
            summary = {
                "base_name": base_name,
                "base_val":  base_val,
                "vip_mode":  vmode_name,
                "chains_reaching_long": reached,
                "chains_off_graph":     off_graph,
                "chains_cycled":        cycles,
                "chains_max_hops":      max_hits,
                "chains_stepped":       stepped,
                "mean_reached_len": (sum(reached_lens)/len(reached_lens))
                                    if reached_lens else 0.0,
                "chain_len_hist":   dict(chain_lens),
            }
            results.append(summary)
            score = reached * 10_000_000 + stepped
            if score > best_score:
                best_score = score
                best_key = key
            print(f"    base={base_name:34s} {vmode_name:26s} "
                  f"-> long={reached:5d}  stepped={stepped:5d}  offgraph={off_graph:5d}")

    print(f"\n[+] winning combo: {best_key}  score={best_score}")

    best_summary = next(r for r in results
                        if (r["base_name"], r["vip_mode"]) == best_key)
    win_base = best_summary["base_val"]
    win_vmode = next(v for n, v in VIP_MODES if n == best_key[1])

    # ---------- deep walk for winner ----------
    print(f"[+] re-walking all seeds under winner with depth {MAX_HOPS_SAMPLE}")
    deep_chain_lens = Counter()
    deep_reached = 0
    deep_max_len = 0
    deep_total_len = 0
    reached_paths = []
    all_paths = []
    for seed in seeds:
        chain, reason, hit = walk_chain(
            with_k, alt_set, long_vas,
            seed, win_base, win_vmode,
            max_hops=MAX_HOPS_SAMPLE)
        deep_chain_lens[len(chain)] += 1
        deep_total_len += len(chain)
        if hit:
            deep_reached += 1
            reached_paths.append((seed, chain, reason, hit))
        all_paths.append((seed, chain, reason, hit))
        if len(chain) > deep_max_len:
            deep_max_len = len(chain)

    avg_len = deep_total_len / max(1, len(seeds))
    sample_paths = reached_paths[:100]
    if len(sample_paths) < 100:
        sample_paths += all_paths[:100 - len(sample_paths)]

    # ---------- emit md ----------
    lines = []
    lines.append("# EAC driver — alt-pool ADD-chain static simulation (Stage 62)")
    lines.append("")
    lines.append(
        "Stage 51 established that the alt-pool handler decrypt is ADD-based "
        "(93.6% ADD vs 8 XOR) with a canonical template that folds the dispatcher "
        "ctx pointer at `[r12+0xc0]` into the K3 chain. This stage re-runs the "
        "chain-walk simulation under that ADD formula, enumerating candidate "
        "`ctx[0xc0]` values (including scanned RIP-relative LEAs that feed "
        "writes to `[r12+0xc0]`) and VIP initializers.")
    lines.append("")
    lines.append("## Known decrypt template (Stage 51)")
    lines.append("")
    lines.append("```")
    lines.append("VIP = [r12]")
    lines.append("K1 += VIP")
    lines.append("[r12] = K1          ; new VIP")
    lines.append("K2 += VIP")
    lines.append("[r12+0x198] = K2")
    lines.append("K1 += [r12+0xc0]    ; dispatcher ctx base")
    lines.append("K3 += K1")
    lines.append("jmp K3")
    lines.append("```")
    lines.append("")
    lines.append("Formula modeled: `next_va = K3 + (K1 + VIP) + ctx[0xc0]`.")
    lines.append("")
    lines.append("## Inputs")
    lines.append("")
    lines.append(f"- Alt first-handler seed VAs (unique anchor targets): **{len(unique_targets)}**")
    lines.append(f"- Alt handlers with K-triple extracted: **{len(with_k)}**")
    lines.append(f"- VMP LONG handler VAs: **{len(long_vas)}**")
    lines.append(f"- Candidate `ctx[0xc0]` base values: {len(CANDIDATE_BASES)}")
    lines.append(f"- Candidate VIP initializers: {len(VIP_MODES)}")
    lines.append(f"- Total combos searched: {total_combos}")
    lines.append(f"- Search hop cap: {MAX_HOPS_SEARCH}")
    lines.append(f"- Winner re-walk hop cap: {MAX_HOPS_SAMPLE}")
    lines.append("")

    lines.append("## Scanned `[r12+0xc0]` writer sites")
    lines.append("")
    lines.append(f"Instruction encoding matched (`mov [r12+0xc0], r64`): "
                 f"**{len(ctx_sites)}** sites.")
    lines.append("")
    if ctx_candidates:
        lines.append("Preceding `lea reg, [rip+disp]` destinations (top 10):")
        lines.append("")
        lines.append("| Resolved VA | Occurrences |")
        lines.append("|---|---:|")
        for va, n in ctx_candidates.most_common(10):
            lines.append(f"| `0x{va:x}` | {n} |")
        lines.append("")
    else:
        lines.append("(no preceding LEA-rip+disp pairings were resolved.)")
        lines.append("")

    lines.append("## Per-base candidate scoring")
    lines.append("")
    lines.append("- **long**      = seed chains that touched a VMP LONG handler")
    lines.append("- **stepped**   = seed chains that advanced at least one hop")
    lines.append("  (computed `next_va` landed in alt-set or LONG-set)")
    lines.append("- **off_graph** = chains terminated because computed `next_va`")
    lines.append("  was NOT in alt or LONG set")
    lines.append("")
    lines.append("| Base | VIP | chains_long | chains_stepped | chains_off_graph "
                 "| chains_cycled | chains_max_hops |")
    lines.append("|---|---|---:|---:|---:|---:|---:|")
    results_sorted = sorted(
        results,
        key=lambda r: (-r["chains_reaching_long"], -r["chains_stepped"]))
    for r in results_sorted:
        lines.append(
            f"| `{r['base_name']}` | `{r['vip_mode']}` | "
            f"{r['chains_reaching_long']} | {r['chains_stepped']} | "
            f"{r['chains_off_graph']} | {r['chains_cycled']} | "
            f"{r['chains_max_hops']} |")
    lines.append("")

    lines.append("## Winning combination")
    lines.append("")
    lines.append(f"- **base**:     `{best_key[0]}` = `0x{win_base:x}`")
    lines.append(f"- **VIP mode**: `{best_key[1]}`")
    lines.append(f"- chains reaching LONG (depth {MAX_HOPS_SEARCH}): "
                 f"{best_summary['chains_reaching_long']} / {len(with_k)}")
    lines.append(f"- chains reaching LONG (depth {MAX_HOPS_SAMPLE}): "
                 f"{deep_reached} / {len(with_k)}")
    lines.append(f"- max chain length observed at depth {MAX_HOPS_SAMPLE}: {deep_max_len}")
    lines.append(f"- mean chain length observed at depth {MAX_HOPS_SAMPLE}: {avg_len:.3f}")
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
    lines.append("Each row: seed VA, termination reason, reached_LONG flag, step-by-step path.")
    lines.append("VAs tagged `[LONG]` are members of the 161-LONG set.")
    lines.append("")
    for i, (seed, chain, reason, hit) in enumerate(sample_paths[:100]):
        path_str = " -> ".join(
            f"0x{v:x}{'[LONG]' if v in long_vas else ''}" for v in chain)
        lines.append(
            f"- **seed #{i+1}** `0x{seed:x}` | reason=`{reason}` | "
            f"reached_LONG=`{hit}` | len={len(chain)}")
        lines.append(f"    - path: {path_str}")
    lines.append("")

    lines.append("## Methodology notes")
    lines.append("")
    lines.append("1. Alt first-handler seed VAs come from the 9-byte anchor "
                 "`48 83 e4 f0 48 83 ec 08 e9 rel32` observed universally at "
                 "alt-dispatcher call-sites (Stage 8).")
    lines.append("2. (K1,K2,K3) are the LAST three `movabs r64, imm64` immediates in each handler "
                 "body before `jmp reg` (Stage 18 extractor, reused verbatim).")
    lines.append("3. Formula applied per hop (Stage 51 template):")
    lines.append("   `K1_eff = K1 + VIP ; VIP_next = K1_eff ; next_va = K3 + K1_eff + ctx[0xc0]`.")
    lines.append("4. The `NO_TERM_base=0` row represents the `next_va = K3 + K1 + VIP` variant.")
    lines.append("5. Scanned candidates come from `mov [r12+0xc0], r64` encodings "
                 "(`49/4d 89 84 24 c0 00 00 00`) with a preceding `lea r64, [rip+disp]` "
                 "whose destination is resolved as a candidate ctx base.")
    lines.append("6. Score = chains_reaching_LONG × 1e7 + chains_stepped.")
    lines.append("")

    Path(OUT_PATH).write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] wrote {OUT_PATH}")

    out_summary = {
        "k_triples":                 len(with_k),
        "bases_tried":               len(CANDIDATE_BASES),
        "vip_modes_tried":           len(VIP_MODES),
        "combos_tried":              len(results),
        "ctx_c0_write_sites":        len(ctx_sites),
        "ctx_c0_distinct_leas":      len(ctx_candidates),
        "best_base":                 best_key[0],
        "best_base_val":             f"0x{win_base:x}",
        "best_vip_mode":             best_key[1],
        "best_chains_reaching_long": deep_reached,
        "best_chains_reaching_long_shallow": best_summary["chains_reaching_long"],
        "best_max_chain_length":     deep_max_len,
        "best_chain_avg_length":     avg_len,
    }
    Path(SUM_PATH).write_text(json.dumps(out_summary, indent=2), encoding="utf-8")
    print("[+] summary:", json.dumps(out_summary, indent=2))


if __name__ == "__main__":
    main()
