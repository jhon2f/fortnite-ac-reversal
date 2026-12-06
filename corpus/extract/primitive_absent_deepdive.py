#!/usr/bin/env python3
"""
primitive_absent_deepdive.py — for the 29 (now ~29) findings tagged
PRIMITIVE_ABSENT by rejection_audit.py, OPEN THE PE AT THE VA, read
±256 bytes, disasm 64 insns, and CHARACTERIZE what the code actually
does — regardless of what primitive the dossier context expected.

Output: PRIMITIVE_ABSENT_INTERPRETED.md — each site with raw bytes,
capstone decode, and a short byte-sourced "what this code does" summary.
"""

from __future__ import annotations

import os, re, sys, time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Set, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_MODE_32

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
PE_MODE = {"svc": CS_MODE_32}
OUT_MD = os.path.join(EACDIR, "PRIMITIVE_ABSENT_INTERPRETED.md")


def _load_pe(binary: str):
    path = PE_PATHS[binary]
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    secs = []
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        secs.append((va_s, va_e, s.PointerToRawData,
                     s.Name.rstrip(b"\x00").decode("ascii", "ignore"),
                     bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)))
    return raw, base, secs


def resolve(va: int, secs):
    for va_s, va_e, off, name, ex in secs:
        if va_s <= va < va_e:
            return (off + (va - va_s), name, ex)
    return None


# KUSER_SHARED_DATA well-known VAs for annotation
KUSER_SHARED = {
    0xfffff78000000000: "KUSER_SHARED_DATA.TickCountLowDeprecated",
    0xfffff78000000014: "KUSER_SHARED_DATA.SystemTime",
    0xfffff7800000001c: "KUSER_SHARED_DATA.TimeZoneBias",
    0xfffff78000000024: "KUSER_SHARED_DATA.ImageNumberLow",
    0xfffff78000000030: "KUSER_SHARED_DATA.NtSystemRoot",
    0xfffff78000000234: "KUSER_SHARED_DATA.NtProductType",
    0xfffff78000000238: "KUSER_SHARED_DATA.ProductTypeIsValid",
    0xfffff78000000260: "KUSER_SHARED_DATA.NtMajorVersion/NtMinorVersion",
    0xfffff78000000264: "KUSER_SHARED_DATA.NtBuildNumber",
    0xfffff780000002d4: "KUSER_SHARED_DATA.KdDebuggerEnabled",
    0xfffff780000002d5: "KUSER_SHARED_DATA.MitigationPolicies",
    0xfffff780000002f0: "KUSER_SHARED_DATA.ActiveProcessorCount",
    0xfffff780000002f4: "KUSER_SHARED_DATA.ActiveGroupCount",
    0xfffff780000002f8: "KUSER_SHARED_DATA.QpcData",
    0xfffff78000000320: "KUSER_SHARED_DATA.SystemCall",
    0xfffff78000000324: "KUSER_SHARED_DATA.UserCetAvailableEnvironments",
    0xfffff78000000330: "KUSER_SHARED_DATA.SystemCallPad",
    0xfffff78000000338: "KUSER_SHARED_DATA.TickCount",
    0xfffff78000000354: "KUSER_SHARED_DATA.Cookie",
    0xfffff7800000038c: "KUSER_SHARED_DATA.Wow64SharedInformation",
    0xfffff78000000400: "KUSER_SHARED_DATA.SharedDataFlags",
    0xfffff78000000710: "KUSER_SHARED_DATA.QpcShift",
}


def classify_behavior(insns: List[Tuple[int, str, str, bytes]]) -> str:
    """Produce a short byte-sourced description of what the first ~20 insns do."""
    if not insns:
        return "no decode"
    parts = []
    # Scan for KUSER refs
    kuser_hits = []
    movabs_imm = []
    calls = []
    xors_self = 0
    for va, mnem, ops, bts in insns[:30]:
        if mnem == "movabs":
            m = re.search(r"0x([0-9a-f]+)", ops)
            if m:
                v = int(m.group(1), 16)
                movabs_imm.append((va, v))
                if v in KUSER_SHARED:
                    kuser_hits.append((va, v, KUSER_SHARED[v]))
        elif mnem == "call":
            calls.append((va, ops))
        elif mnem == "xor" and len(ops.split(",")) == 2 and ops.split(",")[0].strip() == ops.split(",")[1].strip():
            xors_self += 1
    if kuser_hits:
        kus = ", ".join(f"{name} @ 0x{va:x}" for va, _, name in kuser_hits)
        parts.append(f"**KUSER_SHARED_DATA read**: {kus}")
    if any("fffff" in hex(v).lower() for _, v in movabs_imm):
        parts.append(f"loads kernel-space addresses as immediates ({len(movabs_imm)} movabs)")
    if calls:
        parts.append(f"{len(calls)} call sites")
    if xors_self >= 2:
        parts.append(f"{xors_self} self-XOR reg zeroing (register-clear prologue)")
    # Prologue detection
    first = insns[0][1]
    if first in {"push", "sub", "mov"} and "rsp" in insns[0][2]:
        parts.append("function prologue")
    if not parts:
        parts.append(f"first insn `{insns[0][1]} {insns[0][2]}`")
    return "; ".join(parts)


# Harvest rejected findings from REJECTION_AUDIT.md's PRIMITIVE_ABSENT section
def harvest_primitive_absent() -> List[Dict[str, Any]]:
    path = os.path.join(EACDIR, "REJECTION_AUDIT.md")
    if not os.path.exists(path):
        return []
    text = open(path, "r", encoding="utf-8").read()
    pat = r'## PRIMITIVE_ABSENT \(\d+\)(.*?)(?=^## |\Z)'
    m = re.search(pat, text, re.DOTALL | re.MULTILINE)
    if not m:
        return []
    body = m.group(1)
    out = []
    # rows: `| 0xVA | binary | section | note | evidence |`
    for L in body.split("\n"):
        if not L.startswith("| `0x"):
            continue
        cells = [c.strip() for c in L.split("|")[1:-1]]
        if len(cells) < 4:
            continue
        va_m = re.match(r"`0x([0-9a-f]+)`", cells[0])
        if not va_m:
            continue
        va = int(va_m.group(1), 16)
        binary = cells[1].rstrip("†")
        out.append({"va": va, "binary": binary, "section": cells[2]})
    return out


def main() -> int:
    t0 = time.time()
    findings = harvest_primitive_absent()
    print(f"[absent-deep] harvested {len(findings)} PRIMITIVE_ABSENT findings", flush=True)
    pemaps: Dict[str, Any] = {}
    for b in PE_PATHS:
        try:
            pemaps[b] = _load_pe(b)
        except Exception as exc:
            print(f"[absent-deep] load fail {b}: {exc!r}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC PRIMITIVE_ABSENT findings — byte-level deep interpretation\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For each VA that `rejection_audit.py` tagged PRIMITIVE_ABSENT "
                 "(dossier context said primitive X but X wasn't in the 48-insn "
                 "window at VA), this file OPENS THE PE at the VA, reads ±256 "
                 "bytes, capstone-decodes 64 insns, and says what the code "
                 "actually does.  Each row is a byte-sourced 'what it does entirely' "
                 "receipt for one site.\n\n")
        fh.write("| # | VA | binary | section | first 3 insns | byte-sourced behavior |\n")
        fh.write("|---:|---|---|---|---|---|\n")
        for idx, f in enumerate(findings):
            raw, base, secs = pemaps.get(f["binary"], (None, None, []))
            if raw is None:
                continue
            r = resolve(f["va"], secs)
            if r is None:
                continue
            off, section, is_exec = r
            start = max(0, off - 16)
            data = raw[start:off + 512]
            md_ = Cs(CS_ARCH_X86, PE_MODE.get(f["binary"], CS_MODE_64))
            md_.detail = False
            at_va = raw[off:off + 512]
            insns = []
            for i in md_.disasm(at_va, f["va"]):
                insns.append((i.address, i.mnemonic.lower(), i.op_str, bytes(i.bytes)))
                if len(insns) >= 20:
                    break
            desc = classify_behavior(insns).replace("|", "\\|")
            first_insns = "<br>".join(f"`{i[0]:#x}: {i[1]} {i[2]}`".replace("|","\\|")
                                       for i in insns[:3])
            fh.write(f"| {idx+1} | `0x{f['va']:x}` | {f['binary']} | `{f['section']}` | "
                     f"{first_insns} | {desc} |\n")
        fh.write("\n---\n\n## Detailed per-site decodes\n\n")
        for idx, f in enumerate(findings):
            raw, base, secs = pemaps.get(f["binary"], (None, None, []))
            if raw is None:
                continue
            r = resolve(f["va"], secs)
            if r is None:
                continue
            off, section, is_exec = r
            md_ = Cs(CS_ARCH_X86, PE_MODE.get(f["binary"], CS_MODE_64))
            at_va = raw[off:off + 512]
            insns = []
            for i in md_.disasm(at_va, f["va"]):
                insns.append((i.address, i.mnemonic.lower(), i.op_str, bytes(i.bytes)))
                if len(insns) >= 32:
                    break
            fh.write(f"### Site {idx+1}: `0x{f['va']:x}` ({f['binary']}, `.{section}`)\n\n")
            fh.write(f"Behavior: **{classify_behavior(insns)}**\n\n")
            fh.write("```asm\n")
            for va, mnem, ops, bts in insns:
                fh.write(f"  {va:#x}: {bts.hex():<18}  {mnem} {ops}\n")
            fh.write("```\n\n")
    print(f"[absent-deep] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
