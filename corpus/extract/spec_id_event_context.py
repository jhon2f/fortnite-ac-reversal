#!/usr/bin/env python3
"""Byte-grep Spec ID Event and dump context."""
import os
PES = {
    "driver": r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":   r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "svc":    r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}

for s in [b"Spec ID Event", b"Spec ID", b"Event0", b"Event1", b"EventNull"]:
    print(f"=== {s.decode()} ===")
    for name, path in PES.items():
        if not os.path.exists(path): continue
        b = open(path, "rb").read()
        pos = 0
        while True:
            p = b.find(s, pos)
            if p < 0: break
            # Print 96-byte context
            ctx = b[max(0, p-64):p+96]
            printable = ""
            for x in ctx:
                if 0x20 <= x < 0x7f: printable += chr(x)
                else: printable += "."
            print(f"  {name} @ 0x{p:x}:")
            print(f"    hex: {ctx.hex()}")
            print(f"    txt: {printable}")
            pos = p + 1
    print()
