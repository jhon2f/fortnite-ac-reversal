#!/usr/bin/env python3
"""
Stage 74 - adll indirect anti-debug probe backward trace.

Stage 65 identified the error-emission site in adll at 0x180092420
(GetLastError nearby) that emits "Debugger has been detected. Please
unload it and try again" / "launcher_error.error_debugger".

The actual probe is VMP-dispatched so there is no direct
IsDebuggerPresent call.  This script backward-traces the condition
that leads to the emission:

 1. starting at 0x180092420, linearly disassemble a window centred
    on it (0x400 bytes before + 0x80 after),
 2. walk every near conditional/unconditional branch looking for one
    whose target lands inside [0x180092420, 0x180092420+0x80), i.e.
    the error-emission path,
 3. for each such branch, identify the register whose flags it
    consumes (last preceding test/cmp/or eax,eax/etc) and walk
    backward to find the most recent WRITE to that register - a
    direct IAT thunk (ff 15 ..), an indirect `call rax|rbx|...`,
    a syscall, or a PEB field read,
 4. independently scan the window for:
       - IAT calls via `ff 15` thunks (resolve to API name),
       - `call rax` / `call r*` indirect dispatches (VMP suspect),
       - NtQueryInformationProcess SSN constants
         (ProcessDebugPort=7, ProcessDebugFlags=0x1f,
          ProcessDebugObjectHandle=0x1e),
       - PEB access pattern: mov r, gs:[0x60] -> mov r,[r+0x60]
         -> movzx r,[r+2] (BeingDebugged).

Output: C:/Users/user/Downloads/eac/ADLL_ANTIDEBUG_PROBE_TRACE.md
"""
from __future__ import annotations

import struct
from pathlib import Path

import capstone
import capstone.x86 as cx
import pefile

BIN = Path(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
OUT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_ANTIDEBUG_PROBE_TRACE.md")

IB = 0x180000000
EMIT_SITE = 0x180092420          # exact GetLastError call per task spec
# Observation: 0x1800923dd is an unconditional `jmp 0x18009419b`, so the
# error BB actually starts at 0x1800923e2 and is reachable only by an
# explicit jump landing there.  We therefore treat the whole BB
# [0x1800923e2, 0x180092420+<size of GetLastError call>) as the "error path"
# target window.
ERROR_BB_START = 0x1800923E2
BACK_BYTES = 0x2000              # 8 KiB back - must cover the containing fn
FWD_BYTES  = 0x80
EMIT_WINDOW_END = EMIT_SITE + FWD_BYTES   # anything landing in this range is "error path"

# ---------- PE / section map ------------------------------------------------

print(f"[+] loading {BIN.name}")
raw = BIN.read_bytes()
pe = pefile.PE(str(BIN), fast_load=False)
assert pe.FILE_HEADER.Machine == 0x8664
assert pe.OPTIONAL_HEADER.ImageBase == IB

sections = []
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    sections.append(dict(
        name=nm,
        va=IB + s.VirtualAddress,
        vsize=s.Misc_VirtualSize,
        fileoff=s.PointerToRawData,
        fsize=s.SizeOfRawData,
    ))

def va2off(va: int):
    for s in sections:
        if s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return s["fileoff"] + (va - s["va"])
    return None

def va_section(va: int):
    for s in sections:
        if s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return s["name"]
    return None

# ---------- IAT map --------------------------------------------------------

print("[+] building IAT slot map")
iat_map: dict[int, str] = {}
if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        dll = entry.dll.decode("latin-1", errors="replace")
        for imp in entry.imports:
            if imp.name:
                iat_map[imp.address] = f"{dll}!{imp.name.decode('latin-1', 'replace')}"
            elif imp.ordinal:
                iat_map[imp.address] = f"{dll}!#{imp.ordinal}"
print(f"    {len(iat_map)} IAT slots")

# ---------- capstone --------------------------------------------------------

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

START = EMIT_SITE - BACK_BYTES
END   = EMIT_SITE + FWD_BYTES
off = va2off(START)
assert off is not None
data = raw[off : off + (END - START)]

# linear disasm.  We will also try to re-sync when we hit padding.
insns = []
cur = 0
cur_va = START
while cur < len(data):
    sub = list(md.disasm(data[cur:], cur_va))
    if not sub:
        cur += 1
        cur_va += 1
        continue
    for ins in sub:
        insns.append(ins)
    # end of chunk
    last = sub[-1]
    advanced = (last.address - cur_va) + last.size
    cur += advanced
    cur_va += advanced
print(f"[+] disassembled {len(insns)} insns in [{START:#x}, {END:#x})")

# Map by address
addr2idx = {ins.address: i for i, ins in enumerate(insns)}

# ---------- helpers --------------------------------------------------------

COND_JCC = {
    cx.X86_INS_JAE, cx.X86_INS_JA, cx.X86_INS_JBE, cx.X86_INS_JB,
    cx.X86_INS_JCXZ, cx.X86_INS_JECXZ, cx.X86_INS_JRCXZ,
    cx.X86_INS_JE, cx.X86_INS_JGE, cx.X86_INS_JG, cx.X86_INS_JLE,
    cx.X86_INS_JL, cx.X86_INS_JNE, cx.X86_INS_JNO, cx.X86_INS_JNP,
    cx.X86_INS_JNS, cx.X86_INS_JO, cx.X86_INS_JP, cx.X86_INS_JS,
}
UNCOND_JCC = {cx.X86_INS_JMP}

def branch_target(ins):
    if ins.id not in COND_JCC and ins.id not in UNCOND_JCC:
        return None
    ops = ins.operands
    if len(ops) != 1:
        return None
    op = ops[0]
    if op.type == cx.X86_OP_IMM:
        return op.imm
    return None

def reg_name(r): return md.reg_name(r) if r else ""

def regs_written(ins):
    try:
        _, w = ins.regs_access()
        return [md.reg_name(x) for x in w]
    except Exception:
        return []

def regs_read(ins):
    try:
        r, _ = ins.regs_access()
        return [md.reg_name(x) for x in r]
    except Exception:
        return []

GP_PARENT = {
    "al":"rax","ah":"rax","ax":"rax","eax":"rax","rax":"rax",
    "bl":"rbx","bh":"rbx","bx":"rbx","ebx":"rbx","rbx":"rbx",
    "cl":"rcx","ch":"rcx","cx":"rcx","ecx":"rcx","rcx":"rcx",
    "dl":"rdx","dh":"rdx","dx":"rdx","edx":"rdx","rdx":"rdx",
    "sil":"rsi","si":"rsi","esi":"rsi","rsi":"rsi",
    "dil":"rdi","di":"rdi","edi":"rdi","rdi":"rdi",
    "bpl":"rbp","bp":"rbp","ebp":"rbp","rbp":"rbp",
    "spl":"rsp","sp":"rsp","esp":"rsp","rsp":"rsp",
    "r8b":"r8","r8w":"r8","r8d":"r8","r8":"r8",
    "r9b":"r9","r9w":"r9","r9d":"r9","r9":"r9",
    "r10b":"r10","r10w":"r10","r10d":"r10","r10":"r10",
    "r11b":"r11","r11w":"r11","r11d":"r11","r11":"r11",
    "r12b":"r12","r12w":"r12","r12d":"r12","r12":"r12",
    "r13b":"r13","r13w":"r13","r13d":"r13","r13":"r13",
    "r14b":"r14","r14w":"r14","r14d":"r14","r14":"r14",
    "r15b":"r15","r15w":"r15","r15d":"r15","r15":"r15",
}

def parent(r): return GP_PARENT.get(r, r)

def fmt(ins):
    return f"  {ins.address:#010x}  {ins.bytes.hex():<20}  {ins.mnemonic} {ins.op_str}"

# ---------- step 1 : find conditional branches whose target is emit window --

print("[+] searching for conditional branches whose target lands in error path")
branches_found = []
for ins in insns:
    tgt = branch_target(ins)
    if tgt is None:
        continue
    # "error path" = BB containing the emission (inclusive of its start)
    if ERROR_BB_START <= tgt < EMIT_WINDOW_END:
        branches_found.append((ins, tgt))

print(f"    {len(branches_found)} branch(es) land in [{EMIT_SITE:#x}, {EMIT_WINDOW_END:#x})")

# Also: fall-through case.  If there is a branch *away* from the emit site
# (i.e. target is earlier, before EMIT_SITE) immediately preceding the emit
# site, the fall-through path is the error.
fallthrough_branch = None
for i, ins in enumerate(insns):
    end = ins.address + ins.size
    if end == EMIT_SITE:
        tgt = branch_target(ins)
        if tgt is not None and not (EMIT_SITE <= tgt < EMIT_WINDOW_END):
            fallthrough_branch = ins
        break

# ---------- step 2 : backward-trace each branch's condition register --------

def trace_condition(branch_ins):
    """
    Given a Jcc, find the last preceding test/cmp/or/sub/arith that sets
    flags, extract its operand register(s), and find the last write to
    that register.
    """
    bi = addr2idx.get(branch_ins.address)
    if bi is None:
        return None, None, None
    # walk back for flag setter
    flag_setter = None
    for j in range(bi - 1, max(-1, bi - 32), -1):
        ins = insns[j]
        mn = ins.mnemonic.lower()
        if mn in ("test", "cmp", "or", "and", "sub", "add", "xor", "shl",
                  "shr", "sar", "sal", "neg", "inc", "dec", "bt", "btc",
                  "btr", "bts"):
            flag_setter = ins
            break
        # call/jmp cross: stop
        if mn in ("jmp", "ret"):
            break
    if flag_setter is None:
        return None, None, None
    # pick a GP register operand
    probe_reg = None
    for op in flag_setter.operands:
        if op.type == cx.X86_OP_REG:
            rn = md.reg_name(op.reg)
            if rn in GP_PARENT:
                probe_reg = parent(rn)
                break
    # walk back to find last write to probe_reg
    writer = None
    if probe_reg is not None:
        fi = addr2idx[flag_setter.address]
        for j in range(fi - 1, max(-1, fi - 48), -1):
            ins = insns[j]
            ws = regs_written(ins)
            # x64 ABI: `call` implicitly writes rax (return value).
            # capstone's regs_access() does not model that, so patch it here.
            is_call_writes_rax = (ins.mnemonic == "call" and probe_reg == "rax")
            if any(parent(w) == probe_reg for w in ws) or is_call_writes_rax:
                writer = ins
                break
    return flag_setter, probe_reg, writer

# ---------- step 3 : classify IAT / indirect calls --------------------------

def resolve_ff15(ins):
    """FF 15 xx xx xx xx - call [rip+disp32].  Return (slot_va, api_name)."""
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
for ins in insns:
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
        direct_calls.append(ins)

# ---------- step 4 : scan for NtQIP class constants -------------------------

# ProcessDebugPort=7, ProcessDebugFlags=0x1f, ProcessDebugObjectHandle=0x1e
# Look for `mov edx, imm` / `mov rdx, imm` / `push 7/0x1e/0x1f` patterns.
NTQIP_CLASSES = {7: "ProcessDebugPort", 0x1e: "ProcessDebugObjectHandle",
                 0x1f: "ProcessDebugFlags"}
ntqip_hits = []
for ins in insns:
    mn = ins.mnemonic
    if mn not in ("mov", "push"):
        continue
    for op in ins.operands:
        if op.type == cx.X86_OP_IMM and op.imm in NTQIP_CLASSES:
            ntqip_hits.append((ins, op.imm, NTQIP_CLASSES[op.imm]))
            break

# ---------- step 5 : scan for PEB BeingDebugged read ----------------------

# gs:[0x60] -> TEB.ProcessEnvironmentBlock... actually:
#   mov r, gs:[0x30]    ; TEB
#   mov r, [r+0x60]     ; PEB
#   movzx r,[r+2]       ; BeingDebugged
# (in 64-bit, TEB->PEB is at offset 0x60)
peb_hits = []
teb_hits = []
being_dbg_hits = []
for ins in insns:
    mn = ins.mnemonic
    if mn not in ("mov", "movzx"):
        continue
    for op in ins.operands:
        if op.type != cx.X86_OP_MEM:
            continue
        mem = op.mem
        # gs: access
        if mem.segment == cx.X86_REG_GS:
            teb_hits.append((ins, mem.disp))
        # [reg+0x60] - PEB access from TEB
        if mem.segment == 0 and mem.base != 0 and mem.index == 0 and mem.disp == 0x60:
            peb_hits.append((ins, mem.disp))
        # [reg+2] movzx - BeingDebugged
        if mn == "movzx" and mem.segment == 0 and mem.base != 0 and mem.index == 0 and mem.disp == 2:
            being_dbg_hits.append((ins, mem.disp))
        # NtGlobalFlag at PEB+0xBC
        if mem.segment == 0 and mem.base != 0 and mem.index == 0 and mem.disp == 0xBC:
            being_dbg_hits.append((ins, mem.disp))

# ---------- report ---------------------------------------------------------

def md_hdr(x): return f"\n## {x}\n\n"

out = []
out.append("# ADLL anti-debug probe backward trace\n")
out.append(f"- Binary: `{BIN.name}` (ImageBase `{IB:#x}`, AMD64, VMProtect-packed)\n")
out.append(f"- Error-emission site: `{EMIT_SITE:#x}`\n")
out.append(f"- Scan window: `[{START:#x}, {END:#x})` "
           f"({BACK_BYTES:#x} back + {FWD_BYTES:#x} fwd)\n")
out.append(f"- Error strings known from Stage 65:\n"
           f"  - `0x1800f75e0` = \"Debugger has been detected. Please unload it and try again\"\n"
           f"  - `0x1800fe872` = \"launcher_error.error_debugger\"\n")
out.append(f"- Total insns disassembled: **{len(insns)}**\n")

# -- section 1: raw backward disasm (last 64 before emit, first 16 after) ----
out.append(md_hdr("1  Error-emission site backward disasm (raw)"))
emit_idx = None
# find index of insn whose address >= EMIT_SITE
for i, ins in enumerate(insns):
    if ins.address >= EMIT_SITE:
        emit_idx = i
        break
if emit_idx is None:
    out.append("    (emit site not aligned to any decoded insn)\n")
else:
    lo = max(0, emit_idx - 64)
    hi = min(len(insns), emit_idx + 16)
    out.append("```text\n")
    for ins in insns[lo:hi]:
        marker = "  <-- EMIT" if ins.address == EMIT_SITE else ""
        out.append(fmt(ins) + marker + "\n")
    out.append("```\n")

# -- section 2: branches into emit window ------------------------------------
out.append(md_hdr("2  Conditional branches whose target lands in the error path"))
if not branches_found:
    out.append("_no direct Jcc target found in the window; probe may use "
               "fall-through flow or VMP-dispatched branch_\n")
else:
    for i, (ins, tgt) in enumerate(branches_found, 1):
        out.append(f"### branch #{i}: `{ins.mnemonic} {ins.op_str}` "
                   f"@ `{ins.address:#x}` -> `{tgt:#x}`\n")
        flag_setter, probe_reg, writer = trace_condition(ins)
        if flag_setter is None:
            out.append("- no flag-setter found within 32 insns backward\n")
            continue
        out.append(f"- flag setter: `{flag_setter.mnemonic} "
                   f"{flag_setter.op_str}` @ `{flag_setter.address:#x}`\n")
        out.append(f"- condition register (parent): `{probe_reg}`\n")
        if writer is None:
            out.append("- no backward writer of that register in window "
                       "(probe write is out of scan range)\n")
        else:
            out.append(f"- last write to `{probe_reg}`: "
                       f"`{writer.mnemonic} {writer.op_str}` @ "
                       f"`{writer.address:#x}`\n")
            # if writer is a call, classify
            if writer.mnemonic == "call":
                r = resolve_ff15(writer)
                if r is not None:
                    out.append(f"  - **direct IAT call** -> `{r[1]}` "
                               f"(slot `{r[0]:#x}`)\n")
                elif writer.operands and writer.operands[0].type == cx.X86_OP_REG:
                    out.append(f"  - **indirect call via register "
                               f"`{md.reg_name(writer.operands[0].reg)}`** "
                               f"(VMP-dispatched candidate)\n")
                elif writer.operands and writer.operands[0].type == cx.X86_OP_IMM:
                    callee = writer.operands[0].imm
                    out.append(f"  - **direct `call` to local helper** "
                               f"`{callee:#x}` (candidate VMP-wrapped probe)\n")
                else:
                    out.append("  - direct `call imm` (local helper)\n")

if fallthrough_branch is not None:
    out.append(f"\n### fall-through branch\n")
    out.append(f"The insn immediately before the emit site is "
               f"`{fallthrough_branch.mnemonic} {fallthrough_branch.op_str}` "
               f"@ `{fallthrough_branch.address:#x}`; its fall-through "
               f"enters the error emission.\n")
    flag_setter, probe_reg, writer = trace_condition(fallthrough_branch)
    if flag_setter is not None:
        out.append(f"- flag setter: `{flag_setter.mnemonic} "
                   f"{flag_setter.op_str}` @ `{flag_setter.address:#x}`\n")
        out.append(f"- condition register: `{probe_reg}`\n")
        if writer is not None:
            out.append(f"- last writer: `{writer.mnemonic} "
                       f"{writer.op_str}` @ `{writer.address:#x}`\n")

# -- section 3: all IAT calls in window --------------------------------------
out.append(md_hdr("3  IAT calls in scan window (candidate direct probes)"))
if not iat_calls:
    out.append("_none_ - no `ff 15` thunks in the window; consistent with "
               "VMP wrapping all imports via dispatcher.\n")
else:
    out.append("| addr | thunk | API |\n|---|---|---|\n")
    for ins, slot, name in iat_calls:
        out.append(f"| `{ins.address:#x}` | `{slot:#x}` | `{name}` |\n")

# -- section 4: indirect calls -----------------------------------------------
out.append(md_hdr("4  Indirect register calls in scan window (VMP dispatch suspects)"))
if not indirect_calls:
    out.append("_none_\n")
else:
    out.append("| addr | mnemonic | callee reg | last writer of reg |\n"
               "|---|---|---|---|\n")
    for ins in indirect_calls:
        reg = md.reg_name(ins.operands[0].reg) if ins.operands else "?"
        pr = parent(reg)
        # find last write
        idx = addr2idx[ins.address]
        last_writer = ""
        for j in range(idx - 1, max(-1, idx - 48), -1):
            prev = insns[j]
            ws = regs_written(prev)
            if any(parent(w) == pr for w in ws):
                last_writer = (f"`{prev.mnemonic} {prev.op_str}` "
                               f"@`{prev.address:#x}`")
                break
        out.append(f"| `{ins.address:#x}` | `{ins.mnemonic} {ins.op_str}` "
                   f"| `{reg}` | {last_writer} |\n")

# -- section 5: NtQIP class constants ----------------------------------------
out.append(md_hdr("5  NtQueryInformationProcess class-constant occurrences"))
if not ntqip_hits:
    out.append("_none_ - no `7`, `0x1e`, `0x1f` immediates found in the scan "
               "window.  The probe is *not* a direct NtQIP(ProcessDebugFlags|Port|"
               "ObjectHandle) call with a plaintext class constant.\n")
else:
    out.append("| addr | insn | class | meaning |\n|---|---|---|---|\n")
    for ins, imm, name in ntqip_hits:
        out.append(f"| `{ins.address:#x}` | `{ins.mnemonic} {ins.op_str}` "
                   f"| `{imm:#x}` | {name} |\n")

# -- section 6: PEB BeingDebugged / NtGlobalFlag patterns --------------------
out.append(md_hdr("6  PEB / TEB access patterns (BeingDebugged / NtGlobalFlag)"))
out.append(f"- `gs:` segment reads: **{len(teb_hits)}**\n")
for ins, disp in teb_hits[:20]:
    out.append(f"  - `{ins.mnemonic} {ins.op_str}` @ `{ins.address:#x}` "
               f"(gs:+{disp:#x})\n")
out.append(f"- `[reg+0x60]` reads (TEB.ProcessEnvironmentBlock): "
           f"**{len(peb_hits)}**\n")
for ins, disp in peb_hits[:20]:
    out.append(f"  - `{ins.mnemonic} {ins.op_str}` @ `{ins.address:#x}`\n")
out.append(f"- `[reg+0x02]` / `[reg+0xBC]` reads "
           f"(BeingDebugged / NtGlobalFlag): **{len(being_dbg_hits)}**\n")
for ins, disp in being_dbg_hits[:20]:
    out.append(f"  - `{ins.mnemonic} {ins.op_str}` @ `{ins.address:#x}` "
               f"(off {disp:#x})\n")

# -- section 7: candidate probe mechanism synthesis --------------------------
out.append(md_hdr("7  Synthesis - most likely probe mechanism"))

candidate_probes = []
# For each Jcc that targets the error BB, classify the writer-of-condition.
# Score so that VMP-wrapped probes rank above IAT calls that are clearly not
# anti-debug (e.g. CreateEventW with lpName=NULL is a resource check).
primary_probe_helpers = []
scored = []   # list of (score, text)
for binst, tgt in branches_found:
    flag_setter, probe_reg, writer = trace_condition(binst)
    if writer is None:
        continue
    if writer.mnemonic != "call":
        continue
    r = resolve_ff15(writer)
    if r is not None:
        api = r[1]
        low = api.lower()
        if any(k in low for k in ("isdebugger", "checkremote",
                                  "queryinformationprocess", "ntquery",
                                  "outputdebug", "ntclose")):
            score = 90
        elif "createevent" in low or "createmutex" in low or "openevent" in low:
            # anonymous name -> benign resource check, not a probe
            score = 20
        else:
            score = 40
        scored.append((score,
                       f"IAT probe `{api}` @ `{writer.address:#x}` -> "
                       f"flag `{flag_setter.mnemonic} {flag_setter.op_str}` "
                       f"@ `{flag_setter.address:#x}` -> `{binst.mnemonic}` "
                       f"into error BB"))
    elif writer.operands and writer.operands[0].type == cx.X86_OP_IMM:
        callee = writer.operands[0].imm
        primary_probe_helpers.append(callee)
        scored.append((80,
                       f"local-helper probe at `{callee:#x}` "
                       f"(return value tested by `{flag_setter.mnemonic} "
                       f"{flag_setter.op_str}` @ `{flag_setter.address:#x}`) "
                       f"- likely VMP-wrapped anti-debug function"))
    elif writer.operands and writer.operands[0].type == cx.X86_OP_REG:
        reg = md.reg_name(writer.operands[0].reg)
        scored.append((95,
                       f"indirect `call {reg}` @ `{writer.address:#x}` - "
                       f"VMP-dispatched probe (return value tested by "
                       f"`{flag_setter.mnemonic} {flag_setter.op_str}`)"))

scored.sort(key=lambda x: -x[0])
candidate_probes.extend(t for _, t in scored)

if iat_calls:
    for ins, slot, name in iat_calls:
        low = name.lower()
        if any(k in low for k in ("isdebugger", "checkremote",
                                  "queryinformationprocess",
                                  "ntquery", "outputdebug")):
            candidate_probes.append(f"direct IAT call to `{name}`")

if ntqip_hits:
    for ins, imm, nm in ntqip_hits:
        candidate_probes.append(f"NtQIP({nm}) via constant `{imm:#x}` "
                                f"@ `{ins.address:#x}`")

if being_dbg_hits:
    for ins, disp in being_dbg_hits:
        nm = "BeingDebugged" if disp == 2 else "NtGlobalFlag"
        candidate_probes.append(f"PEB {nm} read @ `{ins.address:#x}`")

if indirect_calls:
    candidate_probes.append(
        f"{len(indirect_calls)} register-indirect `call` instruction(s) "
        f"(VMP dispatch candidates)")

if not candidate_probes:
    candidate_probes.append("none of the direct patterns match; probe is "
                            "fully VMP-virtualised and executes outside this "
                            "window")

out.append("Candidates (ranked):\n\n")
for i, c in enumerate(candidate_probes, 1):
    out.append(f"{i}. {c}\n")

most_likely = candidate_probes[0] if candidate_probes else "unknown"
out.append(f"\n**Most likely:** {most_likely}\n")

# VMP dispatch depth : follow chain of register writes beginning at the
# indirect call that feeds the branch, upward, counting fmix64-style
# arithmetic ops.
chain_depth = 0
if indirect_calls:
    # rough: for the LAST indirect call before EMIT_SITE, walk upward through
    # register-write chain and count arithmetic ops (imul/xor/shr/rol/ror/add/
    # sub) until a `mov r, [...]` load or ff15 is reached.
    last_ind = None
    for ins in indirect_calls:
        if ins.address < EMIT_SITE:
            last_ind = ins
    if last_ind is not None:
        reg = parent(md.reg_name(last_ind.operands[0].reg))
        idx = addr2idx[last_ind.address]
        depth = 0
        cur_reg = reg
        for j in range(idx - 1, max(-1, idx - 200), -1):
            prev = insns[j]
            ws = regs_written(prev)
            if not any(parent(w) == cur_reg for w in ws):
                continue
            mn = prev.mnemonic
            if mn in ("imul", "mul", "xor", "shr", "shl", "rol", "ror",
                      "add", "sub", "and", "or", "not", "bswap"):
                depth += 1
                # keep tracing; look for new source register if 2-op
                if prev.operands and prev.operands[0].type == cx.X86_OP_REG:
                    cur_reg = parent(md.reg_name(prev.operands[0].reg))
                continue
            if mn == "mov":
                # terminal : load / copy
                break
            if mn == "lea":
                break
            if mn == "call":
                break
        chain_depth = depth
        out.append(f"\n**VMP dispatch chain depth (last indirect call "
                   f"`{last_ind.address:#x}`):** `{chain_depth}` "
                   "arithmetic ops before terminal load/call.\n")

OUT_MD.write_text("".join(out), encoding="utf-8")
print(f"[+] wrote {OUT_MD}")

# ---------- counts / status ------------------------------------------------

counts = dict(
    backward_insns_disasmed=len(insns),
    conditional_branches_found=len(branches_found) + (1 if fallthrough_branch else 0),
    candidate_probes=len(candidate_probes),
    peb_access_sites=len(teb_hits) + len(peb_hits) + len(being_dbg_hits),
    direct_api_calls=len(iat_calls),
)
print(f"[+] counts={counts}")

import json
(Path(r"C:\Users\user\Downloads\eac\extract\adll_antidebug_probe_trace.json")
 ).write_text(json.dumps(dict(
    counts=counts,
    most_likely=most_likely,
    chain_depth=chain_depth,
    iat_calls=[(f"{a.address:#x}", n) for a,_,n in iat_calls],
    indirect_calls=[f"{a.address:#x} {a.mnemonic} {a.op_str}"
                     for a in indirect_calls],
    ntqip_hits=[(f"{a.address:#x}", imm, nm) for a,imm,nm in ntqip_hits],
    branches_found=[(f"{a.address:#x}", f"{t:#x}") for a,t in branches_found],
 ), indent=2), encoding="utf-8")
