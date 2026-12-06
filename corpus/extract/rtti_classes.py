#!/usr/bin/env python3
"""
rtti_classes.py — byte-grep every MSVC RTTI type-info class name
(`.?AV` for class, `.?AU` for struct) across every PE.
"""

from __future__ import annotations

import os, re, sys, time
from typing import Any, Dict, Set

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "RTTI_CLASSES.md")

RTTI_RE = re.compile(rb"\.\?A[VU][A-Za-z0-9_@?$]{3,200}@@")


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Set[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        found: Set[str] = set()
        for m in RTTI_RE.finditer(raw):
            try:
                found.add(m.group(0).decode("ascii"))
            except UnicodeDecodeError:
                pass
        per_bin[b] = found
        print(f"[rtti] {b}: {len(found)} unique RTTI names", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every C++ RTTI Class Name\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep MSVC-mangled RTTI type-info names (`.?AV` class, "
                 "`.?AU` struct) across every PE.\n\n")
        fh.write("| binary | unique RTTI names |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write("\n")

        # Dump small sets in full
        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {len(per_bin[b])} RTTI names\n\n")
            # Try to demangle crude: .?AVFoo@@ → class Foo
            def demangle(s: str) -> str:
                m = re.match(r"\.\?A[VU]([A-Za-z0-9_$]+)@@$", s)
                if m: return m.group(1)
                # namespace: .?AVFoo@Bar@@ → Bar::Foo
                m = re.match(r"\.\?A[VU]([A-Za-z0-9_$@]+)@@$", s)
                if m:
                    parts = m.group(1).split("@")
                    return "::".join(reversed([p for p in parts if p]))
                return s
            for s in sorted(per_bin[b])[:100]:
                d = demangle(s)
                mark = f" → `{d}`" if d != s else ""
                fh.write(f"- `{s}`{mark}\n")
            if len(per_bin[b]) > 100:
                fh.write(f"\n_(…+{len(per_bin[b])-100} more)_\n")
            fh.write("\n")

    print(f"[rtti] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
