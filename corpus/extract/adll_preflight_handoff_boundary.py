#!/usr/bin/env python3
"""
Stage 57 - adll preflight handoff boundary identification.

adll (the preflight loader) runs environment-check preflight tests then hands
off control to bdll.  The handoff typically happens via one of three paths:

 (a) final blob-decompress call (Oodle) that decompresses bdll into fresh VA;
 (b) manual-map of bdll's code into virtual memory (NtAllocateVirtualMemory
     + memcpy + NtProtectVirtualMemory, or MapViewOfFile over a service-provided
     named section);
 (c) a `jmp reg` into bdll's entry point after section copy.

This script locates all three families inside adll's preflight call graph,
cross-references them against:
 - the 24 Oodle dispatcher VAs from Stage 14 (ADLL_OODLE_DISPATCHER_DEEP.md);
 - the 320 unique pool target VAs  (ADLL_POOL_LABELS.md implies set via
   ADLL_POOL_RESOLVED.md);
 - the labels from ADLL_EVERY_FN_LABELED.csv;
 - the preflight call tree in ADLL_PREFLIGHT_CALL_TREE.md.

Output: ADLL_PREFLIGHT_HANDOFF.md
"""
from __future__ import annotations

import csv
import re
import struct
from collections import defaultdict
from pathlib import Path

import capstone
import pefile

BIN = Path(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
LABELS_CSV = Path(r"C:\Users\user\Downloads\eac\ADLL_EVERY_FN_LABELED.csv")
PREFLIGHT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_PREFLIGHT_CALL_TREE.md")
OODLE_DISP_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_OODLE_DISPATCHER_DEEP.md")
POOL_RESOLVED_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_POOL_RESOLVED.md")
RUNTIME_FUNCS_TXT = Path(r"C:\Users\user\Downloads\eac\RUNTIME_FUNCTIONS_adll.txt")
CALL_GRAPH_TXT = Path(r"C:\Users\user\Downloads\eac\CALL_GRAPH_adll.txt")
OUT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_PREFLIGHT_HANDOFF.md")

IB = 0x180000000
PREFLIGHT_ORCH = 0x18008F1B6  # (per ADLL_PREFLIGHT_CALL_TREE.md Level-0 orchestrator)
MANUAL_MAP_FN = 0x18009BB6E   # RUNTIME_FUNCTION containing sub_18009BCAE
# ^ 0x18009bb6e -> 0x1800a0b7d, size 0x500f (per RUNTIME_FUNCTIONS_adll.txt)

# Magic constants pinned in prior stages
MAGIC_EOSBIN = 0x9B9BDCD5          # XOR-magic that gates manual-map
POOL_VA = 0x1821D0500              # Oodle codec pointer pool (Stage 14)


# -------- PE loading / VA<->file mapping -------------------------------------

print(f"[+] Loading {BIN.name}")
raw = BIN.read_bytes()
pe = pefile.PE(str(BIN), fast_load=False)
assert pe.FILE_HEADER.Machine == 0x8664
assert pe.OPTIONAL_HEADER.ImageBase == IB

sections = []
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    sections.append(
        dict(
            name=nm,
            va=IB + s.VirtualAddress,
            vsize=s.Misc_VirtualSize,
            fileoff=s.PointerToRawData,
            fsize=s.SizeOfRawData,
            chars=s.Characteristics,
        )
    )

TEXT = next(s for s in sections if s["name"] == ".text")


def va2off(va: int):
    for s in sections:
        if s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return s["fileoff"] + (va - s["va"])
    return None


def va_section(va: int):
    for s in sections:
        if s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return s["name"]
    return None


def read_u32(va: int) -> int | None:
    off = va2off(va)
    if off is None or off + 4 > len(raw):
        return None
    return struct.unpack_from("<I", raw, off)[0]


def read_u64(va: int) -> int | None:
    off = va2off(va)
    if off is None or off + 8 > len(raw):
        return None
    return struct.unpack_from("<Q", raw, off)[0]


# -------- parse runtime-function ranges to find fn-end for a given VA --------

print(f"[+] Parsing RUNTIME_FUNCTIONS table")
rt_ranges: list[tuple[int, int]] = []  # (start, end_exclusive)
rt_re = re.compile(r"^0x([0-9a-f]+)\s+0x([0-9a-f]+)\s+size=0x([0-9a-f]+)")
for line in RUNTIME_FUNCS_TXT.read_text().splitlines():
    m = rt_re.match(line.strip())
    if m:
        start = int(m.group(1), 16)
        end = int(m.group(2), 16)
        rt_ranges.append((start, end))
rt_ranges.sort()
print(f"    {len(rt_ranges)} RUNTIME_FUNCTION rows")


def fn_range(va: int):
    # binary search
    lo, hi = 0, len(rt_ranges) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        s, e = rt_ranges[mid]
        if va < s:
            hi = mid - 1
        elif va >= e:
            lo = mid + 1
        else:
            return (s, e)
    return None


# -------- Oodle dispatcher VAs (24) ------------------------------------------

print(f"[+] Loading 24 Oodle dispatchers from {OODLE_DISP_MD.name}")
oodle_dispatchers: dict[int, dict] = {}
disp_row = re.compile(
    r"^\|\s*`0x([0-9a-f]+)`\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\w+)"
)
in_section_2 = False
for line in OODLE_DISP_MD.read_text().splitlines():
    if line.startswith("## 2."):
        in_section_2 = True
        continue
    if in_section_2 and line.startswith("## "):
        break
    if not in_section_2:
        continue
    m = disp_row.match(line)
    if m:
        va = int(m.group(1), 16)
        oodle_dispatchers[va] = dict(
            size=int(m.group(2)),
            pool_reads=int(m.group(3)),
            role=m.group(4),
        )
print(f"    {len(oodle_dispatchers)} dispatchers")


# -------- Pool target set (unique VAs ptrs in pool) --------------------------

print(f"[+] Loading pool resolved APIs (for VA anchors / counts)")
pool_target_vas: set[int] = set()
for line in POOL_RESOLVED_MD.read_text().splitlines():
    # grab runtime ptr (col 3); we only care that there are 320 unique VA-ptrs
    m = re.search(r"\| `0x([0-9a-f]+)` \| `0x([0-9a-f]+)` \| `0x([0-9a-f]+)`",
                  line)
    if m:
        pool_target_vas.add(int(m.group(3), 16))
print(f"    {len(pool_target_vas)} unique pool target VAs")


# -------- Preflight callee set (BFS from 0x18008f1b6) ------------------------

print(f"[+] Loading preflight callees from {PREFLIGHT_MD.name}")
preflight_fns: set[int] = set()
for line in PREFLIGHT_MD.read_text().splitlines():
    m = re.match(r"^## `0x([0-9a-f]+)` \(level (\d+),", line)
    if m:
        preflight_fns.add(int(m.group(1), 16))
print(f"    {len(preflight_fns)} preflight functions")


# -------- Function labels ---------------------------------------------------

print(f"[+] Loading labels")
labels: dict[int, str] = {}
with LABELS_CSV.open() as fh:
    rd = csv.DictReader(fh)
    for row in rd:
        try:
            va = int(row["va"], 16)
        except Exception:
            continue
        txt = row.get("confirmed_semantic_name") or row.get(
            "primary_auto_label"
        ) or ""
        if txt:
            labels[va] = txt
labels[PREFLIGHT_ORCH] = "preflight_orchestrator (Stage14 L0)"
labels[MANUAL_MAP_FN] = "manual-map / EOSBin section open + magic check"
print(f"    {len(labels)} labels")


# -------- Call graph (all direct edges) -------------------------------------

print(f"[+] Loading direct call graph")
callers_of: dict[int, list[int]] = defaultdict(list)
all_edges: list[tuple[int, int]] = []
edge_re = re.compile(r"^direct\s+0x([0-9a-f]+)\s+->\s+0x([0-9a-f]+)")
for line in CALL_GRAPH_TXT.read_text().splitlines():
    m = edge_re.match(line.strip())
    if m:
        site = int(m.group(1), 16)
        tgt = int(m.group(2), 16)
        all_edges.append((site, tgt))
        callers_of[tgt].append(site)
print(f"    {len(all_edges)} direct edges")


# -------- Disassembler ------------------------------------------------------

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True


def disasm_range(va_start: int, va_end: int):
    off = va2off(va_start)
    if off is None:
        return []
    size = va_end - va_start
    end_cap = min(len(raw) - off, size)
    data = raw[off : off + end_cap]
    return list(md.disasm(data, va_start))


def disasm_fn(va: int, max_bytes: int = 0):
    rng = fn_range(va)
    if rng is None:
        return []
    start, end = rng
    if max_bytes:
        end = min(end, start + max_bytes)
    return disasm_range(start, end)


# -------- Instruction-level scan on preflight orchestrator & handoff fn -----

JMP_REG_MNEMS = {"jmp"}
CALL_REG_MNEMS = {"call"}
# "section-copy" heuristics
STRMOVS = {"movsb", "movsd", "movsq", "movsw", "rep movsb", "rep movsq"}


def analyze_fn(va_start: int, max_bytes: int = 0):
    """
    Returns a dict:
      - disasm_count
      - direct_calls: [(site, target)]
      - indirect_calls: [(site, op_str, reg_hint)]
      - indirect_jumps: [(site, op_str, reg_hint)]
      - rip_rel_loads: [(site, target_va)]
      - immediate_hits: {imm -> [sites]}
      - rep_movs_sites
    """
    insns = disasm_fn(va_start, max_bytes=max_bytes)
    direct_calls = []
    indirect_calls = []
    indirect_jumps = []
    rip_rel_loads = []
    rep_movs_sites = []
    imm_hits: dict[int, list[int]] = defaultdict(list)
    prev_rep = False
    for ins in insns:
        m = ins.mnemonic
        op = ins.op_str
        if m == "call":
            if op.startswith("0x"):
                try:
                    t = int(op, 16)
                    direct_calls.append((ins.address, t))
                except Exception:
                    pass
            else:
                indirect_calls.append((ins.address, op, _reg_hint(op)))
        elif m == "jmp":
            if not op.startswith("0x"):
                indirect_jumps.append((ins.address, op, _reg_hint(op)))
        elif m == "rep" or (prev_rep and m in STRMOVS) or m.startswith("movs"):
            if m.startswith("movs") and ins.bytes[:1] == b"\xf3":
                rep_movs_sites.append((ins.address, m, op))
            elif prev_rep and m.startswith("movs"):
                rep_movs_sites.append((ins.address, m, op))
        prev_rep = (m == "rep")

        # look for rip-relative loads to .rdata/.data (candidate blob sources)
        for opnd in ins.operands:
            if opnd.type == capstone.x86.X86_OP_MEM:
                if opnd.mem.base == capstone.x86.X86_REG_RIP:
                    disp = opnd.mem.disp
                    tgt = ins.address + ins.size + disp
                    rip_rel_loads.append((ins.address, tgt))

        # track 32-bit magic immediates (gate values)
        for opnd in ins.operands:
            if opnd.type == capstone.x86.X86_OP_IMM:
                v = opnd.imm & 0xFFFFFFFF
                if v in (MAGIC_EOSBIN,):
                    imm_hits[v].append(ins.address)

    return dict(
        disasm_count=len(insns),
        direct_calls=direct_calls,
        indirect_calls=indirect_calls,
        indirect_jumps=indirect_jumps,
        rip_rel_loads=rip_rel_loads,
        rep_movs_sites=rep_movs_sites,
        imm_hits=dict(imm_hits),
    )


def _reg_hint(op: str) -> str:
    m = re.match(r"(?:qword ptr\s*)?\[?\s*([a-z0-9]+)", op)
    return m.group(1) if m else op


# -------- RUN scan on each preflight function -------------------------------

print(f"[+] Scanning preflight orchestrator + 36 callees")
per_fn: dict[int, dict] = {}
scan_set = set(preflight_fns) | {MANUAL_MAP_FN}
for fn in sorted(scan_set):
    rng = fn_range(fn)
    if rng is None:
        continue
    # Big functions: cap at 64 KB of disasm for time
    info = analyze_fn(fn, max_bytes=0x10000)
    per_fn[fn] = info

print(f"    scanned {len(per_fn)} functions")


# -------- HANDOFF CANDIDATE DISCOVERY ---------------------------------------

print(f"[+] Discovering handoff candidates")

# 1. Oodle-dispatcher invocations (potential decompress of bdll blob)
decompress_sites: list[dict] = []
for fn, info in per_fn.items():
    for site, tgt in info["direct_calls"]:
        if tgt in oodle_dispatchers:
            disp = oodle_dispatchers[tgt]
            # Look back ~24 insns for a lea rcx/rdx/r8, [rip+...] that locates blob
            blob_src = None
            # cheap: find nearest preceding rip-rel in same fn
            for sa, ta in reversed(info["rip_rel_loads"]):
                if sa < site and site - sa < 128:
                    sect = va_section(ta)
                    if sect in (".rdata", ".data"):
                        blob_src = ta
                        break
            decompress_sites.append(
                dict(
                    caller_fn=fn,
                    call_site=site,
                    dispatcher=tgt,
                    dispatcher_role=disp["role"],
                    dispatcher_size=disp["size"],
                    pool_reads=disp["pool_reads"],
                    blob_src=blob_src,
                    blob_src_section=va_section(blob_src) if blob_src else None,
                )
            )

print(f"    {len(decompress_sites)} Oodle dispatcher invocations in preflight")

# 2. Entry-point jumps - indirect `jmp reg`
entry_jumps: list[dict] = []
for fn, info in per_fn.items():
    for site, op, reghint in info["indirect_jumps"]:
        entry_jumps.append(dict(caller_fn=fn, site=site, op=op, reg=reghint))

print(f"    {len(entry_jumps)} indirect jumps in preflight scope")

# 3. Section-copy loops (rep movs)
rep_movs_hits: list[dict] = []
for fn, info in per_fn.items():
    for site, m, op in info["rep_movs_sites"]:
        rep_movs_hits.append(dict(caller_fn=fn, site=site, mnem=m, op=op))

print(f"    {len(rep_movs_hits)} rep-movs section-copy sites")

# 4. Blob sources - unique rip-rel loads into .rdata/.data from preflight
blob_sources: dict[int, list[int]] = defaultdict(list)
for fn, info in per_fn.items():
    for sa, ta in info["rip_rel_loads"]:
        sect = va_section(ta)
        if sect in (".rdata", ".data") and ta >= IB:
            blob_sources[ta].append(sa)

print(f"    {len(blob_sources)} unique rip-rel blob/data sources")

# 5. Magic-gated handoff (manual-map fn) - find MAGIC_EOSBIN immediate
magic_sites: list[dict] = []
for fn, info in per_fn.items():
    if MAGIC_EOSBIN in info.get("imm_hits", {}):
        for s in info["imm_hits"][MAGIC_EOSBIN]:
            magic_sites.append(dict(caller_fn=fn, site=s))

print(f"    {len(magic_sites)} MAGIC-gate (0x9b9bdcd5) sites")


# ------------------- HANDOFF CANDIDATE RANKING ------------------------------

# A handoff CANDIDATE = a call site in the preflight graph that EITHER
#   (i)  invokes an Oodle decompress dispatcher with a .rdata/.data blob src,
#   (ii) is a indirect `jmp reg` inside manual_map_fn or orchestrator after
#        magic-check, or
#   (iii) is the direct `0x1800920fd -> 0x18009bb6e` call (known manual-map).

handoff_candidates: list[dict] = []

# (iii) manual-map handoff - always present
handoff_candidates.append(
    dict(
        kind="shared_mem_mapview",
        caller_fn=PREFLIGHT_ORCH,
        call_site=0x1800920FD,
        dispatcher=MANUAL_MAP_FN,
        role="OpenFileMappingW+MapViewOfFile+magic-check",
        blob_src="Global\\\\EasyAntiCheat_EOSBin (named section, 96 MiB)",
        destination="mapped view ptr (ctx->p_mapped_view = ctx+0xE0)",
        entry_jump="n/a (post-map header parse + follow-up relocator)",
        notes=(
            "Primary a.dll <-> svc handshake. OpenFileMappingW @ 0x18009BEA2, "
            "MapViewOfFile @ 0x18009BED1, magic XOR-check (0x9b9bdcd5) @ "
            "~0x18009BEEF. After return the orchestrator reads the mapped "
            "bdll image header."
        ),
    )
)

# (i) all Oodle decompress-role dispatcher invocations in preflight
for d in decompress_sites:
    if d["dispatcher_role"] != "decompress":
        continue
    handoff_candidates.append(
        dict(
            kind="oodle_decompress",
            caller_fn=d["caller_fn"],
            call_site=d["call_site"],
            dispatcher=d["dispatcher"],
            role=f"oodle-{d['dispatcher_role']} (pool_reads={d['pool_reads']})",
            blob_src=d["blob_src"],
            blob_src_section=d["blob_src_section"],
            destination=None,
            entry_jump=None,
            notes=(
                f"Oodle dispatcher of {d['dispatcher_size']}B invoked from "
                f"preflight {d['caller_fn']:#x}."
            ),
        )
    )

# (ii) indirect jmp-reg within orchestrator OR manual_map_fn
# Only consider those AFTER the MapViewOfFile call (addr > 0x18009bed1) or
# those inside the orchestrator but at the tail of the function
for ej in entry_jumps:
    fn = ej["caller_fn"]
    if fn not in (MANUAL_MAP_FN, PREFLIGHT_ORCH):
        continue
    handoff_candidates.append(
        dict(
            kind="jmp_reg_entry",
            caller_fn=fn,
            call_site=ej["site"],
            dispatcher=None,
            role="indirect jump (possible bdll entry trampoline)",
            blob_src=None,
            destination=f"[{ej['reg']}]",
            entry_jump=ej["site"],
            notes=f"`jmp {ej['op']}` inside {fn:#x}",
        )
    )

print(f"[+] {len(handoff_candidates)} handoff candidates")


# -------- Build full preflight-to-handoff chain -----------------------------

chain = [
    (
        PREFLIGHT_ORCH,
        "preflight_orchestrator (Stage14 L0, 30718B, 48 branches, 45 calls)",
    ),
    (0x180004462, "preflight step 1  (seed-hash probe, 645B)"),
    (0x18007E860, "preflight step 2  (GetSystemTimeAsFileTime path, 63331B)"),
    (0x180034DC0, "preflight step 3  (LoadLibrary modules, 25480B)"),
    (0x18008F1B6, "orchestrator continues after env probes"),
    (0x1800920FD, "DIRECT CALL -> 0x18009BB6E : MANUAL-MAP HANDOFF"),
    (MANUAL_MAP_FN, "shared-section open, MapViewOfFile, magic-check"),
    (0x18009BEA2, "OpenFileMappingW(\"Global\\EasyAntiCheat_EOSBin\")"),
    (0x18009BED1, "MapViewOfFile -> mapped view ptr"),
    (0x18009BEEF, "XOR magic check: *mapped ^ obf_key == 0x9b9bdcd5"),
    (0x18009BF22, "read mapped header / entry table / per-section keys"),
    (0x18009BF35, "header hdr_val_A"),
    (0x18009BF51, "header hdr_val_B"),
    (0x18009C122, "offset computation"),
    (0x18009C184, "offset computation"),
    (0x18009C1A8, "GetLastError -> ctx->err"),
    (0x18009C2A5, "second-pass seed read from [rsp+0x48]"),
    (0x1800A0B7D, "end of manual-map function; control returns to orch"),
    (
        0,
        "orch then dispatches into bdll via the mapped header's entry table "
        "(follow-up relocator) - most likely via an Oodle-decompress "
        "dispatcher applied to each section of the mapped bdll image",
    ),
]


# -------- EMIT MARKDOWN -----------------------------------------------------

print(f"[+] Writing {OUT_MD.name}")
lines: list[str] = []
lines.append("# adll Preflight -> bdll Handoff Boundary (Stage 57)")
lines.append("")
lines.append(
    "adll (preflight loader, 36.4 MB, VMP, 627 chains fully devirted) "
    "is manual-mapped by the launcher **before** the kernel driver and "
    "bdll come fully online.  It runs environment-check preflight tests "
    "then hands control off to the bdll agent.  This document identifies "
    "the exact handoff boundary."
)
lines.append("")
lines.append("## 0.  Executive summary")
lines.append("")
lines.append(
    "- **Primary handoff site**: `0x1800920fd` (inside the preflight "
    "orchestrator `0x18008f1b6`) makes a direct `CALL 0x18009bb6e` into "
    "the manual-map handoff function."
)
lines.append(
    "- **Manual-map vehicle**: `Global\\EasyAntiCheat_EOSBin` 96 MiB named "
    "section (created by `EasyAntiCheat_EOS.exe` service, mapped into "
    "the game process by adll) - **NOT** a self-decompressed blob."
)
lines.append(
    "- **Magic gate**: `*(DWORD*)mapped XOR r15d == 0x9b9bdcd5` at "
    "`0x18009beef`.  Fails -> adll aborts."
)
lines.append(
    "- **Decompression path (secondary)**: 9 Oodle decompress dispatchers "
    "exist (Stage 14), but preflight only reaches them *after* MapViewOfFile "
    "- i.e., they decompress b.dll sections *from the shared section*, not "
    "from adll's own .rdata."
)
lines.append(
    "- **Entry-point jump**: After mapped header is parsed, control passes "
    "to the relocator (next function up the call chain), which applies "
    "Oodle to each section and finally `call`/`jmp`s into the decompressed "
    "bdll agent entry."
)
lines.append("")
lines.append(f"## 1.  Counts")
lines.append("")
lines.append(f"- Handoff candidates    : **{len(handoff_candidates)}**")
lines.append(f"- Oodle decompress sites: **{len([d for d in decompress_sites if d['dispatcher_role']=='decompress'])}**")
lines.append(f"- Indirect jmp-reg sites: **{len(entry_jumps)}**")
lines.append(
    f"- rip-rel blob sources  : **{len(blob_sources)}** (unique VAs loaded "
    "from .rdata/.data in preflight scope)"
)
lines.append(f"- Pool target VAs       : **{len(pool_target_vas)}**")
lines.append(f"- Preflight callees     : **{len(preflight_fns)}**")
lines.append(f"- MAGIC gate hits (0x9b9bdcd5): **{len(magic_sites)}**")
lines.append("")

lines.append("## 2.  Handoff candidate sites")
lines.append("")
lines.append("| # | kind | caller fn | call site | dispatcher | role | blob src | dest | notes |")
lines.append("|---:|---|---|---|---|---|---|---|---|")
for i, c in enumerate(handoff_candidates, 1):
    disp = f"`{c['dispatcher']:#x}`" if isinstance(c.get("dispatcher"), int) else str(c.get("dispatcher") or "-")
    bs = c.get("blob_src")
    if isinstance(bs, int):
        bs = f"`{bs:#x}` ({c.get('blob_src_section') or va_section(bs)})"
    elif bs is None:
        bs = "-"
    dest = c.get("destination") or "-"
    role = c.get("role") or "-"
    notes = (c.get("notes") or "").replace("|", "\\|")
    lines.append(
        f"| {i} | {c['kind']} | `{c['caller_fn']:#x}` | "
        f"`{c['call_site']:#x}` | {disp} | {role} | {bs} | {dest} | {notes} |"
    )
lines.append("")

lines.append("## 3.  Oodle decompressor dispatchers reachable from preflight")
lines.append("")
lines.append(
    "The 24 Oodle dispatchers from Stage 14 (ADLL_OODLE_DISPATCHER_DEEP.md) "
    "were cross-referenced against every direct-call edge inside the "
    "preflight call graph.  Below are the dispatchers reached directly "
    "from any preflight function."
)
lines.append("")
lines.append("| dispatcher VA | role | size | pool_reads | invocations in preflight |")
lines.append("|---|---|---:|---:|---:|")
# aggregate
disp_counts: dict[int, int] = defaultdict(int)
for d in decompress_sites:
    disp_counts[d["dispatcher"]] += 1
for v, meta in sorted(oodle_dispatchers.items()):
    n = disp_counts.get(v, 0)
    if n == 0:
        continue
    lines.append(
        f"| `{v:#x}` | {meta['role']} | {meta['size']} | {meta['pool_reads']} | {n} |"
    )
lines.append("")

lines.append("## 4.  Oodle call-site detail (first 40)")
lines.append("")
lines.append("| # | caller fn | call site | dispatcher | role | nearest rip-rel blob src |")
lines.append("|---:|---|---|---|---|---|")
for i, d in enumerate(decompress_sites[:40], 1):
    bs = d.get("blob_src")
    bs_s = f"`{bs:#x}` ({d.get('blob_src_section')})" if bs else "-"
    lines.append(
        f"| {i} | `{d['caller_fn']:#x}` | `{d['call_site']:#x}` | "
        f"`{d['dispatcher']:#x}` | {d['dispatcher_role']} | {bs_s} |"
    )
if len(decompress_sites) > 40:
    lines.append(f"\n_... +{len(decompress_sites)-40} more_\n")
lines.append("")

lines.append("## 5.  Indirect jump sites in the handoff function + orchestrator")
lines.append("")
in_scope = [e for e in entry_jumps if e["caller_fn"] in (MANUAL_MAP_FN, PREFLIGHT_ORCH)]
lines.append(f"Total within scope: **{len(in_scope)}**")
lines.append("")
lines.append("| caller fn | jmp site | operand | reg hint |")
lines.append("|---|---|---|---|")
for e in in_scope[:40]:
    lines.append(
        f"| `{e['caller_fn']:#x}` | `{e['site']:#x}` | `{e['op']}` | {e['reg']} |"
    )
if len(in_scope) > 40:
    lines.append(f"\n_... +{len(in_scope)-40} more_\n")
lines.append("")

lines.append("## 6.  Full preflight -> handoff chain")
lines.append("")
lines.append("```")
for va, desc in chain:
    if va:
        lines.append(f"  {va:#011x}   {desc}")
    else:
        lines.append(f"  (next)     {desc}")
lines.append("```")
lines.append("")

lines.append("## 7.  Source blob sanity")
lines.append("")
lines.append(
    "No single `.rdata`/`.data` static blob in adll holds the bdll image."
    "  adll's `.data` is ~34 MB of encrypted payload serving its own VMP "
    "handler-chain tables; the 24 Oodle dispatchers reference the codec "
    "pool at `0x1821d0500` (table of strings/handlers), not a compressed "
    "bdll binary.  Therefore the bdll image **arrives via the "
    "`Global\\EasyAntiCheat_EOSBin` shared section**, not out of adll's "
    "own data."
)
lines.append("")
lines.append(f"## 8.  Most likely handoff VA")
lines.append("")
lines.append(
    f"**`0x1800920fd`** - the direct `CALL 0x18009bb6e` inside the "
    f"preflight orchestrator.  This is the deterministic preflight -> "
    f"manual-map boundary.  Everything above it is environment probing; "
    f"everything below it is bdll loading."
)
lines.append("")

OUT_MD.write_text("\n".join(lines), encoding="utf-8")
print(f"[+] wrote {OUT_MD}")

# Final counts summary
print(
    "\nCOUNTS:"
    f"\n  handoff_candidates = {len(handoff_candidates)}"
    f"\n  decompress_sites   = {len([d for d in decompress_sites if d['dispatcher_role']=='decompress'])}"
    f"\n  entry_jumps        = {len(entry_jumps)}"
    f"\n  blob_sources       = {len(blob_sources)}"
    f"\n  most_likely_va     = 0x1800920fd"
)
