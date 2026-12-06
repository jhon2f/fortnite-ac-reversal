"""Generate _MASTER_INDEX_FINAL.md — the single current index of the corpus.

Data-driven from audit/inventory.json (verified 2026-12-03/04).
"""
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:\Users\user\Downloads\eac")
inv = json.loads((ROOT / "audit" / "inventory.json").read_text(encoding="utf-8"))
files = inv["files"]
root = [f for f in files if "/" not in f["path"]]
root_md = sorted([f for f in root if f["path"].endswith(".md")], key=lambda x: x["path"])


def hs(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1000 or unit == "GB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{int(n)} B"
        n /= 1000


SUPERSEDED = {
    "ALT_DISPATCHER_SEED_SUB.md": "base byte-refuted -> CORRECTION_V5 + audit/dispatcher_base_check.json",
    "ALL_CONFIRMED_SEMANTIC_NAMES.md": "-> ALL_CONFIRMED_SEMANTIC_NAMES_V3.md (104 labels)",
    "VMPROTECT_DEVIRT_COMPLETE.md": "31-entries + encrypted-payload claims retracted (CORRECTIONS §1, V2-1)",
    "EAC_FULL_ANALYSIS_FINAL.md": "encrypted-payload + 31-entries claims retracted (CORRECTIONS §1, V2-1)",
    "FULL_EAC_DUMP_NOV22_2026.md": "-> FULL_EAC_DUMP_NOV22_2026_v2.md",
    "FINAL_INDEX.md": "-> _MASTER_INDEX_FINAL.md",
    "FINAL_FINAL_INDEX.md": "-> _MASTER_INDEX_FINAL.md",
    "MEGA_INDEX_V2.md": "-> _MASTER_INDEX_FINAL.md",
    "MEGA_INDEX_V3.md": "-> _MASTER_INDEX_FINAL.md",
    "MASTER_INDEX.md": "-> _MASTER_INDEX_FINAL.md",
    "_MASTER_INDEX.md": "-> _MASTER_INDEX_FINAL.md",
    "_THE_MASTER_FILE.md": "synthesis superseded by EAC_FINAL_DOSSIER.md (numbers reconciled in place)",
    "_END_OF_AUTONOMOUS_RUN.md": "historical snapshot (counts stale)",
    "_SESSION_END_STATE.md": "historical snapshot (counts stale)",
    "_ALL_7_GAPS_CLOSED_FINAL.md": "historical snapshot (counts stale)",
    "_FINAL.md": "historical snapshot (counts stale)",
    "_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md": "historical snapshot; purpose labels are inference-tier",
    "DRIVER_VMP_ALT_DISPATCHER_DEEP.md": "alt base 0x14004dcc3 byte-refuted (audit §4)",
    "VMP_ALT_CHAIN_REWALK.md": "re-walk used byte-refuted base; results suspect (audit §4)",
    "VMP_ARCHITECTURE_COMPLETE.md": "alt base 0x14004dcc3 byte-refuted (audit §4)",
    "VMP_CHAIN_PROGRAM_GRAPH.md": "alt base 0x14004dcc3 byte-refuted (audit §4)",
    "SESSION_FINAL_ARCHITECTURE_SUMMARY.md": "alt base derivation byte-refuted (audit §4)",
    "FINAL_SESSION_TALLY_V3.md": "finding #5 byte-refuted (audit §4)",
    "NEW_FINDINGS_INDEX.md": "alt base claim byte-refuted (audit §4)",
    "_CONSOLIDATED_FINDINGS_NOV23.md": "alt base claim byte-refuted (audit §4)",
    "ADLL_PREFLIGHT_HANDOFF.md": ".data encrypted-payload description superseded (V2-1)",
    "FULL_EAC_DUMP_NOV22_2026_v2.md": "§15 encrypted-payload superseded (V2-1); Ob finding confirmed",
    "REPO_READY_FACTS_ONLY.md": "items 10/11 superseded (V2); Ob caution resolved (CORRECTIONS §4)",
    "MASTER_VERIFICATION_STATUS.md": "encrypted-payload remark superseded (V2-1)",
    "OBF_LAYER_MAP.md": "counts corrected in place at audit (CORRECTIONS §6)",
    "ANCHORS_DEEP_PROSE.md": "svc count corrected in place at audit (V3)",
}

ENTRY = [
    ("EAC_FINAL_DOSSIER.md", "AUTHORITATIVE synthesis — start here"),
    ("_AUDIT_REPORT.md", "audit evidence, reconciliations, changes, open gaps"),
    ("_MASTER_INDEX_FINAL.md", "this index"),
    ("__README_START_HERE.md", "legacy reading-order hub (updated)"),
    ("THE_NARRATIVE.md", "cold-boot-to-runtime walkthrough with confidence tiers"),
    ("EAC_MASTER_DOSSIER.md", "18-section long-form reference"),
    ("ARCHITECTURAL_FACTS.md", "byte-verified facts only"),
    ("ALL_CONFIRMED_SEMANTIC_NAMES_V3.md", "104 confirmed cluster labels"),
]

FAMILY_TITLES = {
    "_": "Session meta / status / tallies (historical unless noted)",
    "ADLL": "a.dll — pre-flight loader / manual-mapper",
    "BDLL": "b.dll — in-process scanner",
    "DRIVER": "driver — kernel broker",
    "SVC": "svc.exe — 32-bit service broker",
    "VMP": "VM protection architecture",
    "VM": "VM internals / context",
    "VMENTER": "VM entry sites",
    "EAC": "EAC synthesis / detection maps",
    "EOSSDK": "EOS SDK integration layer (Nov-25 session)",
    "EOS": "EOS platform layer (Nov-25 session)",
    "DETECTION": "detection surface catalogs",
    "FORTNITE": "Fortnite / game-side",
    "ALL": "cross-binary aggregates",
    "MASTER": "master references",
    "CORRECTION": "corrections (in force)",
    "CORRECTIONS": "corrections (in force)",
    "K3": "VM opcode (K3) analysis",
    "HANDLER": "handler taxonomy",
    "IAT": "import analysis",
    "IMPORT": "import analysis",
    "OBF": "obfuscation layers",
    "SEMANTIC": "semantic labeling",
    "STRING": "strings",
    "SHARED": "shared constants / cross-TU",
    "TOP": "top-N rankings",
    "CROSS": "cross-binary analysis",
    "FINAL": "final syntheses (historical)",
    "MEGA": "mega indexes (superseded)",
    "NEW": "session findings indexes",
    "SESSION": "session summaries",
}


def family(name):
    if name.startswith("_"):
        return "_"
    tok = name.split("_")[0]
    return tok if tok in FAMILY_TITLES else "OTHER"


groups = {}
for f in root_md:
    groups.setdefault(family(f["path"]), []).append(f)

lines = []
ap = lines.append
ap("# EAC Corpus — MASTER INDEX (FINAL)")
ap("")
ap(f"**Generated:** 2026-12-04 from verified inventory (`audit/inventory.json`). "
   f"**Supersedes:** `MASTER_INDEX.md`, `_MASTER_INDEX.md`, `FINAL_INDEX.md`, `FINAL_FINAL_INDEX.md`, `MEGA_INDEX_V2.md`, `MEGA_INDEX_V3.md`.")
ap("")
ap(f"**Corpus:** {inv['total_files']:,} files / {hs(inv['total_bytes'])} total; "
   f"root = {len(root)} files incl. **{len(root_md)} .md dossiers ({hs(inv['root_md_bytes'])})**. "
   "Most of the tree is toolchain source + per-chain data (see Subfolders).")
ap("")
ap("Legend: ⚠ = superseded/corrected (banner in file; reason given). Sizes/mtime from disk. "
   "Audit details: `_AUDIT_REPORT.md`.")
ap("")
ap("## Entry points")
ap("")
for name, desc in ENTRY:
    exists = (ROOT / name).exists()
    ap(f"- {'`' + name + '`' if exists else '`' + name + '` (MISSING)'} — {desc}")
ap("")
ap("Note: counts reflect the pre-audit inventory (2026-12-03). The audit added three root deliverables "
   "(`EAC_FINAL_DOSSIER.md`, `_AUDIT_REPORT.md`, `_MASTER_INDEX_FINAL.md`) plus the `audit/` folder; "
   "current root .md total = 598.")
ap("")
ap("## Root dossiers by topic")
ap("")

order = sorted(groups.keys(), key=lambda k: (k == "OTHER", k == "_", k))
for fam in order:
    g = groups[fam]
    title = FAMILY_TITLES.get(fam, "Other topics")
    ap(f"### {title} ({len(g)} files)")
    ap("")
    for f in sorted(g, key=lambda x: x["path"]):
        warn = SUPERSEDED.get(f["path"])
        suffix = f" — ⚠ {warn}" if warn else ""
        ap(f"- `{f['path']}` ({hs(f['size'])}, {f['mtime'][:10]}){suffix}")
    ap("")

ap("## Root data files (non-.md)")
ap("")
non_md = [f for f in root if not f["path"].endswith(".md")]
by_ext = {}
for f in non_md:
    ext = Path(f["path"]).suffix.lower() or "(none)"
    by_ext.setdefault(ext, []).append(f)
for ext, g in sorted(by_ext.items()):
    ap(f"### {ext} ({len(g)})")
    ap("")
    for f in sorted(g, key=lambda x: x["path"]):
        ap(f"- `{f['path']}` ({hs(f['size'])}, {f['mtime'][:10]})")
    ap("")

ap("## Subfolders")
ap("")
ap("| Folder | Files | Size | Content |")
ap("|---|---:|---:|---|")
ap("| `extract/` | 158,014 | 15.5 GB | analysis scripts (3,000+) + data. `extract/tools/` = 156,253 files / 15.2 GB cloned devirt toolchain build trees; `fn_dossier/` = per-function metadata/disasm (96.6 MB); `ghidra_project/` 142 MB; `driver/`, `bdll/`, `adll/`, `service/` per-binary extracts; `vmplift_*` lift outputs; `obf_catalog/`, `obf_resolved/`, `public_refs/`, `verify_ioctl/` |")
ap("| `devirt_chains/` | 6,129 | 2.2 GB | per-chain devirt output: driver 3,861 / bdll 1,641 / adll 627 |")
ap("| `tools/` | 7,418 | 1.8 GB | Ghidra 12.2 (909 MB), HyperDbg, MemProcFS, Titan source, capa rules+output, pe-sieve/hollows_hunter/mal_unpack, `dumps/` (198 MB incl. adll BSS dumps) |")
ap("| `devirt_traces/` | 284 | 701 MB | adll register-delta traces |")
ap("| `fortnite_side/` | 3 | 5.2 MB | game-side samples (launcher exe + settings) |")
ap("| `workflow_dossier/` | 19 | 458 KB | workflow #1 slices 00–15 + `__final_doc.md` + gap findings |")
ap("| `audit/` | — | — | this audit's scripts + JSON reports (2026-12-03/04) |")
ap("")
ap("### workflow_dossier (full names)")
ap("")
for f in sorted([f for f in files if f["path"].startswith("workflow_dossier/")], key=lambda x: x["path"]):
    ap(f"- `{f['path']}` ({hs(f['size'])})")
ap("")
ap("### fortnite_side")
ap("")
for f in sorted([f for f in files if f["path"].startswith("fortnite_side/")], key=lambda x: x["path"]):
    ap(f"- `{f['path']}` ({hs(f['size'])})")
ap("")
ap("## Nov-24/25 session additions (previously unindexed)")
ap("")
late = [f for f in root_md if f["mtime"] >= "2026-11-24"]
for f in sorted(late, key=lambda x: x["mtime"]):
    warn = SUPERSEDED.get(f["path"])
    suffix = f" — ⚠ {warn}" if warn else ""
    ap(f"- `{f['path']}` ({hs(f['size'])}, {f['mtime']}){suffix}")
ap("")
ap(f"({len(late)} files)")
ap("")
ap("## Known-missing referenced files")
ap("")
ap("See `_AUDIT_REPORT.md` §7: scratchpad scripts (10), `extract/stage15_manualmap_dossier.py`, "
   "`obf_layer_scan.py`, `PRIMARY_K_FORMULA_SOLVED.md`, `VMP_EXIT_HELPER.md`, `fn-ac-audit-notes.md`. "
   "Findings they backed remain documented; the artifacts themselves are absent.")

out = ROOT / "_MASTER_INDEX_FINAL.md"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"wrote {out} ({out.stat().st_size:,} bytes, {len(lines)} lines)")
print(f"root md indexed: {len(root_md)}; groups: {len(groups)}; late-session: {len(late)}")
missing_entry = [n for n, _ in ENTRY if not (ROOT / n).exists()]
print("missing entry points:", missing_entry or "none")
