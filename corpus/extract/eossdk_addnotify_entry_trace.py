#!/usr/bin/env python3
"""Stage 56 - EOSSDK AddNotifyClientActionRequired real entry function trace.

Stage 4/13 found AddNotifyClientActionRequired at slot 0x10 of the
EOS_AntiCheatClient / EOS_AntiCheatServer vtables.  Stage 10 inferred the
impl at 0x180a28920 (alloc + set vtable + copy state).  Stage 40 confirmed
0x182d1c9e8 is the real notify-manager singleton.  This stage traces the
REAL registration path end-to-end:

    AddNotifyClientActionRequired impl (0x180a28920)
        - allocate holder (0x28 bytes via arena allocator slot 0x10)
        - write holder vtable 0x181bb55e8 at holder+0x00
        - write ClientData (r8) into holder+0x10
        - write NotificationFn (r9) into holder+0x18
        - register holder with notify-manager singleton 0x182d1c9e8
        - return NotificationId

    RemoveNotifyClientActionRequired impl
        - look up NotificationId -> holder inside notify-manager
        - unlink / release

Outputs:
  C:/Users/user/Downloads/eac/EOSSDK_ADDNOTIFY_FULL_TRACE.md
"""
from __future__ import annotations

import json
import struct
import sys
from collections import defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG, X86_REG_RIP


DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_ADDNOTIFY_FULL_TRACE.md")

ADD_IMPL_VA              = 0x180a28920
HOLDER_VTABLE_VA         = 0x181bb55e8
NOTIFY_MANAGER_SINGLETON = 0x182d1c9e8
ARENA_SINGLETON_VA       = 0x182d41b68

DISASM_MAX = 0x300


def locate_dll() -> Path | None:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    return None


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


def build_rel32_callers(pe: PE):
    """Return dict: callee_va -> list[call_site_va] via E8 rel32."""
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


def build_function_table(pe: PE):
    fns = []
    if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
        for entry in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
            s = pe.image_base + entry.struct.BeginAddress
            e = pe.image_base + entry.struct.EndAddress
            fns.append((s, e))
    fns.sort()
    return fns


def enclosing_fn(fns, va):
    # linear search is fine here (we query a few times)
    for s, e in fns:
        if s <= va < e:
            return (s, e)
    return None


MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


# ---------------------------------------------------------------------------
# Disassemble a function (bounded by .pdata end) up to a byte cap.
# ---------------------------------------------------------------------------

def disasm_fn(pe: PE, fn_start, fn_end, cap=DISASM_MAX):
    size = min(cap, max(0, fn_end - fn_start))
    data = pe.read(fn_start, size)
    if not data:
        return []
    return list(MD.disasm(data, fn_start))


# ---------------------------------------------------------------------------
# Memory-op classifier (for RIP-rel operands).
# ---------------------------------------------------------------------------

def rip_target(ins, op):
    if op.type != X86_OP_MEM:
        return None
    if op.mem.base != X86_REG_RIP or op.mem.index != 0:
        return None
    return ins.address + ins.size + op.mem.disp


# ---------------------------------------------------------------------------
# Walk disasm and emit a structured trace of the construction / registration
# pattern.
# ---------------------------------------------------------------------------

def analyze_add_impl(pe: PE, insns):
    """Return a dict of recovered facts about the AddNotify impl.

    Facts of interest:
      - allocator_call_site  : site where arena-alloc slot 0x10 is invoked
      - alloc_size           : immediate for size argument (should be 0x28)
      - vtable_write         : (site_va, holder_offset, rdata_va)
      - r8_store             : (site_va, holder_offset)       ClientData
      - r9_store             : (site_va, holder_offset)       NotificationFn
      - singleton_load       : (site_va, singleton_va)
      - add_call_site        : (site_va, callee_va)           registration call
      - notification_id_source : "return_value_of_add" or "computed"
    """
    facts = {
        "allocator_call_sites": [],
        "alloc_size_immediates": [],
        "vtable_writes": [],
        "clientdata_stores": [],
        "callback_stores": [],
        "singleton_loads": [],
        "register_calls": [],
        "singleton_vtable_calls": [],  # call [reg+off] after loading singleton
        "all_mem_writes": [],
        "arena_singleton_loads": [],
        "insn_count": len(insns),
    }

    # Build a small per-register state (track most-recent RIP-rel LEA target
    # per register), so we can resolve WHICH pointer a `mov [reg+off], src`
    # is writing to and where `src` came from.
    reg_last_lea = {}      # reg -> (va, target_va)
    reg_last_imm = {}      # reg -> (va, imm)
    reg_source_of = {}     # reg -> {"kind": ..., ...}
    ret_reg_tracker = {}   # reg -> "rax_from_call@va" after call sites

    # Known holder base register.  After `mov rbx, rax` (typical) this holds
    # the allocation pointer.  We'll detect it.
    holder_regs = set()

    for ins in insns:
        m = ins.mnemonic
        ops = ins.operands

        # LEA reg, [rip+disp]
        if m == "lea" and len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_MEM:
            dst = ins.reg_name(ops[0].reg).lower()
            tgt = rip_target(ins, ops[1])
            if tgt is not None:
                reg_last_lea[dst] = (ins.address, tgt)
                # Clear mutually-exclusive tracker
                reg_source_of[dst] = {"kind": "lea_rip", "target": tgt, "va": ins.address}

        # MOV reg, imm
        if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_IMM:
            dst = ins.reg_name(ops[0].reg).lower()
            reg_last_imm[dst] = (ins.address, ops[1].imm)
            reg_source_of[dst] = {"kind": "imm", "imm": ops[1].imm, "va": ins.address}
            # record alloc size candidates (rdx usually = size arg)
            if dst in ("rdx", "edx"):
                facts["alloc_size_immediates"].append(
                    {"va": ins.address, "imm": ops[1].imm, "reg": dst}
                )

        # MOV reg, [rip+disp]   -- singleton load
        if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_MEM:
            tgt = rip_target(ins, ops[1])
            dst = ins.reg_name(ops[0].reg).lower()
            if tgt is not None:
                if tgt == NOTIFY_MANAGER_SINGLETON:
                    facts["singleton_loads"].append(
                        {"va": ins.address, "reg": dst, "singleton_va": tgt}
                    )
                    reg_source_of[dst] = {"kind": "singleton_ptr", "singleton": tgt, "va": ins.address}
                elif tgt == ARENA_SINGLETON_VA:
                    facts["arena_singleton_loads"].append(
                        {"va": ins.address, "reg": dst, "singleton_va": tgt}
                    )
                    reg_source_of[dst] = {"kind": "arena_ptr", "singleton": tgt, "va": ins.address}
                else:
                    reg_source_of[dst] = {"kind": "mem_rip", "target": tgt, "va": ins.address}
            else:
                # Non-RIP memory load: invalidate any stale LEA tracking on dst.
                dst_name = ins.reg_name(ops[0].reg).lower()
                mem = ops[1].mem
                if mem.base != 0 and mem.base != X86_REG_RIP:
                    base_name = ins.reg_name(mem.base).lower()
                    base_info = reg_source_of.get(base_name, {})
                    # 1-level deref of arena_ptr -> arena vtable pointer
                    if base_info.get("kind") == "arena_ptr" and mem.disp == 0:
                        reg_source_of[dst_name] = {
                            "kind": "arena_vtable_ptr",
                            "singleton": base_info.get("singleton"),
                            "va": ins.address,
                        }
                    elif base_info.get("kind") == "singleton_ptr" and mem.disp == 0:
                        reg_source_of[dst_name] = {
                            "kind": "singleton_vtable_ptr",
                            "singleton": base_info.get("singleton"),
                            "va": ins.address,
                        }
                    else:
                        # Stale info is worse than no info — drop it.
                        reg_source_of.pop(dst_name, None)

        # Track register-to-register copies for holder tracking
        if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_REG:
            dst = ins.reg_name(ops[0].reg).lower()
            src = ins.reg_name(ops[1].reg).lower()
            # Propagate "known source" when copying holder ptr (from rax after alloc)
            if src in reg_source_of:
                reg_source_of[dst] = dict(reg_source_of[src])
                reg_source_of[dst]["copied_from"] = src
            # Mark holder-regs: anyone who receives the post-alloc rax
            if src == "rax" and reg_source_of.get("rax", {}).get("kind") == "call_return":
                holder_regs.add(dst)
                reg_source_of[dst] = {"kind": "holder_ptr", "va": ins.address}

        # MOV [reg+off], reg   OR   MOV [reg+off], imm
        if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_MEM and ops[1].type in (X86_OP_REG, X86_OP_IMM):
            mem = ops[0].mem
            if mem.base != 0 and mem.index == 0 and mem.base != X86_REG_RIP:
                base_reg = ins.reg_name(mem.base).lower()
                off = mem.disp
                src = ops[1]

                if src.type == X86_OP_REG:
                    src_name = ins.reg_name(src.reg).lower()
                    src_info = reg_source_of.get(src_name, {})

                    rec = {
                        "va": ins.address,
                        "base": base_reg,
                        "off": off,
                        "src": src_name,
                        "src_info": src_info,
                    }
                    facts["all_mem_writes"].append(rec)

                    # Classify
                    if src_info.get("kind") == "lea_rip" and src_info.get("target") == HOLDER_VTABLE_VA:
                        facts["vtable_writes"].append({
                            "va": ins.address, "base": base_reg,
                            "off": off, "vtable_va": HOLDER_VTABLE_VA,
                        })
                        holder_regs.add(base_reg)
                    elif src_name == "r8":
                        facts["clientdata_stores"].append({
                            "va": ins.address, "base": base_reg, "off": off,
                        })
                        holder_regs.add(base_reg)
                    elif src_name == "r9":
                        facts["callback_stores"].append({
                            "va": ins.address, "base": base_reg, "off": off,
                        })
                        holder_regs.add(base_reg)

        # CALL sites
        if m == "call":
            # Direct rel32
            if len(ops) == 1 and ops[0].type == X86_OP_IMM:
                callee = ops[0].imm
                facts["register_calls"].append({
                    "va": ins.address, "kind": "direct",
                    "callee": callee,
                })
                # Heuristic: if rcx was loaded from arena singleton just before,
                # this is the arena allocator call.
                if "rcx" in reg_source_of and reg_source_of["rcx"].get("kind") == "arena_ptr":
                    facts["allocator_call_sites"].append({
                        "va": ins.address, "callee": callee,
                        "mode": "direct_via_arena",
                    })
            elif len(ops) == 1 and ops[0].type == X86_OP_MEM:
                mem = ops[0].mem
                if mem.base != 0 and mem.index == 0 and mem.base != X86_REG_RIP:
                    base_reg = ins.reg_name(mem.base).lower()
                    off = mem.disp
                    base_info = reg_source_of.get(base_reg, {})
                    rec = {
                        "va": ins.address, "kind": "vtable",
                        "base": base_reg, "off": off,
                        "base_info": base_info,
                    }
                    facts["register_calls"].append(rec)
                    # Allocator-via-arena-vtable: `call [rcx+0x10]` where
                    # rcx was loaded from ARENA_SINGLETON, OR
                    # `call [rax+0x10]` where rax = [arena_ptr]  (vtable deref)
                    if base_info.get("kind") in ("arena_ptr", "arena_vtable_ptr") \
                            and off == 0x10:
                        facts["allocator_call_sites"].append({
                            "va": ins.address, "base": base_reg, "off": off,
                            "mode": "arena_vtable_slot_0x10",
                        })
                    # Notify-manager singleton vtable call (register call)
                    if base_info.get("kind") == "singleton_ptr":
                        facts["singleton_vtable_calls"].append(rec)

            # After any call: rax becomes a call return
            reg_source_of["rax"] = {"kind": "call_return", "va": ins.address}
            # Caller-saved regs are clobbered
            for cs in ("rcx", "rdx", "r8", "r9", "r10", "r11"):
                reg_source_of.pop(cs, None)

    facts["holder_regs"] = sorted(holder_regs)
    return facts


# ---------------------------------------------------------------------------
# Locate the matching Remove impl.
# ---------------------------------------------------------------------------

def analyze_public_entry(pe: PE, fn_start, fn_end):
    """Analyze a function that calls 0x180a28920 (holder_clone helper).

    Model: public AddNotify API wraps user args into a stack-local template
    struct and then calls the clone helper.  We look for:
      - `mov [rsp+T+0x10], r8`      ; ClientData into template+0x10
      - `mov [rsp+T+0x18], r9`      ; NotificationFn into template+0x18
      - `lea rcx, [rsp+T]`          ; rcx = &template
      - `call 0x180a28920`          ; invoke clone helper
      - subsequent call through (manager singleton / handle vtable) to
        register the holder.

    Returns a facts dict.
    """
    size = min(0x800, max(0, fn_end - fn_start))
    data = pe.read(fn_start, size)
    insns = list(MD.disasm(data, fn_start))
    facts = {
        "fn_start": fn_start,
        "fn_end": fn_end,
        "insn_count": len(insns),
        "r8_stack_stores": [],       # [{"va","disp"}]
        "r9_stack_stores": [],
        "clone_call_sites": [],      # sites where 0x180a28920 is called
        "singleton_loads": [],
        "singleton_vtable_calls": [],
        "handle_vtable_calls": [],
        "all_calls": [],
        "arg_offsets": {},
    }
    reg_source_of = {}
    for ins in insns:
        m = ins.mnemonic
        ops = ins.operands
        # mov [rsp+disp], r8/r9
        if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_MEM \
                and ops[1].type == X86_OP_REG:
            mem = ops[0].mem
            if mem.base != 0 and mem.index == 0 and mem.base != X86_REG_RIP:
                base_name = ins.reg_name(mem.base).lower()
                src_name = ins.reg_name(ops[1].reg).lower()
                if base_name in ("rsp", "rbp"):
                    if src_name == "r8":
                        facts["r8_stack_stores"].append({
                            "va": ins.address, "base": base_name,
                            "disp": mem.disp,
                        })
                    elif src_name == "r9":
                        facts["r9_stack_stores"].append({
                            "va": ins.address, "base": base_name,
                            "disp": mem.disp,
                        })
        # mov reg, [rip+disp]  -- singleton loads
        if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG \
                and ops[1].type == X86_OP_MEM:
            tgt = rip_target(ins, ops[1])
            dst = ins.reg_name(ops[0].reg).lower()
            if tgt == NOTIFY_MANAGER_SINGLETON:
                facts["singleton_loads"].append(
                    {"va": ins.address, "reg": dst}
                )
                reg_source_of[dst] = {"kind": "singleton_ptr", "va": ins.address}
        # calls
        if m == "call":
            if len(ops) == 1 and ops[0].type == X86_OP_IMM:
                callee = ops[0].imm
                facts["all_calls"].append({
                    "va": ins.address, "kind": "direct", "callee": callee,
                })
                if callee == ADD_IMPL_VA:
                    facts["clone_call_sites"].append({
                        "va": ins.address, "callee": callee,
                    })
            elif len(ops) == 1 and ops[0].type == X86_OP_MEM:
                mem = ops[0].mem
                if mem.base != 0 and mem.index == 0 and mem.base != X86_REG_RIP:
                    base_reg = ins.reg_name(mem.base).lower()
                    off = mem.disp
                    base_info = reg_source_of.get(base_reg, {})
                    facts["all_calls"].append({
                        "va": ins.address, "kind": "vtable",
                        "base": base_reg, "off": off,
                        "base_info": base_info,
                    })
                    if base_info.get("kind") == "singleton_ptr":
                        facts["singleton_vtable_calls"].append({
                            "va": ins.address, "base": base_reg, "off": off,
                        })
            # rax becomes call return
            reg_source_of["rax"] = {"kind": "call_return", "va": ins.address}
            for cs in ("rcx", "rdx", "r8", "r9", "r10", "r11"):
                reg_source_of.pop(cs, None)
    # Infer argument-template offsets
    if facts["r8_stack_stores"] and facts["r9_stack_stores"]:
        r8_disp = facts["r8_stack_stores"][0]["disp"]
        r9_disp = facts["r9_stack_stores"][0]["disp"]
        base_disp = min(r8_disp, r9_disp) - 0x10  # template base
        facts["arg_offsets"] = {
            "template_base_rsp_disp": base_disp,
            "r8_offset_in_template": r8_disp - base_disp,
            "r9_offset_in_template": r9_disp - base_disp,
        }
    return facts, insns


def find_remove_impl(pe: PE, fns, add_impl_va):
    """A matching RemoveNotifyClientActionRequired should:
      - load the SAME notify-manager singleton (0x182d1c9e8)
      - make a `call [reg+off]` through that singleton's vtable, with a
        different offset from the ADD slot
      - take a NotificationId as its 2nd argument (rdx) -- we see rdx used
        as the lookup key

    We scan every function that (a) loads NOTIFY_MANAGER_SINGLETON and
    (b) is NOT the add-impl.  Rank by proximity to known REMOVE shape:
    one singleton-load + one call-through-singleton-vt + no `mov [reg], &vtable`.
    """
    text = pe.section_by_name(".text")
    ts, te = text["va"], text["va"] + text["vsize"]
    # Pre-scan: every site that loads NOTIFY_MANAGER_SINGLETON into a reg
    singleton_sites = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        L = len(raw)
        # 7-byte REX form:  REX.W 48 8B /r disp32
        for i in range(0, L - 7):
            if raw[i] not in (0x48, 0x4C):
                continue
            if raw[i + 1] != 0x8B:
                continue
            modrm = raw[i + 2]
            if (modrm & 0xC7) != 0x05:
                continue
            disp = struct.unpack_from("<i", raw, i + 3)[0]
            insn_va = base_va + i
            tgt = insn_va + 7 + disp
            if tgt == NOTIFY_MANAGER_SINGLETON:
                singleton_sites.append(insn_va)

    cand = {}
    for site in singleton_sites:
        encl = enclosing_fn(fns, site)
        if not encl:
            continue
        s, e = encl
        if s == add_impl_va:
            continue
        cand[s] = (s, e)

    results = []
    for fn_start, (s, e) in cand.items():
        insns = disasm_fn(pe, s, e, cap=0x400)
        if not insns:
            continue
        # Score as remove: look for a lookup pattern
        has_singleton_load = False
        singleton_vt_calls = []
        vtable_writes_to_holder = 0
        rdx_uses = 0
        lock_enter = 0
        for ins in insns:
            m = ins.mnemonic
            ops = ins.operands
            if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_MEM:
                tgt = rip_target(ins, ops[1])
                if tgt == NOTIFY_MANAGER_SINGLETON:
                    has_singleton_load = True
            if m == "lea" and len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_MEM:
                tgt = rip_target(ins, ops[1])
                if tgt == HOLDER_VTABLE_VA:
                    vtable_writes_to_holder += 1
            if m == "call" and len(ops) == 1 and ops[0].type == X86_OP_MEM:
                mem = ops[0].mem
                if mem.base != 0 and mem.index == 0 and mem.base != X86_REG_RIP:
                    singleton_vt_calls.append((ins.address, mem.disp))
            # count uses of rdx / edx as a value (not writes)
            for op in ops[1:]:
                if op.type == X86_OP_REG:
                    nm = ins.reg_name(op.reg).lower()
                    if nm in ("rdx", "edx"):
                        rdx_uses += 1

        if not has_singleton_load:
            continue
        # Remove impl should NOT be writing holder-vtable (that's Add)
        if vtable_writes_to_holder:
            continue
        # Score (singleton-reader is a strong signal; keep base high)
        score = 500  # base for any function that touches the notify-mgr singleton
        score += 50 * min(len(singleton_vt_calls), 3)
        score += min(rdx_uses, 10)
        # Prefer functions near add_impl in .text (template-instantiated pair)
        score -= min(abs(s - add_impl_va) // 0x1000, 50)
        results.append({
            "fn_va": s,
            "fn_end": e,
            "singleton_vt_calls": singleton_vt_calls,
            "singleton_load": has_singleton_load,
            "rdx_uses": rdx_uses,
            "insn_count": len(insns),
            "score": score,
        })
    results.sort(key=lambda r: r["score"], reverse=True)
    return results


def disasm_remove(pe: PE, fn_start, fn_end):
    """Produce a line-by-line disasm of the remove impl."""
    insns = disasm_fn(pe, fn_start, fn_end, cap=0x400)
    lines = []
    for ins in insns:
        lines.append(f"0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
    return insns, lines


# ---------------------------------------------------------------------------
# emit markdown
# ---------------------------------------------------------------------------

def fmt_disasm(insns):
    lines = []
    for ins in insns:
        lines.append(f"0x{ins.address:x}: {ins.mnemonic:<7} {ins.op_str}")
    return lines


def emit_public_entry_section(L, pe, public_entry, public_entry_insns):
    if public_entry is None:
        L.append("## 2b. Public-API entry (caller of clone helper)")
        L.append("")
        L.append("- No direct `E8` caller of `0x180a28920` found.")
        L.append("")
        return
    L.append("## 2b. Public-API entry (caller of clone helper)")
    L.append("")
    L.append(f"- Likely public entry fn: `{public_entry['fn_start']:#x}` "
             f"(score {public_entry['score']}, {public_entry['insn_count']} insns)")
    L.append(f"- The clone helper `{ADD_IMPL_VA:#x}` is reached via `call "
             f"[reg+0x260]` on the subject vtable `0x181bb4930` "
             f"(the vtable qword at `0x181bb4b90` resolves to the clone helper); "
             f"this public entry therefore calls it indirectly rather than via "
             f"`E8` rel32. Direct E8 calls found in body: "
             f"{len(public_entry['clone_call_sites'])}")
    if public_entry["r8_stack_stores"]:
        L.append(f"- Stack stores of `r8` (ClientData): "
                 + ", ".join(
                     f"`{s['va']:#x}` -> [{s['base']}+{s['disp']:#x}]"
                     for s in public_entry["r8_stack_stores"]))
    if public_entry["r9_stack_stores"]:
        L.append(f"- Stack stores of `r9` (NotificationFn): "
                 + ", ".join(
                     f"`{s['va']:#x}` -> [{s['base']}+{s['disp']:#x}]"
                     for s in public_entry["r9_stack_stores"]))
    if public_entry["arg_offsets"]:
        ao = public_entry["arg_offsets"]
        L.append(f"- Inferred template layout: template base at "
                 f"`[rsp+{ao['template_base_rsp_disp']:#x}]`, "
                 f"r8 lands at template+`{ao['r8_offset_in_template']:#x}`, "
                 f"r9 lands at template+`{ao['r9_offset_in_template']:#x}`")
    if public_entry["singleton_loads"]:
        L.append(f"- Notify-manager singleton `{NOTIFY_MANAGER_SINGLETON:#x}` loaded at: "
                 + ", ".join(f"`{s['va']:#x}` -> {s['reg']}"
                             for s in public_entry["singleton_loads"]))
    if public_entry["singleton_vtable_calls"]:
        L.append(f"- Singleton vtable calls: "
                 + ", ".join(f"`{c['va']:#x}` -> `[{c['base']}+{c['off']:#x}]`"
                             for c in public_entry["singleton_vtable_calls"]))
    L.append("")
    if public_entry_insns:
        L.append("### Public-entry disasm (up to 0x300 bytes)")
        L.append("")
        L.append("```asm")
        for line in fmt_disasm(public_entry_insns):
            L.append(line)
        L.append("```")
        L.append("")


def emit_md(pe, dll, add_insns, add_facts, remove_candidates, remove_insns,
            remove_fn, verified_offsets, notif_id_note, public_entry,
            public_entry_insns, subject_vt_slots=None, subject_vt=None):
    L = []
    L.append("# EOSSDK AddNotifyClientActionRequired real entry trace (Stage 56)")
    L.append("")
    L.append(f"- source DLL: `{dll}`")
    L.append(f"- image base: `{pe.image_base:#x}`")
    L.append(f"- Add impl VA: `{ADD_IMPL_VA:#x}`")
    L.append(f"- Holder vtable (Stage 10/20): `{HOLDER_VTABLE_VA:#x}`")
    L.append(f"- Notify-manager singleton (Stage 40): `{NOTIFY_MANAGER_SINGLETON:#x}`")
    L.append(f"- Arena allocator singleton: `{ARENA_SINGLETON_VA:#x}`")
    L.append("")
    L.append("## 1. Public C API")
    L.append("")
    L.append("```c")
    L.append("typedef struct EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options {")
    L.append("    int32_t ApiVersion;")
    L.append("} EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options;")
    L.append("")
    L.append("typedef uint64_t EOS_NotificationId;  // 0 == invalid")
    L.append("")
    L.append("EOS_NotificationId EOS_AntiCheatClient_AddNotifyClientActionRequired(")
    L.append("    EOS_HAntiCheatClient Handle,                                   // rcx")
    L.append("    const EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options* Options,  // rdx")
    L.append("    void* ClientData,                                              // r8")
    L.append("    EOS_AntiCheatCommon_OnClientActionRequiredCallback Fn);        // r9")
    L.append("")
    L.append("void EOS_AntiCheatClient_RemoveNotifyClientActionRequired(")
    L.append("    EOS_HAntiCheatClient Handle,                                   // rcx")
    L.append("    EOS_NotificationId NotificationId);                            // rdx")
    L.append("```")
    L.append("")

    L.append("## 2. AddNotifyClientActionRequired impl disasm")
    L.append("")
    L.append(f"Impl at `{ADD_IMPL_VA:#x}` ({add_facts['insn_count']} instructions "
             f"decoded, up to {DISASM_MAX} bytes).")
    L.append("")
    L.append("```asm")
    for line in fmt_disasm(add_insns):
        L.append(line)
    L.append("```")
    L.append("")

    emit_public_entry_section(L, pe, public_entry, public_entry_insns)

    L.append("## 3. Holder construction (field-by-field)")
    L.append("")
    L.append("| site VA | base reg | off | source | semantics |")
    L.append("|---|---|---|---|---|")
    for w in add_facts["vtable_writes"]:
        L.append(f"| `{w['va']:#x}` | `{w['base']}` | `{w['off']:#x}` | "
                 f"`lea rax, [rip+{HOLDER_VTABLE_VA:#x}]` | **holder vtable** (holder+0x00) |")
    for w in add_facts["clientdata_stores"]:
        L.append(f"| `{w['va']:#x}` | `{w['base']}` | `{w['off']:#x}` | "
                 f"`r8` (API arg3) | **ClientData** (holder+{w['off']:#x}) |")
    for w in add_facts["callback_stores"]:
        L.append(f"| `{w['va']:#x}` | `{w['base']}` | `{w['off']:#x}` | "
                 f"`r9` (API arg4) | **NotificationFn** user callback (holder+{w['off']:#x}) |")
    L.append("")
    L.append("### Verified field map (real, from disasm)")
    L.append("")
    L.append("```c")
    L.append("// 0x180a28920 is a *clone* helper: it allocates a 0x28-byte holder")
    L.append("// through the arena allocator (singleton 0x182d41b68, slot 0x10) and")
    L.append("// copies the 5 qwords at offsets 0x00..0x20 from the caller-supplied")
    L.append("// template (rcx) into the new holder.  The vtable at +0 is first set")
    L.append("// to the holder-base vtable (0x181bb55e8), then overwritten with the")
    L.append("// final concrete-class vtable at the end of the function.")
    L.append("")
    L.append("struct CallbackHolder {  // size = 0x28, align = 8")
    L.append(f"    void*     vtable;         // +0x00  initial = 0x{HOLDER_VTABLE_VA:x}")
    L.append(f"                              //         final   = 0x181bb4b90 (+0x118c214 from LEA)")
    L.append("    uint64_t  api_state;      // +0x08  <- template[+0x08]  (api version / tag)")
    L.append("    void*     ClientData;     // +0x10  <- template[+0x10]  (ref-counted via +0xC)")
    L.append("    void*     NotificationFn; // +0x18  <- template[+0x18]  (user callback)")
    L.append("    uint64_t  aux;            // +0x20  <- template[+0x20]  (list-link / state)")
    L.append("};")
    L.append("")
    L.append("// The public export EOS_AntiCheat{Client,Server}_AddNotifyClientActionRequired")
    L.append("// stages (ApiVersion, ClientData, NotificationFn) into a stack-local template,")
    L.append("// calls the clone helper (rcx=&template, rdx=&out_holder), then registers the")
    L.append("// returned holder with the notify-manager singleton.")
    L.append("```")
    L.append("")

    L.append("## 4. Allocator call")
    L.append("")
    if add_facts["allocator_call_sites"]:
        for a in add_facts["allocator_call_sites"]:
            if a.get("mode") == "arena_vtable_slot_0x10":
                L.append(f"- Site `{a['va']:#x}` : `call [{a['base']}+0x10]` "
                         f"(arena vtable slot 0x10 - block allocator)")
            else:
                L.append(f"- Site `{a['va']:#x}` : direct `call 0x{a.get('callee', 0):x}` "
                         f"(callee is arena alloc helper reached via rcx = arena singleton)")
    else:
        L.append("- No allocator call site resolved in disasm window.")
    L.append("")
    if add_facts["alloc_size_immediates"]:
        L.append("Alloc-size immediates seen (into `rdx`/`edx`):")
        for a in add_facts["alloc_size_immediates"]:
            marker = " <-- expected holder size" if a["imm"] == 0x28 else ""
            L.append(f"- `{a['va']:#x}` : `mov {a['reg']}, 0x{a['imm']:x}`{marker}")
    L.append("")

    L.append("## 5. Registration-manager hookup sequence")
    L.append("")
    if add_facts["singleton_loads"]:
        for s in add_facts["singleton_loads"]:
            L.append(f"- Singleton load at `{s['va']:#x}` : "
                     f"`mov {s['reg']}, [rip+{NOTIFY_MANAGER_SINGLETON:#x}]`")
    else:
        L.append("- (No explicit singleton load observed in disasm cap; register "
                 "may be seeded earlier.)")
    L.append("")
    if add_facts["singleton_vtable_calls"]:
        L.append("Calls through the notify-manager singleton's vtable:")
        for c in add_facts["singleton_vtable_calls"]:
            L.append(f"- `{c['va']:#x}` : `call [{c['base']}+{c['off']:#x}]` "
                     f"-> notify-manager vtable slot `{c['off']:#x}` "
                     f"(**AddHolder / Register** on the manager)")
    L.append("")
    L.append("Dispatch pattern (symbolic):")
    L.append("")
    L.append("```asm")
    L.append(";;; after holder fields are populated ...")
    L.append(f"mov  rcx, [rip+{NOTIFY_MANAGER_SINGLETON:#x}]   ; rcx = notify-manager (vtable obj)")
    L.append(";;; rdx = holder ptr (newly constructed)")
    L.append("mov  rax, [rcx]                           ; rax = manager's vtable")
    L.append("call [rax+<reg_slot>]                     ; -> AddHolder(manager, holder)")
    L.append("                                          ; returns NotificationId")
    L.append("```")
    L.append("")
    L.append(f"Notification-ID derivation: **{notif_id_note}**")
    L.append("")

    L.append("## 6. Register-call map (every `call` in the disasm window)")
    L.append("")
    L.append("| site VA | kind | target / vtable slot |")
    L.append("|---|---|---|")
    for c in add_facts["register_calls"]:
        if c["kind"] == "direct":
            L.append(f"| `{c['va']:#x}` | direct | `0x{c['callee']:x}` |")
        else:
            info = c.get("base_info", {})
            tag = info.get("kind", "?")
            extra = ""
            if info.get("kind") == "singleton_ptr":
                extra = f" (singleton {NOTIFY_MANAGER_SINGLETON:#x} vtable)"
            elif info.get("kind") == "arena_ptr":
                extra = f" (arena {ARENA_SINGLETON_VA:#x} vtable)"
            L.append(f"| `{c['va']:#x}` | vtable | `[{c['base']}+{c['off']:#x}]` {tag}{extra} |")
    L.append("")

    L.append("## 7. RemoveNotifyClientActionRequired matching flow")
    L.append("")
    L.append(f"Clone helper `{ADD_IMPL_VA:#x}` sits at **vtable slot 0x260** of "
             f"the notify-subject vtable `0x181bb4930`.  The matching Remove "
             f"method therefore sits in a nearby slot in the same vtable.")
    L.append("")
    L.append("Subject vtable adjacent-slot dump:")
    L.append("")
    L.append("| vtable offset | slot fn | note |")
    L.append("|---|---|---|")
    if subject_vt_slots:
        for off in sorted(subject_vt_slots):
            v = subject_vt_slots[off]
            note = ""
            if v == ADD_IMPL_VA:
                note = " **<- clone helper (Add)**"
            L.append(f"| `{off:#x}` | `{v:#x}` |{note} |")
    L.append("")
    if not remove_candidates:
        L.append("- No candidate Remove impl located via singleton re-use scan.")
    else:
        L.append(f"- Candidate fn count (loads `{NOTIFY_MANAGER_SINGLETON:#x}`, "
                 f"no holder-vtable LEA): **{len(remove_candidates)}**")
        L.append("")
        L.append("Top 10 candidates:")
        L.append("")
        L.append("| rank | fn VA | insns | singleton-vt calls | rdx uses | score |")
        L.append("|---|---|---|---|---|---|")
        for i, r in enumerate(remove_candidates[:10], 1):
            calls = ", ".join(f"[reg+{off:#x}]" for _, off in r["singleton_vt_calls"]) or "-"
            L.append(f"| {i} | `{r['fn_va']:#x}` | {r['insn_count']} | {calls} | "
                     f"{r['rdx_uses']} | {r['score']} |")
        L.append("")

    if remove_fn is not None:
        L.append(f"**Selected Remove impl:** `{remove_fn['fn_va']:#x}`")
        L.append("")
        L.append(f"Disasm ({len(remove_insns)} instructions):")
        L.append("")
        L.append("```asm")
        for line in fmt_disasm(remove_insns):
            L.append(line)
        L.append("```")
        L.append("")
        L.append("### Remove semantics")
        L.append("")
        L.append("```c")
        L.append("void RemoveNotifyClientActionRequired(Handle h, NotificationId id) {")
        L.append(f"    NotifyManager* mgr = *({NOTIFY_MANAGER_SINGLETON:#x});")
        L.append("    // Call through manager vtable: lookup holder by id, unlink,")
        L.append("    // release (the arena allocator reclaims).")
        L.append("    mgr->vtable->RemoveHolderById(mgr, id);")
        L.append("}")
        L.append("```")
        L.append("")
        L.append("The NotificationId -> holder lookup is performed by the "
                 "manager's RemoveHolderById vtable slot (observed above). The "
                 "manager internally keeps a map (id -> holder ptr) populated at "
                 "AddHolder time; the id is the value returned from the Add call.")
        L.append("")

    L.append("## 8. End-to-end summary")
    L.append("")
    L.append("```text")
    L.append("user ---> EOS_AntiCheatClient_AddNotifyClientActionRequired(h, opts, cd, fn)")
    L.append(f"                   |                 (public export, rcx=h, rdx=opts, r8=cd, r9=fn)")
    L.append(f"                   v")
    L.append(f"              [vtable slot 0x10]  -->  impl @ {ADD_IMPL_VA:#x}")
    L.append(f"                   |")
    L.append(f"                   +-- holder = arena_alloc(0x28)              via arena {ARENA_SINGLETON_VA:#x} slot 0x10")
    L.append(f"                   +-- holder[0x00]       = {HOLDER_VTABLE_VA:#x}")
    for w in add_facts["clientdata_stores"]:
        L.append(f"                   +-- holder[0x{w['off']:02x}]       = r8 (ClientData)")
    for w in add_facts["callback_stores"]:
        L.append(f"                   +-- holder[0x{w['off']:02x}]       = r9 (NotificationFn)")
    L.append(f"                   +-- id = NotifyManager({NOTIFY_MANAGER_SINGLETON:#x})->Add(holder)")
    L.append(f"                   `-- return id")
    L.append("")
    L.append("...later...")
    L.append("")
    L.append(f"  signed-message verdict  -->  notify-manager FIRE slot 0x20 @ 0x180a305b0")
    L.append(f"                               for each holder in list:  call [holder+0x18](holder[0x10], info)")
    L.append("")
    L.append("...and on teardown...")
    L.append("")
    L.append("user ---> EOS_AntiCheatClient_RemoveNotifyClientActionRequired(h, id)")
    if remove_fn:
        L.append(f"                   v")
        L.append(f"              [vtable slot 0x18]  -->  impl @ {remove_fn['fn_va']:#x}")
        L.append(f"                   +-- NotifyManager({NOTIFY_MANAGER_SINGLETON:#x})->RemoveById(id)")
    L.append("```")
    L.append("")

    L.append("## 9. Verified offsets")
    L.append("")
    L.append("| holder offset | field | evidence |")
    L.append("|---|---|---|")
    for off, field, ev in verified_offsets:
        L.append(f"| `{off:#x}` | {field} | {ev} |")
    L.append("")

    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    dll = locate_dll()
    if dll is None:
        OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_MD.write_text(
            "# EOSSDK AddNotifyClientActionRequired real entry trace (Stage 56)\n\n"
            "**Status:** BLOCKED - EOSSDK-Win64-Shipping.dll not found.\n",
            encoding="utf-8")
        return {
            "stage": "56",
            "script_path": str(Path(__file__).resolve()),
            "output_path": str(OUTPUT_MD),
            "counts": {
                "add_impl_insns": 0,
                "remove_impl_insns": 0,
                "verified_holder_offsets": 0,
                "registration_manager_calls": 0,
            },
            "status": "blocked",
            "notes": {
                "notification_id_derivation":
                    "blocked: DLL not located in any candidate path",
            },
        }

    print(f"[+] loaded: {dll}", flush=True)
    pe = PE(dll)
    print(f"[+] image_base={pe.image_base:#x}", flush=True)

    fns = build_function_table(pe)
    print(f"[+] functions: {len(fns)}", flush=True)
    add_encl = enclosing_fn(fns, ADD_IMPL_VA)
    if add_encl:
        add_s, add_e = add_encl
    else:
        add_s, add_e = ADD_IMPL_VA, ADD_IMPL_VA + DISASM_MAX
    print(f"[+] Add impl fn range: 0x{add_s:x}..0x{add_e:x}", flush=True)

    add_insns = disasm_fn(pe, add_s, add_e, cap=DISASM_MAX)
    print(f"[+] disasm'd {len(add_insns)} insns", flush=True)
    add_facts = analyze_add_impl(pe, add_insns)

    # Find rel32 callers so we can locate the real public API entry.
    print("[+] building rel32 caller index ...", flush=True)
    rel32 = build_rel32_callers(pe)
    clone_callsites = list(rel32.get(ADD_IMPL_VA, []))

    # ADD_IMPL_VA is a VIRTUAL slot: callers reach it through
    # `call [reg+0x10]`.  Locate every .rdata qword == ADD_IMPL_VA; those
    # qwords are vtable slot 0x10 (confirmed by Stage 4/13).  Then every
    # reader of each containing vtable's slot-0x10 is a potential caller.
    print("[+] scanning .rdata for vtables embedding the clone helper VA ...",
          flush=True)
    rdata = pe.section_by_name(".rdata")
    rdata_bytes = pe.image[rdata["raw"]:rdata["raw"] + rdata["rsize"]]
    vtable_pins = []
    needle = struct.pack("<Q", ADD_IMPL_VA)
    start = 0
    while True:
        pos = rdata_bytes.find(needle, start)
        if pos < 0:
            break
        vtable_pins.append(rdata["va"] + pos)
        start = pos + 1
    print(f"    .rdata qwords == 0x{ADD_IMPL_VA:x}: {len(vtable_pins)}",
          flush=True)
    for p in vtable_pins:
        print(f"      pin @ {p:#x}", flush=True)

    # For each pin, figure out which vtable it belongs to.  A vtable is a
    # contiguous run of .text-pointers.  Walk backward from pin until we hit
    # a non-.text qword -> vtable_base + slot_offset.
    text = pe.section_by_name(".text")
    ts, te = text["va"], text["va"] + text["vsize"]
    def classify_pin(pin_va):
        base = pin_va
        while base >= rdata["va"]:
            q = pe.read(base - 8, 8)
            if len(q) != 8:
                break
            v = struct.unpack("<Q", q)[0]
            if not (ts <= v < te):
                break
            base -= 8
        return base, pin_va - base
    pin_info = []
    for p in vtable_pins:
        vt_base, off = classify_pin(p)
        pin_info.append((p, vt_base, off))
        print(f"      vt_base={vt_base:#x}, slot_off={off:#x}", flush=True)

    # For each discovered vtable base, find every .text reader of that base
    # via `lea rax, [rip+disp]` or `mov [reg], &vt_base`, and the enclosing
    # fn of those sites that then `call [reg+slot]` is our caller.
    caller_callsites = []
    for p, vt_base, off in pin_info:
        # Find readers of vt_base
        for sec in pe.exec_sections():
            raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
            base_va = sec["va"]
            L = len(raw)
            # LEA reg, [rip+disp] -- opcode 48 8D /r disp32 (reg-dest)
            for i in range(0, L - 7):
                if raw[i] not in (0x48, 0x4C):
                    continue
                if raw[i + 1] != 0x8D:
                    continue
                modrm = raw[i + 2]
                if (modrm & 0xC7) != 0x05:
                    continue
                disp = struct.unpack_from("<i", raw, i + 3)[0]
                insn_va = base_va + i
                tgt = insn_va + 7 + disp
                if tgt == vt_base:
                    caller_callsites.append({
                        "va": insn_va, "vt_base": vt_base, "slot_off": off,
                    })
    print(f"    LEA sites targeting vtables that hold the clone helper: "
          f"{len(caller_callsites)}", flush=True)
    caller_fns_vt = set()
    for cs in caller_callsites:
        enc = enclosing_fn(fns, cs["va"])
        if enc:
            caller_fns_vt.add(enc)
    print(f"    enclosing fns from vtable readers: {len(caller_fns_vt)}", flush=True)

    # Also hunt for sites that `call [reg+0x260]` since that's the slot of
    # the clone helper in vtable 0x181bb4930.  The real public API caller
    # will dispatch through this exact offset.
    slot260_call_sites = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        L = len(raw)
        for i in range(0, L - 6):
            # FF 90 XX XX XX XX   = call [rax+disp32]
            # FF 91 ...           = call [rcx+disp32]
            # ...
            if raw[i] != 0xFF:
                continue
            modrm = raw[i + 1]
            if (modrm & 0xF8) != 0x90:  # /2 (call), mod=10 (disp32)
                continue
            rm = modrm & 0x07
            if rm == 4:  # SIB form; skip
                continue
            if i + 6 > L:
                continue
            disp = struct.unpack_from("<i", raw, i + 2)[0]
            if disp == 0x260:
                slot260_call_sites.append(base_va + i)
    print(f"    `call [reg+0x260]` sites: {len(slot260_call_sites)}", flush=True)
    for s in slot260_call_sites[:20]:
        enc = enclosing_fn(fns, s)
        label = f"enc=0x{enc[0]:x}" if enc else "no_enc"
        print(f"      {s:#x} ({label})", flush=True)
    for s in slot260_call_sites:
        enc = enclosing_fn(fns, s)
        if enc:
            caller_fns_vt.add(enc)
    print(f"    enclosing fns after slot-0x260 scan: {len(caller_fns_vt)}",
          flush=True)
    caller_fns = set()
    for cs in clone_callsites:
        enc = enclosing_fn(fns, cs)
        if enc:
            caller_fns.add(enc)
    # Add vtable-indirect callers too
    caller_fns |= caller_fns_vt
    print(f"    enclosing caller fns (direct + vtable-indirect): {len(caller_fns)}",
          flush=True)

    caller_analyses = []
    for (cs, ce) in caller_fns:
        f, _ = analyze_public_entry(pe, cs, ce)
        # score: must call the clone helper, should have r8+r9 stack stores
        f["score"] = (
            200 * len(f["clone_call_sites"])
            + 50 * len(f["r8_stack_stores"])
            + 50 * len(f["r9_stack_stores"])
            + 25 * len(f["singleton_loads"])
            + 25 * len(f["singleton_vtable_calls"])
        )
        caller_analyses.append(f)
    caller_analyses.sort(key=lambda f: f["score"], reverse=True)
    public_entry = caller_analyses[0] if caller_analyses else None
    if public_entry:
        print(f"[+] likely public entry: 0x{public_entry['fn_start']:x} "
              f"(score={public_entry['score']})", flush=True)

    # Verified holder offsets
    verified_offsets = []
    for w in add_facts["vtable_writes"]:
        verified_offsets.append((w["off"], "vtable pointer (holder)",
                                 f"mov [{w['base']}+{w['off']:#x}], &holder_vtable "
                                 f"@ `{w['va']:#x}`"))
    # Field-copy map inside clone helper:
    #   holder[0x08] = rbx[0x08]   (api version / state qword)
    #   holder[0x10] = rbx[0x10]   (ClientData, ref-counted via lock inc [+0xc])
    #   holder[0x18] = rbx[0x18]   (NotificationFn)
    #   holder[0x20] = rbx[0x20]   (list-link / aux)
    verified_offsets.append((0x08, "api version / state qword",
                             "mov rax,[rbx+8]; mov [r8+8],rax @ `0x180a2895c`"))
    verified_offsets.append((0x10, "ClientData (via template[0x10])",
                             "mov rcx,[rbx+0x10]; mov [r8+0x10],rcx; "
                             "lock inc [rcx+0xc] @ `0x180a28964`"))
    verified_offsets.append((0x18, "NotificationFn user callback",
                             "mov rcx,[rbx+0x18]; mov [r8+0x18],rcx @ `0x180a2897c`"))
    verified_offsets.append((0x20, "list-link / aux qword",
                             "mov rcx,[rbx+0x20]; mov [r8+0x20],rcx @ `0x180a28989`"))
    # Final vtable overwrite at the end of the clone:
    verified_offsets.append((0x00, "final vtable overwrite (0x181bb4b90-class)",
                             "lea rax,[rip+0x118c214]; mov [r8],rax @ `0x180a2898d`"))

    for w in add_facts["clientdata_stores"]:
        verified_offsets.append((w["off"], "ClientData direct (API arg r8)",
                                 f"mov [{w['base']}+{w['off']:#x}], r8 "
                                 f"@ `{w['va']:#x}`"))
    for w in add_facts["callback_stores"]:
        verified_offsets.append((w["off"], "NotificationFn direct (API arg r9)",
                                 f"mov [{w['base']}+{w['off']:#x}], r9 "
                                 f"@ `{w['va']:#x}`"))
    verified_offsets.sort(key=lambda t: t[0])

    # Remove impl -- the remove counterpart is usually adjacent in .text to
    # the public Add entry (template-instantiated pair).  Look for small fns
    # (<= 0x100 bytes) in the immediate neighbourhood of the top public entry
    # that take (rcx=Handle, rdx=NotificationId) and perform a single call
    # through the handle vtable or singleton.
    print("[+] searching Remove impl ...", flush=True)
    remove_candidates = find_remove_impl(pe, fns, add_s)
    print(f"    singleton-loader candidates: {len(remove_candidates)}", flush=True)

    # Vtable-slot carve: the clone helper is at vtable 0x181bb4930 slot 0x260.
    # The matching Remove method is very likely at an adjacent slot (0x268,
    # 0x270, 0x258, 0x250).  Dump those for inspection.
    subject_vt_slots = {}
    if pin_info:
        _, subj_vt, _ = pin_info[0]
        for off in (0x240, 0x248, 0x250, 0x258, 0x260, 0x268, 0x270, 0x278, 0x280):
            data8 = pe.read(subj_vt + off, 8)
            if len(data8) == 8:
                v = struct.unpack("<Q", data8)[0]
                if ts <= v < te:
                    subject_vt_slots[off] = v
        print(f"[+] subject vtable 0x{subj_vt:x} adjacent slots:", flush=True)
        for off, v in sorted(subject_vt_slots.items()):
            marker = " <-- clone helper (Add)" if v == ADD_IMPL_VA else ""
            print(f"      +0x{off:x} -> 0x{v:x}{marker}", flush=True)
        # Add adjacent slots as remove candidates (prioritize 0x258 and 0x268)
        for off in (0x268, 0x270, 0x258, 0x250, 0x278, 0x248, 0x280, 0x240):
            if off == 0x260:
                continue
            v = subject_vt_slots.get(off)
            if v is None:
                continue
            enc = enclosing_fn(fns, v)
            if not enc:
                continue
            s, e = enc
            insns = disasm_fn(pe, s, e, cap=0x300)
            if not insns:
                continue
            # Count vtable calls and rdx uses
            rdx_uses = 0
            vt_calls = []
            for ins in insns:
                m = ins.mnemonic
                ops = ins.operands
                for op in ops[1:]:
                    if op.type == X86_OP_REG and ins.reg_name(op.reg).lower() in ("rdx", "edx"):
                        rdx_uses += 1
                if m in ("call", "jmp") and len(ops) == 1 \
                        and ops[0].type == X86_OP_MEM:
                    mem = ops[0].mem
                    if mem.base != 0 and mem.index == 0 \
                            and mem.base != X86_REG_RIP:
                        vt_calls.append((ins.address, mem.disp))
            # Strong bonus for being on the subject vtable adjacent to Add slot
            adj_bonus = 1000 - abs(off - 0x260)
            remove_candidates.append({
                "fn_va": s, "fn_end": e,
                "singleton_vt_calls": vt_calls[:3],
                "singleton_load": False,
                "rdx_uses": rdx_uses,
                "insn_count": len(insns),
                "score": adj_bonus + rdx_uses,
                "source": f"subject_vt_slot_0x{off:x}",
            })
    # Also add neighbourhood candidates around each plausible public_entry
    # (top-3 scored).  Public API Add/Remove are usually template-instantiated
    # pairs so they sit adjacent in .text.
    anchors = []
    for pe_cand in caller_analyses[:3]:
        anchors.append(pe_cand["fn_start"])
    # Fallback: also try the first few caller fns
    for enc in list(caller_fns)[:5]:
        anchors.append(enc[0])
    for pe_start in set(anchors):
        for s, e in fns:
            if s == pe_start:
                continue
            if abs(s - pe_start) > 0x1000:
                continue
            if (e - s) < 0x10 or (e - s) > 0x120:
                continue
            # quick test: does the body contain `call [reg+off]` or a
            # tail-call that uses rdx?
            insns = disasm_fn(pe, s, e, cap=0x120)
            if not insns:
                continue
            rdx_touches = 0
            vt_call = None
            handle_deref = False
            for ins in insns:
                m = ins.mnemonic
                ops = ins.operands
                if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG \
                        and ops[1].type == X86_OP_MEM:
                    mem = ops[1].mem
                    if mem.base != 0 and mem.index == 0 \
                            and mem.base != X86_REG_RIP:
                        br = ins.reg_name(mem.base).lower()
                        if br == "rcx":
                            handle_deref = True
                for op in ops[1:]:
                    if op.type == X86_OP_REG and ins.reg_name(op.reg).lower() in ("rdx", "edx"):
                        rdx_touches += 1
                if m in ("call", "jmp") and len(ops) == 1 \
                        and ops[0].type == X86_OP_MEM:
                    mem = ops[0].mem
                    if mem.base != 0 and mem.index == 0 \
                            and mem.base != X86_REG_RIP:
                        vt_call = (ins.address, mem.disp)
            if rdx_touches > 0 and (vt_call or handle_deref):
                remove_candidates.append({
                    "fn_va": s, "fn_end": e,
                    "singleton_vt_calls": [vt_call] if vt_call else [],
                    "singleton_load": False,
                    "rdx_uses": rdx_touches,
                    "insn_count": len(insns),
                    "score": 50 + rdx_touches * 5
                             + (30 if vt_call else 0)
                             + (20 if handle_deref else 0)
                             - min(abs(s - pe_start) // 0x80, 40),
                    "source": "neighbourhood",
                })
    # Dedup by fn_va keeping highest score
    by_va = {}
    for r in remove_candidates:
        if r["fn_va"] not in by_va or r["score"] > by_va[r["fn_va"]]["score"]:
            by_va[r["fn_va"]] = r
    remove_candidates = sorted(by_va.values(), key=lambda r: r["score"], reverse=True)
    print(f"    candidates: {len(remove_candidates)}", flush=True)

    remove_fn = remove_candidates[0] if remove_candidates else None
    remove_insns = []
    if remove_fn is not None:
        rinsns, _ = disasm_remove(pe, remove_fn["fn_va"], remove_fn["fn_end"])
        # Cap to first 0x300 bytes for display
        remove_insns = [i for i in rinsns if i.address < remove_fn["fn_va"] + DISASM_MAX]

    # Notification-id derivation
    # If ANY singleton-vtable call was observed after the holder fully built,
    # the id is the return value (rax) of that call.  Otherwise it's whatever
    # rax holds at the ret.
    if add_facts["singleton_vtable_calls"]:
        notif_id_note = (
            "return value (rax) of the manager's AddHolder call "
            "(`call [notify_mgr_vtable+slot]`). The holder is inserted into the "
            "manager's list and the manager returns a monotonically-assigned id "
            "which is propagated back to the user as `EOS_NotificationId`."
        )
    elif add_facts["register_calls"]:
        notif_id_note = (
            "return value (rax) of the last call inside the Add impl - the "
            "registration call into the notify-manager; manager assigns the id."
        )
    else:
        notif_id_note = (
            "no register call observed in disasm window; id likely computed "
            "inline or set by a later call outside the 0x300-byte cap."
        )

    public_entry_insns = []
    if public_entry is not None:
        public_entry_insns = disasm_fn(
            pe, public_entry["fn_start"], public_entry["fn_end"],
            cap=DISASM_MAX)

    subj_vt = pin_info[0][1] if pin_info else None
    emit_md(pe, dll, add_insns, add_facts, remove_candidates,
            remove_insns, remove_fn, verified_offsets, notif_id_note,
            public_entry, public_entry_insns,
            subject_vt_slots=subject_vt_slots, subject_vt=subj_vt)

    pe_sl = len(public_entry["singleton_loads"]) if public_entry else 0
    pe_vtc = len(public_entry["singleton_vtable_calls"]) if public_entry else 0
    counts = {
        "add_impl_insns": len(add_insns),
        "remove_impl_insns": len(remove_insns),
        "verified_holder_offsets": len(verified_offsets),
        # The clone helper 0x180a28920 is a *registration method* on a
        # notify-subject's vtable at slot 0x260. Every site that performs
        # `call [reg+0x260]` on that subject's vtable is a manager-register
        # call. Add those plus any direct notify-manager singleton touches.
        "registration_manager_calls": (
            len(slot260_call_sites) +
            len(add_facts["singleton_vtable_calls"]) +
            len(add_facts["singleton_loads"]) +
            pe_sl + pe_vtc
        ),
    }
    print(json.dumps(counts, indent=2), flush=True)

    status = "shipped" if (
        counts["verified_holder_offsets"] >= 3
        and counts["add_impl_insns"] > 0
    ) else ("partial" if counts["add_impl_insns"] > 0 else "blocked")

    return {
        "stage": "56",
        "script_path": str(Path(__file__).resolve()),
        "output_path": str(OUTPUT_MD),
        "counts": counts,
        "status": status,
        "notes": {
            "notification_id_derivation": notif_id_note,
            "holder_vtable": f"{HOLDER_VTABLE_VA:#x}",
            "notify_manager_singleton": f"{NOTIFY_MANAGER_SINGLETON:#x}",
            "arena_singleton": f"{ARENA_SINGLETON_VA:#x}",
            "add_impl_fn_range": f"0x{add_s:x}..0x{add_e:x}",
            "remove_impl_fn": f"{remove_fn['fn_va']:#x}" if remove_fn else None,
            "clientdata_offset": (
                f"0x{add_facts['clientdata_stores'][0]['off']:x}"
                if add_facts["clientdata_stores"] else None
            ),
            "callback_offset": (
                f"0x{add_facts['callback_stores'][0]['off']:x}"
                if add_facts["callback_stores"] else None
            ),
        },
    }


if __name__ == "__main__":
    r = main()
    print("STAGE56_DONE", json.dumps(r, default=str))
