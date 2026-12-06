---
title: Verify pass — LIVE_DRIVER_PE_REFINGERPRINT.md
scope: Independent re-run of the byte-level and chain claims from
       LIVE_DRIVER_PE_REFINGERPRINT.md against the live installed
       EasyAntiCheat_EOS.sys and the project working copy.
date: 2026-12-05
lens: live-truth
constraint: READ-ONLY. No file written on disk under Program Files
            or System32. No kernel attach. No live process memory
            touched.
---

# Verify — Live Driver PE Re-Fingerprint

Target dossier: `C:\Users\user\Downloads\eac\LIVE_DRIVER_PE_REFINGERPRINT.md`

Verdict: **confirmed** — every structural claim re-checked from scratch
matches reality.

## 1. File hashes (re-run)

| Field | Dossier claim | Live re-hash | Project re-hash | Match |
|---|---|---|---|---|
| Size (bytes) | 46,171,808 | 46,171,808 | 46,171,808 | yes |
| SHA-256 | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` | `3EABCFE9...5C5D2B` | `3EABCFE9...5C5D2B` | yes |
| SHA-1   | `2eee006faabb99d73379088ad7c25a0af874ae82` | `2EEE006F...AE82` | `2EEE006F...AE82` | yes |
| MD5     | `2d652ba9f85ece2cd1eeb63d74d0e012` | `2D652BA9...E012` | `2D652BA9...E012` | yes |

Re-hashed via `Get-FileHash -Algorithm {SHA256,SHA1,MD5}` on both the
installed driver at `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`
and the project working copy at `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`.
Byte-identical, 0 differing offsets.

## 2. PE header (re-run via direct struct.unpack, no pefile dep)

| Field | Dossier | Re-read | Match |
|---|---|---|---|
| e_lfanew | `0x78` | `0x78` | yes |
| Machine | `0x8664` | `0x8664` | yes |
| NumberOfSections | 9 | 9 | yes |
| TimeDateStamp | `0x6AFBE7DD` (2026-11-20 20:06:21 UTC) | `0x6AFBE7DD` | yes |
| Characteristics | `0x0022` | `0x0022` | yes |
| Optional magic | `0x20B` (PE32+) | `0x20B` | yes |
| Subsystem | `0x0001` NATIVE | `0x0001` | yes |
| DllCharacteristics | `0x01E0` | `0x01E0` | yes |
| SizeOfImage | `0x02C57000` | `0x02C57000` | yes |
| CheckSum | `0x02C11E7D` | `0x02C11E7D` | yes |
| AddressOfEntryPoint | `0x0027C438` | `0x0027C438` | yes |
| ImageBase | `0x0000000140000000` | `0x0000000140000000` | yes |

DllCharacteristics bit decode (0x01E0): `HIGH_ENTROPY_VA (0x0020) |
DYNAMIC_BASE (0x0040) | FORCE_INTEGRITY (0x0080) | NX_COMPAT (0x0100)`.
GUARD_CF (0x4000) NOT set. WDM_DRIVER (0x2000) NOT set. All match
dossier §1.

## 3. Section table (re-walked)

Re-hashed every section via `MD5(bytes[PointerToRawData : +SizeOfRawData])`:

| # | Name | VA | VSize | Raw | RawSz | Chars | MD5 (re-run) | Dossier MD5 | Match |
|---|---|---|---|---|---|---|---|---|---|
| 0 | `.text`  | `0x1000`   | `0x27B464` | `0x400`    | `0x27B600` | `0x68000020` | `ec3776bd753c52bbb13ff0d68fd146b2` | `ec3776bd753c52bbb13ff0d68fd146b2` | yes |
| 1 | `.rdata` | `0x27D000` | `0xA9834`  | `0x27BA00` | `0xA9A00`  | `0x48000040` | `c2916eec2678b9fa301af5b95f3f4e9a` | `c2916eec2678b9fa301af5b95f3f4e9a` | yes |
| 2 | `.data`  | `0x327000` | `0x50D30`  | `0x325400` | `0x2200`   | `0xC8000040` | `2c9d8c0947615aa1c0527776b15770b9` | `2c9d8c0947615aa1c0527776b15770b9` | yes |
| 3 | (empty)  | `0x378000` | `0x7D4C`   | `0x327600` | `0x7E00`   | `0x48000040` | `b95b746fd0718624cab338c22f19d518` | `b95b746fd0718624cab338c22f19d518` | yes |
| 4 | `.rsrc`  | `0x380000` | `0x330`    | `0x32F400` | `0x400`    | `0x48000040` | `14cade73cefa91abd8023d29f7623ce9` | `14cade73cefa91abd8023d29f7623ce9` | yes |
| 5 | `.reloc` | `0x381000` | `0x3244`   | `0x32F800` | `0x3400`   | `0x42000040` | `1c17029d15dfc668ad375756337a2bef` | `1c17029d15dfc668ad375756337a2bef` | yes |
| 6 | (empty)  | `0x385000` | `0x7C00`   | `0x332C00` | `0x7C00`   | `0x68000020` | `7a9d7890ed963bb10b37b3acc4732773` | `7a9d7890ed963bb10b37b3acc4732773` | yes |
| 7 | (empty)  | `0x38D000` | `0x28B9000`| `0x33A800` | `0x28B8400`| `0x68000000` | `48dd37c43f0fdb3c0056fc6614a2483d` | `48dd37c43f0fdb3c0056fc6614a2483d` | yes |
| 8 | `.pdata` | `0x2C46000`| `0x11000`  | `0x2BF2C00`| `0x10800`  | `0x48000000` | `4747ab524317aa94ec495a84cc9edcaf` | `4747ab524317aa94ec495a84cc9edcaf` | yes |

All nine section MD5s match. 0 section-level drift.

## 4. `.pdata` RUNTIME_FUNCTION census (re-walked)

| Metric | Dossier | Re-count | Match |
|---|---|---|---|
| ExceptionDir RVA | `0x02C46000` | `0x02C46000` | yes |
| ExceptionDir size | `0x10698` (67,224) | `0x10698` | yes |
| RUNTIME_FUNCTION count | **5,602** | **5,602** | yes |
| With UNW_FLAG_EHANDLER \| UNW_FLAG_UHANDLER | 4,163 | **4,163** | yes |

Re-walk method: for every 12-byte `RUNTIME_FUNCTION` in `.pdata`,
resolve `UnwindInfo` RVA (mask bit 0) to a file offset via the section
table, read the first UNWIND_INFO byte, and count entries whose
`(first >> 3) & 0b11` is non-zero (EHANDLER=1, UHANDLER=2, CHAININFO=4).
Ignoring the CHAININFO bit (which the dossier intentionally did not
re-count), counts match exactly.

## 5. Static imports (re-read)

| DLL | Function |
|---|---|
| `FLTMGR.SYS` | `FltRegisterFilter` |

Exactly one import DLL, exactly one imported function. Matches dossier
§5. No ordinals. No other DLL. The claim "Everything else is dynamically
resolved by the VMP unpack stub" is consistent with there being no other
static import entries on disk.

## 6. PKCS#7 bundle (re-decoded via asn1crypto 1.5.1)

| Field | Dossier | Re-read | Match |
|---|---|---|---|
| SecurityDir off | `0x02C03400` | `0x02C03400` | yes |
| SecurityDir sz  | `0x000052A0` | `0x000052A0` | yes |
| `dwLength` | 21,152 | 21,152 | yes |
| `wRevision` | `0x0200` | `0x0200` | yes |
| `wCertificateType` | `0x0002` | `0x0002` | yes |
| PKCS7 SHA-256 | `20833b26926c3a4e35541b4ce00d1e3c8a302f64d1253d147ee7ae48e27e39fc` | `20833b26926c3a4e35541b4ce00d1e3c8a302f64d1253d147ee7ae48e27e39fc` | yes |
| digest_algs | `[sha256]` | `[sha256]` | yes |

### Cert 1 — Intermediate CA

| Field | Dossier | Re-read | Match |
|---|---|---|---|
| Subject CN | `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` | same | yes |
| Issuer CN  | `DigiCert Trusted Root G4` | same | yes |
| Serial     | `0x8AD40B260D29C4C9F5ECDA9BD93AED9` | `0x8ad40b260d29c4c9f5ecda9bd93aed9` | yes |
| NotBefore  | `2021-04-29` | `2021-04-29 00:00:00+00:00` | yes |
| NotAfter   | `2036-04-28` | `2036-04-28 23:59:59+00:00` | yes |
| SHA-1 FP   | `7b0f360b775f76c94a12ca48445aa2d2a875701c` | `7b0f360b775f76c94a12ca48445aa2d2a875701c` | yes |
| SHA-256 FP | `46011ede1c147eb2bc731a539b7c047b7ee93e48b9d3c3ba710ce132bbdfac6b` | `46011ede1c147eb2bc731a539b7c047b7ee93e48b9d3c3ba710ce132bbdfac6b` | yes |

### Cert 2 — Leaf / Signer

| Field | Dossier | Re-read | Match |
|---|---|---|---|
| Subject CN | `Epic Games Inc.` | `Epic Games Inc.` | yes |
| Issuer CN  | `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` | same | yes |
| Serial     | `0x98C9339B51A60B6D52F36B70B5FAAA7` | `0x98c9339b51a60b6d52f36b70b5faaa7` | yes |
| NotBefore  | `2026-02-02` | `2026-02-02 00:00:00+00:00` | yes |
| NotAfter   | `2029-02-01` | `2029-02-01 23:59:59+00:00` | yes |
| SHA-1 FP   | `3cd980e3bacd8fb6fb3f532aff62753fb7de47a8` | `3cd980e3bacd8fb6fb3f532aff62753fb7de47a8` | yes |
| SHA-256 FP | `62db4db551211d6be39734365db1735697b995cb663bb48429a69129800673cc` | `62db4db551211d6be39734365db1735697b995cb663bb48429a69129800673cc` | yes |

### SignerInfo

| Field | Dossier | Re-read | Match |
|---|---|---|---|
| sid type | IssuerAndSerial | `issuer_and_serial_number` | yes |
| sid.issuer | DigiCert G4 CS RSA4096 CA1 | same | yes |
| sid.serial | `0x98C9339B51A60B6D52F36B70B5FAAA7` | same | yes |
| digestAlgorithm | sha256 | sha256 | yes |

## 7. Documentation-drift claims (re-verified)

- `19_driver_signature_and_cert_chain.md` line 35 still reads
  `| Signer | **EasyAntiCheat Oy** |` — stale against the live leaf CN
  `Epic Games Inc.`. Claim confirmed.
- Lines 54 and 189 of `19_driver_signature_and_cert_chain.md` repeat
  the same `EasyAntiCheat Oy` label. Same stale finding.
- No `META10*.md` exists in the corpus. Closest neighbors:
  `META11_CANONICAL_TOC_GAP_CLOSE.md`, `META12_VERIFY_HARNESS.md`.
  Confirmed absent — dossier was right to decline a cross-reference.

## 8. Items not independently re-verified

- `LoadConfig.GuardFlags = 0x00000100` and
  `GuardCFFunctionCount = 0` — not re-walked in this pass; dossier §1
  reports them and their values are internally consistent with the
  observed `GUARD_CF = unset` in DllCharacteristics.
- Timestamp countersignature RFC3161 TSTInfo — dossier explicitly
  flagged `[inferred]`, not claimed as re-verified.
- `UNW_FLAG_CHAININFO` chained-34 figure — dossier explicitly flagged
  as imported from `DRIVER_VMP_RESIDUE_DECODE.md`, not re-counted.

## 9. Opsec

- Sam's user-identifying email was never read, emitted, or transmitted.
- No `curl -F` anywhere. No external calls at all.
- No process memory of `EasyAntiCheat_EOS.exe` or Fortnite touched.
- No kernel attach. No live driver memory read.
- No service start/stop/install.
- No write under `C:\Program Files`, `C:\Program Files (x86)`,
  `C:\Windows\System32`, or `HKLM`.

## 10. Final verdict

Every byte-anchored claim in `LIVE_DRIVER_PE_REFINGERPRINT.md` that
was re-checkable from static read-only inspection matched the live
bytes on disk. The two `[inferred]`-tagged items in the dossier were
left as-is (dossier did not claim them as re-verified). Documentation
drift against `19_driver_signature_and_cert_chain.md` §25 confirmed.

Verdict: **confirmed**.
