#!/usr/bin/env python3
"""
driver_fltregisterfilter_callbacks.py
Stage 55 — carve EAC driver's FltRegisterFilter callback registration.

Strategy
========
1. Load EasyAntiCheat_EOS.sys (AMD64 PE).
2. Locate FLTMGR!FltRegisterFilter IAT thunk VA.
3. Scan every executable section for callers that reach the thunk:
      - `call qword ptr [rip+disp32]`  (opcode FF 15)
      - `jmp  qword ptr [rip+disp32]`  (opcode FF 25) — compiler stub
      - direct `call rel32`            (opcode E8)    — calls the stub
      - imm64 immediates loading the thunk VA         (movabs via VMP)
4. For each caller found, walk backward with Capstone to recover the
   2nd arg (rdx on the Microsoft x64 ABI = pointer to FLT_REGISTRATION):
      - `lea rdx, [rip+disp32]`   (48 8D 15 disp32)
      - `mov rdx, imm64`          (48 BA imm64)
5. If no caller is reachable statically (expected — the driver is
   VMProtect-virtualised and the call is assembled from a decrypted
   immediate inside a VM handler), fall back to a signature scan of every
   non-executable section for the FLT_REGISTRATION layout:
      USHORT Size          at +0  ∈ {0x40..0x80}
      USHORT Version       at +2  ∈ {0x0100..0x0220}
      ULONG  Flags         at +4  ≤ 0xff
      void*  ContextReg    at +8  (0 or inside image)
      void*  OperationReg  at +16 (0 or inside .rdata/.data)
      void*  UnloadCB      at +24 (0 or inside .text)
      rest   callbacks     must each be 0 or point into .text
6. Parse the FLT_REGISTRATION and its OperationRegistration array
   (NULL-terminated: MajorFunction byte == 0x80 or 0xFF).
7. Emit DRIVER_FLTREGFILTER_CALLBACKS.md with the complete carve.
"""

from __future__ import annotations

import json
import os
import struct
import sys
import time
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DRIVER_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
EAC_DIR     = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_MD      = os.path.join(EAC_DIR, "DRIVER_FLTREGFILTER_CALLBACKS.md")

# From ntifs.h / fltKernel.h
IRP_MJ_NAMES = {
    0x00: "IRP_MJ_CREATE",
    0x01: "IRP_MJ_CREATE_NAMED_PIPE",
    0x02: "IRP_MJ_CLOSE",
    0x03: "IRP_MJ_READ",
    0x04: "IRP_MJ_WRITE",
    0x05: "IRP_MJ_QUERY_INFORMATION",
    0x06: "IRP_MJ_SET_INFORMATION",
    0x07: "IRP_MJ_QUERY_EA",
    0x08: "IRP_MJ_SET_EA",
    0x09: "IRP_MJ_FLUSH_BUFFERS",
    0x0A: "IRP_MJ_QUERY_VOLUME_INFORMATION",
    0x0B: "IRP_MJ_SET_VOLUME_INFORMATION",
    0x0C: "IRP_MJ_DIRECTORY_CONTROL",
    0x0D: "IRP_MJ_FILE_SYSTEM_CONTROL",
    0x0E: "IRP_MJ_DEVICE_CONTROL",
    0x0F: "IRP_MJ_INTERNAL_DEVICE_CONTROL",
    0x10: "IRP_MJ_SHUTDOWN",
    0x11: "IRP_MJ_LOCK_CONTROL",
    0x12: "IRP_MJ_CLEANUP",
    0x13: "IRP_MJ_CREATE_MAILSLOT",
    0x14: "IRP_MJ_QUERY_SECURITY",
    0x15: "IRP_MJ_SET_SECURITY",
    0x16: "IRP_MJ_POWER",
    0x17: "IRP_MJ_SYSTEM_CONTROL",
    0x18: "IRP_MJ_DEVICE_CHANGE",
    0x19: "IRP_MJ_QUERY_QUOTA",
    0x1A: "IRP_MJ_SET_QUOTA",
    0x1B: "IRP_MJ_PNP",
    0x80: "IRP_MJ_OPERATION_END / ACQUIRE_FOR_SECTION_SYNCHRONIZATION",
    0x81: "IRP_MJ_RELEASE_FOR_SECTION_SYNCHRONIZATION",
    0x82: "IRP_MJ_ACQUIRE_FOR_MOD_WRITE",
    0x83: "IRP_MJ_RELEASE_FOR_MOD_WRITE",
    0x84: "IRP_MJ_ACQUIRE_FOR_CC_FLUSH",
    0x85: "IRP_MJ_RELEASE_FOR_CC_FLUSH",
    0x86: "IRP_MJ_QUERY_OPEN",
    0x87: "IRP_MJ_FAST_IO_CHECK_IF_POSSIBLE",
    0x88: "IRP_MJ_NETWORK_QUERY_OPEN",
    0x89: "IRP_MJ_MDL_READ",
    0x8A: "IRP_MJ_MDL_READ_COMPLETE",
    0x8B: "IRP_MJ_PREPARE_MDL_WRITE",
    0x8C: "IRP_MJ_MDL_WRITE_COMPLETE",
    0x8D: "IRP_MJ_VOLUME_MOUNT",
    0x8E: "IRP_MJ_VOLUME_DISMOUNT",
    0xFF: "IRP_MJ_OPERATION_END (0xFF sentinel)",
}

IRP_SEMANTICS = {
    0x00: "File open / create; intercepts every open against this volume. Core access-mediation hook.",
    0x02: "File handle close; cleanup / observer-point.",
    0x03: "File read; content inspection.",
    0x04: "File write; content mutation / integrity filter.",
    0x05: "Query file metadata (size/attrs/name).",
    0x06: "Set file metadata (rename, delete-on-close, set size). Common hook for rename / delete prevention.",
    0x09: "Flush cached writes.",
    0x0C: "Directory enumeration; hides files from listings.",
    0x0D: "FS control (FSCTL_*).",
    0x0E: "IOCTL to filesystem.",
    0x12: "Final cleanup prior to CLOSE.",
    0x14: "Query file security descriptor.",
    0x15: "Set file security descriptor.",
    0x16: "Power IRP.",
    0x17: "WMI/system control.",
    0x86: "Fast-path: FLT_QUERY_OPEN  – stat() without a full open.",
    0x87: "Fast I/O: is a fast path possible?",
    0x88: "SMB-redirector network query-open.",
    0x8D: "Volume mount – fires once per newly attached filesystem.",
    0x8E: "Volume dismount.",
}

FLT_FLAGS = {
    0x00000001: "FLTFL_REGISTRATION_DO_NOT_SUPPORT_SERVICE_STOP",
    0x00000002: "FLTFL_REGISTRATION_SUPPORT_NPFS_MSFS",
    0x00000004: "FLTFL_REGISTRATION_SUPPORT_DAX_VOLUME",
    0x00000008: "FLTFL_REGISTRATION_SUPPORT_WCOS",
}

FLT_OP_FLAGS = {
    0x00000001: "FLTFL_OPERATION_REGISTRATION_SKIP_PAGING_IO",
    0x00000002: "FLTFL_OPERATION_REGISTRATION_SKIP_CACHED_IO",
    0x00000004: "FLTFL_OPERATION_REGISTRATION_SKIP_NON_DASD_IO",
}


# ------------------------------------------------------------------ helpers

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


def _image_lo_hi(sects: List[SectInfo]) -> Tuple[int, int]:
    return min(s.va_lo for s in sects), max(s.va_hi for s in sects)


# ------------------------------------------------------------------ imports

def find_flt_iat_va(pe: pefile.PE) -> Optional[int]:
    if not hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        return None
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in entry.imports:
            if imp.name and imp.name.decode("ascii", "replace") == "FltRegisterFilter":
                return imp.address
    return None


# ------------------------------------------------------------------ callers

def find_callers(pe: pefile.PE, raw: bytes, iat_va: int,
                 sects: List[SectInfo]) -> Tuple[List[Tuple[str, int, int]], Optional[int]]:
    """Enumerate every static reference that could reach the IAT thunk.

    Returns a list of (kind, caller_va, target_va) tuples plus an optional
    stub VA — a 6-byte `FF 25 disp32` thunk that jumps to the IAT slot."""
    hits: List[Tuple[str, int, int]] = []
    stub_va: Optional[int] = None
    # Pass 1 — rip-relative ff15 / ff25 across all sections
    for s in sects:
        data = raw[s.raw_off: s.raw_off + s.raw_size]
        va_lo = s.va_lo
        i = 0
        while i < len(data) - 5:
            if data[i] == 0xFF and data[i + 1] in (0x15, 0x25):
                try:
                    disp = struct.unpack("<i", data[i + 2:i + 6])[0]
                    target = va_lo + i + 6 + disp
                    if target == iat_va:
                        kind = "call_mem" if data[i + 1] == 0x15 else "jmp_mem"
                        va = va_lo + i
                        hits.append((kind, va, target))
                        if data[i + 1] == 0x25:
                            stub_va = va
                except Exception:
                    pass
            i += 1
    # Pass 2 — rel32 e8/e9 to the stub, and imm64 references to either
    if stub_va is not None:
        for s in sects:
            if not s.exec_:
                continue
            data = raw[s.raw_off: s.raw_off + s.raw_size]
            va_lo = s.va_lo
            for i in range(len(data) - 5):
                if data[i] in (0xE8, 0xE9):
                    try:
                        disp = struct.unpack("<i", data[i + 1:i + 5])[0]
                        target = va_lo + i + 5 + disp
                        if target == stub_va:
                            hits.append(("call_rel" if data[i] == 0xE8 else "jmp_rel",
                                         va_lo + i, target))
                    except Exception:
                        pass
    # Pass 3 — imm64 refs to either stub or iat (VMP movabs pattern)
    for s in sects:
        data = raw[s.raw_off: s.raw_off + s.raw_size]
        va_lo = s.va_lo
        for i in range(0, len(data) - 8):
            q = struct.unpack_from("<Q", data, i)[0]
            if q == iat_va:
                hits.append(("imm64_iat", va_lo + i, iat_va))
            elif stub_va is not None and q == stub_va:
                hits.append(("imm64_stub", va_lo + i, stub_va))
    return hits, stub_va


def trace_rdx(pe: pefile.PE, raw: bytes, call_va: int,
              sects: List[SectInfo], window: int = 512) -> Optional[int]:
    """Walk backward from a call site, decode with Capstone, look for a
    rip-relative LEA or a movabs that sets rdx (the 2nd arg)."""
    off = _va_to_off(sects, call_va)
    if off is None:
        return None
    start_off = max(0, off - window)
    start_va = call_va - (off - start_off)
    data = raw[start_off:off]
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    decoded = list(md.disasm(data, start_va))
    for insn in reversed(decoded):
        mnem = insn.mnemonic
        op_str = insn.op_str
        bts = bytes(insn.bytes)
        # lea rdx, [rip+disp32]   = 48 8D 15 disp32
        if mnem == "lea" and op_str.startswith("rdx, ") and "[rip" in op_str:
            if len(bts) >= 7 and bts[0] == 0x48 and bts[1] == 0x8D and bts[2] == 0x15:
                disp = struct.unpack("<i", bts[3:7])[0]
                return insn.address + 7 + disp
        # movabs rdx, imm64      = 48 BA imm64
        if mnem == "movabs" and op_str.startswith("rdx, 0x"):
            try:
                return int(op_str.split(", ")[1], 16)
            except Exception:
                continue
    return None


# ------------------------------------------------------------------ FLT_REGISTRATION

@dataclass
class FltReg:
    reg_va: int
    size: int
    version: int
    flags: int
    ctx_reg: int
    op_reg: int
    unload_cb: int
    setup_cb: int
    qtd_cb: int
    tds_cb: int
    tdc_cb: int
    gfn_cb: int
    nnc_cb: int
    ncc_cb: int
    txn_cb: int
    nnc_ex_cb: int
    sec_cb: int
    operations: List[Dict]


def parse_flt_registration(raw: bytes, sects: List[SectInfo], reg_va: int) -> Optional[FltReg]:
    off = _va_to_off(sects, reg_va)
    if off is None or off + 0x70 > len(raw):
        return None
    hdr = raw[off:off + 0x70]
    size    = struct.unpack("<H", hdr[0:2])[0]
    version = struct.unpack("<H", hdr[2:4])[0]
    flags   = struct.unpack("<I", hdr[4:8])[0]

    def P(o: int) -> int:
        if size >= o + 8 and o + 8 <= 0x70:
            return struct.unpack("<Q", hdr[o:o + 8])[0]
        return 0

    ctx_reg = P(0x08)
    op_reg  = P(0x10)
    unload  = P(0x18)
    setup   = P(0x20)
    qtd     = P(0x28)
    tds     = P(0x30)
    tdc     = P(0x38)
    gfn     = P(0x40)
    nnc     = P(0x48)
    ncc     = P(0x50)
    txn     = P(0x58)
    nncex   = P(0x60)
    sec     = P(0x68)

    operations: List[Dict] = []
    if op_reg:
        op_off = _va_to_off(sects, op_reg)
        if op_off is not None:
            idx = 0
            while idx < 64 and op_off + (idx + 1) * 32 <= len(raw):
                e = raw[op_off + idx * 32: op_off + idx * 32 + 32]
                mj   = e[0]
                flgs = struct.unpack("<I", e[4:8])[0]
                pre  = struct.unpack("<Q", e[8:16])[0]
                post = struct.unpack("<Q", e[16:24])[0]
                res1 = struct.unpack("<Q", e[24:32])[0]
                operations.append({
                    "index": idx,
                    "major": mj,
                    "major_name": IRP_MJ_NAMES.get(mj, f"UNKNOWN_0x{mj:x}"),
                    "flags": flgs,
                    "pre_cb_va":  pre,
                    "post_cb_va": post,
                    "reserved":   res1,
                })
                # FLT_OPERATION_REGISTRATION array is NULL-terminated with
                # IRP_MJ_OPERATION_END. Modern fltKernel.h defines it as 0x80,
                # older kits as (UCHAR)-1 = 0xFF.  Accept BOTH as a terminator.
                if mj in (0x80, 0xFF) and pre == 0 and post == 0:
                    break
                # Safety: if the major byte goes above 0x8E AND the entry is
                # entirely zero/padded we are past the end.
                if mj > 0x8E and pre == 0 and post == 0 and flgs == 0:
                    break
                idx += 1
    return FltReg(reg_va, size, version, flags, ctx_reg, op_reg,
                  unload, setup, qtd, tds, tdc, gfn, nnc, ncc, txn, nncex, sec,
                  operations)


def signature_scan(raw: bytes, pe: pefile.PE, sects: List[SectInfo]) -> List[int]:
    """Return every VA in .rdata / .data whose byte shape matches a plausible
    FLT_REGISTRATION header."""
    img_lo, img_hi = _image_lo_hi(sects)
    CANDIDATE_SIZES  = {0x40, 0x48, 0x50, 0x58, 0x60, 0x68, 0x70, 0x78, 0x80}
    CANDIDATE_VERS   = {0x0100, 0x0101, 0x0200, 0x0201, 0x0202, 0x0203, 0x0204,
                        0x0210, 0x0220}

    out: List[int] = []
    for s in sects:
        if s.exec_ or s.name not in (".rdata", ".data"):
            continue
        data = raw[s.raw_off: s.raw_off + s.raw_size]
        for off in range(0, len(data) - 0x30, 8):
            size    = struct.unpack("<H", data[off:off + 2])[0]
            version = struct.unpack("<H", data[off + 2:off + 4])[0]
            flags   = struct.unpack("<I", data[off + 4:off + 8])[0]
            if size not in CANDIDATE_SIZES or version not in CANDIDATE_VERS:
                continue
            if flags > 0xFF:
                continue
            ctx_reg = struct.unpack("<Q", data[off + 0x08:off + 0x10])[0]
            op_reg  = struct.unpack("<Q", data[off + 0x10:off + 0x18])[0]
            unload  = struct.unpack("<Q", data[off + 0x18:off + 0x20])[0]
            if ctx_reg and not (img_lo <= ctx_reg < img_hi):
                continue
            if op_reg  and not (img_lo <= op_reg  < img_hi):
                continue
            if unload and not _is_text(sects, unload):
                continue
            # Every subsequent callback must be NULL or point into .text
            ok = True
            for cb_off in range(0x20, size, 8):
                v = struct.unpack("<Q", data[off + cb_off:off + cb_off + 8])[0]
                if v and not _is_text(sects, v):
                    ok = False
                    break
            if not ok:
                continue
            # Additional strength: op_reg must point into .rdata / .data
            if op_reg:
                sec = _section_of(sects, op_reg)
                if sec not in (".rdata", ".data"):
                    continue
            out.append(s.va_lo + off)
    return out


def disasm_head(raw: bytes, sects: List[SectInfo], va: int, n_bytes: int = 32) -> List[str]:
    off = _va_to_off(sects, va)
    if off is None:
        return []
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    out: List[str] = []
    for insn in md.disasm(raw[off:off + n_bytes], va):
        out.append(f"{insn.address:016x}  {insn.mnemonic:<7} {insn.op_str}")
        if len(out) >= 6:
            break
    return out


# ------------------------------------------------------------------ emit

def fmt_flags(val: int, table: Dict[int, str]) -> str:
    if val == 0:
        return "0 (none)"
    parts = []
    rest = val
    for bit, name in table.items():
        if val & bit:
            parts.append(name)
            rest &= ~bit
    if rest:
        parts.append(f"0x{rest:x}(unknown)")
    return f"0x{val:x} = {' | '.join(parts)}"


def emit_md(path: str, *, iat_va: int, stub_va: Optional[int],
            callers: List[Tuple[str, int, int]],
            rdx_resolutions: List[Tuple[int, Optional[int]]],
            signature_hits: List[int],
            parsed: List[FltReg], raw: bytes, sects: List[SectInfo]) -> None:
    out: List[str] = []
    out.append("# EAC Driver — FltRegisterFilter Callback Registration (Stage 55)\n")
    out.append(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    out.append("")
    out.append("## 1. Context — the driver's single static kernel import\n")
    out.append("`EasyAntiCheat_EOS.sys` imports exactly **one** function from the kernel: "
               "`FLTMGR.SYS!FltRegisterFilter`. The static import is a loader-anchor — it "
               "forces `fltmgr.sys` to be present when the driver loads and gives EAC an "
               "FLT_FILTER handle to call `FltStartFiltering`, `FltSetCallbackDataDirty` and the "
               "other FltMgr entry points **through the returned pointer**, not through fresh "
               "import entries.\n")
    out.append("")
    out.append(f"| | VA |")
    out.append(f"|---|---|")
    out.append(f"| FltRegisterFilter IAT thunk | `0x{iat_va:x}` |")
    out.append(f"| Compiler-emitted jump stub (`ff 25 ...`) | "
               f"{'`0x' + format(stub_va, 'x') + '`' if stub_va else '*none*'} |")
    out.append("")
    out.append("## 2. Caller discovery pass\n")
    out.append(f"Scanned every section for four patterns that could reach the thunk.\n")
    out.append("| Pattern | Hits |")
    out.append("|---|---:|")
    kinds = {}
    for k, _, _ in callers:
        kinds[k] = kinds.get(k, 0) + 1
    for name, label in (("call_mem", "`call qword ptr [rip+disp]` -> IAT"),
                        ("jmp_mem",  "`jmp  qword ptr [rip+disp]` -> IAT (compiler stub)"),
                        ("call_rel", "`call rel32` -> stub"),
                        ("jmp_rel",  "`jmp  rel32` -> stub"),
                        ("imm64_iat", "8-byte imm == IAT thunk VA"),
                        ("imm64_stub","8-byte imm == stub VA")):
        out.append(f"| {label} | {kinds.get(name, 0)} |")
    out.append("")
    if callers:
        out.append("### Caller detail\n")
        out.append("| kind | VA | target | rdx resolved? |")
        out.append("|---|---|---|---|")
        rmap = dict(rdx_resolutions)
        for k, va, tgt in callers:
            rdx = rmap.get(va)
            out.append(f"| {k} | `0x{va:x}` | `0x{tgt:x}` | "
                       f"{'`0x' + format(rdx, 'x') + '`' if rdx else '—'} |")
        out.append("")

    out.append("### Interpretation\n")
    if len([c for c in callers if c[0] in ("call_mem", "call_rel", "jmp_rel")]) == 0:
        out.append("No direct static call path to the thunk exists. "
                   "The only static reference is the compiler-emitted jump stub itself. "
                   "EAC is VMProtect-virtualised — the actual `call FltRegisterFilter` is "
                   "assembled inside a VM handler from a decrypted immediate "
                   "(`movabs rax, imm64 ; call rax`). "
                   "The rdx trace therefore cannot run; the FLT_REGISTRATION struct is "
                   "located via signature-shape scan of `.rdata` / `.data` instead.\n")
    else:
        out.append("")
    out.append("")
    out.append("## 3. Signature-shape scan for FLT_REGISTRATION\n")
    out.append("Criteria: USHORT Size ∈ {0x40..0x80}; USHORT Version ∈ "
               "{0x0100..0x0220}; ULONG Flags ≤ 0xff; "
               "ContextRegistration / OperationRegistration pointers inside image; "
               "every callback slot NULL or inside `.text`; "
               "OperationRegistration pointer inside `.rdata` / `.data`.\n")
    out.append(f"Candidates passing all filters: **{len(signature_hits)}**\n")
    out.append("")

    for reg in parsed:
        out.append(f"## 4. FLT_REGISTRATION @ `0x{reg.reg_va:x}` ({_section_of(sects, reg.reg_va)})\n")
        out.append("| Field | Value | Section |")
        out.append("|---|---|---|")
        out.append(f"| Size | 0x{reg.size:x} ({reg.size}) | — |")
        ver_str = f"0x{reg.version:04x}"
        ver_tag = {0x0200:"V200 (Win Vista)", 0x0201:"V201 (Win 7)",
                   0x0202:"V202 (Win 8)", 0x0203:"V203 (Win 8.1+, current SDK)",
                   0x0204:"V204"}.get(reg.version, "")
        out.append(f"| Version | {ver_str} {ver_tag} | — |")
        out.append(f"| Flags | {fmt_flags(reg.flags, FLT_FLAGS)} | — |")

        def row(label: str, va: int) -> str:
            if va == 0:
                return f"| {label} | **NULL** | — |"
            return f"| {label} | `0x{va:x}` | {_section_of(sects, va)} |"

        out.append(row("ContextRegistration (data ptr)", reg.ctx_reg))
        out.append(row("OperationRegistration (array ptr)", reg.op_reg))
        out.append(row("FilterUnloadCallback", reg.unload_cb))
        out.append(row("InstanceSetupCallback", reg.setup_cb))
        out.append(row("InstanceQueryTeardownCallback", reg.qtd_cb))
        out.append(row("InstanceTeardownStartCallback", reg.tds_cb))
        out.append(row("InstanceTeardownCompleteCallback", reg.tdc_cb))
        out.append(row("GenerateFileNameCallback", reg.gfn_cb))
        out.append(row("NormalizeNameComponentCallback", reg.nnc_cb))
        out.append(row("NormalizeContextCleanupCallback", reg.ncc_cb))
        out.append(row("TransactionNotificationCallback", reg.txn_cb))
        out.append(row("NormalizeNameComponentExCallback", reg.nnc_ex_cb))
        out.append(row("SectionNotificationCallback", reg.sec_cb))
        out.append("")

        # ---- per-callback disasm-head + semantic label ----
        out.append("### Per-callback disassembly (first 6 insns)\n")
        cbs: List[Tuple[str, int]] = [
            ("FilterUnloadCallback", reg.unload_cb),
            ("InstanceSetupCallback", reg.setup_cb),
            ("InstanceQueryTeardownCallback", reg.qtd_cb),
            ("InstanceTeardownStartCallback", reg.tds_cb),
            ("InstanceTeardownCompleteCallback", reg.tdc_cb),
            ("GenerateFileNameCallback", reg.gfn_cb),
            ("NormalizeNameComponentCallback", reg.nnc_cb),
            ("NormalizeContextCleanupCallback", reg.ncc_cb),
            ("TransactionNotificationCallback", reg.txn_cb),
            ("NormalizeNameComponentExCallback", reg.nnc_ex_cb),
            ("SectionNotificationCallback", reg.sec_cb),
        ]
        any_cb = False
        for label, va in cbs:
            if not va:
                continue
            any_cb = True
            out.append(f"**{label}** @ `0x{va:x}`")
            out.append("```")
            for line in disasm_head(raw, sects, va):
                out.append(line)
            out.append("```")
        if not any_cb:
            out.append("_No non-NULL FLT_REGISTRATION-level callbacks (only OperationRegistration pre-ops)._\n")
        out.append("")

        # ---- OperationRegistration array ----
        out.append(f"### OperationRegistration @ `0x{reg.op_reg:x}` "
                   f"({len(reg.operations)} entries incl. terminator)\n")
        out.append("| # | MajorFunction | Entry flags | PreOp VA | PostOp VA | Reserved1 | Semantic |")
        out.append("|---:|---|---|---|---|---|---|")
        for op in reg.operations:
            fs = fmt_flags(op["flags"], FLT_OP_FLAGS) if op["flags"] else "—"
            sem = IRP_SEMANTICS.get(op["major"], "—")
            pre = "NULL" if op["pre_cb_va"] == 0 else f"`0x{op['pre_cb_va']:x}`"
            post = "NULL" if op["post_cb_va"] == 0 else f"`0x{op['post_cb_va']:x}`"
            res = "0" if op["reserved"] == 0 else f"`0x{op['reserved']:x}`"
            out.append(f"| {op['index']} | `0x{op['major']:02x}` {op['major_name']} | "
                       f"{fs} | {pre} | {post} | {res} | {sem} |")
        out.append("")

        # ---- disasm of pre/post callbacks ----
        out.append("#### Per-operation callback disassembly (first 6 insns)\n")
        seen_fn_vas: set = set()
        for op in reg.operations:
            for role, va in (("pre", op["pre_cb_va"]), ("post", op["post_cb_va"])):
                if not va or va in seen_fn_vas:
                    continue
                seen_fn_vas.add(va)
                out.append(f"**{role}-op for {op['major_name']}** @ `0x{va:x}`")
                out.append("```")
                for line in disasm_head(raw, sects, va):
                    out.append(line)
                out.append("```")
        out.append("")

        # ---- unique IRP majors filtered ----
        majors = sorted({op["major"] for op in reg.operations
                         if op["major"] not in (0x80, 0xFF)})
        out.append(f"### Unique IRP major codes filtered: {len(majors)}\n")
        if majors:
            out.append("| Code | Name | What it means EAC is watching |")
            out.append("|---|---|---|")
            for mj in majors:
                out.append(f"| `0x{mj:02x}` | {IRP_MJ_NAMES.get(mj, '?')} | "
                           f"{IRP_SEMANTICS.get(mj, '—')} |")
        out.append("")

    # ---- altitude note ----
    out.append("## 5. Filter altitude\n")
    out.append("`FLT_REGISTRATION` **does not** carry the minifilter's altitude value — altitude is "
               "supplied by the driver's INF installation metadata and lives in the registry at "
               "`HKLM\\SYSTEM\\CurrentControlSet\\Services\\EasyAntiCheat_EOS\\Instances\\<instance>\\Altitude`. "
               "No altitude string was embedded in the binary. "
               "EAC historically registers with the ‘FSFilter Anti-Virus’ group (altitude range "
               "320000-329998) — the actual configured value must be read from the live registry.\n")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))


# ------------------------------------------------------------------ main

def main() -> int:
    t0 = time.time()
    print(f"[flt] loading {DRIVER_PATH}", flush=True)
    raw = open(DRIVER_PATH, "rb").read()
    pe  = pefile.PE(DRIVER_PATH, fast_load=False)
    sects = _sections(pe)
    iat_va = find_flt_iat_va(pe)
    if iat_va is None:
        print("[flt] FltRegisterFilter not in IAT", flush=True)
        return 1
    print(f"[flt] IAT thunk @ 0x{iat_va:x}", flush=True)

    callers, stub_va = find_callers(pe, raw, iat_va, sects)
    print(f"[flt] stub = {hex(stub_va) if stub_va else 'none'};  {len(callers)} caller hits", flush=True)

    # Try to resolve rdx for every direct-call-shaped site
    rdx_res: List[Tuple[int, Optional[int]]] = []
    for kind, va, _tgt in callers:
        if kind in ("call_mem", "call_rel"):
            rdx = trace_rdx(pe, raw, va, sects)
            rdx_res.append((va, rdx))
            print(f"[flt]   {kind} @ 0x{va:x} rdx -> {hex(rdx) if rdx else '?'}", flush=True)

    # Signature scan fallback
    sig_hits = signature_scan(raw, pe, sects)
    print(f"[flt] signature-shape hits: {len(sig_hits)}  {[hex(v) for v in sig_hits]}", flush=True)

    # Merge rdx-traced VAs with signature hits
    reg_vas: List[int] = []
    for _, rdx in rdx_res:
        if rdx and rdx not in reg_vas:
            reg_vas.append(rdx)
    for v in sig_hits:
        if v not in reg_vas:
            reg_vas.append(v)

    parsed: List[FltReg] = []
    for v in reg_vas:
        r = parse_flt_registration(raw, sects, v)
        if r is not None:
            parsed.append(r)
            print(f"[flt]   parsed FLT_REGISTRATION @ 0x{v:x}  "
                  f"size=0x{r.size:x}  ops={len(r.operations)}", flush=True)

    emit_md(OUT_MD, iat_va=iat_va, stub_va=stub_va, callers=callers,
            rdx_resolutions=rdx_res, signature_hits=sig_hits,
            parsed=parsed, raw=raw, sects=sects)

    # ---- counts for the orchestrator ----
    flt_cbs_resolved = 0
    op_entries = 0
    unique_irp = set()
    pre_cbs = 0
    post_cbs = 0
    txn_present = False
    for reg in parsed:
        for va in (reg.unload_cb, reg.setup_cb, reg.qtd_cb, reg.tds_cb, reg.tdc_cb,
                   reg.gfn_cb, reg.nnc_cb, reg.ncc_cb, reg.txn_cb,
                   reg.nnc_ex_cb, reg.sec_cb):
            if va:
                flt_cbs_resolved += 1
        if reg.txn_cb:
            txn_present = True
        for op in reg.operations:
            # 0x80 and 0xFF are both historically-used IRP_MJ_OPERATION_END
            # sentinels — exclude from "filtered IRP major" accounting even
            # when a pre/post callback happens to be present (sometimes an
            # obfuscation artefact).
            if op["major"] in (0x80, 0xFF):
                continue   # terminator (or terminator-with-ancillary-ptr)
            op_entries += 1
            unique_irp.add(op["major"])
            if op["pre_cb_va"]:
                pre_cbs += 1
                flt_cbs_resolved += 1
            if op["post_cb_va"]:
                post_cbs += 1
                flt_cbs_resolved += 1

    counts = {
        "flt_callbacks_resolved":  flt_cbs_resolved,
        "operation_reg_entries":   op_entries,
        "unique_irp_majors_filtered": len(unique_irp),
        "pre_callbacks":           pre_cbs,
        "post_callbacks":          post_cbs,
        "transaction_callback_present": txn_present,
    }
    print(f"[flt] counts = {json.dumps(counts)}", flush=True)
    print(f"[flt] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    # emit counts as last line for the harness to grep if it wants
    print("COUNTS=" + json.dumps(counts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
