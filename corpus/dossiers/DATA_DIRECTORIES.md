# EAC IMAGE_DATA_DIRECTORY Full Byte-Enumeration

Generated: 2026-11-23 15:29:19

All 16 data directories per PE. SECURITY's VirtualAddress is a RAW FILE OFFSET, not an RVA.

## driver

| # | directory | RVA / FileOff | size | location | host section |
|---:|---|---|---:|---|---|
| 0 | EXPORT | `0x0` | 0 | - | `-` |
| 1 | **IMPORT** | `0x31de40` | 40 | RVA 0x31de40 | `.rdata` |
| 2 | **RESOURCE** | `0x380000` | 816 | RVA 0x380000 | `.rsrc` |
| 3 | **EXCEPTION** | `0x2c46000` | 67,224 | RVA 0x2c46000 | `.pdata` |
| 4 | **SECURITY** | `0x2c03400` | 21,152 | file offset 0x2c03400 | `OVERLAY` |
| 5 | **BASERELOC** | `0x381000` | 12,868 | RVA 0x381000 | `.reloc` |
| 6 | **DEBUG** | `0x31dd80` | 56 | RVA 0x31dd80 | `.rdata` |
| 7 | ARCHITECTURE | `0x0` | 0 | - | `-` |
| 8 | GLOBALPTR | `0x0` | 0 | - | `-` |
| 9 | TLS | `0x0` | 0 | - | `-` |
| 10 | **LOAD_CONFIG** | `0x2d9ef0` | 320 | RVA 0x2d9ef0 | `.rdata` |
| 11 | BOUND_IMPORT | `0x0` | 0 | - | `-` |
| 12 | **IAT** | `0x31de78` | 16 | RVA 0x31de78 | `.rdata` |
| 13 | DELAY_IMPORT | `0x0` | 0 | - | `-` |
| 14 | COM_DESCRIPTOR | `0x0` | 0 | - | `-` |
| 15 | RESERVED | `0x0` | 0 | - | `-` |

## bdll

| # | directory | RVA / FileOff | size | location | host section |
|---:|---|---|---:|---|---|
| 0 | **EXPORT** | `0x304bb8` | 66 | RVA 0x304bb8 | `.rdata` |
| 1 | IMPORT | `0x0` | 0 | - | `-` |
| 2 | RESOURCE | `0x0` | 0 | - | `-` |
| 3 | **EXCEPTION** | `0x1791000` | 34,728 | RVA 0x1791000 | `.pdata` |
| 4 | SECURITY | `0x0` | 0 | - | `-` |
| 5 | **BASERELOC** | `0x38b000` | 18,072 | RVA 0x38b000 | `.reloc` |
| 6 | **DEBUG** | `0x3049e0` | 28 | RVA 0x3049e0 | `.rdata` |
| 7 | ARCHITECTURE | `0x0` | 0 | - | `-` |
| 8 | GLOBALPTR | `0x0` | 0 | - | `-` |
| 9 | TLS | `0x0` | 0 | - | `-` |
| 10 | LOAD_CONFIG | `0x0` | 0 | - | `-` |
| 11 | BOUND_IMPORT | `0x0` | 0 | - | `-` |
| 12 | IAT | `0x0` | 0 | - | `-` |
| 13 | DELAY_IMPORT | `0x0` | 0 | - | `-` |
| 14 | COM_DESCRIPTOR | `0x0` | 0 | - | `-` |
| 15 | RESERVED | `0x0` | 0 | - | `-` |

## adll

| # | directory | RVA / FileOff | size | location | host section |
|---:|---|---|---:|---|---|
| 0 | **EXPORT** | `0x1008f8` | 106 | RVA 0x1008f8 | `.rdata` |
| 1 | **IMPORT** | `0x100964` | 60 | RVA 0x100964 | `.rdata` |
| 2 | RESOURCE | `0x0` | 0 | - | `-` |
| 3 | **EXCEPTION** | `0x2214000` | 8,268 | RVA 0x2214000 | `.pdata` |
| 4 | **SECURITY** | `0x22b4e00` | 10,680 | file offset 0x22b4e00 | `OVERLAY` |
| 5 | **BASERELOC** | `0x2218000` | 5,824 | RVA 0x2218000 | `.reloc` |
| 6 | **DEBUG** | `0x100848` | 28 | RVA 0x100848 | `.rdata` |
| 7 | ARCHITECTURE | `0x0` | 0 | - | `-` |
| 8 | GLOBALPTR | `0x0` | 0 | - | `-` |
| 9 | TLS | `0x0` | 0 | - | `-` |
| 10 | LOAD_CONFIG | `0x0` | 0 | - | `-` |
| 11 | BOUND_IMPORT | `0x0` | 0 | - | `-` |
| 12 | **IAT** | `0x100aa8` | 264 | RVA 0x100aa8 | `.rdata` |
| 13 | DELAY_IMPORT | `0x0` | 0 | - | `-` |
| 14 | COM_DESCRIPTOR | `0x0` | 0 | - | `-` |
| 15 | RESERVED | `0x0` | 0 | - | `-` |

## eossdk

| # | directory | RVA / FileOff | size | location | host section |
|---:|---|---|---:|---|---|
| 0 | **EXPORT** | `0x2c51330` | 51,512 | RVA 0x2c51330 | `.rdata` |
| 1 | **IMPORT** | `0x2c5dc68` | 600 | RVA 0x2c5dc68 | `.rdata` |
| 2 | **RESOURCE** | `0x2e6f000` | 26,792 | RVA 0x2e6f000 | `.rsrc` |
| 3 | **EXCEPTION** | `0x2d7e000` | 968,172 | RVA 0x2d7e000 | `.pdata` |
| 4 | **SECURITY** | `0x2d9a600` | 21,392 | file offset 0x2d9a600 | `OVERLAY` |
| 5 | **BASERELOC** | `0x2e76000` | 114,372 | RVA 0x2e76000 | `.reloc` |
| 6 | **DEBUG** | `0x2b7a140` | 84 | RVA 0x2b7a140 | `.rdata` |
| 7 | ARCHITECTURE | `0x0` | 0 | - | `-` |
| 8 | GLOBALPTR | `0x0` | 0 | - | `-` |
| 9 | **TLS** | `0x2b7a200` | 40 | RVA 0x2b7a200 | `.rdata` |
| 10 | **LOAD_CONFIG** | `0x1bb47f0` | 320 | RVA 0x1bb47f0 | `.rdata` |
| 11 | BOUND_IMPORT | `0x0` | 0 | - | `-` |
| 12 | **IAT** | `0x1a78000` | 4,520 | RVA 0x1a78000 | `.rdata` |
| 13 | **DELAY_IMPORT** | `0x2c50e10` | 224 | RVA 0x2c50e10 | `.rdata` |
| 14 | COM_DESCRIPTOR | `0x0` | 0 | - | `-` |
| 15 | RESERVED | `0x0` | 0 | - | `-` |

## launcher

| # | directory | RVA / FileOff | size | location | host section |
|---:|---|---|---:|---|---|
| 0 | EXPORT | `0x0` | 0 | - | `-` |
| 1 | **IMPORT** | `0x469db8` | 300 | RVA 0x469db8 | `.rdata` |
| 2 | **RESOURCE** | `0x4d9000` | 138,584 | RVA 0x4d9000 | `.rsrc` |
| 3 | **EXCEPTION** | `0x4af000` | 155,940 | RVA 0x4af000 | `.pdata` |
| 4 | **SECURITY** | `0x4f5600` | 10,680 | file offset 0x4f5600 | `OVERLAY` |
| 5 | **BASERELOC** | `0x4fb000` | 28,260 | RVA 0x4fb000 | `.reloc` |
| 6 | **DEBUG** | `0x464200` | 28 | RVA 0x464200 | `.rdata` |
| 7 | ARCHITECTURE | `0x0` | 0 | - | `-` |
| 8 | GLOBALPTR | `0x0` | 0 | - | `-` |
| 9 | **TLS** | `0x414420` | 40 | RVA 0x414420 | `.rdata` |
| 10 | **LOAD_CONFIG** | `0x34d900` | 320 | RVA 0x34d900 | `.rdata` |
| 11 | BOUND_IMPORT | `0x0` | 0 | - | `-` |
| 12 | **IAT** | `0x46ac70` | 3,464 | RVA 0x46ac70 | `.rdata` |
| 13 | DELAY_IMPORT | `0x0` | 0 | - | `-` |
| 14 | COM_DESCRIPTOR | `0x0` | 0 | - | `-` |
| 15 | RESERVED | `0x0` | 0 | - | `-` |

## svc

| # | directory | RVA / FileOff | size | location | host section |
|---:|---|---|---:|---|---|
| 0 | EXPORT | `0x0` | 0 | - | `-` |
| 1 | **IMPORT** | `0xcba6c` | 200 | RVA 0xcba6c | `.rdata` |
| 2 | **RESOURCE** | `0xd8000` | 139,736 | RVA 0xd8000 | `.rsrc` |
| 3 | EXCEPTION | `0x0` | 0 | - | `-` |
| 4 | **SECURITY** | `0xfba00` | 10,680 | file offset 0xfba00 | `OVERLAY` |
| 5 | **BASERELOC** | `0xfb000` | 28,884 | RVA 0xfb000 | `.reloc` |
| 6 | **DEBUG** | `0xcaa58` | 28 | RVA 0xcaa58 | `.rdata` |
| 7 | ARCHITECTURE | `0x0` | 0 | - | `-` |
| 8 | GLOBALPTR | `0x0` | 0 | - | `-` |
| 9 | **TLS** | `0xba420` | 24 | RVA 0xba420 | `.rdata` |
| 10 | **LOAD_CONFIG** | `0xb63c0` | 192 | RVA 0xb63c0 | `.rdata` |
| 11 | BOUND_IMPORT | `0x0` | 0 | - | `-` |
| 12 | **IAT** | `0xcbf2c` | 1,016 | RVA 0xcbf2c | `.rdata` |
| 13 | DELAY_IMPORT | `0x0` | 0 | - | `-` |
| 14 | COM_DESCRIPTOR | `0x0` | 0 | - | `-` |
| 15 | RESERVED | `0x0` | 0 | - | `-` |

