#!/usr/bin/env python3
"""Extended signature DB attribution with multiple hash constructions."""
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

def murmur3_x64_64(data: bytes, seed: int = 0) -> int:
    # Simplified MurmurHash3 x64 128, return first 64 bits
    c1 = 0x87c37b91114253d5
    c2 = 0x4cf5ad432745937f
    h1 = seed
    h2 = seed
    nblocks = len(data) // 16
    for i in range(nblocks):
        k1, k2 = struct.unpack_from("<QQ", data, i * 16)
        k1 = (k1 * c1) & 0xFFFFFFFFFFFFFFFF
        k1 = ((k1 << 31) | (k1 >> 33)) & 0xFFFFFFFFFFFFFFFF
        k1 = (k1 * c2) & 0xFFFFFFFFFFFFFFFF
        h1 ^= k1
        h1 = ((h1 << 27) | (h1 >> 37)) & 0xFFFFFFFFFFFFFFFF
        h1 = (h1 + h2) & 0xFFFFFFFFFFFFFFFF
        h1 = (h1 * 5 + 0x52dce729) & 0xFFFFFFFFFFFFFFFF
        k2 = (k2 * c2) & 0xFFFFFFFFFFFFFFFF
        k2 = ((k2 << 33) | (k2 >> 31)) & 0xFFFFFFFFFFFFFFFF
        k2 = (k2 * c1) & 0xFFFFFFFFFFFFFFFF
        h2 ^= k2
        h2 = ((h2 << 31) | (h2 >> 33)) & 0xFFFFFFFFFFFFFFFF
        h2 = (h2 + h1) & 0xFFFFFFFFFFFFFFFF
        h2 = (h2 * 5 + 0x38495ab5) & 0xFFFFFFFFFFFFFFFF
    h1 ^= len(data)
    h2 ^= len(data)
    h1 = (h1 + h2) & 0xFFFFFFFFFFFFFFFF
    h2 = (h2 + h1) & 0xFFFFFFFFFFFFFFFF
    h1 = fmix64(h1)
    h2 = fmix64(h2)
    return h1

pe = pefile.PE(DRIVER, fast_load=True)
with open(DRIVER, "rb") as f:
    data = f.read()

blob = data[pe.get_offset_from_rva(DB_START):pe.get_offset_from_rva(DB_END)]
hashes = []
for i in range(0, len(blob) - 64, 64):
    rec = blob[i:i+64]
    flag = struct.unpack_from("<I", rec, 0)[0]
    hash1 = struct.unpack_from("<Q", rec, 4)[0]
    if flag in (1, 2) and hash1 != 0:
        hashes.append((DB_START + i, hash1))

print(f"Testing {len(hashes)} hashes")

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
    "cheatengine-x86_64.exe", "cheatengine-i386.exe", "CheatEngine.exe",
    "x64dbg.exe", "x32dbg.exe", "ollydbg.exe", "windbg.exe",
]

matches = []
for cand in candidates:
    for enc in (cand.encode("ascii"), cand.encode("utf-16-le"),
                cand.lower().encode("ascii"), cand.upper().encode("ascii")):
        # Variant 1: fmix64 of first 8 bytes
        if len(enc) >= 8:
            seed = struct.unpack_from("<Q", enc, 0)[0]
            h = fmix64(seed)
            for rva, db_hash in hashes:
                if h == db_hash:
                    matches.append((cand, "fmix64_first8", rva))
        # Variant 2: fmix64 of length + first 8
        if len(enc) >= 8:
            seed = struct.unpack_from("<Q", enc, 0)[0] ^ len(enc)
            h = fmix64(seed)
            for rva, db_hash in hashes:
                if h == db_hash:
                    matches.append((cand, "fmix64_len_xor", rva))
        # Variant 3: murmur3 of full data
        h = murmur3_x64_64(enc)
        for rva, db_hash in hashes:
            if h == db_hash:
                matches.append((cand, "murmur3", rva))
        # Variant 4: fmix64 of each 8-byte chunk, XORed
        if len(enc) >= 8:
            acc = 0
            for j in range(0, len(enc) - 7, 8):
                chunk = struct.unpack_from("<Q", enc, j)[0]
                acc ^= fmix64(chunk)
            for rva, db_hash in hashes:
                if acc == db_hash:
                    matches.append((cand, "fmix64_xor_chunks", rva))

print(f"Matches: {len(matches)}")
for m in matches:
    print(m)
