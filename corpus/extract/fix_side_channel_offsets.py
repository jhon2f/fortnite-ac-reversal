#!/usr/bin/env python3
from pathlib import Path

p = Path("SIDE_CHANNEL_SURFACE.md")
s = p.read_text(encoding="utf-8")
repls = {
    "file_off `0x774d4`": "file_off `0x774F4`",
    "file_off `0x1ad86e`": "file_off `0x1AD88E`",
    "file_off `0xc70a9..0xc8f16`": "file offsets `0xC70C3` (first table entry) and `0xC8316` (SIDT site)",
    "file_off `0x2475a0`": "file_off `0x2475C0`",
    "file_off `0x248e40`": "file_off `0x248E66`",
    "file_off `0x7fce8`": "file_off `0x7FDB5`",
}
for old, new in repls.items():
    if old not in s:
        raise RuntimeError(f"missing: {old}")
    s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
print("updated")
