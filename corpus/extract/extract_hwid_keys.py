#!/usr/bin/env python3
import csv
from collections import Counter

p = r"traces\EAC_ProcMon_Filtered.csv"
reg = Counter()
needles = [
    "CurrentControlSet\\Enum\\",
    r"HARDWARE\DESCRIPTION",
    "DisplayDatabase",
    "MSSMBIOS",
    "CentralProcessor",
    "Scsi",
    "DiskPeripheral",
]
with open(p, "r", encoding="utf-8", errors="replace", newline="") as f:
    r = csv.DictReader(f)
    for row in r:
        path = row["Path"]
        if any(n.lower() in path.lower() for n in needles):
            reg[(row["Process Name"], path)] += 1

print("=== HWID / PnP ENUM REGISTRY READS ===")
for (proc, k), c in reg.most_common(80):
    print(f"{c:6} {proc:35} {k}")
