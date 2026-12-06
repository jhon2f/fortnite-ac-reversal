#!/usr/bin/env python3
"""
bdll_dispatcher_table.py - scan the bdll dispatcher-table region
0x180228f00..0x180229400 and byte-identify every dispatcher entry.

Each dispatcher starts with `e9 rel32` (jmp into VMP chain) followed by
specific setup instructions. Pattern-match + decode each.
"""

from __future__ import annotations

import os, struct, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
OUT = os.path.join(EACDIR, "BDLL_DISPATCHER_TABLE.md")

SCAN_START = 0x180228f00
SCAN_END = 0x180229400


def va_to_offset(pe: pefile.PE, va: int) -> int:
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def main() -> int:
    pe = pefile.PE(P, fast_load=True)
    raw = open(P, "rb").read()
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    base_off = va_to_offset(pe, SCAN_START)

    # Find every `e9 XX XX XX XX` followed by valid instruction patterns.
    # A dispatcher entry is a jmp followed by a short setup sequence.
    # Simple heuristic: scan for `e9` bytes where next instruction looks like
    # `mov rax, [r12+0x48]` (49 8b 44 24 48) or `mov rax, [r12]` (49 8b 04 24)
    # or `mov rax, [r12+0xb8]` (49 8b 84 24 b8 00 00 00)

    dispatchers = []
    va = SCAN_START
    off = base_off
    end_off = va_to_offset(pe, SCAN_END)

    i = off
    while i < end_off - 16:
        # Is this a dispatcher start? Check for `e9 XX XX XX XX` + specific
        # follow-up patterns.
        if raw[i] == 0xe9:
            # Following byte check: must be an r12-indexed load or similar
            nxt = raw[i+5:i+13]
            is_disp = False
            # Pattern: mov rax, [r12+disp8] = 49 8b 44 24 XX
            if len(nxt) >= 5 and nxt[0] == 0x49 and nxt[1] == 0x8b and nxt[2] == 0x44 and nxt[3] == 0x24:
                is_disp = True
            # Pattern: mov rax, [r12] = 49 8b 04 24
            elif len(nxt) >= 4 and nxt[0] == 0x49 and nxt[1] == 0x8b and nxt[2] == 0x04 and nxt[3] == 0x24:
                is_disp = True
            # Pattern: mov rXX, [r12+disp32] = 49 8b ?4 24 (where ? is 84, 8c, 94, 9c, b4, bc)
            elif len(nxt) >= 8 and nxt[0] == 0x49 and nxt[1] == 0x8b and nxt[3] == 0x24 and nxt[2] in (0x84, 0x8c, 0x94, 0x9c, 0xb4, 0xbc, 0xa4):
                is_disp = True
            # Pattern: mov esi/eax/ecx, imm32 = b8/b9/be XX XX XX XX
            elif len(nxt) >= 5 and nxt[0] in (0xb8, 0xb9, 0xba, 0xbb, 0xbe, 0xbf):
                is_disp = True
            # Pattern: fc (cld) followed by call (see §5ck site 3)
            elif len(nxt) >= 1 and nxt[0] == 0xfc:
                is_disp = True

            if is_disp:
                # Decode jmp target
                rel = struct.unpack_from("<i", raw, i+1)[0]
                this_va = SCAN_START + (i - base_off)
                jmp_target = this_va + 5 + rel
                # Peek at next 40 instructions to characterize
                head = raw[i:i+128]
                writes_subtype = None
                writes_context = []
                reads_ctx_slots = []
                dispatch_delta = None
                for insn in md.disasm(head, this_va):
                    s = f"{insn.mnemonic} {insn.op_str}"
                    if "jmp" in insn.mnemonic and insn.address > this_va + 32:
                        break
                    # mov qword ptr [r12 + 0x190], imm
                    if "r12 + 0x190" in insn.op_str and "mov" in insn.mnemonic:
                        # extract imm
                        if ", 0x" in insn.op_str:
                            try:
                                writes_subtype = int(insn.op_str.split(", 0x")[-1], 16)
                            except ValueError:
                                pass
                    # mov qword ptr [rax + 0x..], ...
                    if insn.mnemonic == "mov" and insn.op_str.startswith("qword ptr [rax +"):
                        writes_context.append(insn.op_str[:40])
                    # Collect r12-slot reads
                    if "[r12" in insn.op_str and "mov" in insn.mnemonic and insn.op_str.startswith(("rax", "rcx", "rdx", "rsi", "rdi", "r8", "r9")):
                        reads_ctx_slots.append(insn.op_str[:40])
                    # add rax/rsi/rcx, imm after r12 read = dispatch
                    if insn.mnemonic in ("add",) and "0x" in insn.op_str and ", 0x" in insn.op_str:
                        parts = insn.op_str.split(", 0x")
                        if len(parts) == 2 and parts[0] in ("rax", "rsi", "rcx"):
                            try:
                                dispatch_delta = int(parts[1].split(" ")[0], 16)
                            except ValueError:
                                pass
                dispatchers.append({
                    "va": this_va,
                    "jmp_target": jmp_target,
                    "writes_subtype": writes_subtype,
                    "writes_context": writes_context,
                    "reads_ctx_slots": reads_ctx_slots[:4],
                    "dispatch_delta": dispatch_delta,
                })
                # Skip ahead to avoid re-matching inside this dispatcher
                i += 40
                continue
        i += 1

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(f"# bdll Dispatcher-Table Enumeration (region "
                 f"`0x{SCAN_START:x}..0x{SCAN_END:x}`)\n\n")
        fh.write(f"Found {len(dispatchers)} dispatcher-entry candidates.\n\n")
        fh.write("| # | VA | jmp -> | subtype | dispatch +offset | context writes | ctx reads |\n")
        fh.write("|---:|---|---|---|---|---|---|\n")
        for n, d in enumerate(dispatchers):
            subtype = "-"
            if d["writes_subtype"] is not None:
                v = d["writes_subtype"]
                if v > 0x7fffffffffffffff: v = v - 0x10000000000000000
                subtype = f"`0x{v:x}`"
            ctx_w = ", ".join(d["writes_context"]) if d["writes_context"] else "-"
            ctx_r = ", ".join(f"`{s}`" for s in d["reads_ctx_slots"]) if d["reads_ctx_slots"] else "-"
            dd = f"`+0x{d['dispatch_delta']:x}`" if d["dispatch_delta"] else "-"
            fh.write(f"| {n+1} | `0x{d['va']:x}` | `0x{d['jmp_target']:x}` | "
                     f"{subtype} | {dd} | {ctx_w} | {ctx_r} |\n")
        fh.write("\n")

    pe.close()
    print(f"[dt] found {len(dispatchers)} dispatchers in region, wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
