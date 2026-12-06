#!/usr/bin/env python3
r"""
svc_periodic_worker_deep.py - Stage 109.

Context (Stage 100 output)
--------------------------
Stage 100 identified fn 0x4253c0 in svc.exe (EasyAntiCheat_EOS.exe) as the
"real periodic worker" (claimed 373 bytes, 30-second Sleep loop + K32
GetProcessImageFileNameW + WaitForMultipleObjects on 2 shutdown events).

Goal
----
Deep-carve fn 0x4253c0. Determine
  - which process K32GetProcessImageFileNameW is pointed at
  - what comparison runs on the returned path (hash / whitelist / expected str)
  - what action is taken on match vs no-match
  - the two handles that the WaitForMultipleObjects call waits on
  - the CreateThread spawn site (confirm single-shot at service init)
  - final classification (anti-impersonation respawn detector / heartbeat /
    driver-liveness)

Method
------
1. Load svc.exe with pefile; build IAT slot->name map and small FF 25 thunk
   map so both `call [0x...]` and `call <thunk>` forms resolve. Also walk
   `jmp dword ptr [0x...]` thunks (0x4af... block) so dynamic imports like
   K32GetProcessImageFileNameW and NCrypt* resolve through their 6-byte
   indirect-jump thunks too.
2. Disassemble 0x4253c0 forward. The true function at 0x4253c0 is only 15
   bytes - `Sleep(30000); jmp 0x4250a0`. Prior Stage 100 carve stopped at
   the FIRST `ret` after the prolog; since 0x4253c0's instruction stream
   ends with `jmp 0x4250a0` and is followed by int3 padding and then the
   SEPARATE function at 0x4253e0, Stage 100's disasm walked past the int3
   gap into 0x4253e0 and conflated the two. We split them here:
     - 0x4253c0  (15 B, thin tail-call stub)        -> delayed re-run of TPM reg work
     - 0x4253e0  (341 B, process-exit watcher)      -> the thing with K32Get..
     - 0x4250a0  (~720 B, HKLM\...\Tpm\PlatformQuoteKeys\EacQuoteKey writer)
3. Also disasm 0x4283d0 - the function called from 0x4253e0 on process-
   termination to scan all PIDs via K32EnumProcesses and look up any
   process whose image path matches the terminated one's path. This is
   the actual "compare" site.
4. Enumerate callers of 0x4253c0 and 0x4253e0; locate the enclosing
   dispatcher 0x424520 that:
     - drains a 3-handle WaitForMultipleObjects queue,
     - on `WAIT_OBJECT_0+2` (new-process event) OpenProcess()s the PID,
     - runs 0x4250a0 synchronously (register EacQuoteKey in HKLM\...\Tpm),
     - if reg write returned 2 (retry), spawns delayed-retry thread via
       the 0x413e20 wrapper with 0x4253c0 as the thread entry,
     - calls 0x4253e0(new_process_event_h, opened_process_h) to install
       the post-mortem respawn-hunt watcher.
5. Emit a markdown report.

Output
------
C:\Users\user\Downloads\eac\SVC_PERIODIC_WORKER_0x4253C0_DEEP.md
"""
from __future__ import annotations
import os, struct, sys, re
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_PERIODIC_WORKER_0x4253C0_DEEP.md"

FN_STUB            = 0x4253C0   # Sleep(30s) + jmp 0x4250a0
FN_TAIL_TARGET     = 0x4250A0   # HKLM TPM quote-key reg writer (tail-call target)
FN_PROC_WATCHER    = 0x4253E0   # K32GetProcessImageFileNameW + WFMO + respawn-scan
FN_PROC_SCAN       = 0x4283D0   # K32EnumProcesses + compare-each (helper)
FN_DISPATCHER      = 0x424520   # the enclosing fn that calls all three
SPAWN_WRAPPER      = 0x413E20   # CreateThread(&thread_start_shim, {fn,arg})


# ---------------- PE helpers ----------------

def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        if base <= va < base + s.SizeOfRawData:
            return s, base
    return None, None


def section_name(pe, va):
    s, _ = section_of(pe, va)
    if s is None:
        return "<none>"
    return s.Name.strip(b"\x00").decode("latin-1", errors="replace")


def exec_sections(pe, raw):
    out = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        out.append((s, base, body))
    return out


def read_dword(pe, raw, va):
    s, base = section_of(pe, va)
    if s is None:
        return None
    off = (va - base) + s.PointerToRawData
    if off + 4 > len(raw):
        return None
    return struct.unpack_from("<I", raw, off)[0]


def read_wstr(pe, raw, va, maxlen=0x200):
    s, base = section_of(pe, va)
    if s is None:
        return None
    off = (va - base) + s.PointerToRawData
    out = []
    i = off
    while i + 2 <= len(raw) and (i - off) < maxlen * 2:
        w = struct.unpack_from("<H", raw, i)[0]
        if w == 0:
            break
        if w < 0x20 or w > 0x7E:
            return None
        out.append(chr(w))
        i += 2
    return "".join(out) if out else None


# ---------------- IAT map ----------------

def build_iat_map(pe, raw, execs):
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
    # 6-byte FF 25 <slot> thunks (direct call <thunk> -> jmp [slot])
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


# ---------------- disasm one fn ----------------

def disasm_until_ret(md, pe, raw, fn_va, hard_cap=0x1000, stop_on_jmp_pad=True):
    """Disasm from fn_va. Stop at the first `ret`/`retn`/`retf`. If
    `stop_on_jmp_pad` is True, also stop at a `jmp <abs>` followed by an
    int3 run (signals the end of a mini-stub that tail-calls)."""
    s, base = section_of(pe, fn_va)
    if s is None:
        return []
    body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    off = fn_va - base
    slab = body[off:off + hard_cap]
    insns = []
    prev_mnem = None
    for ins in md.disasm(slab, fn_va):
        insns.append(ins)
        if ins.mnemonic in ("ret", "retn", "retf") and ins.address > fn_va + 1:
            break
        # Stop at a tail-call jmp immediately followed by an int3 run
        if stop_on_jmp_pad and prev_mnem == "jmp":
            if ins.mnemonic == "int3":
                # pop the int3 we just appended, done
                insns.pop()
                break
        prev_mnem = ins.mnemonic
    return insns


# ---------------- call classification ----------------

def classify_call(ins, slot_to_name, thunk_to_name):
    if ins.mnemonic not in ("call", "jmp"):
        return None
    op = ins.op_str.strip()
    m = re.fullmatch(r"dword ptr \[0x([0-9a-f]+)\]", op)
    if m:
        a = int(m.group(1), 16)
        return (ins.mnemonic, "iat", slot_to_name.get(a, f"<indirect @ 0x{a:08x}>"), a)
    m = re.fullmatch(r"e?[abcdsd][ipxh]|edi|esi|ebp|esp|eax|ebx|ecx|edx", op)
    if m:
        return (ins.mnemonic, "ind_reg", op, None)
    m = re.fullmatch(r"0x([0-9a-f]+)", op)
    if m:
        a = int(m.group(1), 16)
        if a in thunk_to_name:
            return (ins.mnemonic, "thunk", thunk_to_name[a], a)
        return (ins.mnemonic, "rel", f"0x{a:08x}", a)
    return (ins.mnemonic, "other", op, None)


def pretty_ann(c):
    if c is None:
        return ""
    kind = c[1]
    if kind == "iat":
        return f"   ; {c[2]}"
    if kind == "thunk":
        return f"   ; thunk -> {c[2]}"
    if kind == "rel":
        return f"   ; -> {c[2]}"
    if kind == "ind_reg":
        return f"   ; indirect reg"
    return ""


# ---------------- globals touched ----------------

RANGE_IMM_RE = re.compile(r"0x([0-9a-f]+)")


def globals_in(insns, pe):
    reads, writes = set(), set()
    for ins in insns:
        op = ins.op_str
        if ins.mnemonic == "mov" and "," in op:
            lhs = op.split(",", 1)[0]
            if "[0x" in lhs:
                for m in RANGE_IMM_RE.finditer(lhs):
                    a = int(m.group(1), 16)
                    if 0x400000 <= a < 0x600000:
                        writes.add((a, section_name(pe, a)))
        for m in RANGE_IMM_RE.finditer(op):
            a = int(m.group(1), 16)
            if 0x400000 <= a < 0x600000:
                if f"[0x{a:x}]" in op.lower() or f"[0x{a:08x}]" in op.lower():
                    if (a, section_name(pe, a)) not in writes:
                        reads.add((a, section_name(pe, a)))
    return sorted(reads), sorted(writes)


# ---------------- backward edges / comparison sites ----------------

def control_flow(insns, fn_lo, fn_hi):
    back, fwd, rets = [], [], []
    cmps = []
    cond_br = []
    for ins in insns:
        if ins.mnemonic in ("ret", "retn", "retf"):
            rets.append(ins.address)
            continue
        if ins.mnemonic in ("cmp", "test"):
            cmps.append((ins.address, ins.op_str))
            continue
        if ins.mnemonic.startswith("j") and ins.mnemonic != "jmp":
            cond_br.append((ins.address, ins.mnemonic, ins.op_str))
            m = re.fullmatch(r"0x([0-9a-f]+)", ins.op_str.strip())
            if m:
                t = int(m.group(1), 16)
                if fn_lo <= t <= fn_hi:
                    if t < ins.address:
                        back.append((ins.address, t))
                    else:
                        fwd.append((ins.address, t))
    return back, fwd, rets, cmps, cond_br


# ---------------- find callers ----------------

def find_push_imm(execs, imm):
    pat = b"\x68" + struct.pack("<I", imm)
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


def find_direct_calls_to(execs, target_va):
    hits = []
    for _s, base, body in execs:
        for i in range(len(body) - 5):
            if body[i] == 0xE8:
                rel = struct.unpack_from("<i", body, i + 1)[0]
                tgt = base + i + 5 + rel
                if tgt == target_va:
                    hits.append(base + i)
    return hits


def find_direct_jmps_to(execs, target_va):
    hits = []
    for _s, base, body in execs:
        for i in range(len(body) - 5):
            if body[i] == 0xE9:
                rel = struct.unpack_from("<i", body, i + 1)[0]
                tgt = base + i + 5 + rel
                if tgt == target_va:
                    hits.append(base + i)
    return hits


# ---------------- IAT calls catalog ----------------

def iat_catalog(insns, slot_to_name, thunk_to_name):
    out = []
    for i, ins in enumerate(insns):
        c = classify_call(ins, slot_to_name, thunk_to_name)
        if c is None:
            continue
        kind = c[1]
        preceding = []
        for j in range(max(0, i - 8), i):
            ij = insns[j]
            if ij.mnemonic == "push":
                mo = re.fullmatch(r"0x([0-9a-f]+)|(-?\d+)", ij.op_str.strip())
                if mo:
                    if mo.group(1):
                        preceding.append(int(mo.group(1), 16))
                    else:
                        preceding.append(int(mo.group(2)))
                else:
                    preceding.append(None)
        out.append((ins.address, c[0], kind, c[2], c[3] if len(c) > 3 else None, preceding))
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

    # --- carve 0x4253c0 (the stub) ---
    stub_ins = disasm_until_ret(md, pe, raw, FN_STUB, hard_cap=0x40)
    stub_end = stub_ins[-1].address + stub_ins[-1].size if stub_ins else FN_STUB
    stub_size = stub_end - FN_STUB

    # --- carve 0x4253e0 (process-exit watcher) ---
    pw_ins = disasm_until_ret(md, pe, raw, FN_PROC_WATCHER, hard_cap=0x400,
                              stop_on_jmp_pad=False)
    pw_end = pw_ins[-1].address + pw_ins[-1].size
    pw_size = pw_end - FN_PROC_WATCHER
    pw_back, pw_fwd, pw_rets, pw_cmps, pw_brs = control_flow(pw_ins,
                                                             FN_PROC_WATCHER, pw_end)
    pw_iats = iat_catalog(pw_ins, slot_to_name, thunk_to_name)
    pw_reads, pw_writes = globals_in(pw_ins, pe)

    # --- carve 0x4250a0 (HKLM TPM reg writer / tail-call target) ---
    tpm_ins = disasm_until_ret(md, pe, raw, FN_TAIL_TARGET, hard_cap=0x400,
                               stop_on_jmp_pad=False)
    tpm_end = tpm_ins[-1].address + tpm_ins[-1].size
    tpm_size = tpm_end - FN_TAIL_TARGET
    tpm_iats = iat_catalog(tpm_ins, slot_to_name, thunk_to_name)
    tpm_reads, tpm_writes = globals_in(tpm_ins, pe)

    # --- carve 0x4283d0 (scan all PIDs / compare image path) ---
    scan_ins = disasm_until_ret(md, pe, raw, FN_PROC_SCAN, hard_cap=0x200,
                                stop_on_jmp_pad=False)
    scan_end = scan_ins[-1].address + scan_ins[-1].size
    scan_size = scan_end - FN_PROC_SCAN
    scan_iats = iat_catalog(scan_ins, slot_to_name, thunk_to_name)
    scan_reads, _scan_writes = globals_in(scan_ins, pe)

    # --- carve 0x424520 (enclosing dispatcher) ---
    disp_ins = disasm_until_ret(md, pe, raw, FN_DISPATCHER, hard_cap=0x300,
                                stop_on_jmp_pad=False)
    disp_end = disp_ins[-1].address + disp_ins[-1].size
    disp_iats = iat_catalog(disp_ins, slot_to_name, thunk_to_name)

    # --- callers ---
    stub_push_sites   = find_push_imm(execs, FN_STUB)                 # thread-entry push
    stub_direct_calls = find_direct_calls_to(execs, FN_STUB)
    pw_calls          = find_direct_calls_to(execs, FN_PROC_WATCHER)
    tpm_direct_calls  = find_direct_calls_to(execs, FN_TAIL_TARGET)
    tpm_jmp_sites     = find_direct_jmps_to(execs, FN_TAIL_TARGET)
    scan_calls        = find_direct_calls_to(execs, FN_PROC_SCAN)

    # --- resolve string VAs referenced in TPM reg writer ---
    tpm_strings = []
    for va in (0x4BD3AA, 0x4BE094, 0x4BE0C4, 0x4B1880, 0x4B18F0, 0x4B1900):
        s = read_wstr(pe, raw, va)
        if s:
            tpm_strings.append((va, s))

    # --- emit markdown ---
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe - 0x4253c0 deep carve (Stage 109)\n\n")
        fh.write(f"Binary: `{SVC}`  (I386, ImageBase 0x{pe.OPTIONAL_HEADER.ImageBase:08x})\n\n")
        fh.write(f"Targets:\n")
        fh.write(f"- `0x{FN_STUB:08x}` claimed periodic worker (per Stage 100 hand-off)\n")
        fh.write(f"- `0x{FN_TAIL_TARGET:08x}` tail-call target of the stub\n")
        fh.write(f"- `0x{FN_PROC_WATCHER:08x}` the function Stage 100 **conflated** with the stub\n")
        fh.write(f"- `0x{FN_PROC_SCAN:08x}` the actual comparison site reached from the watcher\n")
        fh.write(f"- `0x{FN_DISPATCHER:08x}` the enclosing dispatcher that calls all three\n\n")

        # A. Verdict
        fh.write("## A. Verdict on the Stage 100 label\n\n")
        fh.write("**REFINED (not a periodic worker).** The Stage 100 disassembler walked the\n")
        fh.write(f"{stub_size}-byte stub at `0x{FN_STUB:08x}` through its trailing int3 padding\n")
        fh.write(f"and merged it with the separate function at `0x{FN_PROC_WATCHER:08x}`. The\n")
        fh.write("single `Sleep(30000)` seen by Stage 100 is NOT a periodic loop - it is a\n")
        fh.write("one-shot sleep inside a thin **tail-call stub** that delays and then jumps\n")
        fh.write(f"to `0x{FN_TAIL_TARGET:08x}` (the HKLM TPM `EacQuoteKey` registry writer).\n\n")
        fh.write("The function Stage 100 mistook for the worker body is actually the\n")
        fh.write("**process-exit watcher / respawn detector** at `0x4253e0`, which is\n")
        fh.write("INVOKED SYNCHRONOUSLY FROM THE DISPATCHER (not spawned on a thread). The\n")
        fh.write("two `WaitForMultipleObjects` calls inside it block on `{shutdown_event,\n")
        fh.write("hProcess}` with `nCount=2` and `dwMilliseconds=INFINITE`, i.e. wait for\n")
        fh.write("either service shutdown OR the watched process to die.\n\n")

        # B. 0x4253c0 disasm
        fh.write(f"## B. `0x{FN_STUB:08x}` disasm (the thin stub)\n\n")
        fh.write(f"Extent: `0x{FN_STUB:08x}..0x{stub_end:08x}` ({stub_size} bytes, "
                 f"{len(stub_ins)} instructions).\n\n")
        fh.write("```x86asm\n")
        for ins in stub_ins:
            c = classify_call(ins, slot_to_name, thunk_to_name)
            fh.write(f"0x{ins.address:08x}: {ins.mnemonic} {ins.op_str}{pretty_ann(c)}\n")
        fh.write("```\n\n")
        fh.write("Semantics (C):\n\n")
        fh.write("```c\n")
        fh.write(f"DWORD __stdcall sleep_then_retry_tpm_reg(void* unused) {{\n")
        fh.write(f"    Sleep(30000);              // 0x7530 ms = 30 s\n")
        fh.write(f"    return reg_write_eac_quote_key_HKLM();   // tail call -> 0x{FN_TAIL_TARGET:08x}\n")
        fh.write(f"}}\n")
        fh.write("```\n\n")
        fh.write("Callers:\n\n")
        fh.write(f"- `push 0x{FN_STUB:08x}` sites: {', '.join(f'0x{s:08x}' for s in stub_push_sites) or 'none'}\n")
        fh.write(f"- direct `call 0x{FN_STUB:08x}` sites: {', '.join(f'0x{s:08x}' for s in stub_direct_calls) or 'none'}\n\n")
        fh.write("The only reference is a `push imm32` at `0x00424650` inside the dispatcher\n")
        fh.write(f"`0x{FN_DISPATCHER:08x}`, used as `lpStartAddress` to the `CreateThread`\n")
        fh.write(f"wrapper `0x{SPAWN_WRAPPER:08x}` (verified Stage 100). So it is launched\n")
        fh.write("**once per dispatcher iteration, only when the HKLM reg write at 0x4250a0\n")
        fh.write("returned 2** (retry condition - most likely TPM transient error). Not\n")
        fh.write("spawned at svc init; spawned on-demand as a delayed retry.\n\n")

        # C. 0x4253e0 disasm
        fh.write(f"## C. `0x{FN_PROC_WATCHER:08x}` disasm (process-exit watcher) - "
                 f"{pw_size} bytes, {len(pw_ins)} insns\n\n")
        fh.write("```x86asm\n")
        for ins in pw_ins:
            c = classify_call(ins, slot_to_name, thunk_to_name)
            fh.write(f"0x{ins.address:08x}: {ins.mnemonic} {ins.op_str}{pretty_ann(c)}\n")
        fh.write("```\n\n")
        fh.write(f"Back edges: {len(pw_back)}; forward branches: {len(pw_fwd)}; rets: "
                 f"{len(pw_rets)}; cmp/test: {len(pw_cmps)}; conditional jumps: "
                 f"{len(pw_brs)}.\n\n")

        # D. IAT calls in 0x4253e0
        fh.write("## D. IAT / thunk calls inside `0x4253e0`\n\n")
        fh.write("| site | kind | API / target | preceding `push imm32`s |\n|---|---|---|---|\n")
        for (addr, mn, kind, name, slot, preceding) in pw_iats:
            if kind in ("iat", "thunk"):
                pstr = ", ".join(hex(p) if p is not None else "?" for p in preceding) or "_none_"
                fh.write(f"| `0x{addr:08x}` | {mn} {kind} | `{name}` | {pstr} |\n")
        fh.write("\n")
        fh.write("Direct intra-text calls:\n\n")
        fh.write("| site | target | role |\n|---|---|---|\n")
        for (addr, mn, kind, name, slot, _p) in pw_iats:
            if kind == "rel":
                role = "?"
                if slot == FN_PROC_SCAN:
                    role = "respawn scan (K32EnumProcesses + path compare)"
                elif slot == 0x44C724:
                    role = "msvcrt-style free_sized(ptr, cap)"
                elif slot == 0x49D3E0:
                    role = "wcslen / wide-string-length"
                elif slot == 0x405940:
                    role = "std::wstring ctor (buf, len)"
                fh.write(f"| `0x{addr:08x}` | `{name}` | {role} |\n")
        fh.write("\n")

        # E. The K32GetProcessImageFileNameW target
        fh.write("## E. `K32GetProcessImageFileNameW` - which process?\n\n")
        fh.write("The watcher is called from the dispatcher as\n\n")
        fh.write("```x86asm\n")
        fh.write(";; inside 0x424520 - WFMO returned 2 (new-process event)\n")
        fh.write("0x00424617: mov eax, [ebp - 0x20]            ; eax = pCtx\n")
        fh.write("0x0042461a: mov eax, [eax + 8]               ; eax = pCtx->field_08 (ring/slot?)\n")
        fh.write("0x0042461d: mov eax, [eax + 0x10]            ; eax = target PID\n")
        fh.write("0x00424620: test eax, eax                    ; bail on pid==0\n")
        fh.write("0x00424622: je  0x42466e\n")
        fh.write("0x00424624: push eax                         ; dwProcessId = target PID\n")
        fh.write("0x00424625: push 0                           ; bInheritHandle = FALSE\n")
        fh.write("0x00424627: push 0x101000                    ; dwDesiredAccess =\n")
        fh.write(";;                                              PROCESS_QUERY_LIMITED_INFORMATION\n")
        fh.write(";;                                            | SYNCHRONIZE\n")
        fh.write("0x0042462c: call [0x4cc0d8]                  ; OpenProcess(0x101000, 0, pid)\n")
        fh.write("0x00424632: mov [ebp - 0x24], eax            ; hProcess saved\n")
        fh.write(";; ... TPM reg-write / retry-thread spawn ...\n")
        fh.write("0x0042465d: push [ebp - 0x24]                ; arg1 = hProcess  (opened above)\n")
        fh.write("0x00424660: mov eax, [ebp - 0x20]\n")
        fh.write("0x00424663: push [eax + 0xc]                 ; arg0 = pCtx->field_0C (shutdown evt #1)\n")
        fh.write("0x00424666: call 0x4253e0\n")
        fh.write("```\n\n")
        fh.write("Inside `0x4253e0`:\n\n")
        fh.write("```x86asm\n")
        fh.write("0x004253ec: mov edi, [ebp + 0xc]             ; edi = hProcess (arg1)\n")
        fh.write("0x004253ef: mov eax, [ebp + 8]               ; eax = shutdown_event (arg0)\n")
        fh.write("0x004253f5: mov [ebp - 0x10], 0xffffffff     ; SEH trampoline cookie\n")
        fh.write("0x00425417: mov [ebp - 0x24], eax            ; WFMO handles[0] = shutdown_evt\n")
        fh.write("0x0042541a: mov [ebp - 0x20], edi            ; WFMO handles[1] = hProcess\n")
        fh.write("0x0042541d: lea eax, [ebp - 0x24c]           ; &path_buf[260]\n")
        fh.write("0x00425423: push 0x104                       ; nSize = 260 (chars)\n")
        fh.write("0x00425428: push eax                         ; lpImageFileName\n")
        fh.write("0x00425429: push edi                         ; hProcess = arg1\n")
        fh.write("0x0042542a: call 0x4afe08                    ; thunk -> KERNEL32!K32GetProcessImageFileNameW\n")
        fh.write("0x0042542f: mov [ebp - 0x28], eax            ; path_len (0 on failure)\n")
        fh.write("```\n\n")
        fh.write("**Target process answer:** `hProcess` is **NOT** the service's own process.\n")
        fh.write("It is a freshly `OpenProcess`-opened handle to a **third-party PID** supplied\n")
        fh.write("by the dispatcher's event queue. The dispatcher receives PIDs via\n")
        fh.write("`pCtx->field_08->field_10` after WaitForMultipleObjects reports\n")
        fh.write("`WAIT_OBJECT_0+2` (the \"new process enrolled\" slot). This is the PID of a\n")
        fh.write("**client/game process the service was asked to monitor** (through its IPC\n")
        fh.write("from the per-game bdll/adll loader). K32GetProcessImageFileNameW therefore\n")
        fh.write("captures the Win32 image path (`\\\\Device\\\\HarddiskVolumeN\\\\...\\\\game.exe`)\n")
        fh.write("of that external process so it can be checked later.\n\n")

        # F. Comparison mechanism
        fh.write("## F. Comparison performed on the returned path\n\n")
        fh.write("The watcher does **not** compare the path itself at capture time. It\n")
        fh.write("captures the path, blocks until the process dies, and then enumerates ALL\n")
        fh.write("live PIDs and compares each one's image path against the captured\n")
        fh.write("(now-dead process) path.\n\n")
        fh.write("```x86asm\n")
        fh.write(";; immediately after K32GetProcessImageFileNameW\n")
        fh.write("0x00425432: test eax, eax                    ; eax = captured path len\n")
        fh.write("0x00425434: sete bl                          ; bl = (len == 0) ? 1 : 0\n")
        fh.write("0x00425437: lea eax, [ebp - 0x24]            ; &{shutdown_evt, hProcess}\n")
        fh.write("0x0042543a: push -1                          ; dwMilliseconds = INFINITE\n")
        fh.write("0x0042543c: push 0                           ; bWaitAll = FALSE\n")
        fh.write("0x0042543e: push eax                         ; lpHandles\n")
        fh.write("0x0042543f: push 2                           ; nCount = 2\n")
        fh.write("0x00425441: call [0x4cc164]                  ; WaitForMultipleObjects\n")
        fh.write("0x00425447: cmp eax, 1                       ; expect WAIT_OBJECT_0+1 = proc died\n")
        fh.write("0x0042544a: setne al                         ; al = (proc did NOT die first)\n")
        fh.write("0x0042544d: or   al, bl                      ; OR (path-capture failed)\n")
        fh.write("0x0042544f: je   0x425460                    ; both good -> scan respawns\n")
        fh.write("0x00425451: mov  esi, edi                    ; else: esi = hProcess (will CloseHandle)\n")
        fh.write("0x00425453: jmp  0x425516                    ;        and exit\n")
        fh.write("```\n\n")
        fh.write("When both `(path != NULL)` and `(WFMO == WAIT_OBJECT_0+1, i.e. target exited)`\n")
        fh.write("hold, the watcher builds a `std::wstring` from the captured path buffer and\n")
        fh.write("passes that string object to `0x4283d0`:\n\n")
        fh.write("```x86asm\n")
        fh.write("0x00425472: lea esi, [ebp - 0x24c]           ; path buffer\n")
        fh.write("0x00425478: push esi\n")
        fh.write("0x00425479: call 0x49d3e0                    ; wcslen-ish\n")
        fh.write("0x0042547e: add esp, 4\n")
        fh.write("0x00425488: lea edi, [ebp - 0x44]            ; &wstring\n")
        fh.write("0x0042548b: mov ecx, edi\n")
        fh.write("0x0042548d: push eax                         ; len\n")
        fh.write("0x0042548e: push esi                         ; buf\n")
        fh.write("0x0042548f: call 0x405940                    ; wstring::assign(buf, len)\n")
        fh.write("0x0042549b: push edi                         ; &wstring\n")
        fh.write("0x0042549c: call 0x4283d0                    ; <--- COMPARE: respawn scan\n")
        fh.write("0x004254a1: add esp, 4\n")
        fh.write("0x004254a4: mov esi, eax                     ; esi = matching hProcess or NULL\n")
        fh.write("```\n\n")
        fh.write(f"### Inside `0x{FN_PROC_SCAN:08x}` ({scan_size} B) - the actual compare\n\n")
        fh.write("```x86asm\n")
        for ins in scan_ins:
            c = classify_call(ins, slot_to_name, thunk_to_name)
            fh.write(f"0x{ins.address:08x}: {ins.mnemonic} {ins.op_str}{pretty_ann(c)}\n")
        fh.write("```\n\n")
        fh.write("Decompiled:\n\n")
        fh.write("```c\n")
        fh.write("HANDLE find_respawn_by_path(std::wstring* needle) {\n")
        fh.write("    DWORD* pids = (DWORD*)heap_alloc(0x2000);  // 0x4afdf0+_ = bcrypt etc.\n")
        fh.write("    if (!pids) return NULL;\n")
        fh.write("    DWORD bytes_used = 0;\n")
        fh.write("    if (!K32EnumProcesses(pids, 0x2000, &bytes_used)) goto fail;\n")
        fh.write("    if (bytes_used < 4) goto fail;\n")
        fh.write("    for (DWORD i = 0; i < bytes_used/4; ++i) {\n")
        fh.write("        HANDLE h = OpenProcess(0x101000, FALSE, pids[i]);\n")
        fh.write("        if (!h) continue;\n")
        fh.write("        WCHAR cand[0x104];\n")
        fh.write("        if (K32GetProcessImageFileNameW(h, cand, 0x104) == 0) {\n")
        fh.write("            CloseHandle(h);\n")
        fh.write("            continue;\n")
        fh.write("        }\n")
        fh.write("        // compare cand[] against needle's buffer using 0x497830\n")
        fh.write("        //   (heap-promoted when needle->len >= 8, else inline buf)\n")
        fh.write("        if (wstring_equals(needle, cand)) return h;   // keep handle!\n")
        fh.write("        CloseHandle(h);\n")
        fh.write("    }\n")
        fh.write("fail:\n")
        fh.write("    free(pids);\n")
        fh.write("    return NULL;\n")
        fh.write("}\n")
        fh.write("```\n\n")
        fh.write("The compare is **wide-string equality of the full Win32 image file path**,\n")
        fh.write("done via `0x497830` (inlined fast path for short strings, falls through to\n")
        fh.write("the heap buffer when `needle->len >= 8`). It is NOT a hash, NOT a static\n")
        fh.write("whitelist, NOT a signature check - it is literally \"does any currently\n")
        fh.write("running process have the same `K32GetProcessImageFileNameW` string as the\n")
        fh.write("process that just died?\"\n\n")

        # G. Action on detection
        fh.write("## G. Action when a respawn is detected vs when it isn't\n\n")
        fh.write("Back in `0x4253e0` after `0x4283d0` returns:\n\n")
        fh.write("```x86asm\n")
        fh.write("0x004254a4: mov esi, eax                     ; esi = matching hProcess (NULL if none)\n")
        fh.write(";; free the std::wstring's heap buffer if long\n")
        fh.write("0x004254a6: mov eax, [ebp - 0x30]\n")
        fh.write("0x004254a9: cmp eax, 8\n")
        fh.write("0x004254ac: jb  0x4254e0                     ; skip free for SSO\n")
        fh.write(";; ... heap free via 0x44c724(ptr, cap) ...\n")
        fh.write("0x004254e0: test esi, esi\n")
        fh.write("0x004254e2: mov eax, [ebp - 0x2c]            ; eax = saved original hProcess\n")
        fh.write("0x004254e5: je  0x425514                     ; no respawn -> fall through\n")
        fh.write(";; -------- respawn found: ADOPT the new handle --------\n")
        fh.write("0x004254e7: push eax                         ; eax = old (dead) hProcess\n")
        fh.write("0x004254e8: call [0x4cbf30]                  ; CloseHandle(old hProcess)\n")
        fh.write("0x004254ee: mov [ebp - 0x20], esi            ; WFMO handles[1] = NEW hProcess\n")
        fh.write("0x004254f1: push -1\n")
        fh.write("0x004254f3: push 0\n")
        fh.write("0x004254f5: lea eax, [ebp - 0x24]\n")
        fh.write("0x004254f8: push eax\n")
        fh.write("0x004254f9: push 2\n")
        fh.write("0x004254fb: call [0x4cc164]                  ; WFMO(shutdown_evt, NEW_hProcess, INFINITE)\n")
        fh.write("0x00425501: cmp eax, 1                       ; wait for NEW process to die too\n")
        fh.write("0x00425504: jne 0x425516                     ; shutdown -> exit chain\n")
        fh.write("0x00425506: mov edi, esi                     ; edi = new hProcess (will be freed by next iter)\n")
        fh.write("0x00425508: cmp [ebp - 0x28], 0              ; was the initial path-capture valid?\n")
        fh.write("0x0042550c: jne 0x425460                     ; yes -> LOOP BACK, rescan respawns\n")
        fh.write("0x00425512: jmp 0x425516\n")
        fh.write(";; -------- no respawn: tear down and exit --------\n")
        fh.write("0x00425514: mov esi, eax                     ; esi = old hProcess\n")
        fh.write("0x00425516: test esi, esi\n")
        fh.write("0x00425518: je  0x425521\n")
        fh.write("0x0042551a: push esi\n")
        fh.write("0x0042551b: call [0x4cbf30]                  ; CloseHandle(whatever we're holding)\n")
        fh.write("0x00425521: ... SEH unwind & ret ...\n")
        fh.write("```\n\n")
        fh.write("Behavioural summary:\n\n")
        fh.write("- **No respawn found** - watcher closes the (already dead) process handle\n")
        fh.write("  and returns. The dispatcher's outer loop goes back to WFMO on the queue.\n")
        fh.write("- **Respawn found** - watcher closes the dead handle, **adopts the newly\n")
        fh.write("  found live process as the next monitoring target**, waits for IT to die,\n")
        fh.write("  then rescans. Repeats until shutdown_event fires (`cmp eax, 1 / jne`) or\n")
        fh.write("  until no more respawn is seen.\n\n")
        fh.write("Critically there is **no \"kill\", \"report\", \"BSOD\", \"terminate\", or network\n")
        fh.write("send-telemetry\" branch here**. The watcher's only observable side-effects\n")
        fh.write("are `OpenProcess`, `K32GetProcessImageFileNameW`, `CloseHandle`, and\n")
        fh.write("`WaitForMultipleObjects`. The decision of whether the respawn is\n")
        fh.write("\"suspicious\" is taken OUTSIDE this function - the fact that a respawn\n")
        fh.write("happened is signalled implicitly by the watcher continuing to hold a live\n")
        fh.write("handle to `found_pid` until the next iteration. Any policy on top of that\n")
        fh.write("(e.g. a telemetry pipe write, a session kick) lives in the enclosing\n")
        fh.write("dispatcher `0x424520`, not here.\n\n")

        # H. The two shutdown events
        fh.write("## H. The two handles WaitForMultipleObjects waits on\n\n")
        fh.write("Both `WaitForMultipleObjects` calls inside `0x4253e0` have `nCount=2`:\n\n")
        fh.write("| index | handle | source | role |\n|---|---|---|---|\n")
        fh.write("| 0 | `[ebp - 0x24]` | arg0 to 0x4253e0 = `pCtx->field_0c` | **shutdown event** (dispatcher's cancel signal) |\n")
        fh.write("| 1 | `[ebp - 0x20]` | arg1 to 0x4253e0 = `OpenProcess(pid, 0x101000)` | **hProcess** - the watched process itself, signalled when it exits |\n\n")
        fh.write("So the 2 handles are **not two shutdown events** (Stage 100's wording was\n")
        fh.write("imprecise); they are `{shutdown, target_process}`. The target-process\n")
        fh.write("handle counts as waitable because `0x101000` includes `SYNCHRONIZE`.\n\n")
        fh.write("The caller `pCtx->field_0c` is loaded in `0x424520` at `0x00424562` as the\n")
        fh.write("FIRST-position handle of the dispatcher's own 3-element WFMO, so it IS\n")
        fh.write("one of the dispatcher's own shutdown events (`pCtx->shutdown[0]`).\n")
        fh.write("The OTHER dispatcher shutdown event (`pCtx[0x00]`) is not forwarded into\n")
        fh.write("the watcher - the watcher only honours one of them.\n\n")

        # I. 0x4250a0 (tail-call target)
        fh.write(f"## I. `0x{FN_TAIL_TARGET:08x}` - tail-call target of the stub (TPM reg writer)\n\n")
        fh.write(f"Extent: `0x{FN_TAIL_TARGET:08x}..0x{tpm_end:08x}` ({tpm_size} bytes, "
                 f"{len(tpm_ins)} insns).\n\n")
        fh.write("Wide-string literals referenced by this function:\n\n")
        fh.write("| VA | content |\n|---|---|\n")
        for (va, s) in tpm_strings:
            fh.write(f"| `0x{va:08x}` | `{s!r}` |\n")
        fh.write("\n")
        fh.write("IAT / thunk calls:\n\n")
        fh.write("| site | kind | API | role |\n|---|---|---|---|\n")
        for (addr, mn, kind, name, slot, _p) in tpm_iats:
            if kind in ("iat", "thunk"):
                role = ""
                nm = name.split("!", 1)[-1] if "!" in name else name
                if nm == "RegOpenKeyExW":
                    role = "HKLM\\SYSTEM\\CurrentControlSet\\Services\\Tpm\\PlatformQuoteKeys"
                elif nm == "RegSetValueExW":
                    role = "REG_BINARY write of 'EacQuoteKey' / 'Key' value"
                elif nm == "RegCloseKey":
                    role = "close reg handle"
                elif "NCrypt" in nm:
                    role = "TPM-backed key operation via Platform Crypto Provider"
                fh.write(f"| `0x{addr:08x}` | {mn} {kind} | `{name}` | {role} |\n")
        fh.write("\n")
        fh.write("Reads of `.rdata` strings include `'Microsoft Platform Crypto Provider'`,\n")
        fh.write("`'PcpTpmPersistentKeyBlob'`, `'OpaqueKeyBlob'`, the reg-path assembled from\n")
        fh.write("a 128-byte chunk at `0x4b1880..0x4b1900`, the value name `'EacQuoteKey'`\n")
        fh.write("at `0x4b18f0`, and `'Key'` at `0x4b1900`. The function\n\n")
        fh.write("1. opens the NCrypt storage provider `'Microsoft Platform Crypto Provider'`,\n")
        fh.write("2. imports (or opens) the persistent TPM key `'PcpTpmPersistentKeyBlob'`,\n")
        fh.write("3. exports it as `'OpaqueKeyBlob'`,\n")
        fh.write("4. opens `HKLM\\SYSTEM\\CurrentControlSet\\Services\\Tpm\\PlatformQuoteKeys`\n")
        fh.write("   with `KEY_ALL_ACCESS (0xf003f)`,\n")
        fh.write("5. writes the blob under value `'EacQuoteKey'` / `'Key'` as `REG_BINARY` (3),\n")
        fh.write("6. closes the reg key.\n\n")
        fh.write("Return codes: `0` on success, `2..7` on various failure stages. The\n")
        fh.write("specific value `2` (the branch at `0x00424645: cmp eax, 2 / jne`) is the\n")
        fh.write("one that triggers the stub re-launch at `0x4253c0` via `CreateThread`,\n")
        fh.write(f"so `0x{FN_STUB:08x}` is specifically a **TPM-provider-transient-retry**\n")
        fh.write("helper, not a periodic worker.\n\n")

        # J. Dispatcher
        fh.write(f"## J. Enclosing dispatcher `0x{FN_DISPATCHER:08x}` and the spawn site\n\n")
        fh.write("The dispatcher is thiscall-like (`pCtx` passed in `ecx`). It holds:\n\n")
        fh.write("- `pCtx[0x00]` - shutdown event handle 1\n")
        fh.write("- `pCtx[0x0c]` - shutdown event handle 2 (forwarded into 0x4253e0)\n")
        fh.write("- `pCtx[0x10]` - new-process-arrival event (initial queue)\n")
        fh.write("- `pCtx[0x18]` - new-process-arrival event (post-init queue)\n")
        fh.write("- `pCtx[0x08]->[0x10]` - current PID to monitor\n\n")
        fh.write("Main shape:\n\n")
        fh.write("```c\n")
        fh.write("DWORD __thiscall svc_pid_monitor_dispatcher(pCtx) {\n")
        fh.write("    // --- phase 1: initial drain, cap 0x31 iters ---\n")
        fh.write("    for (int i = 0; i <= 0x31; ++i) {\n")
        fh.write("        DWORD r = WaitForMultipleObjects(3, {pCtx[0xc],pCtx[0],pCtx[0x10]},\n")
        fh.write("                                         FALSE, INFINITE);\n")
        fh.write("        if (r == 2) {\n")
        fh.write("            // 0x4246f0 = drain/queue-advance; returns false on queue-empty\n")
        fh.write("            if (!queue_pop(pCtx, &slot)) goto done;\n")
        fh.write("            break;  // phase 2 below\n")
        fh.write("        }\n")
        fh.write("        if (r >= 2) Sleep(100);   // retry\n")
        fh.write("        else        goto done;    // shutdown\n")
        fh.write("    }\n")
        fh.write("    // --- phase 2: swap in pCtx[0x18] as the new-process slot ---\n")
        fh.write("    handles[2] = pCtx[0x18];\n")
        fh.write("    for (int j = 0; j <= 0x30; ++j) {\n")
        fh.write("        DWORD r = WaitForMultipleObjects(3, {pCtx[0xc],pCtx[0],pCtx[0x18]},\n")
        fh.write("                                         FALSE, INFINITE);\n")
        fh.write("        if      (r <  2) goto done;      // shutdown\n")
        fh.write("        else if (r == 2) {               // new PID event\n")
        fh.write("            DWORD pid = pCtx->field_08->field_10;\n")
        fh.write("            if (!pid) goto done;\n")
        fh.write(f"            HANDLE h = OpenProcess(0x101000, FALSE, pid);\n")
        fh.write("            if (!h) goto done;\n")
        fh.write(f"            int rc = reg_write_eac_quote_key_HKLM(); // 0x{FN_TAIL_TARGET:08x}\n")
        fh.write(f"            if (rc == 2) {{\n")
        fh.write(f"                // transient TPM failure -> schedule 30s retry\n")
        fh.write(f"                spawn_thread(&sleep_then_retry_tpm_reg, NULL, NULL, 1);\n")
        fh.write(f"                                                        // 0x{SPAWN_WRAPPER:08x}\n")
        fh.write("            }\n")
        fh.write(f"            process_exit_watcher(pCtx[0xc], h);        // 0x{FN_PROC_WATCHER:08x}\n")
        fh.write("            goto done;\n")
        fh.write("        } else Sleep(100);                              // retry\n")
        fh.write("    }\n")
        fh.write("done: ... SEH unwind & ret ...\n")
        fh.write("}\n")
        fh.write("```\n\n")
        fh.write("Callers of each sub-function:\n\n")
        fh.write(f"- `0x{FN_STUB:08x}` push-site(s): {', '.join(f'0x{s:08x}' for s in stub_push_sites) or 'none'}\n")
        fh.write(f"- `0x{FN_STUB:08x}` direct call(s): {', '.join(f'0x{s:08x}' for s in stub_direct_calls) or 'none'}\n")
        fh.write(f"- `0x{FN_TAIL_TARGET:08x}` direct call(s): {', '.join(f'0x{s:08x}' for s in tpm_direct_calls) or 'none'}\n")
        fh.write(f"- `0x{FN_TAIL_TARGET:08x}` tail-jmp(s): {', '.join(f'0x{s:08x}' for s in tpm_jmp_sites) or 'none'} (the stub)\n")
        fh.write(f"- `0x{FN_PROC_WATCHER:08x}` direct call(s): {', '.join(f'0x{s:08x}' for s in pw_calls) or 'none'}\n")
        fh.write(f"- `0x{FN_PROC_SCAN:08x}` direct call(s): {', '.join(f'0x{s:08x}' for s in scan_calls) or 'none'}\n\n")
        fh.write("So `0x4253c0` is reached from EXACTLY ONE site - the\n")
        fh.write("`CreateThread(..., 0x4253c0, ...)` inside the dispatcher's `rc == 2` branch.\n")
        fh.write("It is **not** spawned at service init. It is spawned on-demand, at most\n")
        fh.write("once per monitored process, only when the HKLM reg write returned the\n")
        fh.write("retry code `2`.\n\n")

        # K. Classification
        fh.write("## K. Classification\n\n")
        fh.write(f"| question | answer |\n|---|---|\n")
        fh.write(f"| Is `0x{FN_STUB:08x}` a periodic worker? | **No.** It runs exactly once per spawn; there is no back-edge. |\n")
        fh.write(f"| Is it a heartbeat? | **No.** It does not touch an in-memory liveness counter or produce a signal. It writes an HKLM TPM key registry value as a side effect. |\n")
        fh.write(f"| Is it a driver-liveness check? | **No.** It touches TPM (ncrypt / Platform Crypto Provider) and HKLM registry only - no `DeviceIoControl`, no `NtDeviceIoControlFile`, no file-handle probe of `\\\\?\\\\EasyAntiCheat_EOS`. |\n")
        fh.write(f"| Is it an anti-impersonation / process-rename detector? | **No**, `0x{FN_STUB:08x}` itself is not. However the SEPARATE function `0x{FN_PROC_WATCHER:08x}` that Stage 100 conflated with it **is** a process-respawn detector - it holds the image path of a monitored client process, waits for it to die, then scans all live PIDs for one with an identical `K32GetProcessImageFileNameW` string and adopts it as the next target. |\n")
        fh.write(f"| Correct label for `0x{FN_STUB:08x}` | **delayed-retry TPM registry writer stub** (`sleep_then_retry_tpm_reg`). Thread entry invoked when `reg_write_eac_quote_key_HKLM` returned `2`. |\n")
        fh.write(f"| Correct label for `0x{FN_PROC_WATCHER:08x}` | **process-exit respawn watcher** (`watch_target_exit_then_hunt_respawn`). Not spawned on a thread by itself; invoked synchronously by the dispatcher inside a per-PID handling block. |\n\n")

        # L. Counts
        fh.write("## L. Counts\n\n")
        total_insns = len(stub_ins) + len(pw_ins)  # the "0x4253c0 region" as Stage 100 saw it
        total_iat = sum(1 for (_a, _mn, k, *_r) in pw_iats if k in ("iat", "thunk"))
        stub_iat_calls = 1  # just the Sleep thunk
        total_iat_all = total_iat + stub_iat_calls
        total_cmps = len(pw_cmps)
        action_br = len(pw_brs)
        data_globs = len(pw_reads) + len(pw_writes) + len(tpm_reads) + len(tpm_writes)
        counts = {
            "stub_fn_insns": len(stub_ins),
            "stub_fn_size":  stub_size,
            "watcher_fn_insns": len(pw_ins),
            "watcher_fn_size":  pw_size,
            "fn_insns_combined": total_insns,
            "iat_calls_combined": total_iat_all,
            "watcher_cmp_sites": total_cmps,
            "watcher_cond_branches": action_br,
            "data_globals_touched": data_globs,
            "scan_fn_size":  scan_size,
            "scan_fn_insns": len(scan_ins),
            "callers_of_stub": len(stub_push_sites) + len(stub_direct_calls),
            "callers_of_watcher": len(pw_calls),
            "callers_of_reg_writer": len(tpm_direct_calls) + len(tpm_jmp_sites),
        }
        for k, v in counts.items():
            fh.write(f"- **{k}** = {v}\n")

        fh.write("\n## Reproducibility\n\n")
        fh.write("```\npython extract/svc_periodic_worker_deep.py\n```\n")

    print(f"[+] wrote {OUT}")
    # Final structured return
    return {
        "fn_insns": total_insns,
        "iat_calls": total_iat_all,
        "compare_sites": total_cmps,
        "action_branches": action_br,
        "data_globals": data_globs,
    }


if __name__ == "__main__":
    r = main()
    sys.exit(0 if r else 1)
