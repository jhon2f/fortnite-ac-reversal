#!/usr/bin/env python3
"""
dump_pool_string_targets.py - dump all 320 unique pool targets as ASCII
strings. Reveals EAC's internal detection/category label table.
"""
from __future__ import annotations
import os, struct, sys, re, bisect
from collections import Counter
from minidump.minidumpfile import MinidumpFile

DUMP = r"C:\Users\user\Downloads\eac\tools\dumps\adll_loaded.dmp"
RUNTIME_DATA = r"C:\Users\user\Downloads\eac\tools\dumps\adll__data_runtime.bin"
OUT = r"C:\Users\user\Downloads\eac\ADLL_POOL_LABELS.md"

POOL_OFFSET_IN_DATA = 0x20cd500
POOL_SCAN_SIZE = 0x30000


def build_memory_map(mdf):
    segs = []
    if mdf.memory_segments_64:
        for s in mdf.memory_segments_64.memory_segments:
            segs.append((s.start_virtual_address,
                         s.start_virtual_address + s.size,
                         s.start_file_address))
    segs.sort()
    return segs


def read_va(dump_bytes, segs, va, size):
    starts = [s[0] for s in segs]
    idx = bisect.bisect_right(starts, va) - 1
    if idx < 0: return None
    s_va, e_va, f_off = segs[idx]
    if va < s_va or va + size > e_va: return None
    delta = va - s_va
    return dump_bytes[f_off + delta : f_off + delta + size]


def ascii_decode(data):
    """Extract null-terminated ASCII strings from a bytes buffer."""
    out = []
    pos = 0
    while pos < len(data):
        # Find next null
        end = data.find(b"\x00", pos)
        if end < 0: end = len(data)
        chunk = data[pos:end]
        if len(chunk) >= 2 and all(32 <= b < 127 for b in chunk):
            out.append(chunk.decode("ascii"))
        pos = end + 1
    return out


def main() -> int:
    mdf = MinidumpFile.parse(DUMP)
    segs = build_memory_map(mdf)
    dump_bytes = open(DUMP, "rb").read()

    runtime_data = open(RUNTIME_DATA, "rb").read()
    pointers = []
    for off in range(POOL_OFFSET_IN_DATA, min(POOL_OFFSET_IN_DATA + POOL_SCAN_SIZE, len(runtime_data) - 7), 8):
        p = struct.unpack_from("<Q", runtime_data, off)[0]
        if 0x00007FF000000000 <= p <= 0x00007FFFFFFFFFFF:
            pointers.append((off, p))
    print(f"[dmp] {len(pointers)} pool pointers")

    # Read 128 bytes at each unique target, extract ASCII strings
    seen = {}
    for off, p in pointers:
        if p in seen: continue
        buf = read_va(dump_bytes, segs, p, 128)
        if not buf: continue
        strs = ascii_decode(buf)
        seen[p] = strs
    print(f"[dmp] {len(seen)} unique targets, extracting strings")

    # Build master set of unique strings
    all_strings = Counter()
    for strs in seen.values():
        for s in strs:
            all_strings[s] += 1
    print(f"[dmp] {len(all_strings)} unique strings across all pool targets")

    # Pool entry -> primary string (first/longest decoded at that address)
    pool_label = {}
    for p, strs in seen.items():
        if not strs: continue
        # primary = first string, or longest
        primary = max(strs, key=len)
        pool_label[p] = primary

    print(f"[dmp] pool labels resolved: {len(pool_label)}")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# adll Pool — Runtime-Decoded Internal Label Table\n\n")
        fh.write(f"Dump: `{os.path.basename(DUMP)}` ({os.path.getsize(DUMP):,} bytes)\n")
        fh.write(f"Pool pointers: {len(pointers)}\n")
        fh.write(f"Unique target VAs: {len(seen)}\n")
        fh.write(f"Unique ASCII strings extracted: **{len(all_strings)}**\n\n")

        fh.write("## HUGE finding\n\n")
        fh.write("The pool slot values do NOT point to kernel-API jump stubs. They point to **ASCII string literals** — EAC's internal classification/category/event labels. Each `(K, S)` dispatch pair in §5cv resolves to an **internal label**, not an API function pointer.\n\n")

        fh.write("## All unique strings in pool targets (sorted by frequency)\n\n")
        fh.write("| count | string |\n|---:|---|\n")
        for s, c in all_strings.most_common():
            safe = s.replace("|", "\\|").replace("\n", "\\n")[:120]
            fh.write(f"| {c} | `{safe}` |\n")
        fh.write("\n")

        fh.write(f"## Pool pointer → label mapping (first 300 unique targets)\n\n")
        fh.write("| pool target VA | adll canonical RVA | label |\n|---|---|---|\n")
        adll_runtime_base = None
        for m in mdf.modules.modules:
            if "EasyAntiCheat" in (m.name or ""):
                adll_runtime_base = m.baseaddress
                break
        for i, (p, label) in enumerate(list(pool_label.items())[:300]):
            rva = p - adll_runtime_base if adll_runtime_base else 0
            safe = label.replace("|", "\\|")
            fh.write(f"| `0x{p:x}` | `0x{rva:x}` | `{safe}` |\n")
        if len(pool_label) > 300:
            fh.write(f"\n_(...+{len(pool_label)-300} more)_\n")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
