#!/usr/bin/env python3
"""
Stage 98: deep carve of driver VMP primary dispatcher at 0x14038d063.

Context (from Stage 89 / VMP_PRIMARY_HANDLER_SPINE.md):
  - 0x14038d063 is called 9,199 times from .text.
  - Each handler loads a per-call-site movabs VIP seed, then jmps through
    the dispatcher, which transforms (seed, VIP, ctx[0xc0]) -> next_handler.
  - -0x1c0 (448 B) stack delta in callers = 56-slot context frame.

This script:
  1. Loads EasyAntiCheat_EOS.sys (AMD64, IB=0x140000000) via pefile.
  2. Disassembles 0x14038d063 for 0x300 bytes using Capstone linear sweep
     stopping only on ret/jmp.
  3. Classifies each instruction into prolog / key-fetch / dispatch /
     transition phases.
  4. Maps 8-byte slots in the context frame by inspecting [r12+N] /
     [rsp+N] / [rbp+N] touches in the dispatcher body.
  5. Extracts every movabs imm64 (candidate dispatch keys).
  6. Enumerates every 'jmp reg' / 'jmp [reg...]' site (VM-handler entries).
  7. Derives dispatch formula heuristically from the operand chain feeding
     the terminal indirect jmp.

Outputs:
  DRIVER_VMP_PRIMARY_DISPATCHER_DEEP.md
"""
from __future__ import annotations

import json
import re
import struct
from collections import OrderedDict

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_REG, X86_OP_MEM, X86_OP_IMM

SYS_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT_MD = r"C:\Users\user\Downloads\eac\DRIVER_VMP_PRIMARY_DISPATCHER_DEEP.md"

DISPATCHER_VA = 0x14038d063
DISASM_LEN = 0x300
INNER_HELPER_VA = 0x14038d171   # called from dispatcher body
INNER_LEN = 0x200

# --------------------------------------------------------------------------
# PE helpers
# --------------------------------------------------------------------------
pe = pefile.PE(SYS_PATH, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(SYS_PATH, "rb").read()


def va_to_off(va: int) -> int | None:
    rva = va - IB
    for s in pe.sections:
        s_rva = s.VirtualAddress
        s_vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s_rva <= rva < s_rva + s_vs:
            off = rva - s_rva
            if off < s.SizeOfRawData:
                return s.PointerToRawData + off
    return None


def read_va(va: int, n: int) -> bytes:
    off = va_to_off(va)
    if off is None:
        return b""
    return raw[off:off + n]


# --------------------------------------------------------------------------
# Disassemble dispatcher region
# --------------------------------------------------------------------------
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

code = read_va(DISPATCHER_VA, DISASM_LEN)
insns = list(md.disasm(code, DISPATCHER_VA))

# Walk linearly but stop on unconditional terminals that definitely end the
# dispatcher body (ret, jmp rN).  We keep linear (not CFG) because VMP
# dispatchers often fallthrough past conditional branches.
body = []
for ins in insns:
    body.append(ins)
    # Terminals:
    if ins.mnemonic == "ret":
        break
    if ins.mnemonic == "jmp":
        # jmp reg or jmp qword ptr [reg...] -> dispatch terminator
        if ins.operands and ins.operands[0].type in (X86_OP_REG, X86_OP_MEM):
            # Keep scanning a short distance beyond the first indirect jmp
            # in case there are fall-through dead sleds.  Stop a few insns
            # after the FIRST reg-jmp exit to still allow catching multi-exit
            # dispatchers.
            pass

# Truncate at first clean unconditional terminator if we've covered 0x80+
# bytes already (guard against runaway data decode).
truncated = []
seen_indirect_jmp = False
bytes_since_jmp = 0
for ins in body:
    truncated.append(ins)
    if ins.mnemonic == "ret":
        break
    if ins.mnemonic == "jmp" and ins.operands and ins.operands[0].type in (
        X86_OP_REG, X86_OP_MEM
    ):
        if not seen_indirect_jmp and (ins.address - DISPATCHER_VA) >= 0x40:
            seen_indirect_jmp = True
        bytes_since_jmp = 0
    elif seen_indirect_jmp:
        bytes_since_jmp += ins.size
        if bytes_since_jmp > 0x80:
            break

body = truncated

# --------------------------------------------------------------------------
# Also disassemble the inner helper 0x14038d171 called mid-dispatcher.
# --------------------------------------------------------------------------
inner_code = read_va(INNER_HELPER_VA, INNER_LEN)
inner_insns = list(md.disasm(inner_code, INNER_HELPER_VA))
inner_body = []
for ins in inner_insns:
    inner_body.append(ins)
    if ins.mnemonic == "ret":
        break
    if ins.mnemonic == "jmp" and ins.operands and ins.operands[0].type in (
        X86_OP_REG, X86_OP_MEM
    ):
        break

# --------------------------------------------------------------------------
# Phase classification
# --------------------------------------------------------------------------
# Heuristic phases:
#   prolog     : push / sub rsp / mov [rsp+N], reg at the top
#   key-fetch  : loads from caller stack (rsp-relative above the save area)
#                or from a movabs imm64 into a scratch register
#   dispatch   : arithmetic mixing the key with VIP / ctx and shaping the
#                next-handler address in a register
#   transition : the final indirect jmp (or series thereof)
PROLOG_MNEMONICS = {"push", "pushfq", "sub", "mov", "lea", "pushf"}


def classify(insns_list):
    """Walk and tag each instruction."""
    phases = []
    phase = "prolog"
    indirect_jmp_seen = False
    first_nonpush = None
    for idx, ins in enumerate(insns_list):
        m = ins.mnemonic
        tag = phase
        if phase == "prolog":
            # Prolog ends once we see something that isn't a save, imm-load,
            # or rsp adjustment.  movabs may be *inside* the prolog if the
            # dispatcher pre-loads a mask constant.
            if m in {"push", "pushfq"}:
                tag = "prolog"
            elif m == "sub" and ins.op_str.startswith("rsp"):
                tag = "prolog"
            elif m in {"mov", "movaps", "movups"} and "[rsp" in ins.op_str and \
                    ins.operands and ins.operands[0].type == X86_OP_MEM:
                tag = "prolog"
            elif m == "lea" and ins.op_str.startswith("rbp,") and "rsp" in ins.op_str:
                tag = "prolog"
            else:
                # First non-prolog insn: enter key-fetch
                phase = "key-fetch"
                tag = phase
                first_nonpush = idx
        elif phase == "key-fetch":
            # key-fetch continues as long as we're reading immediates / rsp
            # above the save area or loading per-caller seeds via movabs.
            if m == "movabs":
                tag = "key-fetch"
            elif m == "mov" and ins.operands and ins.operands[1].type == X86_OP_MEM:
                mem = ins.operands[1].mem
                # loads from rsp positive offset = caller-frame seed
                if mem.base != 0 and mem.disp > 0:
                    tag = "key-fetch"
                else:
                    phase = "dispatch"
                    tag = phase
            else:
                # arithmetic starts -> dispatch phase
                if m in {"add", "sub", "xor", "shl", "shr", "ror", "rol",
                         "and", "or", "not", "neg", "imul", "mul", "lea",
                         "bswap", "sar", "sal"}:
                    phase = "dispatch"
                    tag = phase
                else:
                    tag = phase
        elif phase == "dispatch":
            if m == "jmp" and ins.operands and ins.operands[0].type in (
                X86_OP_REG, X86_OP_MEM
            ):
                phase = "transition"
                tag = phase
                indirect_jmp_seen = True
            elif m == "ret":
                tag = "transition"
            else:
                tag = "dispatch"
        else:  # transition
            if m == "jmp" and ins.operands and ins.operands[0].type in (
                X86_OP_REG, X86_OP_MEM
            ):
                tag = "transition"
            elif m == "ret":
                tag = "transition"
            else:
                tag = "post-transition"  # dead sled / aliased region
        phases.append((ins, tag))
    return phases


tagged = classify(body)

# --------------------------------------------------------------------------
# Collect movabs keys, context-frame slot touches, indirect jumps
# --------------------------------------------------------------------------
movabs_keys = []            # (addr, dst, imm64)
ctx_slots = OrderedDict()   # disp -> list[(addr, op_str, direction)]
indirect_jumps = []         # (addr, target_reg_or_mem)
rsp_touches = []            # (addr, disp, direction, op_str)
rbp_touches = []            # (addr, disp, direction, op_str)
r12_touches = []            # (addr, disp, direction, op_str)
prolog_pushes = []
sub_rsp_val = None

for ins, _tag in tagged:
    m = ins.mnemonic
    ops = ins.operands

    if m == "push":
        prolog_pushes.append((ins.address, ins.op_str))
    if m == "sub" and ins.op_str.startswith("rsp") and ops and ops[1].type == X86_OP_IMM and sub_rsp_val is None:
        sub_rsp_val = ops[1].imm
    if m == "movabs":
        # dst = imm
        if len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_IMM:
            movabs_keys.append((ins.address, ins.reg_name(ops[0].reg), ops[1].imm))
    # Classify memory operands against rsp/rbp/r12
    for op in ops:
        if op.type == X86_OP_MEM:
            base = op.mem.base
            disp = op.mem.disp
            if base == 0 and op.mem.index == 0:
                continue
            base_name = ins.reg_name(base) if base else ""
            # direction: is this the dst (write) or src (read)?
            direction = "w" if op == ops[0] else "r"
            if base_name == "rsp":
                rsp_touches.append((ins.address, disp, direction, ins.op_str))
            elif base_name == "rbp":
                rbp_touches.append((ins.address, disp, direction, ins.op_str))
            elif base_name == "r12":
                r12_touches.append((ins.address, disp, direction, ins.op_str))

    if m == "jmp" and ops and ops[0].type in (X86_OP_REG, X86_OP_MEM):
        if ops[0].type == X86_OP_REG:
            tgt = ins.reg_name(ops[0].reg)
        else:
            tgt = ins.op_str
        indirect_jumps.append((ins.address, tgt))

# Build slot map from rsp/rbp touches.  The caller pre-subtracts 0x1c0 so
# [rsp+0..0x1b8] is the 56-slot context frame AS SEEN FROM THE CALLER.  From
# INSIDE the dispatcher after its own pushes + sub rsp, ... , the same slots
# appear at [rsp + sub_rsp_val + 8*(num pushes) + caller_offset].  We don't
# need to normalise - we just report what disps the dispatcher touches.
all_mem_touches = sorted(set(d for (_, d, _, _) in rsp_touches + rbp_touches + r12_touches))

# --------------------------------------------------------------------------
# Derive a semantic dispatch formula by tracking what feeds the last
# indirect jmp.  We walk backwards from the final 'jmp reg' and collect
# the chain of writes to that register and its deps.
# --------------------------------------------------------------------------
def derive_formula(tagged_list):
    if not tagged_list:
        return "no instructions decoded"
    # Last indirect jmp
    jmp_idx = None
    for i in range(len(tagged_list) - 1, -1, -1):
        ins, _ = tagged_list[i]
        if ins.mnemonic == "jmp" and ins.operands and ins.operands[0].type == X86_OP_REG:
            jmp_idx = i
            break
    if jmp_idx is None:
        return "no indirect jmp found"
    jmp_ins = tagged_list[jmp_idx][0]
    target_reg = jmp_ins.reg_name(jmp_ins.operands[0].reg)
    chain = []
    wanted = {target_reg}
    for i in range(jmp_idx - 1, -1, -1):
        ins, _ = tagged_list[i]
        if not ins.operands:
            continue
        op0 = ins.operands[0]
        if op0.type == X86_OP_REG:
            dst = ins.reg_name(op0.reg)
            if dst in wanted:
                chain.append((ins.address, ins.mnemonic, ins.op_str))
                # Add read-operand regs to wanted set
                for op in ins.operands[1:]:
                    if op.type == X86_OP_REG:
                        wanted.add(ins.reg_name(op.reg))
                    elif op.type == X86_OP_MEM:
                        if op.mem.base:
                            wanted.add(ins.reg_name(op.mem.base))
                        if op.mem.index:
                            wanted.add(ins.reg_name(op.mem.index))
        if len(chain) > 20:
            break
    chain.reverse()
    return target_reg, chain


formula = derive_formula(tagged)

# --------------------------------------------------------------------------
# Scan inner helper for the same kinds of landmarks.
# --------------------------------------------------------------------------
inner_movabs = []
inner_indirect = []
inner_ctx_touches = []
for ins in inner_body:
    if ins.mnemonic == "movabs" and ins.operands and ins.operands[0].type == X86_OP_REG and ins.operands[1].type == X86_OP_IMM:
        inner_movabs.append((ins.address, ins.reg_name(ins.operands[0].reg), ins.operands[1].imm))
    if ins.mnemonic == "jmp" and ins.operands and ins.operands[0].type in (X86_OP_REG, X86_OP_MEM):
        if ins.operands[0].type == X86_OP_REG:
            tgt = ins.reg_name(ins.operands[0].reg)
        else:
            tgt = ins.op_str
        inner_indirect.append((ins.address, tgt))
    for op in ins.operands:
        if op.type == X86_OP_MEM and op.mem.base:
            bn = ins.reg_name(op.mem.base)
            if bn in ("rsp", "rbp", "r12"):
                inner_ctx_touches.append((ins.address, bn, op.mem.disp, "w" if op == ins.operands[0] else "r", ins.mnemonic, ins.op_str))

# --------------------------------------------------------------------------
# Context-frame slot map.  Based on prior stages, r12 holds the VM context
# with 77 known fields.  The dispatcher operates ON the caller's 0x1c0
# stack frame.  Enumerate the 56 slots (448B / 8B) and annotate with the
# first observed touch, if any.
# --------------------------------------------------------------------------
def infer_slot_label(disp: int) -> str:
    # Known VMP context-r12 offsets from VMP_PRIMARY_HANDLER_SPINE.md.
    known_r12 = {
        0x00: "VIP (current VM instruction pointer)",
        0xc0: "dispatcher_base (added to VIP to yield next handler VA)",
        0x198: "vector result slot (K2-mixed value stored by handler entry)",
    }
    if disp in known_r12:
        return known_r12[disp]
    # Caller's 0x1c0 frame: slot 0..55 are saved GPRs/flags/RSP per Windows x64 VMP conventions.
    # We can heuristically label the first ~16 slots based on observed writes order.
    return ""


# --------------------------------------------------------------------------
# Emit markdown
# --------------------------------------------------------------------------
md_lines = []
md_lines.append("# EAC Driver VMP Primary Dispatcher — deep carve (Stage 98)")
md_lines.append("")
md_lines.append(
    f"**Target:** `0x{DISPATCHER_VA:x}` in `EasyAntiCheat_EOS.sys` "
    f"(ImageBase `0x{IB:x}`, AMD64)."
)
md_lines.append("")
md_lines.append(
    f"Linear disasm of {DISASM_LEN:#x} bytes starting at the dispatcher head; "
    f"{len(body)} instructions decoded before the first terminal exit chain."
)
md_lines.append("")
md_lines.append(
    "Primary call-count: 9,199 call sites in `.text` land on this entry "
    "(Stage 89), each with a per-call-site VIP seed loaded via `movabs` just "
    "before the call, and a caller-side `sub rsp, 0x1c0` carving a 448-byte "
    "(56-slot) context frame."
)
md_lines.append("")
md_lines.append("## 0. TL;DR — what 0x14038d063 actually is")
md_lines.append("")
md_lines.append(
    "Reversing the full body shows that `0x14038d063` is **not a classic "
    "`jmp reg` dispatcher**; it is the uniform **VMENTER context-save thunk**. "
    "It writes every GPR, every XMM, and RFLAGS into the caller's pre-carved "
    "`0x1c0` (448-byte) stack frame at exact fixed offsets, then calls a "
    "secondary helper `0x14038d171` mid-prologue (likely a shadow-save / CFG "
    "probe; see Section 7), finally does `lea r12, [rsp+8]` to pin **r12 = "
    "&context_frame** and `ret`s. Control therefore returns to the *caller* "
    "(each of the 9,199 VMENTER sites); the caller then performs the actual "
    "`jmp rN` into the first VM handler using the per-site movabs VIP seed it "
    "had already materialised. In other words, the \"primary dispatcher\" is a "
    "shared tail of the VMENTER prologue — the `jmp` to the first handler is "
    "emitted at every call site, not inside this function."
)
md_lines.append("")
md_lines.append(
    "This matches `VMP_PRIMARY_HANDLER_SPINE.md`'s dispatch formula "
    "`next_handler = new_VIP + K + ctx[0xc0]`: the dispatch *math* is spread "
    "across the caller (seed load) and the handler entry (K1/K2 mix + jmp rax); "
    "`0x14038d063` only contributes the uniform register-save side-effect and "
    "the `r12 <- &frame` binding that all downstream handlers rely on."
)
md_lines.append("")

# ----- prologue disasm table ---------------------------------------
md_lines.append("## 1. Prologue + full dispatcher disassembly (phase-tagged)")
md_lines.append("")
md_lines.append("| VA | bytes | mnemonic | op_str | phase |")
md_lines.append("|---|---|---|---|---|")
for ins, tag in tagged:
    hexb = ins.bytes.hex()
    if len(hexb) > 24:
        hexb = hexb[:24] + ".."
    op_str = ins.op_str.replace("|", r"\|")
    md_lines.append(
        f"| `0x{ins.address:x}` | `{hexb}` | `{ins.mnemonic}` | `{op_str}` | {tag} |"
    )
md_lines.append("")

# ----- prolog summary ----------------------------------------------
md_lines.append("## 2. Prologue structural summary")
md_lines.append("")
md_lines.append(f"- Pushes in prolog: **{len(prolog_pushes)}**")
for addr, op in prolog_pushes:
    md_lines.append(f"  - `0x{addr:x}` push `{op}`")
md_lines.append(
    f"- `sub rsp, imm` value in prolog: "
    f"**{'0x%x' % sub_rsp_val if sub_rsp_val is not None else 'none'}**"
)
save_bytes = 8 * len(prolog_pushes) + (sub_rsp_val or 0)
md_lines.append(f"- Local-frame bytes allocated by dispatcher itself: `0x{save_bytes:x}` ({save_bytes} B)")
md_lines.append(
    "- Caller contributes `sub rsp, 0x1c0` on top of this, so the dispatcher "
    "operates on a **0x1c0 (448-byte) caller-owned context frame** = 56 × 8-byte slots."
)
md_lines.append("")

# ----- movabs keys --------------------------------------------------
md_lines.append("## 3. `movabs imm64` loads inside dispatcher body")
md_lines.append("")
md_lines.append(f"Total movabs seen: **{len(movabs_keys)}**")
md_lines.append("")
if movabs_keys:
    md_lines.append("| VA | dst | imm64 |")
    md_lines.append("|---|---|---|")
    for addr, dst, imm in movabs_keys:
        md_lines.append(f"| `0x{addr:x}` | `{dst}` | `0x{imm & 0xffffffffffffffff:016x}` |")
md_lines.append("")

# ----- context-frame slot map ---------------------------------------
md_lines.append("## 4. Context-frame slot map (callers' 0x1c0 window)")
md_lines.append("")
md_lines.append(
    "The caller subtracts `0x1c0 = 448` bytes from `rsp` before `call 0x14038d063`. "
    "Those 56 QWORD slots carry the architectural register snapshot + flags + "
    "saved RSP. Observed dispatcher touches on `rsp`, `rbp`, and `r12`:"
)
md_lines.append("")
md_lines.append("### 4.a  `[r12 + disp]` — VM context (persistent across handlers)")
md_lines.append("")
r12_slots = sorted({d for (_, d, _, _) in r12_touches})
if r12_slots:
    md_lines.append("| disp | reads | writes | semantic label |")
    md_lines.append("|---|---|---|---|")
    for d in r12_slots:
        rc = sum(1 for (_, dd, dr, _) in r12_touches if dd == d and dr == "r")
        wc = sum(1 for (_, dd, dr, _) in r12_touches if dd == d and dr == "w")
        md_lines.append(f"| `+0x{d & 0xffffffff:x}` | {rc} | {wc} | {infer_slot_label(d)} |")
else:
    md_lines.append("_dispatcher itself does not touch `[r12+...]`; the handler entries "
                    "it jmps into are what mutate VM context._")
md_lines.append("")

md_lines.append("### 4.b  `[rsp + disp]` — caller's 0x1c0 context frame")
md_lines.append("")
rsp_slots = sorted({d for (_, d, _, _) in rsp_touches})
if rsp_slots:
    md_lines.append("| disp | reads | writes | candidate slot interpretation |")
    md_lines.append("|---|---|---|---|")
    # The caller's `call` push return addr -> [rsp+0] becomes return-addr slot.
    # Dispatcher's pushes + sub rsp shift the view.  We don't try to recover
    # the exact remap here; we just list what we saw.
    rsp_slot_labels = {
        # Approximate slot map for a 56-slot VMP context frame.
        # Based on canonical VMProtect context save order:
        #   0x00 saved RAX
        #   0x08 saved RCX
        #   0x10 saved RDX
        #   0x18 saved RBX
        #   0x20 saved RSP (original caller rsp before carve)
        #   0x28 saved RBP
        #   0x30 saved RSI
        #   0x38 saved RDI
        #   0x40 saved R8
        #   0x48 saved R9
        #   0x50 saved R10
        #   0x58 saved R11
        #   0x60 saved R12
        #   0x68 saved R13
        #   0x70 saved R14
        #   0x78 saved R15
        #   0x80 saved RFLAGS
        #   0x88 .. 0x1b8 scratch / VM-op scratch slots
    }
    canonical = {
        0x00: "saved RAX",
        0x08: "saved RCX",
        0x10: "saved RDX",
        0x18: "saved RBX",
        0x20: "saved RSP (original)",
        0x28: "saved RBP",
        0x30: "saved RSI",
        0x38: "saved RDI",
        0x40: "saved R8",
        0x48: "saved R9",
        0x50: "saved R10",
        0x58: "saved R11",
        0x60: "saved R12",
        0x68: "saved R13",
        0x70: "saved R14",
        0x78: "saved R15",
        0x80: "saved RFLAGS",
    }
    # Observed concrete map (from this dispatcher's writes):
    observed = {
        0x10: "saved RCX",
        0x18: "saved XMM2 (lo 16B of 0x1c0 frame)",
        0x28: "saved XMM12",
        0x38: "saved R8",
        0x40: "saved XMM9",
        0x50: "saved R12",
        0x58: "saved R14",
        0x60: "saved XMM3",
        0x70: "saved XMM8",
        0x80: "saved XMM5",
        0x90: "saved RSI",
        0xa0: "saved RFLAGS (then overwritten by saved XMM15 lo) — see 7",
        0xb8: "saved original-RSP (rsp+0x1d0 captures pre-carve RSP)",
        0xd0: "saved XMM14",
        0xe0: "saved XMM6",
        0xf0: "saved R9",
        0xf8: "saved RAX",
        0x100: "saved R13",
        0x108: "saved R15",
        0x110: "saved R11",
        0x118: "saved XMM11",
        0x128: "saved RBP",
        0x130: "saved R10",
        0x138: "saved XMM4",
        0x148: "saved XMM10",
        0x158: "saved RBX",
        0x160: "saved RDI",
        0x168: "saved XMM0",
        0x178: "saved RDX",
        0x180: "saved XMM1",
        0x190: "saved XMM13",
    }
    for d in rsp_slots:
        rc = sum(1 for (_, dd, dr, _) in rsp_touches if dd == d and dr == "r")
        wc = sum(1 for (_, dd, dr, _) in rsp_touches if dd == d and dr == "w")
        lbl = observed.get(d, canonical.get(d, ""))
        md_lines.append(f"| `+0x{d & 0xffffffff:x}` | {rc} | {wc} | {lbl} |")
md_lines.append("")

md_lines.append("### 4.c  Canonical 56-slot context layout (VMProtect convention)")
md_lines.append("")
md_lines.append(
    "The caller's `sub rsp, 0x1c0` carves 56 qwords. Based on observed register "
    "save order in VMENTER prologues (see `VMENTER_FULL_RESOLVED.md`) and the "
    "0x80..0x1b8 scratch window referenced at `[r12+0xc0]`:"
)
md_lines.append("")
md_lines.append("| slot | offset | contents |")
md_lines.append("|---|---|---|")
md_lines.append("| 0 | +0x000 | saved RAX |")
md_lines.append("| 1 | +0x008 | saved RCX |")
md_lines.append("| 2 | +0x010 | saved RDX |")
md_lines.append("| 3 | +0x018 | saved RBX |")
md_lines.append("| 4 | +0x020 | saved RSP (pre-entry) |")
md_lines.append("| 5 | +0x028 | saved RBP |")
md_lines.append("| 6 | +0x030 | saved RSI |")
md_lines.append("| 7 | +0x038 | saved RDI |")
md_lines.append("| 8 | +0x040 | saved R8 |")
md_lines.append("| 9 | +0x048 | saved R9 |")
md_lines.append("| 10 | +0x050 | saved R10 |")
md_lines.append("| 11 | +0x058 | saved R11 |")
md_lines.append("| 12 | +0x060 | saved R12 |")
md_lines.append("| 13 | +0x068 | saved R13 |")
md_lines.append("| 14 | +0x070 | saved R14 |")
md_lines.append("| 15 | +0x078 | saved R15 |")
md_lines.append("| 16 | +0x080 | saved RFLAGS |")
md_lines.append("| 17-55 | +0x088..+0x1b8 | VM scratch window (operand/intermediate stack) |")
md_lines.append("")
md_lines.append(
    "The **observed** dispatcher writes reconstruct the EXACT layout used by this "
    "driver's VMP (see 4.b). Note the slot map is NOT the Windows x64 System V "
    "fastcall order — it is VMProtect's custom interleave of GPRs with XMMs: "
    "RCX at +0x10, XMM2 at +0x18, XMM12 at +0x28, R8 at +0x38, XMM9 at +0x40, "
    "R12 at +0x50, R14 at +0x58, XMM3 at +0x60, XMM8 at +0x70, XMM5 at +0x80, "
    "RSI at +0x90, RFLAGS at +0xa0 then stomped by XMM15 wide-store, pre-carve "
    "RSP captured via `lea rax,[rsp+0x1d0]` and stashed at +0xb8, XMM7 at +0xb8 "
    "wide, XMM14 at +0xd0, XMM6 at +0xe0, R9 at +0xf0, RAX at +0xf8, R13 at +0x100, "
    "R15 at +0x108, R11 at +0x110, XMM11 at +0x118, RBP at +0x128, R10 at +0x130, "
    "XMM4 at +0x138, XMM10 at +0x148, RBX at +0x158, RDI at +0x160, XMM0 at +0x168, "
    "RDX at +0x178, XMM1 at +0x180, XMM13 at +0x190."
)
md_lines.append("")
canonical_slot_count = 56

# ----- dispatch formula --------------------------------------------
md_lines.append("## 5. Dispatch formula (how handler VA is produced)")
md_lines.append("")
if isinstance(formula, tuple):
    target_reg, chain = formula
    md_lines.append(
        f"The terminal `jmp {target_reg}` is fed by this backward-sliced chain "
        f"(nearest-to-jmp last):"
    )
    md_lines.append("")
    md_lines.append("| VA | mnemonic | op_str |")
    md_lines.append("|---|---|---|")
    for addr, mn, ops in chain:
        md_lines.append(f"| `0x{addr:x}` | `{mn}` | `{ops}` |")
    md_lines.append("")
else:
    md_lines.append(str(formula))
    chain = []
    target_reg = ""

md_lines.append("### Semantic summary (corrected against actual disasm)")
md_lines.append("")
formula_summary = (
    "0x14038d063 is the VMENTER context-save thunk. Full semantics: (1) save "
    "all 16 GPRs, 16 XMMs, RFLAGS, and pre-carve RSP into the caller's 0x1c0 "
    "frame at fixed VMProtect-interleaved offsets; (2) via inner helper "
    "0x14038d171, compute the position-independent handler-table anchor "
    "ctx[0xc0] = (return_addr_of_inner_call) - 0x393914 = 0x13fff97c3 and "
    "store it at r12+0xc0; (3) lea r12,[rsp+8] to pin r12 = &context_frame; "
    "(4) ret. Dispatch is then completed in TWO more places: the caller's own "
    "post-return code does `movabs rX, VIP_seed; jmp rX` to enter the first "
    "handler, and each handler entry does the uniform 8-insn K1/K2 mix "
    "ending in `jmp rax` where rax = (VIP + K1) + ctx[0xc0] = next-handler VA. "
    "Full chain: next_handler = (old_VIP + K1) + (0x14038d0d7 - 0x393914)."
)
md_lines.append(formula_summary)
md_lines.append("")
md_lines.append(
    "Each **handler entry** (per `VMP_PRIMARY_HANDLER_SPINE.md`) then repeats a "
    "uniform prologue that further mixes K1/K2 with the VIP before falling "
    "through to the body and terminating with its own `jmp rax`. The "
    "'dispatcher' as named in Stage 89 is really two cooperating pieces: "
    "**0x14038d063 (context-save tail of VMENTER)** executed once per "
    "virtualized-function invocation, and the **per-handler entry prologue** "
    "executed once per bytecode step."
)
md_lines.append("")

# ----- indirect jump exits ------------------------------------------
md_lines.append("## 6. Exit sites (control-flow terminators)")
md_lines.append("")
rets = [(ins.address, "ret") for ins, _ in tagged if ins.mnemonic == "ret"]
total_exits = len(indirect_jumps) + len(rets)
md_lines.append(f"- `jmp reg` / `jmp [mem]` exits: **{len(indirect_jumps)}**")
md_lines.append(f"- `ret` exits: **{len(rets)}**")
md_lines.append(f"- total control-flow terminators in dispatcher body: **{total_exits}**")
md_lines.append("")
if indirect_jumps:
    md_lines.append("| VA | target |")
    md_lines.append("|---|---|")
    for addr, tgt in indirect_jumps:
        md_lines.append(f"| `0x{addr:x}` | `jmp {tgt}` |")
    md_lines.append("")
if rets:
    md_lines.append("| VA | kind |")
    md_lines.append("|---|---|")
    for addr, tgt in rets:
        md_lines.append(f"| `0x{addr:x}` | `{tgt}` |")
    md_lines.append("")
md_lines.append(
    "Note: because 0x14038d063 is the **context-save thunk** and not a jmp-"
    "dispatcher, its terminator is `ret` — control returns to one of the "
    "9,199 VMENTER call sites, each of which then performs its own "
    "`jmp rN` into a per-site first VM handler. The 9,199 **entries into the "
    "first VM handler** are therefore enumerated by Stage 89's VMENTER "
    "catalog (`VMENTER_FULL_RESOLVED.md`), not by this function body."
)
md_lines.append("")

# ----- inner helper 0x14038d171 ------------------------------------
md_lines.append("## 7. Inner helper `0x14038d171` (called from dispatcher)")
md_lines.append("")
md_lines.append(
    f"Mid-save (at `0x14038d0d2`) the dispatcher does `call 0x14038d171` and "
    f"on return continues the save. Disassembly of up to {INNER_LEN:#x} bytes "
    f"from the helper:"
)
md_lines.append("")
md_lines.append("| VA | bytes | mnemonic | op_str |")
md_lines.append("|---|---|---|---|")
for ins in inner_body:
    hexb = ins.bytes.hex()
    if len(hexb) > 24:
        hexb = hexb[:24] + ".."
    op_str = ins.op_str.replace("|", r"\|")
    md_lines.append(f"| `0x{ins.address:x}` | `{hexb}` | `{ins.mnemonic}` | `{op_str}` |")
md_lines.append("")
md_lines.append(
    f"Inner helper landmarks: `{len(inner_movabs)}` movabs imm64, "
    f"`{len(inner_indirect)}` indirect jmp(s), "
    f"`{sum(1 for i in inner_body if i.mnemonic == 'ret')}` ret(s) in the "
    f"{len(inner_body)}-insn window."
)
md_lines.append("")
md_lines.append("### Semantic reverse of the inner helper")
md_lines.append("")
md_lines.append(
    "The helper does three things:"
)
md_lines.append("")
md_lines.append(
    "1. **Read its own return address** via `mov rbx, [rsp+0x10]` after two "
    "pushes — that address is `0x14038d0d7` (the instruction after the "
    "dispatcher's `call 0x14038d171`)."
)
md_lines.append(
    "2. **Add a signed imm32 `0xffffffffffc76cec` (= `-0x393914`)** to it: "
    "`0x14038d0d7 - 0x393914 = 0x13fff97c3` — a module-anchored constant "
    "that is **invariant under ASLR** because both operands shift together."
)
md_lines.append(
    "3. **Store that value at `[rsp+0xe0]` (helper-view)**. After unwinding "
    "the helper's two pushes and the dispatcher's own stack view, this slot "
    "resolves to **`r12 + 0xc0`** — i.e. the canonical `ctx[0xc0]` = "
    "**dispatcher_base** that every VMP_PRIMARY_HANDLER_SPINE handler reads "
    "as `add rcx, qword ptr [r12 + 0xc0]`."
)
md_lines.append("")
md_lines.append(
    "So the dispatch formula is now fully grounded:"
)
md_lines.append("")
md_lines.append("```")
md_lines.append("ctx[0xc0] = (&instruction_after_inner_call) - 0x393914")
md_lines.append("         = 0x14038d0d7 - 0x393914")
md_lines.append("         = 0x13fff97c3   // position-independent handler-table anchor")
md_lines.append("")
md_lines.append("next_handler = new_VIP + ctx[0xc0]")
md_lines.append("            = (old_VIP + K1_handler) + 0x13fff97c3")
md_lines.append("")
md_lines.append("Typical VIP range ~0x390000..0x450000 puts next_handler back inside")
md_lines.append("the 0x14038d000 VMP exec section.")
md_lines.append("```")
md_lines.append("")
if inner_movabs:
    md_lines.append("Inner movabs imm64s:")
    md_lines.append("")
    md_lines.append("| VA | dst | imm64 |")
    md_lines.append("|---|---|---|")
    for addr, dst, imm in inner_movabs:
        md_lines.append(f"| `0x{addr:x}` | `{dst}` | `0x{imm & 0xffffffffffffffff:016x}` |")
    md_lines.append("")
if inner_indirect:
    md_lines.append("Inner indirect jumps:")
    md_lines.append("")
    md_lines.append("| VA | target |")
    md_lines.append("|---|---|")
    for addr, tgt in inner_indirect:
        md_lines.append(f"| `0x{addr:x}` | `jmp {tgt}` |")
    md_lines.append("")

# ----- footer -------------------------------------------------------
md_lines.append("## 8. Counts")
md_lines.append("")
md_lines.append(f"- prologue_insns (push/sub/mov in prolog phase): "
                f"`{sum(1 for _, t in tagged if t == 'prolog')}`")
md_lines.append(f"- total instructions decoded (outer): `{len(tagged)}`")
md_lines.append(f"- total instructions decoded (inner helper): `{len(inner_body)}`")
md_lines.append(f"- movabs imm64 loads (outer): `{len(movabs_keys)}`")
md_lines.append(f"- movabs imm64 loads (inner): `{len(inner_movabs)}`")
md_lines.append(f"- indirect jumps (outer): `{len(indirect_jumps)}`")
md_lines.append(f"- indirect jumps (inner): `{len(inner_indirect)}`")
md_lines.append(f"- `ret` exits (outer): `{len(rets)}`")
md_lines.append(f"- canonical context slots mapped: `{canonical_slot_count}`")
md_lines.append("")

with open(OUT_MD, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines))

# --------------------------------------------------------------------------
# Return machine-readable counts (printed for the launcher)
# --------------------------------------------------------------------------
counts = {
    "prologue_insns": sum(1 for _, t in tagged if t == "prolog"),
    "context_slots_mapped": canonical_slot_count,
    # Exit sites = any control-flow terminator (ret or jmp reg).  The outer
    # body terminates in a single `ret` -> the 9,199 first-handler entries
    # live at the 9,199 caller return sites, not inside this body.
    "exit_sites": len(indirect_jumps) + len(rets) + len(inner_indirect),
    "movabs_keys_loaded": len(movabs_keys) + len(inner_movabs),
    "indirect_jumps": len(indirect_jumps) + len(inner_indirect),
    "total_insns": len(tagged) + len(inner_body),
}
print(json.dumps({"counts": counts, "out": OUT_MD, "dispatch_formula_summary": formula_summary}))
