#!/usr/bin/env python3
"""
EAC mega-extraction script.
Target: full byte-level reversal of EAC-EOS Nov 17-20 2026 build.
Dumps everything semantically decodable; marks VMProtect regions as structural-only.

Usage:  python eac_extract.py <path/to/binary> <outdir>
Produces (in outdir):
  pe.json           - PE header, sections, imports, exports, debug, loadcfg
  sections.sha256   - SHA256 of each section's raw bytes
  entropy.csv       - Shannon entropy of each section (identifies VM / packed)
  strings.txt       - ANSI + wide strings with file offsets
  strings_cat.json  - categorized strings (crypto, TLS, errors, APIs, URLs, etc)
  rsa_keys.txt      - every embedded RSA SPKI (OID-scanned + DER-decoded)
  x509_certs.txt    - every embedded x509 cert (scanned + parsed)
  pem_blocks.txt    - every PEM block
  crypto_hits.txt   - crypto algorithm name hits (ChaCha20, Ed25519, AES-*, SHA-*, secp*, brainpool*, etc)
  tls_suites.txt    - TLS cipher suite strings
  tpm2.txt          - TPM2_CC_* command code hits
  guids.txt         - RFC4122 GUID pattern hits
  compression.txt   - zstd / Oodle / LZMA / gzip magic hits
  embedded_pe.txt   - MZ/PE scan within sections
  hash_dispatch.txt - 0xFF51AFD7ED558CCD + 0x9E3779B185EBCA87 + other hash constants
  functions.txt     - every function via .pdata RUNTIME_FUNCTION, with capstone disasm head
  pdata_funcs.json  - machine-readable function list
  authenticode.txt  - Authenticode PKCS#7 extraction
  vm_scan.txt       - VMProtect structural: entry call sites, dispatcher candidates, handler count estimate
  manifest_tags.txt - 4-char tag manifest (driver-specific)
  SUMMARY.txt       - human-readable summary of everything
"""
import os
import sys
import json
import hashlib
import math
import struct
import re
from pathlib import Path
from collections import Counter, defaultdict

import pefile
import capstone
import lief

if len(sys.argv) < 3:
    print("Usage: python eac_extract.py <binary> <outdir>", file=sys.stderr)
    sys.exit(1)

BIN_PATH = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

print(f"[+] loading {BIN_PATH} ({BIN_PATH.stat().st_size:,} bytes)", flush=True)
raw = BIN_PATH.read_bytes()
pe = pefile.PE(data=raw, fast_load=False)
pe.parse_data_directories()

# ---------------- utility ----------------

def shannon(buf):
    if not buf:
        return 0.0
    counts = Counter(buf)
    n = len(buf)
    return -sum((c/n) * math.log2(c/n) for c in counts.values())

def sha256(buf):
    return hashlib.sha256(buf).hexdigest()

# ---------------- 1. PE header, sections, dirs ----------------

pe_info = {
    "file": str(BIN_PATH),
    "size": len(raw),
    "sha256": sha256(raw),
    "md5": hashlib.md5(raw).hexdigest(),
    "machine": hex(pe.FILE_HEADER.Machine),
    "machine_name": pefile.MACHINE_TYPE.get(pe.FILE_HEADER.Machine, "?"),
    "timedatestamp": pe.FILE_HEADER.TimeDateStamp,
    "timedatestamp_hex": hex(pe.FILE_HEADER.TimeDateStamp),
    "numsections": pe.FILE_HEADER.NumberOfSections,
    "characteristics": hex(pe.FILE_HEADER.Characteristics),
    "characteristics_flags": [f for f in dir(pefile.IMAGE_CHARACTERISTICS) if not f.startswith("_") and isinstance(getattr(pefile.IMAGE_CHARACTERISTICS, f, None), int) and (pe.FILE_HEADER.Characteristics & getattr(pefile.IMAGE_CHARACTERISTICS, f))],
    "imagebase": hex(pe.OPTIONAL_HEADER.ImageBase),
    "sizeofimage": hex(pe.OPTIONAL_HEADER.SizeOfImage),
    "entrypoint_rva": hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint),
    "subsystem": pe.OPTIONAL_HEADER.Subsystem,
    "dllcharacteristics": hex(pe.OPTIONAL_HEADER.DllCharacteristics),
    "linker_version": f"{pe.OPTIONAL_HEADER.MajorLinkerVersion}.{pe.OPTIONAL_HEADER.MinorLinkerVersion}",
    "os_version": f"{pe.OPTIONAL_HEADER.MajorOperatingSystemVersion}.{pe.OPTIONAL_HEADER.MinorOperatingSystemVersion}",
    "subsystem_version": f"{pe.OPTIONAL_HEADER.MajorSubsystemVersion}.{pe.OPTIONAL_HEADER.MinorSubsystemVersion}",
    "checksum": hex(pe.OPTIONAL_HEADER.CheckSum),
    "sections": [],
    "data_directories": [],
}

# sections
section_shas = []
entropy_rows = ["section,vsize,vaddr,rawsize,rawaddr,charflags,entropy,sha256"]
for s in pe.sections:
    name = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    data = s.get_data()
    sh = sha256(data)
    ent = shannon(data)
    pe_info["sections"].append({
        "name": name,
        "virtual_address": hex(s.VirtualAddress),
        "virtual_size": hex(s.Misc_VirtualSize),
        "raw_size": hex(s.SizeOfRawData),
        "raw_address": hex(s.PointerToRawData),
        "characteristics": hex(s.Characteristics),
        "entropy": round(ent, 4),
        "sha256": sh,
    })
    section_shas.append(f"{sh}  {name}")
    entropy_rows.append(f"{name},{s.Misc_VirtualSize:#x},{s.VirtualAddress:#x},{s.SizeOfRawData:#x},{s.PointerToRawData:#x},{s.Characteristics:#x},{round(ent,4)},{sh}")

(OUT / "sections.sha256").write_text("\n".join(section_shas))
(OUT / "entropy.csv").write_text("\n".join(entropy_rows))

# data directories
for i, d in enumerate(pe.OPTIONAL_HEADER.DATA_DIRECTORY):
    pe_info["data_directories"].append({
        "index": i,
        "name": d.name,
        "va": hex(d.VirtualAddress),
        "size": hex(d.Size),
    })

# imports
pe_info["imports"] = {}
if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
    for lib in pe.DIRECTORY_ENTRY_IMPORT:
        libname = lib.dll.decode("latin-1") if isinstance(lib.dll, bytes) else lib.dll
        funcs = []
        for imp in lib.imports:
            name = imp.name.decode("latin-1", errors="replace") if imp.name else f"ordinal_{imp.ordinal}"
            funcs.append({"name": name, "ordinal": imp.ordinal, "address": hex(imp.address) if imp.address else None})
        pe_info["imports"][libname] = funcs

# delay-load imports
pe_info["delay_imports"] = {}
if hasattr(pe, "DIRECTORY_ENTRY_DELAY_IMPORT"):
    for lib in pe.DIRECTORY_ENTRY_DELAY_IMPORT:
        libname = lib.dll.decode("latin-1") if isinstance(lib.dll, bytes) else lib.dll
        funcs = []
        for imp in lib.imports:
            name = imp.name.decode("latin-1", errors="replace") if imp.name else f"ordinal_{imp.ordinal}"
            funcs.append({"name": name, "ordinal": imp.ordinal})
        pe_info["delay_imports"][libname] = funcs

# exports
pe_info["exports"] = []
pe_info["export_dll_name"] = None
if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
    try:
        pe_info["export_dll_name"] = pe.DIRECTORY_ENTRY_EXPORT.name.decode("latin-1") if pe.DIRECTORY_ENTRY_EXPORT.name else None
    except Exception:
        pass
    for exp in pe.DIRECTORY_ENTRY_EXPORT.symbols:
        name = exp.name.decode("latin-1", errors="replace") if exp.name else None
        pe_info["exports"].append({
            "name": name,
            "ordinal": exp.ordinal,
            "address": hex(exp.address) if exp.address else None,
            "forwarder": exp.forwarder.decode("latin-1") if exp.forwarder else None,
        })

# debug (RSDS / PDB path)
pe_info["debug"] = []
if hasattr(pe, "DIRECTORY_ENTRY_DEBUG"):
    for dbg in pe.DIRECTORY_ENTRY_DEBUG:
        entry = {"type": dbg.struct.Type, "sizeofdata": dbg.struct.SizeOfData}
        if hasattr(dbg, "entry") and dbg.entry:
            e = dbg.entry
            for attr in ("CvSignature", "Signature_Data1", "Signature_Data2", "Signature_Data3",
                         "Signature_Data4", "Age", "PdbFileName"):
                if hasattr(e, attr):
                    v = getattr(e, attr)
                    if isinstance(v, bytes):
                        v = v.rstrip(b"\x00").decode("latin-1", errors="replace")
                    entry[attr] = v if not isinstance(v, int) else hex(v)
        pe_info["debug"].append(entry)

# load config (CFG etc)
pe_info["load_config"] = None
if hasattr(pe, "DIRECTORY_ENTRY_LOAD_CONFIG"):
    lc = pe.DIRECTORY_ENTRY_LOAD_CONFIG.struct
    cfg = {}
    for attr in dir(lc):
        if attr.startswith("_"):
            continue
        v = getattr(lc, attr)
        if callable(v):
            continue
        if isinstance(v, int):
            cfg[attr] = hex(v)
        elif isinstance(v, (str, bytes)):
            cfg[attr] = v.decode("latin-1", errors="replace") if isinstance(v, bytes) else v
    pe_info["load_config"] = cfg

# TLS callbacks
pe_info["tls_callbacks"] = []
if hasattr(pe, "DIRECTORY_ENTRY_TLS"):
    try:
        tls = pe.DIRECTORY_ENTRY_TLS.struct
        pe_info["tls_struct"] = {"StartAddressOfRawData": hex(tls.StartAddressOfRawData),
                                 "EndAddressOfRawData": hex(tls.EndAddressOfRawData),
                                 "AddressOfIndex": hex(tls.AddressOfIndex),
                                 "AddressOfCallBacks": hex(tls.AddressOfCallBacks)}
    except Exception as e:
        pe_info["tls_err"] = str(e)

# relocations
pe_info["reloc_count"] = 0
pe_info["reloc_types"] = {}
if hasattr(pe, "DIRECTORY_ENTRY_BASERELOC"):
    for blk in pe.DIRECTORY_ENTRY_BASERELOC:
        for e in blk.entries:
            pe_info["reloc_count"] += 1
            pe_info["reloc_types"][str(e.type)] = pe_info["reloc_types"].get(str(e.type), 0) + 1

# resources
pe_info["resources"] = []
if hasattr(pe, "DIRECTORY_ENTRY_RESOURCE"):
    def walk_res(node, path=""):
        if hasattr(node, "directory"):
            for e in node.directory.entries:
                nm = e.name.string.decode("latin-1", errors="replace") if (e.name and hasattr(e.name, "string") and e.name.string) else str(e.id)
                walk_res(e, f"{path}/{nm}")
        elif hasattr(node, "data"):
            d = node.data
            pe_info["resources"].append({
                "path": path,
                "size": d.struct.Size,
                "offset_to_data": hex(d.struct.OffsetToData),
                "codepage": d.struct.CodePage,
            })
    for e in pe.DIRECTORY_ENTRY_RESOURCE.entries:
        nm = e.name.string.decode("latin-1", errors="replace") if (e.name and hasattr(e.name, "string") and e.name.string) else str(e.id)
        walk_res(e, nm)

(OUT / "pe.json").write_text(json.dumps(pe_info, indent=2, default=str))

# ---------------- 2. strings (ANSI + wide, with offsets) ----------------

print("[+] extracting strings", flush=True)
ansi_re = re.compile(rb"[\x20-\x7e]{6,}")
wide_re = re.compile(rb"(?:[\x20-\x7e]\x00){6,}")

ansi_strings = [(m.start(), m.group().decode("latin-1")) for m in ansi_re.finditer(raw)]
wide_strings = [(m.start(), m.group().decode("utf-16-le", errors="replace").rstrip("\x00")) for m in wide_re.finditer(raw)]

with (OUT / "strings.txt").open("w", encoding="utf-8", errors="replace") as f:
    f.write(f"# ANSI strings (len>=6): {len(ansi_strings)}\n")
    for off, s in ansi_strings:
        f.write(f"{off:#010x}  A  {s}\n")
    f.write(f"\n# WIDE strings (len>=6): {len(wide_strings)}\n")
    for off, s in wide_strings:
        f.write(f"{off:#010x}  W  {s}\n")

# categorize strings
cats = defaultdict(list)
cat_patterns = {
    "crypto":   re.compile(r"(?i)ChaCha20|Poly1305|Ed25519|EdDSA|Curve25519|X25519|AES-?12[8]|AES-?256|AES-CBC|AES-GCM|AES-CFB|AES-OFB|RSA|ECDSA|ECDH|secp\d+r?1?|brainpool\w+|SHA-?1\b|SHA-?256|SHA-?384|SHA-?512|MD5|HMAC|HKDF|CMAC|GCM|CCM|PKCS|CryptAcquireContext|BCrypt|NCrypt"),
    "tls":      re.compile(r"TLS[-_]|tls13|client finished|server finished|master secret|key expansion|extended master secret|CERTIFICATE|BEGIN CERT|public key hash"),
    "tpm":      re.compile(r"(?i)Tbsi_|Tbsip_|TPM2_|AIK|Attestation|platform ?quote|EK key|SRK"),
    "errors":   re.compile(r"error_|_error\.|launcher_error|setup_error|game_error\.|Err(Rpt|Report)_"),
    "urls":     re.compile(r"https?://[^\s\x00]+|www\.[^\s\x00]+|epicgames|datarouter|cloudfront|easy\.ac"),
    "regkeys":  re.compile(r"HKLM|HKCU|HKU\\|SOFTWARE\\|SYSTEM\\|CurrentControlSet"),
    "paths":    re.compile(r"C:\\|\\SystemRoot\\|\\\\\.\\|\\\\\?\\|%SystemRoot%|%ProgramFiles%|System32\\|SysWOW64\\"),
    "kernel_apis": re.compile(r"\b(Nt[A-Z][a-zA-Z]+|Zw[A-Z][a-zA-Z]+|Ps[A-Z][a-zA-Z]+|Ob[A-Z][a-zA-Z]+|Mm[A-Z][a-zA-Z]+|Ex[A-Z][a-zA-Z]+|Ke[A-Z][a-zA-Z]+|Rtl[A-Z][a-zA-Z]+|Io[A-Z][a-zA-Z]+|Fs[A-Z][a-zA-Z]+|Se[A-Z][a-zA-Z]+|Cm[A-Z][a-zA-Z]+|Fl[A-Z][a-zA-Z]+|Hv[A-Z][a-zA-Z]+)\b"),
    "named_objects": re.compile(r"Global\\\\?|Local\\\\?|\\BaseNamedObjects|\\\\\.\\pipe\\|\\Device\\"),
    "oodle":    re.compile(r"\b(Kraken|Selkie|Mermaid|Leviathan|Hydra|BitKnit|LZ[BHN][LWA]W?|HyperFast\d|SuperFast|Optimal\d|VeryFast)\b"),
    "guids":    re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"),
    "pdb":      re.compile(r"\.pdb\b", re.IGNORECASE),
    "cheat_tools": re.compile(r"(?i)Cheat ?Engine|Process ?Hacker|Xenos|HideToolz|WinDbg|LiveKD|PCHunter|PowerTool|WIN64AST|BattlEye|ACE-?BASE|EchoAC|Mhyprot|RTCore|cpuz1\d+|WinIO|RWDrv|WinPmem|WinDivert|Moonlight"),
    "oids":     re.compile(r"1\.2\.840\.10045|1\.2\.840\.113549|2\.16\.840\.1\.101|1\.3\.6\.1"),
}
for off, s in ansi_strings + wide_strings:
    for name, pat in cat_patterns.items():
        for m in pat.finditer(s):
            cats[name].append({"offset": hex(off), "match": m.group(0), "string": s[:200]})

(OUT / "strings_cat.json").write_text(json.dumps({k: v for k, v in cats.items()}, indent=2))

# ---------------- 3. RSA SPKI / x509 cert / PEM scan ----------------

print("[+] scanning for crypto keys/certs", flush=True)
# RSA SubjectPublicKeyInfo OID (rsaEncryption 1.2.840.113549.1.1.1)
# 30 0d 06 09 2a 86 48 86 f7 0d 01 01 01 05 00
RSA_OID = bytes.fromhex("300d06092a864886f70d0101010500")
# ecPublicKey OID (1.2.840.10045.2.1)
EC_OID = bytes.fromhex("06072a8648ce3d0201")
# secp256r1 OID (1.2.840.10045.3.1.7)
SECP256R1_OID = bytes.fromhex("06082a8648ce3d030107")
# secp384r1 OID (1.3.132.0.34)
SECP384R1_OID = bytes.fromhex("06052b81040022")
# secp521r1 OID (1.3.132.0.35)
SECP521R1_OID = bytes.fromhex("06052b81040023")

rsa_hits = [m.start() for m in re.finditer(re.escape(RSA_OID), raw)]
ec_hits = [m.start() for m in re.finditer(re.escape(EC_OID), raw)]
secp256r1_hits = [m.start() for m in re.finditer(re.escape(SECP256R1_OID), raw)]
secp384r1_hits = [m.start() for m in re.finditer(re.escape(SECP384R1_OID), raw)]
secp521r1_hits = [m.start() for m in re.finditer(re.escape(SECP521R1_OID), raw)]

with (OUT / "rsa_keys.txt").open("w") as f:
    f.write(f"# RSA SPKI OID occurrences: {len(rsa_hits)}\n")
    for off in rsa_hits:
        f.write(f"{off:#010x}  RSA_SPKI_OID\n")
        # try to read the enclosing SEQUENCE length — look back a few bytes for 30 82 XX XX
        for back in range(1, 32):
            if raw[off-back:off-back+1] == b"\x30":
                tag = raw[off-back]
                if back == 1:
                    break
                if tag == 0x30:
                    # read length
                    try:
                        if raw[off-back+1] == 0x82:
                            seq_len = struct.unpack(">H", raw[off-back+2:off-back+4])[0]
                            f.write(f"  SPKI SEQ starts @ {off-back:#010x}, len={seq_len}\n")
                            spki = raw[off-back:off-back+4+seq_len]
                            f.write(f"  SPKI head hex: {spki[:64].hex()}\n")
                            break
                    except Exception:
                        pass

    f.write(f"\n# ecPublicKey OID occurrences: {len(ec_hits)}\n")
    for off in ec_hits:
        f.write(f"{off:#010x}  ecPublicKey\n")
    f.write(f"\n# secp256r1 OID: {len(secp256r1_hits)}\n")
    for off in secp256r1_hits:
        f.write(f"{off:#010x}  secp256r1\n")
    f.write(f"\n# secp384r1 OID: {len(secp384r1_hits)}\n")
    for off in secp384r1_hits:
        f.write(f"{off:#010x}  secp384r1\n")
    f.write(f"\n# secp521r1 OID: {len(secp521r1_hits)}\n")
    for off in secp521r1_hits:
        f.write(f"{off:#010x}  secp521r1\n")

# x509 cert scan: look for 30 82 XX XX 30 82 XX XX 02 (cert SEQUENCE { TBSCertificate SEQUENCE { version [0] ... } })
cert_pattern = re.compile(rb"\x30\x82[\x00-\xff][\x00-\xff]\x30\x82[\x00-\xff][\x00-\xff](?:\xa0\x03\x02\x01)?[\x00-\xff]{0,4}\x02", re.DOTALL)
cert_hits = [m.start() for m in cert_pattern.finditer(raw)]
with (OUT / "x509_candidates.txt").open("w") as f:
    f.write(f"# candidate x509 cert SEQUENCE starts: {len(cert_hits)}\n")
    for off in cert_hits:
        try:
            outer_len = struct.unpack(">H", raw[off+2:off+4])[0] + 4
            blob = raw[off:off+outer_len]
            f.write(f"{off:#010x}  len={outer_len}  head={blob[:48].hex()}\n")
            # try to parse via lief if available
        except Exception:
            pass

# PEM scan
pem_hits = []
for m in re.finditer(rb"-----BEGIN [A-Z ]+-----", raw):
    end = raw.find(b"-----END", m.end())
    if 0 < end < m.end() + 65536:
        end_end = raw.find(b"-----", end + 5) + 5
        pem_hits.append((m.start(), raw[m.start():end_end].decode("latin-1", errors="replace")))

with (OUT / "pem_blocks.txt").open("w", encoding="utf-8") as f:
    f.write(f"# PEM blocks: {len(pem_hits)}\n")
    for off, blob in pem_hits:
        f.write(f"\n===== @ {off:#010x} =====\n{blob}\n")

# ---------------- 4. crypto hits, TLS suites, TPM2 codes, GUIDs, compression ----------------

print("[+] scanning crypto constants", flush=True)

crypto_names = [
    "ChaCha20", "Poly1305", "Ed25519", "EdDSA", "Curve25519", "X25519",
    "AES-128-CBC", "AES-128-GCM", "AES-256-CBC", "AES-256-GCM", "AES-192",
    "SHA-256", "SHA-384", "SHA-512", "SHA256", "SHA384", "SHA512", "SHA1", "MD5",
    "RSA-PSS", "RSA-PKCS1", "ECDSA", "ECDH", "HMAC", "HKDF", "CMAC",
    "secp256r1", "secp384r1", "secp521r1", "secp256k1", "secp224r1", "secp192r1",
    "brainpoolP256r1", "brainpoolP384r1", "brainpoolP512r1",
    "P-256", "P-384", "P-521", "Curve P-256", "Curve P-384",
    "mbedtls", "mbedTLS", "BoringSSL", "WolfSSL", "OpenSSL", "LibreSSL",
    "BCryptOpenAlgorithmProvider", "NCryptOpenStorageProvider",
]
with (OUT / "crypto_hits.txt").open("w") as f:
    for name in crypto_names:
        hits_a = [m.start() for m in re.finditer(re.escape(name.encode()), raw)]
        hits_w = [m.start() for m in re.finditer(re.escape(name.encode("utf-16-le")), raw)]
        if hits_a or hits_w:
            f.write(f"{name}  ansi={len(hits_a)}  wide={len(hits_w)}  first_ansi={hits_a[0] if hits_a else '-'}  first_wide={hits_w[0] if hits_w else '-'}\n")

# TLS cipher suite scan (mbedTLS and OpenSSL naming)
tls_suite_re = re.compile(rb"TLS[-_][A-Za-z0-9-]+")
tls_suites = sorted(set(m.group().decode("latin-1") for m in tls_suite_re.finditer(raw)))
(OUT / "tls_suites.txt").write_text("\n".join(tls_suites))

# TPM2 command codes (big-endian u32)
tpm2_codes = {
    "TPM2_CC_FirstCreate (0x00000131)": 0x131,
    "TPM2_CC_Create (0x00000153)": 0x153,
    "TPM2_CC_CreatePrimary (0x00000131)": 0x131,
    "TPM2_CC_Load (0x00000157)": 0x157,
    "TPM2_CC_Quote (0x00000158)": 0x158,
    "TPM2_CC_ReadPublic (0x00000173)": 0x173,
    "TPM2_CC_StartAuthSession (0x00000176)": 0x176,
    "TPM2_CC_Certify (0x00000148)": 0x148,
    "TPM2_CC_CertifyCreation (0x0000014A)": 0x14A,
    "TPM2_CC_GetRandom (0x0000017B)": 0x17B,
    "TPM2_CC_PolicyPCR (0x0000017F)": 0x17F,
    "TPM2_CC_FlushContext (0x00000165)": 0x165,
    "TPM2_CC_GetCapability (0x0000017A)": 0x17A,
    "TPM2_CC_PCR_Read (0x0000017E)": 0x17E,
    "TPM2_CC_PCR_Extend (0x00000182)": 0x182,
    "TPM2_CC_ActivateCredential (0x00000147)": 0x147,
    "TPM2_CC_Sign (0x0000015D)": 0x15D,
}
with (OUT / "tpm2.txt").open("w") as f:
    for label, code in tpm2_codes.items():
        be = struct.pack(">I", code)
        hits = [m.start() for m in re.finditer(re.escape(be), raw)]
        if hits:
            f.write(f"{label}  count={len(hits)}  first=@{hits[0]:#010x}  hex={be.hex()}\n")

# GUID scan — RFC4122 textual form
guid_re = re.compile(rb"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
guid_hits = sorted(set(m.group().decode("latin-1").upper() for m in guid_re.finditer(raw)))
(OUT / "guids.txt").write_text("\n".join(guid_hits))

# Compression magic
magics = {
    "zstd  28B52FFD": bytes.fromhex("28B52FFD"),
    "gzip  1F8B":     bytes.fromhex("1F8B"),
    "lzma  5D000000": bytes.fromhex("5D000000"),
    "bzip2 425A68":   bytes.fromhex("425A68"),
    "Oodle KRAK":     b"KRAK",
    "Oodle MERM":     b"MERM",
    "Oodle LZNA":     b"LZNA",
    "Oodle SELK":     b"SELK",
    "Oodle NOLZ":     b"NOLZ",
    "Oodle KRKN":     b"KRKN",
    "zlib  789C":     bytes.fromhex("789C"),
    "zlib  7801":     bytes.fromhex("7801"),
    "zlib  78DA":     bytes.fromhex("78DA"),
}
with (OUT / "compression.txt").open("w") as f:
    for label, m in magics.items():
        hits = [i.start() for i in re.finditer(re.escape(m), raw)]
        if hits:
            f.write(f"{label}  count={len(hits)}  first=@{hits[0]:#010x}  last={hits[-1]:#010x}\n")

# Embedded PE scan — MZ at any 4KB alignment
mz_hits = []
for m in re.finditer(rb"MZ[\x00-\xff]{58}[\x00-\xff]{4}", raw):
    off = m.start()
    try:
        pe_off_rel = struct.unpack("<I", raw[off+0x3c:off+0x40])[0]
        if 0 < pe_off_rel < 0x1000 and raw[off+pe_off_rel:off+pe_off_rel+4] == b"PE\x00\x00":
            mz_hits.append(off)
    except Exception:
        pass
with (OUT / "embedded_pe.txt").open("w") as f:
    f.write(f"# Embedded PE (MZ+PE signature pair) at any offset: {len(mz_hits)}\n")
    for off in mz_hits:
        f.write(f"  @ {off:#010x}\n")

# ---------------- 5. hash-dispatch constants ----------------

print("[+] scanning hash dispatch constants", flush=True)
hash_constants = {
    "splitmix64  0x9E3779B185EBCA87 (golden ratio seed; also xxHash64 PRIME64_1)": 0x9E3779B185EBCA87,
    "splitmix64  0xBF58476D1CE4E5B9 (real splitmix64 mult1)": 0xBF58476D1CE4E5B9,
    "splitmix64  0x94D049BB133111EB (real splitmix64 mult2)": 0x94D049BB133111EB,
    "MurmurHash3 fmix64 0xFF51AFD7ED558CCD (first mult)": 0xFF51AFD7ED558CCD,
    "MurmurHash3 fmix64 0xC4CEB9FE1A85EC53 (second mult)": 0xC4CEB9FE1A85EC53,
    "xxHash64 PRIME64_2 0xC2B2AE3D27D4EB4F": 0xC2B2AE3D27D4EB4F,
    "xxHash64 PRIME64_3 0x165667B19E3779F9": 0x165667B19E3779F9,
    "xxHash64 PRIME64_4 0x85EBCA77C2B2AE63": 0x85EBCA77C2B2AE63,
    "xxHash64 PRIME64_5 0x27D4EB2F165667C5": 0x27D4EB2F165667C5,
    "FNV1a-64 offset   0xCBF29CE484222325": 0xCBF29CE484222325,
    "FNV1a-64 prime    0x100000001B3": 0x100000001B3,
    "WYHash secret[0]  0xA0761D6478BD642F": 0xA0761D6478BD642F,
    "WYHash secret[1]  0xE7037ED1A0B428DB": 0xE7037ED1A0B428DB,
    "CRC-32C poly      0x82F63B78": 0x82F63B78,
    "CRC-32 reflected  0xEDB88320": 0xEDB88320,
}
with (OUT / "hash_dispatch.txt").open("w") as f:
    for label, const in hash_constants.items():
        # little-endian 8-byte scan (constants above 0xFFFFFFFF)
        if const > 0xFFFFFFFF:
            be = struct.pack("<Q", const)
        else:
            be = struct.pack("<I", const)
        hits = [m.start() for m in re.finditer(re.escape(be), raw)]
        if hits:
            first_ten = [hex(h) for h in hits[:10]]
            f.write(f"{label}\n  count={len(hits)}  first10={first_ten}\n")

# ---------------- 6. function enumeration via .pdata ----------------

print("[+] enumerating functions via .pdata", flush=True)
# Find .pdata section
pdata_section = None
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    if nm == ".pdata":
        pdata_section = s
        break

# For x64 Windows, RUNTIME_FUNCTION = { DWORD BeginAddress; DWORD EndAddress; DWORD UnwindData; } = 12 bytes each
pdata_funcs = []
if pdata_section:
    pdata_data = pdata_section.get_data()
    # Use the Misc_VirtualSize for correct bounds (RawSize can have padding)
    useful = pdata_data[:pdata_section.Misc_VirtualSize]
    for i in range(0, len(useful) - 11, 12):
        begin, end, unwind = struct.unpack("<III", useful[i:i+12])
        if begin == 0 and end == 0:
            continue
        pdata_funcs.append({"begin_rva": begin, "end_rva": end, "unwind_rva": unwind, "size": end - begin})

# dedupe by begin_rva
seen = set()
unique = []
for f in pdata_funcs:
    if f["begin_rva"] in seen:
        continue
    seen.add(f["begin_rva"])
    unique.append(f)
pdata_funcs = unique
# sort
pdata_funcs.sort(key=lambda x: x["begin_rva"])

# Compute statistics
sizes = [f["size"] for f in pdata_funcs if f["size"] > 0]
sizes.sort()
stats = {
    "total_functions": len(pdata_funcs),
    "total_bytes": sum(sizes),
    "min_size": sizes[0] if sizes else 0,
    "max_size": sizes[-1] if sizes else 0,
    "median_size": sizes[len(sizes)//2] if sizes else 0,
    "p95_size": sizes[int(len(sizes)*0.95)] if sizes else 0,
}

(OUT / "pdata_funcs.json").write_text(json.dumps({"stats": stats, "functions": pdata_funcs}, indent=2))

# ---------------- 7. disassemble each function (head only) ----------------

print(f"[+] disassembling {len(pdata_funcs)} functions (head only)", flush=True)
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

# map VA -> import name for quick lookups
import_va_map = {}
if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
    for lib in pe.DIRECTORY_ENTRY_IMPORT:
        libname = lib.dll.decode("latin-1") if isinstance(lib.dll, bytes) else lib.dll
        for imp in lib.imports:
            if imp.address:
                import_va_map[imp.address] = f"{libname}!{imp.name.decode('latin-1') if imp.name else f'ordinal_{imp.ordinal}'}"

# fast file-offset-from-RVA
def rva_to_offset(rva):
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

# limit disasm to first 256 bytes per function to keep output bounded
MAX_FUNC_DIS = 256

func_classifications = []
with (OUT / "functions.txt").open("w", encoding="utf-8", errors="replace") as f:
    f.write(f"# function enumeration via .pdata: {len(pdata_funcs)} functions\n")
    f.write(f"# stats: {stats}\n\n")
    for fn in pdata_funcs:
        begin = fn["begin_rva"]
        size = fn["size"]
        off = rva_to_offset(begin)
        if off is None:
            f.write(f"FUNC @ RVA {begin:#x} size {size} [unmappable]\n\n")
            continue
        slice_len = min(size, MAX_FUNC_DIS) if size > 0 else MAX_FUNC_DIS
        code = raw[off:off+slice_len]
        f.write(f"FUNC @ RVA {begin:#010x} off {off:#010x} size {size:#x}\n")
        api_calls = set()
        has_indirect_jmp = False
        has_call_imm = False
        try:
            for ins in md.disasm(code, pe.OPTIONAL_HEADER.ImageBase + begin):
                f.write(f"  {ins.address:#x}  {ins.bytes.hex():<20}  {ins.mnemonic} {ins.op_str}\n")
                if ins.mnemonic == "call":
                    has_call_imm = True
                    # try to resolve import call
                    if ins.op_str.startswith("qword ptr"):
                        m = re.match(r"qword ptr \[rip ([+-] \w+)\]", ins.op_str)
                        if m:
                            try:
                                disp = int(m.group(1).replace(" ", ""), 16)
                                target_va = ins.address + ins.size + disp
                                if target_va in import_va_map:
                                    api_calls.add(import_va_map[target_va])
                            except Exception:
                                pass
                if ins.mnemonic == "jmp" and "qword ptr" in ins.op_str:
                    has_indirect_jmp = True
        except Exception as e:
            f.write(f"  [disasm err: {e}]\n")
        if api_calls:
            f.write(f"  # resolved imports: {sorted(api_calls)}\n")
        f.write("\n")
        func_classifications.append({
            "rva": hex(begin),
            "size": size,
            "api_calls": sorted(api_calls),
            "indirect_jmp": has_indirect_jmp,
        })

(OUT / "func_classifications.json").write_text(json.dumps(func_classifications, indent=2))

# ---------------- 8. Authenticode / security directory ----------------

print("[+] extracting Authenticode security directory", flush=True)
sec_dir = pe.OPTIONAL_HEADER.DATA_DIRECTORY[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_SECURITY']]
with (OUT / "authenticode.txt").open("w") as f:
    f.write(f"# IMAGE_DIRECTORY_ENTRY_SECURITY  VA={sec_dir.VirtualAddress:#x}  Size={sec_dir.Size:#x}\n")
    if sec_dir.Size > 0:
        # file offset == VA (no RVA-ness for security table)
        sec_off = sec_dir.VirtualAddress
        wincert_hdr = raw[sec_off:sec_off+8]
        try:
            dw_length, w_rev, w_type = struct.unpack("<IHH", wincert_hdr)
            f.write(f"WIN_CERTIFICATE Length={dw_length:#x}  Revision={w_rev:#x}  Type={w_type:#x} (2=PKCS7_SIGNED_DATA, 0x200=TS_STACK_SIGNED)\n")
            pkcs7 = raw[sec_off+8:sec_off+8+dw_length-8]
            f.write(f"PKCS#7 blob size: {len(pkcs7)}\n")
            (OUT / "authenticode.p7s").write_bytes(pkcs7)
            f.write(f"Saved raw PKCS#7 to authenticode.p7s\n")
            # extract any printable fragments inside the PKCS#7
            frags = re.findall(rb"[\x20-\x7e]{6,}", pkcs7)
            for fr in frags[:200]:
                f.write(f"  {fr.decode('latin-1')}\n")
        except Exception as e:
            f.write(f"ERROR parsing security dir: {e}\n")
    else:
        f.write("No security directory (unsigned binary)\n")

# ---------------- 9. manifest / tag extraction (driver-specific) ----------------

print("[+] extracting 4-char manifest tags", flush=True)
# Based on prior findings: 45-tag manifest in driver at offset 0x303530
# Tags are 4 uppercase/lowercase chars grouped in rdata
with (OUT / "manifest_tags.txt").open("w") as f:
    tag_region_candidates = []
    for sec in pe.sections:
        nm = sec.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
        if nm in (".rdata", "rdata", ".data"):
            data = sec.get_data()
            # scan for runs of 4-char tags separated by 0 or spacing
            # a tag is 4 bytes of [A-Za-z0-9] with no null between
            i = 0
            while i < len(data) - 4:
                if all(32 < b < 127 and chr(b).isalnum() for b in data[i:i+4]):
                    # check that it's an isolated 4-char token
                    prev = data[i-1] if i > 0 else 0
                    nxt = data[i+4] if i+4 < len(data) else 0
                    if prev in (0, 0x20) and (nxt in (0, 0x20) or (32 < nxt < 127 and chr(nxt).isalnum() and data[i+5:i+8].isalnum())):
                        tag = data[i:i+4].decode("latin-1")
                        file_off = sec.PointerToRawData + i
                        tag_region_candidates.append((file_off, tag, nm))
                        i += 4
                        continue
                i += 1
    # cluster tags that are close together
    tag_region_candidates.sort()
    clusters = []
    current = []
    last_off = 0
    for off, tag, sec in tag_region_candidates:
        if current and off - last_off > 128:
            clusters.append(current)
            current = []
        current.append((off, tag, sec))
        last_off = off
    if current:
        clusters.append(current)
    # keep the biggest cluster
    clusters.sort(key=len, reverse=True)
    f.write(f"# tag clusters found (biggest 5):\n")
    for cl in clusters[:5]:
        f.write(f"\n--- cluster: {len(cl)} tags, @{cl[0][0]:#x} .. {cl[-1][0]:#x}\n")
        for off, tag, sec in cl:
            f.write(f"  @{off:#010x}  {tag:4s}  ({sec})\n")

# ---------------- 10. VMProtect / VM scan ----------------

print("[+] scanning for VMProtect structural signatures", flush=True)
# Classic VMProtect 3.x markers:
#   - A section with high entropy (>7.0) and very large size — the "vm bytecode" region
#   - CALL rel32 or JMP rel32 instructions whose target lands in that section
#   - Dispatcher pattern: lots of "mov reg, [reg]", "lea reg, [rel ...]", "jmp reg" sequences
# We have no definitive signature, so collect candidates.

vm_section_candidates = []
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    data = s.get_data()
    ent = shannon(data)
    size = s.Misc_VirtualSize
    chars = s.Characteristics
    is_exec = bool(chars & 0x20000000)
    if size > 100_000 and ent > 7.0:
        vm_section_candidates.append((nm, s.VirtualAddress, size, ent, is_exec))

with (OUT / "vm_scan.txt").open("w") as f:
    f.write("# High-entropy large section candidates (possible VM bytecode or encrypted payload):\n")
    for nm, va, sz, ent, is_exec in vm_section_candidates:
        f.write(f"  {nm:16s}  VA={va:#010x}  size={sz:#x}  entropy={ent:.3f}  exec={is_exec}\n")

    # If we have .text, scan it for CALLs whose target lands in a VM candidate region
    f.write("\n# VM-entry call sites (CALLs from .text into high-entropy exec regions):\n")
    text_section = None
    for s in pe.sections:
        nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
        if nm == ".text":
            text_section = s
            break
    if text_section:
        text_data = text_section.get_data()
        text_base = pe.OPTIONAL_HEADER.ImageBase + text_section.VirtualAddress
        vm_entries = []
        try:
            for ins in md.disasm(text_data, text_base):
                if ins.mnemonic in ("call", "jmp"):
                    # resolve absolute target for rel32
                    ops = ins.operands if hasattr(ins, "operands") else []
                    for op in ops:
                        if op.type == capstone.x86.X86_OP_IMM:
                            target = op.imm
                            # translate to RVA
                            target_rva = target - pe.OPTIONAL_HEADER.ImageBase
                            # check if it lands in a VM section candidate
                            for nm, va, sz, ent, is_exec in vm_section_candidates:
                                if is_exec and va <= target_rva < va + sz:
                                    vm_entries.append((ins.address, ins.mnemonic, target, nm))
                                    break
        except Exception as e:
            f.write(f"  [text disasm err: {e}]\n")

        f.write(f"  total vm-entry call/jmp sites: {len(vm_entries)}\n")
        for call_va, mnem, target, secname in vm_entries[:200]:
            f.write(f"    @ {call_va:#x}  {mnem}  {target:#x}  ->  {secname}\n")
        if len(vm_entries) > 200:
            f.write(f"    ... +{len(vm_entries)-200} more\n")
        (OUT / "vm_entries.json").write_text(json.dumps([{"call_va": hex(c), "mnem": m, "target_va": hex(t), "section": s} for c,m,t,s in vm_entries], indent=2))

# ---------------- 11. SUMMARY ----------------

print("[+] writing summary", flush=True)
with (OUT / "SUMMARY.txt").open("w") as f:
    f.write(f"=== EAC EXTRACTION SUMMARY ===\n")
    f.write(f"File: {BIN_PATH}\n")
    f.write(f"Size: {len(raw):,} bytes\n")
    f.write(f"SHA256: {sha256(raw)}\n")
    f.write(f"MD5: {hashlib.md5(raw).hexdigest()}\n")
    f.write(f"Machine: {pefile.MACHINE_TYPE.get(pe.FILE_HEADER.Machine, hex(pe.FILE_HEADER.Machine))}\n")
    f.write(f"TimeDateStamp: {pe.FILE_HEADER.TimeDateStamp} ({hex(pe.FILE_HEADER.TimeDateStamp)})\n")
    f.write(f"ImageBase: {hex(pe.OPTIONAL_HEADER.ImageBase)}\n")
    f.write(f"SizeOfImage: {hex(pe.OPTIONAL_HEADER.SizeOfImage)}\n")
    f.write(f"EntryPoint RVA: {hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint)}\n")
    f.write(f"PDB: {pe_info['debug']}\n")
    f.write(f"Exports: {len(pe_info['exports'])}  Internal DLL name: {pe_info.get('export_dll_name')}\n")
    f.write(f"Imports: {sum(len(v) for v in pe_info['imports'].values())} funcs across {len(pe_info['imports'])} DLLs\n")
    f.write(f"Delay imports: {len(pe_info['delay_imports'])} DLLs\n")
    f.write(f"Sections: {len(pe_info['sections'])}\n")
    f.write(f"Functions (.pdata): {stats['total_functions']}  total bytes {stats['total_bytes']:,}\n")
    f.write(f"ANSI strings (>=6): {len(ansi_strings)}\n")
    f.write(f"WIDE strings (>=6): {len(wide_strings)}\n")
    f.write(f"RSA SPKI OID sites: {len(rsa_hits)}\n")
    f.write(f"ecPublicKey OID sites: {len(ec_hits)}\n")
    f.write(f"secp256r1 OID sites: {len(secp256r1_hits)}\n")
    f.write(f"secp384r1 OID sites: {len(secp384r1_hits)}\n")
    f.write(f"secp521r1 OID sites: {len(secp521r1_hits)}\n")
    f.write(f"x509 cert candidates: {len(cert_hits)}\n")
    f.write(f"PEM blocks: {len(pem_hits)}\n")
    f.write(f"Embedded PE sigs: {len(mz_hits)}\n")
    f.write(f"GUIDs: {len(guid_hits)}\n")
    f.write(f"VM section candidates: {len(vm_section_candidates)}\n")

print("[+] done. artifacts in", OUT, flush=True)
