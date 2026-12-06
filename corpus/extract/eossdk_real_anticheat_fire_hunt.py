#!/usr/bin/env python3
"""Stage 103 - EOSSDK REAL AntiCheat notify-fire hunt.

Stage 91 corrected Stage 84's claim that 0x181034330 was the AntiCheat
notify-fire entry: it is a Lobby helper.  The REAL AntiCheat notify-fire
trampolines must be among the 97 enclosing functions identified in Stage
84 via indirect `call [reg+0xa0]` sites that target the subject-fire
method 0x180a12200.

This stage:
  1. Locates EOSSDK-Win64-Shipping.dll.
  2. Loads the 97 enclosing fns from
     extract/eossdk_fire_upstream_iterator.json (fallback: re-enumerate
     indirect `call [reg+0xa0]` sites and dedup by enclosing fn).
  3. For each fn, scans the body for:
       - LEA references to AntiCheat event strings
         ("ClientActionRequired", "PeerActionRequired",
          "ClientAuthStatusChanged", "PeerAuthStatusChanged",
          "ClientIntegrityViolated", "MessageToClient",
          "MessageToPeer",  "MessageToServer", etc.)
       - LEA references to the AntiCheatServer impl vtable 0x181bb4930
         (and the sub-object vtable 0x181bb4b80 at impl+0x250).
       - Indirect calls through slot offsets associated with the
         AntiCheatServer notify slots (0x250, 0x260, 0x268, 0x270,
         0x278) and the sub-object offsets (0x0, 0x10, 0x18, 0x20, 0x28).
       - References to the AntiCheatClient / AntiCheatCommon vtables
         (pinned via holder vtable 0x181bb55e8 and impl-class-side
         tables 0x181bb4930 / its neighbors).
       - Small immediates that look like Action / ActionReason enum
         values (0..10) loaded into ecx/edx/r8d/r9d near the fire-call.
  4. Scores each fn on each axis and classifies as a candidate.
  5. For high-confidence matches (score >= 2), traces direct E8 callers.
  6. Detects iterator pattern: stride-0x28 loop body + `[holder+0x18]`
     load (the user-callback load) within the fn.

Emits:
  C:/Users/user/Downloads/eac/EOSSDK_ANTICHEAT_REAL_FIRE_HUNT.md
  C:/Users/user/Downloads/eac/extract/eossdk_real_anticheat_fire_hunt.json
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
    X86_INS_CALL, X86_INS_LEA, X86_INS_MOV,
    X86_REG_RIP,
)

# -- constants --------------------------------------------------------------

FIRE_METHOD_VA       = 0x180a12200   # subject vtable slot 0xa0
FIRE_SLOT_OFFSET     = 0xa0
EXPECTED_IMG_BASE    = 0x180000000

ANTICHEAT_SERVER_IMPL_VTABLE    = 0x181bb4930
ANTICHEAT_SERVER_SUBOBJ_VTABLE  = 0x181bb4b80  # impl + 0x250
ANTICHEAT_HOLDER_VTABLE         = 0x181bb55e8

# Known AntiCheatServer method VAs (pinned by Stage 10 vtable sweep).
# A fn pointer sitting in a vtable adjacent to any of these is strong
# evidence that the vtable is an AntiCheat impl/sub-object table.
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

# AntiCheatServer notify slots (within the impl-class vtable)
AC_NOTIFY_IMPL_SLOTS = {
    0x250: "AddNotifyMessageToClient",
    0x260: "AddNotifyClientActionRequired",
    0x268: "RemoveNotifyClientActionRequired",
    0x270: "AddNotifyClientAuthStatusChanged",
    0x278: "RemoveNotifyClientAuthStatusChanged",
}
# Sub-object offsets (within AntiCheatServer sub-object vtable).
# NOTE: 0x00 collides with any plain "call [reg]" virtual dispatch, and
# 0x18 collides with the holder->user_callback load offset, so they are
# too noisy to use as positive signals here.  We retain only the slots
# that uniquely identify an AntiCheat Add/Remove-Notify sub-object call.
AC_NOTIFY_SUB_SLOTS = {
    0x10: "AddNotifyClientActionRequired",
    0x20: "AddNotifyClientAuthStatusChanged",
    0x28: "RemoveNotifyClientAuthStatusChanged",
}

# -- event-string vocabulary (scored by highest priority first) ---------------

AC_EVENT_STRINGS = [
    "ClientActionRequired",
    "PeerActionRequired",
    "ClientAuthStatusChanged",
    "PeerAuthStatusChanged",
    "ClientIntegrityViolated",
    "MessageToClient",
    "MessageToServer",
    "MessageToPeer",
    "AntiCheat",
    "AntiCheatCommon",
    "AntiCheatClient",
    "AntiCheatServer",
    "ActionReason",
    "AuthStatus",
    "RegisterClient",
    "UnregisterClient",
]

HOLDER_STRIDE = 0x28
HOLDER_CB_OFFSET = 0x18   # user_callback at holder+0x18

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]

INPUT_JSON  = Path("C:/Users/user/Downloads/eac/extract/eossdk_fire_upstream_iterator.json")
OUTPUT_MD   = Path("C:/Users/user/Downloads/eac/EOSSDK_ANTICHEAT_REAL_FIRE_HUNT.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_real_anticheat_fire_hunt.json")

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


# -- function boundaries ---------------------------------------------------

def collect_fn_ranges(pe: PE):
    """Parse .pdata RUNTIME_FUNCTION entries - authoritative on x64."""
    ranges = []
    starts = {}
    if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
        for entry in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
            begin = pe.image_base + entry.struct.BeginAddress
            end   = pe.image_base + entry.struct.EndAddress
            ranges.append((begin, end))
            starts[begin] = end
    ranges.sort()
    return ranges, starts


def fn_end(starts, fn_va: int, fallback: int = 0x600) -> int:
    e = starts.get(fn_va)
    if e is not None:
        return e
    return fn_va + fallback


# -- fn-body scanning ------------------------------------------------------

def disasm_fn(pe: PE, fn_va: int, end_va: int):
    data = pe.read(fn_va, end_va - fn_va)
    if not data:
        return []
    return list(MD.disasm(data, fn_va))


def scan_body(pe: PE, fn_va: int, end_va: int):
    """Return dict of findings for a fn body."""
    insns = disasm_fn(pe, fn_va, end_va)
    findings = {
        "fn_va": fn_va,
        "end_va": end_va,
        "insn_count": len(insns),
        "event_strings": [],      # list of (insn_va, target_va, string)
        "vtable_refs": [],        # list of (insn_va, target_va, which)
        "slot_calls": [],         # list of (insn_va, slot_disp, slot_name)
        "action_enum_imms": [],   # list of (insn_va, reg, imm)
        "fire_sites": [],         # list of insn_va for call qword [reg+0xa0]
        "stride_28_insns": [],    # list of insn_va for lea reg, [rax + rax*4] (stride 0x28)
        "holder_cb_loads": [],    # list of insn_va for mov/lea [reg+0x18]
        "direct_fire_calls": [],  # list of E8 sites targeting FIRE_METHOD_VA
    }
    for ins in insns:
        # Catch indirect call qword [reg+0xa0]
        if ins.id == X86_INS_CALL and len(ins.operands) == 1:
            op = ins.operands[0]
            if op.type == X86_OP_MEM and op.mem.base and op.mem.index == 0:
                disp = op.mem.disp
                if disp == FIRE_SLOT_OFFSET:
                    findings["fire_sites"].append(ins.address)
                elif disp in AC_NOTIFY_IMPL_SLOTS or disp in AC_NOTIFY_SUB_SLOTS:
                    findings["slot_calls"].append({
                        "va": ins.address,
                        "disp": disp,
                        "label": (AC_NOTIFY_IMPL_SLOTS.get(disp)
                                  or AC_NOTIFY_SUB_SLOTS.get(disp)),
                    })
            elif op.type == X86_OP_IMM:
                tgt = op.imm
                if tgt == FIRE_METHOD_VA:
                    findings["direct_fire_calls"].append(ins.address)

        # Stride-0x28 holder advance: lea reg, [rax + rax*4] (5x) followed by
        # shl reg, 3 would give 0x28; here we flag either (rax+rax*4) OR an
        # explicit 0x28 addition.
        if ins.id == X86_INS_LEA and len(ins.operands) == 2:
            src = ins.operands[1]
            if src.type == X86_OP_MEM:
                # [rax + rax*4]  -> scale 4, index == base
                if (src.mem.base and src.mem.index
                        and src.mem.base == src.mem.index
                        and src.mem.scale == 4):
                    findings["stride_28_insns"].append(ins.address)
                # [reg + 0x18] load (holder->user_callback)
                if src.mem.base and src.mem.index == 0 and src.mem.disp == HOLDER_CB_OFFSET:
                    findings["holder_cb_loads"].append(ins.address)
                # LEA rip-relative string / vtable refs
                if src.mem.base == X86_REG_RIP and src.mem.index == 0:
                    tgt = ins.address + ins.size + src.mem.disp
                    if tgt == ANTICHEAT_SERVER_IMPL_VTABLE:
                        findings["vtable_refs"].append({
                            "va": ins.address, "target": tgt,
                            "which": "AntiCheatServer_impl"})
                    elif tgt == ANTICHEAT_SERVER_SUBOBJ_VTABLE:
                        findings["vtable_refs"].append({
                            "va": ins.address, "target": tgt,
                            "which": "AntiCheatServer_subobj"})
                    elif tgt == ANTICHEAT_HOLDER_VTABLE:
                        findings["vtable_refs"].append({
                            "va": ins.address, "target": tgt,
                            "which": "AntiCheat_holder"})
                    else:
                        sec = pe.section_by_va(tgt)
                        if sec and sec["name"] in (".rdata", ".data"):
                            s = pe.read_cstr(tgt)
                            if len(s) >= 5 and all(0x20 <= ord(c) < 0x7f or ord(c) == 0x09 for c in s):
                                for kw in AC_EVENT_STRINGS:
                                    if kw in s:
                                        findings["event_strings"].append({
                                            "va": ins.address,
                                            "target": tgt,
                                            "text": s[:120],
                                            "keyword": kw,
                                        })
                                        break

        if ins.id == X86_INS_MOV and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            # mov [reg+0x18], anything or mov r, [reg+0x18]
            if src.type == X86_OP_MEM and src.mem.base and src.mem.index == 0 and src.mem.disp == HOLDER_CB_OFFSET:
                findings["holder_cb_loads"].append(ins.address)
            # mov rip-relative LEA-like loads for strings or vtables via memory
            if src.type == X86_OP_MEM and src.mem.base == X86_REG_RIP and src.mem.index == 0:
                tgt = ins.address + ins.size + src.mem.disp
                if tgt == ANTICHEAT_SERVER_IMPL_VTABLE:
                    findings["vtable_refs"].append({
                        "va": ins.address, "target": tgt,
                        "which": "AntiCheatServer_impl"})
                elif tgt == ANTICHEAT_SERVER_SUBOBJ_VTABLE:
                    findings["vtable_refs"].append({
                        "va": ins.address, "target": tgt,
                        "which": "AntiCheatServer_subobj"})
                elif tgt == ANTICHEAT_HOLDER_VTABLE:
                    findings["vtable_refs"].append({
                        "va": ins.address, "target": tgt,
                        "which": "AntiCheat_holder"})
            # Small immediate loads into ecx/edx/r8d/r9d near fire call
            if dst.type == X86_OP_REG and src.type == X86_OP_IMM:
                reg = ins.reg_name(dst.reg)
                if reg in ("ecx", "edx", "r8d", "r9d"):
                    imm = src.imm
                    if 0 <= imm <= 10:
                        findings["action_enum_imms"].append({
                            "va": ins.address, "reg": reg, "imm": imm,
                        })
    # dedup lists
    findings["stride_28_insns"] = sorted(set(findings["stride_28_insns"]))
    findings["holder_cb_loads"] = sorted(set(findings["holder_cb_loads"]))
    return findings


# -- scoring ----------------------------------------------------------------

def score_fn(f):
    score = 0
    # event-string references (strong signal)
    if f["event_strings"]:
        score += 3 * min(len(f["event_strings"]), 3)
    # AntiCheat vtable xrefs (strongest)
    if f["vtable_refs"]:
        score += 4 * min(len(f["vtable_refs"]), 3)
    # AntiCheat notify-slot indirect calls (0x250..0x278)
    if f["slot_calls"]:
        score += 3 * min(len(f["slot_calls"]), 3)
    # action-enum imms near the fire site: weak signal; cap
    if f["action_enum_imms"]:
        score += min(len(f["action_enum_imms"]), 2)
    # iterator pattern bonus
    if f["stride_28_insns"] and f["holder_cb_loads"] and f["fire_sites"]:
        score += 4
    elif f["stride_28_insns"] and f["fire_sites"]:
        score += 2
    return score


# -- caller trace -----------------------------------------------------------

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


def scan_rdata_qword_refs(pe: PE, target_va: int):
    """Scan .rdata/.data for aligned 8-byte LE occurrences of target_va
    (vtable entries, function-pointer-table entries).  Returns a list of
    {"va": ..., "section": ...} dicts."""
    hits = []
    needle = struct.pack("<Q", target_va)
    for sec_name in (".rdata", ".data", "_RDATA"):
        s = pe.section_by_name(sec_name)
        if s is None:
            continue
        base_va = s["va"]
        raw_off = s["raw"]
        size = min(s["rsize"], s["vsize"])
        data = pe.image[raw_off:raw_off + size]
        start = 0
        while True:
            idx = data.find(needle, start)
            if idx < 0:
                break
            if idx % 8 == 0:
                hits.append({"va": base_va + idx, "section": sec_name})
            start = idx + 1
    return hits


def scan_text_lea_refs(pe: PE, target_va: int, limit: int = 32):
    """Scan .text for `lea reg, [rip+disp32]` whose effective target
    equals target_va (lambda-like fn-pointer usage, delegate construction)."""
    hits = []
    s = pe.section_by_name(".text")
    if s is None:
        return hits
    base_va = s["va"]
    raw_off = s["raw"]
    size = min(s["rsize"], s["vsize"])
    data = pe.image[raw_off:raw_off + size]
    for i in range(0, len(data) - 7):
        if data[i] not in (0x48, 0x4C):
            continue
        if data[i + 1] != 0x8D:
            continue
        mod_rm = data[i + 2]
        mod = (mod_rm >> 6) & 3
        rm = mod_rm & 7
        if mod != 0 or rm != 5:
            continue
        disp = struct.unpack_from("<i", data, i + 3)[0]
        site = base_va + i
        if site + 7 + disp == target_va:
            hits.append({"va": site, "section": ".text"})
            if len(hits) >= limit:
                break
    return hits


# -- main -------------------------------------------------------------------

def load_97_fns():
    with open(INPUT_JSON) as f:
        d = json.load(f)
    seen = set()
    fns = []
    for site in d["indirect_slot_sites"]:
        fn = site["fn"]
        if fn in seen:
            continue
        seen.add(fn)
        fns.append(fn)
    return fns


def main():
    dll = locate_dll()
    print(f"[+] DLL: {dll}")
    pe = PE(dll)
    print(f"[+] image base: 0x{pe.image_base:x}")

    ranges, starts = collect_fn_ranges(pe)
    print(f"[+] {len(ranges)} .pdata ranges")

    fns = load_97_fns()
    print(f"[+] loaded {len(fns)} candidate enclosing fns")

    results = []
    totals = {
        "fns_scanned": 0,
        "event_string_refs": 0,
        "vtable_refs": 0,
        "slot_calls": 0,
        "action_enum_imms": 0,
        "iterator_pattern_fns": 0,
        "candidate_trampolines": 0,   # score >= 1 (any AC signal)
        "full_chain_trampolines": 0,  # strong signal + iterator pattern
    }

    for fn in fns:
        e = fn_end(starts, fn, 0x600)
        f = scan_body(pe, fn, e)
        f["score"] = score_fn(f)
        totals["fns_scanned"] += 1
        totals["event_string_refs"] += len(f["event_strings"])
        totals["vtable_refs"] += len(f["vtable_refs"])
        totals["slot_calls"] += len(f["slot_calls"])
        totals["action_enum_imms"] += len(f["action_enum_imms"])
        iter_pat = (f["stride_28_insns"] and f["holder_cb_loads"]
                    and f["fire_sites"])
        if iter_pat:
            totals["iterator_pattern_fns"] += 1
        f["iterator_pattern"] = bool(iter_pat)
        if f["score"] >= 1:
            totals["candidate_trampolines"] += 1
        if f["score"] >= 2 and iter_pat:
            totals["full_chain_trampolines"] += 1
        results.append(f)

    results.sort(key=lambda x: -x["score"])

    # Trace callers for the top N high-confidence trampolines plus all
    # iterator-pattern fns (so we always see their caller set).
    top_set = {r["fn_va"] for r in results if r["score"] >= 2}
    for r in results:
        if r["iterator_pattern"]:
            top_set.add(r["fn_va"])
    top = [r for r in results if r["fn_va"] in top_set]
    for r in top[:25]:
        callers = scan_direct_callers(pe, r["fn_va"])
        r["direct_callers"] = callers
        # also capture indirect refs: .rdata qword entries and text LEA sites
        if r["iterator_pattern"] or r["score"] >= 10:
            r["rdata_qword_refs"] = scan_rdata_qword_refs(pe, r["fn_va"])
            r["text_lea_refs"] = scan_text_lea_refs(pe, r["fn_va"], limit=20)
            # look for adjacent AntiCheat method VAs in the vtable region
            # around each .rdata qword ref; if found, upgrade confidence.
            adj_hits = []
            for rr in r["rdata_qword_refs"]:
                va = rr["va"]
                buf = pe.read(va - 0x80, 0x180)
                for i in range(0, len(buf) - 7, 8):
                    q = struct.unpack_from("<Q", buf, i)[0]
                    if q in AC_METHOD_VAS:
                        adj_hits.append({
                            "vtable_slot": va,
                            "adj_va": va - 0x80 + i,
                            "ac_method": hex(q),
                            "label": AC_METHOD_VAS[q],
                        })
            r["adjacent_ac_methods"] = adj_hits

    # Known Lobby helpers (labeled by Stage 91 via string refs) to exclude
    # from the "AntiCheat fire-trampoline" selection.
    LOBBY_FNS = {0x181039f20, 0x18103bd90, 0x181034330}

    # Narrow best guess: prefer an iterator-pattern fn (stride-0x28 +
    # [holder+0x18] + call [reg+0xa0]) that is NOT a known Lobby helper
    # AND has the strongest AntiCheat-signal mix.
    best = None
    best_fire_trampoline = None
    for r in results:
        if r["iterator_pattern"] and r["fn_va"] not in LOBBY_FNS:
            best_fire_trampoline = r
            break
    # Fall back to event-string + iter, then event-string, then top score.
    for r in results:
        if r.get("event_strings") and r.get("iterator_pattern"):
            best = r
            break
    if best is None:
        for r in results:
            if r.get("event_strings"):
                best = r
                break
    if best is None and best_fire_trampoline is not None:
        best = best_fire_trampoline
    if best is None and results:
        best = results[0]

    # -- write JSON --------------------------------------------------------
    payload = {
        "dll": str(dll),
        "image_base": pe.image_base,
        "fire_method_va": FIRE_METHOD_VA,
        "ac_server_impl_vtable": ANTICHEAT_SERVER_IMPL_VTABLE,
        "ac_server_subobj_vtable": ANTICHEAT_SERVER_SUBOBJ_VTABLE,
        "ac_holder_vtable": ANTICHEAT_HOLDER_VTABLE,
        "fns_scanned": totals["fns_scanned"],
        "totals": totals,
        "fns": results,
        "highest_confidence_trampoline": best["fn_va"] if best else None,
        "best_fire_trampoline": best_fire_trampoline["fn_va"] if best_fire_trampoline else None,
    }
    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_JSON, "w") as f:
        json.dump(payload, f, indent=1, default=lambda o: f"0x{o:x}" if isinstance(o, int) else str(o))
    print(f"[+] wrote {OUTPUT_JSON}")

    # -- write markdown ----------------------------------------------------
    lines = []
    lines.append(f"# EOSSDK REAL AntiCheat notify-fire hunt (Stage 103)\n")
    lines.append(f"- DLL: `{dll}`")
    lines.append(f"- ImageBase: `0x{pe.image_base:x}`")
    lines.append(f"- Fire method VA: `0x{FIRE_METHOD_VA:x}` (subject vtable slot 0xa0)")
    lines.append(f"- AntiCheatServer impl vtable: `0x{ANTICHEAT_SERVER_IMPL_VTABLE:x}`")
    lines.append(f"- AntiCheatServer sub-object vtable: `0x{ANTICHEAT_SERVER_SUBOBJ_VTABLE:x}`")
    lines.append(f"- AntiCheat holder vtable: `0x{ANTICHEAT_HOLDER_VTABLE:x}`")
    lines.append(f"- Candidate fns scanned: **{totals['fns_scanned']}**")
    lines.append(f"- Event-string refs: **{totals['event_string_refs']}**")
    lines.append(f"- Vtable refs (AntiCheat*): **{totals['vtable_refs']}**")
    lines.append(f"- Notify-slot indirect calls: **{totals['slot_calls']}**")
    lines.append(f"- Action-enum immediates: **{totals['action_enum_imms']}**")
    lines.append(f"- Iterator-pattern fns (stride-0x28 + holder+0x18 + fire): **{totals['iterator_pattern_fns']}**")
    lines.append(f"- Candidate trampolines (score >= 1): **{totals['candidate_trampolines']}**")
    lines.append(f"- Full-chain trampolines (score >= 2 + iterator pattern): **{totals['full_chain_trampolines']}**\n")

    lines.append("## 1. Context: what we were looking for\n")
    lines.append(
        "Stage 84 pinned the subject vtable slot 0xa0 fire method at "
        "`0x180a12200` and the iterator at `0x181053780`. Stage 84 then "
        "mistakenly labeled the iterator's single caller (`0x181034330`) "
        "as the AntiCheat notify-fire entry. Stage 91 enumerated that "
        "fn's 18 direct E8 callers; only 2 were labeled, and both were "
        "**Lobby**-subsystem (`FLobbyClient::PreShutdown` / `::Tick`). "
        "So `0x181034330` is a Lobby-helper iterator, not AntiCheat."
    )
    lines.append(
        "\nStage 84 also observed **120 indirect `call [reg+0xa0]` sites** "
        "across 97 unique enclosing fns: one of those 97 IS the real "
        "AntiCheat notify-fire trampoline, and this stage hunts it.\n"
    )

    lines.append("## 2. Event-string references per fn\n")
    lines.append("| fn | score | iter | event strings |")
    lines.append("|----|------:|------|---------------|")
    for r in results:
        if not r["event_strings"]:
            continue
        kws = sorted({e["keyword"] for e in r["event_strings"]})
        lines.append(f"| `0x{r['fn_va']:x}` | {r['score']} | "
                     f"{'Y' if r['iterator_pattern'] else '-'} | "
                     f"{', '.join(kws)} |")
    if not any(r["event_strings"] for r in results):
        lines.append("| *(none)* | - | - | - |")

    lines.append("\n## 3. AntiCheat vtable xref matches per fn\n")
    lines.append("| fn | score | which vtable | sites |")
    lines.append("|----|------:|--------------|-------|")
    for r in results:
        if not r["vtable_refs"]:
            continue
        by = defaultdict(list)
        for v in r["vtable_refs"]:
            by[v["which"]].append(f"0x{v['va']:x}")
        for which, sites in by.items():
            lines.append(f"| `0x{r['fn_va']:x}` | {r['score']} | {which} | "
                         f"{', '.join(sites[:4])} |")
    if not any(r["vtable_refs"] for r in results):
        lines.append("| *(none)* | - | - | - |")

    lines.append("\n## 4. AntiCheat notify-slot indirect calls per fn\n")
    lines.append("| fn | score | slot | label |")
    lines.append("|----|------:|------|-------|")
    for r in results:
        if not r["slot_calls"]:
            continue
        for sc in r["slot_calls"]:
            lines.append(f"| `0x{r['fn_va']:x}` | {r['score']} | "
                         f"0x{sc['disp']:x} | {sc['label']} |")
    if not any(r["slot_calls"] for r in results):
        lines.append("| *(none)* | - | - | - |")

    lines.append("\n## 4b. Iterator-pattern fns (stride-0x28 + [holder+0x18] + fire-slot call)\n")
    lines.append("| fn | score | stride insns | holder+0x18 loads | fire sites |")
    lines.append("|----|------:|-------------:|------------------:|-----------:|")
    for r in results:
        if r["iterator_pattern"]:
            lines.append(f"| `0x{r['fn_va']:x}` | {r['score']} | "
                         f"{len(r['stride_28_insns'])} | "
                         f"{len(r['holder_cb_loads'])} | "
                         f"{len(r['fire_sites'])} |")

    lines.append("\n## 5. Candidate fire trampolines ranked (top 20 by score)\n")
    lines.append("| rank | fn | score | iter | fires | strs | vtbl | slots | enum |")
    lines.append("|-----:|----|------:|------|------:|-----:|-----:|------:|-----:|")
    for i, r in enumerate(results[:20], 1):
        lines.append(f"| {i} | `0x{r['fn_va']:x}` | {r['score']} | "
                     f"{'Y' if r['iterator_pattern'] else '-'} | "
                     f"{len(r['fire_sites'])} | {len(r['event_strings'])} | "
                     f"{len(r['vtable_refs'])} | {len(r['slot_calls'])} | "
                     f"{len(r['action_enum_imms'])} |")

    lines.append("\n## 6. Callers of top candidates (direct E8 + .rdata qword + .text LEA)\n")
    for r in top:
        callers = r.get("direct_callers", [])
        rdata_refs = r.get("rdata_qword_refs", [])
        lea_refs = r.get("text_lea_refs", [])
        lines.append(f"\n### fn `0x{r['fn_va']:x}` (score {r['score']}, "
                     f"iter={'Y' if r['iterator_pattern'] else '-'})\n")
        if callers:
            lines.append(f"Direct E8 callers ({len(callers)}):")
            for c in callers[:20]:
                lines.append(f"- `0x{c['va']:x}` ({c['section']})")
            if len(callers) > 20:
                lines.append(f"- *(+{len(callers)-20} more)*")
        else:
            lines.append("- Direct E8 callers: *(none)*")
        if rdata_refs is not None and r.get("iterator_pattern"):
            lines.append(f"\n.rdata qword refs ({len(rdata_refs)}):")
            for rr in rdata_refs[:10]:
                lines.append(f"- `0x{rr['va']:x}` ({rr['section']})")
        if lea_refs is not None and r.get("iterator_pattern"):
            lines.append(f"\n.text LEA refs ({len(lea_refs)}):")
            for lr in lea_refs[:10]:
                lines.append(f"- `0x{lr['va']:x}` ({lr['section']})")

    lines.append("\n## 7. Full chain: kernel-raise -> trampoline -> fire -> [holder+0x18]\n")
    if best_fire_trampoline and best_fire_trampoline is not best:
        bft = best_fire_trampoline
        lines.append(f"**Best fire-trampoline candidate (iterator-pattern, non-Lobby): "
                     f"`0x{bft['fn_va']:x}`** (score {bft['score']})\n")
        lines.append(f"- Fire-call sites: {[hex(x) for x in bft['fire_sites']]}")
        lines.append(f"- Stride-0x28 LEAs: {[hex(x) for x in bft['stride_28_insns']]}")
        lines.append(f"- Holder+0x18 loads: {[hex(x) for x in bft['holder_cb_loads']]}")
        lines.append(f"- Direct E8 callers: {len(bft.get('direct_callers', []))}")
        for c in bft.get('direct_callers', [])[:10]:
            lines.append(f"  - `0x{c['va']:x}` ({c['section']})")
        lines.append("")
    if best:
        lines.append(f"**Highest-confidence trampoline: `0x{best['fn_va']:x}`** "
                     f"(score {best['score']}, iterator pattern: "
                     f"{'yes' if best['iterator_pattern'] else 'no'})\n")
        lines.append(f"- Fire-call sites inside fn: {len(best['fire_sites'])}")
        if best['fire_sites']:
            for v in best['fire_sites'][:6]:
                lines.append(f"  - `0x{v:x}`: `call qword ptr [reg+0xa0]`")
        lines.append(f"- Stride-0x28 holder-advance LEAs: {len(best['stride_28_insns'])}")
        if best['stride_28_insns']:
            for v in best['stride_28_insns'][:6]:
                lines.append(f"  - `0x{v:x}`: `lea reg, [rax + rax*4]` (* 8 = 0x28)")
        lines.append(f"- `[holder+0x18]` user-callback loads: {len(best['holder_cb_loads'])}")
        if best['holder_cb_loads']:
            for v in best['holder_cb_loads'][:6]:
                lines.append(f"  - `0x{v:x}`")
        lines.append(f"- Event-string references: {len(best['event_strings'])}")
        for ev in best['event_strings'][:6]:
            lines.append(f"  - `0x{ev['va']:x}` -> `{ev['text']}` "
                         f"(keyword `{ev['keyword']}`)")
        lines.append(f"- AntiCheat vtable xrefs: {len(best['vtable_refs'])}")
        for v in best['vtable_refs'][:6]:
            lines.append(f"  - `0x{v['va']:x}` -> `0x{v['target']:x}` "
                         f"({v['which']})")
        lines.append(f"- AntiCheat notify-slot indirect calls: {len(best['slot_calls'])}")
        for sc in best['slot_calls'][:6]:
            lines.append(f"  - `0x{sc['va']:x}` -> slot 0x{sc['disp']:x} "
                         f"({sc['label']})")

        lines.append("\n### Chain narrative\n")
        lines.append(
            "```\n"
            "AntiCheat kernel-side evaluation decides `ActionRequired` on a client\n"
            "        |\n"
            f"        v (E8 rel32 call, see direct_callers)\n"
            f"Trampoline  0x{best['fn_va']:x}\n"
            "   | loads Subject* for the AntiCheat notify-event, iterates\n"
            "   | holder list at stride 0x28, loading holder->user_callback at\n"
            "   | +0x18, calling the fire method via vtable slot 0xa0:\n"
            f"        v\n"
            f"Fire method 0x{FIRE_METHOD_VA:x}  (subject vtable slot 0xa0)\n"
            "   | builds CallbackInfo, calls holder->user_callback(client_data,\n"
            "   | &CallbackInfo) exactly once per holder\n"
            "        v\n"
            "user ClientActionRequired / PeerActionRequired / ClientIntegrityViolated\n"
            "callback registered via AddNotify*\n"
            "```"
        )
    else:
        lines.append("*(no candidate reached event-string + iterator confidence)*")

    OUTPUT_MD.write_text("\n".join(lines))
    print(f"[+] wrote {OUTPUT_MD}")

    print("[+] totals:", totals)
    if best:
        print(f"[+] highest confidence: 0x{best['fn_va']:x} (score {best['score']})")


if __name__ == "__main__":
    main()
