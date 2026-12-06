#!/usr/bin/env python
"""Stage 5 — Static fingerprinting of 161 VMP LONG handlers.

Parse VMP_LONG_HANDLERS_CLASSIFIED.md, disassemble up to 2048 B of each handler,
extract fingerprint vector (r12 slot reads/writes, external memory derefs,
special instructions, imul 64-bit immediates, exit style), cluster by
fingerprint, and assign heuristic family names.

Writes VMP_LONG_HANDLERS_FINGERPRINTED.md.
"""
import os
import re
import sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_OP_MEM, CS_OP_IMM, CS_OP_REG
from capstone.x86 import X86_OP_MEM, X86_OP_IMM, X86_OP_REG
from collections import Counter, defaultdict

MD_PATH = r"C:/Users/user/Downloads/eac/VMP_LONG_HANDLERS_CLASSIFIED.md"
PE_PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_PATH = r"C:/Users/user/Downloads/eac/VMP_LONG_HANDLERS_FINGERPRINTED.md"

IMAGE_BASE = 0x140000000
MAX_BYTES = 2048

HASH_CONSTANTS = {
    0xff51afd7ed558ccd: "fmix64_M1",
    0xc4ceb9fe1a85ec53: "fmix64_M2",
    0x87c37b91114253d5: "murmur3_c1",
    0x4cf5ad432745937f: "murmur3_c2",
    0x100000001b3:      "fnv64_prime",
    0xcbf29ce484222325: "fnv64_offset",
    0x9e3779b97f4a7c15: "golden_ratio64",
    0x9ddfea08eb382d69: "cityhash_K2",
    0xbf58476d1ce4e5b9: "splitmix64_M1",
    0x94d049bb133111eb: "splitmix64_M2",
    0x5851f42d4c957f2d: "pcg64_mult",
    0x2545f4914f6cdd1d: "xorshift64_mult",
}

SPECIAL_INSNS = {
    "cpuid", "rdmsr", "wrmsr", "rdtsc", "rdtscp",
    "sgdt", "sidt", "smsw", "str", "sldt",
    "syscall", "invd", "wbinvd", "invlpg",
    "in", "out", "xsetbv", "xgetbv", "xsave", "xrstor",
}

NON_EXTERN_REGS = {
    # r12/rsp/rbp family — stack / vm-context pointer — not external
    "r12", "r12d", "r12w", "r12b",
    "rsp", "esp", "sp", "spl",
    "rbp", "ebp", "bp", "bpl",
    "rip", "eip", "ip",
}


def parse_handlers(md_path):
    rows = []
    with open(md_path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = re.match(r"\|\s*`?0x([0-9a-fA-F]+)`?\s*\|\s*(\d+)\s*B\s*\|\s*([^|]+)\s*\|", line)
            if m:
                va = int(m.group(1), 16)
                size = int(m.group(2))
                tag = m.group(3).strip()
                rows.append((va, size, tag))
    return rows


def va_to_offset(pe, va):
    rva = va - IMAGE_BASE
    for s in pe.sections:
        start = s.VirtualAddress
        end = start + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if start <= rva < end:
            file_off = s.PointerToRawData + (rva - start)
            # cap by raw size
            raw_end = s.PointerToRawData + s.SizeOfRawData
            return file_off, raw_end, s.Name.rstrip(b"\x00").decode("ascii", errors="replace")
    return None, None, None


def is_extern_mem(op):
    """True if op is a memory operand on a reg not in r12/rsp/rbp/rip family."""
    if op.type != X86_OP_MEM:
        return False
    base = op.mem.base
    index = op.mem.index
    # consider op external if either base or index is a general-purpose reg
    # that isn't r12/rsp/rbp/rip
    md_insn = None
    return (base, index)


def fingerprint_handler(md, va, data, max_bytes=MAX_BYTES):
    """Disassemble up to max_bytes starting at va, build fingerprint dict."""
    r12_reads = set()
    r12_writes = set()
    extern_mem = set()
    specials = Counter()
    call_targets = []
    imul_consts = set()
    lea_disp32 = 0
    exit_kind = "fallthrough"
    insn_count = 0

    end_va = va + max_bytes
    for insn in md.disasm(data[:max_bytes], va):
        insn_count += 1
        mnem = insn.mnemonic.lower()

        if mnem in SPECIAL_INSNS:
            specials[mnem] += 1

        if mnem == "lea":
            # lea with disp32
            if len(insn.operands) >= 2:
                dst, src = insn.operands[0], insn.operands[1]
                if src.type == X86_OP_MEM and abs(src.mem.disp) >= 0x10000:
                    lea_disp32 += 1

        if mnem == "imul":
            for op in insn.operands:
                if op.type == X86_OP_IMM:
                    val = op.imm & 0xFFFFFFFFFFFFFFFF
                    if val >= 0x100000000 or val in HASH_CONSTANTS:
                        imul_consts.add(val)

        if mnem in ("call",):
            if insn.operands and insn.operands[0].type == X86_OP_IMM:
                call_targets.append(insn.operands[0].imm)
            elif insn.operands and insn.operands[0].type == X86_OP_MEM:
                call_targets.append(("mem", insn.operands[0].mem.disp))
            else:
                call_targets.append(("ind",))

        # exit detection — set and keep LAST
        if mnem == "ret":
            exit_kind = "ret"
            break
        if mnem == "jmp":
            if insn.operands:
                op = insn.operands[0]
                if op.type == X86_OP_REG:
                    rn = insn.reg_name(op.reg) or ""
                    if rn.lower() == "rax":
                        exit_kind = "jmp_rax"
                    else:
                        exit_kind = f"jmp_{rn}"
                elif op.type == X86_OP_MEM:
                    exit_kind = "jmp_mem"
                else:
                    exit_kind = "jmp_imm"
            break
        if mnem == "syscall":
            exit_kind = "syscall"
            break
        if mnem.startswith("int"):
            exit_kind = "int"
            break

        # analyze operands for r12 slot and extern memory
        # dst is operands[0] typically; use access flags from capstone
        try:
            regs_read, regs_written = insn.regs_access()
        except Exception:
            regs_read, regs_written = (), ()
        regs_written_names = {insn.reg_name(r).lower() for r in regs_written if insn.reg_name(r)}

        for i, op in enumerate(insn.operands):
            if op.type == X86_OP_MEM:
                base_name = insn.reg_name(op.mem.base).lower() if op.mem.base else ""
                index_name = insn.reg_name(op.mem.index).lower() if op.mem.index else ""
                disp = op.mem.disp
                is_r12_base = base_name in ("r12",) and not index_name
                if is_r12_base:
                    # determine read vs write by operand position / access
                    # capstone op.access has CS_AC_READ/WRITE
                    acc = op.access
                    from capstone import CS_AC_READ, CS_AC_WRITE
                    if acc & CS_AC_WRITE:
                        r12_writes.add(disp)
                    if acc & CS_AC_READ:
                        r12_reads.add(disp)
                    if acc == 0:
                        # fall back to position heuristic
                        if i == 0 and mnem in ("mov", "add", "sub", "xor", "and", "or"):
                            r12_writes.add(disp)
                        else:
                            r12_reads.add(disp)
                else:
                    # external memory — exclude rsp/rbp/rip bases
                    if base_name and base_name not in NON_EXTERN_REGS:
                        extern_mem.add((base_name, disp))
                    elif index_name and index_name not in NON_EXTERN_REGS:
                        extern_mem.add((index_name, disp))
                    elif not base_name and not index_name and abs(disp) >= 0x10000:
                        # absolute addressing
                        extern_mem.add(("abs", disp))

        # defensive cap on insns
        if insn_count > 1024:
            break

    fp = {
        "r12_reads": tuple(sorted(r12_reads)),
        "r12_writes": tuple(sorted(r12_writes)),
        "extern_mem_count": len(extern_mem),
        "specials": tuple(sorted(specials.keys())),
        "call_count": len(call_targets),
        "imul_consts": tuple(sorted(imul_consts)),
        "lea_disp32": lea_disp32,
        "exit_kind": exit_kind,
        "insn_count": insn_count,
    }
    return fp, extern_mem


def classify(fp):
    """Return a family name based on fingerprint."""
    hash_hit = [HASH_CONSTANTS[c] for c in fp["imul_consts"] if c in HASH_CONSTANTS]
    if hash_hit:
        return "hash_" + "_".join(sorted(set(hash_hit)))
    sp = set(fp["specials"])
    if "rdmsr" in sp or "wrmsr" in sp:
        return "msr_access"
    if "cpuid" in sp:
        return "cpuid_snapshot"
    if "sgdt" in sp or "sidt" in sp or "sldt" in sp or "str" in sp or "smsw" in sp:
        return "descriptor_table_probe"
    if "rdtsc" in sp or "rdtscp" in sp:
        return "timing_probe"
    if "xsetbv" in sp or "xgetbv" in sp or "xsave" in sp or "xrstor" in sp:
        return "xcr_access"
    if "syscall" in sp or "invd" in sp or "wbinvd" in sp or "invlpg" in sp or "in" in sp or "out" in sp:
        return "privileged_io"
    if fp["imul_consts"]:
        return "arith_mul_const"
    if fp["extern_mem_count"] > 0:
        return "extern_mem_probe"
    # pure arithmetic
    return "arith_combine"


def fingerprint_signature(fp):
    """Short textual signature summarising the fingerprint."""
    parts = []
    parts.append(f"R{len(fp['r12_reads'])}")
    parts.append(f"W{len(fp['r12_writes'])}")
    if fp["extern_mem_count"]:
        parts.append(f"EXT{fp['extern_mem_count']}")
    if fp["specials"]:
        parts.append("|".join(fp["specials"]).upper())
    if fp["imul_consts"]:
        parts.append(f"IMUL{len(fp['imul_consts'])}")
    if fp["call_count"]:
        parts.append(f"CALL{fp['call_count']}")
    parts.append(fp["exit_kind"])
    return ",".join(parts)


def fingerprint_hashable(fp):
    """Normalise fingerprint to a canonical hashable tuple for grouping."""
    return (
        len(fp["r12_reads"]),
        len(fp["r12_writes"]),
        fp["extern_mem_count"],
        fp["specials"],
        fp["call_count"],
        fp["imul_consts"],
        fp["exit_kind"],
    )


def main():
    print(f"[+] Parsing {MD_PATH}")
    handlers = parse_handlers(MD_PATH)
    print(f"    found {len(handlers)} handler rows")

    print(f"[+] Loading {PE_PATH}")
    pe = pefile.PE(PE_PATH, fast_load=True)

    # read full file once for easy offset-based slicing
    with open(PE_PATH, "rb") as fh:
        raw = fh.read()

    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True

    results = []
    section_use = Counter()
    for va, size, tag in handlers:
        off, raw_end, sect = va_to_offset(pe, va)
        if off is None:
            results.append({
                "va": va, "size": size, "tag": tag, "err": "va_unresolved",
                "fp": None, "family": "unresolved", "sig": "",
            })
            continue
        section_use[sect] += 1
        avail = min(MAX_BYTES, max(0, raw_end - off))
        data = raw[off:off + avail]
        fp, extern = fingerprint_handler(md, va, data)
        family = classify(fp)
        sig = fingerprint_signature(fp)
        results.append({
            "va": va, "size": size, "tag": tag,
            "fp": fp, "family": family, "sig": sig,
            "section": sect,
        })

    # cluster by family
    fam_count = Counter(r["family"] for r in results)
    fam_reps = {}
    for r in results:
        fam_reps.setdefault(r["family"], r)

    # clusters at a stricter level (hashable fingerprint)
    exact_clusters = defaultdict(list)
    for r in results:
        if r["fp"] is None:
            continue
        exact_clusters[fingerprint_hashable(r["fp"])].append(r)

    unique_families = len(fam_count)
    hash_family_count = sum(1 for r in results if r["family"].startswith("hash_"))
    hw_fingerprint_count = sum(
        1 for r in results
        if r["family"] in (
            "cpuid_snapshot", "msr_access", "descriptor_table_probe",
            "timing_probe", "xcr_access", "privileged_io",
        )
    )

    print(f"[+] processed {len(results)} handlers")
    print(f"    sections: {dict(section_use)}")
    print(f"    unique families: {unique_families}")
    print(f"    exact fingerprint clusters: {len(exact_clusters)}")
    print(f"    hash-family handlers: {hash_family_count}")
    print(f"    hw-fingerprint handlers: {hw_fingerprint_count}")

    top_family, top_count = fam_count.most_common(1)[0] if fam_count else ("none", 0)

    # ---- write markdown ----
    out = []
    out.append("# EAC driver — 161 LONG VMP handlers fingerprinted (static pre-symex)")
    out.append("")
    out.append("Stage 5 — cheap static clustering. Disassembles up to 2048 B of each ")
    out.append("handler and extracts an x86-level fingerprint (r12 slots, extern memory, ")
    out.append("special insns, imul 64-bit constants, exit style). Groups handlers into ")
    out.append("computation families prior to Stage 7 Triton naming.")
    out.append("")
    out.append(f"- handlers processed: {len(results)}")
    out.append(f"- unique family labels: {unique_families}")
    out.append(f"- exact fingerprint clusters: {len(exact_clusters)}")
    out.append(f"- hash-family handlers: {hash_family_count}")
    out.append(f"- hw-fingerprint handlers: {hw_fingerprint_count}")
    out.append(f"- section distribution: " + ", ".join(f"{k}={v}" for k, v in section_use.items()))
    out.append("")

    out.append("## Family summary")
    out.append("")
    out.append("| family | count | representative_va | signature |")
    out.append("|---|---:|---|---|")
    for fam, cnt in fam_count.most_common():
        rep = fam_reps[fam]
        rep_va = f"0x{rep['va']:x}"
        sig = rep["sig"] if rep["fp"] else ""
        out.append(f"| `{fam}` | {cnt} | `{rep_va}` | `{sig}` |")
    out.append("")

    out.append("## Exact fingerprint clusters (handlers sharing identical fingerprint)")
    out.append("")
    out.append("| cluster# | size | family | signature | example_vas |")
    out.append("|---:|---:|---|---|---|")
    clusters_sorted = sorted(exact_clusters.items(), key=lambda kv: -len(kv[1]))
    for i, (key, members) in enumerate(clusters_sorted):
        fam = members[0]["family"]
        sig = members[0]["sig"]
        examples = ", ".join(f"`0x{m['va']:x}`" for m in members[:4])
        if len(members) > 4:
            examples += f", ... (+{len(members)-4})"
        out.append(f"| {i} | {len(members)} | `{fam}` | `{sig}` | {examples} |")
    out.append("")

    out.append("## Full handler table")
    out.append("")
    out.append("| handler_va | body_B | family | fingerprint | tag |")
    out.append("|---|---:|---|---|---|")
    for r in sorted(results, key=lambda x: x["va"]):
        va = f"0x{r['va']:x}"
        out.append(f"| `{va}` | {r['size']} | `{r['family']}` | `{r['sig']}` | `{r['tag']}` |")
    out.append("")

    # ---- hash-family section ----
    out.append("## Hash-family handlers (fmix64 / murmur / known mix-constants)")
    out.append("")
    hash_rows = [r for r in results if r["family"].startswith("hash_")]
    if not hash_rows:
        out.append("_None detected via known 64-bit mix constants._")
    else:
        out.append("| handler_va | family | imul_constants | signature |")
        out.append("|---|---|---|---|")
        for r in sorted(hash_rows, key=lambda x: x["va"]):
            va = f"0x{r['va']:x}"
            consts = ", ".join(
                HASH_CONSTANTS.get(c, f"0x{c:x}") for c in r["fp"]["imul_consts"]
            )
            out.append(f"| `{va}` | `{r['family']}` | {consts} | `{r['sig']}` |")
    out.append("")

    # ---- hw fingerprint section ----
    out.append("## Hardware-fingerprint handlers (CPUID / RDMSR / SGDT / SIDT / RDTSC / XCR)")
    out.append("")
    hw_rows = [
        r for r in results
        if r["family"] in (
            "cpuid_snapshot", "msr_access", "descriptor_table_probe",
            "timing_probe", "xcr_access", "privileged_io",
        )
    ]
    if not hw_rows:
        out.append("_None detected._")
    else:
        out.append("| handler_va | family | special_insns | signature |")
        out.append("|---|---|---|---|")
        for r in sorted(hw_rows, key=lambda x: x["va"]):
            va = f"0x{r['va']:x}"
            sp = ",".join(r["fp"]["specials"]).upper()
            out.append(f"| `{va}` | `{r['family']}` | {sp} | `{r['sig']}` |")
    out.append("")

    # ---- call-site handlers (handlers that call somewhere) ----
    call_rows = [r for r in results if r["fp"] and r["fp"]["call_count"] > 0]
    out.append(f"## Handlers with inner CALL (helper fan-out) — {len(call_rows)}")
    out.append("")
    if call_rows:
        out.append("| handler_va | call_count | family | signature |")
        out.append("|---|---:|---|---|")
        for r in sorted(call_rows, key=lambda x: -x["fp"]["call_count"])[:40]:
            va = f"0x{r['va']:x}"
            out.append(f"| `{va}` | {r['fp']['call_count']} | `{r['family']}` | `{r['sig']}` |")
    out.append("")

    out.append("## Methodology")
    out.append("")
    out.append("- Each handler VA is resolved to a file offset by walking `pefile` sections ")
    out.append("  (covers the main `.text` and the anonymous VMP exec blob near 0x14038d000).")
    out.append("- capstone AMD64 (detail mode) decodes up to 2048 B until `ret`/`jmp`/`syscall`/`int`.")
    out.append("- r12-relative `[r12+disp]` accesses are tracked as VM-slot reads / writes.")
    out.append("- `[reg+disp]` with reg not in {r12, rsp, rbp, rip} is counted as external memory deref.")
    out.append("- `imul rX, imm64` immediates are matched against known hash-mix constants ")
    out.append(f"  ({len(HASH_CONSTANTS)} constants) to detect fmix64 / murmur / splitmix / FNV / city.")
    out.append("- Special instructions (CPUID/RDMSR/SGDT/SIDT/RDTSC/XSETBV/XGETBV/IN/OUT/SYSCALL/...) ")
    out.append("  escalate the handler into a hardware-probe family regardless of other shape.")
    out.append("- Exit kind captures how the handler leaves (`jmp rax` = VMP dispatch tail, `ret`, `syscall`, ...).")
    out.append("")

    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"[+] wrote {OUT_PATH}")

    # final numbers for structured output
    print(f"handlers_processed={len(results)}")
    print(f"unique_families={unique_families}")
    print(f"hash_family_count={hash_family_count}")
    print(f"hw_fingerprint_count={hw_fingerprint_count}")
    print(f"top_family={top_family}:{top_count}")

    return {
        "handlers_processed": len(results),
        "unique_families": unique_families,
        "hash_family_count": hash_family_count,
        "hw_fingerprint_count": hw_fingerprint_count,
        "top_family": f"{top_family}:{top_count}",
    }


if __name__ == "__main__":
    main()
