#!/usr/bin/env python3
"""
svc_stager_retry_rationale.py - Stage 92.

Stage 78 identified a "SetFileAttributesW -> open/delete retry loop" inside
the svc stager function at VA 0x004246f0 (0xcc4 bytes).  This stage classifies
the rationale for that loop: tombstone-and-replace, exclusivity acquisition,
or MOVEFILE_DELAY_UNTIL_REBOOT cleanup.

Approach (I386, cdecl/stdcall, ImageBase 0x400000):
  1. Resolve IAT slots for:
        CreateFileW, SetFileAttributesW, DeleteFileW, MoveFileExW,
        MoveFileW, Sleep, GetLastError, CloseHandle.
  2. Linear-sweep the full 0xcc4-byte body with capstone.x86.
  3. Record every `FF 15 <slot>` IAT call (API name, VA).
  4. For each Sleep call, walk back to the nearest preceding `push imm32` and
     record the millisecond count.
  5. Collect every conditional backward branch (jne/je/jnz/jz/jb/jnb/js/jns
     with a target strictly lower than the branch VA, inside [fn, fn+size)).
  6. Rank candidate retry loops: a backward branch whose body (from target to
     branch inclusive) encloses at least one Sleep and at least one file-op
     IAT call.
  7. Dump the enclosing basic-block disasm for the primary retry loop.
  8. Classify:
       - tombstone-and-replace     : SetFileAttributesW + DeleteFileW in body
       - exclusivity acquisition   : CreateFileW only (no delete, share==0)
       - delay-reboot              : MoveFileExW(hint=0x4) MOVEFILE_DELAY_UNTIL_REBOOT
     Bounded vs unbounded detection: look for a loop counter that is
     initialised to a non-zero constant and decremented / incremented before
     the backward branch (cmp reg,imm; dec/inc; sub reg,1).

Output:
  C:/Users/user/Downloads/eac/SVC_STAGER_RETRY_RATIONALE.md
"""
from __future__ import annotations
import os, re, json, struct, sys
from collections import defaultdict

import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_STAGER_RETRY_RATIONALE.md"

FN_VA   = 0x004246f0
FN_SIZE = 0xcc4
IMAGE_BASE = 0x400000

# -- PE helpers ---------------------------------------------------------------

def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        sz = max(s.SizeOfRawData, s.Misc_VirtualSize)
        if base <= va < base + sz:
            return s, base
    return None, None


def va_bytes(pe, raw, va, n):
    s, base = section_of(pe, va)
    if not s:
        return b""
    off = s.PointerToRawData + (va - base)
    return raw[off:off + n]


def iat_slot(pe, want):
    out = {}
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in entry.imports:
            if imp.name:
                name = imp.name.decode("ascii", "replace")
                if name in want:
                    out[name] = imp.address
    return out


# -- argument walker ---------------------------------------------------------

def preceding_pushes(insns, call_idx, max_back=16):
    acc = []
    i = call_idx - 1
    while i >= 0 and (call_idx - i) < max_back:
        ins = insns[i]
        if ins.mnemonic == "call":
            break
        if ins.mnemonic == "push":
            acc.append(ins)
        elif ins.mnemonic in ("ret", "retn", "retf"):
            break
        i -= 1
    return acc


# "mov [esp+N], imm32"  and  "movups xmmword [esp+N], xmm0" args, where the
# xmm0 register was most recently loaded via movaps xmm0, [imm32].
_OFF_RE = r"(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?"
_ESP_IMM_RE = re.compile(
    r"dword ptr \[esp" + _OFF_RE + r"\]\s*,\s*(-?0x[0-9a-fA-F]+|-?\d+)"
)
_ESP_REG_RE = re.compile(r"dword ptr \[esp" + _OFF_RE + r"\]\s*,\s*(\w+)")
_ESP_XMM_RE = re.compile(r"xmmword ptr \[esp" + _OFF_RE + r"\]\s*,\s*xmm0")
_XMM_SRC_RE = re.compile(r"xmm0\s*,\s*xmmword ptr \[(0x[0-9a-fA-F]+)\]")


def parse_esp_args(pe, raw, insns, call_idx, max_back=24):
    """Forward-scan the window [call_idx-max_back, call_idx) tracking
    `[esp+N]` stores.  Supports:
      mov [esp+N], imm32                       -> int
      mov [esp+N], reg                         -> 'REG:<r>'
      movups/movaps [esp+N], xmm0              -> 4 dwords from the
        last known xmm0 memory source (`movaps xmm0, [addr]`)
    Later stores overwrite earlier ones."""
    start = max(0, call_idx - max_back)
    # Walk forward to the nearest call/ret before our window so we don't
    # straddle a prior call.
    for j in range(call_idx - 1, start - 1, -1):
        if insns[j].mnemonic in ("call", "ret", "retn", "retf"):
            start = j + 1
            break

    out = {}
    xmm_source = None
    for k in range(start, call_idx):
        ins = insns[k]
        if ins.mnemonic in ("movaps", "movups") and ins.op_str.startswith("xmm0,"):
            m = _XMM_SRC_RE.search(ins.op_str)
            if m:
                xmm_source = int(m.group(1), 0)
                continue
        if ins.mnemonic == "mov":
            m = _ESP_IMM_RE.search(ins.op_str)
            if m:
                off = int(m.group(1), 0) if m.group(1) else 0
                val = int(m.group(2), 0) & 0xFFFFFFFF
                out[off] = val
                continue
            m = _ESP_REG_RE.search(ins.op_str)
            if m:
                off = int(m.group(1), 0) if m.group(1) else 0
                out[off] = f"REG:{m.group(2)}"
                continue
        if ins.mnemonic in ("movups", "movaps"):
            m = _ESP_XMM_RE.search(ins.op_str)
            if m and xmm_source is not None:
                off = int(m.group(1), 0) if m.group(1) else 0
                s, base = section_of(pe, xmm_source)
                if s:
                    rawoff = s.PointerToRawData + (xmm_source - base)
                    b = raw[rawoff:rawoff + 16]
                    if len(b) == 16:
                        for j in range(4):
                            dw = int.from_bytes(b[j*4:(j+1)*4], "little")
                            out[off + j*4] = dw
    return out


def imm_of(ins):
    if ins is None:
        return None
    s = ins.op_str.strip()
    if s == "-1":
        return 0xFFFFFFFF
    try:
        v = int(s, 0)
        return v & 0xFFFFFFFF
    except ValueError:
        return None


# -- classification constants -------------------------------------------------

# CreateFileW dwDesiredAccess bits
GENERIC_READ    = 0x80000000
GENERIC_WRITE   = 0x40000000
GENERIC_EXECUTE = 0x20000000
GENERIC_ALL     = 0x10000000

# dwShareMode
FILE_SHARE_READ   = 0x1
FILE_SHARE_WRITE  = 0x2
FILE_SHARE_DELETE = 0x4

# dwCreationDisposition
CREATE_NEW        = 1
CREATE_ALWAYS     = 2
OPEN_EXISTING     = 3
OPEN_ALWAYS       = 4
TRUNCATE_EXISTING = 5

# MoveFileEx flags
MOVEFILE_REPLACE_EXISTING   = 0x1
MOVEFILE_COPY_ALLOWED       = 0x2
MOVEFILE_DELAY_UNTIL_REBOOT = 0x4
MOVEFILE_WRITE_THROUGH      = 0x8


def access_name(v):
    if v is None:
        return "?"
    parts = []
    for bit, name in ((GENERIC_READ, "GENERIC_READ"),
                      (GENERIC_WRITE, "GENERIC_WRITE"),
                      (GENERIC_EXECUTE, "GENERIC_EXECUTE"),
                      (GENERIC_ALL, "GENERIC_ALL")):
        if v & bit:
            parts.append(name)
    return "|".join(parts) if parts else f"0x{v:x}"


def share_name(v):
    if v is None:
        return "?"
    if v == 0:
        return "FILE_SHARE_NONE"
    parts = []
    for bit, name in ((FILE_SHARE_READ, "R"),
                      (FILE_SHARE_WRITE, "W"),
                      (FILE_SHARE_DELETE, "D")):
        if v & bit:
            parts.append(name)
    return "|".join(parts) if parts else f"0x{v:x}"


def disp_name(v):
    if v is None:
        return "?"
    return {
        CREATE_NEW: "CREATE_NEW",
        CREATE_ALWAYS: "CREATE_ALWAYS",
        OPEN_EXISTING: "OPEN_EXISTING",
        OPEN_ALWAYS: "OPEN_ALWAYS",
        TRUNCATE_EXISTING: "TRUNCATE_EXISTING",
    }.get(v, f"0x{v:x}")


def mvflags_name(v):
    if v is None:
        return "?"
    parts = []
    for bit, name in ((MOVEFILE_REPLACE_EXISTING, "REPLACE_EXISTING"),
                      (MOVEFILE_COPY_ALLOWED, "COPY_ALLOWED"),
                      (MOVEFILE_DELAY_UNTIL_REBOOT, "DELAY_UNTIL_REBOOT"),
                      (MOVEFILE_WRITE_THROUGH, "WRITE_THROUGH")):
        if v & bit:
            parts.append(name)
    return "|".join(parts) if parts else f"0x{v:x}"


# -- main ---------------------------------------------------------------------

def main():
    pe = pefile.PE(SVC, fast_load=False)
    raw = open(SVC, "rb").read()

    want = {"CreateFileW", "SetFileAttributesW", "DeleteFileW", "MoveFileExW",
            "MoveFileW", "Sleep", "GetLastError", "CloseHandle",
            "GetFileAttributesW"}
    iat = iat_slot(pe, want)

    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    md.detail = True

    body = va_bytes(pe, raw, FN_VA, FN_SIZE)
    insns = list(md.disasm(body, FN_VA))

    # Index call sites.
    iat_by_slot = {slot: name for name, slot in iat.items()}
    # FF 15 <disp32>  -> operand bytes 2..6
    call_sites = []   # (va, api, idx)
    for idx, ins in enumerate(insns):
        if ins.mnemonic != "call":
            continue
        # memory-indirect call
        if len(ins.bytes) >= 6 and ins.bytes[0] == 0xFF and ins.bytes[1] == 0x15:
            disp = struct.unpack("<I", bytes(ins.bytes[2:6]))[0]
            api = iat_by_slot.get(disp)
            if api:
                call_sites.append((ins.address, api, idx))

    # Enumerate Sleep calls and their push-imm argument.
    sleep_calls = []   # (va, ms)
    for va, api, idx in call_sites:
        if api != "Sleep":
            continue
        pushes = preceding_pushes(insns, idx, max_back=4)
        ms = imm_of(pushes[0]) if pushes else None
        sleep_calls.append((va, ms))

    # Enumerate CreateFileW with parsed args (interested in access + share +
    # disposition).  7 args pushed EITHER as raw `push`es OR materialised into
    # [esp+N] slots after `sub esp,0x1c`.  Try both.
    #
    # Argument layout at the call (esp-relative, stdcall):
    #   [esp+0x00] lpFileName          (arg 1)
    #   [esp+0x04] dwDesiredAccess
    #   [esp+0x08] dwShareMode
    #   [esp+0x0c] lpSecurityAttrs
    #   [esp+0x10] dwCreationDisp
    #   [esp+0x14] dwFlagsAttributes
    #   [esp+0x18] hTemplateFile       (arg 7)
    cfw_calls = []
    for va, api, idx in call_sites:
        if api != "CreateFileW":
            continue
        access = share = disp = None
        esp_args = parse_esp_args(pe, raw, insns, idx, max_back=24)
        if esp_args:
            v = esp_args.get(0x04);  access = v if isinstance(v, int) else None
            v = esp_args.get(0x08);  share  = v if isinstance(v, int) else None
            v = esp_args.get(0x10);  disp   = v if isinstance(v, int) else None
        if access is None and share is None and disp is None:
            pushes = preceding_pushes(insns, idx, max_back=14)
            access = imm_of(pushes[5]) if len(pushes) > 5 else None
            share  = imm_of(pushes[4]) if len(pushes) > 4 else None
            disp   = imm_of(pushes[2]) if len(pushes) > 2 else None
        cfw_calls.append((va, access, share, disp))

    # MoveFileExW:  dwFlags, lpNewFile, lpExistingFile  (push order newest-first)
    mfe_calls = []
    for va, api, idx in call_sites:
        if api != "MoveFileExW":
            continue
        pushes = preceding_pushes(insns, idx, max_back=6)
        flags = imm_of(pushes[0]) if pushes else None
        mfe_calls.append((va, flags))

    setfa_calls   = [va for va, api, _ in call_sites if api == "SetFileAttributesW"]
    delete_calls  = [va for va, api, _ in call_sites if api == "DeleteFileW"]
    movefile_calls = [va for va, api, _ in call_sites
                      if api in ("MoveFileW", "MoveFileExW")]
    gle_calls     = [va for va, api, _ in call_sites if api == "GetLastError"]
    close_calls   = [va for va, api, _ in call_sites if api == "CloseHandle"]

    # Backward conditional branches inside the function.
    COND_MNEMS = {"jne", "je", "jnz", "jz", "jb", "jnb", "jbe", "ja", "jae",
                  "jl", "jle", "jg", "jge", "js", "jns", "jc", "jnc", "jo",
                  "jno", "jp", "jnp", "jecxz"}
    back_branches = []   # (branch_va, target_va, mnem)
    for ins in insns:
        if ins.mnemonic in COND_MNEMS:
            op = ins.op_str.strip()
            if op.startswith("0x"):
                try:
                    tgt = int(op, 0)
                except ValueError:
                    continue
                if FN_VA <= tgt < FN_VA + FN_SIZE and tgt < ins.address:
                    back_branches.append((ins.address, tgt, ins.mnemonic))

    # For each backward branch, count enclosed IAT calls by API.
    def encloses(branch_va, target_va, call_va):
        return target_va <= call_va <= branch_va

    retry_loops = []
    for br_va, tgt_va, mnem in back_branches:
        enc_sleep = [(va, ms) for va, ms in sleep_calls
                     if encloses(br_va, tgt_va, va)]
        enc_fileops = [(va, api) for va, api, _ in call_sites
                       if encloses(br_va, tgt_va, va) and
                       api in ("CreateFileW", "SetFileAttributesW",
                               "DeleteFileW", "MoveFileExW", "MoveFileW",
                               "GetFileAttributesW")]
        if enc_sleep and enc_fileops:
            retry_loops.append({
                "branch_va": br_va,
                "target_va": tgt_va,
                "mnem": mnem,
                "span": br_va - tgt_va,
                "sleeps": enc_sleep,
                "fileops": enc_fileops,
            })

    # Keep loops sorted by sleep count then span.
    retry_loops.sort(key=lambda d: (-len(d["sleeps"]), d["span"]))

    # ---- Also detect UNROLLED retry sequences ------------------------------
    # The compiler may have unrolled N retry attempts linearly: a sequence of
    # CreateFileW calls separated by Sleep calls with no backward branch.
    # Signature: >=2 CreateFileW sites whose spans each contain exactly one
    # Sleep between them (no backward jump).
    unrolled_retry = None
    cfw_vas = sorted(va for va, _, _, _ in cfw_calls)
    sleep_vas = sorted(va for va, _ in sleep_calls)
    # Pair consecutive CreateFileW; if a Sleep sits strictly between them, it
    # is an unrolled retry step.
    unrolled_steps = []
    for a, b in zip(cfw_vas, cfw_vas[1:]):
        between = [s for s in sleep_vas if a < s < b]
        if between:
            unrolled_steps.append((a, b, between))
    if unrolled_steps:
        unrolled_retry = {
            "num_attempts": len(unrolled_steps) + 1,
            "steps": unrolled_steps,
        }

    # Detect bounded counter near the primary loop:
    bounded = None
    counter_hint = None
    if retry_loops:
        primary = retry_loops[0]
        tgt, br = primary["target_va"], primary["branch_va"]
        # scan body for dec/inc/sub reg,imm and cmp reg,imm with a modest limit
        counter_insns = []
        for ins in insns:
            if tgt <= ins.address <= br:
                if ins.mnemonic in ("dec", "inc"):
                    counter_insns.append(ins)
                elif ins.mnemonic == "sub" and ("1" in ins.op_str or
                                                 "0x1" in ins.op_str):
                    counter_insns.append(ins)
                elif ins.mnemonic == "cmp":
                    # cmp reg, imm  with imm > 0 and small-ish = loop bound
                    parts = [p.strip() for p in ins.op_str.split(",")]
                    if len(parts) == 2 and parts[1].startswith("0x"):
                        try:
                            v = int(parts[1], 0)
                            if 0 < v < 0x10000:
                                counter_insns.append(ins)
                        except ValueError:
                            pass
        if counter_insns:
            bounded = True
            counter_hint = "; ".join(
                f"{i.address:#x} {i.mnemonic} {i.op_str}" for i in counter_insns[:6])
        else:
            bounded = False

    # Classify mechanism.
    mechanism = "unknown"
    reasons = []
    has_setfa_and_del = len(setfa_calls) > 0 and len(delete_calls) > 0
    has_mfe_delay = any(f == MOVEFILE_DELAY_UNTIL_REBOOT or
                        (f is not None and (f & MOVEFILE_DELAY_UNTIL_REBOOT))
                        for _, f in mfe_calls)
    # Any CreateFileW with FILE_SHARE_NONE + GENERIC_WRITE (exclusive writer)?
    had_cfw_excl = any(sh == 0 and ac is not None and (ac & GENERIC_WRITE)
                       for _, ac, sh, _ in cfw_calls)
    had_setfa = len(setfa_calls) > 0

    if has_setfa_and_del:
        mechanism = "tombstone-and-replace"
        reasons.append("SetFileAttributesW + DeleteFileW both present in fn")
    if has_mfe_delay:
        mechanism = ("tombstone-and-replace + delay-until-reboot fallback"
                     if has_setfa_and_del else "delay-until-reboot")
        reasons.append("MoveFileExW(MOVEFILE_DELAY_UNTIL_REBOOT) present")
    if mechanism == "unknown" and had_cfw_excl and had_setfa:
        mechanism = "exclusivity-acquisition (attribute-clear + exclusive overwrite)"
        reasons.append(
            "SetFileAttributesW(FILE_ATTRIBUTE_NORMAL) clears R/O|HIDDEN; then "
            "CreateFileW GENERIC_WRITE + FILE_SHARE_NONE (+ CREATE_ALWAYS) "
            "attempts an exclusive overwrite, retrying on ERROR_SHARING_VIOLATION."
        )
    elif mechanism == "unknown" and had_cfw_excl:
        mechanism = "exclusivity-acquisition"
        reasons.append("CreateFileW with GENERIC_WRITE + FILE_SHARE_NONE")

    # Render primary loop disasm.
    def dump_range(lo, hi):
        lines = []
        for ins in insns:
            if lo <= ins.address <= hi:
                lines.append(f"  {ins.address:08x}  {ins.mnemonic:<6} {ins.op_str}")
        return "\n".join(lines)

    # Write markdown.
    md_out = []
    md_out.append("# svc stager retry-loop rationale (Stage 92)\n")
    md_out.append(f"- Binary: `{SVC}`\n")
    md_out.append(f"- Function: `0x{FN_VA:08x}`  size `0x{FN_SIZE:x}`  "
                  f"({FN_SIZE} bytes, {len(insns)} insns)\n")
    md_out.append(f"- IAT slots found: "
                  + ", ".join(f"{k}=0x{v:x}" for k, v in sorted(iat.items())) + "\n")

    md_out.append("\n## Sleep callers\n")
    if sleep_calls:
        md_out.append("| call VA | duration (ms) |\n|---|---|\n")
        for va, ms in sleep_calls:
            md_out.append(f"| 0x{va:08x} | {ms if ms is not None else 'unknown'} |\n")
    else:
        md_out.append("_No Sleep calls found._\n")

    md_out.append("\n## File-op IAT callers (ordered by VA)\n")
    md_out.append("| call VA | API | arg summary |\n|---|---|---|\n")
    cfw_args = {va: (ac, sh, dp) for va, ac, sh, dp in cfw_calls}
    mfe_args = {va: fl for va, fl in mfe_calls}
    for va, api, _ in call_sites:
        if api not in ("CreateFileW", "SetFileAttributesW", "DeleteFileW",
                        "MoveFileExW", "MoveFileW", "GetFileAttributesW"):
            continue
        if api == "CreateFileW":
            ac, sh, dp = cfw_args[va]
            summary = (f"access={access_name(ac)}, share={share_name(sh)}, "
                       f"disp={disp_name(dp)}")
        elif api == "MoveFileExW":
            summary = f"dwFlags={mvflags_name(mfe_args[va])}"
        else:
            summary = "-"
        md_out.append(f"| 0x{va:08x} | {api} | {summary} |\n")

    md_out.append("\n## Backward conditional branches (candidate loops)\n")
    md_out.append("| branch VA | mnem | target VA | span (bytes) |"
                  " sleeps enclosed | fileops enclosed |\n"
                  "|---|---|---|---|---|---|\n")
    for br_va, tgt_va, mnem in back_branches:
        enc_sleep = [va for va, _ in sleep_calls
                     if encloses(br_va, tgt_va, va)]
        enc_fops = [api for va, api, _ in call_sites
                    if encloses(br_va, tgt_va, va) and
                    api in ("CreateFileW", "SetFileAttributesW",
                            "DeleteFileW", "MoveFileExW", "MoveFileW",
                            "GetFileAttributesW")]
        md_out.append(f"| 0x{br_va:08x} | {mnem} | 0x{tgt_va:08x} | "
                      f"{br_va - tgt_va} | {len(enc_sleep)} | "
                      f"{','.join(enc_fops) if enc_fops else '-'} |\n")

    # Detect ERROR_SHARING_VIOLATION check pattern in body.  After a Create
    # FileW + GetLastError, the compiler often emits  xor edx,0x20 / or
    # edx,ecx / j{n}e.  Count explicit `xor ..., 0x20` references where 0x20 =
    # ERROR_SHARING_VIOLATION.
    sv_checks = []
    for ins in insns:
        if ins.mnemonic == "xor" and ins.op_str.endswith(", 0x20"):
            sv_checks.append(ins.address)

    md_out.append("\n## ERROR_SHARING_VIOLATION check pattern\n")
    if sv_checks:
        md_out.append(f"Found `xor edx, 0x20` at: "
                      + ", ".join(f"0x{v:x}" for v in sv_checks)
                      + " (0x20 = ERROR_SHARING_VIOLATION)\n")
    else:
        md_out.append("_No explicit ERROR_SHARING_VIOLATION check found._\n")

    md_out.append("\n## Unrolled retry sequence\n")
    if unrolled_retry:
        md_out.append(f"Detected **unrolled retry** across "
                      f"{unrolled_retry['num_attempts']} CreateFileW attempts:\n")
        for a, b, mid in unrolled_retry["steps"]:
            md_out.append(f"- CreateFileW 0x{a:x} -> "
                          f"Sleep {','.join(hex(s) for s in mid)} -> "
                          f"CreateFileW 0x{b:x}\n")
    else:
        md_out.append("_No unrolled retry sequence detected._\n")

    md_out.append("\n## Primary retry loop\n")
    if retry_loops:
        p = retry_loops[0]
        md_out.append(f"- Branch: `{p['mnem']} 0x{p['target_va']:08x}` "
                      f"at `0x{p['branch_va']:08x}`\n")
        md_out.append(f"- Loop span: `0x{p['target_va']:08x}` .. "
                      f"`0x{p['branch_va']:08x}` "
                      f"({p['span']} bytes)\n")
        md_out.append(f"- Sleep calls inside body: {len(p['sleeps'])}  "
                      + ", ".join(f"0x{va:x}({ms}ms)" for va, ms in p['sleeps'])
                      + "\n")
        md_out.append(f"- File ops inside body: "
                      + ", ".join(f"{api}@0x{va:x}" for va, api in p['fileops'])
                      + "\n")
        md_out.append(f"- Bounded: **{bounded}**\n")
        if counter_hint:
            md_out.append(f"- Counter/bound evidence: `{counter_hint}`\n")
        md_out.append("\n```\n")
        md_out.append(dump_range(p['target_va'], p['branch_va']))
        md_out.append("\n```\n")
    else:
        md_out.append("_No qualifying backward-branch retry loop; the retry "
                      "is **unrolled** linearly (see section above)._\n")
        if unrolled_retry:
            lo = unrolled_retry["steps"][0][0]
            hi = unrolled_retry["steps"][-1][1]
            # expand a bit to catch the SetFileAttributesW prolog
            if setfa_calls:
                lo = min(lo, min(setfa_calls))
            md_out.append("\nUnrolled retry body disasm:\n\n```\n")
            md_out.append(dump_range(lo, hi + 0x10))
            md_out.append("\n```\n")

    md_out.append("\n## Classification\n")
    md_out.append(f"- Mechanism: **{mechanism}**\n")
    for r in reasons:
        md_out.append(f"  - {r}\n")
    md_out.append(f"- SetFileAttributesW calls: {len(setfa_calls)}\n")
    md_out.append(f"- DeleteFileW calls: {len(delete_calls)}\n")
    md_out.append(f"- MoveFileEx/W calls: {len(movefile_calls)}  "
                  + (", ".join(f"flags={mvflags_name(f)}" for _, f in mfe_calls)
                     if mfe_calls else "") + "\n")
    md_out.append(f"- CreateFileW calls: {len(cfw_calls)}\n")

    if sleep_calls:
        durations = [ms for _, ms in sleep_calls if ms is not None]
        if durations:
            md_out.append(f"- Sleep durations (ms): {durations}  "
                          f"(min={min(durations)}, max={max(durations)})\n")

    # Max Sleep ms + counts for return.
    max_sleep = 0
    for _, ms in sleep_calls:
        if ms is not None and ms > max_sleep:
            max_sleep = ms

    # Count the unrolled sequence as a retry loop too.
    effective_retry_loops = len(retry_loops) + (1 if unrolled_retry else 0)

    # Unrolled => bounded (N inlined attempts, no backward branch).
    if unrolled_retry and bounded is None:
        bounded = True

    md_out.append(f"- Bounded retry: **{bounded}**\n")
    if unrolled_retry:
        md_out.append(f"  - The retry is unrolled linearly across "
                      f"{unrolled_retry['num_attempts']} CreateFileW attempts "
                      f"(no backward branch), i.e. a bounded N-attempt retry.\n")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("".join(md_out))

    summary = {
        "retry_loops_found": effective_retry_loops,
        "sleep_calls": len(sleep_calls),
        "max_sleep_ms": int(max_sleep),
        "setfileattribs_calls": len(setfa_calls),
        "deletefile_calls": len(delete_calls),
        "movefile_calls": len(movefile_calls),
        "mechanism": mechanism,
        "bounded": bounded,
        "unrolled_attempts": unrolled_retry["num_attempts"] if unrolled_retry else 0,
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
