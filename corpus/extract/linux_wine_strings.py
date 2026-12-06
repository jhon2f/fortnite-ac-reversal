#!/usr/bin/env python3
"""
linux_wine_strings.py — byte-grep every Linux / Wine / Proton / SteamOS
related string across every PE.  §1 F17-F21 claims EAC has Linux-specific
blocks; byte-verify those strings.
"""

from __future__ import annotations

import os, sys, time
from collections import defaultdict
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
OUT_MD = os.path.join(EACDIR, "LINUX_WINE_STRINGS.md")

NEEDLES = [
    ("wine",      "wine"),
    ("wine",      "WINE"),
    ("wine",      "WineHQ"),
    ("wine",      "WINEHOMEDIR"),
    ("wine",      "WINE_HOST_HOME"),
    ("wine",      "WINEDLLPATH"),
    ("wine",      "WINEPREFIX"),
    ("wine",      "WINELOADER"),
    ("proton",    "proton"),
    ("proton",    "Proton"),
    ("proton",    "SteamProton"),
    ("steam",     "SteamOS"),
    ("steam",     "steamos"),
    ("steam",     "steamdeck"),
    ("steam",     "SteamDeck"),
    ("flatpak",   "flatpak"),
    ("snap",      "snap"),
    ("linux",     "linux"),
    ("linux",     "Linux"),
    ("linux",     "/proc/"),
    ("linux",     "/sys/"),
    ("linux",     "/etc/"),
    ("linux",     "/dev/"),
    ("linux",     "/tmp/"),
    ("linux",     "/home/"),
    ("linux",     ".cache"),
    ("linux",     ".config"),
    ("linux",     "libc.so"),
    ("linux",     "ld-linux"),
    ("dtrace",    "DTrace"),
    ("dtrace",    "dtrace"),
    ("lockdown",  "kernel lockdown"),
    ("hidepid",   "hidepid"),
    ("kexec",     "kexec"),
    ("iommu",     "iommu"),
    ("lsm",       "BPF LSM"),
    ("lsm",       "LSM"),
    ("tpm2",      "TPM 2.0"),
    ("tpm2",      "/dev/tpm"),
    ("case",      "case-sensitive"),
    ("secureboot",  "secureboot"),
    ("measured",  "measured boot"),
]


def main() -> int:
    t0 = time.time()
    rows = []
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        for cat, needle in NEEDLES:
            na = needle.encode("latin-1", errors="ignore")
            wi = needle.encode("utf-16-le", errors="ignore")
            na_c = 0; wi_c = 0
            if na:
                start = 0
                while True:
                    pos = raw.find(na, start)
                    if pos < 0: break
                    na_c += 1; start = pos + 1
            if wi:
                start = 0
                while True:
                    pos = raw.find(wi, start)
                    if pos < 0: break
                    wi_c += 1; start = pos + 1
            if na_c + wi_c > 0:
                rows.append({"binary": b, "cat": cat, "needle": needle, "ascii": na_c, "utf16": wi_c})
        print(f"[lw] {b}: scanned", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Linux / Wine / Proton / SteamOS String Catalog\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep for Linux-platform / Wine-compat / Proton / SteamOS strings across every PE.\n\n")
        by_bin = defaultdict(list)
        for r in rows:
            by_bin[r["binary"]].append(r)
        for b in PE_PATHS:
            rows_b = by_bin.get(b, [])
            fh.write(f"## {b} — {len(rows_b)} matches\n\n")
            if not rows_b:
                fh.write("_(none)_\n\n")
                continue
            fh.write("| category | needle | ASCII | UTF-16 |\n|---|---|---:|---:|\n")
            for r in sorted(rows_b, key=lambda r: (r['cat'], r['needle'])):
                fh.write(f"| {r['cat']} | `{r['needle']}` | {r['ascii']} | {r['utf16']} |\n")
            fh.write("\n")
    print(f"[lw] wrote {OUT_MD} ({time.time()-t0:.1f}s), {len(rows)} total hits", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
