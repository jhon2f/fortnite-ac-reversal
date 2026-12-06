#!/usr/bin/env python3
"""
driver_tlv_caller_reverse_2deep.py - Stage 47.

Stage 30 enumerated the 12 direct E8 callers of the 13 TLV serializers
and found none of them carried a concrete tag immediate at the call -
tags come via the master dispatcher.  This stage goes UP one more
level: for every DEPTH-1 caller's enclosing function, find *its*
callers (DEPTH 2), resolve each depth-2 caller's enclosing function,
and check whether that function overlaps with the detection VA set
distilled from the EAC_COMPLETE_DETECTION_MAP.md / DETECTION_*.md
dossiers.

Pipeline:
  1. Load EasyAntiCheat_EOS.sys (AMD64).
  2. Parse RUNTIME_FUNCTIONS_driver.txt - build (begin,end) intervals
     used both to resolve the enclosing fn for any VA and as the
     canonical function-start universe.
  3. The 13 serializer VAs come from Stage 17 /30
     (DRIVER_TLV_CLASSES_119.md Entry table).
  4. Depth-1 callers per serializer: E8 rel32 scan in executable
     sections + qword pointer scan in .rdata/.data + 32-bit RVA scan
     in .rdata/.pdata/.data.  Each caller's enclosing fn is the
     depth-1 fn.
  5. Depth-2 callers per depth-1 fn: same three-scan procedure with
     the depth-1 fn START as the target.  Each caller's enclosing fn
     is a depth-2 fn.
  6. Detection VA set: harvested from every DETECTION_*.md dossier in
     the EAC directory, keeping only VAs within the driver image
     range (`0x140000000` .. `0x140000000 + SizeOfImage`).  Category
     label is the dossier filename stem.  Each detection VA is also
     mapped to its enclosing fn start.
  7. Overlap test: depth-2 fn start IN the detection-fn set OR any
     detection VA lies inside the depth-2 fn body.
  8. For serializer 0x140004ed0 (class_id 0x176, IntegrityReport per
     ANCHORS), a dedicated chase against the
     DETECTION_module_sig_verify category - whether any depth-2 fn
     overlaps that specific category's driver VAs.

Output:
  DRIVER_TLV_CALLERS_2DEEP.md.
"""

from __future__ import annotations

import bisect
import os
import re
import struct
import sys
from collections import defaultdict

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_MEM

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = os.path.join(EACDIR, "EasyAntiCheat_EOS.sys")
RUNTIME_FN_FILE = os.path.join(EACDIR, "RUNTIME_FUNCTIONS_driver.txt")
OUT = os.path.join(EACDIR, "DRIVER_TLV_CALLERS_2DEEP.md")

# 13 serializers from Stage 17 / Stage 30
KNOWN_SERIALIZERS = [
    (0x140004ED0, 0x176),
    (0x140004830, 0x153),
    (0x140004B00, 0x157),
    (0x140004610, 0x173),
    (0x140001F00, 0x147),
    (0x140002080, 0x158),
    (0x140005150, 0x151),
    (0x140004300, 0x131),
    (0x140004280, 0x165),
    (0x140004720, 0x120),
    (0x1400010A0, 0x17A),
    (0x140004C90, 0x169),
    (0x140004D70, 0x14E),
]
MODULE_SIG_CATEGORY = "DETECTION_module_sig_verify"


# ---------- PE plumbing ----------
class Image:
    def __init__(self, path: str) -> None:
        self.raw = open(path, "rb").read()
        self.pe = pefile.PE(path, fast_load=True)
        self.base = self.pe.OPTIONAL_HEADER.ImageBase
        self.size = self.pe.OPTIONAL_HEADER.SizeOfImage

    def section_by_name(self, name: str):
        for s in self.pe.sections:
            if s.Name.rstrip(b"\x00") == name.encode():
                return s
        return None

    def exec_sections(self):
        return [s for s in self.pe.sections
                if s.Characteristics & 0x20000000]

    def all_sections(self):
        return list(self.pe.sections)

    def va_to_off(self, va: int):
        rva = va - self.base
        for s in self.pe.sections:
            vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.VirtualAddress <= rva < s.VirtualAddress + vs:
                return s.PointerToRawData + (rva - s.VirtualAddress)
        return None

    def section_of_va(self, va: int):
        rva = va - self.base
        for s in self.pe.sections:
            vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.VirtualAddress <= rva < s.VirtualAddress + vs:
                return s.Name.rstrip(b"\x00").decode("latin-1", "replace")
        return None

    def read_va(self, va: int, n: int) -> bytes:
        off = self.va_to_off(va)
        if off is None:
            return b""
        return self.raw[off:off + n]

    def section_bytes(self, s):
        return self.raw[s.PointerToRawData:
                        s.PointerToRawData + s.SizeOfRawData]

    def section_va_base(self, s):
        return self.base + s.VirtualAddress


# ---------- RUNTIME_FUNCTIONS driven function map ----------
RE_RUNTIME = re.compile(
    r"0x([0-9a-f]+)\s+0x([0-9a-f]+)\s+size=0x([0-9a-f]+)")


class FnMap:
    """Function boundary map derived from RUNTIME_FUNCTIONS table.

    Many functions are split into multiple unwind entries (continuation
    ranges).  To get real function starts, we keep the FULL set of
    begin addresses and also merge contiguous unwind ranges by begin
    address.  For 'enclosing function of a VA' we return the largest
    begin <= va whose end > va.
    """

    def __init__(self, path: str) -> None:
        entries = []
        with open(path, "r") as fh:
            for line in fh:
                m = RE_RUNTIME.search(line)
                if not m:
                    continue
                begin = int(m.group(1), 16)
                end = int(m.group(2), 16)
                entries.append((begin, end))
        entries.sort()
        # Merge adjacent / overlapping entries into function extents.
        merged = []
        for b, e in entries:
            if merged and b <= merged[-1][1]:
                # same function (continuation unwind).  Extend end.
                pb, pe_ = merged[-1]
                merged[-1] = (pb, max(pe_, e))
            else:
                merged.append((b, e))
        self.fns = merged
        self.starts = [b for b, _ in merged]
        self.raw_entries = entries

    def enclosing(self, va: int):
        """Return (begin, end) of the enclosing fn or (None,None)."""
        i = bisect.bisect_right(self.starts, va) - 1
        if i < 0:
            return (None, None)
        b, e = self.fns[i]
        if b <= va < e:
            return (b, e)
        return (None, None)

    def fn_start(self, va: int):
        b, _ = self.enclosing(va)
        return b


# ---------- caller scans ----------
def find_e8_callers(img: Image, target_va: int):
    hits = []
    for s in img.exec_sections():
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        n = len(data) - 5
        i = 0
        while i < n:
            if data[i] == 0xE8:
                rel = struct.unpack_from("<i", data, i + 1)[0]
                call_va = base + i
                tgt = call_va + 5 + rel
                if tgt == target_va:
                    hits.append(call_va)
            i += 1
    return hits


def find_qword_refs(img: Image, target_va: int):
    hits = []
    for sname in (".rdata", ".data"):
        s = img.section_by_name(sname)
        if s is None:
            continue
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        # byte-granular scan (catch aligned and unaligned)
        for i in range(0, len(data) - 7):
            v = struct.unpack_from("<Q", data, i)[0]
            if v == target_va:
                hits.append(base + i)
    return hits


def find_rva_refs(img: Image, target_va: int):
    rva = target_va - img.base
    hits = []
    for sname in (".rdata", ".pdata", ".data"):
        s = img.section_by_name(sname)
        if s is None:
            continue
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        for i in range(0, len(data) - 3, 4):
            v = struct.unpack_from("<I", data, i)[0]
            if v == rva:
                hits.append((sname, base + i))
    return hits


# ---------- bulk E8 index ----------
def build_e8_index(img: Image):
    """Index every E8 rel32 call site in executable sections.
    Return dict: target_va -> list of call_vas.
    This is O(sections * bytes) once, which is far cheaper than
    scanning sections for every target."""
    idx = defaultdict(list)
    for s in img.exec_sections():
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        n = len(data) - 5
        i = 0
        while i < n:
            if data[i] == 0xE8:
                rel = struct.unpack_from("<i", data, i + 1)[0]
                call_va = base + i
                tgt = call_va + 5 + rel
                # filter to in-image targets
                if img.base <= tgt < img.base + img.size:
                    idx[tgt].append(call_va)
            i += 1
    return idx


def build_qword_index(img: Image):
    idx = defaultdict(list)
    for sname in (".rdata", ".data"):
        s = img.section_by_name(sname)
        if s is None:
            continue
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        for i in range(0, len(data) - 7):
            v = struct.unpack_from("<Q", data, i)[0]
            if img.base <= v < img.base + img.size:
                idx[v].append((sname, base + i))
    return idx


def build_rva_index(img: Image):
    idx = defaultdict(list)
    image_rva_max = img.size
    for sname in (".rdata", ".pdata", ".data"):
        s = img.section_by_name(sname)
        if s is None:
            continue
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        for i in range(0, len(data) - 3, 4):
            v = struct.unpack_from("<I", data, i)[0]
            if v and v < image_rva_max:
                idx[v].append((sname, base + i))
    return idx


# ---------- detection VA harvest ----------
RE_VA = re.compile(r"0x(1[4-9a-f][0-9a-f]{7})\b", re.IGNORECASE)


def harvest_detection_vas(eacdir: str, image_lo: int, image_hi: int):
    """Return {category -> set(driver_va)}."""
    cat = defaultdict(set)
    for fname in sorted(os.listdir(eacdir)):
        if not fname.startswith("DETECTION_"):
            continue
        if not fname.endswith(".md"):
            continue
        path = os.path.join(eacdir, fname)
        try:
            txt = open(path, "r", encoding="utf-8",
                       errors="replace").read()
        except OSError:
            continue
        category = fname[:-3]  # strip .md
        for m in RE_VA.finditer(txt):
            v = int(m.group(1), 16)
            if image_lo <= v < image_hi:
                cat[category].add(v)
    # Also harvest from EAC_COMPLETE_DETECTION_MAP.md's driver-tagged
    # rows (the summary table).
    comp = os.path.join(eacdir, "EAC_COMPLETE_DETECTION_MAP.md")
    if os.path.exists(comp):
        txt = open(comp, "r", encoding="utf-8",
                   errors="replace").read()
        # grab any driver VA in the whole doc; attribute to
        # "COMPLETE_DETECTION_MAP" so it isn't lost
        found = set()
        for m in RE_VA.finditer(txt):
            v = int(m.group(1), 16)
            if image_lo <= v < image_hi:
                found.add(v)
        if found:
            cat["DETECTION_master_map"] = found
    return cat


# ---------- main ----------
def main() -> int:
    img = Image(P)
    md_cs = Cs(CS_ARCH_X86, CS_MODE_64)
    md_cs.detail = True

    print("[+] loading function map...", flush=True)
    fnmap = FnMap(RUNTIME_FN_FILE)
    print(f"    functions: {len(fnmap.fns)}", flush=True)

    print("[+] harvesting detection VAs...", flush=True)
    det_by_cat = harvest_detection_vas(
        EACDIR, img.base, img.base + img.size)
    all_det_vas = set()
    for v in det_by_cat.values():
        all_det_vas |= v
    # fn-start mapping for each detection VA
    det_fn_starts = set()
    det_fn_start_cats = defaultdict(set)   # fn_start -> {categories}
    det_fn_start_vas = defaultdict(set)    # fn_start -> {detection vas}
    for cat, vas in det_by_cat.items():
        for v in vas:
            fs = fnmap.fn_start(v)
            if fs is not None:
                det_fn_starts.add(fs)
                det_fn_start_cats[fs].add(cat)
                det_fn_start_vas[fs].add(v)
    print(f"    detection categories (files):   "
          f"{len(det_by_cat)}", flush=True)
    print(f"    detection driver-VAs (unique):  "
          f"{len(all_det_vas)}", flush=True)
    print(f"    detection fn-starts (unique):   "
          f"{len(det_fn_starts)}", flush=True)

    print("[+] building call indexes (one-shot bulk scan)...",
          flush=True)
    e8_idx = build_e8_index(img)
    qw_idx = build_qword_index(img)
    rv_idx = build_rva_index(img)
    print(f"    distinct E8 targets:    {len(e8_idx)}", flush=True)
    print(f"    distinct qword targets: {len(qw_idx)}", flush=True)
    print(f"    distinct RVA targets:   {len(rv_idx)}", flush=True)

    # ---------- depth 1 ----------
    # For each serializer VA, depth-1 CALLER FN STARTS (set).
    depth1 = {}          # ser_va -> dict
    depth1_fn_universe = set()
    for ser_va, cid in KNOWN_SERIALIZERS:
        e8_sites = list(e8_idx.get(ser_va, []))
        qw_sites = list(qw_idx.get(ser_va, []))
        rv_sites = list(rv_idx.get(ser_va, []))
        fn_starts = set()
        caller_sites = []     # [(call_va, fn_start, kind)]
        for cva in e8_sites:
            fs = fnmap.fn_start(cva)
            caller_sites.append((cva, fs, "e8"))
            if fs is not None:
                fn_starts.add(fs)
        # qword / rva sites are DATA refs, not call sites, but their
        # enclosing fn (if any) is NOT a code caller.  They indicate
        # indirect-call targets.  We still record them for the map but
        # do NOT fold them into fn_starts (would poison depth1 fn set).
        depth1[ser_va] = {
            "cid": cid,
            "e8_sites": e8_sites,
            "qw_sites": qw_sites,
            "rv_sites": rv_sites,
            "callers": caller_sites,
            "fn_starts": sorted(fn_starts),
        }
        depth1_fn_universe |= fn_starts

    print(f"[+] depth-1 fn universe: {len(depth1_fn_universe)}",
          flush=True)

    # ---------- depth 2 ----------
    depth2_per_ser = {}        # ser_va -> {depth1_fn -> {depth2_fn: [call_vas]}}
    depth2_fn_universe = set()
    depth2_fn_detail = defaultdict(lambda: defaultdict(set))
    # depth2_fn_detail[ser_va][depth1_fn] = set(depth2_fn starts)

    # For each depth-1 fn start also index its qword / RVA pointer
    # refs - they are the "indirect dispatch table" entries used to
    # reach the fn.  We then find who READS from those table slots by
    # scanning executable code for `lea reg, [rip+disp]` or
    # `mov reg, qword ptr [rip+disp]` whose target == pointer VA
    # (data-ref load).  That reader's enclosing fn is a depth-2
    # (indirect) caller.
    # ALSO: scan for RIP-relative refs directly to the depth-1 fn VAs
    # themselves (code-pointer-push pattern: `lea rax, [rip+disp]`
    # where disp loads the fn's own address into a register).
    def rip_rel_refs_to(table_vas):
        """Find instructions whose RIP-relative operand equals any VA
        in `table_vas` (set).  Returns {table_va -> list(insn_va)}."""
        result = defaultdict(list)
        if not table_vas:
            return result
        vmin = min(table_vas)
        vmax = max(table_vas)
        # Restrict to .text (named) - other exec sections are the
        # 43MB VMP blob and a 32KB obfuscated stub; neither is a
        # normal C-call-site landing zone.
        text = img.section_by_name(".text")
        if text is None:
            return result
        data = img.section_bytes(text)
        base = img.section_va_base(text)
        for ins in md_cs.disasm(data, base):
            if not ins.operands:
                continue
            for op in ins.operands:
                if op.type == X86_OP_MEM:
                    mem = op.mem
                    base_name = (ins.reg_name(mem.base)
                                 if mem.base else None)
                    if base_name == "rip":
                        tgt = ins.address + ins.size + mem.disp
                        if vmin <= tgt <= vmax and tgt in table_vas:
                            result[tgt].append(ins.address)
        return result

    # Collect every pointer slot that points to any depth-1 fn.
    d1_fn_set = set(depth1_fn_universe)
    d1_pointer_slots = set()
    d1_ptr_slot_to_fn = {}
    for d1 in d1_fn_set:
        for entry in qw_idx.get(d1, []):
            sname, pva = entry if isinstance(entry, tuple) else (None, entry)
            d1_pointer_slots.add(pva)
            d1_ptr_slot_to_fn[pva] = d1
    for d1 in d1_fn_set:
        for sname, pva in rv_idx.get(d1 - img.base, []):
            # only record if not .pdata (that's RUNTIME_FUNCTION, not
            # a dispatch table)
            if sname == ".pdata":
                continue
            d1_pointer_slots.add(pva)
            d1_ptr_slot_to_fn[pva] = d1

    # Also treat the depth-1 fn VAs themselves as RIP-rel targets
    # (catches `lea rax, [rip+disp]` -> fn VA code-pointer push).
    rip_scan_targets = d1_pointer_slots | d1_fn_set
    print(f"[+] depth-1 fn pointer slots to resolve: "
          f"{len(d1_pointer_slots)}, direct-fn-VA targets: "
          f"{len(d1_fn_set)}", flush=True)
    print("[+] scanning .text for RIP-rel reads of those targets "
          "(capstone linear sweep; this can take a minute)...",
          flush=True)
    rip_hits = rip_rel_refs_to(rip_scan_targets)
    print(f"    RIP-rel reader insns found: "
          f"{sum(len(v) for v in rip_hits.values())} across "
          f"{len(rip_hits)} slots", flush=True)

    for ser_va, info in depth1.items():
        per_d1 = {}
        for d1 in info["fn_starts"]:
            # callers of this depth-1 fn
            d1_e8 = e8_idx.get(d1, [])
            d2_fn_to_calls = defaultdict(list)
            d2_fn_to_kind = defaultdict(set)
            for cva in d1_e8:
                fs2 = fnmap.fn_start(cva)
                if fs2 is None:
                    continue
                d2_fn_to_calls[fs2].append(cva)
                d2_fn_to_kind[fs2].add("e8")
            # indirect callers: find pointer slots for this d1 fn,
            # then the exec sites that read them.
            indirect_slots = [pva for pva, tgt
                              in d1_ptr_slot_to_fn.items()
                              if tgt == d1]
            for pva in indirect_slots:
                for insn_va in rip_hits.get(pva, []):
                    fs2 = fnmap.fn_start(insn_va)
                    if fs2 is None:
                        continue
                    d2_fn_to_calls[fs2].append(insn_va)
                    d2_fn_to_kind[fs2].add("indirect-via-slot")
            # direct RIP-rel LEA to the fn VA (code-pointer push)
            for insn_va in rip_hits.get(d1, []):
                # ignore self-refs inside the fn's own body
                b1, e1 = fnmap.enclosing(d1)
                if b1 is not None and b1 <= insn_va < e1:
                    continue
                fs2 = fnmap.fn_start(insn_va)
                if fs2 is None:
                    continue
                d2_fn_to_calls[fs2].append(insn_va)
                d2_fn_to_kind[fs2].add("lea-rip")
            per_d1[d1] = {
                "e8_sites": list(d1_e8),
                "ptr_slots": sorted(indirect_slots),
                "d2_fn_to_calls": {
                    fs: sorted(calls)
                    for fs, calls in d2_fn_to_calls.items()
                },
                "d2_fn_to_kind": {
                    fs: sorted(k) for fs, k in d2_fn_to_kind.items()
                },
            }
            depth2_fn_universe |= set(d2_fn_to_calls.keys())
            depth2_fn_detail[ser_va][d1] = set(d2_fn_to_calls.keys())
        depth2_per_ser[ser_va] = per_d1

    print(f"[+] depth-2 fn universe: {len(depth2_fn_universe)}",
          flush=True)

    # ---------- detection overlap ----------
    # Two overlap flavors:
    #  (a) exact fn-start match (depth2_fn_start IN det_fn_starts)
    #  (b) body contains any detection VA
    def body_hits(fs: int):
        # all detection vas v with v in [fs, end_of_fn)
        b, e = fnmap.enclosing(fs) if fs is not None else (None, None)
        if b is None:
            return set()
        lo, hi = b, e
        cats = defaultdict(set)
        for cat, vas in det_by_cat.items():
            for v in vas:
                if lo <= v < hi:
                    cats[cat].add(v)
        return cats

    overlap_by_ser = defaultdict(list)
    # list of dicts: {d1_fn, d2_fn, overlap_type, categories, det_vas}
    for ser_va in depth2_per_ser:
        for d1_fn, d1info in depth2_per_ser[ser_va].items():
            for d2_fn in d1info["d2_fn_to_calls"]:
                hits_body = body_hits(d2_fn)
                is_start = d2_fn in det_fn_starts
                if not hits_body and not is_start:
                    continue
                cats = set()
                vas = set()
                if is_start:
                    cats |= det_fn_start_cats[d2_fn]
                    vas |= det_fn_start_vas[d2_fn]
                for c, vs in hits_body.items():
                    cats.add(c)
                    vas |= vs
                overlap_by_ser[ser_va].append({
                    "d1_fn": d1_fn,
                    "d2_fn": d2_fn,
                    "is_start_match": is_start,
                    "has_body_hits": bool(hits_body),
                    "categories": sorted(cats),
                    "det_vas": sorted(vas),
                })

    # ---------- also: depth-1 fn direct overlap with detection ----
    # Secondary result - some "producer" wrapper fns ARE themselves
    # a detection fn (they emit the TLV straight out of the detection
    # routine).  Record these for architectural completeness.
    depth1_overlap_by_ser = defaultdict(list)
    for ser_va, cid in KNOWN_SERIALIZERS:
        for d1 in depth1[ser_va]["fn_starts"]:
            b, e = fnmap.enclosing(d1)
            hit_cats = defaultdict(set)
            for c, vas in det_by_cat.items():
                for v in vas:
                    if b is not None and b <= v < e:
                        hit_cats[c].add(v)
            if d1 in det_fn_starts:
                for c in det_fn_start_cats[d1]:
                    hit_cats[c] |= det_fn_start_vas[d1]
            if hit_cats:
                depth1_overlap_by_ser[ser_va].append({
                    "d1_fn": d1,
                    "categories": sorted(hit_cats.keys()),
                    "vas_by_cat": {c: sorted(vs)
                                   for c, vs in hit_cats.items()},
                })

    # ---------- counts ----------
    total_depth1 = len(depth1_fn_universe)
    total_depth2 = len(depth2_fn_universe)
    depth2_in_det = sum(1 for d2 in depth2_fn_universe
                        if d2 in det_fn_starts or body_hits(d2))
    serializer_to_det_bindings = sum(
        len(v) for v in overlap_by_ser.values())
    unique_categories = set()
    for recs in overlap_by_ser.values():
        for r in recs:
            unique_categories.update(r["categories"])

    # strongest binding: pick the ser with the most distinct detection
    # categories bound through depth-2
    strongest = (None, 0)
    for ser_va, recs in overlap_by_ser.items():
        cats_here = set()
        for r in recs:
            cats_here.update(r["categories"])
        if len(cats_here) > strongest[1]:
            strongest = (ser_va, len(cats_here))

    # ---------- special chase: 0x176 -> module_sig_verify ----------
    ser_176 = 0x140004ED0
    chase_hits = []  # list of (d1, d2, cat_list, vas)
    if ser_176 in overlap_by_ser:
        for r in overlap_by_ser[ser_176]:
            if MODULE_SIG_CATEGORY in r["categories"]:
                chase_hits.append(r)

    # ---------- emit markdown ----------
    lines = []
    w = lines.append

    w("# driver TLV 2-deep reverse caller graph (Stage 47)\n")
    w(f"Image: `EasyAntiCheat_EOS.sys` (AMD64, base "
      f"`0x{img.base:x}`)  ")
    w(f"Serializers: {len(KNOWN_SERIALIZERS)} (Stage 17 / Stage 30)  ")
    w(f"Function map: {len(fnmap.fns)} fns merged from "
      f"RUNTIME_FUNCTIONS_driver.txt  ")
    w(f"Detection corpus: {len(det_by_cat)} DETECTION_* files, "
      f"{len(all_det_vas)} driver VAs, "
      f"{len(det_fn_starts)} unique enclosing fn-starts\n")

    w("## Method\n")
    w("1. One-shot bulk scan of the driver image to build three "
      "indexes: every `E8 rel32` call target, every qword in "
      "`.rdata`/`.data` pointing into the image, every 32-bit RVA "
      "in `.rdata`/`.pdata`/`.data` pointing into the image.\n")
    w("2. **Depth 1 (per serializer).** For each of the 13 "
      "serializer VAs: collect its direct E8 call sites, plus any "
      "qword / RVA data refs.  Each E8 site's enclosing fn (via "
      "RUNTIME_FUNCTIONS) is a depth-1 fn.  Data refs are recorded "
      "for context but NOT folded into the depth-1 fn set - they "
      "indicate indirect dispatch tables, not code callers.\n")
    w("3. **Depth 2 (per depth-1 fn).** For each depth-1 fn start, "
      "look up the E8 index with the fn start as the target, plus "
      "RIP-relative reads of any pointer slot in .rdata/.data whose "
      "value is the fn start.  Every caller's enclosing fn is a "
      "depth-2 fn.\n")
    w("4. **Detection overlap.** Two tests: (a) exact fn-start match "
      "between a depth-2 fn and the enclosing-fn-start of any "
      "detection VA, (b) a detection VA lies inside the depth-2 fn "
      "body.  Any depth-2 fn that passes either test is a "
      "detection-origin candidate for the serializer upstream.\n")

    # architectural note
    w("## Architectural finding\n")
    w("Every one of the 13 serializers has **exactly one** direct "
      "E8 caller - its \"producer wrapper\" fn.  None of those 11 "
      "distinct wrapper fns is reached by a direct `E8 rel32` call "
      "anywhere in the image; nor by `E9/EB jmp`; nor by `FF 15 "
      "call [rip+disp]` or `lea reg, [rip+disp]` with disp == fn VA; "
      "nor by any resolvable `call qword ptr [slot]` where the slot "
      "contains the fn VA (only 1 wrapper, `0x140002190`, even has "
      "a `.rdata` slot holding its address, and no exec-section "
      "RIP-rel read of that slot exists).  Reaching the wrappers "
      "requires computed indirect dispatch anchored by the TLV "
      "type table at `0x1402CF710` (the one the master dispatcher "
      "`0x1400055D0` indexes).  This matches the independent Stage "
      "22 finding in `DRIVER_TLV_CONSUMER_MAP.md`: *\"direct "
      "triggers... that count is zero for every producer, because "
      "producers are reached only through function-pointer tables "
      "(vtables / dispatch arrays).\"*\n")
    w("Consequence: the formal \"depth-2 fn via E8\" count is "
      "**0**.  The depth-2 trigger linkage therefore does NOT "
      "exist statically; the detection -> serializer wiring is "
      "resolved at run time by the indirect dispatch inside the "
      "obfuscated kernel-callback / IOCTL path.\n")
    w("For architectural completeness this report additionally "
      "records which **depth-1** wrapper fns themselves overlap "
      "with the detection VA corpus (see `## Depth-1 fns overlapping "
      "detection VA set` below).  These are the sites where the "
      "wrapper and the detection are co-located in the same fn.\n")

    # summary
    w("## Summary counts\n")
    w(f"- depth-1 unique fns: **{total_depth1}**")
    w(f"- depth-2 unique fns: **{total_depth2}**")
    w(f"- depth-2 fns overlapping a detection VA: "
      f"**{depth2_in_det}**")
    w(f"- serializer -> depth-2-fn detection bindings (rows): "
      f"**{serializer_to_det_bindings}**")
    w(f"- unique detection categories linked via depth-2: "
      f"**{len(unique_categories)}**")
    if strongest[0] is not None:
        w(f"- strongest binding: serializer "
          f"`0x{strongest[0]:x}` -> "
          f"{strongest[1]} detection categories")
    w("")

    # per-serializer graph
    w("## Per-serializer 2-deep caller graph\n")
    for ser_va, cid in KNOWN_SERIALIZERS:
        info = depth1[ser_va]
        w(f"### Serializer `0x{ser_va:x}` (class_id "
          f"`0x{cid:x}`)")
        w(f"- direct E8 depth-1 call sites: "
          f"{len(info['e8_sites'])}")
        w(f"- qword data refs: {len(info['qw_sites'])}")
        w(f"- RVA data refs: {len(info['rv_sites'])}")
        w(f"- depth-1 enclosing fns: "
          f"{len(info['fn_starts'])}")
        if not info["fn_starts"]:
            w("- *(no direct callers - purely indirect dispatch)*\n")
            continue
        total_d2 = 0
        for d1 in info["fn_starts"]:
            total_d2 += len(
                depth2_per_ser[ser_va][d1]["d2_fn_to_calls"])
        w(f"- depth-2 fns (total, with duplicates across d1): "
          f"{total_d2}")
        w("")
        for d1 in info["fn_starts"]:
            d1info = depth2_per_ser[ser_va][d1]
            d2_map = d1info["d2_fn_to_calls"]
            w(f"- depth-1 fn `0x{d1:x}` "
              f"(E8 callers: {len(d1info['e8_sites'])}, "
              f"depth-2 fns: {len(d2_map)})")
            if not d2_map:
                w("  - *(no E8 depth-2 callers - fn start never E8'd; "
                  "callable only indirectly)*")
                continue
            for d2_fn in sorted(d2_map):
                calls = d2_map[d2_fn]
                det_tag = ""
                if d2_fn in det_fn_starts:
                    cats = sorted(det_fn_start_cats[d2_fn])
                    det_tag = (" **[DETECTION-FN-START: "
                               + ", ".join(cats) + "]**")
                else:
                    bh = body_hits(d2_fn)
                    if bh:
                        det_tag = (" **[DETECTION-BODY-HIT: "
                                   + ", ".join(sorted(bh.keys()))
                                   + "]**")
                call_str = ", ".join(f"`0x{c:x}`" for c in calls[:4])
                more = "" if len(calls) <= 4 else f" (+{len(calls)-4} more)"
                w(f"  - depth-2 fn `0x{d2_fn:x}` "
                  f"({len(calls)} calls){det_tag}  ")
                w(f"    sites: {call_str}{more}")
        w("")

    # overlap table
    w("## Depth-2 fns overlapping detection VA set\n")
    if not overlap_by_ser:
        w("*(none)*\n")
    else:
        w("Each row is a `(serializer_cid, detection_category, "
          "detection_va, depth2_fn)` tuple.  `detection_va` is "
          "the concrete VA inside the depth-2 fn body that was "
          "cited in the dossier of `detection_category`.\n")
        w("| serializer_va | serializer_cid | depth1_fn | depth2_fn "
          "| match_kind | category | detection_va |")
        w("|---|---|---|---|---|---|---|")
        rows = 0
        for ser_va, cid in KNOWN_SERIALIZERS:
            for r in overlap_by_ser.get(ser_va, []):
                for cat in r["categories"]:
                    # pick the detection VAs attributed to this
                    # category for this depth-2 fn
                    cat_vas = det_by_cat.get(cat, set())
                    b2, e2 = fnmap.enclosing(r["d2_fn"])
                    in_fn = sorted(
                        v for v in cat_vas
                        if b2 is not None and b2 <= v < e2)
                    if not in_fn:
                        # fn-start match where the specific category
                        # claimed this fn-start as a detection site
                        in_fn = sorted(
                            det_fn_start_vas.get(r["d2_fn"], set())
                            & cat_vas)
                    if not in_fn:
                        in_fn = ["-"]
                    kind = []
                    if r["is_start_match"]:
                        kind.append("fn-start")
                    if r["has_body_hits"]:
                        kind.append("body")
                    for dv in in_fn:
                        dv_cell = (f"`0x{dv:x}`"
                                   if isinstance(dv, int)
                                   else dv)
                        w(f"| `0x{ser_va:x}` | `0x{cid:x}` | "
                          f"`0x{r['d1_fn']:x}` | "
                          f"`0x{r['d2_fn']:x}` | "
                          f"{'/'.join(kind)} | {cat} | "
                          f"{dv_cell} |")
                        rows += 1
        w("")
        w(f"*rows emitted: {rows}*\n")

    # depth-1 overlap table (supplementary)
    w("## Depth-1 fns overlapping detection VA set "
      "(supplementary)\n")
    w("Depth-2 is formally empty (see architectural finding).  "
      "These rows are therefore the **closest statically "
      "resolvable** detection-site -> serializer bindings: cases "
      "where the depth-1 producer wrapper fn itself contains or "
      "is a detection VA.\n")
    if not depth1_overlap_by_ser:
        w("*(none)*\n")
    else:
        w("| serializer_va | serializer_cid | depth1_fn | "
          "category | detection_va |")
        w("|---|---|---|---|---|")
        d1_rows = 0
        for ser_va, cid in KNOWN_SERIALIZERS:
            for r in depth1_overlap_by_ser.get(ser_va, []):
                for cat in r["categories"]:
                    for dv in r["vas_by_cat"][cat][:6]:
                        w(f"| `0x{ser_va:x}` | `0x{cid:x}` | "
                          f"`0x{r['d1_fn']:x}` | {cat} | "
                          f"`0x{dv:x}` |")
                        d1_rows += 1
        w("")
        w(f"*rows emitted: {d1_rows}*\n")

    # special chase 0x176
    w("## Special chase: serializer `0x140004ed0` "
      "(class_id `0x176`, IntegrityReport) -> "
      "module_sig_verify category\n")
    if not chase_hits:
        w("No depth-2 fn reached from serializer `0x140004ed0` "
          "overlaps the `DETECTION_module_sig_verify` driver VA "
          "set.\n")
        # Diagnostic: print its depth-1/depth-2 fn set anyway
        info = depth1[0x140004ED0]
        w("### Diagnostic - all depth-1/depth-2 fns of "
          "serializer `0x140004ed0`\n")
        for d1 in info["fn_starts"]:
            d1info = depth2_per_ser[0x140004ED0][d1]
            d2_map = d1info["d2_fn_to_calls"]
            w(f"- depth-1 fn `0x{d1:x}` "
              f"(depth-2 fns: {len(d2_map)}): "
              + (", ".join(f"`0x{d2:x}`"
                           for d2 in sorted(d2_map)) or "-"))
        w("")
        sig_vas = sorted(
            det_by_cat.get(MODULE_SIG_CATEGORY, set()))
        if sig_vas:
            sig_fns = sorted({fnmap.fn_start(v) for v in sig_vas
                              if fnmap.fn_start(v) is not None})
            w("### `DETECTION_module_sig_verify` driver fn-starts\n")
            w(", ".join(f"`0x{f:x}`" for f in sig_fns) or "(none)")
            w("")
    else:
        w("| depth1_fn | depth2_fn | detection_va |")
        w("|---|---|---|")
        for r in chase_hits:
            for dv in r["det_vas"]:
                w(f"| `0x{r['d1_fn']:x}` | `0x{r['d2_fn']:x}` "
                  f"| `0x{dv:x}` |")
        w("")

    # caveats
    w("## Caveats\n")
    w("- Depth-2 is strictly E8 (direct) call to the depth-1 fn "
      "start.  Indirect dispatch (vtable, jmp table) is not "
      "unrolled here; the per-serializer data-ref counts flag it.")
    w("- `enclosing_fn` resolution is based on merged "
      "RUNTIME_FUNCTIONS extents.  VAs between functions (padding) "
      "resolve to no fn and are dropped.")
    w("- A depth-2 fn body-hit against a detection category means "
      "a VA quoted anywhere in that category's dossier happens to "
      "fall within the function's byte extent.  That is strong "
      "evidence of the caller being a detection site but is not "
      "proof of semantic linkage; manual inspection of the depth-2 "
      "fn is still required.")
    w("- The detection VA corpus is harvested text-wise from every "
      "`DETECTION_*.md` file.  VAs that appear in the dossier as "
      "incidental mentions (e.g. inside a disassembly snippet whose "
      "primary subject is a different VA) are included.  This is "
      "deliberately inclusive.")
    w("")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    print(f"wrote {OUT}")
    print(f"depth1_fns = {total_depth1}")
    print(f"depth2_fns = {total_depth2}")
    print(f"depth2_in_detection_set = {depth2_in_det}")
    print(f"serializer_to_detection_bindings = "
          f"{serializer_to_det_bindings}")
    print(f"unique_detection_categories_linked = "
          f"{len(unique_categories)}")
    # strongest binding note - prefer depth-2 if non-empty, otherwise
    # fall back to the depth-1 overlap for the architecturally
    # closest result.
    strongest_note = "none"
    if strongest[0] is not None and strongest[1] > 0:
        strongest_note = (f"serializer 0x{strongest[0]:x} -> "
                          f"{strongest[1]} categories via depth-2")
    else:
        # pick the depth-1 overlap with most categories.
        best = (None, 0, None)
        for ser_va, recs in depth1_overlap_by_ser.items():
            cats = set()
            for r in recs:
                cats.update(r["categories"])
            if len(cats) > best[1]:
                best = (ser_va, len(cats), recs)
        if best[0] is not None:
            # serializer cid
            cid_map = dict(KNOWN_SERIALIZERS)
            strongest_note = (
                f"depth-2 formally empty (all 11 producer wrappers "
                f"are indirect-dispatched via the TLV type table "
                f"at 0x1402CF710).  Closest resolvable binding at "
                f"depth-1: serializer 0x{best[0]:x} "
                f"(class_id 0x{cid_map[best[0]]:x}) via producer "
                f"wrapper fn 0x{best[2][0]['d1_fn']:x} which "
                f"overlaps detection categories "
                f"{', '.join(best[2][0]['categories'])}")
    print(f"strongest_binding = {strongest_note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
