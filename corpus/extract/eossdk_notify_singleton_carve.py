#!/usr/bin/env python3
"""Stage 29 — EOSSDK notify-manager singleton `0x182d41b68` carve.

Pins the layout of the notify-manager singleton:
    - All references to the singleton VA classified by instruction pattern
        * READER         `mov r64, qword ptr [rip+disp32]`
        * WRITER         `mov qword ptr [rip+disp32], r64`
        * ADDRESS_TAKER  `lea r64, [rip+disp32]`
    - For every READER, locate the first `call qword ptr [reg+off]` within 128
      bytes of the reader site (the singleton-method invocation).  Slot 0x10
      is the arena allocator (established in Stage 27); other slots are
      manager operations.
    - Walk the singleton's own vtable (via the first reader of the pattern
      `mov r64, [rip+disp32]` → `mov rax, [r64]` → `call [rax+off]`).
      Report N slots + head disassembly for each.
    - Find the FIRE path: a function that iterates over registered notify
      holders (`0x181bb55e8` vtable instances) and calls through `[holder+0x18]`.
      Scans singleton-vtable method bodies for a loop containing
      `call qword ptr [reg+0x18]`.
    - Extract the enclosing-function and argument-marshalling (writes to the
      `EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo` struct that is
      passed as the second argument to `[holder+0x18]`).

Outputs:
    C:/Users/user/Downloads/eac/EOSSDK_NOTIFY_MANAGER_SINGLETON.md
"""
from __future__ import annotations

import bisect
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

SINGLETON_VA = 0x182d41b68
HOLDER_VTABLE_VA = 0x181bb55e8  # from Stage 27 — invoked via [holder+0x18]

DLL_CANDIDATES = [
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_NOTIFY_MANAGER_SINGLETON.md")


# ---------------------------------------------------------------------------
# PE helpers
# ---------------------------------------------------------------------------

def locate_dll() -> Path:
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


MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


REG64 = {
    0: "rax", 1: "rcx", 2: "rdx", 3: "rbx",
    4: "rsp", 5: "rbp", 6: "rsi", 7: "rdi",
    8: "r8", 9: "r9", 10: "r10", 11: "r11",
    12: "r12", 13: "r13", 14: "r14", 15: "r15",
}


def reg_root(name: str) -> str:
    if not name:
        return name
    n = name.lower()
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
    if n in base:
        return base[n]
    for p in ("r8", "r9", "r10", "r11", "r12", "r13", "r14", "r15"):
        if n == p or n == p + "d" or n == p + "w" or n == p + "b":
            return p
    return n


# ---------------------------------------------------------------------------
# Scan for RIP-relative references to SINGLETON_VA
# ---------------------------------------------------------------------------

def find_rip_refs(pe: PE, target_va: int):
    """Scan all exec sections for RIP-relative references to `target_va`.

    Returns list of dicts:
        site_va, kind ("READER"|"WRITER"|"ADDRESS_TAKER"|"OTHER_RIP"),
        reg_num, insn_len, raw_bytes (hex), mnemonic, op_str
    """
    hits = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        # Find every RIP-relative encoding candidate: any byte sequence containing
        # a 32-bit displacement that resolves to target_va. The cheap way is to
        # scan for `disp32` where `insn_va + insn_len + disp32 == target_va`.
        # We disassemble around a sliding set of candidate addresses by brute-force
        # scanning for the 4-byte pattern `(target_va - (va + insn_len))` — but
        # we don't know insn_len. So: scan for every `ModRM=rip-relative` form.
        #
        # RIP-relative ModRM: mod=00, rm=101 → ModRM byte has low 3 = 5 and
        # top 2 (mod) = 00. So (modrm & 0xC7) == 0x05.
        # Look at bytes i..i+4 as ModRM candidate and probe insn_len via decode.

        # To be robust and fast, we scan for any 32-bit disp placed after a
        # ModRM-with-rip pattern by walking ModRM byte positions 1..5 bytes
        # into each candidate instruction. The easiest reliable approach is
        # to just disassemble the whole exec section linearly — but that's
        # O(code-size) and is fine here.

        # Linear sweep decode (not perfectly accurate at random boundaries,
        # but Capstone handles the common prefixes) is overkill. Instead, a
        # focused encoding scan is sufficient and much faster.

        # We implement explicit encodings for the three forms we care about:
        #   (A) REX? + 0x8B + ModRM(rip) + disp32           (mov r64, [rip+d])
        #   (B) REX? + 0x89 + ModRM(rip) + disp32           (mov [rip+d], r64)
        #   (C) REX? + 0x8D + ModRM(rip) + disp32           (lea r64, [rip+d])
        # ModRM byte = (reg<<3) | 0x05 and mod==00.
        # Instruction-length is:
        #   - no REX: 1 (opcode) + 1 (modrm) + 4 (disp32) = 6
        #   - with REX byte at i-1: 1 + 1 + 1 + 4 = 7
        #
        # We cover any REX prefix (0x40..0x4F) and also the 0x66 size override
        # (not relevant for 64-bit addressing semantics but seen occasionally).

        def _emit(site_va, reg_num, insn_len, opc, mnem, extra):
            hits.append({
                "site_va": site_va,
                "reg_num": reg_num,
                "insn_len": insn_len,
                "opcode": opc,
                "mnemonic": mnem,
                **extra,
            })

        L = len(raw)

        # ---- forms without REX (6 bytes) ----
        for i in range(0, L - 6):
            opc = raw[i]
            if opc not in (0x8B, 0x89, 0x8D):
                continue
            modrm = raw[i + 1]
            if (modrm & 0xC7) != 0x05:
                continue
            disp = struct.unpack_from("<i", raw, i + 2)[0]
            insn_va = base_va + i
            rip = insn_va + 6
            if rip + disp != target_va:
                continue
            reg = (modrm >> 3) & 7
            mnem = {0x8B: "mov", 0x89: "mov", 0x8D: "lea"}[opc]
            _emit(insn_va, reg, 6, opc, mnem,
                  {"rex": None, "size": 32, "insn_bytes": raw[i:i + 6].hex()})

        # ---- forms with REX (7 bytes) ----
        for i in range(1, L - 7):
            rex = raw[i]
            if rex < 0x40 or rex > 0x4F:
                continue
            opc = raw[i + 1]
            if opc not in (0x8B, 0x89, 0x8D):
                continue
            modrm = raw[i + 2]
            if (modrm & 0xC7) != 0x05:
                continue
            disp = struct.unpack_from("<i", raw, i + 3)[0]
            insn_va = base_va + i
            rip = insn_va + 7
            if rip + disp != target_va:
                continue
            reg = (modrm >> 3) & 7
            if rex & 0x04:  # REX.R
                reg |= 8
            mnem = {0x8B: "mov", 0x89: "mov", 0x8D: "lea"}[opc]
            # operand size: REX.W (0x08) means 64-bit
            size = 64 if (rex & 0x08) else 32
            _emit(insn_va, reg, 7, opc, mnem,
                  {"rex": rex, "size": size, "insn_bytes": raw[i:i + 7].hex()})

    # Dedup: a REX hit at insn_va and a non-REX hit at insn_va+1 are the same
    # encoding mis-read as two forms — prefer the REX (longer) form if both
    # resolve. Also drop duplicates on same VA preferring highest-bitness.
    by_va = {}
    for h in hits:
        va = h["site_va"]
        if va not in by_va:
            by_va[va] = h
        else:
            prev = by_va[va]
            if h["insn_len"] > prev["insn_len"]:
                by_va[va] = h
    # Suppress a 6-byte hit at VA+1 if a 7-byte REX hit at VA exists (same target).
    final = []
    sorted_vas = sorted(by_va.keys())
    vaset = set(sorted_vas)
    for va in sorted_vas:
        h = by_va[va]
        if h["insn_len"] == 6 and (va - 1) in vaset:
            prev = by_va[va - 1]
            if prev["insn_len"] == 7:
                continue
        final.append(h)

    # Classify
    for h in final:
        opc = h["opcode"]
        if opc == 0x8B:
            h["kind"] = "READER"
        elif opc == 0x89:
            h["kind"] = "WRITER"
        elif opc == 0x8D:
            h["kind"] = "ADDRESS_TAKER"
        else:
            h["kind"] = "OTHER_RIP"
        h["load_reg"] = REG64[h["reg_num"]]
    return final


# ---------------------------------------------------------------------------
# Function map (.pdata)
# ---------------------------------------------------------------------------

def build_function_starts(pe: PE):
    fns = []
    try:
        if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
            for entry in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
                start = pe.image_base + entry.struct.BeginAddress
                end = pe.image_base + entry.struct.EndAddress
                fns.append((start, end))
    except Exception as e:
        print(f"[!] exception-dir parse failed: {e}")
    fns.sort()
    return fns


def enclosing_function(fns, va):
    idx = bisect.bisect_right([f[0] for f in fns], va) - 1
    if idx < 0:
        return None
    s, e = fns[idx]
    if s <= va < e:
        return (s, e)
    return None


# ---------------------------------------------------------------------------
# Decode: walk forward from READER site, trace which reg holds the singleton
# pointer, find the first `call [reg+off]` or deref chain.
# ---------------------------------------------------------------------------

def trace_reader(pe: PE, site):
    """For a READER load `mov reg, [rip+disp32]` where `[rip+disp32]==&SINGLETON`,
    the loaded value is the pointer-to-singleton (`*SINGLETON == singleton_obj`).
    We want to find what the loaded reg is used for in the following window:
       - if `mov rax, [reg]` then `call [rax+off]` → VTABLE_CALL at `off`
       - if `call [reg+off]` → DIRECT_SLOT_CALL at `off`
       - if `mov [reg+off], ...` or `mov ..., [reg+off]` → FIELD_ACCESS at `off`
    """
    after_va = site["site_va"] + site["insn_len"]
    window = pe.read(after_va, 256)
    insns = list(MD.disasm(window, after_va))

    ptr_regs = {site["load_reg"]}   # registers currently holding *SINGLETON
    vt_regs = set()                 # registers holding [ptr] i.e. vtable pointer
    out = {
        "direct_calls": [],         # (va, slot_off) — call [ptr_reg + slot_off]
        "vtable_calls": [],         # (va, slot_off) — call [vt_reg + slot_off]
        "field_reads": [],          # (va, slot_off)
        "field_writes": [],         # (va, slot_off)
        "scanned_bytes": 0,
        "insn_tail": [],
    }

    bytes_scanned = 0
    for ins in insns:
        bytes_scanned += ins.size
        out["insn_tail"].append(f"{ins.address:x}: {ins.mnemonic} {ins.op_str}")
        mn = ins.mnemonic
        ops = ins.operands

        # call qword ptr [reg + disp]
        if mn in ("call", "jmp") and len(ops) == 1 and ops[0].type == X86_OP_MEM:
            mem = ops[0].mem
            base_name = ins.reg_name(mem.base) if mem.base else None
            if base_name:
                root = reg_root(base_name)
                if root in ptr_regs:
                    out["direct_calls"].append({"va": ins.address, "slot": mem.disp})
                    # calls typically clobber rax/rcx — stop tracking here
                    break
                if root in vt_regs:
                    out["vtable_calls"].append({"va": ins.address, "slot": mem.disp})
                    break

        # mov rax, [reg]  — grabbing vtable
        if mn == "mov" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_MEM:
            dst = reg_root(ins.reg_name(ops[0].reg))
            mem = ops[1].mem
            base_name = ins.reg_name(mem.base) if mem.base else None
            if base_name and reg_root(base_name) in ptr_regs \
                    and mem.disp == 0 and mem.index == 0:
                vt_regs.add(dst)
                continue
            # field read: mov r, [ptr_reg + off]
            if base_name and reg_root(base_name) in ptr_regs and mem.disp != 0:
                out["field_reads"].append({"va": ins.address, "slot": mem.disp, "dst": dst})

        # mov [reg+off], r
        if mn == "mov" and len(ops) == 2 \
                and ops[0].type == X86_OP_MEM and ops[1].type == X86_OP_REG:
            mem = ops[0].mem
            base_name = ins.reg_name(mem.base) if mem.base else None
            if base_name and reg_root(base_name) in ptr_regs:
                out["field_writes"].append({"va": ins.address, "slot": mem.disp})

        # mov reg, reg — propagate liveness
        if mn == "mov" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_REG:
            src = reg_root(ins.reg_name(ops[1].reg))
            dst = reg_root(ins.reg_name(ops[0].reg))
            if src in ptr_regs:
                ptr_regs.add(dst)
                continue
            if src in vt_regs:
                vt_regs.add(dst)
                continue
            # clobber
            ptr_regs.discard(dst)
            vt_regs.discard(dst)
            continue

        # catch other reg writes that clobber
        regs_read, regs_written = ins.regs_access()
        for r in regs_written:
            nm = ins.reg_name(r)
            if nm:
                root = reg_root(nm)
                ptr_regs.discard(root)
                vt_regs.discard(root)

        if bytes_scanned >= 128:
            break

    out["scanned_bytes"] = bytes_scanned
    return out


# ---------------------------------------------------------------------------
# Singleton vtable enumeration
# ---------------------------------------------------------------------------

def dump_vtable_slots(pe: PE, vt_va: int, max_slots: int = 64):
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


def disasm_head(pe: PE, fn_va: int, n_insns: int = 6):
    data = pe.read(fn_va, 96)
    out = []
    for ins in MD.disasm(data, fn_va):
        out.append(f"{ins.address:x}: {ins.mnemonic} {ins.op_str}")
        if len(out) >= n_insns:
            break
    return out


# ---------------------------------------------------------------------------
# FIRE path scan: inside a function body find `call qword ptr [reg + 0x18]`
# in a loop context (we don't model the loop formally — presence of the call
# is strong enough given the holder vtable context).
# ---------------------------------------------------------------------------

def scan_fire_path(pe: PE, fn_va: int, fn_end: int):
    """Return list of invocation sites inside [fn_va, fn_end) where a call
    through [reg + 0x18] occurs, along with preceding struct-build writes.
    """
    size = max(0, min(0x3000, fn_end - fn_va))
    if size == 0:
        return []
    data = pe.read(fn_va, size)
    insns = list(MD.disasm(data, fn_va))
    sites = []
    for i, ins in enumerate(insns):
        if ins.mnemonic != "call":
            continue
        ops = ins.operands
        if len(ops) != 1 or ops[0].type != X86_OP_MEM:
            continue
        mem = ops[0].mem
        base_name = ins.reg_name(mem.base) if mem.base else None
        if not base_name or mem.disp != 0x18:
            continue
        # Promising: call [reg+0x18]. Gather preceding writes that look like
        # they marshal a struct (writes to [rsp+x], [rdi], [rbp-x], [rbx+x] or
        # to a lea-ed local). Also capture the lea rdx, [...] (2nd arg) that
        # points at the info struct.
        prefix = insns[max(0, i - 40):i]
        marshal = []
        info_struct_base = None   # candidate base reg for the info struct
        # The ABI: rcx = client_data (callback's 1st arg = user data; holder[0x20]
        # loaded via `mov rcx, [reg+0x20]` or similar). rdx = info struct pointer.
        for p in prefix:
            po = p.op_str
            pm = p.mnemonic
            # look for lea rdx, [reg+disp]  OR  lea rdx, [rsp+disp]
            if pm == "lea" and po.startswith("rdx, "):
                info_struct_base = po
                marshal.append({"va": p.address, "role": "info_ptr", "insn": f"{pm} {po}"})
            # mov [rsp+N], ... / mov [rbp-N], ... / mov [<base>+N], ...
            if pm in ("mov", "movss", "movsd", "movq", "movaps", "movdqa", "movups",
                       "mov", "stos"):
                mem_write = False
                if len(p.operands) == 2 and p.operands[0].type == X86_OP_MEM:
                    mem_write = True
                if mem_write:
                    marshal.append({"va": p.address, "role": "struct_write",
                                    "insn": f"{pm} {po}"})
        sites.append({
            "call_va": ins.address,
            "info_struct_base": info_struct_base,
            "marshalling": marshal[-20:],  # last 20 struct-build writes
            "call_insn": f"{ins.mnemonic} {ins.op_str}",
        })
    return sites


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    dll = locate_dll()
    print(f"[+] loaded: {dll}")
    pe = PE(dll)
    sec_name = pe.section_of_va(SINGLETON_VA)
    print(f"[+] singleton VA 0x{SINGLETON_VA:x} is in section: {sec_name}")

    refs = find_rip_refs(pe, SINGLETON_VA)
    print(f"[+] {len(refs)} RIP-relative refs to singleton")
    bucket = Counter(r["kind"] for r in refs)
    for k, v in bucket.items():
        print(f"    {k}: {v}")

    fns = build_function_starts(pe)
    print(f"[+] {len(fns)} functions in .pdata")

    # For each READER, trace forward to find the first slot call.
    readers = [r for r in refs if r["kind"] == "READER"]
    writers = [r for r in refs if r["kind"] == "WRITER"]
    takers  = [r for r in refs if r["kind"] == "ADDRESS_TAKER"]

    reader_traces = []
    direct_slot_counts = Counter()
    vtable_slot_counts = Counter()
    for r in readers:
        t = trace_reader(pe, r)
        reader_traces.append((r, t))
        for d in t["direct_calls"]:
            direct_slot_counts[d["slot"]] += 1
        for v in t["vtable_calls"]:
            vtable_slot_counts[v["slot"]] += 1

    print("[+] reader direct-slot distribution (call [reg+off]):")
    for slot, n in sorted(direct_slot_counts.items()):
        tag = "arena-alloc (Stage27)" if slot == 0x10 else "manager-op"
        print(f"    +{slot:#x}  count={n}  [{tag}]")
    print("[+] reader vtable-slot distribution (call [vt+off]):")
    for slot, n in sorted(vtable_slot_counts.items()):
        print(f"    +{slot:#x}  count={n}")

    # The singleton stores a pointer at the VA (so *(SINGLETON) is the obj).
    # Grab the *value* at the singleton to find the obj's vtable at [obj].
    # NOTE: at rest in the DLL image (unloaded), the global is zero. We can't
    # dereference the pointer statically. Instead, reach the vtable through
    # the first construction/write site: a writer stores rax into the global.
    # Just prior, rax was obtained from a factory that stored its vtable. So
    # scan the writer's enclosing function backward for `lea vt_reg, [rip+VT]`
    # whose VT then gets written at `[rax]`.

    # Direct resolution: walk backward from each writer, find
    #   lea reg, [rip+disp_obj]   ; `reg` = singleton OBJECT VA
    #   mov [rip+disp_singleton], reg    ; <--- writer site
    # Then OBJECT.vtable = *OBJECT_VA.
    singleton_obj_va = None
    singleton_vt_candidates = []
    for w in writers:
        # Scan the 128 bytes preceding the writer for the matching lea.
        start_va = w["site_va"] - 128
        data = pe.read(start_va, 128 + w["insn_len"])
        # Find the lea that defines the register used as source of the writer
        src_reg = w["load_reg"]  # writer stores this reg into [rip+disp]
        insns = list(MD.disasm(data, start_va))
        last_lea_for_reg = None
        for ins in insns:
            if ins.address >= w["site_va"]:
                break
            if ins.mnemonic == "lea" and len(ins.operands) == 2 \
                    and ins.operands[0].type == X86_OP_REG \
                    and ins.operands[1].type == X86_OP_MEM:
                mem = ins.operands[1].mem
                base_name = ins.reg_name(mem.base) if mem.base else None
                if base_name == "rip":
                    tgt = ins.address + ins.size + mem.disp
                    reg = reg_root(ins.reg_name(ins.operands[0].reg))
                    if reg == src_reg:
                        last_lea_for_reg = {
                            "lea_va": ins.address,
                            "obj_va": tgt,
                            "obj_section": pe.section_of_va(tgt),
                        }
        if last_lea_for_reg:
            obj_va = last_lea_for_reg["obj_va"]
            # read obj[0] for vtable
            data8 = pe.read(obj_va, 8)
            if len(data8) == 8:
                vt_candidate = struct.unpack("<Q", data8)[0]
                sec = pe.section_of_va(vt_candidate)
                if sec in (".rdata",):
                    singleton_obj_va = obj_va
                    singleton_vt_candidates.append({
                        "writer_va": w["site_va"],
                        "store_insn_va": w["site_va"],
                        "obj_va": obj_va,
                        "vt_va": vt_candidate,
                        "store_insn": f"mov [rip+?], {src_reg}   ; stores &0x{obj_va:x}",
                    })

    # Pick the most common vtable VA among candidates.
    vt_va = None
    if singleton_vt_candidates:
        c = Counter(x["vt_va"] for x in singleton_vt_candidates)
        vt_va, _ = c.most_common(1)[0]
        print(f"[+] singleton object VA: 0x{singleton_obj_va:x}")
        print(f"[+] singleton vtable VA: 0x{vt_va:x} (seen {c[vt_va]}x)")

    # Fallback: if we still have nothing, walk the common slot-0x10 arena use
    # — but the task explicitly asks for the manager's own vtable. If we don't
    # find a classic constructor-side `mov [rax], lea_reg`, try another cue:
    # a vtable_call via `mov rax,[rcx]; call [rax+off]` seen in any reader
    # trace points at the singleton's vtable — but *per-call* we can't recover
    # the VA without data. Leave vt_va=None if unresolved.

    vt_slots = []
    if vt_va is not None:
        vt_slots = dump_vtable_slots(pe, vt_va, max_slots=64)
        for sl in vt_slots:
            sl["head"] = disasm_head(pe, sl["fn_va"], 6)

    # FIRE path: for each vtable method, scan body for `call [reg+0x18]`.
    fire_sites = []
    for sl in vt_slots:
        enc = enclosing_function(fns, sl["fn_va"])
        if not enc:
            continue
        fstart, fend = enc
        sites = scan_fire_path(pe, fstart, fend)
        for s in sites:
            s["vtable_slot_off"] = sl["off"]
            s["vtable_fn_va"] = sl["fn_va"]
            s["enclosing_fn"] = fstart
            fire_sites.append(s)

    # Also scan ALL functions in the DLL that *reference the holder vtable
    # 0x181bb55e8*. That's where notify-registration happens and where a
    # separate fire dispatcher may live. Broaden search: scan every function
    # that reads a notify-holder pointer and invokes [reg+0x18].
    #
    # Cheaper: scan every function that references singleton's arena +
    # scan every exec section for the raw pattern:
    #     FF 50 18   (call qword ptr [rax+0x18])
    #     FF 51 18   (call qword ptr [rcx+0x18])
    #     ... etc. 0xFF /2 ModRM=(mod=01, rm=0..7, reg=2)
    # that lives inside functions NOT yet captured.

    fire_sites_by_fn = defaultdict(list)
    for fs in fire_sites:
        fire_sites_by_fn[fs["enclosing_fn"]].append(fs)

    # Broad raw-pattern scan for call [reg+0x18]
    broad_fire = []
    text_sec = next((s for s in pe.sections if s["name"] == ".text"), None)
    if text_sec:
        raw = pe.image[text_sec["raw"]:text_sec["raw"] + min(text_sec["vsize"], text_sec["rsize"])]
        base_va = text_sec["va"]
        # ModRM for "call qword ptr [reg + disp8]": opcode 0xFF, ModRM = 01 010 rrr
        # So full byte: 0x50..0x57 (rrr = 0..7, but 0x54 means SIB follows).
        # We only care about disp8 = 0x18.
        # Also REX.B prefix case: 0x41 0xFF 0x50..0x57 — covers r8..r15.
        for i in range(0, len(raw) - 3):
            if raw[i] == 0xFF and raw[i + 1] in (0x50, 0x51, 0x52, 0x53, 0x55, 0x56, 0x57) \
                    and raw[i + 2] == 0x18:
                broad_fire.append({
                    "va": base_va + i,
                    "insn_bytes": raw[i:i + 3].hex(),
                    "modrm": raw[i + 1],
                })
            # REX prefix variants
            if i > 0 and raw[i - 1] in (0x40, 0x41, 0x44, 0x45, 0x48, 0x49, 0x4C, 0x4D) \
                    and raw[i] == 0xFF and raw[i + 1] in (0x50, 0x51, 0x52, 0x53, 0x55, 0x56, 0x57) \
                    and raw[i + 2] == 0x18:
                broad_fire.append({
                    "va": base_va + i - 1,
                    "insn_bytes": raw[i - 1:i + 3].hex(),
                    "modrm": raw[i + 1],
                    "rex": raw[i - 1],
                })

    # Cross-reference broad_fire sites against functions that also reference
    # SINGLETON_VA or the HOLDER_VTABLE_VA — those are the notify fire-path
    # candidates.
    singleton_fn_set = set()
    for r in refs:
        enc = enclosing_function(fns, r["site_va"])
        if enc:
            singleton_fn_set.add(enc[0])

    # Functions that reference 0x181bb55e8 (holder vtable). We don't scan
    # every byte; we just mark each reader site we already have the list for
    # (from Stage 27 we have 51 constructor refs — each inside a fn). For a
    # lightweight broad check we scan .text for 32-bit rip-rel refs to
    # 0x181bb55e8 using the same encoding scanner.
    holder_refs = find_rip_refs(pe, HOLDER_VTABLE_VA)
    holder_fn_set = set()
    for r in holder_refs:
        enc = enclosing_function(fns, r["site_va"])
        if enc:
            holder_fn_set.add(enc[0])

    # Build final fire_path list: broad_fire entries whose enclosing fn is in
    # (singleton_fn_set ∩ holder_fn_set) OR is one of our vtable methods.
    vtable_method_set = {sl["fn_va"] for sl in vt_slots}

    fire_path_final = []
    for bf in broad_fire:
        enc = enclosing_function(fns, bf["va"])
        if not enc:
            continue
        fstart = enc[0]
        touches_singleton = fstart in singleton_fn_set
        touches_holder = fstart in holder_fn_set
        is_vtable_method = fstart in vtable_method_set
        if touches_singleton or touches_holder or is_vtable_method:
            fire_path_final.append({
                "call_va": bf["va"],
                "enclosing_fn": fstart,
                "touches_singleton": touches_singleton,
                "touches_holder": touches_holder,
                "is_singleton_vtable_method": is_vtable_method,
                "insn_bytes": bf["insn_bytes"],
            })

    # For each fire_path_final entry, extract preceding struct build
    for fp in fire_path_final:
        fn = fp["enclosing_fn"]
        end = None
        for s, e in fns:
            if s == fn:
                end = e
                break
        if end is None:
            continue
        sites = scan_fire_path(pe, fn, end)
        fp["marshalling_sites"] = [s for s in sites if s["call_va"] == fp["call_va"]]

    # Unique fire-path functions (distinct enclosing fns)
    fire_path_fns = sorted({fp["enclosing_fn"] for fp in fire_path_final})

    # Representative fire-site VA (the one with the richest marshalling)
    representative_fire_va = None
    if fire_path_final:
        best = None
        for fp in fire_path_final:
            marshal = fp.get("marshalling_sites") or []
            score = sum(len(m.get("marshalling", [])) for m in marshal)
            if fp.get("touches_singleton") and fp.get("touches_holder"):
                score += 1000
            if fp.get("is_singleton_vtable_method"):
                score += 500
            if best is None or score > best[0]:
                best = (score, fp)
        if best:
            representative_fire_va = best[1]["call_va"]

    # Emit markdown
    emit_md(pe, dll, refs, bucket, readers, writers, takers,
            reader_traces, direct_slot_counts, vtable_slot_counts,
            singleton_vt_candidates, vt_va, vt_slots,
            fire_sites, fire_path_final, fire_path_fns,
            singleton_obj_va=singleton_obj_va)

    counts = {
        "singleton_refs": len(refs),
        "reader_calls": sum(len(t["direct_calls"]) + len(t["vtable_calls"]) for _, t in reader_traces),
        "writer_sites": len(writers),
        "vtable_slots": len(vt_slots),
        "fire_path_fns": len(fire_path_fns),
        "readers": len(readers),
        "address_takers": len(takers),
        "broad_fire_candidates": len(broad_fire),
        "fire_path_sites": len(fire_path_final),
    }
    print(json.dumps({
        "counts": counts,
        "singleton_object_va": f"0x{singleton_obj_va:x}" if singleton_obj_va else None,
        "singleton_vtable_va": f"0x{vt_va:x}" if vt_va else None,
        "fire_site_va": f"0x{representative_fire_va:x}" if representative_fire_va else None,
        "fire_path_fns": [f"0x{x:x}" for x in fire_path_fns[:16]],
        "output": str(OUTPUT_MD),
    }, indent=2, default=str))
    return counts, vt_va, representative_fire_va, fire_path_fns, singleton_obj_va


def emit_md(pe, dll, refs, bucket, readers, writers, takers,
            reader_traces, direct_slot_counts, vtable_slot_counts,
            singleton_vt_candidates, vt_va, vt_slots,
            fire_sites, fire_path_final, fire_path_fns,
            singleton_obj_va=None):
    L = []
    L.append("# EOSSDK notify-manager singleton `0x182d41b68` carve")
    L.append("")
    L.append(f"- source DLL: `{dll}`")
    L.append(f"- image base: `0x{pe.image_base:x}`")
    L.append(f"- singleton VA: `0x{SINGLETON_VA:x}` (section `{pe.section_of_va(SINGLETON_VA)}`)")
    L.append(f"- holder vtable VA (from Stage 27): `0x{HOLDER_VTABLE_VA:x}`")
    L.append("")
    L.append("## 1. Reference summary")
    L.append("")
    L.append("| class | count |")
    L.append("|---|---|")
    L.append(f"| READER (`mov r64, [rip+disp]`) | {bucket.get('READER', 0)} |")
    L.append(f"| WRITER (`mov [rip+disp], r64`) | {bucket.get('WRITER', 0)} |")
    L.append(f"| ADDRESS_TAKER (`lea r64, [rip+disp]`) | {bucket.get('ADDRESS_TAKER', 0)} |")
    L.append(f"| **total** | {len(refs)} |")
    L.append("")

    L.append("## 2. All singleton references")
    L.append("")
    L.append("| site VA | kind | reg | bytes | insn |")
    L.append("|---|---|---|---|---|")
    for r in sorted(refs, key=lambda x: x["site_va"]):
        L.append(f"| `0x{r['site_va']:x}` | {r['kind']} | {r['load_reg']} | `{r['insn_bytes']}` | `{r['mnemonic']} {r['load_reg']}, [rip+?]`→`0x{SINGLETON_VA:x}` |")
    L.append("")

    L.append("## 3. Reader → first call slot distribution")
    L.append("")
    L.append("For every `mov reg, [rip+disp]` reader of the singleton pointer, we walk up to 128 bytes forward tracking the reg's liveness and record the first `call qword ptr [reg+off]` (direct slot call) and any `call qword ptr [[reg]+off]` (vtable call).")
    L.append("")
    L.append("### 3a. Direct slot distribution `call [singleton_ptr + off]`")
    L.append("")
    L.append("| slot off | count | note |")
    L.append("|---|---|---|")
    for slot, n in sorted(direct_slot_counts.items()):
        tag = "arena allocator (Stage 27)" if slot == 0x10 else "manager-op"
        L.append(f"| `{slot:#x}` | {n} | {tag} |")
    L.append("")
    L.append("### 3b. Vtable-call slot distribution `mov rax,[singleton_ptr]; call [rax+off]`")
    L.append("")
    L.append("| slot off | count |")
    L.append("|---|---|")
    for slot, n in sorted(vtable_slot_counts.items()):
        L.append(f"| `{slot:#x}` | {n} |")
    L.append("")

    L.append("## 4. Per-reader traces")
    L.append("")
    for r, t in sorted(reader_traces, key=lambda x: x[0]["site_va"]):
        L.append(f"### site `0x{r['site_va']:x}` → `mov {r['load_reg']}, [rip+?]`")
        if t["direct_calls"]:
            dc = ", ".join(f"`call [{r['load_reg']}+{d['slot']:#x}]`@`0x{d['va']:x}`" for d in t["direct_calls"])
            L.append(f"- direct calls: {dc}")
        if t["vtable_calls"]:
            vc = ", ".join(f"`call [vt+{v['slot']:#x}]`@`0x{v['va']:x}`" for v in t["vtable_calls"])
            L.append(f"- vtable calls: {vc}")
        if t["field_reads"]:
            fr = ", ".join(f"`[+{f['slot']:#x}]→{f['dst']}`@`0x{f['va']:x}`" for f in t["field_reads"][:4])
            L.append(f"- field reads: {fr}")
        if t["field_writes"]:
            fw = ", ".join(f"`[+{f['slot']:#x}]`@`0x{f['va']:x}`" for f in t["field_writes"][:4])
            L.append(f"- field writes: {fw}")
        if not any([t["direct_calls"], t["vtable_calls"], t["field_reads"], t["field_writes"]]):
            L.append("- (no slot activity in 128-byte window)")
        L.append("")

    L.append("## 5. Singleton object & vtable")
    L.append("")
    if singleton_obj_va is not None:
        L.append(f"- singleton **object** VA: `0x{singleton_obj_va:x}` (section `{pe.section_of_va(singleton_obj_va)}`)")
        L.append(f"- the writer (`mov qword ptr [rip+disp], reg`) stores the lea'd address of this object into the singleton slot `0x{SINGLETON_VA:x}`")
        L.append(f"- `*(0x{SINGLETON_VA:x}) == 0x{singleton_obj_va:x}`  ← pointer-to-object pattern")
        L.append("")
    if vt_va is not None:
        L.append(f"Singleton vtable resolved via `*(obj)` = `0x{vt_va:x}` (section `{pe.section_of_va(vt_va)}`).")
        L.append("")
        L.append("| slot | offset | fn VA | head |")
        L.append("|---|---|---|---|")
        for sl in vt_slots:
            head_str = " ; ".join(sl.get("head", []))
            L.append(f"| [{sl['idx']}] | `{sl['off']:#04x}` | `0x{sl['fn_va']:x}` | `{head_str}` |")
        L.append("")
    else:
        L.append("No singleton vtable resolved statically — the constructor chain stores a vtable via a register path we did not match.")
        L.append("")

    if singleton_vt_candidates:
        L.append("### 5a. Vtable candidate stores (writer-side)")
        L.append("")
        L.append("| writer site | store insn site | stored vtable VA | insn |")
        L.append("|---|---|---|---|")
        for c in singleton_vt_candidates[:16]:
            L.append(f"| `0x{c['writer_va']:x}` | `0x{c['store_insn_va']:x}` | `0x{c['vt_va']:x}` | `{c['store_insn']}` |")
        L.append("")

    L.append("## 6. FIRE path — call `[holder+0x18]`")
    L.append("")
    if fire_path_final:
        L.append(f"Found **{len(fire_path_final)}** candidate `call qword ptr [reg+0x18]` sites inside functions that also touch the singleton and/or the holder vtable.")
        L.append("")
        L.append("| call VA | enc fn | touches singleton | touches holder vt | singleton vtable method | insn bytes |")
        L.append("|---|---|---|---|---|---|")
        for fp in fire_path_final[:64]:
            L.append(f"| `0x{fp['call_va']:x}` | `0x{fp['enclosing_fn']:x}` | {fp['touches_singleton']} | {fp['touches_holder']} | {fp['is_singleton_vtable_method']} | `{fp['insn_bytes']}` |")
        L.append("")
        L.append(f"Distinct enclosing functions: **{len(fire_path_fns)}** — " +
                 ", ".join(f"`0x{x:x}`" for x in fire_path_fns[:16]))
        if len(fire_path_fns) > 16:
            L.append(f" (+{len(fire_path_fns)-16} more)")
        L.append("")
    else:
        L.append("No `call [reg+0x18]` site found inside functions touching both the singleton and the holder vtable.")
        L.append("")

    L.append("## 7. Callback-info struct build sequence (per fire site)")
    L.append("")
    emitted = 0
    for fp in fire_path_final:
        marshals = fp.get("marshalling_sites") or []
        for ms in marshals:
            emitted += 1
            L.append(f"### fire site `0x{fp['call_va']:x}` in fn `0x{fp['enclosing_fn']:x}`")
            L.append("")
            L.append(f"- final call: `{ms['call_insn']}` at `0x{ms['call_va']:x}`")
            if ms.get("info_struct_base"):
                L.append(f"- info struct 2nd-arg lea (rdx): `{ms['info_struct_base']}`")
            L.append("- preceding struct writes (last 20):")
            L.append("")
            L.append("```")
            for m in ms["marshalling"]:
                L.append(f"  {m['va']:x}: {m['insn']}")
            L.append("```")
            L.append("")
            if emitted >= 32:
                break
        if emitted >= 32:
            break

    L.append("## 8. Writer sites (singleton initializer)")
    L.append("")
    L.append("| site VA | reg | insn bytes |")
    L.append("|---|---|---|")
    for w in writers:
        L.append(f"| `0x{w['site_va']:x}` | {w['load_reg']} | `{w['insn_bytes']}` |")
    L.append("")

    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")
    print(f"[+] wrote {OUTPUT_MD}")


if __name__ == "__main__":
    main()
