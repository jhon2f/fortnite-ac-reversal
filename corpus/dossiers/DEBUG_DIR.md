# EAC Every PE Debug Directory

Generated: 2026-12-06 13:18:29

For every EAC PE, extracted the Debug Directory records.  CodeView entries contain the PDB path and GUID the compiler embedded at link time — byte-verified from the PE itself.

| binary | has_debug_dir | entry count | PDB path (if any) |
|---|---|---:|---|
| driver | ✓ | 2 | `Core.pdb` |
| bdll | ✓ | 1 | `` |
| adll | ✓ | 1 | `` |
| eossdk | ✓ | 3 | `EOSSDK-Win64-Shipping.pdb` |
| launcher | ✓ | 1 | `start_protected_game.pdb` |
| svc | ✓ | 1 | `EasyAntiCheat_EOS_Setup.pdb` |

## driver

### Entry 1 — type 2 (CODEVIEW)

- Size: 33
- Timestamp: `0x6afbe7dd`
- First 32 bytes hex: `52534453db442fa0f61562d04c4c44205044422e01000000436f72652e706462`
- **PDB path**: `Core.pdb`
- GUID: `{a02f44db-15f6-d062-4c4c-44205044422e}`
- Age: 1

### Entry 2 — type 20 (EX_DLLCHARACTERISTICS)

- Size: 4
- Timestamp: `0x6afbe7dd`
- First 32 bytes hex: `01000000`

## bdll

### Entry 1 — type 2 (CODEVIEW)

- Size: 108
- Timestamp: `0x6afc57fa`
- First 32 bytes hex: `5253445300000000000000000000000000000000010000000000000000000000`

## adll

### Entry 1 — type 2 (CODEVIEW)

- Size: 112
- Timestamp: `0x6afc593e`
- First 32 bytes hex: `5253445300000000000000000000000000000000010000000000000000000000`

## eossdk

### Entry 1 — type 2 (CODEVIEW)

- Size: 50
- Timestamp: `0x6af2442b`
- First 32 bytes hex: `525344535142109becfaf0429d834b095bdccbbd01000000454f5353444b2d57`
- **PDB path**: `EOSSDK-Win64-Shipping.pdb`
- GUID: `{9b104251-faec-42f0-9d83-4b095bdccbbd}`
- Age: 1

### Entry 2 — type 12 (VC_FEATURE)

- Size: 20
- Timestamp: `0x6af2442b`
- First 32 bytes hex: `df050000770300006c030000000000002a000000`

### Entry 3 — type 13 (POGO)

- Size: 1,196
- Timestamp: `0x6af2442b`
- First 32 bytes hex: `4743544c0010000030c19b002e7465787400000030d19b0050f001002e746578`

## launcher

### Entry 1 — type 2 (CODEVIEW)

- Size: 49
- Timestamp: `0x6ae1dd7a`
- First 32 bytes hex: `52534453d368523a584096974c4c44205044422e0100000073746172745f7072`
- **PDB path**: `start_protected_game.pdb`
- GUID: `{3a5268d3-4058-9796-4c4c-44205044422e}`
- Age: 1

## svc

### Entry 1 — type 2 (CODEVIEW)

- Size: 52
- Timestamp: `0x6aa16b40`
- First 32 bytes hex: `52534453efa69a70108010184c4c44205044422e0100000045617379416e7469`
- **PDB path**: `EasyAntiCheat_EOS_Setup.pdb`
- GUID: `{709aa6ef-8010-1810-4c4c-44205044422e}`
- Age: 1

