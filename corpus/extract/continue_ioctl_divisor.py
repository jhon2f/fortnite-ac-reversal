#!/usr/bin/env python3
"""Continue the EAC IOCTL dispatcher past its zero-initialized global divisor.

Sets the on-disk zero global at 0x14032E020 to 1 in the Triton memory map.
This is explicitly an exploratory emulation, not a claim about runtime value.
"""
import json
import struct
from devirt_triton import Emulator, PEImage

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"
ENTRY = 0x140433822
PATCH = 0x14032E020

img = PEImage.load(DRIVER)
emu = Emulator(img, step_limit=20000)
emu.ctx.setConcreteMemoryAreaValue(PATCH, struct.pack("<Q", 1))
result = emu.run(ENTRY)
result["insn_log"] = emu.insn_log
with open("extract/ioctl_trace_divisor_patched.json", "w") as f:
    json.dump(result, f, indent=2)
print(json.dumps({k: v for k, v in result.items() if k != "insn_log"}, indent=2))
