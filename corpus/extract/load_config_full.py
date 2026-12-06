#!/usr/bin/env python3
"""
load_config_full.py - full field-by-field byte-decode of
IMAGE_LOAD_CONFIG_DIRECTORY for every PE.
"""

from __future__ import annotations

import os, sys, time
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
OUT_MD = os.path.join(EACDIR, "LOAD_CONFIG_FULL.md")


def main() -> int:
    t0 = time.time()
    results = {}
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_LOAD_CONFIG"]
        ])
        info = {"has_load_config": False}
        if hasattr(pe, "DIRECTORY_ENTRY_LOAD_CONFIG"):
            lc = pe.DIRECTORY_ENTRY_LOAD_CONFIG.struct
            info["has_load_config"] = True
            fields = {}
            # Enumerate every struct field
            for name in dir(lc):
                if name.startswith("_") or name in ("name", "pack", "struct"): continue
                try:
                    val = getattr(lc, name)
                    if isinstance(val, int):
                        fields[name] = val
                except AttributeError:
                    pass
            info["fields"] = fields
            info["struct_size"] = lc.Size
        results[b] = info
        pe.close()
        if info["has_load_config"]:
            print(f"[lc] {b}: {len(info['fields'])} fields, struct size {info['struct_size']}", flush=True)
        else:
            print(f"[lc] {b}: no Load Config", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC IMAGE_LOAD_CONFIG_DIRECTORY Full Byte-Decode\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        # Key fields matrix
        KEY_FIELDS = [
            "Size", "TimeDateStamp", "GlobalFlagsClear", "GlobalFlagsSet",
            "CriticalSectionDefaultTimeout", "DeCommitFreeBlockThreshold",
            "DeCommitTotalFreeThreshold", "LockPrefixTable", "MaximumAllocationSize",
            "VirtualMemoryThreshold", "ProcessAffinityMask", "ProcessHeapFlags",
            "CSDVersion", "DependentLoadFlags", "EditList", "SecurityCookie",
            "SEHandlerTable", "SEHandlerCount", "GuardCFCheckFunctionPointer",
            "GuardCFDispatchFunctionPointer", "GuardCFFunctionTable",
            "GuardCFFunctionCount", "GuardFlags", "CodeIntegrityFlags",
            "CodeIntegrityCatalog", "CodeIntegrityCatalogOffset", "CodeIntegrityReserved",
            "GuardAddressTakenIatEntryTable", "GuardAddressTakenIatEntryCount",
            "GuardLongJumpTargetTable", "GuardLongJumpTargetCount",
            "DynamicValueRelocTable", "CHPEMetadataPointer",
            "GuardRFFailureRoutine", "GuardRFFailureRoutineFunctionPointer",
            "DynamicValueRelocTableOffset", "DynamicValueRelocTableSection",
            "GuardRFVerifyStackPointerFunctionPointer", "HotPatchTableOffset",
            "EnclaveConfigurationPointer", "VolatileMetadataPointer",
            "GuardEHContinuationTable", "GuardEHContinuationCount",
            "GuardXFGCheckFunctionPointer", "GuardXFGDispatchFunctionPointer",
            "GuardXFGTableDispatchFunctionPointer", "CastGuardOsDeterminedFailureMode",
        ]

        fh.write("## Load-Config struct size per PE\n\n")
        fh.write("| binary | has Load Config | struct size |\n|---|:-:|---:|\n")
        for b in PE_PATHS:
            r = results[b]
            if r["has_load_config"]:
                fh.write(f"| {b} | YES | {r['struct_size']} |\n")
            else:
                fh.write(f"| {b} | - | - |\n")
        fh.write("\n")

        fh.write("## Security fields matrix (byte-verified)\n\n")
        SECURITY_FIELDS = [
            "SecurityCookie", "SEHandlerTable", "SEHandlerCount",
            "GuardCFCheckFunctionPointer", "GuardCFDispatchFunctionPointer",
            "GuardCFFunctionTable", "GuardCFFunctionCount", "GuardFlags",
            "CodeIntegrityFlags", "GuardAddressTakenIatEntryCount",
            "GuardLongJumpTargetCount", "GuardEHContinuationCount",
            "GuardXFGCheckFunctionPointer",
        ]
        fh.write("| field | " + " | ".join(PE_PATHS.keys()) + " |\n")
        fh.write("|---|" + "---|"*len(PE_PATHS) + "\n")
        for f in SECURITY_FIELDS:
            row = []
            for b in PE_PATHS:
                r = results[b]
                if not r["has_load_config"]:
                    row.append("-")
                else:
                    v = r["fields"].get(f)
                    if v is None: row.append("?")
                    elif v == 0: row.append("0")
                    else: row.append(f"`0x{v:x}`")
            fh.write(f"| {f} | " + " | ".join(row) + " |\n")
        fh.write("\n")

        for b in PE_PATHS:
            r = results[b]
            if not r["has_load_config"]: continue
            fh.write(f"## {b} - all fields\n\n")
            fh.write("| field | value |\n|---|---|\n")
            for k, v in sorted(r["fields"].items()):
                fh.write(f"| `{k}` | `0x{v:x}` ({v}) |\n")
            fh.write("\n")

    print(f"[lc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
