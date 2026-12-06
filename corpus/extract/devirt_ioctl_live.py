#!/usr/bin/env python3
"""Run the EAC IOCTL dispatcher using the live-decrypted driver image.

Requires binaries/EasyAntiCheat_EOS_live.bin produced by
runbook/22-extract-live-driver.ps1. The live image is a contiguous virtual
memory dump, not a file-layout PE, so it is mapped as one synthetic section.
"""
import argparse
import json
import os
import struct

from devirt_triton import Emulator, PEImage, HEAP_BASE

LIVE_IMAGE = r"binaries\EasyAntiCheat_EOS_live.bin"
ENTRY = 0x1400877C5
IMAGE_BASE = 0x140000000
IMAGE_SIZE = 0x2C57000

DEVICE = HEAP_BASE + 0x10000
IRP = HEAP_BASE + 0x20000
IRPSP = HEAP_BASE + 0x30000
INPUT = HEAP_BASE + 0x40000
OUTPUT = HEAP_BASE + 0x50000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ioctl")
    ap.add_argument("--steps", type=int, default=20000)
    args = ap.parse_args()
    code = int(args.ioctl, 0)

    raw = open(LIVE_IMAGE, "rb").read()
    if len(raw) < IMAGE_SIZE:
        raw += b"\x00" * (IMAGE_SIZE - len(raw))
    img = PEImage(path=LIVE_IMAGE, base=IMAGE_BASE, end=IMAGE_BASE + IMAGE_SIZE,
                  sections=[(IMAGE_BASE, IMAGE_SIZE, raw[:IMAGE_SIZE], "live")])

    emu = Emulator(img, step_limit=args.steps)
    original_init = emu.set_initial_state

    def init(vmenter_va):
        original_init(vmenter_va)
        emu.ctx.setConcreteRegisterValue(emu._reg("rcx"), DEVICE)
        emu.ctx.setConcreteRegisterValue(emu._reg("rdx"), IRP)
        emu.ctx.setConcreteRegisterValue(emu._reg("r8"), 1)
        emu.ctx.setConcreteRegisterValue(emu._reg("r9"), 0)

    emu.set_initial_state = init
    emu.ctx.setConcreteMemoryAreaValue(IRP + 0xB8, struct.pack("<Q", IRPSP))
    emu.ctx.setConcreteMemoryAreaValue(IRP + 0x70, struct.pack("<Q", OUTPUT))
    emu.ctx.setConcreteMemoryAreaValue(IRPSP + 0x08, struct.pack("<I", 0x400))
    emu.ctx.setConcreteMemoryAreaValue(IRPSP + 0x10, struct.pack("<I", 0x400))
    emu.ctx.setConcreteMemoryAreaValue(IRPSP + 0x18, struct.pack("<I", code))
    emu.ctx.setConcreteMemoryAreaValue(IRPSP + 0x20, struct.pack("<Q", INPUT))

    result = emu.run(ENTRY)
    result["insn_log"] = emu.insn_log
    result["reg_writes"] = emu.reg_writes
    result["mem_writes"] = emu.mem_writes
    out = os.path.join("extract", f"ioctl_live_trace_{code:08X}.json")
    with open(out, "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps({k: v for k, v in result.items() if k not in ("insn_log", "reg_writes", "mem_writes")}, indent=2))
    print(f"[+] wrote {out}")


if __name__ == "__main__":
    main()
