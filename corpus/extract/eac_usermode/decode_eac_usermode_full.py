#!/usr/bin/env python3
# Full disasm + stack-string decoder for eac_usermode stub.
# Strategy:
#   1. Load PE, find .text at ImageBase + RVA.
#   2. Capstone-disasm every function in .pdata.
#   3. For each function, collect sequential movabs imm64 constants.
#   4. Decode each imm64 as little-endian 8-byte ASCII string, concat.
#   5. If ANY resulting blob contains >=3 printable ASCII run: candidate API name.
#   6. Also decode standalone imm64 constants.
#   7. Spit everything to a clean report.

import pefile, struct, sys
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

STUB = r"C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll"

pe = pefile.PE(STUB, fast_load=True)
pe.parse_data_directories(directories=[
    pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_EXCEPTION'],
])

image_base = pe.OPTIONAL_HEADER.ImageBase
print(f"ImageBase = 0x{image_base:x}")
print(f"EP RVA    = 0x{pe.OPTIONAL_HEADER.AddressOfEntryPoint:x}")
print(f"EP VA     = 0x{image_base + pe.OPTIONAL_HEADER.AddressOfEntryPoint:x}")

# Grab .text
text_sec = None
for s in pe.sections:
    if s.Name.rstrip(b'\x00') == b'.text':
        text_sec = s
        break
assert text_sec, "no .text"

text_va = image_base + text_sec.VirtualAddress
text_bytes = text_sec.get_data()
print(f".text     = {text_va:#x}..{text_va + len(text_bytes):#x} ({len(text_bytes)} bytes)")

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

# --- Collect ALL movabs imm64 across .text
movabs_sites = []  # (va, reg, imm, decoded)
for insn in md.disasm(text_bytes, text_va):
    if insn.mnemonic == "movabs" and len(insn.operands) == 2:
        op1 = insn.operands[1]
        if op1.type == 2:  # CS_OP_IMM
            imm = op1.imm & 0xFFFFFFFFFFFFFFFF
            if imm < 0x1000 or imm > 0xFFFFFFFFFFFF:
                continue  # skip tiny / pointer-like immediates
            raw = imm.to_bytes(8, 'little')
            if all(0x20 <= b <= 0x7e or b == 0 for b in raw):
                decoded = raw.rstrip(b'\x00').decode('ascii', errors='replace')
                movabs_sites.append((insn.address, insn.op_str, imm, decoded, raw))

print(f"\n=== {len(movabs_sites)} movabs imm64 sites with printable ASCII payloads\n")
for va, ops, imm, dec, raw in movabs_sites:
    print(f"  {va:#x}  movabs {ops:<40}  0x{imm:016x}  {raw.hex()}  {dec!r}")

# --- Enumerate pdata (RUNTIME_FUNCTION) and dump begin addrs
print(f"\n=== .pdata RUNTIME_FUNCTION entries\n")
fns = []
if hasattr(pe, 'DIRECTORY_ENTRY_EXCEPTION'):
    for rf in pe.DIRECTORY_ENTRY_EXCEPTION:
        begin = image_base + rf.struct.BeginAddress
        end   = image_base + rf.struct.EndAddress
        fns.append((begin, end))
        print(f"  {begin:#x}..{end:#x}  (len {end-begin})")

# --- Per-function imm64 grouping
print(f"\n=== Per-function stack-string decode (concatenate movabs in order)\n")
for begin, end in fns:
    off = begin - text_va
    if off < 0 or end - text_va > len(text_bytes):
        print(f"  [skip] {begin:#x}..{end:#x} outside .text")
        continue
    sub = text_bytes[off:end - text_va]
    chunks = []
    for insn in md.disasm(sub, begin):
        if insn.mnemonic == "movabs" and len(insn.operands) == 2 and insn.operands[1].type == 2:
            imm = insn.operands[1].imm & 0xFFFFFFFFFFFFFFFF
            if 0x2020202020202020 <= imm <= 0x7f7f7f7f7f7f7f7f or any(
                0x20 <= b <= 0x7e for b in imm.to_bytes(8,'little')):
                raw = imm.to_bytes(8,'little')
                chunks.append(raw)
    if chunks:
        concat = b''.join(chunks)
        # Try to find printable runs
        pretty = ''.join(chr(b) if 0x20 <= b <= 0x7e else '.' for b in concat)
        print(f"\n  fn {begin:#x}..{end:#x}:")
        print(f"    raw   : {concat.hex()}")
        print(f"    ascii : {pretty!r}")

# --- Output: categorize imm64 by content
print(f"\n=== Classified\n")
apis = set()
dlls = set()
devs = set()
other = []
for va, ops, imm, dec, raw in movabs_sites:
    low = dec.lower()
    if low.endswith('.dll') or '.dll' in low:
        dlls.add(dec)
    elif '\\\\.' in dec or 'EasyAnti' in dec:
        devs.add(dec)
    elif dec and any(c.isalpha() for c in dec) and len(dec) >= 3:
        # Likely API fragment
        apis.add(dec)
    else:
        other.append(dec)

print(f"DLL names:    {sorted(dlls)}")
print(f"Device paths: {sorted(devs)}")
print(f"API fragments ({len(apis)}):")
for a in sorted(apis):
    print(f"  {a!r}")
print(f"Other ({len(other)}): {other[:20]}")
