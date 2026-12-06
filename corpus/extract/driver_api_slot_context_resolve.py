#!/usr/bin/env python3
"""Stage 52 — driver top-20 dyn-resolved API slots: CONTEXT-based candidate API
labeling.

Without a minidump, the runtime values held in the resolved-API slots cannot be
read directly.  But the CONTEXT around each site — argument marshalling, nearby
string literals referenced by `lea`, enclosing stack-frame size — is enough to
narrow each slot down to a small set of candidate NT/kernel APIs.

Pipeline
--------
  1. Load EasyAntiCheat_EOS.sys (AMD64).
  2. Parse C:/Users/user/Downloads/eac/DRIVER_NATIVE_API_CALLERS.md to
     retrieve the Top-40 dyn-resolved API-slot table.  Keep the top 20.
  3. Re-walk native (non-VMP) executable sections, for each top-20 slot enumerate
     its caller indirect-call sites (same rip-rel-load -> call reg heuristic as
     Stage 43).
  4. Per caller:
       * Inspect the 128 bytes BEFORE the `call reg`.  Classify register
         writes:  rcx (arg0), rdx (arg1), r8 (arg2), r9 (arg3), stack
         ([rsp+0x20..0x40] marshalling for args 4..N).  Return the maximum
         distinct arg-slot index that is written in that window.
       * Collect any `lea reg, [rip+disp32]` whose disp lands inside the
         `.rdata` / `.data` section AND points to printable ASCII or UTF-16LE.
         These are string hints.
       * Record the enclosing pdata function's stack frame size from the
         prologue `sub rsp, imm` (if any).
  5. Aggregate per-slot:  argument-count histogram, string hints union,
     median stack size.
  6. Match against a curated per-arg-count candidate pool of NT / fltmgr /
     ntoskrnl APIs. Shortlist top-3.

This is heuristic.  No runtime values are inferred; the labels are
'plausible APIs consistent with the surrounding context'.
"""
from __future__ import annotations

import os, sys, struct, json, bisect, re, statistics
from collections import Counter, defaultdict

import pefile
import capstone

BIN      = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
IN_MD    = r"C:/Users/user/Downloads/eac/DRIVER_NATIVE_API_CALLERS.md"
OUT_MD   = r"C:/Users/user/Downloads/eac/DRIVER_TOP20_API_SLOTS.md"
PDATA_JSON = r"C:/Users/user/Downloads/eac/extract/driver/pdata_funcs.json"

IMAGE_BASE  = 0x140000000
VMP_BLOB_VA = 0x14038d000

# ---------------------------------------------------------------------------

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
    out = []
    for s in sections:
        if not _is_exec(s):
            continue
        if s["va"] == VMP_BLOB_VA:
            continue
        out.append(s)
    return out


def load_pdata_fns():
    with open(PDATA_JSON) as f:
        d = json.load(f)
    fns = []
    for f in d["functions"]:
        fns.append((IMAGE_BASE + f["begin_rva"], IMAGE_BASE + f["end_rva"]))
    fns.sort()
    starts = [b for b, e in fns]
    return fns, starts


def enclosing_fn(starts, fns, va):
    i = bisect.bisect_right(starts, va) - 1
    if i < 0:
        return None
    b, e = fns[i]
    if b <= va < e:
        return b
    return None

# ---------------------------------------------------------------------------
# Parse Stage 43 output -> top slot list
# ---------------------------------------------------------------------------

def parse_top_slots(md_path, limit=20):
    """Return [(rank, slot_va, section, call_sites, uniq_enc)]."""
    out = []
    in_table = False
    with open(md_path, "r", encoding="utf-8") as f:
        for line in f:
            if "Top-40 dyn-resolved API slots" in line:
                in_table = True
                continue
            if not in_table:
                continue
            m = re.match(r"\|\s*(\d+)\s*\|\s*`(0x[0-9a-fA-F]+)`\s*\|\s*"
                         r"`(\.[a-zA-Z0-9_]+)`\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|",
                         line)
            if m:
                rank = int(m.group(1))
                va   = int(m.group(2), 16)
                sec  = m.group(3)
                cs   = int(m.group(4))
                ue   = int(m.group(5))
                out.append((rank, va, sec, cs, ue))
                if rank >= limit:
                    break
    return out[:limit]

# ---------------------------------------------------------------------------
# Indirect call scan — per-site records
# ---------------------------------------------------------------------------

REG_NAME_TO_IDX = {
    "rax": 0, "rcx": 1, "rdx": 2, "rbx": 3, "rsp": 4, "rbp": 5,
    "rsi": 6, "rdi": 7,
    "r8": 8, "r9": 9, "r10": 10, "r11": 11, "r12": 12, "r13": 13,
    "r14": 14, "r15": 15,
}
IDX_TO_REG = {v: k for k, v in REG_NAME_TO_IDX.items()}

ARG_REGS = {"rcx": 0, "ecx": 0, "cx": 0, "cl": 0,
            "rdx": 1, "edx": 1, "dx": 1, "dl": 1,
            "r8": 2,  "r8d": 2, "r8w": 2, "r8b": 2,
            "r9": 3,  "r9d": 3, "r9w": 3, "r9b": 3}


def _build_slot_call_index(sections, fns):
    """Return dict slot_va -> list[(site_va, enclosing_fn)]."""
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    md.skipdata = True
    out = defaultdict(list)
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
                # direct rip-mem
                m = re.match(r"qword ptr \[rip ([+-]) 0x([0-9a-f]+)\]$", op)
                if m:
                    sign = m.group(1)
                    disp = int(m.group(2), 16)
                    if sign == "-":
                        disp = -disp
                    slot = ins.address + ins.size + disp
                    out[slot].append((ins.address, fn_b))
                    continue
                if op in REG_NAME_TO_IDX:
                    slot = last_rip_load.get(REG_NAME_TO_IDX[op])
                    if slot is not None:
                        out[slot].append((ins.address, fn_b))
                    continue
    return out

# ---------------------------------------------------------------------------
# Per-call-site context extraction (128B before call_va)
# ---------------------------------------------------------------------------

def _find_string(sections, va, max_len=96):
    """Try UTF-8 ASCII then UTF-16LE.  Return printable prefix or None."""
    buf = _read_va(sections, va, max_len)
    if buf is None:
        return None
    # ASCII
    s = []
    for b in buf:
        if b == 0:
            break
        if 0x20 <= b < 0x7f:
            s.append(chr(b))
        else:
            s = []
            break
    asc = "".join(s)
    if len(asc) >= 4:
        return asc
    # UTF-16LE
    s = []
    for i in range(0, len(buf) - 1, 2):
        lo, hi = buf[i], buf[i+1]
        if lo == 0 and hi == 0:
            break
        if hi == 0 and 0x20 <= lo < 0x7f:
            s.append(chr(lo))
        else:
            s = []
            break
    w = "".join(s)
    if len(w) >= 4:
        return "W:" + w
    return None


def extract_context(sections, fns, starts, call_site_va, enclosing_fn_va,
                    md):
    """Return dict with arg_count, strings[], frame_size, prior_insns[]."""
    # bound to enclosing function
    fn_b = enclosing_fn_va
    fn_e = None
    for b, e in fns:
        if b == fn_b:
            fn_e = e; break
    if fn_e is None:
        return None
    sec = _section_by_va(sections, fn_b)
    if sec is None:
        return None
    off_b = fn_b - sec["va"]
    off_site = call_site_va - sec["va"]
    # window is [max(off_b, off_site-128) .. off_site)
    win_start = max(off_b, off_site - 128)
    code = sec["raw"][win_start:off_site]
    start_va = sec["va"] + win_start

    args_written = set()
    strings = []
    prior_insns = []

    for ins in md.disasm(code, start_va):
        mn = ins.mnemonic
        op = ins.op_str
        prior_insns.append(f"{ins.address:#x}  {mn} {op}")
        # destination register extraction
        if mn in ("mov", "lea", "xor", "sub", "add", "or"):
            m = re.match(r"(\w+),", op)
            if m:
                dst = m.group(1).lower()
                if dst in ARG_REGS:
                    args_written.add(ARG_REGS[dst])
        # stack arg marshalling: mov qword ptr [rsp+N], ...
        m = re.match(r"(?:qword|dword) ptr \[rsp \+ 0x([0-9a-f]+)\],", op)
        if m:
            disp = int(m.group(1), 16)
            # Home space is 0..0x18 (args 0..3). arg4 is [rsp+0x20], arg5=[rsp+0x28]
            if disp >= 0x20:
                aidx = 4 + (disp - 0x20) // 8
                if 0 <= aidx < 12:
                    args_written.add(aidx)
        # strings via lea reg, [rip+disp]
        if mn == "lea":
            m = re.match(r"(\w+), \[rip ([+-]) 0x([0-9a-f]+)\]$", op)
            if m:
                sign = m.group(2)
                d = int(m.group(3), 16)
                if sign == "-":
                    d = -d
                tgt = ins.address + ins.size + d
                sec_t = _section_by_va(sections, tgt)
                if sec_t and sec_t["name"] in (".rdata", ".data"):
                    hint = _find_string(sections, tgt)
                    if hint:
                        strings.append(hint)

    # frame size from prologue
    frame_size = None
    fsec = _section_by_va(sections, fn_b)
    if fsec:
        prolog = fsec["raw"][fn_b - fsec["va"]:fn_b - fsec["va"] + 64]
        for p_ins in md.disasm(prolog, fn_b):
            if p_ins.mnemonic == "sub" and re.match(r"rsp, 0x[0-9a-f]+",
                                                     p_ins.op_str):
                frame_size = int(p_ins.op_str.split("0x", 1)[1], 16)
                break
    arg_count = (max(args_written) + 1) if args_written else 0
    return dict(arg_count=arg_count,
                args_set=sorted(args_written),
                strings=strings,
                frame_size=frame_size,
                prior_insns=prior_insns[-14:])


# ---------------------------------------------------------------------------
# Candidate API pool — keyed by argument count
# ---------------------------------------------------------------------------

CANDIDATES_BY_ARGC = {
    1: [
        "ZwClose / NtClose",
        "ObfDereferenceObject",
        "ExFreePool",
        "PsGetCurrentProcess",
        "KeGetCurrentIrql",
        "MmGetSystemRoutineAddress",
        "KeEnterCriticalRegion",
        "KeLeaveCriticalRegion",
    ],
    2: [
        "RtlInitUnicodeString",
        "KeInitializeEvent",
        "ObfReferenceObject",
        "PsLookupProcessByProcessId",
        "PsLookupThreadByThreadId",
        "ExFreePoolWithTag",
        "KeReleaseMutex",
        "IoCreateDevice",  # really 7 args — unlikely 2
    ],
    3: [
        "ExAllocatePoolWithTag",
        "RtlCopyUnicodeString",
        "RtlCompareUnicodeString",
        "MmCopyVirtualMemory",   # actually 6 args
        "ZwTerminateProcess",    # really 2 args
        "KeWaitForSingleObject", # 5 args
        "ObOpenObjectByPointer",
    ],
    4: [
        "ZwOpenProcess / NtOpenProcess",
        "ZwQueryInformationProcess / NtQueryInformationProcess",
        "ZwQueryInformationThread",
        "ZwQuerySystemInformation",
        "ZwReadFile", "ZwWriteFile",
        "ZwCreateFile",         # really 11 args
        "ObReferenceObjectByHandle",
    ],
    5: [
        "ZwQuerySystemInformation",
        "KeWaitForSingleObject",
        "ObReferenceObjectByHandle",
        "ZwOpenFile",
        "ZwQueryVirtualMemory",
        "ZwReadVirtualMemory",
        "ZwQueryKey",
    ],
    6: [
        "ZwQueryKey",
        "ZwEnumerateKey",
        "ZwEnumerateValueKey",
        "ZwQueryValueKey",
        "MmCopyVirtualMemory",
        "FltCreateCommunicationPort",
        "ZwMapViewOfSection",   # 10 args
    ],
    7: [
        "IoCreateDevice",
        "ZwQueryValueKey",
        "ZwSetValueKey",
        "ZwEnumerateValueKey",
        "FltRegisterFilter",
    ],
    8: [
        "ZwMapViewOfSection",   # 10
        "NtCreateSection",      # 7
        "RtlCreateRegistryKey",
        "ZwCreateKey",          # 7 args
        "FltCreateFile",
    ],
    9: [
        "ZwCreateFile",         # 11 args
        "IoCreateFileEx",
        "ZwMapViewOfSection",
    ],
    10: [
        "ZwMapViewOfSection",
        "ZwCreateFile",
        "IoCreateFileEx",
        "FltCreateFile",
    ],
    11: [
        "ZwCreateFile / NtCreateFile",
        "IoCreateFileEx",
        "FltCreateFileEx",
    ],
}

STRING_KEYWORDS = {
    # keyword-in-string -> candidate pin
    "KeyBoardClass":  ["IoGetDeviceObjectPointer", "ObReferenceObjectByName"],
    "Keyboard":       ["IoGetDeviceObjectPointer", "ObReferenceObjectByName"],
    "Mouse":          ["IoGetDeviceObjectPointer"],
    "DosDevices":     ["RtlInitUnicodeString", "ZwOpenFile"],
    "Device":         ["IoCreateDevice", "IoGetDeviceObjectPointer"],
    "Registry":       ["ZwOpenKey", "ZwQueryValueKey"],
    "Driver":         ["IoGetDriverObjectExtension"],
    "Global":         ["IoCreateSymbolicLink"],
    "FltMgr":         ["FltRegisterFilter", "FltCreateCommunicationPort"],
    "Comm":           ["FltCreateCommunicationPort"],
    "Thread":         ["PsLookupThreadByThreadId", "ZwOpenThread"],
    "Process":        ["PsLookupProcessByProcessId", "ZwOpenProcess"],
    "SystemRoot":     ["ZwOpenFile", "ZwCreateFile"],
    "Pool":           ["ExAllocatePoolWithTag", "ExFreePoolWithTag"],
}


def propose_candidates(arg_count, strings, frame_size):
    """Return list of (candidate, confidence_score)."""
    pool = []
    base_pool = CANDIDATES_BY_ARGC.get(arg_count, [])
    seen = set()
    for c in base_pool:
        if c not in seen:
            pool.append((c, 1.0))
            seen.add(c)

    # String-driven bumps
    bumps = Counter()
    for s in strings:
        txt = s.lstrip("W:")
        for kw, cands in STRING_KEYWORDS.items():
            if kw.lower() in txt.lower():
                for c in cands:
                    bumps[c] += 2

    # Frame-size heuristics
    if frame_size is not None:
        if frame_size >= 0x400:
            bumps["ZwQuerySystemInformation"] += 1
            bumps["ZwQueryInformationProcess / NtQueryInformationProcess"] += 1
            bumps["ZwEnumerateKey"] += 1
        if frame_size >= 0x200 and arg_count >= 4:
            bumps["ZwQueryInformationProcess / NtQueryInformationProcess"] += 1

    # Re-rank
    scored = []
    for c, s in pool:
        scored.append((c, s + bumps.get(c, 0)))
    for c, b in bumps.items():
        if c not in seen:
            scored.append((c, b))
    scored.sort(key=lambda x: -x[1])
    return scored


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    pe, base, sections = _load_bin()
    fns, starts = load_pdata_fns()
    print(f"[+] loaded {BIN}, {len(fns)} pdata fns", file=sys.stderr)

    # parse Stage 43 top-20 slots
    top = parse_top_slots(IN_MD, limit=20)
    print(f"[+] parsed top-{len(top)} API slots", file=sys.stderr)

    # build full slot -> callers index
    slot_calls = _build_slot_call_index(sections, fns)
    print(f"[+] slot-call index built: {len(slot_calls)} slots observed",
          file=sys.stderr)

    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    md.skipdata = True

    # Per-slot analysis
    rows = []
    for rank, slot_va, sec_name, declared_cs, _ue in top:
        callers = slot_calls.get(slot_va, [])
        contexts = []
        for site_va, enc_fn in callers:
            ctx = extract_context(sections, fns, starts, site_va, enc_fn, md)
            if ctx is not None:
                contexts.append(ctx)

        # aggregate
        argc_hist = Counter(c["arg_count"] for c in contexts)
        if argc_hist:
            dominant_argc, _ = argc_hist.most_common(1)[0]
        else:
            dominant_argc = 0
        strings_union = []
        seen_strs = set()
        for c in contexts:
            for s in c["strings"]:
                if s not in seen_strs:
                    strings_union.append(s)
                    seen_strs.add(s)
        frame_sizes = [c["frame_size"] for c in contexts
                       if c["frame_size"] is not None]
        med_frame = int(statistics.median(frame_sizes)) if frame_sizes else None

        cands = propose_candidates(dominant_argc, strings_union, med_frame)
        top3 = cands[:3]
        rows.append(dict(rank=rank,
                         slot_va=slot_va,
                         declared_cs=declared_cs,
                         actual_cs=len(callers),
                         argc_hist=dict(argc_hist),
                         dominant_argc=dominant_argc,
                         strings=strings_union[:6],
                         frame_size=med_frame,
                         candidates=top3,
                         sample_insns=(contexts[0]["prior_insns"] if contexts
                                        else [])))

    # Stats
    slots_with_strings = sum(1 for r in rows if r["strings"])
    slots_single_cand = sum(1 for r in rows
                             if len(r["candidates"]) <= 1
                             or (len(r["candidates"]) >= 2
                                 and r["candidates"][0][1]
                                     >= r["candidates"][1][1] + 3))
    slots_ambig = len(rows) - slots_single_cand
    cand_counter = Counter()
    for r in rows:
        if r["candidates"]:
            cand_counter[r["candidates"][0][0]] += 1
    most_called_api = cand_counter.most_common(1)[0][0] if cand_counter \
        else "(none)"

    # ------------------------------------------------------------------
    out = []
    out.append("# Driver — Top-20 dyn-resolved API slots: CONTEXT-based "
               "candidate labels (Stage 52)")
    out.append("")
    out.append("For each of the Top-20 resolved-API `.rdata` slots recovered in "
               "Stage 43, this report inspects the 128 bytes before every call "
               "site to recover:")
    out.append("")
    out.append("* **arg_count** — maximum ABI arg-index (rcx=0, rdx=1, r8=2, "
               "r9=3, `[rsp+0x20..]`=4..N) written in the pre-call window "
               "across all caller sites, taken as the mode.")
    out.append("* **nearby_strings** — union of ASCII / UTF-16LE strings "
               "reached via `lea reg, [rip+disp]` landing in `.rdata` / "
               "`.data`.")
    out.append("* **frame_size** — median prologue `sub rsp, imm` across "
               "enclosing wrappers (hints at buffer-filling APIs).")
    out.append("")
    out.append("Candidate APIs are drawn from a curated per-arg-count pool "
               "(ZwXxx/NtXxx/Fltmgr/Io/Ob/Ps/Ke/Rtl).  Scores are bumped by "
               "string-keyword matches and large stack frames.  **No runtime "
               "values are inferred**; the labels are 'plausible APIs "
               "consistent with the surrounding context', not confirmed "
               "resolutions — minidump required for ground truth.")
    out.append("")
    out.append("## Per-slot context table")
    out.append("")
    out.append("| rank | slot_va | callers | arg_count (argc hist) | "
               "frame_size | nearby_strings | top-3 candidate APIs |")
    out.append("|---:|---|---:|---|---:|---|---|")
    for r in rows:
        hist_str = ", ".join(f"{k}:{v}" for k, v in
                              sorted(r["argc_hist"].items()))
        strs_cell = "; ".join(r["strings"]) if r["strings"] else "_(none)_"
        if len(strs_cell) > 90:
            strs_cell = strs_cell[:90] + "..."
        fs = f"{r['frame_size']:#x}" if r["frame_size"] is not None else "?"
        top3_str = " / ".join(f"{c} ({s:.0f})"
                                for c, s in r["candidates"])
        out.append(f"| {r['rank']} | `{r['slot_va']:#x}` | "
                   f"{r['actual_cs']} | {r['dominant_argc']} ({hist_str}) | "
                   f"{fs} | {strs_cell} | {top3_str} |")
    out.append("")
    out.append("## Per-slot detail")
    out.append("")
    for r in rows:
        out.append(f"### #{r['rank']} — slot `{r['slot_va']:#x}` "
                   f"(stage-43 fanout={r['declared_cs']}, "
                   f"observed={r['actual_cs']})")
        out.append("")
        out.append(f"- arg_count mode: **{r['dominant_argc']}**  "
                   f"(histogram: "
                   f"{', '.join(f'{k}→{v}' for k,v in sorted(r['argc_hist'].items()))})")
        fs = f"{r['frame_size']:#x}" if r["frame_size"] is not None \
            else "(none)"
        out.append(f"- median frame_size: `{fs}`")
        if r["strings"]:
            out.append("- nearby strings (via `lea`):")
            for s in r["strings"]:
                out.append(f"    * `{s}`")
        else:
            out.append("- nearby strings: _(none in .rdata reach)_")
        out.append("- top-3 candidate APIs:")
        for c, s in r["candidates"]:
            out.append(f"    * `{c}`  (score={s:.0f})")
        if r["sample_insns"]:
            out.append("- sample pre-call insns (one representative site):")
            out.append("")
            out.append("```")
            for line in r["sample_insns"]:
                out.append(line)
            out.append("```")
        out.append("")

    out.append("## Capability summary")
    out.append("")
    out.append(f"- Top-20 slots analysed: **{len(rows)}**")
    out.append(f"- Slots with at least one printable string hint: "
               f"**{slots_with_strings}**")
    out.append(f"- Slots whose top candidate scores clearly above runner-up "
               f"(single-best): **{slots_single_cand}**")
    out.append(f"- Slots left ambiguous (top-2 within 2 score points): "
               f"**{slots_ambig}**")
    out.append(f"- Most-frequently-selected top candidate across the 20 "
               f"slots: **`{most_called_api}`**  "
               f"(appears as rank-1 for {cand_counter.get(most_called_api, 0)} "
               f"slot(s))")
    out.append("")
    out.append("### Dominant arg-count distribution")
    out.append("")
    argc_all = Counter(r["dominant_argc"] for r in rows)
    out.append("| arg_count | slots |")
    out.append("|---:|---:|")
    for k in sorted(argc_all):
        out.append(f"| {k} | {argc_all[k]} |")
    out.append("")
    out.append("### Honest caveats")
    out.append("")
    out.append("* Argument-marshalling detection measures the HIGHEST ABI "
               "arg-slot written within 128 B of the call.  Register reuse "
               "for temporaries can inflate the count; a 2-arg API preceded "
               "by a `mov r8, …` temp will register as arg_count=3.")
    out.append("* String hints are indirect: a nearby `lea rcx, [rip+disp]` "
               "to a `.rdata` string is often *the first argument* of the "
               "API (e.g. UNICODE_STRING name), which pins RtlInitUnicodeString, "
               "ObReferenceObjectByName, ZwOpenKey / ZwOpenFile when the "
               "string looks like an NT path.")
    out.append("* Frame-size > 0x400 strongly correlates with info-class "
               "queries that marshal a user buffer onto the local stack — "
               "ZwQueryInformationProcess / ZwQuerySystemInformation / "
               "ZwQueryKey family.")
    out.append("* Without a live minidump, the slot's actual QWORD value "
               "cannot be dereferenced — a true `fmix64` pre-image of the "
               "hashed export name is required to ground-truth each label.  "
               "Stage 51 (name-hash ↔ exported-API cross-join) is the only "
               "oracle that converts these candidates to confirmed labels.")
    out.append("")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    counts = dict(
        slots_analyzed=len(rows),
        slots_with_string_hints=slots_with_strings,
        slots_with_single_candidate=slots_single_cand,
        slots_ambiguous=slots_ambig,
        most_called_candidate_api=most_called_api,
    )
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    main()
