"""Stale-claim scan v2: faulthandler + per-file progress log + incremental JSONL.

Resumes after the last file recorded in audit/stale_progress.log.
"""
import faulthandler
import json
import re
import sys
from pathlib import Path

faulthandler.enable()

ROOT = Path(r"C:\Users\user\Downloads\eac")
OUT = ROOT / "audit"
CHUNK = 100_000
OVERLAP = 256
MAX_HITS_PER_FILE = 500

inv = json.loads((OUT / "inventory.json").read_text(encoding="utf-8"))
root_md = [f["path"] for f in inv["files"]
           if "/" not in f["path"] and f["path"].endswith(".md")]

progress_path = OUT / "stale_progress.log"
done = set()
if progress_path.exists():
    done = {ln.strip() for ln in progress_path.read_text(encoding="utf-8").splitlines() if ln.strip()}
print(f"resuming: {len(done)} files already done", flush=True)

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


def scan_text(text, lineno, hits, seen):
    for label, rx in STALE:
        if rx.search(text):
            key = (lineno, label)
            if key not in seen:
                seen.add(key)
                hits.append({"line": lineno, "label": label,
                             "text": text.strip()[:200]})


jsonl_path = OUT / "stale_hits.jsonl"
jsonl = open(jsonl_path, "a", encoding="utf-8")
progress = open(progress_path, "a", encoding="utf-8")

for idx, rel in enumerate(root_md, 1):
    if rel in done:
        continue
    print(f"[{idx}/{len(root_md)}] {rel}", flush=True)
    p = ROOT / rel
    hits = []
    seen = set()
    try:
        with open(p, "r", encoding="utf-8", errors="replace") as fh:
            for lineno, line in enumerate(fh, 1):
                if len(line) <= CHUNK:
                    scan_text(line, lineno, hits, seen)
                else:
                    for start in range(0, len(line), CHUNK - OVERLAP):
                        scan_text(line[start:start + CHUNK], lineno, hits, seen)
                if len(hits) >= MAX_HITS_PER_FILE:
                    break
    except Exception as e:
        print(f"ERROR {rel}: {e}", flush=True)
    if hits:
        jsonl.write(json.dumps({"file": rel, "hits": hits}) + "\n")
        jsonl.flush()
    progress.write(rel + "\n")
    progress.flush()

jsonl.close()
progress.close()

stale = {}
for ln in jsonl_path.read_text(encoding="utf-8").splitlines():
    rec = json.loads(ln)
    stale[rec["file"]] = rec["hits"]
(OUT / "stale_claims.json").write_text(json.dumps(stale, indent=1), encoding="utf-8")

label_totals = {}
for v in stale.values():
    for h in v:
        label_totals[h["label"]] = label_totals.get(h["label"], 0) + 1
print(f"\n=== STALE CLAIMS: {len(stale)} root docs with hits ===")
for k, v in sorted(label_totals.items(), key=lambda kv: -kv[1]):
    print(f"  {k}: {v} hits")
print("Done.")
