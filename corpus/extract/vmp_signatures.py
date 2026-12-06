#!/usr/bin/env python3
"""
vmp_signatures.py — byte-grep known VMProtect handler/dispatcher byte
patterns across every PE.
"""

from __future__ import annotations

import os, sys, time
from typing import Any, Dict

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
OUT_MD = os.path.join(EACDIR, "VMP_SIGNATURES.md")

# VMProtect-specific byte patterns:
SIGNATURES = [
    ("lea rsp,[rsp-0x1c0] VMENTER",       bytes.fromhex("488da42440feffff")),
    ("movabs ...fmix64 M1",               bytes.fromhex("cd8c55edd7af51ff")),
    ("movabs ...fmix64 M2",               bytes.fromhex("53ec851afeb9cec4")),
    ("movabs ...xxHash64 PRIME1",         bytes.fromhex("87ca5eb185377370"[::-1] if False else "8777eb85b179379e".replace("", "")) if False else bytes.fromhex("8777eb85b179379e")),  # placeholder
    ("jmp qword ptr [r13+rcx*8+disp]",    bytes.fromhex("41ff64cd")),  # jmp qword ptr [r13+rcx*8+8]
    ("movabs rax,0xff51afd7ed558ccd (fmix M1 load)", bytes.fromhex("48b8cd8c55edd7af51ff")),
    ("imul rax, rcx  VMP mixer",          bytes.fromhex("480fafc1")),
    ("shr rax, 0x3c VMP opcode-extract",  bytes.fromhex("48c1e83c")),
    ("shl ecx, 0x15 VMP VIP-pack",        bytes.fromhex("c1e115")),
    ("shr r13, 0x15 VMP VIP-unpack",      bytes.fromhex("49c1ed15")),
    ("and dl, 0x3f VMP 6-bit opcode",     bytes.fromhex("80e23f")),
    ("ret 0 (handler exit)",              bytes.fromhex("c20000")),
]


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Dict[str, int]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        counts = {}
        for label, needle in SIGNATURES:
            if not needle: continue
            c = 0
            start = 0
            while True:
                pos = raw.find(needle, start)
                if pos < 0: break
                c += 1
                start = pos + 1
            counts[label] = c
        per_bin[b] = counts
        print(f"[vmp] {b}: scanned", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC VMProtect Handler/Dispatcher Byte-Signature Scan\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep known VMProtect byte-level patterns across every PE.\n\n")
        # Build table: signature × binary
        all_sigs = [label for label, _ in SIGNATURES if _]
        fh.write("| signature | " + " | ".join(PE_PATHS.keys()) + " |\n")
        fh.write("|---|" + "---:|"*len(PE_PATHS) + "\n")
        for label in all_sigs:
            row = [str(per_bin[b].get(label, 0)) for b in PE_PATHS]
            fh.write(f"| `{label}` | " + " | ".join(row) + " |\n")
        fh.write("\n")
    print(f"[vmp] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
