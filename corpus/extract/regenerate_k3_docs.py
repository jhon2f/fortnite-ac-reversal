#!/usr/bin/env python3
"""Regenerate K3-dependent dossier tables from primary_handler_full_keys_FIXED.json."""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "extract" / "primary_handler_full_keys_FIXED.json"

records = json.loads(DATA.read_text())
k3_to_vas = defaultdict(list)
for rec in records:
    if rec.get("k3"):
        k3_to_vas[int(rec["k3"], 16)].append(rec["va"])

counts = Counter({k: len(v) for k, v in k3_to_vas.items()})
reuse = Counter(counts.values())
total = sum(counts.values())
unique = len(counts)
avg = total / unique
unique_k1 = len({r["k1"] for r in records if r.get("k1")})
unique_k2 = len({r["k2"] for r in records if r.get("k2")})
top = sorted(k3_to_vas.items(), key=lambda kv: (-len(kv[1]), kv[0]))


def replace_exact(path, old, new):
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise RuntimeError(f"missing expected text in {path.name}: {old}")
    path.write_text(text.replace(old, new), encoding="utf-8")


def replace_between(path, start, end, replacement):
    text = path.read_text(encoding="utf-8")
    i = text.index(start)
    j = text.index(end, i)
    path.write_text(text[:i] + replacement + text[j:], encoding="utf-8")


# 1. K3_IS_VM_OPCODE.md — replace stale global counts and data pointers.
p = ROOT / "K3_IS_VM_OPCODE.md"
replace_exact(p, "- Primary handlers with K3 extracted: **9,064** (of 9,191)", f"- Primary handlers with K3 extracted: **{total:,}** (of 9,191)")
replace_exact(p, "- Unique K3 values: **4,877**", f"- Unique K3 values: **{unique:,}**")
replace_exact(p, "- Average reuse: 1.86x per K3", f"- Average reuse: {avg:.2f}x per K3")
replace_exact(p, "The driver's primary VMP dispatcher implements **~4,877 distinct VM operations**", f"The driver's primary VMP dispatcher implements **~{unique:,} distinct VM operations**")
replace_exact(p, "- 4,877 unique K3 values = exact VM-op identity (operand size + sub-op + flags)", f"- {unique:,} unique K3 values = exact VM-op identity (operand size + sub-op + flags)")
replace_exact(p, "4,877 covers these ranges with headroom.", f"{unique:,} covers these ranges with headroom.")
replace_exact(p, "1. **Pick one representative handler per unique K3** (≤4,877 handlers)", f"1. **Pick one representative handler per unique K3** (≤{unique:,} handlers)")
replace_exact(p, "This reduces the devirt task from \"9,191 handlers each independently reversed\" to \"≤4,877 representative handlers\".", f"This reduces the devirt task from \"9,191 handlers each independently reversed\" to \"≤{unique:,} representative handlers\".")
replace_between(p, "| Shared by | K3 values | Handlers covered |", "\n\nMost VM ops", f"""| Shared by | K3 values | Handlers covered |
|---|---|---|
| 1 handler | {reuse[1]:,} | {reuse[1]:,} |
| 2 handlers | {reuse[2]:,} | {reuse[2]*2:,} |
| 3 handlers | {reuse[3]:,} | {reuse[3]*3:,} |
| 4 handlers | {reuse[4]:,} | {reuse[4]*4:,} |
| 5 handlers | {reuse[5]:,} | {reuse[5]*5:,} |
| **Total** | **{unique:,}** | **{total:,}** |""")
replace_exact(p, "- Per-handler (VA, K3) pairs: `extract/primary_handler_K3.json` (9,064 entries)", "- Per-handler (VA, K3) pairs: superseded by the fixed master below")
replace_exact(p, "- Full master (VA, K1, K2, K3): `extract/primary_handler_full_keys.json` (9,064 entries, 1.1 MB)", f"- Full master (VA, K1, K2, K3): `extract/primary_handler_full_keys_FIXED.json` ({total:,} entries)")

# 2. VMP_K3_OPCODE_FREQUENCY.md — regenerate the entire frequency doc.
lines = [
    "# EAC driver - K3 opcode frequency (full distribution)",
    "",
    f"- Total primary handlers: {total}",
    f"- Unique K1 values: {unique_k1}",
    f"- Unique K2 values: {unique_k2}",
    f"- Unique K3 values (opcodes): {unique}",
    "",
    "## Handlers-per-K3 distribution (how many opcodes each used N times)",
    "",
    "| N (handlers sharing K3) | # of K3 values |",
    "|---|---|",
]
for n in sorted(reuse):
    lines.append(f"| {n} | {reuse[n]} |")
lines += [
    "",
    "## Top 200 most-reused K3 values (candidates for common opcodes)",
    "",
    "| Rank | K3 | Handler count |",
    "|---|---|---|",
]
for rank, (k3, vas) in enumerate(top[:200], 1):
    lines.append(f"| {rank} | `0x{k3:x}` | {len(vas)} |")
(ROOT / "VMP_K3_OPCODE_FREQUENCY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

# 3. K3_REUSE_ANALYSIS.md — replace header stats, distribution, and top-50 table.
p = ROOT / "K3_REUSE_ANALYSIS.md"
replace_exact(p, "- Total K3 extractions: **9064** (from 9,064 of 9,191 primary handlers)", f"- Total K3 extractions: **{total}** (from {total} of 9,191 primary handlers)")
replace_exact(p, "- Unique K3 values: **4877**", f"- Unique K3 values: **{unique}**")
replace_exact(p, "- Reuse rate: ~1.86x on average", f"- Reuse rate: ~{avg:.2f}x on average")
replace_exact(p, "~4,877 distinct VM op flavors.", f"~{unique:,} distinct VM op flavors.")
replace_between(p, "| K3 shared by N handlers | Number of such K3 values |", "\n\n## Top 50", f"""| K3 shared by N handlers | Number of such K3 values |
|---|---|
| 1 | {reuse[1]} |
| 2 | {reuse[2]} |
| 3 | {reuse[3]} |
| 4 | {reuse[4]} |
| 5 | {reuse[5]} |""")
replace_between(p, "| K3 | Handlers sharing it |", "\n", """| K3 | Handlers sharing it |
|---|---|
""" + "\n".join(f"| `0x{k3:x}` | {len(vas)} |" for k3, vas in top[:50]) + "\n")

# 4. K3_OPCODE_GROUPS_TOP50.md — regenerate the top-50 group listing.
lines = [
    "# EAC VMP — K3 opcode groups (top 50 by reuse)",
    "",
    f"Each K3 value identifies a distinct VM operation. Handlers sharing a K3 implement the same op. {unique:,} total K3 values, {sum(1 for v in k3_to_vas.values() if len(v) > 1):,} reused.",
    "",
]
for k3, vas in top[:50]:
    lines += [
        "---",
        "",
        f"## `0x{k3:x}` — {len(vas)} handlers",
        "",
        ", ".join(f"`{va}`" for va in vas),
        "",
    ]
(ROOT / "K3_OPCODE_GROUPS_TOP50.md").write_text("\n".join(lines), encoding="utf-8")

print(json.dumps({"handlers": total, "unique_k3": unique, "unique_k1": unique_k1, "unique_k2": unique_k2, "reuse_distribution": dict(sorted(reuse.items()))}, indent=2))
