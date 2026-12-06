#!/usr/bin/env python3
"""Filter ProcMon CSV for EAC/Fortnite processes and summarize activity."""
import csv
import sys
import json
from collections import Counter, defaultdict

CSV_IN  = sys.argv[1] if len(sys.argv) > 1 else r"traces\EAC_ProcMon.csv"
CSV_OUT = sys.argv[2] if len(sys.argv) > 2 else r"traces\EAC_ProcMon_Filtered.csv"
JSON_OUT = sys.argv[3] if len(sys.argv) > 3 else r"traces\EAC_ProcMon_Summary.json"

TARGETS = ("fortnite", "easyanticheat", "eac")

def is_target(process_name: str) -> bool:
    p = process_name.lower()
    return any(t in p for t in TARGETS)

proc_ops = Counter()               # (process, operation) -> count
reg_keys = Counter()               # registry path -> count
file_paths = Counter()             # file path -> count
net_endpoints = Counter()          # network path -> count
processes = Counter()              # process name -> count
results = Counter()                # result -> count

row_count = 0
kept = 0

print(f"[*] Streaming {CSV_IN} ...")
with open(CSV_IN, "r", encoding="utf-8", errors="replace", newline="") as fin, \
     open(CSV_OUT, "w", encoding="utf-8", newline="") as fout:

    reader = csv.DictReader(fin)
    writer = csv.DictWriter(fout, fieldnames=reader.fieldnames)
    writer.writeheader()

    for row in reader:
        row_count += 1
        if row_count % 200000 == 0:
            print(f"    rows: {row_count}, kept: {kept}", file=sys.stderr)

        pname = row.get("Process Name", "")
        if not is_target(pname):
            continue

        kept += 1
        writer.writerow(row)

        op = row.get("Operation", "")
        path = row.get("Path", "")
        result = row.get("Result", "")

        processes[pname] += 1
        proc_ops[(pname, op)] += 1
        results[result] += 1

        if op.startswith("Reg"):
            reg_keys[path] += 1
        elif op in ("CreateFile", "ReadFile", "WriteFile", "CloseFile", "QueryInformation", "SetInformation", "CreateFileMapping"):
            file_paths[path] += 1
        elif op.startswith("TCP") or op.startswith("UDP"):
            net_endpoints[path] += 1

print(f"[*] Total rows: {row_count}, kept: {kept}")

summary = {
    "total_rows": row_count,
    "filtered_rows": kept,
    "processes": [{"process": p, "events": c} for p, c in processes.most_common()],
    "top_operations": [{"process": p, "operation": o, "count": c}
                       for (p, o), c in proc_ops.most_common(50)],
    "top_registry_keys": [{"path": p, "count": c} for p, c in reg_keys.most_common(200)],
    "top_file_paths": [{"path": p, "count": c} for p, c in file_paths.most_common(200)],
    "top_network_endpoints": [{"path": p, "count": c} for p, c in net_endpoints.most_common(100)],
    "results": [{"result": r, "count": c} for r, c in results.most_common()],
}

with open(JSON_OUT, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)

print(f"[+] Wrote {CSV_OUT}")
print(f"[+] Wrote {JSON_OUT}")
