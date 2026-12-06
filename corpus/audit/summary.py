import json
from pathlib import Path

OUT = Path(r"C:\Users\user\Downloads\eac\audit")
inv = json.loads((OUT / "inventory.json").read_text(encoding="utf-8"))
print("total files:", inv["total_files"], "bytes:", f"{inv['total_bytes']:,}")
print("root .md:", inv["root_md_count"], "files,", f"{inv['root_md_bytes']:,}", "bytes")
print("\nby topdir:")
for k, v in inv["by_topdir"].items():
    print(f"  {k}: {v['files']} files, {v['bytes']:,} bytes")
print("\n20 largest root .md:")
root_md = [f for f in inv["files"] if "/" not in f["path"] and f["path"].endswith(".md")]
for f in sorted(root_md, key=lambda x: -x["size"])[:20]:
    print(f"  {f['size']:>13,}  {f['mtime']}  {f['path']}")
print("\nnewest 25 root .md:")
for f in sorted(root_md, key=lambda x: x["mtime"], reverse=True)[:25]:
    print(f"  {f['mtime']}  {f['size']:>12,}  {f['path']}")
