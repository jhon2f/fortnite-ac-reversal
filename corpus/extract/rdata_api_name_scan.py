#!/usr/bin/env python3
"""
rdata_api_name_scan.py - scan every non-executable section of the driver
for Windows kernel API name strings (ANSI + UTF-16LE). If the resolver
uses name strings anywhere, they'll be byte-visible here.
"""
from __future__ import annotations
import os, re, sys
from collections import Counter
import pefile

P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = r"C:\Users\user\Downloads\eac\RDATA_API_NAME_SCAN.md"

# Prefixes that identify Windows kernel-mode API name strings
KERNEL_PREFIXES = [
    "Nt", "Zw", "Mm", "Ps", "Ob", "Ex", "Se", "Io", "Ke", "Hal",
    "Rtl", "Flt", "Fs", "Ldr", "Cm", "Cc", "Wmi", "Pf", "Dbg",
    "ntoskrnl", "ntdll", "fltmgr", "hal.dll", "FLTMGR", "NTOSKRNL",
    "MmGetSystemRoutineAddress", "PsLoadedModuleList",
]

# ASCII strings ≥4 chars
ASCII_RE = re.compile(rb"([A-Za-z_][A-Za-z0-9_@$?]{3,80})\x00")
# UTF-16LE strings ≥4 chars (every ascii byte followed by 0x00)
UTF16_RE = re.compile(rb"((?:[A-Za-z_][\x00][A-Za-z0-9_@$?][\x00]){2,40})\x00\x00")


def main() -> int:
    raw = open(P, "rb").read()
    pe = pefile.PE(P, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase

    # Collect strings from all non-executable sections
    non_exec_sections = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            name = s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
            non_exec_sections.append((s.PointerToRawData,
                                       s.PointerToRawData + s.SizeOfRawData,
                                       base + s.VirtualAddress,
                                       name))

    all_strings = []
    for raw_s, raw_e, va_s, sec_name in non_exec_sections:
        data = raw[raw_s:raw_e]
        # ASCII
        for m in ASCII_RE.finditer(data):
            s = m.group(1).decode("ascii", "ignore")
            off = raw_s + m.start(1)
            va = va_s + (off - raw_s)
            all_strings.append(("ASCII", s, va, off, sec_name))
        # UTF-16LE: match ASCII-alternating-with-null pattern then decode
        for m in UTF16_RE.finditer(data):
            try:
                s = m.group(1).decode("utf-16le")
                off = raw_s + m.start(1)
                va = va_s + (off - raw_s)
                all_strings.append(("UTF-16", s, va, off, sec_name))
            except UnicodeDecodeError:
                pass

    # Match against kernel prefixes
    kernel_hits = []
    for kind, s, va, off, sec in all_strings:
        for prefix in KERNEL_PREFIXES:
            if s.startswith(prefix):
                kernel_hits.append((kind, s, va, off, sec, prefix))
                break

    # Prefix histogram
    prefix_counter = Counter(h[5] for h in kernel_hits)

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# EAC Driver — .rdata API Name String Scan\n\n")
        fh.write(f"Scanned {len(non_exec_sections)} non-exec sections.\n\n")
        fh.write(f"- Total strings extracted (ASCII+UTF16, len>=4): **{len(all_strings)}**\n")
        fh.write(f"- Strings matching Windows kernel API prefixes: **{len(kernel_hits)}**\n\n")

        fh.write("## Prefix histogram\n\n")
        fh.write("| prefix | hits |\n|---|---:|\n")
        for p, c in prefix_counter.most_common():
            fh.write(f"| `{p}` | {c} |\n")
        fh.write("\n")

        fh.write("## First 200 kernel-API-name strings\n\n")
        fh.write("| # | kind | VA | section | name |\n|---:|---|---|---|---|\n")
        for i, (kind, s, va, off, sec, _pfx) in enumerate(kernel_hits[:200]):
            safe = s.replace("|", "\\|").replace("\n", "")[:80]
            fh.write(f"| {i+1} | {kind} | `0x{va:x}` | `{sec}` | `{safe}` |\n")
        if len(kernel_hits) > 200:
            fh.write(f"\n_(...+{len(kernel_hits)-200} more kernel-name hits)_\n")
        fh.write("\n")

        # Sample of non-kernel-API strings (sanity check)
        other = [(k,s,v,o,sec) for k,s,v,o,sec in all_strings if not any(s.startswith(p) for p in KERNEL_PREFIXES)]
        fh.write(f"## Sample of OTHER strings (first 30, for sanity)\n\n")
        for k,s,v,o,sec in other[:30]:
            safe = s.replace("|", "\\|").replace("\n", "")[:80]
            fh.write(f"- {k} `{sec}` `0x{v:x}` `{safe}`\n")

    pe.close()
    print(f"total strings: {len(all_strings)}, kernel-api-name hits: {len(kernel_hits)}, wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
