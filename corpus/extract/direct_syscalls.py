#!/usr/bin/env python3
"""
direct_syscalls.py — byte-pattern scan for `B8 XX XX XX XX ... 0F 05`
(mov eax,imm32; small gap; syscall) across every PE.  The §5ag finding
was 96.6% register-set SSN; this script finds the rare direct ones.
"""

from __future__ import annotations

import os, re, sys, time
from collections import Counter
from typing import Any, Dict, List
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "DIRECT_SYSCALLS.md")

# Pattern: b8 SSN(4 bytes LE) 4c 8b d1 0f 05  → mov eax,SSN; mov r10,rcx; syscall (the Hell's Gate pattern)
# Also simpler: b8 SSN(4) 0f 05
HELLGATE = re.compile(rb"\xb8(.{4})\x4c\x8b\xd1\x0f\x05", re.DOTALL)
PLAIN    = re.compile(rb"\xb8(.{4})\x0f\x05", re.DOTALL)

# Windows 10/11 x64 SSN ranges: 0-0x300 typical
# Known common SSNs (approximate for 22H2)
KNOWN_SSNS = {
    0x18: "NtAllocateVirtualMemory",
    0x19: "NtQueryInformationProcess",
    0x1F: "NtCreateFile",
    0x50: "NtWriteVirtualMemory",
    0x3F: "NtReadVirtualMemory",
    0x55: "NtOpenProcess",
    0x57: "NtOpenThread",
    0x36: "NtQuerySystemInformation",
    0x50: "NtWriteVirtualMemory",
}


def main() -> int:
    t0 = time.time()
    rows: List[Dict[str, Any]] = []
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    import struct
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        pe = pefile.PE(p, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        secs = []
        for s in pe.sections:
            va_s = base + s.VirtualAddress
            if s.Characteristics & IMAGE_SCN_MEM_EXECUTE:
                secs.append((va_s, va_s + s.SizeOfRawData, s.PointerToRawData))
        def off_to_va(off):
            for va_s, va_e, raw_off in secs:
                if raw_off <= off < raw_off + (va_e - va_s):
                    return va_s + (off - raw_off)
            return 0

        hg_hits = []
        for m in HELLGATE.finditer(raw):
            ssn = struct.unpack("<I", m.group(1))[0]
            va = off_to_va(m.start())
            if va and 0 < ssn < 0x500:
                hg_hits.append({"va": va, "ssn": ssn, "pattern": "hellgate"})
        plain_hits = []
        for m in PLAIN.finditer(raw):
            ssn = struct.unpack("<I", m.group(1))[0]
            va = off_to_va(m.start())
            if va and 0 < ssn < 0x500:
                # Exclude overlap with hellgate
                if any(h["va"] == va for h in hg_hits):
                    continue
                plain_hits.append({"va": va, "ssn": ssn, "pattern": "plain"})
        rows.append({"binary": b, "hg": hg_hits, "plain": plain_hits})
        print(f"[dsc] {b}: {len(hg_hits)} hellgate + {len(plain_hits)} plain direct syscalls", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Direct-Syscall (Hell's Gate / plain) Byte-Pattern Scan\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-pattern scan for direct syscalls with static SSN:\n\n")
        fh.write("- **Hellgate**: `b8 <SSN32> 4c 8b d1 0f 05` = `mov eax, SSN; mov r10, rcx; syscall`\n")
        fh.write("- **Plain**:   `b8 <SSN32> 0f 05` = `mov eax, SSN; syscall`\n\n")
        fh.write("| binary | hellgate | plain | total direct-SSN sites |\n|---|---:|---:|---:|\n")
        gt = 0
        for r in rows:
            n = len(r["hg"]) + len(r["plain"])
            gt += n
            fh.write(f"| {r['binary']} | {len(r['hg'])} | {len(r['plain'])} | {n} |\n")
        fh.write(f"| **TOTAL** | — | — | **{gt}** |\n\n")

        for r in rows:
            all_hits = r["hg"] + r["plain"]
            if not all_hits: continue
            fh.write(f"## {r['binary']} — {len(all_hits)} direct-SSN sites\n\n")
            ssn_counter = Counter(h["ssn"] for h in all_hits)
            fh.write(f"### SSN frequency\n\n")
            fh.write("| SSN | count | known API hint (Win10/11 approx) |\n|---|---:|---|\n")
            for ssn, cnt in ssn_counter.most_common(30):
                hint = KNOWN_SSNS.get(ssn, "")
                fh.write(f"| `0x{ssn:x}` | {cnt} | {hint} |\n")
            fh.write(f"\n### First 10 sites\n\n")
            fh.write("| VA | SSN | pattern |\n|---|---|---|\n")
            for h in all_hits[:10]:
                fh.write(f"| `0x{h['va']:x}` | `0x{h['ssn']:x}` | {h['pattern']} |\n")
            fh.write("\n")

    print(f"[dsc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
