import json
from collections import Counter
from pathlib import Path

ROOT = Path(r"C:\Users\user\Downloads\eac")
inv = json.loads((ROOT / "audit" / "inventory.json").read_text(encoding="utf-8"))
files = inv["files"]

print("=== workflow_dossier (all) ===")
for f in files:
    if f["path"].startswith("workflow_dossier/"):
        print(f"  {f['size']:>10,}  {f['mtime']}  {f['path']}")

print("\n=== fortnite_side (all) ===")
for f in files:
    if f["path"].startswith("fortnite_side/"):
        print(f"  {f['size']:>10,}  {f['mtime']}  {f['path']}")

for top in ("extract", "tools", "devirt_chains", "devirt_traces"):
    sub = Counter()
    sub_bytes = Counter()
    direct = []
    for f in files:
        if not f["path"].startswith(top + "/"):
            continue
        rest = f["path"][len(top) + 1:]
        if "/" in rest:
            k = rest.split("/")[0]
            sub[k] += 1
            sub_bytes[k] += f["size"]
        else:
            direct.append(f)
    print(f"\n=== {top}/ : {len(direct)} direct files, {len(sub)} subdirs ===")
    for k, n in sub.most_common(25):
        print(f"  {k}/: {n} files, {sub_bytes[k]:,} B")
    print("  direct files (first 30 by name):")
    for f in sorted(direct, key=lambda x: x["path"])[:30]:
        print(f"    {f['size']:>12,}  {f['path']}")
    if len(direct) > 30:
        print(f"    ... {len(direct) - 30} more direct files")
