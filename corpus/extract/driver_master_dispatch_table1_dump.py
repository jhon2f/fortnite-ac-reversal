#!/usr/bin/env python3
"""Stage 69 — full dump + classification of driver master dispatch table #1.

Stage 63 identified the primary .rdata master dispatch table spanning
`0x1403137f8` .. `0x140318220` (span `0x4a30`, 1,758 slots, 740 wrappers).
This stage dumps every qword in that region (2,374 qwords = 0x4a30 bytes),
classifies each entry, and cross-references hits against the fmix64
wrapper-function set recovered by Stage 43 / Stage 63.

Entry classes
-------------
  * NULL           - qword == 0 (padding)
  * IN-IMAGE .text - qword in [0x140000000, 0x140600000] & lands in .text
                     (confirmed function entry via pdata lookup -> fn_entry)
  * IN-IMAGE other - in-image VA but lands in .rdata/.data/.pdata/header
  * RUNTIME        - any other qword (dyn-populated at driver init)

Cross-reference
---------------
  For every IN-IMAGE .text entry that lands at a pdata function start, we
  check if that function is in Stage 43 / 63's fmix64 wrapper list.  Match
  means that slot holds a direct pointer to an API resolver wrapper at
  static-load time (rather than NULL or a raw encrypted hash blob).

Output
------
  * `DRIVER_MASTER_DISPATCH_TABLE_1.md`
"""
from __future__ import annotations

import json
import os
import re
import struct
import sys
from collections import Counter, defaultdict

import pefile
import capstone

BIN        = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
PDATA_JSON = r"C:/Users/user/Downloads/eac/extract/driver/pdata_funcs.json"
OUT_MD     = r"C:/Users/user/Downloads/eac/DRIVER_MASTER_DISPATCH_TABLE_1.md"

TABLE_START = 0x1403137f8
TABLE_SPAN  = 0x4a30
N_QWORDS    = TABLE_SPAN // 8            # 0x946 = 2374

IMAGE_BASE  = 0x140000000
IMAGE_HI    = 0x140600000
VMP_BLOB_VA = 0x14038d000
TABLE_GAP   = 0x100


# ---------------------------------------------------------------------------
# PE loader
# ---------------------------------------------------------------------------

def _load_bin():
    pe = pefile.PE(BIN, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    sections = []
    for s in pe.sections:
        name  = s.Name.rstrip(b"\x00").decode(errors="replace")
        va    = base + s.VirtualAddress
        vsize = max(s.Misc_VirtualSize, s.SizeOfRawData)
        raw   = s.get_data()
        sections.append(dict(name=name, va=va, vsize=vsize, raw=raw,
                             raw_ptr=s.PointerToRawData,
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


def _native_exec(sections):
    return [s for s in sections if _is_exec(s) and s["va"] != VMP_BLOB_VA]


def _rdata(sections):
    for s in sections:
        if s["name"] == ".rdata":
            return s
    return None


def _file_offset(sections, va):
    s = _section_by_va(sections, va)
    if s is None:
        return None
    return s["raw_ptr"] + (va - s["va"])


# ---------------------------------------------------------------------------
# pdata helpers
# ---------------------------------------------------------------------------

def load_pdata_fns():
    with open(PDATA_JSON) as f:
        d = json.load(f)
    fns = [(IMAGE_BASE + f["begin_rva"], IMAGE_BASE + f["end_rva"])
           for f in d["functions"]]
    fns.sort()
    starts = sorted({b for (b, _) in fns})
    starts_set = set(starts)
    return fns, starts, starts_set


def enclosing_fn(fns, va):
    """Binary-search fns (sorted by start) for enclosing (b, e)."""
    lo, hi = 0, len(fns)
    best = None
    while lo < hi:
        mid = (lo + hi) // 2
        b, e = fns[mid]
        if b <= va:
            if va < e:
                return (b, e)
            best = (b, e)
            lo = mid + 1
        else:
            hi = mid
    return None


# ---------------------------------------------------------------------------
# wrapper discovery (identical scan as Stage 63)
# ---------------------------------------------------------------------------

REG_NAME_TO_IDX = {
    "rax": 0, "rcx": 1, "rdx": 2, "rbx": 3, "rsp": 4, "rbp": 5,
    "rsi": 6, "rdi": 7,
    "r8": 8, "r9": 9, "r10": 10, "r11": 11, "r12": 12, "r13": 13,
    "r14": 14, "r15": 15,
}


def scan_wrappers(sections, fns):
    """Re-derive the fmix64-wrapper set: every pdata fn that contains at
    least one `mov reg, [rip+disp]` landing in .rdata AND a subsequent
    indirect `call reg` or `call qword [rip+disp]`.

    Returns:
        api_wrappers : set[int]
        slot_wrappers : dict[slot_va] -> set(fn_va)
    """
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    md.skipdata = True

    rdata = _rdata(sections)
    assert rdata is not None

    slot_wrappers = defaultdict(set)
    api_wrappers  = set()

    for sec in _native_exec(sections):
        base = sec["va"]
        raw  = sec["raw"]
        seeds = [(b, e) for (b, e) in fns if base <= b < base + sec["vsize"]]
        for fn_b, fn_e in seeds:
            off  = fn_b - base
            size = fn_e - fn_b
            if off < 0 or off + size > len(raw):
                continue
            code = raw[off:off+size]
            last_rip_load = {}
            for ins in md.disasm(code, fn_b):
                mn = ins.mnemonic
                op = ins.op_str
                if mn == "mov":
                    m = re.match(
                        r"(\w+), qword ptr \[rip ([+-]) 0x([0-9a-f]+)\]$", op)
                    if m:
                        regn = m.group(1)
                        sign = m.group(2)
                        disp = int(m.group(3), 16)
                        if sign == "-":
                            disp = -disp
                        slot = ins.address + ins.size + disp
                        if regn in REG_NAME_TO_IDX:
                            last_rip_load[REG_NAME_TO_IDX[regn]] = slot
                        continue
                    m2 = re.match(r"(\w+),", op)
                    if m2 and m2.group(1) in REG_NAME_TO_IDX:
                        last_rip_load[REG_NAME_TO_IDX[m2.group(1)]] = None
                    continue
                if mn != "call":
                    continue
                if op.startswith("0x"):
                    continue
                m = re.match(r"qword ptr \[rip ([+-]) 0x([0-9a-f]+)\]$", op)
                if m:
                    sign = m.group(1)
                    disp = int(m.group(2), 16)
                    if sign == "-":
                        disp = -disp
                    slot = ins.address + ins.size + disp
                    if rdata["va"] <= slot < rdata["va"] + rdata["vsize"]:
                        slot_wrappers[slot].add(fn_b)
                        api_wrappers.add(fn_b)
                    continue
                if op in REG_NAME_TO_IDX:
                    slot = last_rip_load.get(REG_NAME_TO_IDX[op])
                    if slot is not None and \
                       rdata["va"] <= slot < rdata["va"] + rdata["vsize"]:
                        slot_wrappers[slot].add(fn_b)
                        api_wrappers.add(fn_b)
                    continue
    return api_wrappers, slot_wrappers


# ---------------------------------------------------------------------------
# Main table dump + classification
# ---------------------------------------------------------------------------

def classify_table(sections, fns, starts_set, api_wrappers, slot_wrappers):
    """Walk every qword in TABLE_START..TABLE_START+TABLE_SPAN."""
    entries = []
    file_off = _file_offset(sections, TABLE_START)

    for i in range(N_QWORDS):
        slot_va = TABLE_START + 8 * i
        buf = _read_va(sections, slot_va, 8)
        if buf is None:
            entries.append(dict(
                i=i, slot_va=slot_va, qword=None,
                kind="UNMAPPED",
                target_section=None,
                target_fn=None,
                is_fn_entry=False,
                is_wrapper=False,
                is_slot_user=(slot_va in slot_wrappers),
                users=len(slot_wrappers.get(slot_va, set())),
            ))
            continue
        q = struct.unpack("<Q", buf)[0]
        is_slot_user = slot_va in slot_wrappers
        users = len(slot_wrappers.get(slot_va, set()))

        if q == 0:
            entries.append(dict(
                i=i, slot_va=slot_va, qword=q,
                kind="NULL",
                target_section=None,
                target_fn=None,
                is_fn_entry=False,
                is_wrapper=False,
                is_slot_user=is_slot_user,
                users=users,
            ))
            continue

        if IMAGE_BASE <= q < IMAGE_HI:
            tsec = _section_by_va(sections, q)
            tsec_name = tsec["name"] if tsec else "?"
            if tsec is not None and _is_exec(tsec):
                # .text; confirm via pdata lookup
                enc = enclosing_fn(fns, q)
                is_fn_entry = (q in starts_set)
                target_fn = enc[0] if enc else None
                is_wrapper = (target_fn is not None and
                              target_fn in api_wrappers and
                              is_fn_entry)
                entries.append(dict(
                    i=i, slot_va=slot_va, qword=q,
                    kind="INIMAGE_TEXT",
                    target_section=tsec_name,
                    target_fn=target_fn,
                    is_fn_entry=is_fn_entry,
                    is_wrapper=is_wrapper,
                    is_slot_user=is_slot_user,
                    users=users,
                ))
            else:
                entries.append(dict(
                    i=i, slot_va=slot_va, qword=q,
                    kind="INIMAGE_OTHER",
                    target_section=tsec_name,
                    target_fn=None,
                    is_fn_entry=False,
                    is_wrapper=False,
                    is_slot_user=is_slot_user,
                    users=users,
                ))
            continue

        entries.append(dict(
            i=i, slot_va=slot_va, qword=q,
            kind="RUNTIME",
            target_section=None,
            target_fn=None,
            is_fn_entry=False,
            is_wrapper=False,
            is_slot_user=is_slot_user,
            users=users,
        ))
    return entries, file_off


def contiguous_populated_regions(entries, pred, min_len=2):
    """Return list of (start_idx, end_idx_incl, length) for runs of entries
    matching `pred` (a predicate on an entry dict)."""
    runs = []
    cur_start = None
    for i, e in enumerate(entries):
        if pred(e):
            if cur_start is None:
                cur_start = i
        else:
            if cur_start is not None:
                runs.append((cur_start, i-1, i - cur_start))
                cur_start = None
    if cur_start is not None:
        runs.append((cur_start, len(entries)-1, len(entries) - cur_start))
    return [r for r in runs if r[2] >= min_len]


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    pe, base, sections = _load_bin()
    rdata = _rdata(sections)
    fns, starts, starts_set = load_pdata_fns()
    print(f"[+] loaded {BIN}; {len(fns)} pdata fns", file=sys.stderr)
    print(f"[+] .rdata: {rdata['va']:#x} .. "
          f"{rdata['va']+rdata['vsize']:#x}", file=sys.stderr)

    api_wrappers, slot_wrappers = scan_wrappers(sections, fns)
    print(f"[+] fmix64-wrapper fns rediscovered: {len(api_wrappers)}",
          file=sys.stderr)
    print(f"[+] .rdata slots with wrappers:      {len(slot_wrappers)}",
          file=sys.stderr)

    entries, file_off = classify_table(sections, fns, starts_set,
                                       api_wrappers, slot_wrappers)
    print(f"[+] walked {len(entries)} qwords from "
          f"{TABLE_START:#x} (span {TABLE_SPAN:#x})", file=sys.stderr)
    print(f"[+] file_offset for table start: "
          f"{file_off:#x}", file=sys.stderr)

    # -- Histograms
    kind_hist = Counter(e["kind"] for e in entries)
    inimage_text_fn_entries  = sum(1 for e in entries
                                   if e["kind"] == "INIMAGE_TEXT"
                                   and e["is_fn_entry"])
    inimage_text_nonentry    = sum(1 for e in entries
                                   if e["kind"] == "INIMAGE_TEXT"
                                   and not e["is_fn_entry"])
    inimage_other            = kind_hist.get("INIMAGE_OTHER", 0)
    matched_fmix64_wrappers  = sum(1 for e in entries if e["is_wrapper"])

    # Section distribution for in-image entries
    sec_hist = Counter(e["target_section"] for e in entries
                       if e["kind"] in ("INIMAGE_TEXT", "INIMAGE_OTHER"))

    # Slot-user overlap: entries whose VA is a Stage 63 slot
    slot_user_runtime = sum(1 for e in entries
                            if e["is_slot_user"] and e["kind"] == "RUNTIME")
    slot_user_null    = sum(1 for e in entries
                            if e["is_slot_user"] and e["kind"] == "NULL")
    slot_user_inimg   = sum(1 for e in entries
                            if e["is_slot_user"]
                            and e["kind"].startswith("INIMAGE"))

    # Contiguous populated (non-NULL) runs
    runs = contiguous_populated_regions(
        entries, pred=lambda e: e["kind"] != "NULL" and e["kind"] != "UNMAPPED",
        min_len=1)
    runs_sorted = sorted(runs, key=lambda r: -r[2])[:20]

    # Contiguous runtime-populated runs
    rt_runs = contiguous_populated_regions(
        entries, pred=lambda e: e["kind"] == "RUNTIME", min_len=1)
    rt_runs_sorted = sorted(rt_runs, key=lambda r: -r[2])[:20]

    # Contiguous in-image text fn-entry runs
    fn_runs = contiguous_populated_regions(
        entries,
        pred=lambda e: (e["kind"] == "INIMAGE_TEXT" and e["is_fn_entry"]),
        min_len=1)

    # -- Build report
    out = []
    out.append("# Driver — Stage 69: full dump of master dispatch table #1")
    out.append("")
    out.append(f"- binary:      `{BIN}`")
    out.append(f"- table VA:    `{TABLE_START:#x}` .. "
               f"`{TABLE_START + TABLE_SPAN:#x}`")
    out.append(f"- span:        `{TABLE_SPAN:#x}` bytes = "
               f"{N_QWORDS} qwords")
    out.append(f"- file offset: `{file_off:#x}` (.rdata)")
    out.append("")
    out.append("## 1. Entry classification histogram")
    out.append("")
    out.append("| class | count | pct |")
    out.append("|---|---:|---:|")
    total = len(entries)
    for k in ("NULL", "INIMAGE_TEXT", "INIMAGE_OTHER", "RUNTIME", "UNMAPPED"):
        c = kind_hist.get(k, 0)
        out.append(f"| `{k}` | {c} | {c/total*100:.2f}% |")
    out.append("")
    out.append("### IN-IMAGE sub-breakdown")
    out.append("")
    out.append(f"- `INIMAGE_TEXT` entries that are **pdata function entry "
               f"points**: {inimage_text_fn_entries}")
    out.append(f"- `INIMAGE_TEXT` entries that land **inside** a pdata fn "
               f"body (non-entry): {inimage_text_nonentry}")
    out.append(f"- `INIMAGE_OTHER` entries land in sections: "
               f"{dict(sec_hist)}")
    out.append("")
    out.append("### Stage 43 / 63 fmix64 wrapper cross-reference")
    out.append("")
    out.append(f"- total fmix64 wrapper fns rediscovered: "
               f"**{len(api_wrappers)}**")
    out.append(f"- table entries whose qword value is a "
               f"fmix64-wrapper fn start: **{matched_fmix64_wrappers}**")
    out.append("")
    out.append("> Match means the slot already holds a *static* pointer to "
               "an API-resolver wrapper at image load time.  Any slot that "
               "is NULL or holds obfuscated data at static load will be "
               "written by the dyn-resolver "
               "(MmGetSystemRoutineAddress + fmix64 hash) during "
               "`DriverEntry`.")
    out.append("")
    out.append("### Slot-user overlap (Stage 63 slot-VA set)")
    out.append("")
    out.append("- Stage 63 flagged 1,758 of these 2,374 qwords as call "
               "sources used by fmix64 wrappers.  Static class of those "
               "slot values:")
    out.append(f"    * `RUNTIME`       : {slot_user_runtime}")
    out.append(f"    * `NULL`          : {slot_user_null}")
    out.append(f"    * `INIMAGE_*`     : {slot_user_inimg}")
    out.append("")
    out.append("## 2. 20 largest contiguous populated (non-NULL) regions")
    out.append("")
    out.append("| rank | start idx | start VA | end VA | length | first-kind |")
    out.append("|---:|---:|---|---|---:|---|")
    for rank, (si, ei, ln) in enumerate(runs_sorted, 1):
        sva = entries[si]["slot_va"]
        eva = entries[ei]["slot_va"]
        k0  = entries[si]["kind"]
        out.append(f"| {rank} | {si} | `{sva:#x}` | `{eva:#x}` | {ln} | "
                   f"`{k0}` |")
    out.append("")
    out.append("## 3. 20 largest contiguous RUNTIME-populated runs "
               "(dyn-resolver targets)")
    out.append("")
    out.append("| rank | start idx | start VA | end VA | length |")
    out.append("|---:|---:|---|---|---:|")
    for rank, (si, ei, ln) in enumerate(rt_runs_sorted, 1):
        sva = entries[si]["slot_va"]
        eva = entries[ei]["slot_va"]
        out.append(f"| {rank} | {si} | `{sva:#x}` | `{eva:#x}` | {ln} |")
    out.append("")
    out.append(f"## 4. All IN-IMAGE .text function-entry qwords "
               f"({inimage_text_fn_entries} slots)")
    out.append("")
    if inimage_text_fn_entries == 0:
        out.append("_None.  No raw qword in the table is a static pointer to "
                   "a native .text function entry point — every pointer slot "
                   "is either NULL or will be populated at `DriverEntry` by "
                   "the fmix64-hash dyn-resolver._")
    else:
        out.append("| idx | slot VA | qword | fn_entry | wrapper? |")
        out.append("|---:|---|---|---|:---:|")
        for e in entries:
            if e["kind"] == "INIMAGE_TEXT" and e["is_fn_entry"]:
                mark = "yes" if e["is_wrapper"] else "no"
                out.append(f"| {e['i']} | `{e['slot_va']:#x}` | "
                           f"`{e['qword']:#x}` | "
                           f"`{e['target_fn']:#x}` | {mark} |")
    out.append("")
    out.append(f"## 5. All IN-IMAGE non-.text qwords ({inimage_other} slots)")
    out.append("")
    if inimage_other == 0:
        out.append("_None._")
    else:
        out.append("| idx | slot VA | qword | section |")
        out.append("|---:|---|---|---|")
        for e in entries:
            if e["kind"] == "INIMAGE_OTHER":
                out.append(f"| {e['i']} | `{e['slot_va']:#x}` | "
                           f"`{e['qword']:#x}` | "
                           f"`{e['target_section']}` |")
    out.append("")
    out.append(f"## 6. First 64 qwords of table (verbatim dump)")
    out.append("")
    out.append("```")
    for e in entries[:64]:
        qs = f"{e['qword']:016x}" if e["qword"] is not None else "<unmapped>"
        marker = "*" if e["is_slot_user"] else " "
        extra = ""
        if e["kind"] == "INIMAGE_TEXT":
            extra = (f" -> .text (fn_entry={bool(e['is_fn_entry'])}, "
                     f"wrapper={bool(e['is_wrapper'])})")
        elif e["kind"] == "INIMAGE_OTHER":
            extra = f" -> {e['target_section']}"
        elif e["kind"] == "NULL":
            extra = "  [NULL]"
        else:
            extra = "  [RUNTIME]"
        out.append(f"  idx {e['i']:4d}  {e['slot_va']:#011x} {marker}  "
                   f"= {qs}{extra}")
    out.append("```")
    out.append("")
    out.append(f"## 7. Last 32 qwords of table (verbatim dump)")
    out.append("")
    out.append("```")
    for e in entries[-32:]:
        qs = f"{e['qword']:016x}" if e["qword"] is not None else "<unmapped>"
        marker = "*" if e["is_slot_user"] else " "
        extra = ""
        if e["kind"] == "INIMAGE_TEXT":
            extra = (f" -> .text (fn_entry={bool(e['is_fn_entry'])}, "
                     f"wrapper={bool(e['is_wrapper'])})")
        elif e["kind"] == "INIMAGE_OTHER":
            extra = f" -> {e['target_section']}"
        elif e["kind"] == "NULL":
            extra = "  [NULL]"
        else:
            extra = "  [RUNTIME]"
        out.append(f"  idx {e['i']:4d}  {e['slot_va']:#011x} {marker}  "
                   f"= {qs}{extra}")
    out.append("```")
    out.append("")
    out.append("## 8. Verdict / table role")
    out.append("")
    if matched_fmix64_wrappers == 0 and inimage_text_fn_entries == 0:
        role = ("Table is a block of **obfuscated / runtime-populated slots**. "
                "At static image-load time it contains no direct pointers to "
                "driver code.  Each non-NULL qword is either an encrypted "
                "pointer blob or a pre-computed fmix64 API-name hash; the "
                "slot will be overwritten by the dyn-resolver "
                "(`MmGetSystemRoutineAddress` + fmix64) during `DriverEntry`.")
    elif matched_fmix64_wrappers == 0 and inimage_text_fn_entries > 0:
        role = (f"Table is a **mixed function-pointer / obfuscated-hash "
                f"region**.  {inimage_text_fn_entries} slots statically hold "
                f"in-image .text function-entry pointers; the remaining "
                f"{kind_hist.get('RUNTIME',0)} runtime-populated slots are "
                f"resolved at `DriverEntry`.")
    else:
        role = (f"Table holds at least {matched_fmix64_wrappers} direct "
                f"pointers to fmix64 API-resolver wrappers alongside "
                f"obfuscated / runtime slots.")
    out.append(role)
    out.append("")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    # -- counts summary
    summary = dict(
        table_entries_total       = total,
        null_entries              = kind_hist.get("NULL", 0),
        inimage_fn_entries        = inimage_text_fn_entries,
        inimage_other_entries     = inimage_other + inimage_text_nonentry,
        runtime_populated_entries = kind_hist.get("RUNTIME", 0),
        matched_fmix64_wrappers   = matched_fmix64_wrappers,
        rediscovered_api_wrappers = len(api_wrappers),
        slot_user_runtime_overlap = slot_user_runtime,
        slot_user_null_overlap    = slot_user_null,
        slot_user_inimage_overlap = slot_user_inimg,
        role                      = role,
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
