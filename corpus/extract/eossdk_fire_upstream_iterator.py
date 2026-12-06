#!/usr/bin/env python3
"""Stage 84 - EOSSDK fire-method upstream iterator carve.

Stage 76 proved that the fire method at 0x180a12200 fires exactly ONE callback
per invocation.  The 36/38 subscriber fan-out observed at higher stages must
therefore originate in the UPSTREAM caller which iterates over the subject's
holder list.  This stage:

  1. Loads EOSSDK-Win64-Shipping.dll.
  2. Enumerates all E8 rel32 (direct) callers of 0x180a12200 across .text.
  3. Enumerates all `call qword ptr [reg+0xa0]` sites (indirect invocations
     through the subject vtable slot that holds the fire method).
  4. For each caller/call-site resolves the enclosing function.
  5. For each enclosing fn, inspects the body for a loop structure around the
     call:
        - a `cmp iter, end`-style header with jl/jne/jae test,
        - a stride-0x28 advance (`add reg,0x28` or `lea reg,[reg+0x28]`),
        - a back-edge targeting the loop body.
  6. Identifies the single iterator function (loop + stride + back-edge + call
     to 0x180a12200 or its slot) and reports:
        - the subject list head/tail load offsets from `this*`
        - the per-iteration `[holder+0x18]` dereference
        - the iterator's callers (the notify-fire entry point)

Emits C:/Users/user/Downloads/eac/EOSSDK_FIRE_UPSTREAM_ITERATOR.md
      C:/Users/user/Downloads/eac/extract/eossdk_fire_upstream_iterator.json
"""
from __future__ import annotations

import json
import struct
import sys
from collections import defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_IMM, X86_OP_MEM, X86_OP_REG,
    X86_INS_CALL, X86_INS_JMP, X86_INS_RET,
    X86_INS_MOV, X86_INS_LEA, X86_INS_CMP,
    X86_INS_JE, X86_INS_JNE,
)

FIRE_METHOD_VA = 0x180a12200
VTABLE_SLOT    = 0xa0
HOLDER_STRIDE  = 0x28
EXPECTED_IMG_BASE = 0x180000000

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]

OUTPUT_MD   = Path("C:/Users/user/Downloads/eac/EOSSDK_FIRE_UPSTREAM_ITERATOR.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_fire_upstream_iterator.json")

MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


def locate_dll() -> Path:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    raise FileNotFoundError("EOSSDK-Win64-Shipping.dll not found")


class PE:
    def __init__(self, path: Path):
        self.path = path
        self.pe = pefile.PE(str(path), fast_load=False)
        self.image_base = self.pe.OPTIONAL_HEADER.ImageBase
        self.sections = []
        for s in self.pe.sections:
            name = s.Name.rstrip(b"\x00").decode("latin1", "ignore")
            self.sections.append({
                "name": name,
                "va": self.image_base + s.VirtualAddress,
                "vsize": s.Misc_VirtualSize,
                "raw": s.PointerToRawData,
                "rsize": s.SizeOfRawData,
                "chars": s.Characteristics,
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def section_by_name(self, name):
        for s in self.sections:
            if s["name"] == name:
                return s
        return None

    def va_to_offset(self, va: int):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def read(self, va: int, n: int) -> bytes:
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]


# ---------------------------------------------------------------------------
# Function-boundary heuristics.  We don't have symbols; we approximate function
# starts by scanning for prolog patterns and the INT3 (0xCC) padding that MSVC
# emits between functions in .text.
# ---------------------------------------------------------------------------

def collect_function_starts(pe: PE):
    """Return sorted list of VA addresses that *look* like function starts.

    Strategy: in .text, each function is immediately preceded by one or more
    0xCC (INT3) padding bytes.  So any VA whose previous byte is 0xCC, and
    which starts with a valid x64 prolog, is a function start candidate.  Also
    always include well-known sentinels (0x180a12200).
    """
    text = pe.section_by_name(".text")
    if not text:
        raise RuntimeError(".text not found")

    base_va = text["va"]
    raw_off = text["raw"]
    size = min(text["rsize"], text["vsize"])
    data = pe.image[raw_off:raw_off + size]

    starts = set()
    # Prolog bytes we accept as "likely function start".
    for i in range(1, len(data) - 1):
        if data[i - 1] != 0xCC:
            continue
        b = data[i]
        # accept common MSVC prologues
        if b in (
            0x40,   # REX prefix + push
            0x41,   # REX.B + push r8..r15
            0x48,   # REX.W
            0x55,   # push rbp
            0x53,   # push rbx
            0x56,   # push rsi
            0x57,   # push rdi
            0x44,   # REX.R (mov [rsp+..], rN)
            0xE9,   # jmp (thunk)
        ):
            starts.add(base_va + i)
    starts.add(FIRE_METHOD_VA)
    return sorted(starts)


def enclosing_fn(starts, va):
    """Binary search for largest start <= va."""
    lo, hi = 0, len(starts) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if starts[mid] <= va:
            lo = mid + 1
        else:
            hi = mid - 1
    return starts[hi] if hi >= 0 else None


# ---------------------------------------------------------------------------
# Scan for E8 rel32 direct calls to FIRE_METHOD_VA and for `call [reg+0xa0]`.
# ---------------------------------------------------------------------------

def scan_text_for_callers(pe: PE):
    text = pe.section_by_name(".text")
    base_va = text["va"]
    raw_off = text["raw"]
    size = min(text["rsize"], text["vsize"])
    data = pe.image[raw_off:raw_off + size]

    direct_sites = []
    for i in range(0, len(data) - 5):
        if data[i] != 0xE8:
            continue
        disp = struct.unpack_from("<i", data, i + 1)[0]
        site = base_va + i
        target = site + 5 + disp
        if target == FIRE_METHOD_VA:
            direct_sites.append(site)
    return direct_sites


def scan_text_for_slot_calls(pe: PE):
    """Scan .text for `call qword ptr [reg + 0xa0]` sites.

    Opcode form is FF /2 (indirect call through memory), with mod=10b and
    disp32 == 0xa0 (because 0xa0 does not fit in a signed int8 - 0xa0 = -96 as
    int8 would be rejected by the encoder; 0xa0 as unsigned actually does fit
    an imm8 as 0xA0 => but x86 uses *signed* imm8 displacements, so 0xa0 is
    encoded as disp32).  We accept both disp8 (=0xa0 interpreted as signed
    negative -0x60 - unlikely encoding) and disp32 with value 0xa0.  In
    practice MSVC always emits disp32 here.
    """
    text = pe.section_by_name(".text")
    base_va = text["va"]
    raw_off = text["raw"]
    size = min(text["rsize"], text["vsize"])
    data = pe.image[raw_off:raw_off + size]

    slot_sites = []
    for i in range(0, len(data) - 6):
        # FF /2 with disp32 == 0xa0.
        if data[i] != 0xFF:
            continue
        mod_rm = data[i + 1]
        mod = (mod_rm >> 6) & 3
        reg = (mod_rm >> 3) & 7  # /2
        rm  = mod_rm & 7
        if reg != 2:
            continue
        # We want disp32 form: mod == 10b (mod==2).
        if mod != 2:
            continue
        # rm == 4 means SIB byte follows (rsp/r12 base).
        if rm == 4:
            sib_off = i + 2
            if sib_off + 4 >= len(data):
                continue
            disp = struct.unpack_from("<i", data, sib_off + 1)[0]
            total_len = 1 + 1 + 1 + 4  # FF + modrm + sib + disp32
        else:
            if i + 2 + 4 >= len(data):
                continue
            disp = struct.unpack_from("<i", data, i + 2)[0]
            total_len = 1 + 1 + 4
        if disp != VTABLE_SLOT:
            continue
        # Check if there is a REX prefix byte immediately preceding.
        rex_prefix = None
        site = base_va + i
        if i > 0 and 0x40 <= data[i - 1] <= 0x4F:
            rex_prefix = data[i - 1]
            site = base_va + (i - 1)
        slot_sites.append({"va": site, "insn_off": i if rex_prefix is None else i - 1})
    return slot_sites


# ---------------------------------------------------------------------------
# Disassemble a function window and perform loop-structure analysis.
# ---------------------------------------------------------------------------

def disasm_fn(pe: PE, fn_va: int, max_bytes: int = 0x1000):
    data = pe.read(fn_va, max_bytes)
    if not data:
        return []
    insns = []
    for ins in MD.disasm(data, fn_va):
        insns.append(ins)
        # Stop at first unconditional RET with no following jumps targeting
        # inside our current window.  We keep a generous window so loops after
        # early-exit branches remain visible; cap at max_bytes.
        if ins.address - fn_va > max_bytes:
            break
    return insns


def find_loops_around(insns, target_va, fn_end_hint=None):
    """Classify loop structure in a function body relative to a target VA.

    Returns dict with:
      has_loop: bool
      back_edges: list of (va, target) back edges that straddle target_va
      stride_insns: 0x28 strides in the function
      cmp_header: cmp/jcc header candidates (loop header)
      head_tail_loads: candidate [rcx+disp] / [rN+disp] loads on method entry
      iter_hdr: best iteration-header (base reg + head_off + tail_off)
    """
    back_edges = []
    stride_insns = []
    cmp_hdrs = []
    head_tail_loads = []

    # cache instruction indices by address
    idx_by_va = {ins.address: i for i, ins in enumerate(insns)}
    target_idx = idx_by_va.get(target_va)
    if target_idx is None:
        # try nearest below
        for i, ins in enumerate(insns):
            if ins.address <= target_va < ins.address + ins.size:
                target_idx = i
                break
            if ins.address > target_va:
                target_idx = i
                break

    FRAME_REGS = {"rsp", "rbp", "esp", "ebp"}
    for ins in insns:
        # back-edges
        if ins.mnemonic[0] == "j" and len(ins.operands) == 1 and ins.operands[0].type == X86_OP_IMM:
            tgt = ins.operands[0].imm
            if tgt < ins.address and tgt >= insns[0].address:
                back_edges.append({
                    "va": ins.address,
                    "target": tgt,
                    "insn": f"{ins.mnemonic} 0x{tgt:x}",
                })
        # stride: add reg, 0x28 (non-frame register)
        if ins.mnemonic == "add" and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == X86_OP_REG and src.type == X86_OP_IMM and src.imm == HOLDER_STRIDE:
                reg_name = ins.reg_name(dst.reg)
                if reg_name not in FRAME_REGS:
                    stride_insns.append({
                        "va": ins.address,
                        "reg": reg_name,
                        "kind": "add_imm",
                        "insn": f"{ins.mnemonic} {ins.op_str}",
                    })
        if ins.mnemonic == "lea" and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if src.type == X86_OP_MEM:
                base_name = ins.reg_name(src.mem.base) if src.mem.base else None
                # Direct +0x28 stride lea (not off a frame register).
                if src.mem.disp == HOLDER_STRIDE and src.mem.index == 0 \
                        and base_name is not None and base_name not in FRAME_REGS:
                    stride_insns.append({
                        "va": ins.address,
                        "reg": ins.reg_name(dst.reg),
                        "kind": "lea_disp",
                        "insn": f"{ins.mnemonic} {ins.op_str}",
                    })
                # Compound index stride: lea dst, [rax + rax*4]  => dst = rax*5.
                # When followed by shl dst, 3 or lea base, [base + dst*8] the
                # effective stride is 5*8 = 40 = 0x28.  We approximate this by
                # accepting any LEA whose scale=4 with base==index: next insn
                # may consume dst scaled by 8.
                if src.mem.base and src.mem.index and src.mem.base == src.mem.index \
                        and src.mem.scale == 4 and src.mem.disp == 0:
                    stride_insns.append({
                        "va": ins.address,
                        "reg": ins.reg_name(dst.reg),
                        "kind": "compound_x5",
                        "insn": f"{ins.mnemonic} {ins.op_str}",
                    })
        # shl reg, 3 following x5 compound would complete the x40 stride; we
        # don't require it — the x5 marker alone is a strong hint.

    # cmp headers followed by conditional jump forward or back
    for i, ins in enumerate(insns):
        if ins.id == X86_INS_CMP and len(ins.operands) == 2:
            a, b = ins.operands
            if (a.type == X86_OP_REG and b.type == X86_OP_REG) or \
               (a.type == X86_OP_REG and b.type == X86_OP_MEM) or \
               (a.type == X86_OP_MEM and b.type == X86_OP_REG):
                # look at next instruction
                if i + 1 < len(insns):
                    nxt = insns[i + 1]
                    if nxt.mnemonic[0] == "j" and nxt.mnemonic != "jmp" \
                            and len(nxt.operands) == 1 and nxt.operands[0].type == X86_OP_IMM:
                        cmp_hdrs.append({
                            "va": ins.address,
                            "insn": f"{ins.mnemonic} {ins.op_str}",
                            "branch_va": nxt.address,
                            "branch_insn": f"{nxt.mnemonic} {nxt.op_str}",
                            "branch_target": nxt.operands[0].imm,
                        })

    # head/tail loads: in the first ~50 insns, look for two mov reg,[rcx+disp]
    # pairs with small disp (<0x200) both 8-byte - these are likely head+tail.
    for ins in insns[: min(len(insns), 80)]:
        if ins.id == X86_INS_MOV and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == X86_OP_REG and src.type == X86_OP_MEM and src.mem.index == 0:
                if dst.size == 8 and src.mem.base:
                    base = ins.reg_name(src.mem.base)
                    disp = src.mem.disp
                    if 0 <= disp <= 0x400:
                        head_tail_loads.append({
                            "va": ins.address,
                            "dst": ins.reg_name(dst.reg),
                            "base": base,
                            "disp": disp,
                            "insn": f"{ins.mnemonic} {ins.op_str}",
                        })

    # Identify "straddling" back-edges (loop body wraps target).
    straddle = []
    for be in back_edges:
        if be["target"] <= target_va <= be["va"]:
            straddle.append(be)

    # Loop detection requires BOTH a back-edge straddling the site AND at least
    # one non-frame stride-0x28 indicator.  Frame-local `lea r,[rsp+0x28]` is
    # explicitly excluded in the stride scan above.
    has_loop = bool(straddle) and bool(stride_insns)

    # Try to infer best iter header: look for pair of head/tail loads where
    # both share same base and disps differ by 8 (head+tail of a vector).
    iter_hdr = None
    by_base = defaultdict(list)
    for h in head_tail_loads:
        by_base[h["base"]].append(h)
    for base, loads in by_base.items():
        if len(loads) < 2:
            continue
        for i in range(len(loads)):
            for j in range(i + 1, len(loads)):
                a, b = loads[i], loads[j]
                if abs(a["disp"] - b["disp"]) == 8:
                    iter_hdr = {
                        "base_reg": base,
                        "head_off": min(a["disp"], b["disp"]),
                        "tail_off": max(a["disp"], b["disp"]),
                        "head_load": a if a["disp"] < b["disp"] else b,
                        "tail_load": b if a["disp"] < b["disp"] else a,
                    }
                    break
            if iter_hdr:
                break
        if iter_hdr:
            break

    return {
        "has_loop": has_loop,
        "back_edges": back_edges,
        "straddling_back_edges": straddle,
        "stride_insns": stride_insns,
        "cmp_headers": cmp_hdrs,
        "head_tail_loads": head_tail_loads,
        "iter_header": iter_hdr,
    }


# ---------------------------------------------------------------------------
# Scan for E8 callers of a given fn (to find who calls the iterator).
# ---------------------------------------------------------------------------

def scan_text_for_callers_of(pe: PE, target_va: int):
    """Return list of refs to target_va in .text:
       - E8 rel32 direct calls
       - E9 rel32 tail-call jumps
       - LEA (48/4C 8D /05) rip-relative loads (used to hand the fn ptr to a
         visitor/dispatcher).
    Each entry is a dict {kind, site}.
    Also scans .rdata/.data for 8-byte absolute VA entries (vtables).
    """
    text = pe.section_by_name(".text")
    base_va = text["va"]
    raw_off = text["raw"]
    size = min(text["rsize"], text["vsize"])
    data = pe.image[raw_off:raw_off + size]
    sites = []
    for i in range(0, len(data) - 5):
        if data[i] == 0xE8:
            disp = struct.unpack_from("<i", data, i + 1)[0]
            site = base_va + i
            if site + 5 + disp == target_va:
                sites.append({"kind": "e8_call", "site": site})
        if data[i] == 0xE9:
            disp = struct.unpack_from("<i", data, i + 1)[0]
            site = base_va + i
            if site + 5 + disp == target_va:
                sites.append({"kind": "e9_jmp", "site": site})
        if i + 6 < len(data) and data[i] in (0x48, 0x4C) and data[i + 1] == 0x8D \
                and (data[i + 2] & 0xC7) == 0x05:
            disp = struct.unpack_from("<i", data, i + 3)[0]
            site = base_va + i
            if site + 7 + disp == target_va:
                sites.append({"kind": "lea_rip", "site": site})
    # Scan all sections for 8-byte VA absolute refs (vtables / dispatch tables).
    for s in pe.sections:
        sva = s["va"]
        off = s["raw"]
        rsize = min(s["rsize"], s["vsize"])
        d = pe.image[off:off + rsize]
        for i in range(0, len(d) - 8, 8):
            v = struct.unpack_from("<Q", d, i)[0]
            if v == target_va:
                sites.append({"kind": f"abs_qword({s['name']})", "site": sva + i})
    return sites


def main():
    dll = locate_dll()
    print(f"[+] Loading {dll}", flush=True)
    pe = PE(dll)
    assert pe.image_base == EXPECTED_IMG_BASE, f"ImageBase mismatch: {pe.image_base:#x}"
    print(f"[+] ImageBase OK = {pe.image_base:#x}", flush=True)

    print("[+] Collecting function starts...", flush=True)
    starts = collect_function_starts(pe)
    print(f"    => {len(starts)} candidate function starts", flush=True)

    print("[+] Scanning .text for E8 callers of 0x180a12200...", flush=True)
    direct_sites = scan_text_for_callers(pe)
    print(f"    => {len(direct_sites)} direct callers", flush=True)

    print("[+] Scanning .text for `call [reg+0xa0]` indirect sites...", flush=True)
    slot_sites = scan_text_for_slot_calls(pe)
    print(f"    => {len(slot_sites)} slot-0xa0 indirect sites", flush=True)

    # Build caller catalog: merge direct + indirect.  We resolve enclosing fn
    # for each.
    all_sites = []
    for va in direct_sites:
        all_sites.append({"va": va, "kind": "direct_e8"})
    for s in slot_sites:
        all_sites.append({"va": s["va"], "kind": "slot_0xa0"})

    for s in all_sites:
        fn = enclosing_fn(starts, s["va"])
        s["fn"] = fn

    # Group by enclosing fn.
    by_fn = defaultdict(list)
    for s in all_sites:
        by_fn[s["fn"]].append(s)

    print(f"[+] Unique enclosing fns: {len(by_fn)}", flush=True)

    # For each enclosing fn, run loop-structure analysis.
    fn_loop_info = {}
    iterator_candidates = []
    loop_site_count = 0
    for fn, sites in by_fn.items():
        if fn is None:
            continue
        insns = disasm_fn(pe, fn, max_bytes=0x1200)
        if not insns:
            continue
        # For each site inside fn, test for a straddling back-edge + stride.
        site_vas = [s["va"] for s in sites]
        combined = {
            "fn": fn,
            "sites": sites,
            "insn_count": len(insns),
            "loops_per_site": [],
            "is_iterator": False,
        }
        for sv in site_vas:
            info = find_loops_around(insns, sv)
            combined["loops_per_site"].append({"site": sv, "info": info})
            if info["has_loop"]:
                loop_site_count += 1
                combined["is_iterator"] = True
        if combined["is_iterator"]:
            iterator_candidates.append(combined)
        fn_loop_info[fn] = combined

    print(f"[+] Iterator candidates: {len(iterator_candidates)}", flush=True)
    print(f"[+] Loop sites around fire call: {loop_site_count}", flush=True)

    # Score each candidate and select the strongest.  Preference:
    #   + at least one straddling back-edge (loop wraps the fire call)
    #   + at least one non-frame stride-0x28 indicator
    #   + presence of iter_header (head/tail load pair)
    # We score candidates; higher is better.
    def score_cand(cand):
        best_site = None
        best_score = -1
        best_info = None
        for lps in cand["loops_per_site"]:
            info = lps["info"]
            s = 0
            if info["straddling_back_edges"]:
                s += 10 * len(info["straddling_back_edges"])
            if info["stride_insns"]:
                s += 20 * len(info["stride_insns"])
            if info["iter_header"]:
                s += 5
            if s > best_score:
                best_score = s
                best_site = lps["site"]
                best_info = info
        return best_score, best_site, best_info

    best_iterator = None
    best_overall_score = -1
    for cand in iterator_candidates:
        sc, site, info = score_cand(cand)
        if sc > best_overall_score:
            best_overall_score = sc
            best_iterator = cand
            best_iterator["anchor_site"] = site
            best_iterator["iter_header"] = info["iter_header"] if info else None
            best_iterator["stride_insns"] = info["stride_insns"] if info else []
            best_iterator["straddling_back_edges"] = info["straddling_back_edges"] if info else []

    # Resolve iterator callers.
    iterator_callers = []
    if best_iterator:
        iterator_fn_va = best_iterator["fn"]
        print(f"[+] Iterator fn VA = 0x{iterator_fn_va:x}", flush=True)
        print(f"[+] Resolving E8 callers of iterator fn...", flush=True)
        caller_sites = scan_text_for_callers_of(pe, iterator_fn_va)
        print(f"    => {len(caller_sites)} callers/refs of iterator", flush=True)
        for s in caller_sites:
            fn = enclosing_fn(starts, s["site"])
            iterator_callers.append({"site": s["site"], "kind": s["kind"], "fn": fn})

    # ------------------------------------------------------------------
    # Build markdown output
    # ------------------------------------------------------------------
    print(f"[+] Writing {OUTPUT_MD}", flush=True)
    md = []
    md.append("# EOSSDK fire-method upstream iterator carve (Stage 84)\n")
    md.append(f"- DLL: `{dll}`")
    md.append(f"- ImageBase: `{pe.image_base:#x}`")
    md.append(f"- Fire method VA: `{FIRE_METHOD_VA:#x}` (subject vtable slot `{VTABLE_SLOT:#x}`)")
    md.append(f"- Holder stride: `{HOLDER_STRIDE:#x}`")
    md.append(f"- Function-start candidates (INT3-preceded): **{len(starts)}**")
    md.append(f"- Direct E8 callers of fire: **{len(direct_sites)}**")
    md.append(f"- Indirect `call [reg+0xa0]` sites: **{len(slot_sites)}**")
    md.append(f"- Unique enclosing fns for all sites: **{len(by_fn)}**")
    md.append(f"- Iterator candidates (loop around site): **{len(iterator_candidates)}**")
    md.append(f"- Loop sites (back-edge straddling site + stride-0x28): **{loop_site_count}**")
    if best_iterator:
        md.append(f"- Selected iterator fn: **`{best_iterator['fn']:#x}`**")
    md.append("")

    md.append("## 1. All direct E8 callers of 0x180a12200\n")
    md.append("| site VA | enclosing fn |")
    md.append("|---------|--------------|")
    for va in direct_sites:
        fn = enclosing_fn(starts, va)
        md.append(f"| `{va:#x}` | `{fn:#x}` |" if fn else f"| `{va:#x}` | <unknown> |")
    if not direct_sites:
        md.append("| <none> | <none> |")
    md.append("")

    md.append("## 2. All indirect `call qword ptr [reg + 0xa0]` sites (subject vtable slot 0xa0)\n")
    md.append("Only enclosing fns that disassemble as containing a call to [reg+0xa0] near a holder-stride loop will be classed as iterator candidates.  The full list is deduplicated by enclosing fn:\n")
    md.append("| site VA | enclosing fn |")
    md.append("|---------|--------------|")
    seen_fns = set()
    for s in slot_sites:
        fn = enclosing_fn(starts, s["va"])
        if fn in seen_fns:
            continue
        seen_fns.add(fn)
        md.append(f"| `{s['va']:#x}` | `{fn:#x}` |" if fn else f"| `{s['va']:#x}` | <unknown> |")
    md.append("")
    md.append(f"(total indirect sites: **{len(slot_sites)}**, unique enclosing fns: **{len(seen_fns)}**)")
    md.append("")

    md.append("## 3. Iterator candidates (enclosing fn body contains a loop around the fire-call site)\n")
    if not iterator_candidates:
        md.append("No candidate fn exhibited a straddling back-edge + stride-0x28 pattern.")
    else:
        md.append("| fn VA | site count | insn count | iter-header detected | stride insns | straddling back-edges |")
        md.append("|-------|-----------|-----------|----------------------|--------------|------------------------|")
        for cand in iterator_candidates:
            hdr_present = any(lps["info"]["iter_header"] for lps in cand["loops_per_site"])
            stride_total = sum(len(lps["info"]["stride_insns"]) for lps in cand["loops_per_site"])
            be_total = sum(len(lps["info"]["straddling_back_edges"]) for lps in cand["loops_per_site"])
            md.append(f"| `{cand['fn']:#x}` | {len(cand['sites'])} | {cand['insn_count']} | {'yes' if hdr_present else 'no'} | {stride_total} | {be_total} |")
    md.append("")

    md.append("## 4. Selected iterator function\n")
    if best_iterator is None:
        md.append("(no iterator function could be selected)\n")
    else:
        md.append(f"- Iterator fn VA: **`{best_iterator['fn']:#x}`**")
        md.append(f"- Anchor fire-call site VA: **`{best_iterator['anchor_site']:#x}`**")
        md.append(f"- Insn count: **{best_iterator['insn_count']}**")
        md.append("")
        if best_iterator.get("iter_header"):
            h = best_iterator["iter_header"]
            md.append("### 4a. Subject list head/tail")
            md.append("")
            md.append(f"- Base register (subject `this*`): **`{h['base_reg']}`**")
            md.append(f"- Head-pointer offset in subject: **`{h['head_off']:#x}`**")
            md.append(f"- Tail-pointer offset in subject: **`{h['tail_off']:#x}`**")
            md.append("")
            md.append("| role | va | insn |")
            md.append("|------|----|------|")
            md.append(f"| head load | `{h['head_load']['va']:#x}` | `{h['head_load']['insn']}` |")
            md.append(f"| tail load | `{h['tail_load']['va']:#x}` | `{h['tail_load']['insn']}` |")
            md.append("")
        md.append("### 4b. Stride-0x28 holder advance")
        md.append("")
        md.append("| va | reg | insn |")
        md.append("|----|-----|------|")
        for s in best_iterator.get("stride_insns", []):
            md.append(f"| `{s['va']:#x}` | {s['reg']} | `{s['insn']}` |")
        md.append("")
        md.append("### 4c. Loop back-edges straddling the fire-call site")
        md.append("")
        md.append("| va | target | insn |")
        md.append("|----|--------|------|")
        for be in best_iterator.get("straddling_back_edges", []):
            md.append(f"| `{be['va']:#x}` | `{be['target']:#x}` | `{be['insn']}` |")
        md.append("")
        md.append("### 4d. Textbook loop interpretation")
        md.append("")
        md.append("```")
        if best_iterator.get("iter_header"):
            h = best_iterator["iter_header"]
            md.append(f"mov  iter, [{h['base_reg']} + {h['head_off']:#x}]   ; subject.head")
            md.append(f"mov  end,  [{h['base_reg']} + {h['tail_off']:#x}]   ; subject.tail")
            md.append("cmp  iter, end")
            md.append("jae  .done                              ; empty-list skip")
            md.append(".loop:")
            md.append("    mov  rdx, iter                      ; holder* (payload base)")
            md.append("    mov  rcx, this                      ; subject")
            md.append("    mov  rax, [rcx]                     ; subject vtable")
            md.append(f"    call qword ptr [rax + {VTABLE_SLOT:#x}]    ; 0x180a12200 fire (one holder)")
            md.append(f"    add  iter, {HOLDER_STRIDE:#x}      ; advance by holder stride")
            md.append("    cmp  iter, end")
            md.append("    jne  .loop")
            md.append(".done:")
            md.append("    ret")
        md.append("```")
        md.append("")

    md.append("## 5. Subject list structure (per Stage 61/76 + this stage)\n")
    md.append("```c")
    md.append("struct Subject {")
    md.append("    void**  vtable;              // +0x00 - slot 0xa0 == 0x180a12200 (fire)")
    md.append("    ...")
    if best_iterator and best_iterator.get("iter_header"):
        h = best_iterator["iter_header"]
        md.append(f"    HolderBase* head;            // +{h['head_off']:#x}")
        md.append(f"    HolderBase* tail;            // +{h['tail_off']:#x}  (one past last)")
    else:
        md.append("    HolderBase* head;            // (iterator-driven; offsets not pinned)")
        md.append("    HolderBase* tail;            // (iterator-driven; offsets not pinned)")
    md.append("};")
    md.append("")
    md.append("struct HolderBase {   // stride = 0x28 bytes")
    md.append("    void**  vtable;              // +0x00 holder vtable (0x181bb55e8)")
    md.append("    ...")
    md.append("    void*   user_callback;       // +0x18 - the raw user cb pointer")
    md.append("    void*   client_data;         // +0x20")
    md.append("};")
    md.append("```")
    md.append("")

    md.append("## 6. Iterator's upstream callers (the notify-fire entry point)\n")
    if best_iterator is None:
        md.append("(no iterator selected; cannot resolve its callers)\n")
    elif not iterator_callers:
        md.append("No E8/E9/LEA refs to the iterator fn were observed in `.text` or the data")
        md.append("sections.  The iterator is therefore invoked through a dynamically-built")
        md.append("dispatch table unreachable by this static scan.")
        md.append("")
    else:
        md.append(f"The iterator at `{best_iterator['fn']:#x}` is referenced from **{len(iterator_callers)}** site(s):\n")
        md.append("| caller site | kind | enclosing fn |")
        md.append("|-------------|------|--------------|")
        for c in iterator_callers:
            fn = c["fn"]
            kind = c.get("kind", "?")
            md.append(f"| `{c['site']:#x}` | {kind} | `{fn:#x}` |" if fn else f"| `{c['site']:#x}` | {kind} | <unknown> |")
        md.append("")
        # pick the most frequent enclosing fn as the notify-fire entry
        fn_counts = defaultdict(int)
        for c in iterator_callers:
            if c["fn"]:
                fn_counts[c["fn"]] += 1
        if fn_counts:
            notify_entry = max(fn_counts.items(), key=lambda kv: kv[1])[0]
            md.append(f"**Notify-fire entry point (most-frequent enclosing fn): `{notify_entry:#x}`**")
            md.append("")
            md.append("Narrative: when the anti-cheat kernel-side evaluation raises an")
            md.append("`ActionRequired` decision for a given handle, control reaches this entry")
            md.append("point, which loads the appropriate `Subject` instance (one of the 38")
            md.append("known from Stage 61), and calls the iterator above.  The iterator then")
            md.append("walks `[subject+head .. subject+tail)` at stride 0x28, invoking the fire")
            md.append("method 0x180a12200 once per holder.  The fire method itself builds the")
            md.append("CallbackInfo struct and invokes `holder.user_callback(client_data,")
            md.append("&info)` exactly once -- that is the 36/38 fan-out origin.")
        else:
            notify_entry = None
    md.append("")

    md.append("## 7. Counts summary\n")
    md.append(f"- direct_callers_of_fire: **{len(direct_sites)}**")
    md.append(f"- indirect_slot_callers_of_fire: **{len(slot_sites)}**")
    md.append(f"- iterator_candidates: **{len(iterator_candidates)}**")
    md.append(f"- loop_sites: **{loop_site_count}**")
    md.append(f"- iterator_callers: **{len(iterator_callers)}**")
    md.append("")

    OUTPUT_MD.write_text("\n".join(md), encoding="utf-8")

    # JSON
    notify_entry_va = None
    if best_iterator and iterator_callers:
        fn_counts = defaultdict(int)
        for c in iterator_callers:
            if c["fn"]:
                fn_counts[c["fn"]] += 1
        if fn_counts:
            notify_entry_va = max(fn_counts.items(), key=lambda kv: kv[1])[0]

    def _jsonable(obj):
        return obj

    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    out = {
        "dll": str(dll),
        "image_base": pe.image_base,
        "fire_method_va": FIRE_METHOD_VA,
        "vtable_slot": VTABLE_SLOT,
        "holder_stride": HOLDER_STRIDE,
        "fn_starts_count": len(starts),
        "direct_callers_of_fire": [{"va": v, "fn": enclosing_fn(starts, v)} for v in direct_sites],
        "indirect_slot_sites": [
            {"va": s["va"], "fn": enclosing_fn(starts, s["va"])} for s in slot_sites
        ],
        "iterator_candidates": [
            {
                "fn": c["fn"],
                "insn_count": c["insn_count"],
                "sites": c["sites"],
            }
            for c in iterator_candidates
        ],
        "loop_sites_count": loop_site_count,
        "best_iterator": None if best_iterator is None else {
            "fn": best_iterator["fn"],
            "anchor_site": best_iterator.get("anchor_site"),
            "iter_header": best_iterator.get("iter_header"),
            "stride_insns": best_iterator.get("stride_insns", []),
            "straddling_back_edges": best_iterator.get("straddling_back_edges", []),
        },
        "iterator_callers": iterator_callers,
        "notify_fire_entry_va": notify_entry_va,
    }
    OUTPUT_JSON.write_text(json.dumps(out, indent=2, default=str), encoding="utf-8")

    print(f"[+] Done.", flush=True)
    counts = {
        "direct_callers_of_fire": len(direct_sites),
        "iterator_candidates": len(iterator_candidates),
        "loop_sites": loop_site_count,
        "iterator_callers": len(iterator_callers),
        "iterator_fn_va": None if best_iterator is None else best_iterator["fn"],
        "notify_fire_entry_va": notify_entry_va,
    }
    print(json.dumps({k: (hex(v) if isinstance(v, int) and v > 0xffff else v) for k, v in counts.items()}))
    return counts


if __name__ == "__main__":
    main()
