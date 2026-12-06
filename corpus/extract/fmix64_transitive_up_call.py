#!/usr/bin/env python3
"""
Stage 19 — fmix64 transitive up-call-graph trace.

Stage 12 established that all 41 direct callers of fmix64 helpers have a
*symbolic* rcx at the call-site (rcx is loaded from an upstream register,
not an immediate / rip-relative lea). The actual preimage source lives
further up the call tree.

This stage walks the reverse call graph UP to depth 4 and at every level
attempts to classify the rcx dataflow source at each caller's call-site to
the next level down. Any `lea rcx, [rip+disp32]` resolving into .rdata to a
printable C-string, any `mov rcx, imm64` with a plausible string address,
or any `mov rcx, qword ptr [rip+disp32]` whose dereferenced qword is itself
an ASCII pointer — those recover the preimage.

Each recovered string is hashed via both:
  (a) MurmurHash3_x64_128 (seed 0) — full 128-bit (h1, h2)
  (b) fmix64 of the first 8 little-endian bytes (Stage 12 shortcut).

Hits are cross-referenced against:
  - 1,059 "noise" imm64s from FMIX64_NAME_HASHES.txt
  - 115 TLV class_ids from DRIVER_TLV_CLASSES_119.md (12-bit IDs)
  - 24 AntiCheat.* event names from SVC_ANTICHEAT_EVENT_NAMES.md

Writes FMIX64_PREIMAGES_RECOVERED.md.
"""
from __future__ import annotations

import os
import re
import struct
import sys
import time
from collections import Counter, defaultdict, deque
from typing import Any, Dict, List, Optional, Set, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_IMM, X86_OP_MEM, X86_OP_REG,
    X86_REG_RCX, X86_REG_ECX, X86_REG_CX, X86_REG_CL, X86_REG_CH,
    X86_REG_RDX, X86_REG_EDX, X86_REG_DX, X86_REG_DL, X86_REG_DH,
    X86_REG_R8, X86_REG_R8D, X86_REG_R8W, X86_REG_R8B,
    X86_REG_R9, X86_REG_R9D, X86_REG_R9W, X86_REG_R9B,
    X86_REG_RAX, X86_REG_EAX, X86_REG_AX, X86_REG_AL, X86_REG_AH,
    X86_REG_RIP,
)

DRIVER = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
HASH_LIST_TXT = r"C:\Users\user\Downloads\eac\FMIX64_NAME_HASHES.txt"
TLV_MD        = r"C:\Users\user\Downloads\eac\DRIVER_TLV_CLASSES_119.md"
EVENT_MD      = r"C:\Users\user\Downloads\eac\SVC_ANTICHEAT_EVENT_NAMES.md"
OUT_MD        = r"C:\Users\user\Downloads\eac\FMIX64_PREIMAGES_RECOVERED.md"

IMAGE_SCN_MEM_EXECUTE = 0x20000000
BFS_MAX_DEPTH = 4
BACKWARD_WINDOW = 0x100
CHAIN_MAX_HOPS = 10

# Register families — we primarily track rcx (1st arg) but also propagate
# through mov chains like `mov rcx, rax` by following rax, etc.
RCX_FAMILY = {X86_REG_RCX, X86_REG_ECX, X86_REG_CX, X86_REG_CL, X86_REG_CH}
RDX_FAMILY = {X86_REG_RDX, X86_REG_EDX, X86_REG_DX, X86_REG_DL, X86_REG_DH}
R8_FAMILY  = {X86_REG_R8,  X86_REG_R8D, X86_REG_R8W, X86_REG_R8B}
R9_FAMILY  = {X86_REG_R9,  X86_REG_R9D, X86_REG_R9W, X86_REG_R9B}
RAX_FAMILY = {X86_REG_RAX, X86_REG_EAX, X86_REG_AX,  X86_REG_AL,  X86_REG_AH}

ARG_FAMILIES = {
    "rcx": RCX_FAMILY,
    "rdx": RDX_FAMILY,
    "r8":  R8_FAMILY,
    "r9":  R9_FAMILY,
    "rax": RAX_FAMILY,
}


# -------------------------------------------------------- MurmurHash3 x64 128 + fmix64


def fmix64(x: int) -> int:
    x &= 0xFFFFFFFFFFFFFFFF
    x ^= x >> 33
    x = (x * 0xFF51AFD7ED558CCD) & 0xFFFFFFFFFFFFFFFF
    x ^= x >> 33
    x = (x * 0xC4CEB9FE1A85EC53) & 0xFFFFFFFFFFFFFFFF
    x ^= x >> 33
    return x


def _rotl64(x: int, r: int) -> int:
    return ((x << r) | (x >> (64 - r))) & 0xFFFFFFFFFFFFFFFF


def murmurhash3_x64_128(data: bytes, seed: int = 0) -> Tuple[int, int]:
    c1 = 0x87C37B91114253D5
    c2 = 0x4CF5AD432745937F
    h1 = seed & 0xFFFFFFFFFFFFFFFF
    h2 = seed & 0xFFFFFFFFFFFFFFFF
    nblocks = len(data) // 16
    for i in range(nblocks):
        k1, k2 = struct.unpack_from("<QQ", data, i * 16)
        k1 = (k1 * c1) & 0xFFFFFFFFFFFFFFFF
        k1 = _rotl64(k1, 31)
        k1 = (k1 * c2) & 0xFFFFFFFFFFFFFFFF
        h1 ^= k1
        h1 = _rotl64(h1, 27)
        h1 = (h1 + h2) & 0xFFFFFFFFFFFFFFFF
        h1 = (h1 * 5 + 0x52DCE729) & 0xFFFFFFFFFFFFFFFF
        k2 = (k2 * c2) & 0xFFFFFFFFFFFFFFFF
        k2 = _rotl64(k2, 33)
        k2 = (k2 * c1) & 0xFFFFFFFFFFFFFFFF
        h2 ^= k2
        h2 = _rotl64(h2, 31)
        h2 = (h2 + h1) & 0xFFFFFFFFFFFFFFFF
        h2 = (h2 * 5 + 0x38495AB5) & 0xFFFFFFFFFFFFFFFF
    tail = data[nblocks * 16:]
    k1 = 0
    k2 = 0
    tl = len(tail)
    if tl >= 15: k2 ^= tail[14] << 48
    if tl >= 14: k2 ^= tail[13] << 40
    if tl >= 13: k2 ^= tail[12] << 32
    if tl >= 12: k2 ^= tail[11] << 24
    if tl >= 11: k2 ^= tail[10] << 16
    if tl >= 10: k2 ^= tail[9]  << 8
    if tl >=  9:
        k2 ^= tail[8]
        k2 = (k2 * c2) & 0xFFFFFFFFFFFFFFFF
        k2 = _rotl64(k2, 33)
        k2 = (k2 * c1) & 0xFFFFFFFFFFFFFFFF
        h2 ^= k2
    if tl >= 8: k1 ^= tail[7] << 56
    if tl >= 7: k1 ^= tail[6] << 48
    if tl >= 6: k1 ^= tail[5] << 40
    if tl >= 5: k1 ^= tail[4] << 32
    if tl >= 4: k1 ^= tail[3] << 24
    if tl >= 3: k1 ^= tail[2] << 16
    if tl >= 2: k1 ^= tail[1] << 8
    if tl >= 1:
        k1 ^= tail[0]
        k1 = (k1 * c1) & 0xFFFFFFFFFFFFFFFF
        k1 = _rotl64(k1, 31)
        k1 = (k1 * c2) & 0xFFFFFFFFFFFFFFFF
        h1 ^= k1
    h1 ^= len(data)
    h2 ^= len(data)
    h1 = (h1 + h2) & 0xFFFFFFFFFFFFFFFF
    h2 = (h2 + h1) & 0xFFFFFFFFFFFFFFFF
    h1 = fmix64(h1)
    h2 = fmix64(h2)
    h1 = (h1 + h2) & 0xFFFFFFFFFFFFFFFF
    h2 = (h2 + h1) & 0xFFFFFFFFFFFFFFFF
    return h1, h2


# -------------------------------------------------------- PE helpers


def load_pe():
    raw = open(DRIVER, "rb").read()
    pe = pefile.PE(DRIVER, fast_load=False)
    pe.parse_data_directories()
    base = pe.OPTIONAL_HEADER.ImageBase
    sections = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("ascii", "ignore")
        va_s = base + s.VirtualAddress
        vsz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        va_e = va_s + vsz
        raw_s = s.PointerToRawData
        raw_e = raw_s + s.SizeOfRawData
        exec_ = bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)
        sections.append(dict(name=name, va_s=va_s, va_e=va_e,
                             raw_s=raw_s, raw_e=raw_e, exec=exec_))
    return raw, pe, base, sections


def va_to_off(sections, va: int) -> Optional[int]:
    for s in sections:
        if s["va_s"] <= va < s["va_e"]:
            off = s["raw_s"] + (va - s["va_s"])
            if off < s["raw_e"]:
                return off
            return None
    return None


def va_to_section(sections, va: int):
    for s in sections:
        if s["va_s"] <= va < s["va_e"]:
            return s
    return None


def read_u64(raw: bytes, off: Optional[int]) -> Optional[int]:
    if off is None or off < 0 or off + 8 > len(raw):
        return None
    return struct.unpack_from("<Q", raw, off)[0]


def read_cstring(raw: bytes, sections, va: int, max_len: int = 256):
    off = va_to_off(sections, va)
    if off is None:
        return None, False
    end = min(off + max_len, len(raw))
    chunk = raw[off:end]
    nul = chunk.find(b"\x00")
    if nul >= 0:
        chunk = chunk[:nul]
    if not chunk:
        return b"", False
    printable = all(32 <= b < 127 or b in (9, 10, 13) for b in chunk)
    return chunk, printable and len(chunk) >= 2


def is_rdata_va(sections, va: int) -> bool:
    s = va_to_section(sections, va)
    return s is not None and s["name"] in (".rdata", "RDATA", ".data")


# -------------------------------------------------------- .pdata


def parse_runtime_functions(pe, base: int):
    out = []
    try:
        entries = pe.DIRECTORY_ENTRY_EXCEPTION
    except AttributeError:
        return out
    for e in entries:
        s = e.struct
        beg = base + s.BeginAddress
        end = base + s.EndAddress
        out.append((beg, end))
    out.sort(key=lambda t: t[0])
    return out


def enclosing_function(rt_funcs, va: int) -> Optional[int]:
    lo, hi = 0, len(rt_funcs)
    while lo < hi:
        mid = (lo + hi) // 2
        beg, end = rt_funcs[mid]
        if va < beg:
            hi = mid
        elif va >= end:
            lo = mid + 1
        else:
            return beg
    return None


# -------------------------------------------------------- M1 / noise pool


M1_LINE_RE = re.compile(r"^(0x[0-9a-fA-F]+)\s+priors=")


def load_m1_sites() -> Tuple[List[int], Set[int]]:
    sites: List[int] = []
    noise: Set[int] = set()
    with open(HASH_LIST_TXT, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = M1_LINE_RE.match(line.strip())
            if not m:
                continue
            sites.append(int(m.group(1), 16))
            tail = line.strip().split("priors=", 1)[1]
            if tail.upper().startswith("NONE"):
                continue
            for tok in tail.split(","):
                tok = tok.strip()
                if tok.lower().startswith("0x"):
                    try:
                        noise.add(int(tok, 16))
                    except ValueError:
                        pass
    return sites, noise


def load_tlv_class_ids() -> Set[int]:
    ids: Set[int] = set()
    if not os.path.exists(TLV_MD):
        return ids
    with open(TLV_MD, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            # row fields `| 1 | 0:0 | `0x1402cf710` | `0x144` | 0 | ...`
            m = re.findall(r"`0x([0-9a-fA-F]{1,4})`\s*\|\s*\d+\s*\|\s*\d+\s*\|", line)
            for v in m:
                try:
                    ids.add(int(v, 16))
                except ValueError:
                    pass
    return ids


def load_anticheat_event_names() -> List[str]:
    names: List[str] = []
    if not os.path.exists(EVENT_MD):
        return names
    with open(EVENT_MD, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = re.match(r"^\-\s+`([^`]+)`\s*$", line.strip())
            if m:
                names.append(m.group(1))
    return names


# -------------------------------------------------------- Reverse call graph


def build_call_graph(raw: bytes, sections, rt_funcs):
    """
    Single pass over all exec sections. For each E8 rel32 whose target lies
    inside the rt_funcs range, record (caller_fn, callee_fn, call_va).
    Returns (fwd, rev, callsites_by_edge)
      fwd[caller_fn]  = set(callee_fn)
      rev[callee_fn] = set(caller_fn)
      sites[(caller_fn, callee_fn)] = list of call_va
    """
    fwd: Dict[int, Set[int]] = defaultdict(set)
    rev: Dict[int, Set[int]] = defaultdict(set)
    sites: Dict[Tuple[int, int], List[int]] = defaultdict(list)
    fn_heads = set(beg for beg, _end in rt_funcs)
    for s in sections:
        if not s["exec"]:
            continue
        data = raw[s["raw_s"]:s["raw_e"]]
        va_s = s["va_s"]
        L = len(data)
        i = 0
        while i < L - 4:
            idx = data.find(b"\xE8", i)
            if idx < 0 or idx + 5 > L:
                break
            rel = struct.unpack_from("<i", data, idx + 1)[0]
            call_va = va_s + idx
            dst = (call_va + 5 + rel) & 0xFFFFFFFFFFFFFFFF
            callee_fn = dst if dst in fn_heads else enclosing_function(rt_funcs, dst)
            if callee_fn is not None:
                caller_fn = enclosing_function(rt_funcs, call_va)
                if caller_fn is not None and caller_fn != callee_fn:
                    fwd[caller_fn].add(callee_fn)
                    rev[callee_fn].add(caller_fn)
                    sites[(caller_fn, callee_fn)].append(call_va)
            i = idx + 1
    return fwd, rev, sites


# -------------------------------------------------------- Backward rcx dataflow


def _family_of(reg: int) -> Optional[Set[int]]:
    for fam in (RCX_FAMILY, RDX_FAMILY, R8_FAMILY, R9_FAMILY, RAX_FAMILY):
        if reg in fam:
            return fam
    return None


def classify_arg_source(md, raw, sections, rt_funcs, call_va: int,
                        tracked_reg_family: Set[int] = RCX_FAMILY):
    """
    Backward-track the write that feeds the tracked register at `call_va`.
    Chases:
      - mov reg, reg      (follow source register)
      - mov reg, [rsp/rbp+off] (follow stack slot, find prior store)
    Up to CHAIN_MAX_HOPS hops. Window is fn_head -> call_va (full range).
    """
    fn_head = enclosing_function(rt_funcs, call_va)
    if fn_head is None:
        start_va = max(call_va - BACKWARD_WINDOW, 0)
    else:
        start_va = fn_head
    start_off = va_to_off(sections, start_va)
    end_off = va_to_off(sections, call_va)
    if start_off is None or end_off is None or end_off <= start_off:
        return dict(kind="decode_error")
    code = raw[start_off:end_off]
    insns = list(md.disasm(code, start_va))
    if not insns:
        return dict(kind="decode_error")

    # Build a dict of insns-before-X for efficient slicing
    def insns_before(cutoff: int):
        return [i for i in insns if i.address < cutoff]

    # `current` can be either a register family or a stack slot ("rsp", off, size).
    # Represent stack slot as a dict.
    current_reg = set(tracked_reg_family)
    current_stack = None  # (base_reg_name:"rsp"/"rbp", disp:int)
    chain: List[str] = []
    cur_insns = insns
    for _hop in range(CHAIN_MAX_HOPS):
        found = None
        # Walk back from the end (highest VA) to find the last write
        for insn in reversed(cur_insns):
            if insn.id == 0:
                continue
            if current_stack is None:
                try:
                    _regs_read, regs_written = insn.regs_access()
                except Exception:
                    continue
                if not any(r in current_reg for r in regs_written):
                    continue
                found = insn
                break
            else:
                # Look for `mov [base + disp], src`
                if insn.mnemonic != "mov" or len(insn.operands) < 2:
                    continue
                dst_op = insn.operands[0]
                if dst_op.type != X86_OP_MEM:
                    continue
                base_name = insn.reg_name(dst_op.mem.base) if dst_op.mem.base else None
                if base_name != current_stack[0]:
                    continue
                if dst_op.mem.disp != current_stack[1]:
                    continue
                found = insn
                break

        if found is None:
            if current_stack is None:
                return dict(kind="live_on_entry", chain=chain)
            return dict(kind="symbolic", pattern=f"[stack {current_stack[0]}+0x{current_stack[1]:x}] not stored",
                        chain=chain)

        insn = found
        mnem = insn.mnemonic
        ops = insn.operands

        if current_stack is not None:
            # dst is the stack slot, src is what we want to follow.
            src = ops[1]
            if src.type == X86_OP_IMM:
                return dict(kind="imm", value=src.imm & 0xFFFFFFFFFFFFFFFF,
                            insn_va=insn.address, chain=chain,
                            pattern=f"mov [stack], 0x{src.imm & 0xFFFFFFFFFFFFFFFF:x}")
            if src.type == X86_OP_REG:
                fam = _family_of(src.reg)
                if fam is None:
                    return dict(kind="symbolic",
                                pattern=f"mov [stack], {insn.reg_name(src.reg)}",
                                insn_va=insn.address, chain=chain)
                chain.append(f"<= [stack {current_stack[0]}+0x{current_stack[1]:x}] = {insn.reg_name(src.reg)}")
                current_stack = None
                current_reg = set(fam)
                cur_insns = insns_before(insn.address)
                continue
            if src.type == X86_OP_MEM:
                # stack-to-stack move; unlikely; abort chase.
                return dict(kind="symbolic",
                            pattern=f"mov [stack], {insn.op_str.split(', ',1)[-1]}",
                            insn_va=insn.address, chain=chain)
            return dict(kind="symbolic",
                        pattern=f"mov [stack], ?", insn_va=insn.address, chain=chain)

        # current is a register family
        if not ops:
            return dict(kind="symbolic", pattern=f"{mnem} {insn.op_str}",
                        insn_va=insn.address, chain=chain)
        dst = ops[0]
        if dst.type != X86_OP_REG or dst.reg not in current_reg:
            return dict(kind="symbolic", pattern=f"{mnem} {insn.op_str}",
                        insn_va=insn.address, chain=chain)
        if mnem == "mov" and len(ops) >= 2:
            src = ops[1]
            if src.type == X86_OP_IMM:
                return dict(kind="imm", value=src.imm & 0xFFFFFFFFFFFFFFFF,
                            insn_va=insn.address, chain=chain,
                            pattern=f"mov , 0x{src.imm & 0xFFFFFFFFFFFFFFFF:x}")
            if src.type == X86_OP_MEM:
                if src.mem.base == X86_REG_RIP and src.mem.index == 0:
                    target_va = insn.address + insn.size + src.mem.disp
                    q = read_u64(raw, va_to_off(sections, target_va))
                    return dict(kind="mov_rdata", rdata_va=target_va, qword=q,
                                insn_va=insn.address, chain=chain,
                                pattern=f"mov , [rip+0x{src.mem.disp:x}]")
                # stack load?
                base_name = insn.reg_name(src.mem.base) if src.mem.base else None
                if base_name in ("rsp", "rbp") and src.mem.index == 0:
                    chain.append(f"{insn.reg_name(dst.reg)} <= [{base_name}+0x{src.mem.disp:x}]")
                    current_reg = set()
                    current_stack = (base_name, src.mem.disp)
                    cur_insns = insns_before(insn.address)
                    continue
                return dict(kind="symbolic",
                            pattern=f"mov , [{insn.op_str.split(', ',1)[-1]}]",
                            insn_va=insn.address, chain=chain)
            if src.type == X86_OP_REG:
                src_reg = src.reg
                fam = _family_of(src_reg)
                chain.append(f"mov {insn.reg_name(dst.reg)}, {insn.reg_name(src_reg)}")
                if fam is None:
                    return dict(kind="symbolic",
                                pattern=f"mov {insn.reg_name(dst.reg)}, {insn.reg_name(src_reg)}",
                                insn_va=insn.address, chain=chain)
                current_reg = set(fam)
                cur_insns = insns_before(insn.address)
                continue
        if mnem == "lea" and len(ops) >= 2:
            src = ops[1]
            if src.type == X86_OP_MEM:
                if src.mem.base == X86_REG_RIP and src.mem.index == 0:
                    target_va = insn.address + insn.size + src.mem.disp
                    return dict(kind="lea_rip", target_va=target_va,
                                insn_va=insn.address, chain=chain,
                                pattern=f"lea , [rip+0x{src.mem.disp:x}]")
                return dict(kind="symbolic",
                            pattern="lea , [reg+off]",
                            insn_va=insn.address, chain=chain)
        if mnem == "xor" and len(ops) >= 2 and ops[1].type == X86_OP_REG \
                and ops[0].type == X86_OP_REG and ops[0].reg == ops[1].reg:
            return dict(kind="imm", value=0, insn_va=insn.address, chain=chain,
                        pattern="xor reg, reg (=> 0)")
        return dict(kind="symbolic",
                    pattern=f"{mnem} {insn.op_str}",
                    insn_va=insn.address, chain=chain)
    return dict(kind="chain_depth_exceeded", chain=chain)


# -------------------------------------------------------- main


def main() -> int:
    t0 = time.time()
    print("[*] loading driver ...", flush=True)
    raw, pe, base, sections = load_pe()
    print(f"    image base = 0x{base:x}, sections = {len(sections)}", flush=True)

    print("[*] parsing .pdata runtime function table ...", flush=True)
    rt_funcs = parse_runtime_functions(pe, base)
    print(f"    runtime functions: {len(rt_funcs)}", flush=True)

    print("[*] loading M1 site list + noise pool ...", flush=True)
    m1_sites, noise_pool = load_m1_sites()
    print(f"    M1 sites: {len(m1_sites)}  noise pool: {len(noise_pool)}", flush=True)

    tlv_ids = load_tlv_class_ids()
    print(f"    TLV class_ids: {len(tlv_ids)}", flush=True)
    event_names = load_anticheat_event_names()
    event_name_set = set(event_names)
    print(f"    AntiCheat.* event names: {len(event_names)}", flush=True)

    # Map M1 site -> enclosing fn
    enclosing_fns: Set[int] = set()
    orphans = 0
    for va in m1_sites:
        head = enclosing_function(rt_funcs, va)
        if head is None:
            orphans += 1
            continue
        enclosing_fns.add(head)
    print(f"    enclosing fmix64 fns: {len(enclosing_fns)}  orphans: {orphans}", flush=True)

    print("[*] building global reverse call graph ...", flush=True)
    fwd, rev, call_sites = build_call_graph(raw, sections, rt_funcs)
    edge_count = sum(len(v) for v in fwd.values())
    print(f"    fwd nodes={len(fwd)}, rev nodes={len(rev)}, edges={edge_count}", flush=True)

    # BFS up to depth 4. For each depth level, collect:
    #   (caller_fn, callee_fn, call_va) — we classify at each call_va.
    print("[*] BFS up call graph to depth 4 ...", flush=True)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True

    # BFS up: dedup only on fns we've already expanded (anti-cycle); do NOT
    # treat enclosing_fns as pre-expanded — many fmix64-containing fns are
    # themselves callees of other fmix64-containing fns, and we want to
    # walk UP through them to find the ground-truth preimage source.
    levels: Dict[int, Set[int]] = {0: set(enclosing_fns)}
    level_callsites: Dict[int, List[Tuple[int, int, int]]] = {}
    expanded: Set[int] = set()  # fns whose callers have been enumerated

    frontier: Set[int] = set(enclosing_fns)
    for depth in range(1, BFS_MAX_DEPTH + 1):
        this_level_fns: Set[int] = set()
        this_level_callsites: List[Tuple[int, int, int]] = []
        for callee in frontier:
            if callee in expanded:
                continue
            expanded.add(callee)
            for caller in rev.get(callee, ()):
                if caller == callee:
                    continue
                for cva in call_sites.get((caller, callee), ()):
                    this_level_callsites.append((caller, callee, cva))
                this_level_fns.add(caller)
        levels[depth] = this_level_fns
        level_callsites[depth] = this_level_callsites
        frontier = this_level_fns - expanded
        print(f"    depth {depth}: {len(this_level_fns)} callers, "
              f"{len(this_level_callsites)} call sites, "
              f"next frontier {len(frontier)}", flush=True)

    # Classify at each callsite. Try tracking all 4 ABI arg registers; record
    # every literal that resolves. Collect strings.
    print("[*] classifying rcx/rdx/r8/r9 source at each call site ...", flush=True)
    recovered: List[Dict[str, Any]] = []
    per_depth_kinds: Dict[int, Counter] = {d: Counter() for d in range(1, BFS_MAX_DEPTH + 1)}
    arg_fams = (("rcx", RCX_FAMILY), ("rdx", RDX_FAMILY),
                ("r8",  R8_FAMILY),  ("r9",  R9_FAMILY))
    for depth, triples in level_callsites.items():
        for caller_fn, callee_fn, cva in triples:
            kinds_this_site = Counter()
            for argname, fam in arg_fams:
                info = classify_arg_source(md, raw, sections, rt_funcs, cva,
                                           tracked_reg_family=fam)
                kind = info.get("kind", "decode_error")
                kinds_this_site[kind] += 1
                recovered_hit = None
                if kind == "lea_rip":
                    target = info["target_va"]
                    if is_rdata_va(sections, target):
                        s, printable = read_cstring(raw, sections, target)
                        if s is not None and printable:
                            recovered_hit = dict(bytes=s,
                                                 string=s.decode("ascii", "replace"),
                                                 source=f"lea_rip:{argname}",
                                                 string_va=target)
                elif kind == "imm":
                    v = info["value"]
                    if 0x140000000 <= v <= 0x140FFFFFF:
                        if is_rdata_va(sections, v):
                            s, printable = read_cstring(raw, sections, v)
                            if s is not None and printable:
                                recovered_hit = dict(bytes=s,
                                                     string=s.decode("ascii", "replace"),
                                                     source=f"imm64:{argname}",
                                                     string_va=v)
                elif kind == "mov_rdata":
                    q = info.get("qword")
                    if q is not None and 0x140000000 <= q <= 0x140FFFFFF:
                        if is_rdata_va(sections, q):
                            s, printable = read_cstring(raw, sections, q)
                            if s is not None and printable:
                                recovered_hit = dict(bytes=s,
                                                     string=s.decode("ascii", "replace"),
                                                     source=f"mov_rdata:{argname}",
                                                     string_va=q,
                                                     ptr_va=info.get("rdata_va"))
                if recovered_hit is not None:
                    recovered_hit.update(dict(
                        depth=depth,
                        caller_fn=caller_fn,
                        callee_fn=callee_fn,
                        call_va=cva,
                        arg=argname,
                        chain=info.get("chain", [])))
                    recovered.append(recovered_hit)
            # Aggregate into per-depth kinds: prefer the best kind seen across arg regs
            priority = ("lea_rip", "imm", "mov_rdata", "symbolic",
                        "live_on_entry", "chain_depth_exceeded", "decode_error")
            chosen = next((k for k in priority if k in kinds_this_site), "decode_error")
            per_depth_kinds[depth][chosen] += 1
    print(f"    recovered strings: {len(recovered)}", flush=True)

    # ------------------------------------------------------------------
    # Auxiliary: every caller fn at depth 1..4 is likely a name-lookup
    # wrapper (e.g. an API-resolver, a class-serializer, an event-emitter).
    # Many such fns reference .rdata C-strings that identify what name/event
    # is being hashed — e.g. `lea r9, [rip+<string>]` for a logging string.
    # These aren't strictly feeding rcx, but they're the STRING UNIVERSE the
    # caller fn touches, which pin down the preimage set with high probability.
    # Scan every caller fn once for every `lea reg, [rip+disp32]` landing on
    # a printable .rdata string.
    # ------------------------------------------------------------------
    print("[*] auxiliary: caller-scoped .rdata string scrape ...", flush=True)
    all_caller_fns: Set[int] = set()
    for d in range(1, BFS_MAX_DEPTH + 1):
        for cf, _ce, _cv in level_callsites[d]:
            all_caller_fns.add(cf)
    print(f"    unique caller fns to scan: {len(all_caller_fns)}", flush=True)

    scraped: List[Dict[str, Any]] = []
    lea_target_section_counts: Counter = Counter()
    text_lea_targets: List[Dict[str, Any]] = []
    rt_ends_by_beg = {b: e for b, e in rt_funcs}
    for fn_head in sorted(all_caller_fns):
        fn_end = rt_ends_by_beg.get(fn_head)
        if fn_end is None or fn_end <= fn_head:
            continue
        off_s = va_to_off(sections, fn_head)
        off_e = va_to_off(sections, fn_end)
        if off_s is None or off_e is None or off_e <= off_s:
            continue
        code = raw[off_s:off_e]
        for insn in md.disasm(code, fn_head):
            if insn.mnemonic != "lea" or len(insn.operands) < 2:
                continue
            src = insn.operands[1]
            if src.type != X86_OP_MEM:
                continue
            if src.mem.base != X86_REG_RIP or src.mem.index != 0:
                continue
            target_va = insn.address + insn.size + src.mem.disp
            sec = va_to_section(sections, target_va)
            sec_name = sec["name"] if sec else "?"
            lea_target_section_counts[sec_name] += 1
            if sec_name == ".text":
                # function-pointer candidate (likely for integrity hashing)
                target_fn = enclosing_function(rt_funcs, target_va)
                text_lea_targets.append(dict(caller_fn=fn_head,
                                              lea_va=insn.address,
                                              target_va=target_va,
                                              target_fn=target_fn))
                continue
            if sec_name != ".rdata":
                continue
            s, printable = read_cstring(raw, sections, target_va)
            if not printable or s is None or len(s) < 3:
                continue
            txt = s.decode("ascii", "replace")
            scraped.append(dict(caller_fn=fn_head,
                                string=txt,
                                string_va=target_va,
                                bytes=s,
                                lea_va=insn.address,
                                dst_reg=insn.reg_name(insn.operands[0].reg)))
    print(f"    scraped .rdata printable string references: {len(scraped)}", flush=True)
    print(f"    lea target section counts: {dict(lea_target_section_counts)}", flush=True)
    print(f"    .text lea targets (fn-ptr candidates): {len(text_lea_targets)}", flush=True)

    # Hash scraped strings too
    for r in scraped:
        b = r["bytes"]
        padded = b[:8].ljust(8, b"\x00")
        r["fmix64_of_first8"] = fmix64(int.from_bytes(padded, "little"))
        h1, h2 = murmurhash3_x64_128(b, 0)
        r["mm3_h1"] = h1
        r["mm3_h2"] = h2

    # Hash function-pointer VAs (8-byte little-endian) — these are the
    # likely preimages if the driver hashes function addresses for integrity.
    print("[*] hashing .text fn-ptr candidates ...", flush=True)
    fnptr_hashes: Dict[int, Dict[str, int]] = {}
    for t in text_lea_targets:
        va = t["target_va"]
        if va in fnptr_hashes:
            continue
        b = struct.pack("<Q", va)
        h1, h2 = murmurhash3_x64_128(b, 0)
        fnptr_hashes[va] = dict(fmix64=fmix64(va), mm3_h1=h1, mm3_h2=h2)
    fnptr_noise_matches: List[Tuple[int, str, int]] = []
    for va, hs in fnptr_hashes.items():
        for algo, val in (("fmix64(va)", hs["fmix64"]),
                           ("mm3_x64_128.h1(va_bytes)", hs["mm3_h1"]),
                           ("mm3_x64_128.h2(va_bytes)", hs["mm3_h2"])):
            if val in noise_pool:
                fnptr_noise_matches.append((va, algo, val))
    print(f"    fn-ptr hash matches against noise pool: {len(fnptr_noise_matches)}", flush=True)

    # Hash each recovered string
    print("[*] hashing recovered strings ...", flush=True)
    for r in recovered:
        b = r["bytes"]
        padded = b[:8].ljust(8, b"\x00")
        r["fmix64_of_first8"] = fmix64(int.from_bytes(padded, "little"))
        h1, h2 = murmurhash3_x64_128(b, 0)
        r["mm3_h1"] = h1
        r["mm3_h2"] = h2

    # Also pre-hash the AntiCheat event names for matching
    event_hashes: Dict[str, Dict[str, int]] = {}
    for n in event_names:
        nb = n.encode("ascii")
        padded = nb[:8].ljust(8, b"\x00")
        h1, h2 = murmurhash3_x64_128(nb, 0)
        event_hashes[n] = dict(
            fmix64=fmix64(int.from_bytes(padded, "little")),
            mm3_h1=h1, mm3_h2=h2)

    # Cross-reference (direct recovery + auxiliary scrape)
    print("[*] cross-referencing against targets ...", flush=True)
    matches: List[Dict[str, Any]] = []
    unique_matched_strings: Set[str] = set()
    combined: List[Dict[str, Any]] = list(recovered) + list(scraped)
    for r in combined:
        s = r["string"]
        # fmix64(first8) against noise pool
        if r["fmix64_of_first8"] in noise_pool:
            matches.append(dict(string=s, algo="fmix64(first8)",
                                target=f"noise_pool:0x{r['fmix64_of_first8']:016x}",
                                recovered=r))
            unique_matched_strings.add(s)
        # mm3 h1/h2 against noise pool
        if r["mm3_h1"] in noise_pool:
            matches.append(dict(string=s, algo="mm3_x64_128.h1",
                                target=f"noise_pool:0x{r['mm3_h1']:016x}",
                                recovered=r))
            unique_matched_strings.add(s)
        if r["mm3_h2"] in noise_pool:
            matches.append(dict(string=s, algo="mm3_x64_128.h2",
                                target=f"noise_pool:0x{r['mm3_h2']:016x}",
                                recovered=r))
            unique_matched_strings.add(s)
        # direct name match against AntiCheat event names
        if s in event_name_set:
            matches.append(dict(string=s, algo="literal",
                                target=f"anticheat_event:{s}",
                                recovered=r))
            unique_matched_strings.add(s)
        # fmix64(first8) against TLV class_ids
        if r["fmix64_of_first8"] in tlv_ids:
            matches.append(dict(string=s, algo="fmix64(first8)",
                                target=f"tlv_id:0x{r['fmix64_of_first8']:x}",
                                recovered=r))
            unique_matched_strings.add(s)

    # frequency of recovered + scraped names
    name_freq = Counter(r["string"] for r in combined)
    scraped_name_freq = Counter(r["string"] for r in scraped)
    # Prefer names that look like API / event / class names
    def is_identifier(n: str) -> bool:
        return (len(n) >= 3 and len(n) <= 120
                and all(ch.isalnum() or ch in "._$:/\\- " for ch in n))
    top_names = [(n, c) for n, c in name_freq.most_common() if is_identifier(n)]

    # -------------- write markdown report
    print(f"[*] writing {OUT_MD} ...", flush=True)
    with open(OUT_MD, "w", encoding="utf-8") as fp:
        fp.write("# Stage 19 — fmix64 Transitive Up-Call-Graph Preimage Recovery\n\n")
        fp.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fp.write("All 41 direct callers of fmix64 helpers (Stage 12) have symbolic rcx:\n")
        fp.write("rcx is loaded from a prior argument register. The actual preimage\n")
        fp.write("constant lives further up the call tree. This stage walks the reverse\n")
        fp.write(f"call graph UP to depth {BFS_MAX_DEPTH} and attempts to resolve each\n")
        fp.write("caller's rcx dataflow source (lea rip+disp32, mov imm64, mov [rip+disp32]).\n\n")

        fp.write("## Inputs\n\n")
        fp.write(f"- Driver: `{DRIVER}`\n")
        fp.write(f"- M1 sites: **{len(m1_sites)}**  (orphans with no .pdata entry: {orphans})\n")
        fp.write(f"- Unique fmix64-containing fns: **{len(enclosing_fns)}**\n")
        fp.write(f"- Runtime fns total: {len(rt_funcs)}\n")
        fp.write(f"- Reverse call graph: {len(rev)} callee nodes, "
                 f"{edge_count} edges\n")
        fp.write(f"- Noise imm64 pool (Stage 12): **{len(noise_pool)}**\n")
        fp.write(f"- TLV class_ids (Stage 17): **{len(tlv_ids)}**\n")
        fp.write(f"- AntiCheat.* event names: **{len(event_name_set)}**\n\n")

        fp.write("## BFS up-walk fan-out\n\n")
        fp.write("| depth | new callers | call sites classified |\n")
        fp.write("|------:|------------:|----------------------:|\n")
        for d in range(1, BFS_MAX_DEPTH + 1):
            fp.write(f"| {d} | {len(levels[d])} | {len(level_callsites[d])} |\n")

        fp.write("\n## Per-depth rcx-source classification\n\n")
        fp.write("| depth | lea_rip | imm | mov_rdata | symbolic | live_on_entry | decode_error | chain_depth_exceeded |\n")
        fp.write("|------:|--------:|----:|----------:|---------:|--------------:|-------------:|---------------------:|\n")
        for d in range(1, BFS_MAX_DEPTH + 1):
            k = per_depth_kinds[d]
            fp.write(f"| {d} | {k.get('lea_rip',0)} | {k.get('imm',0)} | "
                     f"{k.get('mov_rdata',0)} | {k.get('symbolic',0)} | "
                     f"{k.get('live_on_entry',0)} | {k.get('decode_error',0)} | "
                     f"{k.get('chain_depth_exceeded',0)} |\n")

        fp.write("\n## Recovered strings\n\n")
        fp.write("Direct = classified from rcx/rdx/r8/r9 dataflow at each call site.  \n")
        fp.write("Auxiliary = every `lea reg, [rip+disp32]` to a printable .rdata C-string "
                 "found ANYWHERE within the body of a caller fn at depth 1..4. "
                 "These are strings the caller fn references (log messages, "
                 "format strings, class names), useful preimage context even "
                 "when they don't directly feed the fmix64 input register.\n\n")
        fp.write(f"Direct string-recovery events:        **{len(recovered)}**  \n")
        fp.write(f"Auxiliary caller-scoped .rdata refs:  **{len(scraped)}**  \n")
        fp.write(f"Unique strings (direct + auxiliary):  **{len(name_freq)}**  \n")
        fp.write(f"Hash/literal matches (all strings):   **{len(matches)}**  \n")
        fp.write(f"Unique matched strings:               **{len(unique_matched_strings)}**\n\n")

        by_depth = Counter(r["depth"] for r in recovered)
        fp.write("### Recovered strings per depth\n\n")
        fp.write("| depth | count |\n|------:|------:|\n")
        for d in range(1, BFS_MAX_DEPTH + 1):
            fp.write(f"| {d} | {by_depth.get(d,0)} |\n")

        fp.write("\n### Top-20 recovered API/event names\n\n")
        fp.write("| rank | count | string |\n|---:|---:|--------|\n")
        for rank, (n, c) in enumerate(top_names[:20], 1):
            safe = n.replace("|", "\\|")
            fp.write(f"| {rank} | {c} | `{safe}` |\n")

        fp.write("\n## Hash matches — .text function-pointer candidates vs noise pool\n\n")
        fp.write(f"Unique .text fn-ptr candidate VAs hashed: **{len(fnptr_hashes)}**  \n")
        fp.write(f"Matches against 1,059-imm64 noise pool:  **{len(fnptr_noise_matches)}**\n\n")
        if fnptr_noise_matches:
            fp.write("| fn_ptr_va | algo | matched_imm64 |\n|---|---|---|\n")
            for va, algo, val in fnptr_noise_matches[:200]:
                fp.write(f"| `0x{va:x}` | {algo} | `0x{val:016x}` |\n")
            if len(fnptr_noise_matches) > 200:
                fp.write(f"\n_... ({len(fnptr_noise_matches) - 200} more omitted)_\n")

        fp.write("\n## Hash / literal matches against target sets\n\n")
        if matches:
            fp.write("| string | algo | target |\n|--------|------|--------|\n")
            for m in matches[:200]:
                s = m["string"].replace("|", "\\|")
                fp.write(f"| `{s}` | {m['algo']} | {m['target']} |\n")
            if len(matches) > 200:
                fp.write(f"\n_... ({len(matches) - 200} more omitted)_\n")
        else:
            fp.write("_No hash or literal matches against the target sets. "
                     "Either the hashing routine takes different seed/variant, "
                     "or the recovered strings are not the hashed preimages._\n")

        fp.write("\n## Direct recovery — full listing (first 500)\n\n")
        if recovered:
            fp.write("| depth | call_va | caller_fn | source | string_va | fmix64_first8 | mm3_h1 | string |\n")
            fp.write("|------:|---------|-----------|--------|-----------|---------------|--------|--------|\n")
            for r in recovered[:500]:
                s = r["string"].replace("|", "\\|")
                fp.write(f"| {r['depth']} | `0x{r['call_va']:x}` | `0x{r['caller_fn']:x}` | "
                         f"{r['source']} | `0x{r['string_va']:x}` | "
                         f"`0x{r['fmix64_of_first8']:016x}` | "
                         f"`0x{r['mm3_h1']:016x}` | `{s}` |\n")
            if len(recovered) > 500:
                fp.write(f"\n_... ({len(recovered) - 500} more omitted)_\n")
        else:
            fp.write("_No rcx/rdx/r8/r9 dataflow source at any depth 1..4 call site "
                     "resolved to a printable .rdata C-string pointer. All classifications "
                     "ended in `symbolic` (loaded from struct field / stack slot not statically "
                     "resolvable) or `mov [rip+disp32]` landing in uninitialized `.data` BSS. "
                     "This is consistent with the hypothesis that the preimage strings are NOT "
                     "stored as driver constants — they're read from kernel memory at runtime "
                     "(e.g. export-name strings walked from PsLoadedModuleList / module export "
                     "tables), and the driver only stores the PRE-HASHED values (the Stage 12 "
                     "noise pool)._\n")

        fp.write("\n## Caller-fn `lea reg, [rip+disp32]` target distribution\n\n")
        fp.write("Every rip-relative `lea` across every caller fn (depth 1..4), grouped by target section:\n\n")
        fp.write("| target section | count |\n|---|---:|\n")
        for sec_name, cnt in lea_target_section_counts.most_common():
            fp.write(f"| `{sec_name}` | {cnt} |\n")
        fp.write("\n")
        fp.write(f"**Function-pointer `lea` targets (.text): {len(text_lea_targets)}** — "
                 "these resolve to other driver functions. In an integrity-check / "
                 "runtime-patch-detection scheme, the driver would `lea reg, [rip+fn_addr]`, "
                 "pass the pointer into a hash wrapper, and compare the result against a "
                 "precomputed table of expected hashes. The dominance of .text targets over "
                 ".rdata string targets strongly suggests the 1,059 noise imm64s in "
                 "`FMIX64_NAME_HASHES.txt` include many **function-address hashes** alongside "
                 "name hashes.\n\n")

        if text_lea_targets:
            # Group by target fn
            tfn_counts = Counter(t["target_fn"] for t in text_lea_targets if t["target_fn"])
            fp.write("### Top-30 .text lea targets by frequency\n\n")
            fp.write("| rank | count | target_fn_va |\n|---:|---:|---|\n")
            for rank, (tv, c) in enumerate(tfn_counts.most_common(30), 1):
                fp.write(f"| {rank} | {c} | `0x{tv:x}` |\n")
            fp.write("\n")

        fp.write("## Auxiliary caller-scoped .rdata strings — top 100 by frequency\n\n")
        if scraped:
            fp.write("These strings are referenced via `lea reg, [rip+disp32]` from within the "
                     "caller fns (depth 1..4). They include log messages, format strings, class "
                     "names, and other literals the callers touch. A high-frequency string that "
                     "ALSO hashes into the noise pool is a strong preimage candidate.\n\n")
            fp.write("| rank | count | string |\n|---:|---:|--------|\n")
            top_scrape = [(n, c) for n, c in scraped_name_freq.most_common()
                          if 3 <= len(n) <= 120]
            for rank, (n, c) in enumerate(top_scrape[:100], 1):
                safe = n.replace("|", "\\|")
                fp.write(f"| {rank} | {c} | `{safe}` |\n")
        else:
            fp.write("_No printable .rdata string references in caller fns._\n")

    print(f"[+] wrote {OUT_MD}  ({time.time()-t0:.1f}s)", flush=True)

    # machine-readable summary
    print("")
    print("=== RESULT ===")
    print(f"m1_sites           = {len(m1_sites)}")
    print(f"enclosing_fns      = {len(enclosing_fns)}")
    for d in range(1, BFS_MAX_DEPTH + 1):
        print(f"depth{d}_callers     = {len(levels[d])}")
        print(f"depth{d}_callsites   = {len(level_callsites[d])}")
    print(f"strings_recovered  = {len(recovered)}")
    print(f"unique_strings     = {len(name_freq)}")
    print(f"hash_matches       = {len(matches)}")
    print(f"unique_matched     = {len(unique_matched_strings)}")
    print(f"sample_names       = {[n for n,_ in top_names[:10]]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
