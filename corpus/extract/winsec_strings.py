#!/usr/bin/env python3
"""
winsec_strings.py — byte-grep every PE for Windows security-feature names
and strings referenced in detection map §1 F11-F16.
"""

from __future__ import annotations

import os, sys, time
from typing import Any, Dict, List, Set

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
OUT_MD = os.path.join(EACDIR, "WINSEC_STRINGS.md")

NEEDLES = [
    ("vbs",             "VirtualizationBasedSecurity"),
    ("vbs",             "VBS"),
    ("hvci",            "HypervisorProtectedCodeIntegrity"),
    ("hvci",            "HVCI"),
    ("hyperv",          "HyperVisor"),
    ("hyperv",          "HypervisorFlags"),
    ("secureboot",      "SecureBoot"),
    ("secureboot",      "SetupMode"),
    ("hvci_osbinary",   "OsBinaryIntegrity"),
    ("cig",             "CodeIntegrityPolicyStatus"),
    ("ci_options",      "CiOptions"),
    ("ci_policy",       "CiPolicy"),
    ("kernel_dse",      "DriverSignatureEnforcement"),
    ("kernel_dse",      "DSE"),
    ("kpp",             "PatchGuard"),
    ("tpm",             "TPM"),
    ("tpm",             "TPM 2.0"),
    ("tpm",             "Tbsi_"),
    ("tpm",             "Tbsip_"),
    ("iommu",           "IOMMU"),
    ("hvciblocked",     "HVCI_Blocked"),
    ("arm64",           "ARM64"),
    ("arm64",           "aarch64"),
    ("dse",             "driver signature"),
    ("hotpatch",        "HotPatch"),
    ("mdl",             "MDL"),
    ("kdbg",            "KdDebuggerEnabled"),
    ("kdbg",            "KdDebugger"),
    ("safemode",        "Safe Mode"),
    ("drverifier",      "Driver Verifier"),
    ("drverifier",      "verifier.exe"),
    ("firmware",        "SystemFirmwareTable"),
    ("firmware",        "GetSystemFirmwareTable"),
    ("firmware",        "SMBIOS"),
    ("firmware",        "RSMB"),
    ("secure_launch",   "SecureLaunch"),
    ("dmaguard",        "DmaGuard"),
    ("kernel_vt",       "VSM"),
    ("dtrace",          "DTrace"),
    ("dtrace",          "dtrace.sys"),
    ("hidepid",         "hidepid"),
    ("kexec",           "kexec_load_disabled"),
    ("kernel_lockdown", "kernel lockdown"),
    ("flatpak",         "flatpak"),
    ("snap",            "snap"),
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
        print(f"[ws] {b}: scanned", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Windows-Security-Feature String Catalog\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep for Windows security-feature names from §1 F11-F16, F11 (platform), §2 (driver blacklist).\n\n")
        from collections import defaultdict
        by_bin = defaultdict(list)
        for r in rows:
            by_bin[r["binary"]].append(r)
        for b in sorted(by_bin.keys()):
            fh.write(f"## {b} — {len(by_bin[b])} hits\n\n")
            fh.write("| category | needle | ASCII | UTF-16 |\n|---|---|---:|---:|\n")
            for r in sorted(by_bin[b], key=lambda r: (r['cat'], r['needle'])):
                fh.write(f"| {r['cat']} | `{r['needle']}` | {r['ascii']} | {r['utf16']} |\n")
            fh.write("\n")
        for b in PE_PATHS:
            if b not in by_bin:
                fh.write(f"## {b} — ZERO HITS\n\n")

    print(f"[ws] wrote {OUT_MD} ({time.time()-t0:.1f}s), {len(rows)} total hits", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
