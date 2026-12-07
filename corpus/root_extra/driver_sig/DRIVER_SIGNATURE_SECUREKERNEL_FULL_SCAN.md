# EAC Signature DB — Full SecureKernel Scan

Securekernel SHA256: `0C40E777DE60F7766AA4688D172BCA9952E476E2024FBD721CA0903638F01095`
Matched PDB: `C:\Users\user\Downloads\eac\symbols\securekernel.pdb\799E002BF9CA575389A5288B27EEF70A1\securekernel.pdb`
All 41 patterns are scanned across every executable section. Every
previously listed securekernel offset is rediscovered and mask-revalidated.
The first current hit per rule is function/PDB-validated; additional hits
are counted. Static location is not live-trigger or detection-purpose proof.

- Rules with hits but no previously listed offset: **1** (29)
- Rules with no current match: **36** (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41)
- Status counts: `{'no_match': 36, 'section_mismatch': 1, 'mapped': 3, 'weak_generic': 1}`

| Rule | Hits | First RVA | Rule/actual section | Symbol+offset | Status |
|---:|---:|---:|---|---|---|
| 1 | 0 | — | `.text` / — | — | `no_match` |
| 2 | 0 | — | `.text` / — | — | `no_match` |
| 3 | 0 | — | `PAGE` / — | — | `no_match` |
| 4 | 0 | — | `PAGE` / — | — | `no_match` |
| 5 | 0 | — | `PAGE` / — | — | `no_match` |
| 6 | 0 | — | `PAGE` / — | — | `no_match` |
| 7 | 0 | — | `.text` / — | — | `no_match` |
| 8 | 0 | — | `.text` / — | — | `no_match` |
| 9 | 0 | — | `.text` / — | — | `no_match` |
| 10 | 0 | — | `.text` / — | — | `no_match` |
| 11 | 0 | — | `PAGE` / — | — | `no_match` |
| 12 | 0 | — | `PAGE` / — | — | `no_match` |
| 13 | 0 | — | `PAGE` / — | — | `no_match` |
| 14 | 1 | `0x867FB` | `PAGE` / `.text` | `SkpgHotpatchPrepare+0x43` | `section_mismatch` |
| 15 | 6 | `0x161E4` | `.text` / `.text` | `SkmiPrepareImageDynamicRelocations+0x0` | `mapped` |
| 16 | 0 | — | `.text` / — | — | `no_match` |
| 17 | 0 | — | `.text` / — | — | `no_match` |
| 18 | 0 | — | `.text` / — | — | `no_match` |
| 19 | 6 | `0x1E528` | `.text` / `.text` | `SkmiRemovePrivatePage+0x0` | `mapped` |
| 20 | 0 | — | `.text` / — | — | `no_match` |
| 21 | 0 | — | `.text` / — | — | `no_match` |
| 22 | 0 | — | `.text` / — | — | `no_match` |
| 23 | 0 | — | `PAGEKD` / — | — | `no_match` |
| 24 | 0 | — | `PAGE` / — | — | `no_match` |
| 25 | 0 | — | `PAGE` / — | — | `no_match` |
| 26 | 0 | — | `PAGE` / — | — | `no_match` |
| 27 | 0 | — | `PAGE` / — | — | `no_match` |
| 28 | 1 | `0x807A6` | `.text` / `.text` | `SkmiPrepareNormalDummyPatchContext+0x11E` | `mapped` |
| 29 | 16 | `0x16AC0` | `.text` / `.text` | `SkmiLoadNormalDriver+0x180` | `weak_generic` |
| 30 | 0 | — | `.text` / — | — | `no_match` |
| 31 | 0 | — | `.text` / — | — | `no_match` |
| 32 | 0 | — | `.text` / — | — | `no_match` |
| 33 | 0 | — | `.text` / — | — | `no_match` |
| 34 | 0 | — | `.text` / — | — | `no_match` |
| 35 | 0 | — | `.text` / — | — | `no_match` |
| 36 | 0 | — | `PAGE` / — | — | `no_match` |
| 37 | 0 | — | `PAGE` / — | — | `no_match` |
| 38 | 0 | — | `PAGE` / — | — | `no_match` |
| 39 | 0 | — | `PAGE` / — | — | `no_match` |
| 40 | 0 | — | `.text` / — | — | `no_match` |
| 41 | 0 | — | `.text` / — | — | `no_match` |

Reproduce: `python extract/scan_securekernel_rules.py`.
Machine output: `extract/signature_securekernel_full_scan.json`.
