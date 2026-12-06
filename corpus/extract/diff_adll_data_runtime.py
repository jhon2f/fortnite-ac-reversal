#!/usr/bin/env python3
"""
diff_adll_data_runtime.py - byte-diff adll's STATIC .data section (from
the on-disk PE) vs its RUNTIME capture (dumps/adll__data_runtime.bin).
The DIFFERENCES are bytes VMP wrote at runtime — the resolver pool values,
decrypted handlers, and other populated-at-manual-map state.
"""
from __future__ import annotations
import os, sys, struct
from collections import Counter
import pefile

ADLL = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
RUNTIME_DATA = r"C:\Users\user\Downloads\eac\tools\dumps\adll__data_runtime.bin"
OUT = r"C:\Users\user\Downloads\eac\DIFF_ADLL_DATA_RUNTIME.md"


def main() -> int:
    static_raw = open(ADLL, "rb").read()
    pe = pefile.PE(ADLL, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase

    # Find .data section
    data_sec = None
    for s in pe.sections:
        if s.Name.startswith(b".data"):
            data_sec = s
            break
    if not data_sec:
        print("ERROR: no .data section"); return 1
    static_data = static_raw[data_sec.PointerToRawData:data_sec.PointerToRawData + data_sec.SizeOfRawData]
    static_va = base + data_sec.VirtualAddress
    virt_size = data_sec.Misc_VirtualSize

    # Pad static_data up to virt_size (bss)
    if len(static_data) < virt_size:
        static_data = static_data + b"\x00" * (virt_size - len(static_data))

    runtime_data = open(RUNTIME_DATA, "rb").read()

    min_len = min(len(static_data), len(runtime_data))
    print(f"static .data size: {len(static_data):,}, runtime size: {len(runtime_data):,}, comparing {min_len:,} bytes")

    # Diff in 64-bit chunks
    changed_qwords = []
    for off in range(0, min_len - 7, 8):
        s = struct.unpack_from("<Q", static_data, off)[0]
        r = struct.unpack_from("<Q", runtime_data, off)[0]
        if s != r:
            changed_qwords.append((off, s, r))

    print(f"changed 8-byte qwords: {len(changed_qwords):,}")

    # Classify runtime values: do they look like code pointers (user-mode: 0x7fxx.../0x1xxx.../0x180xxxxxx)?
    kinds = Counter()
    pointer_hits = []
    for off, s, r in changed_qwords:
        if r == 0:
            kinds["ZEROED"] += 1
        elif 0x00007FF000000000 <= r <= 0x00007FFFFFFFFFFF:
            kinds["user-space hi (kernel32/ntdll range)"] += 1
            pointer_hits.append((off, r, "usermode_hi"))
        elif 0x0000000180000000 <= r <= 0x0000000181FFFFFF:
            kinds["adll range (0x180000000-0x182xxxxxx)"] += 1
            pointer_hits.append((off, r, "adll"))
        elif 0x0000000140000000 <= r <= 0x0000000141FFFFFF:
            kinds["driver range (0x140xxxxxx)"] += 1
            pointer_hits.append((off, r, "driver"))
        elif 0x0000000000400000 <= r <= 0x0000000020000000:
            kinds["standard-base-image (0x400000-0x20M)"] += 1
        elif r < 0x1000:
            kinds["small-integer"] += 1
        elif r & 0xFFFF0000FFFF0000 == 0:
            kinds["low-dword only"] += 1
        else:
            kinds["other"] += 1

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# adll — static .data vs runtime dump byte-diff\n\n")
        fh.write(f"Static `.data` size: {len(static_data):,} bytes (padded from "
                 f"{data_sec.SizeOfRawData:,} raw + bss to {virt_size:,} virt)\n")
        fh.write(f"Runtime dump size: {len(runtime_data):,} bytes\n")
        fh.write(f"Static `.data` VA: `0x{static_va:x}`\n\n")
        fh.write(f"**Changed 8-byte qwords**: {len(changed_qwords):,} "
                 f"({len(changed_qwords)*8*100//min_len}% of {min_len} bytes)\n\n")

        fh.write("## Classification of runtime-written values\n\n")
        fh.write("| kind | count |\n|---|---:|\n")
        for k, c in kinds.most_common():
            fh.write(f"| {k} | {c:,} |\n")
        fh.write("\n")

        fh.write(f"## First 100 CODE-POINTER-SHAPED runtime writes\n\n")
        fh.write("| off in .data | runtime VA | kind |\n|---|---|---|\n")
        for off, r, kind in pointer_hits[:100]:
            lv_va = static_va + off
            fh.write(f"| `0x{off:x}` (VA `0x{lv_va:x}`) | `0x{r:x}` | {kind} |\n")
        if len(pointer_hits) > 100:
            fh.write(f"\n_(...+{len(pointer_hits)-100} more pointer writes)_\n")
        fh.write("\n")

    pe.close()
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
