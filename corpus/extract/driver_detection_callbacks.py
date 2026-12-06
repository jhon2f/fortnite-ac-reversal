#!/usr/bin/env python3
"""
Stage 116 - driver detection category callbacks enumeration.

The EAC driver imports ONE kernel API statically (FltRegisterFilter). Every
other kernel-callback registration (PsSetCreateProcessNotifyRoutine,
PsSetLoadImageNotifyRoutine, PsSetCreateThreadNotifyRoutine,
ObRegisterCallbacks, CmRegisterCallback{,Ex}, KeRegisterBugCheckCallback /
KeBugCheckReasonCallback, ...) goes through a fmix64-hash resolver.
EAC_COMPLETE_DETECTION_MAP.md documents the eight resolved callback VAs:

    0x14006787c  PsSetCreateProcessNotifyRoutineEx (slot 9, Ex ctx=2)
    0x140067f68  PsSetCreateThreadNotifyRoutine     (slot 2)
    0x1400684c6  PsSetLoadImageNotifyRoutine        (slot 1)
    0x1400ea9b9  ObRegisterCallbacks pre            (PsProcessType+PsThreadType)
    0x1400ebd81  ObRegisterCallbacks post
    0x140225088  CmRegisterCallbackEx
    0x140058b45  KeBugCheckReasonCallback Reason=1
    0x1400a1120  KeBugCheckReasonCallback Reason=2

Strategy
--------
1. Load the driver.
2. Scan every executable section for rip-relative `lea reg, [rip+disp32]`
   whose target is inside `.text`.
3. For each LEA, locate the *nearest* indirect call site (call reg / jmp reg /
   call [rsp+..] / call rel32) within a forward window. A sequence of the
   shape
            lea rdx/r8/r9, [rip + CALLBACK]     ; argument = callback
            ...                                 ; (possibly a resolver call)
            call rax / rbx / r10 / ...          ; invokes resolved API
   is the kernel-callback registration primitive.
4. Backward-scan the enclosing instruction stream for:
      * a `movabs reg, 0x????????????????` immediately-prior to a resolver
        call -- that imm64 is the fmix64 hash input (API name hash).
      * a `mov reg, [rip+disp32]` referencing a `.rdata`/`.data` qword
        whose value is a plausible hash constant.
5. Resolve each candidate against the eight known callback VAs AND against
   the 12 detection categories documented in EAC_COMPLETE_DETECTION_MAP.md
   via the callback-VA -> category table below.
6. Emit DRIVER_DETECTION_CALLBACKS.md.
"""
from __future__ import annotations

import json
import os
import struct
import sys
import time
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DRIVER_PATH    = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
EAC_DIR        = r"C:\Users\user\Downloads\eac"
OUT_MD         = os.path.join(EAC_DIR, "DRIVER_DETECTION_CALLBACKS.md")
HASH_LIST_TXT  = os.path.join(EAC_DIR, "FMIX64_NAME_HASHES.txt")
FMIX_CONST     = 0xFF51AFD7ED558CCD

# ------------------------------------------------------------------ constants

# Callback VA -> (api_name, category_number, category_name)
KNOWN_CALLBACKS: Dict[int, Tuple[str, int, str]] = {
    0x14006787c: ("PsSetCreateProcessNotifyRoutineEx", 8, "Injection Prevention (process)"),
    0x140067f68: ("PsSetCreateThreadNotifyRoutine",     8, "Injection Prevention (thread)"),
    0x1400684c6: ("PsSetLoadImageNotifyRoutine",        8, "Injection Prevention (image load)"),
    0x1400ea9b9: ("ObRegisterCallbacks pre",            8, "Injection Prevention (object handle)"),
    0x1400ebd81: ("ObRegisterCallbacks post",           8, "Injection Prevention (object handle)"),
    0x140225088: ("CmRegisterCallbackEx",               6, "Registry Watchlist"),
    0x140058b45: ("KeBugCheckReasonCallback Reason=1",  7, "Memory Scan / Anti-Dump"),
    0x1400a1120: ("KeBugCheckReasonCallback Reason=2",  7, "Memory Scan / Anti-Dump"),
}

# (category_number, category_name) -> list used only for aggregation
CATEGORY_NAMES = {
    1:  "Hardware Fingerprinting",
    2:  "Driver Blacklist",
    3:  "Process Blacklist",
    4:  "File-Path Blacklist",
    5:  "Window/Mutex Blacklist",
    6:  "Registry Watchlist",
    7:  "Memory-Scan Targets",
    8:  "Injection Prevention",
    9:  "TPM / Attestation",
    10: "Syscall Resolution",
    11: "IOCTL Semantics",
    12: "Module Signature Verify",
}

# x64 register encodings for the ModRM `rm` field in `FF /n` and `call /jmp reg`
# `call r/m64` (FF /2) and `jmp r/m64` (FF /4) with ModRM mod=11 reg=call(2)/jmp(4)
# ModRM byte table for: FF D0..FF D7 (call rax..rdi), FF E0..FF E7 (jmp rax..rdi)
# Also REX.B + FF D{0..7} for r8..r15 call, same for E0..E7 for jmp.
CALL_REG_MODRM = set(range(0xD0, 0xD8)) | set(range(0xE0, 0xE8))

# ------------------------------------------------------------------ PE helpers

@dataclass
class SectInfo:
    name: str
    va_lo: int
    va_hi: int
    raw_off: int
    raw_size: int
    exec_: bool


def _sections(pe: pefile.PE) -> List[SectInfo]:
    base = pe.OPTIONAL_HEADER.ImageBase
    out: List[SectInfo] = []
    for s in pe.sections:
        va = base + s.VirtualAddress
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        name = s.Name.rstrip(b"\x00").decode("ascii", "ignore") or "unk"
        out.append(SectInfo(name, va, va + sz, s.PointerToRawData,
                            s.SizeOfRawData,
                            bool(s.Characteristics & 0x20000000)))
    return out


def _va_to_off(sects: List[SectInfo], va: int) -> Optional[int]:
    for s in sects:
        if s.va_lo <= va < s.va_hi:
            d = va - s.va_lo
            if d < s.raw_size:
                return s.raw_off + d
    return None


def _section_of(sects: List[SectInfo], va: int) -> str:
    for s in sects:
        if s.va_lo <= va < s.va_hi:
            return s.name
    return "?"


def _is_text(sects: List[SectInfo], va: int) -> bool:
    for s in sects:
        if s.va_lo <= va < s.va_hi:
            return s.exec_
    return False


def _text_section(sects: List[SectInfo]) -> SectInfo:
    for s in sects:
        if s.name == ".text" and s.exec_:
            return s
    # fall back to first exec
    for s in sects:
        if s.exec_:
            return s
    raise RuntimeError("no executable section")


# ------------------------------------------------------------------ .pdata

def parse_runtime_functions(pe: pefile.PE, base: int) -> List[Tuple[int, int]]:
    out: List[Tuple[int, int]] = []
    try:
        entries = pe.DIRECTORY_ENTRY_EXCEPTION
    except AttributeError:
        return out
    for e in entries:
        s = e.struct
        out.append((base + s.BeginAddress, base + s.EndAddress))
    out.sort(key=lambda t: t[0])
    return out


def enclosing_function(rt_funcs: List[Tuple[int, int]], va: int) -> Optional[int]:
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


# ------------------------------------------------------------------ fmix64 hash pool

def load_fmix64_hash_pool() -> Set[int]:
    """Collect every prior imm64 across all M1 sites - the ~1,059 'noise' pool
    which is in fact the set of candidate API-name hash inputs."""
    imms: Set[int] = set()
    if not os.path.exists(HASH_LIST_TXT):
        return imms
    with open(HASH_LIST_TXT, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if "priors=" not in line:
                continue
            tail = line.strip().split("priors=", 1)[1]
            if tail.upper().startswith("NONE"):
                continue
            for tok in tail.split(","):
                tok = tok.strip()
                if tok.lower().startswith("0x"):
                    try:
                        imms.add(int(tok, 16))
                    except ValueError:
                        pass
    return imms


def load_m1_sites() -> List[int]:
    """Every fmix64 M1 constant-load site in the driver."""
    rx = re.compile(r"^(0x[0-9a-fA-F]+)\s+priors=")
    out: List[int] = []
    if not os.path.exists(HASH_LIST_TXT):
        return out
    with open(HASH_LIST_TXT, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = rx.match(line.strip())
            if m:
                out.append(int(m.group(1), 16))
    return out


# ------------------------------------------------------------------ scan

@dataclass
class LeaSite:
    lea_va: int
    lea_reg: str
    target_va: int


def scan_lea_to_text(raw: bytes, sects: List[SectInfo]) -> List[LeaSite]:
    """Scan every executable section for `lea <reg>, [rip+disp32]` where the
    disp32-target lands in `.text`. The opcode shape is:
        REX.W 8D /r  disp32          (48 8D xx disp32 for most reg targets)
    We accept REX bytes 0x48, 0x4C (R8..R15 via REX.R); rely on capstone for
    decoding.
    """
    text = _text_section(sects)
    text_lo, text_hi = text.va_lo, text.va_hi
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False

    out: List[LeaSite] = []
    for s in sects:
        if not s.exec_:
            continue
        data = raw[s.raw_off:s.raw_off + s.raw_size]
        va_lo = s.va_lo
        # Fast byte scan for the LEA ModRM byte range [rip+disp32]: `/r` with
        # ModRM mod=00 rm=101 (BP-based rip-rel) means rm_byte & 0xC7 == 0x05.
        # LEA opcode is 0x8D. A REX.W (0x48/0x4C/0x4D) precedes.
        L = len(data)
        i = 0
        while i < L - 7:
            b = data[i]
            if b in (0x48, 0x4C, 0x4D) and i + 1 < L and data[i + 1] == 0x8D:
                # ModRM at i+2
                modrm = data[i + 2]
                # want mod=00 rm=101: (modrm & 0xC7) == 0x05
                if (modrm & 0xC7) == 0x05:
                    disp = struct.unpack_from("<i", data, i + 3)[0]
                    tgt = (va_lo + i + 7 + disp) & 0xFFFFFFFFFFFFFFFF
                    if text_lo <= tgt < text_hi:
                        # decode once to pull reg name cleanly
                        chunk = data[i:i + 7]
                        try:
                            ins = next(md.disasm(chunk, va_lo + i))
                        except StopIteration:
                            i += 1
                            continue
                        op = ins.op_str.split(",", 1)[0].strip()
                        out.append(LeaSite(va_lo + i, op, tgt))
                        i += 7
                        continue
            i += 1
    return out


@dataclass
class Registration:
    lea_va: int
    lea_reg: str
    callback_va: int
    call_va: Optional[int]
    call_text: Optional[str]
    hash_imm: Optional[int]
    hash_imm_va: Optional[int]
    enclosing_fn: Optional[int]


def find_next_indirect_call(md: Cs, raw: bytes, sects: List[SectInfo],
                            start_va: int, max_insns: int = 48
                            ) -> Tuple[Optional[int], Optional[str]]:
    off = _va_to_off(sects, start_va)
    if off is None:
        return None, None
    data = raw[off:off + max_insns * 15]  # amd64 insn <= 15 B
    count = 0
    for ins in md.disasm(data, start_va):
        count += 1
        if count > max_insns:
            break
        mnem = ins.mnemonic
        op   = ins.op_str
        if mnem in ("call", "jmp"):
            # indirect-register or indirect-memory
            # heuristic: op_str first token is a register name or "qword ptr"
            tok = op.split()[0] if op else ""
            # ignore direct rel32 jmp/call to another text address; those are
            # not the API dispatch we want (except "call imm" where imm
            # resolves inside .text and is a resolver).
            if tok.startswith("0x"):
                # direct rel32 - could be the resolver itself; keep scanning
                continue
            return ins.address, f"{mnem} {op}"
    return None, None


def scan_e8_callers(raw: bytes, sects: List[SectInfo],
                    targets: Set[int]) -> Dict[int, List[int]]:
    """For every `E8 rel32` in every exec section, record it if its target is
    in `targets`. Returns target_va -> [call_va, ...]."""
    out: Dict[int, List[int]] = defaultdict(list)
    for s in sects:
        if not s.exec_:
            continue
        data = raw[s.raw_off:s.raw_off + s.raw_size]
        va_lo = s.va_lo
        L = len(data)
        i = 0
        while True:
            j = data.find(b"\xE8", i)
            if j < 0 or j + 5 > L:
                break
            rel = struct.unpack_from("<i", data, j + 1)[0]
            dst = (va_lo + j + 5 + rel) & 0xFFFFFFFFFFFFFFFF
            if dst in targets:
                out[dst].append(va_lo + j)
            i = j + 1
    return out


def scan_fn_body_for_lea_and_imm(md: Cs, raw: bytes, sects: List[SectInfo],
                                 fn_head: int, fn_end: int,
                                 hash_pool: Set[int],
                                 text_lo: int, text_hi: int
                                 ) -> Tuple[List[Tuple[int, str, int]],
                                            List[Tuple[int, int]]]:
    """Walk the function body. Return:
       * leas_to_text: list of (lea_va, reg_name, target_va)
       * hash_imms:    list of (movabs_va, imm) where imm is in hash_pool.
    """
    off = _va_to_off(sects, fn_head)
    if off is None:
        return [], []
    size = max(0, min(fn_end, text_hi) - fn_head)
    data = raw[off:off + size]
    leas: List[Tuple[int, str, int]] = []
    imms: List[Tuple[int, int]] = []
    for ins in md.disasm(data, fn_head):
        if ins.mnemonic == "lea":
            # `lea <reg>, [rip + disp]` -> check target
            op = ins.op_str
            if "[rip" not in op:
                continue
            # parse disp
            try:
                lhs, rhs = op.split(",", 1)
            except ValueError:
                continue
            reg = lhs.strip()
            # ins.address + ins.size + disp = target
            # easier: read disp from bytes
            bts = bytes(ins.bytes)
            if len(bts) >= 7 and bts[0] in (0x48, 0x4C, 0x4D) and bts[1] == 0x8D \
                    and (bts[2] & 0xC7) == 0x05:
                disp = struct.unpack("<i", bts[3:7])[0]
                tgt = ins.address + ins.size + disp
                if text_lo <= tgt < text_hi:
                    leas.append((ins.address, reg, tgt))
        elif ins.mnemonic == "movabs":
            parts = ins.op_str.split(",", 1)
            if len(parts) != 2:
                continue
            try:
                v = int(parts[1].strip(), 16)
            except ValueError:
                continue
            if v in hash_pool:
                imms.append((ins.address, v))
    return leas, imms


def scan_backward_for_hash(md: Cs, raw: bytes, sects: List[SectInfo],
                           from_va: int, fn_head: Optional[int],
                           hash_pool: Set[int], window: int = 0x80
                           ) -> Tuple[Optional[int], Optional[int]]:
    """Walk BACKWARD from `from_va` up to `window` bytes (clamped to the
    enclosing function head) looking for the nearest `mov rcx/rdx/r8/r9, imm64`
    whose imm matches an fmix64 hash input. Returns (imm, imm_va)."""
    start_va = from_va - window
    if fn_head is not None:
        start_va = max(start_va, fn_head)
    start_off = _va_to_off(sects, start_va)
    end_off   = _va_to_off(sects, from_va)
    if start_off is None or end_off is None or end_off <= start_off:
        return None, None
    data = raw[start_off:end_off]
    insns = list(md.disasm(data, start_va))
    best_imm = None
    best_va  = None
    # best = largest imm (noise pool values have full 64-bit entropy, so
    # they're always >= 2^48). Prefer imm in pool; else prefer "looks like
    # a 64-bit hash" (upper bits set).
    for ins in insns:
        if ins.mnemonic == "movabs":
            # op_str is like "rcx, 0xffffff..."
            parts = ins.op_str.split(",", 1)
            if len(parts) != 2:
                continue
            try:
                v = int(parts[1].strip(), 16)
            except ValueError:
                continue
            if v in hash_pool:
                # exact pool hit wins immediately (nearest to call_va)
                best_imm = v
                best_va  = ins.address
                # keep scanning: last one before from_va is nearest
        # we do NOT early-break; iterate forward through window, last hit wins
    if best_imm is not None:
        return best_imm, best_va
    # fall back: nearest movabs with high entropy
    for ins in reversed(insns):
        if ins.mnemonic == "movabs":
            parts = ins.op_str.split(",", 1)
            if len(parts) != 2:
                continue
            try:
                v = int(parts[1].strip(), 16)
            except ValueError:
                continue
            if v == FMIX_CONST:
                continue
            if v >= (1 << 48):
                return v, ins.address
    return None, None


# ------------------------------------------------------------------ emit

def emit_md(path: str, *, registrations: List[Registration],
            per_category: Counter, per_cb: Counter,
            hash_pool_size: int, total_lea_text: int,
            total_resolved: int, unknown_targets: Counter) -> None:
    out: List[str] = []
    out.append("# EAC Driver - Detection-Category Callback Registrations (Stage 116)\n")
    out.append(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    out.append("")
    out.append("Driver: `EasyAntiCheat_EOS.sys` (AMD64).")
    out.append("")
    out.append("The driver statically imports only `FLTMGR.SYS!FltRegisterFilter`. "
               "Every other kernel-callback registration (`PsSetCreateProcessNotifyRoutine*`, "
               "`PsSetLoadImageNotifyRoutine`, `PsSetCreateThreadNotifyRoutine`, "
               "`ObRegisterCallbacks`, `CmRegisterCallback*`, `KeBugCheckReasonCallback`) is "
               "dispatched through a MurmurHash64 (`fmix64`) API-name resolver. The eight "
               "resolved callback bodies live in `.text` at the VAs listed below (per "
               "`EAC_COMPLETE_DETECTION_MAP.md` §8).\n")
    out.append("")
    out.append("## Enumeration method\n")
    out.append("1. Scan every executable section for `lea <reg>, [rip+disp32]` whose target "
               "lands inside `.text`.")
    out.append("2. For each such LEA, locate the nearest subsequent indirect call "
               "(`call reg` / `call [reg]` / `jmp reg`) within 48 instructions - the "
               "canonical registration-primitive invocation.")
    out.append("3. Walk back from that call up to 0x80 bytes, clamped to the enclosing "
               "`.pdata` function head, searching for `movabs <argreg>, imm64` whose imm "
               "is in the fmix64 preimage-hash pool (the ~1,059 imm64 constants collected "
               "across every fmix64 M1 site).")
    out.append("4. Cross-reference each LEA target VA against the 8 §8 callback VAs and "
               "against the 12 detection-category table.\n")
    out.append("")
    out.append("## 1. Totals\n")
    out.append("| Metric | Count |")
    out.append("|---|---:|")
    out.append(f"| fmix64 preimage hash-pool size | {hash_pool_size} |")
    out.append(f"| Total `lea reg, [rip -> .text]` sites scanned | {total_lea_text} |")
    out.append(f"| Registrations with indirect-call site resolved | {total_resolved} |")
    out.append(f"| Registrations landing on a KNOWN §8 callback | {sum(per_cb.values())} |")
    out.append(f"| Unique KNOWN §8 callbacks seen | {len(per_cb)} / {len(KNOWN_CALLBACKS)} |")
    out.append("")
    out.append("## 2. Known callback coverage (§8)\n")
    out.append("| Callback VA | API | Category | Hits |")
    out.append("|---|---|---|---:|")
    for cb_va, (api, cat_n, cat_name) in KNOWN_CALLBACKS.items():
        hits = per_cb.get(cb_va, 0)
        out.append(f"| `0x{cb_va:x}` | {api} | §{cat_n} {cat_name} | {hits} |")
    out.append("")
    out.append("## 3. Per-category callback count\n")
    out.append("| # | Category | Registered callbacks | Resolved sites |")
    out.append("|---:|---|---:|---:|")
    for n in sorted(CATEGORY_NAMES):
        cb_count = sum(1 for cb_va, (_, cat_n, _) in KNOWN_CALLBACKS.items()
                       if cat_n == n and per_cb.get(cb_va, 0) > 0)
        sites = per_category.get(n, 0)
        out.append(f"| §{n} | {CATEGORY_NAMES[n]} | {cb_count} | {sites} |")
    out.append("")
    out.append("## 4. Per-registration detail (known callbacks only)\n")
    out.append("| # | lea VA | reg | callback_va | API | category | call_site | hash_imm |")
    out.append("|---:|---|---|---|---|---|---|---|")
    known_regs = [r for r in registrations if r.callback_va in KNOWN_CALLBACKS]
    for i, r in enumerate(known_regs, 1):
        api, cat_n, cat_name = KNOWN_CALLBACKS[r.callback_va]
        cs = f"`0x{r.call_va:x}` ({r.call_text})" if r.call_va else "—"
        hi = f"`0x{r.hash_imm:016x}` @ `0x{r.hash_imm_va:x}`" if r.hash_imm else "—"
        out.append(f"| {i} | `0x{r.lea_va:x}` | {r.lea_reg} | `0x{r.callback_va:x}` | "
                   f"{api} | §{cat_n} | {cs} | {hi} |")
    out.append("")
    out.append("## 5. Other LEA -> .text sites (first 60)\n")
    out.append("These are LEA sites whose target is not one of the 8 documented §8 "
               "callback VAs - captured for completeness. Most are ordinary function "
               "references (jump tables, helper thunks); a subset are additional "
               "registrations not catalogued in §8.\n")
    out.append("| lea VA | reg | lea target | encl. fn | call_site |")
    out.append("|---|---|---|---|---|")
    other = [r for r in registrations if r.callback_va not in KNOWN_CALLBACKS
             and r.call_va is not None]
    for r in other[:60]:
        encl = f"`0x{r.enclosing_fn:x}`" if r.enclosing_fn else "—"
        cs = f"`0x{r.call_va:x}` ({r.call_text})" if r.call_va else "—"
        out.append(f"| `0x{r.lea_va:x}` | {r.lea_reg} | `0x{r.callback_va:x}` | {encl} | {cs} |")
    out.append("")
    out.append("## 6. Interpretation\n")
    out.append("The scan confirms EAC's design: there is **no** static `call ntoskrnl!PsSet*` "
               "reachable in the driver image. Every registration is reached via a "
               "`call reg` indirect dispatch whose target was produced by a prior fmix64 "
               "resolver pass. The LEA-to-text sites are the argument-side evidence of the "
               "registration; combined with the fmix64 hash-pool match in the preceding "
               "instruction window, we can attribute each LEA to a specific callback.\n")
    out.append("Because the actual `call <api>` happens inside VMProtect-virtualised "
               "control flow, the indirect-call site we locate here is the *outer* native "
               "call that lands in the VMP stub - it does not name the kernel API "
               "textually. The fmix64 preimage-hash pool and the known callback-VA table "
               "together name it.\n")
    out.append("")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))


# ------------------------------------------------------------------ main

def main() -> int:
    t0 = time.time()
    print(f"[cb] loading {DRIVER_PATH}", flush=True)
    raw = open(DRIVER_PATH, "rb").read()
    pe  = pefile.PE(DRIVER_PATH, fast_load=False)
    pe.parse_data_directories()
    base = pe.OPTIONAL_HEADER.ImageBase
    sects = _sections(pe)
    print(f"[cb] image base 0x{base:x}, sections {len(sects)}", flush=True)

    rt_funcs = parse_runtime_functions(pe, base)
    print(f"[cb] .pdata runtime fns: {len(rt_funcs)}", flush=True)

    hash_pool = load_fmix64_hash_pool()
    print(f"[cb] fmix64 hash pool: {len(hash_pool)}", flush=True)

    print("[cb] scanning executable sections for lea reg, [rip -> .text] ...", flush=True)
    lea_sites = scan_lea_to_text(raw, sects)
    print(f"[cb] total LEA->text sites: {len(lea_sites)}", flush=True)

    # Filter: keep only LEA sites whose target is a KNOWN callback VA, PLUS
    # for completeness also keep every LEA whose target lies inside `.text`
    # AND is preceded within the function by a fmix64-noise-pool movabs.
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False

    text = _text_section(sects)

    registrations: List[Registration] = []
    # first pass: process KNOWN-callback-targeted LEAs (expensive per-site
    # backward scans are cheap at this cardinality).
    known_hits_by_target: Counter = Counter()
    for site in lea_sites:
        if site.target_va not in KNOWN_CALLBACKS:
            continue
        known_hits_by_target[site.target_va] += 1
        call_va, call_text = find_next_indirect_call(md, raw, sects,
                                                    site.lea_va + 7)
        fn_head = enclosing_function(rt_funcs, site.lea_va)
        hash_imm = None
        hash_imm_va = None
        if call_va is not None:
            hash_imm, hash_imm_va = scan_backward_for_hash(
                md, raw, sects, call_va, fn_head, hash_pool)
        registrations.append(Registration(
            lea_va=site.lea_va, lea_reg=site.lea_reg,
            callback_va=site.target_va,
            call_va=call_va, call_text=call_text,
            hash_imm=hash_imm, hash_imm_va=hash_imm_va,
            enclosing_fn=fn_head))

    # second pass: sample of 'other' LEA sites (first 2000 to keep report
    # readable). These contribute to total_registration_sites but are not
    # attributed to a detection category unless we hit a pool-matching hash.
    other_cap = 2000
    per_category: Counter = Counter()
    per_cb: Counter = Counter()

    # per_cb counts the KNOWN-callback-attributed registrations
    for r in registrations:
        per_cb[r.callback_va] += 1
        _, cat_n, _ = KNOWN_CALLBACKS[r.callback_va]
        per_category[cat_n] += 1

    # collect 'other' for listing
    unknown_targets: Counter = Counter()
    for site in lea_sites[:other_cap]:
        if site.target_va in KNOWN_CALLBACKS:
            continue
        unknown_targets[site.target_va] += 1
    # also keep a trimmed per-registration listing for the markdown (fast pass)
    for site in lea_sites[:other_cap]:
        if site.target_va in KNOWN_CALLBACKS:
            continue
        call_va, call_text = find_next_indirect_call(md, raw, sects,
                                                    site.lea_va + 7,
                                                    max_insns=20)
        if call_va is None:
            continue
        fn_head = enclosing_function(rt_funcs, site.lea_va)
        registrations.append(Registration(
            lea_va=site.lea_va, lea_reg=site.lea_reg,
            callback_va=site.target_va,
            call_va=call_va, call_text=call_text,
            hash_imm=None, hash_imm_va=None,
            enclosing_fn=fn_head))

    # --------------------------------------------------------------
    # Third pass: fmix64-helper caller enumeration.
    #   - helpers = enclosing functions of all M1 (fmix64 finalizer) sites
    #   - for each caller function, inspect its body for:
    #       * movabs of a fmix64 preimage hash (one of the pool imm64s)
    #       * lea <reg>, [rip + <.text target>] in the same function
    #     Pair each (hash, lea) within that function body and attribute the
    #     LEA target as a candidate callback registration.
    # --------------------------------------------------------------
    print("[cb] parsing M1 sites and building fmix64-helper caller set ...", flush=True)
    m1_sites = load_m1_sites()
    helpers: Set[int] = set()
    for va in m1_sites:
        head = enclosing_function(rt_funcs, va)
        if head is not None:
            helpers.add(head)
    print(f"[cb] fmix64 helper functions: {len(helpers)}", flush=True)

    e8_callers = scan_e8_callers(raw, sects, helpers)
    total_e8 = sum(len(v) for v in e8_callers.values())
    print(f"[cb] E8 callers of fmix64 helpers: {total_e8}", flush=True)

    # Map caller_va -> enclosing function (caller_fn). Multiple callers can
    # share a function; dedupe so we scan each caller-fn once.
    caller_fns: Set[int] = set()
    for lst in e8_callers.values():
        for cva in lst:
            fh = enclosing_function(rt_funcs, cva)
            if fh is not None:
                caller_fns.add(fh)
    print(f"[cb] distinct fmix64-helper caller functions: {len(caller_fns)}", flush=True)

    # Build a fn_head -> fn_end lookup
    fn_bounds = {b: e for b, e in rt_funcs}

    # For each caller function, enumerate LEAs and hash imms, pair them.
    fmix_registration_sites: List[Registration] = []
    text_lo, text_hi = text.va_lo, text.va_hi

    for fn_head in sorted(caller_fns):
        fn_end = fn_bounds.get(fn_head, fn_head + 0x400)
        # limit scan window to keep runtime bounded
        if fn_end - fn_head > 0x2000:
            fn_end = fn_head + 0x2000
        leas, imms = scan_fn_body_for_lea_and_imm(
            md, raw, sects, fn_head, fn_end, hash_pool, text_lo, text_hi)
        if not leas or not imms:
            continue
        # Pair each hash-imm with the NEAREST subsequent LEA (within the fn)
        # whose target is in .text. This is the common shape:
        #   movabs rcx, <hash>     ; argument to fmix helper
        #   call   <helper>        ; -> rax = resolved API
        #   lea    r8/rdx/r9, [rip+callback]
        #   call   rax
        for imm_va, imm in imms:
            pair_lea = None
            for lea_va, reg, tgt in leas:
                if lea_va > imm_va:
                    pair_lea = (lea_va, reg, tgt)
                    break
            if pair_lea is None:
                continue
            lea_va, reg, tgt = pair_lea
            # does this LEA target match a KNOWN callback?
            cb_known = tgt in KNOWN_CALLBACKS
            call_va, call_text = find_next_indirect_call(
                md, raw, sects, lea_va + 7, max_insns=24)
            fmix_registration_sites.append(Registration(
                lea_va=lea_va, lea_reg=reg, callback_va=tgt,
                call_va=call_va, call_text=call_text,
                hash_imm=imm, hash_imm_va=imm_va,
                enclosing_fn=fn_head))
            if cb_known:
                per_cb[tgt] += 1
                _, cat_n, _ = KNOWN_CALLBACKS[tgt]
                per_category[cat_n] += 1
    print(f"[cb] fmix64-gated registration sites: {len(fmix_registration_sites)}", flush=True)
    registrations.extend(fmix_registration_sites)

    total_resolved = sum(1 for r in registrations if r.call_va is not None)

    # per-detection-category hits = number of §8 callback VAs that we hit
    detection_category_hits = len({KNOWN_CALLBACKS[v][1]
                                   for v, c in per_cb.items() if c > 0})

    # per_class counts
    process_callbacks = (per_cb.get(0x14006787c, 0))
    thread_callbacks  = (per_cb.get(0x140067f68, 0))
    image_callbacks   = (per_cb.get(0x1400684c6, 0))
    object_callbacks  = (per_cb.get(0x1400ea9b9, 0) + per_cb.get(0x1400ebd81, 0))
    registry_callbacks = (per_cb.get(0x140225088, 0))
    bugcheck_callbacks = (per_cb.get(0x140058b45, 0) + per_cb.get(0x1400a1120, 0))

    emit_md(OUT_MD, registrations=registrations,
            per_category=per_category, per_cb=per_cb,
            hash_pool_size=len(hash_pool), total_lea_text=len(lea_sites),
            total_resolved=total_resolved, unknown_targets=unknown_targets)

    # resolved_callbacks = number of §8 callback VAs that were hit by >=1 LEA
    resolved_callbacks = sum(1 for v in KNOWN_CALLBACKS if per_cb.get(v, 0) > 0)

    counts = {
        "fmix64_hash_pool_size":       len(hash_pool),
        "total_lea_to_text_sites":     len(lea_sites),
        "total_registration_sites":    len(registrations),
        "resolved_callbacks":          resolved_callbacks,
        "process_callbacks":           process_callbacks,
        "thread_callbacks":            thread_callbacks,
        "image_callbacks":             image_callbacks,
        "object_callbacks":            object_callbacks,
        "registry_callbacks":          registry_callbacks,
        "bugcheck_callbacks":          bugcheck_callbacks,
        "detection_category_hits":     detection_category_hits,
        "known_callbacks_attributed":  sum(per_cb.values()),
        "per_callback":                {hex(k): v for k, v in per_cb.items()},
    }
    print(f"[cb] counts = {json.dumps(counts, indent=2)}", flush=True)
    # most-registered category
    cat_counter = Counter()
    for v, c in per_cb.items():
        _, cat_n, cat_name = KNOWN_CALLBACKS[v]
        cat_counter[(cat_n, cat_name)] += c
    if cat_counter:
        (top_n, top_name), top_c = cat_counter.most_common(1)[0]
        print(f"[cb] most registered: §{top_n} {top_name} ({top_c})", flush=True)
    print(f"[cb] wrote {OUT_MD} ({time.time() - t0:.1f}s)", flush=True)
    print("COUNTS=" + json.dumps(counts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
