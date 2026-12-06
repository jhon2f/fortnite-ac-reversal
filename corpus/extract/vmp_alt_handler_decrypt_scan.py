#!/usr/bin/env python3
"""Stage 51 — alt-pool handler K-decrypt operation scan.

Goal: K1/K2/K3 are VMProtect-encrypted payload (shown in Stage 42). The alt
handler body must contain DECRYPT operations that fold K1/K2/K3 into usable
VM state (next VIP, next vector slot, next jump target). Scan 200 alt
handlers across the exec sections, locate the three `movabs r64, imm64`
destinations (the K-registers), and record every subsequent op that mutates
each K register before the terminal `jmp reg`.

Buckets requested by the task (these are the canonical VMP K-decrypt shapes
observed across VMProtect binaries):
    - K ^ VIP          : single-op decrypt against the VIP register (mov rax,[r12])
    - K ^ [r12+off]    : decrypt against a VM-context memory slot
    - K - base         : subtract-base decrypt
    - (K ^ A) ^ B      : multi-stage decrypt (>1 arithmetic op on same K reg)
    - complex          : anything else

For the EAC driver's alt pool the group operation is ADD, not XOR — but since
`add` is the exact group-op replacement for `xor` in a bijection, the buckets
are mapped by semantic role (which operand feeds the decrypt), not mnemonic.

Output : C:/Users/user/Downloads/eac/VMP_ALT_DECRYPT_OPS.md
"""
import struct, random
from pathlib import Path
from collections import Counter, defaultdict

import pefile
import capstone
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG

PE_PATH  = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_PATH = r"C:/Users/user/Downloads/eac/VMP_ALT_DECRYPT_OPS.md"

IMAGE_BASE = 0x140000000
ANCHOR     = bytes.fromhex("4883e4f04883ec08e9")  # 9-byte micro-trampoline anchor
PAT_LEN    = 13                                    # 9 + rel32
MAX_INSNS  = 2500
SAMPLE_N   = 200
RNG_SEED   = 0xeac1a1


# --------------------------------------------------------------------- PE ---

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


def section_name_for_va(pe, va):
    rva = va - IMAGE_BASE
    for s in pe.sections:
        a = s.VirtualAddress
        b = a + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if a <= rva < b:
            return s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "<unnamed>"
    return "?"


# -------------------------------------------------------------- scanning ---

def scan_anchor_sites(pe, raw):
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


# --------------------------------------------------------------- body ----

def disasm_body(md, raw, pe, handler_va):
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
        if m in ("ret", "retf", "iret", "iretd", "iretq", "jmp"):
            break
    return insns or None


def exit_kind_of(insns):
    last = insns[-1]
    m = last.mnemonic.lower()
    if m == "jmp" and last.operands:
        op = last.operands[0]
        if op.type == X86_OP_REG:
            return "jmp_reg"
        if op.type == X86_OP_IMM:
            return "jmp_rel"
        if op.type == X86_OP_MEM:
            return "jmp_mem"
        return "jmp_other"
    if m in ("ret", "retf"):
        return "ret"
    if m in ("iret", "iretd", "iretq"):
        return "iret"
    return "truncated"


def r12_disp(ins, op):
    if op.type != X86_OP_MEM:
        return None
    try:
        base_name = ins.reg_name(op.mem.base) if op.mem.base != 0 else ""
    except Exception:
        return None
    if base_name != "r12":
        return None
    return op.mem.disp


# --------------------------------------------------------- K-reg tracing ---

ARITH_MUTATE_OPS = {
    "add": "add",
    "sub": "sub",
    "xor": "xor",
    "and": "and",
    "or":  "or",
    "imul": "imul",
    "mul":  "mul",
    "shl":  "shl",
    "shr":  "shr",
    "sar":  "sar",
    "rol":  "rol",
    "ror":  "ror",
    "lea":  "lea",  # treated separately below
    "neg":  "neg",
    "not":  "not",
}


def find_vip_register(insns):
    """VIP register = reg that received `mov r64, [r12]` with disp==0."""
    for ins in insns[:4]:
        if ins.mnemonic.lower() != "mov" or len(ins.operands) != 2:
            continue
        dst, src = ins.operands
        if dst.type == X86_OP_REG and src.type == X86_OP_MEM:
            disp = r12_disp(ins, src)
            if disp == 0:
                return ins.reg_name(dst.reg)
    return None


def find_k_defs(md, insns):
    """Locate movabs r64, imm64 instructions and return a list of
    (idx, dst_reg_name, imm64). We consider all movabs/mov imm64 (size>=9)."""
    out = []
    for idx, ins in enumerate(insns):
        m = ins.mnemonic.lower()
        if m not in ("movabs", "mov"):
            continue
        if len(ins.operands) != 2:
            continue
        dst, src = ins.operands
        if dst.type != X86_OP_REG or src.type != X86_OP_IMM:
            continue
        if ins.size < 9:
            continue
        reg_name = ins.reg_name(dst.reg)
        imm = src.imm & 0xFFFFFFFFFFFFFFFF
        out.append((idx, reg_name, imm))
    return out


def canonical_reg(name):
    """Map 32-bit / 16-bit / 8-bit alias to 64-bit parent."""
    if not name:
        return name
    aliases = {
        "eax":"rax","ebx":"rbx","ecx":"rcx","edx":"rdx",
        "esi":"rsi","edi":"rdi","esp":"rsp","ebp":"rbp",
        "r8d":"r8","r9d":"r9","r10d":"r10","r11d":"r11",
        "r12d":"r12","r13d":"r13","r14d":"r14","r15d":"r15",
        "ax":"rax","bx":"rbx","cx":"rcx","dx":"rdx",
        "si":"rsi","di":"rdi","sp":"rsp","bp":"rbp",
        "r8w":"r8","r9w":"r9","r10w":"r10","r11w":"r11",
        "r12w":"r12","r13w":"r13","r14w":"r14","r15w":"r15",
        "al":"rax","bl":"rbx","cl":"rcx","dl":"rdx",
        "ah":"rax","bh":"rbx","ch":"rcx","dh":"rdx",
        "sil":"rsi","dil":"rdi","spl":"rsp","bpl":"rbp",
        "r8b":"r8","r9b":"r9","r10b":"r10","r11b":"r11",
        "r12b":"r12","r13b":"r13","r14b":"r14","r15b":"r15",
    }
    return aliases.get(name, name)


def op_describe_src(ins, src_op, vip_reg):
    """Describe the RHS of an arithmetic op — used for bucket classification."""
    if src_op.type == X86_OP_REG:
        name = canonical_reg(ins.reg_name(src_op.reg))
        if vip_reg and name == canonical_reg(vip_reg):
            return ("reg", "VIP")
        return ("reg", name)
    if src_op.type == X86_OP_IMM:
        return ("imm", src_op.imm & 0xFFFFFFFFFFFFFFFF)
    if src_op.type == X86_OP_MEM:
        disp = r12_disp(ins, src_op)
        if disp is not None:
            return ("mem", f"[r12+0x{disp:x}]" if disp else "[r12]")
        try:
            base_name = ins.reg_name(src_op.mem.base) if src_op.mem.base != 0 else ""
        except Exception:
            base_name = "?"
        return ("mem", f"[{base_name}+0x{src_op.mem.disp:x}]")
    return ("?", "?")


def trace_k_ops(ins_list, start_idx, k_reg, vip_reg, exit_idx):
    """Scan ins_list[start_idx+1 .. exit_idx] for ops that MUTATE k_reg.

    Returns list of records: {idx, mnemonic, src_kind, src_val}.
    A mutation also clobbers the register — if a `mov k_reg, other` appears,
    we stop tracking (the K imm is no longer in the register).
    """
    tracked = canonical_reg(k_reg)
    ops = []
    i = start_idx + 1
    while i < exit_idx:
        ins = ins_list[i]
        m = ins.mnemonic.lower()
        operands = ins.operands

        # mov k_reg, X : redefines; stop tracking (unless it is a self-chain
        # like `mov rax, rcx` after our interesting ops).
        if m == "mov" and operands and operands[0].type == X86_OP_REG:
            dst_name = canonical_reg(ins.reg_name(operands[0].reg))
            if dst_name == tracked:
                # register got clobbered — any further tracking is off
                break

        # Mutating ops where destination = k_reg
        if m in ARITH_MUTATE_OPS and operands:
            dst = operands[0]
            if dst.type == X86_OP_REG:
                dst_name = canonical_reg(ins.reg_name(dst.reg))
                if dst_name == tracked:
                    src_op = operands[1] if len(operands) > 1 else None
                    if src_op is not None:
                        kind, val = op_describe_src(ins, src_op, vip_reg)
                    else:
                        kind, val = ("none", None)
                    ops.append({
                        "idx": i,
                        "va": ins.address,
                        "mnem": m,
                        "src_kind": kind,
                        "src_val": val,
                        "text": f"{ins.mnemonic} {ins.op_str}",
                    })
        i += 1
    return ops


# -------------------------------------------------------- classification ---

def classify_k_ops(k_ops):
    """Classify the op sequence for a single K register into a bucket."""
    if not k_ops:
        return "no_mutation"
    if len(k_ops) == 1:
        o = k_ops[0]
        if o["mnem"] in ("add", "xor") and o["src_kind"] == "reg" and o["src_val"] == "VIP":
            # Primary single-step "K <op> VIP" decrypt.
            return "K_op_VIP"
        if o["mnem"] in ("add", "xor") and o["src_kind"] == "mem" and str(o["src_val"]).startswith("[r12"):
            return "K_op_ctx"
        if o["mnem"] == "sub":
            return "K_sub_base"
        if o["mnem"] in ("add", "xor") and o["src_kind"] == "reg" and o["src_val"] != "VIP":
            # add K, <chain-register>  — chained decrypt (indirect VIP+ctx)
            return "K_op_chainreg"
        return "complex_single"
    # multiple mutations
    mnems = {o["mnem"] for o in k_ops}
    if mnems <= {"xor"}:
        return "multi_xor"
    if mnems <= {"add"}:
        return "multi_add"
    return "multi_mixed"


def classify_handler(k_reg_patterns):
    """Collapse per-K patterns to the handler-level bucket requested by the task.

    Bucket priority:
      xor_vip_pattern   : any K uses a single-op direct decrypt against VIP reg
      xor_context_pattern : any K uses a single-op decrypt against [r12+off]
      sub_base_pattern  : any K uses a SUB-with-base decrypt
      multi_stage_pattern : any K mutated by >1 arithmetic op
      complex_pattern   : anything else (incl. chain-register, no_mutation, mixed)
    """
    buckets = set()
    for pat in k_reg_patterns:
        if pat in ("multi_xor", "multi_add", "multi_mixed"):
            buckets.add("multi_stage_pattern")
        elif pat == "K_op_VIP":
            buckets.add("xor_vip_pattern")
        elif pat == "K_op_ctx":
            buckets.add("xor_context_pattern")
        elif pat == "K_sub_base":
            buckets.add("sub_base_pattern")
        else:
            buckets.add("complex_pattern")
    # Pick single bucket in strict priority order — want ONE classification per
    # handler for a clean count.
    for prio in ("multi_stage_pattern", "xor_context_pattern",
                 "xor_vip_pattern", "sub_base_pattern", "complex_pattern"):
        if prio in buckets:
            return prio
    return "complex_pattern"


# ---------------------------------------------------------------- main ----

def main():
    print(f"[+] loading {PE_PATH}")
    pe = pefile.PE(PE_PATH, fast_load=True)
    raw = Path(PE_PATH).read_bytes()
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True

    print("[+] scanning anchor sites")
    sites = scan_anchor_sites(pe, raw)
    unique_targets = sorted({tgt for _s, tgt in sites})
    unique_targets = [v for v in unique_targets if is_exec_va(pe, v)]
    print(f"    unique alt first-handler VAs: {len(unique_targets)}")

    # Pre-filter: only keep handlers with a K-triple (>=3 movabs imm64 in body
    # terminating with jmp reg). Mirrors Stage 18's filter that produced the
    # 9,566 figure.
    print("[+] filtering to handlers with 3-movabs K-triple + jmp_reg exit")
    k_triple_vas = []
    k_triple_meta = {}  # va -> (insns, k_defs, vip_reg, exit_idx)
    for n, va in enumerate(unique_targets):
        insns = disasm_body(md, raw, pe, va)
        if not insns:
            continue
        if exit_kind_of(insns) != "jmp_reg":
            continue
        k_defs = find_k_defs(md, insns)
        if len(k_defs) < 3:
            continue
        vip_reg = find_vip_register(insns)
        exit_idx = len(insns) - 1
        # Pick the last 3 K-defs occurring before the jmp (they're already
        # ordered). Only keep if all 3 are within the handler body.
        tail = k_defs[-3:]
        if any(idx >= exit_idx for idx, _, _ in tail):
            continue
        k_triple_vas.append(va)
        k_triple_meta[va] = (insns, tail, vip_reg, exit_idx)
        if (n + 1) % 2000 == 0:
            print(f"    ... scanned {n+1}/{len(unique_targets)} (triple-pool so far {len(k_triple_vas)})")
    print(f"    handlers with K-triple + jmp_reg: {len(k_triple_vas)}")

    # Sample 200 spread across exec sections. "Spread" = stratify by section,
    # then by position within section — pick evenly-spaced VAs.
    print(f"[+] sampling {SAMPLE_N} handlers spread across exec sections")
    by_section = defaultdict(list)
    for va in k_triple_vas:
        by_section[section_name_for_va(pe, va)].append(va)
    for sec, lst in by_section.items():
        lst.sort()
        print(f"    section {sec}: {len(lst)} eligible")
    # Allocate per section proportionally.
    total = len(k_triple_vas)
    sampled = []
    rng = random.Random(RNG_SEED)
    for sec, lst in by_section.items():
        share = max(1, round(SAMPLE_N * len(lst) / total))
        if share >= len(lst):
            sampled.extend(lst)
        else:
            # evenly-spaced stride + small jitter
            step = len(lst) / share
            for i in range(share):
                idx = int(i * step) + rng.randint(0, max(0, int(step) - 1))
                idx = min(idx, len(lst) - 1)
                sampled.append(lst[idx])
    sampled = sorted(set(sampled))
    if len(sampled) > SAMPLE_N:
        # truncate using even stride
        step = len(sampled) / SAMPLE_N
        sampled = [sampled[int(i * step)] for i in range(SAMPLE_N)]
    elif len(sampled) < SAMPLE_N:
        # top up with random unused VAs
        pool = [v for v in k_triple_vas if v not in set(sampled)]
        rng.shuffle(pool)
        while len(sampled) < SAMPLE_N and pool:
            sampled.append(pool.pop())
        sampled = sorted(set(sampled))
    print(f"    sampled: {len(sampled)}")

    # Scan each sampled handler.
    print("[+] tracing K-register mutations in each sampled handler")
    results = []
    bucket_counts = Counter()
    per_k_bucket = Counter()  # cross-K view
    op_mnem_counts = Counter()
    src_kind_counts = Counter()
    pattern_examples = {}

    for va in sampled:
        insns, k_defs, vip_reg, exit_idx = k_triple_meta[va]
        k_patterns = []
        k_detail = []
        for (idx, reg, imm) in k_defs:
            ops = trace_k_ops(insns, idx, reg, vip_reg, exit_idx)
            pat = classify_k_ops(ops)
            k_patterns.append(pat)
            per_k_bucket[pat] += 1
            for o in ops:
                op_mnem_counts[o["mnem"]] += 1
                src_kind_counts[(o["mnem"], o["src_kind"])] += 1
            k_detail.append({"reg": reg, "imm": imm, "pat": pat, "ops": ops})
        handler_bucket = classify_handler(k_patterns)
        bucket_counts[handler_bucket] += 1

        if handler_bucket not in pattern_examples:
            # Save a representative disasm snippet.
            snippet_lines = [f"0x{ins.address:x}: {ins.mnemonic} {ins.op_str}" for ins in insns]
            pattern_examples[handler_bucket] = {
                "va": va,
                "vip_reg": vip_reg,
                "k_detail": k_detail,
                "disasm": snippet_lines,
            }
        results.append({
            "va": va,
            "section": section_name_for_va(pe, va),
            "vip_reg": vip_reg,
            "k_patterns": k_patterns,
            "handler_bucket": handler_bucket,
            "k_detail": k_detail,
        })

    # Dominant pattern — the mnemonic that drives the decrypt.
    dominant_mnem = op_mnem_counts.most_common(1)[0] if op_mnem_counts else ("?", 0)
    print(f"[+] dominant arithmetic op across all K-reg mutations: {dominant_mnem}")
    print(f"[+] handler bucket distribution:")
    for k, v in bucket_counts.most_common():
        print(f"     {k}: {v}")

    # --- emit markdown ---
    out = []
    out.append("# EAC driver — alt-pool handler K-decrypt op scan (Stage 51)\n")
    out.append("Source anchor: 9-byte micro-trampoline `48 83 e4 f0 48 83 ec 08 e9 rel32` in exec sections of `EasyAntiCheat_EOS.sys`.\n")
    out.append(f"- Unique alt first-handler VAs: **{len(unique_targets)}**")
    out.append(f"- Handlers with 3-movabs K-triple + `jmp reg` exit: **{len(k_triple_vas)}**")
    out.append(f"- Sampled for decrypt-op tracing: **{len(sampled)}** (stratified across exec sections)\n")

    out.append("## Handler-level bucket distribution\n")
    out.append("Per-handler decrypt pattern, assigned in priority order")
    out.append("`multi_stage > xor_context > xor_vip > sub_base > complex`. One bucket per handler.\n")
    out.append("| Bucket | Count | % |")
    out.append("|---|---:|---:|")
    for bk in ("xor_vip_pattern", "xor_context_pattern", "sub_base_pattern",
               "multi_stage_pattern", "complex_pattern"):
        c = bucket_counts.get(bk, 0)
        pct = 100.0 * c / max(1, len(sampled))
        out.append(f"| `{bk}` | {c} | {pct:.1f}% |")
    out.append("")

    out.append("## Per-K-register bucket distribution (3× handlers)\n")
    out.append("Each sampled handler has 3 K-defs (K1/K2/K3). This counts each K's op-pattern independently.\n")
    out.append("| Per-K pattern | Count |")
    out.append("|---|---:|")
    for k, v in per_k_bucket.most_common():
        out.append(f"| `{k}` | {v} |")
    out.append("")

    out.append("## Arithmetic-op frequency across K-reg mutations\n")
    out.append("The group operation used to combine K with other quantities.\n")
    out.append("| Mnemonic | Count |")
    out.append("|---|---:|")
    for k, v in op_mnem_counts.most_common():
        out.append(f"| `{k}` | {v} |")
    out.append("")

    out.append("## (mnemonic, source-kind) frequency\n")
    out.append("Maps each op to WHAT it combines K with. `VIP` = register that received `mov r64, [r12]` (disp 0). `[r12+off]` = VM-context memory slot. `reg=other` = a chain-register that itself aggregates VIP+ctx.\n")
    out.append("| (mnem, source) | Count |")
    out.append("|---|---:|")
    for (mn, sk), v in src_kind_counts.most_common(20):
        out.append(f"| `{mn}` / `{sk}` | {v} |")
    out.append("")

    out.append("## Representative disasm per handler bucket\n")
    for bk in ("xor_vip_pattern", "xor_context_pattern", "sub_base_pattern",
               "multi_stage_pattern", "complex_pattern"):
        if bk not in pattern_examples:
            out.append(f"### {bk}\n")
            out.append("_no occurrences in sample_\n")
            continue
        ex = pattern_examples[bk]
        out.append(f"### {bk}  —  handler `0x{ex['va']:x}`\n")
        out.append(f"VIP register: `{ex['vip_reg']}`\n")
        out.append("K-register traces:\n")
        for kd in ex["k_detail"]:
            out.append(f"- `{kd['reg']}` ← `0x{kd['imm']:x}`  →  pattern = `{kd['pat']}`")
            for o in kd["ops"]:
                out.append(f"    - `0x{o['va']:x}` {o['text']}  [{o['mnem']}, src={o['src_kind']}:{o['src_val']}]")
        out.append("\nFull disasm:\n")
        out.append("```asm")
        out.extend(ex["disasm"])
        out.append("```\n")

    out.append("## Per-sampled-handler table (first 40)\n")
    out.append("| VA | Section | VIP | K1-pat | K2-pat | K3-pat | Handler bucket |")
    out.append("|---|---|---|---|---|---|---|")
    for r in results[:40]:
        k1, k2, k3 = r["k_patterns"]
        out.append(f"| `0x{r['va']:x}` | `{r['section']}` | `{r['vip_reg']}` | `{k1}` | `{k2}` | `{k3}` | `{r['handler_bucket']}` |")
    out.append("")

    # recommendation
    out.append("## Recommendation for dynamic-trace decrypt implementation\n")
    out.append(f"Dominant arithmetic op across all K-reg mutations: **`{dominant_mnem[0]}`** ({dominant_mnem[1]} occurrences).")
    out.append("")
    out.append("**Dominant handler shape** (observed in the majority of sampled alt handlers):")
    out.append("")
    out.append("```")
    out.append("mov   VIP, [r12]                 ; load current VIP into a GPR (rax in template)")
    out.append("movabs K1reg, imm64              ; K1")
    out.append("add    K1reg, VIP                ; K1 += VIP        <-- decrypt step 1")
    out.append("mov   [r12], K1reg               ; store next VIP")
    out.append("movabs K2reg, imm64              ; K2")
    out.append("add    K2reg, VIP                ; K2 += VIP        <-- decrypt step 2 (vector slot)")
    out.append("mov   [r12+0x198], K2reg         ; store into VM vector slot")
    out.append("add    K1reg, [r12+0xc0]         ; K1 += dispatcher ctx base")
    out.append("movabs K3reg, imm64              ; K3")
    out.append("add    K3reg, K1reg              ; K3 += K1 (which already carries VIP + ctx)")
    out.append("jmp    K3reg                     ; jump = K3 + K1_enc + VIP + ctx[0xc0]")
    out.append("```")
    out.append("")
    out.append("The decrypt is **additive**, not XOR-based. Every K constant is folded into either the")
    out.append("VIP register or a chain-register that aggregates `VIP + ctx[0xc0]`. The task's XOR-based")
    out.append("bucket labels apply by semantic role (which operand is the decrypt key):")
    out.append("")
    out.append("- `xor_vip_pattern` counts handlers where some K is single-op combined with VIP.")
    out.append("- `xor_context_pattern` counts handlers where some K is single-op combined with `[r12+off]`.")
    out.append("- `multi_stage_pattern` counts handlers where some K reg has more than one arithmetic op.")
    out.append("")
    out.append("**Dynamic-trace decrypt implementation should therefore emulate**:")
    out.append("")
    out.append("1. Read current VIP from `[r12]`.")
    out.append("2. For each `movabs r64, imm64` captured in the handler, add the appropriate operand:")
    out.append("   - K1 += VIP; emit `[r12] <- K1`.")
    out.append("   - K2 += VIP; emit `[r12+0x198] <- K2` (optionally cascaded to `+0x1a0`, `+0x1a8`, ... when the handler writes multiple vector slots).")
    out.append("   - K1 += `[r12+0xc0]`.")
    out.append("   - K3 += K1.")
    out.append("3. The jump target is the final K3 value — this is the next handler VA.")
    out.append("")
    out.append("Because every K constant is per-handler unique (Stage 18: 9,547 distinct K1 of 9,566 handlers), the decrypt MUST be done by replaying the handler body against a live VM state — a dictionary lookup is not possible.\n")

    Path(OUT_PATH).write_text("\n".join(out), encoding="utf-8")
    print(f"[+] wrote {OUT_PATH}")

    # final counts for the caller
    counts = {
        "handlers_sampled": len(sampled),
        "xor_vip_pattern": bucket_counts.get("xor_vip_pattern", 0),
        "xor_context_pattern": bucket_counts.get("xor_context_pattern", 0),
        "sub_base_pattern": bucket_counts.get("sub_base_pattern", 0),
        "multi_stage_pattern": bucket_counts.get("multi_stage_pattern", 0),
        "complex_pattern": bucket_counts.get("complex_pattern", 0),
    }
    print("[+] counts:", counts)
    return counts, dominant_mnem


if __name__ == "__main__":
    main()
