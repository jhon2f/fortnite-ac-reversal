from pathlib import Path

ROOT = Path(r"C:\Users\user\Downloads\eac")
targets = [
    "_FINAL.md", "ALT_DISPATCHER_SEED_SUB.md", "DRIVER_VMP_ALT_DISPATCHER_DEEP.md",
    "VMP_ALT_CHAIN_REWALK.md", "VMP_ARCHITECTURE_COMPLETE.md", "VMP_CHAIN_PROGRAM_GRAPH.md",
    "SESSION_FINAL_ARCHITECTURE_SUMMARY.md", "FINAL_SESSION_TALLY_V3.md", "NEW_FINDINGS_INDEX.md",
    "_CONSOLIDATED_FINDINGS_NOV23.md", "EAC_FULL_ANALYSIS_FINAL.md", "FULL_EAC_DUMP_NOV22_2026.md",
    "FULL_EAC_DUMP_NOV22_2026_v2.md", "VMPROTECT_DEVIRT_COMPLETE.md", "ADLL_PREFLIGHT_HANDOFF.md",
    "ALL_CONFIRMED_SEMANTIC_NAMES.md", "ANCHORS_DEEP_PROSE.md", "REPO_READY_FACTS_ONLY.md",
    "MASTER_VERIFICATION_STATUS.md", "OBF_LAYER_MAP.md",
]
for t in targets:
    p = ROOT / t
    if not p.exists():
        print(f"### {t}: MISSING")
        continue
    with open(p, "r", encoding="utf-8", errors="replace") as fh:
        lines = []
        for _ in range(3):
            ln = fh.readline()
            if not ln:
                break
            lines.append(ln.rstrip("\n"))
    print(f"### {t}")
    for ln in lines:
        print(f"  | {ln}")
