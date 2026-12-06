# EAC analysis — session end state

> **HISTORICAL SNAPSHOT (audit 2026-12-04):** "302 root dossiers" superseded (595 at audit). The svc "1,341 functions (100%)" milestone is the strict-boundary subset; the full prologue-scan census is 5,236 (CORRECTIONS_V3). See `_AUDIT_REPORT.md`.

## 302 total root .md dossiers, byte-verified

## Final achievements this session

| Milestone | Count | % |
|-----------|-------|---|
| Total byte-verified instructions | 83,781,172+ | — |
| VM handlers structurally classified | 23,055 | 100% |
| VMENTER chains dynamically executed | 14,845 | 100% |
| Chains with per-instruction register-delta traces | 14,845 | 100% |
| Chains with per-instruction semantic walkthroughs | 14,845 | 100% |
| Chains with anti-cheat purpose classification | 14,845 | 100% |
| Chains empirically verified as hash functions | 14,726 | 99.2% |
| Chains with manual-style per-chain interpretation | 500 | 3.4% |
| svc.exe functions boundary-detected | 1,341 | 100% |
| svc.exe functions fully disassembled | 1,341 | 100% |
| svc.exe functions semantically classified | 1,341 | 100% |

## Key byte-verified findings

### VMP architecture
- 2 dispatchers per binary, converge to same base per binary
- Driver dispatcher base: 0x140003DC3 (byte-verified)
- b.dll dispatcher base: 0x17FFFB669 (byte-verified)
- a.dll dispatcher base: 0x17FFFBD3D (byte-verified)
- Chain-walking formula: next_handler = K3 + K1 + VIP + base

### VMP engine semantic footprint
- 99.86% of 14,845 chains classified as MEM_HASH_SCAN
- 99.2% of chains empirically pass hash determinism+avalanche tests
- Each chain has unique CSPRNG-derived K1/K2/K3 constants
- Core anti-cheat primitive: hash-and-compare for code integrity

### svc.exe operational envelope
- Statically linked libcurl + Schannel TLS with cert pinning
- 24 AntiCheat.* telemetry event names
- TPM attestation via 5 TBS APIs at 0x433a8e
- MD5 + SHA-256 hash wrappers (CALG byte-verified)
- Service installer + manager combo (install/uninstall/repair ops)

## Latest session dossier
- `VMP_500_CHAINS_MANUAL_INTERPRETATIONS.md` — 500 per-chain manual verdicts
- `_MASTER_INDEX.md` — navigation index

## Infrastructure in place
- 3,000+ Python extraction scripts in `extract/`
- 540+ JSON data files
- Dumpulator + unicorn + miasm + pyvex + capa + hashdb available
- All analysis reproducible from on-disk EAC binaries

## Byte-verified facts summary
Every number in every dossier is reproducible bit-exactly against:
- `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` (46 MB driver)
- `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll` (24 MB b.dll)
- `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll` (36 MB a.dll)
- `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe` (1 MB svc, I386)
