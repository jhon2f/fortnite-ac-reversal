#!/usr/bin/env python3
# Disassemble each of the 8 hook-target trampolines in the eac_usermode stub.

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

STUB = r"C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll"
pe = pefile.PE(STUB, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
text_sec = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
text_va = ib + text_sec.VirtualAddress
text_bytes = text_sec.get_data()

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False

TRAMPS = [
    (0x1800020e3, 0x180002207, "NtAllocateVirtualMemory"),
    (0x180002207, 0x1800022ff, "NtReadVirtualMemory"),
    (0x1800022ff, 0x1800023f7, "NtWriteVirtualMemory"),
    (0x1800023f7, 0x18000250e, "NtProtectVirtualMemory"),
    (0x18000250e, 0x1800025ea, "NtQueryVirtualMemory"),
    (0x1800025ea, 0x1800026d9, "NtFreeVirtualMemory"),
    (0x1800026d9, 0x1800027f6, "NtFlushVirtualMemory"),
    (0x1800027f6, 0x180002902, "NtSetInformationVirtualMemory"),
]

for (begin, end, name) in TRAMPS:
    print(f"\n{'='*72}\n==  {name}  trampoline @ {begin:#x}..{end:#x}  (len {end-begin})\n{'='*72}")
    off = begin - text_va
    sub = text_bytes[off:end-text_va]
    for insn in md.disasm(sub, begin):
        print(f"  {insn.address:#x}  {insn.mnemonic:<8} {insn.op_str}")
