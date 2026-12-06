#!/usr/bin/env python3
# Dump full disasm of the 2 largest funcs in eac_usermode stub.
# Also reconstruct ALL stack-stored imm32/imm64 values in order of rsp offset.

import pefile, sys
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

STUB = r"C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll"
pe = pefile.PE(STUB, fast_load=True)
image_base = pe.OPTIONAL_HEADER.ImageBase

text_sec = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
text_va = image_base + text_sec.VirtualAddress
text_bytes = text_sec.get_data()

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

def dump_fn(begin, end, label):
    print(f"\n{'='*70}\n=== {label}  {begin:#x}..{end:#x}  (len {end-begin})\n{'='*70}")
    off = begin - text_va
    sub = text_bytes[off:end-text_va]
    stack_writes = {}  # rsp_offset -> list of (va, mnemonic, size, value)
    for insn in md.disasm(sub, begin):
        ops = insn.op_str
        print(f"  {insn.address:#x}  {insn.mnemonic:<8} {ops}")
        # Look for mov [rsp+N], imm patterns (any size)
        if insn.mnemonic.startswith("mov") and len(insn.operands) == 2:
            dst = insn.operands[0]
            src = insn.operands[1]
            if dst.type == 3 and src.type == 2:  # mem dst, imm src
                mem = dst.mem
                if mem.base == md.reg_name(0x2e).lower() if False else True:
                    base_name = md.reg_name(mem.base) if mem.base else None
                    if base_name == "rsp":
                        key = mem.disp
                        stack_writes.setdefault(key, []).append(
                            (insn.address, insn.mnemonic, dst.size, src.imm & ((1 << (dst.size * 8)) - 1))
                        )
    # Try to reconstruct ASCII at each stack offset
    print(f"\n  --- Stack-write imm values by offset ---")
    for off_key in sorted(stack_writes.keys()):
        writes = stack_writes[off_key]
        for (va, mn, sz, val) in writes:
            try:
                raw = val.to_bytes(sz, 'little')
            except OverflowError:
                raw = b''
            ascii_s = ''.join(chr(b) if 0x20 <= b <= 0x7e else '.' for b in raw)
            print(f"    [rsp+{off_key:#x}] {mn} sz={sz}  val=0x{val:x}  raw={raw.hex()}  {ascii_s!r}  (@{va:#x})")

    # Also reconstruct contiguous ASCII runs
    bytewise = {}
    for off_key, writes in stack_writes.items():
        for (va, mn, sz, val) in writes:
            try:
                raw = val.to_bytes(sz, 'little')
            except OverflowError:
                continue
            for i, b in enumerate(raw):
                bytewise[off_key + i] = b
    if bytewise:
        min_off = min(bytewise.keys())
        max_off = max(bytewise.keys())
        print(f"\n  --- Reconstructed stack image rsp+{min_off:#x}..{max_off:#x} ---")
        buf = bytearray()
        for i in range(min_off, max_off + 1):
            buf.append(bytewise.get(i, 0x3f))  # ? for gaps
        s = ''.join(chr(b) if 0x20 <= b <= 0x7e else '.' for b in buf)
        print(f"    {s!r}")

# DllMain
dump_fn(0x180001b28, 0x180001e19, "fn @ EP (DllMain)")

# API resolver candidate
dump_fn(0x180001e19, 0x18000206d, "fn @ 0x180001e19")
