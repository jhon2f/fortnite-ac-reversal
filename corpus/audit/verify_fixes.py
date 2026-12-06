"""Final verification of the documentation audit fixes."""
import re
from pathlib import Path

ROOT = Path(r"C:\Users\user\Downloads\eac")

BANNERED = [
    "__README_START_HERE.md", "_THE_MASTER_FILE.md", "_MASTER_INDEX.md", "OBF_LAYER_MAP.md",
    "ALT_DISPATCHER_SEED_SUB.md", "ALL_CONFIRMED_SEMANTIC_NAMES.md",
    "REPO_READY_FACTS_ONLY.md", "DRIVER_VMP_ALT_DISPATCHER_DEEP.md", "VMP_ALT_CHAIN_REWALK.md",
    "VMP_ARCHITECTURE_COMPLETE.md", "VMP_CHAIN_PROGRAM_GRAPH.md", "SESSION_FINAL_ARCHITECTURE_SUMMARY.md",
    "FINAL_SESSION_TALLY_V3.md", "NEW_FINDINGS_INDEX.md", "_CONSOLIDATED_FINDINGS_NOV23.md",
    "EAC_FULL_ANALYSIS_FINAL.md", "FULL_EAC_DUMP_NOV22_2026.md", "FULL_EAC_DUMP_NOV22_2026_v2.md",
    "VMPROTECT_DEVIRT_COMPLETE.md", "ADLL_PREFLIGHT_HANDOFF.md", "_FINAL.md",
    "_END_OF_AUTONOMOUS_RUN.md", "_SESSION_END_STATE.md", "_ALL_7_GAPS_CLOSED_FINAL.md",
    "_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md", "MASTER_VERIFICATION_STATUS.md",
]
rx = re.compile(r"AUDIT NOTE \(2026-12-0[34]\)|SUPERSEDED \(audit 2026-12-0[34]\)|SUPERSEDED IN PART \(audit 2026-12-04\)|HISTORICAL SNAPSHOT")
ok = True
for name in BANNERED:
    p = ROOT / name
    if not p.exists():
        print(f"MISSING FILE: {name}")
        ok = False
        continue
    with open(p, "r", encoding="utf-8", errors="replace") as fh:
        head = fh.read(4000)
    if not rx.search(head):
        print(f"NO BANNER: {name}")
        ok = False
print(f"banners: {len(BANNERED)} files checked")

INLINE = [
    ("__README_START_HERE.md", "595 root .md dossiers"),
    ("__README_START_HERE.md", "Tier 0 — current authority"),
    ("_THE_MASTER_FILE.md", "**104 cluster semantic names**"),
    ("_THE_MASTER_FILE.md", "**6,076 functions** inherit"),
    ("_MASTER_INDEX.md", "**595 root .md dossiers**"),
    ("OBF_LAYER_MAP.md", "23,315"),
    ("OBF_LAYER_MAP.md", "12,128"),
    ("ANCHORS_DEEP_PROSE.md", "svc.exe has 5,236 functions"),
    ("_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md", "595 at 2026-12-04 audit"),
]
for name, needle in INLINE:
    text = (ROOT / name).read_text(encoding="utf-8", errors="replace")
    if needle not in text:
        print(f"INLINE FIX MISSING: {name}: {needle!r}")
        ok = False
print(f"inline fixes: {len(INLINE)} checked")

NEW = ["EAC_FINAL_DOSSIER.md", "_AUDIT_REPORT.md", "_MASTER_INDEX_FINAL.md"]
for name in NEW:
    p = ROOT / name
    if p.exists():
        print(f"deliverable: {name} ({p.stat().st_size:,} B)")
    else:
        print(f"DELIVERABLE MISSING: {name}")
        ok = False

idx = (ROOT / "_MASTER_INDEX_FINAL.md").read_text(encoding="utf-8")
if "(MISSING)" in idx:
    print("INDEX STILL HAS MISSING MARKERS")
    ok = False
n_entries = len(re.findall(r"^- `", idx, re.M))
print(f"index entries: {n_entries}")

print("\nRESULT:", "ALL CHECKS PASSED" if ok else "FAILURES PRESENT")
