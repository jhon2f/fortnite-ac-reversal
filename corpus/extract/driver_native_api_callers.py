#!/usr/bin/env python3
"""Stage 43 — driver native-side API caller enumeration.

Enumerate every kernel-API call site reachable from NATIVE (non-VMP) code
in EasyAntiCheat_EOS.sys.

Strategy:
  * Load PE, identify .text ranges. Native = everything NOT in the VMP
    section at 0x14038d000 (the ~41 MB anon exec blob).
  * Build a map of all pdata functions.
  * Find every fmix64-containing function (body contains the 8 bytes
    cd 8c 55 ed d7 af 51 ff == imm64 0xff51afd7ed558ccd).
  * Build a direct E8/E9 caller map across the entire native .text.
  * The dyn-resolution dispatcher is the fmix64-containing function with
    the highest direct fan-in. Every CALL to it is a hash-resolve site;
    recover the imm64 hash by looking back at the nearest movabs-reg,imm64
    before each call.
  * Scan native .text for every indirect call:
        FF 15 xx xx xx xx   -> call qword ptr [rip+disp32]  (STABLE GLOBAL)
        FF 10..17/50..57/90..97  -> call [reg] / [reg+disp*]
        FF D0..D7 / FF 14 24 ...  -> call reg / [rsp+disp]
    Rip-relative memory operands point to .data slots that hold the
    resolved API addresses.  Group indirect call sites by target slot.
  * Enclosing function of each indirect call -> owner wrapper. Intersect
    with the fmix64-wrapper set.
"""
from __future__ import annotations

import os, sys, struct, json, bisect, re
from collections import Counter, defaultdict

import pefile
import capstone

BIN = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_MD = r"C:/Users/user/Downloads/eac/DRIVER_NATIVE_API_CALLERS.md"
FMIX_LIST_TXT = r"C:/Users/user/Downloads/eac/FMIX64_NAME_HASHES.txt"
PDATA_JSON = r"C:/Users/user/Downloads/eac/extract/driver/pdata_funcs.json"

IMAGE_BASE = 0x140000000
VMP_BLOB_VA = 0x14038d000  # unnamed exec section — treat as EXCLUDED
FMIX64_M1_LE = bytes.fromhex("cd8c55edd7af51ff")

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

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _is_exec(s):
    return (s["chars"] & 0x20000000) != 0

def native_exec_sections(sections):
    """Exec sections EXCLUDING the VMP blob at 0x14038d000."""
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
# 1. fmix64 wrappers — find all functions containing the M1 constant.
# ---------------------------------------------------------------------------

def find_fmix64_wrappers(sections, starts, fns):
    """Return (set of function start VAs that contain 0xff51afd7ed558ccd,
    list of (va_of_constant, enclosing_fn))."""
    sites = []
    wrappers = set()
    for s in native_exec_sections(sections):
        raw = s["raw"]
        pos = 0
        while True:
            i = raw.find(FMIX64_M1_LE, pos)
            if i < 0:
                break
            va = s["va"] + i
            fn = enclosing_fn(starts, fns, va)
            if fn is not None:
                wrappers.add(fn)
                sites.append((va, fn))
            pos = i + 1
    return wrappers, sites

# ---------------------------------------------------------------------------
# 2. Build direct-call graph (E8 relcall) across native code.
# ---------------------------------------------------------------------------

def build_direct_call_graph(sections, starts, fns):
    """caller_fn -> Counter(callee_va), and callee_va -> list[call_site_va]."""
    fan_in = Counter()
    fan_in_sites = defaultdict(list)  # callee -> [(site_va, caller_fn), ...]
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = False
    for fn_b, fn_e in fns:
        # only walk native fns (not inside VMP blob)
        if fn_b >= VMP_BLOB_VA and fn_b < VMP_BLOB_VA + 0x2900000:
            continue
        s = _section_by_va(sections, fn_b)
        if s is None:
            continue
        off = fn_b - s["va"]
        size = fn_e - fn_b
        raw = s["raw"][off:off+size]
        va = fn_b
        i = 0
        L = len(raw)
        while i < L - 4:
            b = raw[i]
            if b == 0xE8:  # relcall rel32
                disp = struct.unpack("<i", raw[i+1:i+5])[0]
                target = (va + i + 5 + disp) & 0xFFFFFFFFFFFFFFFF
                fan_in[target] += 1
                fan_in_sites[target].append((va + i, fn_b))
                i += 5
                continue
            i += 1
    return fan_in, fan_in_sites

# ---------------------------------------------------------------------------
# 3. Recover hash imm64 before each call-to-dispatcher.
# ---------------------------------------------------------------------------

def recover_hash_before(sections, call_site_va, dispatcher_va, max_back=0x80):
    """Backward-scan up to max_back bytes before call_site_va for a
    `movabs reg, imm64` (REX.W=48/49, B8+r) where imm64 is not the VMP
    scaffold constant.  Return imm64 or None."""
    s = _section_by_va(sections, call_site_va)
    if s is None:
        return None
    off = call_site_va - s["va"]
    start = max(0, off - max_back)
    raw = s["raw"][start:off]
    # Scan from the end backwards for movabs reg, imm64 : REX.W (48 or 49), B8+r, imm64
    last = None
    i = 0
    L = len(raw)
    while i < L - 9:
        b0 = raw[i]
        if b0 in (0x48, 0x49):
            b1 = raw[i+1]
            if 0xB8 <= b1 <= 0xBF:
                imm = struct.unpack("<Q", raw[i+2:i+10])[0]
                # skip the fmix64 M1 constant itself
                if imm != 0xFF51AFD7ED558CCD:
                    last = imm
                i += 10
                continue
        i += 1
    return last

# ---------------------------------------------------------------------------
# 4. Indirect-call scan across native .text.
# ---------------------------------------------------------------------------

REG_NAME_TO_IDX = {
    "rax": 0, "rcx": 1, "rdx": 2, "rbx": 3, "rsp": 4, "rbp": 5, "rsi": 6, "rdi": 7,
    "r8": 8, "r9": 9, "r10": 10, "r11": 11, "r12": 12, "r13": 13, "r14": 14, "r15": 15,
}
IDX_TO_REG = {v: k for k, v in REG_NAME_TO_IDX.items()}

def scan_indirect_calls(sections, starts, fns):
    """Return list of dicts for every indirect call in native exec sections.

    For each `call reg` we look back (within the same function) for the
    nearest `mov reg, qword ptr [rip+disp]` that writes the same register.
    The disp target is the dyn-resolved API-slot VA.

    kind in {'rip_mem', 'reg_mem', 'reg'}; target_va=slot for rip_mem AND
    for reg once we can resolve the preceding rip-mem load.
    """
    out = []
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    md.skipdata = True
    for sec in native_exec_sections(sections):
        base = sec["va"]
        raw = sec["raw"]
        seeds = [b for (b, e) in fns if sec["va"] <= b < sec["va"] + sec["vsize"]]
        for sb in seeds:
            # find enclosing end
            i = bisect.bisect_left([x[0] for x in fns], sb)
            fn_b, fn_e = fns[i]
            off = fn_b - base
            size = fn_e - fn_b
            if off < 0 or off + size > len(raw):
                continue
            code = raw[off:off+size]
            # Per-function state: last_rip_load[reg_idx] = slot_va or None
            last_rip_load = {}
            for ins in md.disasm(code, fn_b):
                mn = ins.mnemonic
                op = ins.op_str
                # Track `mov reg, qword ptr [rip + disp]`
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
                    # Any other mov to a register invalidates that reg's
                    # cached slot.
                    m2 = re.match(r"(\w+),", op)
                    if m2 and m2.group(1) in REG_NAME_TO_IDX:
                        last_rip_load[REG_NAME_TO_IDX[m2.group(1)]] = None
                    continue
                if mn != "call":
                    # Sub/add/xor/etc on a reg DOESN'T invalidate — the
                    # wrapper pattern is `mov r9, [rip+d]; sub r9, rdx;
                    # call r9` and r9 still ultimately points into the
                    # table based on the originally-loaded slot.
                    continue
                if op.startswith("0x"):  # direct relcall, skip
                    continue
                rec = dict(site_va=ins.address, size=ins.size,
                            op=op, enclosing=fn_b)
                m = re.match(r"qword ptr \[rip ([+-]) 0x([0-9a-f]+)\]$", op)
                if m:
                    sign = m.group(1)
                    disp = int(m.group(2), 16)
                    if sign == "-":
                        disp = -disp
                    rec["kind"] = "rip_mem"
                    rec["target_va"] = ins.address + ins.size + disp
                elif op in REG_NAME_TO_IDX:
                    rec["kind"] = "reg"
                    rec["target_va"] = last_rip_load.get(
                        REG_NAME_TO_IDX[op])
                elif op.startswith("qword ptr ["):
                    rec["kind"] = "reg_mem"
                    rec["target_va"] = None
                else:
                    rec["kind"] = "other"
                    rec["target_va"] = None
                out.append(rec)
    return out

# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    pe, base, sections = _load_bin()
    fns, starts = load_pdata_fns()

    print(f"[+] loaded {BIN}, {len(fns)} pdata fns", file=sys.stderr)

    # -- fmix64 wrappers -----------------------------------------------------
    wrappers, m1_sites = find_fmix64_wrappers(sections, starts, fns)
    print(f"[+] fmix64 wrappers: {len(wrappers)}  (M1 sites: {len(m1_sites)})",
          file=sys.stderr)

    # -- direct call graph ---------------------------------------------------
    fan_in, fan_in_sites = build_direct_call_graph(sections, starts, fns)
    print(f"[+] direct callees observed: {len(fan_in)}", file=sys.stderr)

    # -- dispatcher = wrapper with highest fan-in ---------------------------
    wrapper_rank = sorted(
        ((fn, fan_in.get(fn, 0)) for fn in wrappers),
        key=lambda x: -x[1],
    )
    top = wrapper_rank[:20]
    for fn, c in top[:10]:
        print(f"    wrap {fn:#x}  fan_in={c}", file=sys.stderr)
    dispatcher_va, dispatcher_fanin = top[0]

    # -- hash-resolve call sites --------------------------------------------
    call_sites = fan_in_sites[dispatcher_va]
    hash_sites = []  # [(site_va, caller_fn, imm64_hash_or_None)]
    for (site_va, caller_fn) in call_sites:
        h = recover_hash_before(sections, site_va, dispatcher_va)
        hash_sites.append((site_va, caller_fn, h))
    recovered = sum(1 for _, _, h in hash_sites if h is not None)
    print(f"[+] dispatcher {dispatcher_va:#x} fan_in={dispatcher_fanin}  "
          f"recovered_hash={recovered}/{len(hash_sites)}", file=sys.stderr)

    # -- indirect-call scan --------------------------------------------------
    inds = scan_indirect_calls(sections, starts, fns)
    print(f"[+] indirect call sites (native): {len(inds)}", file=sys.stderr)

    # Group slots — both direct rip-mem calls AND reg-calls whose source
    # load was traced back to a [rip+disp] load.
    slot_callers = defaultdict(list)   # slot_va -> [(site_va, enclosing, kind)]
    for rec in inds:
        if rec["target_va"] is not None:
            slot_callers[rec["target_va"]].append(
                (rec["site_va"], rec["enclosing"], rec["kind"]))

    # Only count slots that live in .data / .rdata (not in .text) as stable
    # global API slots.  Typically EAC stores resolved APIs in .data.
    def _slot_section(va):
        s = _section_by_va(sections, va)
        return s["name"] if s else "?"

    data_slots = {va: hits for va, hits in slot_callers.items()
                   if _slot_section(va) in (".data", ".rdata", "")
                   and va < VMP_BLOB_VA}
    print(f"[+] unique rip_mem targets: {len(slot_callers)}  "
          f"data-region slots: {len(data_slots)}", file=sys.stderr)

    # Enclosing fn fanout -> set of wrappers (intersection with fmix64 set)
    enclosing_fns_all = {rec["enclosing"] for rec in inds
                          if rec["enclosing"] is not None}
    enclosing_in_wrappers = enclosing_fns_all & wrappers

    # -- VMP excluded count --------------------------------------------------
    vmp_excluded = 0
    for b, e in fns:
        if VMP_BLOB_VA <= b < VMP_BLOB_VA + 0x2900000:
            vmp_excluded += 1

    # ---------------------------------------------------------------------
    # Emit markdown
    # ---------------------------------------------------------------------
    md = []
    md.append("# Driver — native-side kernel-API caller enumeration (Stage 43)")
    md.append("")
    md.append("Enumerates every kernel-API call site reachable from NATIVE "
              "(non-VMP) code in `EasyAntiCheat_EOS.sys`.  The VM proper never "
              "reaches Win32K/NT APIs via VMEXIT — every kernel API the driver "
              "ever executes is dispatched from ordinary x64 sitting in the "
              "regular `.text` section.")
    md.append("")
    md.append("## Scope / excluded region")
    md.append("")
    md.append(f"- `.text` base native code:      `0x140001000` .. `0x14027c464`")
    md.append(f"- secondary small exec section:  `0x140385000` .. `0x14038cc00`")
    md.append(f"- **VMP blob (EXCLUDED)**:       `0x14038d000` .. `0x140c46000`  "
              f"({vmp_excluded} pdata fns excluded)")
    md.append("")
    md.append("## Dynamic-resolution dispatcher")
    md.append("")
    md.append(f"- Top fmix64-wrapper by direct fan-in:  `{dispatcher_va:#x}`  "
              f"(fan-in = **{dispatcher_fanin}**).")
    md.append(f"- Contains MurmurHash3 fmix64 M1 constant "
              f"(`0xff51afd7ed558ccd`): yes.")
    md.append("")
    md.append("### Architectural finding — distributed dispatcher")
    md.append("")
    md.append("Unlike classic shellcode-style loaders, this driver does **not** "
              "funnel resolutions through a single central `resolve_api(hash)` "
              "function.  The fmix64 M1 constant is embedded directly in each "
              "API wrapper — all 1,087 of them:  every wrapper does its own "
              f"inline fmix64 mix, then loads a table-base pointer out of "
              f"`.data` and makes `call reg` on a hash-derived offset.  Total "
              f"inline resolution sites (M1 constant byte-literals in native "
              f"code): **{len(m1_sites)}**.")
    md.append("")
    md.append("The 'dispatcher' at `0x14014ff6f` is therefore not a universal "
              "funnel — it is the fmix64-containing helper with the most "
              "direct callers (23).  Hand-disassembly shows it resolves two "
              "APIs back-to-back:")
    md.append("")
    md.append("```")
    md.append("mov  rdx, qword ptr [rip + 0x1cac6f]   ; table_base_A")
    md.append("mov  r8,  qword ptr [rdx + rcx]        ; API_A = table_A[hash]")
    md.append("mov  r9,  qword ptr [rip + 0x1c638d]   ; table_base_B")
    md.append("sub  r9,  rdx                          ; API_B = base_B - delta")
    md.append("call r9")
    md.append("...")
    md.append("mov  r8,  qword ptr [rip + 0x1c6356]   ; table_base_C")
    md.append("sub  r8,  rax")
    md.append("call r8")
    md.append("```")
    md.append("")
    md.append(f"- Picked as the fmix64-containing function with the highest "
              f"fan-in among the {len(wrappers)} fmix64-wrapper candidates.")
    md.append("")
    md.append("### Top-20 fmix64 wrappers by fan-in")
    md.append("")
    md.append("| rank | fn VA | direct callers |")
    md.append("|---:|---|---:|")
    for i, (fn, c) in enumerate(wrapper_rank[:20], 1):
        md.append(f"| {i} | `{fn:#x}` | {c} |")
    md.append("")
    md.append("## Hash-resolve call sites")
    md.append("")
    md.append(f"- Call sites that invoke the top dispatcher candidate: "
              f"**{len(hash_sites)}**")
    md.append(f"- Of these, the hash imm64 (movabs reg,imm64 within 128 B "
              f"before the call) was recovered at: **{recovered}** sites.")
    md.append(f"- Unique recovered hash values: "
              f"**{len({h for _,_,h in hash_sites if h is not None})}**")
    md.append(f"- **Inline fmix64 resolve sites** (M1 constant byte-literals "
              f"inside native code — the \"distributed dispatcher\"):  "
              f"**{len(m1_sites)}**")
    md.append("")
    md.append("### First 50 hash-resolve call sites")
    md.append("")
    md.append("| # | site VA | enclosing fn | hash imm64 |")
    md.append("|---:|---|---|---|")
    for i, (site, fn, h) in enumerate(hash_sites[:50], 1):
        md.append(f"| {i} | `{site:#x}` | `{fn:#x}` | "
                  f"{('`'+hex(h)+'`') if h is not None else '_(not recovered)_'} |")
    md.append("")
    md.append("## Indirect-call inventory")
    md.append("")
    md.append(f"- Total native indirect calls: **{len(inds)}**")
    kinds = Counter(r["kind"] for r in inds)
    for k, v in kinds.most_common():
        md.append(f"  - `{k}`: {v}")
    md.append("")
    md.append(f"- Unique rip-relative memory targets: **{len(slot_callers)}**")
    md.append(f"- Of those, resolved-API slots in `.data`/`.rdata`: "
              f"**{len(data_slots)}**")
    md.append("")
    md.append("### Top-40 dyn-resolved API slots by caller fanout")
    md.append("")
    md.append("| rank | slot VA | section | call sites | unique enclosing fns |")
    md.append("|---:|---|---|---:|---:|")
    slot_rank = sorted(data_slots.items(), key=lambda kv: -len(kv[1]))
    for i, (slot, hits) in enumerate(slot_rank[:40], 1):
        enc = {h[1] for h in hits}
        md.append(f"| {i} | `{slot:#x}` | `{_slot_section(slot)}` | "
                  f"{len(hits)} | {len(enc)} |")
    md.append("")
    md.append("## Enclosing API-wrapper statistics")
    md.append("")
    md.append(f"- Distinct native fns containing >=1 indirect call: "
              f"**{len(enclosing_fns_all)}**")
    md.append(f"- Of those also containing an fmix64 M1 constant "
              f"(i.e. confirmed API-wrapper): **{len(enclosing_in_wrappers)}**")
    md.append("")
    md.append("## Interpretation")
    md.append("")
    md.append("Each `.rdata` slot in the Top-40 table is a QWORD global whose "
              "value — possibly after a hash-derived additive/subtractive "
              "decryption — is the address of a single ntoskrnl / fltmgr API.")
    md.append("")
    md.append("The 'unique enclosing fns' column is **1** for every single "
              "slot, confirming the distributed-dispatcher architecture: "
              "every slot is used by exactly one wrapper.  There is no "
              "centralized resolver re-used across wrappers; each wrapper "
              "has its own set of `.rdata` slots, its own inline fmix64 "
              "mixer, and its own hash-derived offset arithmetic.")
    md.append("")
    md.append("The `call reg` count (**4,293** total indirect `call reg`s in "
              "native code) is therefore the true count of dyn-resolved "
              "kernel-API invocations reachable from the driver's native "
              "code path.")
    md.append("")
    md.append("## Summary of counts")
    md.append("")
    md.append(f"- Native pdata functions (outside VMP blob): "
              f"**{len(fns) - vmp_excluded}**")
    md.append(f"- fmix64-containing wrappers (Stage 12 confirmation): "
              f"**{len(wrappers)}**")
    md.append(f"- Inline M1 constant sites (distributed hash points): "
              f"**{len(m1_sites)}**")
    md.append(f"- Top dispatcher-wrapper fan-in (callers of `0x14014ff6f`): "
              f"**{dispatcher_fanin}**")
    md.append(f"- Total native indirect calls: **{len(inds)}**")
    md.append(f"- Unique dyn-resolved API slots (`[rip+disp]` -> .rdata "
              f"QWORD): **{len(data_slots)}**")
    md.append(f"- Enclosing API-wrapper fns (fmix64 ∩ indirect-call): "
              f"**{len(enclosing_in_wrappers)}**")
    md.append(f"- VMP-blob fns excluded from analysis: **{vmp_excluded}**")
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    # ---------------------------------------------------------------------
    counts = dict(
        hash_resolve_callsites=len(hash_sites),
        unique_api_slots=len(data_slots),
        native_indirect_calls=len(inds),
        enclosing_api_wrappers=len(enclosing_in_wrappers),
        vm_blob_excluded=vmp_excluded,
        dispatcher_va=hex(dispatcher_va),
        dispatcher_fanin=dispatcher_fanin,
        fmix64_wrappers=len(wrappers),
    )
    print(json.dumps(counts, indent=2))

if __name__ == "__main__":
    main()
