#!/usr/bin/env python3
"""
blacklist_strings.py — byte-grep every EAC PE for known cheat-tool,
VM-product, and debugger product strings.  Shows where EAC embeds them.
"""

from __future__ import annotations

import os, sys, time
from typing import Any, Dict, List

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
OUT_MD = os.path.join(EACDIR, "BLACKLIST_STRINGS.md")

# Each entry = (category, string).  Byte-grep both ASCII and UTF-16LE.
NEEDLES = [
    ("cheat-engine",      "Cheat Engine"),
    ("cheat-engine",      "cheatengine"),
    ("cheat-engine",      "CheatEngine"),
    ("process-hacker",    "Process Hacker"),
    ("process-hacker",    "ProcessHacker"),
    ("x64dbg",            "x64dbg"),
    ("x64dbg",            "x32dbg"),
    ("ollydbg",           "OllyDbg"),
    ("windbg",            "WinDbg"),
    ("ida-pro",           "IDA Pro"),
    ("ida-pro",           "ida64"),
    ("vmware",            "VMware"),
    ("vmware",            "vmware"),
    ("virtualbox",        "VirtualBox"),
    ("virtualbox",        "VBoxGuest"),
    ("virtualbox",        "VBoxMouse"),
    ("hyperv",            "Hyper-V"),
    ("hyperv",            "HyperV"),
    ("hyperv",            "vmbus"),
    ("qemu",              "QEMU"),
    ("qemu",              "qemu"),
    ("sandboxie",         "Sandboxie"),
    ("sandboxie",         "SbieDll"),
    ("wine",              "WINEHOMEDIR"),
    ("wine",              "WINE_HOST_HOME"),
    ("proton",            "Proton"),
    ("steamos",           "SteamOS"),
    ("steam",             "Steam"),
    ("rwdrv",             "RWDrv"),
    ("windivert",         "WinDivert"),
    ("hidetoolz",         "HideToolz"),
    ("pchunter",          "PCHunter"),
    ("gh",                "Global Hack"),
    ("mhp2",              "MyhProt2"),
    ("xenos",             "Xenos Injector"),
    ("livekd",            "LiveKD"),
    ("winpmem",           "WinPmem"),
    ("echoac",            "EchoAC"),
    ("acebase",           "ACE-BASE"),
    ("battleye",          "BattlEye"),
    ("vermouth",          "Vermouth"),
    ("virtualhardwares",  "VirtualHardwares"),
    ("iuebesks",          "Iuebesks"),
    ("cpuz",              "CPU-Z"),
    ("kernel-mode-hacks", "KmdfHwRedirects"),
    ("api-redirector",    "ApiRedirector"),
    ("efi-memory-hack",   "EfiMemoryHack"),
    ("directhid",         "DirectHid"),
    ("kernel-driver",     "ntoskrnl"),
    ("kernel-driver",     "hvix64"),
    ("kernel-driver",     "hvax64"),
    ("kernel-driver",     "securekernel"),
    ("fltmgr",            "FLTMGR"),
    ("wdm",               "KeStackAttachProcess"),
    ("wdm",               "NtQueryInformationProcess"),
    ("wdm",               "PsLookupProcess"),
]


def main() -> int:
    t0 = time.time()
    rows = []
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        for cat, needle in NEEDLES:
            narrow = needle.encode("latin-1", errors="ignore")
            wide = needle.encode("utf-16-le", errors="ignore")
            narrow_count = 0
            wide_count = 0
            if narrow:
                start = 0
                while True:
                    pos = raw.find(narrow, start)
                    if pos < 0: break
                    narrow_count += 1
                    start = pos + 1
            if wide:
                start = 0
                while True:
                    pos = raw.find(wide, start)
                    if pos < 0: break
                    wide_count += 1
                    start = pos + 1
            if narrow_count + wide_count > 0:
                rows.append({"binary": b, "cat": cat, "needle": needle,
                             "ascii": narrow_count, "utf16": wide_count})
        print(f"[bl] {b}: scanned {len(NEEDLES)} needles", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Blacklisted-String Byte-Grep\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep for known cheat / VM / debugger / exploit product "
                 "names in every EAC PE.  Both ASCII and UTF-16LE scanned.\n\n")
        # Group by PE
        from collections import defaultdict
        by_bin: Dict[str, List[Any]] = defaultdict(list)
        for r in rows:
            by_bin[r["binary"]].append(r)
        fh.write("## Hits per PE\n\n")
        for b in sorted(by_bin.keys()):
            fh.write(f"### {b} — {len(by_bin[b])} needle matches\n\n")
            fh.write("| category | needle | ASCII count | UTF-16 count |\n|---|---|---:|---:|\n")
            for r in sorted(by_bin[b], key=lambda r: (r['cat'], r['needle'])):
                fh.write(f"| {r['cat']} | `{r['needle']}` | {r['ascii']} | {r['utf16']} |\n")
            fh.write("\n")
        # PEs with zero matches
        for b in PE_PATHS:
            if b not in by_bin:
                fh.write(f"### {b} — NO BLACKLISTED STRINGS\n\n")

    print(f"[bl] wrote {OUT_MD} ({time.time()-t0:.1f}s), {len(rows)} total hits", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
