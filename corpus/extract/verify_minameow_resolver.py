#!/usr/bin/env python3
"""
verify_minameow_resolver.py - byte-verify MinaMeow's Nov-2026 UC claims
about the EAC driver's API resolver against OUR driver sample.

Checks:
1. 12 multiplier constants MinaMeow catalogued — do they appear as imm64 in our driver's .text?
2. Resolver byte-pattern at RVA 0x21495 — does it match our bytes there?
3. Addressing idioms: `neg rax; mov rdx,[rcx+rax]` @ RVA 0x8B253, `sub r10,rcx` @ 0x122B7F
4. 32-bit variant: `imul ecx,r13d,0x19F83942; xor ecx,0x2F34FC7B` @ 0x122BB7
5. Backing pool region 0x302640..0x30B5A8 — how many 8-byte values?
6. Top-reader sites 0x122B6C, 0x084122, 0x07EDED — what do they contain?
"""
from __future__ import annotations
import os, struct, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = r"C:\Users\user\Downloads\eac\VERIFY_MINAMEOW_RESOLVER.md"

MULTIPLIERS = [
    0x40AA7C5B80C670F3,
    0x6BDA2DE65E67AC64,
    0x3B93F13D663608E5,
    0xE32AB254512044E6,
    0xCE85B092C28DC0C2,
    0x4184EE92079B85D5,
    0xC351225F85EEC1CB,
    0x7544DBE290F73374,
    0x0F429BCED6E7FBF5,
    0x2702763407B864F8,
    0x8C4A27E4BC905BC9,
    0x16A493048208C5AC,
]

# RVAs to check (per MinaMeow)
RESOLVER_RVA = 0x21495
IDIOM_NEG_RVA = 0x8B253
IDIOM_SUB_RVA = 0x122B7F
VARIANT32_RVA = 0x122BB7
POOL_START_RVA = 0x302640
POOL_END_RVA = 0x30B5A8
TOP_READERS = [0x122B6C, 0x084122, 0x07EDED]
HEAD_SLOTS = [0x308B80, 0x3057F8, 0x30CC78, 0x30CCD8]  # +FltRegisterFilter IAT slot


def rva_to_offset(pe: pefile.PE, rva: int) -> int:
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def main() -> int:
    raw = open(P, "rb").read()
    pe = pefile.PE(P, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    md = Cs(CS_ARCH_X86, CS_MODE_64)

    lines = []
    lines.append("# Byte-Verify MinaMeow Nov-2026 EAC Resolver Claims\n")
    lines.append(f"Driver: `{P}`\n")
    lines.append(f"Image base: `0x{base:x}`\n")
    lines.append(f"Driver SHA matches MinaMeow's (0bbe6d48...) per §5bz overlay findings\n\n")

    # 1. Multiplier constants — scan for each
    lines.append("## 1. Multiplier-constant byte-presence\n\n")
    lines.append("| multiplier | hits in driver bytes | file offsets (first 3) |\n")
    lines.append("|---|---:|---|\n")
    for mult in MULTIPLIERS:
        needle = struct.pack("<Q", mult)
        hits = []
        start = 0
        while True:
            p = raw.find(needle, start)
            if p < 0: break
            hits.append(p)
            start = p + 1
        offs = ", ".join(f"`0x{h:x}`" for h in hits[:3])
        lines.append(f"| `0x{mult:016x}` | {len(hits)} | {offs or '(none)'} |\n")
    lines.append("\n")

    # 2. Resolver at 0x21495
    lines.append(f"## 2. Resolver at RVA `0x{RESOLVER_RVA:x}` — first 32 insns\n\n")
    off = rva_to_offset(pe, RESOLVER_RVA)
    va = base + RESOLVER_RVA
    if off >= 0:
        head = raw[off:off+256]
        lines.append(f"- File offset: `0x{off:x}`, VA `0x{va:x}`\n\n")
        lines.append("```asm\n")
        for i, insn in enumerate(md.disasm(head, va)):
            if i >= 32: break
            lines.append(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
        lines.append("```\n\n")
    else:
        lines.append("**NOT in any section.** RVA out of range for our build.\n\n")

    # 3. Neg-form at 0x8B253
    lines.append(f"## 3. Neg-form idiom at RVA `0x{IDIOM_NEG_RVA:x}` — first 10 insns\n\n")
    off = rva_to_offset(pe, IDIOM_NEG_RVA)
    va = base + IDIOM_NEG_RVA
    if off >= 0:
        head = raw[off:off+80]
        lines.append(f"- File offset: `0x{off:x}`, VA `0x{va:x}`\n\n")
        lines.append("```asm\n")
        for i, insn in enumerate(md.disasm(head, va)):
            if i >= 10: break
            lines.append(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
        lines.append("```\n\n")
    else:
        lines.append("**NOT in section.**\n\n")

    # 4. Sub-form at 0x122B7F
    lines.append(f"## 4. Sub-form idiom at RVA `0x{IDIOM_SUB_RVA:x}` — first 10 insns\n\n")
    off = rva_to_offset(pe, IDIOM_SUB_RVA)
    va = base + IDIOM_SUB_RVA
    if off >= 0:
        head = raw[off:off+80]
        lines.append(f"- File offset: `0x{off:x}`, VA `0x{va:x}`\n\n")
        lines.append("```asm\n")
        for i, insn in enumerate(md.disasm(head, va)):
            if i >= 10: break
            lines.append(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
        lines.append("```\n\n")
    else:
        lines.append("**NOT in section.**\n\n")

    # 5. 32-bit variant at 0x122BB7
    lines.append(f"## 5. 32-bit variant at RVA `0x{VARIANT32_RVA:x}` — first 10 insns\n\n")
    off = rva_to_offset(pe, VARIANT32_RVA)
    va = base + VARIANT32_RVA
    if off >= 0:
        head = raw[off:off+80]
        lines.append(f"- File offset: `0x{off:x}`, VA `0x{va:x}`\n\n")
        lines.append("```asm\n")
        for i, insn in enumerate(md.disasm(head, va)):
            if i >= 10: break
            lines.append(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
        lines.append("```\n\n")
    else:
        lines.append("**NOT in section.**\n\n")

    # Also byte-grep for the 32-bit imm constants
    V32_IMM1 = struct.pack("<I", 0x19F83942)
    V32_IMM2 = struct.pack("<I", 0x2F34FC7B)
    lines.append("### 32-bit variant immediate byte-grep (`0x19F83942` and `0x2F34FC7B`)\n")
    lines.append(f"- `0x19F83942` occurrences: {raw.count(V32_IMM1)}\n")
    lines.append(f"- `0x2F34FC7B` occurrences: {raw.count(V32_IMM2)}\n\n")

    # 6. Backing pool region
    lines.append(f"## 6. Backing pool `0x{POOL_START_RVA:x}..0x{POOL_END_RVA:x}` sample\n\n")
    pool_off_start = rva_to_offset(pe, POOL_START_RVA)
    pool_off_end = rva_to_offset(pe, POOL_END_RVA)
    if pool_off_start >= 0:
        pool_bytes = pool_off_end - pool_off_start
        lines.append(f"- File range `0x{pool_off_start:x}..0x{pool_off_end:x}` = {pool_bytes} bytes = {pool_bytes//8} qwords\n")
        # Check which section
        host = "?"
        for s in pe.sections:
            if s.VirtualAddress <= POOL_START_RVA < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                host = s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
                break
        lines.append(f"- Host section: `{host}`\n\n")
        # Sample first 10 qwords
        lines.append("First 10 qwords:\n```\n")
        for i in range(10):
            off = pool_off_start + i*8
            v = struct.unpack_from("<Q", raw, off)[0]
            lines.append(f"[+0x{i*8:03x}]  0x{v:016x}\n")
        lines.append("```\n\n")
        # Count distinct nonzero values
        distinct = set()
        pos = pool_off_start
        while pos + 8 <= pool_off_end:
            v = struct.unpack_from("<Q", raw, pos)[0]
            if v != 0:
                distinct.add(v)
            pos += 8
        lines.append(f"- Distinct nonzero qwords in pool: {len(distinct)}\n")
        # Overlap with multiplier constants
        overlap = [m for m in MULTIPLIERS if m in distinct]
        lines.append(f"- Of the 12 MinaMeow multipliers, present in pool: {len(overlap)}/12 — "
                     + ", ".join(f"`0x{m:016x}`" for m in overlap) + "\n\n")

    # 7. Top-reader sites
    lines.append("## 7. Top-reader call sites\n\n")
    for rva in TOP_READERS:
        off = rva_to_offset(pe, rva)
        va = base + rva
        lines.append(f"### RVA `0x{rva:x}` (VA `0x{va:x}`)\n\n")
        if off < 0:
            lines.append("_(NOT in section)_\n\n")
            continue
        head = raw[off:off+64]
        lines.append("```asm\n")
        for i, insn in enumerate(md.disasm(head, va)):
            if i >= 10: break
            lines.append(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
        lines.append("```\n\n")

    # 8. Head slots
    lines.append("## 8. Head cells (RUNTIME-populated per MinaMeow)\n\n")
    for rva in HEAD_SLOTS:
        off = rva_to_offset(pe, rva)
        va = base + rva
        tag = " — FltRegisterFilter IAT slot" if rva == 0x30CCD8 else ""
        lines.append(f"### RVA `0x{rva:x}` (VA `0x{va:x}`){tag}\n\n")
        if off < 0:
            lines.append("_(NOT in section)_\n\n")
            continue
        # Dump 16 bytes
        bytes_at = raw[off:off+16]
        lines.append(f"Static bytes: `{bytes_at.hex()}`\n\n")

    # 9. splitmix64 constant
    lines.append("## 9. splitmix64 constant byte-grep (`0x9E3779B185EBCA87`)\n\n")
    needle = struct.pack("<Q", 0x9E3779B185EBCA87)
    hits = []
    start = 0
    while True:
        p = raw.find(needle, start)
        if p < 0: break
        hits.append(p)
        start = p + 1
    lines.append(f"Occurrences in driver: {len(hits)}\n")
    if hits:
        lines.append(f"First 5 offsets: " + ", ".join(f"`0x{h:x}`" for h in hits[:5]) + "\n")
    lines.append("\n")

    pe.close()
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.writelines(lines)
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
