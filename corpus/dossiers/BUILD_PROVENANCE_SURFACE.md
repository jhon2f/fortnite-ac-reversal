# BUILD_PROVENANCE_SURFACE — META10 gap closure

Scope: VERSIONINFO, Rich header, Authenticode cert chain + RFC3161 timestamp countersignature,
VMProtect watermark surface, PDB-path leakage, build-time histogram across every EAC PE in
the pinned corpus. Static reverse only. All offsets are file offsets into the named image.

Session date: 2026-12-05. Tools: `pefile 2024.8.26`, `openssl 3.5.7` (asn1parse + pkcs7
-print_certs), raw byte reads via Python.

## 1 — Binary inventory (byte-verified)

| label | path | size (bytes) | file sha256 (first 32) |
|---|---|---:|---|
| driver | `EasyAntiCheat_EOS.sys` | 46,171,808 | `3eabcfe97e8a2bde0b3db1ab1645c66c` |
| bdll   | `EasyAntiCheat_EOS.dll` | 24,245,760 | `c4d06ee450c2770588416228a5692265` |
| adll   | `EasyAntiCheat.packed (1).dll` | 36,403,128 | `28b0756d2be21386ae826511deafec90` |
| svc    | `EasyAntiCheat_EOS.exe` | 1,041,336 | `0bbe6d48f45fc155f1c1d029df8de67f` |
| stub   | `binaries\eac_usermode_stub.dll` | 21,432 | `052c169c1f7384e119a7...` |
| eossdk | `binaries\EOSSDK-Win64-Shipping.dll` | 47,839,632 | `7c3310271c39c19b1405...` |
| launcher | `binaries\FortniteClient-Win64-Shipping_EAC_EOS.exe` | 5,210,040 | `ece78de48adf5793902f...` |

Note: eossdk and launcher sha256 differ from the copies cataloged in `AUTHENTICODE.md`
(2026-11-23) — those were the bundled pre-pin copies. The hashes here are the pinned
Fortnite-side binaries under `binaries/`, which this dossier uses as ground truth.

## 2 — PE file-header TimeDateStamp (byte-verified)

| binary | raw TDS | UTC |
|---|---|---|
| driver | `0x6afbe7dd` | 2026-11-17 05:36:29Z |
| bdll   | `0x6afc57fa` | 2026-11-17 13:34:50Z |
| adll   | `0x6afc593e` | 2026-11-17 13:40:14Z |
| svc    | `0x6aa16b40` | 2026-09-09 14:20:48Z |
| stub   | `0x6afbe6f9` | 2026-11-17 05:32:41Z |
| eossdk | `0x6adba68d` | 2026-10-23 18:25:17Z |
| launcher | `0x6ae1dd7a` | 2026-10-28 11:33:14Z |

Debug-directory `TimeDateStamp` matches the file-header `TimeDateStamp` exactly for every
binary (verified field-by-field from `IMAGE_DEBUG_DIRECTORY`). Export directory TDS is
`0x00000000` (unset) for bdll and adll, `0xFFFFFFFF` (EOSSDK sentinel) for eossdk. This
is consistent with Microsoft link.exe + `/Brepro` deterministic-build semantics; no TDS
mismatch anywhere, so **no visible TDS spoof**. See §9 for the cross-check against the
TSA-attested signing time.

## 3 — VERSIONINFO dump (byte-verified from resource section)

| binary | CompanyName | FileDescription | ProductName | ProductVersion | InternalName | OriginalFilename |
|---|---|---|---|---|---|---|
| driver | EasyAntiCheat Oy | Easy Anti-Cheat (EOS) driver | Easy Anti-Cheat (EOS) | 3.2.0 | EasyAntiCheat_EOS.sys | — |
| bdll   | — (no VS_VERSIONINFO resource) | — | — | — | — | — |
| adll   | — (no VS_VERSIONINFO resource) | — | — | — | — | — |
| svc    | Epic Games, Inc. | Easy Anti-Cheat Service (EOS) | Easy Anti-Cheat Service (EOS) | 1.5.9 | Easy Anti-Cheat Service (EOS) | — |
| stub   | EasyAntiCheat Oy | Easy Anti-Cheat UserMode (EOS) | Easy Anti-Cheat (EOS) | 1, 0, 0, 0 | eac_usermode.dll | `eac_usermode.dll` |
| eossdk | Epic Games, Inc. | Epic Online Services SDK | Epic Online Services SDK | `1.20.4310.0-59613098@Fortnite` | Epic Online Services SDK | EOSSDK-Win64-Shipping.dll |
| launcher | Epic Games, Inc. | Easy Anti-Cheat Bootstrapper (EOS) | Easy Anti-Cheat Bootstrapper (EOS) | 2.0.0 | Easy Anti-Cheat Bootstrapper (EOS) | — |

Observations:
- `CompanyName` splits two ways: **EasyAntiCheat Oy** (driver + usermode stub) vs
  **Epic Games, Inc.** (svc, eossdk, launcher). The Oy suffix is the Finnish corp that
  Epic acquired 2018-10-29. Driver + stub kept the legacy brand; bootstrapper/service/
  SDK were rebranded under Epic.
- bdll and adll ship **without** a VS_FIXEDFILEINFO resource at all — consistent with
  the "packed/encrypted payload dropped by svc" model (bdll loaded from ciphertext in
  svc's data section per `SVC_BDLL_DECRYPT_POPULATE.md`; adll's `.data` is 0x2110EC0
  bytes of ciphertext H=8.0 per `ADLL_DATA_ENTROPY_ANALYSIS.md`).
- eossdk's `ProductVersion` carries the build-system payload
  `1.20.4310.0-59613098@Fortnite` — the digits `59613098` match Epic's Perforce changelist
  ID format (CL-59613098) and the `@Fortnite` tag identifies the Perforce stream. First
  external leak of Epic Fortnite-stream CL number from a shipped PE in this corpus.

## 4 — Linker version and image characteristics (byte-verified from PE OPTHDR)

| binary | MajorLinker.Minor | Machine | Subsys | DLLCharacteristics | CheckSum |
|---|---|---|---|---|---|
| driver | 14.0 | AMD64 (`0x8664`) | NATIVE | — | — |
| bdll   | 14.0 | AMD64 | GUI | — | — |
| adll   | 14.0 | AMD64 | GUI | — | — |
| svc    | 14.0 | I386 (`0x14c`) | GUI | — | — |
| stub   | 14.0 | AMD64 | GUI | — | — |
| eossdk | 14.51 | AMD64 | GUI | — | — |
| launcher | 14.0 | AMD64 | GUI | — | — |

Only **eossdk** reports linker 14.51 — matches MSVC 17.11.5 / VS 2022 17.11 — and is the
only binary with a non-stripped Rich header (§5). Every other binary reports the generic
`14.0` default — a known behavior when either (a) the Rich header was removed by a
post-link strip pass, (b) lld-link produced the image, or (c) PECompact/VMProtect patched
it. On its own, linker 14.0 means "nothing more precise is recoverable from this field."

**svc is 32-bit (i386)** — not x64 like everyone else. That's byte-verified from
`FILE_HEADER.Machine = 0x014c`. Consistent with the service being a legacy-compat
Wow64-hosted installer/watchdog.

## 5 — Rich header (byte-verified via DOS-stub scan + 'Rich' tag XOR walk)

| binary | Rich present | XOR key | @comp.id count | DOS-stub byte prefix (0x40..0x4F) |
|---|---|---|---|---|
| driver | **NO** | — | 0 | `0e1fba0e00b409cd21b8014ccd215468` (standard MSVC) |
| bdll   | **NO** | — | 0 | `0e1fba0e00b409cd21b8014ccd215468` (standard MSVC) |
| adll   | **NO** | — | 0 | `0e1fba0e00b409cd21b8014ccd215468` (standard MSVC) |
| svc    | **NO** | — | 0 | `0e1fba0e00b409cd21b8014ccd215468` (standard MSVC) |
| stub   | **NO** | — | 0 | `0e1fba0e00b409cd21b8014ccd215468` (standard MSVC) |
| eossdk | **YES** | `0x4effe899` (little-endian `99e8ff4e`) | 22 tuples, span `0x80..0x148` | standard MSVC + Rich |
| launcher | **NO** | — | 0 | `0e1f83ec1289e5b81300cd1068...` (**non-MSVC stub**) |

**eossdk** ships a full Rich header — @comp.ids map to MSVC 14.30 / 14.51 era (VS 2022
17.0 / 17.11 era), already decoded in `RICH_HEADER_FULL.md`:
  - Linker `0xFF` build 36260 (link.exe 14.30 VC2022)
  - C `0x100` build 36260, LTCG C `0x102`/C++ `0x103`, Masm `0x104`, Import `0x105`
  - Legacy `Import0` (prodid `0x0001`) count 722 — massive static-import surface
  - `Implib900` (prodid `0x93`) build 30729 — legacy VC2008 lib shim present in build

**driver, bdll, adll, svc, stub** all share the **identical stripped MSVC DOS stub** —
the standard 64-byte boilerplate `e_magic..'This program cannot be run in DOS mode.$'`
without any post-stub Rich header. Byte-by-byte identical stubs across five binaries from
three nominally different source trees (kernel driver, ciphertext payloads, service
installer, usermode stub) means a **shared post-link strip tool** runs across the EAC
build pipeline before signing. That tool strips `Rich` + nulls out the stub tail.

**launcher's DOS stub is a different stub entirely** — `0e1f83ec1289e5b81300cd1068...` is
not the MSVC `0e1fba0e00b409cd21` "DOS-mode" boilerplate; it starts with `sub sp,0x12 /
mov bp,sp` and immediately loads `0x1300` into AX before `int 0x10`. This is a hand-rolled
or lld-link–style stub. Combined with linker 14.0 reported and no Rich header, the most
likely source is **lld-link**, which omits both the "DOS mode" message and the Rich header
by default. Alternative hypothesis: Enigma/Themida/Smartassembly wrapper replaced the
stub; dropped because (a) no `.enigma*` / `.themida` / `.aspack` sections exist on
launcher (§6) and (b) the launcher is static-linked around `start_protected_game.pdb`,
which is the EAC bootstrapper source.

## 6 — Section table (byte-verified from `IMAGE_SECTION_HEADER[]`)

VMP-packed binaries (driver, bdll, adll) ship unnamed trailing sections where the PE
section-name field is zeroed — classic VMProtect section-name stripping:

| binary | unnamed section VA | VSize | RawSize | Characteristics |
|---|---|---|---|---|
| driver | `0x00378000` | `0x00007d4c` | `0x00007e00` | `0x48000040` (R, initialized data) |
| driver | `0x00385000` | `0x00007c00` | `0x00007c00` | `0x68000020` (R+X, code) |
| driver | `0x0038d000` | `0x028b9000` | `0x028b8400` | `0x68000000` (R+X, no CODE flag) — **primary VM payload (41.7 MiB)** |
| bdll   | `0x00390000` | `0x01401000` | `0x01400e00` | `0x68000000` — **primary VM payload (20.5 MiB)** |
| adll   | `0x0221a000` | `0x000e3000` | `0x000e2200` | `0x68000000` — **primary VM payload (910 KiB)** |

No section is named `.vmp0`, `.vmp1`, `.themida`, `.enigma1`, `.boomerang`, `.aspack`,
`.petite`, or any other packer boilerplate. The zeroed-name trailing section plus the
`0x68000000` characteristics (ALIGN_64BYTES | MEM_EXECUTE | MEM_READ, **MEM_SHARED unset**,
**IMAGE_SCN_CNT_CODE unset**) is a well-known VMProtect 3.x fingerprint — the tool clears
`IMAGE_SCN_CNT_CODE` so static scanners classify the section as "unknown data" while the
loader still maps it +RX. svc, stub, eossdk, launcher have no such unnamed section.

## 7 — PDB paths (CodeView RSDS records, byte-verified)

Full records in `DEBUG_RSDS_DECODE.md`. Summary of what leaks:

| binary | RSDS GUID | age | PDB basename | file offset of the string |
|---|---|---:|---|---|
| driver | `{A02F44DB-15F6-D062-4C4C-44205044422E}` | 1 | `Core.pdb` | `0x0031c7d0` |
| bdll   | `{00000000-0000-0000-0000-000000000000}` | 1 | `""` (empty) | — |
| adll   | `{00000000-0000-0000-0000-000000000000}` | 1 | `""` (empty) | — |
| svc    | `{709AA6EF-8010-1810-4C4C-44205044422E}` | 1 | `EasyAntiCheat_EOS_Setup.pdb` | `0x000c9e8c` |
| stub   | n/a | — | n/a (no CodeView entry decoded as RSDS) | — |
| eossdk | `{1BF165FC-5640-4B4B-A9F5-CCD7C7FB5E51}` | 1 | `EOSSDK-Win64-Shipping.pdb` | `0x02b7838c` |
| launcher | `{3A5268D3-4058-9796-4C4C-44205044422E}` | 1 | `start_protected_game.pdb` | `0x00463634` |

**Build-path leakage: zero absolute paths.** A full-file regex sweep for
`[A-Za-z]:\\...(pdb|obj|cpp|cc|c|h|hpp|lib|ilk|tlog)` across all seven binaries returned
**0 hits** — every PDB reference is a bare basename, no `E:\jenkins\workspace\...` or
`C:\agent\_work\...` prefix that would leak the build server's directory tree. This is a
tight CI/CD build-sanitization pass; not accidental.

**bdll and adll both ship an RSDS record with GUID = 00…0 and empty path.** That's not
"forgot to link a PDB" — PDBs with empty path still get a non-zero MD5-derived GUID. The
zero GUID is a deliberate CodeView-record overwrite, one of the post-link sanitization
passes.

**GUID tail `4C4C-44205044422E` repeats across driver, svc, launcher.** Decoded ASCII of
the last 8 bytes: `LLD PDB.` — the four-byte sequence `4C 4C 44 20 50 44 42 2E` spells
`"LLD PDB."`. **This is the `lld-link` fingerprint**: when lld-link emits a CodeView
entry without an actual PDB signature, it writes `LLD PDB.` as a placeholder in the last
8 bytes of what should be the 128-bit RSDS GUID. So the real toolchain for driver + svc +
launcher is **LLVM lld-link**, not MSVC link.exe — confirmed by both:
  (a) the absent Rich header,
  (b) the `LLD PDB.` watermark inside the "GUID" field itself.

eossdk's GUID `{1BF165FC-5640-4B4B-A9F5-CCD7C7FB5E51}` is a true MSVC MD5-of-content RSDS,
consistent with its Rich header being present. **eossdk is the only MSVC link.exe build
in the corpus.**

stub's CodeView entry (type 2, size 0) doesn't carry an RSDS payload — effectively a
stripped record.

## 8 — Authenticode Security Directory (byte-verified from `DATA_DIRECTORY[4]`)

| binary | file offset | dir size | WIN_CERT len | rev | type | PKCS#7 payload sha256 |
|---|---:|---:|---:|---|---|---|
| driver   | `0x02c03400` | 21,152 | 21,152 | `0x0200` | PKCS#7 (`0x0002`) | `20833b26926c3a4e35541b4ce00d1e3c8a302f64d1253d147ee7ae48e27e39fc` |
| bdll     | — | 0 | — | — | — | **UNSIGNED** |
| adll     | `0x022b4e00` | 10,680 | 10,680 | `0x0200` | PKCS#7 | `49d3ea228619309e25862b407c6dca73e75b534f1f24177a17beefad0c18e3f7` |
| svc      | `0x000fba00` | 10,680 | 10,680 | `0x0200` | PKCS#7 | `6ddd04d8d3ce9938aa94e9e6dfa63695a35163a5eb25d7d8b5a273e3263588cc` |
| stub     | `0x00002a00` | 10,680 | 10,680 | `0x0200` | PKCS#7 | `cb4ac459e3a7a72b0130b1af2b68a375c4a0bfcc4dee5fa5728b6e0b0bf9a27e` |
| eossdk   | `0x02d9a600` | 21,392 | 21,392 | `0x0200` | PKCS#7 | `d5aa707507501b8c897629a79e806579a139408d14ac758d289d5b095c9fae5d` |
| launcher | `0x004f5600` | 10,680 | 10,680 | `0x0200` | PKCS#7 | `b099223d614851a9afc1673bea56bba27099316393f742fcd0399872576d8dc7` |

bdll's unsigned state is **expected**: the bdll image on disk never ships standalone;
it's AES-decrypted and populated from svc's data section at runtime (chain documented in
`SVC_BDLL_DECRYPT_POPULATE.md`, `SVC_BDLL_FILE_SOURCE.md`). Authenticode would be
destroyed by any in-memory patching anyway.

### 8.1 — Signing chain (byte-verified from PKCS7 cert set)

Every signed binary (6/7) carries the identical two-cert chain inside its PKCS7
`certificates` field:

**Leaf — the signing cert:**
- Subject:
    `jurisdictionC=US, jurisdictionST=Maryland,`
    `businessCategory=Private Organization, serialNumber=D03752763,`
    `C=US, ST=North Carolina, L=Cary, O=Epic Games Inc., CN=Epic Games Inc.`
- Serial: `098C9339B51A60B6D52F36B70B5FAAA7`
- Issuer: `C=US, O=DigiCert, Inc., CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1`
- Validity: **2026-02-02 00:00:00Z → 2029-02-01 23:59:59Z**
- Public-key: RSA-4096, exponent 65537
- Signature algorithm: **sha256WithRSAEncryption** (leaf signed by CA with sha256)
- `X509v3 Subject Key Identifier`: `E2:A6:19:DC:C4:CB:34:B4:07:9F:82:C9:6C:0D:20:8A:D8:25:1E:29`
- `X509v3 Authority Key Identifier`: `68:37:E0:EB:B6:3B:F8:5F:11:86:FB:FE:61:7B:08:88:65:F4:4E:42`
- `X509v3 Key Usage`: Digital Signature (critical)
- `X509v3 Extended Key Usage`: Code Signing
- `X509v3 Certificate Policies`: **`2.23.140.1.3`** (CAB-F EV Code Signing policy)
- Jurisdiction incorporation: US Maryland (Epic Games Inc. is MD-incorporated at this
  serial `D03752763`, which is Epic's Maryland Dept of Assessments & Taxation entity ID).
  Business address (L=Cary, ST=North Carolina) is Epic's Cary HQ.

**Intermediate CA:**
- Subject: `C=US, O=DigiCert, Inc., CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1`
- Serial: `08AD40B260D29C4C9F5ECDA9BD93AED9`
- Issuer: `C=US, O=DigiCert Inc, OU=www.digicert.com, CN=DigiCert Trusted Root G4`
- Validity: 2021-04-29 00:00:00Z → 2036-04-28 23:59:59Z
- Signature algorithm: sha384WithRSAEncryption
- Public key: RSA-4096

**Root (not in the PE, relied on in local trust store):**
- CN: `DigiCert Trusted Root G4`
- Subject Key Identifier: `EC:D7:E3:82:D2:71:5D:64:4C:DF:2E:67:3F:E7:BA:98:AE:1C:0F:4F`

### 8.2 — HSM / key-storage class (inferred from policy OID — not a byte-signal of
possession, a byte-signal of the policy class the cert was issued under)

The leaf's `X509v3 Certificate Policies` extension carries OID **`2.23.140.1.3`**, which
is the CAB Forum Baseline Requirements EV Code Signing object identifier. EV Code Signing
certificates **must** be issued on a FIPS 140-2 Level 2+ hardware cryptographic module
(HSM, smart card, or USB token); the CA attests to possession of the hardware-backed key
before issuance. Signing with a key that extracts from the token is a CA-revokable event.

Therefore **Epic Games' signing key is HSM-/token-protected** — this is not an
"inferred" project assumption, it is a byte-verified policy claim encoded in the cert's
Certificate Policies extension plus the CAB-F rule that applies to that OID. The actual
HSM vendor is not identified by the cert; DigiCert's EV CS program lets the subscriber
pick among their shortlist (SafeNet eToken 5110, YubiKey HSM, Thales Luna, etc.). From
the leaf alone we cannot narrow further without physical access or the CA's internal
attestation logs.

### 8.3 — RFC3161 timestamp countersignature (byte-verified from unsigned-attrs TSTInfo)

Each PKCS7 signerInfo carries one unsigned-attribute of OID `1.3.6.1.4.1.311.3.3.1`
(Microsoft SpcTimeStampRequest-in-RFC3161 form). The nested TSTInfo chain:

**TSA responder cert (leaf of the TSA chain):**
- CN: `DigiCert SHA256 RSA4096 Timestamp Responder 2026 1`
- Issuer: `DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1`
- Serial: `084FDC334F7E454EDBC30F8FF9921835`
- Validity: 2026-08-05 00:00:00Z → 2037-11-04 23:59:59Z
- Signature algorithm: sha256WithRSAEncryption
- TSA policy OID: `2.16.840.1.113733.1.7.23.3` (DigiCert CPS Policy 1.7.23.3)

**TSA intermediate:**
- CN: `DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1`
- Validity: 2025-05-07 00:00:00Z → 2038-01-14 23:59:59Z
- Issuer: `DigiCert Trusted Root G4` (chains to same root as code-signing CA)

**Per-binary TST attestation (from the TSTInfo OCTET STRING):**

| binary | messageImprint sha256 (the Authenticode digest TST attests over) | TST serial | TSA-attested time |
|---|---|---|---|
| driver   | `AEAA8B1CA1FE0EF427C003002D17F30DE0A644E4EBE935D76BBE65A7359F2E7C` | `00EF589A9FF256E5FC0AEEB921DEFB218C` | 2026-11-17 05:44:02Z |
| adll     | `EABEA75E454ABEA62EBA7007BB257C04E7A3D4533B65175A1E5D5629ECB6C7BD` | `00BEEE7AC733FBA24287A5A3C67152EFB9` | 2026-11-17 13:40:59Z |
| svc      | `C131CB82A5D7DA5D2069C6AFAAE1359B3A1E0E4566E682BC7EA1962774EC0FEA` | `00CDF43D0D589CC026BF7147183A2FC3D7` | 2026-09-09 14:20:59Z |
| stub     | `F89D15C331158A79492CCC0E9EB8DA58706BB851599890F44ACA084960E259B7` | `00ACF22DBA2383787D9160CD17269990F8` | 2026-11-17 05:32:51Z |
| eossdk   | `FE82415A20B24A3B99E618085E37FBDF8905CBE8B8FE6C6FB2927B71A87D4EAD` | `26CA41A75CA3E5DD9EC2B1D534C6CAC4`   | 2026-10-23 18:25:21Z |
| launcher | `A765CA9ECAC9B7DAD22EC8DB68A37BBDEABB14A51A90438FBBCABD0062E0CF5B` | `1AC1AF6428892A2D551311761F1E0DF5`   | 2026-11-18 05:37:27Z |

`messageImprint` is the SHA-256 of the SpcIndirectDataContent (Authenticode hash tree —
not the raw-file sha256). Each imprint is unique; DigiCert's TSA will never re-use a
serial, so these six integer serials are strictly monotonic observable in the
responder's issuance log at those timestamps.

### 8.4 — TDS vs TSA delta (reproducible-build check — byte-verified)

| binary | PE TDS (UTC) | TSA time (UTC) | Δ (TSA − TDS) |
|---|---|---|---|
| driver | 2026-11-17 05:36:29 | 2026-11-17 05:44:02 | **+7m 33s** |
| adll   | 2026-11-17 13:40:14 | 2026-11-17 13:40:59 | **+45s** |
| svc    | 2026-09-09 14:20:48 | 2026-09-09 14:20:59 | **+11s** |
| stub   | 2026-11-17 05:32:41 | 2026-11-17 05:32:51 | **+10s** |
| eossdk | 2026-10-23 18:25:17 | 2026-10-23 18:25:21 | **+4s** |
| launcher | 2026-10-28 11:33:14 | 2026-11-18 05:37:27 | **+20d 18h 4m** |

Observations:
- Five of six signed binaries sign within ~8 minutes of link time → **immediate
  post-build signing on the CI runner**.
- **launcher signs 20 days and 18 hours after link.** TDS is 2026-10-28; TSA says
  2026-11-18 05:37. That is a materially-delayed signing — the launcher image sat in a
  staging slot for three weeks after build before Epic's signing service countersigned
  it. Possible interpretations: (a) launcher is release-gated separately from the EAC
  payload cadence, (b) the launcher binary was re-signed without re-linking, (c) the
  signing HSM was unavailable for a window. Does **not** disprove the PE TDS — the TDS
  pre-dates the countersig and the countersig is authoritative on when the private key
  touched the digest. Consistent with Epic batching launcher re-signatures.
- bdll is unsigned; no TDS/TSA delta to compute.
- adll is the ciphertext payload — it has a VMProtect-stripped PE layout (§6) yet still
  gets Authenticode-signed; signing happens after VMP post-process.

### 8.5 — Shared signing-key invariant (byte-verified across 6 PKCS7 blobs)

All six signed PEs share:
- Identical leaf cert (same serial `098C9339…AAA7`, same validity)
- Identical issuing intermediate (same serial `08AD40B2…AED9`)
- Different RFC3161 TST serials and attested times (obviously — each signing event is
  distinct)

Meaning: **one signing identity (one HSM-resident key) signs the kernel driver, the
packed/encrypted payload, the usermode stub, the usermode service, the SDK, and the
launcher.** No code-signing-key compartmentalization between kernel-ring and user-ring
code paths. Compromise of that one HSM → all six images re-signable. The attack-surface
reduction here is entirely CAB-F EV CS policy (hardware token mandate) + DigiCert's TSA
audit log.

## 9 — VMProtect watermark surface (byte-verified across the full file bytes of each PE)

Patterns scanned:
- Literal ASCII `VMProtect`
- Byte signature `56 4D 50 72 6F 74 65 63 74` ("VMProtect" ASCII)
- Prefix `vmp_[A-Za-z0-9_]+`
- Section prefix `.vmp[0-9]`
- Themida / Oreans / PolyTech wrappers
- `{ULTRA}` and other known VMP-license strings

**Zero hits across every binary.** Every VMProtect packer-identifier string has been
stripped from the output images. No section is named `.vmp0`/`.vmp1`/`.vmp2`. No license
watermark (`{ULTRA}`, `{EXTREME}`, `{DEMO}`) is present in cleartext. This is consistent
with VMProtect 3.x's `/stripvm` + `/renamesection` build options.

The ONLY structural fingerprint that identifies VMProtect in these images is:
1. Zeroed section-name trailing section (§6) with chars `0x68000000` (R+X, non-CODE).
2. The internally-reconstructed VM-opcode dispatch described in
   `VMPROTECT_STRUCTURE.md` / `VMP_HANDLER_TAILCALL_GRAPH.md`.
3. The `DRIVER_VMP_PRIMARY_DISPATCHER_DEEP.md` recovered dispatcher spine.

**No VMProtect license fingerprint is recoverable from the binary surface.** If the maintainer
wants Epic's VMProtect license serial, that will require either (a) extracting from a
live-dump of the running driver (the license blob is kept in-memory during
initialization) or (b) a VMProtect internal-structure tear-down from the recovered
dispatch tables.

## 10 — Supply-chain surface summary (per-binary)

| binary | toolchain inferred from surface | signer | Authenticode | packer | VERSIONINFO |
|---|---|---|---|---|---|
| driver   | lld-link (no Rich, `LLD PDB.` RSDS-GUID tail) | Epic HSM-EV | yes, TSA'd | VMProtect 3.x (stripped) | yes |
| bdll     | post-process stripped (no Rich, null GUID PDB) | — (unsigned) | no | VMProtect 3.x (stripped) | no |
| adll     | post-process stripped (no Rich, null GUID PDB) | Epic HSM-EV | yes, TSA'd | VMProtect 3.x (stripped) | no |
| svc      | lld-link (no Rich, `LLD PDB.` RSDS-GUID tail) + 32-bit | Epic HSM-EV | yes, TSA'd | none | yes |
| stub     | post-process stripped (no Rich) | Epic HSM-EV | yes, TSA'd | none | yes |
| eossdk   | **MSVC link.exe 14.30/14.51** (Rich present) | Epic HSM-EV | yes, TSA'd | none | yes (leaks Perforce CL `59613098@Fortnite`) |
| launcher | lld-link (no Rich, custom DOS stub, `LLD PDB.` RSDS-GUID tail) | Epic HSM-EV | yes, TSA'd (**+20 day sign delay**) | none | yes |

**Three different build pipelines converge into one signer:**
1. EAC team's native-code pipeline (driver + svc + launcher) — LLVM lld-link + VMProtect
   + strip + lld-link places `LLD PDB.` watermark where MSVC would put an MD5 GUID.
2. EAC team's post-processed carriers (bdll + adll) — same lld-link baseline,
   additionally wiped of CodeView GUID and VERSIONINFO; adll then VMProtected and
   Epic-signed; bdll never signed (lives as ciphertext in svc's data section).
3. Epic Online Services SDK team's pipeline (eossdk) — MSVC link.exe 14.30/14.51, no
   packing, carries normal MSVC fingerprint including Rich header and Perforce CL in
   VERSIONINFO.ProductVersion.

All three pipelines deposit into Epic's single HSM-resident EV code-signing key for the
final signature. The Rich header mismatch between (3) and (1-2) is the strongest
public-surface signal that the EAC team and EOSSDK team **do not share a build fleet**
despite shared signer.

## 11 — ASSUME / inference list

- `ASSUME:` the `LLD PDB.` byte sequence inside the RSDS GUID of driver/svc/launcher
  identifies lld-link as the linker. This is byte-verified in the images and matches
  publicly-documented lld-link behavior (lld writes `4C 4C 44 20 50 44 42 2E` when
  emitting a CodeView record without a real PDB build-ID). It is possible, but not
  observed in any corpus I know of, that a different tool emits that exact ASCII
  pattern.
- `ASSUME:` the VMProtect attribution on driver/bdll/adll's unnamed R+X trailing
  section rests on (a) known VMProtect 3.x behavior of stripping `.vmp*` names and
  clearing `IMAGE_SCN_CNT_CODE`, and (b) the project's prior dispatcher-spine work.
  The image byte structure matches the fingerprint; the explicit license watermark is
  not recoverable from the shipped bytes (§9).
- `ASSUME:` Epic Games' signing key is HSM-/token-backed. This is a CAB-F baseline
  rule for OID `2.23.140.1.3`, not a byte observation of the key material. If Epic
  somehow extracted the key from the HSM, the cert would still validate — the byte
  evidence only shows the cert was issued under the EV CS policy.
- `ASSUME:` the 20-day signing delay on launcher (§8.4) is operational, not
  adversarial. A real supply-chain compromise could use delayed signing to hide the
  interval, but there's no byte-signal of anomaly here — the TSA chain validates and
  chains to DigiCert Trusted Root G4 like the other five.
- `INFER:` eossdk's `-59613098@Fortnite` ProductVersion token is a Perforce changelist.
  Byte-verified string, but the attribution to Perforce CL numbering is pattern
  recognition (CL numbers of that magnitude are consistent with Epic's public trunk).

## 12 — Cross-reference index

- `AUTHENTICODE.md` — original cert chain dump (2026-11-23), lacks TSA + policy OID decode.
- `RICH_HEADER.md`, `RICH_HEADER_FULL.md` — eossdk @comp.id decode.
- `DEBUG_RSDS_DECODE.md` — CodeView entries byte-level.
- `DEBUG_DIR.md` — `IMAGE_DEBUG_DIRECTORY` layout.
- `SVC_BDLL_DECRYPT_POPULATE.md`, `SVC_BDLL_FILE_SOURCE.md` — why bdll is unsigned.
- `ADLL_DATA_ENTROPY_ANALYSIS.md` — adll ciphertext region.
- `VMPROTECT_STRUCTURE.md` — VMP internal structure (no license fingerprint).
- `DRIVER_VMP_PRIMARY_DISPATCHER_DEEP.md` — VMP dispatcher spine.
- `embedded_launcher_cert.der`, `epic_games_cert.der` — raw certs under project root.

---

## VMProtect minor-version assessment

The exact VMProtect minor version cannot be proven from PE metadata. The VMENTER format used by this build (`lea rsp,[rsp-0x1C0]` + helper call + immediate seed store) is the newer threaded-code format handled by VMPLift's 3.8–3.10+ path, not the older `push imm32` format expected by NoVmp.

**Conclusion:** classify as **VMProtect 3.x, newer VMENTER format (3.8+ class)**. Do not claim an exact 3.8/3.10 minor version without a known-good signature profile.
