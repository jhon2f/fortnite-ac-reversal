# EAC Build Provenance (META10)

**Date:** 2026-12-05
**Source:** local PE metadata + Authenticode verification.

## Driver — `EasyAntiCheat_EOS.sys`

- SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`
- Machine: `0x8664` (AMD64)
- Linker version: `14.0`
- Entry point RVA: `0x27C438` (CRT stub; real DriverEntry `0x14046E812`)
- Debug record: `Core.pdb`
- Rich header: absent (consistent with LLD-linked images).
- Authenticode signature timestamp: **2026-11-17 00:44:02 UTC**.

### Signing chain

```
DigiCert Assured ID Root CA
  └── DigiCert Trusted Root G4
        └── DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1
              └── Epic Games Inc.
```

- Epic certificate expiry: **2029-02-01**.
- Timestamp chain: DigiCert SHA256 RSA4096 Timestamp Responder 2026 1.

### Verification note

`signtool verify /kp` reports:
```
SignTool Error: Signing Cert does not chain to a Microsoft Root Cert.
```
This means the Epic/DigiCert chain is not a Microsoft WHQL/attestation chain. Windows accepts it for this driver because the loader/Secure Boot policy and EAC's own `base.cer`/`base.bin` validation establish trust; it is not Microsoft WHQL-signed.

## Service — `EasyAntiCheat_EOS.exe`

- SHA256: `0BBE6D48F45FC155F1C1D029DF8DE67F221B7329010164EDA2DD06D7978340B9`
- Machine: `0x014C` (32-bit x86)
- Linker version: `14.0`
- Entry point RVA: `0x83840`
- Debug record: `EasyAntiCheat_EOS_Setup.pdb`
- Rich header: absent.

## Supply-chain observations

- Both binaries use LLD-style metadata (no Rich header) and VMProtect 3.x.
- PDB names are generic (`Core.pdb`, `EasyAntiCheat_EOS_Setup.pdb`); no build-server path leaks.
- No HSM identifier or VMProtect license fingerprint is exposed in the PE metadata.
- Authenticode timestamp gives a reliable build-provenance anchor: **2026-11-17**.

## Files

- `extract/build_provenance.txt` — PE metadata dump.
- `extract/build_signatures.json` — PowerShell Authenticode status.
- `binaries/DRIFT_MANIFEST.json` — pinned hashes for driver/service/config/certs.
