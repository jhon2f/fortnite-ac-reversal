#!/usr/bin/env python3
"""
authenticode.py — for every EAC PE, extract the Authenticode security
directory and byte-dump the embedded PKCS#7 certificate chain.

Output: AUTHENTICODE.md
"""

from __future__ import annotations

import hashlib
import os
import struct
import subprocess
import sys
import time
from typing import Any, Dict, List

import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "AUTHENTICODE.md")


def extract_sig(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=False)
    # The security directory is DataDirectory[4]
    sec_dir = pe.OPTIONAL_HEADER.DATA_DIRECTORY[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_SECURITY']]
    info: Dict[str, Any] = {
        "binary": binary,
        "file_sha256": hashlib.sha256(raw).hexdigest(),
        "has_sig": False,
        "sig_offset": sec_dir.VirtualAddress,  # file offset for SECURITY, not RVA!
        "sig_size": sec_dir.Size,
    }
    if sec_dir.Size == 0:
        return info
    info["has_sig"] = True
    sig_blob = raw[sec_dir.VirtualAddress:sec_dir.VirtualAddress + sec_dir.Size]
    # First 8 bytes = WIN_CERTIFICATE header
    if len(sig_blob) >= 8:
        dwLength, wRev, wCertType = struct.unpack_from("<IHH", sig_blob)
        info["win_cert_length"] = dwLength
        info["win_cert_revision"] = f"0x{wRev:x}"
        info["win_cert_type"] = f"0x{wCertType:x} ({'PKCS#7' if wCertType == 2 else 'unknown'})"
        pkcs7 = sig_blob[8:dwLength] if dwLength <= len(sig_blob) else sig_blob[8:]
        info["pkcs7_len"] = len(pkcs7)
        info["pkcs7_sha256"] = hashlib.sha256(pkcs7).hexdigest()
    # Try signtool/openssl if available for human-readable parse
    try:
        tmpdir = os.path.join(EACDIR, "extract", ".sigdump")
        os.makedirs(tmpdir, exist_ok=True)
        pkcs7_path = os.path.join(tmpdir, f"{binary}.pkcs7")
        with open(pkcs7_path, "wb") as fp:
            fp.write(sig_blob[8:dwLength] if dwLength <= len(sig_blob) else sig_blob[8:])
        info["pkcs7_path"] = pkcs7_path
        # Attempt openssl parse
        try:
            r = subprocess.run(
                ["openssl", "pkcs7", "-print_certs", "-inform", "DER", "-in", pkcs7_path, "-text", "-noout"],
                capture_output=True, text=True, timeout=30,
            )
            if r.returncode == 0:
                info["openssl_dump"] = r.stdout
        except Exception as exc:
            info["openssl_error"] = repr(exc)
    except Exception as exc:
        info["pkcs7_save_error"] = repr(exc)
    return info


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        try:
            r = extract_sig(b, p)
            reports.append(r)
            print(f"[auth] {b}: has_sig={r['has_sig']}  sig_size={r.get('sig_size')}", flush=True)
        except Exception as exc:
            print(f"[auth] FAILED {b}: {exc!r}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every PE Authenticode Signature\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every EAC PE, extracted the Authenticode security "
                 "directory (WIN_CERTIFICATE) + embedded PKCS#7 blob, computed "
                 "SHA-256, and ran `openssl pkcs7 -print_certs` when available.\n\n")

        fh.write("## Summary\n\n")
        fh.write("| binary | has_sig | sig_size | PKCS#7 len | PKCS#7 SHA-256 (first 32) |\n")
        fh.write("|---|---|---:|---:|---|\n")
        for r in reports:
            if r.get("has_sig"):
                fh.write(f"| {r['binary']} | ✓ | {r['sig_size']:,} | {r.get('pkcs7_len',0):,} | `{r.get('pkcs7_sha256','?')[:32]}...` |\n")
            else:
                fh.write(f"| {r['binary']} | — | 0 | 0 | — |\n")
        fh.write("\n")

        for r in reports:
            fh.write(f"## {r['binary']}\n\n")
            fh.write(f"- File SHA-256: `{r['file_sha256']}`\n")
            if not r.get("has_sig"):
                fh.write("- **NOT Authenticode-signed** (zero-length security directory)\n\n")
                continue
            fh.write(f"- WIN_CERTIFICATE length: {r.get('win_cert_length',0):,}\n")
            fh.write(f"- WIN_CERTIFICATE revision: {r.get('win_cert_revision','?')}\n")
            fh.write(f"- WIN_CERTIFICATE type: {r.get('win_cert_type','?')}\n")
            fh.write(f"- PKCS#7 payload length: {r.get('pkcs7_len',0):,} bytes\n")
            fh.write(f"- PKCS#7 payload SHA-256: `{r.get('pkcs7_sha256','?')}`\n")
            if "openssl_dump" in r:
                fh.write("\n### Openssl certificate dump\n\n```\n")
                # Truncate to reasonable length
                dump = r["openssl_dump"]
                if len(dump) > 8000:
                    dump = dump[:8000] + "\n... (truncated)"
                fh.write(dump)
                fh.write("\n```\n")
            elif "openssl_error" in r:
                fh.write(f"\n_(openssl parse failed: {r['openssl_error']})_\n")
            fh.write("\n")

    print(f"[auth] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
