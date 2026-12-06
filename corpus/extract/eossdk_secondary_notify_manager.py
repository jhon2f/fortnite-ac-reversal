#!/usr/bin/env python3
"""Stage 49 - EOSSDK secondary notify-manager carve.

Stage 40 identified the primary notify-manager singleton at ``0x182d1c9e8``
with vtable ``0x181cdf888``.  Its sibling fn at ``0x180a305e0`` (0x30 bytes
beyond the primary FIRE slot fn ``0x180a305b0``) performs the holder-list
iteration loop and dispatches a slot via a SECONDARY manager referenced as
``[rip+0x2311558]``.

Pipeline:
    1. Load the DLL and locate fn 0x180a305e0.
    2. Disassemble its body; find the single ``mov r64, [rip+0x2311558]``
       (or lea / cmp with that exact displacement) that identifies the
       secondary-manager .data slot.
    3. Enumerate writers / readers of that slot across the whole DLL.
    4. Chase the writer's source lea to recover the singleton's object VA
       and vtable (first qword of object).
    5. Enumerate the vtable; classify each slot (allocator / holder-
       registration / fire-dispatch / etc.) via head-disassembly and the
       ``call [reg+0x18]`` FIRE heuristic.
    6. Compare to primary vtable 0x181cdf888 - count shared slots and
       emit relationship (sibling / parent / child / unrelated).

Outputs:
    C:/Users/user/Downloads/eac/EOSSDK_SECONDARY_NOTIFY_MANAGER.md
    C:/Users/user/Downloads/eac/extract/eossdk_secondary_notify_manager.json
"""
from __future__ import annotations

import bisect
import json
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

DLL_CANDIDATES = [
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
]

OUTPUT_MD   = Path("C:/Users/user/Downloads/eac/EOSSDK_SECONDARY_NOTIFY_MANAGER.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_secondary_notify_manager.json")

SIBLING_FN_VA   = 0x180a305e0
PRIMARY_VT_VA   = 0x181cdf888
PRIMARY_SINGLE  = 0x182d1c9e8
PRIMARY_FIRE_FN = 0x180a305b0
RIP_REL_DISP    = 0x2311558

MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True

REG64 = {
    0: "rax", 1: "rcx", 2: "rdx", 3: "rbx",
    4: "rsp", 5: "rbp", 6: "rsi", 7: "rdi",
    8: "r8",  9: "r9",  10: "r10", 11: "r11",
    12: "r12", 13: "r13", 14: "r14", 15: "r15",
}


def locate_dll() -> Path | None:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    return None


# ---------------------------------------------------------------------------
# PE wrapper
# ---------------------------------------------------------------------------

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


# ---------------------------------------------------------------------------
# .pdata function table
# ---------------------------------------------------------------------------

def build_function_table(pe: PE):
    fns = []
    if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
        for entry in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
            s = pe.image_base + entry.struct.BeginAddress
            e = pe.image_base + entry.struct.EndAddress
            fns.append((s, e))
    fns.sort()
    return fns


def enclosing_fn(fns, fn_starts_sorted, va):
    i = bisect.bisect_right(fn_starts_sorted, va) - 1
    if i < 0:
        return None
    s, e = fns[i]
    if s <= va < e:
        return (s, e)
    return None


# ---------------------------------------------------------------------------
# Resolve [rip+disp] inside fn 0x180a305e0
# ---------------------------------------------------------------------------

def find_rip_rel_site(pe: PE, fn_start: int, fn_end: int, disp_wanted: int):
    """Scan fn body for any RIP-relative instruction whose displacement
    exactly equals ``disp_wanted``.  Returns list of hits.

    Returns list of dicts {insn_va, insn_str, insn_bytes, target_va,
    insn_len, mnemonic, operands_str}.
    """
    size = max(0, fn_end - fn_start)
    data = pe.read(fn_start, min(size, 0x4000))
    hits = []
    for ins in MD.disasm(data, fn_start):
        for op in ins.operands:
            if op.type == X86_OP_MEM:
                mem = op.mem
                if mem.base and ins.reg_name(mem.base) == "rip":
                    # Capstone already reports mem.disp as signed 32-bit;
                    # the "next instruction" is ins.address + ins.size,
                    # target = next_insn + disp.
                    if int(mem.disp) == disp_wanted:
                        tgt = ins.address + ins.size + int(mem.disp)
                        hits.append({
                            "insn_va": ins.address,
                            "insn_str": f"{ins.mnemonic} {ins.op_str}",
                            "insn_bytes": bytes(ins.bytes).hex(),
                            "target_va": tgt,
                            "insn_len": ins.size,
                            "mnemonic": ins.mnemonic,
                            "operands_str": ins.op_str,
                        })
    return hits


# ---------------------------------------------------------------------------
# Full-DLL RIP-relative ref scan (same as Stage 40, isolated for this slot)
# ---------------------------------------------------------------------------

def scan_rip_refs_to_slot(pe: PE, slot_va: int):
    """Enumerate every RIP-relative MOV/LEA/CMP/ADD/... whose target lands
    at ``slot_va``.  Classify as READER / WRITER / ADDRESS_TAKER / OTHER.
    """
    # Narrow by scanning every exec section with Capstone; cheap because
    # slot_va rarely matches and MD iterates once.
    out = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        # Use raw-byte scan first to find candidate instruction windows
        # (any `?? ?? disp32` where disp32 resolves to slot_va).  Then
        # disassemble around each window.
        L = len(raw)
        # scan 6-byte and 7-byte ModRM=05 forms
        # Patterns: opcode 8B/89/8D/FF/..., modrm with mod=00 rm=101
        candidates = set()
        # For speed: for insn_len in (6, 7): for each i, compute tgt from
        # disp32 at (i + insn_len - 4) and check vs slot_va.
        for insn_len in (6, 7):
            disp_off = insn_len - 4
            # iterate over windows
            i = 0
            while i < L - insn_len:
                disp = struct.unpack_from("<i", raw, i + disp_off)[0]
                tgt = base_va + i + insn_len + disp
                if tgt == slot_va:
                    candidates.add(i)
                i += 1

        # Also scan length-based from 4..8 for broader capture
        # (Capstone will resolve the actual instruction).
        if not candidates:
            continue

        # Disassemble a small window around each candidate and pick the
        # instruction whose RIP-rel op resolves to slot_va.
        for i in sorted(candidates):
            # try several alignments backward up to 15 bytes
            resolved = None
            for back in range(0, 16):
                start = i - back
                if start < 0:
                    continue
                seg = bytes(raw[start:start + 24])
                for ins in MD.disasm(seg, base_va + start):
                    end = ins.address + ins.size
                    if not (ins.address <= base_va + i < end):
                        continue
                    # found insn containing candidate byte i
                    for op in ins.operands:
                        if op.type != X86_OP_MEM:
                            continue
                        mem = op.mem
                        if mem.base and ins.reg_name(mem.base) == "rip":
                            tgt2 = ins.address + ins.size + int(mem.disp)
                            if tgt2 == slot_va:
                                resolved = ins
                                break
                    if resolved:
                        break
                if resolved:
                    break
            if resolved is None:
                continue
            ins = resolved
            mn = ins.mnemonic
            # classify
            if mn == "mov":
                # first operand is dest
                dst_op, src_op = ins.operands[0], ins.operands[1]
                if dst_op.type == X86_OP_MEM:
                    kind = "WRITER"
                    reg_num = src_op.reg if src_op.type == X86_OP_REG else None
                else:
                    kind = "READER"
                    reg_num = dst_op.reg if dst_op.type == X86_OP_REG else None
            elif mn == "lea":
                kind = "ADDRESS_TAKER"
                reg_num = ins.operands[0].reg if ins.operands[0].type == X86_OP_REG else None
            elif mn in ("cmp", "test"):
                kind = "READER"
                reg_num = None
            else:
                kind = f"OTHER_{mn}"
                reg_num = None

            dst_reg_name = None
            if kind == "WRITER":
                # we stored src reg name
                if ins.operands[1].type == X86_OP_REG:
                    dst_reg_name = ins.reg_name(ins.operands[1].reg)
            elif kind == "READER" and ins.operands[0].type == X86_OP_REG:
                dst_reg_name = ins.reg_name(ins.operands[0].reg)
            elif kind == "ADDRESS_TAKER" and ins.operands[0].type == X86_OP_REG:
                dst_reg_name = ins.reg_name(ins.operands[0].reg)

            out.append({
                "site_va": ins.address,
                "insn_len": ins.size,
                "kind": kind,
                "reg": dst_reg_name,
                "mnemonic": mn,
                "op_str": ins.op_str,
            })
    # dedup by site_va (keep longer insn)
    by_va = {}
    for r in out:
        v = r["site_va"]
        if v not in by_va or r["insn_len"] > by_va[v]["insn_len"]:
            by_va[v] = r
    # Prune overlapping decodes: if an insn at va_x covers bytes
    # [va_x .. va_x + insn_len_x), drop any later entry whose site_va
    # lies strictly inside that span (common when a 7-byte REX form at
    # va and a 6-byte form at va+1 both decode cleanly).
    sorted_vas = sorted(by_va.keys())
    kept = {}
    cover_end = -1
    for v in sorted_vas:
        if v < cover_end:
            # inside previous instruction's span - spurious
            continue
        kept[v] = by_va[v]
        cover_end = v + by_va[v]["insn_len"]
    return list(kept.values())


# ---------------------------------------------------------------------------
# Walk backward from writer to find source lea
# ---------------------------------------------------------------------------

def _reg_root(nm):
    base = {
        "al": "rax", "ax": "rax", "eax": "rax", "rax": "rax",
        "bl": "rbx", "bx": "rbx", "ebx": "rbx", "rbx": "rbx",
        "cl": "rcx", "cx": "rcx", "ecx": "rcx", "rcx": "rcx",
        "dl": "rdx", "dx": "rdx", "edx": "rdx", "rdx": "rdx",
        "sil": "rsi", "si": "rsi", "esi": "rsi", "rsi": "rsi",
        "dil": "rdi", "di": "rdi", "edi": "rdi", "rdi": "rdi",
        "bpl": "rbp", "bp": "rbp", "ebp": "rbp", "rbp": "rbp",
        "spl": "rsp", "sp": "rsp", "esp": "rsp", "rsp": "rsp",
    }
    if nm in base:
        return base[nm]
    for p in ("r8", "r9", "r10", "r11", "r12", "r13", "r14", "r15"):
        if nm == p or nm == p + "d" or nm == p + "w" or nm == p + "b":
            return p
    return nm


def find_writer_source_lea(pe: PE, writer, fns, fn_starts, window=256):
    enc = enclosing_fn(fns, fn_starts, writer["site_va"])
    start_va = max(pe.image_base, writer["site_va"] - window)
    if enc:
        start_va = max(enc[0], start_va)
    size = writer["site_va"] - start_va + writer["insn_len"]
    data = pe.read(start_va, size)
    if not data or not writer.get("reg"):
        return None
    src_reg = _reg_root(writer["reg"].lower())
    last_lea = None
    for ins in MD.disasm(data, start_va):
        if ins.address >= writer["site_va"]:
            break
        if ins.mnemonic == "lea" and len(ins.operands) == 2 \
                and ins.operands[0].type == X86_OP_REG \
                and ins.operands[1].type == X86_OP_MEM:
            mem = ins.operands[1].mem
            dst_name = (ins.reg_name(ins.operands[0].reg) or "").lower()
            if _reg_root(dst_name) == src_reg:
                if mem.base and ins.reg_name(mem.base) == "rip":
                    tgt = ins.address + ins.size + int(mem.disp)
                    last_lea = {"lea_va": ins.address, "obj_va": tgt}
                else:
                    last_lea = None
    return last_lea


# ---------------------------------------------------------------------------
# Vtable enumeration
# ---------------------------------------------------------------------------

def enum_vtable(pe: PE, vt_va: int, max_slots: int = 128):
    text = pe.section_by_name(".text")
    if not text:
        return []
    ts, te = text["va"], text["va"] + text["vsize"]
    out = []
    for i in range(max_slots):
        data = pe.read(vt_va + i * 8, 8)
        if len(data) != 8:
            break
        p = struct.unpack("<Q", data)[0]
        if not (ts <= p < te):
            break
        out.append({"idx": i, "off": i * 8, "fn_va": p})
    return out


# ---------------------------------------------------------------------------
# Classify a fn by head disasm
# ---------------------------------------------------------------------------

# patterns for call [reg+0x18]
_CALL_OFF18 = set()
for rm in range(8):
    if rm == 4:
        continue
    modrm = 0x50 | rm
    _CALL_OFF18.add(bytes([0xFF, modrm, 0x18]))
    _CALL_OFF18.add(bytes([0x41, 0xFF, modrm, 0x18]))


def fn_contains_call_off18(pe: PE, fn_start, fn_end):
    size = min(0x4000, max(0, fn_end - fn_start))
    if size <= 0:
        return 0
    data = pe.read(fn_start, size)
    hits = 0
    for pat in _CALL_OFF18:
        start = 0
        while True:
            idx = data.find(pat, start)
            if idx < 0:
                break
            hits += 1
            start = idx + 1
    return hits


def classify_slot_fn(pe: PE, fn_start, fn_end):
    """Return a short tag string based on head-disasm heuristics.

    Tags:
      "allocator"              head calls operator new / allocator
      "deallocator"            head calls operator delete
      "holder-register"        body references holder vtable or inserts into list
      "fire-dispatch"          body contains call [reg+0x18]
      "destructor"             tiny; mov to vtable + jmp to free
      "stub"                   <= 2 insns
      "ret-const"              returns small imm
      "unknown"
    """
    size = min(0x400, max(0, fn_end - fn_start))
    if size <= 0:
        return "unknown"
    data = pe.read(fn_start, size)
    # fire-dispatch quick check across whole body
    for pat in _CALL_OFF18:
        if pat in data:
            return "fire-dispatch"

    # disasm head
    head = []
    for ins in MD.disasm(data, fn_start):
        head.append(ins)
        if len(head) >= 12:
            break
    if not head:
        return "unknown"

    # stub
    if len(head) <= 3 and head[-1].mnemonic == "ret":
        # Heuristic: tiny function that just returns constant.
        for ins in head[:-1]:
            if ins.mnemonic in ("xor", "mov") and ins.operands:
                pass
        return "stub-or-const"

    # destructor: mov [rcx], vtable; jmp/call delete
    for ins in head[:4]:
        if ins.mnemonic == "mov" and len(ins.operands) == 2:
            dst = ins.operands[0]
            if dst.type == X86_OP_MEM and ins.operands[1].type == X86_OP_MEM:
                mem = ins.operands[1].mem
                if mem.base and ins.reg_name(mem.base) == "rip":
                    # mov [rcx], [rip+vt]
                    return "destructor"

    # allocator: jmp/call to malloc-like fn (opcode 0xE8/E9 head)
    # with small prolog
    first = head[0]
    if first.mnemonic in ("jmp", "call") and first.op_str:
        return "trampoline"

    # allocator pattern: sub rsp, imm; mov ecx, size; call
    if first.mnemonic == "sub" and "rsp" in first.op_str:
        for ins in head[1:6]:
            if ins.mnemonic == "mov" and "ecx" in ins.op_str and ins.operands and \
                    ins.operands[1].type == X86_OP_IMM:
                # looks like set size then call allocator
                for j in head[1:8]:
                    if j.mnemonic == "call":
                        return "allocator"

    # inc / dec of a qword (refcount increment)
    for ins in head[:4]:
        if ins.mnemonic in ("inc", "dec") and "qword" in ins.op_str:
            return "refcount"
        if ins.mnemonic == "lock":
            return "locked-op"

    return "unknown"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    dll = locate_dll()
    if dll is None:
        emit_blocked_md("EOSSDK-Win64-Shipping.dll not found")
        return _ret({}, "blocked", "EOSSDK-Win64-Shipping.dll not found")

    print(f"[+] loaded: {dll}", flush=True)
    pe = PE(dll)
    print(f"[+] image_base={pe.image_base:#x}", flush=True)

    data_sec = pe.section_by_name(".data")
    rdata_sec = pe.section_by_name(".rdata")
    text_sec  = pe.section_by_name(".text")
    rdata_start, rdata_end = rdata_sec["va"], rdata_sec["va"] + rdata_sec["vsize"]
    data_start, data_end = data_sec["va"], data_sec["va"] + data_sec["vsize"]
    text_start, text_end = text_sec["va"], text_sec["va"] + text_sec["vsize"]

    # 1. Function table
    print("[+] function table ...", flush=True)
    fns = build_function_table(pe)
    fn_starts = [f[0] for f in fns]
    print(f"    fns={len(fns)}", flush=True)

    # 2. Locate fn 0x180a305e0
    enc = enclosing_fn(fns, fn_starts, SIBLING_FN_VA)
    if enc is None:
        fn_start, fn_end = SIBLING_FN_VA, SIBLING_FN_VA + 0x400
        print(f"[!] no .pdata entry for {SIBLING_FN_VA:#x}; scanning 0x400 bytes", flush=True)
    else:
        fn_start, fn_end = enc
        print(f"[+] sibling fn {SIBLING_FN_VA:#x} body = [{fn_start:#x}..{fn_end:#x})", flush=True)

    # 3. Find [rip+0x2311558] inside the body
    hits = find_rip_rel_site(pe, fn_start, fn_end, RIP_REL_DISP)
    print(f"[+] rip+{RIP_REL_DISP:#x} hits in sibling fn body: {len(hits)}", flush=True)
    for h in hits:
        print(f"    @ {h['insn_va']:#x} {h['insn_str']}  ->  {h['target_va']:#x}", flush=True)

    if not hits:
        emit_blocked_md(f"no RIP-rel [rip+{RIP_REL_DISP:#x}] found in fn {SIBLING_FN_VA:#x}")
        return _ret({}, "blocked", "no rip-rel site found")

    secondary_slot_va = hits[0]["target_va"]
    print(f"[+] secondary manager slot VA = {secondary_slot_va:#x}", flush=True)
    print(f"    section = {pe.section_of_va(secondary_slot_va)}", flush=True)

    # 4. Enumerate writers / readers of that slot across entire DLL
    print(f"[+] scanning full DLL for refs to {secondary_slot_va:#x} ...", flush=True)
    refs = scan_rip_refs_to_slot(pe, secondary_slot_va)
    writers = [r for r in refs if r["kind"] == "WRITER"]
    readers = [r for r in refs if r["kind"] == "READER"]
    takers  = [r for r in refs if r["kind"] == "ADDRESS_TAKER"]
    others  = [r for r in refs if r["kind"].startswith("OTHER") or r["kind"] not in ("WRITER", "READER", "ADDRESS_TAKER")]
    print(f"    writers={len(writers)}, readers={len(readers)}, takers={len(takers)}, others={len(others)}", flush=True)

    # 5. Chase each writer's source lea to find object + vtable
    print("[+] chasing writer-source leas ...", flush=True)
    vt_by_writer = []
    for w in writers:
        lea = find_writer_source_lea(pe, w, fns, fn_starts)
        if not lea:
            vt_by_writer.append({"writer_va": w["site_va"], "lea_va": None,
                                 "obj_va": None, "vt_va": None, "mode": "no_lea"})
            continue
        obj = lea["obj_va"]
        sec = pe.section_of_va(obj)
        if sec == ".rdata":
            vt_by_writer.append({
                "writer_va": w["site_va"], "lea_va": lea["lea_va"],
                "obj_va": None, "vt_va": obj, "mode": "direct_vtable"})
        else:
            data8 = pe.read(obj, 8)
            if len(data8) == 8:
                vt = struct.unpack("<Q", data8)[0]
                if rdata_start <= vt < rdata_end:
                    vt_by_writer.append({
                        "writer_va": w["site_va"], "lea_va": lea["lea_va"],
                        "obj_va": obj, "vt_va": vt, "mode": "indirect_obj"})
                else:
                    vt_by_writer.append({
                        "writer_va": w["site_va"], "lea_va": lea["lea_va"],
                        "obj_va": obj, "vt_va": None,
                        "mode": "indirect_obj_novt"})
            else:
                vt_by_writer.append({
                    "writer_va": w["site_va"], "lea_va": lea["lea_va"],
                    "obj_va": obj, "vt_va": None, "mode": "indirect_obj_read_fail"})

    for v in vt_by_writer:
        vs = f"{v['vt_va']:#x}" if v["vt_va"] else "-"
        os_ = f"{v['obj_va']:#x}" if v["obj_va"] else "-"
        lv = f"{v['lea_va']:#x}" if v["lea_va"] else "-"
        print(f"    writer@{v['writer_va']:#x} lea@{lv} obj={os_} vt={vs} mode={v['mode']}", flush=True)

    vt_counter = Counter(v["vt_va"] for v in vt_by_writer if v["vt_va"])
    vt_va = None
    obj_va = None
    stored_mode = None
    if vt_counter:
        vt_va, _ = vt_counter.most_common(1)[0]
        for v in vt_by_writer:
            if v["vt_va"] == vt_va:
                obj_va = v["obj_va"]
                stored_mode = v["mode"]
                break
        obj_str = f"{obj_va:#x}" if obj_va else "?"
        print(f"[+] secondary singleton: obj={obj_str} vt={vt_va:#x}", flush=True)
    else:
        print("[!] could not resolve secondary vtable from writer-source leas", flush=True)

    # 6. Enumerate vtable
    vt_slots = []
    if vt_va:
        vt_slots = enum_vtable(pe, vt_va, max_slots=128)
        print(f"[+] secondary vtable slots: {len(vt_slots)}", flush=True)

    # Classify each slot
    for sl in vt_slots:
        encl = enclosing_fn(fns, fn_starts, sl["fn_va"])
        if encl:
            fs, fe = encl
        else:
            fs, fe = sl["fn_va"], sl["fn_va"] + 0x400
        sl["enclosing_fn"] = fs
        sl["fire_hits"] = fn_contains_call_off18(pe, fs, fe)
        sl["klass"] = classify_slot_fn(pe, fs, fe)

    # 7. Enumerate primary vtable for comparison
    primary_slots = enum_vtable(pe, PRIMARY_VT_VA, max_slots=128)
    primary_fn_set = set(s["fn_va"] for s in primary_slots)
    primary_by_off = {s["off"]: s["fn_va"] for s in primary_slots}

    # Compare slot-by-slot
    shared_offs = []
    identical_slots = []
    diff_slots = []
    for sl in vt_slots:
        off = sl["off"]
        pfn = primary_by_off.get(off)
        sl["primary_fn_va"] = pfn
        sl["slot_vs_primary"] = "ABSENT_IN_PRIMARY" if pfn is None else (
            "IDENTICAL" if pfn == sl["fn_va"] else "DIFFERENT")
        if pfn is not None:
            shared_offs.append(off)
            if pfn == sl["fn_va"]:
                identical_slots.append(off)
            else:
                diff_slots.append(off)

    secondary_fn_set = set(s["fn_va"] for s in vt_slots)
    shared_fns = secondary_fn_set & primary_fn_set
    print(f"[+] shared offsets with primary: {len(shared_offs)}", flush=True)
    print(f"[+] identical slots (same fn at same off): {len(identical_slots)}", flush=True)
    print(f"[+] different slots (same off, diff fn): {len(diff_slots)}", flush=True)
    print(f"[+] shared fn VAs anywhere: {len(shared_fns)}", flush=True)

    # Relationship heuristic
    if not vt_slots or not primary_slots:
        relation = "UNKNOWN"
    elif identical_slots and len(identical_slots) >= 0.6 * min(len(vt_slots), len(primary_slots)):
        relation = "SHARED_ROOT_OR_INHERITANCE"
    elif len(shared_fns) >= 1:
        relation = "RELATED_SIBLINGS"
    else:
        relation = "DISTINCT_HIERARCHIES"
    print(f"[+] relationship: {relation}", flush=True)

    # 8. Address-takers: find addresses stored of the slot (xref scan
    # already did ADDRESS_TAKER)
    singleton_refs = len(refs)

    # 9. Role note from slot classifications
    klass_counter = Counter(sl["klass"] for sl in vt_slots)
    fire_slot = None
    for sl in vt_slots:
        if sl["klass"] == "fire-dispatch":
            if fire_slot is None or sl["fire_hits"] > fire_slot["fire_hits"]:
                fire_slot = sl

    # 10. Emit json
    data_payload = {
        "dll": str(dll),
        "image_base": pe.image_base,
        "sibling_fn_va": SIBLING_FN_VA,
        "sibling_fn_body": {"start": fn_start, "end": fn_end},
        "rip_rel_disp": RIP_REL_DISP,
        "rip_rel_hits": [
            {"insn_va": h["insn_va"], "insn_str": h["insn_str"],
             "target_va": h["target_va"], "insn_len": h["insn_len"]}
            for h in hits],
        "secondary_slot_va": secondary_slot_va,
        "secondary_slot_section": pe.section_of_va(secondary_slot_va),
        "secondary_obj_va": obj_va,
        "secondary_vt_va": vt_va,
        "stored_mode": stored_mode,
        "writers": [_json_ref(r) for r in writers],
        "readers": [_json_ref(r) for r in readers],
        "takers":  [_json_ref(r) for r in takers],
        "others":  [_json_ref(r) for r in others],
        "writer_trace": [_json_vt(v) for v in vt_by_writer],
        "vt_slots": [_json_slot(s) for s in vt_slots],
        "primary_vt_va": PRIMARY_VT_VA,
        "primary_singleton": PRIMARY_SINGLE,
        "primary_slot_count": len(primary_slots),
        "shared_offsets_with_primary": shared_offs,
        "identical_slots_with_primary": identical_slots,
        "different_slots_with_primary": diff_slots,
        "shared_fn_vas_anywhere": [f"0x{x:x}" for x in sorted(shared_fns)],
        "relationship": relation,
        "klass_summary": dict(klass_counter),
        "fire_slot": _json_slot(fire_slot) if fire_slot else None,
        "counts": {
            "secondary_singleton_refs": singleton_refs,
            "secondary_writers": len(writers),
            "secondary_readers": len(readers),
            "secondary_takers": len(takers),
            "vtable_slots": len(vt_slots),
            "shared_slots_with_primary": len(identical_slots),
        },
    }
    if secondary_slot_va is not None:
        data_payload["secondary_slot_va_hex"] = f"0x{secondary_slot_va:x}"
    if obj_va:
        data_payload["secondary_obj_va_hex"] = f"0x{obj_va:x}"
    if vt_va:
        data_payload["secondary_vt_va_hex"] = f"0x{vt_va:x}"

    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(json.dumps(data_payload, indent=2), encoding="utf-8")

    # 11. Emit markdown
    emit_md(pe, dll, data_payload, vt_slots, primary_slots)

    counts = data_payload["counts"]
    role_note = _role_note(vt_slots, klass_counter, fire_slot, relation,
                           len(writers), len(readers))
    print(json.dumps(counts, indent=2), flush=True)
    status = "shipped" if vt_va and vt_slots else "partial"
    return {
        "counts": counts,
        "status": status,
        "notes": role_note,
    }


# ---------------------------------------------------------------------------
# serialization helpers
# ---------------------------------------------------------------------------

def _json_ref(r):
    out = dict(r)
    out["site_va"] = f"0x{r['site_va']:x}"
    return out


def _json_vt(v):
    out = dict(v)
    out["writer_va"] = f"0x{v['writer_va']:x}" if v["writer_va"] else None
    if v.get("lea_va"):
        out["lea_va"] = f"0x{v['lea_va']:x}"
    if v.get("obj_va"):
        out["obj_va"] = f"0x{v['obj_va']:x}"
    if v.get("vt_va"):
        out["vt_va"] = f"0x{v['vt_va']:x}"
    return out


def _json_slot(s):
    if s is None:
        return None
    return {
        "idx": s["idx"],
        "off": s["off"],
        "fn_va": f"0x{s['fn_va']:x}",
        "enclosing_fn": f"0x{s['enclosing_fn']:x}" if s.get("enclosing_fn") else None,
        "fire_hits": s.get("fire_hits", 0),
        "klass": s.get("klass"),
        "primary_fn_va": f"0x{s['primary_fn_va']:x}" if s.get("primary_fn_va") else None,
        "slot_vs_primary": s.get("slot_vs_primary"),
    }


def _role_note(vt_slots, klass_counter, fire_slot, relation, nw, nr):
    bits = [f"slots={len(vt_slots)}", f"W={nw}", f"R={nr}"]
    if klass_counter:
        klass_str = ",".join(f"{k}:{v}" for k, v in klass_counter.most_common())
        bits.append(f"klass=[{klass_str}]")
    if fire_slot:
        bits.append(f"FIRE@off{fire_slot['off']:#x}->{fire_slot['fn_va']:#x}"
                    f"({fire_slot['fire_hits']} call[reg+0x18])")
    bits.append(f"relation={relation}")
    # best-guess role
    if fire_slot:
        role = "SECONDARY_NOTIFY_FIRE_PATH"
    elif relation == "SHARED_ROOT_OR_INHERITANCE":
        role = "SIBLING_OR_DERIVED_OF_PRIMARY"
    else:
        role = "SPECIALIZED_SECONDARY_MANAGER"
    bits.append(f"role={role}")
    return "; ".join(bits)


# ---------------------------------------------------------------------------
# emit_md
# ---------------------------------------------------------------------------

def emit_blocked_md(reason):
    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text(
        f"# EOSSDK secondary notify-manager carve (Stage 49)\n\n"
        f"**Status:** BLOCKED\n\n**Reason:** {reason}\n",
        encoding="utf-8")


def emit_md(pe, dll, payload, vt_slots, primary_slots):
    L = []
    L.append("# EOSSDK secondary notify-manager carve (Stage 49)")
    L.append("")
    L.append(f"- source DLL: `{dll}`")
    L.append(f"- image base: `{pe.image_base:#x}`")
    L.append(f"- primary notify-manager singleton (Stage 40): `{PRIMARY_SINGLE:#x}`")
    L.append(f"- primary notify-manager vtable (Stage 40): `{PRIMARY_VT_VA:#x}`")
    L.append(f"- primary FIRE fn (Stage 40 slot off 0x20): `{PRIMARY_FIRE_FN:#x}`")
    L.append(f"- sibling fn (holder-iteration loop): `{SIBLING_FN_VA:#x}`")
    L.append(f"- [rip+disp] displacement: `{RIP_REL_DISP:#x}`")
    L.append("")

    L.append("## 1. RIP-relative resolution")
    L.append("")
    L.append(f"Scanned body of fn `{SIBLING_FN_VA:#x}` for `[rip+{RIP_REL_DISP:#x}]`:")
    L.append("")
    L.append("| insn VA | insn | target VA |")
    L.append("|---|---|---|")
    for h in payload["rip_rel_hits"]:
        L.append(f"| `{h['insn_va']:#x}` | `{h['insn_str']}` | `{h['target_va']:#x}` |")
    L.append("")
    L.append(f"=> **secondary manager .data slot VA: "
             f"`{payload['secondary_slot_va']:#x}`** "
             f"(section `{payload['secondary_slot_section']}`)")
    L.append("")

    L.append("## 2. Writers / Readers of the secondary slot")
    L.append("")
    L.append(f"- writers: **{len(payload['writers'])}**")
    L.append(f"- readers: **{len(payload['readers'])}**")
    L.append(f"- address-takers: **{len(payload['takers'])}**")
    L.append(f"- others (cmp/test/arith): **{len(payload['others'])}**")
    L.append("")
    if payload["writers"]:
        L.append("### 2a. Writers")
        L.append("| site VA | insn | reg |")
        L.append("|---|---|---|")
        for w in payload["writers"]:
            L.append(f"| `{w['site_va']}` | `{w['mnemonic']} {w['op_str']}` | `{w.get('reg')}` |")
        L.append("")

    if payload["writer_trace"]:
        L.append("### 2b. Writer-source LEA chase")
        L.append("| writer VA | lea VA | obj VA | vtable VA | mode |")
        L.append("|---|---|---|---|---|")
        for v in payload["writer_trace"]:
            L.append(f"| `{v['writer_va']}` | `{v.get('lea_va','-') or '-'}` "
                     f"| `{v.get('obj_va','-') or '-'}` "
                     f"| `{v.get('vt_va','-') or '-'}` | `{v['mode']}` |")
        L.append("")

    if payload["readers"][:60]:
        L.append("### 2c. Readers (first 60)")
        L.append("| site VA | insn | reg |")
        L.append("|---|---|---|")
        for r in payload["readers"][:60]:
            L.append(f"| `{r['site_va']}` | `{r['mnemonic']} {r['op_str']}` | `{r.get('reg')}` |")
        if len(payload["readers"]) > 60:
            L.append(f"| ... | _({len(payload['readers']) - 60} more)_ | |")
        L.append("")

    L.append("## 3. Secondary singleton object + vtable")
    L.append("")
    if payload["secondary_obj_va"]:
        L.append(f"- **object VA:** `{payload['secondary_obj_va']:#x}` "
                 f"(section `{pe.section_of_va(payload['secondary_obj_va'])}`)")
        L.append(f"- store layout: `{payload['stored_mode']}`  "
                 f"(`*(slot) = &obj; obj[0] = vtable`)")
    if payload["secondary_vt_va"]:
        L.append(f"- **vtable VA:** `{payload['secondary_vt_va']:#x}` "
                 f"(section `{pe.section_of_va(payload['secondary_vt_va'])}`)")
        L.append(f"- **vtable slot count:** {len(vt_slots)}")
    L.append("")

    L.append("## 4. Secondary vtable slot enumeration")
    L.append("")
    if vt_slots:
        L.append("| idx | off | fn VA | enc fn | fire hits | klass | primary fn @ same off | vs primary |")
        L.append("|---|---|---|---|---|---|---|---|")
        for sl in vt_slots:
            pfn = f"`{sl['primary_fn_va']:#x}`" if sl.get("primary_fn_va") else "-"
            efn = f"`{sl['enclosing_fn']:#x}`" if sl.get("enclosing_fn") else "-"
            L.append(f"| {sl['idx']} | `{sl['off']:#x}` | `{sl['fn_va']:#x}` "
                     f"| {efn} | {sl.get('fire_hits', 0)} | {sl.get('klass','-')} "
                     f"| {pfn} | {sl.get('slot_vs_primary','-')} |")
        L.append("")
    else:
        L.append("_(no slots resolved)_")
        L.append("")

    L.append("## 5. Comparison with primary vtable (Stage 40)")
    L.append("")
    L.append(f"- primary vtable VA: `{PRIMARY_VT_VA:#x}`  (slots: {len(primary_slots)})")
    L.append(f"- secondary vtable VA: "
             f"`{payload['secondary_vt_va']:#x}` "
             f"(slots: {len(vt_slots)})" if payload["secondary_vt_va"]
             else "- secondary vtable VA: _unresolved_")
    L.append(f"- shared offsets (both have a fn at the same offset): "
             f"**{len(payload['shared_offsets_with_primary'])}**")
    L.append(f"- IDENTICAL slots (same fn at same offset): "
             f"**{len(payload['identical_slots_with_primary'])}**")
    L.append(f"- DIFFERENT slots (same offset, diff fn): "
             f"**{len(payload['different_slots_with_primary'])}**")
    L.append(f"- shared fn VAs anywhere in both vtables: "
             f"**{len(payload['shared_fn_vas_anywhere'])}**")
    L.append(f"- inferred relationship: **{payload['relationship']}**")
    L.append("")

    L.append("## 6. Role summary")
    L.append("")
    L.append(f"- slot classification histogram: `{payload['klass_summary']}`")
    if payload["fire_slot"]:
        fs = payload["fire_slot"]
        L.append(f"- secondary FIRE slot: idx {fs['idx']} (off `{fs['off']:#x}`) "
                 f"-> fn `{fs['fn_va']}`, "
                 f"body contains **{fs['fire_hits']}** `call [reg+0x18]` sites")
    L.append("")
    L.append("The primary notify-manager's slot at offset `0x20` fans out via")
    L.append(f"fn `{PRIMARY_FIRE_FN:#x}` for one notify class, while its sibling")
    L.append(f"fn `{SIBLING_FN_VA:#x}` (offset 0x30 further in) hard-codes a")
    L.append(f"reference to this secondary manager at `[rip+{RIP_REL_DISP:#x}]`.")
    L.append("This gives the two-level hierarchy:")
    L.append("")
    L.append("```")
    L.append(f"  PRIMARY  singleton @ {PRIMARY_SINGLE:#x}")
    L.append(f"    -> vtable @ {PRIMARY_VT_VA:#x}  (top-level dispatch; 64 slots)")
    L.append(f"       -> sibling fn {SIBLING_FN_VA:#x} forwards to:")
    L.append(f"  SECONDARY slot @ {payload['secondary_slot_va']:#x}")
    if payload["secondary_obj_va"]:
        L.append(f"    -> obj @ {payload['secondary_obj_va']:#x}")
    if payload["secondary_vt_va"]:
        L.append(f"    -> vtable @ {payload['secondary_vt_va']:#x}  "
                 f"({len(vt_slots)} slots)")
    L.append("```")

    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")


def _ret(counts, status, notes):
    return {"counts": counts, "status": status, "notes": notes}


if __name__ == "__main__":
    r = main()
    print("STAGE49_DONE", json.dumps(r, default=str))
