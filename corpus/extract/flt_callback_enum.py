#!/usr/bin/env python3
"""
flt_callback_enum.py — enumerate EVERY FLT_REGISTRATION callback in the EAC
driver.  The driver imports exactly ONE kernel API: FltRegisterFilter.  That
function takes a pointer to a FLT_REGISTRATION struct containing a callback
table — the full list of filesystem operations EAC intercepts.

Strategy (purely static, byte-driven):

  1. Find the IAT thunk for FltRegisterFilter in the driver.
  2. Find every `call qword ptr [iat_va]` instruction via capstone.
  3. For each call site, walk backward a few instructions to find what
     loads rcx / rdx — these are the (PFLT_REGISTRATION, PFLT_FILTER*)
     parameters.
  4. If rcx is an `lea rcx, [rip + disp]`, compute the FLT_REGISTRATION VA.
  5. Read the FLT_REGISTRATION struct from .rdata / .data:
        ULONG Size
        USHORT Version
        FLT_REGISTRATION_FLAGS Flags
        PCFLT_CONTEXT_REGISTRATION ContextRegistration
        PCFLT_OPERATION_REGISTRATION OperationRegistration    <-- the real list
        PFLT_FILTER_UNLOAD_CALLBACK FilterUnloadCallback
        PFLT_INSTANCE_SETUP_CALLBACK InstanceSetupCallback
        ... etc
  6. Walk the OperationRegistration array (terminated by IRP_MJ_OPERATION_END
     = 0x80) and emit every (MajorFunction, PreOp_fn_VA, PostOp_fn_VA).

Output: FLT_CALLBACKS.md
"""

from __future__ import annotations

import os
import struct
import sys
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DRIVER_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
EACDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_MD = os.path.join(EACDIR, "FLT_CALLBACKS.md")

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
    0x80: "IRP_MJ_ACQUIRE_FOR_SECTION_SYNCHRONIZATION",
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
    0xFF: "IRP_MJ_OPERATION_END",
}


def _va_to_off(pe: pefile.PE, va: int) -> Optional[int]:
    base = pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if va_s <= va < va_e:
            return s.PointerToRawData + (va - va_s)
    return None


def _section_of(pe: pefile.PE, va: int) -> str:
    base = pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if va_s <= va < va_e:
            return s.Name.rstrip(b"\x00").decode("ascii", "ignore")
    return "?"


def find_flt_iat_va(pe: pefile.PE) -> Optional[int]:
    """Find the IAT thunk VA for fltmgr.sys!FltRegisterFilter."""
    base = pe.OPTIONAL_HEADER.ImageBase
    if not hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        return None
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in entry.imports:
            if imp.name and imp.name.decode("ascii", "replace") == "FltRegisterFilter":
                return imp.address
    return None


def find_call_sites(pe: pefile.PE, raw: bytes, iat_va: int) -> List[int]:
    """Find every `call qword ptr [rip+disp]` where rip+disp == iat_va.
    Scan every executable section with capstone.  Return call-instruction VAs."""
    base = pe.OPTIONAL_HEADER.ImageBase
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    sites: List[int] = []
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = base + s.VirtualAddress
        size = min(max(s.Misc_VirtualSize, s.SizeOfRawData), len(raw) - s.PointerToRawData)
        if size <= 0:
            continue
        data = raw[s.PointerToRawData:s.PointerToRawData + size]
        for i in md.disasm(data, va_s):
            if i.mnemonic != "call":
                continue
            if "[rip" not in i.op_str:
                continue
            # capstone operand access to compute target VA
            try:
                if len(i.operands) == 1 and i.operands[0].type == 3:   # X86_OP_MEM
                    disp = i.operands[0].mem.disp
                    target_va = i.address + i.size + disp
                    if target_va == iat_va:
                        sites.append(i.address)
            except Exception:
                continue
    return sites


def disasm_backward(pe: pefile.PE, raw: bytes, call_va: int, window_before: int = 256) -> List[Tuple[int, str, str, bytes]]:
    """Return a capstone decode of the <= window_before bytes BEFORE call_va.
    Returns list of (va, mnemonic, op_str, raw_bytes).  The decode is
    linear from a guessed earlier start — may hallucinate first few insns,
    but after ~16 bytes converges on real instruction boundaries."""
    off = _va_to_off(pe, call_va)
    if off is None:
        return []
    start_va = call_va - window_before
    start_off = max(0, off - window_before)
    data = raw[start_off:off]
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    insns = list(md.disasm(data, start_va))
    return [(i.address, i.mnemonic, i.op_str, bytes(i.bytes)) for i in insns]


def extract_rcx_lea(backward: List[Tuple[int,str,str,bytes]], call_va: int) -> Optional[int]:
    """Look through the last ~24 instructions before call_va for an `lea rcx, [rip+disp]`
    (the opcode is `48 8d 0d disp32`).  Return the computed target VA."""
    for va, mnem, op_str, bts in reversed(backward):
        if mnem == "lea" and op_str.startswith("rcx, ") and "[rip" in op_str:
            # Use the raw bytes for the correct disp32 computation.
            # lea rcx, [rip+disp32] = 48 8d 0d disp32
            if len(bts) >= 7 and bts[0] == 0x48 and bts[1] == 0x8d and bts[2] == 0x0d:
                disp = struct.unpack("<i", bts[3:7])[0]
                return va + 7 + disp
        # Direct mov rcx, imm64 (48 b9 imm64)
        if mnem == "movabs" and op_str.startswith("rcx, 0x"):
            try:
                return int(op_str.split(", ")[1], 16)
            except ValueError:
                continue
    return None


def dump_flt_registration(raw: bytes, pe: pefile.PE, reg_va: int) -> Optional[Dict[str, Any]]:
    """Read the FLT_REGISTRATION struct at reg_va and dereference
    OperationRegistration to enumerate every callback."""
    off = _va_to_off(pe, reg_va)
    if off is None or off + 0x50 > len(raw):
        return None
    hdr = raw[off:off + 0x50]
    # typedef struct _FLT_REGISTRATION {
    #   USHORT Size;                       // off 0
    #   USHORT Version;                    // off 2
    #   ULONG  Flags;                      // off 4
    #   PCFLT_CONTEXT_REGISTRATION ContextRegistration;    // off 8  (ptr)
    #   PCFLT_OPERATION_REGISTRATION OperationRegistration;// off 10 (ptr)
    #   PFLT_FILTER_UNLOAD_CALLBACK FilterUnloadCallback;  // off 18 (ptr)
    #   PFLT_INSTANCE_SETUP_CALLBACK InstanceSetupCallback;// off 20 (ptr)
    #   PFLT_INSTANCE_QUERY_TEARDOWN_CALLBACK ...;         // off 28 (ptr)
    #   PFLT_INSTANCE_TEARDOWN_START_CALLBACK ...;         // off 30
    #   PFLT_INSTANCE_TEARDOWN_COMPLETE_CALLBACK ...;      // off 38
    #   PFLT_GENERATE_FILE_NAME ...;                       // off 40
    #   PFLT_NORMALIZE_NAME_COMPONENT ...;                 // off 48
    #   PFLT_NORMALIZE_CONTEXT_CLEANUP ...;                // off 50 (end of v2)
    # } FLT_REGISTRATION;
    size      = struct.unpack("<H", hdr[0x00:0x02])[0]
    version   = struct.unpack("<H", hdr[0x02:0x04])[0]
    flags     = struct.unpack("<I", hdr[0x04:0x08])[0]
    ctx_reg   = struct.unpack("<Q", hdr[0x08:0x10])[0]
    op_reg    = struct.unpack("<Q", hdr[0x10:0x18])[0]
    unload_cb = struct.unpack("<Q", hdr[0x18:0x20])[0]
    setup_cb  = struct.unpack("<Q", hdr[0x20:0x28])[0]
    qtd_cb    = struct.unpack("<Q", hdr[0x28:0x30])[0]
    tds_cb    = struct.unpack("<Q", hdr[0x30:0x38])[0]
    tdc_cb    = struct.unpack("<Q", hdr[0x38:0x40])[0]
    gfn_cb    = struct.unpack("<Q", hdr[0x40:0x48])[0] if size >= 0x48 else 0
    nnc_cb    = struct.unpack("<Q", hdr[0x48:0x50])[0] if size >= 0x50 else 0

    operations: List[Dict[str, Any]] = []
    if op_reg:
        op_off = _va_to_off(pe, op_reg)
        if op_off is not None:
            # FLT_OPERATION_REGISTRATION entry = 32 bytes:
            #   UCHAR MajorFunction (+ 3 pad); ULONG Flags;
            #   PFLT_PRE_OPERATION_CALLBACK PreOperation;
            #   PFLT_POST_OPERATION_CALLBACK PostOperation;
            #   PVOID Reserved1;
            idx = 0
            while op_off + idx * 32 + 32 <= len(raw) and idx < 64:
                e = raw[op_off + idx * 32: op_off + idx * 32 + 32]
                mj_fn = e[0]
                pad   = e[1:4]
                flgs  = struct.unpack("<I", e[4:8])[0]
                pre   = struct.unpack("<Q", e[8:16])[0]
                post  = struct.unpack("<Q", e[16:24])[0]
                res1  = struct.unpack("<Q", e[24:32])[0]
                operations.append({
                    "index": idx,
                    "major": mj_fn,
                    "major_name": IRP_MJ_NAMES.get(mj_fn, f"UNKNOWN_0x{mj_fn:x}"),
                    "flags": flgs,
                    "pre_cb_va":  pre,
                    "post_cb_va": post,
                    "reserved":   res1,
                })
                if mj_fn == 0x80:   # IRP_MJ_OPERATION_END
                    break
                idx += 1
    return {
        "reg_va":     reg_va,
        "size":       size,
        "version":    version,
        "flags":      flags,
        "ctx_reg":    ctx_reg,
        "op_reg":     op_reg,
        "unload_cb":  unload_cb,
        "setup_cb":   setup_cb,
        "qtd_cb":     qtd_cb,
        "tds_cb":     tds_cb,
        "tdc_cb":     tdc_cb,
        "gfn_cb":     gfn_cb,
        "nnc_cb":     nnc_cb,
        "operations": operations,
    }


def emit(reg_dumps: List[Dict[str, Any]], md_path: str) -> None:
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write("# EAC Driver — FltRegisterFilter Callback Enumeration\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("The driver's ONE static kernel import is `FLTMGR.SYS!FltRegisterFilter`.  "
                 "This script finds every call to that function, dereferences the "
                 "`FLT_REGISTRATION` struct passed in rcx, and enumerates the "
                 "`FLT_OPERATION_REGISTRATION` callback array it points to.  Every "
                 "filesystem operation EAC intercepts appears in the OperationRegistration "
                 "listing below — byte-verified from the driver's .rdata/.data.\n\n")
        if not reg_dumps:
            fh.write("## No FLT_REGISTRATION found\n\n"
                     "The call site was located but the rcx-setup LEA couldn't be decoded "
                     "(VMP obfuscation likely wraps the call).  Investigate manually with "
                     "the VA list printed by the script.\n")
            return
        for i, d in enumerate(reg_dumps):
            fh.write(f"## FLT_REGISTRATION @ `0x{d['reg_va']:x}` (call site #{i+1})\n\n")
            fh.write("| Field | Value |\n|---|---|\n")
            fh.write(f"| Size | 0x{d['size']:x} |\n")
            fh.write(f"| Version | 0x{d['version']:x} |\n")
            fh.write(f"| Flags | 0x{d['flags']:x} |\n")
            fh.write(f"| ContextRegistration | `0x{d['ctx_reg']:x}` |\n")
            fh.write(f"| OperationRegistration | `0x{d['op_reg']:x}` |\n")
            fh.write(f"| FilterUnloadCallback | `0x{d['unload_cb']:x}` |\n")
            fh.write(f"| InstanceSetupCallback | `0x{d['setup_cb']:x}` |\n")
            fh.write(f"| InstanceQueryTeardownCallback | `0x{d['qtd_cb']:x}` |\n")
            fh.write(f"| InstanceTeardownStartCallback | `0x{d['tds_cb']:x}` |\n")
            fh.write(f"| InstanceTeardownCompleteCallback | `0x{d['tdc_cb']:x}` |\n")
            fh.write(f"| GenerateFileNameCallback | `0x{d['gfn_cb']:x}` |\n")
            fh.write(f"| NormalizeNameComponentCallback | `0x{d['nnc_cb']:x}` |\n\n")
            if d['operations']:
                fh.write(f"### OperationRegistration array ({len(d['operations'])} entries)\n\n")
                fh.write("| # | MajorFunction | Flags | PreOperation | PostOperation |\n")
                fh.write("|---:|---|---:|---|---|\n")
                for op in d['operations']:
                    fh.write(f"| {op['index']} | `0x{op['major']:02x}` {op['major_name']} | "
                             f"0x{op['flags']:x} | "
                             f"`0x{op['pre_cb_va']:x}` | "
                             f"`0x{op['post_cb_va']:x}` |\n")
            fh.write("\n")


def main() -> int:
    t0 = time.time()
    print(f"[flt] loading driver {DRIVER_PATH}", flush=True)
    raw = open(DRIVER_PATH, "rb").read()
    pe = pefile.PE(DRIVER_PATH, fast_load=False)
    iat_va = find_flt_iat_va(pe)
    if iat_va is None:
        print("[flt] FltRegisterFilter NOT in import table")
        return 1
    print(f"[flt] FltRegisterFilter IAT thunk @ 0x{iat_va:x}", flush=True)
    sites = find_call_sites(pe, raw, iat_va)
    print(f"[flt] {len(sites)} call sites: {[hex(s) for s in sites]}", flush=True)
    reg_dumps: List[Dict[str, Any]] = []
    for site in sites:
        backward = disasm_backward(pe, raw, site, window_before=512)
        rcx = extract_rcx_lea(backward, site)
        print(f"[flt]   call @ 0x{site:x}  rcx resolved -> {hex(rcx) if rcx else '???'}", flush=True)
        if rcx is not None:
            dump = dump_flt_registration(raw, pe, rcx)
            if dump:
                reg_dumps.append(dump)
                print(f"[flt]     FLT_REGISTRATION @ 0x{rcx:x}  "
                      f"size=0x{dump['size']:x} ops={len(dump['operations'])}", flush=True)
    emit(reg_dumps, OUT_MD)
    print(f"[flt] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
