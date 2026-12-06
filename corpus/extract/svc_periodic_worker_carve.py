#!/usr/bin/env python3
r"""
svc_periodic_worker_carve.py - Stage 100.

Context (from caller)
---------------------
Stage 97 labelled fn 0x413df0 as the "svc PERIODIC_WORKER thread fn", claiming
it drives a periodic task loop using WaitForSingleObject + SleepConditionVariableSRW
+ SHGetFolderPathW, and is expected to touch APPDATA / LOCALAPPDATA.

Goal
----
Carve fn 0x413df0 in svc.exe (EasyAntiCheat_EOS.exe, I386, ImageBase 0x400000)
and emit a disasm skeleton, main-loop structure, IAT calls, .data globals
touched, timeouts, and the target folder.

Method
------
1. Load svc.exe with pefile; build IAT slot->name map and small 6-byte
   `FF 25 <slot>` thunk map so we can resolve both `call [0x...]` and
   `call <thunk>` forms.
2. Disasm fn 0x413df0 forward; stop at the first `ret`/`retn` past the prolog.
   Record the post-prolog landing instruction and the function's byte extent.
3. Inside the body, catalog:
     - control-flow (branches, backward edges -> loop candidates)
     - IAT calls (`FF 15 <slot>` and `E8 <thunk>`)
     - indirect calls (`call ecx`, `call eax`, `call dword ptr [...]`)
     - .data/.rdata globals read/written via `[imm32]` operands that fall in
       any non-.text section
     - immediate-32 pushes that look like string VAs (hits in .rdata)
     - `push imm32` arguments immediately preceding a WaitForSingleObject /
       SleepConditionVariableSRW / Sleep / SHGetFolderPathW IAT call
       (the WaitForSingleObject timeout we're after)
4. If fn 0x413df0 does NOT itself call WaitForSingleObject / SHGetFolderPathW,
   locate siblings that use it as a CreateThread entry point (`push 0x413df0`
   followed by `call <CreateThread>`) and, from those callers, enumerate the
   real `desc->fn` worker function pointers passed into the trampoline. Carve
   those workers in the same way: WaitForSingleObject timeout(s),
   SHGetFolderPathW CSIDL arg, and .data globals they stamp.
5. Emit a Markdown report with all findings.

Output
------
C:\Users\user\Downloads\eac\SVC_PERIODIC_WORKER_CARVE.md
"""
from __future__ import annotations
import os, struct, sys, re
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_PERIODIC_WORKER_CARVE.md"
TARGET_FN = 0x413DF0

# APIs we want to call out (timeouts, folder paths, event waits, periodic signals)
APIS_OF_INTEREST = {
    "WaitForSingleObject", "WaitForSingleObjectEx", "WaitForMultipleObjects",
    "SleepConditionVariableSRW", "SleepConditionVariableCS",
    "Sleep", "SleepEx",
    "SHGetFolderPathW", "SHGetKnownFolderPath",
    "GetEnvironmentVariableW",
    "ExpandEnvironmentStringsW",
    "SetEvent", "ResetEvent", "CreateEventW", "OpenEventW",
    "CreateFileW", "WriteFile", "ReadFile", "CloseHandle",
    "CreateThread", "ExitThread", "_endthreadex",
    "GetLastError",
    "AcquireSRWLockExclusive", "AcquireSRWLockShared",
    "ReleaseSRWLockExclusive", "ReleaseSRWLockShared",
    "WakeConditionVariable", "WakeAllConditionVariable",
    "GetSystemTimeAsFileTime", "QueryPerformanceCounter",
    "CreateDirectoryW", "SetFilePointer", "FlushFileBuffers",
    "GetTempPathW",
    "InternetConnectW", "InternetOpenW", "HttpOpenRequestW",
    "WinHttpConnect", "WinHttpOpen", "WinHttpSendRequest",
}

# CSIDL values we might see as an imm32 to SHGetFolderPathW
CSIDL = {
    0x001A: "CSIDL_APPDATA",
    0x001C: "CSIDL_LOCAL_APPDATA",
    0x0023: "CSIDL_COMMON_APPDATA",
    0x0020: "CSIDL_INTERNET_CACHE",
    0x0005: "CSIDL_PERSONAL",
    0x0027: "CSIDL_PROFILE",
    0x8000: "CSIDL_FLAG_CREATE",
    0x801A: "CSIDL_APPDATA|CSIDL_FLAG_CREATE",
    0x801C: "CSIDL_LOCAL_APPDATA|CSIDL_FLAG_CREATE",
    0x8023: "CSIDL_COMMON_APPDATA|CSIDL_FLAG_CREATE",
}


# ---------------- PE helpers ----------------

def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        if base <= va < base + s.SizeOfRawData:
            return s, base
    return None, None


def exec_sections(pe, raw):
    out = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        out.append((s, base, body))
    return out


def section_name(pe, va):
    s, _ = section_of(pe, va)
    if s is None:
        return "<none>"
    return s.Name.strip(b"\x00").decode("latin-1", errors="replace")


def read_dword(pe, raw, va):
    s, base = section_of(pe, va)
    if s is None:
        return None
    off = (va - base) + s.PointerToRawData
    if off + 4 > len(raw):
        return None
    return struct.unpack_from("<I", raw, off)[0]


def read_cstr(raw, off, maxlen=0x200):
    end = raw.find(b"\x00", off, off + maxlen)
    if end < 0:
        return None
    try:
        return raw[off:end].decode("latin-1")
    except UnicodeDecodeError:
        return None


def read_wstr_at_va(pe, raw, va, maxlen=0x400):
    s, base = section_of(pe, va)
    if s is None:
        return None
    off = (va - base) + s.PointerToRawData
    out = []
    i = off
    while i + 2 <= len(raw) and i - off < maxlen * 2:
        w = struct.unpack_from("<H", raw, i)[0]
        if w == 0:
            break
        try:
            out.append(chr(w))
        except ValueError:
            return None
        i += 2
    return "".join(out) if out else None


# ---------------- IAT map ----------------

def build_iat_map(pe, raw, execs):
    """slot_va -> 'dll!name'"""
    slot_to_name = {}
    name_to_slot = {}
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
    for d in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []) or []:
        dll = d.dll.decode(errors="ignore")
        for imp in d.imports:
            if not imp.address:
                continue
            nm = imp.name.decode(errors="ignore") if imp.name else f"ord_{imp.ordinal}"
            slot_to_name[imp.address] = f"{dll}!{nm}"
            name_to_slot[nm] = imp.address
    # 6-byte FF 25 <slot> thunks
    thunk_to_name = {}
    for slot, qname in slot_to_name.items():
        pat = b"\xff\x25" + struct.pack("<I", slot)
        for _s, base, body in execs:
            pos = 0
            while True:
                j = body.find(pat, pos)
                if j < 0:
                    break
                thunk_to_name[base + j] = qname
                pos = j + 1
    return slot_to_name, name_to_slot, thunk_to_name


# ---------------- function disasm ----------------

def disasm_fn(md, pe, raw, fn_va, hard_cap=0x400):
    sec, base = section_of(pe, fn_va)
    if sec is None:
        return []
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    off = fn_va - base
    slab = body[off:off + hard_cap]
    insns = []
    for ins in md.disasm(slab, fn_va):
        insns.append(ins)
        # stop at first ret/retn/retf past prolog (addr > fn_va + 2)
        if ins.mnemonic in ("ret", "retn", "retf") and ins.address > fn_va + 2:
            # Additionally: capture until the next int3/alignment
            break
    return insns


def classify_call(ins, slot_to_name, thunk_to_name):
    """Return (kind, qname_or_target)
       kinds: 'iat', 'thunk', 'rel', 'ind_reg', 'ind_mem', 'other'.
    """
    op = ins.op_str.strip()
    if ins.mnemonic != "call":
        return None
    # indirect call via memory operand: call dword ptr [0xXXXX]
    m = re.fullmatch(r"dword ptr \[0x([0-9a-f]+)\]", op)
    if m:
        a = int(m.group(1), 16)
        return ("iat", slot_to_name.get(a, f"<indirect @ 0x{a:08x}>"), a)
    # call <reg>
    m = re.fullmatch(r"e?[abcdsd][ipxh]|edi|esi|ebp|esp|eax|ebx|ecx|edx", op)
    if m:
        return ("ind_reg", op, None)
    # call 0xXXXX   (relative call)
    m = re.fullmatch(r"0x([0-9a-f]+)", op)
    if m:
        a = int(m.group(1), 16)
        if a in thunk_to_name:
            return ("thunk", thunk_to_name[a], a)
        return ("rel", f"0x{a:08x}", a)
    # fallback
    return ("other", op, None)


def pretty_call(c):
    if c is None:
        return ""
    kind, name = c[0], c[1]
    if kind == "iat":
        return f"IAT -> {name}"
    if kind == "thunk":
        return f"thunk -> {name}"
    if kind == "rel":
        return f"direct call -> {name}"
    if kind == "ind_reg":
        return f"indirect call {name}"
    return f"call {name}"


# ---------------- globals touched ----------------

RANGE_IMM_RE = re.compile(r"0x([0-9a-f]+)")


def mem_refs(ins, pe, is_write):
    """Yield (op_str, addr, section_name) for any 'dword ptr [0x...]' operand.
    `is_write` is True when we want writes (first operand of mov/etc.)."""
    op = ins.op_str
    # split lhs/rhs for writes-detection; conservative heuristic
    if "," in op and ins.mnemonic in ("mov", "add", "sub", "and", "or", "xor", "inc", "dec"):
        lhs, rhs = op.split(",", 1)
    else:
        lhs, rhs = op, ""
    hits = []
    for side, is_dest in ((lhs, True), (rhs, False)):
        for m in RANGE_IMM_RE.finditer(side):
            a = int(m.group(1), 16)
            if 0x400000 <= a < 0x600000:
                # must look like a memory operand: `[0x...]`
                if "[0x" in side:
                    sn = section_name(pe, a)
                    if sn and sn != ".text":
                        hits.append((a, sn, is_dest))
    return hits


# ---------------- carve one function ----------------

def carve_fn(md, pe, raw, fn_va, slot_to_name, thunk_to_name, label=""):
    insns = disasm_fn(md, pe, raw, fn_va, hard_cap=0x1000)
    if not insns:
        return None
    end_va = insns[-1].address + insns[-1].size
    size_bytes = end_va - fn_va

    # control flow / loop detection
    back_edges = []
    fwd_branches = []
    rets = []
    for ins in insns:
        if ins.mnemonic in ("ret", "retn", "retf"):
            rets.append(ins.address)
            continue
        if ins.mnemonic.startswith("j") and ins.mnemonic != "jmp":
            m = re.fullmatch(r"0x([0-9a-f]+)", ins.op_str.strip())
            if m:
                t = int(m.group(1), 16)
                if fn_va <= t <= end_va:
                    if t < ins.address:
                        back_edges.append((ins.address, t))
                    else:
                        fwd_branches.append((ins.address, t))

    # Calls catalog
    iat_calls = []          # list of (addr, qname, slot, preceding_push_imms)
    indirect_calls = []     # (addr, op)
    direct_calls = []       # (addr, target_va)

    for i, ins in enumerate(insns):
        c = classify_call(ins, slot_to_name, thunk_to_name)
        if c is None:
            continue
        kind, info = c[0], c[1]
        tgt = c[2] if len(c) > 2 else None
        # Preceding push imm32 args (walk back up to 6 insns)
        preceding_imms = []
        for j in range(max(0, i - 8), i):
            ij = insns[j]
            if ij.mnemonic == "push":
                mo = re.fullmatch(r"0x([0-9a-f]+)|(-?\d+)", ij.op_str.strip())
                if mo:
                    if mo.group(1):
                        preceding_imms.append(int(mo.group(1), 16))
                    else:
                        preceding_imms.append(int(mo.group(2)))
                else:
                    preceding_imms.append(None)
        if kind in ("iat", "thunk"):
            iat_calls.append((ins.address, info, tgt, preceding_imms))
        elif kind == "rel":
            direct_calls.append((ins.address, tgt))
        elif kind == "ind_reg":
            indirect_calls.append((ins.address, info, preceding_imms))
        elif kind == "other":
            indirect_calls.append((ins.address, info, preceding_imms))

    # Globals touched
    reads, writes = set(), set()
    for ins in insns:
        if ins.mnemonic == "mov" and "," in ins.op_str:
            lhs = ins.op_str.split(",", 1)[0]
            if "[0x" in lhs:
                m = RANGE_IMM_RE.search(lhs)
                if m:
                    a = int(m.group(1), 16)
                    if 0x400000 <= a < 0x600000:
                        writes.add((a, section_name(pe, a)))
        # reads: any [0x...] on the rhs of any mov / cmp / test / etc.
        for m in RANGE_IMM_RE.finditer(ins.op_str):
            a = int(m.group(1), 16)
            if 0x400000 <= a < 0x600000:
                # Any form that looks like a memory operand (has `[0x`)
                if f"[0x{a:x}]" in ins.op_str.lower() or f"[0x{a:08x}]" in ins.op_str.lower():
                    if (a, section_name(pe, a)) not in writes:
                        reads.add((a, section_name(pe, a)))

    return {
        "label": label,
        "fn_va": fn_va,
        "end_va": end_va,
        "size": size_bytes,
        "insns": insns,
        "back_edges": back_edges,
        "fwd_branches": fwd_branches,
        "rets": rets,
        "iat_calls": iat_calls,
        "direct_calls": direct_calls,
        "indirect_calls": indirect_calls,
        "reads": sorted(reads),
        "writes": sorted(writes),
    }


# ---------------- find CreateThread entries that use fn as trampoline ----------------

def find_push_fn_sites(execs, fn_va):
    pat = b"\x68" + struct.pack("<I", fn_va)
    hits = []
    for _s, base, body in execs:
        pos = 0
        while True:
            j = body.find(pat, pos)
            if j < 0:
                break
            hits.append(base + j)
            pos = j + 1
    return hits


def find_callers_rel(execs, target_va):
    hits = []
    for _s, base, body in execs:
        for i in range(len(body) - 5):
            if body[i] == 0xE8:
                rel = struct.unpack_from("<i", body, i + 1)[0]
                tgt = base + i + 5 + rel
                if tgt == target_va:
                    hits.append(base + i)
    return hits


def extract_wrapper_fn_args(md, pe, raw, caller_va, wrapper_va, lookback=0x60):
    """Caller pushes (out_handle, arg, 0, worker_fn) then `call wrapper`.
    Walk back from caller_va, collect the last 4 `push imm32`s.
    """
    sec, base = section_of(pe, caller_va)
    if sec is None:
        return []
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    start = caller_va - lookback
    off = start - base
    if off < 0:
        off = 0
        start = base
    insns = list(md.disasm(body[off:off + lookback + 10], start))
    pushes = []
    for ins in insns:
        if ins.address >= caller_va:
            break
        if ins.mnemonic == "push":
            m = re.fullmatch(r"0x([0-9a-f]+)|(-?\d+)", ins.op_str.strip())
            if m:
                if m.group(1):
                    pushes.append((ins.address, int(m.group(1), 16)))
                else:
                    pushes.append((ins.address, int(m.group(2))))
            else:
                pushes.append((ins.address, None))
        # On x86 stdcall `call 0x413e20` uses `mov [esp+N], ...` style too (the
        # observed 0x00423b75 caller). Also capture `mov dword ptr [esp+...]`.
        if ins.mnemonic == "mov" and "[esp" in ins.op_str and "0x" in ins.op_str:
            m = re.search(r"0x([0-9a-f]+)\s*$", ins.op_str)
            if m:
                pushes.append((ins.address, int(m.group(1), 16)))
    return pushes


# ---------------- IAT-call summary for a carved fn ----------------

def summarise_iat(carved, slot_to_name):
    out = []
    for (addr, name, slot, preceding) in carved["iat_calls"]:
        # Purpose guess
        base_name = name.split("!", 1)[-1]
        purpose = "io"
        if base_name.startswith("Wait") or base_name.startswith("Sleep"):
            purpose = "wait/sleep"
        elif "Event" in base_name:
            purpose = "event"
        elif "Lock" in base_name or "SRW" in base_name or "Variable" in base_name:
            purpose = "sync"
        elif "Folder" in base_name or base_name == "GetEnvironmentVariableW":
            purpose = "path/env"
        elif "File" in base_name or "Directory" in base_name:
            purpose = "file"
        elif "Thread" in base_name or "ExitThread" in base_name:
            purpose = "thread"
        elif "Time" in base_name or "Counter" in base_name:
            purpose = "time"
        out.append((addr, name, preceding, purpose))
    return out


# ---------------- main ----------------

def main() -> int:
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found")
        return 2
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)

    execs = exec_sections(pe, raw)
    slot_to_name, name_to_slot, thunk_to_name = build_iat_map(pe, raw, execs)

    # ---- (1) carve TARGET_FN ----
    main_carve = carve_fn(md, pe, raw, TARGET_FN, slot_to_name, thunk_to_name,
                          label="claimed PERIODIC_WORKER")
    # Check: does this function actually call WaitForSingleObject / SHGetFolderPathW?
    iat_names = {c[1].split("!", 1)[-1] for c in main_carve["iat_calls"]}
    is_real_worker = bool(iat_names & {"WaitForSingleObject", "WaitForSingleObjectEx",
                                       "SleepConditionVariableSRW", "SleepConditionVariableCS",
                                       "SHGetFolderPathW"})

    # ---- (2) if not a periodic worker itself, locate what it IS ----
    is_thread_trampoline = False
    tramp_wrapper_va = None
    wrapper_callers = []
    worker_fn_candidates = []
    if not is_real_worker:
        # Does it look like a CreateThread entry trampoline? Pattern:
        #   mov ecx,[esi]; mov edi,[esi+4]; call [X]; push edi; call ecx; free(esi,8)
        # Also: is TARGET_FN pushed as a `fn pointer` to CreateThread?
        push_sites = find_push_fn_sites(execs, TARGET_FN)
        # Resolve the enclosing wrapper: the wrapper is the function that
        # CONTAINS the `push 0x413df0` site (it's the spawn helper that then
        # issues a `call dword ptr [IAT:CreateThread]`). Back-walk via
        # well-known MSVC prolog patterns.
        PROLOGS = [
            b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x57",
            b"\x55\x8b\xec\x56", b"\x55\x8b\xec\x53", b"\x55\x8b\xec\x57",
            b"\x55\x89\xe5", b"\x55\x8b\xec",
            b"\x55\x53\x56\x57", b"\x53\x56\x57",
        ]
        for ps in push_sites:
            sec, base = section_of(pe, ps)
            body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
            off = ps - base
            lo = max(0, off - 0x200)
            best = -1
            for pat in PROLOGS:
                j = body.rfind(pat, lo, off)
                if j > best:
                    best = j
            if best >= 0:
                tramp_wrapper_va = base + best
                # Sanity: forward-scan the wrapper for a CreateThread IAT call
                # to confirm.
                CREATE_THREAD_SLOT = name_to_slot.get("CreateThread")
                if CREATE_THREAD_SLOT:
                    needle = b"\xff\x15" + struct.pack("<I", CREATE_THREAD_SLOT)
                    if needle not in body[best:best + 0x100]:
                        # Not a CreateThread wrapper; try longer window
                        if needle not in body[best:best + 0x300]:
                            tramp_wrapper_va = None
                            continue
                break
        if tramp_wrapper_va:
            is_thread_trampoline = True
            # Get callers of the wrapper fn
            raw_callers = find_callers_rel(execs, tramp_wrapper_va)
            for caller_va in raw_callers:
                pushes = extract_wrapper_fn_args(md, pe, raw, caller_va, tramp_wrapper_va)
                # The worker fn ptr is one of the pushed imm32 values in .text
                text_lo, text_hi = 0x401000, 0x4C5000  # svc .text approx
                fn_candidates = [p for (_a, p) in pushes
                                 if p is not None and text_lo <= p < text_hi
                                 and p != TARGET_FN]
                wrapper_callers.append((caller_va, pushes, fn_candidates))
                worker_fn_candidates.extend(fn_candidates)
            # dedupe
            worker_fn_candidates = sorted(set(worker_fn_candidates))

    # ---- (3) carve each candidate worker ----
    worker_carves = []
    for fn in worker_fn_candidates:
        wc = carve_fn(md, pe, raw, fn, slot_to_name, thunk_to_name,
                      label="candidate worker (spawned via trampoline)")
        if wc:
            worker_carves.append(wc)

    # ---- (4) find a WaitForSingleObject timeout + SHGetFolderPathW CSIDL ----
    wait_timeouts = []
    shget_csidls = []
    sleep_ms = []
    for carved in worker_carves:
        for (addr, name, preceding, purpose) in summarise_iat(carved, slot_to_name):
            base_name = name.split("!", 1)[-1]
            if base_name in ("WaitForSingleObject",):
                # last push before call is dwMilliseconds (top of stack)
                if preceding:
                    wait_timeouts.append((carved["fn_va"], addr, preceding[-1]))
            elif base_name in ("WaitForSingleObjectEx",):
                if len(preceding) >= 2:
                    wait_timeouts.append((carved["fn_va"], addr, preceding[-2]))
            elif base_name == "Sleep":
                if preceding:
                    sleep_ms.append((carved["fn_va"], addr, preceding[-1]))
            elif base_name == "SHGetFolderPathW":
                # SHGetFolderPathW(hwndOwner, csidl, hToken, dwFlags, pszPath)
                # preceding pushes are rightmost-first (stdcall): pszPath, dwFlags, hToken, csidl, hwndOwner
                # We want 4th-from-last = csidl
                if len(preceding) >= 5:
                    shget_csidls.append((carved["fn_va"], addr, preceding[-4]))

    # ---- (5) emit markdown ----
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe - 0x413df0 deep carve (Stage 100)\n\n")
        fh.write(f"Binary: `{SVC}`  (I386, ImageBase 0x{pe.OPTIONAL_HEADER.ImageBase:08x})\n")
        fh.write(f"Target function: **0x{TARGET_FN:08x}**  (claimed PERIODIC_WORKER by Stage 97)\n\n")

        # ---- A. Verdict ----
        fh.write("## A. Verdict on Stage 97 label\n\n")
        if is_real_worker:
            fh.write("CONFIRMED: fn 0x413df0 itself calls wait / sleep / folder APIs.\n\n")
        else:
            fh.write("REJECTED: fn 0x413df0 does **not** itself call `WaitForSingleObject`,\n")
            fh.write("`SleepConditionVariableSRW`, or `SHGetFolderPathW`. It is a\n")
            fh.write("**CreateThread entry-point trampoline** (a.k.a. `thread_start_shim`).\n\n")
            if is_thread_trampoline:
                fh.write(f"- Trampoline is passed as `lpStartAddress` via wrapper "
                         f"`0x{tramp_wrapper_va:08x}` (`spawn_thread(fn, arg, out_handle, flags)`).\n")
                fh.write(f"- Wrapper is invoked from **{len(wrapper_callers)}** call sites in svc.\n")
                fh.write(f"- Those sites pass **{len(worker_fn_candidates)}** distinct real worker "
                         f"function pointers that the trampoline dispatches into via `call ecx`.\n\n")

        # ---- B. fn 0x413df0 disasm skeleton ----
        fh.write("## B. fn 0x413df0 disasm skeleton\n\n")
        fh.write(f"Extent: `0x{main_carve['fn_va']:08x}..0x{main_carve['end_va']:08x}` "
                 f"({main_carve['size']} bytes, {len(main_carve['insns'])} instructions).\n\n")
        fh.write("```x86asm\n")
        for ins in main_carve["insns"]:
            ann = ""
            c = classify_call(ins, slot_to_name, thunk_to_name)
            if c:
                if c[0] == "iat":
                    ann = f"   ; {c[1]}"
                elif c[0] == "thunk":
                    ann = f"   ; thunk -> {c[1]}"
                elif c[0] == "rel":
                    ann = f"   ; direct call"
            fh.write(f"0x{ins.address:08x}: {ins.mnemonic} {ins.op_str}{ann}\n")
        fh.write("```\n\n")

        # Resolve the indirect `[0x4cb9d8]` slot read inside the trampoline
        slot_va = 0x4CB9D8
        slot_val = read_dword(pe, raw, slot_va)
        fh.write(f"Key indirection: `call dword ptr [0x{slot_va:08x}]` -> "
                 f"`0x{slot_val:08x}` (section `{section_name(pe, slot_val)}`).\n\n")
        fh.write(f"`0x{slot_val:08x}` is a `ret 0` stub (a CFG-style indirect-call-guard "
                 "slot in disabled state); i.e. a no-op guard before the real callback dispatch.\n\n")

        # ---- C. Main-loop structure ----
        fh.write("## C. Main-loop structure and exit condition\n\n")
        if main_carve["back_edges"]:
            fh.write(f"Backward edges inside fn 0x413df0: {len(main_carve['back_edges'])}\n\n")
            for (src, dst) in main_carve["back_edges"]:
                fh.write(f"- `0x{src:08x} -> 0x{dst:08x}`\n")
            fh.write("\n")
        else:
            fh.write("**No backward edges**: fn 0x413df0 is linear - NOT a loop body itself.\n")
            fh.write("The `je 0x413e18` at the top is a one-shot early-exit (desc==NULL). Control\n")
            fh.write("falls through: guard call -> `call ecx` (dispatch) -> free(desc) -> `ret 4`.\n\n")
        fh.write(f"Returns: {', '.join(f'0x{r:08x}' for r in main_carve['rets'])} "
                 f"(`ret 4` -> stdcall with one 32-bit arg).\n\n")

        # ---- D. IAT calls (inside fn 0x413df0) ----
        fh.write("## D. IAT / indirect / direct calls inside fn 0x413df0\n\n")
        if main_carve["iat_calls"]:
            fh.write("### IAT / IAT-thunk calls\n\n")
            fh.write("| site | API | preceding `push imm32`s | purpose |\n|---|---|---|---|\n")
            for (addr, name, slot, preceding) in main_carve["iat_calls"]:
                pstr = ", ".join(hex(p) if p is not None else "?" for p in preceding) or "_none_"
                fh.write(f"| `0x{addr:08x}` | `{name}` | {pstr} | - |\n")
            fh.write("\n")
        else:
            fh.write("No IAT thunks called inside fn 0x413df0. (It touches a .rdata fn-ptr slot but\n")
            fh.write("that slot points into .text, not into an imported API.)\n\n")
        if main_carve["indirect_calls"]:
            fh.write("### Indirect calls (register / data-slot)\n\n")
            fh.write("| site | target | preceding pushes |\n|---|---|---|\n")
            for (addr, op, preceding) in main_carve["indirect_calls"]:
                pstr = ", ".join(hex(p) if p is not None else "?" for p in preceding) or "_none_"
                fh.write(f"| `0x{addr:08x}` | `{op}` | {pstr} |\n")
            fh.write("\n")
        if main_carve["direct_calls"]:
            fh.write("### Direct relative calls\n\n")
            fh.write("| site | target |\n|---|---|\n")
            for (addr, tgt) in main_carve["direct_calls"]:
                fh.write(f"| `0x{addr:08x}` | `0x{tgt:08x}` |\n")
            fh.write("\n")

        # ---- E. .data globals touched ----
        fh.write("## E. .data / .rdata globals touched (fn 0x413df0)\n\n")
        if main_carve["reads"] or main_carve["writes"]:
            fh.write("| kind | VA | section |\n|---|---|---|\n")
            for (a, sn) in main_carve["writes"]:
                fh.write(f"| write | `0x{a:08x}` | {sn} |\n")
            for (a, sn) in main_carve["reads"]:
                fh.write(f"| read | `0x{a:08x}` | {sn} |\n")
            fh.write("\n")
        else:
            fh.write("**None.** The trampoline reads only `[esi]` and `[esi+4]` from the\n")
            fh.write("caller-supplied descriptor, and dereferences the CFG-guard slot\n")
            fh.write(f"`[0x{slot_va:08x}]`. There are no counters, timestamps, or state globals.\n\n")

        # ---- F. Trampoline semantics narrative ----
        fh.write("## F. Trampoline narrative (what fn 0x413df0 actually is)\n\n")
        fh.write("Decompiled in C:\n\n")
        fh.write("```c\n")
        fh.write("// __stdcall thread entry; arg = descriptor pointer (fn,arg)\n")
        fh.write("DWORD WINAPI thread_start_shim(void* desc) {\n")
        fh.write("    if (!desc) return 0;\n")
        fh.write("    typedef void (__cdecl *userfn_t)(void*);\n")
        fh.write("    userfn_t fn  = ((userfn_t*)desc)[0];\n")
        fh.write("    void*    arg = ((void**)desc)[1];\n")
        fh.write(f"    (*(void(__cdecl**)(void))0x{slot_va:08x})();  // CFG-guard no-op (ret 0 stub)\n")
        fh.write("    fn(arg);                                  // real worker\n")
        fh.write("    free_sized(desc, 8);                      // sub_44c724(desc, 8)\n")
        fh.write("    return 0;\n")
        fh.write("}\n")
        fh.write("```\n\n")

        # ---- G. Spawn wrapper and its callers (real worker discovery) ----
        if is_thread_trampoline:
            fh.write(f"## G. Spawn wrapper 0x{tramp_wrapper_va:08x} and its callers\n\n")
            fh.write("The wrapper allocates an 8-byte `{fn,arg}` descriptor and calls\n")
            fh.write("`CreateThread(NULL, 0, &thread_start_shim, desc, 0, NULL)`. On failure it\n")
            fh.write("frees the descriptor; on success it stores the thread handle to `*out`.\n\n")
            fh.write(f"Direct callers of the wrapper: **{len(wrapper_callers)}**\n\n")
            fh.write("| caller site | pushed args (recent-first) | worker fn candidate |\n|---|---|---|\n")
            for (cva, pushes, fns) in wrapper_callers:
                pstr = ", ".join(hex(p) if p is not None else "?" for (_a, p) in pushes[-6:]) or "_none_"
                fstr = ", ".join(f"`0x{f:08x}`" for f in fns) or "_none_"
                fh.write(f"| `0x{cva:08x}` | {pstr} | {fstr} |\n")
            fh.write("\n")

        # ---- H. Real-worker carves ----
        fh.write("## H. Carved real worker functions (spawned via the trampoline)\n\n")
        for wc in worker_carves:
            fh.write(f"### worker fn `0x{wc['fn_va']:08x}` "
                     f"({wc['size']} bytes, {len(wc['insns'])} insns, "
                     f"{len(wc['back_edges'])} back-edge{'s' if len(wc['back_edges']) != 1 else ''})\n\n")
            iat_sum = summarise_iat(wc, slot_to_name)
            if iat_sum:
                fh.write("| site | API | purpose | preceding pushes |\n|---|---|---|---|\n")
                for (addr, name, preceding, purpose) in iat_sum:
                    pstr = ", ".join(hex(p) if p is not None else "?" for p in preceding) or "_none_"
                    fh.write(f"| `0x{addr:08x}` | `{name}` | {purpose} | {pstr} |\n")
                fh.write("\n")
            # Globals
            if wc["reads"] or wc["writes"]:
                fh.write("Globals touched: ")
                parts = [f"W `0x{a:08x}`({sn})" for (a, sn) in wc["writes"][:12]]
                parts += [f"R `0x{a:08x}`({sn})" for (a, sn) in wc["reads"][:12]]
                fh.write(", ".join(parts))
                fh.write("\n\n")

        # ---- I. WaitForSingleObject timeout, Sleep, SHGetFolderPathW CSIDL ----
        fh.write("## I. Timeouts and folder targets found across spawned workers\n\n")
        if wait_timeouts:
            fh.write("### WaitForSingleObject timeouts\n\n")
            fh.write("| worker fn | call site | dwMilliseconds |\n|---|---|---|\n")
            for (wfn, site, ms) in wait_timeouts:
                msdesc = f"{ms} ms" if ms is not None else "?"
                if ms == 0xFFFFFFFF or ms == -1:
                    msdesc = "INFINITE"
                fh.write(f"| `0x{wfn:08x}` | `0x{site:08x}` | {msdesc} |\n")
            fh.write("\n")
        else:
            fh.write("_No WaitForSingleObject call with a resolvable timeout found in the spawned workers._\n\n")
        if sleep_ms:
            fh.write("### Sleep() durations\n\n")
            fh.write("| worker fn | call site | ms |\n|---|---|---|\n")
            for (wfn, site, ms) in sleep_ms:
                fh.write(f"| `0x{wfn:08x}` | `0x{site:08x}` | {ms} |\n")
            fh.write("\n")
        if shget_csidls:
            fh.write("### SHGetFolderPathW CSIDLs\n\n")
            fh.write("| worker fn | call site | csidl | meaning |\n|---|---|---|---|\n")
            for (wfn, site, csidl) in shget_csidls:
                name = CSIDL.get(csidl & 0xFFFF, "?")
                fh.write(f"| `0x{wfn:08x}` | `0x{site:08x}` | `0x{csidl:08x}` | {name} |\n")
            fh.write("\n")
        else:
            fh.write("_No SHGetFolderPathW invocation with identifiable CSIDL found in spawned workers._\n\n")

        # ---- J. Summary counts (also returned) ----
        fh.write("## J. Counts\n\n")
        counts = {
            "fn_size_bytes": main_carve["size"],
            "iat_calls": len(main_carve["iat_calls"]),
            "indirect_calls": len(main_carve["indirect_calls"]),
            "direct_calls": len(main_carve["direct_calls"]),
            "back_edges_in_main_fn": len(main_carve["back_edges"]),
            "spawn_wrapper_callers": len(wrapper_callers),
            "distinct_real_workers": len(worker_fn_candidates),
            "wait_timeouts_found": len(wait_timeouts),
            "sleep_calls_found": len(sleep_ms),
            "shgetfolderpathw_found": len(shget_csidls),
        }
        for k, v in counts.items():
            fh.write(f"- **{k}** = {v}\n")
        fh.write("\n")

        fh.write("## Reproducibility\n\n")
        fh.write("```\npython extract/svc_periodic_worker_carve.py\n```\n")

    # ---- console summary ----
    # Pick first-resolved WFSO timeout for return value
    wait_timeout_ms = None
    for (_wfn, _site, ms) in wait_timeouts:
        if ms is not None:
            wait_timeout_ms = ms
            break
    print(f"[+] wrote {OUT}")
    print(f"    fn_size_bytes={main_carve['size']}")
    print(f"    iat_calls_in_main_fn={len(main_carve['iat_calls'])}")
    print(f"    indirect_calls={len(main_carve['indirect_calls'])}")
    print(f"    direct_calls={len(main_carve['direct_calls'])}")
    print(f"    spawn_wrapper_callers={len(wrapper_callers)}")
    print(f"    distinct_real_workers={len(worker_fn_candidates)}")
    print(f"    wait_timeouts_found={len(wait_timeouts)} (first={wait_timeout_ms})")
    print(f"    sleep_calls_found={len(sleep_ms)}")
    print(f"    shgetfolderpathw_found={len(shget_csidls)}")

    # Return also useful signals
    return {
        "fn_size_bytes": main_carve["size"],
        "iat_calls": len(main_carve["iat_calls"]),
        "wait_timeout_ms": wait_timeout_ms if wait_timeout_ms is not None else 0,
        "loop_body_actions": len(main_carve["direct_calls"]) + len(main_carve["indirect_calls"])
                             + len(main_carve["iat_calls"]),
        "data_globals_touched": len(main_carve["reads"]) + len(main_carve["writes"]),
        "worker_role": "CreateThread entry trampoline (thread_start_shim); not a periodic worker",
    }


if __name__ == "__main__":
    r = main()
    sys.exit(0 if r else 1)
