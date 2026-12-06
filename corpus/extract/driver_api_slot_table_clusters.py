#!/usr/bin/env python3
"""Stage 63 — cluster the 1,902 dyn-resolved API slots by .rdata table base.

Stage 43 found 1,902 unique .rdata QWORD slots used by 882 fmix64-wrapper
functions.  The report labelled them as per-API slots ("1902 scattered").

This stage re-examines the architecture: for each of the 1,902 slots, locate
the enclosing wrapper; for each wrapper, enumerate every `mov reg, qword ptr
[rip+disp32]` whose target lands in `.rdata` (i.e. the pointer-load that
feeds a subsequent `call reg` directly OR via `mov reg, [reg+idx]`-style
table index).  Group slots by contiguous .rdata region so we can decide:

    * 1,902 scattered single-API slots, OR
    * 1,902 slots that are really ENTRIES of a small number of master
      dispatch tables (the architecturally-interesting answer).

Output: C:/Users/user/Downloads/eac/DRIVER_API_SLOT_TABLE_CLUSTERS.md

Pipeline
--------
  1. Load EasyAntiCheat_EOS.sys (AMD64).
  2. Rebuild Stage 43's slot->[(call_site, enclosing_fn)] index (same
     heuristic: `mov reg, [rip+disp]` then `call reg` within the enclosing
     pdata function).
  3. For each wrapper, collect ALL .rdata source VAs loaded via rip-rel.
  4. Group slots into CONTIGUOUS BLOCKS (gap<=0x100 QWORD-adjacent -> same
     table).  For each block compute:  (start_va, end_va, slot_count,
     wrapper_count_covered).
  5. Dump the first 32 raw qwords from each top table.
  6. Honest verdict.
"""
from __future__ import annotations

import os, sys, struct, json, bisect, re
from collections import Counter, defaultdict

import pefile
import capstone

BIN        = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
PDATA_JSON = r"C:/Users/user/Downloads/eac/extract/driver/pdata_funcs.json"
OUT_MD     = r"C:/Users/user/Downloads/eac/DRIVER_API_SLOT_TABLE_CLUSTERS.md"

IMAGE_BASE  = 0x140000000
VMP_BLOB_VA = 0x14038d000

TABLE_GAP   = 0x100    # bytes: bigger gap => new table


def _load_bin():
    pe = pefile.PE(BIN, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    sections = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode(errors="replace")
        va = base + s.VirtualAddress
        vsize = max(s.Misc_VirtualSize, s.SizeOfRawData)
        raw = s.get_data()
        sections.append(dict(name=name, va=va, vsize=vsize, raw=raw,
                              chars=s.Characteristics))
    return pe, base, sections


def _section_by_va(sections, va):
    for s in sections:
        if s["va"] <= va < s["va"] + s["vsize"]:
            return s
    return None


def _read_va(sections, va, n):
    s = _section_by_va(sections, va)
    if s is None:
        return None
    off = va - s["va"]
    if off + n > len(s["raw"]):
        return None
    return s["raw"][off:off+n]


def _is_exec(s):
    return (s["chars"] & 0x20000000) != 0


def native_exec_sections(sections):
    return [s for s in sections if _is_exec(s) and s["va"] != VMP_BLOB_VA]


def load_pdata_fns():
    with open(PDATA_JSON) as f:
        d = json.load(f)
    fns = [(IMAGE_BASE + f["begin_rva"], IMAGE_BASE + f["end_rva"])
           for f in d["functions"]]
    fns.sort()
    return fns


REG_NAME_TO_IDX = {
    "rax": 0, "rcx": 1, "rdx": 2, "rbx": 3, "rsp": 4, "rbp": 5,
    "rsi": 6, "rdi": 7,
    "r8": 8, "r9": 9, "r10": 10, "r11": 11, "r12": 12, "r13": 13,
    "r14": 14, "r15": 15,
}


def rdata_section(sections):
    for s in sections:
        if s["name"] == ".rdata":
            return s
    return None


def in_rdata(rdata, va):
    return rdata["va"] <= va < rdata["va"] + rdata["vsize"]


def scan_wrappers(sections, fns):
    """Walk every native pdata function; collect:
       slot_calls[slot_va] -> list[(call_site_va, enclosing_fn_va)]
       wrapper_sources[fn_va] -> set(rdata_source_va)  (any rip-rel QWORD
                                                       pointer load into
                                                       .rdata within the fn)
    """
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    md.skipdata = True

    rdata = rdata_section(sections)
    assert rdata is not None

    slot_calls      = defaultdict(list)
    wrapper_sources = defaultdict(set)

    for sec in native_exec_sections(sections):
        base = sec["va"]
        raw  = sec["raw"]
        seeds = [(b, e) for (b, e) in fns if base <= b < base + sec["vsize"]]
        for fn_b, fn_e in seeds:
            off = fn_b - base
            size = fn_e - fn_b
            if off < 0 or off + size > len(raw):
                continue
            code = raw[off:off+size]
            last_rip_load = {}      # reg_idx -> slot_va
            for ins in md.disasm(code, fn_b):
                mn = ins.mnemonic
                op = ins.op_str
                if mn == "mov":
                    m = re.match(
                        r"(\w+), qword ptr \[rip ([+-]) 0x([0-9a-f]+)\]$",
                        op)
                    if m:
                        regn = m.group(1)
                        sign = m.group(2)
                        disp = int(m.group(3), 16)
                        if sign == "-":
                            disp = -disp
                        slot = ins.address + ins.size + disp
                        if regn in REG_NAME_TO_IDX:
                            last_rip_load[REG_NAME_TO_IDX[regn]] = slot
                        if in_rdata(rdata, slot):
                            wrapper_sources[fn_b].add(slot)
                        continue
                    # mov reg, anything-else → clobbers rip-rel tracking
                    m2 = re.match(r"(\w+),", op)
                    if m2 and m2.group(1) in REG_NAME_TO_IDX:
                        last_rip_load[REG_NAME_TO_IDX[m2.group(1)]] = None
                    continue
                if mn != "call":
                    continue
                if op.startswith("0x"):
                    continue
                # qword ptr [rip + disp]  -> direct indirect call
                m = re.match(r"qword ptr \[rip ([+-]) 0x([0-9a-f]+)\]$", op)
                if m:
                    sign = m.group(1)
                    disp = int(m.group(2), 16)
                    if sign == "-":
                        disp = -disp
                    slot = ins.address + ins.size + disp
                    slot_calls[slot].append((ins.address, fn_b))
                    continue
                if op in REG_NAME_TO_IDX:
                    slot = last_rip_load.get(REG_NAME_TO_IDX[op])
                    if slot is not None:
                        slot_calls[slot].append((ins.address, fn_b))
                    continue
    return slot_calls, wrapper_sources


def cluster_contiguous(slot_vas, gap=TABLE_GAP):
    """Given a sorted list of VAs, return list of (start, end, members)."""
    clusters = []
    cur = []
    for v in sorted(set(slot_vas)):
        if not cur or v - cur[-1] <= gap:
            cur.append(v)
        else:
            clusters.append((cur[0], cur[-1], cur))
            cur = [v]
    if cur:
        clusters.append((cur[0], cur[-1], cur))
    return clusters


def dump_qwords(sections, va, n=32):
    """Return list of (va, qword, decoded_hint) for N qwords starting at va."""
    out = []
    for i in range(n):
        a = va + 8*i
        buf = _read_va(sections, a, 8)
        if buf is None:
            break
        q = struct.unpack("<Q", buf)[0]
        hint = ""
        if 0x140000000 <= q < 0x141000000:
            # looks like an in-image VA
            tsec = _section_by_va(sections, q)
            hint = f"-> {tsec['name'] if tsec else '?'}"
        out.append((a, q, hint))
    return out


def main():
    pe, base, sections = _load_bin()
    rdata = rdata_section(sections)
    fns = load_pdata_fns()
    print(f"[+] loaded {BIN}, {len(fns)} pdata fns", file=sys.stderr)
    print(f"[+] .rdata: {rdata['va']:#x} .. {rdata['va']+rdata['vsize']:#x}",
          file=sys.stderr)

    slot_calls, wrapper_sources = scan_wrappers(sections, fns)
    print(f"[+] slot_calls: {len(slot_calls)} unique slots",
          file=sys.stderr)
    print(f"[+] wrapper_sources: {len(wrapper_sources)} wrappers",
          file=sys.stderr)

    # Keep only .rdata-resident slots (Stage 43 definition)
    rdata_slots = {s: v for s, v in slot_calls.items() if in_rdata(rdata, s)}
    print(f"[+] .rdata-resident slots: {len(rdata_slots)}", file=sys.stderr)

    # For each slot, compute unique enclosing wrappers
    slot_wrappers = {s: sorted({w for (_, w) in callers})
                     for s, callers in rdata_slots.items()}

    # Wrappers that have >=1 indirect .rdata-slot call
    api_wrappers = set()
    for s, ws in slot_wrappers.items():
        for w in ws:
            api_wrappers.add(w)
    print(f"[+] api_wrappers (slot-callers): {len(api_wrappers)}",
          file=sys.stderr)

    # -------- Cluster .rdata slots into contiguous blocks (master tables)
    clusters = cluster_contiguous(rdata_slots.keys(), gap=TABLE_GAP)
    print(f"[+] contiguous clusters @ gap<={TABLE_GAP:#x}: "
          f"{len(clusters)}", file=sys.stderr)

    # For each cluster, compute: #slots, wrappers that use the cluster
    cluster_info = []
    for start, end, members in clusters:
        mem_set = set(members)
        wrappers = set()
        call_sites = 0
        for s in members:
            for (site, w) in rdata_slots[s]:
                wrappers.add(w)
                call_sites += 1
        cluster_info.append(dict(
            start=start, end=end, slot_count=len(members),
            wrapper_count=len(wrappers),
            call_sites=call_sites,
            span_bytes=end - start + 8,
            members=members,
        ))
    cluster_info.sort(key=lambda c: -c["slot_count"])

    # ----- Top SINGLE SOURCE VAs by wrapper count (each slot_va individually)
    source_wrappers = {s: len(ws) for s, ws in slot_wrappers.items()}
    top_sources = sorted(source_wrappers.items(), key=lambda x: -x[1])

    # -------- Build report
    out = []
    out.append("# Driver — Stage 63: dyn-resolved API slot clustering by "
               ".rdata table base")
    out.append("")
    out.append("Stage 43 recovered **1,902 unique .rdata QWORD slots** used "
               "by **882 fmix64 API-wrapper** functions.  The Stage 43 "
               "verdict was 'each slot is used by exactly one wrapper' — "
               "implying 1,902 scattered single-API slots.")
    out.append("")
    out.append("Stage 63 re-examines the raw .rdata-address distribution.  "
               "If the 1,902 slots are packed into a small number of "
               "contiguous .rdata regions, those regions are **master "
               "dispatch tables** and each slot is an ENTRY of a larger "
               "table, not an independent pointer-slot.")
    out.append("")
    out.append("## 1. Slot inventory")
    out.append("")
    out.append(f"- `.rdata` section:   `{rdata['va']:#x}` .. "
               f"`{rdata['va']+rdata['vsize']:#x}` "
               f"(size `{rdata['vsize']:#x}`)")
    out.append(f"- Unique .rdata slots (slot_calls ∩ .rdata): "
               f"**{len(rdata_slots)}**")
    out.append(f"- Enclosing API-wrapper fns (ever call via any .rdata slot): "
               f"**{len(api_wrappers)}**")
    if rdata_slots:
        vas = sorted(rdata_slots.keys())
        out.append(f"- Slot VA range:  `{vas[0]:#x}` .. `{vas[-1]:#x}`")
        out.append(f"- Slot span:  `{vas[-1] - vas[0]:#x}`  "
                   f"({vas[-1] - vas[0]} bytes = "
                   f"{(vas[-1]-vas[0])//8} qwords)")
    out.append("")
    out.append("## 2. Contiguous .rdata clusters (= candidate master "
               "dispatch tables)")
    out.append("")
    out.append(f"Clustering threshold: any two slot VAs with gap "
               f"`<= {TABLE_GAP:#x}` bytes are considered the same table.")
    out.append("")
    out.append("| rank | table range | span | #slots | #wrappers | "
               "#call-sites | density (slots/qword-span) |")
    out.append("|---:|---|---:|---:|---:|---:|---:|")
    for i, c in enumerate(cluster_info, 1):
        span_q = max(1, c["span_bytes"] // 8)
        density = c["slot_count"] / span_q
        out.append(f"| {i} | `{c['start']:#x}` .. `{c['end']:#x}` | "
                   f"`{c['span_bytes']:#x}` | "
                   f"{c['slot_count']} | {c['wrapper_count']} | "
                   f"{c['call_sites']} | {density:.3f} |")
    out.append("")

    # ----- Per-top-cluster deep inspection
    out.append("## 3. Per-master-table contents (first 32 qwords from "
               ".rdata)")
    out.append("")
    TOP_N = min(5, len(cluster_info))
    for i, c in enumerate(cluster_info[:TOP_N], 1):
        out.append(f"### Table #{i} — `{c['start']:#x}` "
                   f"(span `{c['span_bytes']:#x}`, {c['slot_count']} slots, "
                   f"{c['wrapper_count']} wrappers)")
        out.append("")
        # cluster header - sample a few member slot_vas with their wrappers
        head_members = c["members"][:8]
        out.append("- sample member slots (first 8):")
        for m in head_members:
            ws = slot_wrappers[m]
            out.append(f"    * `{m:#x}`  (wrappers: "
                       f"{', '.join(f'{w:#x}' for w in ws[:3])}"
                       f"{'...' if len(ws)>3 else ''})")
        out.append("")
        out.append("- first 32 qwords of table region (raw .rdata values):")
        out.append("")
        out.append("```")
        qws = dump_qwords(sections, c["start"], 32)
        for a, q, hint in qws:
            marker = " *" if a in rdata_slots else "  "
            out.append(f"  {a:#011x}{marker}  = {q:016x}   {hint}")
        out.append("```")
        out.append("  (*  = slot VA is in Stage 43's 1,902-slot set)")
        out.append("")

    # ----- Honest verdict
    out.append("## 4. Honest verdict")
    out.append("")
    verdict_cluster_count = len([c for c in cluster_info
                                  if c["slot_count"] >= 10])
    biggest = cluster_info[0] if cluster_info else None
    if biggest:
        frac = biggest["slot_count"] / max(1, len(rdata_slots))
    else:
        frac = 0.0
    out.append(f"- Total unique .rdata slots: **{len(rdata_slots)}**")
    out.append(f"- Contiguous .rdata clusters (gap "
               f"`<= {TABLE_GAP:#x}`): **{len(cluster_info)}**")
    out.append(f"- Clusters with >=10 slots (big enough to be called "
               f"'master tables'): **{verdict_cluster_count}**")
    if biggest:
        out.append(f"- Biggest cluster: `{biggest['start']:#x}` .. "
                   f"`{biggest['end']:#x}`, holds "
                   f"**{biggest['slot_count']}** slots "
                   f"(**{frac*100:.1f}% of all 1,902 slots**), "
                   f"covers **{biggest['wrapper_count']}** wrappers.")
    out.append("")
    if verdict_cluster_count <= 5:
        out.append(f"**Verdict:** the 1,902 slots cluster into "
                   f"{verdict_cluster_count} master dispatch "
                   f"table(s).  The architecture is NOT '1,902 scattered "
                   f"independent slots' — it is a small number of large "
                   f"dense dispatch tables with 1,902 ENTRIES across them.")
    else:
        out.append(f"**Verdict:** the 1,902 slots do NOT cluster into "
                   f"a handful of tables.  They form "
                   f"{verdict_cluster_count} distinct contiguous blocks "
                   f"(threshold {TABLE_GAP:#x}).  The 1,902-scattered-slot "
                   f"reading is closer to the truth.")
    out.append("")

    # ----- Top SINGLE sources
    out.append("## 5. Top single `.rdata` sources by wrapper count")
    out.append("")
    out.append("(Each slot_va considered in isolation; wrapper_count = how "
               "many distinct enclosing wrappers call via that slot.)")
    out.append("")
    out.append("| rank | slot_va | #wrappers | #call-sites |")
    out.append("|---:|---|---:|---:|")
    for i, (sv, wc) in enumerate(top_sources[:20], 1):
        cs = len(rdata_slots[sv])
        out.append(f"| {i} | `{sv:#x}` | {wc} | {cs} |")
    out.append("")
    # distribution histogram
    wc_hist = Counter(source_wrappers.values())
    out.append("### Wrappers-per-slot histogram")
    out.append("")
    out.append("| wrappers-per-slot | #slots |")
    out.append("|---:|---:|")
    for k in sorted(wc_hist):
        out.append(f"| {k} | {wc_hist[k]} |")
    out.append("")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    # ------- counts summary
    biggest_sc = cluster_info[0]["slot_count"] if cluster_info else 0
    top_source_wc = top_sources[0][1] if top_sources else 0

    # 3 largest table wrapper counts
    def _sc(i):
        return cluster_info[i]["wrapper_count"] if i < len(cluster_info) else 0
    master_table_count = len([c for c in cluster_info
                               if c["slot_count"] >= 10])

    counts = dict(
        unique_rdata_sources=len(rdata_slots),
        top_source_wrapper_count=top_source_wc,
        largest_table_slots=biggest_sc,
        table_source_1_wrapper_count=_sc(0),
        table_source_2_wrapper_count=_sc(1),
        table_source_3_wrapper_count=_sc(2),
        total_clusters=len(cluster_info),
        api_wrappers=len(api_wrappers),
        master_table_count=master_table_count,
    )
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    main()
