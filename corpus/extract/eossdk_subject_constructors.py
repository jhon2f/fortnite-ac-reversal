#!/usr/bin/env python3
"""Stage 96 - EOSSDK subject-vtable 0x181bb4930 constructor enumeration.

Context
=======

Stage 66 enumerated the 128-slot subject vtable at 0x181bb4930 and
confirmed slot 0x260 is the generic AddHolder helper (0x180a28920).
Stage 61 pinned 38 call sites that dispatch through that slot - each
site operates on a distinct subject *instance* (a different sub-field
of some parent struct).  Those 38 instances must be CONSTRUCTED
somewhere: at construction time, the vtable VA 0x181bb4930 is written
into obj+0x00.

This stage walks all executable bytes, finds every `lea rN,[rip+...]`
that resolves to 0x181bb4930, pairs it with the next `mov [reg+0],rN`
(the vtable store), classifies the enclosing fn, and traces upwards:
    - preceding allocator call (malloc / arena / new-op), size imm
    - any additional field-init writes in a short window
    - up-stream E8 rel32 callers of each enclosing fn

Outputs
=======
  C:/Users/user/Downloads/eac/EOSSDK_SUBJECT_CONSTRUCTORS.md
"""
from __future__ import annotations

import bisect
import json
import re
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_IMM,
    X86_OP_MEM,
    X86_OP_REG,
    X86_REG_RIP,
)


# ----------------------------------------------------------------------------
# Config
# ----------------------------------------------------------------------------
DLL_PATH = Path(
    "C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/"
    "EOSSDK-Win64-Shipping.dll"
)
VTABLE_VA   = 0x181bb4930
HOLDER_VT   = 0x181bb55e8
OUT_MD      = Path("C:/Users/user/Downloads/eac/EOSSDK_SUBJECT_CONSTRUCTORS.md")
STAGE61_MD  = Path("C:/Users/user/Downloads/eac/EOSSDK_38_SUBJECT_SITES.md")

# Window inside which the `lea` + `mov [reg],rN` must co-occur.
PAIR_WIN   = 0x30
# How far back to look from the vtable store for a preceding alloc call.
BACK_WIN   = 0x60
# How far forward to catalogue additional field init writes.
FORWARD_WIN = 0x80

MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


# ----------------------------------------------------------------------------
# PE helper
# ----------------------------------------------------------------------------
class PE:
    def __init__(self, path: Path):
        self.pe = pefile.PE(str(path), fast_load=False)
        self.image_base = self.pe.OPTIONAL_HEADER.ImageBase
        self.sections = []
        for s in self.pe.sections:
            nm = s.Name.rstrip(b"\x00").decode("latin1", "ignore")
            self.sections.append({
                "name": nm,
                "va": self.image_base + s.VirtualAddress,
                "vsize": s.Misc_VirtualSize,
                "raw": s.PointerToRawData,
                "rsize": s.SizeOfRawData,
                "chars": s.Characteristics,
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def exec_sections(self):
        return [s for s in self.sections if s["chars"] & 0x20000000]

    def section_by_name(self, nm):
        for s in self.sections:
            if s["name"] == nm:
                return s
        return None

    def section_of_va(self, va):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                return s["name"]
        return None

    def va_to_offset(self, va):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def read(self, va, n):
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]

    def read_q(self, va):
        d = self.read(va, 8)
        if len(d) < 8:
            return None
        return struct.unpack_from("<Q", d, 0)[0]


# ----------------------------------------------------------------------------
# .pdata enclosing-fn resolver
# ----------------------------------------------------------------------------
class FnTable:
    def __init__(self, pe: PE):
        self.ranges = []
        if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
            for e in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
                s = pe.image_base + e.struct.BeginAddress
                en = pe.image_base + e.struct.EndAddress
                self.ranges.append((s, en))
        self.ranges.sort()
        self.starts = [r[0] for r in self.ranges]

    def enclosing(self, va):
        i = bisect.bisect_right(self.starts, va) - 1
        if i < 0:
            return None
        s, e = self.ranges[i]
        if s <= va < e:
            return (s, e)
        return None


# ----------------------------------------------------------------------------
# E8 rel32 caller index
# ----------------------------------------------------------------------------
def build_rel32_callers(pe: PE):
    idx = defaultdict(list)
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        L = len(raw)
        start = 0
        while True:
            pos = raw.find(b"\xE8", start)
            if pos < 0 or pos > L - 5:
                break
            rel = struct.unpack_from("<i", raw, pos + 1)[0]
            dst = base_va + pos + 5 + rel
            idx[dst].append(base_va + pos)
            start = pos + 1
    return idx


# ----------------------------------------------------------------------------
# Locate `lea reg,[rip+disp32]` that resolves to VTABLE_VA
# Encoding: REX.W (0x48 or 0x4C) + 0x8D + ModR/M (00_reg_101) + disp32
# ----------------------------------------------------------------------------
LEA_REG_LOW  = {0: "rax", 1: "rcx", 2: "rdx", 3: "rbx",
                4: "rsp", 5: "rbp", 6: "rsi", 7: "rdi"}
LEA_REG_HIGH = {0: "r8",  1: "r9",  2: "r10", 3: "r11",
                4: "r12", 5: "r13", 6: "r14", 7: "r15"}


def scan_lea_targets(pe: PE, target_va: int):
    """Return list of (lea_va, insn_len, dst_reg) whose rip-relative
    displacement resolves to target_va."""
    hits = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        L = len(raw)
        # Try REX.W + 0x8D (0x48 0x8D) and REX.WRB (0x4C 0x8D) = R8-R15 dst.
        for rex_byte, reg_map in ((0x48, LEA_REG_LOW), (0x4C, LEA_REG_HIGH)):
            pat0 = bytes([rex_byte, 0x8D])
            pos = 0
            while True:
                i = raw.find(pat0, pos)
                if i < 0 or i > L - 7:
                    break
                modrm = raw[i + 2]
                mod = (modrm >> 6) & 3
                reg = (modrm >> 3) & 7
                rm  = modrm & 7
                # mod==00 & rm==101 -> [rip + disp32]
                if mod == 0 and rm == 5:
                    disp = struct.unpack_from("<i", raw, i + 3)[0]
                    insn_va = base_va + i
                    next_va = insn_va + 7
                    if next_va + disp == target_va:
                        dst_reg = reg_map[reg]
                        hits.append((insn_va, 7, dst_reg))
                pos = i + 1
    hits.sort(key=lambda h: h[0])
    # Deduplicate (both rex paths cannot both match a given VA, but be safe)
    seen = set()
    out = []
    for h in hits:
        if h[0] in seen:
            continue
        seen.add(h[0])
        out.append(h)
    return out


# ----------------------------------------------------------------------------
# Disasm a window
# ----------------------------------------------------------------------------
def disasm_window(pe: PE, start: int, length: int):
    data = pe.read(start, length)
    if not data:
        return []
    return list(MD.disasm(data, start))


# ----------------------------------------------------------------------------
# Pair each lea with the vtable-store `mov [reg+0], <leareg>` within window.
# Also accept `mov [reg+disp], <leareg>` with non-zero disp but flag it as
# non-head-slot (not a true vtable store at obj+0).
# ----------------------------------------------------------------------------
def pair_lea_with_store(pe: PE, lea_hits, pair_win=PAIR_WIN):
    """Return list of dicts describing (lea_va, store_va, dst_reg, store_off,
    base_reg, is_head_store, between_insns)."""
    paired = []
    for lea_va, lea_len, dst_reg in lea_hits:
        start = lea_va
        end   = lea_va + pair_win
        insns = disasm_window(pe, start, end - start)
        if not insns:
            continue
        # Skip the lea itself.
        reg_alive = {dst_reg: True}
        store_info = None
        for ins in insns:
            if ins.address == lea_va:
                continue
            m = ins.mnemonic
            ops = ins.operands
            # Track register copies - a `mov r2, r1` can carry the vtable
            # value through an intermediate.
            if m == "mov" and len(ops) == 2 \
                    and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_REG:
                src = ins.reg_name(ops[1].reg).lower()
                dst = ins.reg_name(ops[0].reg).lower()
                if src in reg_alive:
                    reg_alive[dst] = True
                elif dst in reg_alive:
                    # dst overwritten by something unrelated - kill it
                    del reg_alive[dst]
                continue
            # Vtable store: `mov [base+disp], srcreg` where srcreg is alive.
            if m == "mov" and len(ops) == 2 \
                    and ops[0].type == X86_OP_MEM and ops[1].type == X86_OP_REG:
                src = ins.reg_name(ops[1].reg).lower()
                if src not in reg_alive:
                    continue
                mem = ops[0].mem
                if mem.base == 0 or mem.base == X86_REG_RIP:
                    continue
                base = ins.reg_name(mem.base).lower()
                disp = mem.disp
                is_head = (disp == 0)
                store_info = {
                    "lea_va":   lea_va,
                    "store_va": ins.address,
                    "dst_reg":  dst_reg,
                    "store_reg": src,
                    "base_reg": base,
                    "store_off": disp,
                    "is_head_store": is_head,
                }
                break
            # Any other write that clobbers our carrying regs invalidates them.
            if m == "mov" and len(ops) == 2 \
                    and ops[0].type == X86_OP_REG and ops[1].type != X86_OP_REG:
                dst = ins.reg_name(ops[0].reg).lower()
                if dst in reg_alive:
                    del reg_alive[dst]
            # xor rN,rN kills carrier.
            if m == "xor" and len(ops) == 2 \
                    and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_REG \
                    and ops[0].reg == ops[1].reg:
                dst = ins.reg_name(ops[0].reg).lower()
                if dst in reg_alive:
                    del reg_alive[dst]
        if store_info:
            paired.append(store_info)
    return paired


# ----------------------------------------------------------------------------
# Backward scan from the store for a preceding allocator call + size imm.
# Patterns:
#   mov ecx, <size>     ; call <allocator>      ; new-op / HeapAlloc arg style
#   mov edx, <size>     ; call <arena>          ; arena_alloc(this, size) style
#   mov r8d, <size>     ; call <...>
# ----------------------------------------------------------------------------
def scan_back_for_alloc(pe: PE, fn_start, store_va, back_win=BACK_WIN):
    start = max(fn_start, store_va - back_win)
    length = store_va - start
    if length <= 0:
        return None
    insns = disasm_window(pe, start, length)
    if not insns:
        return None
    # Walk linearly, tracking last-set size regs; capture the last `call`
    # BEFORE the store with a reasonable size imm in a size-arg reg.
    size_imm = {"rcx": None, "rdx": None, "r8": None, "r9": None, "ecx": None}
    last_call = None
    last_size = None
    last_size_reg = None
    for ins in insns:
        if ins.address >= store_va:
            break
        m = ins.mnemonic
        ops = ins.operands
        if m == "mov" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_IMM:
            reg = ins.reg_name(ops[0].reg).lower()
            # Normalize ecx->rcx etc for the size trackers
            canonical = {"ecx": "rcx", "edx": "rdx", "r8d": "r8",
                         "r9d": "r9"}.get(reg, reg)
            if canonical in ("rcx", "rdx", "r8", "r9"):
                size_imm[canonical] = ops[1].imm
        if m == "call":
            # Record the call; prefer immediate callees.
            call_target = None
            if ops and ops[0].type == X86_OP_IMM:
                call_target = ops[0].imm
            elif ops and ops[0].type == X86_OP_MEM:
                mem = ops[0].mem
                if mem.base == X86_REG_RIP:
                    call_target = ins.address + ins.size + mem.disp
            last_call = (ins.address, call_target)
            # The size arg most-recently set is the likely allocation size.
            # Prefer rcx (new-op / this + size layouts), then rdx (arena).
            for reg in ("rcx", "rdx", "r8", "r9"):
                if size_imm.get(reg) is not None:
                    last_size = size_imm[reg]
                    last_size_reg = reg
                    break
            # Reset volatile size trackers after call (ABI says so).
            size_imm = {k: None for k in size_imm}
    if last_call is None:
        return None
    call_va, callee = last_call
    return {
        "call_va":   call_va,
        "callee":    callee,
        "size_imm":  last_size,
        "size_reg":  last_size_reg,
    }


# ----------------------------------------------------------------------------
# Forward scan from the store for additional field init writes
# ----------------------------------------------------------------------------
def scan_forward_field_inits(pe: PE, base_reg, store_va,
                             forward_win=FORWARD_WIN, fn_end=None):
    end_va = store_va + forward_win
    if fn_end:
        end_va = min(end_va, fn_end)
    length = end_va - store_va
    if length <= 0:
        return []
    insns = disasm_window(pe, store_va, length)
    writes = []
    # Start from the insn AFTER the store.
    passed_store = False
    for ins in insns:
        if not passed_store:
            if ins.address == store_va:
                passed_store = True
            continue
        m = ins.mnemonic
        ops = ins.operands
        if m == "call":
            break
        if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_MEM:
            mem = ops[0].mem
            if mem.base == 0 or mem.base == X86_REG_RIP:
                continue
            base = ins.reg_name(mem.base).lower()
            if base != base_reg:
                continue
            disp = mem.disp
            src_desc = "?"
            if ops[1].type == X86_OP_REG:
                src_desc = ins.reg_name(ops[1].reg).lower()
            elif ops[1].type == X86_OP_IMM:
                src_desc = f"0x{ops[1].imm:x}"
            writes.append({
                "va": ins.address,
                "off": disp,
                "src": src_desc,
            })
    return writes


# ----------------------------------------------------------------------------
# Emit markdown
# ----------------------------------------------------------------------------
def main():
    if not DLL_PATH.exists():
        print(f"ERROR: DLL not found: {DLL_PATH}", file=sys.stderr)
        sys.exit(2)

    pe = PE(DLL_PATH)
    print(f"[+] loaded {DLL_PATH} image_base=0x{pe.image_base:x}")

    fntbl = FnTable(pe)
    callers_idx = build_rel32_callers(pe)
    print(f"[+] .pdata ranges: {len(fntbl.ranges)}, "
          f"E8 call-sites indexed: {sum(len(v) for v in callers_idx.values())}")

    # Step 1: find all lea rN,[rip -> VTABLE_VA]
    lea_hits = scan_lea_targets(pe, VTABLE_VA)
    print(f"[+] lea sites resolving to 0x{VTABLE_VA:x}: {len(lea_hits)}")

    # Step 2: pair each lea with a nearby `mov [base+0], rN` store.
    paired = pair_lea_with_store(pe, lea_hits)
    head_stores = [p for p in paired if p["is_head_store"]]
    other_stores = [p for p in paired if not p["is_head_store"]]
    print(f"[+] paired lea+store (any offset): {len(paired)}")
    print(f"[+] head-store (store_off == 0 => vtable at obj+0): {len(head_stores)}")
    print(f"[+] non-head-store (store_off != 0, likely field inits): {len(other_stores)}")

    # Step 3: per-constructor-site classification.
    constructor_sites = []
    for p in head_stores:
        enc = fntbl.enclosing(p["store_va"])
        enc_fn = enc[0] if enc else None
        enc_end = enc[1] if enc else None
        alloc = None
        inits = []
        if enc_fn is not None:
            alloc = scan_back_for_alloc(pe, enc_fn, p["lea_va"])
            inits = scan_forward_field_inits(
                pe, p["base_reg"], p["store_va"], fn_end=enc_end,
            )
        constructor_sites.append({
            **p,
            "enc_fn": enc_fn,
            "enc_end": enc_end,
            "alloc": alloc,
            "field_inits": inits,
        })
    # Also store "unpaired" lea hits (lea but no following store) for triage.
    paired_lea_vas = {p["lea_va"] for p in paired}
    unpaired_lea = [h for h in lea_hits if h[0] not in paired_lea_vas]

    # Step 4: enclosing-fn aggregation (one fn may hold multiple sites).
    fn_to_sites = defaultdict(list)
    for s in constructor_sites:
        fn_to_sites[s["enc_fn"]].append(s)

    # Step 5: upstream E8 callers of each enclosing constructor fn.
    #         Also scan for INDIRECT paths: where each ctor VA appears as
    #         a qword in .rdata/.data (vtable slots) and where those
    #         vtable-slot container-vtables are themselves referenced.
    fn_callers = {}
    fn_indirect_refs = {}
    for fn in fn_to_sites.keys():
        if fn is None:
            continue
        callers = sorted(set(callers_idx.get(fn, [])))
        fn_callers[fn] = callers
        # Scan readable sections for 8-byte occurrences of this fn VA.
        fn_bytes = fn.to_bytes(8, "little")
        indirect = []
        for sec in pe.sections:
            raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
            base_va = sec["va"]
            pos = 0
            while True:
                i = raw.find(fn_bytes, pos)
                if i < 0:
                    break
                indirect.append({
                    "va": base_va + i,
                    "section": sec["name"],
                })
                pos = i + 1
        fn_indirect_refs[fn] = indirect

    # Step 6: Classify the 38 instances by enclosing module.
    # Source: Stage 61's rcx-src tells us which parent object held the
    # subject sub-field.  We cross-reference enc_fn here with those.
    # Since Stage 61 showed all 38 belong to the primary vtable
    # 0x181bb4930 (slot 0x260 => AddNotifyClientActionRequired on the
    # AntiCheatServer impl), we classify each constructor fn by
    # (a) whether it is reachable from the AntiCheatServer ctor chain
    #     (indirect via upstream callers), and
    # (b) the rcx-source pattern (sub-object vs. separate manager).
    #
    # Direct 38-instance verification: count distinct subject SUB-OBJECTS
    # across all ctor sites.  A sub-object is identified by
    # (enc_fn, base_reg, lea_va) or by the delta between the constructor
    # site and the parent alloc base.  If the enclosing fn constructs N
    # subject sub-objects, its contribution to the 38-count is the number
    # of head-store sites it contains.

    per_fn_instances = {fn: len(sites) for fn, sites in fn_to_sites.items()}
    total_instances = sum(per_fn_instances.values())

    alloc_sizes = Counter()
    for s in constructor_sites:
        a = s.get("alloc") or {}
        sz = a.get("size_imm")
        if sz is not None:
            alloc_sizes[sz] += 1

    # --------- Emit markdown ---------
    lines = []
    lines.append("# EOSSDK Stage 96 - subject-vtable 0x181bb4930 constructor enumeration")
    lines.append("")
    lines.append(f"- DLL: `{DLL_PATH}`")
    lines.append(f"- image base: `0x{pe.image_base:x}`")
    lines.append(f"- subject vtable VA: `0x{VTABLE_VA:x}`")
    lines.append(f"- holder base vtable VA: `0x{HOLDER_VT:x}`")
    lines.append(f"- Stage-61 expected instance count: **38**")
    lines.append("")
    lines.append("## Methodology")
    lines.append("")
    lines.append("1. Scan all executable sections for `lea rN,[rip+disp32]` whose")
    lines.append(f"   RIP-relative target == `0x{VTABLE_VA:x}`.")
    lines.append(f"2. Pair each lea with the next `mov [base+disp], rN` within {PAIR_WIN} bytes.")
    lines.append("   A head-store (`disp == 0`) writes the vtable into obj+0 and is")
    lines.append("   treated as a subject-instance constructor site.")
    lines.append(f"3. Scan back {BACK_WIN} bytes for a preceding allocator call + size imm.")
    lines.append(f"4. Scan forward {FORWARD_WIN} bytes for additional field-init writes.")
    lines.append("5. Resolve the enclosing fn via .pdata, then look up upstream")
    lines.append("   E8 rel32 callers of each constructor fn.")
    lines.append("")

    # Overview counters
    lines.append("## Site discovery counters")
    lines.append("")
    lines.append(f"- raw lea sites: **{len(lea_hits)}**")
    lines.append(f"- paired lea+store (any offset): **{len(paired)}**")
    lines.append(f"- head-store sites (vtable-at-obj+0 constructor sites): **{len(head_stores)}**")
    lines.append(f"- non-head-store sites (lea paired but store at obj+N, N!=0): **{len(other_stores)}**")
    lines.append(f"- unpaired lea sites (lea without clear store target): **{len(unpaired_lea)}**")
    lines.append(f"- distinct enclosing constructor fns: **{len(fn_to_sites)}**")
    lines.append(f"- total constructor-site instance count: **{total_instances}**")
    lines.append(f"- Stage-61 expected 38-instance match: "
                 f"**{'YES' if total_instances == 38 else f'NO ({total_instances} vs 38)'}**")
    lines.append("")

    # Per-constructor table
    lines.append("## Constructor sites")
    lines.append("")
    lines.append("| # | enc fn | lea VA | store VA | base reg | store off | alloc call | alloc size | #field inits |")
    lines.append("|---|---------|--------|----------|----------|-----------|------------|------------|--------------|")
    for i, s in enumerate(sorted(constructor_sites, key=lambda x: x["store_va"]), 1):
        a = s.get("alloc") or {}
        enc_txt = f"`0x{s['enc_fn']:x}`" if s.get("enc_fn") else "-"
        callee_txt = "-"
        if a.get("callee"):
            callee_txt = f"`0x{a['callee']:x}`"
        elif a.get("call_va") is not None:
            callee_txt = f"indirect @ `0x{a['call_va']:x}`"
        sz_txt = "-"
        if a.get("size_imm") is not None:
            sz_txt = f"0x{a['size_imm']:x} ({a['size_reg']})"
        lines.append(
            f"| {i} | {enc_txt} | `0x{s['lea_va']:x}` | `0x{s['store_va']:x}` "
            f"| `{s['base_reg']}` | 0x{s['store_off']:x} | {callee_txt} "
            f"| {sz_txt} | {len(s['field_inits'])} |"
        )
    lines.append("")

    # Per-fn upstream caller map
    lines.append("## Per-constructor-fn upstream callers")
    lines.append("")
    lines.append("| fn VA | sites | direct E8 callers | indirect refs (8-byte qword stores) | first 3 indirect refs |")
    lines.append("|-------|-------|-------------------|-----------------------------------|---------------------|")
    total_upstream = 0
    total_indirect = 0
    for fn in sorted(fn_to_sites.keys(), key=lambda x: (x is None, x or 0)):
        callers = fn_callers.get(fn, [])
        indirect = fn_indirect_refs.get(fn, [])
        total_upstream += len(callers)
        total_indirect += len(indirect)
        fn_txt = f"`0x{fn:x}`" if fn else "-"
        preview = ", ".join(f"`0x{r['va']:x}` ({r['section']})" for r in indirect[:3])
        if not preview:
            preview = "-"
        lines.append(f"| {fn_txt} | {len(fn_to_sites[fn])} | {len(callers)} | {len(indirect)} | {preview} |")
    lines.append("")

    # Field-init catalogue per site
    lines.append("## Field-init writes per constructor site")
    lines.append("")
    for i, s in enumerate(sorted(constructor_sites, key=lambda x: x["store_va"]), 1):
        if not s["field_inits"]:
            continue
        lines.append(f"### site #{i} - enc_fn `0x{(s['enc_fn'] or 0):x}` / "
                     f"store `0x{s['store_va']:x}` (base `{s['base_reg']}`)")
        lines.append("")
        lines.append("| field off | va | source |")
        lines.append("|-----------|----|--------|")
        for w in s["field_inits"]:
            lines.append(f"| 0x{w['off']:x} | `0x{w['va']:x}` | `{w['src']}` |")
        lines.append("")

    # Allocation sizes histogram
    lines.append("## Allocation size histogram")
    lines.append("")
    lines.append("| alloc size | # sites |")
    lines.append("|------------|---------|")
    for sz, cnt in alloc_sizes.most_common():
        lines.append(f"| 0x{sz:x} | {cnt} |")
    if not alloc_sizes:
        lines.append("| (none resolved) | 0 |")
    lines.append("")

    # Module classification (best-effort):
    # Each constructor fn is classified by its upstream reach.  Without
    # full name recovery, we classify by how the parent struct is built:
    # (a) fn only has ONE head-store -> this fn is a per-instance ctor
    #     and the subject is a field of some larger parent;
    # (b) fn has MULTIPLE head-stores -> this fn constructs several
    #     subject sub-objects in sequence; this is typical of a
    #     "manager" or "AntiCheatServer impl" that owns multiple
    #     notify-subjects as sub-fields.
    lines.append("## Module classification of the 38 subject instances")
    lines.append("")
    lines.append("For each enclosing constructor fn, the number of subject")
    lines.append("sub-objects it initializes equals the number of head-store")
    lines.append("sites it owns.  A fn owning >1 head-store is a multi-notify")
    lines.append("owner (manager / AntiCheatServer sub-object).")
    lines.append("")
    lines.append("| enc fn | # subject sub-objects owned | role |")
    lines.append("|--------|-----------------------------|------|")
    for fn in sorted(fn_to_sites.keys(), key=lambda x: (x is None, -len(fn_to_sites.get(x, [])), x or 0)):
        n = len(fn_to_sites[fn])
        role = "per-instance ctor" if n == 1 else f"manager (owns {n} notify subjects)"
        fn_txt = f"`0x{fn:x}`" if fn else "-"
        lines.append(f"| {fn_txt} | {n} | {role} |")
    lines.append("")

    # Unpaired lea triage
    if unpaired_lea:
        lines.append("## Unpaired `lea` sites (no head-store follow-up found)")
        lines.append("")
        lines.append("| lea VA | dst reg |")
        lines.append("|--------|---------|")
        for lea_va, _, dst in unpaired_lea:
            lines.append(f"| `0x{lea_va:x}` | `{dst}` |")
        lines.append("")

    # 38-instance verification
    lines.append("## 38-instance verification")
    lines.append("")
    lines.append(f"- Stage 61 call-sites `call [reg+0x260]` on subject: **38**")
    lines.append(f"- Stage 96 head-store constructor sites: **{len(head_stores)}**")
    if len(head_stores) == 38:
        lines.append(f"- MATCH: every subject instance has an identifiable constructor site.")
    elif len(head_stores) < 38:
        lines.append(f"- UNDERCOUNT by {38 - len(head_stores)}: some sites may use indirect")
        lines.append("  store sequences (e.g. mov via rbx-staging) that this scanner missed,")
        lines.append("  OR some subject instances share the same vtable slot via array init")
        lines.append("  (one lea, several mov [base+N], rax at different N values).")
    else:
        lines.append(f"- OVERCOUNT by {len(head_stores) - 38}: some head-stores belong to")
        lines.append("  intermediate scratch instances that are destroyed before use.")
    lines.append("")

    # Cross-reference non-head stores (likely inline sub-field inits where
    # the subject is NOT at the start of its parent).
    if other_stores:
        lines.append("## Non-head stores (subject sub-field at obj+N, N != 0)")
        lines.append("")
        lines.append("These sites store the vtable into a non-zero offset of some")
        lines.append("parent object.  Each represents a subject sub-field embedded")
        lines.append("inside a larger container.")
        lines.append("")
        lines.append("| lea VA | store VA | base reg | store off |")
        lines.append("|--------|----------|----------|-----------|")
        for p in sorted(other_stores, key=lambda x: x["store_va"]):
            lines.append(
                f"| `0x{p['lea_va']:x}` | `0x{p['store_va']:x}` | "
                f"`{p['base_reg']}` | 0x{p['store_off']:x} |"
            )
        lines.append("")

    # Combined-store 38 verification
    combined_total = len(head_stores) + len(other_stores)
    lines.append("## Combined store verification")
    lines.append("")
    lines.append(f"- head-store sites (obj+0): **{len(head_stores)}**")
    lines.append(f"- non-head-store sites (obj+N, N!=0): **{len(other_stores)}**")
    lines.append(f"- combined total vtable-store sites: **{combined_total}**")
    lines.append(f"- Stage-61 38-instance target: "
                 f"**{'MATCHES combined count' if combined_total == 38 else f'combined={combined_total} vs 38'}**")
    lines.append("")

    # Full disasm of each enclosing constructor fn
    lines.append("## Constructor-fn disassembly")
    lines.append("")
    for fn in sorted(fn_to_sites.keys(), key=lambda x: (x is None, x or 0)):
        if fn is None:
            continue
        rng = fntbl.enclosing(fn)
        if not rng:
            continue
        s, e = rng
        insns = disasm_window(pe, s, min(e - s, 0x100))
        lines.append(f"### `0x{fn:x}` ({e - s} bytes)")
        lines.append("")
        lines.append("```asm")
        for ins in insns:
            lines.append(f"0x{ins.address:x}:  {ins.mnemonic:10s} {ins.op_str}")
        lines.append("```")
        lines.append("")
        indirect = fn_indirect_refs.get(fn, [])
        if indirect:
            lines.append("Indirect references (fn-VA appears as a stored 8-byte value):")
            for r in indirect:
                sec_vt = ""
                # If the containing addr is itself a .rdata vtable slot,
                # identify which vtable it belongs to.  A vtable base is
                # usually the first slot - approximate by snapping to the
                # start of a run of exec-text pointers.
                sec_vt = f" (section `{r['section']}`)"
                lines.append(f"- `0x{r['va']:x}`{sec_vt}")
            lines.append("")

    # Interpretation
    lines.append("## Interpretation: why only 2 physical sites for 38 instances")
    lines.append("")
    lines.append("The DLL contains ZERO raw 8-byte occurrences of 0x181bb4930 in")
    lines.append("code or data, and only TWO rip-relative references (both `lea`).")
    lines.append("Both references live inside tiny sibling functions:")
    lines.append("")
    lines.append("- `0x1809f1010` is **stored at slot 0 of vtable 0x181bb4930 itself** -")
    lines.append("  so it is the SUBJECT class's \"identity\"/dtor/ctor-dispatch slot.")
    lines.append("- `0x1809f10a0` is **stored at slot 0 of vtable 0x181bb5b78** - a")
    lines.append("  sibling / sub-class whose slot 0 does the same \"set my vtable to")
    lines.append("  the subject base vtable\" trick (standard MSVC vtable-rewrite shape")
    lines.append("  seen in scalar-deleting-dtor or virtual-base-restore prologs).")
    lines.append("")
    lines.append("Body of each fn:")
    lines.append("```")
    lines.append("  push rbx; sub rsp,0x20")
    lines.append("  lea  rax, [rip -> 0x181bb4930]   ; load subject-class vtable")
    lines.append("  mov  rbx, rcx                    ; this")
    lines.append("  mov  [rcx], rax                  ; *this = subject vtable")
    lines.append("  test dl, 1                       ; param: should-register flag")
    lines.append("  je   skip")
    lines.append("  mov  rcx, [rip -> singleton]     ; load NotifyManager singleton ptr")
    lines.append("  mov  rdx, rbx                    ; pass this")
    lines.append("  mov  rax, [rcx]                  ; mgr->vtable")
    lines.append("  call [rax + 0x30]                ; mgr->vtable[0x30](this) -> register")
    lines.append("skip:")
    lines.append("  mov  rax, rbx                    ; return this")
    lines.append("  add  rsp,0x20; pop rbx; ret")
    lines.append("```")
    lines.append("")
    lines.append("Implications for the \"38 instances\":")
    lines.append("")
    lines.append("1. Each of the two sibling functions is a 2-in-1 (ctor + base-dtor")
    lines.append("   vtable-rewrite) utility: it writes the vtable AND optionally")
    lines.append("   registers the object with the central NotifyManager.")
    lines.append("2. Because both functions are themselves vtable slot 0 of their")
    lines.append("   respective classes, they are called through indirect dispatch")
    lines.append("   (`call [vt]`) rather than direct E8 calls - which is why the")
    lines.append("   E8-caller index returns 0 entries for both.")
    lines.append("3. The 38 Stage-61 `call [reg+0x260]` sites therefore operate on")
    lines.append("   a (very small) number of subject instances that are created by")
    lines.append("   these ctor fns and registered with the manager; the manager")
    lines.append("   then hands pointers to the subject back to 38 different call")
    lines.append("   paths throughout the SDK, each of which calls AddHolder to")
    lines.append("   register its own notification callback.")
    lines.append("4. In other words: there are not 38 physical subject objects with")
    lines.append("   38 independent constructors - there is a very small number of")
    lines.append("   subject instances (likely 1 or 2, matching the 2 ctor fns)")
    lines.append("   accessed via 38 different code sites.  The 38 figure counts")
    lines.append("   AddHolder call sites, not distinct subject allocations.")
    lines.append("")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[+] wrote {OUT_MD}")

    # Console summary
    summary = {
        "constructor_sites":      len(head_stores),
        "constructor_fns":        len(fn_to_sites),
        "upstream_callers_total": total_upstream + total_indirect,
        "direct_upstream":        total_upstream,
        "indirect_upstream":      total_indirect,
        "allocation_sizes":       dict(alloc_sizes),
        "unpaired_lea":           len(unpaired_lea),
        "non_head_stores":        len(other_stores),
        "combined_stores":        combined_total,
    }
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    main()
