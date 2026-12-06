#!/usr/bin/env python3
"""Attempt to attribute signature DB entries by brute-forcing fmix64 hashes."""
import struct
import pefile

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"
DB_START = 0x2DD020
DB_END   = 0x312850

def fmix64(k):
    k ^= k >> 33
    k = (k * 0xff51afd7ed558ccd) & 0xFFFFFFFFFFFFFFFF
    k ^= k >> 33
    k = (k * 0xc4ceb9fe1a85ec53) & 0xFFFFFFFFFFFFFFFF
    k ^= k >> 33
    return k

def hash_bytes(data: bytes) -> int:
    # Try fmix64 of first 8 bytes, then of full data as seed
    if len(data) >= 8:
        seed = struct.unpack_from("<Q", data, 0)[0]
        return fmix64(seed)
    return 0

pe = pefile.PE(DRIVER, fast_load=True)
with open(DRIVER, "rb") as f:
    data = f.read()

start_off = pe.get_offset_from_rva(DB_START)
blob = data[start_off:pe.get_offset_from_rva(DB_END)]

# Extract hash candidates from 64-byte records
hashes = []
for i in range(0, len(blob) - 64, 64):
    rec = blob[i:i+64]
    flag = struct.unpack_from("<I", rec, 0)[0]
    hash1 = struct.unpack_from("<Q", rec, 4)[0]
    size = struct.unpack_from("<I", rec, 12)[0]
    if flag in (1, 2) and hash1 != 0:
        hashes.append((DB_START + i, hash1, size))

print(f"Extracted {len(hashes)} hash candidates")

# Dictionary of known strings to hash
candidates = [
    "Cheat Engine", "Xenos Injector", "HideToolz", "Global Hack",
    "Process Hacker", "WinDbg", "LiveKD", "PCHunter64", "PowerTool X64",
    "WIN64AST", "Windows Kernel Explorer", "WinD64", "TermDD",
    "CPU-Z", "WinIO", "RWDrv", "WinPmem", "WinDivert",
    "BattlEye", "ACE-BASE", "EchoAC", "MyhProt2",
    "VirtualBox", "VMware", "QEMU", "Hyper-V", "KVM", "Xen",
    "SMEP Bypass (B)", "SMEP Bypass (C)",
    "kdmapper", "iqvw64e.sys", "capcom.sys", "dbutil_2_3.sys",
    "gdrv.sys", "rtcore64.sys", "msio64.sys", "ntstrsafe.sys",
]

# Try multiple hash constructions
matches = []
for cand in candidates:
    encodings = [
        cand.encode("ascii"),
        cand.encode("utf-16-le"),
        cand.lower().encode("ascii"),
        cand.upper().encode("ascii"),
    ]
    for enc in encodings:
        if len(enc) >= 8:
            seed = struct.unpack_from("<Q", enc, 0)[0]
            h = fmix64(seed)
            for rva, db_hash, size in hashes:
                if h == db_hash:
                    matches.append((cand, rva, h))
                    print(f"MATCH: {cand} -> 0x{rva:X}")

print(f"\nTotal matches: {len(matches)}")
if not matches:
    print("No matches with fmix64(seed=first8bytes). DB may use different hash or input format.")
