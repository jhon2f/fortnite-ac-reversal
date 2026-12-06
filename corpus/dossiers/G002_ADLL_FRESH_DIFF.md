# G002 — adll Fresh Runtime Diff Verdict

**Date:** 2026-12-05
**Current on-disk a.dll:** `EasyAntiCheat.packed (1).dll`
- SHA256: `28B0756D2BE21386AE826511DEAFEC906976CF7E10DB6E34856AD3B863ECD6E7`
- Size: 36,403,128 bytes.

## Inputs

- `tools/dumps/adll_loaded.dmp` (Nov 22)
- `tools/dumps/adll_loaded_v2.dmp` (Nov 22)
- Fresh direct runtime dump from `tools/direct_dump_adll.py` (Dec 5).

## Extraction

`dynamic_capture/G002_extract_adll_from_dump.py` carved both older dumps into full 0x22FD000-byte images:
- v1 image SHA256: `8C13B31B2E3D76B5924E4284E6BA91F4E231FFF7F4B8EE171397E257EB5CFA18`
- v2 image SHA256: `19943901003EC389CD832A030EBD5443AC5623ACAB3EE59BD0F8607CED070A6C`

## Section diff results

| Section | Fresh vs v1 | Fresh vs v2 | Verdict |
|---|---:|---:|---|
| `.text` | 0 / 951,498 | 0 / 951,498 | **Byte-identical** |
| `.rdata` | 8,551 / 99,864 | 8,551 / 99,864 | Runtime-decrypted/relocated fields |
| `.data` | 7,033 / 34,672,320 | 7,004 / 34,672,320 | Runtime state only |
| `.pdata` | 0 / 9,480 | 0 / 9,480 | **Byte-identical** |
| `_RDATA` | 0 / 500 | 0 / 500 | **Byte-identical** |
| `.reloc` | 0 / 5,824 | 0 / 5,824 | **Byte-identical** |
| unnamed VMP section | 0 / 929,792 | 0 / 929,792 | **Byte-identical** |

## Verdict

- **No code or VMP payload drift** between the Nov 22 loaded images and the current a.dll.
- Differences are confined to runtime-decrypted `.rdata` fields and mutable `.data` state.
- The current dossier's adll analysis is therefore valid for the current build.

## Bug fixed during verification

`tools/direct_dump_adll.py` originally wrote `.rdata` and `_RDATA` to the same case-insensitive output path. The output now includes the section index to prevent overwrite. Fresh files are at `tools/dumps/adll_00_*` through `adll_06_*`.

## Remaining

- CDN module is encrypted and has a different SHA256 from the on-disk a.dll. Direct CDN↔disk byte equivalence cannot be shown from the packed bytes; use the live-image comparison above as the functional equivalence check.
