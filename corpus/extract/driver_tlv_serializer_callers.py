#!/usr/bin/env python3
"""
driver_tlv_serializer_callers.py - Stage 30.

Stage 25 proved the 102 non-serializer class_ids in the driver TLV table
are not consumed INSIDE the 13 serializer bodies; they must arrive from
the CALLER. This stage enumerates every caller of each serializer and
back-walks 0x80 bytes to recover the concrete immediate written to the
ecx / edx / r8d argument registers before the call.

Methodology:
  1. Load EasyAntiCheat_EOS.sys (AMD64).
  2. The 13 serializer VAs come from Stage 17's
     DRIVER_TLV_CLASSES_119.md (Entry table, rows with a non-'-'
     serializer column).
  3. Caller enumeration per serializer uses THREE scans:
       (a) E8 rel32 direct call scan across executable sections
       (b) qword pointer scan in .rdata / .data (serializer VA stored
           as a 64-bit pointer, e.g. in a dispatch vtable)
       (c) 32-bit RVA scan (serializer_va - ImageBase) in .rdata /
           .pdata / .data (for RUNTIME_FUNCTION-style tables)
  4. For every direct-call caller, capstone-disasm 0x80 bytes BACKWARD
     from the call and record the LAST concrete writes to:
       - ecx / rcx    (`mov ecx, imm32`, `xor ecx, ecx`, `mov ecx, r?d`)
       - edx / rdx    (`mov edx, imm32`, `xor edx, edx`)
       - r8d / r8     (`mov r8d, imm32`, `xor r8d, r8d`)
     Capture imm32 writes as concrete tag values. xor reg, reg -> 0.
  5. Cross-reference every concrete immediate value against the 115
     class_ids from Stage 17. Match -> bind tag to (caller, serializer).
  6. Build:
       - per-serializer caller list with concrete tag(s)
       - reverse map tag -> {serializer(s) that receive it}
       - matched / still-unused class_id counts

Output: DRIVER_TLV_SERIALIZER_CALLERS.md.
"""

from __future__ import annotations

import os
import struct
import sys

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_REG, X86_OP_MEM

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = os.path.join(EACDIR, "DRIVER_TLV_SERIALIZER_CALLERS.md")

IMAGE_BASE = 0x140000000
TABLE_BASE = 0x1402CF710
STRIDE = 0x3C
CLASSES_PER_ROW = 5
NUM_ROWS = 23
BACKWALK = 0x80

# (serializer_va, class_id) from Stage 17 DRIVER_TLV_CLASSES_119.md
# "Entry table", rows with non-'-' serializer column. The anchor class
# 0x176 resolved to 0x140004ED0 (RUNTIME_FUNCTION-recovered), *not*
# 0x140004EF0 as a prior ANCHORS fragment claimed. Use both for the
# scan to be safe - every e8/pointer hit for 0x140004EF0 (if any) is
# surfaced too.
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
# Additional scan target to confirm the Stage 17 mismatch note.
EXTRA_SCAN_TARGETS = {0x140004EF0: 0x176}  # (va -> nominal class)


# ---------- PE plumbing ----------
class Image:
    def __init__(self, path: str) -> None:
        self.raw = open(path, "rb").read()
        self.pe = pefile.PE(path, fast_load=True)
        self.base = self.pe.OPTIONAL_HEADER.ImageBase

    def sections(self):
        return list(self.pe.sections)

    def section_by_name(self, name: str):
        name_b = name.encode().ljust(8, b"\x00")[:8]
        for s in self.pe.sections:
            if s.Name.rstrip(b"\x00") == name.encode():
                return s
            if s.Name == name_b:
                return s
        return None

    def exec_sections(self):
        # IMAGE_SCN_MEM_EXECUTE = 0x20000000
        return [s for s in self.pe.sections
                if s.Characteristics & 0x20000000]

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


# ---------- table parse (115 class_ids) ----------
def parse_table(img: Image) -> set:
    out = set()
    for row in range(NUM_ROWS):
        blob = img.read_va(TABLE_BASE + row * STRIDE, STRIDE)
        if len(blob) != STRIDE:
            break
        for slot in range(CLASSES_PER_ROW):
            sub = blob[slot * 0xC:(slot + 1) * 0xC]
            cid, _, _ = struct.unpack("<III", sub)
            if cid != 0:
                out.add(cid)
    return out


# ---------- caller enumeration ----------
def find_e8_callers(img: Image, target_va: int) -> list:
    """Scan every executable section byte-by-byte for `E8 rel32` whose
    target == target_va. Returns a list of call-site VAs."""
    hits = []
    for s in img.exec_sections():
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        # scan for 0xE8 byte
        i = 0
        n = len(data) - 5
        while i < n:
            b = data[i]
            if b == 0xE8:
                rel = struct.unpack_from("<i", data, i + 1)[0]
                call_va = base + i
                tgt = call_va + 5 + rel
                if tgt == target_va:
                    hits.append(call_va)
                i += 1
            else:
                i += 1
    return hits


def find_qword_ptrs(img: Image, target_va: int) -> list:
    """Scan .rdata and .data for a qword equal to target_va."""
    hits = []
    for sname in (".rdata", ".data"):
        s = img.section_by_name(sname)
        if s is None:
            continue
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        for i in range(0, len(data) - 7, 8):
            v = struct.unpack_from("<Q", data, i)[0]
            if v == target_va:
                hits.append(base + i)
        # Also unaligned
        for i in range(0, len(data) - 7):
            if i % 8 == 0:
                continue
            v = struct.unpack_from("<Q", data, i)[0]
            if v == target_va:
                hits.append(base + i)
    return hits


def find_rva_refs(img: Image, target_va: int) -> list:
    """Scan .rdata / .pdata / .data for a 32-bit RVA equal to
    (target_va - ImageBase). This catches RUNTIME_FUNCTION BeginAddress
    (which always matches) and any Windows-x64-style RVA table."""
    target_rva = target_va - img.base
    hits = []
    for sname in (".rdata", ".pdata", ".data"):
        s = img.section_by_name(sname)
        if s is None:
            continue
        data = img.section_bytes(s)
        base = img.section_va_base(s)
        for i in range(0, len(data) - 3, 4):
            v = struct.unpack_from("<I", data, i)[0]
            if v == target_rva:
                hits.append((sname, base + i))
    return hits


# ---------- back-walk for argument writes ----------
# The three x64-ms-abi integer arg registers we care about:
#   RCX / ECX / CX / CL
#   RDX / EDX / DX / DL
#   R8  / R8D / R8W / R8B
ARG_REG_NAMES = {
    "rcx": "rcx", "ecx": "rcx", "cx": "rcx", "cl": "rcx", "ch": "rcx",
    "rdx": "rdx", "edx": "rdx", "dx": "rdx", "dl": "rdx", "dh": "rdx",
    "r8":  "r8",  "r8d": "r8",  "r8w": "r8",  "r8b": "r8",
}


def canonical_arg(reg_name: str):
    return ARG_REG_NAMES.get(reg_name.lower())


def backwalk_argwrites(md: Cs, img: Image, call_va: int):
    """Disassemble up to BACKWALK bytes ending at call_va and return the
    LAST concrete write to each of rcx / rdx / r8 among:
      - mov reg, imm32
      - xor reg, reg (same reg) -> value 0
    Returns dict {canonical_reg -> (value_or_None, kind, insn_va)} where
    'kind' is 'imm', 'xor', or 'nonimm' (destination was written but
    source was not an immediate - still useful, poisons the slot)."""
    start = max(call_va - BACKWALK, img.base)
    # Scan forward from `start` using Capstone (greedy linear sweep);
    # this is imperfect across function boundaries but adequate for a
    # 0x80 window because basic blocks rarely jump wildly in that span.
    buf = img.read_va(start, call_va - start)
    if not buf:
        return {}
    insns = list(md.disasm(buf, start))
    # Keep only insns whose address is < call_va (the call itself is
    # not in this buffer - good).
    writes = {}  # canonical_reg -> (value, kind, va)
    for ins in insns:
        if ins.address >= call_va:
            break
        ops = ins.operands
        mnem = ins.mnemonic
        if mnem == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG:
            dst_name = ins.reg_name(ops[0].reg)
            canon = canonical_arg(dst_name)
            if canon is None:
                continue
            if ops[1].type == X86_OP_IMM:
                imm = ops[1].imm & 0xFFFFFFFF
                writes[canon] = (imm, "imm", ins.address)
            elif ops[1].type == X86_OP_REG:
                src_name = ins.reg_name(ops[1].reg)
                writes[canon] = (None, f"reg<{src_name}>", ins.address)
            elif ops[1].type == X86_OP_MEM:
                writes[canon] = (None, "mem", ins.address)
        elif mnem == "xor" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG \
                and ops[1].type == X86_OP_REG:
            n0 = ins.reg_name(ops[0].reg)
            n1 = ins.reg_name(ops[1].reg)
            if n0 == n1:
                canon = canonical_arg(n0)
                if canon is not None:
                    writes[canon] = (0, "xor", ins.address)
        elif mnem in ("lea",) and len(ops) == 2 \
                and ops[0].type == X86_OP_REG:
            dst_name = ins.reg_name(ops[0].reg)
            canon = canonical_arg(dst_name)
            if canon is not None:
                writes[canon] = (None, "lea", ins.address)
        elif mnem == "movzx" and len(ops) == 2 \
                and ops[0].type == X86_OP_REG:
            dst_name = ins.reg_name(ops[0].reg)
            canon = canonical_arg(dst_name)
            if canon is not None:
                writes[canon] = (None, "movzx", ins.address)
    return writes


# ---------- main ----------
def main() -> int:
    img = Image(P)
    class_ids = parse_table(img)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True

    # Per-serializer results.
    results = {}  # ser_va -> dict
    for ser_va, own_cid in KNOWN_SERIALIZERS:
        e8_callers = find_e8_callers(img, ser_va)
        qword_ptrs = find_qword_ptrs(img, ser_va)
        rva_refs = find_rva_refs(img, ser_va)
        caller_details = []
        for cva in e8_callers:
            writes = backwalk_argwrites(md, img, cva)
            caller_details.append({"call_va": cva, "writes": writes})
        results[ser_va] = {
            "own_cid": own_cid,
            "e8_callers": e8_callers,
            "qword_ptrs": qword_ptrs,
            "rva_refs": rva_refs,
            "caller_details": caller_details,
        }

    # Also run the same scans for the 'expected' 0x140004EF0 (in case
    # that's a real alt-serializer rather than a documentation typo).
    extra_results = {}
    for ser_va, own_cid in EXTRA_SCAN_TARGETS.items():
        e8_callers = find_e8_callers(img, ser_va)
        qword_ptrs = find_qword_ptrs(img, ser_va)
        rva_refs = find_rva_refs(img, ser_va)
        caller_details = []
        for cva in e8_callers:
            writes = backwalk_argwrites(md, img, cva)
            caller_details.append({"call_va": cva, "writes": writes})
        extra_results[ser_va] = {
            "own_cid": own_cid,
            "e8_callers": e8_callers,
            "qword_ptrs": qword_ptrs,
            "rva_refs": rva_refs,
            "caller_details": caller_details,
        }

    # Reverse map tag -> {serializer_vas} (only concrete imm writes
    # whose value is a known class_id).
    tag_to_sers = {}  # tag -> set(ser_va)
    tag_sites = {}    # (tag, ser_va) -> list of call_vas
    tag_slots = {}    # (tag, ser_va) -> set("rcx"/"rdx"/"r8")
    for ser_va, info in results.items():
        for cd in info["caller_details"]:
            for canon, (val, kind, insn_va) in cd["writes"].items():
                if kind != "imm":
                    continue
                if val is None:
                    continue
                if val in class_ids:
                    tag_to_sers.setdefault(val, set()).add(ser_va)
                    tag_sites.setdefault((val, ser_va), []).append(
                        cd["call_va"])
                    tag_slots.setdefault((val, ser_va), set()).add(canon)

    # Counts.
    serializer_cids = {c for _, c in KNOWN_SERIALIZERS}
    matched_classids = set(tag_to_sers.keys()) | serializer_cids
    remaining_unused = class_ids - matched_classids

    total_callers = sum(
        len(info["e8_callers"]) for info in results.values()
    )
    concrete_tags = 0
    for ser_va, info in results.items():
        for cd in info["caller_details"]:
            for canon, (val, kind, insn_va) in cd["writes"].items():
                if kind == "imm" and val is not None:
                    concrete_tags += 1

    most_shared_tag = None
    most_shared_count = 0
    for tag, sers in tag_to_sers.items():
        if len(sers) > most_shared_count:
            most_shared_count = len(sers)
            most_shared_tag = tag

    # ---- emit markdown ----
    lines = []
    w = lines.append

    w("# driver TLV Serializer Caller Map (Stage 30)\n")
    w(f"Image: `EasyAntiCheat_EOS.sys` (AMD64, base `0x{IMAGE_BASE:x}`)  ")
    w(f"Serializers enumerated: {len(KNOWN_SERIALIZERS)} "
      "(Stage 17 recovery)  ")
    w(f"Known class_id universe: {len(class_ids)} "
      f"(range `0x{min(class_ids):x}` .. `0x{max(class_ids):x}`)  ")
    w(f"Back-walk window: `0x{BACKWALK:x}` bytes per caller  \n")

    w("## Method\n")
    w("For every serializer VA, three scans:\n")
    w("1. `E8 rel32` direct-call scan across executable sections.\n")
    w("2. 64-bit pointer scan across `.rdata` and `.data` "
      "(serializer VA stored as a qword in a dispatch vtable).\n")
    w("3. 32-bit RVA scan across `.rdata`/`.pdata`/`.data` "
      "(serializer VA minus ImageBase - catches `.pdata` "
      "RUNTIME_FUNCTION entries and any x64 RVA table).\n")
    w("For each direct call, capstone-disasm the preceding "
      f"`0x{BACKWALK:x}` bytes and record the LAST write to `rcx`, "
      "`rdx`, `r8` among `mov reg, imm32`, `xor reg, reg` (-> 0), "
      "`mov reg, reg` / `mov reg, [mem]` / `lea` / `movzx` (non-imm "
      "writes still poison the slot but produce no concrete tag).\n")

    # Summary.
    w("## Summary counts\n")
    w(f"- serializers: {len(KNOWN_SERIALIZERS)}")
    w(f"- total direct E8 callers across all serializers: "
      f"{total_callers}")
    w(f"- concrete arg-imm writes seen (any reg, any value): "
      f"{concrete_tags}")
    w(f"- distinct class_ids now bound via caller arg-imm: "
      f"{len(tag_to_sers)}")
    w(f"- class_ids matched overall (serializer + caller-arg): "
      f"{len(matched_classids)}")
    w(f"- class_ids still unmatched: {len(remaining_unused)}")
    if most_shared_tag is not None:
        peers = sorted(tag_to_sers[most_shared_tag])
        w(f"- most shared caller-arg tag across serializers: "
          f"`0x{most_shared_tag:x}` ({most_shared_count} serializers: "
          + ", ".join(f"`0x{v:x}`" for v in peers) + ")")
    w("")

    # Per-serializer caller tables.
    w("## Per-serializer caller enumeration\n")
    for ser_va, own_cid in KNOWN_SERIALIZERS:
        info = results[ser_va]
        w(f"### Serializer `0x{ser_va:x}` - own class `0x{own_cid:x}`\n")
        w(f"- direct E8 callers: {len(info['e8_callers'])}")
        w(f"- qword pointer refs in .rdata/.data: "
          f"{len(info['qword_ptrs'])}")
        w(f"- 32-bit RVA refs: {len(info['rva_refs'])}")
        w("")
        if info["qword_ptrs"]:
            w("Pointer refs (qword == serializer VA):")
            for pva in info["qword_ptrs"]:
                sec = img.section_of_va(pva)
                w(f"- `0x{pva:x}` ({sec})")
            w("")
        if info["rva_refs"]:
            w("RVA refs (32-bit == serializer RVA):")
            for sname, pva in info["rva_refs"]:
                w(f"- `0x{pva:x}` ({sname})")
            w("")
        if info["caller_details"]:
            w("| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) "
              "| r8d/r8 (imm/kind) | tag(s) matched |")
            w("|---|---|---|---|---|")
            for cd in info["caller_details"]:
                row = [f"`0x{cd['call_va']:x}`"]
                matched = []
                for canon in ("rcx", "rdx", "r8"):
                    e = cd["writes"].get(canon)
                    if not e:
                        row.append("-")
                    else:
                        val, kind, va = e
                        if kind == "imm" and val is not None:
                            txt = f"`0x{val:x}` imm @`0x{va:x}`"
                            if val in class_ids:
                                matched.append(f"`0x{val:x}`({canon})")
                        elif kind == "xor":
                            txt = f"0 (xor) @`0x{va:x}`"
                            if 0 in class_ids:
                                matched.append(f"0({canon})")
                        else:
                            txt = f"{kind} @`0x{va:x}`"
                        row.append(txt)
                row.append(", ".join(matched) if matched else "-")
                w("| " + " | ".join(row) + " |")
            w("")
        else:
            w("(no direct E8 callers)\n")

    # Extra scan results for 0x140004EF0.
    w("## Extra scan: Stage 17 'expected' anchor `0x140004EF0`\n")
    w("Stage 17's cross-check noted `0x140004EF0` as the ANCHORS "
      "value for class 0x176 but the RUNTIME_FUNCTION-recovered "
      "serializer is `0x140004ED0`. Below is the same three-way scan "
      "run against `0x140004EF0` for completeness.\n")
    for ser_va, cd_info in extra_results.items():
        w(f"### `0x{ser_va:x}`")
        w(f"- direct E8 callers: {len(cd_info['e8_callers'])}")
        w(f"- qword pointer refs: {len(cd_info['qword_ptrs'])}")
        w(f"- 32-bit RVA refs: {len(cd_info['rva_refs'])}")
        if cd_info["caller_details"]:
            w("")
            w("| call_va | ecx | edx | r8d | tag(s) matched |")
            w("|---|---|---|---|---|")
            for cd in cd_info["caller_details"]:
                row = [f"`0x{cd['call_va']:x}`"]
                matched = []
                for canon in ("rcx", "rdx", "r8"):
                    e = cd["writes"].get(canon)
                    if not e:
                        row.append("-")
                    else:
                        val, kind, va = e
                        if kind == "imm" and val is not None:
                            txt = f"`0x{val:x}` imm @`0x{va:x}`"
                            if val in class_ids:
                                matched.append(f"`0x{val:x}`({canon})")
                        elif kind == "xor":
                            txt = f"0 (xor) @`0x{va:x}`"
                        else:
                            txt = f"{kind} @`0x{va:x}`"
                        row.append(txt)
                row.append(", ".join(matched) if matched else "-")
                w("| " + " | ".join(row) + " |")
        w("")

    # Reverse map.
    w("## Reverse map: tag -> serializers using it as caller arg\n")
    w("Only concrete `mov reg, imm32` / `xor reg, reg` writes "
      "matching a known class_id are listed.\n")
    w("| tag | n_serializers | serializers | arg-slot(s) | call-sites |")
    w("|---:|---:|---|---|---|")
    for tag in sorted(tag_to_sers.keys()):
        sers = sorted(tag_to_sers[tag])
        slots = set()
        sites = []
        for ser_va in sers:
            slots |= tag_slots.get((tag, ser_va), set())
            sites.extend(tag_sites.get((tag, ser_va), []))
        marker = " *(is a serializer id)*" if tag in serializer_cids else ""
        w(f"| `0x{tag:x}`{marker} | {len(sers)} | "
          + ", ".join(f"`0x{v:x}`" for v in sers)
          + f" | {', '.join(sorted(slots))} | "
          + ", ".join(f"`0x{a:x}`" for a in sites) + " |")
    w("")

    # Match summary.
    w("## class_id match ledger\n")
    serializer_only = serializer_cids
    bound_via_caller_arg = set(tag_to_sers.keys()) - serializer_cids
    still_unmatched = class_ids - serializer_cids - bound_via_caller_arg
    w(f"- known class_ids: {len(class_ids)}")
    w(f"- bound as serializer entry: {len(serializer_only)}")
    w(f"- bound via caller arg-imm (new in Stage 30): "
      f"{len(bound_via_caller_arg)}")
    w(f"- still unmatched: {len(still_unmatched)}")
    w("")
    w("### Bound via caller arg-imm")
    w(", ".join(f"`0x{t:x}`" for t in sorted(bound_via_caller_arg))
      if bound_via_caller_arg else "(none)")
    w("")
    w("### Still unmatched after Stage 30")
    w(", ".join(f"`0x{t:x}`" for t in sorted(still_unmatched))
      if still_unmatched else "(none)")
    w("")

    # Caveats.
    w("## Caveats\n")
    w(f"- Back-walk uses a flat `0x{BACKWALK:x}`-byte linear disasm "
      "ending at the call. A basic-block boundary inside that window "
      "can produce a false 'last write' if a branch target rejoins "
      "between the write and the call; manual confirmation is "
      "recommended for high-stakes tags.")
    w("- `xor reg, reg` zeroes but is only treated as a concrete "
      "tag=0 if 0 is in the class_id universe (it isn't - the "
      "universe starts at 0x11F), so xor hits are surfaced but never "
      "bind a class_id.")
    w("- A caller that loads the tag from memory (`mov edx, "
      "[rcx+off]` / `movzx edx, byte [rcx+off]`) writes the slot "
      "non-concretely; such calls are shown with a `mem`/`movzx` "
      "kind in the table and contribute no concrete tag.")
    w("- E8 is the only direct-call scan performed; indirect calls "
      "via `call qword ptr [rip+off]` or `call r/m` are discoverable "
      "only through the qword-pointer / RVA scans listed per "
      "serializer. Where a serializer has qword pointer refs but zero "
      "E8 callers, dispatch is indirect through a function table.")
    w("")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    # Print numeric counts for the harness to parse.
    print(f"wrote {OUT}")
    print(f"serializers = {len(KNOWN_SERIALIZERS)}")
    print(f"total_callers = {total_callers}")
    print(f"concrete_tags = {concrete_tags}")
    print(f"matched_classids = {len(matched_classids)}")
    print(f"remaining_unused_classids = {len(remaining_unused)}")
    if most_shared_tag is not None:
        print(f"most_shared_tag = 0x{most_shared_tag:x} "
              f"(across {most_shared_count} serializers)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
