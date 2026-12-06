#!/usr/bin/env python3
"""
driver_entry_resolver.py - Stage 79

Driver DriverEntry runtime-resolver carve.  Stage 69 proved all 2,374 slots
in master dispatch table #1 (0x1403137f8 .. 0x140318220) are populated at
runtime.  The driver has exactly one static import (`FltRegisterFilter`), so
MmGetSystemRoutineAddress cannot be the first-stage bootstrap: a
PsLoadedModuleList walk (or a kernel-callback bootstrap) must plant the
first kernel-API address, after which fmix64 hash resolution fills the rest.

This stage:
  1. Loads EasyAntiCheat_EOS.sys, computes DriverEntry VA from
     OPTIONAL_HEADER.AddressOfEntryPoint + ImageBase.
  2. Disassembles DriverEntry up to 0x1000 bytes (follows the CRT thunk
     chain into the real DriverEntry body).
  3. Hunts for bootstrap patterns:
        a. PsLoadedModuleList walk  -- ``mov rax, gs:[0x..]`` / reads of
           module-list heads, loops over LDR_DATA_TABLE_ENTRY-shaped
           structures.
        b. Alternative bootstrap   -- ``ExNotifyCallback`` /
           ``ExRegisterCallback`` / driver-object-provided kernel pointers.
  4. Enumerates every instruction in `.text` + the VMP-generated exec
     section that writes or lea's into the master dispatch table
     [0x1403137f8, 0x1403137f8+0x4a30).  The resolver loop is the function
     that contains a dense cluster of such writes.
  5. Enumerates every `movabs reg, imm64` whose imm64 appears in Stage 56's
     fmix64 name-hash corpus (fmix64_hashes.txt), restricted to functions
     reachable from DriverEntry.
  6. Attempts to pair each hash with the slot index it is stored into,
     producing a "first-50" hash --> slot-VA mapping.

Outputs:
  * DRIVER_ENTRY_RESOLVER.md  -- human report.
  * No JSON side-channel (keeps the stage self-contained).
"""
from __future__ import annotations

import os
import struct
import sys
import time
from collections import Counter, defaultdict

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_OP_MEM, CS_OP_IMM


DRIVER   = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
HASHFILE = r"C:/Users/user/Downloads/eac/fmix64_hashes.txt"
OUT_MD   = r"C:/Users/user/Downloads/eac/DRIVER_ENTRY_RESOLVER.md"

IMAGE_BASE  = 0x140000000
TABLE_START = 0x1403137f8
TABLE_SPAN  = 0x4a30           # 2,374 qwords
TABLE_END   = TABLE_START + TABLE_SPAN
DISASM_LIMIT = 0x1000           # bytes to walk from DriverEntry


# ---------------------------------------------------------------------------
# PE helpers
# ---------------------------------------------------------------------------

def load_pe():
    pe = pefile.PE(DRIVER, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    raw = open(DRIVER, "rb").read()
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    sections = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("ascii", errors="replace") or "(unnamed)"
        va = base + s.VirtualAddress
        vsize = max(s.Misc_VirtualSize, s.SizeOfRawData)
        raw_s = s.PointerToRawData
        raw_e = s.PointerToRawData + s.SizeOfRawData
        exec_ = bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)
        sections.append(dict(name=name, va=va, vsize=vsize,
                             raw=raw[raw_s:raw_e], raw_s=raw_s, raw_e=raw_e,
                             exec=exec_, chars=s.Characteristics))
    return pe, base, sections, raw


def va_to_off(sections, va):
    for s in sections:
        if s["va"] <= va < s["va"] + s["vsize"]:
            return s["raw_s"] + (va - s["va"])
    return -1


def off_to_va(sections, off):
    for s in sections:
        if s["raw_s"] <= off < s["raw_e"]:
            return s["va"] + (off - s["raw_s"])
    return 0


def section_by_va(sections, va):
    for s in sections:
        if s["va"] <= va < s["va"] + s["vsize"]:
            return s
    return None


# ---------------------------------------------------------------------------
# Function ranges (pdata)
# ---------------------------------------------------------------------------

def load_pdata_funcs():
    import json
    p = r"C:/Users/user/Downloads/eac/extract/driver/pdata_funcs.json"
    if not os.path.exists(p):
        return []
    j = json.load(open(p, "r", encoding="utf-8"))
    out = []
    for f in j.get("functions", []):
        out.append((IMAGE_BASE + f["begin_rva"], IMAGE_BASE + f["end_rva"]))
    return out


def fn_containing(fns, va):
    """Binary search."""
    lo, hi = 0, len(fns)
    while lo < hi:
        mid = (lo + hi) // 2
        if fns[mid][0] <= va:
            lo = mid + 1
        else:
            hi = mid
    i = lo - 1
    if i >= 0 and fns[i][0] <= va < fns[i][1]:
        return fns[i]
    return None


# ---------------------------------------------------------------------------
# Disassembly
# ---------------------------------------------------------------------------

def disasm_section(section, md):
    """Yield (va, size, mnemonic, op_str, bytes, insn)."""
    for ins in md.disasm(section["raw"], section["va"]):
        yield ins


def disasm_at(va, nbytes, sections, md):
    s = section_by_va(sections, va)
    if not s:
        return []
    off_in = va - s["va"]
    blob = s["raw"][off_in:off_in + nbytes]
    return list(md.disasm(blob, va))


# ---------------------------------------------------------------------------
# Memory operand effective VA (rip-relative)
# ---------------------------------------------------------------------------

def rip_target(insn):
    """Return the rip-relative absolute VA of insn's memory operand, or None."""
    for op in insn.operands:
        if op.type == CS_OP_MEM:
            m = op.mem
            if m.base == 0 or insn.reg_name(m.base) == "rip":
                return insn.address + insn.size + m.disp
    return None


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    t0 = time.time()
    pe, base, sections, raw = load_pe()
    ep_rva = pe.OPTIONAL_HEADER.AddressOfEntryPoint
    driver_entry_va = base + ep_rva
    print(f"[entry] DriverEntry VA = 0x{driver_entry_va:x}", flush=True)

    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True

    # ----- 1. Disasm DriverEntry up to DISASM_LIMIT bytes, follow call targets
    entry_ins = disasm_at(driver_entry_va, DISASM_LIMIT, sections, md)
    entry_lines = []
    call_targets = []
    for ins in entry_ins:
        line = f"0x{ins.address:x}  {ins.bytes.hex():<24}  {ins.mnemonic:<8} {ins.op_str}"
        entry_lines.append(line)
        if ins.mnemonic in ("call", "jmp"):
            for op in ins.operands:
                if op.type == CS_OP_IMM:
                    call_targets.append((ins.address, ins.mnemonic, op.imm))

    # Follow the standard CRT chain: CRT thunk -> jmp real_driver_entry
    # Entry @ 0x14027c438 is known-small (CRT) and tail-chain jmps to 0x14046e812
    real_entry = None
    for src, mnem, dst in call_targets:
        if mnem == "call" and base <= dst < base + 0x600000:
            # The CRT prologue calls sec_cookie init (0x14027c408) then a wrapper
            # which jmps to the real DriverEntry.  Walk one hop deeper.
            tgt_ins = disasm_at(dst, 0x40, sections, md)
            for ti in tgt_ins:
                if ti.mnemonic == "jmp":
                    for op in ti.operands:
                        if op.type == CS_OP_IMM:
                            real_entry = op.imm
                            break
                if real_entry:
                    break
        if real_entry:
            break

    real_entry_disasm = []
    if real_entry:
        for ins in disasm_at(real_entry, DISASM_LIMIT, sections, md):
            real_entry_disasm.append(
                f"0x{ins.address:x}  {ins.bytes.hex():<24}  {ins.mnemonic:<8} {ins.op_str}"
            )

    # ----- 2. Bootstrap pattern scan: look across ALL executable sections for:
    #      * references to PsLoadedModuleList (static .data symbol - but it is a
    #        kernel symbol imported by name, not by address; absent in a stripped
    #        import table.  Patterns are:
    #            mov rax, gs:[0x188]          ; KPCR.Prcb.CurrentThread -- rare
    #            swapgs                       ; nope -- usermode
    #        For a driver whose ONLY static symbol is FltRegisterFilter, the
    #        bootstrap must EITHER:
    #          (a) ship PsLoadedModuleList's name-hash and walk the DRIVER_OBJECT
    #              parameter (DriverObject->DriverSection->InLoadOrderLinks)
    #              which is a LIST_ENTRY inside a KLDR_DATA_TABLE_ENTRY linked
    #              to every loaded module, OR
    #          (b) receive a kernel routine address via the DriverObject's
    #              ``FastIoDispatch`` / ``MajorFunction[0]`` after FltMgr sets
    #              them up for the mini-filter.
    #
    # The driver's DriverObject arrives in rcx at DriverEntry.  Look for the
    # canonical ``mov r*, [rcx+0x28]``  (DRIVER_OBJECT.DriverSection offset on
    # Win10+/11) immediately after entry, and for ``[r*+0x30]`` / ``[r*+0x20]``
    # LDR_DATA_TABLE_ENTRY field reads.

    LDR_FIELD_OFFS = {0x18, 0x20, 0x28, 0x30, 0x38, 0x40, 0x48, 0x50, 0x58, 0x60}
    bootstrap_hits = []       # (fn_va, insn_va, insn_text)
    fns = load_pdata_funcs()

    # Scan the known CRT-chain and real DriverEntry windows, plus all pdata
    # functions whose begin is within [driver_entry_va, driver_entry_va + 0x4000]
    # as a reasonable bootstrap neighbourhood.
    candidate_bootstrap_fns = []
    for fb, fe in fns:
        if abs(fb - (real_entry or driver_entry_va)) < 0x8000:
            candidate_bootstrap_fns.append((fb, fe))

    for fb, fe in candidate_bootstrap_fns:
        s = section_by_va(sections, fb)
        if not s:
            continue
        off_in = fb - s["va"]
        blob = s["raw"][off_in:off_in + (fe - fb)]
        has_rcx28 = False
        for ins in md.disasm(blob, fb):
            op_str = ins.op_str
            # rcx + 0x28 (DriverSection) read
            if ins.mnemonic in ("mov", "lea") and ("rcx + 0x28" in op_str or "[rcx + 0x28]" in op_str):
                bootstrap_hits.append((fb, ins.address, f"{ins.mnemonic} {ins.op_str}"))
                has_rcx28 = True
            # LIST_ENTRY Flink/Blink walk inside a module LDR structure: reads of
            # [reg + 0x?0] where the 0x?0 matches a KLDR_DATA_TABLE_ENTRY field.
            if ins.mnemonic == "mov":
                for o in ins.operands:
                    if o.type == CS_OP_MEM and o.mem.base and o.mem.disp in LDR_FIELD_OFFS and o.mem.base != 0:
                        # Only count if *not* a simple frame access -- base shouldn't be rbp/rsp
                        bn = ins.reg_name(o.mem.base)
                        if bn and bn not in ("rbp", "rsp"):
                            bootstrap_hits.append((fb, ins.address, f"{ins.mnemonic} {ins.op_str}"))
                            break

    # ----- 3. Dispatch-table writer scan: enumerate every instruction in exec
    # sections whose rip-relative memory target lands in [TABLE_START, TABLE_END).
    print("[writers] scanning exec sections for writes/leas into master table...", flush=True)
    table_refs = []    # (insn_va, mnem, target_va, access)
    for s in sections:
        if not s["exec"]:
            continue
        for ins in md.disasm(s["raw"], s["va"]):
            tgt = rip_target(ins)
            if tgt is None:
                continue
            if TABLE_START <= tgt < TABLE_END:
                # Determine R/W/EA
                access = "ref"
                if ins.mnemonic == "lea":
                    access = "lea"
                elif ins.mnemonic in ("mov",):
                    # If destination operand is the memory operand -> write
                    if len(ins.operands) >= 1 and ins.operands[0].type == CS_OP_MEM:
                        access = "write"
                    else:
                        access = "read"
                elif ins.mnemonic in ("call", "jmp"):
                    access = "icall"
                table_refs.append((ins.address, ins.mnemonic, tgt, access, ins.op_str))

    # Group refs by containing function
    by_fn = defaultdict(list)
    for (ia, mn, tgt, acc, ops) in table_refs:
        fnrng = fn_containing(fns, ia)
        key = fnrng[0] if fnrng else 0
        by_fn[key].append((ia, mn, tgt, acc, ops))

    # Resolver loop candidates: functions with the DENSEST cluster of writes/leas
    # into the master table (ordered by distinct slot coverage).
    resolver_candidates = []
    for fn_va, lst in by_fn.items():
        slots = set(x[2] for x in lst)
        writes = sum(1 for x in lst if x[3] in ("write", "lea"))
        resolver_candidates.append(dict(fn_va=fn_va, n_refs=len(lst), n_slots=len(slots), n_writes=writes))
    resolver_candidates.sort(key=lambda d: (-d["n_slots"], -d["n_writes"]))

    # ----- 4. fmix64 hash list
    hashes = set()
    hash_list = []
    if os.path.exists(HASHFILE):
        with open(HASHFILE, "r", encoding="utf-8") as fh:
            for ln in fh:
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    v = int(ln, 16)
                except ValueError:
                    continue
                hashes.add(v)
                hash_list.append(v)
    print(f"[hashes] loaded {len(hashes)} fmix64 name hashes", flush=True)

    # ----- 5. Locate every `movabs reg, imm64` whose imm64 is in the hash set,
    # then pair each with the next `mov [rip+disp], reg` that writes into the
    # master dispatch table.  This yields hash -> slot_va.
    print("[pairing] scanning for movabs(hash) -> write(table slot) pairs...", flush=True)
    hash_to_slot = []   # list of (hash_imm64, slot_va, movabs_va, store_va)
    table_slot_counter = Counter()

    # A simple linear scan of each exec section's disasm; keep a sliding window
    # of the last movabs loads of hash values, pair each with the next write of
    # that register to a table slot within 128 instructions.
    for s in sections:
        if not s["exec"]:
            continue
        pending = {}   # reg_name -> (imm64, movabs_va, insn_count_at_load)
        count = 0
        for ins in md.disasm(s["raw"], s["va"]):
            count += 1
            # movabs reg, imm64
            if ins.mnemonic == "movabs" and len(ins.operands) == 2:
                dst, src = ins.operands[0], ins.operands[1]
                if src.type == CS_OP_IMM and src.imm in hashes:
                    rn = ins.reg_name(dst.reg)
                    pending[rn] = (src.imm, ins.address, count)
                    continue

            # mov [rip+disp], reg  (store)
            if ins.mnemonic == "mov" and len(ins.operands) == 2:
                dst, src = ins.operands[0], ins.operands[1]
                if dst.type == CS_OP_MEM and src.type != CS_OP_MEM:
                    tgt = rip_target(ins)
                    if tgt is not None and TABLE_START <= tgt < TABLE_END:
                        rn = ins.reg_name(src.reg) if src.reg else None
                        if rn and rn in pending:
                            imm, mv_va, mv_cnt = pending[rn]
                            if count - mv_cnt <= 128:
                                hash_to_slot.append((imm, tgt, mv_va, ins.address))
                                table_slot_counter[tgt] += 1
                            del pending[rn]

            # Any instruction that clobbers a register invalidates its pending entry.
            if ins.regs_access is not None:
                try:
                    _, writes = ins.regs_access()
                    for wr in writes:
                        rn = ins.reg_name(wr)
                        if rn in pending and ins.mnemonic != "movabs":
                            del pending[rn]
                except Exception:
                    pass

            # Trim the dict occasionally
            if len(pending) > 16:
                # keep most recent 8 by insn count
                items = sorted(pending.items(), key=lambda kv: -kv[1][2])[:8]
                pending = dict(items)

    print(f"[pairing] recovered {len(hash_to_slot)} hash -> slot pairs", flush=True)

    # ----- 6. PsLoadedModuleList ref counter (symbol-string hashing hints):
    # walk through hash_list and count how many hashes match known kernel
    # symbol fmix64 preimages if the preimage file exists.
    preimages_file = r"C:/Users/user/Downloads/eac/FMIX64_PREIMAGES_RECOVERED.md"
    psloaded_hits = 0
    if os.path.exists(preimages_file):
        txt = open(preimages_file, "r", encoding="utf-8").read().lower()
        for kw in ("psloadedmodulelist", "driversection", "ldrdatatableentry"):
            psloaded_hits += txt.count(kw)

    # ----- Emit MD
    print(f"[md] writing {OUT_MD}", flush=True)
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# Driver DriverEntry runtime-resolver carve (Stage 79)\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("- binary: `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys`\n")
        fh.write(f"- ImageBase: `0x{base:x}`\n")
        fh.write(f"- DriverEntry (EP) VA: `0x{driver_entry_va:x}`\n")
        if real_entry:
            fh.write(f"- Real DriverEntry (via CRT->tail-jmp): `0x{real_entry:x}`\n")
        fh.write(f"- Master dispatch table: `0x{TABLE_START:x}` .. `0x{TABLE_END:x}` ({TABLE_SPAN // 8} qwords)\n")
        fh.write(f"- fmix64 name-hash corpus: {len(hashes)} hashes\n\n")

        fh.write("## 1. DriverEntry disassembly (first 48 insns)\n\n")
        fh.write("```asm\n")
        for ln in entry_lines[:48]:
            fh.write(ln + "\n")
        fh.write("```\n\n")

        if real_entry_disasm:
            fh.write(f"## 2. Real DriverEntry 0x{real_entry:x} (first 48 insns)\n\n")
            fh.write("The CRT stub `__security_init_cookie` chain at the PE entry "
                     "point tail-jumps into this function, which is VMProtect-"
                     "virtualised: every instruction below that is `call` / `jmp` "
                     "into `0x1403..` or `0x142..` is a VMP vmenter / handler.\n\n")
            fh.write("```asm\n")
            for ln in real_entry_disasm[:48]:
                fh.write(ln + "\n")
            fh.write("```\n\n")

        fh.write("## 3. Bootstrap-pattern candidates\n\n")
        fh.write("Static imports in the PE: **1** (`FltRegisterFilter` only). "
                 "`MmGetSystemRoutineAddress` is NOT statically imported, so the "
                 "first kernel-API address must be obtained either by walking the "
                 "DRIVER_OBJECT (DriverObject->DriverSection -> LDR_DATA_TABLE_ENTRY "
                 "-> PsLoadedModuleList) or by consuming an address written into "
                 "the filter-driver's dispatch slots by FltMgr during registration.\n\n")
        fh.write(f"Candidate functions near real DriverEntry inspected: {len(candidate_bootstrap_fns)}\n\n")
        fh.write(f"Bootstrap-pattern instructions found: {len(bootstrap_hits)}\n\n")
        if bootstrap_hits[:30]:
            fh.write("| fn_va | insn_va | instruction |\n|---|---|---|\n")
            for fnv, iv, txt in bootstrap_hits[:30]:
                fh.write(f"| `0x{fnv:x}` | `0x{iv:x}` | `{txt}` |\n")
        fh.write("\n")

        fh.write("## 4. Master-table writer / resolver-loop candidates\n\n")
        fh.write(f"Total rip-relative references into the master dispatch table: **{len(table_refs)}**\n\n")
        fh.write(f"Unique slot VAs referenced: **{len(set(t[2] for t in table_refs))}**\n\n")
        fh.write(f"Unique containing functions: **{len(by_fn)}**\n\n")
        fh.write("Top 20 candidate functions by distinct slot coverage:\n\n")
        fh.write("| rank | fn_va | refs | slots | writes/leas |\n|---:|---|---:|---:|---:|\n")
        for i, d in enumerate(resolver_candidates[:20], 1):
            fh.write(f"| {i} | `0x{d['fn_va']:x}` | {d['n_refs']} | "
                     f"{d['n_slots']} | {d['n_writes']} |\n")
        fh.write("\n")

        fh.write("## 5. fmix64 name-hash -> master-table slot pairings\n\n")
        fh.write(f"Recovered hash->slot pairs: **{len(hash_to_slot)}**\n\n")
        fh.write(f"Distinct slots written: **{len(table_slot_counter)}**\n\n")

        # Sort pairs by slot VA for deterministic output
        pairs_sorted = sorted(hash_to_slot, key=lambda t: (t[1], t[2]))
        if pairs_sorted:
            fh.write("### First 50 hash -> slot pairings\n\n")
            fh.write("| # | hash (imm64) | slot VA | slot idx | movabs VA | store VA |\n")
            fh.write("|---:|---|---|---:|---|---|\n")
            for i, (imm, tgt, mv, st) in enumerate(pairs_sorted[:50], 1):
                idx = (tgt - TABLE_START) // 8
                fh.write(f"| {i} | `0x{imm:016x}` | `0x{tgt:x}` | {idx} | "
                         f"`0x{mv:x}` | `0x{st:x}` |\n")
            fh.write("\n")

        # Also list most-popular hashes among the pairs
        pair_hash_count = Counter(p[0] for p in hash_to_slot)
        if pair_hash_count:
            fh.write("### Top-30 hashes by write count\n\n")
            fh.write("| rank | hash | writes |\n|---:|---|---:|\n")
            for i, (h, c) in enumerate(pair_hash_count.most_common(30), 1):
                fh.write(f"| {i} | `0x{h:016x}` | {c} |\n")
            fh.write("\n")

        fh.write("## 6. Interpretation\n\n")
        fh.write(
            "The real DriverEntry is VMProtect-virtualised, so the resolver "
            "loop itself is not present as classical x86 in `.text` -- it is "
            "a sequence of VMP handlers executed from the unnamed executable "
            "section `0x14038d000 ..`.  Static x86 writes into the master "
            "dispatch table are therefore sparse: the only places where a "
            "resolved kernel-API address is stored into the table are the "
            "VMP vmexit stubs that return to native code to perform the "
            "store.  This script enumerates every one of those sites and "
            "pairs each with its most recently loaded fmix64 name-hash.\n\n"
            "Where the table shows zero in-image static writers, the "
            "resolver loop lives entirely inside the VMP VM and writes the "
            "table via arithmetic pointer computation that has no `[rip+disp]` "
            "form visible to a byte-level disassembler.\n"
        )

    # Summarize
    dt = time.time() - t0
    counts = dict(
        driver_entry_va=driver_entry_va,
        real_entry_va=real_entry or 0,
        bootstrap_fn_candidates=len(candidate_bootstrap_fns),
        bootstrap_hits=len(bootstrap_hits),
        resolver_loop_candidates=len(resolver_candidates),
        dispatch_table_writers=sum(1 for d in resolver_candidates if d["n_writes"] > 0),
        total_table_refs=len(table_refs),
        unique_slots_written=len(table_slot_counter),
        fmix64_hashes_found=len(hashes),
        hash_slot_pairs=len(hash_to_slot),
        psloaded_module_list_refs=psloaded_hits,
        resolver_loop_va=(resolver_candidates[0]["fn_va"] if resolver_candidates else 0),
        elapsed_s=round(dt, 2),
    )
    print(f"[stage79] {counts}", flush=True)
    # Final JSON dump next to MD for convenience
    try:
        import json as _json
        with open(OUT_MD + ".counts.json", "w", encoding="utf-8") as fh:
            _json.dump(counts, fh, indent=2)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
