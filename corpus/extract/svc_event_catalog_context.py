#!/usr/bin/env python3
"""Dump byte-context around each EAC detection event name in svc."""
import os

SVC = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe"
EVENTS = ["GameTrust", "IntegrityViolation", "ValidateError", "ChunkFailure",
          "NetworkProtocol", "Theia", "game_error", "ErrRpt"]

b = open(SVC, "rb").read()
for name in EVENTS:
    needle = name.encode("ascii")
    pos = 0
    hits = []
    while True:
        p = b.find(needle, pos)
        if p < 0: break
        hits.append(p)
        pos = p + 1
    if not hits: continue
    print(f"=== {name} ({len(hits)} hit(s)) ===")
    for h in hits[:3]:
        ctx = b[max(0,h-80):h+128]
        # Printable rendering
        s = ""
        for x in ctx:
            s += chr(x) if 0x20 <= x < 0x7f else "."
        print(f"  @ 0x{h:x}:")
        print(f"    bytes: {ctx[:144].hex()}")
        print(f"    text:  {s[:144]}")
    print()
