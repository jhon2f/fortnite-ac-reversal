#!/usr/bin/env python3
"""
driver_cluster2_and_helpers.py - decode driver cluster #2 (23 entries at
0x140247b90..0x140248148) and find driver's shared VMP enter/exit helpers
via call-target frequency across all dispatcher targets.
"""

from __future__ import annotations

import os, struct, sys
from collections import Counter
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = os.path.join(EACDIR, "DRIVER_CLUSTER2_AND_HELPERS.md")

CLUSTER2_START = 0x140247b90
CLUSTER2_END = 0x140248148 + 48


def va_to_offset(pe: pefile.PE, va: int) -> int:
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def main() -> int:
    pe = pefile.PE(P, fast_load=True)
    raw = open(P, "rb").read()
    base = pe.OPTIONAL_HEADER.ImageBase
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False

    # Decode cluster #2 dispatchers + collect every e8 (call) target from
    # the first 50 instructions of every discovered dispatcher chain target
    off2 = va_to_offset(pe, CLUSTER2_START)
    end2 = va_to_offset(pe, CLUSTER2_END)

    # Find dispatchers in cluster #2
    disps = []
    i = off2
    while i < end2 - 16:
        if raw[i] == 0xe9:
            nxt = raw[i+5:i+13]
            is_disp = False
            if len(nxt) >= 5 and nxt[0] == 0x49 and nxt[1] == 0x8b:
                if nxt[2] in (0x44,) and nxt[3] == 0x24: is_disp = True
                elif nxt[2] in (0x84, 0x8c, 0x94, 0x9c, 0xa4, 0xb4, 0xbc) and nxt[3] == 0x24: is_disp = True
                elif nxt[2] == 0x04 and nxt[3] == 0x24: is_disp = True
            elif len(nxt) >= 5 and nxt[0] in (0xb8, 0xb9, 0xba, 0xbb, 0xbe, 0xbf): is_disp = True
            elif len(nxt) >= 1 and nxt[0] == 0xfc: is_disp = True
            if is_disp:
                rel = struct.unpack_from("<i", raw, i+1)[0]
                va = CLUSTER2_START + (i - off2)
                disps.append({"va": va, "off": i, "target": va + 5 + rel})
                i += 20
                continue
        i += 1

    # For each dispatcher, follow the chain target and collect first 3
    # e8-call targets. These identify shared helpers.
    call_targets = Counter()
    for d in disps:
        tgt_off = va_to_offset(pe, d["target"])
        if tgt_off < 0: continue
        head = raw[tgt_off:tgt_off + 256]
        found = 0
        for insn in md.disasm(head, d["target"]):
            if insn.mnemonic == "call" and insn.op_str.startswith("0x"):
                try:
                    callee = int(insn.op_str, 16)
                    call_targets[callee] += 1
                    found += 1
                    if found >= 3: break
                except ValueError: pass

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(f"# driver Cluster #2 + Shared Helpers\n\n")
        fh.write(f"Cluster #2 span: `0x{CLUSTER2_START:x}..0x{CLUSTER2_END:x}`\n")
        fh.write(f"Dispatchers found: {len(disps)}\n\n")

        fh.write(f"## Cluster #2 dispatchers\n\n")
        fh.write("| # | VA | jmp -> | setup head |\n|---:|---|---|---|\n")
        for n, d in enumerate(disps):
            head = raw[d["off"]:d["off"] + 80]
            setup = []
            for insn in md.disasm(head, d["va"]):
                if insn.address > d["va"] and insn.mnemonic == "jmp": break
                s = f"{insn.mnemonic} {insn.op_str}"[:50]
                setup.append(s)
                if len(setup) >= 3: break
            setup_s = " ; ".join(setup).replace("|", "\\|")
            fh.write(f"| {n+1} | `0x{d['va']:x}` | `0x{d['target']:x}` | `{setup_s}` |\n")
        fh.write("\n")

        fh.write(f"## Shared helpers (top 10 most-called from chain targets)\n\n")
        fh.write("| rank | helper VA | call-count |\n|---:|---|---:|\n")
        for n, (helper, count) in enumerate(call_targets.most_common(10)):
            fh.write(f"| {n+1} | `0x{helper:x}` | {count} |\n")
        fh.write("\n")

        # Dump disasm of top-2 helpers
        fh.write("## Top-2 helper byte-decoded\n\n")
        for helper, count in call_targets.most_common(2):
            off = va_to_offset(pe, helper)
            if off < 0: continue
            head = raw[off:off + 256]
            fh.write(f"### Helper at `0x{helper:x}` (called {count} times from cluster #2 chains)\n\n")
            fh.write("```asm\n")
            for n_insn, insn in enumerate(md.disasm(head, helper)):
                if n_insn >= 30: break
                fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
            fh.write("```\n\n")

    pe.close()
    print(f"found {len(disps)} dispatchers + {len(call_targets)} distinct call targets; wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
