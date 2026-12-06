#!/usr/bin/env python3
"""Trace concrete operands around the existing IOCTL dispatcher div-by-zero."""
import json
import os
import sys
from devirt_triton import Emulator, PEImage

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"
ENTRY = 0x140433822
WATCH = {0x14014FFCC, 0x140097D90, 0x140097E1F, 0x140097E22}


class DebugEmulator(Emulator):
    def _record(self, insn, section):
        if insn.getAddress() in WATCH:
            regs = {}
            for name in ("rax", "rdx", "rcx", "r8", "r9", "r12", "rsp"):
                regs[name] = hex(int(self.ctx.getConcreteRegisterValue(self._reg(name))))
            print(f"WATCH {insn.getAddress():X} {insn.getDisassembly()} {regs}", flush=True)
        super()._record(insn, section)


img = PEImage.load(DRIVER)
emu = DebugEmulator(img, step_limit=10000)
result = emu.run(ENTRY)
print(json.dumps(result, indent=2))
