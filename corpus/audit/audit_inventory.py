"""EAC dossier documentation audit — 2026-12-03.

Phase 1: inventory + count verification + broken-reference scan + stale-claim scan.
Outputs JSON reports into eac/audit/. Read-only against the corpus itself.
"""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:\Users\user\Downloads\eac")
OUT = ROOT / "audit"
OUT.mkdir(exist_ok=True)

BINARIES = [
    "EasyAntiCheat_EOS.sys",
    "EasyAntiCheat_EOS.dll",
    "EasyAntiCheat.packed (1).dll",
    "EasyAntiCheat_EOS.exe",
]

# ---------------------------------------------------------------- inventory
files = []
for p in sorted(ROOT.rglob("*")):
    if not p.is_file():
        continue
    rel = p.relative_to(ROOT).as_posix()
    if rel.startswith("audit/"):
        continue
    st = p.stat()
    files.append({
        "path": rel,
        "size": st.st_size,
        "mtime": datetime.fromtimestamp(st.st_mtime).isoformat(timespec="seconds"),
    })

root_md = [f for f in files if "/" not in f["path"] and f["path"].endswith(".md")]
by_ext = {}
by_topdir = {}
for f in files:
    ext = Path(f["path"]).suffix.lower() or "(none)"
    by_ext[ext] = by_ext.get(ext, 0) + 1
    top = f["path"].split("/")[0] if "/" in f["path"] else "(root)"
    d = by_topdir.setdefault(top, {"files": 0, "bytes": 0})
    d["files"] += 1
    d["bytes"] += f["size"]

inventory = {
    "generated": datetime.now().isoformat(timespec="seconds"),
    "total_files": len(files),
    "total_bytes": sum(f["size"] for f in files),
    "root_md_count": len(root_md),
    "root_md_bytes": sum(f["size"] for f in root_md),
    "by_extension": dict(sorted(by_ext.items(), key=lambda kv: -kv[1])),
    "by_topdir": dict(sorted(by_topdir.items(), key=lambda kv: -kv[1]["bytes"])),
    "files": files,
}
(OUT / "inventory.json").write_text(json.dumps(inventory, indent=1), encoding="utf-8")

# ------------------------------------------------- binary hashes (anchor)
hashes = {}
for name in BINARIES:
    p = ROOT / name
    if p.exists():
        h = hashlib.sha256()
        with open(p, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        hashes[name] = {"size": p.stat().st_size, "sha256": h.hexdigest()}
    else:
        hashes[name] = None
(OUT / "binary_hashes.json").write_text(json.dumps(hashes, indent=1), encoding="utf-8")

# ---------------------------------------------------- CSV row verification
csv_counts = {}
for p in sorted(ROOT.glob("*.csv")):
    with open(p, "r", encoding="utf-8", errors="replace", newline="") as fh:
        n = sum(1 for _ in csv.reader(fh))
    csv_counts[p.name] = {"rows_incl_header": n, "data_rows": max(0, n - 1)}
(OUT / "csv_counts.json").write_text(json.dumps(csv_counts, indent=1), encoding="utf-8")

# ---------------------------------------------------- JSON key-count checks
json_checks = {}
key_json = ROOT / "extract" / "primary_handler_full_keys.json"
if key_json.exists():
    try:
        data = json.loads(key_json.read_text(encoding="utf-8", errors="replace"))
        if isinstance(data, dict):
            json_checks["primary_handler_full_keys.json"] = {"type": "dict", "entries": len(data)}
        elif isinstance(data, list):
            json_checks["primary_handler_full_keys.json"] = {"type": "list", "entries": len(data)}
    except Exception as e:
        json_checks["primary_handler_full_keys.json"] = {"error": str(e)}
(OUT / "json_checks.json").write_text(json.dumps(json_checks, indent=1), encoding="utf-8")

# ------------------------------------------------- broken reference scan
ref_re = re.compile(r"`([A-Za-z0-9_\-./ ()]+?\.(?:md|csv|json|py|txt|bin|sys|dll|exe))`")
existing = {f["path"].lower() for f in files}
existing_names = {Path(f["path"]).name.lower() for f in files}
broken = {}
for f in root_md:
    p = ROOT / f["path"]
    try:
        text = p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        continue
    misses = set()
    for m in ref_re.finditer(text):
        ref = m.group(1).strip()
        if any(c in ref for c in "*{}<>|"):
            continue
        norm = ref.replace("\\", "/").lower()
        if norm in existing:
            continue
        if Path(norm).name in existing_names and "/" not in norm:
            continue  # bare filename exists somewhere; treat as resolved
        misses.add(ref)
    if misses:
        broken[f["path"]] = sorted(misses)
(OUT / "broken_refs.json").write_text(json.dumps(broken, indent=1), encoding="utf-8")

# ------------------------------------------------------ stale claim scan
STALE = [
    ("labels_83", re.compile(r"\b83 (?:cluster|adversarially|confirmed)\b", re.I)),
    ("fns_5481", re.compile(r"\b5,481\b")),
    ("coverage_38pct", re.compile(r"\b38\.0\s*%")),
    ("filecount_596_604_618", re.compile(r"\b(?:596|604|618)\+?\s+(?:deliverable|total|files|file)\b", re.I)),
    ("svc_fns_2730", re.compile(r"\b2,730\b")),
    ("alt_base_14004dcc3", re.compile(r"0x14004dcc3", re.I)),
    ("encrypted_data_34mb", re.compile(r"34\s*MB encrypted|encrypted (?:\.data )?payload", re.I)),
    ("sha1_21_callers", re.compile(r"\b21 (?:external )?callers\b|\b21 SHA-1\b", re.I)),
    ("ob_strip_rights", re.compile(r"strip\w*\s+(?:\w+\s+){0,3}(?:access|rights|VM_READ|PROCESS_VM)", re.I)),
    ("obf_old_counts", re.compile(r"\b(?:1,?956|4,?844|2,?915)\b")),
    ("vm_entries_31", re.compile(r"\b31 (?:VM entries|flagged entries|entries across)\b", re.I)),
    ("dossier_count_drift", re.compile(r"\b(?:240|289|300|302) (?:total )?root\b", re.I)),
    ("ops_16_classified", re.compile(r"\b16 (?:operations|semantically classified)\b", re.I)),
]
stale = {}
for f in root_md:
    p = ROOT / f["path"]
    try:
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        continue
    hits = []
    for i, line in enumerate(lines, 1):
        for label, rx in STALE:
            if rx.search(line):
                hits.append({"line": i, "label": label, "text": line.strip()[:200]})
    if hits:
        stale[f["path"]] = hits
(OUT / "stale_claims.json").write_text(json.dumps(stale, indent=1), encoding="utf-8")

# ------------------------------------------------------------- summary
print("=== INVENTORY ===")
print(f"total files: {inventory['total_files']}  bytes: {inventory['total_bytes']:,}")
print(f"root .md: {inventory['root_md_count']} files, {inventory['root_md_bytes']:,} bytes")
print("by topdir:")
for k, v in inventory["by_topdir"].items():
    print(f"  {k}: {v['files']} files, {v['bytes']:,} bytes")
print("\n=== BINARY HASHES ===")
for k, v in hashes.items():
    print(f"  {k}: {v['sha256'][:16]}... ({v['size']:,} B)" if v else f"  {k}: MISSING")
print("\n=== CSV ROW COUNTS ===")
for k, v in csv_counts.items():
    print(f"  {k}: {v['data_rows']} data rows")
print("\n=== JSON CHECKS ===")
print(json.dumps(json_checks, indent=1))
print(f"\n=== BROKEN REFS: {len(broken)} root docs with missing references ===")
for k, v in list(broken.items())[:40]:
    print(f"  {k}: {len(v)} missing -> {', '.join(v[:6])}")
print(f"\n=== STALE CLAIMS: {len(stale)} root docs with hits ===")
label_totals = {}
for k, v in stale.items():
    for h in v:
        label_totals[h["label"]] = label_totals.get(h["label"], 0) + 1
for k, v in sorted(label_totals.items(), key=lambda kv: -kv[1]):
    print(f"  {k}: {v} hits")
print("\nDone. Reports in", OUT)
