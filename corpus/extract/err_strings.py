#!/usr/bin/env python3
"""
err_strings.py — byte-grep every error-keyword-adjacent string across
every PE.  Reveals EAC's error-message surface + anti-tamper message set.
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
OUT_MD = os.path.join(EACDIR, "ERR_STRINGS.md")

STR_RE = re.compile(rb"[ -~]{8,200}")
KEYWORDS = re.compile(rb"(?i)error|fail|invalid|corrupt|denied|forbidden|unauthoriz|tamper|unexpected|malform|cheat|exploit|detect|suspicious|blocked|refused|violation")


def wide_to_narrow(raw: bytes) -> bytes:
    out = bytearray()
    for i in range(0, len(raw) - 1, 2):
        if raw[i+1] == 0 and 0x20 <= raw[i] <= 0x7e:
            out.append(raw[i])
        else:
            out.append(0)
    return bytes(out)


def extract(raw: bytes) -> Set[str]:
    out = set()
    for m in STR_RE.finditer(raw):
        s = m.group(0)
        if KEYWORDS.search(s):
            try:
                out.add(s.decode("latin-1", errors="ignore"))
            except Exception:
                pass
    return out


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Set[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        narrow = extract(raw)
        wide = extract(wide_to_narrow(raw))
        per_bin[b] = narrow | {f"[UTF-16] {s}" for s in wide - narrow}
        print(f"[err] {b}: {len(per_bin[b])} err/fail/cheat-ish strings", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every Error / Tamper Keyword String\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for 8-200-char printable strings containing error-ish keywords "
                 "(error/fail/invalid/corrupt/denied/forbidden/unauthoriz/tamper/malform/cheat/"
                 "exploit/detect/suspicious/blocked/refused/violation).\n\n")
        fh.write("| binary | unique strings |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write("\n")
        # Dump small sets in full, larger as sample
        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} — {len(per_bin[b])} strings\n\n")
            for s in sorted(per_bin[b])[:50]:
                safe = s.replace("|", "\\|").replace("`","'")[:220]
                fh.write(f"- `{safe}`\n")
            if len(per_bin[b]) > 50:
                fh.write(f"\n_(…+{len(per_bin[b])-50} more)_\n")
            fh.write("\n")

    print(f"[err] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
