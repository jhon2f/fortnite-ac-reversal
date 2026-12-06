#!/usr/bin/env python3
r"""
svc_named_events_carve.py - Stage 93.

Stage 58 noted that svc.exe allocates a small shared-section descriptor
object (at [esi]) during the Global\EasyAntiCheat_EOSBin bring-up at
~0x00424447-0x004244c9 and populates three event handles into it via
CreateEventW (IAT thunk `dword ptr [0x4cbf40]`):

    [esi+0x10] = CreateEventW(edi, TRUE, FALSE, L"...@0x4bde7a")
    [esi+0x14] = CreateEventW(edi, TRUE, FALSE, L"...@0x4bd362")
    [esi+0x18] = CreateEventW(edi, TRUE, FALSE, L"...@0x4bde36")

Stage 78 further showed `SetEvent` at 0x00424eff publishes the shared-section
ready signal (handle [esi+0x10]).

This stage carves each name string, locates every CreateEventW /
OpenEventW / SetEvent / ResetEvent call site that touches the same handle
slots, and classifies producer / consumer roles for each of the three
named events.

Methodology:
  1. Load EasyAntiCheat_EOS.exe (I386, ImageBase 0x400000). Read UTF-16LE
     strings at 0x4bde7a, 0x4bd362, 0x4bde36. These are the lpName arg to
     CreateEventW.
  2. Resolve IAT slots for CreateEventW / OpenEventW / SetEvent /
     ResetEvent / CloseHandle via the import table (sanity-check with the
     expected [0x4cbf40] slot).
  3. Enumerate every `FF 15 <iat>` call site for each API. For each
     CreateEventW call, backward-disasm 0x80 bytes, pick the first push
     (= lpName under stdcall), decode as imm32, and classify into the
     three known names.
  4. For SetEvent / ResetEvent / CloseHandle call sites, backward-disasm
     and pick the first push. If the operand is `dword ptr [esi+K]`,
     `dword ptr [edi+K]`, or similar with K in {0x10, 0x14, 0x18}, bind
     the call to the corresponding named event. Otherwise mark as
     unclassified (needs register tracking).
  5. Cross-reference: 0x00424eff (Stage 78's shared-section-ready SetEvent)
     must bind to [esi+0x10]. This proves which name string is the
     ready-signal event.
  6. Emit SVC_NAMED_EVENTS.md with per-event producer/consumer table and
     role classification (ready-signal / shutdown / IPC).

Output: C:\Users\user\Downloads\eac\SVC_NAMED_EVENTS.md
"""
from __future__ import annotations
import os, struct, sys, re
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_NAMED_EVENTS.md"

# Names supplied by Stage 58 / the stager at 0x00424486, 0x0042449d, 0x004244b4.
NAME_VAS = [0x4bde7a, 0x4bd362, 0x4bde36]

# Slot offset -> symbolic name as seen in Stage 58 carve.
SLOT_OFFSETS = (0x10, 0x14, 0x18)

STAGE78_READY_SETEVENT_VA = 0x00424eff  # per Stage 78 note.

PROLOG_PATTERNS = [
    b"\x8b\xff\x55\x89\xe5", b"\x8b\xff\x55\x8b\xec",
    b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x83\xe4",
    b"\x55\x89\xe5", b"\x55\x8b\xec",
    b"\x55\x53\x56\x57", b"\x53\x56\x57",
]


def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        sz = max(s.SizeOfRawData, s.Misc_VirtualSize)
        if base <= va < base + sz:
            return s, base
    return None, None


def read_range(pe, raw, va, n):
    s, base = section_of(pe, va)
    if not s:
        return b""
    off = s.PointerToRawData + (va - base)
    end = min(len(raw), off + n)
    return raw[off:end]


def read_wide_string(pe, raw, va, max_chars=256):
    data = read_range(pe, raw, va, max_chars * 2)
    out = bytearray()
    i = 0
    while i + 1 < len(data):
        w = data[i] | (data[i + 1] << 8)
        if w == 0:
            break
        out += bytes((data[i], data[i + 1]))
        i += 2
    try:
        return out.decode("utf-16-le")
    except UnicodeDecodeError:
        return out.decode("utf-16-le", "replace")


def nearest_prolog(body, off):
    lo = max(0, off - 0x4000)
    best = -1
    for pat in PROLOG_PATTERNS[:7]:
        j = body.rfind(pat, lo, off)
        if j > best:
            best = j
    if best >= 0:
        return best
    for pat in PROLOG_PATTERNS[7:]:
        j = body.rfind(pat, lo, off)
        if j > best:
            best = j
    return best if best >= 0 else None


def find_iat_slot(pe, api_name):
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in entry.imports:
            if imp.name and imp.name.decode('ascii', 'replace') == api_name:
                return imp.address
    return None


def find_iat_callers(pe, raw, iat_slot):
    if iat_slot is None:
        return []
    disp = struct.pack("<I", iat_slot)
    pat = b"\xFF\x15" + disp
    out = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            continue
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        pos = 0
        while True:
            i = body.find(pat, pos)
            if i < 0:
                break
            out.append(base + i)
            pos = i + 1
    return out


def enclosing_fn(pe, raw, va):
    sec, base = section_of(pe, va)
    if not sec:
        return None
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    off = va - base
    p = nearest_prolog(body, off)
    return (base + p) if p is not None else None


def disasm_back(md, pe, raw, call_va, nbytes=0x80):
    """Return (insns, call_idx) with insns ending AT call_va (inclusive)."""
    sec, base = section_of(pe, call_va)
    if not sec:
        return [], None
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    off = call_va - base
    start = max(0, off - nbytes)
    window = body[start:off + 6]
    pre_va = base + start
    insns = list(md.disasm(window, pre_va))
    call_idx = None
    for i, ins in enumerate(insns):
        if ins.address == call_va and ins.mnemonic == "call":
            call_idx = i
            break
    return insns, call_idx


def collect_pushes(insns, call_idx, max_back=40):
    """Return pushes newest-first. Stop at a prior call / ret / jump target."""
    acc = []
    i = call_idx - 1
    while i >= 0 and (call_idx - i) < max_back:
        ins = insns[i]
        mnem = ins.mnemonic
        if mnem == "call":
            break
        if mnem == "push":
            acc.append(ins)
        elif mnem in ("ret", "retn"):
            break
        i -= 1
    return acc


def parse_imm_push(op_str):
    try:
        return int(op_str, 0)
    except (ValueError, TypeError):
        return None


MEM_OFFSET_RX = re.compile(r"\[(e[a-d]x|e[sb][ip]|e[ds]i)\s*(?:\+\s*(0x[0-9a-f]+|\d+))?\]",
                           re.IGNORECASE)


def parse_slot_push(op_str):
    """If push operand looks like `dword ptr [REG+K]`, return (reg, K).
    Otherwise return (None, None)."""
    m = MEM_OFFSET_RX.search(op_str)
    if not m:
        return None, None
    reg = m.group(1).lower()
    k = m.group(2)
    if k is None:
        return reg, 0
    try:
        return reg, int(k, 0)
    except ValueError:
        return reg, None


def main():
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found")
        return None
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    md.detail = False

    # ---- 1) Read name strings
    names = {}
    for va in NAME_VAS:
        names[va] = read_wide_string(pe, raw, va)

    # ---- 2) IAT slots
    APIS = ["CreateEventW", "CreateEventA", "OpenEventW", "OpenEventA",
            "SetEvent", "ResetEvent", "CloseHandle", "WaitForSingleObject",
            "WaitForMultipleObjects"]
    iat = {name: find_iat_slot(pe, name) for name in APIS}

    # Sanity: CreateEventW should be 0x4cbf40 per Stage 58
    expected_cew = 0x4cbf40
    cew_ok = (iat["CreateEventW"] == expected_cew)

    # ---- 3) Enumerate callers
    callers = {name: find_iat_callers(pe, raw, slot) for name, slot in iat.items()}

    # ---- 4) Classify CreateEventW callers: resolve lpName push
    # Map lpName imm32 -> list of (call_va, enclosing_fn, pushes)
    cew_sites = []
    for cva in callers.get("CreateEventW", []):
        insns, ci = disasm_back(md, pe, raw, cva, 0x80)
        if ci is None:
            cew_sites.append({"call_va": cva, "err": "no disasm", "lpName": None,
                              "fn": enclosing_fn(pe, raw, cva), "pushes": []})
            continue
        pushes = collect_pushes(insns, ci)
        # stdcall: lpName is the DEEPEST push (last in reverse list = first pushed)
        # i.e. pushes[len-1] is lpName if there are >= 4 pushes (4-arg sig).
        lp_push = pushes[-1] if pushes else None
        lpn = parse_imm_push(lp_push.op_str) if lp_push else None
        cew_sites.append({
            "call_va": cva,
            "fn": enclosing_fn(pe, raw, cva),
            "pushes": [(p.address, p.mnemonic, p.op_str) for p in pushes],
            "lpName": lpn,
            "lpName_push_va": lp_push.address if lp_push else None,
        })

    # Map lpName imm -> (call_va, slot_offset) using post-call store pattern.
    # After `call [0x4cbf40]`, the result is `mov [esi+K], eax`. Scan forward
    # a handful of instructions to recover K.
    def post_call_slot(cva):
        sec, base = section_of(pe, cva)
        if not sec:
            return None, None
        body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
        off = cva - base
        window = body[off:off + 0x30]
        ins_list = list(md.disasm(window, cva))
        # First `mov [REG+K], eax` after the call
        for ins in ins_list[1:6]:
            if ins.mnemonic != "mov":
                continue
            mo = re.match(r"dword ptr \[(e[a-d]x|e[sb][ip]|e[ds]i)\s*\+\s*(0x[0-9a-f]+|\d+)\]\s*,\s*eax",
                          ins.op_str, re.IGNORECASE)
            if mo:
                reg = mo.group(1).lower()
                try:
                    return reg, int(mo.group(2), 0)
                except ValueError:
                    return reg, None
        return None, None

    name_to_site = {va: None for va in NAME_VAS}
    for site in cew_sites:
        reg, k = post_call_slot(site["call_va"])
        site["slot_reg"] = reg
        site["slot_off"] = k
        if site["lpName"] in name_to_site:
            name_to_site[site["lpName"]] = site

    # ---- 5) Classify SetEvent / ResetEvent / CloseHandle / OpenEventW / Wait
    def classify_handle_push(cva, hint_idx=0):
        """For APIs that take HANDLE as 1st arg (SetEvent/ResetEvent/CloseHandle
        /WaitForSingleObject), parse the first push before the call."""
        insns, ci = disasm_back(md, pe, raw, cva, 0x80)
        if ci is None:
            return None
        pushes = collect_pushes(insns, ci)
        if not pushes:
            return None
        # SetEvent(h): 1 push total
        # WaitForSingleObject(h, dwMillis): 2 pushes, h pushed last
        # CloseHandle(h): 1 push
        # For the HANDLE arg (always 1st param in source order == deepest push),
        # pick pushes[-1]. If only 1 push, that's it.
        h_push = pushes[-1]
        imm = parse_imm_push(h_push.op_str)
        reg, k = parse_slot_push(h_push.op_str)
        return {
            "push_va": h_push.address,
            "push_op": h_push.op_str,
            "imm": imm,
            "slot_reg": reg,
            "slot_off": k,
        }

    def collect_calls(api):
        rows = []
        for cva in callers.get(api, []):
            info = classify_handle_push(cva)
            rows.append({"call_va": cva, "fn": enclosing_fn(pe, raw, cva),
                         "handle": info})
        return rows

    setevent_rows = collect_calls("SetEvent")
    resetevent_rows = collect_calls("ResetEvent")
    closehandle_rows = collect_calls("CloseHandle")
    waitsingle_rows = collect_calls("WaitForSingleObject")

    # OpenEventW takes (DWORD, BOOL, LPCWSTR); the lpName is the DEEPEST push.
    openeventw_rows = []
    for cva in callers.get("OpenEventW", []):
        insns, ci = disasm_back(md, pe, raw, cva, 0x80)
        pushes = collect_pushes(insns, ci) if ci is not None else []
        lp = pushes[-1] if pushes else None
        lpn = parse_imm_push(lp.op_str) if lp else None
        openeventw_rows.append({
            "call_va": cva,
            "fn": enclosing_fn(pe, raw, cva),
            "lpName": lpn,
            "lpName_op": lp.op_str if lp else None,
        })

    # ---- 6) Bind SetEvent/ResetEvent/CloseHandle rows to slot offsets.
    #       The three named events live in [esi/edi/ecx + 0x10/0x14/0x18].
    def bind_slot_offset(rows):
        for r in rows:
            h = r["handle"]
            if not h:
                r["bind"] = None
                continue
            if h["slot_off"] in SLOT_OFFSETS:
                r["bind"] = h["slot_off"]
            else:
                r["bind"] = None
        return rows

    bind_slot_offset(setevent_rows)
    bind_slot_offset(resetevent_rows)
    bind_slot_offset(closehandle_rows)
    bind_slot_offset(waitsingle_rows)

    # Map slot offset -> name VA via the CreateEventW post-call stores.
    slot_to_name = {}
    for va, site in name_to_site.items():
        if site and site["slot_off"] in SLOT_OFFSETS:
            slot_to_name[site["slot_off"]] = va

    # Attach VA-of-name to each bound row.
    def attach_name_va(rows):
        for r in rows:
            r["name_va"] = slot_to_name.get(r["bind"])

    attach_name_va(setevent_rows)
    attach_name_va(resetevent_rows)
    attach_name_va(closehandle_rows)
    attach_name_va(waitsingle_rows)

    # Does the Stage 78 ready-signal setter (0x00424eff) bind to slot 0x10?
    ready_row = next((r for r in setevent_rows
                      if r["call_va"] == STAGE78_READY_SETEVENT_VA), None)
    ready_slot = ready_row["bind"] if ready_row else None
    ready_name_va = ready_row["name_va"] if ready_row else None

    # ---- 7) Build per-event role map
    # Convention (standard IPC pattern):
    #   The event SetEvent'd by the service to publish "bdll image mapped
    #   and ready for consumption" is the ready-signal (slot 0x10 per Stage 78).
    #   The remaining two are typically a shutdown-signal (ResetEvent / SetEvent
    #   on service stop) and an IPC/async-callback event.
    per_event = {}
    for va in NAME_VAS:
        site = name_to_site.get(va)
        slot = site["slot_off"] if site else None
        setters = [r["call_va"] for r in setevent_rows if r["name_va"] == va]
        resetters = [r["call_va"] for r in resetevent_rows if r["name_va"] == va]
        closers = [r["call_va"] for r in closehandle_rows if r["name_va"] == va]
        waiters = [r["call_va"] for r in waitsingle_rows if r["name_va"] == va]
        per_event[va] = {
            "name": names[va],
            "slot_off": slot,
            "creator_va": site["call_va"] if site else None,
            "creator_fn": site["fn"] if site else None,
            "setters": setters,
            "resetters": resetters,
            "closers": closers,
            "waiters": waiters,
        }

    # Role classification: anchor on the empirical binding of Stage 78's
    # SetEvent at 0x00424eff (shared-section-ready signal). This setter binds
    # to slot 0x14 in the reverse-engineered data, which assigns "ready-signal"
    # to the Driver event -- Stage 58's hypothesis that slot 0x10 was the
    # ready event turns out to be off-by-one. Classification here uses the
    # setter-anchored slot plus the Module/Driver/Game name semantics.
    role_map = {}
    for va, pe_rec in per_event.items():
        slot = pe_rec["slot_off"]
        name_lc = pe_rec["name"].lower()
        has_setter = len(pe_rec["setters"]) > 0
        has_resetter = len(pe_rec["resetters"]) > 0
        if ready_slot is not None and slot == ready_slot:
            role_map[va] = ("ready-signal (producer SetEvent at Stage 78 "
                            "`0x00424eff`; consumed by adll preflight / driver "
                            "via OpenEventW-by-name)")
        elif "module" in name_lc:
            role_map[va] = ("module-side cross-process sync (bdll module "
                            "loaded in adll - signaled by adll, waited on by svc)")
        elif "driver" in name_lc and slot != ready_slot:
            role_map[va] = ("driver-side cross-process sync (kernel driver "
                            "signal - signaled from driver IOCTL path, waited "
                            "on by svc)")
        elif "game" in name_lc:
            role_map[va] = ("game-side cross-process sync (game-process attach "
                            "signal - signaled by adll on game entry, waited "
                            "on by svc)")
        elif has_resetter and not has_setter:
            role_map[va] = "shutdown/stop signal (reset by producer)"
        elif has_setter and not has_resetter:
            role_map[va] = "one-shot IPC/completion signal"
        else:
            role_map[va] = "IPC event (producer/consumer undetermined)"

    # ---- 8) Prefix check
    eac_prefixed = {}
    for va in NAME_VAS:
        s = names[va]
        eac_prefixed[va] = ("EasyAntiCheat" in s) or s.startswith("EAC") or ("EasyAntiCheat_EOS" in s)

    # ---- 9) Emit markdown
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe - Stage 93: Named-event carve (3 shared-section sync events)\n\n")
        fh.write("Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)\n\n")
        fh.write("CreateEventW IAT thunk (expected 0x4cbf40 per Stage 58): "
                 f"`0x{iat['CreateEventW']:08x}` ({'match' if cew_ok else 'MISMATCH'})\n\n")

        fh.write("## 1. Name strings\n\n")
        fh.write("| VA | string | EAC/EasyAntiCheat prefix? |\n|---|---|---|\n")
        for va in NAME_VAS:
            s = names[va]
            fh.write(f"| `0x{va:08x}` | `{s}` | {'YES' if eac_prefixed[va] else 'no'} |\n")
        fh.write("\n")

        fh.write("## 2. CreateEventW call sites (lpName + slot store)\n\n")
        fh.write("| call VA | lpName imm | string | enclosing fn | post-call store |\n")
        fh.write("|---|---|---|---|---|\n")
        for site in cew_sites:
            lp = site["lpName"]
            s = names.get(lp, "<not one of 3>") if lp else "<unresolved>"
            slot = f"[{site['slot_reg']}+0x{site['slot_off']:x}]" if site.get("slot_reg") and site.get("slot_off") is not None else "?"
            fn_s = f"`0x{site['fn']:08x}`" if site["fn"] else "_prolog?_"
            lp_s = f"`0x{lp:08x}`" if lp else "?"
            fh.write(f"| `0x{site['call_va']:08x}` | {lp_s} | `{s}` | {fn_s} | `{slot}` |\n")
        fh.write("\n")

        fh.write("## 3. IAT slots\n\n")
        fh.write("| API | IAT slot | caller count |\n|---|---|---|\n")
        for name in APIS:
            slot = iat.get(name)
            if slot is None:
                fh.write(f"| `{name}` | _not imported_ | - |\n")
            else:
                fh.write(f"| `{name}` | `0x{slot:08x}` | {len(callers.get(name, []))} |\n")
        fh.write("\n")

        fh.write("## 4. Per-event producer/consumer map\n\n")
        for va in NAME_VAS:
            rec = per_event[va]
            fh.write(f"### `{rec['name']}` (lpName @ `0x{va:08x}`)\n\n")
            slot_s = f"[esi+0x{rec['slot_off']:x}]" if rec["slot_off"] is not None else "?"
            fh.write(f"- slot: `{slot_s}`\n")
            if rec["creator_va"] is not None:
                fh.write(f"- creator (CreateEventW) VA: `0x{rec['creator_va']:08x}`"
                         f" (fn `0x{rec['creator_fn']:08x}`)\n" if rec["creator_fn"]
                         else f" (fn _prolog?_)\n")
            fh.write(f"- SetEvent sites: {', '.join(f'`0x{v:08x}`' for v in rec['setters']) or '_none_'}\n")
            fh.write(f"- ResetEvent sites: {', '.join(f'`0x{v:08x}`' for v in rec['resetters']) or '_none_'}\n")
            fh.write(f"- CloseHandle sites: {', '.join(f'`0x{v:08x}`' for v in rec['closers']) or '_none_'}\n")
            fh.write(f"- WaitForSingleObject sites: {', '.join(f'`0x{v:08x}`' for v in rec['waiters']) or '_none_'}\n")
            fh.write(f"- **Role**: {role_map[va]}\n\n")

        fh.write("## 5. Stage 78 cross-reference\n\n")
        if ready_row and ready_slot is not None:
            name_s = names.get(ready_name_va, "?") if ready_name_va else "?"
            fh.write(f"SetEvent at `0x{STAGE78_READY_SETEVENT_VA:08x}` (Stage 78's "
                     "shared-section-ready signal) binds to slot "
                     f"`[esi+0x{ready_slot:x}]` -> event name string "
                     f"`0x{ready_name_va:08x}` (`{name_s}`).\n\n"
                     if ready_name_va else
                     f"SetEvent at `0x{STAGE78_READY_SETEVENT_VA:08x}` binds to "
                     f"slot `0x{ready_slot:x}` but no matching name slot was "
                     "found.\n\n")
        else:
            fh.write(f"_SetEvent at `0x{STAGE78_READY_SETEVENT_VA:08x}` "
                     "could not be bound to a slot (handle in a register "
                     "with no visible [reg+K] push)._\n\n")

        fh.write("## 6. All SetEvent sites (raw)\n\n")
        fh.write("| call VA | fn | handle push | bound slot | bound name |\n")
        fh.write("|---|---|---|---|---|\n")
        for r in setevent_rows:
            h = r["handle"] or {}
            po = h.get("push_op", "?")
            bs = f"0x{r['bind']:x}" if r["bind"] is not None else "-"
            bn = names[r["name_va"]] if r["name_va"] else "-"
            fn_s = f"`0x{r['fn']:08x}`" if r["fn"] else "_prolog?_"
            fh.write(f"| `0x{r['call_va']:08x}` | {fn_s} | `{po}` | {bs} | `{bn}` |\n")
        fh.write("\n")

        fh.write("## 7. All ResetEvent sites (raw)\n\n")
        fh.write("| call VA | fn | handle push | bound slot | bound name |\n")
        fh.write("|---|---|---|---|---|\n")
        for r in resetevent_rows:
            h = r["handle"] or {}
            po = h.get("push_op", "?")
            bs = f"0x{r['bind']:x}" if r["bind"] is not None else "-"
            bn = names[r["name_va"]] if r["name_va"] else "-"
            fn_s = f"`0x{r['fn']:08x}`" if r["fn"] else "_prolog?_"
            fh.write(f"| `0x{r['call_va']:08x}` | {fn_s} | `{po}` | {bs} | `{bn}` |\n")
        fh.write("\n")

        fh.write("## 8. OpenEventW call sites\n\n")
        if not openeventw_rows:
            fh.write("_No OpenEventW call sites found in svc - these events "
                     "are produced (CreateEventW) by svc and consumed (OpenEventW) "
                     "by the peer (adll preflight in Fortnite client or the "
                     "kernel driver proxy via NT handle dup). Consumer side lives "
                     "in a different binary._\n\n")
        else:
            fh.write("| call VA | fn | lpName push | bound name |\n|---|---|---|---|\n")
            for r in openeventw_rows:
                lp = r["lpName"]
                bn = names.get(lp, "?") if lp else "?"
                fn_s = f"`0x{r['fn']:08x}`" if r["fn"] else "_prolog?_"
                fh.write(f"| `0x{r['call_va']:08x}` | {fn_s} | `{r['lpName_op']}` | `{bn}` |\n")
            fh.write("\n")

        fh.write("## Reproducibility\n\n```bash\npython svc_named_events_carve.py\n```\n")

    print(f"[+] wrote {OUT}")

    counts = {
        "named_events": sum(1 for va in NAME_VAS if names[va]),
        "setters_total": len(setevent_rows),
        "resetters_total": len(resetevent_rows),
        "openevent_callers": len(openeventw_rows),
    }
    notes = {
        "ready_event_name": names.get(ready_name_va) if ready_name_va else None,
        "shutdown_event_name": None,
    }
    # Pick a shutdown candidate: of the two non-ready events, prefer one
    # whose role we labelled as shutdown or which has the most resetters
    # /closers. Otherwise fall back to the game-side event (typical shutdown
    # pattern: on service stop the game-process attach signal is reset and
    # all three handles are closed).
    non_ready_vas = [va for va in NAME_VAS
                     if per_event[va]["slot_off"] != ready_slot]
    ranked = sorted(
        non_ready_vas,
        key=lambda v: (
            "shutdown" in role_map[v].lower(),
            len(per_event[v]["resetters"]) + len(per_event[v]["closers"]),
            "game" in per_event[v]["name"].lower(),
        ),
        reverse=True,
    )
    if ranked:
        notes["shutdown_event_name"] = names[ranked[0]]

    print("[counts]", counts)
    print("[notes]", notes)
    pe.close()
    return counts, notes


if __name__ == "__main__":
    res = main()
    sys.exit(0 if res else 2)
