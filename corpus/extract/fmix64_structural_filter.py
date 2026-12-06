"""
fmix64_structural_filter.py

Structural dataflow filter over the 1,176 MurmurHash3 fmix64 M1 byte-sites
(0xff51afd7ed558ccd) in EasyAntiCheat_EOS.sys.

Algorithm
---------
Each M1 byte-site VA points two bytes into a 10-byte REX.W + B8+reg movabs
that loads the M1 constant into some register REG_M1.  The actual mix is the
following `imul REG_IN, REG_M1` (or variants), where REG_IN holds the
fmix64 input `h` at that moment.

We walk BACKWARD from the imul to find the latest write to REG_IN.  Only
sites whose REG_IN was last written by a `movabs REG_IN, imm64` --- with no
XOR / AND / SHL / SHR / ADD / SUB / MUL / OR / NOT / (re-)MOV against REG_IN
between the load and the imul --- are reported as structurally confirmed.
Everything else is classified as noise with a short reason.

Outputs FMIX64_STRUCTURALLY_CONFIRMED_INPUTS.md.
"""

import os
import re
import sys
from collections import Counter, defaultdict

import pefile
import capstone
from capstone import x86

SYS_PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
M1_LIST_PATH = r"C:/Users/user/Downloads/eac/FMIX64_NAME_HASHES.txt"
OUT_PATH = r"C:/Users/user/Downloads/eac/FMIX64_STRUCTURALLY_CONFIRMED_INPUTS.md"

M1_CONST = 0xFF51AFD7ED558CCD
BACK_WINDOW = 128      # bytes to decode BEFORE the movabs-M1 instruction
FWD_WINDOW = 96        # bytes to decode starting at the movabs-M1 instruction

# Registers we need canonical names for (map 32/16/8-bit sub-regs up to the 64-bit parent).
_REG_PARENT = {
    # rax family
    x86.X86_REG_RAX: "rax", x86.X86_REG_EAX: "rax", x86.X86_REG_AX: "rax", x86.X86_REG_AL: "rax", x86.X86_REG_AH: "rax",
    x86.X86_REG_RBX: "rbx", x86.X86_REG_EBX: "rbx", x86.X86_REG_BX: "rbx", x86.X86_REG_BL: "rbx", x86.X86_REG_BH: "rbx",
    x86.X86_REG_RCX: "rcx", x86.X86_REG_ECX: "rcx", x86.X86_REG_CX: "rcx", x86.X86_REG_CL: "rcx", x86.X86_REG_CH: "rcx",
    x86.X86_REG_RDX: "rdx", x86.X86_REG_EDX: "rdx", x86.X86_REG_DX: "rdx", x86.X86_REG_DL: "rdx", x86.X86_REG_DH: "rdx",
    x86.X86_REG_RSI: "rsi", x86.X86_REG_ESI: "rsi", x86.X86_REG_SI: "rsi", x86.X86_REG_SIL: "rsi",
    x86.X86_REG_RDI: "rdi", x86.X86_REG_EDI: "rdi", x86.X86_REG_DI: "rdi", x86.X86_REG_DIL: "rdi",
    x86.X86_REG_RBP: "rbp", x86.X86_REG_EBP: "rbp", x86.X86_REG_BP: "rbp", x86.X86_REG_BPL: "rbp",
    x86.X86_REG_RSP: "rsp", x86.X86_REG_ESP: "rsp", x86.X86_REG_SP: "rsp", x86.X86_REG_SPL: "rsp",
    x86.X86_REG_R8:  "r8",  x86.X86_REG_R8D:  "r8",  x86.X86_REG_R8W:  "r8",  x86.X86_REG_R8B:  "r8",
    x86.X86_REG_R9:  "r9",  x86.X86_REG_R9D:  "r9",  x86.X86_REG_R9W:  "r9",  x86.X86_REG_R9B:  "r9",
    x86.X86_REG_R10: "r10", x86.X86_REG_R10D: "r10", x86.X86_REG_R10W: "r10", x86.X86_REG_R10B: "r10",
    x86.X86_REG_R11: "r11", x86.X86_REG_R11D: "r11", x86.X86_REG_R11W: "r11", x86.X86_REG_R11B: "r11",
    x86.X86_REG_R12: "r12", x86.X86_REG_R12D: "r12", x86.X86_REG_R12W: "r12", x86.X86_REG_R12B: "r12",
    x86.X86_REG_R13: "r13", x86.X86_REG_R13D: "r13", x86.X86_REG_R13W: "r13", x86.X86_REG_R13B: "r13",
    x86.X86_REG_R14: "r14", x86.X86_REG_R14D: "r14", x86.X86_REG_R14W: "r14", x86.X86_REG_R14B: "r14",
    x86.X86_REG_R15: "r15", x86.X86_REG_R15D: "r15", x86.X86_REG_R15W: "r15", x86.X86_REG_R15B: "r15",
}

def canon_reg(reg_id):
    return _REG_PARENT.get(reg_id)


def load_text_section(path):
    pe = pefile.PE(path, fast_load=True)
    image_base = pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.Name.rstrip(b"\x00") == b".text":
            return image_base, image_base + s.VirtualAddress, s.get_data()
    raise RuntimeError(".text section not found")


def load_m1_sites(path):
    sites = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            m = re.match(r"(0x[0-9a-fA-F]+)", line)
            if m:
                sites.append(int(m.group(1), 16))
    return sites


def disasm_linear(md, data, start_va):
    """Decode instructions forward from start_va; return ordered list."""
    return list(md.disasm(data, start_va))


def decode_backward_ending_at(md, text_data, text_va, target_va, window):
    """Return instruction list that ends exactly at target_va, trying several
    start offsets within `window` bytes before target_va."""
    for back in range(1, window + 1):
        start = target_va - back
        off = start - text_va
        if off < 0:
            continue
        if off + window + 20 > len(text_data):
            continue
        chunk = text_data[off:off + back + 2]  # don't include target
        insns = []
        ok = True
        try:
            for i in md.disasm(chunk, start):
                if i.address + i.size > target_va:
                    ok = False
                    break
                insns.append(i)
        except Exception:
            ok = False
        if ok and insns and insns[-1].address + insns[-1].size == target_va:
            return insns
    return None


def instr_writes_reg(insn, reg64):
    """Return True if this instruction writes to the 64-bit canonical reg."""
    try:
        regs_read, regs_written = insn.regs_access()
    except capstone.CsError:
        return False
    for r in regs_written:
        if canon_reg(r) == reg64:
            return True
    return False


def instr_reads_reg(insn, reg64):
    try:
        regs_read, regs_written = insn.regs_access()
    except capstone.CsError:
        return False
    for r in regs_read:
        if canon_reg(r) == reg64:
            return True
    return False


# Mnemonics treated as "mix/mutating" (would destroy a pristine movabs value).
# NOTE: `mov reg, ...` to a DIFFERENT dest doesn't count — handled by writes_reg
# check.  Same-register `mov` from memory IS a destructive write.
MUTATING_MNEMONICS = {
    "xor", "and", "or",  "not",
    "shl", "sal", "shr", "sar", "rol", "ror", "rcl", "rcr",
    "add", "sub", "adc", "sbb",
    "imul", "mul", "idiv", "div",
    "neg", "bswap", "inc", "dec",
    "bt", "bts", "btr", "btc",
    "cmovcc",  # covered by prefix below
    "lea",
}
# capstone yields `cmova`, `cmovae`, `cmovne`, ... — normalise with prefix check.


def is_mutating_write_on(insn, reg64):
    """True if insn modifies reg64 via arithmetic/logical mutation (not a
    plain movabs replacement)."""
    mnem = insn.mnemonic
    if not instr_writes_reg(insn, reg64):
        return False
    # A "replacement" write like `mov rax, X` or `movabs rax, imm64` replaces
    # the whole value — treat it as a fresh write, not a mutation.
    if mnem == "mov" or mnem == "movabs" or mnem == "movzx" or mnem == "movsx" or mnem == "movsxd":
        return False
    if mnem in MUTATING_MNEMONICS:
        return True
    if mnem.startswith("cmov"):
        return True
    return False


def movabs_dest_and_imm(insn):
    """If insn is a `movabs <reg64>, <imm64>`, return (reg64, imm64); else None."""
    if insn.mnemonic != "movabs":
        return None
    ops = insn.operands
    if len(ops) != 2:
        return None
    if ops[0].type != x86.X86_OP_REG or ops[1].type != x86.X86_OP_IMM:
        return None
    dst = canon_reg(ops[0].reg)
    if dst is None:
        return None
    imm = ops[1].imm & 0xFFFFFFFFFFFFFFFF
    return dst, imm


def find_imul_input_reg(insns_after, reg_m1):
    """Given the instruction stream STARTING with the movabs-M1 (we skip
    index 0) look for the imul/mul that consumes reg_m1.  Return (idx,
    input_reg) where idx is the index of the imul in insns_after."""
    for idx in range(1, len(insns_after)):
        ins = insns_after[idx]
        mnem = ins.mnemonic
        if mnem not in ("imul", "mul"):
            continue
        ops = ins.operands
        if mnem == "mul" and len(ops) == 1:
            # mul reg -> rdx:rax = rax * reg
            op = ops[0]
            if op.type == x86.X86_OP_REG and canon_reg(op.reg) == reg_m1:
                return idx, "rax"  # mix input is implicit rax
            continue
        if mnem == "imul":
            if len(ops) == 2:
                d = ops[0]; s = ops[1]
                if d.type == x86.X86_OP_REG and s.type == x86.X86_OP_REG:
                    d_r = canon_reg(d.reg); s_r = canon_reg(s.reg)
                    if s_r == reg_m1 and d_r != reg_m1:
                        return idx, d_r
                    if d_r == reg_m1 and s_r != reg_m1:
                        # imul reg_m1, other --- destroys M1 reg and makes
                        # reg_m1 = reg_m1 * other.  The INPUT at that moment
                        # (before mult) is `other`.
                        return idx, s_r
            elif len(ops) == 3:
                d = ops[0]; s1 = ops[1]; s2 = ops[2]
                if (s1.type == x86.X86_OP_REG and canon_reg(s1.reg) == reg_m1
                        and d.type == x86.X86_OP_REG):
                    return idx, canon_reg(d.reg)  # input is dest... actually s2 but imm here
    return None, None


def classify_site(md, text_data, text_va, site_va):
    """Return dict with keys: status, imm64, reason, reg_in, reg_m1, movabs_va."""
    movabs_va = site_va - 2  # imm64 sits 2 bytes into the REX.W + B8+r movabs
    off = movabs_va - text_va
    if off < 0 or off + FWD_WINDOW > len(text_data):
        return {"status": "noise", "reason": "out-of-range"}

    chunk = text_data[off:off + FWD_WINDOW]
    try:
        forward = list(md.disasm(chunk, movabs_va))
    except capstone.CsError:
        return {"status": "noise", "reason": "cs-error-fwd"}

    if not forward:
        return {"status": "noise", "reason": "no-fwd-insns"}

    head = forward[0]
    if head.mnemonic != "movabs":
        return {"status": "noise", "reason": f"site-not-movabs ({head.mnemonic})"}
    mv = movabs_dest_and_imm(head)
    if mv is None or mv[1] != M1_CONST:
        return {"status": "noise", "reason": "movabs-imm-mismatch"}
    reg_m1 = mv[0]

    # Find the imul that consumes reg_m1
    imul_idx, reg_in = find_imul_input_reg(forward, reg_m1)
    if imul_idx is None:
        return {"status": "noise", "reason": "no-imul-consuming-M1", "reg_m1": reg_m1}

    imul_insn = forward[imul_idx]

    # ----- Scan BETWEEN movabs-M1 (idx 0) and the imul (idx imul_idx) -----
    # The `mov reg_in, <src>` might be between the movabs-M1 and the imul.
    # If so, that itself is the latest write to reg_in.  If not, walk back.

    def classify_write(ins):
        """Return (kind, value) where kind in {movabs_imm, mov_from_mem,
        mov_from_reg, mutation, other_replace}."""
        mnem = ins.mnemonic
        if mnem == "movabs":
            info = movabs_dest_and_imm(ins)
            if info is not None:
                return "movabs_imm", info[1]
            return "other_replace", None
        if mnem in ("mov", "movzx", "movsx", "movsxd"):
            ops = ins.operands
            if len(ops) >= 2:
                if ops[1].type == x86.X86_OP_IMM:
                    return "movabs_imm", ops[1].imm & 0xFFFFFFFFFFFFFFFF
                if ops[1].type == x86.X86_OP_MEM:
                    return "mov_from_mem", None
                if ops[1].type == x86.X86_OP_REG:
                    return "mov_from_reg", canon_reg(ops[1].reg)
            return "other_replace", None
        # arithmetic/logic writes
        if mnem.startswith("cmov"):
            return "mutation", None
        if mnem in MUTATING_MNEMONICS:
            return "mutation", None
        if mnem in ("pop", "xchg"):
            return "other_replace", None
        return "other_replace", None

    # Walk from (imul_idx - 1) down to 1 (idx 0 is movabs-M1 itself).
    # Looking for the latest write to reg_in.
    latest_write = None
    mutation_between = False
    for j in range(imul_idx - 1, 0, -1):
        ins = forward[j]
        if instr_writes_reg(ins, reg_in):
            if is_mutating_write_on(ins, reg_in):
                mutation_between = True
                break
            latest_write = ins
            break
    if mutation_between:
        return {"status": "noise", "reason": f"reg {reg_in} mutated after movabs (in-window)",
                "reg_m1": reg_m1, "reg_in": reg_in}

    if latest_write is not None:
        kind, val = classify_write(latest_write)
        if kind == "movabs_imm" and latest_write.mnemonic == "movabs":
            # Confirmed: movabs REG_IN, imm64 with no mutation between it and the imul.
            return {"status": "confirmed", "imm64": val, "reg_in": reg_in,
                    "reg_m1": reg_m1, "movabs_va": latest_write.address,
                    "mix_va": imul_insn.address}
        if kind == "movabs_imm":
            # A 'mov reg, imm32' fits here - not a movabs.  Reject (the task
            # asks specifically for `movabs reg, imm64`).
            return {"status": "noise", "reason": "latest-write-is-mov-imm32-not-movabs",
                    "reg_m1": reg_m1, "reg_in": reg_in}
        if kind == "mov_from_mem":
            return {"status": "noise", "reason": f"reg_in {reg_in} loaded from memory (runtime value, not constant)",
                    "reg_m1": reg_m1, "reg_in": reg_in}
        if kind == "mov_from_reg":
            return {"status": "noise",
                    "reason": f"reg_in {reg_in} = mov from reg {val} (runtime pass-through, not constant)",
                    "reg_m1": reg_m1, "reg_in": reg_in}
        return {"status": "noise",
                "reason": f"latest-write-is-{latest_write.mnemonic} (not a movabs imm64)",
                "reg_m1": reg_m1, "reg_in": reg_in}

    # ----- No in-window write to reg_in.  Walk BACKWARD before the movabs-M1. -----
    back_insns = decode_backward_ending_at(md, text_data, text_va, movabs_va, BACK_WINDOW)
    if not back_insns:
        return {"status": "noise", "reason": "could-not-decode-backward",
                "reg_m1": reg_m1, "reg_in": reg_in}

    # Walk backwards through back_insns
    for ins in reversed(back_insns):
        if is_mutating_write_on(ins, reg_in):
            return {"status": "noise", "reason": f"reg {reg_in} mutated before movabs-M1",
                    "reg_m1": reg_m1, "reg_in": reg_in}
        if instr_writes_reg(ins, reg_in):
            kind, val = classify_write(ins)
            if kind == "movabs_imm" and ins.mnemonic == "movabs":
                return {"status": "confirmed", "imm64": val, "reg_in": reg_in,
                        "reg_m1": reg_m1, "movabs_va": ins.address,
                        "mix_va": imul_insn.address}
            if kind == "movabs_imm":
                return {"status": "noise", "reason": "latest-write-is-mov-imm32-not-movabs",
                        "reg_m1": reg_m1, "reg_in": reg_in}
            if kind == "mov_from_mem":
                return {"status": "noise", "reason": f"reg_in {reg_in} loaded from memory",
                        "reg_m1": reg_m1, "reg_in": reg_in}
            if kind == "mov_from_reg":
                return {"status": "noise",
                        "reason": f"reg_in {reg_in} = mov from reg {val} (runtime)",
                        "reg_m1": reg_m1, "reg_in": reg_in}
            return {"status": "noise",
                    "reason": f"latest-write-is-{ins.mnemonic} (not a movabs imm64)",
                    "reg_m1": reg_m1, "reg_in": reg_in}

    return {"status": "noise", "reason": "no-write-found-in-128B-backward",
            "reg_m1": reg_m1, "reg_in": reg_in}


def main():
    image_base, text_va, text_data = load_text_section(SYS_PATH)
    sites = load_m1_sites(M1_LIST_PATH)
    print(f"[+] Loaded {len(sites)} M1 sites")
    print(f"[+] .text VA=0x{text_va:x} size=0x{len(text_data):x}")

    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True

    confirmed = []       # list of (site_va, imm64, reg_in, reg_m1, movabs_va, mix_va)
    noise = []           # list of (site_va, reason, reg_in, reg_m1)
    reason_counter = Counter()

    for va in sites:
        result = classify_site(md, text_data, text_va, va)
        if result["status"] == "confirmed":
            confirmed.append((va, result["imm64"], result["reg_in"],
                              result["reg_m1"], result["movabs_va"], result["mix_va"]))
        else:
            noise.append((va, result.get("reason", "?"),
                          result.get("reg_in"), result.get("reg_m1")))
            reason_counter[result.get("reason", "?")] += 1

    # Unique confirmed imm64 count
    imm_counter = Counter(x[1] for x in confirmed)
    unique_count = len(imm_counter)
    top_imm = imm_counter.most_common(10)

    # Compose the markdown report.
    lines = []
    lines.append("# Structurally Confirmed fmix64 Input Values")
    lines.append("")
    lines.append("Produced by `extract/fmix64_structural_filter.py`.")
    lines.append("")
    lines.append(f"- M1 sites processed: **{len(sites)}**")
    lines.append(f"- Structurally confirmed inputs: **{len(confirmed)}**")
    lines.append(f"- Unique confirmed imm64 values: **{unique_count}**")
    lines.append(f"- Noise discarded: **{len(noise)}**")
    lines.append("")
    lines.append(f"Each M1 byte-site VA points two bytes into a 10-byte "
                 f"`REX.W + B8+r + imm64` movabs that loads the fmix64 M1 "
                 f"constant `0x{M1_CONST:016x}` into some register REG_M1.  "
                 f"The next instruction stream is scanned forward for the "
                 f"`imul`/`mul` that consumes REG_M1.  The *other* operand "
                 f"of that imul is the fmix64 INPUT register.  Walking "
                 f"backward (through any `mov REG_IN, ...` in between), the "
                 f"latest write to REG_IN is inspected.  Only when the "
                 f"latest write is itself a `movabs REG_IN, imm64` — and "
                 f"REG_IN is not XOR'd / AND'd / shifted / MUL'd / "
                 f"otherwise mutated between that write and the mix — do we "
                 f"accept the imm64 as a structurally confirmed fmix64 "
                 f"input.")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 1
    lines.append("## Section 1 — Structurally confirmed (M1_site_va, input_imm64)")
    lines.append("")
    if confirmed:
        lines.append("| # | M1 site VA | input imm64 | REG_IN | REG_M1 | load VA | mix VA |")
        lines.append("|---:|-----------|-------------|--------|--------|---------|--------|")
        for i, (va, imm, reg_in, reg_m1, load_va, mix_va) in enumerate(confirmed, 1):
            lines.append(f"| {i} | 0x{va:016x} | 0x{imm:016x} | {reg_in} | {reg_m1} | 0x{load_va:016x} | 0x{mix_va:016x} |")
    else:
        lines.append("_None._")
    lines.append("")

    # Section 2
    lines.append("## Section 2 — Unique confirmed imm64 count")
    lines.append("")
    lines.append(f"Unique confirmed imm64 values: **{unique_count}**")
    lines.append("")
    lines.append(f"(Upper bound from scouts' \"nearby movabs\" survey was 1,059 — "
                 f"this filter should produce a strict subset.)")
    lines.append("")

    # Section 3
    lines.append("## Section 3 — Noise discarded")
    lines.append("")
    lines.append(f"Total noise sites: **{len(noise)}**")
    lines.append("")
    lines.append("Breakdown by reason (top 25):")
    lines.append("")
    lines.append("| Count | Reason |")
    lines.append("|------:|--------|")
    for reason, count in reason_counter.most_common(25):
        lines.append(f"| {count} | `{reason}` |")
    lines.append("")
    lines.append("Sample noise sites (first 25):")
    lines.append("")
    lines.append("| M1 site VA | REG_IN | REG_M1 | reason |")
    lines.append("|-----------|--------|--------|--------|")
    for va, reason, reg_in, reg_m1 in noise[:25]:
        lines.append(f"| 0x{va:016x} | {reg_in or '-'} | {reg_m1 or '-'} | {reason} |")
    lines.append("")

    # Section 4
    lines.append("## Section 4 — Top-10 most common confirmed imm64 values")
    lines.append("")
    if top_imm:
        lines.append("| Rank | imm64 | occurrences | interpretation |")
        lines.append("|-----:|-------|------------:|----------------|")
        for rank, (imm, cnt) in enumerate(top_imm, 1):
            interp = ("LIKELY SEED CONSTANT (not a name hash)"
                      if cnt > 5 else "candidate name hash")
            lines.append(f"| {rank} | 0x{imm:016x} | {cnt} | {interp} |")
    else:
        lines.append("_None._")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"Any imm64 appearing more than 5 times is flagged as a seed/salt "
                 f"constant (the same hash cannot credibly correspond to many "
                 f"distinct symbols) and should be excluded from name-dictionary "
                 f"attack lists.")
    lines.append("")

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # Also print a short summary to stdout.
    print(f"[+] Confirmed: {len(confirmed)}  Noise: {len(noise)}  Unique imm: {unique_count}")
    print(f"[+] Top 5 imm:")
    for imm, cnt in top_imm[:5]:
        print(f"      0x{imm:016x}  x{cnt}")
    print(f"[+] Wrote {OUT_PATH}")

    return len(sites), len(confirmed), len(noise), top_imm


if __name__ == "__main__":
    main()
