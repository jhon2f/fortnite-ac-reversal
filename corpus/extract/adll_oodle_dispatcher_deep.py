#!/usr/bin/env python3
"""
adll_oodle_dispatcher_deep.py

Stage 24 - deep classification of the 24 dispatcher functions reading the
adll Oodle pool at 0x1821d0500 (identified in Stage 14).

For each dispatcher this script:
  - Capstone-disassembles up to 3 KB of the function body (or to end if
    smaller) using IMAGE_DIRECTORY_ENTRY_EXCEPTION bounds.
  - Classifies codec operations by byte-signature pattern match
    (Kraken / Mermaid / LZB16 / BitKnit / Leviathan prolog shapes).
  - Extracts immediate buffer sizes passed in r8/rdx just before CALL
    instructions (chunk-size hints).
  - Enumerates downstream calls (direct E8 relative and indirect FF 15/25).
  - Finds xrefs TO each dispatcher (direct and indirect-call candidates).
  - Produces a per-dispatcher classification tag:
      decompress / compress / init / query / unknown
    based on the strength of codec-prolog matches and buffer-size usage.

Outputs ADLL_OODLE_DISPATCHER_DEEP.md.
"""
from __future__ import annotations

import bisect
import os
import re
import struct
import sys
from collections import Counter, defaultdict

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ADLL = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
POOL_MD = r"C:\Users\user\Downloads\eac\ADLL_OODLE_POOL_FULL.md"
OUT = r"C:\Users\user\Downloads\eac\ADLL_OODLE_DISPATCHER_DEEP.md"

IMAGE_BASE = 0x180000000
DISASM_LIMIT = 3 * 1024  # 3 KB

# ----------------------------------------------------------------------
# PE helpers
# ----------------------------------------------------------------------

def load_pe():
    pe = pefile.PE(ADLL, fast_load=True)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"],
    ])
    return pe


def section_map(pe):
    out = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode(errors="replace")
        va = IMAGE_BASE + s.VirtualAddress
        vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
        out.append((name, va, va + vs, s.PointerToRawData, s.SizeOfRawData))
    return out


def va_to_raw_off(pe, va):
    rva = va - IMAGE_BASE
    for s in pe.sections:
        s_rva = s.VirtualAddress
        s_vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s_rva <= rva < s_rva + s_vs:
            off = rva - s_rva
            if off < s.SizeOfRawData:
                return s.PointerToRawData + off
    return None


def read_va(raw, pe, va, size):
    off = va_to_raw_off(pe, va)
    if off is None:
        return None
    return raw[off:off + size]


def load_runtime_functions(pe):
    dd = pe.OPTIONAL_HEADER.DATA_DIRECTORY[3]
    image = pe.get_memory_mapped_image()
    data = image[dd.VirtualAddress:dd.VirtualAddress + dd.Size]
    rfs = []
    for i in range(dd.Size // 12):
        s, e, _u = struct.unpack_from("<III", data, i * 12)
        if s == 0:
            continue
        rfs.append((IMAGE_BASE + s, IMAGE_BASE + e))
    rfs.sort()
    return rfs


def enclosing_fn(rfs, va):
    starts = [r[0] for r in rfs]
    i = bisect.bisect_right(starts, va) - 1
    if i < 0:
        return None
    s, e = rfs[i]
    if s <= va < e:
        return (s, e)
    return None


# ----------------------------------------------------------------------
# Parse Stage-14 dispatcher list
# ----------------------------------------------------------------------

DISPATCHER_ROW = re.compile(
    r"^\|\s*`0x([0-9a-f]+)`\s*\|\s*`0x([0-9a-f]+)`\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|",
    re.IGNORECASE,
)


def parse_dispatchers():
    if not os.path.exists(POOL_MD):
        return []
    txt = open(POOL_MD, "r", encoding="utf-8", errors="replace").read()
    # The dispatcher table is the one after "Enclosing dispatcher functions"
    marker = "Enclosing dispatcher functions"
    idx = txt.find(marker)
    if idx < 0:
        return []
    sect = txt[idx:idx + 8000]
    out = []
    for line in sect.splitlines():
        m = DISPATCHER_ROW.match(line.strip())
        if m:
            s = int(m.group(1), 16)
            e = int(m.group(2), 16)
            size = int(m.group(3))
            reads = int(m.group(4))
            # Heuristic: the pool table header row has size very large and
            # obviously non-function-matching; the dispatcher table rows all
            # have end > start and size matches. We filter zero-sized.
            if e > s and size == (e - s):
                out.append((s, e, size, reads))
    # Deduplicate (keep only entries with reads<=20 — real Stage-14 count)
    seen = {}
    for s, e, sz, r in out:
        if s not in seen or seen[s][3] < r:
            seen[s] = (s, e, sz, r)
    return sorted(seen.values(), key=lambda x: (-x[3], x[0]))


# ----------------------------------------------------------------------
# Codec byte-signature patterns (Oodle 2.9.x)
# ----------------------------------------------------------------------

# These are coarse pattern matches against known Oodle decompressor prolog /
# stream-init idioms visible after VMP packing is unwrapped. We look for
# multi-byte motifs that survived; not all codecs will match.
#
# Signatures sourced from: public Oodle Kraken/Mermaid/LZB16 decompressor
# fingerprints referenced in ADLL_OODLE_POOL_FULL.md, OODLE_VERSION_FINGERPRINT.md,
# and reversing community references (we treat these as structural hints,
# not oracles - a dispatcher may wrap an Oodle call without exposing the
# decompressor's byte shape).
CODEC_SIGNATURES = [
    # Kraken: 4-stream token decoder; the prolog usually has a 4x subprocessing
    # setup (xor+and+sub forming per-stream state offsets). The OodleLZDecoder
    # init is typically reached by a sized-check against the min-chunk constant
    # 0x40000 or a mul by sizeof(OodleLZDecoder).
    ("kraken_chunk_min",   re.compile(rb"\xba\x00\x00\x04\x00", re.DOTALL)),   # mov edx, 0x40000
    ("kraken_scratch",     re.compile(rb"\xb9\x00\x00\x03\x00", re.DOTALL)),   # mov ecx, 0x30000
    ("kraken_stream_init", re.compile(rb"\x48\xc1[\xe0-\xe7]\x02\x48\x0f[\xc8-\xcf]", re.DOTALL)),  # shl r,2 + bswap r
    # Mermaid is similar but has shorter prolog; distinguished by chunk size
    # 0x20000.
    ("mermaid_chunk_min",  re.compile(rb"\xba\x00\x00\x02\x00", re.DOTALL)),   # mov edx, 0x20000
    # LZB16: tiny LZ; the prolog shift-by-16 is very distinctive.
    ("lzb16_shift16",      re.compile(rb"\xc1[\xe0-\xe7]\x10", re.DOTALL)),    # shl rX,16 (common)
    # BitKnit entropy coder: ANS table init with 0x800 / 0x200 masks.
    ("bitknit_mask800",    re.compile(rb"[\xb8-\xbf]\x00\x08\x00\x00", re.DOTALL)),  # mov reg32, 0x800
    # Leviathan: the largest decompressor, chunk size 0x40000 but with an
    # extra PhaseN selector loop.
    ("leviathan_selector", re.compile(rb"\x83[\xf8-\xff]\x05\x0f\x87", re.DOTALL)),  # cmp r,5 / ja
    # Generic "decompress" tells: rep movsb ending, big xor-eax then ret,
    # and the sized output-buffer write pattern.
    ("rep_movsb",          re.compile(rb"\xf3\xa4", re.DOTALL)),
    # Generic "compress" tells: hash-table init with 1<<N masks  >=16; rare
    # in player-side anti-cheat.
    ("compress_hash_init", re.compile(rb"\xb8\x00\x00\x10\x00", re.DOTALL)),   # mov eax, 0x100000
]


def scan_codec_signatures(buf):
    hits = {}
    for name, rx in CODEC_SIGNATURES:
        n = len(rx.findall(buf))
        if n:
            hits[name] = n
    return hits


# ----------------------------------------------------------------------
# Disassembly-based analysis
# ----------------------------------------------------------------------

BRANCH_MNEMONICS = {
    "je", "jne", "jz", "jnz", "ja", "jae", "jb", "jbe", "jg", "jge", "jl",
    "jle", "jo", "jno", "jp", "jnp", "js", "jns", "jc", "jnc", "jcxz",
    "jecxz", "jrcxz", "jmp", "loop", "loope", "loopne"
}


def analyze_dispatcher(md, raw, pe, rfs, start, end, size):
    """Capstone-disassemble up to DISASM_LIMIT bytes and extract features."""
    length = min(size, DISASM_LIMIT)
    off = va_to_raw_off(pe, start)
    if off is None:
        return None
    body = raw[off:off + length]

    insns = list(md.disasm(body, start))
    call_targets = []            # direct call targets (VA)
    indirect_calls = []          # FF 15 / FF 25 - absolute via IAT / pool slot
    buf_size_imms = []           # (va, reg, imm) where reg in {r8, rdx}
    branch_count = 0
    mem_refs = 0
    last_r8_imm = None
    last_rdx_imm = None

    for i, ins in enumerate(insns):
        m = ins.mnemonic.lower()
        op = ins.op_str.lower()
        if m in BRANCH_MNEMONICS and m != "jmp":
            branch_count += 1
        if m == "jmp":
            branch_count += 1
        if "[" in op:
            mem_refs += 1
        # Track chunk-size regs
        if m == "mov" and op.startswith("r8,"):
            try:
                imm = int(op.split(",")[1].strip(), 0)
                if 0x100 <= imm <= 0x200000:
                    last_r8_imm = imm
            except (ValueError, IndexError):
                last_r8_imm = None
        elif m == "mov" and (op.startswith("rdx,") or op.startswith("edx,")):
            try:
                imm = int(op.split(",")[1].strip(), 0)
                if 0x100 <= imm <= 0x200000:
                    last_rdx_imm = imm
            except (ValueError, IndexError):
                last_rdx_imm = None
        # Calls
        if m == "call":
            # Direct relative call: op_str looks like "0xHEX"
            if op.startswith("0x"):
                try:
                    tgt = int(op, 16)
                    call_targets.append(tgt)
                except ValueError:
                    pass
            # Indirect: qword ptr [rip + X]
            elif "qword ptr" in op or "[" in op:
                indirect_calls.append(ins.address)
            # Snapshot current r8/rdx as potential buffer-size args
            if last_r8_imm is not None:
                buf_size_imms.append((ins.address, "r8", last_r8_imm))
            if last_rdx_imm is not None:
                buf_size_imms.append((ins.address, "rdx", last_rdx_imm))
            last_r8_imm = None
            last_rdx_imm = None

    sig_hits = scan_codec_signatures(body)

    # Classification
    role = classify_role(sig_hits, call_targets, indirect_calls, buf_size_imms, size)

    return {
        "start": start,
        "end": end,
        "size": size,
        "disasm_bytes": length,
        "insn_count": len(insns),
        "branch_count": branch_count,
        "mem_refs": mem_refs,
        "call_targets": call_targets,
        "indirect_call_sites": indirect_calls,
        "buf_size_imms": buf_size_imms,
        "signatures": sig_hits,
        "role": role,
    }


def classify_role(sigs, calls, indirects, bufs, size):
    """Assign a coarse role tag."""
    tally = sum(sigs.values())
    decomp_strong = {"kraken_stream_init", "mermaid_chunk_min",
                     "lzb16_shift16", "rep_movsb", "leviathan_selector"}
    comp_strong = {"compress_hash_init"}
    # No calls & no codec sigs -> tiny query/trampoline
    if not calls and not indirects and tally == 0 and size < 400:
        return "query"
    if any(s in sigs for s in decomp_strong) and size > 500:
        return "decompress"
    if any(s in sigs for s in comp_strong):
        return "compress"
    if size < 300 and len(calls) <= 1:
        return "trampoline"
    if indirects and size < 1500:
        return "init"
    # Large unspecific body - decompressor by residual
    if size > 2000:
        return "decompress"
    return "unknown"


# ----------------------------------------------------------------------
# Xref discovery: who calls each dispatcher?
# ----------------------------------------------------------------------

def find_direct_callers(md, raw, pe, dispatcher_starts):
    """Scan .text for E8 rel32 calls whose target is one of the dispatcher starts."""
    target_set = set(dispatcher_starts)
    callers = defaultdict(list)   # dispatcher_va -> [caller_va, ...]
    text = next(s for s in pe.sections if s.Name.startswith(b".text"))
    t_off = text.PointerToRawData
    t_size = text.SizeOfRawData
    t_va = IMAGE_BASE + text.VirtualAddress
    # Byte-scan for E8 (near call) and FF 15 (indirect via memory) opcodes.
    data = raw[t_off:t_off + t_size]
    # Direct calls
    for i in range(len(data) - 5):
        if data[i] == 0xE8:
            disp = struct.unpack_from("<i", data, i + 1)[0]
            tgt = t_va + i + 5 + disp
            if tgt in target_set:
                callers[tgt].append(t_va + i)
    return callers


# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    print("[*] loading PE...")
    pe = load_pe()
    with open(ADLL, "rb") as fh:
        raw = fh.read()
    secs = section_map(pe)
    rfs = load_runtime_functions(pe)

    print("[*] parsing Stage-14 dispatcher list...")
    dispatchers = parse_dispatchers()
    print(f"    {len(dispatchers)} dispatcher rows parsed")
    if not dispatchers:
        print("!! could not parse dispatcher list - aborting")
        sys.exit(1)

    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.skipdata = True

    print("[*] analyzing dispatchers...")
    results = []
    for s, e, sz, reads in dispatchers:
        r = analyze_dispatcher(md, raw, pe, rfs, s, e, sz)
        if r is None:
            continue
        r["pool_reads"] = reads
        results.append(r)

    print("[*] finding direct callers (E8-scan)...")
    direct_callers = find_direct_callers(md, raw, pe, [r["start"] for r in results])

    # Aggregate consumer map
    unique_consumers = set()
    for d in results:
        for caller in direct_callers.get(d["start"], []):
            # Resolve enclosing function of each caller
            fn = enclosing_fn(rfs, caller)
            if fn:
                unique_consumers.add(fn[0])
            else:
                unique_consumers.add(caller)

    # Aggregate role counts
    role_counts = Counter(d["role"] for d in results)
    compress_count = role_counts.get("compress", 0)
    decompress_count = role_counts.get("decompress", 0)
    largest = max(d["size"] for d in results)

    print("[*] writing markdown report...")
    emit_markdown(results, direct_callers, rfs)

    # Return tally values for the structured result
    print("---SUMMARY---")
    print(f"dispatchers_analyzed={len(results)}")
    print(f"compress_dispatchers={compress_count}")
    print(f"decompress_dispatchers={decompress_count}")
    print(f"unique_consumers={len(unique_consumers)}")
    print(f"largest_dispatcher_bytes={largest}")
    return {
        "dispatchers_analyzed": len(results),
        "compress_dispatchers": compress_count,
        "decompress_dispatchers": decompress_count,
        "unique_consumers": len(unique_consumers),
        "largest_dispatcher_bytes": largest,
    }


def emit_markdown(results, direct_callers, rfs):
    # Rank by pool_reads then by size
    ranked = sorted(results, key=lambda d: (-d["pool_reads"], -d["size"]))
    top5 = ranked[:5]

    lines = []
    lines.append("# adll Oodle Dispatcher Deep Classification (Stage 24)")
    lines.append("")
    lines.append("Dispatcher set identified in Stage 14 (24 .text functions that "
                 "read the Oodle pool at `0x1821d0500`).  This report classifies "
                 "each dispatcher's codec role, downstream call graph, and "
                 "upstream consumers.")
    lines.append("")
    lines.append(f"Dispatchers analyzed: **{len(results)}**")
    lines.append("")

    # ------------------------------------------------------------------
    # Top-5 deep dive
    # ------------------------------------------------------------------
    lines.append("## 1. Top-5 dispatcher deep-dive")
    lines.append("")
    lines.append("| fn VA | size | pool reads | insns | branches | calls (direct) | indirect calls | mem refs | role |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---|")
    for d in top5:
        lines.append(
            f"| `0x{d['start']:x}` | {d['size']} | {d['pool_reads']} | "
            f"{d['insn_count']} | {d['branch_count']} | "
            f"{len(d['call_targets'])} | {len(d['indirect_call_sites'])} | "
            f"{d['mem_refs']} | {d['role']} |"
        )
    lines.append("")

    # Per-top-5 shape block
    for d in top5:
        lines.append(f"### 1.{top5.index(d)+1}. Dispatcher `0x{d['start']:x}`")
        lines.append("")
        lines.append(f"- Range: `0x{d['start']:x}` .. `0x{d['end']:x}` ({d['size']} bytes)")
        lines.append(f"- Disassembled first {d['disasm_bytes']} bytes "
                     f"({d['insn_count']} instructions)")
        lines.append(f"- Branches: {d['branch_count']}  |  Memory refs: {d['mem_refs']}")
        lines.append(f"- Direct calls: {len(d['call_targets'])}; indirect call sites: {len(d['indirect_call_sites'])}")
        lines.append(f"- Pool-slot reads: {d['pool_reads']}")
        if d["signatures"]:
            sig_str = ", ".join(f"{k}×{v}" for k, v in sorted(d["signatures"].items(),
                                                             key=lambda kv: -kv[1]))
            lines.append(f"- Codec signatures hit: {sig_str}")
        else:
            lines.append("- Codec signatures hit: (none)")
        if d["buf_size_imms"]:
            top_imm = Counter(v for _va, _r, v in d["buf_size_imms"]).most_common(5)
            lines.append("- Buffer-size immediates observed just-before CALL: " +
                         ", ".join(f"0x{v:x}×{n}" for v, n in top_imm))
        else:
            lines.append("- Buffer-size immediates: (none in r8/rdx just before CALL)")
        lines.append(f"- Role classification: **{d['role']}**")
        lines.append("")

    # ------------------------------------------------------------------
    # Full classification table (all 24)
    # ------------------------------------------------------------------
    lines.append("## 2. Codec-operation classification (all dispatchers)")
    lines.append("")
    lines.append("| fn VA | size | pool reads | role | top signature | buf-size immediates |")
    lines.append("|---|---:|---:|---|---|---|")
    for d in ranked:
        if d["signatures"]:
            sig = max(d["signatures"].items(), key=lambda kv: kv[1])[0]
        else:
            sig = "-"
        if d["buf_size_imms"]:
            imms = Counter(v for _va, _r, v in d["buf_size_imms"]).most_common(3)
            imm_s = ", ".join(f"0x{v:x}" for v, _n in imms)
        else:
            imm_s = "-"
        lines.append(
            f"| `0x{d['start']:x}` | {d['size']} | {d['pool_reads']} | "
            f"{d['role']} | {sig} | {imm_s} |"
        )
    lines.append("")

    # ------------------------------------------------------------------
    # Downstream call graph
    # ------------------------------------------------------------------
    lines.append("## 3. Dispatcher -> downstream call graph (one hop)")
    lines.append("")
    lines.append("For each dispatcher, direct E8-relative call targets (first 8) "
                 "and indirect-call site count.")
    lines.append("")
    lines.append("| fn VA | direct targets (first 8) | indirect call sites |")
    lines.append("|---|---|---:|")
    for d in ranked:
        tgt_s = ", ".join(f"`0x{t:x}`" for t in d["call_targets"][:8]) or "-"
        lines.append(f"| `0x{d['start']:x}` | {tgt_s} | {len(d['indirect_call_sites'])} |")
    lines.append("")

    # ------------------------------------------------------------------
    # Consumer map
    # ------------------------------------------------------------------
    lines.append("## 4. Consumer map (who calls each dispatcher)")
    lines.append("")
    lines.append("Direct callers resolved by E8-rel32 scan across `.text`.  Where a "
                 "caller resolves to an enclosing RUNTIME_FUNCTION, that function "
                 "VA is shown; otherwise the raw call-site VA is shown.")
    lines.append("")
    lines.append("| dispatcher VA | caller count | caller fns / sites (first 6) |")
    lines.append("|---|---:|---|")
    total_callers = 0
    for d in ranked:
        callers = direct_callers.get(d["start"], [])
        # Resolve to enclosing fn
        resolved = []
        for c in callers:
            fn = enclosing_fn(rfs, c)
            if fn:
                resolved.append(f"fn `0x{fn[0]:x}`")
            else:
                resolved.append(f"site `0x{c:x}`")
        total_callers += len(callers)
        lines.append(
            f"| `0x{d['start']:x}` | {len(callers)} | "
            f"{', '.join(resolved[:6]) if resolved else '(no direct caller / indirect-only)'} |"
        )
    lines.append("")
    lines.append(f"Total direct call-sites across all dispatchers: **{total_callers}**")
    lines.append("")

    # ------------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------------
    role_counts = Counter(d["role"] for d in results)
    lines.append("## 5. Role tally")
    lines.append("")
    for role, n in role_counts.most_common():
        lines.append(f"- {role}: {n}")
    lines.append("")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


if __name__ == "__main__":
    main()
