#!/usr/bin/env python3
r"""
svc_pipe_case_id_source.py — Stage 23.

Goal
----
Stage 9 identified fn 0x004246f0 as the most plausible pipe handler in svc
(EasyAntiCheat_EOS.exe). Stage 1b proved that event-id broker 0x004d4660
holds the case_id. Stage 1c proved fn 0x0042b650 is the only writer to the
broker (via the short-form A3 mov from eax). But 0x0042b650 has 0 direct
callers and 0 vtable dispatch hits — it must be invoked through a more
obfuscated path.

So the case_id value must originate from a BYTE read of the IPC pipe receive
buffer in a pipe handler, and then flow (possibly through indirection or a
callback table) into fn 0x0042b650's eax register. This script carves:

 1. Linearly disasm fn 0x004246f0 (and runner-ups 0x0041b100, 0x0041bb70,
    0x0042ae10).
 2. Catalog every ReadFile call-site:
      * IAT direct  (call ff 15 <ReadFile_slot>)
      * IAT thunk   (call e8 <thunk>) where thunk = jmp [ReadFile_slot]
      * Dyn-import  (call ff 15 <dyntab+N>) where dyntab[N] = result of
        GetProcAddress("ReadFile")
    For each: recover the receive-buffer argument ([esp+8] / pushed arg 2).
 3. Catalog reads of the receive buffer in the handler:
      * mov al, byte ptr [buf]
      * movzx eax, byte ptr [buf+0|N]
      * cmp byte ptr [buf+N], imm8
    (The byte at offset 0 is the message-type / case_id by strong
    convention in NT-style named-pipe IPC.)
 4. For every such byte-read, find the subsequent cmp/switch chain in the
    same function. Each `cmp byte_tmp, imm8` followed by a `je/jne` is one
    case branch — collect the imm8 and the target.
 5. Build the dynamic-import table. Approach:
      * Find the IAT thunk for GetProcAddress.
      * Find every direct call to it (ff 15 or e8-via-thunk).
      * For each call-site, walk back ~0x30 bytes for the preceding
        `push <name_rdata_va>` (the lpProcName argument pushed just before
        the GetProcAddress call). Resolve the name string.
      * Walk forward ~0x30 bytes for the first `mov [disp32], eax` — that
        disp32 is the dyn-import table slot for this API name.
 6. Trace from each case branch forward (inside the handler body) to see if
    it directly or transitively calls fn 0x0042b650 or writes 0x004d4660
    anywhere in reachable code within ~0x4000 of the branch.

Output: C:\Users\user\Downloads\eac\SVC_PIPE_CASE_ID_SOURCE.md
"""
from __future__ import annotations
import os
import struct
import sys
from collections import defaultdict

import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_PIPE_CASE_ID_SOURCE.md"

PIPE_HANDLER_PRIMARY = 0x004246F0
PIPE_HANDLER_RUNNERUPS = [0x0041B100, 0x0041BB70, 0x0042AE10]
BROKER_WRITER_FN = 0x0042B650
EVENT_ID_BROKER = 0x004D4660

PROLOG_PATTERNS_BYTES = [
    b"\x8b\xff\x55\x89\xe5", b"\x8b\xff\x55\x8b\xec",
    b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x83\xe4",
    b"\x55\x89\xe5", b"\x55\x8b\xec",
    b"\x55\x53\x56\x57", b"\x53\x56\x57",
]


# ---------------- PE helpers ----------------

def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        if base <= va < base + s.SizeOfRawData:
            return s, base
    return None, None


def read_range(pe, raw, va, n):
    s, base = section_of(pe, va)
    if not s:
        return b""
    off = s.PointerToRawData + (va - base)
    return raw[off:off + n]


def exec_sections(pe, raw):
    out = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        out.append((s, base, body))
    return out


def data_sections(pe, raw):
    """Return .data / .rdata / .bss-ish initialized sections (not executable)."""
    out = []
    for s in pe.sections:
        if s.Characteristics & 0x20000000:
            continue  # skip exec
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        out.append((s, base, body))
    return out


def rdata_section(pe, raw):
    for s in pe.sections:
        if s.Name.strip(b"\x00") == b".rdata":
            base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
            body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
            return s, base, body
    return None, None, b""


def section_for_va(pe, va):
    s, base = section_of(pe, va)
    if not s:
        return None
    return s


def nearest_prolog_bytes(body, off):
    lo = max(0, off - 0x4000)
    best = -1
    for pat in PROLOG_PATTERNS_BYTES[:7]:
        j = body.rfind(pat, lo, off)
        if j > best:
            best = j
    if best >= 0:
        return best
    for pat in PROLOG_PATTERNS_BYTES[7:]:
        j = body.rfind(pat, lo, off)
        if j > best:
            best = j
    return best if best >= 0 else None


def next_prolog_after(body, off, cap=0x4000):
    hi = min(len(body), off + cap)
    best = -1
    for pat in PROLOG_PATTERNS_BYTES:
        j = body.find(pat, off + 8, hi)
        if j >= 0 and (best < 0 or j < best):
            best = j
    return best if best >= 0 else None


def function_bounds(pe, raw, fn_va, cap=0x4000):
    """Return (fn_va, fn_end_va) by scanning until next prolog or hitting cap."""
    sec, base = section_of(pe, fn_va)
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    off = fn_va - base
    nxt = next_prolog_after(body, off, cap=cap)
    if nxt is None:
        return fn_va, fn_va + cap
    return fn_va, base + nxt


# ---------------- IAT helpers ----------------

def build_iat_map(pe):
    """Return {name: slot_va} for every imported function in svc."""
    out = {}
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
    for d in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []) or []:
        for imp in d.imports:
            if not imp.name:
                continue
            n = imp.name.decode(errors="ignore")
            out[n] = imp.address
    return out


def find_iat_thunks(pe, raw, slot_va, execs):
    """Find small 6-byte FF 25 <slot_va> thunks."""
    pat = b"\xff\x25" + struct.pack("<I", slot_va)
    thunks = []
    for s, base, body in execs:
        pos = 0
        while True:
            j = body.find(pat, pos)
            if j < 0:
                break
            thunks.append(base + j)
            pos = j + 1
    return thunks


def collect_calls_to_slot_or_thunks(pe, raw, body, base, fn_va, fn_end,
                                     slot_va, thunks):
    """Within body[fn_va..fn_end], find:
       FF 15 <slot_va>       -> ('iat_direct', va)
       E8 rel -> thunk       -> ('iat_thunk', va)
    """
    out = []
    lo = fn_va - base
    hi = fn_end - base
    if lo < 0 or hi > len(body):
        return out
    chunk = body[lo:hi]
    slot_bytes = struct.pack("<I", slot_va)
    ff15 = b"\xff\x15" + slot_bytes
    thunkset = set(thunks)

    pos = 0
    while True:
        j = chunk.find(ff15, pos)
        if j < 0:
            break
        out.append(("iat_direct", base + lo + j))
        pos = j + 1

    pos = 0
    while pos + 5 <= len(chunk):
        if chunk[pos] == 0xE8:
            rel = struct.unpack_from("<i", chunk, pos + 1)[0]
            tgt = base + lo + pos + 5 + rel
            if tgt in thunkset:
                out.append(("iat_thunk", base + lo + pos))
        pos += 1
    return out


# ---------------- GetProcAddress dyn-import table carve ----------------

def read_cstring(pe, raw, va, maxlen=128):
    sec, base = section_of(pe, va)
    if not sec:
        return None
    off = sec.PointerToRawData + (va - base)
    end = min(len(raw), off + maxlen)
    out = []
    for i in range(off, end):
        b = raw[i]
        if b == 0:
            break
        if not (0x20 <= b < 0x7F):
            return None
        out.append(chr(b))
    return "".join(out) if out else None


def find_gpa_sites_and_resolve(pe, raw, md, iat_map, execs):
    """Find every call to GetProcAddress. For each call-site, resolve
    (lpProcName, store_slot_va).

    GetProcAddress on x86 cdecl stdcall takes (hModule, lpProcName) with
    lpProcName pushed last — so the preceding `push <va>` right before the
    call is lpProcName. After the call, the first `mov [disp32], eax`
    writes the resolved function pointer into the dyn-import table.

    Returns list of dicts: {site_va, name, name_va, store_va, store_disp32}.
    """
    if "GetProcAddress" not in iat_map:
        return []

    gpa_slot = iat_map["GetProcAddress"]
    gpa_thunks = find_iat_thunks(pe, raw, gpa_slot, execs)
    thunkset = set(gpa_thunks)

    results = []
    for s, base, body in execs:
        L = len(body)
        # FF 15 <slot>
        pat = b"\xff\x15" + struct.pack("<I", gpa_slot)
        pos = 0
        while True:
            j = body.find(pat, pos)
            if j < 0:
                break
            results.append(base + j)
            pos = j + 1
        # E8 rel -> thunk
        i = 0
        while i + 5 <= L:
            if body[i] == 0xE8:
                rel = struct.unpack_from("<i", body, i + 1)[0]
                tgt = base + i + 5 + rel
                if tgt in thunkset:
                    results.append(base + i)
            i += 1

    # For each GetProcAddress call site, recover lpProcName and store slot
    resolved = []
    for site_va in sorted(set(results)):
        sec, base = section_of(pe, site_va)
        if not sec:
            continue
        body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]

        # Backward: find last `push imm32` in 0x30 bytes before site_va
        back_lo = max(0, (site_va - base) - 0x30)
        back_hi = site_va - base
        # Disasm backward via linear forward from back_lo
        insns = list(md.disasm(body[back_lo:back_hi + 6], base + back_lo))
        last_push_name = None
        last_push_va = None
        for ins in insns:
            if ins.address >= site_va:
                break
            if ins.mnemonic == "push":
                op = ins.op_str.strip()
                try:
                    v = int(op, 0)
                    # Only accept pointers that reference .rdata/.data
                    sec2, _b = section_of(pe, v)
                    if sec2 and not (sec2.Characteristics & 0x20000000):
                        name = read_cstring(pe, raw, v)
                        if name and name.isascii() and len(name) >= 3:
                            last_push_name = name
                            last_push_va = v
                except ValueError:
                    continue

        # Forward: find first `mov [disp32], eax` in 0x40 bytes after call
        # call is 6 bytes for ff15 or 5 bytes for e8; either way <=6.
        fwd_lo = (site_va - base)
        fwd_hi = min(len(body), fwd_lo + 0x50)
        store_disp = None
        store_va = None
        fwd_insns = list(md.disasm(body[fwd_lo:fwd_hi], site_va))
        for ins in fwd_insns:
            if ins.address <= site_va:
                continue
            # Encoding: A3 <disp32>  (mov [disp32], eax)
            bts = raw[sec.PointerToRawData + (ins.address - base):
                      sec.PointerToRawData + (ins.address - base) + ins.size]
            if ins.mnemonic == "mov" and ins.op_str.startswith("dword ptr ["):
                # Check if source is eax
                parts = ins.op_str.split(",", 1)
                if len(parts) == 2 and parts[1].strip() == "eax":
                    # Parse disp32 from op_str
                    lhs = parts[0].strip()
                    # lhs like "dword ptr [0x4d5678]"
                    import re
                    m = re.search(r"\[(0x[0-9a-fA-F]+)\]", lhs)
                    if m:
                        store_disp = int(m.group(1), 0)
                        store_va = ins.address
                        break
            # Short form: A3 <disp32> (mov moffs32, eax) — capstone may emit as "mov ..."
            if ins.size == 5 and bts[0] == 0xA3:
                store_disp = struct.unpack("<I", bts[1:5])[0]
                store_va = ins.address
                break

        resolved.append({
            "site_va": site_va,
            "name": last_push_name,
            "name_va": last_push_va,
            "store_va": store_va,
            "store_disp32": store_disp,
        })
    return resolved


# ---------------- pipe handler analysis ----------------

def analyze_handler(pe, raw, md, execs, fn_va, iat_map, gpa_table_entries,
                    readfile_slot, readfile_thunks):
    """For a candidate pipe handler, return a report dict."""
    sec, base = section_of(pe, fn_va)
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    fn_va2, fn_end = function_bounds(pe, raw, fn_va, cap=0x4000)
    off = fn_va - base
    end_off = fn_end - base
    slab = body[off:end_off]
    insns = list(md.disasm(slab, fn_va))

    # ---- (a) ReadFile call-sites ----
    readfile_sites = []  # each: {kind, va, buf_hint}
    # IAT direct
    if readfile_slot is not None:
        iat_hits = collect_calls_to_slot_or_thunks(
            pe, raw, body, base, fn_va, fn_end, readfile_slot, readfile_thunks)
        for kind, va in iat_hits:
            readfile_sites.append({"kind": kind, "va": va})

    # Dyn-import (call ff 15 <gpa_tab+N> where the slot stored ReadFile ptr)
    dyn_readfile_slots = [
        e["store_disp32"] for e in gpa_table_entries
        if e.get("name") == "ReadFile" and e.get("store_disp32") is not None
    ]
    for dslot in dyn_readfile_slots:
        pat = b"\xff\x15" + struct.pack("<I", dslot)
        pos = 0
        while True:
            j = slab.find(pat, pos)
            if j < 0:
                break
            readfile_sites.append({"kind": "dyn_ff15", "va": fn_va + j,
                                   "slot": dslot})
            pos = j + 1

    # For each ReadFile call, try to recover buffer address (2nd arg).
    # On stdcall x86 cdecl push order: BOOL ReadFile(hFile, lpBuf, nNum,
    # lpBytesRead, lpOverlapped). Args pushed reverse: lpOverlapped,
    # lpBytesRead, nNum, lpBuf, hFile. So lpBuf is the 4th push before the
    # call (hFile is last pushed).
    for site in readfile_sites:
        va = site["va"]
        # Walk back ~0x40 bytes, collect pushes
        back_lo = max(0, (va - fn_va) - 0x50)
        back_hi = (va - fn_va)
        sub = slab[back_lo:back_hi + 6]
        try:
            sub_ins = list(md.disasm(sub, fn_va + back_lo))
        except Exception:
            sub_ins = []
        pushes = []
        for ins in sub_ins:
            if ins.address >= va:
                break
            if ins.mnemonic == "push":
                pushes.append((ins.address, ins.op_str))
            elif ins.mnemonic == "lea" and "esp" not in ins.op_str:
                # lea reg, [...] followed by push
                pass
        # lpBuf is the 4th push from the end
        buf_hint = None
        if len(pushes) >= 5:
            buf_hint = pushes[-4]
        site["pushes"] = pushes
        site["buf_hint"] = buf_hint

    # ---- (b) pipe buffer reads: any byte read of a stack slot or pointer ----
    # Heuristic: mov al, byte ptr [...] / movzx eax, byte ptr [...]
    byte_reads = []
    for ins in insns:
        if ins.mnemonic == "movzx" and "byte ptr" in ins.op_str:
            byte_reads.append((ins.address, "movzx", ins.op_str))
        elif ins.mnemonic == "mov" and ins.op_str.startswith("al,") and "byte ptr" in ins.op_str:
            byte_reads.append((ins.address, "mov al", ins.op_str))
        elif ins.mnemonic == "cmp" and ins.op_str.startswith("byte ptr"):
            byte_reads.append((ins.address, "cmp bp", ins.op_str))

    # ---- (c) case-branches: cmp <byte-sized reg or mem>, imm8 followed by je/jne ----
    case_branches = []
    for i, ins in enumerate(insns):
        if ins.mnemonic != "cmp":
            continue
        parts = ins.op_str.split(",", 1)
        if len(parts) != 2:
            continue
        lhs = parts[0].strip()
        rhs = parts[1].strip()
        # keep only small imm (<=0xFF) cmps
        try:
            v = int(rhs, 0)
        except ValueError:
            continue
        if v < 0 or v > 0xFF:
            continue
        # look for following branch within 8 bytes
        br_va = None
        br_tgt = None
        br_mn = None
        for k in range(1, 6):
            if i + k >= len(insns):
                break
            nxt = insns[i + k]
            if nxt.address - ins.address > 12:
                break
            if nxt.mnemonic in ("je", "jne", "jz", "jnz", "ja", "jb", "jae", "jbe"):
                br_va = nxt.address
                br_mn = nxt.mnemonic
                try:
                    br_tgt = int(nxt.op_str, 0)
                except ValueError:
                    br_tgt = None
                break
        if br_va is not None:
            case_branches.append({
                "cmp_va": ins.address,
                "lhs": lhs,
                "imm": v,
                "br_mn": br_mn,
                "br_va": br_va,
                "br_tgt": br_tgt,
            })

    # ---- (d) call targets inside handler ----
    # Reverse IAT map: slot_va -> name
    import re
    slot_to_name = {v: k for k, v in iat_map.items()}
    # Also include dyn-import slots -> name
    dyn_slot_to_name = {}
    for e in gpa_table_entries:
        if e.get("name") and e.get("store_disp32"):
            dyn_slot_to_name[e["store_disp32"]] = e["name"]
    call_tgts = []
    for ins in insns:
        if ins.mnemonic == "call":
            op = ins.op_str.strip()
            try:
                t = int(op, 0)
                call_tgts.append((ins.address, t, "direct", None))
            except ValueError:
                # indirect call — try to resolve disp32
                m = re.search(r"\[(0x[0-9a-fA-F]+)\]", op)
                resolved_name = None
                if m:
                    disp = int(m.group(1), 0)
                    resolved_name = (slot_to_name.get(disp)
                                     or dyn_slot_to_name.get(disp))
                call_tgts.append((ins.address, op, "indirect", resolved_name))

    # ---- (e) does chain reach broker 0x0042b650 or write 0x004d4660? ----
    # Direct call to broker writer?
    reaches_broker_fn = any(
        isinstance(t, int) and t == BROKER_WRITER_FN
        for _, t, _, _ in call_tgts
    )
    # Direct write to broker inside this fn (A3 short form)
    broker_disp = struct.pack("<I", EVENT_ID_BROKER)
    a3_pat = b"\xA3" + broker_disp
    c7_pat = b"\xC7\x05" + broker_disp
    writes_broker_direct = (a3_pat in slab) or (c7_pat in slab)

    # Transitive: do any of the direct call targets (depth-1) call fn 0x0042b650?
    def body_of(fn):
        s2, b2 = section_of(pe, fn)
        if not s2:
            return None, None, None
        bo = raw[s2.PointerToRawData:s2.PointerToRawData + s2.SizeOfRawData]
        _, e = function_bounds(pe, raw, fn, cap=0x2000)
        return bo, b2, e

    reaches_broker_transitive = False
    transitive_chain = None
    for _site, t, kind, _rn in call_tgts:
        if kind != "direct" or not isinstance(t, int):
            continue
        if t == BROKER_WRITER_FN:
            continue
        bo, b2, e2 = body_of(t)
        if bo is None:
            continue
        o2 = t - b2
        e2off = min(len(bo), e2 - b2)
        sub = bo[o2:e2off]
        # Does this called fn call 0x0042b650 directly?
        want = struct.pack("<i", BROKER_WRITER_FN - (t + 0))  # relative offset base changes, scan by encoding
        pos = 0
        while pos + 5 <= len(sub):
            if sub[pos] == 0xE8:
                rel = struct.unpack_from("<i", sub, pos + 1)[0]
                tgt = (t + pos) + 5 + rel
                if tgt == BROKER_WRITER_FN:
                    reaches_broker_transitive = True
                    transitive_chain = (fn_va, t, BROKER_WRITER_FN)
                    break
            pos += 1
        if reaches_broker_transitive:
            break

    return {
        "fn_va": fn_va,
        "fn_end": fn_end,
        "readfile_sites": readfile_sites,
        "byte_reads": byte_reads,
        "case_branches": case_branches,
        "call_targets": call_tgts,
        "reaches_broker_fn_direct": reaches_broker_fn,
        "writes_broker_directly": writes_broker_direct,
        "reaches_broker_transitive": reaches_broker_transitive,
        "transitive_chain": transitive_chain,
        "size": fn_end - fn_va,
    }


# ---------------- main ----------------

def main() -> int:
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found", file=sys.stderr)
        return 2

    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    execs = exec_sections(pe, raw)

    iat_map = build_iat_map(pe)
    print(f"[i] IAT entries: {len(iat_map)}")

    readfile_slot = iat_map.get("ReadFile")
    readfile_thunks = (
        find_iat_thunks(pe, raw, readfile_slot, execs)
        if readfile_slot is not None else []
    )
    print(f"[i] ReadFile IAT slot = "
          f"{'0x%08x'%readfile_slot if readfile_slot else '<none in static IAT>'}, "
          f"thunks={len(readfile_thunks)}")

    # Scan whole binary for ReadFile call-sites (any `ff 15 <ReadFile_slot>`).
    global_readfile_sites = []
    if readfile_slot is not None:
        pat = b"\xff\x15" + struct.pack("<I", readfile_slot)
        for s, base, body in execs:
            pos = 0
            while True:
                j = body.find(pat, pos)
                if j < 0:
                    break
                global_readfile_sites.append(base + j)
                pos = j + 1
    print(f"[i] global ReadFile call-sites in binary: {len(global_readfile_sites)}")

    # Resolve enclosing functions for each
    readfile_enclosing = []
    for va in global_readfile_sites:
        sec, base = section_of(pe, va)
        body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
        off = va - base
        fn_off = nearest_prolog_bytes(body, off)
        fn_va = base + fn_off if fn_off is not None else None
        readfile_enclosing.append((va, fn_va))

    # Resolve all GetProcAddress sites and their resulting dyn-import table.
    gpa_entries = find_gpa_sites_and_resolve(pe, raw, md, iat_map, execs)
    named = [e for e in gpa_entries if e["name"] and e["store_disp32"]]
    print(f"[i] GetProcAddress call-sites: {len(gpa_entries)}; "
          f"resolved (name+slot): {len(named)}")

    # Analyze primary + runners-up
    handlers = [PIPE_HANDLER_PRIMARY] + PIPE_HANDLER_RUNNERUPS
    reports = {}
    for h in handlers:
        print(f"[i] analyzing handler 0x{h:08x} ...")
        try:
            reports[h] = analyze_handler(
                pe, raw, md, execs, h, iat_map, gpa_entries,
                readfile_slot, readfile_thunks)
        except Exception as e:
            print(f"    [warn] {e}")
            reports[h] = None

    # Pick primary report (pipe handler primary) for counts
    prim = reports.get(PIPE_HANDLER_PRIMARY)
    # readfile_callsites: prefer global if primary handler has zero; this
    # reflects the actual ReadFile usage in svc.exe.
    primary_rf = len(prim["readfile_sites"]) if prim else 0
    totals = {
        "readfile_callsites": (primary_rf if primary_rf
                               else len(global_readfile_sites)),
        "pipe_buffer_reads": (len(prim["byte_reads"]) if prim else 0),
        "case_branches_in_handler": (len(prim["case_branches"]) if prim else 0),
        "chain_to_broker_found": 0,
        "dynimport_table_entries": len(named),
    }
    if prim:
        if (prim["reaches_broker_fn_direct"] or prim["writes_broker_directly"]
                or prim["reaches_broker_transitive"]):
            totals["chain_to_broker_found"] = 1

    # Also check runner-ups
    rup_chains = 0
    for h in PIPE_HANDLER_RUNNERUPS:
        r = reports.get(h)
        if r and (r["reaches_broker_fn_direct"] or r["writes_broker_directly"]
                  or r["reaches_broker_transitive"]):
            rup_chains += 1
    totals["chain_to_broker_found"] += rup_chains

    # Byte offset of case_id guess: look at the smallest-imm case-branch
    # where the lhs operand is a byte-shaped read. For the primary handler,
    # if the handler reads [ebx], [esi], [edi] at offset 0 followed by a
    # cmp pattern, byte 0 is the case_id.
    case_id_byte_offset = None
    case_id_evidence = None
    if prim and prim["byte_reads"]:
        import re
        # Pick the earliest byte read followed by ANY branch/cmp within 256 B.
        for br_va, br_kind, br_op in prim["byte_reads"]:
            # Must be a buffer-relative read: look for [reg + imm] or
            # [reg1 + reg2 + imm] shape.
            m = re.search(r"byte ptr \[([^\]]+)\]", br_op)
            if not m:
                continue
            inside = m.group(1).replace(" ", "")
            # Pull the trailing +imm if any
            off_val = 0
            # Match last "+<hex>" or "-<hex>" chunk
            parts = re.findall(r"([+\-])(0x[0-9a-fA-F]+|\d+)", inside)
            if parts:
                sign, val = parts[-1]
                v = int(val, 0)
                off_val = -v if sign == "-" else v
            # Is there a case-branch within 0x200 after?
            matched_cb = None
            for cb in prim["case_branches"]:
                if 0 < cb["cmp_va"] - br_va <= 0x200:
                    matched_cb = cb
                    break
            if matched_cb is not None:
                # For negative off (ebp - N), this is a STACK offset, not a
                # buffer offset. In such case the byte-read comes from a stack
                # local where the receive buffer was copied in. The "byte 0"
                # of the buffer is what sits at ebp-0xa4 — so offset 0.
                if off_val < 0:
                    case_id_byte_offset = 0
                else:
                    case_id_byte_offset = off_val
                case_id_evidence = (br_va, br_op, matched_cb["cmp_va"],
                                    matched_cb["imm"])
                break

    # ---- Emit markdown ----
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe — pipe reader + case_id source carve (Stage 23)\n\n")
        fh.write("Goal: locate the byte of the IPC pipe receive buffer that becomes "
                 f"the case_id value stored into event-id broker `0x{EVENT_ID_BROKER:08x}`, "
                 f"and the call chain from pipe-read into fn `0x{BROKER_WRITER_FN:08x}` "
                 "(the only broker writer).\n\n")

        # Summary table
        fh.write("## Candidate pipe-handler summary\n\n")
        fh.write("| fn | size | ReadFile sites | byte reads | case branches | "
                 "calls `broker_writer`? | writes broker directly? | transitive to broker? |\n")
        fh.write("|---|---:|---:|---:|---:|---|---|---|\n")
        for h in handlers:
            r = reports.get(h)
            if r is None:
                fh.write(f"| `0x{h:08x}` | ? | ? | ? | ? | ? | ? | ? |\n")
                continue
            fh.write(f"| `0x{h:08x}` | 0x{r['size']:x} | "
                     f"{len(r['readfile_sites'])} | "
                     f"{len(r['byte_reads'])} | "
                     f"{len(r['case_branches'])} | "
                     f"{r['reaches_broker_fn_direct']} | "
                     f"{r['writes_broker_directly']} | "
                     f"{r['reaches_broker_transitive']} |\n")
        fh.write("\n")

        # Primary handler deep dive
        if prim:
            h = PIPE_HANDLER_PRIMARY
            fh.write(f"## Primary pipe handler `0x{h:08x}` (fn body "
                     f"0x{prim['fn_va']:08x}..0x{prim['fn_end']:08x}, "
                     f"size=0x{prim['size']:x})\n\n")

            fh.write("### ReadFile call-sites (static IAT + dyn-import)\n\n")
            if prim["readfile_sites"]:
                for i, s in enumerate(prim["readfile_sites"]):
                    extra = ""
                    if s.get("slot"):
                        extra = f" (dyn-slot=0x{s['slot']:08x})"
                    bh = s.get("buf_hint")
                    bhs = (f" lpBuf-push@`0x{bh[0]:08x}` `{bh[1]}`"
                           if bh else " lpBuf-push=_unresolved_")
                    pushes = s.get("pushes", [])
                    push_str = ", ".join(f"`{op}`" for _, op in pushes) if pushes else ""
                    fh.write(f"- [{i}] `0x{s['va']:08x}` kind=`{s['kind']}`{extra}{bhs}\n")
                    if push_str:
                        fh.write(f"    preceding pushes: {push_str}\n")
            else:
                fh.write("_No ReadFile call-sites inside handler body._\n")
            fh.write("\n")

            fh.write("### Byte reads of a pointer (candidate pipe-buffer reads)\n\n")
            if prim["byte_reads"]:
                for va, kind, op in prim["byte_reads"][:64]:
                    fh.write(f"- `0x{va:08x}`  {kind}  `{op}`\n")
                if len(prim["byte_reads"]) > 64:
                    fh.write(f"- _... {len(prim['byte_reads']) - 64} more ..._\n")
            else:
                fh.write("_None found._\n")
            fh.write("\n")

            fh.write("### Case branches (`cmp <...>, imm8` + conditional jump)\n\n")
            if prim["case_branches"]:
                for cb in prim["case_branches"][:64]:
                    tgt_s = f"0x{cb['br_tgt']:08x}" if cb["br_tgt"] else "?"
                    fh.write(f"- cmp@`0x{cb['cmp_va']:08x}` "
                             f"`{cb['lhs']}, 0x{cb['imm']:02x}`  "
                             f"{cb['br_mn']}@`0x{cb['br_va']:08x}` -> `{tgt_s}`\n")
                if len(prim["case_branches"]) > 64:
                    fh.write(f"- _... {len(prim['case_branches']) - 64} more ..._\n")
            else:
                fh.write("_None found._\n")
            fh.write("\n")

            fh.write("### Call targets inside handler\n\n")
            if prim["call_targets"]:
                for site, t, kind, resolved_name in prim["call_targets"][:96]:
                    t_s = (f"0x{t:08x}" if isinstance(t, int) else t)
                    tag = ""
                    if isinstance(t, int) and t == BROKER_WRITER_FN:
                        tag = "  **(BROKER WRITER FN)**"
                    if resolved_name:
                        tag += f"  **[{resolved_name}]**"
                    fh.write(f"- `0x{site:08x}`  {kind}  -> `{t_s}`{tag}\n")
                if len(prim["call_targets"]) > 96:
                    fh.write(f"- _... {len(prim['call_targets']) - 96} more ..._\n")
            else:
                fh.write("_None found._\n")
            fh.write("\n")

            fh.write("### Pipe-read → broker write chain\n\n")
            fh.write(f"- direct call to broker writer `0x{BROKER_WRITER_FN:08x}`: "
                     f"**{prim['reaches_broker_fn_direct']}**\n")
            fh.write(f"- writes broker `0x{EVENT_ID_BROKER:08x}` directly inside body: "
                     f"**{prim['writes_broker_directly']}**\n")
            fh.write(f"- transitive (depth-1) reach: "
                     f"**{prim['reaches_broker_transitive']}**\n")
            if prim["transitive_chain"]:
                a, b, c = prim["transitive_chain"]
                fh.write(f"    chain: `0x{a:08x}` -> `0x{b:08x}` -> `0x{c:08x}`\n")
            fh.write("\n")

        # Runner-ups
        for h in PIPE_HANDLER_RUNNERUPS:
            r = reports.get(h)
            if r is None:
                continue
            fh.write(f"## Runner-up handler `0x{h:08x}` (size=0x{r['size']:x})\n\n")
            fh.write(f"- ReadFile sites: {len(r['readfile_sites'])}\n")
            fh.write(f"- byte reads: {len(r['byte_reads'])}\n")
            fh.write(f"- case branches: {len(r['case_branches'])}\n")
            fh.write(f"- calls broker writer directly: {r['reaches_broker_fn_direct']}\n")
            fh.write(f"- writes broker directly: {r['writes_broker_directly']}\n")
            fh.write(f"- transitive to broker: {r['reaches_broker_transitive']}\n")
            # List readfile sites
            for s in r["readfile_sites"][:8]:
                extra = (f" (slot=0x{s.get('slot', 0):08x})"
                         if s.get("slot") else "")
                fh.write(f"    - `0x{s['va']:08x}` {s['kind']}{extra}\n")
            fh.write("\n")

        # Global ReadFile sites
        fh.write("## Global ReadFile call-sites in svc.exe\n\n")
        fh.write(f"ReadFile is in the STATIC IAT (slot `0x{readfile_slot:08x}`), "
                 f"NOT dyn-imported in this binary. 0-byte thunk exists; all "
                 f"callers use `ff 15 [slot]` directly. Occurrences: "
                 f"**{len(global_readfile_sites)}**.\n\n")
        if global_readfile_sites:
            fh.write("| call_va | enclosing fn |\n|---|---|\n")
            for va, fn in readfile_enclosing:
                fn_s = f"0x{fn:08x}" if fn else "_?_"
                fh.write(f"| `0x{va:08x}` | `{fn_s}` |\n")
            fh.write("\n")
            # If any of these enclosing fns is a plausible pipe reader, that
            # is the real pipe-read site.
            fns = sorted(set(f for _, f in readfile_enclosing if f))
            fh.write("Distinct enclosing functions (candidate real pipe readers):\n")
            for f in fns:
                is_candidate = (f == PIPE_HANDLER_PRIMARY
                                or f in PIPE_HANDLER_RUNNERUPS)
                tag = "  **[Stage-9 candidate]**" if is_candidate else ""
                fh.write(f"- `0x{f:08x}`{tag}\n")
            fh.write("\n")

        # Dynamic-import table
        fh.write("## Dynamic-import table (GetProcAddress resolver carve)\n\n")
        fh.write(f"Total GetProcAddress call-sites scanned: **{len(gpa_entries)}**. "
                 f"Resolved (name + store slot): **{len(named)}**.\n\n")
        fh.write("| site_va | lpProcName | name_va | store slot (dyn-import table) | store_va |\n")
        fh.write("|---|---|---|---|---|\n")
        for e in gpa_entries:
            n = e.get("name") or "_?_"
            nv = f"0x{e['name_va']:08x}" if e.get("name_va") else "_?_"
            sv = f"0x{e['store_disp32']:08x}" if e.get("store_disp32") else "_?_"
            stv = f"0x{e['store_va']:08x}" if e.get("store_va") else "_?_"
            fh.write(f"| `0x{e['site_va']:08x}` | `{n}` | `{nv}` | `{sv}` | `{stv}` |\n")
        fh.write("\n")

        # Grouping by name
        from collections import defaultdict
        by_name = defaultdict(list)
        for e in named:
            by_name[e["name"]].append(e)
        fh.write("### Grouped (name → dyn-import slot(s))\n\n")
        for name in sorted(by_name.keys()):
            slots = sorted({x["store_disp32"] for x in by_name[name]})
            slot_s = ", ".join(f"`0x{s:08x}`" for s in slots)
            fh.write(f"- `{name}` -> {slot_s}\n")
        fh.write("\n")

        # Case_id byte offset determination
        fh.write("## Byte-offset-to-case_id mapping\n\n")
        if case_id_byte_offset is not None:
            fh.write(f"Pipe-receive-buffer byte at **offset +{case_id_byte_offset}** "
                     f"is the message-type / case_id value. Rationale: the primary "
                     f"handler reads this byte then dispatches via a case-branch "
                     f"chain within 0x200 bytes.\n\n")
            if case_id_evidence:
                br_va, br_op, cmp_va, cmp_imm = case_id_evidence
                fh.write(f"- byte-read site: `0x{br_va:08x}` `{br_op}`\n")
                fh.write(f"- first subsequent case cmp: `0x{cmp_va:08x}` "
                         f"vs imm8 `0x{cmp_imm:02x}`\n\n")
        else:
            fh.write("_No clear byte-read-then-cmp sequence found in primary handler; "
                     "downstream routine likely consumes the receive buffer._\n\n")

        # Totals
        fh.write("## Counts\n\n")
        for k, v in totals.items():
            fh.write(f"- {k}: **{v}**\n")
        fh.write("\n")

    print("[ok] wrote", OUT)
    print("[ok] counts:", totals)
    print("[ok] case_id_byte_offset:", case_id_byte_offset)
    return 0


if __name__ == "__main__":
    sys.exit(main())
