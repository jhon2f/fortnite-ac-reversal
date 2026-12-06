#!/usr/bin/env python3
"""
url_grep.py — byte-grep every PE for URL + hostname strings.
Catches https://, http://, wss://, ws://, and bare domain-like strings.
"""

from __future__ import annotations

import os, re, sys, time
from typing import Any, Dict, List, Set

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
OUT_MD = os.path.join(EACDIR, "URLS.md")

# URL + bare-domain regex (both ASCII and extracted from wide)
URL_RE = re.compile(rb"(?:https?://|wss?://)[A-Za-z0-9\-._~:/?#\[\]@!$&'()*+,;=%]{5,200}")
HOST_RE = re.compile(rb"\b([a-z0-9][a-z0-9\-]{0,30}\.)+(com|net|org|io|epicgames|co\.uk|gg|us|fr|de|jp|ru)\b")


def wide_to_narrow(raw: bytes) -> bytes:
    # Produce pseudo-narrow stream by taking every even byte if it looks printable-ASCII
    out = bytearray()
    for i in range(0, len(raw) - 1, 2):
        if raw[i+1] == 0 and 0x20 <= raw[i] <= 0x7e:
            out.append(raw[i])
        else:
            out.append(0)
    return bytes(out)


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Set[str]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        # ASCII pass
        urls = set()
        for m in URL_RE.finditer(raw):
            try:
                urls.add(m.group(0).decode("ascii"))
            except UnicodeDecodeError:
                pass
        for m in HOST_RE.finditer(raw):
            try:
                urls.add(m.group(0).decode("ascii"))
            except UnicodeDecodeError:
                pass
        # UTF-16 pass (crude — reconstruct narrow then regex)
        wnarrow = wide_to_narrow(raw)
        for m in URL_RE.finditer(wnarrow):
            try:
                urls.add(m.group(0).decode("ascii") + " (UTF-16)")
            except UnicodeDecodeError:
                pass
        for m in HOST_RE.finditer(wnarrow):
            try:
                urls.add(m.group(0).decode("ascii") + " (UTF-16)")
            except UnicodeDecodeError:
                pass
        per_bin[b] = urls
        print(f"[url] {b}: {len(urls)} unique URL/host matches", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every URL / Hostname Reference\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep every PE for `https?://`, `wss?://`, and bare "
                 "domain-like hostname strings (ASCII + UTF-16LE).\n\n")
        total: Set[str] = set()
        for v in per_bin.values():
            total.update(v)
        fh.write("| binary | unique URL/host matches |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write(f"| **union** | **{len(total)}** |\n\n")

        for b in PE_PATHS:
            if not per_bin[b]:
                continue
            fh.write(f"## {b} — {len(per_bin[b])} matches\n\n")
            for s in sorted(per_bin[b]):
                safe = s.replace("|", "\\|")[:180]
                fh.write(f"- `{safe}`\n")
            fh.write("\n")

    print(f"[url] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
