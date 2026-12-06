#!/usr/bin/env python3
"""Extract UTF-16LE UI phrases from adll."""
import re

ADLL = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
OUT = r"C:\Users\user\Downloads\eac\ADLL_UI_PHRASES.md"

b = open(ADLL, "rb").read()

# UTF-16LE: alpha + ascii char, each followed by null byte
RE = re.compile(rb"((?:[A-Za-z][\x00][\x20-\x7e][\x00]){6,80})")
seen = set()
sentences = []
for m in RE.finditer(b):
    try:
        s = m.group(1).decode("utf-16le")
    except UnicodeDecodeError:
        continue
    if " " in s or len(s) > 20:
        if s not in seen:
            seen.add(s)
            sentences.append((m.start(), s))

ui = [(off, s) for off, s in sentences if " " in s and (s.endswith(".") or s.endswith("!") or s.endswith("?"))]
tech = [(off, s) for off, s in sentences if " " not in s and len(s) > 20]
short_ui = [(off, s) for off, s in sentences if " " in s and not (s.endswith(".") or s.endswith("!") or s.endswith("?"))]

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("# adll UTF-16LE UI Phrases Byte-Extracted\n\n")
    fh.write(f"Full sentences (ends in .!?): {len(ui)}\n")
    fh.write(f"Short UI labels: {len(short_ui)}\n")
    fh.write(f"Technical identifiers (no space, len>20): {len(tech)}\n\n")

    fh.write("## Full UI sentences\n\n")
    for off, s in sorted(ui, key=lambda x: x[1])[:100]:
        safe = s.replace("|", "\\|")[:200]
        fh.write(f"- `0x{off:x}` `{safe}`\n")
    if len(ui) > 100:
        fh.write(f"\n_(...+{len(ui)-100} more)_\n")

    fh.write("\n## Short UI labels\n\n")
    for off, s in sorted(short_ui, key=lambda x: x[1])[:100]:
        safe = s.replace("|", "\\|")[:200]
        fh.write(f"- `0x{off:x}` `{safe}`\n")
    if len(short_ui) > 100:
        fh.write(f"\n_(...+{len(short_ui)-100} more)_\n")

print(f"wrote {OUT}: {len(ui)} sentences, {len(short_ui)} labels, {len(tech)} tech")
