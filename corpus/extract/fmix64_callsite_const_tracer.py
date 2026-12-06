#!/usr/bin/env python3
"""
Stage 12 — fmix64 caller constant-argument tracer.

Stage 3 showed that the M1 input register at every fmix64 M1 site is loaded
from a function argument register (rcx/rdx/r8/r9) — i.e. the 1,059 "imm64
candidates" extracted inline near the M1 constant were noise.

The REAL preimages live at the CALLSITE of the fmix64 helper. Callers pass a
constant string pointer (lea) or imm64 as the hash input in rcx (first-arg
register in the x64 Windows calling convention).

This script:
  1. Parses the M1 site list (FMIX64_NAME_HASHES.txt / .md).
  2. Maps each M1 site to its enclosing function via the .pdata
     RUNTIME_FUNCTION table.
  3. Collapses to unique fmix64 helper functions.
  4. Finds callers of each helper:
       a) E8 rel32 scan across every executable section.
       b) 8-byte pointer scan in .rdata / .data (vtable / callback dispatch).
  5. For each E8 caller, Capstone-disassembles up to 0x100 bytes BACKWARD
     and tracks the last write to rcx. Classifies it as:
        - mov rcx, imm64            (record imm64)
        - lea rcx, [rip+disp32]     (deref, record ASCII string)
        - mov rcx, [rip+disp32]     (deref .rdata qword, chase pointer)
        - mov rcx, reg / [reg+off]  (symbolic)
        - no write found            (live_on_entry)
  6. Hashes every recovered string with the MurmurHash3 fmix64 finalizer and
     reports matches against the 1,059 "noise" imm64 pool.

Emits FMIX64_CALLER_CONSTANT_ARGS.md.
"""
from __future__ import annotations

import os
import re
import struct
import sys
from collections import Counter, defaultdict

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_IMM, X86_OP_MEM, X86_OP_REG,
    X86_REG_RCX, X86_REG_ECX, X86_REG_CX, X86_REG_CL, X86_REG_CH,
    X86_REG_RIP,
)

DRIVER = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
HASH_LIST_TXT = r"C:\Users\user\Downloads\eac\FMIX64_NAME_HASHES.txt"
HASH_LIST_MD  = r"C:\Users\user\Downloads\eac\FMIX64_NAME_HASHES.md"
OUT_MD = r"C:\Users\user\Downloads\eac\FMIX64_CALLER_CONSTANT_ARGS.md"

IMAGE_SCN_MEM_EXECUTE = 0x20000000

RCX_FAMILY = {X86_REG_RCX, X86_REG_ECX, X86_REG_CX, X86_REG_CL, X86_REG_CH}


def fmix64(x: int) -> int:
    x &= 0xFFFFFFFFFFFFFFFF
    x ^= x >> 33
    x = (x * 0xFF51AFD7ED558CCD) & 0xFFFFFFFFFFFFFFFF
    x ^= x >> 33
    x = (x * 0xC4CEB9FE1A85EC53) & 0xFFFFFFFFFFFFFFFF
    x ^= x >> 33
    return x


# ---------------------------------------------------------------------- PE helpers


def load_pe():
    raw = open(DRIVER, "rb").read()
    pe = pefile.PE(DRIVER, fast_load=False)
    pe.parse_data_directories()
    base = pe.OPTIONAL_HEADER.ImageBase
    sections = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("ascii", "ignore")
        va_s = base + s.VirtualAddress
        vsz  = max(s.Misc_VirtualSize, s.SizeOfRawData)
        va_e = va_s + vsz
        raw_s = s.PointerToRawData
        raw_e = raw_s + s.SizeOfRawData
        exec_ = bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)
        sections.append(dict(name=name, va_s=va_s, va_e=va_e,
                             raw_s=raw_s, raw_e=raw_e, exec=exec_))
    return raw, pe, base, sections


def va_to_off(sections, va: int):
    for s in sections:
        if s["va_s"] <= va < s["va_e"]:
            off = s["raw_s"] + (va - s["va_s"])
            if off < s["raw_e"]:
                return off
            return None
    return None


def va_to_section(sections, va: int):
    for s in sections:
        if s["va_s"] <= va < s["va_e"]:
            return s
    return None


def read_u64(raw: bytes, off: int):
    if off is None or off < 0 or off + 8 > len(raw):
        return None
    return struct.unpack_from("<Q", raw, off)[0]


def read_cstring(raw: bytes, sections, va: int, max_len: int = 128):
    """Read a NUL-terminated ASCII string at `va`. Returns (bytes, is_printable)."""
    off = va_to_off(sections, va)
    if off is None:
        return None, False
    end = min(off + max_len, len(raw))
    chunk = raw[off:end]
    nul = chunk.find(b"\x00")
    if nul >= 0:
        chunk = chunk[:nul]
    if not chunk:
        return b"", False
    printable = all(32 <= b < 127 or b in (9, 10, 13) for b in chunk)
    return chunk, printable and len(chunk) >= 2


# ------------------------------------------------------------------- .pdata parser


def parse_runtime_functions(pe, base: int):
    """
    Returns a sorted list of (begin_va, end_va, unwind_info_va). AMD64 RUNTIME_FUNCTION
    entries are 12 bytes each in .pdata. Use pefile's DIRECTORY_ENTRY_EXCEPTION.
    """
    out = []
    try:
        entries = pe.DIRECTORY_ENTRY_EXCEPTION
    except AttributeError:
        return out
    for e in entries:
        s = e.struct
        beg = base + s.BeginAddress
        end = base + s.EndAddress
        unw = base + s.UnwindData
        out.append((beg, end, unw))
    out.sort(key=lambda t: t[0])
    return out


def enclosing_function(rt_funcs, va: int):
    """Binary-search-ish lookup; rt_funcs is sorted."""
    lo, hi = 0, len(rt_funcs)
    while lo < hi:
        mid = (lo + hi) // 2
        beg, end, _ = rt_funcs[mid]
        if va < beg:
            hi = mid
        elif va >= end:
            lo = mid + 1
        else:
            return beg  # function head VA
    return None


# ------------------------------------------------------------------- M1 site list


M1_LINE_RE = re.compile(r"^(0x[0-9a-fA-F]+)\s+priors=")


def load_m1_sites():
    path = HASH_LIST_TXT if os.path.exists(HASH_LIST_TXT) else HASH_LIST_MD
    sites = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = M1_LINE_RE.match(line.strip())
            if m:
                sites.append(int(m.group(1), 16))
    return sites, path


def load_noise_imm64_pool():
    """Collect every prior imm64 across all M1 sites (the ~1,059 "noise" pool)."""
    path = HASH_LIST_TXT if os.path.exists(HASH_LIST_TXT) else HASH_LIST_MD
    imms = set()
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if "priors=" not in line:
                continue
            tail = line.split("priors=", 1)[1]
            if tail.upper().startswith("NONE"):
                continue
            for tok in tail.split(","):
                tok = tok.strip()
                if tok.lower().startswith("0x"):
                    try:
                        imms.add(int(tok, 16))
                    except ValueError:
                        pass
    return imms


# ------------------------------------------------------------------- caller discovery


def scan_e8_callers(raw: bytes, sections, target_va: int):
    """Find every direct `E8 rel32` with target == target_va across exec sections."""
    hits = []
    for s in sections:
        if not s["exec"]:
            continue
        va_s = s["va_s"]
        data = raw[s["raw_s"]:s["raw_e"]]
        i = 0
        L = len(data) - 5
        while i < L:
            # Look for E8; also keep space for a 5-byte insn
            idx = data.find(b"\xE8", i)
            if idx < 0 or idx > L:
                break
            rel = struct.unpack_from("<i", data, idx + 1)[0]
            call_va = va_s + idx
            dst = (call_va + 5 + rel) & 0xFFFFFFFFFFFFFFFF
            if dst == target_va:
                hits.append(call_va)
            i = idx + 1
    return hits


def scan_qword_ptr_callers(raw: bytes, sections, target_va: int):
    """Find every 8-byte occurrence of `target_va` in .rdata / .data."""
    hits = []
    needle = struct.pack("<Q", target_va)
    for s in sections:
        if s["name"] not in (".rdata", ".data", "RDATA"):
            continue
        data = raw[s["raw_s"]:s["raw_e"]]
        va_s = s["va_s"]
        i = 0
        while True:
            idx = data.find(needle, i)
            if idx < 0:
                break
            if idx % 8 == 0:
                hits.append(va_s + idx)
            i = idx + 1
    return hits


def build_qword_ptr_index(raw: bytes, sections, targets: set):
    """One-pass: scan .rdata/.data for aligned qwords that match any target VA."""
    idx = defaultdict(list)
    for s in sections:
        if s["name"] not in (".rdata", ".data", "RDATA"):
            continue
        data = raw[s["raw_s"]:s["raw_e"]]
        va_s = s["va_s"]
        for off in range(0, len(data) - 7, 8):
            q = struct.unpack_from("<Q", data, off)[0]
            if q in targets:
                idx[q].append(va_s + off)
    return idx


def build_e8_index(raw: bytes, sections, targets: set):
    """One-pass over every exec section: for each E8 whose target is in `targets`,
    record it. `targets` is small (~hundreds), scan is O(size)."""
    idx = defaultdict(list)
    for s in sections:
        if not s["exec"]:
            continue
        data = raw[s["raw_s"]:s["raw_e"]]
        va_s = s["va_s"]
        L = len(data) - 5
        i = 0
        while i <= L:
            idx_e8 = data.find(b"\xE8", i)
            if idx_e8 < 0 or idx_e8 > L:
                break
            rel = struct.unpack_from("<i", data, idx_e8 + 1)[0]
            call_va = va_s + idx_e8
            dst = (call_va + 5 + rel) & 0xFFFFFFFFFFFFFFFF
            if dst in targets:
                idx[dst].append(call_va)
            i = idx_e8 + 1
    return idx


# ------------------------------------------------------------------- rcx backward trace


def classify_rcx_source(md, raw, sections, rt_funcs, call_va: int,
                        window: int = 0x100):
    """
    Backward-disassemble up to `window` bytes before `call_va` (bounded by the
    enclosing function head) and find the last write to the rcx register
    family. Return a dict describing the source.
    """
    fn_head = enclosing_function(rt_funcs, call_va)
    start_va = max(call_va - window, fn_head if fn_head else call_va - window)
    start_off = va_to_off(sections, start_va)
    end_off   = va_to_off(sections, call_va)
    if start_off is None or end_off is None or end_off <= start_off:
        return dict(kind="decode_error")

    code = raw[start_off:end_off]
    # Disassemble linearly from start_va; keep every instruction, then walk
    # backward from the last to find the write to rcx.
    insns = list(md.disasm(code, start_va))
    if not insns:
        return dict(kind="decode_error")

    # Walk in reverse.
    for insn in reversed(insns):
        # We want the first *write* to rcx family going backwards.
        if insn.id == 0:
            continue
        try:
            regs_read, regs_written = insn.regs_access()
        except Exception:
            regs_read, regs_written = (), ()
        if not any(r in RCX_FAMILY for r in regs_written):
            continue
        mnem = insn.mnemonic
        op_str = insn.op_str
        ops = insn.operands
        if not ops:
            return dict(kind="symbolic", pattern=f"{mnem} {op_str}", insn_va=insn.address)

        dst = ops[0]
        # Only consider when destination is rcx-family itself.
        if dst.type != X86_OP_REG or dst.reg not in RCX_FAMILY:
            # Writes like `xor rcx, src` still write dst; keep going.
            # But if explicitly RCX in another operand and we can't classify, treat as symbolic.
            return dict(kind="symbolic", pattern=f"{mnem} {op_str}", insn_va=insn.address)

        if mnem == "mov" and len(ops) >= 2:
            src = ops[1]
            if src.type == X86_OP_IMM:
                return dict(kind="imm", value=src.imm & 0xFFFFFFFFFFFFFFFF,
                            insn_va=insn.address, pattern=f"mov rcx, 0x{src.imm & 0xFFFFFFFFFFFFFFFF:x}")
            if src.type == X86_OP_MEM:
                if src.mem.base == X86_REG_RIP and src.mem.index == 0:
                    target_va = insn.address + insn.size + src.mem.disp
                    q = read_u64(raw, va_to_off(sections, target_va))
                    return dict(kind="mov_rdata", rdata_va=target_va, qword=q,
                                insn_va=insn.address,
                                pattern=f"mov rcx, [rip+0x{src.mem.disp:x}]")
                return dict(kind="symbolic",
                            pattern=f"mov rcx, [reg+off]", insn_va=insn.address)
            if src.type == X86_OP_REG:
                return dict(kind="symbolic",
                            pattern=f"mov rcx, {insn.reg_name(src.reg)}",
                            insn_va=insn.address)

        if mnem == "lea" and len(ops) >= 2:
            src = ops[1]
            if src.type == X86_OP_MEM:
                if src.mem.base == X86_REG_RIP and src.mem.index == 0:
                    target_va = insn.address + insn.size + src.mem.disp
                    return dict(kind="lea_rip", target_va=target_va,
                                insn_va=insn.address,
                                pattern=f"lea rcx, [rip+0x{src.mem.disp:x}]")
                return dict(kind="symbolic",
                            pattern="lea rcx, [reg+off]", insn_va=insn.address)

        if mnem == "xor" and len(ops) >= 2 and ops[1].type == X86_OP_REG \
                and ops[0].type == X86_OP_REG and ops[0].reg == ops[1].reg:
            return dict(kind="imm", value=0, insn_va=insn.address,
                        pattern="xor rcx, rcx (=> 0)")

        # fallback
        return dict(kind="symbolic", pattern=f"{mnem} {op_str}",
                    insn_va=insn.address)

    return dict(kind="live_on_entry")


# ------------------------------------------------------------------- main


def main() -> int:
    print("[*] loading driver ...")
    raw, pe, base, sections = load_pe()
    print(f"    image base = 0x{base:x}, sections = {len(sections)}")

    print("[*] parsing .pdata runtime function table ...")
    rt_funcs = parse_runtime_functions(pe, base)
    print(f"    runtime functions: {len(rt_funcs)}")

    print("[*] loading M1 site list ...")
    m1_sites, src_path = load_m1_sites()
    print(f"    M1 sites: {len(m1_sites)}  (from {os.path.basename(src_path)})")
    noise_pool = load_noise_imm64_pool()
    print(f"    noise imm64 pool: {len(noise_pool)}")

    # Map each M1 site -> enclosing function.
    helper_counts = Counter()
    site_to_helper = {}
    orphans = []
    for va in m1_sites:
        head = enclosing_function(rt_funcs, va)
        if head is None:
            orphans.append(va)
            continue
        site_to_helper[va] = head
        helper_counts[head] += 1
    print(f"    unique fmix64 helper functions: {len(helper_counts)}")
    print(f"    orphan M1 sites (no .pdata entry): {len(orphans)}")

    helpers = set(helper_counts.keys())

    # One-pass E8 index for all helpers.
    print("[*] scanning E8 callers across executable sections ...")
    e8_index = build_e8_index(raw, sections, helpers)
    total_e8 = sum(len(v) for v in e8_index.values())
    print(f"    total E8 callsites across all helpers: {total_e8}")

    # One-pass qword pointer scan in .rdata/.data.
    print("[*] scanning .rdata/.data for aligned pointer references ...")
    qp_index = build_qword_ptr_index(raw, sections, helpers)
    total_qp = sum(len(v) for v in qp_index.values())
    print(f"    aligned qword-ptr references to helpers: {total_qp}")

    # Classify each E8 callsite's rcx source.
    print("[*] classifying rcx source at each E8 callsite ...")
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True

    per_helper = {}       # helper_va -> dict
    recovered_strings = []  # list of dicts

    for helper_va in sorted(helpers, key=lambda h: -helper_counts[h]):
        callers = e8_index.get(helper_va, [])
        qp_refs = qp_index.get(helper_va, [])
        breakdown = Counter()
        classifications = []
        for cva in callers:
            info = classify_rcx_source(md, raw, sections, rt_funcs, cva)
            kind = info.get("kind", "decode_error")
            breakdown[kind] += 1
            if kind == "lea_rip":
                s, printable = read_cstring(raw, sections, info["target_va"])
                if s is not None:
                    info["string_bytes"] = s
                    info["string_printable"] = printable
                    if printable:
                        try:
                            txt = s.decode("ascii", "replace")
                        except Exception:
                            txt = repr(s)
                        info["string"] = txt
                        info["string_hash"] = fmix64(int.from_bytes(
                            s[:8].ljust(8, b"\x00"), "little"))
                        recovered_strings.append(dict(
                            string=txt,
                            string_va=info["target_va"],
                            callsite_va=cva,
                            helper_va=helper_va,
                            fmix64_of_first8=info["string_hash"]))
                        breakdown["lea_string"] += 1
                        breakdown["lea_rip"] -= 1
                        info["kind"] = "lea_string"
            classifications.append((cva, info))
        per_helper[helper_va] = dict(
            m1_sites=helper_counts[helper_va],
            e8_callers=callers,
            qp_refs=qp_refs,
            breakdown=breakdown,
            classifications=classifications,
        )

    # Aggregate summary counters.
    total_callers      = sum(len(v["e8_callers"]) for v in per_helper.values())
    lea_string_callers = sum(v["breakdown"].get("lea_string", 0) for v in per_helper.values())
    imm64_callers      = sum(v["breakdown"].get("imm", 0) for v in per_helper.values())
    rdata_ptr_callers  = sum(v["breakdown"].get("mov_rdata", 0) for v in per_helper.values())
    symbolic_callers   = sum(v["breakdown"].get("symbolic", 0) for v in per_helper.values())
    live_on_entry      = sum(v["breakdown"].get("live_on_entry", 0) for v in per_helper.values())
    lea_non_string     = sum(v["breakdown"].get("lea_rip", 0) for v in per_helper.values())
    decode_errors      = sum(v["breakdown"].get("decode_error", 0) for v in per_helper.values())

    # Hash-pool matches.
    pool_matches = []
    for r in recovered_strings:
        if r["fmix64_of_first8"] in noise_pool:
            pool_matches.append(r)

    # ---- API-name frequency.
    name_freq = Counter(r["string"] for r in recovered_strings)
    top_names = name_freq.most_common(20)

    # Write the markdown report.
    print(f"[*] writing {OUT_MD} ...")
    with open(OUT_MD, "w", encoding="utf-8") as fp:
        fp.write("# fmix64 Caller Constant-Argument Tracer\n\n")
        fp.write("Stage 12. The M1 input register at every fmix64 M1 site is loaded\n")
        fp.write("from a function argument register (rcx/rdx/r8/r9). This stage walks\n")
        fp.write("the callers of each fmix64 helper and classifies the rcx source.\n\n")

        fp.write("## Summary\n\n")
        fp.write(f"- Driver: `{DRIVER}`\n")
        fp.write(f"- Source M1 list: `{src_path}`  ({len(m1_sites)} sites)\n")
        fp.write(f"- Orphan M1 sites (no .pdata entry): {len(orphans)}\n")
        fp.write(f"- Unique fmix64 helper functions:    **{len(per_helper)}**\n")
        fp.write(f"- Total direct E8 callers:           **{total_callers}**\n")
        fp.write(f"- Aligned qword-ptr refs (vtable/callback): **{total_qp}**\n")
        fp.write("\n### Caller rcx-source breakdown\n\n")
        fp.write(f"- `lea rcx, [rip+disp32]` resolving to printable string: **{lea_string_callers}**\n")
        fp.write(f"- `mov rcx, imm64`:                                       **{imm64_callers}**\n")
        fp.write(f"- `mov rcx, [rip+disp32]` (rdata ptr):                    **{rdata_ptr_callers}**\n")
        fp.write(f"- `lea rcx, [rip+disp32]` NOT a string:                   **{lea_non_string}**\n")
        fp.write(f"- `mov rcx, reg` / `[reg+off]` (symbolic):                **{symbolic_callers}**\n")
        fp.write(f"- live_on_entry (no write in window):                     **{live_on_entry}**\n")
        fp.write(f"- decode errors:                                          **{decode_errors}**\n")

        fp.write("\n## fmix64 helper functions (ranked by M1 site count)\n\n")
        fp.write("| helper_va | m1_sites | e8_callers | qp_refs | lea_string | imm | mov_rdata | symbolic | live | lea_other |\n")
        fp.write("|-----------|---------:|-----------:|--------:|-----------:|----:|----------:|---------:|-----:|----------:|\n")
        for hv in sorted(per_helper.keys(),
                         key=lambda h: (-helper_counts[h], h)):
            v = per_helper[hv]
            b = v["breakdown"]
            fp.write(f"| `0x{hv:x}` | {v['m1_sites']} | {len(v['e8_callers'])} | "
                     f"{len(v['qp_refs'])} | {b.get('lea_string',0)} | "
                     f"{b.get('imm',0)} | {b.get('mov_rdata',0)} | "
                     f"{b.get('symbolic',0)} | {b.get('live_on_entry',0)} | "
                     f"{b.get('lea_rip',0)} |\n")

        fp.write("\n## Recovered API-name preimages\n\n")
        fp.write(f"Total string-literal callsites: **{len(recovered_strings)}**  \n")
        fp.write(f"Unique strings: **{len(name_freq)}**\n\n")
        if top_names:
            fp.write("### Top strings\n\n")
            fp.write("| count | string |\n|------:|--------|\n")
            for s, c in top_names:
                safe = s.replace("|", "\\|")
                fp.write(f"| {c} | `{safe}` |\n")

        fp.write("\n### Full string → call-site listing\n\n")
        fp.write("| callsite_va | helper_va | string_va | fmix64(first8) | string |\n")
        fp.write("|-------------|-----------|-----------|----------------|--------|\n")
        for r in recovered_strings[:4000]:
            safe = r["string"].replace("|", "\\|")
            fp.write(f"| `0x{r['callsite_va']:x}` | `0x{r['helper_va']:x}` | "
                     f"`0x{r['string_va']:x}` | `0x{r['fmix64_of_first8']:016x}` | "
                     f"`{safe}` |\n")
        if len(recovered_strings) > 4000:
            fp.write(f"\n... ({len(recovered_strings) - 4000} more suppressed)\n")

        fp.write("\n## Matches against noise imm64 pool\n\n")
        fp.write(f"Noise pool size: **{len(noise_pool)}**  \n")
        fp.write(f"Matches: **{len(pool_matches)}**\n\n")
        if pool_matches:
            fp.write("| string | fmix64(first8) | callsite_va |\n")
            fp.write("|--------|----------------|-------------|\n")
            for r in pool_matches:
                safe = r["string"].replace("|", "\\|")
                fp.write(f"| `{safe}` | `0x{r['fmix64_of_first8']:016x}` | `0x{r['callsite_va']:x}` |\n")
        else:
            fp.write("_No direct fmix64(first8_as_LE_u64) matches against the noise pool. "
                     "This does not invalidate Stage 3: the actual hashing routine likely "
                     "consumes the full byte stream of the string (Murmur3/CityHash-style) "
                     "rather than the first 8 bytes alone — a full-stream hash emulation "
                     "is required to compare._\n")

        fp.write("\n## Per-helper caller detail (top 10 helpers)\n\n")
        for hv in sorted(per_helper.keys(),
                         key=lambda h: (-helper_counts[h], h))[:10]:
            v = per_helper[hv]
            fp.write(f"\n### helper `0x{hv:x}` — {v['m1_sites']} M1 sites, "
                     f"{len(v['e8_callers'])} callers\n\n")
            if v["qp_refs"]:
                fp.write("qword-ptr refs (vtable/callback):\n\n")
                for q in v["qp_refs"][:20]:
                    fp.write(f"- `0x{q:x}`\n")
                if len(v["qp_refs"]) > 20:
                    fp.write(f"- ... ({len(v['qp_refs']) - 20} more)\n")
                fp.write("\n")
            fp.write("callers (up to 40):\n\n")
            fp.write("| callsite_va | kind | detail |\n|---|---|---|\n")
            for cva, info in v["classifications"][:40]:
                kind = info.get("kind", "?")
                detail = info.get("string") or info.get("pattern") or ""
                if kind == "imm":
                    detail = f"0x{info['value']:016x}"
                elif kind == "lea_rip":
                    detail = f"target=0x{info['target_va']:x} (not printable)"
                elif kind == "mov_rdata":
                    q = info.get("qword")
                    detail = f"ptr=0x{info['rdata_va']:x}" + (f" -> 0x{q:016x}" if q is not None else "")
                safe = str(detail).replace("|", "\\|")
                fp.write(f"| `0x{cva:x}` | {kind} | `{safe}` |\n")

    print(f"[+] wrote {OUT_MD}")

    # ---- machine-readable summary for the orchestrator.
    print("")
    print("=== RESULT SUMMARY ===")
    print(f"helper_fns           = {len(per_helper)}")
    print(f"total_callers        = {total_callers}")
    print(f"lea_string_callers   = {lea_string_callers}")
    print(f"imm64_callers        = {imm64_callers}")
    print(f"rdata_ptr_callers    = {rdata_ptr_callers}")
    print(f"recovered_api_names  = {len(name_freq)}")
    print(f"hash_pool_matches    = {len(pool_matches)}")
    print(f"top_names            = {top_names[:10]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
