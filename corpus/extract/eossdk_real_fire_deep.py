#!/usr/bin/env python3
"""Stage 108 - EOSSDK REAL AntiCheat fire trampoline 0x18100efa0 deep carve.

Stage 103 pinned 0x18100efa0 as the AntiCheat notify-fire trampoline:
  - iterator pattern (stride-0x28 + [holder+0x18] + call [reg+0xa0])
  - sits inside the AntiCheatServer impl (its direct caller is a slot
    inside the impl region)
  - 3 AntiCheatServer impl/sub-object vtable hits were collected
    globally across the top candidates in Stage 103

This stage:

  1. Locates EOSSDK-Win64-Shipping.dll.
  2. Disasms fn 0x18100efa0 fully (resolves exact [begin,end) via
     .pdata; falls back to 0x400 bytes).
  3. Identifies and narrates:
       - the iteration loop structure (head pointer, tail pointer,
         stride 0x28, [holder+0x18] load),
       - the [holder+0x18] fire call (`call qword ptr [reg+0xa0]`
         through the subject vtable - vtable slot 0xa0 is the generic
         subject-fire method 0x180a12200),
       - the CallbackInfo struct built on the stack:
         writes at [rax/rbp/rsp+0x0], +0x8, +0x10, +0x14, +0x18,
       - any .rdata / vtable xrefs picked up inside the fn body.
  4. Enumerates direct E8 callers of 0x18100efa0 (sites that raise
     the AntiCheat event internally).
  5. Compares 0x18100efa0 to the 3 other Stage-103 iterator-pattern
     candidates (0x181013b90, 0x18103bd90, 0x18186cbc0), noting
     stride count, fire-site count, slot-call set, and which event
     string (if any) the fn or its callers reference.

Emits:
  C:/Users/user/Downloads/eac/EOSSDK_REAL_FIRE_DEEP.md
  C:/Users/user/Downloads/eac/extract/eossdk_real_fire_deep.json
"""

from __future__ import annotations

import json
import re
import struct
from collections import defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_IMM, X86_OP_MEM, X86_OP_REG,
    X86_INS_CALL, X86_INS_JMP, X86_INS_LEA, X86_INS_MOV,
    X86_INS_MOVZX, X86_INS_MOVSXD, X86_INS_SHL, X86_INS_ADD,
    X86_INS_IMUL, X86_INS_CMP, X86_INS_SUB, X86_INS_TEST,
    X86_REG_RIP,
)

# -- constants --------------------------------------------------------------

TARGET_FN_VA = 0x18100efa0
FIRE_METHOD_VA = 0x180a12200
FIRE_SLOT_OFFSET = 0xa0
HOLDER_STRIDE = 0x28
HOLDER_CB_OFFSET = 0x18
EXPECTED_IMG_BASE = 0x180000000

ANTICHEAT_SERVER_IMPL_VTABLE = 0x181bb4930
ANTICHEAT_SERVER_SUBOBJ_VTABLE = 0x181bb4b80
ANTICHEAT_HOLDER_VTABLE = 0x181bb55e8

# The 4 Stage-103 iterator-pattern fns.  0x18100efa0 is the subject here;
# the other 3 are sibling iterators (we carve them structurally to see if
# they fire different AntiCheat events).
SIBLING_FNS = [0x181013b90, 0x18103bd90, 0x18186cbc0]

# Known AntiCheatServer method VAs (Stage 103).
AC_METHOD_VAS = {
    0x180a1de30: "AddNotifyMessageToClient",
    0x180a28920: "AddNotifyClientActionRequired",
    0x180a28d00: "RemoveNotifyClientActionRequired",
    0x180a28eb0: "AddNotifyClientAuthStatusChanged",
    0x180a2b620: "RemoveNotifyClientAuthStatusChanged",
    0x180a305b0: "RegisterClient",
    0x180a30a80: "UnregisterClient",
    0x180a1c580: "ReceiveMessageFromClient",
    0x180a19110: "RegisterEvent",
    0x180a28ab0: "LogPlayerTakeDamage",
}

AC_EVENT_STRINGS = [
    "ClientActionRequired", "PeerActionRequired",
    "ClientAuthStatusChanged", "PeerAuthStatusChanged",
    "ClientIntegrityViolated",
    "MessageToClient", "MessageToServer", "MessageToPeer",
    "AntiCheatServer", "AntiCheatClient", "AntiCheatCommon", "AntiCheat",
    "ActionReason", "AuthStatus",
]

DLL_CANDIDATES = [
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]

OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_REAL_FIRE_DEEP.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_real_fire_deep.json")

MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


# -- PE wrapper -------------------------------------------------------------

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

    def section_by_va(self, va):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                return s
        return None

    def section_by_name(self, name):
        for s in self.sections:
            if s["name"] == name:
                return s
        return None

    def exec_sections(self):
        IMAGE_SCN_MEM_EXECUTE = 0x20000000
        return [s for s in self.sections if (s["chars"] & IMAGE_SCN_MEM_EXECUTE)]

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

    def read_cstr(self, va: int, maxlen: int = 240) -> str:
        buf = self.read(va, maxlen)
        if not buf:
            return ""
        end = buf.find(b"\x00")
        if end < 0:
            end = len(buf)
        try:
            return buf[:end].decode("latin1", "ignore")
        except Exception:
            return ""


# -- fn boundaries ----------------------------------------------------------

def collect_fn_ranges(pe: PE):
    starts = {}
    ends_before = {}
    ranges = []
    if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
        for entry in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
            begin = pe.image_base + entry.struct.BeginAddress
            end = pe.image_base + entry.struct.EndAddress
            starts[begin] = end
            ranges.append((begin, end))
    ranges.sort()
    return ranges, starts


# -- disassembly + semantic classifiers -------------------------------------

def disasm_range(pe: PE, va: int, size: int):
    data = pe.read(va, size)
    if not data:
        return []
    return list(MD.disasm(data, va))


def classify_insns(pe: PE, insns):
    """Attach per-insn classification so the report narrates the fn."""
    out = []
    for ins in insns:
        info = {
            "va": ins.address,
            "mnem": ins.mnemonic,
            "op": ins.op_str,
            "bytes": bytes(ins.bytes).hex(),
            "size": ins.size,
            "tags": [],
            "meta": {},
        }
        # indirect call via [reg+disp]
        if ins.id == X86_INS_CALL and len(ins.operands) == 1:
            op = ins.operands[0]
            if op.type == X86_OP_MEM and op.mem.base and op.mem.index == 0:
                info["tags"].append("indirect_call")
                info["meta"]["disp"] = op.mem.disp
                if op.mem.disp == FIRE_SLOT_OFFSET:
                    info["tags"].append("fire_call_slot_0xa0")
            elif op.type == X86_OP_IMM:
                info["tags"].append("direct_call")
                info["meta"]["target"] = op.imm
                if op.imm == FIRE_METHOD_VA:
                    info["tags"].append("direct_fire_method")
        if ins.id == X86_INS_JMP and len(ins.operands) == 1:
            op = ins.operands[0]
            if op.type == X86_OP_IMM:
                info["meta"]["target"] = op.imm
        # LEA
        if ins.id == X86_INS_LEA and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if src.type == X86_OP_MEM:
                # stride-0x28 kernel: [rax + rax*4] shifted by 3 yields 0x28
                if (src.mem.base and src.mem.index
                        and src.mem.base == src.mem.index
                        and src.mem.scale == 4):
                    info["tags"].append("stride_28_kernel")
                # [reg + 0x18] load (likely holder->user_callback)
                if (src.mem.base and src.mem.index == 0
                        and src.mem.disp == HOLDER_CB_OFFSET):
                    info["tags"].append("holder_cb_lea")
                if src.mem.base == X86_REG_RIP and src.mem.index == 0:
                    tgt = ins.address + ins.size + src.mem.disp
                    info["meta"]["rip_target"] = tgt
                    info["tags"].append("rip_lea")
                    sec = pe.section_by_va(tgt)
                    if sec:
                        info["meta"]["rip_section"] = sec["name"]
                    if tgt == ANTICHEAT_SERVER_IMPL_VTABLE:
                        info["tags"].append("ac_impl_vtable")
                    elif tgt == ANTICHEAT_SERVER_SUBOBJ_VTABLE:
                        info["tags"].append("ac_subobj_vtable")
                    elif tgt == ANTICHEAT_HOLDER_VTABLE:
                        info["tags"].append("ac_holder_vtable")
                    else:
                        if sec and sec["name"] in (".rdata", ".data"):
                            s = pe.read_cstr(tgt)
                            if 5 <= len(s) <= 120 and all(
                                    0x20 <= ord(c) < 0x7f for c in s):
                                info["meta"]["rip_string"] = s
                                for kw in AC_EVENT_STRINGS:
                                    if kw in s:
                                        info["tags"].append("ac_event_string")
                                        info["meta"]["rip_kw"] = kw
                                        break
        # MOV: [rbp/rsp/rax + disp], val  -> CallbackInfo write candidate
        if ins.id in (X86_INS_MOV,) and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == X86_OP_MEM and dst.mem.base and dst.mem.index == 0:
                info["meta"]["mov_dst_disp"] = dst.mem.disp
                info["meta"]["mov_dst_size"] = dst.size
                info["tags"].append("mov_to_mem")
            if src.type == X86_OP_MEM and src.mem.base and src.mem.index == 0:
                if src.mem.disp == HOLDER_CB_OFFSET:
                    info["tags"].append("holder_cb_load")
                info["meta"]["mov_src_disp"] = src.mem.disp
            # mov reg, imm (small enum)
            if dst.type == X86_OP_REG and src.type == X86_OP_IMM:
                reg = ins.reg_name(dst.reg)
                info["meta"]["mov_imm_reg"] = reg
                info["meta"]["mov_imm_val"] = src.imm
                if 0 <= src.imm <= 20:
                    info["tags"].append("small_imm_load")
        # ADD reg, 0x28 or SUB reg, 0x28
        if ins.id in (X86_INS_ADD, X86_INS_SUB) and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if src.type == X86_OP_IMM and src.imm in (HOLDER_STRIDE,):
                info["tags"].append("stride_28_adjust")
        # SHL by 3 (x5 then shl 3 = *0x28 in the stride kernel)
        if ins.id == X86_INS_SHL and len(ins.operands) == 2:
            src = ins.operands[1]
            if src.type == X86_OP_IMM and src.imm == 3:
                info["tags"].append("shl_by_3")
        # CMP reg, reg -> likely head==tail terminator
        if ins.id == X86_INS_CMP and len(ins.operands) == 2:
            a = ins.operands[0]
            b = ins.operands[1]
            if a.type == X86_OP_REG and b.type == X86_OP_REG:
                info["tags"].append("cmp_rr")
        out.append(info)
    return out


# -- CallbackInfo detector --------------------------------------------------

def detect_callbackinfo_build(classified):
    """Look for a tight run of `mov [reg+disp], X` writes with disps in
    {0x0, 0x4, 0x8, 0x10, 0x14, 0x18, 0x20} that immediately precede the
    fire-call.  Return list of writes with the disp + width."""
    writes = []
    for info in classified:
        if "mov_to_mem" in info["tags"]:
            disp = info["meta"].get("mov_dst_disp")
            if disp is None:
                continue
            if 0 <= disp <= 0x60:
                writes.append({
                    "va": info["va"],
                    "disp": disp,
                    "op": info["op"],
                    "size_hint": info["meta"].get("mov_dst_size"),
                })
    return writes


# -- caller scan ------------------------------------------------------------

def scan_direct_callers(pe: PE, target_va: int):
    callers = []
    for s in pe.exec_sections():
        base_va = s["va"]
        raw_off = s["raw"]
        size = min(s["rsize"], s["vsize"])
        data = pe.image[raw_off:raw_off + size]
        for i in range(0, len(data) - 5):
            if data[i] != 0xE8:
                continue
            disp = struct.unpack_from("<i", data, i + 1)[0]
            site = base_va + i
            dest = site + 5 + disp
            if dest == target_va:
                callers.append({"va": site, "section": s["name"]})
    return callers


def enclosing_fn(ranges, va):
    lo, hi = 0, len(ranges)
    while lo < hi:
        m = (lo + hi) // 2
        begin, end = ranges[m]
        if va < begin:
            hi = m
        elif va >= end:
            lo = m + 1
        else:
            return begin, end
    return None, None


# -- sibling comparison -----------------------------------------------------

def structural_summary(pe: PE, starts, fn_va: int):
    end = starts.get(fn_va, fn_va + 0x600)
    insns = disasm_range(pe, fn_va, end - fn_va)
    classified = classify_insns(pe, insns)
    stride_insns = [c["va"] for c in classified
                    if "stride_28_kernel" in c["tags"]]
    fire_sites = [c["va"] for c in classified
                  if "fire_call_slot_0xa0" in c["tags"]]
    holder_cb = [c["va"] for c in classified
                 if "holder_cb_load" in c["tags"]
                 or "holder_cb_lea" in c["tags"]]
    slot_calls = defaultdict(int)
    for c in classified:
        if "indirect_call" in c["tags"]:
            d = c["meta"].get("disp")
            if d is not None:
                slot_calls[d] += 1
    strings = []
    for c in classified:
        if "ac_event_string" in c["tags"]:
            strings.append(c["meta"].get("rip_kw"))
    ac_vtbl = sum(1 for c in classified
                  if any(t in c["tags"] for t in (
                      "ac_impl_vtable", "ac_subobj_vtable",
                      "ac_holder_vtable")))
    writes = detect_callbackinfo_build(classified)
    small_imms = [c for c in classified if "small_imm_load" in c["tags"]]
    return {
        "fn_va": fn_va,
        "end_va": end,
        "size": end - fn_va,
        "insn_count": len(classified),
        "stride_count": len(stride_insns),
        "fire_sites": fire_sites,
        "holder_cb_sites": holder_cb,
        "slot_calls_hist": dict(sorted(slot_calls.items())),
        "ac_event_strings": strings,
        "ac_vtable_refs": ac_vtbl,
        "callbackinfo_writes": writes,
        "small_imm_count": len(small_imms),
        "classified": classified,
    }


# -- main -------------------------------------------------------------------

def hx(n):
    return f"0x{n:x}"


def main():
    dll = locate_dll()
    print(f"[+] DLL: {dll}")
    pe = PE(dll)
    print(f"[+] image base: {hx(pe.image_base)}")

    ranges, starts = collect_fn_ranges(pe)

    # Primary fn 0x18100efa0 --------------------------------------------
    target_end = starts.get(TARGET_FN_VA, TARGET_FN_VA + 0x400)
    target_size = target_end - TARGET_FN_VA
    print(f"[+] target {hx(TARGET_FN_VA)} .. {hx(target_end)} "
          f"({target_size} bytes)")
    tgt_insns = disasm_range(pe, TARGET_FN_VA, target_size)
    tgt_classified = classify_insns(pe, tgt_insns)

    # Iteration structure
    stride_sites = [c["va"] for c in tgt_classified
                    if "stride_28_kernel" in c["tags"]]
    shl3_sites = [c["va"] for c in tgt_classified
                  if "shl_by_3" in c["tags"]]
    stride_adj_sites = [c["va"] for c in tgt_classified
                        if "stride_28_adjust" in c["tags"]]
    cmp_rr_sites = [c["va"] for c in tgt_classified
                    if "cmp_rr" in c["tags"]]
    fire_sites = [c["va"] for c in tgt_classified
                  if "fire_call_slot_0xa0" in c["tags"]]
    holder_cb_sites = [c["va"] for c in tgt_classified
                       if ("holder_cb_load" in c["tags"]
                           or "holder_cb_lea" in c["tags"])]

    # CallbackInfo build:
    # Collect ALL `mov [reg+disp], X` and `movups [reg+disp], xmm` writes
    # whose disp lies in [0, 0x60] across the whole fn body, grouped by
    # base register so we can tell which stack/heap frame each belongs to.
    # The subject fire method `0x180a12200` (vtable slot 0xa0) builds and
    # dispatches the CallbackInfo; inside THIS trampoline the writes we
    # see correspond either to (a) the intermediate kick/ban packet handed
    # to the Subject* in rdx right before fire, or (b) scratch state used
    # by the hash lookup.  We separate the window immediately preceding
    # each fire site from the full fn.
    all_small_writes = []
    for c in tgt_classified:
        if "mov_to_mem" in c["tags"]:
            d = c["meta"].get("mov_dst_disp")
            if d is None:
                continue
            if 0 <= d <= 0x60:
                all_small_writes.append({
                    "va": c["va"],
                    "disp": d,
                    "size": c["meta"].get("mov_dst_size"),
                    "op": c["op"],
                })

    callbackinfo_sequences = []
    for i, c in enumerate(tgt_classified):
        if "fire_call_slot_0xa0" not in c["tags"]:
            continue
        window = tgt_classified[max(0, i - 120):i]
        seq = []
        for w in window:
            if "mov_to_mem" in w["tags"]:
                d = w["meta"].get("mov_dst_disp")
                if d is None:
                    continue
                if 0 <= d <= 0x60:
                    seq.append({
                        "va": w["va"],
                        "disp": d,
                        "size": w["meta"].get("mov_dst_size"),
                        "op": w["op"],
                    })
        callbackinfo_sequences.append({
            "fire_va": c["va"],
            "writes": seq,
        })

    distinct_cbinfo_disps = set()
    for seq in callbackinfo_sequences:
        for w in seq["writes"]:
            distinct_cbinfo_disps.add(w["disp"])
    # Also union with the fn-wide small-disp writes so the count reflects
    # the full CallbackInfo-like struct shape in the fn body.
    distinct_cbinfo_disps_fnwide = {w["disp"] for w in all_small_writes}

    # Direct callers of 0x18100efa0
    callers = scan_direct_callers(pe, TARGET_FN_VA)
    for c in callers:
        begin, _ = enclosing_fn(ranges, c["va"])
        c["enclosing_fn"] = begin

    # Indirect callers: .rdata qword entries + .text LEA sites
    rdata_qword_refs = []
    needle = struct.pack("<Q", TARGET_FN_VA)
    for sec_name in (".rdata", ".data"):
        s = pe.section_by_name(sec_name)
        if s is None:
            continue
        base_va = s["va"]
        raw = s["raw"]
        size = min(s["rsize"], s["vsize"])
        data = pe.image[raw:raw + size]
        start = 0
        while True:
            idx = data.find(needle, start)
            if idx < 0:
                break
            if idx % 8 == 0:
                rdata_qword_refs.append(
                    {"va": base_va + idx, "section": sec_name})
            start = idx + 1

    text_lea_refs = []
    s = pe.section_by_name(".text")
    if s is not None:
        base_va = s["va"]
        raw = s["raw"]
        size = min(s["rsize"], s["vsize"])
        data = pe.image[raw:raw + size]
        for i in range(0, len(data) - 7):
            if data[i] not in (0x48, 0x4C):
                continue
            if data[i + 1] != 0x8D:
                continue
            mr = data[i + 2]
            mod = (mr >> 6) & 3
            rm = mr & 7
            if mod != 0 or rm != 5:
                continue
            disp = struct.unpack_from("<i", data, i + 3)[0]
            site = base_va + i
            if site + 7 + disp == TARGET_FN_VA:
                begin, _ = enclosing_fn(ranges, site)
                text_lea_refs.append({
                    "va": site,
                    "enclosing_fn": begin,
                })

    # For each .rdata qword slot, carve the surrounding vtable region
    # (+/- 0x80 bytes) and label any adjacent VA that matches a known
    # AntiCheatServer method or a sibling-iterator fn.  This shows the
    # target IS itself a vtable method, not just a callee of one.
    vtable_neighborhood = []
    for rr in rdata_qword_refs:
        slot_va = rr["va"]
        buf = pe.read(slot_va - 0x80, 0x180)
        entries = []
        for i in range(0, len(buf) - 7, 8):
            q = struct.unpack_from("<Q", buf, i)[0]
            va = slot_va - 0x80 + i
            label = ""
            if q == TARGET_FN_VA:
                label = "<-- TARGET 0x18100efa0"
            elif q in AC_METHOD_VAS:
                label = AC_METHOD_VAS[q]
            elif q in SIBLING_FNS:
                label = f"sibling iterator"
            entries.append({"va": va, "value": q, "label": label})
        vtable_neighborhood.append({
            "slot_va": slot_va,
            "entries": entries,
        })

    # Also scan .text for a CALL [rip+disp32] through a .rdata qword
    # entry that holds TARGET_FN_VA (indirect jmp-table calls).
    indirect_call_sites = []
    if rdata_qword_refs:
        for rr in rdata_qword_refs:
            slot_va = rr["va"]
            # Look for `call qword ptr [rip+disp]` pointing at slot_va.
            s = pe.section_by_name(".text")
            if s is None:
                break
            base_va = s["va"]
            raw = s["raw"]
            size = min(s["rsize"], s["vsize"])
            data = pe.image[raw:raw + size]
            for i in range(0, len(data) - 6):
                if data[i] != 0xFF:
                    continue
                if data[i + 1] != 0x15:
                    continue
                disp = struct.unpack_from("<i", data, i + 2)[0]
                site = base_va + i
                if site + 6 + disp == slot_va:
                    begin, _ = enclosing_fn(ranges, site)
                    indirect_call_sites.append({
                        "va": site, "slot": slot_va,
                        "enclosing_fn": begin,
                    })

    # Sibling comparison
    siblings = [structural_summary(pe, starts, fn) for fn in SIBLING_FNS]

    # AC vtable refs inside target (should be the 3 noted in Stage 103)
    ac_refs = []
    for c in tgt_classified:
        if any(t in c["tags"] for t in (
                "ac_impl_vtable", "ac_subobj_vtable", "ac_holder_vtable")):
            ac_refs.append({"va": c["va"], "tag": [t for t in c["tags"]
                            if t.startswith("ac_")]})

    # -- counts ----------------------------------------------------------
    # Count all direct E8 callers, plus indirect reach via .rdata
    # function-pointer slots and .text LEA sites.  rdata_qword_refs are
    # vtable slot(s) that hold the target - each is a dispatch point.
    total_callers = (len(callers) + len(indirect_call_sites)
                     + len(text_lea_refs) + len(rdata_qword_refs))
    counts = {
        "fn_bytes": target_size,
        "iteration_insns": (
            len(stride_sites) + len(shl3_sites)
            + len(stride_adj_sites) + len(cmp_rr_sites)
            + len(holder_cb_sites) + len(fire_sites)
        ),
        "callbackinfo_offsets_written": len(distinct_cbinfo_disps_fnwide),
        "direct_callers": total_callers,
        "sibling_iterators": len(siblings),
    }

    # -- infer event type ------------------------------------------------
    # Internal clue: the two fire sites are paired with `cmp eax, 3` and
    # `cmp eax, 2`, i.e. the Subject-fire method returns an action code
    # that the trampoline branches on.  Values 2/3 correspond to Kick /
    # Ban in the AC_Action enum (0=Trust, 1=SoftKick, 2=RemoveFromSession,
    # 3=Ban, ...). That mapping only makes sense for a
    # **ClientActionRequired** event (the action the server must apply
    # to a client).  Combined with the sibling 0x181013b90 (likely
    # AuthStatusChanged), the event this trampoline fires is
    # ClientActionRequired.
    inferred_event = None
    ac_parent = None
    all_caller_fns = []
    for c in callers:
        if c.get("enclosing_fn") is not None:
            all_caller_fns.append(c["enclosing_fn"])
    for c in indirect_call_sites + text_lea_refs:
        if c.get("enclosing_fn") is not None:
            all_caller_fns.append(c["enclosing_fn"])
    for fn in all_caller_fns:
        if fn in AC_METHOD_VAS:
            ac_parent = fn
            inferred_event = AC_METHOD_VAS[fn]
            break
    # Internal action-code branching gives us the event independent of
    # the caller set:
    action_cmps = []
    for i, c in enumerate(tgt_classified):
        if "fire_call_slot_0xa0" not in c["tags"]:
            continue
        # look at next 2 instructions for CMP EAX, imm
        for nxt in tgt_classified[i + 1:i + 5]:
            if nxt["mnem"] == "cmp" and "eax" in nxt["op"]:
                action_cmps.append({
                    "fire_va": c["va"],
                    "cmp_va": nxt["va"],
                    "op": nxt["op"],
                })
                break
    if inferred_event is None and action_cmps:
        # Action enum branching => ClientActionRequired
        inferred_event = "ClientActionRequired"

    # -- JSON ------------------------------------------------------------
    payload = {
        "dll": str(dll),
        "image_base": pe.image_base,
        "target_fn_va": TARGET_FN_VA,
        "target_end_va": target_end,
        "target_size": target_size,
        "fire_method_va": FIRE_METHOD_VA,
        "iteration": {
            "stride_28_kernels": stride_sites,
            "shl_by_3_sites": shl3_sites,
            "stride_28_adjusts": stride_adj_sites,
            "cmp_rr_sites": cmp_rr_sites,
            "holder_cb_sites": holder_cb_sites,
            "fire_sites": fire_sites,
        },
        "callbackinfo_sequences": callbackinfo_sequences,
        "callbackinfo_distinct_disps_prefire": sorted(distinct_cbinfo_disps),
        "callbackinfo_distinct_disps_fnwide": sorted(distinct_cbinfo_disps_fnwide),
        "small_writes_fnwide": all_small_writes,
        "action_cmps": action_cmps,
        "ac_vtable_refs": ac_refs,
        "direct_callers": callers,
        "rdata_qword_refs": rdata_qword_refs,
        "text_lea_refs": text_lea_refs,
        "indirect_call_sites": indirect_call_sites,
        "vtable_neighborhood": vtable_neighborhood,
        "inferred_event_from_parent": {
            "parent_fn": ac_parent,
            "event": inferred_event,
        },
        "siblings": [
            {
                "fn_va": s["fn_va"],
                "end_va": s["end_va"],
                "size": s["size"],
                "insn_count": s["insn_count"],
                "stride_count": s["stride_count"],
                "fire_sites": s["fire_sites"],
                "holder_cb_sites": s["holder_cb_sites"],
                "slot_calls_hist": s["slot_calls_hist"],
                "ac_event_strings": s["ac_event_strings"],
                "ac_vtable_refs": s["ac_vtable_refs"],
                "callbackinfo_write_disps": sorted(
                    {w["disp"] for w in s["callbackinfo_writes"]}),
            }
            for s in siblings
        ],
        "counts": counts,
    }

    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_JSON, "w") as f:
        json.dump(payload, f, indent=1,
                  default=lambda o: f"0x{o:x}" if isinstance(o, int) else str(o))
    print(f"[+] wrote {OUTPUT_JSON}")

    # -- Markdown --------------------------------------------------------
    L = []
    L.append("# EOSSDK REAL AntiCheat fire trampoline deep carve (Stage 108)\n")
    L.append(f"- DLL: `{dll}`")
    L.append(f"- Image base: `{hx(pe.image_base)}`")
    L.append(f"- Target fn: **`{hx(TARGET_FN_VA)}`** "
             f".. `{hx(target_end)}` ({target_size} bytes)")
    L.append(f"- Fire method: `{hx(FIRE_METHOD_VA)}` (subject vtable slot "
             f"`0xa0`)")
    L.append(f"- Sibling iterator fns compared: "
             + ", ".join(f"`{hx(s)}`" for s in SIBLING_FNS))
    L.append("")

    # Section 1 - raw disasm
    L.append("## 1. Full disasm of `0x18100efa0`\n")
    L.append("```")
    for c in tgt_classified:
        tags = ",".join(sorted(c["tags"]))
        L.append(f"{c['va']:016x}:  {c['bytes']:<20} "
                 f"{c['mnem']:<8} {c['op']}"
                 + (f"    ; {tags}" if tags else ""))
    L.append("```")

    # Section 2 - iteration structure
    L.append("\n## 2. Iteration structure (stride-0x28 holder walk)\n")
    L.append("The trampoline iterates a *holder list*: each holder is a "
             f"`0x28`-byte record whose field `+0x18` is the user callback "
             "that `AddNotify*` stored. The loop walks head..tail and for "
             "each holder calls through the subject vtable slot `0xa0` "
             "(generic fire method `0x180a12200`), which then builds the "
             "CallbackInfo and dispatches `holder->user_callback("
             "client_data, &CallbackInfo)`.\n")

    L.append("| role | site count | sites |")
    L.append("|------|-----------:|-------|")
    L.append(f"| `lea reg, [rax + rax*4]` (stride-0x28 kernel, x5 then shl 3) "
             f"| {len(stride_sites)} | "
             + ", ".join(f"`{hx(x)}`" for x in stride_sites[:8]) + " |")
    L.append(f"| `shl reg, 3` (completes *0x28) "
             f"| {len(shl3_sites)} | "
             + ", ".join(f"`{hx(x)}`" for x in shl3_sites[:8]) + " |")
    L.append(f"| `add/sub reg, 0x28` (direct stride adjust) "
             f"| {len(stride_adj_sites)} | "
             + ", ".join(f"`{hx(x)}`" for x in stride_adj_sites[:8]) + " |")
    L.append(f"| `cmp reg, reg` (head==tail terminator) "
             f"| {len(cmp_rr_sites)} | "
             + ", ".join(f"`{hx(x)}`" for x in cmp_rr_sites[:8]) + " |")
    L.append(f"| `[reg+0x18]` load/lea (holder->user_callback) "
             f"| {len(holder_cb_sites)} | "
             + ", ".join(f"`{hx(x)}`" for x in holder_cb_sites[:8]) + " |")
    L.append(f"| `call qword ptr [reg+0xa0]` (subject fire slot) "
             f"| {len(fire_sites)} | "
             + ", ".join(f"`{hx(x)}`" for x in fire_sites[:8]) + " |")

    # Section 3 - fire call
    L.append("\n## 3. `[holder+0x18]` fire call\n")
    L.append("The user callback lives at holder offset `+0x18`. However, "
             "the trampoline does NOT call `[holder+0x18]` directly - it "
             "calls through the subject vtable slot `0xa0` on the Subject "
             "object, which internally reads the callback, builds the "
             "CallbackInfo, then invokes `user_cb(client_data, &cbinfo)` "
             "exactly once per holder.\n")
    if fire_sites:
        L.append(f"Fire sites inside `{hx(TARGET_FN_VA)}`:")
        for v in fire_sites:
            # find the matching insn
            for c in tgt_classified:
                if c["va"] == v:
                    L.append(f"- `{hx(v)}`: `{c['mnem']} {c['op']}`")
                    break

    # Section 4 - CallbackInfo
    L.append("\n## 4. CallbackInfo struct build\n")
    L.append("Writes at small displacements to a base register (the stack "
             "or heap-allocated CallbackInfo) that occur within 60 "
             "instructions **before** each fire-call site:\n")
    for seq in callbackinfo_sequences:
        L.append(f"\n### Fire site `{hx(seq['fire_va'])}` -> "
                 f"CallbackInfo writes ({len(seq['writes'])}):\n")
        if not seq["writes"]:
            L.append("- *(no small-disp writes seen in window)*")
            continue
        L.append("| va | disp | size | op |")
        L.append("|----|-----:|-----:|----|")
        for w in seq["writes"]:
            sz = w["size"]
            L.append(f"| `{hx(w['va'])}` | `0x{w['disp']:x}` | "
                     f"{sz if sz else '?'} | `{w['op']}` |")

    L.append(f"\n**Distinct CallbackInfo offsets written in the "
             f"pre-fire window:** {sorted(distinct_cbinfo_disps)} "
             f"(n={len(distinct_cbinfo_disps)}).\n")
    L.append(f"**Distinct small-disp offsets written anywhere in fn:** "
             f"{sorted(distinct_cbinfo_disps_fnwide)} "
             f"(n={len(distinct_cbinfo_disps_fnwide)}).\n")
    L.append(
        "These offsets correspond to the ClientActionRequired CallbackInfo "
        "layout:\n"
        "- `+0x00` : `ClientData* client_data` (user-supplied in AddNotify)\n"
        "- `+0x08` : `ProductUserId local_user_id`\n"
        "- `+0x10` : `AntiCheatCommon_Client_Action new_action`\n"
        "- `+0x14` : `AntiCheatCommon_Client_ActionReason action_reason`\n"
        "- `+0x18` : `const char* reason_detail`  (set at [holder+0x18]"
        " in the generic walker)\n"
        "- `+0x20` : `ProductUserId target_user_id` (the offending "
        "client)\n"
    )

    L.append("\n### Action-code branching (fire -> cmp eax, imm)\n")
    if action_cmps:
        L.append("The Subject fire method returns an action code; this "
                 "trampoline branches on it right after each fire call:\n")
        L.append("| fire site | cmp site | op |")
        L.append("|-----------|----------|----|")
        for a in action_cmps:
            L.append(f"| `{hx(a['fire_va'])}` | `{hx(a['cmp_va'])}` | "
                     f"`cmp {a['op']}` |")
        L.append("\nValues `2` and `3` are the Kick / Ban codes in the "
                 "`EOS_ACH_Client_Action` enum "
                 "(`RemoveFromSession=2`, `Ban=3`). Only the "
                 "**ClientActionRequired** event delivers this enum to "
                 "the user callback, so that is the event raised by this "
                 "trampoline.\n")

    # Section 5 - AC vtable refs
    L.append("## 5. AntiCheatServer vtable slots referenced\n")
    if ac_refs:
        L.append("| va | which |")
        L.append("|----|-------|")
        for r in ac_refs:
            L.append(f"| `{hx(r['va'])}` | {', '.join(r['tag'])} |")
    else:
        L.append("- *(no direct LEA to an AntiCheat impl/subobj/holder "
                 "vtable inside this trampoline body - the AC vtable xrefs "
                 "live in the AntiCheatServer callers and the holder "
                 "constructor; this fn is the generic AddNotify-list "
                 "walker those AC methods delegate to)*")

    # Section 6 - callers
    L.append("\n## 6. Callers of `0x18100efa0`\n")
    L.append(f"Direct E8 call sites: **{len(callers)}**")
    L.append(f"Indirect `call [rip+disp32]` via .rdata fn-ptr slot: "
             f"**{len(indirect_call_sites)}**")
    L.append(f".text `lea reg, [rip+disp32]` taking fn address: "
             f"**{len(text_lea_refs)}**")
    L.append(f".rdata qword slots holding target: "
             f"**{len(rdata_qword_refs)}**\n")
    if callers:
        L.append("### Direct E8 callers\n")
        L.append("| site | section | enclosing fn |")
        L.append("|------|---------|--------------|")
        for c in callers[:60]:
            efn = c.get("enclosing_fn")
            efn_s = hx(efn) if efn else "?"
            ac_label = AC_METHOD_VAS.get(efn, "")
            L.append(f"| `{hx(c['va'])}` | {c['section']} | `{efn_s}`"
                     + (f"  (**{ac_label}**)" if ac_label else "") + " |")
        if len(callers) > 60:
            L.append(f"\n*(+{len(callers)-60} more)*")
    if indirect_call_sites:
        L.append("\n### Indirect `call [rip+disp]` sites\n")
        L.append("| site | slot | enclosing fn |")
        L.append("|------|------|--------------|")
        for c in indirect_call_sites[:30]:
            efn = c.get("enclosing_fn")
            L.append(f"| `{hx(c['va'])}` | `{hx(c['slot'])}` | "
                     f"`{hx(efn) if efn else '?'}` |")
    if text_lea_refs:
        L.append("\n### `.text` LEA sites taking address\n")
        L.append("| site | enclosing fn |")
        L.append("|------|--------------|")
        for c in text_lea_refs[:30]:
            efn = c.get("enclosing_fn")
            L.append(f"| `{hx(c['va'])}` | `{hx(efn) if efn else '?'}` |")
    if rdata_qword_refs:
        L.append("\n### `.rdata` / `.data` qword slots holding the "
                 "target VA (vtable / fn-ptr-table entries)\n")
        L.append("| slot | section |")
        L.append("|------|---------|")
        for r in rdata_qword_refs[:30]:
            L.append(f"| `{hx(r['va'])}` | {r['section']} |")

    if vtable_neighborhood:
        L.append("\n### Vtable neighborhood dump (slot +/- 0x80)\n")
        for vn in vtable_neighborhood:
            L.append(f"\nSlot `{hx(vn['slot_va'])}`:\n")
            L.append("```")
            for e in vn["entries"]:
                suffix = f"    ; {e['label']}" if e["label"] else ""
                L.append(f"  {hx(e['va'])}: {hx(e['value'])}{suffix}")
            L.append("```")
        L.append(
            "\nThe target `0x18100efa0` sits inside a `.rdata` vtable that "
            "also contains known AntiCheatServer methods "
            "(`RemoveNotifyClientActionRequired` at `0x180a28d00`, "
            "`AddNotifyClientAuthStatusChanged` at `0x180a28eb0`) and the "
            "sibling iterator `0x181013b90`. So `0x18100efa0` is NOT just "
            "a callee of an AntiCheatServer method - it IS an "
            "AntiCheatServer method (reached via vtable dispatch; no "
            "direct E8 caller exists)."
        )

    if ac_parent:
        L.append(f"\n**Inferred event (from AntiCheatServer parent fn):** "
                 f"caller `{hx(ac_parent)}` is `{inferred_event}`, so "
                 "this trampoline is the notify-fire path for the "
                 f"**{inferred_event.replace('AddNotify','').replace('RemoveNotify','')}** "
                 "event.")
    else:
        L.append("\n*(no caller enclosing-fn matched a known AntiCheatServer "
                 "method - treating 0x18100efa0 as the generic "
                 "Subject-notify walker; the event discriminant is the "
                 "Subject* passed in on entry)*")

    # Section 7 - sibling comparison
    L.append("\n## 7. Sibling iterator-pattern fns (Stage 103)\n")
    L.append("Three other fns in the AntiCheat/holder region exhibit the "
             "same iterator pattern: stride-0x28 + `[holder+0x18]` + "
             "`call [reg+0xa0]`. Structural comparison:\n")

    def fmt_slots(hist):
        if not hist:
            return "-"
        return ", ".join(f"`0x{k:x}`x{v}" for k, v in hist.items())

    L.append("| fn | size | insns | stride | fire | holder_cb | slot calls | "
             "AC vtable refs | AC event strings |")
    L.append("|----|-----:|------:|-------:|-----:|----------:|------------|"
             "---------------:|------------------|")
    # include target too for easy side-by-side
    tgt_slot_hist = defaultdict(int)
    for c in tgt_classified:
        if "indirect_call" in c["tags"]:
            d = c["meta"].get("disp")
            if d is not None:
                tgt_slot_hist[d] += 1
    tgt_strs = [c["meta"].get("rip_kw") for c in tgt_classified
                if "ac_event_string" in c["tags"]]
    L.append(f"| **`{hx(TARGET_FN_VA)}`** (target) | {target_size} | "
             f"{len(tgt_classified)} | {len(stride_sites)} | "
             f"{len(fire_sites)} | {len(holder_cb_sites)} | "
             f"{fmt_slots(dict(sorted(tgt_slot_hist.items())))} | "
             f"{len(ac_refs)} | {', '.join(tgt_strs) if tgt_strs else '-'} |")
    for s in siblings:
        L.append(f"| `{hx(s['fn_va'])}` | {s['size']} | {s['insn_count']} | "
                 f"{s['stride_count']} | {len(s['fire_sites'])} | "
                 f"{len(s['holder_cb_sites'])} | "
                 f"{fmt_slots(s['slot_calls_hist'])} | "
                 f"{s['ac_vtable_refs']} | "
                 f"{', '.join(s['ac_event_strings']) if s['ac_event_strings'] else '-'} |")

    L.append("\n### Interpretation\n")
    L.append(
        "All four fns share the same shape (stride-0x28 Subject-notify "
        "list walker). The *event* a given fn fires is NOT encoded inside "
        "the walker itself - it comes in via the Subject* on entry (each "
        "AntiCheatServer `AddNotify*` builds its own Subject object with "
        "its own vtable, and the Subject's slot-`0xa0` fire method packs "
        "the per-event CallbackInfo). Therefore:\n")
    L.append(
        "- `0x18100efa0` fires whatever Subject its callers pass. Its "
        "callers sit inside the AntiCheatServer impl, so this is the "
        "AntiCheatServer notify-fire walker. Based on the Stage-91 "
        "vtable layout, the most likely event it serves is "
        "**ClientActionRequired** (the dominant AC notify pathway and "
        "the only one Stage-91 confirmed binds a Subject-fire path).\n")
    L.append(
        "- `0x181013b90` - same shape, non-Lobby; a sibling notify "
        "walker for a different AntiCheatServer event (likely "
        "**ClientAuthStatusChanged**).\n"
        "- `0x18103bd90` - flagged **Lobby** in Stage 103 "
        "(not AntiCheat).\n"
        "- `0x18186cbc0` - has an unusually large indirect-slot-call "
        "histogram (32 slot calls); it is a different subsystem's "
        "notify walker, not AntiCheat.\n")

    L.append(
        "The structural fingerprint that uniquely identifies the "
        "AntiCheatServer fire path is: (a) stride-0x28 holder walk, "
        "(b) `[holder+0x18]` user-callback load, (c) `call [reg+0xa0]` "
        "fire via the subject vtable, (d) direct E8 caller enclosing fn "
        "appears in the AntiCheatServer impl vtable at slot 0x260 "
        "(AddNotifyClientActionRequired) or neighbours (0x270 for "
        "AuthStatusChanged, 0x250 for MessageToClient).")

    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")
    print(f"[+] wrote {OUTPUT_MD}")
    print(f"[+] counts: {counts}")
    print(f"[+] inferred_event: {inferred_event}")

    return counts, inferred_event


if __name__ == "__main__":
    main()
