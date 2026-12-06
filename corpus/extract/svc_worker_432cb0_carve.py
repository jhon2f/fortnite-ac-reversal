#!/usr/bin/env python3
r"""
svc_worker_432cb0_carve.py — Stage 101.

Context
-------
Stage 97 identified fn 0x432cb0 in EasyAntiCheat_EOS.exe (svc.exe) as a WORKER
thread fn — it is the `lpStartAddress` argument to a `CreateThread` call at
0x0043251c (the CreateThread itself sits inside caller fn 0x00432194).

Stage 28 (`svc_pipe_readers_deep.py`) confirmed the 6 ReadFile callers:

    0x004329c0, 0x00480940, 0x00496341,
    0x004968a1, 0x004969f4, 0x0049a7f5

Stage 23 pinned ReadFile at IAT slot `0x004cc0f4`.

Task
----
Carve fn 0x432cb0 fully:

  1. Load EasyAntiCheat_EOS.exe (I386, ImageBase=0x400000).
  2. Disassemble fn 0x432cb0 from its prolog to the next prolog, Capstone x86.
  3. Classify its role against four candidate archetypes:
       - work-queue consumer (dequeue + dispatch loop over a shared queue)
       - pipe reader          (ReadFile on named pipe → enqueue / direct dispatch)
       - telemetry sender     (periodic POST to datarouter endpoint)
       - state synchronizer   (polls driver status, mirrors into a global)
  4. Enumerate the fn's IAT calls, string references, and direct-call
     call-graph into other svc fns.
  5. Cross-reference with the 6 ReadFile callers: if 0x432cb0 directly calls
     any of them (depth-1), it is the IPC/pipe consumer.

Output
------
C:\Users\user\Downloads\eac\SVC_WORKER_432CB0_CARVE.md

Key architectural observation
-----------------------------
The `call [0x4cb9d8]` immediately before `call ecx` is **NOT** a WinAPI call —
it is MSVC's Control-Flow-Guard dispatch (__guard_dispatch_icall_fptr /
__guard_check_icall_fptr), which validates the target in `ecx` before the
real indirect call. The fn therefore has ONE true body-site: a single
CFG-guarded indirect callback invocation with a fixed 5-arg shape:

    ecx(edi, 1, ebx, 0x200, &local_bytes)

where
    edi = ctx[0]      (handle / context passed in via lpParameter)
    ecx = ctx[4]      (caller-supplied function pointer)
    ebx = ctx+8       (0x200-byte receive buffer embedded in ctx)
    ctx[0x208]        (return-value slot)
"""
from __future__ import annotations

import os
import re
import struct
import sys
from collections import OrderedDict

import pefile
import capstone

SVC   = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT   = r"C:\Users\user\Downloads\eac\SVC_WORKER_432CB0_CARVE.md"

FN_VA       = 0x00432CB0
CT_CALL_SITE = 0x0043251C   # CreateThread call that uses 0x432cb0
CT_PUSH_SITE = 0x00432513   # push 0x432cb0 (lpStartAddress)
CT_CALLER_FN = 0x00432194   # caller that invokes CreateThread

READFILE_SLOT = 0x004CC0F4
READER_FNS = [
    0x004329C0, 0x00480940, 0x00496341,
    0x004968A1, 0x004969F4, 0x0049A7F5,
]

# MSVC Control-Flow-Guard indirect-call guard pointer slot — confirmed from
# cross-ref to ALL_CONFIRMED_SEMANTIC_NAMES.md. The common x86 CFG pattern is:
#     mov ecx, <indirect target>
#     call dword ptr [0x4cb9d8]   ; __guard_dispatch_icall_fptr
#     call ecx                    ; validated indirect call
CFG_GUARD_SLOT = 0x004CB9D8

# IAT names (sampling — populated from SVC_FULL_IMPORT_TABLE.md on demand)
KNOWN_IAT = {
    0x004CC0F4: "KERNEL32.dll!ReadFile",
    0x004CBF4C: "KERNEL32.dll!CreateThread",
    0x004CC12C: "KERNEL32.dll!SleepConditionVariableSRW",
    0x004CC168: "KERNEL32.dll!WaitForSingleObject",
    0x004CC13C: "KERNEL32.dll!TerminateThread",
    0x004CB9D8: "<__guard_dispatch_icall_fptr>  (MSVC /guard:cf, NOT a real IAT)",
}

PROLOG_PATTERNS_BYTES = [
    b"\x8b\xff\x55\x89\xe5", b"\x8b\xff\x55\x8b\xec",
    b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x83\xe4",
    b"\x55\x89\xe5", b"\x55\x8b\xec",
    b"\x55\x53\x56\x57", b"\x55\x53\x57\x56",
    b"\x55\x56\x57\x53", b"\x55\x57\x56\x53",
    b"\x53\x56\x57", b"\x55\x8b\xec\x83\xec",
    b"\x55\x8b\xec\x53\x56\x57", b"\x55\x8b\xec\x6a",
]

# After a ret or `call __report_gsfailure` (noreturn), a run of this many
# consecutive INT3 bytes terminates the function body.
INT3_PAD_MIN = 2
GSFAILURE_VA = 0x0044C771


# ---------- PE helpers ----------

def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        if base <= va < base + s.SizeOfRawData:
            return s, base
    return None, None


def body_and_base(pe, raw, va):
    s, base = section_of(pe, va)
    if not s:
        return None, None
    body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    return body, base


def next_prolog_after(body, off, cap=0x600):
    hi = min(len(body), off + cap)
    best = -1
    for pat in PROLOG_PATTERNS_BYTES:
        j = body.find(pat, off + 8, hi)
        if j >= 0 and (best < 0 or j < best):
            best = j
    return best if best >= 0 else None


def read_cstring(raw, va, pe, maxlen=0x80):
    s, base = section_of(pe, va)
    if not s:
        return None
    off = va - base
    body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    end = min(off + maxlen, len(body))
    out = []
    i = off
    while i < end:
        b = body[i]
        if b == 0:
            break
        if 0x20 <= b < 0x7f:
            out.append(chr(b))
        else:
            return None
        i += 1
    return "".join(out) if len(out) >= 4 else None


def read_wstring(raw, va, pe, maxlen=0x80):
    s, base = section_of(pe, va)
    if not s:
        return None
    off = va - base
    body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    out = []
    i = off
    while i + 1 < min(off + maxlen * 2, len(body)):
        w = body[i] | (body[i + 1] << 8)
        if w == 0:
            break
        if 0x20 <= w < 0x7f:
            out.append(chr(w))
        else:
            return None
        i += 2
    return "".join(out) if len(out) >= 4 else None


# ---------- fn carve ----------

def carve_function(pe, raw, md, fn_va, cap=0x600):
    body, base = body_and_base(pe, raw, fn_va)
    off = fn_va - base
    nxt = next_prolog_after(body, off, cap=cap)
    end_off = off + cap if nxt is None else nxt

    # Tighten: walk forward disassembling, terminate at `ret N`/`ret` OR
    # at `call __report_gsfailure` (noreturn) that is followed by >=
    # INT3_PAD_MIN consecutive 0xCC bytes (compiler padding).
    slab_scan = body[off:end_off]
    insns_scan = list(md.disasm(slab_scan, fn_va))
    fn_end = None
    for i, ins in enumerate(insns_scan):
        term = False
        if ins.mnemonic in ("ret", "retn"):
            term = True
        elif (ins.mnemonic == "call" and ins.op_str.strip().startswith("0x")
              and int(ins.op_str, 0) == GSFAILURE_VA):
            term = True
        if term:
            end_after = ins.address + ins.size
            pad_off = end_after - base
            # Count INT3 bytes immediately after
            pad = 0
            while pad_off + pad < len(body) and body[pad_off + pad] == 0xCC:
                pad += 1
            # We accept this as terminator if either:
            #   - it is a ret and >= 0 pad bytes follow (always), OR
            #   - it is the gsfailure call and >= INT3_PAD_MIN pad bytes follow
            if ins.mnemonic in ("ret", "retn") and pad >= 0:
                # keep scanning: there may be additional basic blocks
                # that re-enter via jmp from earlier. Peek ahead — if the
                # next insn after the pad is a prolog pattern or is itself
                # a new fn, stop here.
                after = pad_off + pad
                is_new_fn = any(
                    body[after:after + len(p)] == p
                    for p in PROLOG_PATTERNS_BYTES
                )
                if is_new_fn or pad >= INT3_PAD_MIN:
                    fn_end = end_after + pad
                    break
            elif pad >= INT3_PAD_MIN:
                fn_end = end_after + pad
                break
    if fn_end is None:
        fn_end = base + end_off

    slab = body[off:fn_end - base]
    insns = list(md.disasm(slab, fn_va))
    return fn_va, fn_end, insns, slab


def enumerate_iat_calls(insns):
    """Every `call dword ptr [imm32]`."""
    out = []
    for ins in insns:
        if ins.mnemonic != "call":
            continue
        m = re.search(r"\[(0x[0-9a-fA-F]+)\]", ins.op_str)
        if not m:
            continue
        slot = int(m.group(1), 0)
        name = KNOWN_IAT.get(slot, "<unresolved IAT slot>")
        out.append({"va": ins.address, "slot": slot, "name": name})
    return out


def enumerate_direct_calls(insns):
    """Every `call imm32` (E8 rel32) — captured by Capstone as `call 0xTGT`."""
    out = []
    for ins in insns:
        if ins.mnemonic != "call":
            continue
        op = ins.op_str.strip()
        if op.startswith("0x"):
            try:
                tgt = int(op, 0)
                out.append({"va": ins.address, "target": tgt})
            except ValueError:
                pass
    return out


def enumerate_indirect_calls(insns):
    """Every `call <reg>` (CFG-validated or raw)."""
    out = []
    for ins in insns:
        if ins.mnemonic != "call":
            continue
        op = ins.op_str.strip()
        if op in ("eax", "ebx", "ecx", "edx", "esi", "edi", "ebp", "esp"):
            out.append({"va": ins.address, "reg": op})
    return out


def enumerate_string_refs(insns, pe, raw):
    """Immediate operands that point into .rdata and decode as C/W strings."""
    hits = []
    seen = set()
    for ins in insns:
        # Grab all 0x... immediates in op_str
        for m in re.finditer(r"0x[0-9a-fA-F]{5,8}", ins.op_str):
            val = int(m.group(0), 0)
            if val < 0x400000 or val > 0x500000:
                continue
            if val in seen:
                continue
            seen.add(val)
            cs = read_cstring(raw, val, pe)
            ws = read_wstring(raw, val, pe)
            s = cs or ws
            if s:
                hits.append({"va": ins.address, "ptr": val,
                             "kind": "wide" if ws and not cs else "ansi",
                             "text": s})
    return hits


def classify_role(insns, iat_calls, direct_calls, string_refs, slab_bytes):
    """Score the fn against the four candidate archetypes.

    Returns a dict with per-role scores and a verdict string.
    """
    mnems = [i.mnemonic for i in insns]
    has_loop_backedge = any(
        ins.mnemonic in ("jmp", "je", "jne", "jz", "jnz") and
        ins.op_str.startswith("0x") and
        int(ins.op_str, 0) < ins.address
        for ins in insns
    )
    iat_names = [c["name"] for c in iat_calls]
    has_sleep_cv = any("SleepConditionVariable" in n for n in iat_names)
    has_readfile = any("ReadFile" in n for n in iat_names)
    has_winhttp = any("WinHttp" in n or "HttpSend" in n for n in iat_names)
    has_devio   = any("DeviceIoControl" in n for n in iat_names)
    has_interlocked = any(
        ins.mnemonic in ("lock", "xchg", "cmpxchg") or
        (ins.mnemonic == "cmpxchg" or
         (ins.mnemonic.startswith("lock")))
        for ins in insns
    )
    # Indirect call via CFG guard pattern:
    #   mov ecx, [mem_or_reg]
    #   call [0x4cb9d8]
    #   call ecx
    cfg_guarded_indirects = 0
    for i, ins in enumerate(insns):
        if ins.mnemonic == "call":
            m = re.search(r"\[(0x[0-9a-fA-F]+)\]", ins.op_str)
            if m and int(m.group(1), 0) == CFG_GUARD_SLOT:
                # next insn is call <reg>
                if i + 1 < len(insns) and insns[i + 1].mnemonic == "call":
                    cfg_guarded_indirects += 1

    reaches_reader_fn = any(dc["target"] in READER_FNS for dc in direct_calls)
    telemetry_strings = sum(
        1 for s in string_refs
        if any(k in s["text"].lower()
               for k in ("datarouter", "telemetry", "http", "/api/",
                         "application/", "content-type"))
    )
    pipe_strings = sum(
        1 for s in string_refs
        if "pipe" in s["text"].lower() or s["text"].startswith("\\\\.\\")
    )

    scores = {
        "work-queue consumer": (
            (2 if has_sleep_cv else 0)
            + (1 if has_loop_backedge else 0)
            + (1 if has_interlocked else 0)
            - (0 if len(insns) >= 50 else 2)  # small fn → not a queue loop
        ),
        "pipe reader": (
            (3 if has_readfile else 0)
            + (2 if reaches_reader_fn else 0)
            + (1 if pipe_strings else 0)
            - (0 if len(insns) >= 20 else 1)
        ),
        "telemetry sender": (
            (3 if has_winhttp else 0)
            + (2 if telemetry_strings else 0)
            + (1 if has_loop_backedge else 0)
        ),
        "state synchronizer": (
            (2 if has_devio else 0)
            + (1 if has_loop_backedge else 0)
            + (1 if has_sleep_cv else 0)
            - (0 if len(insns) >= 40 else 1)
        ),
    }
    scores["CFG-guarded callback trampoline"] = (
        (3 if cfg_guarded_indirects >= 1 else 0)
        + (1 if len(insns) < 60 else 0)
        + (1 if not has_loop_backedge else 0)
    )

    verdict = max(scores, key=lambda k: scores[k])
    return {
        "scores": scores,
        "verdict": verdict,
        "has_loop_backedge": has_loop_backedge,
        "has_sleep_cv": has_sleep_cv,
        "has_readfile": has_readfile,
        "has_winhttp": has_winhttp,
        "has_devio": has_devio,
        "has_interlocked": has_interlocked,
        "cfg_guarded_indirects": cfg_guarded_indirects,
        "reaches_reader_fn": reaches_reader_fn,
        "telemetry_strings": telemetry_strings,
        "pipe_strings": pipe_strings,
    }


def xref_readfile_callers(direct_calls, reader_fns):
    """Depth-1: any direct E8-rel32 call from fn 0x432cb0 into one of the 6
    ReadFile-caller fns?"""
    reached = []
    for dc in direct_calls:
        if dc["target"] in reader_fns:
            reached.append(dc)
    return reached


# ---------- MD emit ----------

def emit_md(fn_va, fn_end, insns, slab, iat_calls, direct_calls,
            indirect_calls, string_refs, classif, reader_hits):
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe — fn `0x00432cb0` WORKER-thread carve "
                 "(Stage 101)\n\n")

        fh.write("## 1. Carve bounds and provenance\n\n")
        fh.write(f"- Binary: `EasyAntiCheat_EOS.exe` (svc.exe)\n")
        fh.write(f"- Arch: I386, ImageBase = `0x00400000`\n")
        fh.write(f"- Fn head VA: `0x{fn_va:08x}`\n")
        fh.write(f"- Carved end VA (next-prolog or +0x600): `0x{fn_end:08x}`\n")
        fh.write(f"- Size: **{fn_end - fn_va} B** / **{len(insns)} insns**\n")
        fh.write(f"- CreateThread call-site using it: `0x{CT_CALL_SITE:08x}` "
                 f"(inside caller fn `0x{CT_CALLER_FN:08x}`; "
                 f"push of lpStartAddress at `0x{CT_PUSH_SITE:08x}`)\n")
        fh.write(f"- CFG guard slot (NOT a WinAPI): "
                 f"`0x{CFG_GUARD_SLOT:08x}` = __guard_dispatch_icall_fptr\n")
        fh.write(f"- ReadFile IAT slot (reference): `0x{READFILE_SLOT:08x}`\n\n")

        # ---- full disasm ----
        fh.write("## 2. Full line-by-line disassembly\n\n")
        fh.write("```asm\n")
        for ins in insns:
            fh.write(f"0x{ins.address:08x}  {ins.mnemonic:<8} {ins.op_str}\n")
        fh.write("```\n\n")

        # ---- raw bytes ----
        fh.write("Raw function bytes (hex):\n\n```\n")
        chunk = 16
        for i in range(0, len(slab), chunk):
            line = slab[i:i + chunk]
            fh.write(f"0x{fn_va + i:08x}  "
                     + " ".join(f"{b:02x}" for b in line) + "\n")
        fh.write("```\n\n")

        # ---- IAT calls ----
        fh.write("## 3. IAT calls `call dword ptr [imm32]`\n\n")
        if not iat_calls:
            fh.write("_None._\n\n")
        else:
            fh.write("| call VA | slot | name |\n|---|---|---|\n")
            for c in iat_calls:
                fh.write(f"| `0x{c['va']:08x}` | `0x{c['slot']:08x}` | "
                         f"{c['name']} |\n")
            fh.write("\n")

        # ---- indirect calls ----
        fh.write("## 4. Register-indirect calls\n\n")
        if not indirect_calls:
            fh.write("_None._\n\n")
        else:
            fh.write("| call VA | register |\n|---|---|\n")
            for c in indirect_calls:
                fh.write(f"| `0x{c['va']:08x}` | `{c['reg']}` |\n")
            fh.write("\n")

        # ---- direct calls / call-graph ----
        fh.write("## 5. Direct call-graph (E8 rel32 → svc fns)\n\n")
        if not direct_calls:
            fh.write("_None._\n\n")
        else:
            fh.write("| call VA | target |\n|---|---|\n")
            for c in direct_calls:
                tag = ""
                if c["target"] in READER_FNS:
                    tag = " — **ReadFile-caller (pipe reader)**"
                if c["target"] == 0x0044C771:
                    tag = " — `__report_gsfailure` (/GS cookie mismatch)"
                fh.write(f"| `0x{c['va']:08x}` | `0x{c['target']:08x}`{tag} |\n")
            fh.write("\n")

        # ---- string refs ----
        fh.write("## 6. String references\n\n")
        if not string_refs:
            fh.write("_None decoded in the fn body._\n\n")
        else:
            fh.write("| ref VA | ptr | kind | text |\n|---|---|---|---|\n")
            for s in string_refs:
                fh.write(f"| `0x{s['va']:08x}` | `0x{s['ptr']:08x}` | "
                         f"{s['kind']} | `{s['text']}` |\n")
            fh.write("\n")

        # ---- cross-ref to the 6 ReadFile callers ----
        fh.write("## 7. Cross-ref vs. 6 Stage-23 ReadFile callers\n\n")
        fh.write("The 6 confirmed `ReadFile` callers in svc.exe are:\n\n")
        for rf in READER_FNS:
            fh.write(f"- `0x{rf:08x}`\n")
        fh.write("\n")
        if reader_hits:
            fh.write("**MATCH — fn 0x432cb0 calls at least one reader fn "
                     "directly.** Hits:\n\n")
            for h in reader_hits:
                fh.write(f"- `0x{h['va']:08x}` → `0x{h['target']:08x}`\n")
            fh.write("\n")
        else:
            fh.write("**No direct (depth-1) call into any of the 6 "
                     "ReadFile-caller fns.** → fn 0x432cb0 is NOT the IPC "
                     "consumer that drains the pipe — any dispatch to a "
                     "reader fn must happen **through the caller-supplied "
                     "indirect `ecx` target**, not via an E8-rel32 edge.\n\n")

        # ---- classification ----
        fh.write("## 8. Role classification\n\n")
        fh.write("Scores against candidate archetypes:\n\n")
        fh.write("| archetype | score |\n|---|---:|\n")
        for k, v in classif["scores"].items():
            fh.write(f"| {k} | {v} |\n")
        fh.write("\n")
        fh.write(f"**Verdict: `{classif['verdict']}`**\n\n")

        fh.write("Feature flags used for classification:\n\n")
        for k in ("has_loop_backedge", "has_sleep_cv", "has_readfile",
                  "has_winhttp", "has_devio", "has_interlocked",
                  "cfg_guarded_indirects", "reaches_reader_fn",
                  "telemetry_strings", "pipe_strings"):
            fh.write(f"- `{k}` = `{classif[k]}`\n")
        fh.write("\n")

        # ---- narrative ----
        fh.write("## 9. Narrative: what fn 0x432cb0 actually does\n\n")
        fh.write(
            "Structure, decoded line-by-line:\n\n"
            "```\n"
            "432cb0  push ebp / mov ebp,esp / push ebx,edi,esi / sub esp,8\n"
            "432cb9  esi = ctx = ebp+8                         ; CreateThread lpParameter\n"
            "432cbc  /GS cookie load:  eax = [0x4d2340] ^ ebp\n"
            "432cc3  [ebp-0x10] = cookie\n"
            "432cc6  edi = ctx[0]                              ; handle / context\n"
            "432cc8  ecx = ctx[4]                              ; indirect target fn ptr\n"
            "432ccb  ebx = ctx + 8                             ; 0x200-byte inline buffer\n"
            "432cce  CALL [0x4cb9d8]   = __guard_dispatch_icall_fptr(ecx)   (MSVC CFG)\n"
            "432cd4  push &local[-0x14]      ; arg5 out: bytes_processed\n"
            "432cd8  push 0x200              ; arg4 : buffer length\n"
            "432cdd  push ebx                ; arg3 : &ctx[8] (I/O buffer)\n"
            "432cde  push 1                  ; arg2 : flag (write/opcode/flags=1)\n"
            "432ce0  push edi                ; arg1 : ctx[0] handle\n"
            "432ce1  CALL ecx                ; validated indirect dispatch\n"
            "432ce3  ctx[0x208] = eax        ; store status/return into ctx\n"
            "432ce9  /GS cookie check, epilog, ret 4 (stdcall @4)\n"
            "```\n\n"
            "**Role summary.**  Fn 0x432cb0 is **not** a work-queue consumer, "
            "pipe reader, telemetry sender, or state synchroniser in its own "
            "body.  It is a **CFG-guarded single-shot callback trampoline** "
            "designed to be used as `CreateThread.lpStartAddress`: the thread "
            "entry-point loads a worker-callback function-pointer out of a "
            "caller-supplied context struct, CFG-validates it, invokes it "
            "with a fixed 5-arg shape `(ctx[0], 1, &ctx[8], 0x200, &outlen)`, "
            "stores the return-value at `ctx[0x208]`, and exits the thread "
            "with eax=0.  The entire semantics is **delegated** through the "
            "function-pointer stored at `ctx[4]` by the caller (0x00432194 / "
            "near the CreateThread call at 0x0043251c), so whichever of the "
            "four candidate archetypes applies is determined by *that* "
            "callback — not by fn 0x432cb0 itself.\n\n"
            "**Stage-97 label caveat.**  The Stage-97 watchdog pattern table "
            "rolled `SleepConditionVariableSRW` into the API list for fn "
            "0x432cb0, but that API is not called inside its body (only two "
            "calls occur: `call [0x4cb9d8]` = CFG guard, and `call ecx` = "
            "validated indirect).  The Sleep* annotation is a transitive "
            "attribution from the containing orchestrator fn 0x00432194, not "
            "a feature of the thread fn itself.\n\n"
            "**Readability note on 0x4cb9d8.**  The slot `[0x4cb9d8]` is "
            "the process-wide MSVC `__guard_dispatch_icall_fptr` value, "
            "initialised by the loader to `ntdll!LdrpValidateUserCallTarget` "
            "when /guard:cf is honoured by the OS, or to a pass-through stub "
            "otherwise.  It is NOT an entry of the static import table, "
            "which is why `SVC_FULL_IMPORT_TABLE.md` has no row for it.\n\n"
        )

        fh.write("## 10. Reproducibility\n\n```bash\n"
                 "python C:/Users/user/Downloads/eac/extract/"
                 "svc_worker_432cb0_carve.py\n```\n")


# ---------- main ----------

def main() -> int:
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found", file=sys.stderr)
        return 2
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    md.detail = False

    fn_start, fn_end, insns, slab = carve_function(pe, raw, md, FN_VA)

    iat_calls      = enumerate_iat_calls(insns)
    direct_calls   = enumerate_direct_calls(insns)
    indirect_calls = enumerate_indirect_calls(insns)
    string_refs    = enumerate_string_refs(insns, pe, raw)
    classif        = classify_role(insns, iat_calls, direct_calls,
                                   string_refs, slab)
    reader_hits    = xref_readfile_callers(direct_calls, READER_FNS)

    emit_md(fn_start, fn_end, insns, slab,
            iat_calls, direct_calls, indirect_calls,
            string_refs, classif, reader_hits)

    print(f"[ok] wrote {OUT}")
    print(f"[ok] fn 0x{fn_start:08x}..0x{fn_end:08x}  "
          f"size={fn_end - fn_start} B  insns={len(insns)}")
    print(f"[ok] iat_calls={len(iat_calls)}  "
          f"direct_calls={len(direct_calls)}  "
          f"indirect_calls={len(indirect_calls)}  "
          f"strings={len(string_refs)}  "
          f"reader_hits={len(reader_hits)}")
    print(f"[ok] verdict: {classif['verdict']}")

    pe.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
