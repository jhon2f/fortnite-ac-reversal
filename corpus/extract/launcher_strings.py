#!/usr/bin/env python3
"""Dump launcher strings relevant to bootstrap/EAC/anti-cheat/download."""
import re, os

LAUNCHER = r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\LAUNCHER_STRINGS.md"

b = open(LAUNCHER, "rb").read()

RE = re.compile(rb"[\x20-\x7e]{10,160}")
KWS = ["Bootstrap", "EAC", "AntiCheat", "Update", "Download", "Launch", "Verify",
       "Integrity", "Signature", "Crypt", "Fortnite", "Easy", "Epic", "protected_game",
       "GameWindow", "Service", "Deploy", "Version", "https://", "Sign", "Hash",
       "Timeout", "Error", "Failed", "Success", "Metadata"]

hits = []
for m in RE.finditer(b):
    s = m.group(0).decode("ascii")
    if any(k in s for k in KWS):
        hits.append((m.start(), s))

seen = set()
unique = []
for off, s in hits:
    key = s[:80]
    if key in seen: continue
    seen.add(key)
    unique.append((off, s))

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("# launcher — Bootstrap-/EAC-relevant Strings\n\n")
    fh.write(f"Found: {len(unique)} unique strings\n\n")
    for off, s in unique[:200]:
        safe = s.replace("|", "\\|")
        fh.write(f"- `0x{off:x}` `{safe}`\n")

print(f"wrote {OUT} ({len(unique)} strings)")
