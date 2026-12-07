# EAC Signature DB — Full hvix64/hvax64 Scans

All 41 patterns are scanned across every executable section of each image.
Every previously listed hypervisor offset is rediscovered and mask-revalidated.
No matching public PDB is available, so first-hit PDATA ranges are reported
without symbol names. Static locations are not live-trigger evidence.

## `hvix64_exe`

SHA256: `88402CCE9D673D50F929396458B5B7B3FAF4270AA0180EF232237C906231C028`
- New rules with hits: **3** (19, 28, 29)
- Rules with no match: **32** (1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 18, 20, 21, 22, 23, 26, 27, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41)
- Status counts: `{'no_match': 32, 'section_mismatch': 3, 'located': 2, 'weak_generic': 4}`

| Rule | Hits | First RVA | Rule/actual section | PDATA range | Status |
|---:|---:|---:|---|---|---|
| 1 | 0 | — | `.text` / — | — | `no_match` |
| 2 | 0 | — | `.text` / — | — | `no_match` |
| 3 | 0 | — | `PAGE` / — | — | `no_match` |
| 4 | 1 | `0x281FD4` | `PAGE` / `.text` | `0x281FD4..0x2820CC` | `section_mismatch` |
| 5 | 0 | — | `PAGE` / — | — | `no_match` |
| 6 | 0 | — | `PAGE` / — | — | `no_match` |
| 7 | 0 | — | `.text` / — | — | `no_match` |
| 8 | 0 | — | `.text` / — | — | `no_match` |
| 9 | 0 | — | `.text` / — | — | `no_match` |
| 10 | 4 | `0x29E626` | `.text` / `.text` | `0x29E5DC..0x29E751` | `located` |
| 11 | 0 | — | `PAGE` / — | — | `no_match` |
| 12 | 0 | — | `PAGE` / — | — | `no_match` |
| 13 | 0 | — | `PAGE` / — | — | `no_match` |
| 14 | 0 | — | `PAGE` / — | — | `no_match` |
| 15 | 3 | `0x272D8C` | `.text` / `.text` | `0x272D8C..0x273174` | `located` |
| 16 | 0 | — | `.text` / — | — | `no_match` |
| 17 | 0 | — | `.text` / — | — | `no_match` |
| 18 | 0 | — | `.text` / — | — | `no_match` |
| 19 | 31 | `0x20BB50` | `.text` / `.text` | `0x20BB50..0x20C83F` | `weak_generic` |
| 20 | 0 | — | `.text` / — | — | `no_match` |
| 21 | 0 | — | `.text` / — | — | `no_match` |
| 22 | 0 | — | `.text` / — | — | `no_match` |
| 23 | 0 | — | `PAGEKD` / — | — | `no_match` |
| 24 | 2 | `0x259628` | `PAGE` / `.text` | `0x259600..0x259849` | `section_mismatch` |
| 25 | 2 | `0x332C96` | `PAGE` / `.text` | `0x332C20..0x332D14` | `section_mismatch` |
| 26 | 0 | — | `PAGE` / — | — | `no_match` |
| 27 | 0 | — | `PAGE` / — | — | `no_match` |
| 28 | 20 | `0x222E7D` | `.text` / `.text` | `0x222B75..0x222EA9` | `weak_generic` |
| 29 | 18 | `0x21C5AD` | `.text` / `.text` | `0x21C57F..0x21C5FF` | `weak_generic` |
| 30 | 1 | `0x203394` | `.text` / `.text` | `0x203390..0x203425` | `weak_generic` |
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

## `hvax64_exe`

SHA256: `4B8F63EC4AECE54DA18B8BB52B727A7265D38557DA9A9C3FE9F4A022BC7F78B0`
- New rules with hits: **3** (19, 28, 29)
- Rules with no match: **31** (1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 20, 21, 22, 23, 26, 27, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41)
- Status counts: `{'no_match': 31, 'section_mismatch': 3, 'located': 3, 'weak_generic': 4}`

| Rule | Hits | First RVA | Rule/actual section | PDATA range | Status |
|---:|---:|---:|---|---|---|
| 1 | 0 | — | `.text` / — | — | `no_match` |
| 2 | 0 | — | `.text` / — | — | `no_match` |
| 3 | 0 | — | `PAGE` / — | — | `no_match` |
| 4 | 1 | `0x2C164C` | `PAGE` / `.text` | `0x2C164C..0x2C1744` | `section_mismatch` |
| 5 | 0 | — | `PAGE` / — | — | `no_match` |
| 6 | 0 | — | `PAGE` / — | — | `no_match` |
| 7 | 0 | — | `.text` / — | — | `no_match` |
| 8 | 0 | — | `.text` / — | — | `no_match` |
| 9 | 0 | — | `.text` / — | — | `no_match` |
| 10 | 3 | `0x256FBE` | `.text` / `.text` | `0x256F74..0x2570E5` | `located` |
| 11 | 0 | — | `PAGE` / — | — | `no_match` |
| 12 | 0 | — | `PAGE` / — | — | `no_match` |
| 13 | 0 | — | `PAGE` / — | — | `no_match` |
| 14 | 0 | — | `PAGE` / — | — | `no_match` |
| 15 | 2 | `0x2B97DC` | `.text` / `.text` | `0x2B97DC..0x2B9BC4` | `located` |
| 16 | 0 | — | `.text` / — | — | `no_match` |
| 17 | 0 | — | `.text` / — | — | `no_match` |
| 18 | 1 | `0x254E0C` | `.text` / `.text` | `0x254E0C..0x25511F` | `located` |
| 19 | 31 | `0x201EF8` | `.text` / `.text` | `0x201EF8..0x20269E` | `weak_generic` |
| 20 | 0 | — | `.text` / — | — | `no_match` |
| 21 | 0 | — | `.text` / — | — | `no_match` |
| 22 | 0 | — | `.text` / — | — | `no_match` |
| 23 | 0 | — | `PAGEKD` / — | — | `no_match` |
| 24 | 3 | `0x2A3A08` | `PAGE` / `.text` | `0x2A39E0..0x2A3C29` | `section_mismatch` |
| 25 | 2 | `0x2896ED` | `PAGE` / `.text` | `0x289684..0x289791` | `section_mismatch` |
| 26 | 0 | — | `PAGE` / — | — | `no_match` |
| 27 | 0 | — | `PAGE` / — | — | `no_match` |
| 28 | 18 | `0x20B480` | `.text` / `.text` | `0x20B310..0x20B751` | `weak_generic` |
| 29 | 13 | `0x246C12` | `.text` / `.text` | `0x246B80..0x246E12` | `weak_generic` |
| 30 | 1 | `0x2148C4` | `.text` / `.text` | `0x2148C0..0x214955` | `weak_generic` |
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

Reproduce: `python extract/scan_hypervisor_rules.py`.
Machine output: `extract/signature_hypervisor_full_scan.json`.
