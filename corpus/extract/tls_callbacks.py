#!/usr/bin/env python3
"""
tls_callbacks.py — for every PE that has TLS callbacks, open the PE at
each callback VA and capstone-decode the first ~32 instructions.

Output: TLS_CALLBACKS.md
"""

from __future__ import annotations

import os
import struct
import sys
import time
from typing import Any, Dict, List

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
OUT_MD = os.path.join(EACDIR, "TLS_CALLBACKS.md")


def enumerate_tls_cbs(binary: str, path: str):
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=False)
    base = pe.OPTIONAL_HEADER.ImageBase
    cbs = []
    if hasattr(pe, "DIRECTORY_ENTRY_TLS") and pe.DIRECTORY_ENTRY_TLS:
        cb_va = pe.DIRECTORY_ENTRY_TLS.struct.AddressOfCallBacks
        if cb_va:
            cb_rva = cb_va - base
            try:
                offset = pe.get_offset_from_rva(cb_rva)
            except Exception:
                return cbs
            ptr_size = 8 if pe.FILE_HEADER.Machine == 0x8664 else 4
            while True:
                if offset + ptr_size > len(raw):
                    break
                val = int.from_bytes(raw[offset:offset+ptr_size], "little")
                if val == 0:
                    break
                cbs.append(val)
                offset += ptr_size
    return cbs


def disasm_at_va(raw: bytes, pe: pefile.PE, va: int, mode, insn_count: int = 32):
    for s in pe.sections:
        va_s = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if va_s <= va < va_e:
            off = s.PointerToRawData + (va - va_s)
            data = raw[off:off + 256]
            md_ = Cs(CS_ARCH_X86, mode)
            md_.detail = False
            out = []
            for i in md_.disasm(data, va):
                out.append((i.address, i.mnemonic, i.op_str, bytes(i.bytes).hex()))
                if len(out) >= insn_count:
                    break
            return out, s.Name.rstrip(b"\x00").decode("ascii","ignore")
    return [], "?"


def main() -> int:
    t0 = time.time()
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every PE TLS Callback — byte-decoded\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every TLS callback listed in each EAC PE's TLS directory, "
                 "with capstone decode of the first 32 instructions.\n\n")
        any_found = False
        for b, p in PE_PATHS.items():
            raw = open(p, "rb").read()
            pe = pefile.PE(p, fast_load=False)
            cbs = enumerate_tls_cbs(b, p)
            fh.write(f"## {b}\n\n")
            if not cbs:
                fh.write("_(no TLS callbacks)_\n\n")
                continue
            any_found = True
            fh.write(f"TLS callback count: **{len(cbs)}**\n\n")
            mode = PE_MODE.get(b, CS_MODE_64)
            for i, va in enumerate(cbs):
                fh.write(f"### Callback {i+1} @ `0x{va:x}`\n\n")
                insns, section = disasm_at_va(raw, pe, va, mode, 32)
                fh.write(f"- Resides in `.{section}` section\n\n")
                if not insns:
                    fh.write("_(VA outside any section or no decode)_\n\n")
                    continue
                fh.write("```asm\n")
                for va_i, mn, ops, hx in insns:
                    fh.write(f"  {va_i:#x}: {hx:<18}  {mn} {ops}\n")
                fh.write("```\n\n")
        if not any_found:
            fh.write("\n## Summary\n\nNo TLS callbacks in any EAC PE.\n")
            print("[tls] no TLS callbacks across any EAC PE", flush=True)
        else:
            print("[tls] decoded TLS callbacks for PEs that have them", flush=True)
    print(f"[tls] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
