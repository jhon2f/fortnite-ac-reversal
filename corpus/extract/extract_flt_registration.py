#!/usr/bin/env python3
"""Locate FLT_REGISTRATION candidates in a Windows minifilter driver."""
import sys
import struct
import pefile

DRIVER = sys.argv[1] if len(sys.argv) > 1 else r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"

pe = pefile.PE(DRIVER, fast_load=True)
pe.parse_data_directories()

image_base = pe.OPTIONAL_HEADER.ImageBase
is_64 = pe.FILE_HEADER.Machine == 0x8664
ptr_size = 8 if is_64 else 4
ptr_fmt = "<Q" if is_64 else "<I"

print(f"[*] Driver: {DRIVER}")
print(f"[*] Image base: 0x{image_base:X}, {'x64' if is_64 else 'x86'}")

# Sections that may contain the registration struct
candidate_sections = []
for s in pe.sections:
    name = s.Name.rstrip(b"\x00").decode("ascii", errors="ignore")
    if name in (".data", ".rdata", ".text", "INIT", ".pdata"):
        candidate_sections.append((name, s))
        print(f"    section {name}: VA=0x{s.VirtualAddress:X} size=0x{s.Misc_VirtualSize:X}")

def read_ptr(data: bytes, off: int):
    if off + ptr_size > len(data):
        return None
    return struct.unpack_from(ptr_fmt, data, off)[0]

def is_image_ptr(val):
    return val is not None and image_base <= val < image_base + pe.OPTIONAL_HEADER.SizeOfImage

def va_to_offset(va):
    return pe.get_offset_from_rva(va - image_base)

candidates = []

for name, s in candidate_sections:
    data = s.get_data()
    base_va = image_base + s.VirtualAddress
    # FLT_REGISTRATION sizes: 0x88 (Vista), 0x90 (Win7+), 0x98 (Win8+), 0xA0 (Win10+)
    for size in (0x88, 0x90, 0x98, 0xA0):
        for version in (0x0200, 0x0201, 0x0202, 0x0203):
            # Size is USHORT at offset 0, Version USHORT at offset 2
            needle = struct.pack("<HH", size, version)
            start = 0
            while True:
                idx = data.find(needle, start)
                if idx == -1:
                    break
                start = idx + 1
                # Must be pointer-aligned
                if idx % ptr_size != 0:
                    continue
                # Flags at offset 4 (ULONG)
                if idx + 8 > len(data):
                    continue
                flags = struct.unpack_from("<I", data, idx + 4)[0]
                # ContextRegistration pointer at offset 8
                ctx = read_ptr(data, idx + 8)
                # OperationRegistration pointer at offset 8 + ptr_size
                ops = read_ptr(data, idx + 8 + ptr_size)
                # FilterUnloadCallback at offset 8 + 2*ptr_size
                unload = read_ptr(data, idx + 8 + 2 * ptr_size)
                # InstanceSetupCallback at offset 8 + 3*ptr_size
                inst_setup = read_ptr(data, idx + 8 + 3 * ptr_size)

                # Heuristics: at least ops or unload should point into image
                score = 0
                if is_image_ptr(ops):
                    score += 2
                if is_image_ptr(unload):
                    score += 1
                if is_image_ptr(inst_setup):
                    score += 1
                if is_image_ptr(ctx) or ctx == 0:
                    score += 1
                if score < 3:
                    continue

                candidates.append({
                    "section": name,
                    "offset": idx,
                    "va": base_va + idx,
                    "size": size,
                    "version": version,
                    "flags": flags,
                    "context_registration": ctx,
                    "operation_registration": ops,
                    "filter_unload": unload,
                    "instance_setup": inst_setup,
                    "score": score,
                })

print(f"\n[*] Found {len(candidates)} FLT_REGISTRATION candidates")

for c in sorted(candidates, key=lambda x: -x["score"])[:10]:
    print(f"\n--- Candidate VA=0x{c['va']:X} in {c['section']} ---")
    print(f"    Size=0x{c['size']:X} Version=0x{c['version']:X} Flags=0x{c['flags']:X}")
    for field in ("context_registration", "operation_registration", "filter_unload", "instance_setup"):
        v = c[field]
        tag = f"0x{v:X}" if v is not None else "NULL"
        print(f"    {field:24} {tag}")

# Dump OperationRegistration array for the best candidate
if candidates:
    best = max(candidates, key=lambda x: x["score"])
    ops_va = best["operation_registration"]
    if is_image_ptr(ops_va):
        print(f"\n[*] OperationRegistration array at 0x{ops_va:X}")
        off = va_to_offset(ops_va)
        if off is not None:
            with open(DRIVER, "rb") as f:
                f.seek(off)
                # FLT_OPERATION_REGISTRATION: UCHAR MajorFunction, UCHAR Flags, padding, PFLT_CALLBACK Pre, Post, reserved
                entry_size = 2 * ptr_size + 16 if is_64 else 2 * ptr_size + 8
                for i in range(64):
                    raw = f.read(entry_size)
                    if len(raw) < entry_size:
                        break
                    major = raw[0]
                    flags = raw[1]
                    if major == 0x80:  # IRP_MJ_OPERATION_END
                        print(f"    [{i}] IRP_MJ_OPERATION_END")
                        break
                    pre = struct.unpack_from(ptr_fmt, raw, 8 if is_64 else 4)[0]
                    post = struct.unpack_from(ptr_fmt, raw, 8 + ptr_size if is_64 else 4 + ptr_size)[0]
                    print(f"    [{i}] MajorFunction=0x{major:02X} Flags=0x{flags:02X} Pre=0x{pre:X} Post=0x{post:X}")
