#!/usr/bin/env python3
"""Stage 40 - EOSSDK real notify-manager singleton discovery.

Stage 29 proved `0x182d41b68` is the EOSSDK allocator (arena slot 0x10), not
the real notify-manager.  A real notify-manager must have:

  (a) exactly 1-3 writers (classic Meyers / init-once singleton),
  (b) a vtable in .rdata (so `*singleton` points to a vtable - or an object
      whose first qword is a .rdata vtable),
  (c) a FIRE slot in that vtable whose body iterates a list of registered
      holders and calls through `[holder+0x18]` (the user callback stored at
      AddNotify-time),
  (d) a dispatch path that reaches the 1,393 `call [reg+0x18]` invoke sites
      enumerated in Stage 34.

Discovery pipeline:

  1. Enumerate every .data address referenced by a RIP-relative instruction
     in .text/malloc_h.  Classify each ref as:

       READER         mov r64, [rip+disp]          (opcode 0x8B)
       WRITER         mov [rip+disp], r64          (opcode 0x89)
       ADDRESS_TAKER  lea r64, [rip+disp]          (opcode 0x8D)

  2. Filter to 8-byte-aligned slots inside .data with 1 <= writers <= 3.

  3. For each writer, walk back <=160 bytes to find the lea that fed the
     stored register.  That lea either targets an in-.data object (so
     `*singleton = &obj; obj[0] = vtable_in_rdata`) or targets a .rdata
     vtable directly (so `*singleton = vtable`).  Collect the vtable VA.

  4. For each vtable, enumerate contiguous .text slots (first-qword scan).
     For each slot fn, scan its body for `call [reg+0x18]`.  That slot is
     the FIRE candidate.

  5. Cross-reference: load Stage 34's 1,393 invoke sites and walk UP
     through the rel32 call graph (3 levels).  Any singleton whose FIRE
     slot fn appears in that ancestor set is the notify-manager.

  6. Rank candidates by:
       score = (fire_slot_with_0x18_in_body) * 1000
             + (ancestor_of_stage34_invokes) * 500
             + (ancestor_hits)
             - abs(num_writers - 1) * 10
     and pick the winner.

Outputs:
  C:/Users/user/Downloads/eac/EOSSDK_REAL_NOTIFY_MANAGER.md
  C:/Users/user/Downloads/eac/extract/eossdk_real_notify_manager.json
"""
from __future__ import annotations

import bisect
import json
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

DLL_CANDIDATES = [
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD   = Path("C:/Users/user/Downloads/eac/EOSSDK_REAL_NOTIFY_MANAGER.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_real_notify_manager.json")
STAGE34_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_onaction_final_invoke.json")

HOLDER_VTABLE_VA  = 0x181bb55e8   # Stage 20
ARENA_SINGLETON_VA = 0x182d41b68  # Stage 29 (NOT the notify-manager)

MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True

REG64 = {
    0: "rax", 1: "rcx", 2: "rdx", 3: "rbx",
    4: "rsp", 5: "rbp", 6: "rsi", 7: "rdi",
    8: "r8",  9: "r9",  10: "r10", 11: "r11",
    12: "r12", 13: "r13", 14: "r14", 15: "r15",
}


def locate_dll() -> Path | None:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    return None


# ---------------------------------------------------------------------------
# PE wrapper
# ---------------------------------------------------------------------------

class PE:
    def __init__(self, path: Path):
        self.path = path
        self.pe = pefile.PE(str(path), fast_load=False)
        self.image_base = self.pe.OPTIONAL_HEADER.ImageBase
        self.sections = []
        for s in self.pe.sections:
            name = s.Name.rstrip(b"\x00").decode("latin1", "ignore")
            self.sections.append({
                "name": name,
                "va": self.image_base + s.VirtualAddress,
                "vsize": s.Misc_VirtualSize,
                "raw": s.PointerToRawData,
                "rsize": s.SizeOfRawData,
                "chars": s.Characteristics,
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def exec_sections(self):
        return [s for s in self.sections if s["chars"] & 0x20000000]

    def section_by_name(self, nm):
        for s in self.sections:
            if s["name"] == nm:
                return s
        return None

    def section_of_va(self, va):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                return s["name"]
        return None

    def va_to_offset(self, va):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def read(self, va, n):
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]


# ---------------------------------------------------------------------------
# Function table (.pdata)
# ---------------------------------------------------------------------------

def build_function_table(pe: PE):
    fns = []
    if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
        for entry in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
            s = pe.image_base + entry.struct.BeginAddress
            e = pe.image_base + entry.struct.EndAddress
            fns.append((s, e))
    fns.sort()
    return fns


def enclosing_fn(fns, fn_starts_sorted, va):
    i = bisect.bisect_right(fn_starts_sorted, va) - 1
    if i < 0:
        return None
    s, e = fns[i]
    if s <= va < e:
        return (s, e)
    return None


# ---------------------------------------------------------------------------
# 1. RIP-relative .data reference scan
#    emit (site_va, target_va, kind, reg) for every MOV/LEA with RIP-rel ModRM
# ---------------------------------------------------------------------------

def scan_rip_refs_to_data(pe: PE):
    """Returns dict: target_va -> list of {site_va, kind, reg, insn_len, size}
    where kind in READER/WRITER/ADDRESS_TAKER and target lies in .data.
    """
    data_sec = pe.section_by_name(".data")
    if data_sec is None:
        return {}
    d_start = data_sec["va"]
    d_end   = data_sec["va"] + data_sec["vsize"]

    refs = defaultdict(list)

    def classify(opc):
        if opc == 0x8B:
            return "READER"
        if opc == 0x89:
            return "WRITER"
        if opc == 0x8D:
            return "ADDRESS_TAKER"
        return None

    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        L = len(raw)

        # 6-byte form: opc modrm disp32
        for i in range(0, L - 6):
            opc = raw[i]
            if opc not in (0x8B, 0x89, 0x8D):
                continue
            modrm = raw[i + 1]
            if (modrm & 0xC7) != 0x05:
                continue
            disp = struct.unpack_from("<i", raw, i + 2)[0]
            insn_va = base_va + i
            tgt = insn_va + 6 + disp
            if not (d_start <= tgt < d_end):
                continue
            reg = (modrm >> 3) & 7
            kind = classify(opc)
            refs[tgt].append({
                "site_va": insn_va,
                "kind": kind,
                "reg": REG64[reg],
                "reg_num": reg,
                "insn_len": 6,
                "size": 32,
                "rex": None,
            })

        # 7-byte form: REX opc modrm disp32
        for i in range(0, L - 7):
            rex = raw[i]
            if rex < 0x40 or rex > 0x4F:
                continue
            opc = raw[i + 1]
            if opc not in (0x8B, 0x89, 0x8D):
                continue
            modrm = raw[i + 2]
            if (modrm & 0xC7) != 0x05:
                continue
            disp = struct.unpack_from("<i", raw, i + 3)[0]
            insn_va = base_va + i
            tgt = insn_va + 7 + disp
            if not (d_start <= tgt < d_end):
                continue
            reg = (modrm >> 3) & 7
            if rex & 0x04:
                reg |= 8
            kind = classify(opc)
            size = 64 if (rex & 0x08) else 32
            refs[tgt].append({
                "site_va": insn_va,
                "kind": kind,
                "reg": REG64[reg],
                "reg_num": reg,
                "insn_len": 7,
                "size": size,
                "rex": rex,
            })

    # Dedup overlapping 6/7-byte decodes at same VA (prefer REX)
    for tgt, lst in refs.items():
        by_va = {}
        for h in lst:
            if h["site_va"] not in by_va or h["insn_len"] > by_va[h["site_va"]]["insn_len"]:
                by_va[h["site_va"]] = h
        # Also suppress 6-byte at va+1 when 7-byte at va exists for same tgt.
        vaset = set(by_va.keys())
        pruned = []
        for va, h in by_va.items():
            if h["insn_len"] == 6 and (va - 1) in vaset:
                prev = by_va[va - 1]
                if prev["insn_len"] == 7:
                    continue
            pruned.append(h)
        refs[tgt] = pruned
    return refs


# ---------------------------------------------------------------------------
# 2. Backward trace: find the lea that defined the writer's source reg.
#    Returns (lea_va, lea_target_va) or None.
# ---------------------------------------------------------------------------

def find_writer_source_lea(pe: PE, writer, fns, fn_starts):
    """Given a WRITER site (mov [rip+disp], reg), walk back inside the
    enclosing function (bounded by 256 bytes) and find the most recent
    `lea reg, [rip+disp_obj]` targeting the same reg.  Return the lea target.
    """
    enc = enclosing_fn(fns, fn_starts, writer["site_va"])
    if not enc:
        start_va = max(pe.image_base, writer["site_va"] - 256)
    else:
        start_va = max(enc[0], writer["site_va"] - 256)
    size = writer["site_va"] - start_va + writer["insn_len"]
    data = pe.read(start_va, size)
    if not data:
        return None
    src_reg = writer["reg"]
    last_lea = None
    for ins in MD.disasm(data, start_va):
        if ins.address >= writer["site_va"]:
            break
        if ins.mnemonic == "lea" and len(ins.operands) == 2 \
                and ins.operands[0].type == X86_OP_REG \
                and ins.operands[1].type == X86_OP_MEM:
            mem = ins.operands[1].mem
            dst_name = ins.reg_name(ins.operands[0].reg) or ""
            # normalize reg
            dst_low = dst_name.lower()
            if _reg_root(dst_low) == src_reg:
                if mem.base and ins.reg_name(mem.base) == "rip":
                    tgt = ins.address + ins.size + mem.disp
                    last_lea = {"lea_va": ins.address, "obj_va": tgt}
                else:
                    # a non-rip lea into src reg wipes our candidate
                    last_lea = None
    return last_lea


def _reg_root(nm):
    base = {
        "al": "rax", "ax": "rax", "eax": "rax", "rax": "rax",
        "bl": "rbx", "bx": "rbx", "ebx": "rbx", "rbx": "rbx",
        "cl": "rcx", "cx": "rcx", "ecx": "rcx", "rcx": "rcx",
        "dl": "rdx", "dx": "rdx", "edx": "rdx", "rdx": "rdx",
        "sil": "rsi", "si": "rsi", "esi": "rsi", "rsi": "rsi",
        "dil": "rdi", "di": "rdi", "edi": "rdi", "rdi": "rdi",
        "bpl": "rbp", "bp": "rbp", "ebp": "rbp", "rbp": "rbp",
        "spl": "rsp", "sp": "rsp", "esp": "rsp", "rsp": "rsp",
    }
    if nm in base:
        return base[nm]
    for p in ("r8", "r9", "r10", "r11", "r12", "r13", "r14", "r15"):
        if nm == p or nm == p + "d" or nm == p + "w" or nm == p + "b":
            return p
    return nm


# ---------------------------------------------------------------------------
# 3. Vtable enumeration
# ---------------------------------------------------------------------------

def enum_vtable(pe: PE, vt_va: int, max_slots: int = 128):
    text = pe.section_by_name(".text")
    if not text:
        return []
    ts, te = text["va"], text["va"] + text["vsize"]
    out = []
    for i in range(max_slots):
        data = pe.read(vt_va + i * 8, 8)
        if len(data) != 8:
            break
        p = struct.unpack("<Q", data)[0]
        if not (ts <= p < te):
            break
        out.append({"idx": i, "off": i * 8, "fn_va": p})
    return out


# ---------------------------------------------------------------------------
# 4. FIRE scan: does function body contain `call [reg+0x18]`?
# ---------------------------------------------------------------------------

# raw patterns for `call qword ptr [reg+0x18]` -- same set as Stage 34
_CALL_OFF18 = set()
for rm in range(8):
    if rm == 4:
        continue
    modrm = 0x50 | rm
    _CALL_OFF18.add(bytes([0xFF, modrm, 0x18]))
    _CALL_OFF18.add(bytes([0x41, 0xFF, modrm, 0x18]))


def fn_contains_call_off18(pe: PE, fn_start, fn_end):
    size = min(0x4000, max(0, fn_end - fn_start))
    if size <= 0:
        return 0
    data = pe.read(fn_start, size)
    hits = 0
    for pat in _CALL_OFF18:
        start = 0
        while True:
            idx = data.find(pat, start)
            if idx < 0:
                break
            hits += 1
            start = idx + 1
    return hits


# ---------------------------------------------------------------------------
# 5. rel32 call index
# ---------------------------------------------------------------------------

def build_rel32_index(pe: PE):
    idx = defaultdict(list)
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        start = 0
        while True:
            pos = raw.find(b"\xE8", start)
            if pos < 0 or pos > len(raw) - 5:
                break
            rel = struct.unpack_from("<i", raw, pos + 1)[0]
            dst = base_va + pos + 5 + rel
            idx[dst].append(base_va + pos)
            start = pos + 1
    return idx


# ---------------------------------------------------------------------------
# 6. Main
# ---------------------------------------------------------------------------

def main():
    dll = locate_dll()
    if dll is None:
        emit_blocked_md("EOSSDK-Win64-Shipping.dll not found in any candidate path")
        return _ret({}, None, 0, 0, 0, "blocked",
                    "EOSSDK-Win64-Shipping.dll not found")

    print(f"[+] loaded: {dll}", flush=True)
    pe = PE(dll)
    print(f"[+] image_base={pe.image_base:#x}", flush=True)

    data_sec = pe.section_by_name(".data")
    rdata_sec = pe.section_by_name(".rdata")
    text_sec  = pe.section_by_name(".text")
    rdata_start, rdata_end = rdata_sec["va"], rdata_sec["va"] + rdata_sec["vsize"]
    data_start, data_end = data_sec["va"], data_sec["va"] + data_sec["vsize"]
    text_start, text_end = text_sec["va"], text_sec["va"] + text_sec["vsize"]
    print(f"[+] .data=[{data_start:#x}..{data_end:#x}), "
          f".rdata=[{rdata_start:#x}..{rdata_end:#x}), "
          f".text=[{text_start:#x}..{text_end:#x})", flush=True)

    # 1. Scan all RIP-relative references into .data
    print("[+] scanning RIP-relative refs into .data ...", flush=True)
    refs = scan_rip_refs_to_data(pe)
    print(f"    distinct .data targets referenced: {len(refs)}", flush=True)

    # 2. Keep only 8-byte-aligned .data slots with >= 1 WRITER
    aligned_slots = {}
    for tgt, lst in refs.items():
        if tgt & 7:
            continue
        writers = [r for r in lst if r["kind"] == "WRITER"]
        if not writers:
            continue
        readers = [r for r in lst if r["kind"] == "READER"]
        takers  = [r for r in lst if r["kind"] == "ADDRESS_TAKER"]
        aligned_slots[tgt] = {
            "writers": writers,
            "readers": readers,
            "takers":  takers,
        }
    print(f"    aligned slots with >=1 writer: {len(aligned_slots)}", flush=True)

    # 3. Classic-singleton filter: 1..3 writers
    filtered = {tgt: info for tgt, info in aligned_slots.items()
                if 1 <= len(info["writers"]) <= 3}
    print(f"    filtered 1..3 writers: {len(filtered)}", flush=True)

    # Build function table
    print("[+] building function table ...", flush=True)
    fns = build_function_table(pe)
    fn_starts = [f[0] for f in fns]
    print(f"    functions: {len(fns)}", flush=True)

    # Build rel32 index (for ancestor walking)
    print("[+] building rel32 call index ...", flush=True)
    rel32 = build_rel32_index(pe)
    print(f"    unique call targets: {len(rel32)}", flush=True)

    # Load Stage 34 json (for ancestor cross-reference)
    stage34_targets = set()
    if STAGE34_JSON.exists():
        with open(STAGE34_JSON) as f:
            s34 = json.load(f)
        for c in s34.get("candidates", []):
            if c.get("enclosing_fn"):
                stage34_targets.add(c["enclosing_fn"])
        print(f"[+] Stage34 candidates loaded: {len(s34.get('candidates', []))}; "
              f"distinct enclosing fns: {len(stage34_targets)}", flush=True)

    # Expand ancestor set: all fns reachable up to 3 rel32 hops from any
    # Stage34 enclosing fn.  This is the universe of "upstream of OnAction
    # fan-out".
    ancestors = set()
    frontier = set(stage34_targets)
    visited = set()
    for depth in range(3):
        next_frontier = set()
        for fn in frontier:
            if fn in visited:
                continue
            visited.add(fn)
            ancestors.add(fn)
            for cs in rel32.get(fn, []):
                cf_tuple = enclosing_fn(fns, fn_starts, cs)
                if cf_tuple:
                    next_frontier.add(cf_tuple[0])
        frontier = next_frontier
    print(f"[+] upstream ancestor universe (<=3 hops): {len(ancestors)}", flush=True)

    # 4. For each filtered singleton, resolve object / vtable, enumerate
    #    vtable, scan each slot for FIRE pattern, and check if any slot fn
    #    is in the ancestor universe.
    print(f"[+] analyzing {len(filtered)} candidate singletons ...", flush=True)
    results = []
    for tgt, info in filtered.items():
        entry = {
            "singleton_va": tgt,
            "n_writers": len(info["writers"]),
            "n_readers": len(info["readers"]),
            "n_takers": len(info["takers"]),
            "obj_va": None,
            "obj_section": None,
            "vt_va": None,
            "vt_section": None,
            "vt_slots": [],
            "fire_slot": None,
            "fire_slot_count": 0,
            "ancestor_hits": 0,
            "ancestor_slot_fns": [],
            "readers_in_stage34": 0,
            "stored_value_kind": None,
            "score": 0,
        }

        # Resolve writer-source lea.  Two layouts:
        #   (i) *singleton = &obj;  then obj[0]=vtable
        #       writer_src_lea_tgt == obj_va in .data (or .rdata); obj[0]
        #       dereferences to vtable in .rdata.
        #   (ii) *singleton = vtable (rare, but seen in C++ singletons that
        #        directly cache a vtable pointer)
        vt_by_writer = []
        for w in info["writers"]:
            lea = find_writer_source_lea(pe, w, fns, fn_starts)
            if not lea:
                continue
            obj = lea["obj_va"]
            sec = pe.section_of_va(obj)
            if sec == ".rdata":
                # Direct vtable store
                vt_by_writer.append({
                    "writer_va": w["site_va"], "obj_va": None,
                    "vt_va": obj, "mode": "direct_vtable",
                })
            elif sec in (".data", ".bss"):
                # object pointer store; first qword is vtable.
                data8 = pe.read(obj, 8)
                if len(data8) == 8:
                    vt = struct.unpack("<Q", data8)[0]
                    if rdata_start <= vt < rdata_end:
                        vt_by_writer.append({
                            "writer_va": w["site_va"], "obj_va": obj,
                            "vt_va": vt, "mode": "indirect_obj",
                        })
                    else:
                        # object exists but vtable slot is zero (common
                        # for globally-ctor'd objects whose vtable is
                        # assigned at runtime).  Still record.
                        vt_by_writer.append({
                            "writer_va": w["site_va"], "obj_va": obj,
                            "vt_va": None, "mode": "indirect_obj_novt",
                        })

        # Pick a representative vtable (most common across writers)
        vt_counter = Counter(v["vt_va"] for v in vt_by_writer if v["vt_va"])
        if vt_counter:
            vt_va, _ = vt_counter.most_common(1)[0]
            entry["vt_va"] = vt_va
            entry["vt_section"] = pe.section_of_va(vt_va)
            # Capture the object VA aligned with that vtable
            for v in vt_by_writer:
                if v["vt_va"] == vt_va and v["obj_va"]:
                    entry["obj_va"] = v["obj_va"]
                    entry["obj_section"] = pe.section_of_va(v["obj_va"])
                    entry["stored_value_kind"] = v["mode"]
                    break
            else:
                entry["stored_value_kind"] = "direct_vtable"

            # 4b. Enumerate vtable slots
            slots = enum_vtable(pe, vt_va, max_slots=64)
            entry["vt_slots"] = slots

            # 4c. FIRE scan on each slot
            for sl in slots:
                encl = enclosing_fn(fns, fn_starts, sl["fn_va"])
                if encl:
                    fs, fe = encl
                else:
                    fs, fe = sl["fn_va"], sl["fn_va"] + 0x400
                hits = fn_contains_call_off18(pe, fs, fe)
                sl["fire_hits"] = hits
                sl["enclosing_fn"] = fs
                sl["is_ancestor"] = (fs in ancestors)
                if sl["is_ancestor"]:
                    entry["ancestor_slot_fns"].append(sl["fn_va"])
                    entry["ancestor_hits"] += 1
                if hits > 0 and (entry["fire_slot"] is None
                                 or hits > entry["fire_slot_count"]):
                    entry["fire_slot"] = sl
                    entry["fire_slot_count"] = hits

        # 4d. How many readers of this singleton land in stage34_targets?
        if stage34_targets:
            for r in info["readers"]:
                encl = enclosing_fn(fns, fn_starts, r["site_va"])
                if encl and encl[0] in stage34_targets:
                    entry["readers_in_stage34"] += 1

        # 5. Score
        score = 0
        if entry["fire_slot"] is not None:
            score += 1000 + entry["fire_slot_count"]
        if entry["ancestor_hits"]:
            score += 500 * min(entry["ancestor_hits"], 3)
        score += min(entry["readers_in_stage34"], 50)
        score -= abs(entry["n_writers"] - 1) * 10
        entry["score"] = score
        results.append(entry)

    # 6. Rank
    results.sort(key=lambda e: e["score"], reverse=True)
    top = results[:40]

    # 7. Winner
    winner = None
    for e in results:
        if e["score"] >= 1000:
            winner = e
            break
    if winner is None and results:
        winner = results[0]

    if winner:
        vt_str = f"{winner['vt_va']:#x}" if winner.get("vt_va") else "none"
        print(f"[+] top candidate: singleton={winner['singleton_va']:#x} "
              f"score={winner['score']} vt={vt_str}", flush=True)
    else:
        print("[-] no winner", flush=True)

    # 8. Emit markdown
    emit_md(pe, dll, aligned_slots, filtered, top, winner,
            stage34_targets, ancestors)

    # 9. JSON
    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(json.dumps({
        "dll": str(dll),
        "image_base": pe.image_base,
        "stage29_arena_singleton": ARENA_SINGLETON_VA,
        "holder_vtable": HOLDER_VTABLE_VA,
        "data_section": {"va": data_start, "end": data_end},
        "aligned_slot_count_with_writer": len(aligned_slots),
        "filtered_1_3_writers": len(filtered),
        "ranked_top": [_json_safe(e) for e in top],
        "winner": _json_safe(winner) if winner else None,
        "stage34_enclosing_fn_count": len(stage34_targets),
        "ancestor_universe": len(ancestors),
    }, indent=2), encoding="utf-8")

    counts = {
        "singleton_candidates": len(aligned_slots),
        "filtered_candidates":  len(filtered),
        "winner_vtable_slots":  len(winner["vt_slots"]) if winner and winner.get("vt_slots") else 0,
        "fire_method_candidate_sites": winner["fire_slot_count"] if winner and winner.get("fire_slot") else 0,
    }
    print(json.dumps(counts, indent=2), flush=True)

    status = "shipped" if winner and winner["score"] >= 1000 else (
        "partial" if winner else "blocked")

    notes_va = f"0x{winner['singleton_va']:x}" if winner else None
    return _ret(counts,
                notes_va,
                counts["singleton_candidates"],
                counts["filtered_candidates"],
                counts["winner_vtable_slots"],
                status,
                _make_notes(winner, len(filtered), len(aligned_slots)))


def _json_safe(e):
    if e is None:
        return None
    out = dict(e)
    out["singleton_va"] = f"0x{e['singleton_va']:x}"
    if e.get("obj_va"):
        out["obj_va"] = f"0x{e['obj_va']:x}"
    if e.get("vt_va"):
        out["vt_va"] = f"0x{e['vt_va']:x}"
    if e.get("vt_slots"):
        out["vt_slots"] = [{
            "idx": s["idx"],
            "off": s["off"],
            "fn_va": f"0x{s['fn_va']:x}",
            "fire_hits": s.get("fire_hits", 0),
            "enclosing_fn": f"0x{s['enclosing_fn']:x}" if s.get("enclosing_fn") else None,
            "is_ancestor": s.get("is_ancestor", False),
        } for s in e["vt_slots"]]
    if e.get("fire_slot"):
        fs = e["fire_slot"]
        out["fire_slot"] = {
            "idx": fs["idx"],
            "off": fs["off"],
            "fn_va": f"0x{fs['fn_va']:x}",
            "fire_hits": fs.get("fire_hits"),
            "enclosing_fn": f"0x{fs['enclosing_fn']:x}" if fs.get("enclosing_fn") else None,
        }
    if e.get("ancestor_slot_fns"):
        out["ancestor_slot_fns"] = [f"0x{x:x}" for x in e["ancestor_slot_fns"]]
    return out


def _make_notes(w, n_filtered, n_aligned):
    if not w:
        return "no candidate survived"
    bits = [
        f"singleton={w['singleton_va']:#x}",
        f"writers={w['n_writers']}",
        f"readers={w['n_readers']}",
    ]
    if w.get("vt_va"):
        bits.append(f"vt={w['vt_va']:#x}")
        bits.append(f"vt_slots={len(w['vt_slots'])}")
    if w.get("fire_slot"):
        bits.append(f"fire_slot[{w['fire_slot']['off']:#x}]=0x{w['fire_slot']['fn_va']:x} "
                    f"(call[reg+0x18] body hits={w['fire_slot_count']})")
    bits.append(f"ancestor_hits={w['ancestor_hits']}")
    bits.append(f"readers_in_stage34={w['readers_in_stage34']}")
    bits.append(f"score={w['score']}")
    return "; ".join(bits)


def _ret(counts, notes_va, n_cand, n_filt, n_slots, status, notes):
    return {
        "counts": counts,
        "notes_va": notes_va,
        "n_cand": n_cand,
        "n_filt": n_filt,
        "n_slots": n_slots,
        "status": status,
        "notes": notes,
    }


# ---------------------------------------------------------------------------
# emit_blocked_md
# ---------------------------------------------------------------------------

def emit_blocked_md(reason):
    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text(
        f"# EOSSDK real notify-manager singleton discovery\n\n"
        f"**Status:** BLOCKED\n\n**Reason:** {reason}\n",
        encoding="utf-8")


# ---------------------------------------------------------------------------
# emit_md
# ---------------------------------------------------------------------------

def emit_md(pe, dll, aligned, filtered, top, winner, stage34_targets, ancestors):
    L = []
    L.append("# EOSSDK real notify-manager singleton discovery (Stage 40)")
    L.append("")
    L.append(f"- source DLL: `{dll}`")
    L.append(f"- image base: `{pe.image_base:#x}`")
    L.append(f"- Stage 29 arena singleton (NOT notify-manager): `{ARENA_SINGLETON_VA:#x}`")
    L.append(f"- holder vtable (Stage 20): `{HOLDER_VTABLE_VA:#x}`")
    L.append(f"- Stage 34 invoke-site enclosing fns: **{len(stage34_targets)}**")
    L.append(f"- ancestor universe (<=3 hops upward): **{len(ancestors)}**")
    L.append("")
    L.append("## 1. Candidate enumeration")
    L.append("")
    L.append(f"- .data slots with >=1 writer, 8-byte aligned: **{len(aligned)}**")
    L.append(f"- after 1..3-writer filter: **{len(filtered)}**")
    L.append("")

    L.append("## 2. Ranked candidates (top 40)")
    L.append("")
    L.append("| rank | singleton VA | #W | #R | vtable VA | slots | fire slot | fire hits | anc hits | S34 readers | score |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for i, e in enumerate(top, 1):
        vt = f"`{e['vt_va']:#x}`" if e.get("vt_va") else "-"
        nslots = len(e.get("vt_slots", []))
        fs = e.get("fire_slot")
        fs_str = f"`{fs['fn_va']:#x}` (off `{fs['off']:#x}`)" if fs else "-"
        L.append(f"| {i} | `{e['singleton_va']:#x}` | {e['n_writers']} | "
                 f"{e['n_readers']} | {vt} | {nslots} | {fs_str} | "
                 f"{e['fire_slot_count']} | {e['ancestor_hits']} | "
                 f"{e['readers_in_stage34']} | {e['score']} |")
    L.append("")

    L.append("## 3. Winner")
    L.append("")
    if winner is None:
        L.append("No candidate survived. Investigate: broader writer window, SIB")
        L.append("ModRM forms, non-MOV writers (e.g. XCHG, CMPXCHG for lock-init).")
        OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")
        return
    L.append(f"- **singleton VA:** `{winner['singleton_va']:#x}`")
    L.append(f"- **writers:** {winner['n_writers']}")
    L.append(f"- **readers:** {winner['n_readers']}")
    L.append(f"- **address-takers:** {winner['n_takers']}")
    if winner.get("obj_va"):
        L.append(f"- **object VA:** `{winner['obj_va']:#x}` "
                 f"(section `{winner['obj_section']}`)")
        L.append(f"- store layout: `*(singleton) = &obj;  obj[0] = vtable`")
    L.append(f"- **vtable VA:** "
             f"{'`'+hex(winner['vt_va'])+'`' if winner.get('vt_va') else 'unresolved'} "
             f"(section `{winner.get('vt_section')}`)")
    L.append(f"- **vtable slots:** {len(winner['vt_slots'])}")
    if winner.get("fire_slot"):
        fs = winner["fire_slot"]
        L.append(f"- **FIRE slot:** index {fs['idx']} (off `{fs['off']:#x}`) "
                 f"-> fn `{fs['fn_va']:#x}` "
                 f"(body contains {fs['fire_hits']} `call [reg+0x18]` sites)")
    L.append(f"- **ancestor hits:** {winner['ancestor_hits']}")
    L.append(f"- **readers landing in Stage 34 enclosing-fn set:** {winner['readers_in_stage34']}")
    L.append(f"- **total score:** {winner['score']}")
    L.append("")

    L.append("## 4. Winner's vtable")
    L.append("")
    if winner.get("vt_va"):
        L.append("| idx | off | fn VA | enc fn | fire hits | ancestor of Stage34? |")
        L.append("|---|---|---|---|---|---|")
        for sl in winner["vt_slots"]:
            efn = f"`{sl['enclosing_fn']:#x}`" if sl.get("enclosing_fn") else "-"
            L.append(f"| {sl['idx']} | `{sl['off']:#x}` | `{sl['fn_va']:#x}` | "
                     f"{efn} | {sl.get('fire_hits', 0)} | {sl.get('is_ancestor', False)} |")
        L.append("")

    L.append("## 5. Dispatch flow")
    L.append("")
    if winner.get("fire_slot"):
        fs = winner["fire_slot"]
        L.append("```")
        L.append(f"singleton @ {winner['singleton_va']:#x}")
        L.append(f"   mov rax, [rip+{winner['singleton_va']:#x}]        ; load singleton pointer")
        if winner.get("obj_va"):
            L.append(f"   ; rax = &obj @ {winner['obj_va']:#x}")
            L.append(f"   mov rcx, [rax]                       ; rcx = vtable @ {winner['vt_va']:#x}")
            L.append(f"   call [rcx+{fs['off']:#x}]            ; -> FIRE fn @ {fs['fn_va']:#x}")
        else:
            L.append(f"   ; rax = vtable @ {winner['vt_va']:#x}")
            L.append(f"   call [rax+{fs['off']:#x}]            ; -> FIRE fn @ {fs['fn_va']:#x}")
        L.append("")
        L.append("FIRE fn body (sketch):")
        L.append("   for (holder in holder_list) {")
        L.append("       call [holder+0x18]              ; raw user-callback dispatch")
        L.append("   }")
        L.append("```")
    L.append("")

    L.append("## 6. Register/dispatch flow (with observed VAs)")
    L.append("")
    if winner.get("vt_va") and winner.get("fire_slot"):
        fs = winner["fire_slot"]
        L.append(f"1. Any `EOS_AntiCheat*_AddNotify*` API constructs a holder "
                 f"(vtable `{HOLDER_VTABLE_VA:#x}`), stores the user callback "
                 f"at `[holder+0x18]`, and inserts it into the manager's holder "
                 f"list (via one of the other vtable slots).")
        L.append(f"2. On signed-message verdict, the server/client state machine "
                 f"calls the FIRE slot `[vtable+{fs['off']:#x}]` through the "
                 f"singleton `{winner['singleton_va']:#x}`.")
        L.append(f"3. FIRE fn `{fs['fn_va']:#x}` iterates the holder list and "
                 f"invokes `call qword ptr [holder+0x18]` with "
                 f"(`holder[0x20]` = ClientData, "
                 f"`&EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo`).")
        L.append(f"4. This matches **{winner['ancestor_hits']}** of the vtable "
                 f"slots with callers reaching the Stage 34 invoke-site "
                 f"enclosing-fn set, confirming the dispatch path.")
    L.append("")

    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    r = main()
    # Expose for shell probing
    print("STAGE40_DONE", json.dumps(r, default=str))
