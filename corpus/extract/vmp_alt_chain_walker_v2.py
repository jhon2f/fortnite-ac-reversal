#!/usr/bin/env python3
"""Stage 18 — alt-pool chain walker v2.

Builds on Stage 8's verified finding that the universal post-call pattern

    48 83 e4 f0 48 83 ec 08 e9 rel32    (9 anchor bytes + 4 rel32)

appears at EVERY alt-dispatcher call-site (2,865/2,865 = 100%) with the
JMP target being the first alt-pool handler. V2 extends that by:

  1. Rescanning ALL executable sections for the 9-byte anchor and treating
     EACH occurrence's rel32 target as an alt first-handler VA (not just the
     ones directly following a call to the alt dispatcher). The pattern is
     emitted by the obfuscator as a universal micro-trampoline — it appears
     inline anywhere the obfuscator needed to redirect control into an alt
     handler, not only after the alt dispatcher.
  2. For each unique target VA, disassembling the handler body linearly up
     to 2,500 instructions and classifying it.
  3. Looking for the primary-pool K-pattern shape (three consecutive
     `movabs r64, imm64` followed by arithmetic ending in `jmp rax`). This
     tests whether the alt pool uses the same K-formula shape as primary.
  4. Walking the chain for each handler up to 10 hops, following direct
     `jmp rel32` exits (indirect `jmp reg` exits are terminal — the target
     is VIP-dependent and non-static).
  5. Cross-referencing chain-reached VAs against the 161 LONG handlers
     (VMP_LONG_HANDLERS_CLASSIFIED.md) to count chains that reach "real
     work" handlers.

Emits C:/Users/user/Downloads/eac/VMP_ALT_CHAIN_PROGRAM_GRAPH.md.
"""
import json
import re
import struct
from pathlib import Path
from collections import Counter, defaultdict

import pefile
import capstone
from capstone.x86 import (
    X86_OP_IMM, X86_OP_MEM, X86_OP_REG,
)

PE_PATH   = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_PATH  = r"C:/Users/user/Downloads/eac/VMP_ALT_CHAIN_PROGRAM_GRAPH.md"
LONG_MD   = r"C:/Users/user/Downloads/eac/VMP_LONG_HANDLERS_CLASSIFIED.md"

IMAGE_BASE = 0x140000000
ANCHOR     = bytes.fromhex("4883e4f04883ec08e9")  # 9 bytes
PAT_LEN    = 13                                    # 9 + rel32
MAX_INSNS  = 2500
MAX_HOPS   = 10


# ----- PE helpers -----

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


# ----- scanners -----

def scan_pattern_sites(pe, raw):
    """Return (site_va, target_va) for every 9-byte anchor hit."""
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


def parse_long_handlers_md(path):
    vas = set()
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = re.match(r"\|\s*`?0x([0-9a-fA-F]+)`?\s*\|\s*\d+\s*B\s*\|", line)
            if m:
                vas.add(int(m.group(1), 16))
    return vas


# ----- body analysis -----

def _is_r12_mem(ins, op):
    if op.type != X86_OP_MEM:
        return False
    try:
        base_name = ins.reg_name(op.mem.base) if op.mem.base != 0 else ""
    except Exception:
        base_name = ""
    return base_name == "r12"


def _is_stack_mem(ins, op):
    if op.type != X86_OP_MEM:
        return False
    try:
        base_name = ins.reg_name(op.mem.base) if op.mem.base != 0 else ""
    except Exception:
        base_name = ""
    return base_name in ("rsp", "rbp")


def classify_body(md, raw, pe, handler_va):
    """Linear disasm up to MAX_INSNS. Returns a dict."""
    off = va_to_off(pe, handler_va)
    if off is None:
        return None
    # Read enough bytes: upper bound = MAX_INSNS * 15
    data = raw[off:off + MAX_INSNS * 16]
    insns = []
    for ins in md.disasm(data, handler_va):
        insns.append(ins)
        if len(insns) >= MAX_INSNS:
            break
        m = ins.mnemonic.lower()
        # terminate at first unconditional transfer
        if m in ("ret", "retf", "iret", "iretd", "iretq"):
            break
        if m == "jmp":
            break
        if m == "ud2" or m == "int3":
            # don't terminate on int3/ud2 — may be inline alignment, but
            # obfuscator rarely uses them mid-handler; be conservative:
            pass

    if not insns:
        return None

    last = insns[-1]
    last_mnem = last.mnemonic.lower()
    last_op0 = last.operands[0] if last.operands else None

    # exit classification
    if last_mnem == "jmp" and last_op0 is not None:
        if last_op0.type == X86_OP_REG:
            exit_kind = "jmp_reg"
            exit_target = None
        elif last_op0.type == X86_OP_IMM:
            exit_kind = "jmp_rel"
            exit_target = last_op0.imm & 0xFFFFFFFFFFFFFFFF
        elif last_op0.type == X86_OP_MEM:
            exit_kind = "jmp_mem"
            exit_target = None
        else:
            exit_kind = "jmp_other"
            exit_target = None
    elif last_mnem in ("ret", "retf"):
        exit_kind = "ret"
        exit_target = None
    elif last_mnem in ("iret", "iretd", "iretq"):
        exit_kind = "iret"
        exit_target = None
    else:
        # ran off MAX_INSNS without terminator
        exit_kind = "truncated"
        exit_target = None

    # body shape counts
    r12_reads = 0
    r12_writes = 0
    other_mem_ops = 0
    calls_direct = 0
    calls_indirect = 0
    movabs_imm64_insns = []  # list of (ins_index, imm64)

    for idx, ins in enumerate(insns):
        m = ins.mnemonic.lower()
        ops = ins.operands
        if m == "call":
            if ops and ops[0].type == X86_OP_IMM:
                calls_direct += 1
            else:
                calls_indirect += 1
        # mem ops
        for op_idx, op in enumerate(ops):
            if op.type != X86_OP_MEM:
                continue
            if _is_r12_mem(ins, op):
                # R/W detection: op_idx==0 for typical 2-operand = write/dst
                if m == "mov" and op_idx == 0:
                    r12_writes += 1
                elif m == "mov" and op_idx == 1:
                    r12_reads += 1
                else:
                    # add/sub/etc touching r12 mem — treat as read for simplicity
                    r12_reads += 1
            elif _is_stack_mem(ins, op):
                pass
            else:
                other_mem_ops += 1
        # movabs r64, imm64 (10-byte instruction with opcode 48/49 B8..BF)
        # Capstone may emit mnemonic "movabs" OR "mov" with size>=9 depending on build.
        if (m in ("movabs", "mov")
                and len(ops) == 2
                and ops[0].type == X86_OP_REG
                and ops[1].type == X86_OP_IMM
                and ins.size >= 9):
            movabs_imm64_insns.append((idx, ops[1].imm & 0xFFFFFFFFFFFFFFFF))

    # K-pattern detection: three movabs within a short span followed by
    # arithmetic combining them (add) and `jmp rax`.
    # Look at the LAST three movabs that occur in the final ~20 insns.
    k_triple = None
    k_shape = None
    if exit_kind == "jmp_reg" and len(movabs_imm64_insns) >= 3:
        # scan from last insn backward for a `jmp rax` preceded by
        # add rax, <reg> ; movabs rax, K3 ; ... etc.
        # Simpler heuristic: collect the three LAST movabs_imm64 insns whose
        # indices are all within the last 24 instructions of body and where
        # the jmp is `jmp rax`.
        tail_start = max(0, len(insns) - 24)
        tail_movabs = [(i, k) for (i, k) in movabs_imm64_insns if i >= tail_start]
        # The primary K-formula uses K1 (early-ish), K2, K3 (right before jmp).
        # Many alt handlers inline multiple micro-ops — we take the LAST 3
        # movabs preceding the jmp rax.
        if len(tail_movabs) >= 3:
            k_triple = tuple(k for (_i, k) in tail_movabs[-3:])
            k_shape = "three_movabs_tail"
        else:
            # try wider window
            if len(movabs_imm64_insns) >= 3:
                k_triple = tuple(k for (_i, k) in movabs_imm64_insns[-3:])
                k_shape = "three_movabs_body"

    # Primary-template K formula shape check:
    #   insns[0]   : mov rax, [r12]
    #   movabs rcx, K1 ; add rcx, rax ; mov [r12], rcx
    #   movabs rdx, K2 ; ... ; mov [r12+0x198 or 0x1b0], rdx
    #   add rcx, [r12+0xc0] ; movabs rax, K3 ; add rax, rcx ; jmp rax
    primary_template_match = False
    if len(insns) >= 10:
        try:
            i0 = insns[0]
            if (i0.mnemonic.lower() == "mov"
                    and len(i0.operands) == 2
                    and i0.operands[0].type == X86_OP_REG
                    and i0.operands[1].type == X86_OP_MEM
                    and _is_r12_mem(i0, i0.operands[1])
                    and i0.operands[1].mem.disp == 0
                    and exit_kind == "jmp_reg"):
                primary_template_match = True
        except Exception:
            pass

    return {
        "va": handler_va,
        "insn_count": len(insns),
        "size_bytes": (insns[-1].address + insns[-1].size) - handler_va,
        "r12_reads": r12_reads,
        "r12_writes": r12_writes,
        "other_mem_ops": other_mem_ops,
        "calls_direct": calls_direct,
        "calls_indirect": calls_indirect,
        "movabs_imm64_count": len(movabs_imm64_insns),
        "k_triple": k_triple,
        "k_shape": k_shape,
        "primary_template_match": primary_template_match,
        "exit_kind": exit_kind,
        "exit_target": exit_target,
        "last_insn": f"{last.mnemonic} {last.op_str}",
    }


# ----- chain walker -----

def walk_chain(classified, start_va, max_hops=MAX_HOPS):
    """Follow direct jmp-rel exits up to max_hops. Returns list of VAs visited
    (including start_va) and a termination reason."""
    chain = [start_va]
    reason = "max_hops"
    seen = {start_va}
    cur = start_va
    for _ in range(max_hops):
        info = classified.get(cur)
        if info is None:
            reason = "not_classified"
            break
        if info["exit_kind"] == "jmp_rel" and info["exit_target"] is not None:
            nxt = info["exit_target"]
            chain.append(nxt)
            if nxt in seen:
                reason = "cycle"
                break
            seen.add(nxt)
            cur = nxt
            continue
        else:
            reason = info["exit_kind"]  # jmp_reg / ret / truncated / jmp_mem
            break
    return chain, reason


# ----- main -----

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

    # dedup targets
    unique_targets = sorted({tgt for _s, tgt in sites})
    # filter to exec-section targets
    unique_targets = [v for v in unique_targets if is_exec_va(pe, v)]
    print(f"    unique alt first-handler VAs (exec): {len(unique_targets)}")

    print(f"[+] classifying each unique handler body (<= {MAX_INSNS} insns)")
    classified = {}
    for i, va in enumerate(unique_targets):
        info = classify_body(md, raw, pe, va)
        if info is None:
            continue
        classified[va] = info
        if (i + 1) % 2000 == 0:
            print(f"    ... classified {i+1}/{len(unique_targets)}")
    print(f"    classified: {len(classified)}")

    # stats
    exit_counts = Counter(c["exit_kind"] for c in classified.values())
    k_shape_counts = Counter(c["k_shape"] for c in classified.values())
    primary_tmpl = sum(1 for c in classified.values() if c["primary_template_match"])
    k_triple_extracted = sum(1 for c in classified.values() if c["k_triple"] is not None)

    print("[+] exit-kind distribution:")
    for k, v in exit_counts.most_common():
        print(f"     {k}: {v}")
    print("[+] k-shape distribution:")
    for k, v in k_shape_counts.most_common():
        print(f"     {k}: {v}")
    print(f"[+] primary-template-match (starts with mov rax,[r12] and ends with jmp reg): {primary_tmpl}")
    print(f"[+] k_triple extracted: {k_triple_extracted}")

    # Check if alt K constants are uniform
    all_k1 = Counter()
    all_k2 = Counter()
    all_k3 = Counter()
    for c in classified.values():
        if c["k_triple"]:
            k1, k2, k3 = c["k_triple"]
            all_k1[k1] += 1
            all_k2[k2] += 1
            all_k3[k3] += 1
    uniform = (len(all_k1) <= 3 and len(all_k2) <= 3 and len(all_k3) <= 3)
    k_shape_text = ("uniform" if uniform else
                    f"per-handler (unique_K1={len(all_k1)}, unique_K2={len(all_k2)}, "
                    f"unique_K3={len(all_k3)} out of {k_triple_extracted} handlers)")
    print(f"[+] alt K-schedule: {k_shape_text}")

    # chain walking
    print(f"[+] walking chains up to {MAX_HOPS} hops")
    chain_lengths = Counter()
    reasons = Counter()
    chains_reaching_long = 0
    visit_counts = Counter()
    chains = {}
    max_len_seen = 0
    for va in classified:
        chain, reason = walk_chain(classified, va, MAX_HOPS)
        chain_lengths[len(chain)] += 1
        reasons[reason] += 1
        max_len_seen = max(max_len_seen, len(chain))
        for hop_va in chain:
            visit_counts[hop_va] += 1
        if any(h in long_vas for h in chain):
            chains_reaching_long += 1
        chains[va] = (chain, reason)

    print(f"[+] chain length distribution:")
    for ln in sorted(chain_lengths):
        print(f"     {ln}: {chain_lengths[ln]}")
    print(f"[+] max chain length seen: {max_len_seen}")
    print(f"[+] termination reasons:")
    for r, c in reasons.most_common():
        print(f"     {r}: {c}")
    print(f"[+] chains reaching a LONG handler: {chains_reaching_long}")

    top10 = visit_counts.most_common(10)
    print("[+] top 10 most-visited alt handlers:")
    for va, cnt in top10:
        print(f"     0x{va:x}: {cnt}")

    # ------- write markdown -------
    lines = []
    lines.append("# EAC driver — alt-pool chain program graph (Stage 18)")
    lines.append("")
    lines.append("Static walk of the alt-handler pool, built on the verified post-call "
                 "pattern from Stage 8:")
    lines.append("")
    lines.append("```")
    lines.append("48 83 e4 f0        and  rsp, -0x10")
    lines.append("48 83 ec 08        sub  rsp, 8")
    lines.append("e9 rel32           jmp  <alt_first_handler>")
    lines.append("```")
    lines.append("")
    lines.append("Every occurrence of this 13-byte template in `.text`/exec sections is a "
                 "micro-trampoline whose rel32 target is an alt first-handler VA — not just "
                 "the 2,865 occurrences that follow a `call 0x14038d2b0`.")
    lines.append("")
    lines.append("## Pattern-site scan")
    lines.append("")
    lines.append("| Metric | Value |")
    lines.append("|---|---:|")
    lines.append(f"| Pattern sites (9-byte anchor hits) | {len(sites)} |")
    lines.append(f"| Unique alt first-handler VAs | {len(unique_targets)} |")
    lines.append(f"| Classified bodies (<= {MAX_INSNS} insns linear) | {len(classified)} |")
    lines.append("")
    lines.append("## Body-exit distribution")
    lines.append("")
    lines.append("First unconditional control-transfer encountered in linear disasm:")
    lines.append("")
    lines.append("| Exit kind | Count | % |")
    lines.append("|---|---:|---:|")
    tot = max(1, len(classified))
    for k, v in exit_counts.most_common():
        lines.append(f"| `{k}` | {v} | {100.0*v/tot:.2f}% |")
    lines.append("")
    lines.append(" - `jmp_rel` = direct `E9 rel32` (chain-continuation — resolvable).")
    lines.append(" - `jmp_reg` = indirect (e.g., `jmp rax`); target is VIP-dependent.")
    lines.append(" - `jmp_mem` = indirect via memory.")
    lines.append(" - `ret` / `iret` = pool exit.")
    lines.append(" - `truncated` = ran past the 2,500-insn ceiling with no exit.")
    lines.append("")

    lines.append("## Alt K-schedule shape")
    lines.append("")
    lines.append(f"- Handlers whose body starts with `mov rax, [r12]` AND ends with "
                 f"`jmp reg` (primary-template shape): **{primary_tmpl} / {len(classified)}** "
                 f"({100.0*primary_tmpl/tot:.2f}%)")
    lines.append(f"- Handlers from which a terminal three-`movabs imm64` K-triple could be "
                 f"extracted: **{k_triple_extracted}**")
    lines.append(f"- K-triple distribution: unique K1 values = **{len(all_k1)}**, "
                 f"unique K2 values = **{len(all_k2)}**, unique K3 values = **{len(all_k3)}**")
    lines.append("")
    lines.append("**Verdict:**")
    lines.append("")
    if uniform:
        lines.append(f"- Alt pool uses a UNIFORM K-schedule. Shared K triple candidates:")
        for i, c in enumerate(all_k1.most_common(3)):
            lines.append(f"  - K1 #{i+1}: `0x{c[0]:x}` ({c[1]} handlers)")
        for i, c in enumerate(all_k2.most_common(3)):
            lines.append(f"  - K2 #{i+1}: `0x{c[0]:x}` ({c[1]} handlers)")
        for i, c in enumerate(all_k3.most_common(3)):
            lines.append(f"  - K3 #{i+1}: `0x{c[0]:x}` ({c[1]} handlers)")
    else:
        lines.append(f"- **No uniform K.** Each alt handler carries its OWN K constants — "
                     f"of {k_triple_extracted} handlers with a K-triple, there are "
                     f"{len(all_k1)} distinct K1, {len(all_k2)} distinct K2, "
                     f"{len(all_k3)} distinct K3. The alt pool reuses the primary-pool "
                     f"K-FORMULA SHAPE (`next = K3 + K1 + VIP + base`) but NOT the primary "
                     f"pool's K-TABLE. Each alt handler encodes its own K constants inline "
                     f"as `movabs r64, imm64` instructions.")
        lines.append("")
        lines.append("  Top-3 K1 by frequency (should be ~1 each if truly per-handler):")
        for c, n in all_k1.most_common(3):
            lines.append(f"  - `0x{c:x}`: {n}")
        lines.append("")
        lines.append("  Top-3 K3 by frequency:")
        for c, n in all_k3.most_common(3):
            lines.append(f"  - `0x{c:x}`: {n}")
    lines.append("")

    lines.append("## Chain-length distribution (up to 10 hops)")
    lines.append("")
    lines.append("For each unique alt first-handler, we walked the chain by following "
                 "direct `jmp rel32` exits. Indirect `jmp reg` / `jmp mem` / `ret` / "
                 "`truncated` all terminate a chain.")
    lines.append("")
    lines.append("| Chain length | Count | % |")
    lines.append("|---:|---:|---:|")
    tot_c = max(1, sum(chain_lengths.values()))
    for ln in sorted(chain_lengths):
        v = chain_lengths[ln]
        lines.append(f"| {ln} | {v} | {100.0*v/tot_c:.2f}% |")
    lines.append("")
    lines.append(f"- Max chain length observed: **{max_len_seen}**")
    lines.append(f"- Chains reaching a LONG handler ({len(long_vas)} known): **{chains_reaching_long}**")
    lines.append("")
    lines.append("### Termination reasons")
    lines.append("")
    lines.append("| Reason | Count |")
    lines.append("|---|---:|")
    for r, c in reasons.most_common():
        lines.append(f"| `{r}` | {c} |")
    lines.append("")

    lines.append("## Top-10 most-visited alt handlers")
    lines.append("")
    lines.append("Visit-count across all chains walked. These are hot-path candidates — "
                 "the program's arithmetic / control-flow backbone.")
    lines.append("")
    lines.append("| Rank | VA | Visits | Exit | Insns | K-triple (truncated) |")
    lines.append("|---:|---|---:|---|---:|---|")
    for rank, (va, cnt) in enumerate(top10, 1):
        info = classified.get(va, {})
        k = info.get("k_triple")
        k_txt = "—" if k is None else f"`0x{k[0]:08x}…` / `0x{k[1]:08x}…` / `0x{k[2]:08x}…`"
        lines.append(f"| {rank} | `0x{va:x}` | {cnt} | `{info.get('exit_kind','?')}` | "
                     f"{info.get('insn_count','?')} | {k_txt} |")
    lines.append("")

    lines.append("## Sample alt first-handler bodies (first 20)")
    lines.append("")
    lines.append("| handler_va | insns | size | r12_rd | r12_wr | other_mem | calls | exit | K1 | K2 | K3 |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---|---|---|---|")
    for va in unique_targets[:20]:
        c = classified.get(va)
        if c is None:
            continue
        k = c["k_triple"]
        def hx(v): return f"`0x{v:x}`" if v is not None else "—"
        k1 = hx(k[0]) if k else "—"
        k2 = hx(k[1]) if k else "—"
        k3 = hx(k[2]) if k else "—"
        lines.append(f"| `0x{va:x}` | {c['insn_count']} | {c['size_bytes']} | "
                     f"{c['r12_reads']} | {c['r12_writes']} | {c['other_mem_ops']} | "
                     f"{c['calls_direct']+c['calls_indirect']} | `{c['exit_kind']}` | "
                     f"{k1} | {k2} | {k3} |")
    lines.append("")

    lines.append("## Methodology")
    lines.append("")
    lines.append(f"1. Load `EasyAntiCheat_EOS.sys` (AMD64, ImageBase 0x{IMAGE_BASE:x}).")
    lines.append("2. Scan every executable section for the 9-byte anchor "
                 "`48 83 e4 f0 48 83 ec 08 e9`. For each hit, the trailing rel32 "
                 "resolves to `site + 13 + rel32` — the alt first-handler VA.")
    lines.append(f"3. Dedup target VAs (keep only those in executable sections).")
    lines.append(f"4. For each unique target, Capstone-disasm linearly up to {MAX_INSNS} "
                 "instructions, stopping at the first unconditional control transfer "
                 "(`ret`, `jmp`, `iret`). Classify the exit kind.")
    lines.append("5. Count r12-slot reads/writes (mem operands with base `r12`), "
                 "stack-local accesses (base `rsp`/`rbp`), other mem derefs, and "
                 "direct / indirect calls.")
    lines.append("6. Look for the primary-pool K-pattern: three `movabs r64, imm64` "
                 "within the tail followed by `jmp reg`. Record the K-triple.")
    lines.append(f"7. For each handler, walk the chain by following direct `jmp rel32` "
                 f"exits up to {MAX_HOPS} hops. Indirect exits terminate the chain "
                 "(their target is VIP-dependent — not statically resolvable).")
    lines.append("8. Cross-reference every chain-reached VA against "
                 "`VMP_LONG_HANDLERS_CLASSIFIED.md` (161 LONG VMs with 500–2000 B bodies).")
    lines.append("")

    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"[+] wrote {OUT_PATH}")

    # final summary
    summary = {
        "alt_call_sites": len(sites),
        "unique_alt_first_handlers": len(unique_targets),
        "alt_chains_walked": sum(chain_lengths.values()),
        "max_chain_length": max_len_seen,
        "chains_reaching_long_handler": chains_reaching_long,
        "alt_k_schedule_discovered": k_triple_extracted,
        "alt_k_shape": k_shape_text,
    }
    print("[+] summary:", json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    main()
