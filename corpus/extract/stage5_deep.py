#!/usr/bin/env python3
"""
Stage 5 — Deep analysis:
 1. Handler byte-signature clustering (count unique VMP handlers)
 2. Hash site structure analysis (context bytes around 0xFF51AFD7ED558CCD / 0x94D049BB133111EB)
 3. a.dll decryption key hunt (look for key material near the 5 exports)
 4. IOCTL cross-check against BishopTopG's 0x22e0XX surface
 5. SHA-256/SHA-512 K-table scan (driver crypto)
 6. WinTrust GUID scan (00AAC56B / F750E6C3)
"""
import sys, struct, re, hashlib
from pathlib import Path
from collections import Counter, defaultdict
import pefile
import capstone

if len(sys.argv) < 3:
    print("Usage: python stage5_deep.py <binary> <outdir>", file=sys.stderr)
    sys.exit(1)

BIN = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

raw = BIN.read_bytes()
pe = pefile.PE(data=raw, fast_load=False)
pe.parse_data_directories()
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True
IMG_BASE = pe.OPTIONAL_HEADER.ImageBase

# -------- 1. Handler byte-signature clustering --------
# Find the monster section (big exec unnamed section)
monster = None
cage = None
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or ""
    is_exec = bool(s.Characteristics & 0x20000000)
    if is_exec and s.Misc_VirtualSize > 1_000_000 and nm not in (".text",):
        monster = s
    elif is_exec and 50_000 < s.Misc_VirtualSize < 500_000 and nm not in (".text",):
        cage = s

with (OUT / "handler_cluster.txt").open("w") as f:
    if monster:
        f.write(f"Monster section: VA={monster.VirtualAddress:#x} size={monster.Misc_VirtualSize:#x}\n")
        data = monster.get_data()
        # Cluster potential handler starts by first 32 bytes signature
        # VMProtect handlers typically start at aligned addresses — sample every 16 bytes
        sig_counts = Counter()
        for off in range(0, len(data) - 32, 16):
            sig = data[off:off+32]
            # skip all-zero or all-same
            if sig.count(sig[0]) == 32:
                continue
            sig_counts[sig] += 1
        f.write(f"\nUnique 32-byte signatures sampled every 16 bytes: {len(sig_counts)}\n")
        f.write(f"Top 20 most-repeated signatures (potential dispatcher / common handler prologue):\n")
        for sig, cnt in sig_counts.most_common(20):
            f.write(f"  x{cnt}:  {sig.hex()}\n")
        # also cluster by first 8 bytes (looser)
        sig8 = Counter()
        for off in range(0, len(data) - 8, 1):
            sig = data[off:off+8]
            if sig.count(sig[0]) >= 7:
                continue
            sig8[sig] += 1
        f.write(f"\nTop 20 repeated 8-byte sequences (instruction-level patterns):\n")
        for sig, cnt in sig8.most_common(20):
            f.write(f"  x{cnt}:  {sig.hex()}\n")
    else:
        f.write("No monster section found\n")

# -------- 2. Hash site structure analysis --------
with (OUT / "hash_sites.txt").open("w") as f:
    for const_name, const_val in [
        ("MurmurHash3_fmix64_mul1", 0xFF51AFD7ED558CCD),
        ("splitmix64_mul2",         0x94D049BB133111EB),
        ("splitmix64_mul1",         0xBF58476D1CE4E5B9),
        ("xxHash64_PRIME64_1",      0x9E3779B185EBCA87),
    ]:
        be = struct.pack("<Q", const_val)
        hits = [m.start() for m in re.finditer(re.escape(be), raw)]
        f.write(f"\n=== {const_name} (0x{const_val:016X})  count={len(hits)} ===\n")
        # for first 5 and last 5 hits, dump surrounding 48 bytes
        sample_hits = hits[:5] + hits[-5:] if len(hits) > 10 else hits
        for h in sample_hits:
            lo = max(0, h-24)
            hi = min(len(raw), h+32)
            ctx = raw[lo:hi]
            # try capstone disasm of context (as x86-64 near the constant)
            f.write(f"  @{h:#010x}  prev24+const+post:  {ctx.hex()}\n")
            try:
                for ins in md.disasm(raw[lo:hi], IMG_BASE + lo):
                    f.write(f"      {ins.address:#x}  {ins.mnemonic} {ins.op_str}\n")
                    if ins.address > IMG_BASE + h:
                        break
            except Exception as e:
                f.write(f"      [disasm err: {e}]\n")

# -------- 3. a.dll decryption key hunt --------
# Look for 16/32-byte sequences that could be AES keys near the 5 exports
# and near the start of the 34 MB .data section
if "packed" in BIN.name.lower():
    exports = []
    if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
        for e in pe.DIRECTORY_ENTRY_EXPORT.symbols:
            name = e.name.decode("latin-1", errors="replace") if e.name else None
            exports.append({"name": name, "rva": e.address, "ordinal": e.ordinal})

    with (OUT / "decryption_hunt.txt").open("w") as f:
        f.write("a.dll decryption key hunt\n\n")
        f.write(f"Exports: {exports}\n\n")

        # For each export, disasm first 256 bytes
        for exp in exports:
            rva = exp["rva"]
            # find file offset
            off = None
            for s in pe.sections:
                vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
                if s.VirtualAddress <= rva < s.VirtualAddress + vs:
                    off = rva - s.VirtualAddress + s.PointerToRawData
                    break
            if off is None:
                continue
            f.write(f"\n=== EXPORT '{exp['name']}' RVA={rva:#x} file_off={off:#x} ===\n")
            code = raw[off:off+512]
            try:
                for ins in md.disasm(code, IMG_BASE + rva):
                    f.write(f"  {ins.address:#x}  {ins.bytes.hex():<20}  {ins.mnemonic} {ins.op_str}\n")
                    if ins.mnemonic == "ret":
                        break
            except Exception as e:
                f.write(f"  [disasm err: {e}]\n")

        # Look for 16-byte sequences in .text that look like AES keys (not all-zero, not increasing byte pattern)
        # AES keys are typically random 16 bytes, often loaded via `movups xmm, [rip+offset]`
        f.write(f"\n=== movups xmm0, [rip+?] instructions in .text (potential AES key loads) ===\n")
        text_s = None
        for s in pe.sections:
            if s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") == ".text":
                text_s = s
                break
        if text_s:
            text_data = text_s.get_data()
            # movups xmm0, [rip+disp32] = 0F 10 05 XX XX XX XX  (5 or 7 bytes)
            # Also movdqa, movdqu, movaps
            patterns = [
                (b"\x0f\x10\x05", "movups xmm0, [rip+?]"),
                (b"\x0f\x10\x0d", "movups xmm1, [rip+?]"),
                (b"\x66\x0f\x6f\x05", "movdqa xmm0, [rip+?]"),
                (b"\xf3\x0f\x6f\x05", "movdqu xmm0, [rip+?]"),
            ]
            for pat, label in patterns:
                hits_a = [m.start() for m in re.finditer(re.escape(pat), text_data)]
                for h in hits_a[:15]:
                    disp_off = h + len(pat)
                    if disp_off + 4 <= len(text_data):
                        disp = struct.unpack("<i", text_data[disp_off:disp_off+4])[0]
                        tgt_rva = text_s.VirtualAddress + disp_off + 4 + disp
                        # resolve target
                        for s2 in pe.sections:
                            vs = max(s2.Misc_VirtualSize, s2.SizeOfRawData)
                            if s2.VirtualAddress <= tgt_rva < s2.VirtualAddress + vs:
                                nm2 = s2.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or "<unnamed>"
                                tgt_off = tgt_rva - s2.VirtualAddress + s2.PointerToRawData
                                if tgt_off + 16 <= len(raw):
                                    kb = raw[tgt_off:tgt_off+16]
                                    f.write(f"  {label}  @.text+{h:#x}  -> RVA={tgt_rva:#x} sec={nm2}  16B={kb.hex()}\n")
                                break

# -------- 4. IOCTL cross-check: look for 0x22e007-0x22e06b values --------
with (OUT / "ioctl_crosscheck.txt").open("w") as f:
    f.write("Cross-check against BishopTopG's 15 METHOD_NEITHER IOCTL candidates (0x22e0XX)\n\n")
    bishop_ioctls = [0x22e007, 0x22e00f, 0x22e017, 0x22e01b, 0x22e01f, 0x22e023, 0x22e043,
                     0x22e047, 0x22e04b, 0x22e04f, 0x22e053, 0x22e05b, 0x22e063, 0x22e067, 0x22e06b]
    for ioctl in bishop_ioctls:
        be = struct.pack("<I", ioctl)
        hits = [m.start() for m in re.finditer(re.escape(be), raw)]
        f.write(f"  IOCTL {ioctl:#x}  count={len(hits)}  first5={[hex(h) for h in hits[:5]]}\n")

# -------- 5. SHA-256/512 K-table and MD5 constant scan --------
with (OUT / "crypto_tables.txt").open("w") as f:
    # SHA-512 K[0..3] first 32 bytes big-endian
    SHA512_K = struct.pack(">4Q", 0x428a2f98d728ae22, 0x7137449123ef65cd,
                                  0xb5c0fbcfec4d3b2f, 0xe9b5dba58189dbbc)
    hits = [m.start() for m in re.finditer(re.escape(SHA512_K), raw)]
    f.write(f"SHA-512 K[0..3] first 32B hits: {len(hits)}  {hits[:5]}\n")

    # SHA-512 initial H
    SHA512_IV = struct.pack(">8Q", 0x6a09e667f3bcc908, 0xbb67ae8584caa73b,
                                    0x3c6ef372fe94f82b, 0xa54ff53a5f1d36f1,
                                    0x510e527fade682d1, 0x9b05688c2b3e6c1f,
                                    0x1f83d9abfb41bd6b, 0x5be0cd19137e2179)
    hits = [m.start() for m in re.finditer(re.escape(SHA512_IV), raw)]
    f.write(f"SHA-512 IV hits: {len(hits)}  {hits[:5]}\n")

    # MD5 constants (T values) — the first 4 are 0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee
    MD5_T = struct.pack("<4I", 0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee)
    hits = [m.start() for m in re.finditer(re.escape(MD5_T), raw)]
    f.write(f"MD5 T[0..3] hits: {len(hits)}  {hits[:5]}\n")
    # MD5 K[0] = sin-derived constants, first 4 individual
    MD5_K0 = struct.pack("<I", 0xd76aa478)
    hits_k0 = [m.start() for m in re.finditer(re.escape(MD5_K0), raw)]
    f.write(f"MD5 K[0] 0xd76aa478 solo hits: {len(hits_k0)}  first5={hits_k0[:5]}\n")

    # SHA-1 initial H values
    SHA1_IV = struct.pack(">5I", 0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0)
    hits = [m.start() for m in re.finditer(re.escape(SHA1_IV), raw)]
    f.write(f"SHA-1 IV hits: {len(hits)}  {hits[:5]}\n")

    # Also search for AES tables with wider span — Rijndael GMULT or inverse SBOX
    AES_INV_SBOX = bytes([0x52,0x09,0x6a,0xd5,0x30,0x36,0xa5,0x38,0xbf,0x40,0xa3,0x9e,0x81,0xf3,0xd7,0xfb])
    hits = [m.start() for m in re.finditer(re.escape(AES_INV_SBOX), raw)]
    f.write(f"AES inverse SBOX first 16B hits: {len(hits)}  {hits[:5]}\n")

    # MD4 constants
    MD4_T = struct.pack("<2I", 0x5a827999, 0x6ed9eba1)
    hits = [m.start() for m in re.finditer(re.escape(MD4_T), raw)]
    f.write(f"MD4 T[0..1] hits: {len(hits)}  {hits[:5]}\n")

# -------- 6. WinTrust GUID scan --------
with (OUT / "wintrust_guids.txt").open("w") as f:
    # WINTRUST_ACTION_GENERIC_VERIFY_V2 = {00AAC56B-CD44-11D0-8CC2-00C04FC295EE}
    gv2 = bytes.fromhex("6BC5AA0044CDD0118CC200C04FC295EE")
    hits = [m.start() for m in re.finditer(re.escape(gv2), raw)]
    f.write(f"WINTRUST_ACTION_GENERIC_VERIFY_V2 bin GUID hits: {len(hits)}  {hits[:5]}\n")

    # DRIVER_ACTION_VERIFY = {F750E6C3-38EE-11D1-85E5-00C04FC295EE}
    dav = bytes.fromhex("C3E650F7EE38D11185E500C04FC295EE")
    hits = [m.start() for m in re.finditer(re.escape(dav), raw)]
    f.write(f"DRIVER_ACTION_VERIFY bin GUID hits: {len(hits)}  {hits[:5]}\n")

    # Also text forms
    for txt in ["00AAC56B-CD44-11D0", "F750E6C3-38EE-11D1", "WINTRUST_ACTION", "DRIVER_ACTION"]:
        hits_a = [m.start() for m in re.finditer(re.escape(txt.encode()), raw)]
        hits_w = [m.start() for m in re.finditer(re.escape(txt.encode("utf-16-le")), raw)]
        if hits_a or hits_w:
            f.write(f"text '{txt}': ansi={len(hits_a)} wide={len(hits_w)}  first_ansi={hits_a[:3]} first_wide={hits_w[:3]}\n")

print("[+] stage5 done", flush=True)
