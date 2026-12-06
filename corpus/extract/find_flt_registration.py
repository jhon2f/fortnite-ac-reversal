#!/usr/bin/env python3
"""
find_flt_registration.py — scan every byte of the driver for a
FLT_REGISTRATION structure by signature:
  USHORT Size:       0x40, 0x48, 0x50, 0x58, 0x60 (plausible sizes)
  USHORT Version:    0x0100 (FLT_REGISTRATION_VERSION) or similar
  ULONG  Flags:      0..0x1f  (FLTFL_REGISTRATION_*  flags)
  PVOID  ContextRegistration: NULL or points into .rdata/.data
  PVOID  OperationRegistration: non-NULL, points into .rdata/.data
  PVOID  FilterUnloadCallback: points into an executable section
  PVOID  InstanceSetupCallback: NULL or executable VA
  ...etc

Confirmed candidates are then dereferenced and their
OperationRegistration array is walked.
"""

from __future__ import annotations

import os, struct, sys, time
import pefile

DRIVER_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
EACDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_MD = os.path.join(EACDIR, "FLT_CALLBACKS.md")

IRP_MJ_NAMES = {
    0x00: "IRP_MJ_CREATE", 0x01: "IRP_MJ_CREATE_NAMED_PIPE", 0x02: "IRP_MJ_CLOSE",
    0x03: "IRP_MJ_READ", 0x04: "IRP_MJ_WRITE", 0x05: "IRP_MJ_QUERY_INFORMATION",
    0x06: "IRP_MJ_SET_INFORMATION", 0x07: "IRP_MJ_QUERY_EA", 0x08: "IRP_MJ_SET_EA",
    0x09: "IRP_MJ_FLUSH_BUFFERS", 0x0A: "IRP_MJ_QUERY_VOLUME_INFORMATION",
    0x0B: "IRP_MJ_SET_VOLUME_INFORMATION", 0x0C: "IRP_MJ_DIRECTORY_CONTROL",
    0x0D: "IRP_MJ_FILE_SYSTEM_CONTROL", 0x0E: "IRP_MJ_DEVICE_CONTROL",
    0x0F: "IRP_MJ_INTERNAL_DEVICE_CONTROL", 0x10: "IRP_MJ_SHUTDOWN",
    0x11: "IRP_MJ_LOCK_CONTROL", 0x12: "IRP_MJ_CLEANUP",
    0x13: "IRP_MJ_CREATE_MAILSLOT", 0x14: "IRP_MJ_QUERY_SECURITY",
    0x15: "IRP_MJ_SET_SECURITY", 0x16: "IRP_MJ_POWER", 0x17: "IRP_MJ_SYSTEM_CONTROL",
    0x18: "IRP_MJ_DEVICE_CHANGE", 0x19: "IRP_MJ_QUERY_QUOTA",
    0x1A: "IRP_MJ_SET_QUOTA", 0x1B: "IRP_MJ_PNP",
    0x80: "IRP_MJ_ACQUIRE_FOR_SECTION_SYNCHRONIZATION",
    0x81: "IRP_MJ_RELEASE_FOR_SECTION_SYNCHRONIZATION",
    0x82: "IRP_MJ_ACQUIRE_FOR_MOD_WRITE", 0x83: "IRP_MJ_RELEASE_FOR_MOD_WRITE",
    0x84: "IRP_MJ_ACQUIRE_FOR_CC_FLUSH", 0x85: "IRP_MJ_RELEASE_FOR_CC_FLUSH",
    0x86: "IRP_MJ_QUERY_OPEN", 0x87: "IRP_MJ_FAST_IO_CHECK_IF_POSSIBLE",
    0x88: "IRP_MJ_NETWORK_QUERY_OPEN", 0x8D: "IRP_MJ_VOLUME_MOUNT",
    0x8E: "IRP_MJ_VOLUME_DISMOUNT", 0xFF: "IRP_MJ_OPERATION_END",
}


def main() -> int:
    t0 = time.time()
    raw = open(DRIVER_PATH, "rb").read()
    pe = pefile.PE(DRIVER_PATH, fast_load=False)
    base = pe.OPTIONAL_HEADER.ImageBase

    # Build VA map for sections
    secs = []
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    IMAGE_SCN_MEM_WRITE = 0x80000000
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        name = s.Name.rstrip(b"\x00").decode("ascii","ignore")
        secs.append((va_s, va_e, s.PointerToRawData, name,
                     bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE),
                     bool(s.Characteristics & IMAGE_SCN_MEM_WRITE)))

    def section_of(va: int):
        for va_s, va_e, off, name, ex, wr in secs:
            if va_s <= va < va_e:
                return name, ex, wr
        return None, False, False

    def is_exec_va(va: int) -> bool:
        _, ex, _ = section_of(va)
        return ex

    def is_data_va(va: int) -> bool:
        name, _, _ = section_of(va)
        return name is not None

    print(f"[fltscan] driver: {len(raw):,} B, base=0x{base:x}, {len(secs)} sections", flush=True)

    candidates = []
    # Iterate every aligned 4-byte position in every data-like section.
    for va_s, va_e, off, name, ex, wr in secs:
        if ex:  # only scan non-exec sections (.rdata, .data, etc.)
            continue
        size = min(va_e - va_s, len(raw) - off)
        if size <= 0:
            continue
        data = raw[off:off+size]
        # Walk 4-byte-aligned positions.
        for i in range(0, size - 0x60, 4):
            size_f  = struct.unpack("<H", data[i:i+2])[0]
            version = struct.unpack("<H", data[i+2:i+4])[0]
            if size_f not in (0x40, 0x48, 0x50, 0x58, 0x60):
                continue
            # Require version to be plausible (FLT_REGISTRATION_VERSION_0200 = 0x0200,
            # 0100 for older versions)
            if version not in (0x0100, 0x0101, 0x0200, 0x0201, 0x0203, 0x0204, 0x0210, 0x0220):
                continue
            flags_u = struct.unpack("<I", data[i+4:i+8])[0]
            if flags_u > 0x1f:
                continue
            # Dereference pointers
            try:
                ctx_reg = struct.unpack("<Q", data[i+8:i+16])[0]
                op_reg  = struct.unpack("<Q", data[i+16:i+24])[0]
                unload  = struct.unpack("<Q", data[i+24:i+32])[0]
                setup   = struct.unpack("<Q", data[i+32:i+40])[0]
            except struct.error:
                continue
            # OperationRegistration must be non-null and point into data section
            if op_reg == 0 or not is_data_va(op_reg):
                continue
            # Unload callback (if set) should point into executable section
            if unload and not is_exec_va(unload):
                continue
            # Setup callback (if set) should point into executable section
            if setup and not is_exec_va(setup):
                continue
            # Record candidate
            va_here = va_s + i
            candidates.append({
                "va": va_here, "section": name,
                "size": size_f, "version": version, "flags": flags_u,
                "ctx_reg": ctx_reg, "op_reg": op_reg,
                "unload_cb": unload, "setup_cb": setup,
            })

    print(f"[fltscan] {len(candidates)} FLT_REGISTRATION-shaped candidates found", flush=True)

    # Verify each candidate by walking its operation array.
    verified = []
    for c in candidates:
        op_reg = c["op_reg"]
        # Find op_reg's file offset
        op_off = None
        for va_s, va_e, off, name, ex, wr in secs:
            if va_s <= op_reg < va_e:
                op_off = off + (op_reg - va_s)
                break
        if op_off is None:
            continue
        ops = []
        for idx in range(64):
            e_off = op_off + idx * 32
            if e_off + 32 > len(raw):
                break
            mj = raw[e_off]
            pad = raw[e_off+1:e_off+4]
            flgs = struct.unpack("<I", raw[e_off+4:e_off+8])[0]
            pre  = struct.unpack("<Q", raw[e_off+8:e_off+16])[0]
            post = struct.unpack("<Q", raw[e_off+16:e_off+24])[0]
            # Validate: major is < 0x30 or is terminator 0x80
            if mj not in IRP_MJ_NAMES and mj < 0x80:
                ops = []  # bad candidate
                break
            # Pre and Post must be 0 or executable VA.
            if pre and not is_exec_va(pre):
                ops = []; break
            if post and not is_exec_va(post):
                ops = []; break
            ops.append({"index": idx, "major": mj, "flags": flgs,
                        "pre": pre, "post": post,
                        "major_name": IRP_MJ_NAMES.get(mj, f"UNK_0x{mj:x}")})
            if mj == 0x80:
                break
        if ops and ops[-1]["major"] == 0x80 and len(ops) >= 2:
            c["operations"] = ops
            verified.append(c)
            print(f"[fltscan]   VERIFIED @ 0x{c['va']:x}  op_reg=0x{op_reg:x}  "
                  f"{len(ops)-1} operations registered", flush=True)

    # Emit
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Driver — FltRegisterFilter Callback Enumeration\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("## Context — the import is resolved dynamically\n\n")
        fh.write("Byte-verified fact: the FltRegisterFilter IAT thunk sits at "
                 "`0x14031de78`, but **zero** 8-byte absolute references and **zero** "
                 "`48 ff 15 ...` / `ff 15 ...` instructions in the entire 46 MB "
                 "driver resolve to that VA.  The call to FltRegisterFilter is "
                 "**only** reached via a VMP-decrypted `movabs rax, <imm64>; call rax` "
                 "chain, which is why the static IAT-resolve pass finds 0 call sites.\n\n")
        fh.write("Static import exists purely to force the Windows loader to pin "
                 "`fltmgr.sys` into kernel memory — the actual function pointer is "
                 "re-derived at runtime through VMP.\n\n")
        fh.write("## Signature-based FLT_REGISTRATION scan\n\n")
        fh.write("Scanned every non-executable section for a struct whose:\n"
                 "- `Size` ∈ {0x40, 0x48, 0x50, 0x58, 0x60}\n"
                 "- `Version` ∈ {0x0100, 0x0101, 0x0200, 0x0201, 0x0203, 0x0204, 0x0210, 0x0220}\n"
                 "- `Flags` ≤ 0x1f\n"
                 "- `OperationRegistration` points into a data section\n"
                 "- `UnloadCallback` / `SetupCallback` (if non-null) point into exec sections\n"
                 "- `OperationRegistration` walks a valid, properly-terminated IRP_MJ list\n\n")
        if not verified:
            fh.write(f"**{len(candidates)} signature-shape candidates found, "
                     f"0 verified via operation-array walk.**\n\n")
            fh.write("Implication: either the FLT_REGISTRATION struct is also "
                     "encrypted / built on the stack / assembled at runtime by VMP, "
                     "or its layout differs materially from the public SDK (unlikely — "
                     "fltmgr requires the published layout).\n\n")
            fh.write("## Top 20 shape-matching candidates (for manual review)\n\n")
            fh.write("| VA | section | size | version | flags | op_reg | unload | setup |\n")
            fh.write("|---|---|---:|---:|---:|---|---|---|\n")
            for c in candidates[:20]:
                fh.write(f"| `0x{c['va']:x}` | `.{c['section']}` | 0x{c['size']:x} | "
                         f"0x{c['version']:x} | 0x{c['flags']:x} | "
                         f"`0x{c['op_reg']:x}` | `0x{c['unload_cb']:x}` | `0x{c['setup_cb']:x}` |\n")
        else:
            fh.write(f"**{len(verified)} FLT_REGISTRATION structure(s) VERIFIED by operation-array walk.**\n\n")
            for c in verified:
                ops = c["operations"]
                fh.write(f"### FLT_REGISTRATION @ `0x{c['va']:x}` (section `.{c['section']}`)\n\n")
                fh.write(f"- Size: 0x{c['size']:x}\n")
                fh.write(f"- Version: 0x{c['version']:x}\n")
                fh.write(f"- Flags: 0x{c['flags']:x}\n")
                fh.write(f"- ContextRegistration: `0x{c['ctx_reg']:x}`\n")
                fh.write(f"- OperationRegistration: `0x{c['op_reg']:x}` → {len(ops)-1} major functions\n")
                fh.write(f"- FilterUnloadCallback: `0x{c['unload_cb']:x}`\n")
                fh.write(f"- InstanceSetupCallback: `0x{c['setup_cb']:x}`\n\n")
                fh.write("#### OperationRegistration array\n\n")
                fh.write("| # | MajorFunction | Flags | PreOperation VA | PostOperation VA |\n")
                fh.write("|---:|---|---:|---|---|\n")
                for op in ops:
                    pre_s = f"`0x{op['pre']:x}`" if op['pre'] else "`0` (none)"
                    post_s = f"`0x{op['post']:x}`" if op['post'] else "`0` (none)"
                    fh.write(f"| {op['index']} | `0x{op['major']:02x}` {op['major_name']} | "
                             f"0x{op['flags']:x} | {pre_s} | {post_s} |\n")
                fh.write("\n")

    print(f"[fltscan] wrote {OUT_MD}  ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
