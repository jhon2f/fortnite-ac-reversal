#!/usr/bin/env python3
"""
driver_tlv_header_byte_table.py -- Stage 41

Decode the per-class 'header byte' table used by the TLV master dispatcher
(0x1400055D0) to stamp a wire-type hint at `[rsi + 0x42]`.

Stage 37 established the dispatcher reads the 119-entry class table at
0x1402CF710 (row stride 0x3C, 5 slots per row, 0x0C bytes per slot =
(class_id u32 | flag_a u32 | flag_b u32)). The relevant instructions:

    140005699: lea   rax, [rax + rax*2]        ; rax = 3 * pos
    14000569d: lea   rcx, [rip + 0x2ca06c]     ; rcx = 0x1402CF710
    1400056a4: movzx eax, byte ptr [rcx + rax*4 + 8]
                                               ; byte = *(base + 12*pos + 8)
    1400056a9: mov   byte ptr [rsi + 0x42], al

So the per-class header byte that lands at `[rsi + 0x42]` is the low byte
of `flag_b` for the matching class-table entry. The dispatcher therefore
effectively treats the low byte of flag_b as a per-class wire-type hint
/ framing code, not a separate byte table -- though its address space is
contiguous with (and a subset of) the 115 x 12-byte table.

Task note: the task description mentions a 'second table' at 0x1402CF6BC
with (header_byte, flag_a_byte, flag_b_byte) 3-byte entries indexed by
pos * 3. We parse at 0x1402CF6BC both as a 3-byte-stride table (for the
task's hypothesised layout) AND we decode what the dispatcher actually
reads (12-byte-stride into 0x1402CF710 at offset +8, i.e. flag_b.lo).
The report presents both, with the 12-byte-stride view as authoritative
since the disassembly confirms it.

Emits DRIVER_TLV_HEADER_BYTES.md and returns structured counts.
"""

from __future__ import annotations

import os
import struct
import sys
from collections import Counter

import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)

BIN = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = os.path.join(EACDIR, "DRIVER_TLV_HEADER_BYTES.md")

CLASS_TABLE_VA = 0x1402CF710
HEADER_TABLE_VA_HYPOTH = 0x1402CF6BC  # task-described second table
STRIDE = 0x3C
SLOTS_PER_ROW = 5
NUM_ROWS = 23       # 23 rows x 5 = 115 real entries
LOOP_CEILING = 119  # 119 slots scanned by the loop

# From Stage 17 / DRIVER_TLV_CLASSES_119.md -- the 13 dispatched serializers.
SERIALIZER_CIDS = {
    0x120, 0x131, 0x147, 0x14E, 0x151, 0x153, 0x157,
    0x158, 0x165, 0x169, 0x173, 0x176, 0x17A,
}


# ---------------- PE plumbing ----------------
class Image:
    def __init__(self, path: str) -> None:
        self.raw = open(path, "rb").read()
        self.pe = pefile.PE(path, fast_load=True)
        self.base = self.pe.OPTIONAL_HEADER.ImageBase

    def va_to_off(self, va: int):
        rva = va - self.base
        for s in self.pe.sections:
            vsize = max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.VirtualAddress <= rva < s.VirtualAddress + vsize:
                return s.PointerToRawData + (rva - s.VirtualAddress)
        return None

    def read_va(self, va: int, length: int) -> bytes:
        off = self.va_to_off(va)
        if off is None:
            return b""
        return self.raw[off:off + length]


def parse_class_table(img: Image):
    """Return list of 115 dicts with (idx, row, slot, class_id, flag_a,
    flag_b, va). Also captures the low byte of flag_b -- the value the
    dispatcher stamps at [rsi+0x42]."""
    entries = []
    for row in range(NUM_ROWS):
        row_va = CLASS_TABLE_VA + row * STRIDE
        blob = img.read_va(row_va, STRIDE)
        if len(blob) != STRIDE:
            raise RuntimeError(f"short read at row {row}")
        for slot in range(SLOTS_PER_ROW):
            sub = blob[slot * 0xC:(slot + 1) * 0xC]
            cid, fa, fb = struct.unpack("<III", sub)
            idx = row * SLOTS_PER_ROW + slot
            entries.append({
                "idx": idx,
                "row": row,
                "slot": slot,
                "class_id": cid,
                "flag_a": fa,
                "flag_b": fb,
                # Dispatcher reads: byte @ base + 12*pos + 8 == flag_b byte 0
                "header_byte": fb & 0xFF,
                "flag_a_byte": fa & 0xFF,
                "flag_b_byte": fb & 0xFF,
                "va": row_va + slot * 0xC,
            })
    return entries


def read_hypoth_table(img: Image, count_slots: int = LOOP_CEILING) -> bytes:
    """Read the task-hypothesised 357-byte table at 0x1402CF6BC."""
    return img.read_va(HEADER_TABLE_VA_HYPOTH, count_slots * 3)


WIRE_TYPE_NAMES = {
    0x00: "none/varint-zero",
    0x01: "varint/uint",
    0x02: "length-delimited",
    0x03: "fixed32",
    0x04: "fixed64",
    0x05: "embedded-message",
}


def wire_name(b: int) -> str:
    return WIRE_TYPE_NAMES.get(b, f"EAC-specific(0x{b:02x})")


# ---------------- report ----------------
def render_report(entries, hypoth_blob):
    lines = []
    a = lines.append

    a("# Driver TLV Per-Class Header Byte Table (Stage 41)")
    a("")
    a(f"Binary: `EasyAntiCheat_EOS.sys`")
    a(f"Class table VA: `0x{CLASS_TABLE_VA:08X}` (115 entries, row stride 0x3C, "
      f"5 slots/row of 0x0C bytes)")
    a(f"Hypothesised byte-table VA: `0x{HEADER_TABLE_VA_HYPOTH:08X}` "
      f"(task-stated second .rdata table, 119 * 3 = 357 bytes)")
    a(f"Dispatcher insns proving layout: "
      f"`lea rax,[rax+rax*2]` ; `movzx eax,[rcx+rax*4+8]` ; "
      f"`mov [rsi+0x42],al`")
    a("")
    a("## Interpretation")
    a("")
    a("The dispatcher at 0x1400055D0 computes `pos = row*5 + slot_index` as")
    a("the linear index of the matching class in the 119-slot flat list, then")
    a("loads **one byte** at `[0x1402CF710 + 12*pos + 8]`. Since each slot is")
    a("(class_id u32, flag_a u32, flag_b u32), offset +8 is the low byte of")
    a("`flag_b`. That byte is written at `[rsi + 0x42]` and serves as the")
    a("per-class **wire-type / framing hint** for the TLV packet header.")
    a("")
    a("A separate 3-byte-stride view starting at `0x1402CF6BC` is shown below")
    a("for cross-reference. (It overlaps `0x1402CF710` after 0x54 bytes and")
    a("thus re-reads the same class-table bytes under a different stride.)")
    a("")

    # Full 115-row table ----
    a("## 115-row header-byte table")
    a("")
    a("| # | row:slot | VA | class_id | flag_a | flag_b | header_byte | "
      "wire_type_inferred | serializer? |")
    a("|---:|---|---|---:|---:|---:|---:|---|:---:|")
    for e in entries:
        ser = "YES" if e["class_id"] in SERIALIZER_CIDS else ""
        a(f"| {e['idx']} | {e['row']}:{e['slot']} | "
          f"`0x{e['va']:08X}` | `0x{e['class_id']:03X}` | "
          f"{e['flag_a']} | {e['flag_b']} | "
          f"`0x{e['header_byte']:02X}` | {wire_name(e['header_byte'])} | "
          f"{ser} |")
    a("")

    # Histogram ----
    hist = Counter(e["header_byte"] for e in entries)
    a("## Header-byte histogram (115 entries)")
    a("")
    a("| header_byte | count | wire_type_inferred | sample class_ids |")
    a("|---:|---:|---|---|")
    for hb, cnt in sorted(hist.items(), key=lambda kv: (-kv[1], kv[0])):
        sample = [f"0x{e['class_id']:X}" for e in entries
                  if e["header_byte"] == hb][:10]
        more = "" if len([e for e in entries if e["header_byte"] == hb]) <= 10 \
            else " ..."
        a(f"| `0x{hb:02X}` | {cnt} | {wire_name(hb)} | "
          f"{', '.join(sample)}{more} |")
    a("")

    # Serializer vs field-tag comparison ----
    ser_entries = [e for e in entries if e["class_id"] in SERIALIZER_CIDS]
    non_entries = [e for e in entries if e["class_id"] not in SERIALIZER_CIDS]
    ser_hist = Counter(e["header_byte"] for e in ser_entries)
    non_hist = Counter(e["header_byte"] for e in non_entries)

    a(f"## Serializer vs field-tag class_id header-byte comparison")
    a("")
    a(f"13 class_ids have an associated serializer (per Stage 17); the")
    a(f"other 102 are field-tag / pure-ID entries (no serializer).")
    a("")
    a("### Serializer header bytes (13)")
    a("")
    a("| class_id | flag_a | flag_b | header_byte | wire_type_inferred |")
    a("|---:|---:|---:|---:|---|")
    for e in sorted(ser_entries, key=lambda e: e["class_id"]):
        a(f"| `0x{e['class_id']:03X}` | {e['flag_a']} | {e['flag_b']} | "
          f"`0x{e['header_byte']:02X}` | {wire_name(e['header_byte'])} |")
    a("")
    a("### Field-tag / no-serializer header-byte histogram (102)")
    a("")
    a("| header_byte | count | wire_type_inferred |")
    a("|---:|---:|---|")
    for hb, cnt in sorted(non_hist.items(), key=lambda kv: (-kv[1], kv[0])):
        a(f"| `0x{hb:02X}` | {cnt} | {wire_name(hb)} |")
    a("")

    # Side-by-side
    a("### Serializer histogram")
    a("")
    a("| header_byte | count |")
    a("|---:|---:|")
    for hb, cnt in sorted(ser_hist.items(), key=lambda kv: (-kv[1], kv[0])):
        a(f"| `0x{hb:02X}` | {cnt} |")
    a("")

    # Hypothesised 357-byte raw dump, grouped by pos*3
    a(f"## Alternative decode: raw 3-byte-stride table at "
      f"`0x{HEADER_TABLE_VA_HYPOTH:08X}` (task hypothesis)")
    a("")
    a(f"Length read: {len(hypoth_blob)} bytes. Decoded as 119 triples "
      f"`(header_byte, flag_a_byte, flag_b_byte)` indexed by "
      f"`pos = row*5 + slot_index`.")
    a("")
    a("First 20 triples:")
    a("")
    a("| pos | row:slot | triple (hex) | header | flag_a | flag_b |")
    a("|---:|---|---|---:|---:|---:|")
    for pos in range(min(20, len(hypoth_blob) // 3)):
        row, slot = divmod(pos, SLOTS_PER_ROW)
        triple = hypoth_blob[pos * 3:pos * 3 + 3]
        if len(triple) == 3:
            h, fa, fb = triple[0], triple[1], triple[2]
            a(f"| {pos} | {row}:{slot} | `{triple.hex()}` | "
              f"`0x{h:02X}` | `0x{fa:02X}` | `0x{fb:02X}` |")
    a("")
    a("(This alternative decode is included because the task description")
    a("hypothesises it. The authoritative header-byte value for each class")
    a("is the one in the main 115-row table above, since the dispatcher's")
    a("disassembly shows a 12-byte stride into 0x1402CF710 at offset +8.)")
    a("")

    return "\n".join(lines) + "\n", hist, ser_hist, non_hist


def main() -> int:
    img = Image(BIN)

    entries = parse_class_table(img)
    assert len(entries) == 115, f"got {len(entries)} entries"

    hypoth_blob = read_hypoth_table(img, LOOP_CEILING)

    report, hist, ser_hist, non_hist = render_report(entries, hypoth_blob)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(report)

    # Structured counts for stage return
    unique_header_bytes = sorted(hist.keys())
    most_common = hist.most_common(1)[0]
    serializer_header_bytes = sorted(ser_hist.keys())
    fieldtag_header_bytes = sorted(non_hist.keys())

    summary = {
        "table_entries_parsed": len(entries),
        "unique_header_bytes": len(unique_header_bytes),
        "unique_header_bytes_values": [f"0x{b:02X}" for b in unique_header_bytes],
        "serializer_header_bytes": [f"0x{b:02X}" for b in serializer_header_bytes],
        "serializer_header_byte_hist": {f"0x{b:02X}": c for b, c in ser_hist.items()},
        "fieldtag_header_bytes": [f"0x{b:02X}" for b in fieldtag_header_bytes],
        "fieldtag_header_byte_hist": {f"0x{b:02X}": c for b, c in non_hist.items()},
        "most_common_header_byte": f"0x{most_common[0]:02X}",
        "most_common_header_byte_count": most_common[1],
        "output_md": OUT,
    }
    import json
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
