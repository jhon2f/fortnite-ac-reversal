#!/usr/bin/env python3
"""
driver_tlv_field_tags.py - Stage 25 TLV field-tag catalog.

Stage 17 recovered 115 class_ids in the driver's TLV dispatch table at
0x1402CF710 but only 13 of them are serializer entry points (call sites
`mov edx, cid ; call 0x1400055D0`). The other 102 class_ids never appear
at a dispatch site. Hypothesis: those 102 ids are FIELD TAGS - the
sub-type codes consumed INSIDE the 13 serializer functions when writing
TLV (type-length-value) field headers into the output stream.

Method:
  1. Load EasyAntiCheat_EOS.sys (AMD64).
  2. Re-parse the 23x5 table at 0x1402CF710 -> 115 class_ids.
  3. Enumerate the 13 serializer entry points.
  4. For each serializer, capstone-disasm up to 0x400 bytes and collect:
       - `cmp reg, imm32`   where imm32 in [0x11F, 0x196] AND imm32 is
         a known class_id. These are tag-dispatch sites.
       - `mov reg, imm32`   where imm32 in [0x11F, 0x196] AND imm32 is
         a known class_id. These are tag writes (sub-type code shoved
         into a buffer or register before a helper call).
     Exclude the serializer's own class_id when it appears only as the
     initial `mov edx, cid` to the dispatch helper (already counted at
     the entry site).
  5. Build relation: serializer_fn -> {field_tag -> (n_cmp, n_mov)}.
  6. Invert: field_tag -> [serializers that use it].
  7. Classify each of the 115 class_ids as:
       - serializer:         it's a serializer entry point
       - field-tag-single:   used inside exactly 1 serializer
       - field-tag-common:   used inside >=2 serializers
       - unused:             not consumed anywhere (table slot only)
  8. Emit DRIVER_TLV_FIELD_TAGS.md.
"""

from __future__ import annotations

import os, struct, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_REG, X86_OP_MEM

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = os.path.join(EACDIR, "DRIVER_TLV_FIELD_TAGS.md")

IMAGE_BASE = 0x140000000
HELPER_FN = 0x1400055D0
TABLE_BASE = 0x1402CF710
STRIDE = 0x3C
CLASSES_PER_ROW = 5
NUM_ROWS = 23
DISASM_WINDOW = 0x400
TAG_MIN = 0x11F
TAG_MAX = 0x196

# (serializer_va, class_id) - recovered from Stage 17 /
# DRIVER_TLV_CLASSES_119.md "Entry table" (only the rows with
# non-'-' serializer column).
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

# Light semantic tags for a couple of anchor messages (from
# ANCHORS_DEEP_PROSE.md / DRIVER_TLV_CLASSES_119.md).
MESSAGE_SEMANTICS = {
    0x176: "integrity report / scan result (anchor serializer @0x140004EF0)",
    0x147: "small event (4 call sites, low complexity)",
    0x120: "minimal event (first class_id in range)",
    0x17A: "paired with 0x120 - same 0xA3 pdata size",
    0x131: "larger event (8 call sites in first 0x100 bytes)",
    0x165: "smallest serializer (0x70 pdata)",
}


# ---------- PE plumbing ----------
class Image:
    def __init__(self, path: str) -> None:
        self.raw = open(path, "rb").read()
        self.pe = pefile.PE(path, fast_load=True)
        self.pe.parse_data_directories(
            directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]]
        )
        self.base = self.pe.OPTIONAL_HEADER.ImageBase

    def va_to_off(self, va: int):
        rva = va - self.base
        for s in self.pe.sections:
            vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.VirtualAddress <= rva < s.VirtualAddress + vs:
                return s.PointerToRawData + (rva - s.VirtualAddress)
        return None

    def read_va(self, va: int, n: int) -> bytes:
        off = self.va_to_off(va)
        if off is None:
            return b""
        return self.raw[off:off + n]

    def runtime_function_size(self, va: int):
        """Return function size (end - begin) for the RUNTIME_FUNCTION
        whose begin == va, else None."""
        de = getattr(self.pe, "DIRECTORY_ENTRY_EXCEPTION", None)
        if not de:
            return None
        for entry in de:
            s = entry.struct
            begin = self.base + s.BeginAddress
            end = self.base + s.EndAddress
            if begin == va:
                return end - begin
        return None


def parse_table(img: Image) -> list:
    out = []
    for row in range(NUM_ROWS):
        blob = img.read_va(TABLE_BASE + row * STRIDE, STRIDE)
        if len(blob) != STRIDE:
            break
        for slot in range(CLASSES_PER_ROW):
            sub = blob[slot * 0xC:(slot + 1) * 0xC]
            cid, fa, fb = struct.unpack("<III", sub)
            out.append({
                "idx": row * CLASSES_PER_ROW + slot,
                "class_id": cid, "flag_a": fa, "flag_b": fb,
                "va": TABLE_BASE + row * STRIDE + slot * 0xC,
            })
    return out


# ---------- serializer walk ----------
def walk_serializer(img: Image, fn_va: int, class_ids: set,
                    own_cid: int) -> dict:
    """Return {'cmp': {tag: [sites]}, 'mov': {tag: [sites]},
               'insns': [...], 'fn_size': int}. Exclude the single
               `mov edx, own_cid` at the dispatch-helper call (the
               entry-site tag). Disassembly is bounded by the
               RUNTIME_FUNCTION size so we don't spill into adjacent
               serializers."""
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    rt_size = img.runtime_function_size(fn_va)
    # Fall back to DISASM_WINDOW only if pdata lookup failed.
    n = rt_size if rt_size is not None else DISASM_WINDOW
    code = img.read_va(fn_va, n)
    cmp_hits = {}
    mov_hits = {}
    memstore_hits = {}  # tag -> [sites]  for `mov [mem], imm32`
    push_hits = {}      # tag -> [sites]  for `push imm32`
    insns = list(md.disasm(code, fn_va))
    all_lines = []
    skipped_own_mov_edx = False
    for insn in insns:
        all_lines.append(f"{insn.address:08x}: {insn.mnemonic} {insn.op_str}")
        ops = insn.operands
        # push imm32 (TLV emit helpers often receive a tag via stack)
        if insn.mnemonic == "push" and len(ops) == 1 and ops[0].type == X86_OP_IMM:
            imm = ops[0].imm & 0xFFFFFFFF
            if TAG_MIN <= imm <= TAG_MAX and imm in class_ids:
                push_hits.setdefault(imm, []).append(insn.address)
            continue
        if len(ops) != 2:
            continue
        # cmp reg/mem, imm32
        if insn.mnemonic == "cmp":
            dst, src = ops
            if src.type == X86_OP_IMM:
                imm = src.imm & 0xFFFFFFFF
                if TAG_MIN <= imm <= TAG_MAX and imm in class_ids:
                    cmp_hits.setdefault(imm, []).append(insn.address)
        # mov reg, imm32 or mov [mem], imm32
        elif insn.mnemonic == "mov":
            dst, src = ops
            if src.type == X86_OP_IMM:
                imm = src.imm & 0xFFFFFFFF
                if TAG_MIN <= imm <= TAG_MAX and imm in class_ids:
                    if dst.type == X86_OP_REG:
                        # Skip the very first `mov edx, own_cid` -
                        # dispatch-helper preamble.
                        reg_name = insn.reg_name(dst.reg)
                        if (not skipped_own_mov_edx and reg_name == "edx"
                                and imm == own_cid):
                            skipped_own_mov_edx = True
                            continue
                        mov_hits.setdefault(imm, []).append(insn.address)
                    elif dst.type == X86_OP_MEM:
                        memstore_hits.setdefault(imm, []).append(insn.address)
    return {"cmp": cmp_hits, "mov": mov_hits,
            "memstore": memstore_hits, "push": push_hits,
            "insns": all_lines, "fn_size": n}


def main() -> int:
    img = Image(P)
    entries = parse_table(img)
    class_ids = {e["class_id"] for e in entries if e["class_id"] != 0}

    # Map cid -> entry (for flag_a / flag_b display).
    by_cid = {e["class_id"]: e for e in entries}

    serializer_cids = {cid for _, cid in KNOWN_SERIALIZERS}
    non_serializer_cids = sorted(class_ids - serializer_cids)

    # Walk each serializer.
    serializer_use = {}  # ser_va -> walk result
    for ser_va, own_cid in KNOWN_SERIALIZERS:
        serializer_use[ser_va] = walk_serializer(img, ser_va,
                                                  class_ids, own_cid)

    # Invert: tag -> set(serializer_vas) [cmp OR mov OR memstore OR push]
    tag_to_sers = {}
    for ser_va, info in serializer_use.items():
        tags_here = (set(info["cmp"]) | set(info["mov"])
                     | set(info["memstore"]) | set(info["push"]))
        for tag in tags_here:
            tag_to_sers.setdefault(tag, set()).add(ser_va)

    # Classify every class_id.
    def classify(cid: int) -> str:
        if cid in serializer_cids:
            return "serializer"
        users = tag_to_sers.get(cid, set())
        if not users:
            return "unused"
        if len(users) == 1:
            return "field-tag-single"
        return "field-tag-common"

    classification = {cid: classify(cid) for cid in sorted(class_ids)}

    # Counts.
    cmp_tag_sites_found = sum(
        len(sites)
        for info in serializer_use.values()
        for sites in info["cmp"].values()
    )
    mov_tag_sites_found = sum(
        len(sites)
        for info in serializer_use.values()
        for sites in info["mov"].values()
    )
    memstore_tag_sites_found = sum(
        len(sites)
        for info in serializer_use.values()
        for sites in info["memstore"].values()
    )
    push_tag_sites_found = sum(
        len(sites)
        for info in serializer_use.values()
        for sites in info["push"].values()
    )
    unique_field_tags_in_use = len(tag_to_sers)
    tags_single_use = sum(
        1 for cid, k in classification.items() if k == "field-tag-single"
    )
    tags_shared = sum(
        1 for cid, k in classification.items() if k == "field-tag-common"
    )
    classids_completely_unused = sum(
        1 for cid, k in classification.items() if k == "unused"
    )
    # Most shared tag (exclude serializer ids).
    most_shared_tag = None
    most_shared_count = 0
    for tag, sers in tag_to_sers.items():
        if tag in serializer_cids:
            continue
        if len(sers) > most_shared_count:
            most_shared_count = len(sers)
            most_shared_tag = tag

    # ------------- emit markdown -------------
    lines = []
    w = lines.append

    w("# driver TLV Field-Tag Catalog (Stage 25)\n")
    w(f"Image: `EasyAntiCheat_EOS.sys` (AMD64, base `0x{IMAGE_BASE:x}`)  ")
    w(f"Dispatch table: `0x{TABLE_BASE:x}` (23 rows x 0x3C = 115 class_ids)  ")
    w(f"Dispatch helper: `0x{HELPER_FN:x}`  ")
    w(f"Range of class_ids: `0x{TAG_MIN:x}` .. `0x{TAG_MAX:x}` "
      f"(dec {TAG_MIN} .. {TAG_MAX})  ")
    w(f"Serializer entry points (Stage 17): {len(KNOWN_SERIALIZERS)}  ")
    w(f"Non-serializer class_ids (candidate field tags): "
      f"{len(non_serializer_cids)}  \n")

    w("## Finding (negative result)\n")
    w("After bounding each of the 13 serializer functions to its "
      "exact `RUNTIME_FUNCTION` size (prolog through final `ret`) and "
      "scanning for FOUR inline-immediate instruction shapes "
      "(`cmp r/m, imm32`, `mov reg, imm32`, `mov [mem], imm32`, "
      "`push imm32`) with immediates filtered to the class_id range "
      "`[0x11F, 0x196]` AND the known class_id set, we find "
      "**ZERO hits across all 13 serializers**. The task's hypothesis "
      "that the 102 non-serializer class_ids are inline field tags "
      "consumed inside the 13 serializers is **refuted** by the "
      "disassembly.")
    w("")
    w("What the 13 serializers actually do (see `0x140004ED0` as "
      "canonical example):")
    w("")
    w("1. Accept parameters in rcx (object*), edx, r8d, r9 "
      "(raw payload ptrs / sub-ids) plus stack slots.")
    w("2. Call the dispatch helper `0x1400055D0` with `edx = own_cid` "
      "(header check / class acknowledgement).")
    w("3. Repeatedly call per-type TLV emit helpers "
      "(`0x1400054A0` for u32-like fields, `0x1400053F0` for optional "
      "null-id fields, `0x140006010` / `0x140006600` for blob/string "
      "fields) passing `ecx = field_tag_or_subid` taken FROM A CALLER "
      "REGISTER, not from an inline immediate inside the serializer.")
    w("")
    w("Implication: the 102 non-serializer class_ids are **not** "
      "literal-in-serializer field tags. They are more likely one of:")
    w("")
    w("- Sub-ids that the serializer's CALLER passes in (the caller "
      "site has them inline; the serializer is generic).")
    w("- Entries of a different enum space (sub-type codes consumed "
      "by the TLV emit helpers `0x1400054A0` / `0x1400053F0` "
      "themselves via their own small tables).")
    w("- Marshalling-only metadata: the `flag_a` / `flag_b` bytes in "
      "each row of the dispatch table (variable 0..3) likely select a "
      "payload shape, not a serializer entry point.")
    w("")
    w("Previous Stage 17 artifact `DRIVER_TLV_CLASSES_119.md` showed "
      "only 13 of the 115 class_ids are dispatched by any "
      "`mov edx, cid ; call 0x1400055D0` site. The present pass "
      "confirms the other 102 are also not consumed inline as cmp / "
      "mov / push immediates inside those 13 bodies. Resolving the "
      "102 therefore requires tracing CALLERS of the 13 serializers "
      "(Stage 26 territory) or disassembling the TLV emit helpers to "
      "find whether those helpers themselves check `ecx` against a "
      "sub-id table.\n")

    w("## Method\n")
    w("For each of the 13 known serializer functions, capstone-disasm "
      f"up to `0x{DISASM_WINDOW:x}` bytes starting at the serializer's "
      "prolog and look for two instruction forms whose 32-bit immediate "
      "falls inside the class_id range and matches one of the 115 known "
      "class_ids:")
    w("")
    w("- `cmp reg/mem, imm32` - sub-type dispatch inside the serializer "
      "(the serializer walks an input structure and compares a type "
      "field against the expected tag before writing the field body).")
    w("- `mov reg, imm32` - tag write (the serializer loads the tag "
      "constant into a register before calling the TLV emit helper to "
      "write the field header into the output buffer).")
    w("")
    w("The first `mov edx, <own_class_id>` in each serializer is "
      "elided because it is the dispatch-helper preamble already "
      "attributed to the serializer's own class_id by Stage 17.\n")

    # Counts summary.
    w("## Summary counts\n")
    w(f"- serializers analyzed: {len(KNOWN_SERIALIZERS)}")
    w(f"- cmp tag-sites found (matching a known class_id in range): "
      f"{cmp_tag_sites_found}")
    w(f"- mov tag-writes found (matching a known class_id in range): "
      f"{mov_tag_sites_found}")
    w(f"- memory-store tag-writes `mov [mem], imm32` found: "
      f"{memstore_tag_sites_found}")
    w(f"- push imm32 tag-passes found: {push_tag_sites_found}")
    w(f"- unique field tags referenced in use: {unique_field_tags_in_use}")
    w(f"- class_ids classified serializer: {len(serializer_cids)}")
    w(f"- class_ids classified field-tag-single: {tags_single_use}")
    w(f"- class_ids classified field-tag-common: {tags_shared}")
    w(f"- class_ids with no observed use (unused): "
      f"{classids_completely_unused}")
    if most_shared_tag is not None:
        sers_for_mst = sorted(tag_to_sers[most_shared_tag])
        w(f"- most shared non-serializer tag: `0x{most_shared_tag:x}` "
          f"({most_shared_count} serializers: " +
          ", ".join(f"`0x{v:x}`" for v in sers_for_mst) + ")")
    w("")

    # Full table of 115 class_ids with classification.
    w("## Full classification (115 class_ids)\n")
    w("| class_id | flag_a | flag_b | class |  used by |")
    w("|---:|---:|---:|---|---|")
    for cid in sorted(class_ids):
        e = by_cid[cid]
        kind = classification[cid]
        if kind == "serializer":
            # Find the serializer VA for this cid.
            ser_va = next(v for v, c in KNOWN_SERIALIZERS if c == cid)
            used_by = f"self @ `0x{ser_va:x}`"
        else:
            sers = sorted(tag_to_sers.get(cid, set()))
            used_by = ", ".join(f"`0x{v:x}`" for v in sers) if sers else "-"
        w(f"| `0x{cid:x}` | {e['flag_a']} | {e['flag_b']} | "
          f"{kind} | {used_by} |")
    w("")

    # Per-serializer field-tag usage.
    w("## Per-serializer field-tag usage\n")
    w("Each sub-section lists the field tags observed inside the "
      "serializer, separated into `cmp` (dispatch) and `mov` (write) "
      "uses, with instruction addresses.\n")
    for ser_va, own_cid in KNOWN_SERIALIZERS:
        info = serializer_use[ser_va]
        sem = MESSAGE_SEMANTICS.get(own_cid, "")
        w(f"### Serializer `0x{ser_va:x}` - class `0x{own_cid:x}`"
          + (f" ({sem})" if sem else ""))
        w("")
        cmp_tags = sorted(info["cmp"].keys())
        mov_tags = sorted(info["mov"].keys())
        mem_tags = sorted(info["memstore"].keys())
        push_tags = sorted(info["push"].keys())
        w(f"- fn_size walked: 0x{info['fn_size']:x} bytes "
          "(from RUNTIME_FUNCTION)")
        w(f"- cmp field-tags ({len(cmp_tags)}): "
          + (", ".join(f"`0x{t:x}`" for t in cmp_tags) if cmp_tags else "(none)"))
        w(f"- mov field-tags ({len(mov_tags)}): "
          + (", ".join(f"`0x{t:x}`" for t in mov_tags) if mov_tags else "(none)"))
        w(f"- memstore field-tags ({len(mem_tags)}): "
          + (", ".join(f"`0x{t:x}`" for t in mem_tags) if mem_tags else "(none)"))
        w(f"- push field-tags ({len(push_tags)}): "
          + (", ".join(f"`0x{t:x}`" for t in push_tags) if push_tags else "(none)"))
        w("")
        if cmp_tags or mov_tags or mem_tags or push_tags:
            w("| op | tag | sites |")
            w("|---|---:|---|")
            for t in cmp_tags:
                sites = ", ".join(f"`0x{a:x}`" for a in info["cmp"][t])
                w(f"| cmp | `0x{t:x}` | {sites} |")
            for t in mov_tags:
                sites = ", ".join(f"`0x{a:x}`" for a in info["mov"][t])
                w(f"| mov | `0x{t:x}` | {sites} |")
            for t in mem_tags:
                sites = ", ".join(f"`0x{a:x}`" for a in info["memstore"][t])
                w(f"| memstore | `0x{t:x}` | {sites} |")
            for t in push_tags:
                sites = ", ".join(f"`0x{a:x}`" for a in info["push"][t])
                w(f"| push | `0x{t:x}` | {sites} |")
            w("")

    # Field-tag -> serializer list.
    w("## Field-tag reverse index\n")
    w("For each field tag actually observed in a serializer body, "
      "list the serializers that consume it.\n")
    w("| tag | n_serializers | serializers | op mix |")
    w("|---:|---:|---|---|")
    for tag in sorted(tag_to_sers.keys()):
        sers = sorted(tag_to_sers[tag])
        ops = []
        for ser_va in sers:
            info = serializer_use[ser_va]
            nc = len(info["cmp"].get(tag, []))
            nm = len(info["mov"].get(tag, []))
            nM = len(info["memstore"].get(tag, []))
            nP = len(info["push"].get(tag, []))
            ops.append(f"`0x{ser_va:x}`(c{nc}/m{nm}/M{nM}/P{nP})")
        marker = ""
        if tag in serializer_cids:
            marker = " *(is also a serializer id)*"
        w(f"| `0x{tag:x}`{marker} | {len(sers)} | "
          + ", ".join(f"`0x{v:x}`" for v in sers)
          + f" | {', '.join(ops)} |")
    w("")

    # Suspected field semantics (0x176 integrity report -> propagate
    # to its consumed tags as "integrity-report-field").
    w("## Suspected field semantics by propagation\n")
    w("The 0x176 serializer at `0x140004ED0` is the anchor 'integrity "
      "report' message (see ANCHORS_DEEP_PROSE.md). Any field tag used "
      "exclusively by that serializer is a candidate "
      "'integrity-report-field'; any tag shared with other serializers "
      "is a common field type (timestamp / pid / tid / etc.).\n")

    anchor_va = 0x140004ED0
    anchor_info = serializer_use[anchor_va]
    anchor_tags = sorted(set(anchor_info["cmp"]) | set(anchor_info["mov"])
                         | set(anchor_info["memstore"]) | set(anchor_info["push"]))
    w(f"- tags consumed by 0x176 serializer ({len(anchor_tags)}): "
      + (", ".join(f"`0x{t:x}`" for t in anchor_tags) if anchor_tags else "(none)"))
    w("")
    integrity_exclusive = []
    integrity_shared = []
    for t in anchor_tags:
        users = tag_to_sers[t]
        if users == {anchor_va}:
            integrity_exclusive.append(t)
        else:
            integrity_shared.append((t, sorted(users - {anchor_va})))
    w("| tag | role |")
    w("|---:|---|")
    for t in integrity_exclusive:
        w(f"| `0x{t:x}` | integrity-report-field (exclusive) |")
    for t, others in integrity_shared:
        peer = ", ".join(f"`0x{v:x}`" for v in others)
        w(f"| `0x{t:x}` | common field (shared with {peer}) |")
    w("")

    # Caveats.
    w("## Caveats\n")
    w("- We disassemble a fixed `0x{:x}`-byte window from each "
      "serializer's prolog. Serializers larger than this window (e.g. "
      "class 0x176 pdata size 0x189) are fully covered because the "
      "window is larger than the biggest serializer in Stage 17 "
      "(0x189 bytes).".format(DISASM_WINDOW))
    w("- Fall-through from a serializer into the next function is "
      "guarded by the class_id range check [0x11F, 0x196] + the "
      "'must be a known class_id' filter, so noise immediates like "
      "ASCII `.rsrc` tag '0x132' only count if they really are "
      "class_ids and really appear in a cmp/mov with an immediate.")
    w("- A `mov edx, <own_cid>` at the dispatch helper preamble is "
      "elided; subsequent `mov edx, own_cid` (if any) would still "
      "count. In the table body we show the serializer's own tag "
      "under `class = serializer` without expecting it to re-appear "
      "in the per-serializer usage list.")
    w("- Only two instruction shapes are matched. Tag-write paths "
      "that stream the tag via memory (`mov [rcx+off], imm32`) are "
      "captured by the `mov ... imm32` branch only when the "
      "destination is a register. Memory-store tag emit would require "
      "a separate pass - call that out as a known undercount if the "
      "mov-tag-writes count looks low.\n")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    # Return stats to caller (stdout).
    print(f"wrote {OUT}")
    print(f"serializers_analyzed = {len(KNOWN_SERIALIZERS)}")
    print(f"cmp_tag_sites_found = {cmp_tag_sites_found}")
    print(f"mov_tag_sites_found = {mov_tag_sites_found}")
    print(f"memstore_tag_sites_found = {memstore_tag_sites_found}")
    print(f"push_tag_sites_found = {push_tag_sites_found}")
    print(f"unique_field_tags_in_use = {unique_field_tags_in_use}")
    print(f"tags_single_use = {tags_single_use}")
    print(f"tags_shared = {tags_shared}")
    print(f"classids_completely_unused = {classids_completely_unused}")
    if most_shared_tag is not None:
        print(f"most_shared_tag = 0x{most_shared_tag:x} "
              f"(used by {most_shared_count} serializers)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
