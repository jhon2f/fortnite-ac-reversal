#!/usr/bin/env python3
"""
blob_api_scan.py - scan the 34 MB "handler blob" at 0x46A616..0x2692400
for kernel API name strings (ANSI + UTF-16LE). Also byte-grep "Selkie"
across every EAC PE.
"""
from __future__ import annotations
import os, re, sys
from collections import Counter

DRIVER = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
PES = {
    "driver":   DRIVER,
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT = r"C:\Users\user\Downloads\eac\BLOB_API_SCAN.md"

BLOB_START = 0x46A616
BLOB_END = 0x2692400

KERNEL_PREFIXES = [
    "Nt", "Zw", "Mm", "Ps", "Ob", "Ex", "Se", "Io", "Ke", "Hal",
    "Rtl", "Flt", "Fs", "Ldr", "Cm", "Cc", "Wmi", "Pf", "Dbg",
    "MmGetSystemRoutineAddress", "PsLoadedModuleList",
    "ntoskrnl", "ntdll", "fltmgr", "hal",
]

ASCII_RE = re.compile(rb"([A-Za-z_][A-Za-z0-9_@$?]{3,80})\x00")
UTF16_RE = re.compile(rb"((?:[A-Za-z_][\x00][A-Za-z0-9_@$?][\x00]){2,40})\x00\x00")


def scan_bytes(data: bytes, base_off: int):
    results = []
    for m in ASCII_RE.finditer(data):
        s = m.group(1).decode("ascii", "ignore")
        results.append(("ASCII", s, base_off + m.start(1)))
    for m in UTF16_RE.finditer(data):
        try:
            s = m.group(1).decode("utf-16le")
            results.append(("UTF-16", s, base_off + m.start(1)))
        except UnicodeDecodeError:
            pass
    return results


def main() -> int:
    raw = open(DRIVER, "rb").read()
    blob = raw[BLOB_START:BLOB_END]
    print(f"blob: {len(blob):,} bytes ({BLOB_START:#x}..{BLOB_END:#x})")

    strings = scan_bytes(blob, BLOB_START)
    print(f"total strings in blob: {len(strings)}")

    kernel_hits = []
    for kind, s, off in strings:
        for pfx in KERNEL_PREFIXES:
            if s.startswith(pfx):
                kernel_hits.append((kind, s, off, pfx))
                break
    print(f"kernel-api-prefix hits: {len(kernel_hits)}")

    pfx_counter = Counter(h[3] for h in kernel_hits)

    # Byte-grep Selkie cross-module
    selkie_hits = {}
    for name, path in PES.items():
        if not os.path.exists(path): continue
        b = open(path, "rb").read()
        offs = []
        start = 0
        while True:
            p = b.find(b"Selkie", start)
            if p < 0: break
            offs.append(p)
            start = p + 1
        selkie_hits[name] = offs

    # Also byte-grep common EAC/Epic internal codenames
    codename_hits = {}
    for codename in ["Selkie", "Kraken", "Hydra", "Theia", "Argus", "Cerberus", "Aegis", "Phoenix", "Siren", "Nyx"]:
        total = 0
        per_pe = {}
        for name, path in PES.items():
            if not os.path.exists(path): continue
            b = open(path, "rb").read()
            c = b.count(codename.encode("ascii"))
            total += c
            per_pe[name] = c
        if total > 0:
            codename_hits[codename] = (total, per_pe)

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# EAC Driver — 34 MB Handler Blob API Name Scan + Codename Grep\n\n")
        fh.write(f"## Blob stats\n\n")
        fh.write(f"- Range: `0x{BLOB_START:x}..0x{BLOB_END:x}` ({len(blob):,} bytes = {len(blob)/1024/1024:.2f} MB)\n")
        fh.write(f"- Total ASCII/UTF-16 strings in blob: **{len(strings)}**\n")
        fh.write(f"- Kernel-API-prefix hits: **{len(kernel_hits)}**\n\n")

        fh.write("## Prefix histogram\n\n")
        fh.write("| prefix | hits |\n|---|---:|\n")
        for p, c in pfx_counter.most_common():
            fh.write(f"| `{p}` | {c} |\n")
        fh.write("\n")

        fh.write("## First 100 kernel-API-name strings\n\n")
        fh.write("| # | kind | file offset | name |\n|---:|---|---|---|\n")
        for i, (kind, s, off, _pfx) in enumerate(kernel_hits[:100]):
            safe = s.replace("|", "\\|")[:80]
            fh.write(f"| {i+1} | {kind} | `0x{off:x}` | `{safe}` |\n")
        if len(kernel_hits) > 100:
            fh.write(f"\n_(...+{len(kernel_hits)-100} more)_\n")
        fh.write("\n")

        fh.write("## `Selkie` cross-module byte-grep\n\n")
        fh.write("| PE | occurrences | first file offsets |\n|---|---:|---|\n")
        for name, offs in selkie_hits.items():
            first = ", ".join(f"`0x{o:x}`" for o in offs[:3])
            fh.write(f"| {name} | {len(offs)} | {first or '(none)'} |\n")
        fh.write("\n")

        fh.write("## Other candidate EAC/Epic internal codenames\n\n")
        fh.write("| codename | total | distribution |\n|---|---:|---|\n")
        for cn, (tot, per) in codename_hits.items():
            dist = ", ".join(f"{k}={v}" for k, v in per.items() if v > 0)
            fh.write(f"| `{cn}` | {tot} | {dist} |\n")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
