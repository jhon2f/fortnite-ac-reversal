#!/usr/bin/env python3
"""
svc_vtable_indirect_callers.py — Stage 1c-vtable-trace.

Context
-------
svc.exe (I386 LLD, ImageBase 0x400000) has a writer function at 0x0042b650
that writes the event-id broker global 0x004d4660 via the `A3` short-form
opcode. That function has ZERO direct `E8` callers. Its 32-bit address
appears exactly once in `.rdata` at VA 0x004b19a4 — slot index 17 of an
inferred table head at 0x004b1960. Stage-1c's naive scan found zero
`FF 15 [0x004b19a4]` sites and zero direct loads of 0x004b1960.

This script does the deeper walk:

1. Find every 32-bit pointer-value hit for 0x004b1960, 0x004b19a4, and
   0x0042b650 across all sections.

2. Scan every exec section for:
    - `FF 15 <disp32>` (`call dword ptr [disp32]`) where disp32 is any
      pointer-slot VA in the wide window [0x004b1900, 0x004b1a00].
    - Loads of a table-head VA in the same window into a register:
        * `A1 <disp32>`                  — mov eax, [disp32]
        * `8B <modrm r/m=5> <disp32>`    — mov reg32, [disp32]
          (reg = eax/ecx/edx/ebx/ebp/esi/edi)
        * `B8..BF <imm32>`               — mov reg, imm32 (= table addr)
        * `68 <imm32>`                   — push imm32
        * `C7 <modrm r/m=5> <disp32> <imm32>` — mov [disp32], imm32
        * LEA via SIB rare — skipped (table is a flat .rdata array).

    For each register-materializing load, forward-scan up to 128 bytes for
    an indirect call through `[reg+0x44]` (slot 17):
        * `FF 50 0x44 / FF 51 0x44 / FF 52 0x44 / FF 53 0x44 / FF 55 0x44
           / FF 56 0x44 / FF 57 0x44`  — call [reg+disp8]
        * `FF 90/91/92/93/95/96/97 <0x44 00 00 00>` — call [reg+disp32]
    The matched call-site must use the SAME register that was loaded.

3. Scan `.rdata` for any pointer whose value is 0x004b1960 or 0x004b19a4 —
   that is a pointer-to-table (meta-table / outer vtable). For each such
   pointer, report the containing table and look for loads of it.

4. For each indirect-caller site discovered, resolve its enclosing fn via
   the LLD-prolog back-walker (the same patterns used in
   `svc_event_broker_writers.py`). For each enclosing fn, enumerate its
   direct `E8` callers.

Output:  C:\\Users\\user\\Downloads\\eac\\SVC_VTABLE_INDIRECT_CALLERS.md
"""
from __future__ import annotations
import os, struct, sys
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_VTABLE_INDIRECT_CALLERS.md"

# Target writer fn + inferred pointer slot + inferred table head
TARGET_FN         = 0x0042b650
TARGET_SLOT       = 0x004b19a4          # slot index 17 (offset 0x44)
TARGET_TBL_HEAD   = 0x004b1960
# Wide window around the inferred table
TBL_WINDOW_LO     = 0x004b1900
TBL_WINDOW_HI     = 0x004b1a00
TARGET_SLOT_OFF   = 0x44                # 17 * 4

IMAGE_BASE_LO = 0x00401000
IMAGE_BASE_HI = 0x005b0000

PROLOG_PATTERNS_BYTES = [
    b"\x8b\xff\x55\x89\xe5", b"\x8b\xff\x55\x8b\xec",
    b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x83\xe4",
    b"\x55\x89\xe5", b"\x55\x8b\xec",
    b"\x55\x53\x56\x57", b"\x53\x56\x57",
]

REG_NAMES = {0: "eax", 1: "ecx", 2: "edx", 3: "ebx",
             4: "esp", 5: "ebp", 6: "esi", 7: "edi"}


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


def all_sections(pe):
    for s in pe.sections:
        yield s, pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress


def exec_sections(pe):
    for s in pe.sections:
        if s.Characteristics & 0x20000000:
            yield s, pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress


def find_e8_callers(pe, raw, target):
    callers = []
    for s, base in exec_sections(pe):
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        L = len(body)
        for i in range(L - 4):
            if body[i] != 0xE8:
                continue
            rel = struct.unpack_from("<i", body, i + 1)[0]
            tgt = base + i + 5 + rel
            if tgt == target:
                callers.append(base + i)
    return callers


def nearest_prolog(body, off):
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


def enclosing_fn_of(pe, raw, va):
    s, base = section_of(pe, va)
    if not s or not (s.Characteristics & 0x20000000):
        return None
    body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    off = va - base
    fn_off = nearest_prolog(body, off)
    return (base + fn_off) if fn_off is not None else None


def ptr_hits_everywhere(pe, raw, value):
    """Return [(va, section_name)] of every 4-aligned 32-bit occurrence."""
    needle = struct.pack("<I", value)
    out = []
    for s, base in all_sections(pe):
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        pos = 0
        while True:
            j = body.find(needle, pos)
            if j < 0:
                break
            if j % 4 == 0:
                out.append((base + j, s.Name.strip(b"\x00").decode("ascii", "replace")))
            pos = j + 1
    return out


def ff15_sites_in_window(pe, raw, lo, hi):
    """Find every `FF 15 <disp32>` where disp32 is in [lo, hi)."""
    out = []
    for s, base in exec_sections(pe):
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        L = len(body)
        i = 0
        while i < L - 5:
            j = body.find(b"\xff\x15", i)
            if j < 0 or j + 6 > L:
                break
            disp = struct.unpack_from("<I", body, j + 2)[0]
            if lo <= disp < hi:
                out.append((base + j, disp))
            i = j + 1
    return out


def load_sites_of_tbl_pointer(pe, raw, tbl_va):
    """Find instructions that materialize tbl_va into a register.

    Returns list of dicts:
       {"va": site_va, "kind": str, "reg_name": reg_name_or_None, "len": size}

    Patterns:
      * A1 <disp32=tbl_va>                       — mov eax,  [disp32]  (reg=eax)
      * 8B <modrm r/m=5> <disp32=tbl_va>         — mov r32,  [disp32]
      * B8..BF <imm32=tbl_va>                    — mov reg,  imm32
      * 68 <imm32=tbl_va>                        — push imm32  (reg=None)
      * C7 <modrm r/m=5> <disp32=X> <imm32=tbl>  — mov [X], imm32 (stores tbl to mem)
      * 8D <SIB-less disp32=tbl_va> — rare; LEA with absolute disp32 requires
        modrm=0x05 or SIB. We handle `8D <modrm r/m=5> <disp32>` which equals
        `lea reg, [disp32]`.
    """
    out = []
    tbl_bytes = struct.pack("<I", tbl_va)
    for s, base in exec_sections(pe):
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        L = len(body)

        # A1 <disp32> — mov eax, [disp32]
        pos = 0
        while True:
            j = body.find(b"\xa1" + tbl_bytes, pos)
            if j < 0:
                break
            out.append({"va": base + j, "kind": "mov eax, [disp32] (A1)",
                        "reg_name": "eax", "len": 5})
            pos = j + 1

        # 8B <modrm r/m=5, mod=0> <disp32>  — mov r32, [disp32]
        for reg_idx, reg_name in REG_NAMES.items():
            if reg_idx == 4:  # esp — modrm=0x25 means SIB, skip
                continue
            modrm = 0x05 | (reg_idx << 3)
            pat = bytes([0x8B, modrm]) + tbl_bytes
            pos = 0
            while True:
                j = body.find(pat, pos)
                if j < 0:
                    break
                out.append({"va": base + j,
                            "kind": f"mov {reg_name}, [disp32] (8B /{reg_idx})",
                            "reg_name": reg_name, "len": 6})
                pos = j + 1

        # 8D <modrm r/m=5, mod=0> <disp32>  — lea r32, [disp32]
        for reg_idx, reg_name in REG_NAMES.items():
            if reg_idx == 4:
                continue
            modrm = 0x05 | (reg_idx << 3)
            pat = bytes([0x8D, modrm]) + tbl_bytes
            pos = 0
            while True:
                j = body.find(pat, pos)
                if j < 0:
                    break
                out.append({"va": base + j,
                            "kind": f"lea {reg_name}, [disp32] (8D /{reg_idx})",
                            "reg_name": reg_name, "len": 6})
                pos = j + 1

        # B8..BF <imm32> — mov r32, imm32
        for reg_idx, reg_name in REG_NAMES.items():
            opc = 0xB8 + reg_idx
            pat = bytes([opc]) + tbl_bytes
            pos = 0
            while True:
                j = body.find(pat, pos)
                if j < 0:
                    break
                out.append({"va": base + j,
                            "kind": f"mov {reg_name}, imm32 (B{reg_idx:X})",
                            "reg_name": reg_name, "len": 5})
                pos = j + 1

        # 68 <imm32> — push imm32
        pos = 0
        while True:
            j = body.find(b"\x68" + tbl_bytes, pos)
            if j < 0:
                break
            out.append({"va": base + j, "kind": "push imm32 (68)",
                        "reg_name": None, "len": 5})
            pos = j + 1

        # C7 <modrm r/m=5> <disp32_dst> <imm32=tbl>  — mov [disp32_dst], imm32
        # Scan all C7 /0 absolute stores where the imm32 equals tbl_va.
        pos = 0
        while True:
            j = body.find(b"\xc7\x05", pos)
            if j < 0 or j + 10 > L:
                break
            imm = struct.unpack_from("<I", body, j + 6)[0]
            dst_disp = struct.unpack_from("<I", body, j + 2)[0]
            if imm == tbl_va:
                out.append({"va": base + j,
                            "kind": f"mov [0x{dst_disp:08x}], imm32 (store tbl to mem)",
                            "reg_name": None, "len": 10})
            pos = j + 1

    return out


def indirect_calls_forward_match(pe, raw, load_site, target_off=TARGET_SLOT_OFF,
                                  back=0, forward=128):
    """After a load that put `tbl` into load_site["reg_name"], walk forward
    up to `forward` bytes with capstone to find the first `call [reg+off]`
    where reg matches AND off == target_off. Returns dict or None.

    Also walks a bit of backward slack in case the load is a `lea` and the
    call precedes it (not common but safe).
    """
    reg = load_site["reg_name"]
    if reg is None:
        return None

    start_va = load_site["va"] + load_site["len"]
    bod = read_range(pe, raw, start_va, forward)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)

    # Check if reg gets clobbered by a mov/pop/xor before we see the call.
    # If so, abort the match — the load cannot flow into the call.
    for ins in md.disasm(bod, start_va):
        # Indirect call match
        if ins.mnemonic == "call" and "[" in ins.op_str:
            # op_str is like "dword ptr [ecx + 0x44]" or "dword ptr [ecx + 0x44]"
            txt = ins.op_str
            inside = txt[txt.find("[") + 1:txt.find("]")]
            # Trim spaces
            parts = [p.strip() for p in inside.replace("-", "+ -").split("+")]
            if len(parts) == 2 and parts[0] == reg:
                try:
                    off_s = parts[1]
                    off_val = int(off_s, 0)
                except ValueError:
                    continue
                if off_val == target_off:
                    return {"call_va": ins.address,
                            "disas": f"{ins.mnemonic} {ins.op_str}",
                            "size": ins.size}
            # If any other indirect-call expression appears here, don't
            # auto-fail — the loaded reg may be used later; keep scanning.
            continue

        # Clobber detection: if this instruction writes to reg (first
        # operand destination), abort.
        if ins.mnemonic in ("mov", "pop", "xor", "sub", "add", "lea",
                            "movzx", "movsx", "and", "or"):
            # capstone op_str: "reg, ..." — if first operand == reg and
            # the mnemonic is a write, stop.
            first = ins.op_str.split(",", 1)[0].strip()
            if first == reg:
                # mov reg, ... overwrites; abort further matching.
                return None
        # Unconditional/absolute branches terminate the forward region.
        if ins.mnemonic in ("ret", "retn", "jmp", "ud2"):
            return None

    return None


def rdata_sections(pe):
    """Any R/W or R-only non-exec section (for meta-table chase)."""
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            yield s, pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress


def main() -> int:
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found"); return 2
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)

    print(f"[+] svc.exe loaded, ImageBase=0x{pe.OPTIONAL_HEADER.ImageBase:08x}")

    # ------------------------------------------------------------------ Step 1
    print("[1] scanning 32-bit pointer hits for target VAs ...")
    hits_tbl   = ptr_hits_everywhere(pe, raw, TARGET_TBL_HEAD)
    hits_slot  = ptr_hits_everywhere(pe, raw, TARGET_SLOT)
    hits_fn    = ptr_hits_everywhere(pe, raw, TARGET_FN)
    print(f"    tbl_head 0x{TARGET_TBL_HEAD:08x}: {len(hits_tbl)} hits")
    print(f"    slot_17  0x{TARGET_SLOT:08x}: {len(hits_slot)} hits")
    print(f"    fn       0x{TARGET_FN:08x}: {len(hits_fn)} hits")

    # ------------------------------------------------------------------ Step 2
    print(f"[2a] scanning FF 15 <disp32 in [0x{TBL_WINDOW_LO:x},0x{TBL_WINDOW_HI:x})> ...")
    ff15_hits = ff15_sites_in_window(pe, raw, TBL_WINDOW_LO, TBL_WINDOW_HI)
    print(f"     {len(ff15_hits)} direct-indirect-call sites")

    # Collect all plausible table-head candidates: every pointer VA in the
    # window plus the inferred head.
    tbl_candidates = set()
    tbl_candidates.add(TARGET_TBL_HEAD)
    tbl_candidates.add(TARGET_SLOT)
    # Also: pointer-aligned VAs in the window that actually hold a code pointer
    for s, base in all_sections(pe):
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        start = max(0, TBL_WINDOW_LO - base)
        end = min(len(body), TBL_WINDOW_HI - base)
        if start >= end:
            continue
        for off in range(start - (start % 4), end, 4):
            if off + 4 > len(body) or off < 0:
                continue
            v = struct.unpack_from("<I", body, off)[0]
            if IMAGE_BASE_LO <= v < IMAGE_BASE_HI:
                tbl_candidates.add(base + off)

    print(f"[2b] scanning loads of each of {len(tbl_candidates)} candidate table-head/slot VAs ...")
    load_sites_by_tbl = {}
    for tbl_va in sorted(tbl_candidates):
        ls = load_sites_of_tbl_pointer(pe, raw, tbl_va)
        if ls:
            load_sites_by_tbl[tbl_va] = ls
    total_loads = sum(len(v) for v in load_sites_by_tbl.values())
    print(f"     {total_loads} load-sites across {len(load_sites_by_tbl)} candidates")

    # For each load, forward-scan for FF 50/51/.../90/91/... [reg+0x44]
    indirect_callers = []  # (load_va, load_kind, tbl_va, reg, call_va, call_disas)
    for tbl_va, ls_list in load_sites_by_tbl.items():
        # If the load target is the table head itself, slot 17 is at +0x44.
        # If it's the slot VA (0x004b19a4), slot offset would be 0 (direct
        # call [reg]) — handle via FF 10/11/... with disp==0. We also match
        # the natural +0x44 case for completeness.
        target_off = TARGET_SLOT_OFF if tbl_va == TARGET_TBL_HEAD else (
            0 if tbl_va == TARGET_SLOT else TARGET_SLOT_OFF)
        for ls in ls_list:
            m = indirect_calls_forward_match(pe, raw, ls, target_off=target_off)
            if m:
                indirect_callers.append({
                    "load_va":  ls["va"],
                    "load_kind": ls["kind"],
                    "tbl_va":   tbl_va,
                    "reg":      ls["reg_name"],
                    "call_va":  m["call_va"],
                    "call_disas": m["disas"],
                })

    # Also: every FF 15 [slot] goes directly to fn — those are indirect
    # callers too (their "load" is implicit in the operand).
    for site_va, disp in ff15_hits:
        indirect_callers.append({
            "load_va":   None,
            "load_kind": "(implicit)",
            "tbl_va":    disp,
            "reg":       None,
            "call_va":   site_va,
            "call_disas": f"call dword ptr [0x{disp:08x}]",
        })

    print(f"[2c] indirect-callers resolved: {len(indirect_callers)}")

    # ------------------------------------------------------------------ Step 3
    print("[3] chasing meta-table (pointer-to-table) in .rdata ...")
    meta_tbl_hits = []
    for tbl_va in (TARGET_TBL_HEAD, TARGET_SLOT):
        for ptr_va, sn in ptr_hits_everywhere(pe, raw, tbl_va):
            meta_tbl_hits.append((ptr_va, sn, tbl_va))

    # Chase loads of each meta-table pointer-VA (pointer to a pointer).
    meta_load_sites = []
    for mpv, msn, tbl_va in meta_tbl_hits:
        ls = load_sites_of_tbl_pointer(pe, raw, mpv)
        for e in ls:
            meta_load_sites.append({"meta_va": mpv, "tbl_va": tbl_va, **e})

    print(f"    meta-table pointer slots: {len(meta_tbl_hits)}")
    print(f"    meta-table load-sites:    {len(meta_load_sites)}")

    # ------------------------------------------------------------------ Step 4
    print("[4] resolving enclosing fns + direct E8 callers ...")
    enclosing_by_site = {}
    fn_caller_cache = {}

    def resolve_callers(fn_va):
        if fn_va in fn_caller_cache:
            return fn_caller_cache[fn_va]
        cs = find_e8_callers(pe, raw, fn_va) if fn_va else []
        fn_caller_cache[fn_va] = cs
        return cs

    all_sites = set()
    for rec in indirect_callers:
        all_sites.add(rec["call_va"])
        if rec["load_va"] is not None:
            all_sites.add(rec["load_va"])

    for site_va in all_sites:
        fn_va = enclosing_fn_of(pe, raw, site_va)
        enclosing_by_site[site_va] = fn_va

    enclosing_fns = sorted({v for v in enclosing_by_site.values() if v is not None})
    direct_e8_upstream = 0
    for fn_va in enclosing_fns:
        cs = resolve_callers(fn_va)
        direct_e8_upstream += len(cs)

    # ------------------------------------------------------------------ Emit
    print(f"[+] writing {OUT}")
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe — stage 1c-vtable-trace: indirect callers of writer 0x0042b650\n\n")
        fh.write(f"Target writer fn: `0x{TARGET_FN:08x}`\n")
        fh.write(f"Inferred pointer slot (.rdata): `0x{TARGET_SLOT:08x}`\n")
        fh.write(f"Inferred table head: `0x{TARGET_TBL_HEAD:08x}`\n")
        fh.write(f"Scan window: `[0x{TBL_WINDOW_LO:08x}, 0x{TBL_WINDOW_HI:08x})`\n")
        fh.write(f"Slot index 17 → offset `0x{TARGET_SLOT_OFF:x}` from table head\n\n")

        # --- Step 1 hits ---
        fh.write("## 1. 32-bit pointer-value hits\n\n")
        fh.write(f"### 0x{TARGET_TBL_HEAD:08x} (inferred table head) — {len(hits_tbl)} hit(s)\n")
        for va, sn in hits_tbl:
            fh.write(f"- `0x{va:08x}`  (`{sn}`)\n")
        fh.write(f"\n### 0x{TARGET_SLOT:08x} (slot 17 VA) — {len(hits_slot)} hit(s)\n")
        for va, sn in hits_slot:
            fh.write(f"- `0x{va:08x}`  (`{sn}`)\n")
        fh.write(f"\n### 0x{TARGET_FN:08x} (target fn) — {len(hits_fn)} hit(s)\n")
        for va, sn in hits_fn:
            fh.write(f"- `0x{va:08x}`  (`{sn}`)\n")
        fh.write("\n")

        # --- Step 2 FF 15 ---
        fh.write("## 2a. `FF 15 <disp32>` sites with disp32 in the window\n\n")
        if not ff15_hits:
            fh.write("_No `FF 15` call sites found with disp32 in "
                     f"[0x{TBL_WINDOW_LO:08x}, 0x{TBL_WINDOW_HI:08x})._\n\n")
        else:
            fh.write("| call site VA | disp32 target | enclosing fn |\n")
            fh.write("|---|---|---|\n")
            for va, disp in ff15_hits:
                fn_va = enclosing_by_site.get(va)
                fn_s = f"`0x{fn_va:08x}`" if fn_va else "`<prolog?>`"
                fh.write(f"| `0x{va:08x}` | `0x{disp:08x}` | {fn_s} |\n")
            fh.write("\n")

        # --- Step 2b loads of candidate table-heads ---
        fh.write("## 2b. Register loads of candidate table-head/slot VAs\n\n")
        fh.write(f"Candidates scanned ({len(tbl_candidates)}): " +
                 ", ".join(f"`0x{v:08x}`" for v in sorted(tbl_candidates)) + "\n\n")
        if not load_sites_by_tbl:
            fh.write("_No loads of any candidate table-head VA were found._\n\n")
        else:
            fh.write("| load VA | kind | reg | tbl_va |\n")
            fh.write("|---|---|---|---|\n")
            for tbl_va in sorted(load_sites_by_tbl):
                for ls in load_sites_by_tbl[tbl_va]:
                    reg_s = f"`{ls['reg_name']}`" if ls['reg_name'] else "—"
                    fh.write(f"| `0x{ls['va']:08x}` | `{ls['kind']}` | {reg_s} | `0x{tbl_va:08x}` |\n")
            fh.write("\n")

        # --- Step 2c indirect-call matches ---
        fh.write("## 2c. Indirect-call sites matching the slot-17 pattern\n\n")
        fh.write(f"Indirect callers resolved: **{len(indirect_callers)}**\n\n")
        if indirect_callers:
            fh.write("| load VA | load kind | reg | tbl VA | call VA | call disas | enclosing fn |\n")
            fh.write("|---|---|---|---|---|---|---|\n")
            for rec in indirect_callers:
                lva = f"`0x{rec['load_va']:08x}`" if rec['load_va'] else "(implicit)"
                reg_s = f"`{rec['reg']}`" if rec['reg'] else "—"
                call_fn = enclosing_by_site.get(rec['call_va'])
                fn_s = f"`0x{call_fn:08x}`" if call_fn else "`<prolog?>`"
                fh.write(f"| {lva} | `{rec['load_kind']}` | {reg_s} | "
                         f"`0x{rec['tbl_va']:08x}` | `0x{rec['call_va']:08x}` | "
                         f"`{rec['call_disas']}` | {fn_s} |\n")
            fh.write("\n")
        else:
            fh.write("_No indirect call sites matched._\n\n")

        # --- Step 3 meta-table ---
        fh.write("## 3. Meta-table / pointer-to-table chase\n\n")
        if meta_tbl_hits:
            fh.write("Pointer slots holding a table-head VA (candidates for an outer "
                     "vtable or meta-dispatch):\n\n")
            fh.write("| slot VA | section | holds |\n")
            fh.write("|---|---|---|\n")
            for mpv, msn, tbl_va in meta_tbl_hits:
                fh.write(f"| `0x{mpv:08x}` | `{msn}` | `0x{tbl_va:08x}` |\n")
            fh.write("\n")
            if meta_load_sites:
                fh.write("Loads of those meta-table slots:\n\n")
                fh.write("| load VA | kind | reg | meta slot | tbl |\n")
                fh.write("|---|---|---|---|---|\n")
                for e in meta_load_sites:
                    reg_s = f"`{e['reg_name']}`" if e['reg_name'] else "—"
                    fh.write(f"| `0x{e['va']:08x}` | `{e['kind']}` | {reg_s} | "
                             f"`0x{e['meta_va']:08x}` | `0x{e['tbl_va']:08x}` |\n")
                fh.write("\n")
            else:
                fh.write("_No loads of meta-table slots found._\n\n")
        else:
            fh.write("_No meta-table (pointer-to-table) slots found in any section._\n\n")

        # --- Step 4 enclosing fns + E8 callers ---
        fh.write("## 4. Enclosing fns + direct `E8` callers\n\n")
        if not enclosing_fns:
            fh.write("_No enclosing fns resolved (no call/load sites survived)._\n\n")
        else:
            fh.write(f"Enclosing fns: **{len(enclosing_fns)}**, total direct-E8 "
                     f"upstream call sites: **{direct_e8_upstream}**\n\n")
            fh.write("| enclosing fn | # E8 callers | callers (first 8) |\n")
            fh.write("|---|---:|---|\n")
            for fn_va in enclosing_fns:
                cs = fn_caller_cache.get(fn_va, [])
                head = ", ".join(f"`0x{c:08x}`" for c in cs[:8])
                tail = f" (+{len(cs)-8} more)" if len(cs) > 8 else ""
                fh.write(f"| `0x{fn_va:08x}` | {len(cs)} | {head}{tail} |\n")
            fh.write("\n")

        # --- honest verdict ---
        fh.write("## 5. Chain verdict\n\n")
        chain_reaches = (len(indirect_callers) > 0 and direct_e8_upstream > 0)
        if chain_reaches:
            fh.write(f"**Partial chain established.** {len(indirect_callers)} indirect "
                     f"call-site(s) were resolved; they live in {len(enclosing_fns)} "
                     f"enclosing fn(s); those fns have {direct_e8_upstream} direct "
                     f"`E8` caller(s). No named detection trigger (string, IOCTL, "
                     f"specific event id) has been bound to the chain in this stage "
                     f"— the upstream E8 callers must be labelled by a subsequent "
                     f"stage (string refs, IAT usage, or dispatcher-switch binding).\n")
        else:
            fh.write(f"**No chain reaches a named detection trigger.** "
                     f"{len(indirect_callers)} indirect-call match(es), "
                     f"{len(enclosing_fns)} enclosing fn(s), "
                     f"{direct_e8_upstream} upstream `E8` caller(s). The writer "
                     f"`0x{TARGET_FN:08x}` remains orphaned under the simple "
                     f"load+call pattern; the real call must flow through a more "
                     f"obfuscated construct (e.g. SIB-indexed table load, "
                     f"VMProtect-wrapped dispatch, run-time computed pointer, or "
                     f"a function pointer imported into another binary).\n")

        fh.write("\n## Reproducibility\n\n```bash\npython svc_vtable_indirect_callers.py\n```\n")

    # --------------------------------------------------------- stdout summary
    print("")
    print("=== summary ===")
    print(f"indirect_callers_found = {len(indirect_callers)}")
    print(f"enclosing_fns          = {len(enclosing_fns)}")
    print(f"direct_e8_upstream     = {direct_e8_upstream}")

    pe.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
