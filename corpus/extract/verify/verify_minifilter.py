#!/usr/bin/env python3
"""Verify minifilter-41-extensions findings against EasyAntiCheat_EOS.sys."""
import struct, re, sys
import pefile

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"

pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
ib = pe.OPTIONAL_HEADER.ImageBase
print(f"ImageBase = 0x{ib:016x}")

sections = []
for s in pe.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='replace')
    sections.append((name, ib + s.VirtualAddress, s.Misc_VirtualSize, s.PointerToRawData, s.SizeOfRawData, s.Characteristics))
    print(f"  {name:10s} VA=0x{ib+s.VirtualAddress:x} VS=0x{s.Misc_VirtualSize:x} fo=0x{s.PointerToRawData:x} fs=0x{s.SizeOfRawData:x} ch=0x{s.Characteristics:x}")

with open(PATH, "rb") as f:
    data = f.read()
print(f"file size = {len(data):,} bytes")

def va_to_fo(va):
    rva = va - ib
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return None

def fo_to_va(fo):
    for s in pe.sections:
        if s.PointerToRawData <= fo < s.PointerToRawData + s.SizeOfRawData:
            return ib + s.VirtualAddress + (fo - s.PointerToRawData)
    return None

# === FINDING 8: Import stub at 0x14027c400 ===
print("\n=== FINDING 8: Import stub VA 0x14027c400 ===")
stub_va = 0x14027c400
fo = va_to_fo(stub_va)
print(f"  VA 0x{stub_va:x} -> file offset 0x{fo:x}" if fo else "  cannot resolve")
if fo:
    stub_bytes = data[fo:fo+8]
    print(f"  bytes: {stub_bytes.hex()}")
    if stub_bytes[0:2] == b'\xff\x25':
        disp = struct.unpack("<i", stub_bytes[2:6])[0]
        target = stub_va + 6 + disp
        print(f"  decoded: jmp qword ptr [rip+0x{disp:x}] -> IAT VA 0x{target:x}")
        expected_iat = 0x14031de78
        print(f"  expected IAT 0x{expected_iat:x}: {'MATCH' if target == expected_iat else 'MISMATCH'}")
    else:
        print(f"  NOT a FF 25 stub!")

# === Walk imports and confirm FltRegisterFilter slot ===
print("\n=== Import directory walk for FltRegisterFilter ===")
fltmgr_slot = None
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    dll = entry.dll.decode(errors='replace')
    print(f"  DLL: {dll}")
    for imp in entry.imports:
        name = imp.name.decode(errors='replace') if imp.name else f"ord_{imp.ordinal}"
        if name == "FltRegisterFilter" or "FltReg" in name:
            print(f"    {name} (hint={imp.hint}) IAT=0x{imp.address:x}")
            fltmgr_slot = imp.address
print(f"  FltRegisterFilter IAT slot = {hex(fltmgr_slot) if fltmgr_slot else 'NOT FOUND'}")

# === FINDING 2: Look for E8/E9 or lea refs to stub 0x14027c400 ===
print("\n=== FINDING 2: Direct call/jmp/lea refs to stub 0x14027c400 ===")
stub_va = 0x14027c400
hits_call = []
hits_jmp = []
hits_lea = []

# scan whole file for E8 <rel32> and E9 <rel32> whose target == stub_va
# We need to scan in .text regions where instruction execution can happen
text_sects = [s for s in pe.sections if s.Characteristics & 0x20000000]
for s in text_sects:
    sec_va = ib + s.VirtualAddress
    sec_start = s.PointerToRawData
    sec_end = s.PointerToRawData + s.SizeOfRawData
    sec_bytes = data[sec_start:sec_end]
    name = s.Name.rstrip(b'\x00').decode(errors='replace')
    # Scan for E8/E9 patterns
    for m in re.finditer(rb'[\xe8\xe9]', sec_bytes):
        off = m.start()
        if off + 5 > len(sec_bytes): continue
        rel = struct.unpack("<i", sec_bytes[off+1:off+5])[0]
        instr_va = sec_va + off
        target = instr_va + 5 + rel
        if target == stub_va:
            op = sec_bytes[off]
            (hits_call if op == 0xe8 else hits_jmp).append(instr_va)
    # Scan for lea rax, [rip+disp] -> 48 8D 05 <rel32> (also r11=48 8D 1D, rcx=48 8D 0D ...) matching stub
    for lea_mod in [b'\x48\x8d\x05', b'\x48\x8d\x0d', b'\x48\x8d\x15', b'\x48\x8d\x1d', b'\x4c\x8d\x05', b'\x4c\x8d\x0d']:
        for m in re.finditer(re.escape(lea_mod), sec_bytes):
            off = m.start()
            if off + 7 > len(sec_bytes): continue
            rel = struct.unpack("<i", sec_bytes[off+3:off+7])[0]
            instr_va = sec_va + off
            target = instr_va + 7 + rel
            if target == stub_va:
                hits_lea.append((instr_va, lea_mod.hex()))
print(f"  E8 call hits: {len(hits_call)} - {[hex(x) for x in hits_call[:10]]}")
print(f"  E9 jmp hits: {len(hits_jmp)} - {[hex(x) for x in hits_jmp[:10]]}")
print(f"  lea hits: {len(hits_lea)} - {hits_lea[:10]}")

# === Also search for direct E8/E9 to FltRegisterFilter IAT 0x14031de78 via call [rip+disp] (FF 15 <rel32>) ===
print("\n=== Direct FF 15 (call qword ptr [rip+disp]) hits to IAT 0x14031de78 ===")
iat_va = 0x14031de78
ff15_hits = []
ff25_hits = []
for s in text_sects:
    sec_va = ib + s.VirtualAddress
    sec_start = s.PointerToRawData
    sec_end = s.PointerToRawData + s.SizeOfRawData
    sec_bytes = data[sec_start:sec_end]
    for m in re.finditer(rb'\xff\x15', sec_bytes):
        off = m.start()
        if off + 6 > len(sec_bytes): continue
        rel = struct.unpack("<i", sec_bytes[off+2:off+6])[0]
        instr_va = sec_va + off
        target = instr_va + 6 + rel
        if target == iat_va:
            ff15_hits.append(instr_va)
    for m in re.finditer(rb'\xff\x25', sec_bytes):
        off = m.start()
        if off + 6 > len(sec_bytes): continue
        rel = struct.unpack("<i", sec_bytes[off+2:off+6])[0]
        instr_va = sec_va + off
        target = instr_va + 6 + rel
        if target == iat_va:
            ff25_hits.append(instr_va)
print(f"  FF 15 hits to IAT: {len(ff15_hits)} - {[hex(x) for x in ff15_hits[:10]]}")
print(f"  FF 25 hits to IAT: {len(ff25_hits)} - {[hex(x) for x in ff25_hits[:10]]}")

# === FINDING 1: Plaintext extension strings ===
print("\n=== FINDING 1: UTF-16LE & narrow extension strings ===")
# UTF-16LE pattern: '.' 00 <letter> 00 ... 00 00 00
# For 2-8 letters: . + 2..8 ASCII + NUL (both)
widew = []
i = 0
while i < len(data) - 20:
    if data[i] == 0x2e and data[i+1] == 0x00:
        # see if next 2-8 chars are ASCII letters/digits with zero-high
        j = i + 2
        letters = []
        while j < len(data) - 2 and len(letters) < 10:
            if data[j+1] != 0x00: break
            ch = data[j]
            if ch == 0x00:
                # terminator
                if 2 <= len(letters) <= 8 and all(0x30 <= c <= 0x7a for c in letters):
                    s = bytes(letters).decode(errors='replace')
                    if re.fullmatch(r'[a-zA-Z0-9]+', s):
                        widew.append((i, '.' + s.lower()))
                break
            if not (0x30 <= ch <= 0x7a):
                break
            letters.append(ch)
            j += 2
    i += 1

narrow = []
pat = re.compile(rb'\.[a-zA-Z][a-zA-Z0-9]{1,7}\x00')
for m in pat.finditer(data):
    s = m.group().rstrip(b'\x00').decode(errors='replace').lower()
    narrow.append((m.start(), s))

print(f"  UTF-16LE hits: {len(widew)}")
# bucket by extension
from collections import Counter
wc = Counter(x[1] for x in widew)
print(f"    distinct: {len(wc)}")
for ext, cnt in wc.most_common(50):
    print(f"      {ext}: {cnt}")
print(f"  narrow hits: {len(narrow)}")
nc = Counter(x[1] for x in narrow)
print(f"    distinct: {len(nc)}")
interesting = [e for e in nc if e in {'.exe','.dll','.sys','.pak','.uasset','.uexp','.pck','.umap','.ini','.ubulk','.utoc','.ucas','.vpk','.bin','.dat','.cfg','.txt','.json','.lua','.so','.efi','.scr','.drv','.ocx','.cpl'}]
for ext in interesting:
    locs = [hex(fo) for fo, e in narrow if e == ext][:5]
    vas = [hex(fo_to_va(fo)) if fo_to_va(fo) else 'n/a' for fo in [int(x, 16) for x in locs]]
    print(f"    {ext}: cnt={nc[ext]} first-locs-fo={locs}  vas={vas}")
