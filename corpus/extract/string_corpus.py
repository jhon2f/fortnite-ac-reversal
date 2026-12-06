#!/usr/bin/env python3
"""
string_corpus.py — enumerate EVERY plausible printable string (ASCII +
UTF-16LE) in every EAC binary, with file offset and VA (when applicable).

Minimum length: 5 chars.  Output: STRING_CORPUS.md (summary) +
STRING_CORPUS_<binary>.txt (per-binary raw dumps).
"""

from __future__ import annotations

import os, re, sys, time
from collections import Counter
from typing import Dict, List, Tuple

import pefile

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
OUT_MD = os.path.join(EACDIR, "STRING_CORPUS.md")
MIN_LEN = 5
MAX_LEN = 1024


def enumerate_strings(binary: str, path: str) -> Tuple[List[Tuple[int,int,str]], List[Tuple[int,int,str]]]:
    """Return (narrow, wide) lists of (raw_off, va_or_0, text) tuples.
    VA is computed when raw_off falls inside a section; 0 otherwise.
    """
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    sec_map = []
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        size = max(s.Misc_VirtualSize, s.SizeOfRawData)
        sec_map.append((s.PointerToRawData, s.PointerToRawData + size, va_s))

    def off_to_va(off: int) -> int:
        for raw_s, raw_e, va_s in sec_map:
            if raw_s <= off < raw_e:
                return va_s + (off - raw_s)
        return 0

    # ASCII extraction: sequences of 0x20..0x7e of length >= MIN_LEN.
    narrow: List[Tuple[int,int,str]] = []
    i = 0
    n = len(raw)
    while i < n:
        j = i
        while j < n and 0x20 <= raw[j] <= 0x7e and j - i < MAX_LEN:
            j += 1
        if j - i >= MIN_LEN and j < n and raw[j] == 0:   # NUL-terminated
            s = raw[i:j].decode("latin-1", errors="replace")
            narrow.append((i, off_to_va(i), s))
        if j == i:
            i += 1
        else:
            i = j + 1

    # UTF-16LE: alternating printable + 00 bytes.
    wide: List[Tuple[int,int,str]] = []
    i = 0
    while i < n - 1:
        j = i
        while j + 1 < n and 0x20 <= raw[j] <= 0x7e and raw[j+1] == 0 and (j - i) < MAX_LEN * 2:
            j += 2
        if (j - i) // 2 >= MIN_LEN and j + 1 < n and raw[j] == 0 and raw[j+1] == 0:
            try:
                s = raw[i:j].decode("utf-16-le", errors="replace")
                wide.append((i, off_to_va(i), s))
            except UnicodeDecodeError:
                pass
        if j == i:
            i += 1
        else:
            i = j + 2
    return narrow, wide


def main() -> int:
    t0 = time.time()
    totals: Dict[str, Tuple[int, int]] = {}
    per_binary_dumps: Dict[str, List[Tuple[int, int, str, str]]] = {}
    for binary, path in PE_PATHS.items():
        narrow, wide = enumerate_strings(binary, path)
        totals[binary] = (len(narrow), len(wide))
        print(f"[strcorpus] {binary}: {len(narrow)} ASCII + {len(wide)} UTF-16 = {len(narrow)+len(wide)}", flush=True)
        combined: List[Tuple[int,int,str,str]] = []
        for off, va, s in narrow:
            combined.append((off, va, "A", s))
        for off, va, s in wide:
            combined.append((off, va, "W", s))
        combined.sort(key=lambda t: t[0])
        per_binary_dumps[binary] = combined
        # Dump per-binary txt
        with open(os.path.join(EACDIR, f"STRING_CORPUS_{binary}.txt"), "w", encoding="utf-8") as fh:
            for off, va, kind, s in combined:
                va_txt = f"va=0x{va:x}" if va else "va=—"
                fh.write(f"off=0x{off:x}  {va_txt}  {kind}  {s!r}\n")

    # Summary markdown
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC String Corpus — Every ASCII + UTF-16LE String\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write(f"Minimum length: {MIN_LEN} chars.  NUL-terminated only.\n\n")
        fh.write("| binary | ASCII strings | UTF-16LE strings | total | per-binary dump |\n")
        fh.write("|---|---:|---:|---:|---|\n")
        tot_a = tot_w = 0
        for b in sorted(totals.keys()):
            a, w = totals[b]
            tot_a += a; tot_w += w
            fh.write(f"| {b} | {a} | {w} | **{a+w}** | [STRING_CORPUS_{b}.txt](./STRING_CORPUS_{b}.txt) |\n")
        fh.write(f"| **TOTAL** | **{tot_a}** | **{tot_w}** | **{tot_a+tot_w}** | — |\n\n")

        # Interesting-string buckets
        BUCKETS = {
            "Registry paths":         re.compile(r"(?i)^(?:HKLM|HKCU|HKU|HKEY_|\\Registry\\|Software\\|System\\CurrentControlSet)"),
            "File paths":             re.compile(r"(?i)^(?:[a-z]:\\|\\\\|\\Device\\|\\\?\?\\|\\DosDevices\\|/)"),
            "Kernel/NT API names":    re.compile(r"^(?:Nt|Zw|Ke|Ps|Mm|Io|Ob|Ex|Cm|Fs|Hal|Rtl|Flt|Se|Rtl|Ki|Lsa|Dll|Ldr|Ntoskrnl|Sys|Fltmgr)"),
            "URL/host":               re.compile(r"(?i)^(?:https?://|wss?://|[a-z0-9\-]+\.(com|net|org|io|epicgames))"),
            "Error-ish strings":      re.compile(r"(?i)error|failed|unable|refused|forbidden|denied|unknown|invalid"),
            "Format specifiers":      re.compile(r"%[0-9\.\-\+ #]*[dsxufg]"),
            "GUID / UUID":            re.compile(r"\{?[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}\}?"),
            "User-mode DLL names":    re.compile(r"(?i)\.dll$"),
            "Driver (.sys) names":    re.compile(r"(?i)\.sys$"),
            "EAC/Epic brand":         re.compile(r"(?i)easyanticheat|epic|eos|eac"),
        }
        fh.write("## Thematic buckets (top 30 strings per bucket per binary)\n\n")
        for bucket_name, rx in BUCKETS.items():
            fh.write(f"### {bucket_name}\n\n")
            for binary in sorted(per_binary_dumps.keys()):
                hits = [s for _o,_v,_k,s in per_binary_dumps[binary] if rx.search(s)]
                if not hits:
                    continue
                uniq = list(dict.fromkeys(hits))[:30]
                fh.write(f"**{binary}** ({len(hits)} total, {len(uniq)} unique, showing 30):\n")
                for s in uniq:
                    safe = s.replace("|", "\\|").replace("`", "'")[:200]
                    fh.write(f"- `{safe}`\n")
                fh.write("\n")

    print(f"[strcorpus] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
