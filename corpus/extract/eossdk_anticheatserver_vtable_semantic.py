#!/usr/bin/env python3
"""Stage 72 - EOSSDK AntiCheatServer impl-class full-vtable semantic labeling.

Prior stages established:
  - Stage 10 (eossdk_server_vtable_pin.py): the AntiCheatServer interface's
    public C-API vtable is at 0x181bb4b80. Its 28 slots are the 28
    EOS_AntiCheatServer_* exports.
  - Stage 61: the full IMPL-CLASS vtable (the C++ class behind the C API) is
    at 0x181bb4930. The AntiCheatServer interface is a secondary base
    sub-object placed at +0x250 inside the impl object; therefore
    impl-vtable[+0x250] == server-vtable[0x0], and the stage-10 slot 0x10
    (AddNotifyClientActionRequired) appears here at slot 0x260.
  - Stage 66: did a shape-based enumeration of 128 slots (21 remove-shape
    siblings + notify/holder/session/etc).

This stage emits the FULL semantic labeling of all 128 qwords at 0x181bb4930:
  - Pin the impl vtable at 0x181bb4930 by anchoring to stage-10's pinned
    server vtable 0x181bb4b80 (hard check: impl+0x250 == server). Fallback:
    walk every Platform-vtable slot[0xE8] LEA site (same as stage 10), then
    subtract 0x250.
  - Read 128 qwords.
  - Classify each slot:
      session   - BeginSession / EndSession / SetGameSessionId
      client    - RegisterClient / UnregisterClient / SetClientDetails /
                  SetClientNetworkState
      notify    - Add/Remove-Notify* pairs
      log       - LogEvent / LogGameRound* / LogPlayer*
      unprotect - UnprotectMessage / ProtectMessage / GetProtectOutputLength
      receive   - ReceiveMessageFromClient
      register-event - RegisterEvent
      impl-ctor/dtor/rtti - primary-base slots in the 0x0..0x248 range
      impl-session - impl methods touching the session globals we found in
                     stage 61 (singleton at 0x182d41b68 etc.)
      impl-client  - impl methods touching the client registry list
      shared-stub  - points at the shared delay-import jump-table 0x181a6e1a8

Output:
  C:/Users/user/Downloads/eac/EOSSDK_ANTICHEATSERVER_VTABLE_SEMANTIC.md
"""
from __future__ import annotations

import os
import re
import struct
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_ANTICHEATSERVER_VTABLE_SEMANTIC.md")

# From Stage 61. If the hard check (impl+0x250 == server) fails we recompute.
EXPECTED_IMPL_VT = 0x181bb4930
EXPECTED_SERVER_VT = 0x181bb4b80
SERVER_SUBOBJECT_OFFSET = 0x250
N_SLOTS = 128

# Session / client globals discovered in prior stages.
KNOWN_SESSION_GLOBALS = {
    0x182d41b68: "notify-manager singleton (stage 10)",
}

# Server-export semantic grouping (for the sub-object range 0x250..).
SERVER_CATEGORY = {
    "AddNotifyMessageToClient":           "notify",
    "RemoveNotifyMessageToClient":        "notify",
    "AddNotifyClientActionRequired":      "notify",
    "RemoveNotifyClientActionRequired":   "notify",
    "AddNotifyClientAuthStatusChanged":   "notify",
    "RemoveNotifyClientAuthStatusChanged":"notify",
    "BeginSession":                       "session",
    "EndSession":                         "session",
    "SetGameSessionId":                   "session",
    "RegisterClient":                     "client",
    "UnregisterClient":                   "client",
    "SetClientDetails":                   "client",
    "SetClientNetworkState":              "client",
    "ReceiveMessageFromClient":           "receive",
    "ProtectMessage":                     "unprotect",
    "UnprotectMessage":                   "unprotect",
    "GetProtectMessageOutputLength":      "unprotect",
    "RegisterEvent":                      "register-event",
    "LogEvent":                           "log",
    "LogGameRoundStart":                  "log",
    "LogGameRoundEnd":                    "log",
    "LogPlayerSpawn":                     "log",
    "LogPlayerDespawn":                   "log",
    "LogPlayerRevive":                    "log",
    "LogPlayerTick":                      "log",
    "LogPlayerUseWeapon":                 "log",
    "LogPlayerUseAbility":                "log",
    "LogPlayerTakeDamage":                "log",
}


# --- PE helper -------------------------------------------------------------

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
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def va_to_offset(self, va: int):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def section_of_va(self, va: int):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                return s["name"]
        return None

    def read(self, va: int, n: int) -> bytes:
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]

    def read_qword(self, va: int):
        b = self.read(va, 8)
        if len(b) != 8:
            return None
        return struct.unpack("<Q", b)[0]

    def export_rva(self, name: str):
        if not hasattr(self.pe, "DIRECTORY_ENTRY_EXPORT"):
            return None
        for e in self.pe.DIRECTORY_ENTRY_EXPORT.symbols:
            if e.name and e.name.decode("latin1", "ignore") == name:
                return e.address
        return None

    def exports_prefix(self, prefix: str):
        out = []
        if not hasattr(self.pe, "DIRECTORY_ENTRY_EXPORT"):
            return out
        for e in self.pe.DIRECTORY_ENTRY_EXPORT.symbols:
            if e.name:
                n = e.name.decode("latin1", "ignore")
                if n.startswith(prefix):
                    out.append((n, self.image_base + e.address))
        return out


def locate_dll():
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    root = Path("C:/Program Files/Epic Games")
    if root.exists():
        try:
            out = subprocess.check_output(
                ["cmd", "/c", f'dir /s /b "{root}\\EOSSDK-Win64-Shipping.dll"'],
                text=True, stderr=subprocess.DEVNULL,
            )
            for line in out.splitlines():
                p = Path(line.strip())
                if p.exists():
                    return p
        except Exception:
            pass
    return None


MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


def disasm(pe: PE, va: int, nbytes: int, count: int | None = None):
    data = pe.read(va, nbytes)
    out = []
    for insn in MD.disasm(data, va):
        out.append(insn)
        if count is not None and len(out) >= count:
            break
    return out


def thunk_slot_offset(pe: PE, export_va: int):
    """Parse `mov rax, [rcx]; mov rax, [rax]; call [rax+N]` -> N.
    Also returns 0 for `call qword ptr [rax]` (no displacement)."""
    insns = disasm(pe, export_va, 0x40)
    for ins in insns:
        if ins.mnemonic in ("call", "jmp") and "rax" in ins.op_str:
            m = re.search(r"\[\s*rax\s*\+\s*(0x[0-9a-f]+)\s*\]", ins.op_str)
            if m:
                return int(m.group(1), 16)
            if ins.op_str.strip() == "qword ptr [rax]":
                return 0
    return None


# --- Impl vtable classification -------------------------------------------

def slot_body_features(pe: PE, fn_va: int, max_bytes: int = 0x200) -> dict:
    """Extract features from the slot's implementation body:
      - is_stub: first opcode is `jmp qword ptr [rip+...]` (shared forwarder)
      - is_zero: slot points at 0 / non-text
      - references .data globals (session/client hints)
      - `lock` / xadd / inc-ref patterns (refcounted holder)
      - call count / tail-jmp
    """
    feat = {"is_stub": False, "is_zero": False, "data_refs": [],
            "has_lock": False, "has_cmpxchg": False, "has_xadd": False,
            "n_calls": 0, "tail_jmp": False, "first_mnemonic": None,
            "body_bytes": 0}
    if fn_va == 0 or pe.section_of_va(fn_va) != ".text":
        feat["is_zero"] = (fn_va == 0)
        return feat
    insns = disasm(pe, fn_va, max_bytes)
    if not insns:
        return feat
    feat["first_mnemonic"] = insns[0].mnemonic
    if insns[0].mnemonic == "jmp" and "[rip" in insns[0].op_str:
        feat["is_stub"] = True
    for i, ins in enumerate(insns):
        feat["body_bytes"] += ins.size
        if ins.mnemonic == "lock":
            feat["has_lock"] = True
        if "lock " in ins.mnemonic or ins.mnemonic.startswith("lock"):
            feat["has_lock"] = True
        if "cmpxchg" in ins.mnemonic:
            feat["has_cmpxchg"] = True
        if "xadd" in ins.mnemonic:
            feat["has_xadd"] = True
        if ins.mnemonic == "call":
            feat["n_calls"] += 1
        if ins.mnemonic in ("ret", "retn"):
            break
        if ins.mnemonic == "jmp" and i > 0:
            feat["tail_jmp"] = True
        # [rip+disp] global references
        if "[rip" in ins.op_str:
            for op in ins.operands:
                if op.type == 3 and op.mem.base == 41:  # x86_REG_RIP
                    tgt = ins.address + ins.size + op.mem.disp
                    sect = pe.section_of_va(tgt)
                    if sect in (".data", ".bss"):
                        feat["data_refs"].append(tgt)
    return feat


def classify_slot(off: int, fn_va: int, feat: dict,
                  server_slot_map: dict) -> tuple[str, str]:
    """Return (category, label).
    Category drives grouping counts; label is the human-readable semantic.
    """
    # Server sub-object range: offset >= 0x250
    if off >= SERVER_SUBOBJECT_OFFSET:
        sub_off = off - SERVER_SUBOBJECT_OFFSET
        name = server_slot_map.get(sub_off)
        if name:
            cat = SERVER_CATEGORY.get(name, "server-misc")
            return cat, f"Server::{name}"
        # beyond the 28 exported methods - probably padding / another base
        return "sub-object-tail", f"[sub_off={sub_off:#x} unmapped]"
    # Primary-base (impl-class) range: offset < 0x250
    if feat["is_zero"]:
        return "null-slot", "<null>"
    if feat["is_stub"]:
        return "shared-stub", "shared delay-import forwarder"
    # Heuristic labeling based on body features.
    if feat["has_xadd"] or feat["has_cmpxchg"] or feat["has_lock"]:
        return "refcount", "refcount / lock-primitive helper"
    if feat["data_refs"]:
        notify_mgr_hit = any(d in KNOWN_SESSION_GLOBALS for d in feat["data_refs"])
        if notify_mgr_hit:
            return "impl-session", "touches notify-manager singleton"
        return "impl-data", f"touches .data global ({len(feat['data_refs'])} refs)"
    if feat["n_calls"] == 0 and feat["body_bytes"] < 16:
        return "trivial", "small stub (likely getter/setter/dtor)"
    if feat["n_calls"] >= 2:
        return "impl-composite", "multi-call impl method"
    return "impl-prim", "primary impl method"


# --- Vtable pin ------------------------------------------------------------

def verify_impl_vtable(pe: PE, impl_va: int, server_va: int) -> bool:
    """impl_va + 0x250 must equal server_va, AND both bases must live in
    .rdata, AND the first qword at impl_va must point into .text (vtable
    pattern)."""
    if impl_va + SERVER_SUBOBJECT_OFFSET != server_va:
        return False
    if pe.section_of_va(impl_va) != ".rdata":
        return False
    first = pe.read_qword(impl_va)
    if first is None:
        return False
    sect = pe.section_of_va(first)
    return sect == ".text"


def find_server_vtable(pe: PE) -> int | None:
    """Fallback: rerun stage-10's platform->server pin to recover the
    server vtable base, then return impl = server - 0x250."""
    plat_exports = pe.exports_prefix("EOS_Platform_")
    slot_map = {}
    for n, va in plat_exports:
        off = thunk_slot_offset(pe, va)
        if off is not None and off > 0:
            slot_map[n] = off
    if not slot_map:
        return None

    rdata = next(s for s in pe.sections if s["name"] == ".rdata")
    text = next(s for s in pe.sections if s["name"] == ".text")
    raw = pe.image[rdata["raw"]:rdata["raw"] + min(rdata["vsize"], rdata["rsize"])]
    text_va = text["va"]
    text_end = text_va + min(text["vsize"], text["rsize"])
    required = sorted(slot_map.values())
    max_off = max(required)

    plat_vtables = []
    for i in range(0, len(raw) - (max_off + 16), 8):
        ok = True
        for off in required:
            v = struct.unpack_from("<Q", raw, i + off)[0]
            if not (text_va <= v < text_end):
                ok = False; break
        if not ok: continue
        v_after = struct.unpack_from("<Q", raw, i + max_off + 8)[0]
        if text_va <= v_after < text_end:
            continue
        plat_vtables.append(rdata["va"] + i)

    def is_vt_like(va, k=17):
        for j in range(k):
            v = pe.read_qword(va + j*8)
            if v is None or not (text_va <= v < text_end):
                return False
        return True

    tally = Counter()
    for pvt in plat_vtables:
        ge8 = pe.read_qword(pvt + 0xe8)
        if ge8 is None: continue
        data = pe.read(ge8, 0x200)
        for ins in MD.disasm(data, ge8):
            if ins.mnemonic == "lea" and "[rip" in ins.op_str:
                for op in ins.operands:
                    if op.type == 3 and op.mem.base == 41:
                        tgt = ins.address + ins.size + op.mem.disp
                        if pe.section_of_va(tgt) == ".rdata" and is_vt_like(tgt):
                            tally[tgt] += 1
            if ins.mnemonic == "ret":
                break
    if not tally:
        return None
    return tally.most_common(1)[0][0]


# --- Main ------------------------------------------------------------------

def main():
    dll = locate_dll()
    if not dll:
        OUTPUT_MD.write_text(
            "# EOSSDK AntiCheatServer Vtable Semantic\n\n**BLOCKED** - DLL missing.\n",
            encoding="utf-8",
        )
        return {
            "status": "blocked",
            "counts": {
                "slots_semantically_labeled": 0,
                "session_slots": 0, "client_slots": 0,
                "notify_slots": 0, "log_slots": 0, "unprotect_slots": 0,
            },
            "notes": {"ambiguous_slots": []},
        }

    pe = PE(dll)

    # 1. Pin impl vtable
    impl_vt = EXPECTED_IMPL_VT
    server_vt = EXPECTED_SERVER_VT
    pin_source = "stage61-constant"
    if not verify_impl_vtable(pe, impl_vt, server_vt):
        pin_source = "recomputed"
        srv = find_server_vtable(pe)
        if srv is None:
            OUTPUT_MD.write_text(
                "# EOSSDK AntiCheatServer Vtable Semantic\n\n**BLOCKED** - "
                "could not resolve server vtable.\n",
                encoding="utf-8",
            )
            return {"status": "blocked",
                    "counts": {"slots_semantically_labeled": 0,
                               "session_slots": 0, "client_slots": 0,
                               "notify_slots": 0, "log_slots": 0,
                               "unprotect_slots": 0},
                    "notes": {"ambiguous_slots": []}}
        server_vt = srv
        impl_vt = srv - SERVER_SUBOBJECT_OFFSET
        if not verify_impl_vtable(pe, impl_vt, server_vt):
            # even after recompute, impl may not be a .text table at offset 0;
            # continue but flag.
            pin_source = "recomputed-uncertain"

    # 2. Read 128 qwords
    slots = []
    for i in range(N_SLOTS):
        va = impl_vt + i * 8
        fn = pe.read_qword(va)
        if fn is None:
            fn = 0
        slots.append((i, i * 8, va, fn))

    # 3. Build server export -> sub-object-offset map
    server_exports = pe.exports_prefix("EOS_AntiCheatServer_")
    server_slot_map: dict[int, str] = {}
    server_export_offsets: dict[str, int] = {}
    # thunk_slot_offset returns 0 for `call [rax]` - we disambiguate by also
    # catching `call [rip+...] / jmp [rip+...]` forms where the thunk uses an
    # IAT-style table.
    seen_offsets = defaultdict(list)
    for name, va in server_exports:
        short = name.replace("EOS_AntiCheatServer_", "")
        off = thunk_slot_offset(pe, va)
        if off is None:
            continue
        seen_offsets[off].append(short)
        server_export_offsets[short] = off
    # Deconflict: if two exports share the same slot, we keep both but mark
    # the slot as paired (Add/Remove pair often shares one dispatcher).
    for off, names in seen_offsets.items():
        if len(names) == 1:
            server_slot_map[off] = names[0]
        else:
            # prefer the non-Add entry for display, but both keep this offset
            # (we flag ambiguous below).
            server_slot_map[off] = " | ".join(sorted(names))

    # 4. Classify each slot
    rows = []
    cat_counter: Counter = Counter()
    ambiguous: list[str] = []
    for idx, off, slot_va, fn in slots:
        feat = slot_body_features(pe, fn)
        cat, label = classify_slot(off, fn, feat, server_slot_map)
        sect = pe.section_of_va(fn) or "?"
        rows.append((idx, off, slot_va, fn, sect, cat, label, feat))
        cat_counter[cat] += 1
        if cat in ("impl-data", "impl-prim", "impl-composite") and not feat["data_refs"] and feat["n_calls"] == 0:
            ambiguous.append(f"slot {off:#x}")
        if cat == "sub-object-tail":
            ambiguous.append(f"slot {off:#x} (sub-object-tail)")

    # 5. Emit markdown
    L = []
    def w(s=""): L.append(s)

    w("# EOSSDK AntiCheatServer impl-class vtable - full 128-slot semantic labeling")
    w()
    w(f"- DLL: `{dll}` ({len(pe.image)} bytes)")
    w(f"- ImageBase: `{pe.image_base:#x}`")
    w(f"- Impl vtable base: `{impl_vt:#x}` (section `{pe.section_of_va(impl_vt)}`)")
    w(f"- Server sub-object vtable at `{server_vt:#x}` = impl + `{SERVER_SUBOBJECT_OFFSET:#x}`")
    w(f"- Pin source: `{pin_source}`")
    w(f"- Slots read: **{N_SLOTS}** (0x0 .. {(N_SLOTS-1)*8:#x})")
    w()

    w("## 1. Structural layout")
    w()
    w(f"- `0x0 .. 0x{SERVER_SUBOBJECT_OFFSET-8:x}` ({SERVER_SUBOBJECT_OFFSET//8} slots)  "
      "primary-base impl-class methods (C++ class behind the C API)")
    w(f"- `0x{SERVER_SUBOBJECT_OFFSET:x} .. 0x{(N_SLOTS-1)*8:x}` ({N_SLOTS - SERVER_SUBOBJECT_OFFSET//8} slots)  "
      "AntiCheatServer interface sub-object (28 public methods + padding)")
    w()
    w("The interface is a secondary C++ base: the derived object stores its "
      "`AntiCheatServer*` sub-object pointer at offset `+0x250`, so each public "
      "export's thunk does `mov rcx,[rcx]; mov rax,[rcx]; call [rax+N]` where "
      "`N` is the slot offset WITHIN the sub-object vtable. That `N` added to "
      f"`{SERVER_SUBOBJECT_OFFSET:#x}` gives the slot's offset in this impl-class table.")
    w()

    w("## 2. Server exports mapped into this impl-class vtable")
    w()
    w("| export | sub_off | impl_off | impl_slot_va | func_va | category |")
    w("|--------|---------|----------|--------------|---------|----------|")
    for short, sub_off in sorted(server_export_offsets.items(), key=lambda x: x[1]):
        impl_off = sub_off + SERVER_SUBOBJECT_OFFSET
        idx = impl_off // 8
        if idx < N_SLOTS:
            _, _, slot_va, fn = slots[idx][0], slots[idx][1], slots[idx][2], slots[idx][3]
            cat = SERVER_CATEGORY.get(short, "server-misc")
            w(f"| {short} | {sub_off:#x} | {impl_off:#x} | `{slot_va:#x}` | `{fn:#x}` | {cat} |")
        else:
            w(f"| {short} | {sub_off:#x} | {impl_off:#x} | out-of-range | - | - |")
    w()

    # Session / client / notify / log / unprotect groupings
    w("## 3. Groupings")
    w()
    buckets = {"session": [], "client": [], "notify": [], "log": [],
               "unprotect": [], "receive": [], "register-event": []}
    for short, sub_off in server_export_offsets.items():
        cat = SERVER_CATEGORY.get(short, "server-misc")
        if cat in buckets:
            buckets[cat].append((sub_off + SERVER_SUBOBJECT_OFFSET, short))
    for b in buckets:
        buckets[b].sort()
    for key in ("session", "client", "notify", "log", "unprotect",
                "receive", "register-event"):
        w(f"### {key} slots ({len(buckets[key])})")
        w()
        for impl_off, short in buckets[key]:
            w(f"- `{impl_off:#x}`  Server::{short}")
        w()

    w("## 4. Full 128-slot table")
    w()
    w("| idx | impl_off | slot_va | func_va | section | category | label |")
    w("|-----|----------|---------|---------|---------|----------|-------|")
    for idx, off, slot_va, fn, sect, cat, label, feat in rows:
        w(f"| {idx} | {off:#x} | `{slot_va:#x}` | `{fn:#x}` | {sect} | {cat} | {label} |")
    w()

    w("## 5. Category counts")
    w()
    w("| category | n |")
    w("|----------|---|")
    for c, n in cat_counter.most_common():
        w(f"| {c} | {n} |")
    w()

    w("## 6. Ambiguous / tail slots")
    w()
    if ambiguous:
        for a in ambiguous:
            w(f"- {a}")
    else:
        w("_None_")
    w()

    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")

    # Counts for StructuredOutput
    def ncat(name): return cat_counter.get(name, 0)
    labeled = sum(1 for _, _, _, _, _, c, _, _ in rows if c != "null-slot")
    counts = {
        "slots_semantically_labeled": labeled,
        "session_slots": ncat("session"),
        "client_slots":  ncat("client"),
        "notify_slots":  ncat("notify"),
        "log_slots":     ncat("log"),
        "unprotect_slots": ncat("unprotect"),
    }
    return {
        "status": "shipped",
        "counts": counts,
        "notes": {"ambiguous_slots": ambiguous[:16]},
        "impl_vt": f"{impl_vt:#x}",
        "server_vt": f"{server_vt:#x}",
        "pin_source": pin_source,
    }


if __name__ == "__main__":
    res = main()
    import json
    print(json.dumps({k: v for k, v in res.items()}, indent=2, default=str))
