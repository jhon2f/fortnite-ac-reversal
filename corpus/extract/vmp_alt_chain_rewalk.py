#!/usr/bin/env python3
"""Stage 117 - alt-pool chain re-walk with CORRECT Stage-99 formula.

Stage 32/62 tried many (base, formula, VIP-mode) combinations but NONE
reached a LONG handler. Stage 99 decrypted the actual alt dispatcher
assembly and produced:

    next = K3 + (K1 + VIP + 0x14004dcc3)
    VIP0 = caller_RAX_at_VMENTER
         (static-unknown for most sites -> fallback VIP0 = 0)

This stage re-walks the 9,566 alt K-triples (with 12,674 total seeds)
using exactly that formula and reports how many chains finally reach a
LONG handler. All 12,674 alt first-handler VAs are used as seeds, but
only those whose body yields a K-triple can advance beyond length-1.

Outputs:
    C:/Users/user/Downloads/eac/VMP_ALT_CHAIN_REWALK.md
    C:/Users/user/Downloads/eac/VMP_ALT_CHAIN_REWALK.md.summary.json
"""
import json
import re
import struct
from pathlib import Path
from collections import Counter

import pefile
import capstone
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG

PE_PATH   = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_PATH  = r"C:/Users/user/Downloads/eac/VMP_ALT_CHAIN_REWALK.md"
LONG_MD   = r"C:/Users/user/Downloads/eac/VMP_LONG_HANDLERS_CLASSIFIED.md"
PRIMARY_K = r"C:/Users/user/Downloads/eac/extract/primary_handler_full_keys.json"

IMAGE_BASE = 0x140000000
ANCHOR     = bytes.fromhex("4883e4f04883ec08e9")
PAT_LEN    = 13
MAX_INSNS  = 2500
MASK64     = (1 << 64) - 1

# Stage 99 formula constants
STAGE99_BASE = 0x14004dcc3
MAX_HOPS     = 50
BACK_WINDOW  = 48   # bytes to disassemble before site to extract caller RAX


# ========= PE helpers =========

def exec_sections(pe):
    out = []
    for s in pe.sections:
        if s.Characteristics & 0x20000000:
            vstart = s.VirtualAddress
            vsize  = max(s.Misc_VirtualSize, s.SizeOfRawData)
            out.append((vstart, vstart + vsize,
                        s.PointerToRawData, s.SizeOfRawData))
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


# ========= post-call anchor scan =========

def scan_pattern_sites(pe, raw):
    sites = []
    for vstart, vend, poff, rsize in exec_sections(pe):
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


# ========= LONG + primary sets =========

def parse_long_handlers_md(path):
    vas = set()
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = re.match(r"\|\s*`?0x([0-9a-fA-F]+)`?\s*\|\s*\d+\s*B\s*\|", line)
            if m:
                vas.add(int(m.group(1), 16))
    return vas


def load_primary_handlers(path):
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    return {int(e["va"], 16) for e in data}


# ========= handler-body K-triple extraction (Stage 18 shape) =========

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


# ========= best-effort static caller_RAX extraction =========

def extract_caller_rax(md, raw, pe, site_va):
    """Try to find a mov-rax-imm or xor-rax-rax within BACK_WINDOW bytes
    before site_va. Returns (value, known_bool)."""
    off = va_to_off(pe, site_va)
    if off is None:
        return (0, False)
    start_off = max(0, off - BACK_WINDOW)
    start_va  = site_va - (off - start_off)
    data = raw[start_off:off]
    if not data:
        return (0, False)

    last_val = None
    for ins in md.disasm(data, start_va):
        m = ins.mnemonic.lower()
        ops = ins.operands
        if m in ("mov", "movabs") and len(ops) == 2 and ops[0].type == X86_OP_REG:
            try:
                reg = ins.reg_name(ops[0].reg).lower()
            except Exception:
                continue
            if reg in ("rax", "eax") and ops[1].type == X86_OP_IMM:
                last_val = ops[1].imm & MASK64
        elif m == "xor" and len(ops) == 2 and ops[0].type == X86_OP_REG \
                and ops[1].type == X86_OP_REG:
            try:
                r0 = ins.reg_name(ops[0].reg).lower()
                r1 = ins.reg_name(ops[1].reg).lower()
            except Exception:
                continue
            if r0 == r1 and r0 in ("rax", "eax"):
                last_val = 0

    if last_val is None:
        return (0, False)
    return (last_val, True)


# ========= chain walking =========

def walk_chain(with_k, alt_set, long_set, primary_set,
               seed_va, vip0, max_hops, vip_update="k1_plus_vip"):
    """Walk alt chain with Stage-99 formula.

    vip_update in {"k1_plus_vip", "constant"}:
      - "k1_plus_vip": mirrors the primary-pool update `new_VIP = K1 + VIP`
      - "constant":    VIP stays at VIP0 for the entire walk (Stage 32 mode)
    """
    chain = [seed_va]
    seen = {seed_va}
    cur = seed_va
    vip = vip0 & MASK64
    reached_long    = seed_va in long_set
    reached_primary = seed_va in primary_set

    for _ in range(max_hops):
        info = with_k.get(cur)
        if info is None or info.get("k_triple") is None:
            return chain, "no_k_triple", reached_long, reached_primary
        k1, k2, k3 = info["k_triple"]
        # Stage 99 formula: next = K3 + (K1 + VIP + 0x14004dcc3)
        nxt = (k3 + ((k1 + vip + STAGE99_BASE) & MASK64)) & MASK64

        in_alt     = nxt in alt_set
        in_long    = nxt in long_set
        in_primary = nxt in primary_set

        if not (in_alt or in_long or in_primary):
            return chain, "off_graph", reached_long, reached_primary

        chain.append(nxt)
        if in_long:
            reached_long = True
        if in_primary:
            reached_primary = True
        if nxt in seen:
            return chain, "cycle", reached_long, reached_primary
        seen.add(nxt)
        cur = nxt
        # VIP update: by analogy with the primary-pool K-schedule, each
        # handler mutates VIP as new_VIP = K1 + VIP before the next hop.
        if vip_update == "k1_plus_vip":
            vip = (k1 + vip) & MASK64

    return chain, "max_hops", reached_long, reached_primary


# ========= main =========

def main():
    pe = pefile.PE(PE_PATH, fast_load=True)
    raw = open(PE_PATH, "rb").read()
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True

    print("[+] loading VMP LONG handler list")
    long_vas = parse_long_handlers_md(LONG_MD)
    print(f"    long handler VAs: {len(long_vas)}")

    print("[+] loading primary handler VA set")
    primary_vas = load_primary_handlers(PRIMARY_K)
    print(f"    primary handler VAs: {len(primary_vas)}")

    print("[+] scanning for 9-byte anchor pattern in exec sections")
    sites = scan_pattern_sites(pe, raw)
    print(f"    pattern sites: {len(sites)}")

    # Map each unique first-handler VA to the full list of site VAs
    # reaching it (for caller-RAX extraction).
    tgt_to_sites = {}
    for site_va, tgt_va in sites:
        if not is_exec_va(pe, tgt_va):
            continue
        tgt_to_sites.setdefault(tgt_va, []).append(site_va)
    unique_targets = sorted(tgt_to_sites.keys())
    print(f"    unique alt first-handler VAs: {len(unique_targets)}")

    print("[+] classifying each unique handler body")
    classified = {}
    for i, va in enumerate(unique_targets):
        info = classify_body(md, raw, pe, va)
        if info is None:
            continue
        classified[va] = info
        if (i + 1) % 3000 == 0:
            print(f"    ... {i+1}/{len(unique_targets)}")
    print(f"    classified: {len(classified)}")

    with_k = {va: info for va, info in classified.items()
              if info.get("k_triple") is not None}
    print(f"    handlers with K-triple: {len(with_k)}")

    # Alt set = every unique first-handler VA (whether or not it has a K-triple).
    alt_set = set(unique_targets)

    # Extract caller RAX for each seed (best-effort). Static-unknown -> VIP0=0.
    print("[+] extracting caller_RAX_at_VMENTER (best-effort static scan)")
    seed_vip0 = {}
    rax_known = 0
    for va in unique_targets:
        # Use the first site that references this target.
        site_va = tgt_to_sites[va][0]
        val, known = extract_caller_rax(md, raw, pe, site_va)
        if known:
            rax_known += 1
            seed_vip0[va] = val
        else:
            seed_vip0[va] = 0
    print(f"    caller_RAX statically known for {rax_known}/{len(unique_targets)} seeds")

    # ---------- walk ----------
    # Two VIP-update modes: primary-style (new_VIP = K1 + VIP, canonical) and
    # the simpler constant-VIP mode (Stage 32 default). We report the
    # canonical mode as primary and fold the other into "notes" so the
    # comparison is unambiguous.
    def run_walk(vip_update_mode):
        chain_lens_l = Counter()
        reasons_l    = Counter()
        reached_long = 0
        reached_pri  = 0
        max_l        = 0
        cleanly      = 0
        reached_ps   = []
        all_ps       = []
        for seed in unique_targets:
            vip0 = seed_vip0[seed]
            chain, reason, hit_long, hit_primary = walk_chain(
                with_k, alt_set, long_vas, primary_vas,
                seed, vip0, max_hops=MAX_HOPS, vip_update=vip_update_mode)
            chain_lens_l[len(chain)] += 1
            reasons_l[reason] += 1
            if len(chain) > max_l:
                max_l = len(chain)
            if hit_long:
                reached_long += 1
                reached_ps.append((seed, vip0, chain, reason, True, hit_primary))
            if hit_primary:
                reached_pri += 1
            if len(chain) > 1 and (hit_long or hit_primary):
                cleanly += 1
            all_ps.append((seed, vip0, chain, reason, hit_long, hit_primary))
        return (chain_lens_l, reasons_l, reached_long, reached_pri,
                max_l, cleanly, reached_ps, all_ps)

    print(f"[+] walking with vip_update='k1_plus_vip' (canonical, primary-analog)")
    (chain_lens, reasons, reached_long_count, reached_primary_count,
     max_len, cleanly_terminated, reached_paths, all_paths) = run_walk("k1_plus_vip")

    print(f"[+] walking with vip_update='constant' (comparison)")
    (clc, _r, rl_const, rp_const, ml_const, ct_const, _rp, _ap) = run_walk("constant")
    print(f"    vip=const -> reached_long={rl_const}, max_len={ml_const}")

    # Record comparison numbers for the report.
    const_mode_summary = {
        "reached_long":  rl_const,
        "reached_primary": rp_const,
        "cleanly_terminated": ct_const,
        "max_len":       ml_const,
    }

    # ---------- sample paths: prefer those reaching LONG, else longest ----------
    sample_paths = list(reached_paths[:10])
    if len(sample_paths) < 10:
        extra = sorted(all_paths, key=lambda p: -len(p[2]))
        for p in extra:
            if p in sample_paths:
                continue
            sample_paths.append(p)
            if len(sample_paths) >= 10:
                break

    # ---------- comparison to Stage 32/62 ----------
    stage32_long = 0  # stage 32 best was 0
    improvement  = reached_long_count - stage32_long

    # ---------- emit md ----------
    lines = []
    lines.append("# EAC driver — alt-pool chain re-walk with Stage-99 formula "
                 "(Stage 117)")
    lines.append("")
    lines.append("Static re-walk of all 12,674 alt first-handler seeds using "
                 "the alt-dispatcher K-formula that Stage 99 recovered from "
                 "the decrypted dispatcher assembly:")
    lines.append("")
    lines.append("```")
    lines.append("next_VA = K3 + (K1 + VIP + 0x14004dcc3)")
    lines.append("VIP0    = caller_RAX_at_VMENTER       (fallback: 0)")
    lines.append("```")
    lines.append("")
    lines.append("Stages 32 and 62 enumerated 70 (base, formula, VIP-mode) "
                 "combinations but did NOT try base `0x14004dcc3`, so every "
                 "chain terminated in `off_graph` at hop 1. This stage verifies "
                 "whether the Stage-99 base finally yields productive walks.")
    lines.append("")

    lines.append("## Inputs")
    lines.append("")
    lines.append(f"- Alt first-handler seed VAs (unique anchor targets): **{len(unique_targets)}**")
    lines.append(f"- Alt handlers with K-triple extracted:               **{len(with_k)}**")
    lines.append(f"- VMP LONG handler VAs:                               **{len(long_vas)}**")
    lines.append(f"- Primary handler VA set:                             **{len(primary_vas)}**")
    lines.append(f"- Max hops per chain:                                 **{MAX_HOPS}**")
    lines.append(f"- Seeds with statically resolved caller_RAX:          **{rax_known}**")
    lines.append(f"- Seeds using VIP0=0 fallback:                        "
                 f"**{len(unique_targets) - rax_known}**")
    lines.append("")

    lines.append("## Walk outcome summary")
    lines.append("")
    lines.append(f"- chains walked:                     **{len(unique_targets)}**")
    lines.append(f"- chains reaching LONG handler:      **{reached_long_count}**")
    lines.append(f"- chains reaching primary handler:   **{reached_primary_count}**")
    lines.append(f"- chains cleanly terminated:         **{cleanly_terminated}**")
    lines.append(f"- max chain length observed:         **{max_len}**")
    lines.append("")
    lines.append(f"- improvement vs Stage 32/62 (both 0 reached): **+{improvement}**")
    lines.append("")
    lines.append("### Secondary VIP-update mode (`VIP stays constant`) for comparison")
    lines.append("")
    lines.append(f"- chains reaching LONG:       **{const_mode_summary['reached_long']}**")
    lines.append(f"- chains reaching primary:    **{const_mode_summary['reached_primary']}**")
    lines.append(f"- chains cleanly terminated:  **{const_mode_summary['cleanly_terminated']}**")
    lines.append(f"- max chain length:           **{const_mode_summary['max_len']}**")
    lines.append("")

    lines.append("## Chain-length distribution")
    lines.append("")
    lines.append("| Chain length | Count |")
    lines.append("|---:|---:|")
    for L in sorted(chain_lens.keys()):
        lines.append(f"| {L} | {chain_lens[L]} |")
    lines.append("")

    lines.append("## Termination reasons")
    lines.append("")
    lines.append("| Reason | Count |")
    lines.append("|---|---:|")
    for r, c in sorted(reasons.items(), key=lambda x: -x[1]):
        lines.append(f"| `{r}` | {c} |")
    lines.append("")

    lines.append("## 10 sample full-path chains")
    lines.append("")
    lines.append("Legend: `[LONG]` = VMP LONG handler, `[PRIM]` = primary "
                 "handler VA, no tag = alt handler.")
    lines.append("")
    if not sample_paths:
        lines.append("_(no chains walked past length 1)_")
    for i, (seed, vip0, chain, reason, hit_long, hit_primary) in enumerate(sample_paths[:10]):
        def tag(v):
            if v in long_vas:    return "[LONG]"
            if v in primary_vas: return "[PRIM]"
            return ""
        path_str = " -> ".join(f"0x{v:x}{tag(v)}" for v in chain)
        lines.append(f"- **seed #{i+1}** `0x{seed:x}`  | VIP0=`0x{vip0:x}` | "
                     f"reason=`{reason}` | len=**{len(chain)}** | "
                     f"LONG=`{hit_long}` | PRIM=`{hit_primary}`")
        lines.append(f"    - path: {path_str}")
    lines.append("")

    lines.append("## Methodology notes")
    lines.append("")
    lines.append("1. Seed set = every unique target of the 9-byte alt "
                 "post-call anchor `48 83 e4 f0 48 83 ec 08 e9 <rel32>` in "
                 "exec sections.")
    lines.append("2. `(K1,K2,K3)` for each handler = the LAST three "
                 "`movabs r64, imm64` immediates preceding `jmp reg` in the "
                 "handler body (same rule as Stage 18).")
    lines.append("3. `caller_RAX_at_VMENTER` is best-effort: we disassemble "
                 f"up to {BACK_WINDOW} bytes before the anchor site, and if "
                 "a `mov rax/eax, imm` or `xor rax/eax, rax/eax` appears, we "
                 "use that value. Otherwise `VIP0 = 0`.")
    lines.append("4. Next-hop set = alt-set (12,674) ∪ LONG-set (161) ∪ "
                 f"primary-set ({len(primary_vas)}). Off-graph next_VA "
                 "terminates the chain.")
    lines.append("5. VIP is NOT updated by the K formula; the handler body "
                 "mutates it. Under the static degenerate interpretation VIP "
                 "stays constant for the whole walk.")
    lines.append("")

    Path(OUT_PATH).write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] wrote {OUT_PATH}")

    out_summary = {
        "alt_seeds":                     len(unique_targets),
        "handlers_with_k_triple":        len(with_k),
        "chains_walked":                 len(unique_targets),
        "chains_cleanly_terminated":     cleanly_terminated,
        "chains_reaching_long_handler":  reached_long_count,
        "chains_hit_primary_handler":    reached_primary_count,
        "max_chain_length":              max_len,
        "caller_rax_known":              rax_known,
        "stage32_reached_long":          stage32_long,
        "improvement_over_stage32":      improvement,
        "const_mode_reached_long":       const_mode_summary["reached_long"],
        "const_mode_reached_primary":    const_mode_summary["reached_primary"],
        "const_mode_max_len":            const_mode_summary["max_len"],
    }
    print("[+] summary:", json.dumps(out_summary, indent=2))
    Path(OUT_PATH + ".summary.json").write_text(
        json.dumps(out_summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
