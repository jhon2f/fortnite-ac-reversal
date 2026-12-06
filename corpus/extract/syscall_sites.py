#!/usr/bin/env python3
"""
syscall_sites.py — for every `syscall` instruction in every PE, capstone-
decode ±16 instructions and record the `mov eax, <SSN>` preceding it (if
any).  That resolves the syscall number used at each site.

Output: SYSCALL_SITES.md
"""

from __future__ import annotations

import os
import re
import sys
import time
from typing import Any, Dict, List, Tuple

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
}
PE_MODE = CS_MODE_64
OUT_MD = os.path.join(EACDIR, "SYSCALL_SITES.md")

# Short map of famous Windows 10/11 SSNs (approximate — differs by build)
# Just a reference for the top common ones; final mapping is Sam's build.
COMMON_SSNS_HINT = {
    0x55: "NtOpenProcess?",
    0x57: "NtOpenThread?",
    0x18: "NtAllocateVirtualMemory?",
    0x3A: "NtWriteVirtualMemory?",
    0x3F: "NtReadVirtualMemory?",
    0x50: "NtClose?",
}


def enumerate_syscalls(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    sites: List[Dict[str, Any]] = []
    # Find every `0f 05` (syscall) in exec sections, then decode backwards
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = base + s.VirtualAddress
        off = s.PointerToRawData
        size = min(s.SizeOfRawData, len(raw) - off)
        if size <= 0:
            continue
        data = raw[off:off + size]
        start = 0
        while True:
            pos = data.find(b"\x0f\x05", start)
            if pos < 0:
                break
            syscall_va = va_s + pos
            start = pos + 1
            # Grab ±64 bytes context and decode from va_s + (pos-64)
            pre_pad = min(pos, 64)
            ctx_data = data[pos-pre_pad:pos+8]
            insns = []
            for i in md.disasm(ctx_data, syscall_va - pre_pad):
                insns.append((i.address, i.mnemonic, i.op_str))
                if i.address >= syscall_va:
                    break
            # Find most recent `mov eax, <imm32>` or `mov rax, <imm32>`
            ssn = None
            for va_i, mnem, ops in reversed(insns):
                if va_i >= syscall_va:
                    continue
                if mnem == "mov" and ops.startswith("eax, 0x"):
                    m = re.match(r"eax, 0x([0-9a-f]+)", ops)
                    if m:
                        try:
                            ssn = int(m.group(1), 16)
                            break
                        except ValueError:
                            pass
                if mnem == "mov" and ops.startswith("rax, 0x"):
                    m = re.match(r"rax, 0x([0-9a-f]+)", ops)
                    if m:
                        try:
                            ssn = int(m.group(1), 16)
                            break
                        except ValueError:
                            pass
                if mnem == "mov" and ops.startswith("eax, "):
                    # `mov eax, r11d` style — SSN is runtime-computed via register
                    break
            sites.append({
                "va": syscall_va,
                "ssn": ssn,
                "context_tail": [(va, mn, ops) for va, mn, ops in insns[-6:]],
            })
    return {"binary": binary, "sites": sites}


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        r = enumerate_syscalls(b, p)
        reports.append(r)
        resolved = sum(1 for s in r["sites"] if s["ssn"] is not None)
        print(f"[sys] {b}: {len(r['sites'])} syscall sites, {resolved} resolved to SSN", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every SYSCALL Site — byte-decoded + SSN resolved\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every `0f 05` (syscall) byte sequence in every PE's exec "
                 "sections, capstone-decoded ±16 instructions and extracted "
                 "the preceding `mov eax, <SSN>` that sets the syscall number.\n\n")
        fh.write("## Summary\n\n")
        fh.write("| binary | syscall sites | SSN resolved | SSN unknown (register-set) |\n")
        fh.write("|---|---:|---:|---:|\n")
        for r in reports:
            resolved = sum(1 for s in r["sites"] if s["ssn"] is not None)
            unresolved = len(r["sites"]) - resolved
            fh.write(f"| {r['binary']} | {len(r['sites']):,} | {resolved:,} | {unresolved:,} |\n")
        fh.write("\n")

        # SSN frequency per binary
        for r in reports:
            if not r["sites"]:
                continue
            fh.write(f"## {r['binary']}\n\n")
            from collections import Counter
            ssn_counter: Counter = Counter()
            for s in r["sites"]:
                if s["ssn"] is not None:
                    ssn_counter[s["ssn"]] += 1
            fh.write(f"### Top-20 most-frequent SSN values\n\n")
            fh.write("| SSN | count | likely Windows API hint |\n|---|---:|---|\n")
            for ssn, cnt in ssn_counter.most_common(20):
                hint = COMMON_SSNS_HINT.get(ssn, "")
                fh.write(f"| `0x{ssn:x}` | {cnt} | {hint} |\n")
            fh.write("\n")
            fh.write(f"### First 10 syscall sites (byte-verified context)\n\n")
            for i, s in enumerate(r["sites"][:10]):
                fh.write(f"**Site {i+1}: `0x{s['va']:x}`** — SSN = `{'0x%x' % s['ssn'] if s['ssn'] is not None else 'runtime'}`\n\n")
                fh.write("```asm\n")
                for va, mn, ops in s["context_tail"]:
                    fh.write(f"  {va:#x}: {mn} {ops}\n")
                fh.write("```\n\n")
    print(f"[sys] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
