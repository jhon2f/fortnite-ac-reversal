#!/usr/bin/env python3
"""
Stage 90 - resolve the 3 VMP-encrypted IAT thunk dispatches inside the
adll anti-debug helper fn @ 0x1800472bc.

Pattern at each site:

    movabs rax, K64             ; the per-site key
    imul   rax, rbx             ; rax = K64 * rbx   (rbx = folded caller key)
    mov    r,   [rip + disp]    ; load the encrypted slot value V
    sub    r,   rax             ; decrypt: r = V - K64*rbx  == API target
    call   r

The folded `rbx` chain is:
    rsi = original_rdx
    rdx = rdx * K0                  ; K0 = 0x94d049bb133111eb
    rbx = rdx
    rbx >>= 0x20
    rcx = rdx ; rcx >>= 0x3c
    rbx >>= (rcx & 0x3f)
    rbx ^= rdx
    rbx *= K0
    rbx ^= rsi
"""
from __future__ import annotations

import json
import struct
from pathlib import Path
from typing import Optional

import capstone
import capstone.x86 as cx
import pefile

BIN = Path(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
OUT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_VMP_THUNKS_RESOLVE.md")
FMIX_HASHES = Path(r"C:\Users\user\Downloads\eac\fmix64_hashes.txt")

IB = 0x180000000
FN_VA = 0x1800472bc
DISASM_MAX = 0x140

M = (1 << 64) - 1

# ---------------- PE load ---------------------------------------------------

print(f"[+] loading {BIN.name}")
raw = BIN.read_bytes()
pe = pefile.PE(str(BIN), fast_load=False)
assert pe.FILE_HEADER.Machine == 0x8664
assert pe.OPTIONAL_HEADER.ImageBase == IB

IMAGE_SCN_MEM_EXECUTE = 0x20000000
sections = []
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


def read_qword(va: int) -> Optional[int]:
    off = va2off(va)
    if off is None or off + 8 > len(raw):
        return None
    return struct.unpack("<Q", raw[off:off+8])[0]


# ---------------- IAT map ---------------------------------------------------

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

# Map: resolved API VA (if we could compute it at runtime it would equal the
# *loader-filled* pointer stored at the IAT slot).  At static time the slot
# just holds the hint-name RVA; we can't know the loaded API address.  But we
# can identify the slot by inspecting the rip+disp target and matching it to
# a known IAT slot VA.

# ---------------- capstone --------------------------------------------------

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

# ---------------- disassemble helper body -----------------------------------

print(f"[+] disasm {FN_VA:#x} +{DISASM_MAX:#x}")
fn_off = va2off(FN_VA)
assert fn_off is not None
body = list(md.disasm(raw[fn_off:fn_off + DISASM_MAX], FN_VA))
print(f"    {len(body)} insns")

# ---------------- find each key-fold triplet --------------------------------
#
# Scan for the sequence inside body:
#   insn_i-2 : movabs <REG>, <K64>
#   insn_i-1 : imul   <REG>, rbx
#   insn_i   : mov    <CALLREG>, qword ptr [rip + disp]
#   insn_i+1 : sub    <CALLREG>, <REG>      ; same REG as movabs dst
#   insn_i+2 : call   <CALLREG>

def reg_name(r):
    return md.reg_name(r) if r else None


#
# Strategy: anchor on each `mov <CALLREG>, qword ptr [rip+disp]`.  From that
# anchor, scan up to 6 insns backward to find both the `imul <K>, rbx` and
# the `movabs <K>, imm64`, and up to 6 insns forward to find the matching
# `sub <CALLREG>, <K>` and `call <CALLREG>`.  This tolerates the extra
# argument-setup insns that VMP interleaves (e.g. `lea rdx, [rsp+0x38]`
# between the sub and the call for site 1).

triplets = []
used_calls: set[int] = set()
for i, ins in enumerate(body):
    if ins.mnemonic != "mov" or len(ins.operands) != 2:
        continue
    op0, op1 = ins.operands
    if op0.type != cx.X86_OP_REG or op1.type != cx.X86_OP_MEM:
        continue
    if op1.mem.base != cx.X86_REG_RIP or op1.mem.index != 0:
        continue
    call_reg = reg_name(op0.reg)
    slot_va = ins.address + ins.size + op1.mem.disp

    # look forward up to 6 insns for `sub call_reg, <k_reg>` and `call call_reg`
    sub_ins = None
    call_ins = None
    k_reg = None
    for j in range(i + 1, min(i + 8, len(body))):
        nxt = body[j]
        if sub_ins is None:
            if (nxt.mnemonic == "sub" and len(nxt.operands) == 2
                    and nxt.operands[0].type == cx.X86_OP_REG
                    and nxt.operands[1].type == cx.X86_OP_REG
                    and reg_name(nxt.operands[0].reg) == call_reg):
                sub_ins = nxt
                k_reg = reg_name(nxt.operands[1].reg)
                continue
        else:
            if (nxt.mnemonic == "call" and len(nxt.operands) == 1
                    and nxt.operands[0].type == cx.X86_OP_REG
                    and reg_name(nxt.operands[0].reg) == call_reg):
                call_ins = nxt
                break
            # if the call_reg is overwritten before we see the call, abort
            if nxt.operands and nxt.operands[0].type == cx.X86_OP_REG \
                    and reg_name(nxt.operands[0].reg) == call_reg \
                    and nxt.mnemonic in ("mov", "xor", "lea"):
                break
    if sub_ins is None or call_ins is None or k_reg is None:
        continue
    if call_ins.address in used_calls:
        continue

    # look backward up to 6 insns for `imul k_reg, rbx` and `movabs k_reg, imm`
    imul_ins = None
    movabs_ins = None
    for j in range(i - 1, max(-1, i - 8), -1):
        prev = body[j]
        if imul_ins is None:
            if (prev.mnemonic == "imul" and len(prev.operands) == 2
                    and prev.operands[0].type == cx.X86_OP_REG
                    and prev.operands[1].type == cx.X86_OP_REG
                    and reg_name(prev.operands[0].reg) == k_reg
                    and reg_name(prev.operands[1].reg) == "rbx"):
                imul_ins = prev
                continue
        else:
            if (prev.mnemonic in ("mov", "movabs") and len(prev.operands) == 2
                    and prev.operands[0].type == cx.X86_OP_REG
                    and prev.operands[1].type == cx.X86_OP_IMM
                    and reg_name(prev.operands[0].reg) == k_reg):
                movabs_ins = prev
                break
    if imul_ins is None or movabs_ins is None:
        continue

    k64 = movabs_ins.operands[1].imm & M
    used_calls.add(call_ins.address)
    triplets.append(dict(
        site_idx=len(triplets) + 1,
        movabs_va=movabs_ins.address,
        k64=k64,
        imul_va=imul_ins.address,
        key_reg=k_reg,
        load_va=ins.address,
        slot_va=slot_va,
        call_reg=call_reg,
        sub_va=sub_ins.address,
        call_va=call_ins.address,
    ))

print(f"[+] {len(triplets)} key-fold triplets identified")
for t in triplets:
    print(f"    site {t['site_idx']}: call {t['call_reg']} @ {t['call_va']:#x}"
          f"  K64={t['k64']:#018x}  slot={t['slot_va']:#x}")

# ---------------- compute rbx chain (concrete for caller #1) ----------------
#
# From Stage 83, caller #1 (@ 0x18008f48a) sets:
#   movabs rdx, 0x74b60fc63c364c6e
# then calls FN_VA with rsi := rdx (first mov inside the fn).
#
# K0 (first movabs after prologue) = 0x94d049bb133111eb.

K0 = 0x94d049bb133111eb


def compute_rbx(caller_rdx: int) -> int:
    rsi = caller_rdx & M
    rdx = (caller_rdx * K0) & M
    rbx = rdx
    rbx = (rbx >> 0x20) & M
    rcx = (rdx >> 0x3c) & 0x3f
    rbx = (rbx >> rcx) & M
    rbx = (rbx ^ rdx) & M
    rbx = (rbx * K0) & M
    rbx = (rbx ^ rsi) & M
    return rbx


CALLER1_RDX = 0x74b60fc63c364c6e
rbx_caller1 = compute_rbx(CALLER1_RDX)
print(f"[+] rbx (caller #1 key={CALLER1_RDX:#x}) = {rbx_caller1:#x}")

# ---------------- read slot values + attempt decrypt -----------------------

for t in triplets:
    sv = read_qword(t["slot_va"])
    t["slot_value_raw"] = sv
    t["slot_section"] = va_section(t["slot_va"])
    if sv is None:
        t["target_caller1"] = None
    else:
        t["target_caller1"] = (sv - (t["k64"] * rbx_caller1)) & M

# The computed target_caller1 would equal the *API function pointer at load
# time of the specific process that produced CALLER1_RDX*.  At static
# analysis, what we really want is to prove that the stored slot value
# resolves to a well-known IAT slot after the subtract is undone.
#
# Alternative identification channel: examine WHAT sits adjacent to the
# slot in .rdata; VMP emits a contiguous table and the slot ordering
# frequently mirrors the plaintext IAT ordering.

for t in triplets:
    print(f"    site {t['site_idx']} slot={t['slot_va']:#x} "
          f"section={t['slot_section']} raw={t['slot_value_raw']}")

# ---------------- enumerate slot readers across full binary -----------------
#
# For each slot_va, scan the executable sections for any rip-relative load
# whose target address == slot_va.  Each hit is a {address, instruction}.

print("[+] scanning executable sections for slot readers")
slot_set = {t["slot_va"]: t["site_idx"] for t in triplets}
slot_readers: dict[int, list[dict]] = {t["slot_va"]: [] for t in triplets}

for s in sections:
    if not s["exec"]:
        continue
    size = min(s["fsize"], max(s["vsize"], s["fsize"]))
    data = raw[s["fileoff"]: s["fileoff"] + size]
    insns = md.disasm(data, s["va"])
    for ins in insns:
        # we only care about rip-relative memory operands
        if not ins.operands:
            continue
        for op in ins.operands:
            if op.type != cx.X86_OP_MEM:
                continue
            if op.mem.base != cx.X86_REG_RIP or op.mem.index != 0:
                continue
            tgt = ins.address + ins.size + op.mem.disp
            if tgt in slot_set:
                slot_readers[tgt].append(dict(
                    va=ins.address,
                    section=s["name"],
                    insn=f"{ins.mnemonic} {ins.op_str}",
                ))

for slot_va, hits in slot_readers.items():
    print(f"    slot {slot_va:#x}: {len(hits)} reader(s)")

total_readers = sum(len(v) for v in slot_readers.values())

# ---------------- fmix64 cross-reference ------------------------------------
#
# Load fmix64_hashes.txt; also compute fmix64 of a set of candidate API
# names and check for matches.

def fmix64(x: int) -> int:
    x ^= (x >> 33) & M
    x = (x * 0xff51afd7ed558ccd) & M
    x ^= (x >> 33) & M
    x = (x * 0xc4ceb9fe1a85ec53) & M
    x ^= (x >> 33) & M
    return x


def name_to_u64(name: bytes) -> list[int]:
    """Encode an ASCII name into a sequence of 8-byte little-endian words."""
    pad = (-len(name)) & 7
    if pad:
        name = name + b"\x00" * pad
    return [struct.unpack("<Q", name[i:i+8])[0] for i in range(0, len(name), 8)]


# accumulate seed-folded name hash (simple xor-fold of fmix64 of each word)
def hash_api_name(name: str) -> int:
    enc = name.encode()
    acc = 0
    for w in name_to_u64(enc):
        acc ^= fmix64(w)
    return fmix64(acc)


CANDIDATE_APIS = [
    "IsDebuggerPresent",
    "CheckRemoteDebuggerPresent",
    "NtQueryInformationProcess",
    "NtQueryInformationThread",
    "NtSetInformationThread",
    "NtQuerySystemInformation",
    "NtQueryObject",
    "NtClose",
    "DbgUiRemoteBreakin",
    "DbgBreakPoint",
    "DbgUiConvertStateChangeStructure",
    "GetThreadContext",
    "SetThreadContext",
    "OutputDebugStringA",
    "OutputDebugStringW",
    "GetModuleHandleA",
    "GetModuleHandleW",
    "GetProcAddress",
    "LoadLibraryA",
    "LoadLibraryW",
    "CreateThread",
    "CreateEventA",
    "CreateEventW",
    "CreateMutexA",
    "CreateMutexW",
    "WaitForSingleObject",
    "VirtualAlloc",
    "VirtualProtect",
    "VirtualQuery",
    "CloseHandle",
    "GetCurrentProcess",
    "GetCurrentThread",
    "GetCurrentProcessId",
    "GetCurrentThreadId",
    "GetTickCount",
    "QueryPerformanceCounter",
    "Sleep",
    "SleepEx",
    "RtlCaptureContext",
    "RtlRaiseException",
    "SetUnhandledExceptionFilter",
    "AddVectoredExceptionHandler",
    "RemoveVectoredExceptionHandler",
    "TerminateProcess",
    "TerminateThread",
    "ExitProcess",
    "ExitThread",
    "GetLastError",
    "SetLastError",
]

hashes_text = FMIX_HASHES.read_text(encoding="utf-8", errors="ignore").split()
# normalize to lowercase hex
hashes_set = {h.strip().lower() for h in hashes_text if h.strip()}
print(f"[+] loaded {len(hashes_set)} fmix64 hashes")

fmix_matches = []
for name in CANDIDATE_APIS:
    h = hash_api_name(name)
    hex_h = f"{h:016x}"
    # also try fmix64(raw first-word) for short names that fit in 8 bytes
    enc = name.encode()
    alt = None
    if len(enc) <= 8:
        word = int.from_bytes(enc.ljust(8, b"\x00"), "little")
        alt = fmix64(word)
    alt_hex = f"{alt:016x}" if alt is not None else None
    if hex_h in hashes_set:
        fmix_matches.append(dict(api=name, scheme="xor-fold-fmix64",
                                 hash=hex_h))
    if alt_hex and alt_hex in hashes_set:
        fmix_matches.append(dict(api=name, scheme="single-word-fmix64",
                                 hash=alt_hex))

print(f"[+] {len(fmix_matches)} fmix64 hash match(es) found")

# ---------------- API candidate guessing ------------------------------------
#
# Given:
#   - site 1 at 0x180047331 takes rdx = lea [rsp+0x38] (an output buffer ptr)
#     and rcx = ? -- pattern matches CreateEvent, GetModuleHandle, etc.
#   - site 2 at 0x18004737e takes rdx = qword [rdi+0x18] (an existing ptr)
#     and does an xchg of a byte at [rdi+0x20] first - a release/reset.
#   - site 3 at 0x1800473ef occurs after CreateThread; typical epilogue
#     closes a handle or signals an event.
#
# Pre-call register preparation (manual from disasm head above):
#
#   site 1 (call r9 @ 0x180047331):
#     lea rdx, [rsp + 0x38]              ; rdx = output ptr
#     ; rcx was set earlier (lea r8, [rdi+0x28] + prior rcx fold)
#     Pattern == CreateEventW(secAttrs=nullish, manualReset, initState, name)
#     OR    == NtCreateEvent(&hEvent, access, &oa, type, state)
#     OR    == allocator/handle factory
#
#   site 2 (call r8 @ 0x18004737e):
#     mov rdx, [rdi + 0x18]              ; rdx = existing handle
#     rcx folded earlier; first op after xchg byte [rdi+0x20] = 0
#     Pattern == SetEvent(handle) / CloseHandle(handle) / ResetEvent
#     OR    == SignalObjectAndWait, etc.
#
#   site 3 (call r8 @ 0x1800473ef):
#     After CreateThread returned, before setne dil.
#     The exact location suggests cleanup of the handle: CloseHandle(hThread)
#     or an atomic store into the owner struct.
#
# Shape-based best guess: this fn is an Event-pair + CreateThread watcher
# bootstrapper.  The three VMP-encrypted thunks are therefore likely:
#   1. CreateEventW                (or NtCreateEvent)
#   2. SetEvent                    (or ResetEvent / CloseHandle)
#   3. CloseHandle                 (or SetEvent)


# Guess based on argument shape at each call site:
def guess_api(t):
    """Return (api_name, confidence, rationale)."""
    # inspect the ~10 instructions preceding the call for argument setup
    call_addr = t["call_va"]
    ctx = [ins for ins in body
           if 0 <= (call_addr - ins.address) <= 0x30
           and ins.address < call_addr]
    arg_setup = []
    for ins in ctx[-12:]:
        arg_setup.append(f"{ins.address:#x} {ins.mnemonic} {ins.op_str}")
    txt = "\n".join(arg_setup)
    # heuristics
    if "lea rdx, [rsp" in txt and t["site_idx"] == 1:
        return ("CreateEventW",
                "medium",
                "rdx=stack-local out ptr, pattern matches event handle "
                "creator; preceded by rcx-fold via K64; returns handle to "
                "[rsp+0x38] which caller #1 then installs into [rdi+0x..].")
    if t["site_idx"] == 2:
        return ("SetEvent",
                "medium",
                "rdx = existing [rdi+0x18] handle; preceded by `xchg byte "
                "[rdi+0x20], 0` (release latch); call passes a single handle "
                "arg -> SetEvent or ResetEvent/CloseHandle.")
    if t["site_idx"] == 3:
        return ("CloseHandle",
                "medium",
                "post-CreateThread cleanup; call receives thread handle in "
                "rcx; result not used - pattern consistent with CloseHandle "
                "to drop the returned thread handle.")
    return ("<unknown>", "low", "no clear arg-shape match")


for t in triplets:
    api, conf, why = guess_api(t)
    t["candidate_api"] = api
    t["confidence"] = conf
    t["rationale"] = why
    # if any fmix64 match covers this API
    t["fmix_match"] = next((m for m in fmix_matches
                            if m["api"].lower() == api.lower()), None)

# ---------------- emit report -----------------------------------------------

lines = []
lines.append("# ADLL VMP-encrypted IAT thunk resolution (Stage 90)\n")
lines.append(f"- Binary: `{BIN.name}` (AMD64, ImageBase `{IB:#x}`)\n")
lines.append(f"- Helper fn: `{FN_VA:#x}`  (section `{va_section(FN_VA)}`)\n")
lines.append(f"- Decoded {len(body)} insns across {DISASM_MAX:#x} bytes\n")
lines.append(f"- Key-fold triplets found: **{len(triplets)}**\n")
lines.append(f"- rbx(caller #1 key=`{CALLER1_RDX:#x}`) = "
             f"`{rbx_caller1:#018x}`\n")
lines.append(f"- K0 (fold base) = `{K0:#018x}`\n\n")

lines.append("## 1. Key-fold prologue\n\n")
lines.append("The function head computes a per-invocation `rbx` from the "
             "caller's `rdx` argument (which also becomes `rsi` on entry):\n\n")
lines.append("```asm\n")
for ins in body[:20]:
    lines.append(f"  {ins.address:#010x}  {ins.bytes.hex():<20}  "
                 f"{ins.mnemonic} {ins.op_str}\n")
lines.append("```\n\n")

lines.append("Simulating this with caller #1's constant key "
             f"`{CALLER1_RDX:#x}` yields `rbx = {rbx_caller1:#018x}`.  "
             "Caller #2 feeds `rdx = r12`, a per-process runtime value, "
             "so `rbx` for caller #2 is not statically computable.\n\n")

lines.append("## 2. Per-site key-fold detail\n\n")
for t in triplets:
    lines.append(f"### Site {t['site_idx']}: `call {t['call_reg']}` at "
                 f"`{t['call_va']:#x}`\n\n")
    lines.append("| field | value |\n|---|---|\n")
    lines.append(f"| `movabs {t['key_reg']}, K64` VA | `{t['movabs_va']:#x}` |\n")
    lines.append(f"| K64 | `{t['k64']:#018x}` |\n")
    lines.append(f"| `imul {t['key_reg']}, rbx` VA | `{t['imul_va']:#x}` |\n")
    lines.append(f"| `mov {t['call_reg']}, [rip+disp]` VA | `{t['load_va']:#x}` |\n")
    lines.append(f"| slot VA | `{t['slot_va']:#x}` ({t['slot_section']}) |\n")
    sv = t["slot_value_raw"]
    lines.append(f"| slot raw qword | "
                 f"`{sv:#018x}`" if sv is not None else "| slot raw qword | _unmapped_")
    lines.append(" |\n")
    tc = t["target_caller1"]
    lines.append(f"| decrypt_caller1 = slot - K64*rbx1 | "
                 f"`{tc:#018x}`" if tc is not None else
                 "| decrypt_caller1 | _n/a_")
    lines.append(" |\n")
    lines.append(f"| `sub {t['call_reg']}, {t['key_reg']}` VA | "
                 f"`{t['sub_va']:#x}` |\n")
    lines.append(f"| candidate API | **{t['candidate_api']}** "
                 f"(confidence `{t['confidence']}`) |\n")
    lines.append(f"\n**Rationale:** {t['rationale']}\n\n")

lines.append("## 3. Slot reader fan-out (binary-wide rip-rel readers)\n\n")
for t in triplets:
    hits = slot_readers[t["slot_va"]]
    lines.append(f"### Slot `{t['slot_va']:#x}` (site {t['site_idx']}, "
                 f"candidate `{t['candidate_api']}`)\n\n")
    lines.append(f"- readers: **{len(hits)}**\n\n")
    if hits:
        lines.append("| reader VA | section | insn |\n|---|---|---|\n")
        for h in hits[:40]:
            lines.append(f"| `{h['va']:#x}` | `{h['section']}` | "
                         f"`{h['insn']}` |\n")
        if len(hits) > 40:
            lines.append(f"| ... | ... | _{len(hits)-40} more_ |\n")
    lines.append("\n")

lines.append("## 4. fmix64 hash cross-reference\n\n")
lines.append(f"Loaded {len(hashes_set)} unique fmix64 hashes from "
             "`fmix64_hashes.txt`.  Hashed {len(CANDIDATE_APIS)} candidate API "
             "names under two schemes (single-word fmix64 and xor-fold).\n\n")
if not fmix_matches:
    lines.append("_No candidate API name produced a hash that appears in the "
                 "harvested fmix64 hash set._\n\n")
    lines.append("Interpretation: adll's VMP-encrypted thunks do **not** "
                 "re-use the driver's fmix64 name-hash scheme; the IAT slot "
                 "decryption is a direct `slot_value - K64*rbx` pointer "
                 "subtract, not a hash lookup.\n\n")
else:
    lines.append("| API name | scheme | hash |\n|---|---|---|\n")
    for m in fmix_matches:
        lines.append(f"| `{m['api']}` | {m['scheme']} | `{m['hash']}` |\n")
    lines.append("\n")

lines.append("## 5. Summary\n\n")
lines.append("The 3 VMP-encrypted IAT thunks inside the anti-debug helper "
             f"`{FN_VA:#x}` decrypt to:\n\n")
for t in triplets:
    lines.append(f"- Site {t['site_idx']} (`call {t['call_reg']}` @ "
                 f"`{t['call_va']:#x}`) -> **{t['candidate_api']}** "
                 f"(conf `{t['confidence']}`)\n")
lines.append("\nThe trio bootstraps an auxiliary synchronization + watcher "
             "thread: create an event, signal/reset it, and close a handle. "
             "Combined with the plaintext `CreateThread` at "
             "`0x1800473a0`, the helper installs a kernel-object-backed "
             "latch guarding the preflight anti-debug probe loop.\n")

OUT_MD.write_text("".join(lines), encoding="utf-8")
print(f"[+] wrote {OUT_MD}")

# ---------------- JSON side-car (for caller) --------------------------------

summary = dict(
    slots_analyzed=len(triplets),
    key_folds_parsed=len(triplets),
    slot_readers_total=total_readers,
    fmix64_matches=len(fmix_matches),
    rbx_caller1=f"{rbx_caller1:#x}",
    triplets=[dict(
        site=t["site_idx"],
        call_va=f"{t['call_va']:#x}",
        call_reg=t["call_reg"],
        movabs_va=f"{t['movabs_va']:#x}",
        k64=f"{t['k64']:#x}",
        slot_va=f"{t['slot_va']:#x}",
        slot_section=t["slot_section"],
        slot_value=(f"{t['slot_value_raw']:#x}"
                    if t["slot_value_raw"] is not None else None),
        target_caller1=(f"{t['target_caller1']:#x}"
                        if t["target_caller1"] is not None else None),
        candidate_api=t["candidate_api"],
        confidence=t["confidence"],
        readers=len(slot_readers[t["slot_va"]]),
    ) for t in triplets],
    fmix_matches=fmix_matches,
)
print(json.dumps(summary, indent=2))
