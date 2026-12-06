#!/usr/bin/env python3
"""Verify FLT_OPERATION_REGISTRATION sentinel claims."""
import struct, re
import pefile

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
ib = pe.OPTIONAL_HEADER.ImageBase
with open(PATH, "rb") as f:
    data = f.read()

def section_of(va):
    rva = va - ib
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.Name.rstrip(b'\x00').decode(errors='replace')
    return None

def va_to_fo(va):
    rva = va - ib
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return None

# FLT_OPERATION_REGISTRATION on x64:
# UCHAR  MajorFunction     (offset 0, 1 byte; aligned so entry base is 32 bytes = 8+8+8+8 = 32)
# Actually layout is:
#   UCHAR  MajorFunction
#   UCHAR  Flags
#   UCHAR  Reserved1[6] (pad to 8)
#   PFLT_PRE_OPERATION_CALLBACK  PreOperation (8)
#   PFLT_POST_OPERATION_CALLBACK PostOperation (8)
#   PVOID  Reserved1 (8)   -- total 32 bytes
# Sentinel: MajorFunction = IRP_MJ_OPERATION_END = 0x80
# Terminator pattern: 80 00 00 00 00 00 00 00 + 24 zero bytes = 0x80 followed by 31 zeros

print("Scanning .rdata for sentinel pattern (0x80 then 31 zero bytes)...")
rdata = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.rdata')
rdata_fo = rdata.PointerToRawData
rdata_size = rdata.SizeOfRawData
rdata_va = ib + rdata.VirtualAddress
rdata_bytes = data[rdata_fo:rdata_fo+rdata_size]

# Find 0x80 00 00 00 00 00 00 00 at 8-byte alignment with next 24 bytes all 0
candidates = []
for i in range(0, len(rdata_bytes) - 32, 8):
    if rdata_bytes[i] == 0x80 and rdata_bytes[i+1:i+32] == b'\x00' * 31:
        candidates.append(i)
print(f"  candidates: {len(candidates)}")
for c in candidates:
    va = rdata_va + c
    print(f"    fo=0x{rdata_fo+c:x} VA=0x{va:x}")

# Walk each backward
def is_text_va(va):
    if not va: return False
    rva = va - ib
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            # executable or VMP section
            return (s.Characteristics & 0x20000000) != 0
    return False

for c in candidates:
    sentinel_va = rdata_va + c
    print(f"\n  Walk back from sentinel at 0x{sentinel_va:x}:")
    entries = []
    for stride in range(1, 50):
        off = c - stride * 32
        if off < 0: break
        entry = rdata_bytes[off:off+32]
        major = entry[0]
        flags = entry[1]
        pad = entry[2:8]
        pre = struct.unpack("<Q", entry[8:16])[0]
        post = struct.unpack("<Q", entry[16:24])[0]
        res = struct.unpack("<Q", entry[24:32])[0]
        ok = (major < 0x80 and major != 0x80 and
              (pre == 0 or is_text_va(pre)) and
              (post == 0 or is_text_va(post)) and
              res == 0 and
              all(b == 0 for b in pad))
        if not ok:
            print(f"    stride-{stride}: STOP major=0x{major:x} flags=0x{flags:x} pre=0x{pre:x} post=0x{post:x} res=0x{res:x} pad={pad.hex()}")
            break
        entries.append((major, pre, post))
        print(f"    stride-{stride}: OK major=0x{major:x} pre=0x{pre:x} post=0x{post:x}")
    if entries:
        print(f"    VALID entries found: {len(entries)}")

# === Finding 5/6: scan .rdata for 41-entry hash arrays ===
# Try uint32 and uint64 arrays of size 41
print("\n=== Candidate 41-element arrays in .rdata ===")
for elem in [4, 8]:
    stride = elem
    count = 41
    for i in range(0, len(rdata_bytes) - count*stride, 4):
        chunk = rdata_bytes[i:i+count*stride]
        # Check if non-zero, ascending or "hash-like" (not small integers, not aligned RVAs)
        if elem == 4:
            vals = list(struct.unpack(f"<{count}I", chunk))
        else:
            vals = list(struct.unpack(f"<{count}Q", chunk))
        if 0 in vals: continue
        # Check if values are distinct and cover a wide range (hash-like)
        if len(set(vals)) != count: continue
        # Filter out things that look like VAs (0x14xxxxxxxx)
        vas = sum(1 for v in vals if 0x140000000 <= v <= 0x143000000)
        if vas > count // 2: continue  # too many VAs = not a hash table
        # Must have high-entropy: spread
        # all values > 0x10000 and not all have same high nibble
        if min(vals) < 0x10000: continue
        if elem == 8 and max(vals) < (1 << 32): continue  # 64-bit but tiny = unlikely
        va = rdata_va + i
        print(f"    elem={elem} fo=0x{rdata_fo+i:x} VA=0x{va:x} min=0x{min(vals):x} max=0x{max(vals):x}")
        break  # just first per elem
