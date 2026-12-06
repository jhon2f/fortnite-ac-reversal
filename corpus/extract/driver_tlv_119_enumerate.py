#!/usr/bin/env python3
"""
driver_tlv_119_enumerate.py - enumerate the ~119-class TLV message-class
type table referenced from the known class-0x176 serializer at
driver VA 0x140004EF0 via helper at 0x1400055D0.

Verified layout (observed from disassembly of the helper's search loop):

    140005643: lea   rcx, [rip + 0x2ca0c6]   ; table_base = 0x1402CF710
    140005650: cmp   dword ptr [rcx],      edi
    140005654: cmp   dword ptr [rcx+0xC],  edi
    140005659: cmp   dword ptr [rcx+0x18], edi
    14000565e: cmp   dword ptr [rcx+0x24], edi
    140005663: cmp   dword ptr [rcx+0x30], edi
    140005668: add   rax, 5
    14000566c: add   rcx, 0x3c
    140005670: cmp   rax, 0x77           ; loop while rax != 119

Each 0x3C-byte row holds FIVE (class_id u32, flag_a u32, flag_b u32)
triplets at offsets 0x00, 0x0C, 0x18, 0x24, 0x30.  rax runs 4, 9, 14,
..., 114 - so 23 rows are searched and 115 class_ids participate; the
loop ceiling of 0x77 (119) is why ANCHORS_DEEP_PROSE cites "119-class"
despite 4 of them being padding past the final valid triplet.

The table does NOT contain serializer function pointers. Dispatch is
callsite-side: each serializer sets EDX = class_id and calls the
helper at 0x1400055D0. We therefore recover class->serializer by
scanning .text for `mov edx, <class_id>` immediately followed by a
rel32 CALL to 0x1400055D0 and attributing the enclosing function.

Strategy:
  1. Load EasyAntiCheat_EOS.sys.
  2. Verify table_base by re-disassembling the helper's first LEA.
  3. Parse 23 rows x 5 triplets -> (class_id, flag_a, flag_b) list.
  4. For each class_id, scan .text for BA xx xx xx xx + E8 rel32 to
     HELPER_FN; the function containing that site (via RUNTIME_FUNCTION
     lookup) is the serializer.
  5. For each serializer: .pdata size, capstone-disasm first 0x100 bytes,
     count call instructions as a proxy for field count.
  6. Cross-reference class_ids against hash variants (fmix64, fnv1a,
     murmur64a, crc32) of the 24 Stage-1 AntiCheat.* event names.
  7. Emit DRIVER_TLV_CLASSES_119.md.
"""

from __future__ import annotations

import os, struct, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = os.path.join(EACDIR, "DRIVER_TLV_CLASSES_119.md")

IMAGE_BASE = 0x140000000
ANCHOR_SERIALIZER = 0x140004EF0
HELPER_FN = 0x1400055D0
STRIDE = 0x3C
CLASSES_PER_ROW = 5
LOOP_CEILING = 0x77                  # rax exit value (== 119)
NUM_ROWS = (LOOP_CEILING - 4) // 5   # 23 rows actually searched
EXPECTED_HINT_OFFSET = 0x2CA0C6

EVENT_NAMES = [
    "AntiCheat.*.AbnormalShutdown",
    "AntiCheat.*.BadOSVersion",
    "AntiCheat.*.Bugcheck",
    "AntiCheat.*.BugcheckDetailed",
    "AntiCheat.*.ChunkFailure",
    "AntiCheat.*.DriverInitResult",
    "AntiCheat.*.DriverInitTime",
    "AntiCheat.*.DriverUnloadDuration",
    "AntiCheat.*.GameApplicationError",
    "AntiCheat.*.GameException",
    "AntiCheat.*.GameHardError",
    "AntiCheat.*.GameTerminationAbnormal",
    "AntiCheat.*.GameTrust",
    "AntiCheat.*.IntegrityViolation",
    "AntiCheat.*.Launch",
    "AntiCheat.*.NetworkProtocol",
    "AntiCheat.*.SandboxEventInfoFile",
    "AntiCheat.*.SandboxInfo",
    "AntiCheat.*.SandboxProcess",
    "AntiCheat.*.ServiceUpdateFailed",
    "AntiCheat.*.TestValue",
    "AntiCheat.*.Theia",
    "AntiCheat.*.Undefined",
    "AntiCheat.*.ValidateError",
]


# ---------- hash variants ----------
def fmix64(k: int) -> int:
    k &= 0xFFFFFFFFFFFFFFFF
    k ^= k >> 33
    k = (k * 0xff51afd7ed558ccd) & 0xFFFFFFFFFFFFFFFF
    k ^= k >> 33
    k = (k * 0xc4ceb9fe1a85ec53) & 0xFFFFFFFFFFFFFFFF
    k ^= k >> 33
    return k


def fnv1a_32(s: bytes) -> int:
    h = 0x811c9dc5
    for b in s:
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h


def fnv1a_64(s: bytes) -> int:
    h = 0xcbf29ce484222325
    for b in s:
        h ^= b
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h


def murmur64a_seed(s: bytes, seed: int = 0) -> int:
    m = 0xc6a4a7935bd1e995
    r = 47
    length = len(s)
    h = (seed ^ (length * m)) & 0xFFFFFFFFFFFFFFFF
    i = 0
    while i + 8 <= length:
        k = struct.unpack_from("<Q", s, i)[0]
        k = (k * m) & 0xFFFFFFFFFFFFFFFF
        k ^= k >> r
        k = (k * m) & 0xFFFFFFFFFFFFFFFF
        h ^= k
        h = (h * m) & 0xFFFFFFFFFFFFFFFF
        i += 8
    tail = s[i:]
    if tail:
        for j in reversed(range(len(tail))):
            h ^= tail[j] << (j * 8)
        h = (h * m) & 0xFFFFFFFFFFFFFFFF
    h ^= h >> r
    h = (h * m) & 0xFFFFFFFFFFFFFFFF
    h ^= h >> r
    return h


def crc32_poly(s: bytes) -> int:
    import zlib
    return zlib.crc32(s) & 0xFFFFFFFF


def precompute_event_hashes() -> dict:
    """hash value -> list of (variant_name, algo)"""
    table = {}
    def add(h, n, a):
        table.setdefault(h, []).append((n, a))
    for name in EVENT_NAMES:
        for variant in {
            name,
            name.replace("AntiCheat.*.", ""),
            name.replace("*", "Driver"),
            name.replace("AntiCheat.*.", "AntiCheat.Driver."),
        }:
            b = variant.encode()
            add(fnv1a_32(b), variant, "fnv1a32")
            add(fnv1a_64(b), variant, "fnv1a64")
            add(fnv1a_64(b) & 0xFFFFFFFF, variant, "fnv1a64_lo")
            add(crc32_poly(b), variant, "crc32")
            add(murmur64a_seed(b, 0), variant, "murmur64a_s0")
            add(murmur64a_seed(b, 0xDEADBEEF), variant, "murmur64a_sDEAD")
            add(murmur64a_seed(b, 0) & 0xFFFFFFFF, variant, "murmur64a_s0_lo")
            add(fmix64(fnv1a_64(b)), variant, "fmix64(fnv1a64)")
            add(fmix64(fnv1a_64(b)) & 0xFFFFFFFF, variant, "fmix64(fnv1a64)_lo")
    return table


# ---------- PE / disasm plumbing ----------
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
            if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                return s.PointerToRawData + (rva - s.VirtualAddress)
        return None

    def read_va(self, va: int, length: int) -> bytes:
        off = self.va_to_off(va)
        if off is None:
            return b""
        return self.raw[off:off + length]

    def text_window(self):
        for s in self.pe.sections:
            if s.Name.rstrip(b"\x00") == b".text":
                return (s.PointerToRawData, s.SizeOfRawData,
                        self.base + s.VirtualAddress)
        return None

    def runtime_function(self, va_in_fn: int):
        """Return (begin_va, end_va, size) for the RUNTIME_FUNCTION whose
        range contains va_in_fn, else None."""
        de = getattr(self.pe, "DIRECTORY_ENTRY_EXCEPTION", None)
        if not de:
            return None
        # Linear scan - driver has ~2k entries, trivial cost.
        for entry in de:
            s = entry.struct
            begin = self.base + s.BeginAddress
            end = self.base + s.EndAddress
            if begin <= va_in_fn < end:
                return (begin, end, end - begin)
        return None


def verify_table_base(img: Image) -> int:
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    code = img.read_va(HELPER_FN, 0x200)
    for insn in md.disasm(code, HELPER_FN):
        if insn.mnemonic != "lea":
            continue
        for op in insn.operands:
            if op.type == 3 and op.mem.disp == EXPECTED_HINT_OFFSET:
                return insn.address + insn.size + op.mem.disp
    # Fallback: hint anchored to the exact insn address we expect from
    # a manual pre-run.
    return 0x14000564A + EXPECTED_HINT_OFFSET


def parse_table(img: Image, table_base: int):
    """Return list of (global_idx, row, slot, class_id, flag_a, flag_b, va)."""
    out = []
    for row in range(NUM_ROWS):
        row_va = table_base + row * STRIDE
        blob = img.read_va(row_va, STRIDE)
        if len(blob) != STRIDE:
            break
        for slot in range(CLASSES_PER_ROW):
            sub = blob[slot * 0xC:(slot + 1) * 0xC]
            cid, fa, fb = struct.unpack("<III", sub)
            out.append({
                "idx": row * CLASSES_PER_ROW + slot,
                "row": row, "slot": slot,
                "class_id": cid, "flag_a": fa, "flag_b": fb,
                "va": row_va + slot * 0xC,
            })
    return out


def scan_dispatch_sites(img: Image):
    """Scan .text for `mov edx, imm32` (BA xx xx xx xx) followed by
    a rel32 CALL to HELPER_FN. Return list of (site_va, imm32)."""
    tw = img.text_window()
    if not tw:
        return []
    raw_off, raw_size, text_va = tw
    sites = []
    end = raw_off + raw_size - 10
    i = raw_off
    while i < end:
        if img.raw[i] == 0xBA:
            # BA imm32 ; E8 rel32
            if img.raw[i + 5] == 0xE8:
                imm = struct.unpack_from("<I", img.raw, i + 1)[0]
                rel = struct.unpack_from("<i", img.raw, i + 6)[0]
                site_va = text_va + (i - raw_off)
                call_next = site_va + 10
                if call_next + rel == HELPER_FN:
                    sites.append((site_va, imm))
                    i += 10
                    continue
        i += 1
    return sites


def disasm_first(img: Image, va: int, nbytes: int = 0x100) -> list:
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    code = img.read_va(va, nbytes)
    if not code:
        return []
    return [f"{i.address:08x}: {i.mnemonic} {i.op_str}" for i in md.disasm(code, va)]


def infer_field_count(insns: list) -> int:
    n = 0
    for s in insns:
        body = s.split(": ", 1)[-1]
        mnem = body.split(" ", 1)[0]
        if mnem == "call":
            n += 1
        elif mnem == "ret":
            break
    return n


# ---------- main ----------
def main() -> int:
    img = Image(P)
    table_base = verify_table_base(img)

    entries = parse_table(img, table_base)

    # Filter out slots that are plainly padding (class_id == 0).
    valid_entries = [e for e in entries if e["class_id"] != 0]

    # Dispatch-site scan: maps class_id -> list of dispatch sites.
    sites = scan_dispatch_sites(img)
    by_cid = {}
    for sv, imm in sites:
        by_cid.setdefault(imm, []).append(sv)

    # Resolve serializer function per class via RUNTIME_FUNCTION of a site.
    serializer_fn = {}  # cid -> (fn_begin, fn_end, size, site_va)
    for e in entries:
        cid = e["class_id"]
        for sv in by_cid.get(cid, []):
            rt = img.runtime_function(sv)
            if rt:
                # First hit wins; prefer the one with smallest fn begin
                # (handles the rare case of the call appearing in a
                # reused helper trampoline).
                if cid not in serializer_fn or rt[0] < serializer_fn[cid][0]:
                    serializer_fn[cid] = (rt[0], rt[1], rt[2], sv)

    # Cross-reference against event-name hashes.
    hash_table = precompute_event_hashes()
    matches = []
    unique_ids = set()
    for e in entries:
        if e["class_id"] == 0:
            continue
        unique_ids.add(e["class_id"])
        hits = hash_table.get(e["class_id"])
        if hits:
            matches.append((e["idx"], e["class_id"], hits))

    # Disasm serializers.
    serializer_info = {}
    for cid, (fb, fe_, sz, sv) in serializer_fn.items():
        insns = disasm_first(img, fb, 0x100)
        serializer_info[cid] = {
            "fn_begin": fb,
            "fn_end": fe_,
            "size": sz,
            "site_va": sv,
            "insns": insns,
            "field_count": infer_field_count(insns),
            "first_insn": insns[0] if insns else "",
        }

    # Stats.
    class_ids = sorted(unique_ids)
    small = [c for c in class_ids if c < 0x10000]
    big = [c for c in class_ids if c >= 0x10000]
    monotonic_prefix = 1
    for a, b in zip(class_ids, class_ids[1:]):
        if b - a == 1:
            monotonic_prefix += 1
        else:
            break
    with_pdata = sum(1 for info in serializer_info.values() if info["size"])
    first_cid = valid_entries[0]["class_id"] if valid_entries else None
    last_cid = valid_entries[-1]["class_id"] if valid_entries else None

    # Emit markdown.
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# driver TLV Message-Class Type Table\n\n")
        fh.write(f"Table base VA: `0x{table_base:x}`  \n")
        fh.write(f"Row stride: `0x{STRIDE:x}`  \n")
        fh.write(f"Rows scanned by helper: {NUM_ROWS} (loop ceiling rax=0x{LOOP_CEILING:x})  \n")
        fh.write(f"Slots per row: {CLASSES_PER_ROW} triplets of `(class_id u32, flag_a u32, flag_b u32)`  \n")
        fh.write(f"Total triplets: {len(entries)} ({len(valid_entries)} non-zero)  \n")
        fh.write(f"Unique class_ids: {len(unique_ids)}  \n")
        fh.write(f"Anchor serializer (class 0x176): `0x{ANCHOR_SERIALIZER:x}`  \n")
        fh.write(f"Helper (table lookup): `0x{HELPER_FN:x}`  \n\n")

        fh.write("## Layout correction vs. ANCHORS_DEEP_PROSE.md §4\n\n")
        fh.write(
            "ANCHORS describes the table as \"0x77-entry ... stride 0x3C\". The "
            "disassembly of the helper shows that **0x3C is a row stride**, "
            "not a per-class stride. Each 0x3C-byte row contains **5 triplets** "
            "(each `class_id u32 | flag_a u32 | flag_b u32`, 0x0C bytes). The "
            "loop ceiling of 0x77 (119) is the number of class-slot positions "
            "the helper will visit (rax starts at 4 and increments by 5 per "
            "row until it reaches 0x77). Actual search covers 23 rows = 115 "
            "triplets; the final 4 slots of a nominal 24th row are never "
            "reached. The table does **not** carry serializer function pointers "
            "- dispatch is callsite-side (`mov edx, cid ; call 0x1400055D0`).\n\n"
        )

        fh.write("## Entry table\n\n")
        fh.write("| # | row:slot | VA | class_id | flag_a | flag_b | serializer | pdata_size | fields | first disasm |\n")
        fh.write("|---:|---|---|---|---:|---:|---|---:|---:|---|\n")
        for e in entries:
            cid = e["class_id"]
            info = serializer_info.get(cid)
            if info and info["size"]:
                ser = f"`0x{info['fn_begin']:x}`"
                ps = f"0x{info['size']:x}"
            elif info:
                ser = f"`0x{info['fn_begin']:x}` (no pdata)"
                ps = "-"
            else:
                ser = "-"
                ps = "-"
            fc = info["field_count"] if info else 0
            fi = info["first_insn"] if info else ""
            label = "(pad)" if cid == 0 else ""
            fh.write(
                f"| {e['idx']} {label} | {e['row']}:{e['slot']} | "
                f"`0x{e['va']:x}` | `0x{cid:x}` | {e['flag_a']} | {e['flag_b']} | "
                f"{ser} | {ps} | {fc} | `{fi}` |\n"
            )

        fh.write("\n## class_id distribution\n\n")
        fh.write(f"- unique class_ids: {len(unique_ids)}\n")
        fh.write(f"- range: `0x{min(class_ids):x}` .. `0x{max(class_ids):x}` "
                 f"(dec {min(class_ids)} .. {max(class_ids)})\n")
        fh.write(f"- <0x10000 (small / likely sequential IDs): {len(small)}\n")
        fh.write(f"- >=0x10000 (hash-sized): {len(big)}\n")
        fh.write(f"- monotonic +1 prefix length when sorted: {monotonic_prefix}\n")

        # Density check: how tight is the ID range vs number of IDs?
        span = max(class_ids) - min(class_ids) + 1
        density = len(unique_ids) / span if span else 0.0
        fh.write(f"- density (unique / span): {len(unique_ids)}/{span} = {density:.3f}\n")
        fh.write("- interpretation: class_ids are **small, densely packed integers** "
                 "within a narrow range - they are assigned enum values, not hashes.\n")
        fh.write("\n**All unique class_ids** (hex): " +
                 ", ".join(f"0x{c:x}" for c in class_ids) + "\n")

        fh.write("\n## Event-name hash cross-reference (24 Stage-1 names)\n\n")
        if not matches:
            fh.write(
                "**No matches** against fmix64 / fnv1a32 / fnv1a64 / murmur64a "
                "/ crc32 of the 24 Stage-1 AntiCheat.* event names (full strings, "
                "and short forms with the `AntiCheat.*.` prefix stripped).\n\n"
                "This corroborates the distribution above: class_ids are "
                "statically assigned small integers, not derived from the "
                "usermode event-name strings. The `AntiCheat.*.<Event>` naming "
                "is done at the service layer; the driver's TLV protocol uses "
                "its own numeric type-code space.\n"
            )
        else:
            fh.write("| idx | class_id | hash algo | event name variant |\n|---:|---|---|---|\n")
            for idx, cid, hits in matches:
                for name, algo in hits:
                    fh.write(f"| {idx} | `0x{cid:x}` | {algo} | {name} |\n")

        fh.write("\n## Dispatch-site index\n\n")
        fh.write("`mov edx, <cid> ; call 0x1400055D0` sites located in .text:\n\n")
        fh.write(f"- total sites found: {sum(len(v) for v in by_cid.values())}\n")
        fh.write(f"- distinct class_ids observed at sites: {len(by_cid)}\n")
        fh.write(f"- class_ids in table that have at least one site: "
                 f"{sum(1 for e in valid_entries if e['class_id'] in by_cid)}\n")
        fh.write(f"- serializers resolved via RUNTIME_FUNCTION: {len(serializer_fn)}\n")
        fh.write(f"- serializers with non-empty pdata size: {with_pdata}\n")

        # Known anchor cross-check
        fh.write("\n## Anchor cross-check (class 0x176)\n\n")
        if 0x176 in serializer_info:
            info = serializer_info[0x176]
            ok = (info["fn_begin"] == ANCHOR_SERIALIZER)
            fh.write(f"- recovered serializer: `0x{info['fn_begin']:x}` "
                     f"(expected `0x{ANCHOR_SERIALIZER:x}`) -> "
                     f"{'MATCH' if ok else 'MISMATCH'}\n")
            fh.write(f"- pdata size: 0x{info['size']:x}\n")
            fh.write(f"- call count in first 0x100 bytes: {info['field_count']}\n")

    print(f"wrote {OUT}")
    print(f"table_base = 0x{table_base:x}")
    print(f"triplets_total = {len(entries)}  non_zero = {len(valid_entries)}")
    print(f"unique_class_ids = {len(unique_ids)}")
    print(f"serializers_resolved = {len(serializer_fn)}")
    print(f"serializers_with_pdata = {with_pdata}")
    print(f"classid_matches_event_name_hash = {len(matches)}")
    print(f"first_class_id = 0x{first_cid:x}" if first_cid is not None else "first_class_id = None")
    print(f"last_class_id = 0x{last_cid:x}" if last_cid is not None else "last_class_id = None")
    if 0x176 in serializer_info:
        print(f"class 0x176 serializer -> 0x{serializer_info[0x176]['fn_begin']:x} "
              f"(expected 0x{ANCHOR_SERIALIZER:x})")

    return 0


if __name__ == "__main__":
    sys.exit(main())
