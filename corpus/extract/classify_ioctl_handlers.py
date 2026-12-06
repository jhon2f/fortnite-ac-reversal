#!/usr/bin/env python3
"""Classify the 13 unresolved IOCTL handlers as native vs VMP-virtualized."""
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"

HANDLERS = {
    0x22E007: 0xC79C0,
    0x22E017: 0xCAEC2,
    0x22E01B: 0xCB391,
    0x22E01F: 0xCB637,
    0x22E023: 0xCC32F,
    0x22E04F: 0xCD26C,
    0x22E053: 0xCD4FA,
    0x22E05B: 0xCD89E,
    0x22E063: 0xCDD2E,
    0x22E067: 0xCE12D,
    0x22E06B: 0xCE405,
}

pe = pefile.PE(DRIVER, fast_load=True)
base = pe.OPTIONAL_HEADER.ImageBase
with open(DRIVER, "rb") as f:
    data = f.read()

md = Cs(CS_ARCH_X86, CS_MODE_64)

VMP_MARKERS = [
    "movabs", "imul", "xor", "shr", "shl", "ror", "rol",
]

for code, rva in HANDLERS.items():
    off = pe.get_offset_from_rva(rva)
    code_bytes = data[off:off+0x200]
    insns = list(md.disasm(code_bytes, base + rva))[:50]

    # Heuristic: VMP code has dense movabs+imul+xor chains and few calls/rets
    movabs = sum(1 for i in insns if i.mnemonic == "movabs")
    imul = sum(1 for i in insns if i.mnemonic == "imul")
    xor = sum(1 for i in insns if i.mnemonic == "xor")
    calls = sum(1 for i in insns if i.mnemonic == "call")
    rets = sum(1 for i in insns if i.mnemonic == "ret")
    jumps = sum(1 for i in insns if i.mnemonic == "jmp")

    vmp_score = movabs + imul + xor
    verdict = "VMP" if vmp_score > 15 and calls < 3 else "NATIVE"

    print(f"0x{code:X} @ 0x{rva:X}: {verdict:6} movabs={movabs} imul={imul} xor={xor} calls={calls} rets={rets} jmp={jumps}")
