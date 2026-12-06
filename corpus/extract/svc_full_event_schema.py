#!/usr/bin/env python3
"""Byte-extract the complete AntiCheat.* event schema from svc.exe."""
import os, re

SVC = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_FULL_EVENT_SCHEMA.md"

b = open(SVC, "rb").read()

# Find all AntiCheat.* strings
RE = re.compile(rb"AntiCheat\.[A-Za-z][A-Za-z0-9_.]{2,80}")
events = []
seen = set()
for m in RE.finditer(b):
    s = m.group(0).decode("ascii")
    if s in seen: continue
    seen.add(s)
    events.append((m.start(), s))

# Also scan for Value.* patterns (saw Value.AntiCheat.* earlier)
RE2 = re.compile(rb"Value\.[A-Za-z][A-Za-z0-9_.]{2,80}")
for m in RE2.finditer(b):
    s = m.group(0).decode("ascii")
    if s in seen: continue
    seen.add(s)
    events.append((m.start(), s))

# Classify by severity
by_severity = {}
for off, s in events:
    parts = s.split(".")
    if len(parts) >= 3 and parts[0] == "AntiCheat":
        sev = parts[1]
        name = ".".join(parts[2:])
        by_severity.setdefault(sev, []).append((off, name, s))
    elif s.startswith("Value."):
        by_severity.setdefault("[Value]", []).append((off, s[6:], s))

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("# svc — Full EAC Event Schema (byte-verified)\n\n")
    fh.write(f"Total unique AntiCheat.* / Value.* events byte-extracted: **{len(events)}**\n\n")
    for sev in sorted(by_severity):
        items = by_severity[sev]
        fh.write(f"## `AntiCheat.{sev}.*` — {len(items)} event(s)\n\n")
        fh.write("| file offset | event name | full key |\n|---|---|---|\n")
        for off, name, full in sorted(items, key=lambda x: x[1]):
            fh.write(f"| `0x{off:x}` | `{name}` | `{full}` |\n")
        fh.write("\n")

print(f"wrote {OUT} with {len(events)} event names")
