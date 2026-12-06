# EAC TPM / Platform Attestation Signature Scan

Byte-grep (ANSI + UTF-16LE) for TPM-related signatures across all 6 EAC PEs.

| string | driver | bdll | adll | eossdk | launcher | svc | meaning |
|---|---:|---:|---:|---:|---:|---:|---|
| `Spec ID Event03` | **1** | **1** | **1** | 0 | 0 | 0 | TCG EFI platform spec event-log v2 signature |
| `Spec ID Event00` | 0 | 0 | 0 | 0 | 0 | 0 | TCG v1 signature (legacy) |
| `TPM 2.0` | 0 | 0 | 0 | 0 | 0 | 0 | TPM 2.0 version string |
| `TPM 1.2` | 0 | 0 | 0 | 0 | 0 | 0 | TPM 1.2 version string |
| `Tbsi_` | 0 | 0 | 0 | 0 | 0 | **3** | Microsoft TBSI (TPM Base Services Interface) API prefix |
| `Tbs_` | 0 | 0 | 0 | 0 | 0 | 0 | Microsoft TBS API prefix |
| `TpmAttGetPlatformAttestation` | 0 | 0 | 0 | 0 | 0 | 0 | TPM platform attestation API (Tbsi) |
| `TpmAttiGetTpmProperty` | 0 | 0 | 0 | 0 | 0 | 0 | TPM property API |
| `NCRYPT` | 0 | 0 | 0 | **6** | **4** | **1** | NCrypt platform crypto |
| `Microsoft Platform Crypto Provider` | 0 | 0 | 0 | 0 | 0 | **1** | MS TPM key storage provider |
| `AttestationIdentityKey` | 0 | 0 | 0 | 0 | 0 | 0 | TPM AIK |
| `EndorsementKey` | 0 | 0 | 0 | 0 | 0 | 0 | TPM EK |
| `PlatformQuote` | 0 | 0 | 0 | 0 | 0 | **2** | TPM Quote operation |
| `Quote` | 0 | 0 | 0 | **1** | **1** | **7** | generic Quote operation |
| `EacQuoteKey` | 0 | 0 | 0 | 0 | 0 | **2** | EAC internal TPM quote key (from MinaMeow) |
| `PlatformQuoteKeys` | 0 | 0 | 0 | 0 | 0 | **2** | EAC internal (MinaMeow) |
| `TpmRetrieveEkCertificate` | 0 | 0 | 0 | 0 | 0 | **1** | EK certificate retrieval |
| `WinVerify` | 0 | 0 | 0 | **1** | **1** | **1** | WinVerifyTrust family |
| `Secure Boot` | 0 | 0 | **1** | 0 | 0 | 0 | secure boot string |
| `SecureBoot` | 0 | 0 | 0 | 0 | 0 | 0 | secure boot string (no space) |
| `BootDigest` | 0 | 0 | 0 | 0 | 0 | 0 | boot measurement digest |
| `PCRIndex` | 0 | 0 | 0 | 0 | 0 | 0 | TCG PCR index field name |
| `PCR Event` | 0 | 0 | 0 | 0 | 0 | 0 | PCR event ascii |
