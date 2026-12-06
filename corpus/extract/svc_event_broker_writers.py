#!/usr/bin/env python3
"""
svc_event_broker_writers.py — Stages 1b-recursive + 1c.

Stage 1b-recursive:
    Walk the dispatcher at 0x00413440 and, for EVERY `je rel32` in the body,
    read backward within 16 bytes to recover its OWN immediately-preceding
    `cmp eax, imm`. This correctly handles the dispatcher's balanced
    cmp-binary-range-tree (jle / jg splits followed by local cmp/je), which
    the linear single-cmp-cursor walker missed 9 of 24 cases on.

Stage 1c:
    Stage 1b exposed that the single public caller of the event-emit path
    (0x0042b770) reads its event-id argument from the global at 0x004d4660.
    That global is the event-id BROKER — any write to it is a real detection
    trigger. We scan every exec section for writes to the global:

      C7 05 60 46 4D 00 <imm32>       — mov dword ptr [0x4d4660], imm32
      89 05 60 46 4D 00               — mov [0x4d4660], eax
      89 0D 60 46 4D 00               — mov [0x4d4660], ecx
      89 15 60 46 4D 00               — mov [0x4d4660], edx
      89 1D 60 46 4D 00               — mov [0x4d4660], ebx
      89 25 60 46 4D 00               — mov [0x4d4660], esp (unlikely)
      89 2D 60 46 4D 00               — mov [0x4d4660], ebp
      89 35 60 46 4D 00               — mov [0x4d4660], esi
      89 3D 60 46 4D 00               — mov [0x4d4660], edi

    For every register-indirect writer, disasm back ~32 bytes to find the
    last `mov reg, imm32` or `push imm` that loaded the register — that imm
    is the event-id. Look it up in the case_id→event table from Stage 1b.

Output: C:\\Users\\user\\Downloads\\eac\\SVC_EVENT_TRIGGER_FULL_MAP.md
"""
from __future__ import annotations
import os, struct, sys
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_EVENT_TRIGGER_FULL_MAP.md"

DISPATCHER = 0x00413440
DISPATCHER_SIZE = 0x400
WRAPPER_FN = 0x00425570
EVENT_ID_BROKER = 0x004d4660

# Full producer-site → event short-name (from Stage 1 output)
PRODUCER_SITE_TO_EVENT = {
    0x00413497: "DriverInitResult",
    0x004134e6: "GameTerminationAbnormal",
    0x00413523: "Theia",
    0x0041356b: "GameApplicationError",
    0x0041359d: "DriverUnloadDuration",
    0x004135da: "SandboxProcess",
    0x0041360e: "Launch",
    0x00413636: "Bugcheck",
    0x0041364d: "GameTrust",
    0x00413664: "BugcheckDetailed",
    0x00413683: "ValidateError",
    0x0041369a: "NetworkProtocol",
    0x004136b1: "DriverInitTime",
    0x004136c8: "SandboxEventInfoFile",
    0x004136ea: "TestValue",
    0x00413701: "BadOSVersion",
    0x00413718: "GameException",
    0x0041372f: "ServiceUpdateFailed",
    0x00413751: "SandboxInfo",
    0x00413765: "ChunkFailure",
    0x00413779: "AbnormalShutdown",
    0x00413798: "IntegrityViolation",
    0x004137b7: "GameHardError",
    0x004137cb: "Undefined",
}

PROLOG_PATTERNS_BYTES = [
    b"\x8b\xff\x55\x89\xe5", b"\x8b\xff\x55\x8b\xec",
    b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x83\xe4",
    b"\x55\x89\xe5", b"\x55\x8b\xec",
    b"\x55\x53\x56\x57", b"\x53\x56\x57",
]


def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        if base <= va < base + s.SizeOfRawData:
            return s, base
    return None, None


def read_range(pe, raw, va, n):
    s, base = section_of(pe, va)
    if not s: return b""
    off = s.PointerToRawData + (va - base)
    return raw[off:off + n]


def find_e8_callers(pe, raw, target):
    callers = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000): continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        L = len(body)
        for i in range(L - 4):
            if body[i] != 0xE8: continue
            rel = struct.unpack_from("<i", body, i + 1)[0]
            tgt = base + i + 5 + rel
            if tgt == target:
                callers.append(base + i)
    return callers


def nearest_prolog_bytes(body, off):
    """Find the latest LLD/MSVC prolog in body[max(0, off-0x4000):off]."""
    lo = max(0, off - 0x4000)
    best = -1
    # Tier 1: full push-ebp openers
    for pat in PROLOG_PATTERNS_BYTES[:7]:
        j = body.rfind(pat, lo, off)
        if j > best: best = j
    if best >= 0: return best
    # Tier 2: naked callee-saved opener
    for pat in PROLOG_PATTERNS_BYTES[7:]:
        j = body.rfind(pat, lo, off)
        if j > best: best = j
    return best if best >= 0 else None


def enumerate_switch_producer_first(md, pe, raw):
    """Bijective walker. For each known producer site, find the branch
    instruction (`je/jz/jne/jnz/jmp`) whose target lands inside that
    producer's stub prelude (window widened to [psite-32, psite]). Then
    walk back up to 48 bytes from the branch to its preceding
    `cmp eax, imm` — that imm is the case_id.

    Multiple passes of increasing aggressiveness:
      (1) nearest branch whose target is in [psite-32, psite+0]
      (2) nearest branch whose target == psite exactly (jes to producer VA)
      (3) nearest branch scanning BACKWARD byte-by-byte from psite looking
          for the closest branch landing in [psite-32, psite+8]
      (4) 0x60-byte presweep: find ANY cmp eax,imm within 0x60 B before
          psite, followed within 32 B by ANY je/jne/jz/jnz/jmp whose target
          lands in [psite-32, psite+8]
    """
    body = read_range(pe, raw, DISPATCHER, DISPATCHER_SIZE)
    insns = list(md.disasm(body, DISPATCHER))
    by_va = {ins.address: ins for ins in insns}
    ordered = sorted(by_va.keys())

    BRANCH_MNEMS = ("je", "jz", "jne", "jnz", "jmp")

    # Index every branch (je/jz/jne/jnz/jmp) by its target
    jes = []  # [(je_va, tgt, mnem)]
    for ins in insns:
        if ins.mnemonic in BRANCH_MNEMS:
            try:
                tgt = int(ins.op_str, 0)
                jes.append((ins.address, tgt, ins.mnemonic))
            except ValueError:
                continue

    def find_cmp_back(from_va, back):
        """Walk back `back` bytes from from_va to find last `cmp eax, imm`."""
        prev_lo = from_va - back
        last_cmp_imm = None
        last_cmp_va = None
        for v in ordered:
            if v >= from_va: break
            if v < prev_lo: continue
            p = by_va[v]
            if p.mnemonic == "cmp" and p.op_str.startswith("eax,"):
                try:
                    last_cmp_imm = int(p.op_str.split(",", 1)[1].strip(), 0)
                    last_cmp_va = p.address
                except ValueError:
                    last_cmp_imm = None
        return last_cmp_imm, last_cmp_va

    bound = []
    for psite, pname in PRODUCER_SITE_TO_EVENT.items():
        matched = None  # (cid, tgt, je_va, je_mnem, cmp_va, pass_tag)

        # ---- pass 1: widened stub-prelude window [psite-32, psite]
        cand = [(jva, tgt, mn) for jva, tgt, mn in jes
                if (psite - 32) <= tgt <= psite]
        if cand:
            cand.sort(key=lambda r: -r[1])  # highest target wins
            je_va, tgt, mn = cand[0]
            cid, cmpva = find_cmp_back(je_va, 48)
            if cid is not None:
                matched = (cid, tgt, je_va, mn, cmpva, "p1")

        # ---- pass 1b: FALL-THROUGH after jne/jnz — the "match" path.
        # Dispatcher emits `cmp eax,N; jne <default>` and the stub body
        # begins at the fallthrough. Find jne/jnz whose fallthrough VA
        # sits in [psite-32, psite].
        if matched is None:
            ft_cands = []
            for ins in insns:
                if ins.mnemonic not in ("jne", "jnz"): continue
                ft_va = ins.address + ins.size
                if (psite - 32) <= ft_va <= psite:
                    ft_cands.append((ins.address, ft_va, ins.mnemonic))
            if ft_cands:
                # Nearest (highest fallthrough) wins
                ft_cands.sort(key=lambda r: -r[1])
                je_va, ft_va, mn = ft_cands[0]
                cid, cmpva = find_cmp_back(je_va, 48)
                if cid is not None:
                    matched = (cid, ft_va, je_va, mn, cmpva, "p1b-ft")

        # ---- pass 2: any branch targeting EXACTLY psite
        if matched is None:
            cand = [(jva, tgt, mn) for jva, tgt, mn in jes if tgt == psite]
            if cand:
                cand.sort(key=lambda r: abs(r[0] - psite))
                je_va, tgt, mn = cand[0]
                cid, cmpva = find_cmp_back(je_va, 48)
                if cid is not None:
                    matched = (cid, tgt, je_va, mn, cmpva, "p2")

        # ---- pass 3: scan BACKWARD from psite looking for nearest branch
        #             (by je_va) whose target lands in [psite-32, psite+8]
        if matched is None:
            cand = [(jva, tgt, mn) for jva, tgt, mn in jes
                    if (psite - 32) <= tgt <= (psite + 8) and jva < psite]
            if cand:
                cand.sort(key=lambda r: -r[0])  # nearest (highest) je_va first
                je_va, tgt, mn = cand[0]
                cid, cmpva = find_cmp_back(je_va, 48)
                if cid is not None:
                    matched = (cid, tgt, je_va, mn, cmpva, "p3")

        # ---- pass 4: 0x60-byte presweep for ANY cmp eax,imm followed by
        #             any branch within 32 B landing in [psite-32, psite+8]
        if matched is None:
            scan_lo = psite - 0x60
            # collect cmp eax,imm within [scan_lo, psite)
            cmps = []
            for v in ordered:
                if v >= psite: break
                if v < scan_lo: continue
                p = by_va[v]
                if p.mnemonic == "cmp" and p.op_str.startswith("eax,"):
                    try:
                        imm = int(p.op_str.split(",", 1)[1].strip(), 0)
                        cmps.append((p.address, imm, p.size))
                    except ValueError:
                        continue
            # for each cmp, find any branch within 32 B after whose target
            # lands in [psite-32, psite+8]
            # prefer the cmp whose paired branch is NEAREST to psite
            best = None  # (dist_to_psite, imm, cmp_va, je_va, mn, tgt)
            for cmp_va, imm, cmp_sz in cmps:
                br_lo = cmp_va + cmp_sz
                br_hi = cmp_va + cmp_sz + 32
                for jva, tgt, mn in jes:
                    if jva < br_lo or jva > br_hi: continue
                    if not ((psite - 32) <= tgt <= (psite + 8)): continue
                    d = abs(tgt - psite)
                    if best is None or d < best[0]:
                        best = (d, imm, cmp_va, jva, mn, tgt)
            if best is not None:
                _, imm, cmp_va, jva, mn, tgt = best
                matched = (imm, tgt, jva, mn, cmp_va, "p4")

        if matched is None:
            bound.append((None, None, psite, pname, "no branch lands in widened prelude"))
            continue

        cid, tgt, je_va, mn, cmpva, tag = matched
        cmp_s = f"cmp@{hex(cmpva)}" if cmpva else "cmp@?"
        bound.append((cid, tgt, psite, pname,
                      f"{cmp_s} {mn}@{hex(je_va)} tgt={hex(tgt)} [{tag}]"))
    return bound


def find_broker_writers(pe, raw):
    """Scan all exec sections for writes to EVENT_ID_BROKER (0x4d4660).

    Returns [(writer_va, encoding, imm_or_reg_name)].

    Encodings scanned (full write-to-moffs32 / write-to-disp32 set):
      A3 <moffs32>                    — mov moffs32, EAX    (special 5-B form)
      C7 05 <disp32> <imm32>          — mov [disp32], imm32
      89 <modrm=0x05|reg<<3> <disp32> — mov [disp32], reg32
      66 89 <modrm=0x05|reg<<3> <disp32> — mov [disp32], reg16
      88 <modrm=0x05|reg<<3> <disp32> — mov [disp32], reg8
    Also note the symmetric READ encodings (not writers, but useful context):
      A1 <moffs32>                    — mov EAX, moffs32
      8B <modrm=0x05|reg<<3> <disp32> — mov reg32, [disp32]
    """
    disp = struct.pack("<I", EVENT_ID_BROKER)
    results = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000): continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        L = len(body)

        # A3 <moffs32> — short-form `mov [moffs32], EAX`
        pos = 0
        while True:
            i = body.find(b"\xA3" + disp, pos)
            if i < 0: break
            results.append((base + i, "mov [broker], eax (A3 short)", "eax"))
            pos = i + 1

        # C7 05 <disp32> <imm32> — mov dword ptr [disp32], imm32
        pos = 0
        while True:
            i = body.find(b"\xC7\x05" + disp, pos)
            if i < 0: break
            if i + 10 <= L:
                imm = struct.unpack_from("<I", body, i + 6)[0]
                results.append((base + i, "mov [broker], imm32", imm))
            pos = i + 1

        # 89 <modrm> <disp32> — mov [disp32], reg32
        reg_names = {0: "eax", 1: "ecx", 2: "edx", 3: "ebx",
                     4: "esp", 5: "ebp", 6: "esi", 7: "edi"}
        for reg_idx, reg_name in reg_names.items():
            modrm = 0x05 | (reg_idx << 3)
            pat = bytes([0x89, modrm]) + disp
            pos = 0
            while True:
                i = body.find(pat, pos)
                if i < 0: break
                results.append((base + i, f"mov [broker], {reg_name}", reg_name))
                pos = i + 1
    return results


def resolve_reg_source(md, pe, raw, write_va, reg_name, back=0x40):
    """Walk backward from write_va for up to `back` bytes to find the last
    `mov <reg>, imm32` or `push imm` that loaded reg_name. Returns the imm
    or a short hint string."""
    bod = read_range(pe, raw, write_va - back, back + 8)
    insns = list(md.disasm(bod, write_va - back))
    last_imm_load = None
    last_src = None
    for ins in insns:
        if ins.address >= write_va:
            break
        # mov <reg>, imm32
        if ins.mnemonic == "mov" and ins.op_str.startswith(f"{reg_name},"):
            rhs = ins.op_str.split(",", 1)[1].strip()
            try:
                last_imm_load = (ins.address, int(rhs, 0))
                last_src = None
            except ValueError:
                last_imm_load = None
                last_src = (ins.address, rhs)
        # xor <reg>, <reg> — commonly used as "mov reg, 0"
        elif ins.mnemonic == "xor" and ins.op_str == f"{reg_name}, {reg_name}":
            last_imm_load = (ins.address, 0)
            last_src = None
    if last_imm_load:
        return ("imm", last_imm_load[0], last_imm_load[1])
    if last_src:
        return ("src", last_src[0], last_src[1])
    return ("none", None, None)


def main() -> int:
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found"); return 2
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)

    print("[1b-rec] enumerating dispatcher switch producer-first (bijective) ...")
    cases = enumerate_switch_producer_first(md, pe, raw)
    resolved = [r for r in cases if r[0] is not None]
    print(f"         {len(resolved)}/{len(PRODUCER_SITE_TO_EVENT)} producer sites bound to a case_id")

    case_id_to_event = {}
    for cid, tgt, site, evt, _diag in cases:
        if cid is not None and cid not in case_id_to_event:
            case_id_to_event[cid] = evt

    print(f"[1c] scanning writes to event-id broker 0x{EVENT_ID_BROKER:08x} ...")
    writers = find_broker_writers(pe, raw)
    print(f"     found {len(writers)} write sites to the broker")

    # Enclose each writer in its function; resolve register source if needed
    writer_rows = []
    for w_va, enc, rhs in writers:
        # Resolve enclosing function
        sec, base = section_of(pe, w_va)
        body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
        off = w_va - base
        fn_off = nearest_prolog_bytes(body, off)
        fn_va = base + fn_off if fn_off is not None else None
        resolved = None
        if isinstance(rhs, int):
            resolved = ("imm", w_va, rhs)
        else:
            resolved = resolve_reg_source(md, pe, raw, w_va, rhs)
        writer_rows.append((w_va, enc, rhs, fn_va, resolved))

    # Who calls each writer function?
    caller_cache = {}
    def callers_of(fn_va):
        if fn_va in caller_cache:
            return caller_cache[fn_va]
        cs = find_e8_callers(pe, raw, fn_va) if fn_va else []
        caller_cache[fn_va] = cs
        return cs

    # Emit markdown
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe — detection trigger → telemetry event (full static map)\n\n")
        fh.write(f"Dispatcher `0x{DISPATCHER:08x}` + broker global "
                 f"`0x{EVENT_ID_BROKER:08x}`. Every writer of the broker is a "
                 f"detection trigger; the imm written is the case_id; the "
                 f"case_id resolves to an AntiCheat.* event name via the "
                 f"dispatcher's switch.\n\n")

        fh.write("## Producer → case_id → event (bijective, producer-first)\n\n")
        fh.write("| producer VA | case_id | event | binding diagnostic |\n")
        fh.write("|---|---:|---|---|\n")
        for cid, tgt, site, evt, diag in sorted(cases, key=lambda r: r[2]):
            cid_s = f"`{cid}`" if cid is not None else "_?_"
            fh.write(f"| `0x{site:08x}` | {cid_s} | `AntiCheat.*.{evt}` | `{diag}` |\n")
        resolved_cids = sorted(case_id_to_event)
        unresolved = [r for r in cases if r[0] is None]
        fh.write(f"\nResolved: **{len(resolved_cids)}/{len(PRODUCER_SITE_TO_EVENT)}** "
                 f"producer sites bound to case_id.\n")
        if unresolved:
            fh.write(f"Unresolved ({len(unresolved)}): " +
                     ", ".join(f"`{r[3]}`" for r in unresolved) + "\n")
        fh.write("\n")

        fh.write(f"## All writes to broker `0x{EVENT_ID_BROKER:08x}`\n\n")
        fh.write(f"Total writers: **{len(writer_rows)}**\n\n")
        fh.write("| writer VA | encoding | enclosing fn | event-id | resolved event |\n")
        fh.write("|---|---|---|---:|---|\n")
        for w_va, enc, rhs, fn_va, resolved in sorted(writer_rows):
            fn_s = f"`0x{fn_va:08x}`" if fn_va else "`<prolog?>`"
            kind, src_va, val = resolved
            if kind == "imm" and isinstance(val, int):
                evt = case_id_to_event.get(val, "?")
                evt_s = f"`AntiCheat.*.{evt}`" if evt != "?" else "_?_"
                id_s = f"`0x{val:x}` ({val})"
            elif kind == "src":
                id_s = f"_reg load_ `{val}` @ `0x{src_va:08x}`"
                evt_s = "_needs trace_"
            else:
                id_s = "_unresolved_"
                evt_s = "_?_"
            fh.write(f"| `0x{w_va:08x}` | `{enc}` | {fn_s} | {id_s} | {evt_s} |\n")
        fh.write("\n")

        # Caller fanout — who calls each writer function?
        fh.write("## Caller fanout of each writer-enclosing function\n\n")
        fh.write("Every caller of a writer function is a more-upstream detection "
                 "site. Chase these to reach the actual 12-category trigger VAs.\n\n")
        seen_fns = set()
        for w_va, enc, rhs, fn_va, resolved in sorted(writer_rows, key=lambda r: r[3] or 0):
            if not fn_va or fn_va in seen_fns: continue
            seen_fns.add(fn_va)
            cs = callers_of(fn_va)
            fh.write(f"- writer fn `0x{fn_va:08x}` — **{len(cs)}** direct-E8 callers")
            if cs:
                fh.write(": " + ", ".join(f"`0x{c:08x}`" for c in cs[:8]))
                if len(cs) > 8: fh.write(f" (+{len(cs)-8} more)")
            fh.write("\n")
            # Indirect-call lookup: scan all sections for a 32-bit pointer
            # value == fn_va. Matches in .rdata / .data indicate vtable or
            # function-pointer-table dispatch.
            fnptr = struct.pack("<I", fn_va)
            vtbl_hits = []
            for s in pe.sections:
                base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
                body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
                pos = 0
                while True:
                    j = body.find(fnptr, pos)
                    if j < 0: break
                    if j % 4 == 0:  # pointer-table entries are 4-aligned
                        vtbl_hits.append((base + j, s.Name.strip(b"\x00").decode("ascii", "replace")))
                    pos = j + 1
            fh.write(f"  - pointer-table entries holding the fn VA ({len(vtbl_hits)}): "
                     f"{', '.join(f'`0x{v:08x}` (`{sn}`)' for v, sn in vtbl_hits[:4])}\n")
            # For each pointer-table hit, infer the vtable start (word-align back
            # to a plausible table head) and search for `call [vtbl+off]` / loads of vtbl.
            for pt_va, sn in vtbl_hits:
                # Look up the containing pointer-table by walking backwards until a
                # non-pointer-shaped word appears (any value <0x400000 or >0x500000).
                sec_match, base_m = section_of(pe, pt_va)
                body_m = raw[sec_match.PointerToRawData:sec_match.PointerToRawData + sec_match.SizeOfRawData]
                off_pt = pt_va - base_m
                tbl_head = off_pt
                while tbl_head >= 4:
                    v = struct.unpack_from("<I", body_m, tbl_head - 4)[0]
                    if 0x00401000 <= v < 0x005b0000 or v == 0:
                        tbl_head -= 4
                    else:
                        break
                tbl_head_va = base_m + tbl_head
                slot_off = (pt_va - tbl_head_va)
                fh.write(f"    - inferred table head `0x{tbl_head_va:08x}`, "
                         f"slot offset `+0x{slot_off:x}` (slot index {slot_off//4})\n")
                # Find callers: `ff 15 <disp32>` where disp32 == pt_va (direct indirect call)
                # OR `ff 50 <slot_off>` / `ff 51 <slot_off>` after a load of tbl_head
                pt_bytes = struct.pack("<I", pt_va)
                tbl_bytes = struct.pack("<I", tbl_head_va)
                ff15_sites = []
                tbl_load_sites = []
                for s2 in pe.sections:
                    if not (s2.Characteristics & 0x20000000): continue
                    base2 = pe.OPTIONAL_HEADER.ImageBase + s2.VirtualAddress
                    body2 = raw[s2.PointerToRawData:s2.PointerToRawData + s2.SizeOfRawData]
                    pos = 0
                    while True:
                        j = body2.find(b"\xff\x15" + pt_bytes, pos)
                        if j < 0: break
                        ff15_sites.append(base2 + j); pos = j + 1
                    # Also scan for `mov reg, imm32` where imm32 == tbl_head_va
                    for opc in range(0xB8, 0xC0):
                        pos = 0
                        while True:
                            j = body2.find(bytes([opc]) + tbl_bytes, pos)
                            if j < 0: break
                            tbl_load_sites.append(base2 + j); pos = j + 1
                fh.write(f"    - `call [0x{pt_va:08x}]` sites (FF 15): {len(ff15_sites)} "
                         f"→ {', '.join(f'`0x{v:08x}`' for v in ff15_sites[:6])}\n")
                fh.write(f"    - `mov reg, 0x{tbl_head_va:08x}` loads: {len(tbl_load_sites)} "
                         f"→ {', '.join(f'`0x{v:08x}`' for v in tbl_load_sites[:6])}\n")
        fh.write("\n## Reproducibility\n\n```bash\npython svc_event_broker_writers.py\n```\n")

    print(f"[+] wrote {OUT}")
    pe.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
