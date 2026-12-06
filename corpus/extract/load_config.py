#!/usr/bin/env python3
"""
load_config.py — dump every PE's Load Config Directory.  Contains
CFG (Control Flow Guard) settings, SEH handler count, security-cookie
layout, dependent-load flags, image-base flags.

Output: LOAD_CONFIG.md
"""

from __future__ import annotations

import os
import sys
import time
from typing import Any, Dict, List

import pefile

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
OUT_MD = os.path.join(EACDIR, "LOAD_CONFIG.md")

GUARD_FLAGS = {
    0x00000100: "CF_INSTRUMENTED",
    0x00000200: "CFW_INSTRUMENTED",
    0x00000400: "CF_FUNCTION_TABLE_PRESENT",
    0x00000800: "SECURITY_COOKIE_UNUSED",
    0x00001000: "PROTECT_DELAYLOAD_IAT",
    0x00002000: "DELAYLOAD_IAT_IN_ITS_OWN_SECTION",
    0x00004000: "CF_EXPORT_SUPPRESSION_INFO_PRESENT",
    0x00008000: "CF_ENABLE_EXPORT_SUPPRESSION",
    0x00010000: "CF_LONGJUMP_TABLE_PRESENT",
    0x00400000: "RF_INSTRUMENTED",
    0x00800000: "RF_ENABLE",
    0x01000000: "RF_STRICT",
}


def dump_pe(binary: str, path: str) -> Dict[str, Any]:
    pe = pefile.PE(path, fast_load=False)
    out: Dict[str, Any] = {"binary": binary, "has_load_config": False}
    if not hasattr(pe, "DIRECTORY_ENTRY_LOAD_CONFIG") or not pe.DIRECTORY_ENTRY_LOAD_CONFIG:
        return out
    out["has_load_config"] = True
    s = pe.DIRECTORY_ENTRY_LOAD_CONFIG.struct
    # Extract common fields (not all PEs have every field — use getattr)
    fields_to_dump = [
        "Size", "TimeDateStamp", "MajorVersion", "MinorVersion",
        "GlobalFlagsClear", "GlobalFlagsSet", "CriticalSectionDefaultTimeout",
        "DeCommitFreeBlockThreshold", "DeCommitTotalFreeThreshold",
        "LockPrefixTable", "MaximumAllocationSize", "VirtualMemoryThreshold",
        "ProcessAffinityMask", "ProcessHeapFlags", "CSDVersion",
        "SecurityCookie", "SEHandlerTable", "SEHandlerCount",
        "GuardCFCheckFunctionPointer", "GuardCFDispatchFunctionPointer",
        "GuardCFFunctionTable", "GuardCFFunctionCount", "GuardFlags",
        "CodeIntegrity", "GuardAddressTakenIatEntryTable",
        "GuardAddressTakenIatEntryCount", "GuardLongJumpTargetTable",
        "GuardLongJumpTargetCount", "DynamicValueRelocTable",
        "CHPEMetadataPointer", "GuardRFFailureRoutine",
        "GuardRFFailureRoutineFunctionPointer", "DynamicValueRelocTableOffset",
        "DynamicValueRelocTableSection", "GuardRFVerifyStackPointerFunctionPointer",
        "HotPatchTableOffset", "EnclaveConfigurationPointer",
        "VolatileMetadataPointer", "GuardEHContinuationTable",
        "GuardEHContinuationCount",
    ]
    for f in fields_to_dump:
        v = getattr(s, f, None)
        if v is not None:
            out[f] = v
    # Decode guard flags
    gf = out.get("GuardFlags", 0)
    out["_guard_flags_decoded"] = [name for mask, name in GUARD_FLAGS.items() if gf & mask]
    return out


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        r = dump_pe(b, p)
        reports.append(r)
        print(f"[lc] {b}: has_load_config={r['has_load_config']}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every PE Load Config Directory\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-verified Load Config Directory extraction for every "
                 "EAC PE.  Contains Control Flow Guard (CFG) settings, SEH "
                 "handler counts, security cookies, process-wide flags.\n\n")
        fh.write("## Summary — CFG / security key fields\n\n")
        fh.write("| binary | has_load_config | SEHandlerCount | GuardCFFunctionCount | GuardFlags | SecurityCookie VA |\n")
        fh.write("|---|---|---:|---:|---|---|\n")
        for r in reports:
            if not r['has_load_config']:
                fh.write(f"| {r['binary']} | — | — | — | — | — |\n")
                continue
            fh.write(f"| {r['binary']} | ✓ | "
                     f"{r.get('SEHandlerCount',0):,} | "
                     f"{r.get('GuardCFFunctionCount',0):,} | "
                     f"`0x{r.get('GuardFlags',0):x}` | "
                     f"`0x{r.get('SecurityCookie',0):x}` |\n")
        fh.write("\n")

        for r in reports:
            fh.write(f"## {r['binary']}\n\n")
            if not r['has_load_config']:
                fh.write("_(no load config directory)_\n\n")
                continue
            fh.write("### Decoded GuardFlags\n\n")
            for name in r.get("_guard_flags_decoded", []):
                fh.write(f"- `{name}`\n")
            if not r.get("_guard_flags_decoded"):
                fh.write("_(none — no CFG instrumentation)_\n")
            fh.write("\n### Key fields (byte-verified from Load Config struct)\n\n")
            fh.write("| field | value |\n|---|---|\n")
            for k, v in r.items():
                if k.startswith("_") or k in ("binary", "has_load_config"):
                    continue
                if isinstance(v, int):
                    fh.write(f"| `{k}` | `0x{v:x}` ({v:,}) |\n")
                else:
                    fh.write(f"| `{k}` | `{v}` |\n")
            fh.write("\n")

    print(f"[lc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
