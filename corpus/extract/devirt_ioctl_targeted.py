#!/usr/bin/env python3
"""Targeted Triton emulation of the native EAC IRP_MJ_DEVICE_CONTROL dispatcher.

Runs the native entry at 0x1400877C5 with a concrete synthetic IRP and
IO_STACK_LOCATION, then follows the VMProtect chain. One invocation per IOCTL.
"""
import argparse
import json
import os
import struct
import sys

from devirt_triton import Emulator, PEImage, HEAP_BASE

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"
ENTRY = 0x1400877C5

DEVICE = HEAP_BASE + 0x10000
IRP = HEAP_BASE + 0x20000
IRPSP = HEAP_BASE + 0x30000
INPUT = HEAP_BASE + 0x40000
OUTPUT = HEAP_BASE + 0x50000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ioctl", help="IOCTL code, hex (e.g. 0x22E007)")
    ap.add_argument("--steps", type=int, default=20000)
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    code = int(args.ioctl, 0)

    img = PEImage.load(DRIVER)
    emu = Emulator(img, step_limit=args.steps)
    # Prepare the synthetic state before run(); run() resets registers but does
    # not clear concrete memory. We patch set_initial_state to reapply pointers.
    original_init = emu.set_initial_state

    def init(vmenter_va):
        original_init(vmenter_va)
        emu.ctx.setConcreteRegisterValue(emu._reg("rcx"), DEVICE)
        emu.ctx.setConcreteRegisterValue(emu._reg("rdx"), IRP)
        emu.ctx.setConcreteRegisterValue(emu._reg("r8"), 1)
        emu.ctx.setConcreteRegisterValue(emu._reg("r9"), 0)

    emu.set_initial_state = init

    # IRP->Tail.Overlay.CurrentStackLocation
    emu.ctx.setConcreteMemoryAreaValue(IRP + 0xB8, struct.pack("<Q", IRPSP))
    # IRP->UserBuffer
    emu.ctx.setConcreteMemoryAreaValue(IRP + 0x70, struct.pack("<Q", OUTPUT))
    # IO_STACK_LOCATION.DeviceIoControl
    emu.ctx.setConcreteMemoryAreaValue(IRPSP + 0x08, struct.pack("<I", 0x400))  # OutputBufferLength
    emu.ctx.setConcreteMemoryAreaValue(IRPSP + 0x10, struct.pack("<I", 0x400))  # InputBufferLength
    emu.ctx.setConcreteMemoryAreaValue(IRPSP + 0x18, struct.pack("<I", code))
    emu.ctx.setConcreteMemoryAreaValue(IRPSP + 0x20, struct.pack("<Q", INPUT))

    result = emu.run(ENTRY)
    result["insn_log"] = emu.insn_log
    result["reg_writes"] = emu.reg_writes
    result["mem_writes"] = emu.mem_writes
    out = args.out or os.path.join("extract", f"ioctl_trace_{code:08X}.json")
    with open(out, "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps({k: v for k, v in result.items() if k not in ("insn_log", "reg_writes", "mem_writes")}, indent=2))
    print(f"[+] wrote {out}")


if __name__ == "__main__":
    main()
