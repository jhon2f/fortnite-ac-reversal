#!/usr/bin/env python3
"""Extract launcher's JSON config schema + file references."""
import re
LAUNCHER = r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe"
b = open(LAUNCHER, "rb").read()

# JSON keys
KEY_RE = re.compile(rb'"([A-Za-z_][A-Za-z0-9_]{2,40})":')
hits = set(m.group(1).decode("ascii") for m in KEY_RE.finditer(b))
print(f"=== {len(hits)} unique JSON keys in launcher ===")

# JSON file refs
FILE_RE = re.compile(rb"[A-Za-z0-9_./\\]{3,80}\.json")
for m in FILE_RE.finditer(b):
    print(f"  JSON file: {m.group(0).decode('ascii', 'ignore')}")

# .cfg/.ini/etc EAC-relevant
EXT_RE = re.compile(rb"[A-Za-z0-9_./\\]{3,80}\.(cfg|ini|xml|dat|bin|exe|dll|sys|cat)\b")
seen = set()
for m in EXT_RE.finditer(b):
    s = m.group(0).decode("ascii", "ignore")
    if s in seen: continue
    seen.add(s)
    if any(k in s.lower() for k in ["eac", "epic", "protect", "anti", "easy", "fortnite"]):
        print(f"  file ref: {s}")

print()
print("=== ALL JSON keys ===")
for k in sorted(hits):
    print(f"  {k}")
