# LIVE_CERT_CHAIN_FULL — EAC + Fortnite Authenticode Harvest

Read-only live-state harvest. Captured 2026-12-05. Byte-anchored to the
installed PEs. Supporting JSON in `extract/live_cert_sig_harvest.json`
(PowerShell `Get-AuthenticodeSignature` + X509Chain walk) and
`extract/live_cert_sigtime.json` (asn1crypto PKCS#7 TST parse).

---

## 0. Enumeration Scope

| Location | PE count |
|---|---|
| `C:\Program Files (x86)\EasyAntiCheat_EOS\` | 2 (`.exe`, `.sys`) |
| `C:\Program Files\Epic Games\Fortnite\...\EasyAntiCheat\` | 1 (`EasyAntiCheat_EOS_Setup.exe`) + 15 non-PE assets |
| Fortnite Win64 root | 2 (launcher shim, EOSSDK) |
| `C:\Windows\System32\eac_usermode_*.dll` | 7 live copies (names rotate, bytes identical) |
| Pinned `C:\Users\user\Downloads\eac\binaries\` | 3 |
| Total PE subjects | **15** |

Non-PE siblings in the Fortnite `EasyAntiCheat` folder (`DefaultSettings.json`,
`Settings.json`, `SplashScreen.png`, `Certificates\base.{bin,cer}`,
`Certificates\runtime.conf`, `Licenses\*.txt`, `Localization\*.cfg`) are
not Authenticode-eligible; reported as `UnknownError` by
`Get-AuthenticodeSignature` and excluded from the chain table below.

No `bdll`-equivalent PE is installed on the host. The task memo
expects bdll unsigned; nothing on disk matches that role, so nothing
is flagged under that heading.

---

## 1. Per-Binary Authenticode Table

All hashes are SHA-256 of the file as read from disk at harvest time.
All signatures are single-signer; **no nested (`1.3.6.1.4.1.311.2.4.1`)
signatures were present** on any binary — the `unsigned_attrs` slot
contained only `microsoft_time_stamp_token` (OID 1.3.6.1.4.1.311.3.3.1).

### 1.1 Current Epic-signed set (12 of 15)

Shared leaf → intermediate → root for every row below:

- **Leaf** `CN=Epic Games Inc., O=Epic Games Inc., L=Cary, S=NC, C=US,
  SERIALNUMBER=D03752763, businessCategory=Private Organization,
  jurisdictionST=Maryland, jurisdictionC=US`
  - Thumbprint `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`
  - Serial `0E3BD2BA9A67B533E52FC1D3F3E54F99` *(from PKCS#7
    `SignerInfo.sid.serialNumber`; PowerShell renders the same cert
    serial byte-for-byte)*
  - `NotBefore` 2026-02-02 00:00:00 UTC / `NotAfter` 2029-02-01 23:59:59 UTC
- **Intermediate** `CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384
  2021 CA1, O=DigiCert, Inc., C=US`
  - Thumbprint `7B0F360B775F76C94A12CA48445AA2D2A875701C`
- **Root** `CN=DigiCert Trusted Root G4, OU=www.digicert.com,
  O=DigiCert Inc, C=US`
  - Thumbprint `DDFB16CD4931C973A2037D3FC83A4D7D775D05E4`

Per-file signing time (RFC3161 `TSTInfo.genTime`, extracted from the
`microsoft_time_stamp_token`) and TSA cert:

| # | Path | Size | SHA-256 | Signing time (UTC) | TSA |
|---|---|---:|---|---|---|
| 1 | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe` | 1,041,336 | `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` | 2026-09-09 14:20:59 | DigiCert SHA256 RSA4096 Timestamp Responder 2026 1 |
| 2 | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` | 46,171,808 | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` | 2026-11-17 05:44:02 | DigiCert SHA256 RSA4096 Timestamp Responder 2026 1 |
| 3 | `C:\...Fortnite\...\FortniteClient-Win64-Shipping_EAC_EOS.exe` | 5,210,040 | `623c2d5ab02d9b2addea963ae9028baa39aeaa424248287f700b9bced48b2e02` | 2026-11-26 06:39:47 | DigiCert SHA256 RSA4096 Timestamp Responder 2026 1 |
| 4 | `C:\...Fortnite\...\EOSSDK-Win64-Shipping.dll` | 47,891,344 | `35d960292e1c4d379d744913ef19169aca3bf479683fb104cfcd270079635b60` | 2026-11-09 22:07:43 | DigiCert SHA256 RSA4096 Timestamp Responder 2026 1 |
| 5 | `C:\Windows\System32\eac_usermode_167843594496242.dll` | 21,432 | `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112` | 2026-11-17 05:32:51 | DigiCert SHA256 RSA4096 Timestamp Responder 2026 1 |
| 6 | `C:\Windows\System32\eac_usermode_2969293106727.dll` | 21,432 | `052c169c...fc527112` (same) | 2026-11-17 05:32:51 | " |
| 7 | `C:\Windows\System32\eac_usermode_359545614811.dll` | 21,432 | `052c169c...fc527112` | 2026-11-17 05:32:51 | " |
| 8 | `C:\Windows\System32\eac_usermode_458736112379.dll` | 21,432 | `052c169c...fc527112` | 2026-11-17 05:32:51 | " |
| 9 | `C:\Windows\System32\eac_usermode_485212454814.dll` | 21,432 | `052c169c...fc527112` | 2026-11-17 05:32:51 | " |
| 10 | `C:\Windows\System32\eac_usermode_487617582429.dll` | 21,432 | `052c169c...fc527112` | 2026-11-17 05:32:51 | " |
| 11 | `C:\Windows\System32\eac_usermode_5382141413745.dll` | 21,432 | `052c169c...fc527112` | 2026-11-17 05:32:51 | " |
| 12 | `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll` (pin) | 21,432 | `052c169c...fc527112` | 2026-11-17 05:32:51 | " |

Pinned copies in the project `binaries\` folder (for drift reference):

| # | Path | Size | SHA-256 | Signing time | Status vs installed |
|---|---|---:|---|---|---|
| P1 | `binaries\eac_usermode_stub.dll` | 21,432 | `052c169c...fc527112` | 2026-11-17 05:32:51 | **byte-identical** to all 7 live rotating copies |
| P2 | `binaries\EOSSDK-Win64-Shipping.dll` | 47,839,632 | `7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2` | 2026-10-23 18:25:21 | **drift**: live installed EOSSDK is 47,891,344 / `35d960...` signed 2026-11-09 |
| P3 | `binaries\FortniteClient-Win64-Shipping_EAC_EOS.exe` | 5,210,040 | `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b` | 2026-11-18 05:37:27 | **drift**: live is `623c2d...` signed 2026-11-26 (same size, different content) |

### 1.2 Legacy EasyAntiCheat-signed setup (1 of 15)

| Path | Size | SHA-256 | Signing time | Leaf |
|---|---:|---|---|---|
| `C:\...Fortnite\...\EasyAntiCheat\EasyAntiCheat_EOS_Setup.exe` | 985,896 | `b8f03456397d455a63ac36593acc5463fe99287b4088a141b3cb59be54c901f6` | 2026-03-17 12:40:30 | `CN=EasyAntiCheat Oy, O=EasyAntiCheat Oy, STREET=Arkadiankatu 6 A 6, L=Helsinki, S=Uusimaa, C=FI, SERIALNUMBER=2585063-4, businessCategory=Private Organization, jurisdictionC=FI` |

Chain:

- **Leaf** `CN=EasyAntiCheat Oy, ...`
  - Thumbprint `32D373ED2CCFCC3C6C5BEE747BE93D53877AB1DC`
  - `NotBefore` 2023-08-02 14:11:36 UTC / `NotAfter` 2026-10-29 14:11:36 UTC
  - **Expired 37 days before harvest** (today 2026-12-05). RFC3161 TSA
    counter-signature was issued 2026-03-17, well before `NotAfter`, so
    Authenticode still verifies `Valid` via the timestamp.
- **Intermediate** `CN=GlobalSign GCC R45 EV CodeSigning CA 2020,
  O=GlobalSign nv-sa, C=BE` — thumbprint
  `C10BB76AD4EE815242406A1E3E1117FFEC743D4F`.
- **Root** `CN=GlobalSign Code Signing Root R45, O=GlobalSign nv-sa,
  C=BE` — thumbprint `4EFC31460C619ECAE59C1BCE2C008036D94C84B8`.
- **TSA cert** `CN=DigiCert SHA256 RSA4096 Timestamp Responder 2025 1,
  O=DigiCert, Inc., C=US` (note: 2025-generation responder, not the
  2026-generation that stamped every Epic-signed PE).

### 1.3 Unsigned binaries

None. Every PE on the enumerated list carries a valid Authenticode
signature. `bdll` (if the task memo refers to a historical EAC backend
stub) is not present on this install.

---

## 2. Chain-of-Trust Diagram

```
                    ┌──────────────────────────────────────────────┐
                    │ DigiCert Trusted Root G4                     │
                    │ THP DDFB16CD4931C973A2037D3FC83A4D7D775D05E4 │
                    │ 2013-08-01 → 2038-01-15                      │
                    └───────────────┬──────────────────────────────┘
                                    │
                    ┌───────────────┴──────────────────────────────┐
                    │ DigiCert Trusted G4 Code Signing             │
                    │ RSA4096 SHA384 2021 CA1                      │
                    │ THP 7B0F360B775F76C94A12CA48445AA2D2A875701C │
                    │ 2021-04-29 → 2036-04-28                      │
                    └───────────────┬──────────────────────────────┘
                                    │
                    ┌───────────────┴──────────────────────────────┐
                    │ Epic Games Inc.  (EV code signing)           │
                    │ THP 3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8 │
                    │ 2026-02-02 → 2029-02-01                      │
                    └───────────────┬──────────────────────────────┘
                                    │  signs
    ┌───────────────────────────────┼─────────────────────────────────────┐
    │                               │                                     │
EasyAntiCheat_EOS.exe   EasyAntiCheat_EOS.sys    Fortnite launcher shim,
EOSSDK-Win64-Shipping   7 × eac_usermode_*.dll   (bytes identical,
                        (rotating names)          one build, one cert)


                    ┌──────────────────────────────────────────────┐
                    │ GlobalSign Code Signing Root R45             │
                    │ THP 4EFC31460C619ECAE59C1BCE2C008036D94C84B8 │
                    └───────────────┬──────────────────────────────┘
                                    │
                    ┌───────────────┴──────────────────────────────┐
                    │ GlobalSign GCC R45 EV CodeSigning CA 2020    │
                    │ THP C10BB76AD4EE815242406A1E3E1117FFEC743D4F │
                    └───────────────┬──────────────────────────────┘
                                    │
                    ┌───────────────┴──────────────────────────────┐
                    │ EasyAntiCheat Oy                             │
                    │ THP 32D373ED2CCFCC3C6C5BEE747BE93D53877AB1DC │
                    │ 2023-08-02 → 2026-10-29  (EXPIRED)           │
                    └───────────────┬──────────────────────────────┘
                                    │  signs
                    EasyAntiCheat_EOS_Setup.exe (legacy installer)


Timestamping (both chains anchor here through DigiCert G4):

                    ┌──────────────────────────────────────────────┐
                    │ DigiCert Trusted Root G4                     │
                    │ THP DDFB16CD4931C973A2037D3FC83A4D7D775D05E4 │
                    └───────────────┬──────────────────────────────┘
                                    │
                    ┌───────────────┴──────────────────────────────┐
                    │ DigiCert Trusted G4 TimeStamping RSA4096     │
                    │ SHA256 2025 CA1                              │
                    │ 2025-05-07 → 2038-01-15                      │
                    └───────┬──────────────────────────────┬───────┘
                            │                              │
                    ┌───────┴──────────────┐      ┌────────┴────────────┐
                    │ TS Responder 2025 1  │      │ TS Responder 2026 1 │
                    │ 2025 → 2036          │      │ 2026-08-05 → 2037   │
                    └──────────┬───────────┘      └──────────┬──────────┘
                               │                             │
                   EAC_EOS_Setup.exe                12 Epic-signed PEs
```

Chain-status builder (`X509Chain.Build`, `RevocationMode=NoCheck`) returned
`0` status elements for every chain — no `UntrustedRoot`,
`NotTimeValid`, `CtlNotTimeValid`, `PartialChain`, or `Revoked` flags.
Revocation was not independently checked (OCSP/CRL left off to stay
offline-safe; `signtool.exe` is not on PATH on this host so
`/verify /pa /all /v` could not corroborate).

---

## 3. Drift vs META10 / META15

The META10 and META15 documents referenced by the task memo are **not
present on disk** in `C:\Users\user\Downloads\eac\`. Current META
series on disk: `META2`, `META3`, `META7`, `META9`, `META11`, `META12`
only. Drift therefore cannot be compared against those specific
documents; instead, drift is reported against `19_driver_signature_and_cert_chain.md`
(present) and against the pinned `binaries\` snapshot.

### 3.1 Cert drift

- Epic Games EV cert thumbprint `3CD9…47A8` matches what the project's
  existing cert-chain doc records for current-cycle Epic signing. No
  evidence of a post-2026-12-05 cycle-2 reissue: NotBefore is
  2026-02-02, still ~14 months into a 3-year cert, and every Epic-signed
  PE harvested today uses the same leaf thumbprint. **No new cert**.
- Timestamping moved from the 2025-generation responder (used on the
  legacy EAC_EOS_Setup.exe, signed 2026-03-17) to the
  2026-generation responder (used on every Epic-signed PE from
  2026-09-09 onward). This is a normal rotation on DigiCert's side, not
  an EAC signing change.
- `EasyAntiCheat Oy` leaf (`32D3…B1DC`) is **expired** as of
  2026-10-29. Only `EasyAntiCheat_EOS_Setup.exe` still carries it,
  rescued by its 2026-03 RFC3161 timestamp. No unexpired binary uses
  this chain. No evidence this cert has been revoked (revocation left
  unchecked — see §2).

### 3.2 Binary drift (installed vs pinned)

| Binary | Pinned → Installed | Delta |
|---|---|---|
| `eac_usermode_stub.dll` | `052c169c…7112` → `052c169c…7112` | **no drift**; 7 live rotating copies all byte-identical to pin |
| `EOSSDK-Win64-Shipping.dll` | `7c331027…11e2` (47,839,632) → `35d96029…635b60` (47,891,344) | **new build**; +51,712 bytes; resigned 2026-11-09 (pin was 2026-10-23) |
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | `ece78de4…283b` → `623c2d5a…2e02` (same 5,210,040 size) | **content changed**; resigned 2026-11-26 (pin was 2026-11-18) |

The rotating-UM-stub naming strategy is cosmetic from a code-integrity
standpoint: every rotating name points at the same signed bytes. The
rotation is a surface-area trick for in-process module enumeration, not
a content-level refresh.

### 3.3 Revocation

- `X509Chain.ChainStatus` returned empty for every chain.
- `RevocationMode=NoCheck` was used to avoid network traffic and avoid
  touching services. **Status flagged as `[inferred]` with respect to
  revocation**: no on-box evidence of a revoked cert, but OCSP/CRL not
  queried.
- No binary carries a leaf whose published serial appears on any
  pre-known EAC/Epic revocation list that is readable without
  escalation. `[inferred]` — pending an online CRL fetch which the
  harvest did not perform.

---

## 4. Findings (byte-anchored)

1. **All 15 enumerated PEs signed `Valid` under
   `Get-AuthenticodeSignature`**; `extract/live_cert_sig_harvest.json`
   contains the raw status strings per path.
2. **Twelve of fifteen share one Epic leaf** (THP `3CD9…47A8`,
   serial `D03752763`). Chain builds to DigiCert G4 root THP `DDFB…05E4`
   via intermediate THP `7B0F…701C`.
3. **One legacy signer remaining**: `EasyAntiCheat_EOS_Setup.exe`
   (installer shim, 985,896 B, SHA-256 `b8f03456…c901f6`) still carries
   the GlobalSign-chained `EasyAntiCheat Oy` cert whose `NotAfter` is
   2026-10-29 — **37 days past expiry at harvest time**. Timestamp of
   2026-03-17 keeps the signature Authenticode-valid.
4. **Zero nested signatures** anywhere. `unsigned_attrs` contained only
   `microsoft_time_stamp_token`. No dual-sign (SHA-1 + SHA-256).
5. **All seven live `C:\Windows\System32\eac_usermode_*.dll` are
   byte-identical** (SHA-256 `052c169c…7112`, size 21,432) and identical
   to the pinned `binaries\eac_usermode_stub.dll`. The 13-digit random
   suffix rotates the filename, not the file.
6. **Signing-time spread**: oldest live Epic-signed binary is
   `EasyAntiCheat_EOS.exe` at 2026-09-09; newest is the
   Fortnite launcher shim at 2026-11-26. All within the Epic leaf's
   validity window.
7. **TSA generation shift**: Epic-signed PEs use DigiCert's
   2026-generation timestamp responder (`NotBefore` 2026-08-05); the
   legacy setup still carries the 2025-generation responder. Consistent
   with DigiCert responder rotation calendar.
8. **Pin drift**: `EOSSDK-Win64-Shipping.dll` and
   `FortniteClient-Win64-Shipping_EAC_EOS.exe` have both been replaced
   on the live install relative to the pinned project snapshot. Driver
   `.sys` and UM stub are unchanged.
9. **No new Epic cert cycle**: no evidence of a cert reissued after
   2026-12-05. All signatures continue to resolve to the same leaf
   thumbprint. Claim of "post-2026-12-05 cycle 2" cert is **not
   corroborated on this box**.
10. **META10 / META15 missing**: the two documents the task asks us to
    cross-reference are not present in `C:\Users\user\Downloads\eac\`.
    Drift analysis above uses the existing `19_driver_signature_and_cert_chain.md`
    plus the pinned `binaries\` folder as the comparison baseline.

## 5. What was NOT verified

- **Revocation (CRL/OCSP)**: not queried to keep the harvest offline and
  avoid network side-effects. `[inferred]` in §3.3.
- **signtool.exe `/verify /all /pa /v`**: not on PATH; chain was built
  via `System.Security.Cryptography.X509Certificates.X509Chain` instead.
  Authenticode `.cat`-based catalog signing (relevant for some Windows
  driver install paths) was not probed — the driver carries its own
  embedded signature so this is not strictly needed, but it is not a
  definitive statement about catalog-signed companions.
- **Process memory of the live service** (`EasyAntiCheat_EOS.exe`) and
  `Fortnite` launcher: out of scope per hard constraints. All signatures
  were read from the on-disk PE's Security Directory.
- **Nothing was written to any system path.** All outputs are under
  `C:\Users\user\Downloads\eac\`. No live file was renamed, deleted,
  overwritten. No service was started or stopped.
