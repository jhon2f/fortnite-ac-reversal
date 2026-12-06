import faulthandler
import re
import sys
from pathlib import Path

faulthandler.enable()
p = Path(r"C:\Users\user\Downloads\eac\BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md")
st = p.stat()
print("size", st.st_size, flush=True)
n = 0
mx = 0
mx_no = 0
with open(p, "rb") as f:
    for i, line in enumerate(f, 1):
        n += 1
        if len(line) > mx:
            mx = len(line)
            mx_no = i
print("lines", n, "maxline", mx, "at line", mx_no, flush=True)

if len(sys.argv) > 1 and sys.argv[1] == "regex":
    patterns = [
        ("labels_83", r"\b83 (?:cluster|adversarially|confirmed)\b"),
        ("fns_5481", r"\b5,481\b"),
        ("coverage_38pct", r"\b38\.0\s*%"),
        ("filecount", r"\b(?:596|604|618)\+?\s+(?:deliverable|total|files|file)\b"),
        ("svc_fns_2730", r"\b2,730\b"),
        ("alt_base", r"0x14004dcc3"),
        ("encrypted_data", r"34\s*MB encrypted|encrypted (?:\.data )?payload"),
        ("sha1_21", r"\b21 (?:external )?callers\b|\b21 SHA-1\b"),
        ("ob_strip", r"strip\w*\s+(?:\w+\s+){0,3}(?:access|rights|VM_READ|PROCESS_VM)"),
        ("obf_old", r"\b(?:1,?956|4,?844|2,?915)\b"),
        ("vm_entries_31", r"\b31 (?:VM entries|flagged entries|entries across)\b"),
        ("dossier_drift", r"\b(?:240|289|300|302) (?:total )?root\b"),
        ("ops_16", r"\b16 (?:operations|semantically classified)\b"),
    ]
    with open(p, "r", encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f, 1):
            segs = [line] if len(line) <= 100000 else [
                line[s:s + 100000] for s in range(0, len(line), 99744)]
            for label, pat in patterns:
                rx = re.compile(pat, re.I)
                for seg in segs:
                    if rx.search(seg):
                        print(f"hit {label} line {i}", flush=True)
                        break
            if i % 5000 == 0:
                print(f"scanned {i} lines", flush=True)
    print("regex pass complete", flush=True)
