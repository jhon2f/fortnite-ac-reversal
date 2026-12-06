#!/usr/bin/env python3
"""
enumerate_resolver_sites.py - byte-enumerate EVERY resolver call site in
the driver matching the pattern surfaced in §5cu+§5cv (MinaMeow confirmed).

Pattern: `imul regN_d, regM_d, imm32; xor regN_d, imm32` — the per-call-site
dispatch-id mixer. Each unique (K, S) pair identifies one resolved API.
"""
from __future__ import annotations
import os, struct, sys
from collections import Counter
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = r"C:\Users\user\Downloads\eac\RESOLVER_SITES_ENUM.md"


def rva_to_offset(pe: pefile.PE, rva: int) -> int:
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def off_to_va(pe: pefile.PE, off: int) -> int:
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress + (off - s.PointerToRawData)
    return 0


def main() -> int:
    raw = open(P, "rb").read()
    pe = pefile.PE(P, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase

    # Find all exec sections
    sections = []
    for s in pe.sections:
        if s.Characteristics & 0x20000000:
            sections.append((s.PointerToRawData,
                             s.PointerToRawData + s.SizeOfRawData,
                             base + s.VirtualAddress,
                             s.Name.rstrip(b"\x00").decode("latin-1", "replace")))

    # Pattern A: `imul reg32, reg32, imm32; xor reg32, imm32`
    # 32-bit imul encoding: 69 /r imm32 → variable prefixes
    #   imul edx, ecx, imm32   = 69 D1 XX XX XX XX  (ModRM = D1)
    #   imul ebx, r14d, imm32  = 41 69 DE XX XX XX XX (REX.B=0x41 + 69 DE)
    #   imul ecx, r14d, imm32  = 41 69 CE XX XX XX XX
    # Followed by: `xor reg32, imm32`
    #   xor edx, imm32         = 81 F2 XX XX XX XX  (ModRM = F2)
    #   xor ebx, imm32         = 81 F3 XX XX XX XX
    #   xor r9d, imm32         = 41 81 F1 XX XX XX XX
    # Scan with capstone for accuracy.

    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True

    resolver_sites = []
    seen_offsets = set()

    for raw_s, raw_e, va_s, name in sections:
        pos = raw_s
        while pos < raw_e - 16:
            # Look for either `69` or `41 69` at current pos (imul imm32)
            if raw[pos] == 0x69 or (raw[pos] == 0x41 and pos + 1 < raw_e and raw[pos+1] == 0x69):
                # Try to disassemble 16 bytes starting here
                try:
                    insns = list(md.disasm(raw[pos:pos+32], base + (pos - raw_s) + (va_s - base)))
                    if (len(insns) >= 2
                        and insns[0].mnemonic == "imul"
                        and insns[1].mnemonic == "xor"
                        and ", 0x" in insns[0].op_str
                        and ", 0x" in insns[1].op_str):
                        # Parse K and S
                        try:
                            op_parts = insns[0].op_str.split(", ")
                            K = int(op_parts[-1], 16)
                            xor_parts = insns[1].op_str.split(", ")
                            S = int(xor_parts[-1], 16)
                            # Only accept if both are "big" immediates (likely resolver dispatch)
                            if K > 0xFF and S > 0xFF:
                                va = base + (pos - raw_s) + (va_s - base)
                                resolver_sites.append({
                                    "va": va,
                                    "off": pos,
                                    "section": name,
                                    "K": K, "S": S,
                                    "mnemonic1": insns[0].op_str,
                                    "mnemonic2": insns[1].op_str,
                                })
                                pos += insns[0].size + insns[1].size
                                continue
                        except (ValueError, IndexError):
                            pass
                except Exception:
                    pass
            pos += 1

    # Analyze
    K_counter = Counter(d["K"] for d in resolver_sites)
    S_counter = Counter(d["S"] for d in resolver_sites)
    KS_counter = Counter((d["K"], d["S"]) for d in resolver_sites)
    sections_counter = Counter(d["section"] for d in resolver_sites)

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# EAC Driver Resolver-Site Enumeration\n\n")
        fh.write(f"Byte-pattern: `imul reg32, reg32, K32; xor reg32, S32` scan over all exec sections.\n\n")
        fh.write(f"- Total resolver sites found: **{len(resolver_sites)}**\n")
        fh.write(f"- Unique K multipliers: **{len(K_counter)}**\n")
        fh.write(f"- Unique S xor-constants: **{len(S_counter)}**\n")
        fh.write(f"- Unique (K, S) pairs: **{len(KS_counter)}**\n\n")

        fh.write("## Section distribution\n\n")
        fh.write("| section | sites |\n|---|---:|\n")
        for sec, c in sections_counter.most_common():
            fh.write(f"| `{sec}` | {c} |\n")
        fh.write("\n")

        fh.write("## Top-30 most-frequent (K, S) pairs\n\n")
        fh.write("| K (imul const) | S (xor const) | occurrences |\n|---|---|---:|\n")
        for (K, S), c in KS_counter.most_common(30):
            fh.write(f"| `0x{K:x}` | `0x{S:x}` | {c} |\n")
        fh.write("\n")

        fh.write("## First 50 resolver sites — detailed\n\n")
        fh.write("| # | VA | section | K | S | pattern |\n|---:|---|---|---|---|---|\n")
        for i, d in enumerate(resolver_sites[:50]):
            fh.write(f"| {i+1} | `0x{d['va']:x}` | `{d['section']}` | `0x{d['K']:x}` | `0x{d['S']:x}` | `{d['mnemonic1']}; {d['mnemonic2']}` |\n")
        fh.write("\n")

    pe.close()
    print(f"found {len(resolver_sites)} resolver sites, {len(KS_counter)} unique (K,S) pairs")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
