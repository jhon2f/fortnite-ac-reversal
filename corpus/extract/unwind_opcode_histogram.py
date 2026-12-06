#!/usr/bin/env python3
"""
unwind_opcode_histogram.py - decode every .pdata RUNTIME_FUNCTION's
UNWIND_INFO and build a byte-level opcode-use histogram per PE.
Reveals calling conventions, stack frame shapes, and FP register use.
"""

from __future__ import annotations

import os, struct, sys, time
from collections import Counter
from typing import Dict
import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    # svc is 32-bit, no .pdata
}
OUT_MD = os.path.join(EACDIR, "UNWIND_OPCODE_HISTOGRAM.md")

UWOP_NAMES = {
    0: "PUSH_NONVOL",
    1: "ALLOC_LARGE",
    2: "ALLOC_SMALL",
    3: "SET_FPREG",
    4: "SAVE_NONVOL",
    5: "SAVE_NONVOL_FAR",
    6: "EPILOG",       # Officially UWOP_SAVE_XMM in UNW_VERSION 1; UWOP_EPILOG in v2
    7: "SPARE_CODE",
    8: "SAVE_XMM128",
    9: "SAVE_XMM128_FAR",
    10: "PUSH_MACHFRAME",
}

REG_NAMES = ["RAX", "RCX", "RDX", "RBX", "RSP", "RBP", "RSI", "RDI",
             "R8", "R9", "R10", "R11", "R12", "R13", "R14", "R15"]


def rva_to_offset(pe: pefile.PE, rva: int) -> int:
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def main() -> int:
    t0 = time.time()
    results = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]
        ])

        opcode_hist = Counter()
        reg_saved_hist = Counter()
        frame_sizes = Counter()
        total_funcs = 0
        chained = 0
        with_handler = 0
        version_hist = Counter()
        flag_hist = Counter()

        if hasattr(pe, "DIRECTORY_ENTRY_EXCEPTION"):
            for rf in pe.DIRECTORY_ENTRY_EXCEPTION:
                total_funcs += 1
                uinfo_rva = rf.struct.UnwindData
                uinfo_off = rva_to_offset(pe, uinfo_rva)
                if uinfo_off < 0 or uinfo_off + 4 > len(raw): continue
                ver_flags = raw[uinfo_off]
                version = ver_flags & 0x7
                flags = (ver_flags >> 3) & 0x1F
                prolog_size = raw[uinfo_off + 1]
                count_of_codes = raw[uinfo_off + 2]
                frame_reg_offs = raw[uinfo_off + 3]
                version_hist[version] += 1
                flag_hist[flags] += 1

                if flags & 0x4:  # UNW_FLAG_CHAININFO
                    chained += 1
                if flags & 0x3:  # UNW_FLAG_EHANDLER | UNW_FLAG_UHANDLER
                    with_handler += 1

                # Compute total prologue stack allocation from codes
                total_alloc = 0
                i = 0
                while i < count_of_codes:
                    base = uinfo_off + 4 + i*2
                    if base + 2 > len(raw): break
                    opcode = raw[base + 1] & 0xF
                    op_info = (raw[base + 1] >> 4) & 0xF
                    opcode_hist[opcode] += 1
                    if opcode == 0:  # PUSH_NONVOL
                        if op_info < 16:
                            reg_saved_hist[REG_NAMES[op_info]] += 1
                        total_alloc += 8
                    elif opcode == 2:  # ALLOC_SMALL
                        total_alloc += (op_info + 1) * 8
                    elif opcode == 1:  # ALLOC_LARGE
                        if op_info == 0:
                            if base + 4 <= len(raw):
                                sz = struct.unpack_from("<H", raw, base + 2)[0] * 8
                                total_alloc += sz
                                i += 1
                        else:
                            if base + 6 <= len(raw):
                                sz = struct.unpack_from("<I", raw, base + 2)[0]
                                total_alloc += sz
                                i += 2
                    elif opcode in (4, 8):  # SAVE_NONVOL / SAVE_XMM128
                        i += 1
                    elif opcode in (5, 9):  # SAVE_NONVOL_FAR / SAVE_XMM128_FAR
                        i += 2
                    i += 1

                # Round to common-size bucket
                if total_alloc == 0:
                    frame_sizes["0"] += 1
                elif total_alloc <= 32:
                    frame_sizes["<=32"] += 1
                elif total_alloc <= 64:
                    frame_sizes["<=64"] += 1
                elif total_alloc <= 128:
                    frame_sizes["<=128"] += 1
                elif total_alloc <= 256:
                    frame_sizes["<=256"] += 1
                elif total_alloc <= 512:
                    frame_sizes["<=512"] += 1
                elif total_alloc <= 1024:
                    frame_sizes["<=1024"] += 1
                else:
                    frame_sizes[">1024"] += 1

        pe.close()
        results[b] = {
            "total_funcs": total_funcs,
            "opcode_hist": dict(opcode_hist),
            "reg_saved_hist": dict(reg_saved_hist),
            "frame_sizes": dict(frame_sizes),
            "chained": chained,
            "with_handler": with_handler,
            "version_hist": dict(version_hist),
            "flag_hist": dict(flag_hist),
        }
        print(f"[uw] {b}: {total_funcs} RUNTIME_FUNCTIONs, "
              f"{sum(opcode_hist.values())} unwind opcodes", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC .pdata UNWIND_INFO Opcode Histogram\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-decoded UNWIND_INFO + UNWIND_CODE streams across every "
                 "RUNTIME_FUNCTION entry.\n\n")

        fh.write("## Overview\n\n")
        fh.write("| binary | total funcs | chained | with handler | unwind opcodes |\n")
        fh.write("|---|---:|---:|---:|---:|\n")
        for b in PE_PATHS:
            r = results[b]
            tot_op = sum(r["opcode_hist"].values())
            fh.write(f"| {b} | {r['total_funcs']:,} | {r['chained']:,} | "
                     f"{r['with_handler']:,} | {tot_op:,} |\n")
        fh.write("\n")

        fh.write("## UNWIND_CODE opcode frequency\n\n")
        fh.write("| opcode | ")
        fh.write(" | ".join(PE_PATHS.keys()) + " |\n")
        fh.write("|---|" + "---:|"*len(PE_PATHS) + "\n")
        for op, name in UWOP_NAMES.items():
            row = []
            for b in PE_PATHS:
                v = results[b]["opcode_hist"].get(op, 0)
                row.append(f"{v:,}")
            fh.write(f"| {op} {name} | " + " | ".join(row) + " |\n")
        fh.write("\n")

        fh.write("## PUSH_NONVOL register-save distribution\n\n")
        fh.write("| register | " + " | ".join(PE_PATHS.keys()) + " |\n")
        fh.write("|---|" + "---:|"*len(PE_PATHS) + "\n")
        for r in REG_NAMES:
            if r in ("RAX","RCX","RDX","R8","R9","R10","R11","RSP"): continue  # Volatile
            row = []
            for b in PE_PATHS:
                v = results[b]["reg_saved_hist"].get(r, 0)
                row.append(f"{v:,}")
            fh.write(f"| {r} | " + " | ".join(row) + " |\n")
        fh.write("\n")

        fh.write("## Prologue stack-allocation distribution\n\n")
        buckets = ["0", "<=32", "<=64", "<=128", "<=256", "<=512", "<=1024", ">1024"]
        fh.write("| size | " + " | ".join(PE_PATHS.keys()) + " |\n")
        fh.write("|---|" + "---:|"*len(PE_PATHS) + "\n")
        for sz in buckets:
            row = []
            for b in PE_PATHS:
                v = results[b]["frame_sizes"].get(sz, 0)
                row.append(f"{v:,}")
            fh.write(f"| {sz} | " + " | ".join(row) + " |\n")
        fh.write("\n")

        fh.write("## UNWIND_INFO version + flag distribution\n\n")
        fh.write("Flags: 0x1=EHANDLER, 0x2=UHANDLER, 0x4=CHAININFO\n\n")
        for b in PE_PATHS:
            r = results[b]
            fh.write(f"### {b}\n\n")
            fh.write("version counts: " + ", ".join(f"v{v}={c}" for v, c in sorted(r["version_hist"].items())) + "\n\n")
            fh.write("flag counts: " + ", ".join(f"0x{f:02x}={c}" for f, c in sorted(r["flag_hist"].items())) + "\n\n")

    print(f"[uw] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
