#!/usr/bin/env python3
"""Resolve first control-flow target for each unresolved EAC IOCTL handler."""
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"
HANDLERS = {
    0x22E007: 0xC79C0, 0x22E017: 0xCAEC2, 0x22E01B: 0xCB391,
    0x22E01F: 0xCB637, 0x22E023: 0xCC32F, 0x22E053: 0xCD4FA,
    0x22E05B: 0xCD89E, 0x22E063: 0xCDD2E, 0x22E067: 0xCE12D,
    0x22E06B: 0xCE405, 0x22E04F: 0xCD26C,
}

pe = pefile.PE(DRIVER, fast_load=True)
base = pe.OPTIONAL_HEADER.ImageBase
with open(DRIVER, "rb") as f:
    raw = f.read()
md = Cs(CS_ARCH_X86, CS_MODE_64)

for code, rva in HANDLERS.items():
    print(f"\n0x{code:X} RVA 0x{rva:X}")
    # Mid-function labels sometimes need a slide. Show every plausible start.
    for slide in range(0, 6):
        off = pe.get_offset_from_rva(rva + slide)
        insns = list(md.disasm(raw[off:off + 32], base + rva + slide))[:4]
        if not insns:
            continue
        print(f"  slide +{slide}: " + " | ".join(f"{i.mnemonic} {i.op_str}" for i in insns))
