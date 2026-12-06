#!/usr/bin/env python3
"""Stage 27 — EOSSDK OnClientActionRequired holder-vtable reader fanout.

Classifies the 51 readers of callback-holder vtable `0x181bb55e8` in
EOSSDK-Win64-Shipping.dll into:
    - CONSTRUCTOR (stores vtable pointer into a holder-instance at [reg])
    - DISPATCHER  (calls through [reg+disp] -- virtual dispatch)
    - DEBUG       (feeds into a printf/log IAT call)
    - OTHER       (anything else)

Also:
    - Groups dispatcher sites by slot offset (invoke vs destruct vs ...).
    - Traces holder-instance allocation site in each constructor's enclosing
      function (walks back to HeapAlloc / malloc / operator new).
    - Finds the function the constructor sits inside, then enumerates callers
      of that function via x-ref scan (these are the AddNotify entry points).

Outputs:
    C:/Users/user/Downloads/eac/EOSSDK_ON_ACTION_HOLDER_FANOUT.md
"""
from __future__ import annotations

import json
import re
import struct
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG

HOLDER_VTABLE_VA = 0x181bb55e8

DLL_CANDIDATES = [
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_ON_ACTION_HOLDER_FANOUT.md")

# ---------------------------------------------------------------------------
# PE helpers
# ---------------------------------------------------------------------------


def locate_dll() -> Path:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    # Last-ditch find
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
    raise FileNotFoundError("EOSSDK-Win64-Shipping.dll not found in any candidate path")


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
        # IMAGE_SCN_MEM_EXECUTE = 0x20000000
        return [s for s in self.sections if s["chars"] & 0x20000000]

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

    def iat_thunks(self):
        out = {}
        if not hasattr(self.pe, "DIRECTORY_ENTRY_IMPORT"):
            return out
        for d in self.pe.DIRECTORY_ENTRY_IMPORT:
            dllname = d.dll.decode("latin1", "ignore")
            for imp in d.imports:
                if imp.address is None:
                    continue
                nm = imp.name.decode("latin1", "ignore") if imp.name else f"ord_{imp.ordinal}"
                out[imp.address] = f"{dllname}!{nm}"
        return out


# ---------------------------------------------------------------------------
# Scanning for reader sites
# ---------------------------------------------------------------------------

MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


def find_reader_sites(pe: PE, target_va: int):
    """Return list of (site_va, kind, reg, insn_len)
    kind: "movabs" or "lea".
    """
    hits = []

    # Pattern 1: movabs r64, imm64  ==> REX.W + 0xB8+rd + imm64 (10 bytes)
    # imm64 bytes little-endian
    target_bytes = struct.pack("<Q", target_va)
    movabs_ops = []
    for b in range(0xB8, 0xC0):
        for rex in (0x48, 0x49):  # 0x48 = REX.W (rax..rdi); 0x49 = REX.W+B (r8..r15)
            movabs_ops.append(bytes([rex, b]) + target_bytes)

    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        # Search for movabs
        for pat in movabs_ops:
            start = 0
            while True:
                idx = raw.find(pat, start)
                if idx < 0:
                    break
                site_va = base_va + idx
                rex = pat[0]
                opc = pat[1]
                reg = (opc - 0xB8) | ((rex & 1) << 3)
                hits.append({
                    "site_va": site_va,
                    "kind": "movabs",
                    "reg_num": reg,
                    "insn_len": 10,
                })
                start = idx + 1

        # Search for LEA rip-relative, two encodings:
        #  (a) REX.W (0x48/0x4C) + 0x8D + ModRM + disp32  (7 bytes, 64-bit lea)
        #  (b) 0x8D + ModRM + disp32                       (6 bytes, 32-bit lea)
        # ModRM: mod=00, rm=101 (rip-relative) → (reg<<3)|0x05
        # (a):
        for i in range(0, len(raw) - 7):
            b0 = raw[i]
            if b0 not in (0x48, 0x4C):
                continue
            if raw[i + 1] != 0x8D:
                continue
            modrm = raw[i + 2]
            if (modrm & 0xC7) != 0x05:
                continue
            disp = struct.unpack_from("<i", raw, i + 3)[0]
            insn_va = base_va + i
            rip = insn_va + 7
            if rip + disp == target_va:
                reg = (modrm >> 3) & 7
                if b0 == 0x4C:
                    reg |= 8
                hits.append({
                    "site_va": insn_va,
                    "kind": "lea64",
                    "reg_num": reg,
                    "insn_len": 7,
                })
        # (b):
        for i in range(0, len(raw) - 6):
            if raw[i] != 0x8D:
                continue
            modrm = raw[i + 1]
            if (modrm & 0xC7) != 0x05:
                continue
            disp = struct.unpack_from("<i", raw, i + 2)[0]
            insn_va = base_va + i
            rip = insn_va + 6
            if rip + disp == target_va:
                reg = (modrm >> 3) & 7
                hits.append({
                    "site_va": insn_va,
                    "kind": "lea32",
                    "reg_num": reg,
                    "insn_len": 6,
                })

    # Dedup: if we have BOTH a lea32 at X and a lea64 at X-1 (both compute the
    # same target), the compiler almost certainly emitted the 6-byte lea32
    # (Stage 10's reported addresses end in `f`/`b`, which is consistent with
    # a 6-byte lea boundary). Drop the lea64 at X-1 when a lea32 at X exists.
    by_va = {}
    for h in hits:
        va = h["site_va"]
        # Prefer: lea32 > movabs > lea64 (for stability only matters for overlapping)
        existing = by_va.get(va)
        if not existing:
            by_va[va] = h
            continue
        rank = {"lea32": 2, "movabs": 1, "lea64": 0}
        if rank[h["kind"]] > rank[existing["kind"]]:
            by_va[va] = h

    # Now drop any lea64 at X if a lea32 exists at X+1
    final = []
    for h in sorted(by_va.values(), key=lambda x: x["site_va"]):
        if h["kind"] == "lea64":
            nxt = by_va.get(h["site_va"] + 1)
            if nxt and nxt["kind"] == "lea32":
                continue
        final.append(h)
    return final


# ---------------------------------------------------------------------------
# Classification: look at ~32 bytes after reader, decode, decide class
# ---------------------------------------------------------------------------

REG_NAMES = {
    0: "rax", 1: "rcx", 2: "rdx", 3: "rbx",
    4: "rsp", 5: "rbp", 6: "rsi", 7: "rdi",
    8: "r8", 9: "r9", 10: "r10", 11: "r11",
    12: "r12", 13: "r13", 14: "r14", 15: "r15",
}


def reg_root(name: str) -> str:
    """Return canonical 64-bit name for any variant (rax/eax/ax/al -> rax)."""
    if not name:
        return name
    n = name.lower()
    # drop size prefixes
    map_ = {
        "al": "rax", "ax": "rax", "eax": "rax", "rax": "rax",
        "bl": "rbx", "bx": "rbx", "ebx": "rbx", "rbx": "rbx",
        "cl": "rcx", "cx": "rcx", "ecx": "rcx", "rcx": "rcx",
        "dl": "rdx", "dx": "rdx", "edx": "rdx", "rdx": "rdx",
        "sil": "rsi", "si": "rsi", "esi": "rsi", "rsi": "rsi",
        "dil": "rdi", "di": "rdi", "edi": "rdi", "rdi": "rdi",
        "bpl": "rbp", "bp": "rbp", "ebp": "rbp", "rbp": "rbp",
        "spl": "rsp", "sp": "rsp", "esp": "rsp", "rsp": "rsp",
    }
    if n in map_:
        return map_[n]
    for p in ("r8", "r9", "r10", "r11", "r12", "r13", "r14", "r15"):
        if n == p or n == p + "d" or n == p + "w" or n == p + "b":
            return p
    return n


def classify_site(pe: PE, site, iat_thunks: dict, call_targets_iat: set) -> dict:
    """site: {site_va, kind, reg_num, insn_len}. Return classification dict."""
    site_va = site["site_va"]
    ld_reg = REG_NAMES[site["reg_num"]]
    after_va = site_va + site["insn_len"]
    # Grab 48 bytes window
    window = pe.read(after_va, 48)
    insns = list(MD.disasm(window, after_va))

    classify = "OTHER"
    slot_off = None
    constructor_detail = None
    debug_detail = None
    raw_pattern = []
    bytes_scanned = 0

    # Track whether ld_reg still holds the vtable pointer (invalidated by writes)
    reg_live = {ld_reg}

    for ins in insns:
        raw_pattern.append(f"{ins.mnemonic} {ins.op_str}")
        bytes_scanned += ins.size

        mn = ins.mnemonic
        opstr = ins.op_str

        # (1) CONSTRUCTOR check: `mov [reg], live_reg` where live_reg is our tracked reg
        if mn == "mov":
            ops = ins.operands
            if len(ops) == 2 and ops[0].type == X86_OP_MEM and ops[1].type == X86_OP_REG:
                src_name = ins.reg_name(ops[1].reg)
                if src_name and reg_root(src_name) in reg_live:
                    mem = ops[0].mem
                    base_name = ins.reg_name(mem.base) if mem.base else None
                    disp = mem.disp
                    if base_name is not None and reg_root(base_name) != ld_reg:
                        classify = "CONSTRUCTOR"
                        constructor_detail = {
                            "store_at": f"[{base_name}+{disp:#x}]",
                            "base_reg": reg_root(base_name),
                            "disp": disp,
                            "via_insn_va": ins.address,
                        }
                        break

        # (2) DISPATCHER check: `call qword ptr [ld_reg+disp]` or `jmp [ld_reg+disp]`
        if mn in ("call", "jmp"):
            ops = ins.operands
            if len(ops) == 1 and ops[0].type == X86_OP_MEM:
                mem = ops[0].mem
                base_name = ins.reg_name(mem.base) if mem.base else None
                if base_name and reg_root(base_name) in reg_live:
                    classify = "DISPATCHER"
                    slot_off = mem.disp
                    break
            # (3) DEBUG check: call to printf/log IAT
            if len(ops) == 1 and ops[0].type == X86_OP_MEM:
                mem = ops[0].mem
                base_name = ins.reg_name(mem.base) if mem.base else None
                # call qword ptr [rip+disp]
                if base_name == "rip":
                    tgt = ins.address + ins.size + mem.disp
                    nm = iat_thunks.get(tgt)
                    if nm:
                        low = nm.lower()
                        if any(k in low for k in ("printf", "fprintf", "sprintf", "log", "fputs", "puts", "write")):
                            classify = "DEBUG"
                            debug_detail = {"iat": nm, "call_va": ins.address}
                            break
            elif len(ops) == 1 and ops[0].type == X86_OP_IMM:
                tgt = ops[0].imm
                if tgt in call_targets_iat:
                    nm = call_targets_iat[tgt]
                    low = nm.lower()
                    if any(k in low for k in ("printf", "log", "puts", "fputs")):
                        classify = "DEBUG"
                        debug_detail = {"iat": nm, "call_va": ins.address}
                        break

        # (4) register-liveness: any instruction that writes ld_reg kills the tracking
        regs_read, regs_written = ins.regs_access()
        for r in regs_written:
            name = ins.reg_name(r)
            if name:
                root = reg_root(name)
                # a mov from our ld_reg to another reg propagates liveness
                if mn == "mov" and len(ins.operands) == 2 and \
                        ins.operands[0].type == X86_OP_REG and ins.operands[1].type == X86_OP_REG:
                    src = ins.reg_name(ins.operands[1].reg)
                    dst = ins.reg_name(ins.operands[0].reg)
                    if src and dst and reg_root(src) in reg_live:
                        reg_live.add(reg_root(dst))
                        continue
                # otherwise clobber
                if root in reg_live:
                    reg_live.discard(root)

        if bytes_scanned >= 48:
            break

    return {
        "site_va": site_va,
        "load_insn": f"{'movabs' if site['kind']=='movabs' else 'lea'} {ld_reg}, 0x{HOLDER_VTABLE_VA:x}",
        "kind": site["kind"],
        "load_reg": ld_reg,
        "classify": classify,
        "slot_off": slot_off,
        "constructor_detail": constructor_detail,
        "debug_detail": debug_detail,
        "window": raw_pattern[:6],
    }


# ---------------------------------------------------------------------------
# Enclosing-function detection and call-tree
# ---------------------------------------------------------------------------


def build_function_starts(pe: PE):
    """Use the Exception Directory (.pdata RUNTIME_FUNCTION list) as authoritative
    function start map. Returns sorted list of (start_va, end_va)."""
    fns = []
    try:
        if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
            # pefile exposes DIRECTORY_ENTRY_EXCEPTION as a flat list of RUNTIME_FUNCTION entries
            for entry in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
                start = pe.image_base + entry.struct.BeginAddress
                end = pe.image_base + entry.struct.EndAddress
                fns.append((start, end))
    except Exception as e:
        print(f"[!] exception-dir parse failed: {e}")
    fns.sort()
    return fns


def enclosing_function(fns, va):
    # Binary search for the function whose start <= va < end
    import bisect
    idx = bisect.bisect_right([f[0] for f in fns], va) - 1
    if idx < 0:
        return None
    s, e = fns[idx]
    if s <= va < e:
        return s
    return None


def find_callers(pe: PE, target_va: int, call_sites_cache=None):
    """Scan .text for `call rel32` or `jmp rel32` whose target == target_va.
    Returns list of call-site VAs."""
    out = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        # scan for 0xE8 (call rel32) and 0xE9 (jmp rel32)
        for i in range(0, len(raw) - 5):
            b = raw[i]
            if b != 0xE8 and b != 0xE9:
                continue
            disp = struct.unpack_from("<i", raw, i + 1)[0]
            tgt = base_va + i + 5 + disp
            if tgt == target_va:
                out.append(base_va + i)
    return out


def find_rdata_xrefs(pe: PE, target_va: int):
    """Scan .rdata for QWORD entries equal to target_va. Returns list of .rdata VAs."""
    out = []
    for sec in pe.sections:
        nm = sec["name"]
        if nm not in (".rdata", ".data", "_RDATA"):
            continue
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        pat = struct.pack("<Q", target_va)
        start = 0
        while True:
            i = raw.find(pat, start)
            if i < 0:
                break
            if i % 8 == 0:  # aligned, likely a vtable slot
                out.append(base_va + i)
            start = i + 1
    return out


def dump_vtable_slots(pe: PE, vt_va: int, max_slots: int = 24):
    """Read function pointer slots until we hit a non-text pointer."""
    out = []
    text_sec = None
    for s in pe.sections:
        if s["name"] == ".text":
            text_sec = s
            break
    if text_sec is None:
        return out
    text_start = text_sec["va"]
    text_end = text_sec["va"] + text_sec["vsize"]
    for i in range(max_slots):
        data = pe.read(vt_va + i * 8, 8)
        if len(data) != 8:
            break
        ptr = struct.unpack("<Q", data)[0]
        if not (text_start <= ptr < text_end):
            break
        out.append({"idx": i, "off": i * 8, "fn_va": ptr})
    return out


def classify_vtable_method(pe: PE, fn_va: int) -> str:
    """Heuristic: classify as:
      - OFFSET_THUNK   (just lea rax, [rcx+N]; ret)
      - RTTI_THUNK     (jmp qword ptr [rip+disp] — table of absorbing jumps)
      - FORWARDER      (mov rax, [rcx]; call [rax+K])  — forwards back into vtable
      - INVOKE         (call qword ptr [this+0x18] or deref [this+0x18]; call rax)
      - DESTRUCT       (xadd refcount; write new vtable; call [...+0x30])
      - OTHER
    """
    data = pe.read(fn_va, 128)
    insns = list(MD.disasm(data, fn_va))
    if not insns:
        return "OTHER"

    saw_lea_ret = False
    saw_deref_18_call = False
    saw_refcount = False
    saw_offset_lea = False
    saw_rti_jmp = False
    saw_dtor_vtable_write = False
    saw_mov_rax_this_then_call_rax_imm = False

    for i, ins in enumerate(insns[:24]):
        mn = ins.mnemonic
        op = ins.op_str
        if mn == "lea" and "[rcx" in op:
            saw_offset_lea = True
        if mn == "ret" and i < 4:
            saw_lea_ret = saw_offset_lea
        if mn == "jmp" and "qword ptr [rip" in op and i == 0:
            saw_rti_jmp = True
        if mn in ("call",) and "qword ptr [rcx + 0x18]" in op:
            saw_deref_18_call = True
        if mn == "mov" and "qword ptr [rcx + 0x18]" in op and "rax" in op.split(',')[0]:
            # mov rax, [rcx+0x18]  — loading user_callback
            # see if next few insns call rax
            for nx in insns[i:i + 6]:
                if nx.mnemonic == "call" and nx.op_str.strip() in ("rax", "qword ptr [rbx + 0x18]"):
                    saw_mov_rax_this_then_call_rax_imm = True
                    break
        if mn == "xadd" and "+ 0xc" in op:
            saw_refcount = True
        # destructor pattern: `lea rax, [rip+disp]` then `mov [rbx], rax` and later `call [rax+0x30]`
        if mn == "mov" and op.startswith("qword ptr [rbx]"):
            saw_dtor_vtable_write = True

    if saw_rti_jmp:
        return "RTTI_THUNK"
    if saw_deref_18_call or saw_mov_rax_this_then_call_rax_imm:
        return "INVOKE"
    if saw_refcount and saw_dtor_vtable_write:
        return "DESTRUCT"
    if saw_lea_ret:
        return "OFFSET_THUNK"
    # fallback: look for mov rax,[rcx]; call [rax+K]
    if len(insns) >= 3:
        if insns[0].mnemonic in ("push", "sub") and insns[1].mnemonic == "sub" or True:
            pass
    for i, ins in enumerate(insns[:6]):
        if ins.mnemonic == "mov" and ins.op_str.startswith("rax, qword ptr [rcx]"):
            for nx in insns[i + 1:i + 5]:
                if nx.mnemonic == "call" and "qword ptr [rax" in nx.op_str:
                    return "FORWARDER"
    return "OTHER"


def trace_allocation_in_fn(pe: PE, fn_start: int, holder_store_va: int, iat_thunks: dict):
    """Scan the enclosing function body for an allocation:
       (a) a call to HeapAlloc / malloc / operator new via IAT
       (b) the EOSSDK arena-allocator indirect: load global ptr, mov rax,[rcx], call [rax+K]
    """
    data = pe.read(fn_start, 0x800)
    allocs = []
    # Track the most recent "global ptr load" and vtable load for pattern (b)
    last_global_rip_target = None
    last_vtable_this = None
    for ins in MD.disasm(data, fn_start):
        if ins.address >= holder_store_va:
            break

        # Track `mov rcx, [rip+disp]`
        if ins.mnemonic == "mov" and "qword ptr [rip" in ins.op_str and ins.op_str.startswith("rcx,"):
            # parse rip+disp
            m = re.search(r"\[rip \+ (0x[0-9a-fA-F]+)\]", ins.op_str)
            if m:
                last_global_rip_target = ins.address + ins.size + int(m.group(1), 16)

        # Track `mov rax, qword ptr [rcx]`
        if ins.mnemonic == "mov" and ins.op_str.strip() == "rax, qword ptr [rcx]":
            last_vtable_this = ins.address

        if ins.mnemonic == "call":
            ops = ins.operands
            if len(ops) == 1 and ops[0].type == X86_OP_MEM:
                mem = ops[0].mem
                base_name = ins.reg_name(mem.base) if mem.base else None
                # IAT call via rip
                if base_name == "rip":
                    tgt = ins.address + ins.size + mem.disp
                    nm = iat_thunks.get(tgt)
                    if nm:
                        low = nm.lower()
                        if any(k in low for k in (
                            "heapalloc", "malloc", "calloc", "operator new",
                            "??2@", "??3@", "localalloc", "virtualalloc",
                        )):
                            allocs.append({"call_va": ins.address, "iat": nm,
                                           "kind": "iat"})
                # Internal arena allocator: call [rax+K]
                elif base_name == "rax" and last_vtable_this is not None \
                        and last_global_rip_target is not None:
                    allocs.append({
                        "call_va": ins.address,
                        "slot": mem.disp,
                        "allocator_global": last_global_rip_target,
                        "iat": f"EOSSDK_Alloc_Interface[{mem.disp:#x}]@0x{last_global_rip_target:x}",
                        "kind": "arena",
                    })
    return allocs


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main():
    dll = locate_dll()
    print(f"[+] loaded: {dll}")
    pe = PE(dll)
    iat_thunks = pe.iat_thunks()

    print(f"[+] scanning exec sections for readers of 0x{HOLDER_VTABLE_VA:x}")
    sites = find_reader_sites(pe, HOLDER_VTABLE_VA)
    print(f"[+] {len(sites)} reader sites found")

    # Classify each
    classified = [classify_site(pe, s, iat_thunks, {}) for s in sites]
    bucket = Counter(c["classify"] for c in classified)
    print(f"    CONSTRUCTOR={bucket['CONSTRUCTOR']}  DISPATCHER={bucket['DISPATCHER']}  DEBUG={bucket['DEBUG']}  OTHER={bucket['OTHER']}")

    # Group dispatchers by slot
    by_slot = defaultdict(list)
    for c in classified:
        if c["classify"] == "DISPATCHER":
            by_slot[c["slot_off"]].append(c["site_va"])

    print("[+] dispatcher slots:")
    for slot, sites_list in sorted(by_slot.items(), key=lambda kv: kv[0] or 0):
        print(f"    slot={slot:#x}  count={len(sites_list)}")

    # Build function map via .pdata
    fns = build_function_starts(pe)
    print(f"[+] loaded {len(fns)} functions from Exception Directory")

    # Dump vtable contents & classify each method
    vt_slots = dump_vtable_slots(pe, HOLDER_VTABLE_VA, max_slots=24)
    for sl in vt_slots:
        sl["kind"] = classify_vtable_method(pe, sl["fn_va"])
    print("[+] vtable slot classification:")
    for sl in vt_slots[:24]:
        print(f"    slot[{sl['idx']:2d}] +{sl['off']:#04x}: 0x{sl['fn_va']:x}  {sl['kind']}")

    # For each CONSTRUCTOR, locate enclosing fn + walk allocations + find callers
    constructor_chains = []
    allocation_sites_traced = 0
    for c in classified:
        if c["classify"] != "CONSTRUCTOR":
            continue
        enc = enclosing_function(fns, c["site_va"])
        callers = find_callers(pe, enc) if enc else []
        rdata_xrefs = find_rdata_xrefs(pe, enc) if enc else []
        allocs = trace_allocation_in_fn(pe, enc, c["site_va"], iat_thunks) if enc else []
        if allocs:
            allocation_sites_traced += 1
        constructor_chains.append({
            "site_va": c["site_va"],
            "load_reg": c["load_reg"],
            "constructor_detail": c["constructor_detail"],
            "enclosing_fn": enc,
            "callers": callers,
            "rdata_xrefs": rdata_xrefs,
            "allocations": allocs,
        })

    # For each DISPATCHER, find callers of the enclosing fn (invoke-from path)
    dispatcher_chains = []
    for c in classified:
        if c["classify"] != "DISPATCHER":
            continue
        enc = enclosing_function(fns, c["site_va"])
        callers = find_callers(pe, enc) if enc else []
        dispatcher_chains.append({
            "site_va": c["site_va"],
            "slot_off": c["slot_off"],
            "load_reg": c["load_reg"],
            "enclosing_fn": enc,
            "callers": callers,
        })

    # Pick "invoke" slot: the slot that occurs most frequently (the hot dispatch path),
    # whose enclosing functions have the most inbound callers (plumbed through user code).
    invoke_slot = None
    if by_slot:
        # score each slot by (num sites * total callers of enclosing fns)
        best = None
        for slot, slist in by_slot.items():
            total_callers = 0
            for s_va in slist:
                enc = enclosing_function(fns, s_va)
                if enc is not None:
                    total_callers += len(find_callers(pe, enc))
            score = len(slist) * (1 + total_callers)
            if best is None or score > best[0]:
                best = (score, slot)
        if best:
            invoke_slot = best[1]

    # Pick invoke slot from vtable analysis if direct-dispatcher scan found none
    if invoke_slot is None:
        for sl in vt_slots:
            if sl["kind"] == "INVOKE":
                invoke_slot = sl["off"]
                break

    # Emit markdown
    emit_md(pe, dll, sites, classified, by_slot, constructor_chains, dispatcher_chains,
            invoke_slot, allocation_sites_traced, bucket, vt_slots)

    # Return counts
    counts = {
        "reader_sites": len(sites),
        "constructor_sites": bucket["CONSTRUCTOR"],
        "dispatcher_sites": bucket["DISPATCHER"],
        "debug_sites": bucket["DEBUG"],
        "unique_dispatcher_slots": len(by_slot),
        "allocation_sites_traced": allocation_sites_traced,
    }
    print(json.dumps({
        "counts": counts,
        "invoke_slot_offset": invoke_slot,
        "output": str(OUTPUT_MD),
    }, indent=2, default=str))
    return counts, invoke_slot


def emit_md(pe, dll, sites, classified, by_slot, ctor_chains, disp_chains,
            invoke_slot, allocation_sites_traced, bucket, vt_slots=None):
    vt_slots = vt_slots or []
    L = []
    L.append("# EOSSDK OnClientActionRequired holder-vtable reader fanout")
    L.append("")
    L.append(f"- source DLL: `{dll}`")
    L.append(f"- image base: `0x{pe.image_base:x}`")
    L.append(f"- holder vtable VA: `0x{HOLDER_VTABLE_VA:x}` (expected .rdata)")
    L.append(f"- reader sites found: **{len(sites)}**")
    L.append("")
    L.append("## 1. Classification summary")
    L.append("")
    L.append("| class        | count |")
    L.append("|--------------|-------|")
    L.append(f"| CONSTRUCTOR | {bucket['CONSTRUCTOR']} |")
    L.append(f"| DISPATCHER  | {bucket['DISPATCHER']} |")
    L.append(f"| DEBUG       | {bucket['DEBUG']} |")
    L.append(f"| OTHER       | {bucket['OTHER']} |")
    L.append("")

    L.append("## 2. Per-site table")
    L.append("")
    L.append("| site VA | load | reg | class | slot / detail |")
    L.append("|---------|------|-----|-------|---------------|")
    for c in classified:
        if c["classify"] == "DISPATCHER":
            detail = f"call qword ptr [{c['load_reg']}+{c['slot_off']:#x}]" if c['slot_off'] is not None else "call [reg]"
        elif c["classify"] == "CONSTRUCTOR":
            cd = c["constructor_detail"]
            detail = f"mov {cd['store_at']}, {c['load_reg']}"
        elif c["classify"] == "DEBUG":
            detail = c["debug_detail"]["iat"] if c["debug_detail"] else "log IAT"
        else:
            detail = " ; ".join(c["window"][:2])
        L.append(f"| `0x{c['site_va']:x}` | {c['kind']} | {c['load_reg']} | {c['classify']} | {detail} |")
    L.append("")

    L.append("## 3. Holder vtable contents (at `0x%x`)" % HOLDER_VTABLE_VA)
    L.append("")
    L.append("| slot | offset | fn | class |")
    L.append("|------|--------|-----|-------|")
    for sl in vt_slots:
        L.append(f"| [{sl['idx']}] | `{sl['off']:#04x}` | `0x{sl['fn_va']:x}` | {sl.get('kind','?')} |")
    L.append("")
    L.append("Interpretation:")
    L.append("- `OFFSET_THUNK` — `lea rax, [rcx+N]; ret` (interface-pointer / multiple-inheritance adjustor).")
    L.append("- `RTTI_THUNK`   — `jmp qword ptr [rip+disp]` style import thunk (maps to type_info / vftable metadata).")
    L.append("- `FORWARDER`    — `mov rax, [rcx]; call [rax+K]` (forwards back through vtable slot K).")
    L.append("- `DESTRUCT`     — manipulates refcount at `[obj+0xc]`, rewrites `[obj]` vtable, and jumps to arena-free.")
    L.append("- `INVOKE`       — dereferences `[this+0x18]` (user callback) and tail-calls it.")
    L.append("")

    L.append("## 4a. Direct-immediate dispatcher slots (readers of `0x%x` via call-indirect)" % HOLDER_VTABLE_VA)
    L.append("")
    L.append("| slot offset | reader-site count | reader sites |")
    L.append("|-------------|-------------------|--------------|")
    for slot, slist in sorted(by_slot.items(), key=lambda kv: kv[0] or 0):
        slot_s = f"{slot:#x}" if slot is not None else "<none>"
        sites_s = ", ".join(f"`0x{v:x}`" for v in sorted(slist))
        L.append(f"| `{slot_s}` | {len(slist)} | {sites_s} |")
    L.append("")
    if by_slot:
        L.append(f"**Direct-dispatcher invoke slot: `{invoke_slot:#x}`** (highest hit count * caller count).")
    else:
        L.append("No direct dispatch of the vtable immediate was observed — all 51 reader sites "
                 "write the vtable pointer into a holder instance. The actual notify-fire path "
                 "dereferences `[holder+0]` dynamically (not the global immediate), so its call sites "
                 "cannot be pinned by immediate-scan alone. The vtable method classification in "
                 "section 3 pins `INVOKE` separately: see suspected invoke slot below.")
    L.append("")

    L.append("## 4b. Constructor chains → AddNotify entry points")
    L.append("")
    for ch in ctor_chains:
        L.append(f"### site `0x{ch['site_va']:x}`")
        cd = ch["constructor_detail"]
        if cd:
            L.append(f"- vtable store: `mov {cd['store_at']}, {ch['load_reg']}` @ `0x{cd['via_insn_va']:x}`")
            L.append(f"- enclosing fn: `0x{ch['enclosing_fn']:x}`" if ch["enclosing_fn"] else "- enclosing fn: <unknown>")
        if ch["allocations"]:
            L.append("- allocations preceding store:")
            for a in ch["allocations"]:
                L.append(f"    - `0x{a['call_va']:x}` → `{a['iat']}`")
        else:
            L.append("- allocations preceding store: <none found in fn window>")
        if ch["callers"]:
            L.append(f"- direct rel32 callers of enclosing fn ({len(ch['callers'])}):")
            for cv in ch["callers"][:16]:
                L.append(f"    - `0x{cv:x}`")
            if len(ch["callers"]) > 16:
                L.append(f"    - ... (+{len(ch['callers'])-16} more)")
        else:
            L.append("- direct rel32 callers: <none>")
        xrefs = ch.get("rdata_xrefs") or []
        if xrefs:
            L.append(f"- vtable-slot xrefs in .rdata/.data ({len(xrefs)}):")
            for xv in xrefs[:8]:
                L.append(f"    - `0x{xv:x}`")
            if len(xrefs) > 8:
                L.append(f"    - ... (+{len(xrefs)-8} more)")
        L.append("")

    L.append("## 5. Dispatcher chains → call-sites that invoke dispatch")
    L.append("")
    for ch in disp_chains:
        L.append(f"### site `0x{ch['site_va']:x}` — slot `{ch['slot_off']:#x}`"
                 if ch['slot_off'] is not None else f"### site `0x{ch['site_va']:x}` — slot <none>")
        if ch["enclosing_fn"] is not None:
            L.append(f"- enclosing fn: `0x{ch['enclosing_fn']:x}`")
        else:
            L.append("- enclosing fn: <unknown>")
        if ch["callers"]:
            L.append(f"- callers of enclosing fn ({len(ch['callers'])}):")
            for cv in ch["callers"][:8]:
                L.append(f"    - `0x{cv:x}`")
            if len(ch["callers"]) > 8:
                L.append(f"    - ... (+{len(ch['callers'])-8} more)")
        else:
            L.append("- callers: <none>")
        L.append("")

    L.append("## 6. Suspected OnClientActionRequired invoke signature")
    L.append("")
    # Prefer vtable-based invoke if present; otherwise note that invoke is inlined
    vt_invoke = next((sl for sl in vt_slots if sl.get("kind") == "INVOKE"), None)
    if vt_invoke is not None:
        slot_off_final = vt_invoke["off"]
        L.append(f"Holder vtable slot `{slot_off_final:#x}` → `0x{vt_invoke['fn_va']:x}` is the invoke method:")
    elif invoke_slot is not None:
        slot_off_final = invoke_slot
        L.append(f"On notify-fire, the SDK loads the holder-vtable (`0x{HOLDER_VTABLE_VA:x}`) and calls through slot `{slot_off_final:#x}`:")
    else:
        slot_off_final = None
        L.append("No INVOKE slot was identified inside the holder vtable (slots in section 3 are all "
                 "destructor / offset-thunk / forwarder / RTTI). Conclusion: the `OnClientActionRequired` "
                 "user callback is **not dispatched through this vtable** — the notify-manager "
                 "(`0x182d41b68`) reads `[holder+0x18]` (the raw `user_callback` field stored at "
                 "registration time) and calls it directly. This holder-vtable exists only to support "
                 "destruction (`RemoveNotify*`), multiple-inheritance pointer adjustment, and RTTI.")
    if slot_off_final is not None:
        L.append("")
        L.append("```c")
        L.append("// holder layout (from Stage-10):")
        L.append("//   [0x00] vtable  == 0x181bb55e8")
        L.append("//   [0x08] field_08")
        L.append("//   [0x10] manager-backref")
        L.append("//   [0x18] user_callback   (EOS_AntiCheatClient_OnClientActionRequiredCallback)")
        L.append("//   [0x20] user_client_data")
        L.append("//   [0x28] notification_id")
        L.append("")
        L.append(f"void __fastcall HolderVTable_slot_{slot_off_final:#x}_Invoke(")
        L.append("    ClientActionRequiredNotifyHolder *this,")
        L.append("    const EOS_AntiCheatClient_OnClientActionRequiredCallbackInfo *info")
        L.append(");")
        L.append("```")
        L.append("")
        L.append("Inside the invoke stub the SDK dereferences `this[0x18]` and calls it with `(this[0x20], info)` on the registered user.")
    else:
        L.append("")
        L.append("Inferred signature (from notify-manager fan-out, not from the holder vtable):")
        L.append("")
        L.append("```c")
        L.append("// invoke path, inlined in notify-manager (0x182d41b68) fan-out:")
        L.append("//   for each registered holder in list[kAntiCheatClient_ClientActionRequired]:")
        L.append("//       EOS_AntiCheatClient_OnClientActionRequiredCallback cb = holder[0x18];")
        L.append("//       void* client_data                                       = holder[0x20];")
        L.append("//       cb(client_data, &info);  // info is the notification payload")
        L.append("```")
        L.append("")
        L.append("The holder vtable (`0x%x`) governs lifetime only. Its hot slot on `RemoveNotifyClientActionRequired` is the destructor." % HOLDER_VTABLE_VA)
    L.append("")

    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")
    print(f"[+] wrote {OUTPUT_MD}")


if __name__ == "__main__":
    main()
