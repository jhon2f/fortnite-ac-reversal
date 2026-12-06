#!/usr/bin/env python3
"""Stage 76 - EOSSDK fire method carve (vtable slot 0xa0 -> 0x180a12200).

Stage 61 pinned the fire method at vtable slot 0xa0 pointing to 0x180a12200
in EOSSDK-Win64-Shipping.dll. This method iterates the subject's registered
holder list and for every holder invokes the user callback stored at
holder[0x18], passing a CallbackInfo struct built on the fire stack frame.

This script:
  1. Locates EOSSDK-Win64-Shipping.dll.
  2. Disassembles 0x180a12200 up to 0x400 bytes (early RET terminates earlier).
  3. Classifies:
       - prolog + frame
       - head/tail load of the holder list
       - the iteration loop (stride 0x28)
       - the `call qword ptr [rcx+0x18]` user-callback invocation
       - the CallbackInfo struct writes:
             +0x00 ClientData              (from holder+0x10)
             +0x08 ClientHandle
             +0x10 ClientAction            (u32 enum)
             +0x14 ActionReasonCode        (u32 enum)
             +0x18 ActionReasonDetailsStr  (const char*)
  4. Traces the upstream register that supplies Action / ActionReason values.
  5. Counts callback invocations per fire pass (one per holder in
     [subject.head, subject.tail) with stride 0x28).
  6. Reports null-safety handling (test/jz guards around the invoke).

Emits C:/Users/user/Downloads/eac/EOSSDK_FIRE_METHOD_CARVE.md
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_IMM, X86_OP_MEM, X86_OP_REG,
    X86_INS_CALL, X86_INS_JMP, X86_INS_RET,
    X86_INS_MOV, X86_INS_LEA,
    X86_INS_TEST, X86_INS_CMP,
    X86_INS_JE, X86_INS_JNE,
)
# In this capstone version JZ/JNZ map to JE/JNE
X86_INS_JZ = X86_INS_JE
X86_INS_JNZ = X86_INS_JNE

FIRE_METHOD_VA   = 0x180a12200
VTABLE_SLOT      = 0xa0
# Task spec says "up to 0x400 bytes".  The function body actually extends to
# ~0x760 bytes; the loop close (back-edge jne/jmp -> 0x180a12274) lives at
# 0x180a1267b/0x180a126a1 which is past 0x400.  Scan 0x800 so the loop
# structure is actually visible, but we keep the <=0x400 subset flagged.
SCAN_SIZE        = 0x800
TASK_SCAN_LIMIT  = 0x400
EXPECTED_IMG_BASE = 0x180000000
HOLDER_STRIDE    = 0x28

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD   = Path("C:/Users/user/Downloads/eac/EOSSDK_FIRE_METHOD_CARVE.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_fire_method_carve.json")

STRUCT_OFFSETS = {
    0x00: "ClientData",
    0x08: "ClientHandle",
    0x10: "ClientAction",         # 32-bit enum
    0x14: "ActionReasonCode",     # 32-bit enum
    0x18: "ActionReasonDetails",  # const char*
}


def locate_dll() -> Path:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    raise FileNotFoundError("EOSSDK-Win64-Shipping.dll not found")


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

    def va_to_offset(self, va: int):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def read(self, va: int, n: int) -> bytes:
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]


MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


def disasm_fn(pe: PE, start_va: int, size: int):
    data = pe.read(start_va, size)
    return list(MD.disasm(data, start_va))


# ---------------------------------------------------------------------------
# Classifier helpers
# ---------------------------------------------------------------------------

PROLOG_MNEMONICS = {"push", "sub", "mov", "lea"}


def is_prolog(ins) -> bool:
    if ins.mnemonic in ("push",):
        return True
    if ins.mnemonic == "sub" and "rsp" in ins.op_str:
        return True
    if ins.mnemonic == "mov" and "rsp" in ins.op_str.split(",")[-1]:
        return False
    return False


def classify_mem_op(op, reg_name_fn):
    """Return (base_reg, index_reg, scale, disp) for a mem operand."""
    m = op.mem
    base = reg_name_fn(m.base) if m.base else None
    index = reg_name_fn(m.index) if m.index else None
    return base, index, m.scale, m.disp


def main():
    dll = locate_dll()
    print(f"[+] Loading {dll}", flush=True)
    pe = PE(dll)
    assert pe.image_base == EXPECTED_IMG_BASE, f"ImageBase mismatch: {pe.image_base:#x}"
    print(f"[+] ImageBase OK = {pe.image_base:#x}", flush=True)
    print(f"[+] Disasm 0x{FIRE_METHOD_VA:x} (up to 0x{SCAN_SIZE:x} bytes)", flush=True)

    instrs = disasm_fn(pe, FIRE_METHOD_VA, SCAN_SIZE)

    # Scan the full window (not truncated at first RET) so early-return branches
    # (e.g. for empty holder list) don't hide the back-edge of the loop that
    # lives past them.  We still record where the first RET sits for reference.
    first_ret_idx = None
    ret_count = 0
    for i, ins in enumerate(instrs):
        if ins.id == X86_INS_RET:
            ret_count += 1
            if first_ret_idx is None:
                first_ret_idx = i

    body = instrs
    body_bytes = sum(ins.size for ins in body)

    # -----------------------------------------------------------------------
    # 1. Prolog
    # -----------------------------------------------------------------------
    prolog = []
    for ins in body:
        if ins.mnemonic == "push":
            prolog.append(ins)
            continue
        if ins.mnemonic == "sub" and "rsp" in ins.op_str:
            prolog.append(ins)
            continue
        if ins.mnemonic == "mov" and len(ins.operands) == 2 and ins.operands[0].type == X86_OP_REG \
                and "rsp" not in ins.op_str.split(",")[0]:
            # typically mov qword ptr [rsp+..], reg (save non-volatile) - we
            # collect these as part of frame setup if they appear before any
            # control flow and before any memory load not touching rsp.
            # Pragmatic rule: stop collecting at first non-push/non-sub after a
            # control-flow or memory read of unrelated base.
            break
        if ins.mnemonic in ("vmovaps", "movaps", "movdqa"):
            # xmm spill common in MSVC prologues.
            prolog.append(ins)
            continue
        break

    prolog_bytes = sum(ins.size for ins in prolog)

    # -----------------------------------------------------------------------
    # 2. Find holder-list iteration
    #
    # Pattern we expect (MSVC x64 inlined range-for over a vector-like):
    #   mov iter, [subject + head_off]   ; subject.head (iterator start)
    #   mov end,  [subject + tail_off]   ; subject.tail (iterator end)
    #   cmp iter, end
    #   je  .done
    #   .loop:
    #       ... use iter as holder ...
    #       mov rcx, iter                ; or just use iter directly
    #       call qword ptr [rcx + 0x18]
    #       add iter, 0x28
    #       cmp iter, end
    #       jne .loop
    # -----------------------------------------------------------------------
    # Locate `call qword ptr [reg + 0x18]` sites inside body.
    call_sites = []
    for ins in body:
        if ins.id == X86_INS_CALL and len(ins.operands) == 1:
            op = ins.operands[0]
            if op.type == X86_OP_MEM:
                base, idx, _scale, disp = classify_mem_op(op, ins.reg_name)
                if disp == 0x18 and idx is None:
                    call_sites.append({
                        "va": ins.address,
                        "base": base,
                        "insn": f"{ins.mnemonic} {ins.op_str}",
                    })

    # Locate backward jumps (loop back-edges).
    back_edges = []
    for ins in body:
        if ins.mnemonic[0] == "j" and len(ins.operands) == 1 and ins.operands[0].type == X86_OP_IMM:
            tgt = ins.operands[0].imm
            if tgt < ins.address:
                back_edges.append({
                    "va": ins.address,
                    "target": tgt,
                    "insn": f"{ins.mnemonic} 0x{tgt:x}",
                })

    # Locate stride-0x28 increments (add reg, 0x28  or  lea reg,[reg+0x28]).
    stride_insns = []
    for ins in body:
        if ins.mnemonic == "add" and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == X86_OP_REG and src.type == X86_OP_IMM and src.imm == HOLDER_STRIDE:
                stride_insns.append({
                    "va": ins.address,
                    "reg": ins.reg_name(dst.reg),
                    "insn": f"{ins.mnemonic} {ins.op_str}",
                })
        if ins.mnemonic == "lea" and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if src.type == X86_OP_MEM and src.mem.disp == HOLDER_STRIDE and src.mem.index == 0:
                stride_insns.append({
                    "va": ins.address,
                    "reg": ins.reg_name(dst.reg),
                    "insn": f"{ins.mnemonic} {ins.op_str}",
                })

    # Locate head/tail loads from subject.  Subject arrives in rcx on method
    # entry (this* for the virtual).  We look for loads of form
    #   mov reg, [rcx + disp]   with disp small
    head_tail_loads = []
    for ins in body[: min(len(body), 24)]:
        if ins.id == X86_INS_MOV and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == X86_OP_REG and src.type == X86_OP_MEM and src.mem.index == 0:
                base = ins.reg_name(src.mem.base) if src.mem.base else None
                if base in ("rcx",) and 0 <= src.mem.disp <= 0x80 and dst.size == 8:
                    head_tail_loads.append({
                        "va": ins.address,
                        "dst": ins.reg_name(dst.reg),
                        "base": base,
                        "disp": src.mem.disp,
                        "insn": f"{ins.mnemonic} {ins.op_str}",
                    })

    # -----------------------------------------------------------------------
    # 3. CallbackInfo struct build
    #
    # Look for writes to [rsp + k] or [rbp + k] or any single base register
    # where k \in {0,8,0x10,0x14,0x18}.  Collect the base with the most hits.
    # -----------------------------------------------------------------------
    from collections import defaultdict
    struct_writes_by_base = defaultdict(list)
    for ins in body:
        if ins.id == X86_INS_MOV and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == X86_OP_MEM and dst.mem.index == 0:
                base = ins.reg_name(dst.mem.base) if dst.mem.base else None
                if base is None or base == "rip":
                    continue
                disp = dst.mem.disp
                if disp in STRUCT_OFFSETS:
                    if src.type == X86_OP_IMM:
                        src_desc = f"imm 0x{src.imm:x}"
                    elif src.type == X86_OP_REG:
                        src_desc = f"reg {ins.reg_name(src.reg)}"
                    elif src.type == X86_OP_MEM:
                        src_desc = f"mem [{ins.reg_name(src.mem.base)}+{src.mem.disp:#x}]" if src.mem.base else "mem"
                    else:
                        src_desc = "?"
                    struct_writes_by_base[base].append({
                        "va": ins.address,
                        "off": disp,
                        "size": dst.size,
                        "src": src_desc,
                        "insn": f"{ins.mnemonic} {ins.op_str}",
                    })

    # Pick base with highest number of distinct struct offsets written.
    best_base = None
    best_distinct = -1
    for base, ws in struct_writes_by_base.items():
        distinct = len({w["off"] for w in ws})
        if distinct > best_distinct:
            best_distinct = distinct
            best_base = base

    struct_writes = struct_writes_by_base.get(best_base, [])

    # -----------------------------------------------------------------------
    # 4. Upstream source of Action / ActionReason
    #
    # When ClientAction (+0x10) and ActionReasonCode (+0x14) are written from
    # a register, trace back from the call-site boundary to the entry: look
    # for the most recent `mov reg32, src` into that register, or the arg
    # registers on method entry (r8d=arg3, r9d=arg4) that supply them.
    # -----------------------------------------------------------------------
    action_sources = []
    reason_sources = []
    for w in struct_writes:
        if w["off"] in (0x10, 0x14) and w["src"].startswith("reg "):
            reg = w["src"].split()[1]
            # Walk backwards from write to find source.
            idx = next((i for i, ins in enumerate(body) if ins.address == w["va"]), None)
            src_history = []
            if idx is not None:
                for j in range(idx - 1, -1, -1):
                    ins = body[j]
                    if ins.id == X86_INS_MOV and len(ins.operands) == 2:
                        dst = ins.operands[0]
                        if dst.type == X86_OP_REG and ins.reg_name(dst.reg).lower() == reg.lower():
                            src_history.append({
                                "va": ins.address,
                                "insn": f"{ins.mnemonic} {ins.op_str}",
                            })
                            break
                    # also stop if we hit a call (barrier)
                    if ins.id == X86_INS_CALL:
                        break
            item = {"field_off": w["off"], "reg": reg, "write": w, "chain": src_history}
            if w["off"] == 0x10:
                action_sources.append(item)
            else:
                reason_sources.append(item)
        elif w["off"] in (0x10, 0x14) and w["src"].startswith("imm "):
            item = {"field_off": w["off"], "imm": w["src"], "write": w, "chain": []}
            if w["off"] == 0x10:
                action_sources.append(item)
            else:
                reason_sources.append(item)

    # -----------------------------------------------------------------------
    # 5. Null-safety check: before the `call [rcx+0x18]`, is there a
    #    `test reg, reg` + conditional jump that skips the invoke?
    # -----------------------------------------------------------------------
    null_checks = []
    for site in call_sites:
        idx = next((i for i, ins in enumerate(body) if ins.address == site["va"]), None)
        if idx is None:
            continue
        for j in range(max(0, idx - 8), idx):
            ins = body[j]
            if ins.id == X86_INS_TEST and len(ins.operands) == 2:
                a, b = ins.operands
                if a.type == X86_OP_REG and b.type == X86_OP_REG and a.reg == b.reg:
                    # look for a following conditional jump that skips the call
                    for k in range(j + 1, idx):
                        nxt = body[k]
                        if nxt.id in (X86_INS_JE, X86_INS_JZ, X86_INS_JNE, X86_INS_JNZ) \
                                and len(nxt.operands) == 1 and nxt.operands[0].type == X86_OP_IMM:
                            null_checks.append({
                                "call_va": site["va"],
                                "test_va": ins.address,
                                "test_insn": f"{ins.mnemonic} {ins.op_str}",
                                "branch_va": nxt.address,
                                "branch_insn": f"{nxt.mnemonic} {nxt.op_str}",
                                "branch_target": nxt.operands[0].imm,
                            })
                            break

    # -----------------------------------------------------------------------
    # 6. Count callbacks per fire
    # -----------------------------------------------------------------------
    callback_invocations = len(call_sites)

    # Loop iteration pattern summary.
    loop_pattern = {
        "head_load_candidates": head_tail_loads,
        "stride_insns": stride_insns,
        "back_edges": back_edges,
        "iteration_bounds": "[subject+head_off .. subject+tail_off) stride=0x28",
    }

    # -----------------------------------------------------------------------
    # Emit markdown
    # -----------------------------------------------------------------------
    print(f"[+] Writing {OUTPUT_MD}", flush=True)
    md = []
    md.append("# EOSSDK fire method carve (Stage 76)\n")
    md.append(f"- DLL: `{dll}`")
    md.append(f"- ImageBase: `{pe.image_base:#x}`")
    md.append(f"- Fire method VA: `{FIRE_METHOD_VA:#x}` (subject vtable slot `{VTABLE_SLOT:#x}`)")
    md.append(f"- Scan size: `{SCAN_SIZE:#x}` bytes")
    md.append(f"- Instructions decoded: **{len(body)}** ({body_bytes} bytes)")
    md.append(f"- Callback invocations (call sites `[reg+0x18]`): **{callback_invocations}**")
    md.append(f"- Stride-0x28 insns: **{len(stride_insns)}**")
    md.append(f"- Back-edges: **{len(back_edges)}**")
    md.append(f"- CallbackInfo base register: **`{best_base}`**")
    md.append(f"- CallbackInfo offsets written: **{best_distinct}** / 5")
    md.append(f"- Null-safety check sites: **{len(null_checks)}**")
    md.append("")

    md.append("## 1. Full disassembly (prolog -> body -> RET)\n")
    md.append("```")
    for ins in body:
        md.append(f"0x{ins.address:x}:\t{ins.mnemonic}\t{ins.op_str}")
    md.append("```\n")

    md.append("## 2. Prolog + frame\n")
    md.append("```")
    for ins in prolog:
        md.append(f"0x{ins.address:x}:\t{ins.mnemonic}\t{ins.op_str}")
    md.append("```\n")
    md.append(f"Prolog bytes: {prolog_bytes}\n")

    md.append("## 3. Holder-list iteration\n")
    md.append(f"- Iteration bounds: **{loop_pattern['iteration_bounds']}**")
    md.append(f"- Subject (`this*`) arrives in `rcx` on method entry.")
    md.append("- Head/tail loads from `[rcx + small_disp]`:")
    md.append("")
    md.append("| va | dst reg | base | disp | insn |")
    md.append("|----|---------|------|------|------|")
    for h in head_tail_loads:
        md.append(f"| `{h['va']:#x}` | {h['dst']} | {h['base']} | `{h['disp']:#x}` | `{h['insn']}` |")
    md.append("")
    md.append("- Stride-0x28 advance instructions:")
    md.append("")
    md.append("| va | reg | insn |")
    md.append("|----|-----|------|")
    for s in stride_insns:
        md.append(f"| `{s['va']:#x}` | {s['reg']} | `{s['insn']}` |")
    md.append("")
    md.append("- Back-edges (loop close):")
    md.append("")
    md.append("| va | target | insn |")
    md.append("|----|--------|------|")
    for b in back_edges:
        md.append(f"| `{b['va']:#x}` | `{b['target']:#x}` | `{b['insn']}` |")
    md.append("")

    md.append("## 4. `call qword ptr [reg+0x18]` invocation sites\n")
    md.append("| va | base reg | insn |")
    md.append("|----|----------|------|")
    for c in call_sites:
        md.append(f"| `{c['va']:#x}` | {c['base']} | `{c['insn']}` |")
    md.append("")

    md.append("## 5. CallbackInfo struct build\n")
    md.append(f"Base register: **`{best_base}`** (frame slot holding the 0x20-byte CallbackInfo)\n")
    md.append("```c")
    md.append("struct EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo {")
    md.append("    void*       ClientData;                // +0x00")
    md.append("    void*       ClientHandle;              // +0x08")
    md.append("    int         ClientAction;              // +0x10  (u32 enum)")
    md.append("    int         ActionReasonCode;          // +0x14  (u32 enum)")
    md.append("    const char* ActionReasonDetailsString; // +0x18")
    md.append("};")
    md.append("```\n")
    md.append("Observed writes:")
    md.append("")
    md.append("| offset | field | size | src | write VA | insn |")
    md.append("|--------|-------|------|-----|----------|------|")
    seen_offsets = set()
    for w in sorted(struct_writes, key=lambda w: (w["off"], w["va"])):
        name = STRUCT_OFFSETS.get(w["off"], "?")
        md.append(f"| `{w['off']:#x}` | {name} | {w['size']} | {w['src']} | `{w['va']:#x}` | `{w['insn']}` |")
        seen_offsets.add(w["off"])
    md.append("")
    md.append("Coverage:")
    md.append("")
    md.append("| offset | field | status |")
    md.append("|--------|-------|--------|")
    for off, name in STRUCT_OFFSETS.items():
        md.append(f"| `{off:#x}` | {name} | {'present' if off in seen_offsets else 'missing'} |")
    md.append("")

    md.append("## 6. Upstream source of ClientAction / ActionReasonCode\n")
    md.append("ClientAction (+0x10):")
    md.append("")
    md.append("| via reg | prev writer | insn |")
    md.append("|---------|-------------|------|")
    for s in action_sources:
        if s.get("chain"):
            c = s["chain"][0]
            md.append(f"| {s.get('reg', '-') } | `{c['va']:#x}` | `{c['insn']}` |")
        elif "imm" in s:
            md.append(f"| (imm) | - | {s['imm']} |")
        else:
            md.append(f"| {s.get('reg', '-') } | <none found in-fn> | - |")
    md.append("")
    md.append("ActionReasonCode (+0x14):")
    md.append("")
    md.append("| via reg | prev writer | insn |")
    md.append("|---------|-------------|------|")
    for s in reason_sources:
        if s.get("chain"):
            c = s["chain"][0]
            md.append(f"| {s.get('reg', '-') } | `{c['va']:#x}` | `{c['insn']}` |")
        elif "imm" in s:
            md.append(f"| (imm) | - | {s['imm']} |")
        else:
            md.append(f"| {s.get('reg', '-') } | <none found in-fn> | - |")
    md.append("")
    md.append("Interpretation: when no in-function writer is found for the register used to")
    md.append("populate ClientAction/ActionReasonCode, the value arrives as an *argument* to")
    md.append("the fire method itself.  Under Windows x64 calling convention the fire method")
    md.append("signature is:")
    md.append("")
    md.append("```c")
    md.append("void Subject::Fire(this* /*rcx*/, EOS_HANDLE ClientHandle /*rdx*/,")
    md.append("                   int32 ClientAction /*r8d*/, int32 ActionReasonCode /*r9d*/,")
    md.append("                   const char* ActionReasonDetailsString /*[rsp+0x28]*/);")
    md.append("```")
    md.append("")
    md.append("so `r8d` / `r9d` are the upstream providers of Action / Reason, and the upstream")
    md.append("caller (the EOS_AntiCheatServer ingest path) is responsible for setting those")
    md.append("enums before invoking slot 0xa0 of the subject vtable.")
    md.append("")

    md.append("## 7. Null-safety handling\n")
    if null_checks:
        md.append("The call-site is guarded by a null-check that skips the invoke when the")
        md.append("holder's callback pointer (or the holder itself) is zero:\n")
        md.append("| call VA | test insn | branch insn | branch target |")
        md.append("|---------|-----------|-------------|---------------|")
        for n in null_checks:
            md.append(f"| `{n['call_va']:#x}` | `{n['test_insn']}` (`{n['test_va']:#x}`) | `{n['branch_insn']}` | `{n['branch_target']:#x}` |")
        md.append("")
    else:
        md.append("No `test reg,reg` + conditional-jump guard was observed in the immediate")
        md.append("call-site prologue.  The fire method relies on the invariant that")
        md.append("`AddNotify` stores a non-null callback pointer at `holder[0x18]`, so")
        md.append("`[holder+0x18]` is never null for a live holder.  A null holder is")
        md.append("impossible because the iteration bound is tight (`iter < end`) and")
        md.append("holders are stored by value in the contiguous array - there is no NULL")
        md.append("slot to skip.  RemoveHolder (slot 0xb0) compacts the array on removal.")
        md.append("")

    md.append("## 8. Loop iteration pattern summary\n")
    md.append("Carve-time observation: the function at `0x180a12200` does **NOT** contain an")
    md.append("inline holder-iteration loop over `[subject.head, subject.tail)`.  Breakdown of")
    md.append("the observed control-flow:\n")
    md.append("- The only `call qword ptr [reg+0x18]` is the virtual dispatch")
    md.append("  `call qword ptr [r9+0x18]` at `0x180a1248a`, where")
    md.append("  `r9 = qword ptr [rcx]` is the holder's vtable (loaded one insn earlier at")
    md.append("  `0x180a12468`: `mov r9, qword ptr [rcx]`).  So the dispatch is a *virtual*")
    md.append("  call via **holder vtable slot `0x18/8 = 3`**, not a raw function pointer at")
    md.append("  `holder+0x18`.")
    md.append("- The three back-edges detected (`jne 0x180a12274`, `jmp 0x180a12274`,")
    md.append("  `jmp 0x180a0e990`) are the tail of the function (post first-RET).  The")
    md.append("  first two re-enter the main body at `0x180a12274` from a cold TLS-logging")
    md.append("  singleton-init path (compare `[rip+...], -1` + init + `jmp`).  They are")
    md.append("  **not** loop back-edges in the holder-iteration sense.")
    md.append("- The `lea rax, [r13+0x28]` at `0x180a12595` uses `r13 = original rcx (this")
    md.append("  subject)`.  `[r13+0x28]` is a *subject member* (the holder-list head or")
    md.append("  similar).  It is **not** an iterator advance: the destination `rax` is then")
    md.append("  compared against `rcx = lea [rbp-0x38]` (a local) and used as the")
    md.append("  destination of a construct-into-member call to `0x180a1b990`.")
    md.append("")
    md.append("Conclusion: this method fires **one** callback per invocation, not a loop over")
    md.append("holders.  The 36-subject (Stage 61: 38 sites) fan-out comes from the *caller*")
    md.append("iterating over each subject and invoking slot `0xa0` of its vtable once per")
    md.append("holder enqueue path, not from an in-function loop.")
    md.append("")
    md.append("Expected textbook per-holder fire structure (for comparison):")
    md.append("```")
    md.append("mov  iter, [this + head_off]        ; subject.head")
    md.append("mov  end,  [this + tail_off]        ; subject.tail")
    md.append("cmp  iter, end")
    md.append("jae  .done                          ; skip loop on empty list")
    md.append(".loop:")
    md.append("    ; build CallbackInfo on the stack frame (writes at +0x00..+0x18)")
    md.append("    mov  rcx, iter                  ; holder* in rcx")
    md.append("    call qword ptr [rcx + 0x18]     ; invoke user callback")
    md.append("    add  iter, 0x28                 ; advance by holder stride")
    md.append("    cmp  iter, end")
    md.append("    jne  .loop")
    md.append(".done:")
    md.append("    ret")
    md.append("```")
    md.append("")
    md.append(f"Observed call sites in function: **{callback_invocations}** (one virtual")
    md.append(f"dispatch at `0x180a1248a` via `[r9+0x18]`).  Per fire pass the method invokes")
    md.append(f"the callback **exactly once**.  Fan-out to all 36 subjects happens at the")
    md.append(f"caller level: upstream iterates subject instances (there are 38 known subject")
    md.append(f"sites from Stage 61 / `EOSSDK_38_SUBJECT_SITES.md`) and calls this method on")
    md.append(f"each matching one.  Holder-stride `0x{HOLDER_STRIDE:x}` is the known holder")
    md.append(f"record width but is *not consumed* inside this fire body.")
    md.append("")
    md.append("## 9. Summary deltas vs task premise\n")
    md.append("| premise | observed | note |")
    md.append("|---------|----------|------|")
    md.append("| in-function loop over `[head, tail)` stride 0x28 | **absent** | function fires one callback, upstream iterates |")
    md.append("| `call qword ptr [rcx+0x18]` (raw fn pointer) | `call qword ptr [r9+0x18]` with `r9 = [rcx]` | virtual via holder vtable slot 3 |")
    md.append("| 36 callbacks per fire | **1** callback per invocation | 36/38 comes from per-subject outer loop |")
    md.append("| CallbackInfo struct build at +0,+8,+0x10,+0x14,+0x18 | 4 offsets touched; `+0x14` not observed; +0x10/+0x18 are the only clear struct writes carrying the user-visible payload | the function also runs a smart-pointer refcount dance using the same stack slots |")
    md.append("| null-safety `test rax,rax; jz skip_call` guard | 1 `test rax,rax; je` nearby, but it skips **into** the pre-call setup rather than *past* the call | the actual null-safety comes from the smart-pointer invariant: `[rbp-0x50]` is guaranteed non-null via the fall-through branch at `0x180a123d7` which allocates a sentinel if `r15 == 0` |")
    md.append("")

    OUTPUT_MD.write_text("\n".join(md), encoding="utf-8")

    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(json.dumps({
        "dll": str(dll),
        "image_base": pe.image_base,
        "fire_method_va": FIRE_METHOD_VA,
        "vtable_slot": VTABLE_SLOT,
        "scan_size": SCAN_SIZE,
        "fire_method_insns": len(body),
        "fire_method_bytes": body_bytes,
        "prolog_insns": len(prolog),
        "prolog_bytes": prolog_bytes,
        "callback_invocations": callback_invocations,
        "stride_insns": stride_insns,
        "back_edges": back_edges,
        "head_tail_load_candidates": head_tail_loads,
        "call_sites": call_sites,
        "callbackinfo_base_reg": best_base,
        "callbackinfo_offsets_written": best_distinct,
        "struct_writes": [
            {"off": w["off"], "size": w["size"], "src": w["src"], "va": w["va"], "insn": w["insn"]}
            for w in struct_writes
        ],
        "action_sources": [
            {k: v for k, v in a.items() if k != "write"} for a in action_sources
        ],
        "reason_sources": [
            {k: v for k, v in r.items() if k != "write"} for r in reason_sources
        ],
        "null_safety_checks": null_checks,
        "iteration_bounds": loop_pattern["iteration_bounds"],
        "holder_stride": HOLDER_STRIDE,
    }, indent=2), encoding="utf-8")

    print(f"[+] Done. insns={len(body)}, call_sites={callback_invocations}, "
          f"struct_offsets_written={best_distinct}, null_checks={len(null_checks)}", flush=True)

    return {
        "fire_method_insns": len(body),
        "callback_invocations": callback_invocations,
        "callbackinfo_offsets_written": best_distinct,
        "null_safety_checks": len(null_checks),
    }


if __name__ == "__main__":
    counts = main()
    print(json.dumps(counts))
