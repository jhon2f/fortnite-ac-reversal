#!/usr/bin/env python3
"""Find FltRegisterFilter call sites and FLT_REGISTRATION candidates."""
import sys
import struct
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DRIVER = sys.argv[1] if len(sys.argv) > 1 else r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"

pe = pefile.PE(DRIVER, fast_load=True)
pe.parse_data_directories()
image_base = pe.OPTIONAL_HEADER.ImageBase

print(f"[*] Image base: 0x{image_base:X}")

# Find FltRegisterFilter import
flt_reg_rva = None
if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        dll = entry.dll.decode("ascii", errors="ignore")
        for imp in entry.imports:
            if imp.name and imp.name == b"FltRegisterFilter":
                flt_reg_rva = imp.address - image_base
                print(f"[+] FltRegisterFilter IAT VA: 0x{imp.address:X} ({dll})")
                break
        if flt_reg_rva:
            break

if not flt_reg_rva:
    print("[!] FltRegisterFilter not found in imports")

# Gather executable sections
exec_sections = []
for s in pe.sections:
    name = s.Name.rstrip(b"\x00").decode("ascii", errors="ignore") or f"unnamed_{s.VirtualAddress:X}"
    if s.Characteristics & 0x20000000:  # IMAGE_SCN_MEM_EXECUTE
        exec_sections.append((name, s))
        print(f"    exec section {name}: VA=0x{s.VirtualAddress:X} size=0x{s.Misc_VirtualSize:X}")

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False

call_sites = []
if flt_reg_rva:
    target_iat = image_base + flt_reg_rva
    for name, s in exec_sections:
        data = s.get_data()
        base = image_base + s.VirtualAddress
        for insn in md.disasm(data, base):
            if insn.mnemonic == "call" and insn.op_str.startswith("qword ptr [rip"):
                # call qword ptr [rip + disp]
                try:
                    disp_str = insn.op_str.split("+")[1].strip().rstrip("]")
                    disp = int(disp_str, 16)
                    target = insn.address + insn.size + disp
                    if target == target_iat:
                        call_sites.append(insn.address)
                        print(f"[+] FltRegisterFilter call at 0x{insn.address:X} in {name}")
                except Exception:
                    pass

print(f"[*] Total FltRegisterFilter call sites: {len(call_sites)}")

# Broad FLT_REGISTRATION search in all sections
print("\n[*] Searching all sections for FLT_REGISTRATION candidates...")
candidates = []
for s in pe.sections:
    name = s.Name.rstrip(b"\x00").decode("ascii", errors="ignore") or f"unnamed_{s.VirtualAddress:X}"
    data = s.get_data()
    base = image_base + s.VirtualAddress
    for size in (0x88, 0x90, 0x98, 0xA0):
        for version in (0x0200, 0x0201, 0x0202, 0x0203):
            needle = struct.pack("<HH", size, version)
            start = 0
            while True:
                idx = data.find(needle, start)
                if idx == -1:
                    break
                start = idx + 1
                if idx % 8 != 0:
                    continue
                if idx + 48 > len(data):
                    continue
                flags = struct.unpack_from("<I", data, idx + 4)[0]
                ptrs = struct.unpack_from("<6Q", data, idx + 8)
                score = 0
                for p in ptrs:
                    if p == 0 or image_base <= p < image_base + pe.OPTIONAL_HEADER.SizeOfImage:
                        score += 1
                if score >= 4:
                    candidates.append((name, base + idx, size, version, flags, ptrs, score))

print(f"[*] Found {len(candidates)} candidates")
for name, va, size, version, flags, ptrs, score in sorted(candidates, key=lambda x: -x[6])[:10]:
    print(f"\n--- {name} VA=0x{va:X} Size=0x{size:X} Ver=0x{version:X} Flags=0x{flags:X} score={score}")
    labels = ["ContextRegistration", "OperationRegistration", "FilterUnload", "InstanceSetup", "InstanceQueryTeardown", "InstanceTeardownStart"]
    for label, p in zip(labels, ptrs):
        print(f"    {label:24} 0x{p:X}")
