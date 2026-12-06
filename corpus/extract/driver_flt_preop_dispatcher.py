#!/usr/bin/env python3
"""
driver_flt_preop_dispatcher.py
Stage 59 — deep carve of the EAC driver filter-manager pre-op dispatcher.

Context (from Stage 55)
=======================
The pre-operation callback for both IRP_MJ_CREATE (0x00) and
IRP_MJ_SET_INFORMATION (0x06) is a single dispatcher reached through a
jmp stub at 0x14024809a that redirects to 0x1403f55b7.  0x1403f55b7 sits
inside the VMP exec blob that begins at 0x14038d000, i.e. the dispatcher
is a VMProtect bytecode VMENTER.  The caller-supplied key that selects
which VM-bytecode block decodes next is 0x3d3d0f6b58975be (per Stage 55).

Microsoft x64 kernel ABI for a pre-op callback:
    FLT_PREOP_CALLBACK_STATUS
    PreOp(PFLT_CALLBACK_DATA           Data,     // rcx
          PCFLT_RELATED_OBJECTS        FltObjs,  // rdx
          PVOID                       *CbkCtx)   // r8

Return codes (FLT_PREOP_CALLBACK_STATUS enum):
   0  FLT_PREOP_SUCCESS_WITH_CALLBACK
   1  FLT_PREOP_SUCCESS_NO_CALLBACK
   2  FLT_PREOP_PENDING
   3  FLT_PREOP_DISALLOW_FASTIO
   4  FLT_PREOP_COMPLETE
   5  FLT_PREOP_SYNCHRONIZE
   6  FLT_PREOP_DISALLOW_FSFILTER_IO

Pre-op ABI (fltKernel.h PFLT_PRE_OPERATION_CALLBACK):
   RCX = FLT_CALLBACK_DATA *Data
   RDX = FLT_RELATED_OBJECTS *FltObjects
   R8  = PVOID *CompletionContext

FLT_CALLBACK_DATA layout (verified with extract/tools/flt_layout_check.cpp):
   +0x00  ULONG   Flags
   +0x08  PETHREAD Thread
   +0x10  PFLT_IO_PARAMETER_BLOCK Iopb  <-- key pointer
   +0x18  IO_STATUS_BLOCK IoStatus
   +0x28  PFLT_TAG_DATA_BUFFER TagData
   +0x50  RequestorMode

FLT_IO_PARAMETER_BLOCK layout:
   +0x00  ULONG IrpFlags
   +0x04  UCHAR MajorFunction  <-- what IRP code this is
   +0x05  UCHAR MinorFunction
   +0x06  UCHAR OperationFlags
   +0x07  UCHAR Reserved
   +0x08  PFILE_OBJECT TargetFileObject
   +0x10  PKTHREAD TargetInstance
   +0x18  FLT_PARAMETERS Parameters  <-- Create.* / SetFileInformation.*

FLT_RELATED_OBJECTS (FltObjects, rdx):
   +0x00  USHORT Size
   +0x02  USHORT TransactionContext
   +0x04  ULONG  _pad
   +0x08  PFLT_FILTER   Filter
   +0x10  PFLT_VOLUME   Volume
   +0x18  PFLT_INSTANCE Instance
   +0x20  PFILE_OBJECT  FileObject
   +0x28  PKTRANSACTION Transaction

Deliverable
===========
1. Resolve the jmp-stub 0x14024809a and confirm its target.
2. Linear disassemble 0x1403f55b7 for up to 0x800 bytes.
3. Classify what you see:
       a) MajorFunction read patterns (any `[rcx+<off>]` byte reads that
          end up inside FLT_IO_PARAMETER_BLOCK after a +0x10 deref).
       b) Compare-against-majorfn patterns (`cmp al/sil/..., imm8`
          where imm8 is in the IRP_MJ_* table).
       c) Data-field accesses off rcx.
       d) FltObjects-field accesses off rdx.
       e) Return-code-to-eax: `mov eax, 0..6`, `xor eax, eax`, immediate
          to eax before a `ret`.
       f) Any memcmp/RtlEqualString shaped sequences that could indicate
          file-name/path compares.
4. Emit DRIVER_FLT_PREOP_DISPATCHER.md with the findings.
"""

from __future__ import annotations

import json
import os
import struct
import sys
from typing import Dict, List, Optional, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_OP_IMM, CS_OP_MEM, CS_OP_REG

DRIVER_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
EAC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_MD = os.path.join(EAC_DIR, "DRIVER_FLT_PREOP_DISPATCHER.md")

STUB_VA = 0x14024809A
DISP_VA = 0x1403F55B7
DISP_BYTES = 0x800

IMAGE_BASE = 0x140000000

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
    0x14: "IRP_MJ_QUERY_SECURITY",
    0x15: "IRP_MJ_SET_SECURITY",
    0x17: "IRP_MJ_SYSTEM_CONTROL",
    0x18: "IRP_MJ_DEVICE_CHANGE",
    0x1B: "IRP_MJ_PNP",
    0x80: "IRP_MJ_ACQUIRE_FOR_SECTION_SYNC",
    0x86: "IRP_MJ_QUERY_OPEN",
    0x87: "IRP_MJ_FAST_IO_CHECK_IF_POSSIBLE",
    0x88: "IRP_MJ_NETWORK_QUERY_OPEN",
}

PREOP_RETURN = {
    0x00: "FLT_PREOP_SUCCESS_WITH_CALLBACK",
    0x01: "FLT_PREOP_SUCCESS_NO_CALLBACK",
    0x02: "FLT_PREOP_PENDING",
    0x03: "FLT_PREOP_DISALLOW_FASTIO",
    0x04: "FLT_PREOP_COMPLETE",
    0x05: "FLT_PREOP_SYNCHRONIZE",
    0x06: "FLT_PREOP_DISALLOW_FSFILTER_IO",
}

# Low-byte registers that hold the result of a byte load (al/cl/dl/../r15b).
BYTE_REGS = {
    "al", "cl", "dl", "bl", "spl", "bpl", "sil", "dil",
    "r8b", "r9b", "r10b", "r11b", "r12b", "r13b", "r14b", "r15b",
}

DWORD_REGS = {
    "eax", "ecx", "edx", "ebx", "esp", "ebp", "esi", "edi",
    "r8d", "r9d", "r10d", "r11d", "r12d", "r13d", "r14d", "r15d",
}

RET_FAMILY = {"ret", "retn", "retf", "retq"}


def va_to_off(pe: pefile.PE, va: int) -> Optional[int]:
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            delta = rva - s.VirtualAddress
            if delta < s.SizeOfRawData:
                return s.PointerToRawData + delta
    return None


def read_va(pe: pefile.PE, va: int, n: int) -> bytes:
    off = va_to_off(pe, va)
    if off is None:
        return b""
    return pe.__data__[off:off + n]


def md_hex(b: bytes) -> str:
    return " ".join(f"{x:02x}" for x in b)


def disasm_range(md: Cs, data: bytes, start_va: int, limit: int) -> List:
    out = []
    for insn in md.disasm(data[:limit], start_va):
        out.append(insn)
    return out


def classify_dispatcher(pe: pefile.PE):
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True

    # --- Step 1: resolve stub ---
    stub_bytes = read_va(pe, STUB_VA, 32)
    stub_insns = list(md.disasm(stub_bytes, STUB_VA))
    stub_target = None
    stub_disasm = []
    for insn in stub_insns:
        stub_disasm.append(insn)
        if insn.mnemonic == "jmp" and insn.operands:
            op = insn.operands[0]
            if op.type == CS_OP_IMM:
                stub_target = op.imm
                break
            elif op.type == CS_OP_MEM:
                # jmp qword ptr [rip + disp]
                disp = op.mem.disp
                target_addr = insn.address + insn.size + disp
                ptr_bytes = read_va(pe, target_addr, 8)
                if len(ptr_bytes) == 8:
                    stub_target = struct.unpack("<Q", ptr_bytes)[0]
                break
        if insn.mnemonic in RET_FAMILY:
            break

    # --- Step 2: disasm dispatcher head ---
    disp_bytes = read_va(pe, DISP_VA, DISP_BYTES)
    disp_insns = list(md.disasm(disp_bytes, DISP_VA))

    # --- Step 3: feature-extract ---
    byte_loads_off_rcx: List[Tuple[int, int, str]] = []  # (va, offset, reg_written)
    byte_loads_off_rdx: List[Tuple[int, int, str]] = []
    qword_loads_off_rcx: List[Tuple[int, int, str]] = []
    qword_loads_off_rdx: List[Tuple[int, int, str]] = []
    # Generic field accesses (after possible deref chains)
    data_field_accesses = 0
    fltobject_field_accesses = 0
    # Comparisons against IRP_MJ_* constants.
    majorfn_cmps: List[Tuple[int, int]] = []  # (va, imm)
    # Return codes written to eax.
    ret_code_writes: List[Tuple[int, int]] = []  # (va, value)
    # xor eax, eax
    xor_eax: List[int] = []
    # Jump targets (branches) found.
    branches: List[Tuple[int, int, str]] = []
    # Call targets.
    calls: List[Tuple[int, int]] = []
    # Candidate memcmp / string compare hits (rep cmps / scasb).
    string_ops: List[Tuple[int, str]] = []

    # Track the most recent `mov reg, [rcx+off]` / `[rdx+off]` so that
    # subsequent 1-level derefs can be attributed.
    last_qword_deref: Dict[str, Tuple[str, int]] = {}  # written_reg -> (base, off)

    for insn in disp_insns:
        mn = insn.mnemonic
        op_str = insn.op_str

        # Record control flow.
        if mn in {"jmp", "je", "jne", "jz", "jnz", "ja", "jae", "jb", "jbe",
                  "jg", "jge", "jl", "jle", "js", "jns", "jo", "jno", "jp",
                  "jnp", "jcxz", "jecxz", "jrcxz", "loop", "loope", "loopne"}:
            if insn.operands and insn.operands[0].type == CS_OP_IMM:
                branches.append((insn.address, insn.operands[0].imm, mn))
        if mn == "call":
            if insn.operands and insn.operands[0].type == CS_OP_IMM:
                calls.append((insn.address, insn.operands[0].imm))

        # String ops.
        if mn in {"cmpsb", "cmpsw", "cmpsd", "cmpsq", "scasb", "scasw",
                  "scasd", "scasq", "movsb", "movsw", "movsd", "movsq"}:
            string_ops.append((insn.address, mn))

        # Return code writes.
        if mn in {"mov", "movzx"} and len(insn.operands) == 2:
            dst, src = insn.operands
            if dst.type == CS_OP_REG and src.type == CS_OP_IMM:
                reg_name = insn.reg_name(dst.reg) or ""
                if reg_name == "eax" and 0 <= src.imm <= 0x10:
                    ret_code_writes.append((insn.address, src.imm))
                elif reg_name == "al" and 0 <= src.imm <= 0x10:
                    ret_code_writes.append((insn.address, src.imm))
                elif reg_name == "rax" and 0 <= src.imm <= 0x10:
                    ret_code_writes.append((insn.address, src.imm))
        if mn == "xor" and len(insn.operands) == 2:
            dst, src = insn.operands
            if (dst.type == CS_OP_REG and src.type == CS_OP_REG
                    and dst.reg == src.reg):
                reg_name = insn.reg_name(dst.reg) or ""
                if reg_name in ("eax", "rax"):
                    xor_eax.append(insn.address)
                    ret_code_writes.append((insn.address, 0))

        # Memory accesses.
        for op in insn.operands:
            if op.type == CS_OP_MEM:
                base_name = insn.reg_name(op.mem.base) if op.mem.base else None
                disp = op.mem.disp
                size = op.size
                if base_name == "rcx":
                    data_field_accesses += 1
                    if size == 1:
                        # byte load: candidate MajorFunction read iff off==4
                        # after +0x10 deref chain, but also record raw.
                        wr = None
                        if mn in {"movzx", "mov"} and insn.operands[0].type == CS_OP_REG:
                            wr = insn.reg_name(insn.operands[0].reg) or ""
                        byte_loads_off_rcx.append((insn.address, disp, wr or ""))
                    elif size == 8:
                        wr = None
                        if mn == "mov" and insn.operands[0].type == CS_OP_REG:
                            wr = insn.reg_name(insn.operands[0].reg) or ""
                        qword_loads_off_rcx.append((insn.address, disp, wr or ""))
                        if wr:
                            last_qword_deref[wr] = ("rcx", disp)
                elif base_name == "rdx":
                    fltobject_field_accesses += 1
                    if size == 1:
                        wr = None
                        if mn in {"movzx", "mov"} and insn.operands[0].type == CS_OP_REG:
                            wr = insn.reg_name(insn.operands[0].reg) or ""
                        byte_loads_off_rdx.append((insn.address, disp, wr or ""))
                    elif size == 8:
                        wr = None
                        if mn == "mov" and insn.operands[0].type == CS_OP_REG:
                            wr = insn.reg_name(insn.operands[0].reg) or ""
                        qword_loads_off_rdx.append((insn.address, disp, wr or ""))
                        if wr:
                            last_qword_deref[wr] = ("rdx", disp)
                else:
                    # 1-level deref chain through a register we labelled.
                    if base_name in last_qword_deref:
                        root, root_off = last_qword_deref[base_name]
                        if root == "rcx":
                            data_field_accesses += 1
                        elif root == "rdx":
                            fltobject_field_accesses += 1

        # Compare-against-IRP_MJ value — classic switch/dispatch marker.
        if mn == "cmp" and len(insn.operands) == 2:
            dst, src = insn.operands
            if src.type == CS_OP_IMM and 0 <= src.imm <= 0x20:
                # Only treat as a majorfn cmp if the destination holds a
                # byte-width value (al/cl/.../r15b) or dword register.
                if dst.type == CS_OP_REG:
                    reg_name = insn.reg_name(dst.reg) or ""
                    if reg_name in BYTE_REGS or reg_name in DWORD_REGS:
                        majorfn_cmps.append((insn.address, src.imm))
            # sub reg, imm style was already excluded.

    # --- Step 4: return-code analysis ---
    rets = []
    for i, insn in enumerate(disp_insns):
        if insn.mnemonic in RET_FAMILY:
            rets.append(insn.address)
    ret_code_distribution: Dict[int, int] = {}
    # Walk each ret, find the nearest preceding eax-write within 32 insns.
    for ridx, insn in enumerate(disp_insns):
        if insn.mnemonic not in RET_FAMILY:
            continue
        # Scan backwards.
        found_val = None
        for j in range(ridx - 1, max(ridx - 64, -1), -1):
            prev = disp_insns[j]
            pmn = prev.mnemonic
            if pmn in {"mov", "movzx"} and len(prev.operands) == 2:
                d = prev.operands[0]
                s = prev.operands[1]
                if d.type == CS_OP_REG and s.type == CS_OP_IMM:
                    rn = prev.reg_name(d.reg) or ""
                    if rn in ("eax", "rax", "al"):
                        if 0 <= s.imm <= 0x10:
                            found_val = s.imm
                            break
                        else:
                            break
            if pmn == "xor" and len(prev.operands) == 2:
                d, s = prev.operands
                if (d.type == CS_OP_REG and s.type == CS_OP_REG
                        and d.reg == s.reg):
                    rn = prev.reg_name(d.reg) or ""
                    if rn in ("eax", "rax"):
                        found_val = 0
                        break
        if found_val is not None:
            ret_code_distribution[found_val] = ret_code_distribution.get(found_val, 0) + 1

    return {
        "stub_disasm": stub_disasm,
        "stub_target": stub_target,
        "disp_insns": disp_insns,
        "byte_loads_off_rcx": byte_loads_off_rcx,
        "byte_loads_off_rdx": byte_loads_off_rdx,
        "qword_loads_off_rcx": qword_loads_off_rcx,
        "qword_loads_off_rdx": qword_loads_off_rdx,
        "data_field_accesses": data_field_accesses,
        "fltobject_field_accesses": fltobject_field_accesses,
        "majorfn_cmps": majorfn_cmps,
        "ret_code_writes": ret_code_writes,
        "xor_eax": xor_eax,
        "branches": branches,
        "calls": calls,
        "string_ops": string_ops,
        "rets": rets,
        "ret_code_distribution": ret_code_distribution,
    }


def emit_md(result: Dict, out_path: str) -> Dict:
    stub_disasm = result["stub_disasm"]
    stub_target = result["stub_target"]
    disp_insns = result["disp_insns"]

    lines = []
    ap = lines.append
    ap("# EAC Driver — FLT Pre-Operation Dispatcher Deep Carve")
    ap("")
    ap("**Stage 59.**  Dispatcher targeted by `FLT_OPERATION_REGISTRATION` for")
    ap("both `IRP_MJ_CREATE` (0x00) and `IRP_MJ_SET_INFORMATION` (0x06).")
    ap("Entry: jmp-stub at `0x14024809a` → `0x1403f55b7` (VMP exec blob,")
    ap("0x14038d000+).  VMENTER selector key per Stage 55:")
    ap("`0x3d3d0f6b58975be`.")
    ap("")
    ap("## 1. Jmp-stub resolution")
    ap("")
    ap("```")
    for insn in stub_disasm:
        ap(f"0x{insn.address:x}:  {md_hex(insn.bytes):<24}  {insn.mnemonic} {insn.op_str}")
    ap("```")
    ap("")
    if stub_target is not None:
        ap(f"Resolved jmp target: `0x{stub_target:x}` — "
           f"{'MATCHES Stage-55 claim' if stub_target == DISP_VA else 'DIFFERS from Stage-55 claim'}.")
    else:
        ap("Resolved jmp target: (could not decode)")
    ap("")

    # 2. Full disasm head
    ap(f"## 2. Dispatcher disassembly (0x{DISP_VA:x}, up to 0x{DISP_BYTES:x} bytes)")
    ap("")
    ap(f"**Total instructions decoded:** {len(disp_insns)}")
    ap("")
    ap("```")
    # Head: emit every instruction up to the first unconditional terminator
    # that would otherwise never be reached (ret/jmp imm).  But also cap at
    # 400 lines for readability.
    for i, insn in enumerate(disp_insns[:400]):
        ap(f"0x{insn.address:x}:  {md_hex(insn.bytes):<24}  {insn.mnemonic} {insn.op_str}")
    if len(disp_insns) > 400:
        ap(f"... {len(disp_insns) - 400} more instructions elided ...")
    ap("```")
    ap("")

    # 3. MajorFunction switch structure
    ap("## 3. MajorFunction / switch structure")
    ap("")
    majorfn_cmps = result["majorfn_cmps"]
    if majorfn_cmps:
        ap("`cmp reg, imm` sites where `imm` is within the IRP_MJ_* range:")
        ap("")
        ap("| VA | imm | plausible IRP_MJ_* |")
        ap("|---|---|---|")
        for va, imm in majorfn_cmps:
            name = IRP_MJ_NAMES.get(imm, "(none — low-value loop/count?)")
            ap(f"| 0x{va:x} | 0x{imm:02x} | {name} |")
    else:
        ap("No plain `cmp reg, imm8` majorfn-comparison sites were visible")
        ap("in the first 0x800 bytes.  Either the dispatcher is VMP-wrapped")
        ap("and performs the majorfn test inside a decrypted inner block,")
        ap("or it uses an indirect table (`movzx reg, byte[rcx+0x10..+0x14]`")
        ap("→ jmp table) that we need to chase through the devirt output.")
    ap("")
    ap("Branches recorded in dispatcher head:")
    branches = result["branches"]
    ap(f"- Total branches: {len(branches)}")
    cond = [b for b in branches if b[2] != "jmp"]
    uncond = [b for b in branches if b[2] == "jmp"]
    ap(f"- Conditional: {len(cond)}")
    ap(f"- Unconditional: {len(uncond)}")
    ap("")

    # 4. Data/FltObjects field accesses
    ap("## 4. Field-access patterns")
    ap("")
    ap("### Data (rcx) — byte loads")
    byte_loads_off_rcx = result["byte_loads_off_rcx"]
    if byte_loads_off_rcx:
        ap("| VA | offset | dst reg |")
        ap("|---|---|---|")
        for va, off, reg in byte_loads_off_rcx[:60]:
            ap(f"| 0x{va:x} | 0x{off:x} | {reg} |")
        if len(byte_loads_off_rcx) > 60:
            ap(f"... {len(byte_loads_off_rcx) - 60} more ...")
    else:
        ap("(none)")
    ap("")
    ap("### Data (rcx) — qword loads")
    qword_loads_off_rcx = result["qword_loads_off_rcx"]
    if qword_loads_off_rcx:
        ap("| VA | offset | dst reg | likely field |")
        ap("|---|---|---|---|")
        fld_rcx = {
            0x00: "Flags",
            0x08: "Thread",
            0x10: "Iopb",
            0x18: "IoStatus",
            0x28: "TagData",
            0x30: "RequestorMode",
        }
        for va, off, reg in qword_loads_off_rcx[:60]:
            fld = fld_rcx.get(off, "")
            ap(f"| 0x{va:x} | 0x{off:x} | {reg} | {fld} |")
        if len(qword_loads_off_rcx) > 60:
            ap(f"... {len(qword_loads_off_rcx) - 60} more ...")
    else:
        ap("(none)")
    ap("")
    ap("### FltObjects (rdx) — byte loads")
    byte_loads_off_rdx = result["byte_loads_off_rdx"]
    if byte_loads_off_rdx:
        ap("| VA | offset | dst reg |")
        ap("|---|---|---|")
        for va, off, reg in byte_loads_off_rdx[:60]:
            ap(f"| 0x{va:x} | 0x{off:x} | {reg} |")
    else:
        ap("(none)")
    ap("")
    ap("### FltObjects (rdx) — qword loads")
    qword_loads_off_rdx = result["qword_loads_off_rdx"]
    if qword_loads_off_rdx:
        ap("| VA | offset | dst reg | likely field |")
        ap("|---|---|---|---|")
        fld_rdx = {
            0x00: "Size/TxnCtx",
            0x08: "Filter",
            0x10: "Volume",
            0x18: "Instance",
            0x20: "FileObject",
            0x28: "Transaction",
        }
        for va, off, reg in qword_loads_off_rdx[:60]:
            fld = fld_rdx.get(off, "")
            ap(f"| 0x{va:x} | 0x{off:x} | {reg} | {fld} |")
    else:
        ap("(none)")
    ap("")
    ap(f"**Totals — Data (rcx) field touches:** "
       f"{result['data_field_accesses']}  ·  "
       f"**FltObjects (rdx) field touches:** "
       f"{result['fltobject_field_accesses']}")
    ap("")

    # 5. Return codes
    ap("## 5. Return-code distribution")
    ap("")
    dist = result["ret_code_distribution"]
    if dist:
        total = sum(dist.values())
        ap(f"Analyzed {len(result['rets'])} `ret` sites.  Of these, "
           f"{total} had a resolvable `eax`-write within 64 instructions.")
        ap("")
        ap("| eax value | FLT_PREOP_* | ret-sites | share |")
        ap("|---|---|---:|---:|")
        for v in sorted(dist):
            name = PREOP_RETURN.get(v, f"(not a FLT_PREOP_*: 0x{v:x})")
            cnt = dist[v]
            pct = cnt * 100.0 / total if total else 0.0
            ap(f"| 0x{v:x} | {name} | {cnt} | {pct:.1f}% |")
    else:
        ap("No `ret` sites within the first 0x800 bytes had a decodable")
        ap("eax write — consistent with a VMP VMENTER whose returns are")
        ap("expressed as writes to VM-register memory, not native `ret`.")
    ap("")

    # 6. String-op evidence
    ap("## 6. String / memcmp evidence (file-path comparisons)")
    ap("")
    string_ops = result["string_ops"]
    if string_ops:
        ap("| VA | op |")
        ap("|---|---|")
        for va, mn in string_ops:
            ap(f"| 0x{va:x} | {mn} |")
    else:
        ap("No native `cmps*` / `scas*` string-compare instructions appear")
        ap("in the first 0x800 bytes.  File-name blacklisting (if any) is")
        ap("either lifted into VMP bytecode or deferred to a sub-dispatcher.")
    ap("")

    # 7. Classification summary
    ap("## 7. Dispatcher structural classification")
    ap("")
    ap("Evidence summary:")
    ap(f"- Instructions decoded: {len(disp_insns)}")
    ap(f"- Conditional branches: {len(cond)}")
    ap(f"- Unconditional branches: {len(uncond)}")
    ap(f"- Call sites (direct): {len(result['calls'])}")
    ap(f"- majorfn-shaped `cmp reg, imm≤0x20` sites: {len(majorfn_cmps)}")
    ap(f"- rcx-based field touches (Data): {result['data_field_accesses']}")
    ap(f"- rdx-based field touches (FltObjects): {result['fltobject_field_accesses']}")
    ap(f"- `ret` sites: {len(result['rets'])}")
    ap("")
    if result['data_field_accesses'] == 0 and result['fltobject_field_accesses'] == 0:
        ap("The dispatcher head touches **neither** rcx nor rdx with native")
        ap("`[reg+off]` loads — i.e. 0x1403f55b7 is a pure VMP VMENTER:")
        ap("the first native instructions push the VM context, load the")
        ap("bytecode pointer / key, and jump into the interpreter.  The")
        ap("switch on `MajorFunction`, the FltObjects reads, and the")
        ap("eventual FLT_PREOP_* return are **all** expressed as VMP")
        ap("opcodes, which is why Stage 55's Stage-55-reported decrypted")
        ap("key (0x3d3d0f6b58975be) was necessary to carve this chain.")
        ap("")
        ap("Classification: **VMP-wrapped unified pre-op**; the per-IRP_MJ")
        ap("logic lives inside the VM bytecode (see `DEVIRT_CHAIN_1403f55b7.md`")
        ap("for the devirtualised form).")
    elif len(majorfn_cmps) >= 2:
        ap("Classification: **native switch on MajorFunction** — the head")
        ap("contains multiple `cmp byte, imm` sites with IRP_MJ_* constants.")
    else:
        ap("Classification: **unified pre-amble with fall-through to VMP**:")
        ap("the head performs some native field reads before entering the")
        ap("interpreter — likely used to short-circuit the no-op MajorFunction")
        ap("cases before paying the VMP cost.")
    ap("")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    counts = {
        "dispatch_insns_disasmed": len(disp_insns),
        "majorfunction_branches": len(majorfn_cmps),
        "data_field_accesses": result["data_field_accesses"],
        "fltobject_field_accesses": result["fltobject_field_accesses"],
        "return_codes_observed": len(dist),
    }
    return counts


def main() -> int:
    pe = pefile.PE(DRIVER_PATH, fast_load=True)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"],
    ])
    result = classify_dispatcher(pe)
    counts = emit_md(result, OUT_MD)

    # Determine most-common return.
    dist = result["ret_code_distribution"]
    if dist:
        mc = max(dist.items(), key=lambda kv: kv[1])
        most_common = PREOP_RETURN.get(mc[0], f"0x{mc[0]:x}")
    else:
        most_common = "(none — VMP-wrapped, no native ret with resolvable eax)"

    out = {
        "stage": "stage59_driver_flt_preop_dispatcher",
        "script_path": os.path.abspath(__file__),
        "output_path": OUT_MD,
        "counts": counts,
        "most_common_return": most_common,
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
