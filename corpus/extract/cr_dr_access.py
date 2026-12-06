#!/usr/bin/env python3
"""
cr_dr_access.py — enumerate every `mov cr?, reg` / `mov reg, cr?` /
`mov dr?, reg` / `mov reg, dr?` instruction in every PE.  These are
ring-0 privileged operations.  CR0/CR4 control paging/SMEP/UMIP;
CR3 controls PDBR; DR0-DR7 are debug registers.

Output: CR_DR_ACCESS.md
"""

from __future__ import annotations

import os
import sys
import time
from collections import Counter
from typing import Any, Dict, List

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_MODE_32

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
PE_MODE = {"svc": CS_MODE_32}
OUT_MD = os.path.join(EACDIR, "CR_DR_ACCESS.md")

IMAGE_SCN_MEM_EXECUTE = 0x20000000


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        print(f"[crdr] {b}...", flush=True)
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        mode = PE_MODE.get(b, CS_MODE_64)
        md = Cs(CS_ARCH_X86, mode)
        md.detail = False
        cr_reads: List[Dict[str, Any]] = []
        cr_writes: List[Dict[str, Any]] = []
        dr_reads: List[Dict[str, Any]] = []
        dr_writes: List[Dict[str, Any]] = []
        for s in pe.sections:
            if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
                continue
            va_s = base + s.VirtualAddress
            sz = min(s.SizeOfRawData, len(raw) - s.PointerToRawData)
            if sz <= 0: continue
            data = raw[s.PointerToRawData:s.PointerToRawData + sz]
            for i in md.disasm(data, va_s):
                if i.mnemonic != "mov":
                    continue
                ops = i.op_str.strip()
                # dest, src
                parts = [p.strip() for p in ops.split(",", 1)]
                if len(parts) != 2:
                    continue
                dst, src = parts
                # mov <reg>, cr?  or mov cr?, <reg>
                if src.startswith("cr") and src[2:].isdigit():
                    cr_reads.append({"va": i.address, "op": ops, "cr": src})
                elif dst.startswith("cr") and dst[2:].isdigit():
                    cr_writes.append({"va": i.address, "op": ops, "cr": dst})
                elif src.startswith("dr") and src[2:].isdigit():
                    dr_reads.append({"va": i.address, "op": ops, "dr": src})
                elif dst.startswith("dr") and dst[2:].isdigit():
                    dr_writes.append({"va": i.address, "op": ops, "dr": dst})
        reports.append({
            "binary": b,
            "cr_reads": cr_reads, "cr_writes": cr_writes,
            "dr_reads": dr_reads, "dr_writes": dr_writes,
        })
        print(f"[crdr]   {b}: cr_r={len(cr_reads)}  cr_w={len(cr_writes)}  dr_r={len(dr_reads)}  dr_w={len(dr_writes)}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every CR / DR Register Access\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every `mov cr?, reg` / `mov reg, cr?` / `mov dr?, reg` / "
                 "`mov reg, dr?` instruction across every PE.  These are "
                 "ring-0 privileged instructions.  Presence in a user-mode PE "
                 "(bdll, adll, launcher, eossdk) indicates misalignment by "
                 "linear-sweep (false positives in VMP code) OR a legitimate "
                 "privileged entry site from kernel-shellcode-staging.\n\n")
        fh.write("## Summary\n\n")
        fh.write("| binary | cr_read | cr_write | dr_read | dr_write |\n")
        fh.write("|---|---:|---:|---:|---:|\n")
        for r in reports:
            fh.write(f"| {r['binary']} | {len(r['cr_reads'])} | {len(r['cr_writes'])} | "
                     f"{len(r['dr_reads'])} | {len(r['dr_writes'])} |\n")
        fh.write("\n")
        for r in reports:
            total = len(r['cr_reads']) + len(r['cr_writes']) + len(r['dr_reads']) + len(r['dr_writes'])
            if total == 0:
                continue
            fh.write(f"## {r['binary']}\n\n")
            for (lst, label) in ((r['cr_reads'], "CR READS"), (r['cr_writes'], "CR WRITES"),
                                 (r['dr_reads'], "DR READS"), (r['dr_writes'], "DR WRITES")):
                if not lst:
                    continue
                reg_counter = Counter(e.get("cr") or e.get("dr") for e in lst)
                fh.write(f"### {label} — {len(lst)} total\n\n")
                fh.write("| register | count |\n|---|---:|\n")
                for reg, cnt in reg_counter.most_common():
                    fh.write(f"| `{reg}` | {cnt} |\n")
                fh.write("\n**Sample sites (first 10):**\n\n")
                fh.write("| VA | op |\n|---|---|\n")
                for e in lst[:10]:
                    fh.write(f"| `0x{e['va']:x}` | `{e['op']}` |\n")
                fh.write("\n")
    print(f"[crdr] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
