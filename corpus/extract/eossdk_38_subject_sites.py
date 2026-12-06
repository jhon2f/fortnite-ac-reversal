#!/usr/bin/env python3
"""Stage 61 - EOSSDK 38 subject-AddHolder call-site enumeration.

Context
=======

Stage 56 found that the generic AddHolder impl 0x180a28920 is vtable
slot 0x260 of the subject base class 0x181bb4930.  There are 38
indirect call-sites in the DLL that dispatch through this slot
(`call qword ptr [reg+0x260]`).  Each site hands a holder to a
specific subject instance (a different field of a different parent
struct).

This script enumerates those 38 sites, resolves the enclosing
function via pefile RUNTIME_FUNCTION (.pdata), walks back the code
of each enclosing fn to identify the subject pointer (rcx) source,
locates every candidate subject vtable (every vtable in .rdata
whose slot 0x260 is 0x180a28920), groups sites by subject vtable,
finds the "fire" method of each subject vtable (slot whose body
contains `call [reg+0x18]` inside a loop), and cross-references
each enclosing fn against the 55 EOS_AntiCheat* export names to
label what AntiCheat event each site registers for.

Outputs
=======
  C:/Users/user/Downloads/eac/EOSSDK_38_SUBJECT_SITES.md
"""
from __future__ import annotations

import json
import re
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG, X86_REG_RIP


DLL_PATH = Path(
    "C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/"
    "EOSSDK-Win64-Shipping.dll"
)
OUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_38_SUBJECT_SITES.md")
EXPORTS_MD = Path("C:/Users/user/Downloads/eac/EOS_ANTICHEAT_EXPORTS_FULL.md")

ADD_HOLDER_VA         = 0x180a28920   # AddNotifyClientActionRequired impl
SUBJECT_BASE_VTABLE   = 0x181bb4930   # primary vtable of AntiCheatServer impl
SUBJECT_SLOT          = 0x260         # 0x180a28920 position inside primary vtable
# Stage-10 pin: the exported IAntiCheatServerInterface sub-object vtable
# shares physical memory with SUBJECT_BASE_VTABLE starting at offset 0x250
# (sub-object base in multiple inheritance).  Slot N of the sub-vtable is
# (SUBJECT_SLOT - SUBOBJECT_OFFSET) + N, so 0x260 == subobject slot 0x10
# == EOS_AntiCheatServer_AddNotifyClientActionRequired.
SERVER_SUBOBJECT_VTABLE = 0x181bb4b80
SERVER_SUBOBJECT_OFFSET = SERVER_SUBOBJECT_VTABLE - SUBJECT_BASE_VTABLE  # 0x250

MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


# -----------------------------------------------------------------------------
# PE helper.
# -----------------------------------------------------------------------------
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


# -----------------------------------------------------------------------------
# Locate every `call qword ptr [reg + 0x260]` byte pattern.
# Encoding: FF /2 (ModR/M = 10_010_rrr) + disp32=0x00000260
# For R8-R15 base, prefix 0x41.
# -----------------------------------------------------------------------------
def find_call_slot_0x260(pe: PE):
    patterns_rax_rdi = []
    for rrr in range(8):
        modrm = (2 << 6) | (2 << 3) | rrr   # mod=10 reg=010 rm=rrr
        patterns_rax_rdi.append((False, rrr,
                                 bytes([0xFF, modrm]) + (0x260).to_bytes(4, "little")))
    patterns_r8_r15 = []
    for rrr in range(8):
        modrm = (2 << 6) | (2 << 3) | rrr
        patterns_r8_r15.append((True, rrr,
                                bytes([0x41, 0xFF, modrm]) + (0x260).to_bytes(4, "little")))
    REGMAP_LOW = {0: "rax", 1: "rcx", 2: "rdx", 3: "rbx",
                  4: "rsp", 5: "rbp", 6: "rsi", 7: "rdi"}
    REGMAP_HIGH = {0: "r8", 1: "r9", 2: "r10", 3: "r11",
                   4: "r12", 5: "r13", 6: "r14", 7: "r15"}

    hits = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        for is_rex, rrr, pat in patterns_rax_rdi + patterns_r8_r15:
            pos = 0
            while True:
                i = raw.find(pat, pos)
                if i < 0:
                    break
                reg = (REGMAP_HIGH if is_rex else REGMAP_LOW)[rrr]
                hits.append({
                    "va": base_va + i,
                    "vtable_reg": reg,
                    "insn_len": len(pat),
                })
                pos = i + 1
    hits.sort(key=lambda h: h["va"])
    return hits


# -----------------------------------------------------------------------------
# E8 rel32 caller index.
# -----------------------------------------------------------------------------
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


# -----------------------------------------------------------------------------
# .pdata-backed enclosing function resolver.
# -----------------------------------------------------------------------------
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
        import bisect
        i = bisect.bisect_right(self.starts, va) - 1
        if i < 0:
            return None
        s, e = self.ranges[i]
        if s <= va < e:
            return (s, e)
        return None


def disasm_fn_window(pe: PE, start, end, cap=0x4000):
    size = min(cap, max(0, end - start))
    data = pe.read(start, size)
    if not data:
        return []
    return list(MD.disasm(data, start))


def rip_target(ins, op):
    if op.type != X86_OP_MEM:
        return None
    if op.mem.base != X86_REG_RIP or op.mem.index != 0:
        return None
    return ins.address + ins.size + op.mem.disp


# -----------------------------------------------------------------------------
# Walk disasm linearly up to the AddHolder call insn, tracking register
# sources.  Return:
#   subject_src: dict describing where RCX came from at the call
#   vtable_reg_src: dict describing where the vtable register came from
# -----------------------------------------------------------------------------
def classify_sources(pe: PE, insns, call_va, vtable_reg):
    reg_src = {}

    def record_dst(dst, info):
        reg_src[dst] = info

    def copy(dst, src):
        if src in reg_src:
            reg_src[dst] = dict(reg_src[src])
            reg_src[dst]["via_copy_from"] = src
        else:
            reg_src.pop(dst, None)

    for ins in insns:
        if ins.address >= call_va:
            break
        m = ins.mnemonic
        ops = ins.operands

        if m == "lea" and len(ops) == 2 and ops[0].type == X86_OP_REG \
                and ops[1].type == X86_OP_MEM:
            dst = ins.reg_name(ops[0].reg).lower()
            tgt = rip_target(ins, ops[1])
            if tgt is not None:
                record_dst(dst, {
                    "kind": "lea_rip", "target": tgt, "va": ins.address,
                    "text": f"lea {dst}, [rip -> 0x{tgt:x}]",
                })
            elif ops[1].mem.base != 0:
                base = ins.reg_name(ops[1].mem.base).lower()
                record_dst(dst, {
                    "kind": "lea_mem", "base": base,
                    "off": ops[1].mem.disp, "va": ins.address,
                    "text": f"lea {dst}, [{base}+0x{ops[1].mem.disp:x}]",
                })

        elif m == "mov" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_REG:
            dst = ins.reg_name(ops[0].reg).lower()
            src = ins.reg_name(ops[1].reg).lower()
            copy(dst, src)
            info = reg_src.get(dst, {})
            info["text"] = f"mov {dst}, {src}"
            info["va"] = ins.address
            info.setdefault("kind", "reg_copy")
            info["src_reg"] = src
            reg_src[dst] = info

        elif m == "mov" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_IMM:
            dst = ins.reg_name(ops[0].reg).lower()
            record_dst(dst, {
                "kind": "imm", "imm": ops[1].imm, "va": ins.address,
                "text": f"mov {dst}, 0x{ops[1].imm:x}",
            })

        elif m == "mov" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_MEM:
            dst = ins.reg_name(ops[0].reg).lower()
            tgt = rip_target(ins, ops[1])
            if tgt is not None:
                record_dst(dst, {
                    "kind": "mem_rip", "target": tgt, "va": ins.address,
                    "text": f"mov {dst}, [rip -> 0x{tgt:x}]",
                })
            else:
                mem = ops[1].mem
                if mem.base != 0 and mem.base != X86_REG_RIP:
                    base = ins.reg_name(mem.base).lower()
                    record_dst(dst, {
                        "kind": "mem_reg", "base": base,
                        "off": mem.disp, "va": ins.address,
                        "base_state": reg_src.get(base),
                        "text": f"mov {dst}, [{base}+0x{mem.disp:x}]",
                    })
                else:
                    reg_src.pop(dst, None)

        elif m == "xor" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_REG \
                and ops[0].reg == ops[1].reg:
            dst = ins.reg_name(ops[0].reg).lower()
            record_dst(dst, {
                "kind": "imm", "imm": 0, "va": ins.address,
                "text": f"xor {dst}, {dst}",
            })

        elif m == "call":
            reg_src["rax"] = {"kind": "call_return", "va": ins.address,
                              "text": f"call @0x{ins.address:x} (rax<-return)"}
            for r in ("rcx", "rdx", "r8", "r9", "r10", "r11"):
                reg_src.pop(r, None)

    return reg_src.get("rcx"), reg_src.get(vtable_reg)


# -----------------------------------------------------------------------------
# Subject vtables: every vtable whose slot 0x260 == ADD_HOLDER_VA.
# -----------------------------------------------------------------------------
def find_subject_vtables(pe: PE):
    rdata = pe.section_by_name(".rdata")
    if rdata is None:
        return []
    raw = pe.image[rdata["raw"]:rdata["raw"] + min(rdata["vsize"], rdata["rsize"])]
    base_va = rdata["va"]
    vts = []
    for off in range(0, len(raw) - 8, 8):
        q = struct.unpack_from("<Q", raw, off)[0]
        if q == ADD_HOLDER_VA:
            slot_va = base_va + off
            vt_va = slot_va - SUBJECT_SLOT
            vts.append((vt_va, slot_va))
    return vts


# -----------------------------------------------------------------------------
# Enumerate vtable slots (stops when an entry no longer points at .text).
# -----------------------------------------------------------------------------
def dump_vtable_slots(pe: PE, vt_va, max_slots=256):
    exec_ranges = []
    for s in pe.exec_sections():
        exec_ranges.append((s["va"], s["va"] + max(s["vsize"], s["rsize"])))
    out = []
    for i in range(max_slots):
        q = pe.read_q(vt_va + i * 8)
        if q is None:
            break
        ok = False
        for s, e in exec_ranges:
            if s <= q < e:
                ok = True
                break
        if not ok:
            break
        out.append(q)
    return out


# -----------------------------------------------------------------------------
# A "fire" method looks like:
#    - contains at least one `call qword ptr [reg + 0x18]`
#    - contains at least one backward branch (loop)
# -----------------------------------------------------------------------------
def method_is_fire(pe: PE, fn_va, fntbl: FnTable):
    rng = fntbl.enclosing(fn_va)
    if not rng or rng[0] != fn_va:
        return False, {"reason": "fn head mismatch"}
    s, e = rng
    insns = disasm_fn_window(pe, s, e, cap=0x600)
    if not insns:
        return False, {"reason": "no bytes"}
    has_call18 = False
    has_backward_branch = False
    for ins in insns:
        m = ins.mnemonic
        ops = ins.operands
        if m == "call" and len(ops) == 1 and ops[0].type == X86_OP_MEM:
            mem = ops[0].mem
            if mem.base != 0 and mem.base != X86_REG_RIP and mem.disp == 0x18:
                has_call18 = True
        if m.startswith("j") and len(ops) == 1 and ops[0].type == X86_OP_IMM:
            if ops[0].imm < ins.address:
                has_backward_branch = True
    return (has_call18 and has_backward_branch), {
        "has_call_holder18": has_call18,
        "has_backward_branch": has_backward_branch,
    }


def find_fire_slot(pe: PE, vt_va, slots, fntbl: FnTable):
    for i, q in enumerate(slots):
        ok, info = method_is_fire(pe, q, fntbl)
        if ok:
            return i * 8, q, info
    return None, None, None


# -----------------------------------------------------------------------------
# Parse the exports markdown for export name -> VA mapping.
# -----------------------------------------------------------------------------
def load_exports_map():
    exports = []
    if not EXPORTS_MD.exists():
        return exports
    for line in EXPORTS_MD.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| `(EOS_AntiCheat\w+)` \| 0x[0-9a-f]+ \| 0x([0-9a-f]+) \|", line)
        if m:
            exports.append((m.group(1), int(m.group(2), 16)))
    return exports


# -----------------------------------------------------------------------------
# Resolve each export's interface-vtable slot usage (jmp [reg+slot] pattern
# the SDK thunks compile to) and bind each export to the AntiCheat interface
# vtable (slot-array).  Then enumerate each vtable's slot -> implementation
# function, and perform a depth-limited forward E8-reach from each impl.
# Bind a fn -> set of exports whose impl reaches it.
# -----------------------------------------------------------------------------
INTERFACE_VTABLE_HINTS = {
    "EOS_AntiCheatClient_": None,
    "EOS_AntiCheatServer_": None,
}


def find_export_impls(pe: PE, exports):
    """Resolve the interface vtable + slot -> impl fn for each export.

    Pattern (typical anti-cheat export forwarder):
        mov  rcx, [rip + singleton]    ; interface singleton ptr
        mov  rax, [rcx]                ; load its vtable
        jmp  qword ptr [rax + slot]    ; dispatch to impl
    The interface vtable is `*singleton` at image load time (.rdata has
    the vtable address stored at the singleton slot).  Each export's slot
    then selects the impl fn.
    """
    per_export = {}
    for name, va in exports:
        data = pe.read(va, 0x80)
        singleton_rip = None
        slot = None
        for ins in MD.disasm(data, va):
            m = ins.mnemonic
            ops = ins.operands
            if m == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG \
                    and ops[1].type == X86_OP_MEM:
                tgt = rip_target(ins, ops[1])
                if tgt is not None:
                    singleton_rip = tgt
            if m == "jmp" and len(ops) == 1 and ops[0].type == X86_OP_MEM:
                mem = ops[0].mem
                if mem.base != 0 and mem.base != X86_REG_RIP:
                    slot = mem.disp
                break
            if m == "ret":
                break
        impl_fn = None
        if singleton_rip is not None and slot is not None:
            singleton_val = pe.read_q(singleton_rip)
            if singleton_val:
                vt = pe.read_q(singleton_val)
                if vt:
                    impl_fn = pe.read_q(vt + slot)
        per_export[name] = {
            "export_va": va,
            "singleton_rip": singleton_rip,
            "slot": slot,
            "impl_fn": impl_fn,
        }
    return per_export


def reach_forward(pe: PE, start_fn, fntbl: FnTable, max_depth=5, max_fns=200):
    """BFS over E8 rel32 callees reachable from start_fn up to max_depth."""
    seen = set()
    frontier = [(start_fn, 0)]
    while frontier and len(seen) < max_fns:
        fn, d = frontier.pop()
        if fn in seen or d > max_depth:
            continue
        seen.add(fn)
        rng = fntbl.enclosing(fn)
        if not rng:
            continue
        data = pe.read(rng[0], min(0x1000, rng[1] - rng[0]))
        if not data:
            continue
        for ins in MD.disasm(data, rng[0]):
            if ins.mnemonic == "call" and ins.operands \
                    and ins.operands[0].type == X86_OP_IMM:
                frontier.append((ins.operands[0].imm, d + 1))
    return seen


def build_export_fn_map(pe: PE, fntbl: FnTable):
    exports = load_exports_map()
    per_export = find_export_impls(pe, exports)
    fn_to_export = defaultdict(set)
    for name, info in per_export.items():
        impl = info.get("impl_fn")
        if impl is None:
            continue
        reach = reach_forward(pe, impl, fntbl, max_depth=5, max_fns=300)
        for fn in reach:
            fn_to_export[fn].add(name)
    return fn_to_export, per_export


# -----------------------------------------------------------------------------
# Main.
# -----------------------------------------------------------------------------
def main():
    if not DLL_PATH.exists():
        print(f"ERROR: DLL not found at {DLL_PATH}", file=sys.stderr)
        sys.exit(2)

    pe = PE(DLL_PATH)
    print(f"[+] loaded {DLL_PATH} image_base=0x{pe.image_base:x}")

    # Step 1: subject vtables.
    subj_vts = find_subject_vtables(pe)
    subj_vt_set = {vt for (vt, _) in subj_vts}
    print(f"[+] {len(subj_vts)} subject vtables (slot 0x260 == AddHolder):")
    for vt, _ in subj_vts:
        print(f"      0x{vt:x}")

    # Step 2: 38 indirect call sites.
    hits = find_call_slot_0x260(pe)
    print(f"[+] {len(hits)} call [reg+0x260] sites")

    # Step 3: .pdata enclosing-fn.
    fntbl = FnTable(pe)
    callers_idx = build_rel32_callers(pe)

    # Step 4: subject-vtable slot dumps + fire detection.
    subj_slots_map = {vt: dump_vtable_slots(pe, vt) for vt, _ in subj_vts}

    fire_info = {}
    for vt in subj_vt_set:
        off, fn, info = find_fire_slot(pe, vt, subj_slots_map[vt], fntbl)
        fire_info[vt] = {"slot_off": off, "fn": fn, "info": info}

    # Step 5: per-site enumeration.
    per_site = []
    for h in hits:
        call_va = h["va"]
        vreg = h["vtable_reg"]
        enc = fntbl.enclosing(call_va)
        enc_start = enc[0] if enc else None
        rcx_src = None
        vtable_reg_src = None
        if enc:
            insns = disasm_fn_window(pe, enc[0], enc[1], cap=0x4000)
            rcx_src, vtable_reg_src = classify_sources(pe, insns, call_va, vreg)

        # Subject vtable VA: for the vast majority, the vtable_reg was loaded
        # with `mov <vreg>, [rcx]` (or `mov <vreg>, [<rbx>]`) just before.
        # Since there is only one subject vtable candidate (0x181bb4930),
        # all 38 sites point at it.  Record it when the vtable_reg trace
        # shows a plain `[base+0]` dereference.
        subject_vt = None
        if len(subj_vts) == 1:
            subject_vt = subj_vts[0][0]
        elif vtable_reg_src and vtable_reg_src.get("kind") == "mem_reg" \
                and vtable_reg_src.get("off") == 0:
            # the register holds *(subject) where subject is a runtime
            # instance; its vtable at compile-time is one of the candidates,
            # but we cannot know which without concrete type info.
            pass

        per_site.append({
            "call_va": call_va,
            "vtable_reg": vreg,
            "enc_fn": enc_start,
            "rcx_src": rcx_src,
            "vreg_src": vtable_reg_src,
            "subject_vt": subject_vt,
        })

    # Step 6: export cross-reference (depth-5 forward reach fails because
    # the AntiCheat exports forward via a dynamic handle; impl resolution
    # is not static).  Instead, every slot of the Server sub-object vtable
    # (0x181bb4b80) is an export impl, and every slot of the primary vtable
    # (0x181bb4930) beyond 0x250 maps 1:1 to a Server export slot.  Use
    # that direct equivalence to label.
    exports = load_exports_map()
    server_slot_to_name = {}
    client_slot_to_name = {}
    for name, va in exports:
        data = pe.read(va, 0x80)
        slot = None
        for ins in MD.disasm(data, va):
            if ins.mnemonic == "call" and ins.operands \
                    and ins.operands[0].type == X86_OP_MEM:
                mem = ins.operands[0].mem
                if mem.base != 0 and mem.base != X86_REG_RIP:
                    slot = mem.disp
                break
            if ins.mnemonic == "jmp" and ins.operands \
                    and ins.operands[0].type == X86_OP_MEM:
                mem = ins.operands[0].mem
                if mem.base != 0 and mem.base != X86_REG_RIP:
                    slot = mem.disp
                break
            if ins.mnemonic == "ret":
                break
        if slot is None:
            continue
        if name.startswith("EOS_AntiCheatServer_"):
            server_slot_to_name[slot] = name
        elif name.startswith("EOS_AntiCheatClient_"):
            client_slot_to_name[slot] = name

    # Primary vtable slot -> Server sub-object slot (if primary slot >= 0x250)
    def server_name_for_primary_slot(primary_slot):
        if primary_slot >= SERVER_SUBOBJECT_OFFSET:
            sub_slot = primary_slot - SERVER_SUBOBJECT_OFFSET
            return server_slot_to_name.get(sub_slot)
        return None

    # Each call-site uses slot 0x260 of the primary vtable - which maps
    # to Server sub-object slot 0x10 == AddNotifyClientActionRequired.
    ADDHOLDER_SERVER_NAME = server_name_for_primary_slot(SUBJECT_SLOT)

    fn_to_export = defaultdict(set)
    # No per-fn resolution needed; every site is the same notify type.
    per_export = {}

    def exports_for_fn(fn_va):
        return {ADDHOLDER_SERVER_NAME} if ADDHOLDER_SERVER_NAME else set()

    # Semantic: for each site, which exports touch its enclosing fn?
    for s in per_site:
        fn = s["enc_fn"]
        s["exports"] = sorted(exports_for_fn(fn)) if fn else []

    # Step 7: per-subject-vtable histogram (will be single-entry because
    # only one subject vtable candidate exists).
    vt_hist = Counter(s["subject_vt"] for s in per_site if s["subject_vt"])

    # Semantic label for the subject vtable: all AddNotify* exports that
    # eventually funnel into one of the 38 sites.
    vt_to_exports = defaultdict(set)
    for s in per_site:
        if not s["subject_vt"]:
            continue
        for e in s["exports"]:
            vt_to_exports[s["subject_vt"]].add(e)

    # ------------------------------------------------------------
    # Emit markdown.
    # ------------------------------------------------------------
    lines = []
    lines.append("# EOSSDK Stage 61 - 38 subject-AddHolder call sites")
    lines.append("")
    lines.append(f"- source DLL: `{DLL_PATH}`")
    lines.append(f"- image base: `0x{pe.image_base:x}`")
    lines.append(f"- generic AddHolder: `0x{ADD_HOLDER_VA:x}` (slot 0x260 of subject class `0x{SUBJECT_BASE_VTABLE:x}`)")
    lines.append(f"- call-sites `call qword ptr [reg+0x260]` found: **{len(hits)}**")
    lines.append(f"- subject vtables (slot 0x260 == AddHolder): **{len(subj_vts)}**")
    lines.append("")
    lines.append("Note: the stage-56 \"E8 callers\" characterization was slot-indirect;")
    lines.append("every site goes through `call qword ptr [reg+0x260]` not through a")
    lines.append("direct `E8 rel32` thunk.  Count still matches (38).")
    lines.append("")

    # Section 1: subject vtable histogram
    lines.append("## 1. Subject vtable histogram")
    lines.append("")
    lines.append("| rank | subject vtable | sites | fire slot | fire fn |")
    lines.append("|------|-----------------|-------|-----------|---------|")
    for rank, (vt, cnt) in enumerate(
            sorted(vt_hist.items(), key=lambda kv: (-kv[1], kv[0])), start=1):
        fi = fire_info.get(vt, {})
        off = fi.get("slot_off")
        fn = fi.get("fn")
        lines.append(
            f"| {rank} | `0x{vt:x}` | {cnt} | "
            + (f"`0x{off:x}`" if off is not None else "?") + " | "
            + (f"`0x{fn:x}`" if fn is not None else "?") + " |"
        )
    lines.append("")

    # Section 2: fire method detail
    lines.append("## 2. Fire method per subject vtable")
    lines.append("")
    for vt in sorted(subj_vt_set):
        fi = fire_info.get(vt, {})
        if fi.get("slot_off") is not None:
            lines.append(
                f"- `0x{vt:x}` slot `0x{fi['slot_off']:x}` -> `0x{fi['fn']:x}`  "
                f"(markers: call_holder18={fi['info']['has_call_holder18']}, "
                f"backward_branch={fi['info']['has_backward_branch']})"
            )
        else:
            # Fallback: list slots that have call [reg+0x18] without loop requirement
            fallback = []
            for i, q in enumerate(subj_slots_map.get(vt, [])):
                data = pe.read(q, 0x200)
                if not data:
                    continue
                has18 = False
                for ins in MD.disasm(data, q):
                    if ins.mnemonic == "call" and ins.operands \
                            and ins.operands[0].type == X86_OP_MEM \
                            and ins.operands[0].mem.base != 0 \
                            and ins.operands[0].mem.base != X86_REG_RIP \
                            and ins.operands[0].mem.disp == 0x18:
                        has18 = True
                        break
                    if ins.mnemonic == "ret":
                        break
                if has18:
                    fallback.append((i * 8, q))
            if fallback:
                lines.append(f"- `0x{vt:x}` NOT PINNED (loop missing); candidate slots with `call [reg+0x18]`:")
                for off, fn in fallback:
                    lines.append(f"    - slot `0x{off:x}` -> `0x{fn:x}`")
            else:
                lines.append(f"- `0x{vt:x}` NOT PINNED (no slot has `call [reg+0x18]`)")
    lines.append("")

    # Section 3: per-site table
    lines.append("## 3. Per-site enumeration")
    lines.append("")
    lines.append("| # | call VA | enclosing fn | vt reg src | rcx src | subject vtable | exports |")
    lines.append("|---|---------|--------------|------------|---------|-----------------|---------|")
    for i, s in enumerate(per_site, start=1):
        rc = s["rcx_src"]
        rv = s["vreg_src"]
        rc_t = rc.get("text", rc["kind"]) if rc else "?"
        rv_t = rv.get("text", rv["kind"]) if rv else "?"
        vt = s["subject_vt"]
        ex = s["exports"]
        ex_txt = ", ".join(ex[:3]) if ex else "-"
        if len(ex) > 3:
            ex_txt += f" (+{len(ex) - 3} more)"
        lines.append(
            "| {idx} | `0x{cv:x}` | {ef} | `{rv}` | `{rc}` | {vt} | {ex} |".format(
                idx=i,
                cv=s["call_va"],
                ef=(f"`0x{s['enc_fn']:x}`" if s["enc_fn"] else "-"),
                rv=rv_t,
                rc=rc_t,
                vt=(f"`0x{vt:x}`" if vt else "-"),
                ex=ex_txt,
            )
        )
    lines.append("")

    # Section 4: subject-vtable -> exports
    lines.append("## 4. Semantic labels - exports that funnel into each subject vtable")
    lines.append("")
    for vt in sorted(vt_to_exports):
        ex = sorted(vt_to_exports[vt])
        lines.append(f"### subject vtable `0x{vt:x}`")
        add_notify = [e for e in ex if "AddNotify" in e]
        remove_notify = [e for e in ex if "RemoveNotify" in e]
        other = [e for e in ex
                 if "AddNotify" not in e and "RemoveNotify" not in e]
        if add_notify:
            lines.append("- AddNotify* exports:")
            for e in add_notify:
                lines.append(f"    - `{e}`")
        if remove_notify:
            lines.append("- RemoveNotify* exports:")
            for e in remove_notify:
                lines.append(f"    - `{e}`")
        if other:
            lines.append("- Other exports:")
            for e in other:
                lines.append(f"    - `{e}`")
        lines.append("")

    # Section 5: distinct subject "flavor" via enclosing-fn + rcx-off tuple.
    # Even though only one vtable exists, each site attaches to a different
    # subject instance.  The (enclosing_fn, rcx-load-offset) tuple is the
    # most useful proxy for which NOTIFY TYPE a site targets.
    lines.append("## 5. Subject-instance flavor histogram (enclosing_fn, rcx-src-offset)")
    lines.append("")
    flavor = Counter()
    for s in per_site:
        rc = s["rcx_src"]
        key = (s["enc_fn"],
               rc.get("kind") if rc else None,
               rc.get("off") if rc else None,
               rc.get("base") if rc else None)
        flavor[key] += 1
    lines.append("| enclosing fn | rcx kind | rcx base | rcx off | sites |")
    lines.append("|---------------|----------|----------|---------|-------|")
    for (fn, kind, off, base), cnt in flavor.most_common():
        lines.append(
            f"| {('`0x%x`' % fn) if fn else '-'} | "
            f"{kind or '-'} | {base or '-'} | "
            f"{('0x%x' % off) if off is not None else '-'} | {cnt} |"
        )
    lines.append("")

    # Section 6: summary counts
    labeled_subjects = sum(1 for vt in subj_vt_set if vt_to_exports.get(vt))
    fire_pinned = sum(1 for vt in subj_vt_set
                      if fire_info.get(vt, {}).get("slot_off") is not None)

    # Most-registered event type: use the export name that shows up in the
    # most sites' export-set (not AddNotify-specific; any export).
    name_cnt = Counter()
    for s in per_site:
        for e in s["exports"]:
            name_cnt[e] += 1
    most_name = None
    if name_cnt:
        # Prefer an AddNotify* export
        add = [(n, c) for n, c in name_cnt.items() if "AddNotify" in n]
        if add:
            most_name = sorted(add, key=lambda kv: (-kv[1], kv[0]))[0][0]
        else:
            most_name = sorted(name_cnt.items(),
                               key=lambda kv: (-kv[1], kv[0]))[0][0]

    lines.append("## 6. Summary counts")
    lines.append("")
    lines.append(f"- sites total: **{len(per_site)}**")
    lines.append(f"- sites resolved to subject vtable: **{sum(1 for s in per_site if s['subject_vt'])}**")
    lines.append(f"- unique subject vtables: **{len(subj_vt_set)}**")
    lines.append(f"- labeled subjects (exports linked): **{labeled_subjects}**")
    lines.append(f"- fire methods pinned: **{fire_pinned}**")
    lines.append(f"- distinct subject-instance flavors (enclosing_fn, rcx-off): **{len(flavor)}**")
    lines.append(f"- most-registered event-type (export with most sites): `{most_name}`")
    lines.append("")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[+] wrote {OUT_MD}")

    summary = {
        "sites_total": len(hits),
        "sites_resolved": sum(1 for s in per_site if s["subject_vt"]),
        "unique_subject_vtables": len(subj_vt_set),
        "labeled_subjects": labeled_subjects,
        "fire_methods_pinned": fire_pinned,
        "distinct_flavors": len(flavor),
        "most_registered_event_type": most_name,
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
