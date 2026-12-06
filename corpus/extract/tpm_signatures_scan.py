#!/usr/bin/env python3
"""
tpm_signatures_scan.py - enumerate TPM-related byte signatures across
all EAC PEs. Looking for TPM-specific strings, TCG algorithm IDs,
Tbsi_* function names, and TPM COM GUIDs.
"""
from __future__ import annotations
import os, struct

PES = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT = r"C:\Users\user\Downloads\eac\TPM_SIGNATURES_SCAN.md"

PATTERNS = {
    # TCG event log signatures
    "Spec ID Event03": "TCG EFI platform spec event-log v2 signature",
    "Spec ID Event00": "TCG v1 signature (legacy)",
    # TPM 2.0 vendor strings
    "TPM 2.0": "TPM 2.0 version string",
    "TPM 1.2": "TPM 1.2 version string",
    # Microsoft TPM libraries
    "Tbsi_": "Microsoft TBSI (TPM Base Services Interface) API prefix",
    "Tbs_": "Microsoft TBS API prefix",
    "TpmAttGetPlatformAttestation": "TPM platform attestation API (Tbsi)",
    "TpmAttiGetTpmProperty": "TPM property API",
    # NCRYPT platform crypto keys (used for TPM-backed keys)
    "NCRYPT": "NCrypt platform crypto",
    # Platform crypto providers
    "Microsoft Platform Crypto Provider": "MS TPM key storage provider",
    # Attestation Service
    "AttestationIdentityKey": "TPM AIK",
    "EndorsementKey": "TPM EK",
    "PlatformQuote": "TPM Quote operation",
    "Quote": "generic Quote operation",
    "EacQuoteKey": "EAC internal TPM quote key (from MinaMeow)",
    "PlatformQuoteKeys": "EAC internal (MinaMeow)",
    "TpmRetrieveEkCertificate": "EK certificate retrieval",
    # Windows attestation + boot measurements
    "WinVerify": "WinVerifyTrust family",
    "Secure Boot": "secure boot string",
    "SecureBoot": "secure boot string (no space)",
    "BootDigest": "boot measurement digest",
    "PCRIndex": "TCG PCR index field name",
    "PCR Event": "PCR event ascii",
    # TCG hash algorithm numbers (TCG_ALG_IDs stored as little-endian 16-bit)
    # Won't scan these binary — just the strings
}


def main() -> int:
    rows = []
    for ps, desc in PATTERNS.items():
        row = {"string": ps, "desc": desc}
        for pe_name, path in PES.items():
            if not os.path.exists(path):
                row[pe_name] = 0; continue
            b = open(path, "rb").read()
            ansi = b.count(ps.encode("ascii"))
            utf16 = b.count(ps.encode("utf-16le"))
            row[pe_name] = ansi + utf16
        rows.append(row)

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# EAC TPM / Platform Attestation Signature Scan\n\n")
        fh.write("Byte-grep (ANSI + UTF-16LE) for TPM-related signatures across all 6 EAC PEs.\n\n")
        fh.write(f"| string | driver | bdll | adll | eossdk | launcher | svc | meaning |\n")
        fh.write(f"|---|---:|---:|---:|---:|---:|---:|---|\n")
        for row in rows:
            cells = [f"`{row['string']}`"]
            for pe_name in PES:
                v = row.get(pe_name, 0)
                cells.append(f"**{v}**" if v > 0 else "0")
            cells.append(row["desc"])
            fh.write("| " + " | ".join(cells) + " |\n")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
