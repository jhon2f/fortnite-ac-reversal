#!/usr/bin/env python3
"""Query OALabs HashDB /hunt for all 1,059 EAC fmix64 candidates."""
import json
import re
import time
import requests

MD = "FMIX64_NAME_HASHES.txt"
OUT = "extract/hashdb_hunt_results.json"

text = open(MD, encoding="utf-8").read()
hashes = sorted({int(x, 16) for x in re.findall(r"0x([0-9a-fA-F]{16})", text)})
print(f"Parsed {len(hashes)} hashes")

hits = []
for i in range(0, len(hashes), 100):
    batch = hashes[i:i+100]
    r = requests.post("https://hashdb.openanalysis.net/hunt", json={"hashes": batch}, timeout=60)
    print(f"batch {i//100 + 1}: HTTP {r.status_code}")
    r.raise_for_status()
    result = r.json()
    hits.extend(result.get("hits", []))
    time.sleep(0.2)

with open(OUT, "w") as f:
    json.dump({"input_hashes": len(hashes), "hits": hits}, f, indent=2)
print(f"Total hits: {len(hits)} -> {OUT}")
