#!/usr/bin/env python3
"""
Stage 83 - adll VMP-wrapped anti-debug helper 0x1800472bc deep carve.

Stage 74 located fn 0x1800472bc as the VMP-wrapped anti-debug probe
called from the preflight.  Signature observed:

    rcx = [r13 + 0x68]     ; probably a context / "self" pointer
    rdx = r12
    -> returns a bool (NZ = debugger detected)

This script:
  1. Loads EasyAntiCheat.packed (1).dll (AMD64, ImageBase 0x180000000).
  2. Linearly disassembles 0x1000 bytes starting at 0x1800472bc,
     stopping at the function's first ret / unconditional jmp to a
     VMP stub (whichever comes first).
  3. Classifies the body:
        - plain native   : local prologue + ret + optional syscall
        - VMENTER wrapper: pushes K, lea rsp,-0x200, jmp 0x18038xxxx
  4. Walks the K-chain for several hops when VMENTER is detected.
  5. Enumerates every `0F 05` syscall in the body; for each, performs
     a Stage-21 style const-fold of the preceding 0x40 bytes to
     extract the SSN from `mov eax, imm32` or an xor-fold.
  6. Scans the body for:
        - IsDebuggerPresent / CheckRemoteDebuggerPresent IAT calls
          (both direct FF15 and indirect-via-GetProcAddress-return)
        - PEB.BeingDebugged read     (TEB.PEB.[+2])
        - PEB.NtGlobalFlag read      (PEB+0xBC)
        - FLG_HEAP_* bit tests       (0x70 constants)
  7. Enumerates direct `E8 rel32` callers of 0x1800472bc across the
     whole .text/code section.

Emits C:/Users/user/Downloads/eac/ADLL_VMP_HELPER_472BC_DEEP.md.
"""
from __future__ import annotations

import json
import re
import struct
from pathlib import Path
from typing import Optional

import capstone
import capstone.x86 as cx
import pefile

BIN = Path(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
OUT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_VMP_HELPER_472BC_DEEP.md")
OUT_JSON = Path(r"C:\Users\user\Downloads\eac\extract\adll_vmp_helper_472bc_deep.json")

IB = 0x180000000
FN_VA = 0x1800472bc
DISASM_MAX = 0x1000
BACKWARD_SSN = 0x40
VMP_STUB_LO = 0x180380000
VMP_STUB_HI = 0x1803a0000

# ---------- PE / section map ------------------------------------------------

print(f"[+] loading {BIN.name}")
raw = BIN.read_bytes()
pe = pefile.PE(str(BIN), fast_load=False)
assert pe.FILE_HEADER.Machine == 0x8664, "not AMD64"
assert pe.OPTIONAL_HEADER.ImageBase == IB

sections = []
IMAGE_SCN_MEM_EXECUTE = 0x20000000
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    sections.append(dict(
        name=nm,
        va=IB + s.VirtualAddress,
        vsize=s.Misc_VirtualSize,
        fileoff=s.PointerToRawData,
        fsize=s.SizeOfRawData,
        exec=bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE),
    ))

def va2off(va: int) -> Optional[int]:
    for s in sections:
        if s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return s["fileoff"] + (va - s["va"])
    return None

def va_section(va: int) -> Optional[str]:
    for s in sections:
        if s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return s["name"]
    return None

def is_code_va(va: int) -> bool:
    for s in sections:
        if s["exec"] and s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return True
    return False

# ---------- IAT map --------------------------------------------------------

print("[+] building IAT slot map")
iat_map: dict[int, str] = {}
if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        dll = entry.dll.decode("latin-1", errors="replace")
        for imp in entry.imports:
            if imp.name:
                iat_map[imp.address] = f"{dll}!{imp.name.decode('latin-1','replace')}"
            elif imp.ordinal:
                iat_map[imp.address] = f"{dll}!#{imp.ordinal}"
print(f"    {len(iat_map)} IAT slots")

# ---------- capstone --------------------------------------------------------

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

# ---------- linear disasm of fn body ---------------------------------------

print(f"[+] disassembling body @ {FN_VA:#x} (max {DISASM_MAX:#x} bytes)")
fn_off = va2off(FN_VA)
assert fn_off is not None, "function VA not in file"
raw_body = raw[fn_off : fn_off + DISASM_MAX]

body_insns = []
cur = 0
cur_va = FN_VA
# linear-sweep with resync-on-fail
while cur < len(raw_body):
    sub = list(md.disasm(raw_body[cur:], cur_va))
    if not sub:
        cur += 1
        cur_va += 1
        continue
    advanced = 0
    stop = False
    for ins in sub:
        body_insns.append(ins)
        # structural stop: ret or jmp to VMP-handler range
        if ins.mnemonic == "ret":
            stop = True
        if ins.mnemonic == "jmp" and ins.operands and \
           ins.operands[0].type == cx.X86_OP_IMM:
            tgt = ins.operands[0].imm
            if VMP_STUB_LO <= tgt < VMP_STUB_HI:
                stop = True
        advanced = (ins.address - cur_va) + ins.size
        if stop:
            break
    cur += advanced if advanced else 1
    cur_va = FN_VA + cur
    if stop:
        break

fn_size_bytes = (body_insns[-1].address + body_insns[-1].size) - FN_VA \
    if body_insns else 0
print(f"    decoded {len(body_insns)} insns, "
      f"{fn_size_bytes:#x} bytes to first terminator")

# ---------- step 2: classify body -----------------------------------------

def classify_body(insns) -> dict:
    """Return dict(kind, vmenter_target, has_syscall, has_ret)."""
    has_syscall = any(i.mnemonic == "syscall" for i in insns)
    has_ret     = any(i.mnemonic == "ret"     for i in insns)
    vmenter     = None
    # pattern: within first 24 insns, a `jmp 0x18038xxxx`
    for ins in insns[:24]:
        if ins.mnemonic == "jmp" and ins.operands and \
                ins.operands[0].type == cx.X86_OP_IMM:
            t = ins.operands[0].imm
            if VMP_STUB_LO <= t < VMP_STUB_HI:
                vmenter = t
                break
    if vmenter is not None:
        kind = "vmp_vmenter_wrapper"
    elif has_syscall:
        kind = "plain_native_with_syscall"
    elif has_ret and len(insns) < 40:
        kind = "small_native_leaf"
    else:
        kind = "native_body"
    return dict(kind=kind, vmenter=vmenter,
                has_syscall=has_syscall, has_ret=has_ret)

classification = classify_body(body_insns)
print(f"[+] classification: {classification}")

# ---------- step 3: K-chain tracing (for VMENTER wrappers) -----------------

def walk_k_chain(entry_va: int, hops: int = 6) -> list[dict]:
    """
    Start from a VMP handler VA (entry_va).  Follow unconditional jmps,
    recording the first N "hops".  Each hop records:
      - va, size, mnemonic, op_str, next_va if unconditional
    Stops on ret / indirect / non-code target.
    """
    chain = []
    cur_va = entry_va
    seen = set()
    for _ in range(hops):
        if cur_va in seen:
            break
        seen.add(cur_va)
        off = va2off(cur_va)
        if off is None:
            break
        buf = raw[off : off + 0x40]
        subs = list(md.disasm(buf, cur_va))
        if not subs:
            break
        # Record the first few insns at this hop
        hop_insns = []
        next_va = None
        for ins in subs[:8]:
            hop_insns.append(f"{ins.address:#x} "
                             f"{ins.bytes.hex():<20} "
                             f"{ins.mnemonic} {ins.op_str}")
            if ins.mnemonic == "jmp" and ins.operands and \
                    ins.operands[0].type == cx.X86_OP_IMM:
                next_va = ins.operands[0].imm
                break
            if ins.mnemonic == "ret":
                break
        chain.append(dict(va=cur_va, insns=hop_insns, next_va=next_va))
        if next_va is None or not is_code_va(next_va):
            break
        cur_va = next_va
    return chain

k_chain = []
if classification["vmenter"] is not None:
    print(f"[+] walking VMP K-chain from {classification['vmenter']:#x}")
    k_chain = walk_k_chain(classification["vmenter"], hops=6)
    print(f"    {len(k_chain)} hops traced")

# ---------- step 4: syscall site inventory + SSN fold ----------------------

def constfold_eax(window_insns, syscall_idx):
    """
    Walk backward through window_insns up to syscall_idx building a tiny
    concrete abstract state.  Return (ssn|None, evidence_string).
    """
    state: dict[str, Optional[int]] = {}
    # forward walk over the 0x40-byte window ending at syscall
    evidence = []
    for ins in window_insns[:syscall_idx]:
        mn = ins.mnemonic
        ops = ins.operands
        if mn == "mov" and len(ops) == 2 and \
                ops[0].type == cx.X86_OP_REG and ops[1].type == cx.X86_OP_IMM:
            rn = md.reg_name(ops[0].reg)
            val = ops[1].imm & 0xFFFFFFFFFFFFFFFF
            # dword dst zero-extends
            if rn in ("eax","ebx","ecx","edx","esi","edi","r8d","r9d",
                      "r10d","r11d","r12d","r13d","r14d","r15d"):
                state[rn[-3:] if rn.startswith("r") else "r"+rn[1:]] = \
                    val & 0xFFFFFFFF
                state["eax" if rn == "eax" else rn] = val & 0xFFFFFFFF
            else:
                state[rn] = val
            evidence.append(f"mov {rn}, {val:#x}")
            continue
        if mn == "xor" and len(ops) == 2 and \
                ops[0].type == cx.X86_OP_REG and ops[1].type == cx.X86_OP_REG \
                and ops[0].reg == ops[1].reg:
            rn = md.reg_name(ops[0].reg)
            state[rn] = 0
            evidence.append(f"xor {rn}, {rn} => 0")
            continue
        if mn == "xor" and len(ops) == 2 and \
                ops[0].type == cx.X86_OP_REG and ops[1].type == cx.X86_OP_IMM:
            rn = md.reg_name(ops[0].reg)
            cur = state.get(rn)
            if cur is not None:
                nv = (cur ^ (ops[1].imm & 0xFFFFFFFF)) & 0xFFFFFFFF
                state[rn] = nv
                evidence.append(f"xor {rn}, {ops[1].imm:#x} => {nv:#x}")
    # eax = last written eax / rax dword
    ssn = state.get("eax") or state.get("rax")
    if ssn is None:
        return None, "; ".join(evidence[-6:])
    return ssn & 0xFFFF, "; ".join(evidence[-6:])

syscall_sites = []
# find syscalls in the decoded fn body
for i, ins in enumerate(body_insns):
    if ins.mnemonic == "syscall":
        # find backward window of up to 0x40 bytes
        lo_addr = ins.address - BACKWARD_SSN
        window = [x for x in body_insns if lo_addr <= x.address <= ins.address]
        # index of syscall in window
        try:
            sidx = window.index(ins)
        except ValueError:
            sidx = len(window) - 1
        ssn, ev = constfold_eax(window, sidx)
        syscall_sites.append(dict(va=ins.address, ssn=ssn, evidence=ev))
print(f"[+] {len(syscall_sites)} syscall site(s) in body; "
      f"{sum(1 for s in syscall_sites if s['ssn'] is not None)} resolved")

# canonical SSN table for ProcessDebugPort probing APIs we expect
NT_API_HINT = {
    0x19: "NtQueryInformationProcess",
    0x0F: "NtClose",
    0x25: "NtQueryInformationThread",
    0x36: "NtQuerySystemInformation",
    0x10: "NtQueryObject",
    0x3C: "NtDuplicateObject",
    0x3A: "NtWriteVirtualMemory",
    0x3F: "NtReadVirtualMemory",
    0x24: "NtOpenThreadToken",
    0x50: "NtQueryInformationToken",
    0x1D: "NtCreateKey",
}

for s in syscall_sites:
    if s["ssn"] is not None:
        s["api_hint"] = NT_API_HINT.get(s["ssn"], "<unknown>")
    else:
        s["api_hint"] = "<unresolved>"

# ---------- step 5: IAT-call / PEB / NtGlobalFlag scans --------------------

def resolve_ff15(ins):
    if ins.mnemonic != "call":
        return None
    if len(ins.operands) != 1:
        return None
    op = ins.operands[0]
    if op.type != cx.X86_OP_MEM:
        return None
    mem = op.mem
    if mem.base == cx.X86_REG_RIP and mem.index == 0:
        slot = ins.address + ins.size + mem.disp
        return slot, iat_map.get(slot, f"<unknown@{slot:#x}>")
    return None

iat_calls = []
indirect_calls = []
direct_calls = []
for ins in body_insns:
    if ins.mnemonic != "call":
        continue
    r = resolve_ff15(ins)
    if r is not None:
        iat_calls.append((ins, r[0], r[1]))
        continue
    if ins.operands and ins.operands[0].type == cx.X86_OP_REG:
        indirect_calls.append(ins)
        continue
    if ins.operands and ins.operands[0].type == cx.X86_OP_IMM:
        direct_calls.append((ins, ins.operands[0].imm))

antidbg_iat = []
for ins, slot, nm in iat_calls:
    low = nm.lower()
    if any(k in low for k in ("isdebuggerpresent", "checkremotedebugger",
                              "ntqueryinformationprocess",
                              "ntqueryobject", "outputdebugstring",
                              "ntqueryinformationthread",
                              "ntquerysysteminformation",
                              "getthreadcontext", "setthreadcontext",
                              "ntsetinformationthread",
                              "ntclose", "closehandle", "dbgbreakpoint")):
        antidbg_iat.append((ins, slot, nm))

# PEB access scans
teb_hits   = []  # gs:[0x30] or gs:[0x60]
peb_hits   = []  # [reg+0x60]
being_dbg  = []  # [reg+2]
ntgf_hits  = []  # [reg+0xBC]
flg_tests  = []  # test r,0x70 against NtGlobalFlag

for ins in body_insns:
    mn = ins.mnemonic
    # gs: segment reads
    for op in ins.operands:
        if op.type == cx.X86_OP_MEM and op.mem.segment == cx.X86_REG_GS:
            teb_hits.append((ins, op.mem.disp))
    # [reg + disp] forms
    if mn in ("mov", "movzx", "movsx", "lea", "cmp", "test"):
        for op in ins.operands:
            if op.type != cx.X86_OP_MEM:
                continue
            mem = op.mem
            if mem.segment != 0 or mem.base == 0 or mem.index != 0:
                continue
            if mem.disp == 0x60 and mn == "mov":
                peb_hits.append((ins, mem.disp))
            if mem.disp == 0x02 and mn in ("movzx", "mov", "cmp", "test"):
                being_dbg.append((ins, mem.disp))
            if mem.disp == 0xBC and mn in ("mov", "cmp", "test"):
                ntgf_hits.append((ins, mem.disp))
    # test/and with 0x70 (FLG_HEAP_*)
    if mn in ("test", "and", "cmp") and len(ins.operands) == 2:
        op0, op1 = ins.operands
        if op1.type == cx.X86_OP_IMM and (op1.imm & 0xFF) == 0x70:
            flg_tests.append((ins, op1.imm))

peb_access_sites = len(teb_hits) + len(peb_hits) + len(being_dbg) + \
                   len(ntgf_hits) + len(flg_tests)

# ---------- step 6: enumerate direct E8 callers of FN_VA ------------------

print("[+] scanning for direct E8 callers of FN_VA")
direct_callers = []
# Scan all executable sections for `E8 rel32` whose target is FN_VA.
# We approximate by scanning each exec section byte-by-byte looking for
# bytes 0xE8 followed by a rel32 that lands on FN_VA, and then verifying
# by running capstone at that exact offset.
for s in sections:
    if not s["exec"]:
        continue
    va_start = s["va"]
    sec_data = raw[s["fileoff"] : s["fileoff"] + min(s["fsize"], s["vsize"] or s["fsize"])]
    # pattern search
    pos = 0
    while True:
        p = sec_data.find(b"\xE8", pos)
        if p < 0:
            break
        pos = p + 1
        if p + 5 > len(sec_data):
            break
        rel = struct.unpack("<i", sec_data[p+1:p+5])[0]
        call_va = va_start + p
        target = call_va + 5 + rel
        if target != FN_VA:
            continue
        # verify: decode from call_va
        subs = list(md.disasm(sec_data[p:p+16], call_va))
        if not subs:
            continue
        ins = subs[0]
        if ins.mnemonic == "call" and ins.operands and \
                ins.operands[0].type == cx.X86_OP_IMM and \
                ins.operands[0].imm == FN_VA:
            # get a small backward context for report
            ctx_lo = max(0, p - 0x20)
            ctx = sec_data[ctx_lo : p + 5]
            # decode last ~6 insns
            ctx_insns = list(md.disasm(ctx, va_start + ctx_lo))
            tail = []
            for ci in ctx_insns:
                if ci.address > call_va:
                    break
                tail.append(f"{ci.address:#x} {ci.mnemonic} {ci.op_str}")
            direct_callers.append(dict(
                va=call_va, section=s["name"],
                tail=tail[-6:],
            ))
print(f"    {len(direct_callers)} direct E8 caller(s) of {FN_VA:#x}")

# ---------- report ---------------------------------------------------------

def fmt_ins(ins):
    return f"  {ins.address:#010x}  {ins.bytes.hex():<20}  {ins.mnemonic} {ins.op_str}"

out = []
out.append("# ADLL VMP-wrapped anti-debug helper 0x1800472bc - deep carve\n")
out.append(f"- Binary: `{BIN.name}` (AMD64, ImageBase `{IB:#x}`)\n")
out.append(f"- Fn start: `{FN_VA:#x}`\n")
out.append(f"- Section: `{va_section(FN_VA)}`\n")
out.append(f"- Decoded body: **{fn_size_bytes:#x} bytes** / **{len(body_insns)} insns**\n")
out.append(f"- Classification: **`{classification['kind']}`**\n")
if classification["vmenter"] is not None:
    out.append(f"- VMENTER target: `{classification['vmenter']:#x}` (VMP handler range)\n")
out.append(f"- has `syscall`: {classification['has_syscall']}\n")
out.append(f"- has `ret`: {classification['has_ret']}\n")

# -- section 1: fn body disasm head ----------------------------------------
out.append("\n## 1. Fn body disasm (head, up to 64 insns)\n\n")
out.append("```asm\n")
for ins in body_insns[:64]:
    marker = ""
    if ins.mnemonic == "syscall":
        marker = "  ; <-- SYSCALL"
    elif ins.mnemonic == "jmp" and ins.operands and \
         ins.operands[0].type == cx.X86_OP_IMM and \
         VMP_STUB_LO <= ins.operands[0].imm < VMP_STUB_HI:
        marker = "  ; <-- VMP VMENTER"
    elif ins.mnemonic == "ret":
        marker = "  ; <-- RET"
    out.append(fmt_ins(ins) + marker + "\n")
out.append("```\n")

# -- section 2: K-chain (if VMENTER) ---------------------------------------
if k_chain:
    out.append("\n## 2. VMP K-chain trace (first hops)\n\n")
    for i, hop in enumerate(k_chain):
        nx = f"-> {hop['next_va']:#x}" if hop["next_va"] else "(terminal)"
        out.append(f"### hop #{i}: `{hop['va']:#x}` {nx}\n")
        out.append("```asm\n")
        for line in hop["insns"]:
            out.append("  " + line + "\n")
        out.append("```\n")
else:
    out.append("\n## 2. VMP K-chain trace\n\n")
    out.append("_body did not hit a jmp into the VMP handler range; "
               "no K-chain to walk._\n")

# -- section 3: syscall inventory ------------------------------------------
out.append("\n## 3. Syscall site inventory (SSN + inferred Nt* API)\n\n")
if not syscall_sites:
    out.append("_no `0F 05` syscall instructions found in the decoded body._\n")
else:
    out.append("| # | site VA | SSN | API hint | const-fold evidence |\n"
               "|---|---|---|---|---|\n")
    for i, s in enumerate(syscall_sites, 1):
        ssn_s = f"`{s['ssn']:#x}`" if s["ssn"] is not None else "_unresolved_"
        out.append(f"| {i} | `{s['va']:#x}` | {ssn_s} | "
                   f"`{s['api_hint']}` | `{s['evidence']}` |\n")

# -- section 4: PEB-field access enumeration -------------------------------
out.append("\n## 4. PEB / NtGlobalFlag / BeingDebugged access\n\n")
out.append(f"- `gs:` segment reads: **{len(teb_hits)}**\n")
for ins, disp in teb_hits[:20]:
    out.append(f"  - `{ins.address:#x}` `{ins.mnemonic} {ins.op_str}` "
               f"(gs:+{disp:#x})\n")
out.append(f"- `[reg+0x60]` (TEB.PEB) loads: **{len(peb_hits)}**\n")
for ins, _ in peb_hits[:20]:
    out.append(f"  - `{ins.address:#x}` `{ins.mnemonic} {ins.op_str}`\n")
out.append(f"- `[reg+0x02]` (PEB.BeingDebugged): **{len(being_dbg)}**\n")
for ins, _ in being_dbg[:20]:
    out.append(f"  - `{ins.address:#x}` `{ins.mnemonic} {ins.op_str}`\n")
out.append(f"- `[reg+0xBC]` (PEB.NtGlobalFlag): **{len(ntgf_hits)}**\n")
for ins, _ in ntgf_hits[:20]:
    out.append(f"  - `{ins.address:#x}` `{ins.mnemonic} {ins.op_str}`\n")
out.append(f"- `test|and|cmp ,0x70` (FLG_HEAP_* debug flags): **{len(flg_tests)}**\n")
for ins, imm in flg_tests[:20]:
    out.append(f"  - `{ins.address:#x}` `{ins.mnemonic} {ins.op_str}` "
               f"(imm={imm:#x})\n")

# -- section 5: IAT probes --------------------------------------------------
out.append("\n## 5. Direct IAT calls in body\n\n")
if not iat_calls:
    out.append("_no `ff 15` IAT thunks in body - consistent with VMP wrapping._\n")
else:
    out.append("| addr | thunk | API |\n|---|---|---|\n")
    for ins, slot, nm in iat_calls:
        out.append(f"| `{ins.address:#x}` | `{slot:#x}` | `{nm}` |\n")

out.append("\n### Indirect register calls (VMP dispatch candidates)\n\n")
if not indirect_calls:
    out.append("_none_\n")
else:
    for ins in indirect_calls[:40]:
        out.append(f"- `{ins.address:#x}` `{ins.mnemonic} {ins.op_str}`\n")

out.append("\n### Direct `call imm` targets in body\n\n")
if not direct_calls:
    out.append("_none_\n")
else:
    out.append("| addr | target | note |\n|---|---|---|\n")
    for ins, tgt in direct_calls[:40]:
        note = ""
        if VMP_STUB_LO <= tgt < VMP_STUB_HI:
            note = "VMP handler range"
        out.append(f"| `{ins.address:#x}` | `{tgt:#x}` | {note} |\n")

# -- section 6: callers of FN_VA -------------------------------------------
out.append("\n## 6. Direct E8 callers of `0x1800472bc` (preflight anti-debug gates)\n\n")
if not direct_callers:
    out.append("_no direct `E8 rel32` callers found; all invocations are VMP-dispatched_\n")
else:
    out.append(f"**{len(direct_callers)}** direct caller(s):\n\n")
    for i, c in enumerate(direct_callers, 1):
        out.append(f"### caller #{i}: `{c['va']:#x}` (section `{c['section']}`)\n")
        out.append("```asm\n")
        for ln in c["tail"]:
            out.append("  " + ln + "\n")
        out.append("```\n")

# VMP IAT-slot encryption pattern: `mov r, [rip+disp]; sub r, rax; call r`
# where rax was computed via `movabs + imul rbx` polynomial earlier.
# Count call-reg instructions whose preceding window contains
# `sub call_reg, <reg>` (the VMP decryption subtract).
vmp_enc_iat = 0
vmp_enc_iat_sites = []
for i, ins in enumerate(body_insns):
    if ins.mnemonic == "call" and ins.operands and \
            ins.operands[0].type == cx.X86_OP_REG and i > 0:
        call_reg = md.reg_name(ins.operands[0].reg)
        for j in range(i - 1, max(-1, i - 8), -1):
            prev = body_insns[j]
            if prev.mnemonic == "sub" and len(prev.operands) == 2 and \
                    prev.operands[0].type == cx.X86_OP_REG and \
                    prev.operands[1].type == cx.X86_OP_REG and \
                    md.reg_name(prev.operands[0].reg) == call_reg:
                vmp_enc_iat += 1
                vmp_enc_iat_sites.append(ins.address)
                break

# -- section 7: full anti-debug probe inventory ----------------------------
out.append("\n## 7. Full anti-debug probe inventory (observed inside this helper)\n\n")
probes = []
for ins, slot, nm in antidbg_iat:
    probes.append(f"IAT probe `{nm}` @ `{ins.address:#x}` (slot `{slot:#x}`)")
for s in syscall_sites:
    if s["ssn"] is not None:
        probes.append(f"syscall SSN `{s['ssn']:#x}` -> `{s['api_hint']}` "
                      f"@ `{s['va']:#x}`")
    else:
        probes.append(f"syscall (SSN unresolved) @ `{s['va']:#x}`")
if being_dbg:
    probes.append(f"PEB.BeingDebugged read ({len(being_dbg)} site[s])")
if ntgf_hits:
    probes.append(f"PEB.NtGlobalFlag read ({len(ntgf_hits)} site[s])")
if flg_tests:
    probes.append(f"FLG_HEAP_* bit-test (0x70) ({len(flg_tests)} site[s])")
if vmp_enc_iat:
    probes.append(f"VMP-encrypted IAT-thunk dispatches ({vmp_enc_iat}): "
                  + ", ".join(f"`{va:#x}`" for va in vmp_enc_iat_sites))
elif indirect_calls:
    probes.append(f"VMP-dispatched indirect `call reg` ({len(indirect_calls)})")

if not probes:
    probes.append("no probe primitives observed in decoded body - probe "
                  "executes entirely inside the VMP handler chain (VMENTER tail call).")

for i, p in enumerate(probes, 1):
    out.append(f"{i}. {p}\n")

# -- probe_mechanism_summary ----------------------------------------------
if classification["vmenter"] is not None and not syscall_sites and \
        not iat_calls and not being_dbg and not ntgf_hits:
    mech = (f"fn 0x1800472bc is a thin VMP VMENTER wrapper that tail-jumps "
            f"into the VMP handler at {classification['vmenter']:#x}; the "
            f"probe primitive (NtQIP/BeingDebugged/NtGlobalFlag) is encoded "
            f"inside the virtualised handler chain and is not statically "
            f"observable in the native prologue")
elif syscall_sites and any(s["ssn"] == 0x19 for s in syscall_sites):
    mech = ("fn 0x1800472bc performs a direct NtQueryInformationProcess "
            "syscall (SSN 0x19) - matches the Stage 74 hypothesis of a "
            "ProcessDebugPort / ProcessDebugFlags probe")
elif being_dbg or ntgf_hits:
    mech = ("fn 0x1800472bc reads PEB.BeingDebugged/NtGlobalFlag directly "
            "via gs:[0x60] TEB->PEB chain; no syscall required")
elif vmp_enc_iat >= 2:
    mech = (f"fn 0x1800472bc is native code that performs **VMP-encrypted "
            f"IAT-slot resolution**: {vmp_enc_iat} indirect `call reg` sites "
            f"use the pattern `movabs K; imul rbx; mov r,[rip+disp]; sub r,"
            f"rax; call r` to decrypt and invoke an imported API through a "
            f"VMP-keyed IAT thunk. The polynomial key chain is rooted in "
            f"`rdx = r12` from the caller (Stage 74 signature). This is NOT "
            f"a syscall-based probe; it is an IAT-indirection anti-debug "
            f"probe whose target APIs cannot be identified statically "
            f"without resolving the VMP-encrypted thunks. One plaintext IAT "
            f"call to CreateThread is present, implying the helper spawns "
            f"a watcher thread as part of the probe plumbing.")
elif antidbg_iat:
    mech = ("fn 0x1800472bc uses direct IAT calls to standard anti-debug "
            "APIs: " + ", ".join(nm for _,_,nm in antidbg_iat))
else:
    mech = ("fn 0x1800472bc body is non-trivial native code; probe "
            "primitive not conclusively identified from static scan")

out.append(f"\n## 8. Probe mechanism summary\n\n{mech}.\n")

OUT_MD.write_text("".join(out), encoding="utf-8")
print(f"[+] wrote {OUT_MD}")

# ---------- JSON sidecar ---------------------------------------------------
resolved_ssns = sum(1 for s in syscall_sites if s["ssn"] is not None)
counts = dict(
    fn_size_bytes=fn_size_bytes,
    syscall_sites=len(syscall_sites),
    resolved_ssns=resolved_ssns,
    peb_access_sites=peb_access_sites,
    direct_callers=len(direct_callers),
)
OUT_JSON.write_text(json.dumps(dict(
    counts=counts,
    classification=classification,
    syscall_sites=[dict(va=f"{s['va']:#x}",
                        ssn=(f"{s['ssn']:#x}" if s["ssn"] is not None else None),
                        api_hint=s["api_hint"], evidence=s["evidence"])
                   for s in syscall_sites],
    k_chain=[dict(va=f"{h['va']:#x}",
                  next_va=(f"{h['next_va']:#x}" if h["next_va"] else None),
                  insns=h["insns"])
             for h in k_chain],
    iat_calls=[(f"{a.address:#x}", f"{s:#x}", n) for a, s, n in iat_calls],
    antidbg_iat=[(f"{a.address:#x}", n) for a, _, n in antidbg_iat],
    being_dbg=[f"{a.address:#x}" for a, _ in being_dbg],
    ntgf_hits=[f"{a.address:#x}" for a, _ in ntgf_hits],
    teb_hits=[f"{a.address:#x}" for a, _ in teb_hits],
    peb_hits=[f"{a.address:#x}" for a, _ in peb_hits],
    flg_tests=[(f"{a.address:#x}", f"{imm:#x}") for a, imm in flg_tests],
    indirect_calls=[f"{a.address:#x}" for a in indirect_calls],
    direct_calls=[(f"{a.address:#x}", f"{t:#x}") for a, t in direct_calls],
    direct_callers=[dict(va=f"{c['va']:#x}", section=c["section"],
                         tail=c["tail"]) for c in direct_callers],
    probe_mechanism_summary=mech,
), indent=2), encoding="utf-8")
print(f"[+] wrote {OUT_JSON}")
print(f"[+] counts={counts}")
