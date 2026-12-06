#!/usr/bin/env python3
"""Carve the 24-rule .text signature DB from EAC driver .rdata."""
import struct
import pefile
import json

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"
DB_START = 0x2DD020
DB_END   = 0x312850

pe = pefile.PE(DRIVER, fast_load=True)
image_base = pe.OPTIONAL_HEADER.ImageBase

with open(DRIVER, "rb") as f:
    data = f.read()

start_off = pe.get_offset_from_rva(DB_START)
end_off   = pe.get_offset_from_rva(DB_END)
blob = data[start_off:end_off]

print(f"DB range: RVA 0x{DB_START:X}..0x{DB_END:X} ({len(blob)} bytes)")

# Heuristic: signature rules are usually length-prefixed or fixed-size records.
# Dump first 0x200 bytes to inspect structure.
print("\nFirst 0x200 bytes:")
for i in range(0, min(0x200, len(blob)), 16):
    chunk = blob[i:i+16]
    hexs = " ".join(f"{b:02X}" for b in chunk)
    asc = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
    print(f"0x{DB_START+i:X}: {hexs:<48} {asc}")

# Try to identify record boundaries by looking for length fields or patterns.
# Common format: [len:4][sig:len][target:4] or [len:2][sig:len]...
print("\nCandidate length-prefixed records (u32 LE):")
pos = 0
records = []
for i in range(0, min(0x1000, len(blob)), 4):
    val = struct.unpack_from("<I", blob, i)[0]
    if 4 <= val <= 256 and i + 4 + val <= len(blob):
        sig = blob[i+4:i+4+val]
        # Check if signature looks like x86 code (has common opcodes)
        if any(b in sig for b in (0x55, 0x48, 0x8B, 0x89, 0xE8, 0xE9, 0xC3)):
            records.append({"offset": i, "length": val, "sig": sig.hex()})
            if len(records) <= 10:
                print(f"  +0x{i:X}: len={val} sig={sig[:32].hex()}...")

print(f"\nFound {len(records)} candidate records in first 0x1000 bytes")

with open("extract/signature_db_carve.json", "w") as f:
    json.dump({"start": DB_START, "end": DB_END, "candidates": records}, f, indent=2)
print("[+] Wrote extract/signature_db_carve.json")
