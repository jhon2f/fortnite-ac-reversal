#!/usr/bin/env python3
"""
fmix64_dump_hashes.py - re-run §71's logic but output ONLY the 1,059
unique imm64 values as a flat text file, one per line in hex.
"""
from __future__ import annotations
import os, re, struct, sys
from collections import Counter
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
DRIVER = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT_TXT = os.path.join(EACDIR, "fmix64_hashes.txt")

M1_LE = bytes.fromhex("cd8c55edd7af51ff")


def main() -> int:
    raw = open(DRIVER, "rb").read()
    pe = pefile.PE(DRIVER, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    sections = []
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        sections.append((s.PointerToRawData, s.PointerToRawData + s.SizeOfRawData,
                         va_s, bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)))
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False

    hashes = Counter()
    for raw_s, raw_e, va_s, ex in sections:
        if not ex: continue
        buf = raw[raw_s:raw_e]
        start = 0
        while True:
            pos = buf.find(M1_LE, start)
            if pos < 0: break
            # look back ~96 bytes for movabs reg, imm64
            win_s = max(0, pos - 96)
            win = buf[win_s:pos]
            # scan for every `48 b8..bf XX XX XX XX XX XX XX XX` pattern = movabs rNN, imm64
            # REX.W=48, opcode B8..BF = movabs r0..r7 (and with 48 49 for r8..r15 add REX.B)
            i = 0
            while i < len(win) - 10:
                b0, b1 = win[i], win[i+1]
                # REX.W movabs: 48 B8..BF  or  49 B8..BF
                if b0 in (0x48, 0x49) and 0xb8 <= b1 <= 0xbf:
                    imm = struct.unpack_from("<Q", win, i + 2)[0]
                    hashes[imm] += 1
                    i += 10
                    continue
                i += 1
            start = pos + 1

    # Filter out degenerate values (very small/very large that are clearly not hashes)
    # Keep everything for now - caller can filter
    with open(OUT_TXT, "w") as fh:
        for h, _c in hashes.most_common():
            fh.write(f"{h:016x}\n")
    print(f"wrote {len(hashes)} unique hashes to {OUT_TXT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
