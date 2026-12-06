#!/usr/bin/env python3
"""
bdll_machframe_sites.py - locate the 3 RUNTIME_FUNCTION entries in bdll
whose UNWIND_CODE stream contains UWOP_PUSH_MACHFRAME (10). Dump their
BeginAddress, EndAddress, and first 30 instructions.
"""

from __future__ import annotations

import os, struct, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
OUT = os.path.join(EACDIR, "BDLL_MACHFRAME_SITES.md")


def rva_to_offset(pe: pefile.PE, rva: int) -> int:
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def main() -> int:
    raw = open(P, "rb").read()
    pe = pefile.PE(P, fast_load=True)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]
    ])
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    image_base = pe.OPTIONAL_HEADER.ImageBase

    sites = []
    for rf in pe.DIRECTORY_ENTRY_EXCEPTION:
        uinfo_off = rva_to_offset(pe, rf.struct.UnwindData)
        if uinfo_off < 0 or uinfo_off + 4 > len(raw): continue
        count_of_codes = raw[uinfo_off + 2]
        has_machframe = False
        i = 0
        while i < count_of_codes:
            base = uinfo_off + 4 + i*2
            if base + 2 > len(raw): break
            opcode = raw[base + 1] & 0xF
            if opcode == 10:
                has_machframe = True
                break
            if opcode == 1: i += 2 if ((raw[base+1] >> 4) & 0xF) == 1 else 1
            elif opcode in (4, 8): i += 1
            elif opcode in (5, 9): i += 2
            i += 1
        if has_machframe:
            sites.append({
                "BeginAddress": rf.struct.BeginAddress,
                "EndAddress": rf.struct.EndAddress,
                "UnwindData": rf.struct.UnwindData,
                "uinfo_off": uinfo_off,
            })

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# bdll UWOP_PUSH_MACHFRAME Site Investigation\n\n")
        fh.write(f"Total sites found: {len(sites)}\n\n")
        for i, s in enumerate(sites):
            va_begin = image_base + s["BeginAddress"]
            va_end = image_base + s["EndAddress"]
            size = s["EndAddress"] - s["BeginAddress"]
            # Find host section
            host = "?"
            for sec in pe.sections:
                if sec.VirtualAddress <= s["BeginAddress"] < sec.VirtualAddress + max(sec.Misc_VirtualSize, sec.SizeOfRawData):
                    host = sec.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
                    break
            off = rva_to_offset(pe, s["BeginAddress"])
            fh.write(f"## Site {i+1}: RVA `0x{s['BeginAddress']:x}` - `0x{s['EndAddress']:x}`\n\n")
            fh.write(f"- VA: `0x{va_begin:x}` - `0x{va_end:x}`\n")
            fh.write(f"- Size: {size:,} bytes\n")
            fh.write(f"- Host section: `{host}`\n")
            fh.write(f"- UnwindData RVA: `0x{s['UnwindData']:x}` (file offset `0x{s['uinfo_off']:x}`)\n\n")
            # Dump UNWIND_CODE sequence
            uinfo_off = s["uinfo_off"]
            ver_flags = raw[uinfo_off]
            version = ver_flags & 0x7
            flags = (ver_flags >> 3) & 0x1F
            prolog_size = raw[uinfo_off + 1]
            count_of_codes = raw[uinfo_off + 2]
            frame_reg_offs = raw[uinfo_off + 3]
            fh.write(f"### UNWIND_INFO decode\n\n")
            fh.write(f"- version: {version}\n")
            fh.write(f"- flags: `0x{flags:x}` ({'EHANDLER ' if flags & 1 else ''}{'UHANDLER ' if flags & 2 else ''}{'CHAININFO ' if flags & 4 else ''})\n")
            fh.write(f"- prolog size: {prolog_size}\n")
            fh.write(f"- count of codes: {count_of_codes}\n")
            fh.write(f"- frame register / offset: `0x{frame_reg_offs:02x}`\n\n")
            fh.write("### UNWIND_CODE sequence\n\n")
            fh.write("```\n")
            UWOP = {0:"PUSH_NONVOL",1:"ALLOC_LARGE",2:"ALLOC_SMALL",3:"SET_FPREG",
                    4:"SAVE_NONVOL",5:"SAVE_NONVOL_FAR",8:"SAVE_XMM128",
                    9:"SAVE_XMM128_FAR",10:"PUSH_MACHFRAME"}
            REGS = ["RAX","RCX","RDX","RBX","RSP","RBP","RSI","RDI",
                    "R8","R9","R10","R11","R12","R13","R14","R15"]
            j = 0
            while j < count_of_codes:
                base = uinfo_off + 4 + j*2
                offs = raw[base]
                opbyte = raw[base + 1]
                opcode = opbyte & 0xF
                op_info = (opbyte >> 4) & 0xF
                name = UWOP.get(opcode, f"op{opcode}")
                detail = ""
                if opcode == 0 and op_info < 16: detail = f" reg={REGS[op_info]}"
                elif opcode == 2: detail = f" size={((op_info+1)*8)}"
                elif opcode == 10: detail = f" machine_frame_type={op_info} (0=w/o errcode, 1=with errcode)"
                fh.write(f"  [{j}] offs=0x{offs:02x} op={opcode:2d} info=0x{op_info:x} {name}{detail}\n")
                if opcode == 1: j += 2 if op_info == 1 else 1
                elif opcode in (4, 8): j += 1
                elif opcode in (5, 9): j += 2
                j += 1
            fh.write("```\n\n")
            # First 30 instructions of the function body
            if off >= 0:
                head = raw[off:off + min(size, 256)]
                fh.write("### First 30 instructions\n\n```asm\n")
                for k, insn in enumerate(md.disasm(head, va_begin)):
                    if k >= 30: break
                    fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
                fh.write("```\n\n")

    pe.close()
    print(f"wrote {OUT} ({len(sites)} sites)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
