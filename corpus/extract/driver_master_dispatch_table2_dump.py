#!/usr/bin/env python3
"""Stage 70 — Driver master dispatch table #2 full dump.

Stage 63 (driver_api_slot_table_clusters.py) found a secondary contiguous
.rdata block at `0x140318480 .. 0x140318b00` (span `0x688`, 208 qwords, of
which 124 are actually touched as `call`-slot targets by 42 distinct
pdata wrappers).

Stage 70 does a byte-level dump of the ENTIRE 208-qword region, classifies
each qword, cross-references the populated slot set against:

  * The fmix64 API-wrapper registry (882 wrappers that call via a slot).
  * The 161 LONG (complex) VMP handler VAs.
  * The 16,456 byte-pattern VMP handler-start VAs (prefix `49 8b 04 24`,
    capstone-validated).

For each of the 42 Stage-63 wrappers that references this table, Stage 70
recovers a per-wrapper signature vector:
    frame_size (sub rsp, N),
    saved_reg_count (push rXX before sub rsp),
    #rip-rel string refs,
    #rip-rel refs to this table,
    uses fmix64 constant 0xff51afd7ed558ccd,
    uses fmix64 constant 0xc4ceb9fe1a85ec53,
    tail-call outbound VAs.

Output: C:/Users/user/Downloads/eac/DRIVER_MASTER_DISPATCH_TABLE_2.md
"""
from __future__ import annotations

import os, re, sys, struct, json
from collections import Counter, defaultdict

import pefile
import capstone

BIN        = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
PDATA_JSON = r"C:/Users/user/Downloads/eac/extract/driver/pdata_funcs.json"
LONG_MD    = r"C:/Users/user/Downloads/eac/VMP_LONG_HANDLERS_CLASSIFIED.md"
FMIX_HASH  = r"C:/Users/user/Downloads/eac/fmix64_hashes.txt"
OUT_MD     = r"C:/Users/user/Downloads/eac/DRIVER_MASTER_DISPATCH_TABLE_2.md"

IMAGE_BASE   = 0x140000000
VMP_BLOB_VA  = 0x14038d000
TABLE_START  = 0x140318480
TABLE_END    = 0x140318b00   # exclusive
TABLE_SIZE_B = TABLE_END - TABLE_START   # 0x680 = 1664 B = 208 qwords

FMIX_M1 = 0xff51afd7ed558ccd
FMIX_M2 = 0xc4ceb9fe1a85ec53

REG_NAMES = {
    "rax", "rcx", "rdx", "rbx", "rsp", "rbp", "rsi", "rdi",
    "r8",  "r9",  "r10", "r11", "r12", "r13", "r14", "r15",
}
REG_NAME_TO_IDX = {n: i for i, n in enumerate(
    ("rax", "rcx", "rdx", "rbx", "rsp", "rbp", "rsi", "rdi",
     "r8",  "r9",  "r10", "r11", "r12", "r13", "r14", "r15"))}


# ---------------------------------------------------------------- PE helpers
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


def rdata_section(sections):
    for s in sections:
        if s["name"] == ".rdata":
            return s
    return None


# ---------------------------------------------------------- pdata and tables
def load_pdata_fns():
    with open(PDATA_JSON) as f:
        d = json.load(f)
    fns = [(IMAGE_BASE + f["begin_rva"], IMAGE_BASE + f["end_rva"])
           for f in d["functions"]]
    fns.sort()
    return fns


def fn_containing(fns, va):
    """Binary-search the sorted pdata list for the fn containing `va`."""
    import bisect
    begins = [b for b, _ in fns]
    i = bisect.bisect_right(begins, va) - 1
    if i < 0:
        return None
    b, e = fns[i]
    if b <= va < e:
        return (b, e)
    return None


# ------------------------------------------------- VMP handler-start enumerator
def find_vmp_handler_starts(sections):
    """Return the set of VAs that linear-decode to `mov rax, qword ptr [r12]`
    (4-byte instruction, byte-prefix `49 8b 04 24`)."""
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = False
    out = set()
    # Prefix `49 8b 04 24` is uniquely decodable — no need for capstone reparse
    for s in sections:
        if not _is_exec(s):
            continue
        raw = s["raw"]
        base = s["va"]
        off = 0
        while True:
            i = raw.find(b"\x49\x8b\x04\x24", off)
            if i < 0:
                break
            out.add(base + i)
            off = i + 1
    return out


# ------------------------------------------------- Long (161) handler VAs
def load_long_handler_vas():
    vas = set()
    if not os.path.exists(LONG_MD):
        return vas
    with open(LONG_MD, "r", encoding="utf-8", errors="replace") as f:
        txt = f.read()
    for m in re.finditer(r"0x1[34][0-9a-fA-F]{6,}", txt):
        vas.add(int(m.group(0), 16))
    return vas


# ------------------------------------------------- fmix64 known hash set
def load_fmix_hashes():
    s = set()
    if not os.path.exists(FMIX_HASH):
        return s
    with open(FMIX_HASH) as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                s.add(int(ln, 16))
            except Exception:
                pass
    return s


# ---------------------------------------------------- Wrapper scan (Stage 63-lite)
def scan_slot_callers(sections, fns):
    """Return:
       slot_callers[slot_va]     -> list[(call_site, enclosing_fn)]
       wrapper_rdata[fn_va]      -> set(rdata VAs loaded rip-rel in fn)
       wrapper_bytes[fn_va]      -> raw bytes of fn (small cache)
    """
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    md.skipdata = True

    rdata = rdata_section(sections)

    slot_callers    = defaultdict(list)
    wrapper_rdata   = defaultdict(set)

    for sec in native_exec_sections(sections):
        base = sec["va"]
        raw  = sec["raw"]
        sec_fns = [(b, e) for (b, e) in fns if base <= b < base + sec["vsize"]]
        for fn_b, fn_e in sec_fns:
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
                        regn = m.group(1); sign = m.group(2)
                        disp = int(m.group(3), 16)
                        if sign == "-":
                            disp = -disp
                        slot = ins.address + ins.size + disp
                        if regn in REG_NAME_TO_IDX:
                            last_rip_load[REG_NAME_TO_IDX[regn]] = slot
                        if rdata and rdata["va"] <= slot < rdata["va"] + rdata["vsize"]:
                            wrapper_rdata[fn_b].add(slot)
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
                    sign = m.group(1); disp = int(m.group(2), 16)
                    if sign == "-":
                        disp = -disp
                    slot = ins.address + ins.size + disp
                    slot_callers[slot].append((ins.address, fn_b))
                    continue
                if op in REG_NAME_TO_IDX:
                    slot = last_rip_load.get(REG_NAME_TO_IDX[op])
                    if slot is not None:
                        slot_callers[slot].append((ins.address, fn_b))
                    continue
    return slot_callers, wrapper_rdata


# ---------------------------------------------------- Per-wrapper signature
STRING_SECTIONS_NAMES = (".rdata",)  # ascii pool lives in .rdata for this driver

def _printable_c_string(sections, va, maxlen=48):
    """Return (len, ascii_text) if `va` points to a NUL-terminated printable
    ASCII string; else None."""
    buf = _read_va(sections, va, maxlen+1)
    if buf is None:
        return None
    out = []
    for b in buf:
        if b == 0:
            if len(out) < 3:
                return None
            return (len(out), bytes(out).decode(errors="replace"))
        if b < 0x20 or b > 0x7e:
            return None
        out.append(b)
    return None


def wrapper_signature(sections, fns, fn_va):
    """Compute a signature for a wrapper function.  Returns a dict."""
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    md.skipdata = True

    fn = fn_containing(fns, fn_va)
    if fn is None:
        return None
    b, e = fn
    data = _read_va(sections, b, e - b)
    if data is None:
        return None

    prologue_push_regs = []
    frame_size = 0
    seen_sub_rsp = False
    uses_m1 = False
    uses_m2 = False
    rdata = rdata_section(sections)
    rip_rel_strings = set()
    rip_rel_table2  = set()
    rip_rel_rdata_other = 0
    tail_targets = set()
    direct_calls = set()
    insn_count = 0
    imul32_const = set()

    for ins in md.disasm(data, b):
        insn_count += 1
        mn = ins.mnemonic
        op = ins.op_str

        if not seen_sub_rsp:
            if mn == "push":
                m = re.match(r"(\w+)$", op)
                if m and m.group(1) in REG_NAMES:
                    prologue_push_regs.append(m.group(1))
                    continue
            if mn == "sub":
                m = re.match(r"rsp, 0x([0-9a-f]+)$", op)
                if m:
                    frame_size = int(m.group(1), 16)
                    seen_sub_rsp = True
                    # fall through: continue scanning rest of fn
                    continue
            # any other instruction ends the prologue bookkeeping
            seen_sub_rsp = True

        # fmix64 constant movabs detection
        if mn == "movabs":
            m = re.match(r"(\w+), 0x([0-9a-f]+)$", op)
            if m:
                v = int(m.group(2), 16)
                if v == FMIX_M1:
                    uses_m1 = True
                elif v == FMIX_M2:
                    uses_m2 = True

        # rip-relative loads/leas
        m = re.search(r"\[rip ([+-]) 0x([0-9a-f]+)\]", op)
        if m:
            sign = m.group(1); disp = int(m.group(2), 16)
            if sign == "-":
                disp = -disp
            tgt = ins.address + ins.size + disp
            if TABLE_START <= tgt < TABLE_END:
                rip_rel_table2.add(tgt)
            elif rdata and rdata["va"] <= tgt < rdata["va"] + rdata["vsize"]:
                s = _printable_c_string(sections, tgt)
                if s is not None:
                    rip_rel_strings.add((tgt, s[1]))
                else:
                    rip_rel_rdata_other += 1

        # imul32 constants (resolver fingerprint)
        if mn == "imul":
            m = re.match(r"\w+, \w+, 0x([0-9a-f]+)$", op)
            if m:
                imul32_const.add(int(m.group(1), 16))

        # direct calls (near rel32) and tail jmp
        if mn == "call" and op.startswith("0x"):
            try:
                direct_calls.add(int(op, 16))
            except Exception:
                pass
        if mn == "jmp" and op.startswith("0x"):
            try:
                v = int(op, 16)
                # only count tail-call if outside fn
                if not (b <= v < e):
                    tail_targets.add(v)
            except Exception:
                pass

    return dict(
        begin=b, end=e, size=e-b, insn_count=insn_count,
        prologue_push_regs=prologue_push_regs,
        prologue_push_count=len(prologue_push_regs),
        frame_size=frame_size,
        uses_fmix_m1=uses_m1,
        uses_fmix_m2=uses_m2,
        rip_rel_strings=sorted(rip_rel_strings),
        rip_rel_table2=sorted(rip_rel_table2),
        rip_rel_table2_count=len(rip_rel_table2),
        rip_rel_rdata_other_count=rip_rel_rdata_other,
        imul32_consts=sorted(imul32_const),
        direct_calls=sorted(direct_calls),
        tail_targets=sorted(tail_targets),
    )


# ---------------------------------------------------- Qword classifier
def classify_qword(sections, pdata_begins, long_handler_vas, handler_start_vas,
                   fmix_wrapper_fns, fmix_hash_set, q):
    """Return a dict with classification tags for this qword value."""
    tags = []
    if q == 0:
        tags.append("null")
        return dict(value=q, tags=tags)

    in_image = 0x140000000 <= q < 0x14100_0000
    if in_image:
        sec = _section_by_va(sections, q)
        tags.append(f"in-image({sec['name'] if sec else '?'})")
        if sec and _is_exec(sec):
            tags.append("exec")
        if q in pdata_begins:
            tags.append("pdata-fn-start")
        if q in long_handler_vas:
            tags.append("long-handler(161)")
        if q in handler_start_vas:
            tags.append("vmp-handler-start")
        if q in fmix_wrapper_fns:
            tags.append("fmix64-wrapper")
    else:
        tags.append("non-ptr-constant")
        if q in fmix_hash_set:
            tags.append("fmix64-known-hash")
    return dict(value=q, tags=tags)


# ---------------------------------------------------- Main
def main():
    print("[+] Loading PE ...", file=sys.stderr)
    pe, base, sections = _load_bin()
    fns = load_pdata_fns()
    pdata_begins = {b for (b, _) in fns}

    print(f"[+] pdata fns: {len(fns)}", file=sys.stderr)

    print("[+] scanning for VMP handler-starts (49 8b 04 24) ...",
          file=sys.stderr)
    handler_start_vas = find_vmp_handler_starts(sections)
    print(f"[+] handler-start candidates: {len(handler_start_vas)}",
          file=sys.stderr)

    long_handler_vas = load_long_handler_vas()
    print(f"[+] 161-LONG handler VAs loaded: {len(long_handler_vas)}",
          file=sys.stderr)

    fmix_hash_set = load_fmix_hashes()
    print(f"[+] fmix64 hash constants loaded: {len(fmix_hash_set)}",
          file=sys.stderr)

    # ---------- Stage-63-lite rebuild: slot_callers for ALL rdata slots so we
    #            can recover the 42 wrappers that call via table-2 entries.
    print("[+] scanning all pdata fns for rdata-call-slots ...",
          file=sys.stderr)
    slot_callers, wrapper_rdata = scan_slot_callers(sections, fns)
    print(f"[+] slot_callers: {len(slot_callers)}  "
          f"wrapper_rdata: {len(wrapper_rdata)}", file=sys.stderr)

    # Table-2 member slots (those actually CALLED through, Stage 43 definition)
    table2_called_slots = sorted({s for s in slot_callers
                                   if TABLE_START <= s < TABLE_END})
    # Table-2 wrappers that CALL via a table-2 slot
    table2_callers = sorted({w for s in table2_called_slots
                              for (_, w) in slot_callers[s]})

    # Full set of fmix64 API-wrappers (= any fn that calls via any .rdata slot)
    fmix_wrapper_fns = sorted({w for s in slot_callers
                                 for (_, w) in slot_callers[s]})

    print(f"[+] table-2 called slots : {len(table2_called_slots)}",
          file=sys.stderr)
    print(f"[+] table-2 callers      : {len(table2_callers)}",
          file=sys.stderr)
    print(f"[+] all fmix64-wrappers  : {len(fmix_wrapper_fns)}",
          file=sys.stderr)

    # ---------- Full 208-entry dump + classify each qword
    print("[+] dumping 208 qwords + classifying ...", file=sys.stderr)
    entries = []
    for i in range(208):
        va = TABLE_START + 8*i
        buf = _read_va(sections, va, 8)
        if buf is None:
            entries.append(dict(va=va, value=None, tags=["unmapped"]))
            continue
        q = struct.unpack("<Q", buf)[0]
        cls = classify_qword(sections, pdata_begins, long_handler_vas,
                              set(handler_start_vas),
                              set(fmix_wrapper_fns),
                              fmix_hash_set, q)
        cls["va"] = va
        cls["called_through"] = (va in slot_callers)  # i.e. Stage 43's set
        if cls["called_through"]:
            # distinct enclosing wrappers for this slot
            ws = sorted({w for (_, w) in slot_callers[va]})
            cs = sorted({c for (c, _) in slot_callers[va]})
            cls["wrappers"] = ws
            cls["call_sites"] = cs
        entries.append(cls)

    # tallies
    null_count = sum(1 for e in entries if 0 in [e.get("value") or 0] and
                     "null" in e["tags"])
    null_count = sum(1 for e in entries if "null" in e["tags"])
    inimage_count = sum(1 for e in entries
                         if any(t.startswith("in-image(") for t in e["tags"]))
    inimage_fn = sum(1 for e in entries if "pdata-fn-start" in e["tags"])
    non_ptr = sum(1 for e in entries if "non-ptr-constant" in e["tags"])
    called_through = sum(1 for e in entries if e.get("called_through"))

    # ---------- per-wrapper signatures
    print(f"[+] computing per-wrapper signatures for "
          f"{len(table2_callers)} wrappers ...", file=sys.stderr)
    wrapper_sigs = {}
    for fn_va in table2_callers:
        sig = wrapper_signature(sections, fns, fn_va)
        if sig is None:
            continue
        wrapper_sigs[fn_va] = sig

    # ---------- compute common-wrapper-signature profile
    frame_counter = Counter()
    push_counter  = Counter()
    size_counter  = Counter()
    m1_users = 0; m2_users = 0
    tbl2_ref_counts = Counter()
    insn_hist = Counter()
    for fn_va, sig in wrapper_sigs.items():
        frame_counter[sig["frame_size"]] += 1
        push_counter[sig["prologue_push_count"]] += 1
        size_counter[sig["size"]] += 1
        if sig["uses_fmix_m1"]: m1_users += 1
        if sig["uses_fmix_m2"]: m2_users += 1
        tbl2_ref_counts[sig["rip_rel_table2_count"]] += 1
        insn_hist[sig["insn_count"]] += 1

    # cross-reference wrappers against known VMP handler-start set & long-handler set
    cross_long   = [w for w in table2_callers if w in long_handler_vas]
    cross_hdr    = [w for w in table2_callers if w in handler_start_vas]
    cross_fmix   = [w for w in table2_callers if w in set(fmix_wrapper_fns)]

    # cross-reference per-entry (populated slot VALUES)  against the three sets
    entry_values_in_image = [e["value"] for e in entries
                              if e.get("value") is not None
                              and any(t.startswith("in-image(")
                                        for t in e["tags"])]
    entry_values_fmix_wrap = [v for v in entry_values_in_image
                              if v in set(fmix_wrapper_fns)]
    entry_values_long_hdr  = [v for v in entry_values_in_image
                              if v in long_handler_vas]
    entry_values_hdr_start = [v for v in entry_values_in_image
                              if v in handler_start_vas]

    # ---------- infer role
    inferred_role = _infer_role(
        entries=entries,
        wrapper_sigs=wrapper_sigs,
        m1_users=m1_users, m2_users=m2_users,
        inimage_fn=inimage_fn,
        non_ptr=non_ptr,
        called_through=called_through,
    )

    # ---------- write markdown
    out = _render_md(
        sections=sections,
        entries=entries,
        wrapper_sigs=wrapper_sigs,
        table2_callers=table2_callers,
        table2_called_slots=table2_called_slots,
        pdata_begins=pdata_begins,
        long_handler_vas=long_handler_vas,
        handler_start_vas=handler_start_vas,
        fmix_wrapper_fns=fmix_wrapper_fns,
        fmix_hash_set=fmix_hash_set,
        m1_users=m1_users, m2_users=m2_users,
        frame_counter=frame_counter,
        push_counter=push_counter,
        size_counter=size_counter,
        tbl2_ref_counts=tbl2_ref_counts,
        cross_long=cross_long,
        cross_hdr=cross_hdr,
        cross_fmix=cross_fmix,
        entry_values_in_image=entry_values_in_image,
        entry_values_fmix_wrap=entry_values_fmix_wrap,
        entry_values_long_hdr=entry_values_long_hdr,
        entry_values_hdr_start=entry_values_hdr_start,
        inferred_role=inferred_role,
    )
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"[+] wrote {OUT_MD}", file=sys.stderr)

    counts = dict(
        table_entries_total=len(entries),
        null_entries=null_count,
        inimage_fn_entries=inimage_fn,
        runtime_populated_entries=called_through,
        matched_fmix64_wrappers=len(entry_values_fmix_wrap),
        matched_long_handlers=len(entry_values_long_hdr),
        matched_vmp_handler_starts=len(entry_values_hdr_start),
        wrappers_referencing_table=len(table2_callers),
        wrappers_using_fmix_m1=m1_users,
        wrappers_using_fmix_m2=m2_users,
    )
    notes = dict(inferred_role=inferred_role)
    print(json.dumps(dict(counts=counts, notes=notes), indent=2))


def _infer_role(*, entries, wrapper_sigs, m1_users, m2_users, inimage_fn,
                non_ptr, called_through):
    """Return a short textual role inference."""
    total_wrap = max(1, len(wrapper_sigs))
    non_ptr_frac = non_ptr / max(1, len(entries))
    fmix_frac    = m1_users / total_wrap

    # If entries look random (non-ptr-constant) AND >=50% of wrappers use
    # fmix64 M1 constant, then this is a HASH/SEED constant table for
    # fmix64 name/symbol resolution.
    if non_ptr_frac >= 0.6 and fmix_frac >= 0.3:
        return ("fmix64 name-hash / seed constant table consumed by "
                "fmix64-style API-name resolvers (MinaMeow-style). Entries "
                "are 64-bit scrambled constants (plausibly fmix64 outputs or "
                "pre-hashed name-table keys).")
    if non_ptr_frac >= 0.6:
        return ("non-pointer 64-bit constant table. Values are opaque "
                "(not in-image), consumed as data (hash keys / XOR "
                "masks / seeds) by the referencing wrappers.")
    if inimage_fn / max(1, called_through) >= 0.8:
        return "function-pointer dispatch table (in-image callees)."
    return ("mixed-use region: some entries are in-image, most are opaque "
            "constants. Likely a constant pool rather than a code-pointer "
            "dispatch table.")


def _render_md(**k):
    entries = k["entries"]
    wrapper_sigs = k["wrapper_sigs"]
    sections = k["sections"]
    out = []
    out.append("# Driver — Stage 70: master dispatch table #2 full dump "
               "(`0x140318480`..`0x140318b00`)")
    out.append("")
    out.append(f"**Source**: `{BIN}` (AMD64)")
    out.append("")
    out.append(f"**Region**: `{TABLE_START:#x}` .. `{TABLE_END:#x}` "
               f"(span `{TABLE_SIZE_B:#x}` = {TABLE_SIZE_B} bytes = "
               f"{TABLE_SIZE_B//8} qwords)")
    out.append("")
    out.append(f"**Section**: .rdata (read-only data)")
    out.append("")
    out.append("Stage 63 observation re-stated:")
    out.append("")
    out.append("- 124 of the 208 qwords are actually touched as `call`-slot "
               "targets by Stage-43 fmix64-style API-wrapper functions.")
    out.append("- 42 distinct pdata wrappers reach into this region to load "
               "a qword that then feeds a subsequent `call` (direct or "
               "through-register).")
    out.append("")

    # --- Section 1: summary counters
    null_count = sum(1 for e in entries if "null" in e["tags"])
    inimage_count = sum(1 for e in entries
                         if any(t.startswith("in-image(") for t in e["tags"]))
    inimage_fn = sum(1 for e in entries if "pdata-fn-start" in e["tags"])
    non_ptr = sum(1 for e in entries if "non-ptr-constant" in e["tags"])
    called_through = sum(1 for e in entries if e.get("called_through"))
    out.append("## 1. Classification summary")
    out.append("")
    out.append("| class | count | % |")
    out.append("|---|---:|---:|")
    tot = len(entries)
    def _row(name, n):
        return f"| {name} | {n} | {100*n/tot:.1f}% |"
    out.append(_row("null (`0x0000000000000000`)", null_count))
    out.append(_row("in-image value (any section)", inimage_count))
    out.append(_row("in-image AND is a pdata fn start", inimage_fn))
    out.append(_row("non-ptr constant (outside image)",
                     non_ptr))
    out.append(_row("populated AS A CALL-SLOT (Stage 43 set)", called_through))
    out.append(_row(
        "matches a known fmix64 hash (`fmix64_hashes.txt`)",
        sum(1 for e in entries if "fmix64-known-hash" in e["tags"])))
    out.append("")

    # --- Section 2: full 208-entry dump
    out.append("## 2. Full 208-entry dump")
    out.append("")
    out.append("`*` after VA = slot is in Stage 43's 1,902 call-through set "
               "(i.e. the driver actually reads this qword and uses it as a "
               "call target or operand-feeding load).")
    out.append("")
    out.append("`tags` abbreviations:")
    out.append("- `null` = qword is zero")
    out.append("- `non-ptr` = qword is outside image range `0x140000000..0x141000000`")
    out.append("- `in-image(sec)` = qword lands inside PE section `sec`")
    out.append("- `exec` = target section is executable")
    out.append("- `pdata-fn-start` = qword matches a pdata function begin")
    out.append("- `long-handler(161)` = target is in VMP's 161 LONG handler set")
    out.append("- `vmp-handler-start` = target is a `mov rax, [r12]` handler-start")
    out.append("- `fmix64-wrapper` = target is a Stage-43 API wrapper")
    out.append("- `fmix64-known-hash` = qword value equals a known fmix64 output")
    out.append("")
    out.append("```")
    for i, e in enumerate(entries):
        va = e["va"]
        mark = " *" if e.get("called_through") else "  "
        v = e.get("value")
        if v is None:
            vs = "<unmapped>"
        else:
            vs = f"{v:016x}"
        tag = ",".join(e["tags"])
        extra = ""
        if e.get("called_through"):
            ws = e.get("wrappers", [])
            extra = f"   wrappers[{len(ws)}]: " + \
                ",".join(f"{w:#x}" for w in ws[:3]) + \
                ("..." if len(ws) > 3 else "")
        out.append(f"  [{i:3d}] {va:#011x}{mark} = {vs}   [{tag}]{extra}")
    out.append("```")
    out.append("")

    # --- Section 3: Table-2 callers (wrapper list)
    out.append(f"## 3. The {len(k['table2_callers'])} wrappers that reach into table-2")
    out.append("")
    out.append("| # | wrapper_va | size | insns | push_count | frame_size "
               "| ref_table2 | fmix_M1 | fmix_M2 | #strings | #tail_calls |")
    out.append("|---:|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|")
    for i, fn_va in enumerate(sorted(wrapper_sigs.keys()), 1):
        sig = wrapper_sigs[fn_va]
        out.append(
            f"| {i} | `{fn_va:#x}` | {sig['size']} | {sig['insn_count']} "
            f"| {sig['prologue_push_count']} | `{sig['frame_size']:#x}` "
            f"| {sig['rip_rel_table2_count']} "
            f"| {'YES' if sig['uses_fmix_m1'] else '.'} "
            f"| {'YES' if sig['uses_fmix_m2'] else '.'} "
            f"| {len(sig['rip_rel_strings'])} "
            f"| {len(sig['tail_targets'])} |")
    out.append("")

    # --- Section 4: common wrapper signature
    out.append("## 4. Common wrapper signature")
    out.append("")
    tot_w = max(1, len(wrapper_sigs))
    out.append(f"- fmix64 M1 constant `0xff51afd7ed558ccd` used by: "
               f"**{k['m1_users']}/{tot_w}** "
               f"wrappers ({100*k['m1_users']/tot_w:.1f}%).")
    out.append(f"- fmix64 M2 constant `0xc4ceb9fe1a85ec53` used by: "
               f"**{k['m2_users']}/{tot_w}** wrappers.")
    out.append("")
    out.append("### 4.1 Frame-size distribution (`sub rsp, N`)")
    out.append("")
    out.append("| frame_size | #wrappers |")
    out.append("|---:|---:|")
    for sz, n in sorted(k["frame_counter"].items()):
        out.append(f"| `{sz:#x}` | {n} |")
    out.append("")
    out.append("### 4.2 Prologue push-count (saved reg count)")
    out.append("")
    out.append("| push_count | #wrappers |")
    out.append("|---:|---:|")
    for pc, n in sorted(k["push_counter"].items()):
        out.append(f"| {pc} | {n} |")
    out.append("")
    out.append("### 4.3 Per-wrapper table-2 reference count")
    out.append("")
    out.append("| table-2 refs | #wrappers |")
    out.append("|---:|---:|")
    for rc, n in sorted(k["tbl2_ref_counts"].items()):
        out.append(f"| {rc} | {n} |")
    out.append("")

    # --- Section 5: Cross-ref summary
    out.append("## 5. Cross-references")
    out.append("")
    out.append(f"- Table-2 callers that ARE themselves in the 161-LONG VMP "
               f"set: **{len(k['cross_long'])}**")
    out.append(f"- Table-2 callers that ARE themselves VMP handler-starts "
               f"(prefix `49 8b 04 24`): **{len(k['cross_hdr'])}**")
    out.append(f"- Table-2 callers that ARE in the global fmix64-wrapper "
               f"registry (Stage 43): **{len(k['cross_fmix'])}** "
               f"(expected all, since the wrapper set was built from the "
               f"same scan).")
    out.append("")
    out.append(f"- Populated entry VALUES that are in-image addresses: "
               f"**{len(k['entry_values_in_image'])}**")
    out.append(f"- Populated entry VALUES that equal a fmix64 API-wrapper "
               f"function begin: **{len(k['entry_values_fmix_wrap'])}**")
    out.append(f"- Populated entry VALUES that equal a 161-LONG VMP handler: "
               f"**{len(k['entry_values_long_hdr'])}**")
    out.append(f"- Populated entry VALUES that equal a VMP handler-start: "
               f"**{len(k['entry_values_hdr_start'])}**")
    out.append("")

    # --- Section 6: role
    out.append("## 6. Inferred role")
    out.append("")
    out.append(k["inferred_role"])
    out.append("")
    out.append("Rationale:")
    out.append("")
    out.append(f"- `{non_ptr}` of `{len(entries)}` qwords "
               f"({100*non_ptr/len(entries):.1f}%) are NOT in-image "
               f"pointers — they are opaque 64-bit values.")
    out.append(f"- `{inimage_fn}` qwords in the region equal a pdata "
               f"function-begin address.")
    out.append(f"- `{len(k['entry_values_fmix_wrap'])}` entry VALUES match "
               f"a known fmix64 API-wrapper begin.")
    out.append(f"- `{len(k['entry_values_long_hdr'])}` entry VALUES match a "
               f"161-LONG VMP handler VA.")
    out.append(f"- `{len(k['entry_values_hdr_start'])}` entry VALUES match "
               f"a VMP handler-start (`mov rax, [r12]`).")
    out.append(f"- `{k['m1_users']}/{tot_w}` wrappers load the fmix64 M1 "
               f"constant `0xff51afd7ed558ccd` locally.")
    out.append("")
    out.append("Candidate semantic classes considered and the evidence for "
               "each:")
    out.append("")
    out.append("| hypothesis | evidence | verdict |")
    out.append("|---|---|---|")
    in_image_frac = inimage_count / len(entries)
    out.append(
        f"| Protocol handler (code-pointer) dispatch | in-image fraction "
        f"{100*in_image_frac:.1f}%, pdata-fn matches "
        f"{inimage_fn} | "
        f"{'REJECTED' if in_image_frac < 0.5 else 'POSSIBLE'} |")
    out.append(
        f"| Detection-category router | same in-image fraction required | "
        f"{'REJECTED' if in_image_frac < 0.5 else 'POSSIBLE'} |")
    out.append(
        f"| Crypto primitive pointer / crypto S-box | pattern should be "
        f"either small-integer consts (0..255) or fixed-pattern constants "
        f"— 64-bit random-looking values do not match standard crypto "
        f"S-box layouts (AES/SHA). | "
        f"REJECTED (values are 64-bit, not the 8/32-bit tables typical of "
        f"crypto S-boxes) |")
    out.append(
        f"| Oodle codec entry points | would be in-image code pointers | "
        f"{'REJECTED' if in_image_frac < 0.5 else 'POSSIBLE'} |")
    out.append(
        f"| fmix64 name-hash/seed constant pool (MinaMeow-style) | "
        f"{100*non_ptr/len(entries):.1f}% non-ptr 64-bit opaque values, "
        f"fmix64 M1 used by {k['m1_users']}/{tot_w} referencing wrappers | "
        f"{'SUPPORTED' if (non_ptr/len(entries))>=0.6 and k['m1_users']>0 else 'WEAK'} |")
    out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    main()
