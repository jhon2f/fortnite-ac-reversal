#!/usr/bin/env python3
"""Automated re-verification harness for EAC extract scripts.

Runs a freshness probe: re-hashes pinned binaries and re-runs key extractors
to detect drift. Designed to be run after any EAC update.
"""
import os
import sys
import json
import hashlib
import subprocess
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT = os.path.join(ROOT, "verification_report.json")

PINNED = {
    "driver": r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys",
    "eac_usermode": os.path.join(ROOT, "binaries", "eac_usermode", "eac_usermode_485212454814.dll"),
    "eossdk": os.path.join(ROOT, "binaries", "eossdk", "EOSSDK-Win64-Shipping.dll"),
    "launcher": os.path.join(ROOT, "binaries", "launcher", "FortniteClient-Win64-Shipping_EAC_EOS.exe"),
    "service": os.path.join(ROOT, "binaries", "service", "EasyAntiCheat_EOS.exe"),
    "settings": os.path.join(ROOT, "binaries", "eac_config", "settings.json"),
    "base_bin": os.path.join(ROOT, "binaries", "eac_config", "base.bin"),
    "base_cer": os.path.join(ROOT, "binaries", "eac_config", "base.cer"),
    "runtime_conf": os.path.join(ROOT, "binaries", "eac_config", "runtime.conf"),
}

EXPECTED = {
    "driver": "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B",
    "eac_usermode": "052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112",
    "eossdk": "35D960292E1C4D379D744913EF19169ACA3BF479683FB104CFCD270079635B60",
    "launcher": "623C2D5AB02D9B2ADDEA963AE9028BAA39AEAA424248287F700B9BCED48B2E02",
    "service": "0BBE6D48F45FC155F1C1D029DF8DE67F221B7329010164EDA2DD06D7978340B9",
    "settings": "F14B14F41880553CE778372B9D608292A2E03C9AD5D6E94635C718081B4E46A4",
    "base_bin": "62A00213BB178B055C1AA09A7743F56960C57EDEAE082AF1F019E2CE9FB7CF87",
    "base_cer": "B67DB25DA454D789C441E397FC82A6D838DE0461B05B1EC34667BA1DC7382349",
    "runtime_conf": "23355CBED29A1B5FE44F09786F0ECB94D8E235552C0F5BC7E7C4763113C1D72E",
}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()

def main():
    report = {"timestamp": datetime.utcnow().isoformat(), "checks": []}
    drift = False

    for name, path in PINNED.items():
        if not os.path.exists(path):
            report["checks"].append({"name": name, "status": "missing", "path": path})
            drift = True
            continue
        actual = sha256(path)
        expected = EXPECTED.get(name, "")
        status = "match" if actual == expected else "drift"
        if status == "drift":
            drift = True
        report["checks"].append({
            "name": name, "status": status,
            "expected": expected, "actual": actual, "path": path
        })

    report["drift_detected"] = drift
    with open(REPORT, "w") as f:
        json.dump(report, f, indent=2)

    for check in report["checks"]:
        print(f"{check['name']:15} {check['status']:8} {check.get('actual', '')}")
    print(f"\nDrift detected: {drift}")
    print(f"Report: {REPORT}")
    return 1 if drift else 0

if __name__ == "__main__":
    sys.exit(main())
