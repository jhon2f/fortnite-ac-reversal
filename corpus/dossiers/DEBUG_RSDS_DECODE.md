# EAC IMAGE_DEBUG_DIRECTORY Full Byte-Decode

Generated: 2026-11-23 15:39:02

Every debug-directory entry decoded, including CodeView RSDS (GUID + age + PDB path).

## Entry counts

| binary | entries | types present |
|---|---:|---|
| driver | 2 | CODEVIEW, PDBCHECKSUM |
| bdll | 1 | CODEVIEW |
| adll | 1 | CODEVIEW |
| eossdk | 3 | CODEVIEW, POGO, VC_FEATURE |
| launcher | 1 | CODEVIEW |
| svc | 1 | CODEVIEW |

## PDB RSDS records

| binary | GUID | age | PDB path |
|---|---|---:|---|
| driver | `{A02F44DB-15F6-D062-4C4C-44205044422E}` | 1 | `Core.pdb` |
| bdll | `{00000000-0000-0000-0000-000000000000}` | 1 | `` |
| adll | `{00000000-0000-0000-0000-000000000000}` | 1 | `` |
| eossdk | `{1BF165FC-5640-4B4B-A9F5-CCD7C7FB5E51}` | 1 | `EOSSDK-Win64-Shipping.pdb` |
| launcher | `{3A5268D3-4058-9796-4C4C-44205044422E}` | 1 | `start_protected_game.pdb` |
| svc | `{709AA6EF-8010-1810-4C4C-44205044422E}` | 1 | `EasyAntiCheat_EOS_Setup.pdb` |

## driver

### Entry 0 - CODEVIEW (type 2)

- TimeDateStamp: `0x6afbe7dd`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 33
- AddressOfRawData: `0x31ddb8`
- PointerToRawData: `0x31c7b8`

**CodeView** (RSDS):
- guid: `{A02F44DB-15F6-D062-4C4C-44205044422E}`
- age: `1`
- pdb_path: `Core.pdb`

### Entry 1 - PDBCHECKSUM (type 20)

- TimeDateStamp: `0x6afbe7dd`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 4
- AddressOfRawData: `0x31dddc`
- PointerToRawData: `0x31c7dc`

**Raw bytes (first 64 hex):** `01000000`

## bdll

### Entry 0 - CODEVIEW (type 2)

- TimeDateStamp: `0x6afc57fa`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 108
- AddressOfRawData: `0x3049fc`
- PointerToRawData: `0x3039fc`

**CodeView** (RSDS):
- guid: `{00000000-0000-0000-0000-000000000000}`
- age: `1`
- pdb_path: ``

## adll

### Entry 0 - CODEVIEW (type 2)

- TimeDateStamp: `0x6afc593e`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 112
- AddressOfRawData: `0x100864`
- PointerToRawData: `0xff264`

**CodeView** (RSDS):
- guid: `{00000000-0000-0000-0000-000000000000}`
- age: `1`
- pdb_path: ``

## eossdk

### Entry 0 - CODEVIEW (type 2)

- TimeDateStamp: `0x6adba68d`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 50
- AddressOfRawData: `0x2b7a374`
- PointerToRawData: `0x2b78374`

**CodeView** (RSDS):
- guid: `{1BF165FC-5640-4B4B-A9F5-CCD7C7FB5E51}`
- age: `1`
- pdb_path: `EOSSDK-Win64-Shipping.pdb`

### Entry 1 - VC_FEATURE (type 12)

- TimeDateStamp: `0x6adba68d`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 20
- AddressOfRawData: `0x2b7a3a8`
- PointerToRawData: `0x2b783a8`

**Raw bytes (first 64 hex):** `df050000770300006c030000000000002a000000`

### Entry 2 - POGO (type 13)

- TimeDateStamp: `0x6adba68d`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 1196
- AddressOfRawData: `0x2b7a3bc`
- PointerToRawData: `0x2b783bc`

**Raw bytes (first 64 hex):** `4743544c0010000030b19b002e7465787400000030c19b0050f001002e746578742464690000000080b19d00d04309012e74657874246d6e0000000050f5a601`

## launcher

### Entry 0 - CODEVIEW (type 2)

- TimeDateStamp: `0x6ae1dd7a`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 49
- AddressOfRawData: `0x46421c`
- PointerToRawData: `0x46361c`

**CodeView** (RSDS):
- guid: `{3A5268D3-4058-9796-4C4C-44205044422E}`
- age: `1`
- pdb_path: `start_protected_game.pdb`

## svc

### Entry 0 - CODEVIEW (type 2)

- TimeDateStamp: `0x6aa16b40`
- MajorVersion.MinorVersion: 0.0
- SizeOfData: 52
- AddressOfRawData: `0xcaa74`
- PointerToRawData: `0xc9e74`

**CodeView** (RSDS):
- guid: `{709AA6EF-8010-1810-4C4C-44205044422E}`
- age: `1`
- pdb_path: `EasyAntiCheat_EOS_Setup.pdb`

