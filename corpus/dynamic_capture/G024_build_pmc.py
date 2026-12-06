#!/usr/bin/env python3
# ============================================================================
# G024_build_pmc.py
#
# Generate the ProcMon filter configuration (.pmc) for G024.
#
# Produces: G024_eac_filters.pmc  (same directory as this script)
#
# Scope - what the filter keeps (INCLUDE rules) and what it drops (EXCLUDE):
#
#   INCLUDE by Process Name:
#     - EasyAntiCheat_EOS.exe   (user-mode service running under services.exe)
#     - FortniteClient-Win64-Shipping_EAC_EOS.exe (launcher, EAC-wrapped)
#     - FortniteClient-Win64-Shipping.exe         (game proper)
#     - FortniteLauncher.exe
#     - EpicGamesLauncher.exe
#     - EpicWebHelper.exe
#     - lsass.exe               (eac_usermode_<rand>.dll is injected here)
#     - services.exe            (parent of the EAC service)
#     - System                  (kernel-mode callbacks surface here)
#   INCLUDE by Path contains:
#     - EasyAntiCheat_EOS       (catches both the .sys and the installed dir)
#     - EasyAntiCheat           (catches the per-game EAC subdir)
#     - eac_usermode            (catches rotating stub .dll filenames)
#     - EOSSDK                  (catches the Epic Online Services SDK)
#   INCLUDE by Path contains (registry side):
#     - Services\EasyAntiCheat_EOS
#     - Sysinternals\Process Monitor   (dropped below as EXCLUDE actually)
#
#   EXCLUDE (noise reduction, applied AFTER includes):
#     - Process Name is Procmon.exe
#     - Process Name is Procmon64.exe
#     - Process Name is Procexp.exe / Procexp64.exe
#     - Operation is Thread Profile         (polled by kernel, ~1 kHz, worthless here)
#     - Operation is Load Image             (one-shot, not heartbeat)
#     - Path ends with .pf                  (Prefetcher noise)
#     - Path ends with pagefile.sys
#
# Column enum, RuleRelation enum, RuleAction enum come from procmon_parser.consts.
# The output .pmc loads via Procmon /LoadConfig <file>.
# ============================================================================

import os
import sys
from pathlib import Path

try:
    from procmon_parser import (
        Rule,
        Column,
        RuleRelation,
        RuleAction,
        dump_configuration,
    )
except ImportError:
    sys.stderr.write(
        "[G024] procmon-parser not installed. Install with:\n"
        "       python -m pip install procmon-parser\n"
    )
    sys.exit(2)


HERE = Path(__file__).resolve().parent
OUT_PMC = HERE / "G024_eac_filters.pmc"


def build_rules():
    include_pname = [
        "EasyAntiCheat_EOS.exe",
        "FortniteClient-Win64-Shipping_EAC_EOS.exe",
        "FortniteClient-Win64-Shipping.exe",
        "FortniteLauncher.exe",
        "EpicGamesLauncher.exe",
        "EpicWebHelper.exe",
        "lsass.exe",
        "services.exe",
        "System",
    ]
    include_path_contains = [
        "EasyAntiCheat_EOS",
        "EasyAntiCheat",
        "eac_usermode",
        "EOSSDK",
        "\\Services\\EasyAntiCheat_EOS",   # registry key fragment
        "\\EasyAntiCheat_EOS\\",           # device + install dir fragment
    ]
    exclude_pname = [
        "Procmon.exe",
        "Procmon64.exe",
        "Procexp.exe",
        "Procexp64.exe",
        "procexp64a.exe",
    ]
    exclude_operation_is = [
        "Thread Profile",
        "Load Image",
        "Process Profiling",
    ]
    exclude_path_ends_with = [
        ".pf",
        "pagefile.sys",
        "swapfile.sys",
    ]

    rules = []

    # --- EXCLUDES first (ProcMon evaluates in order, EXCLUDE wins per column) ---
    for p in exclude_pname:
        rules.append(Rule(Column.PROCESS_NAME, RuleRelation.IS, p, RuleAction.EXCLUDE))
    for op in exclude_operation_is:
        rules.append(Rule(Column.OPERATION, RuleRelation.IS, op, RuleAction.EXCLUDE))
    for e in exclude_path_ends_with:
        rules.append(Rule(Column.PATH, RuleRelation.ENDS_WITH, e, RuleAction.EXCLUDE))

    # --- INCLUDES ---
    for p in include_pname:
        rules.append(Rule(Column.PROCESS_NAME, RuleRelation.IS, p, RuleAction.INCLUDE))
    for s in include_path_contains:
        rules.append(Rule(Column.PATH, RuleRelation.CONTAINS, s, RuleAction.INCLUDE))

    return rules


def main():
    rules = build_rules()

    # Minimal config: only FilterRules + a couple of scalar fields.
    # Columns / ColumnMap default to ProcMon's built-in layout, which is fine
    # because we analyze via CSV export (column layout at export time is what
    # matters for the analyzer, and procmon's /SaveAs CSV exports all fields).
    config = {
        "FilterRules": rules,
        "HighlightRules": [],
        "DestructiveFilter": 1,  # drop filtered events from backing store (smaller PML)
        "AdvancedMode": 1,       # show every operation name, don't fold to File/Reg/etc
        "Autoscroll": 0,
    }

    with open(OUT_PMC, "wb") as f:
        dump_configuration(config, f)

    size = os.path.getsize(OUT_PMC)
    print(f"[G024] wrote {OUT_PMC}  ({size} bytes, {len(rules)} rules)")
    print("[G024] load with: Procmon.exe /AcceptEula /LoadConfig \"%s\"" % OUT_PMC)


if __name__ == "__main__":
    main()
