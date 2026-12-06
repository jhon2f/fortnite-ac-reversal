# EAC DLL Characteristics / Security-Posture Matrix

Generated: 2026-11-23 15:19:48

Byte-decoded from IMAGE_FILE_HEADER.Characteristics and IMAGE_OPTIONAL_HEADER.DllCharacteristics.

## DllCharacteristics raw values

| binary | DllCharacteristics (hex) | FileCharacteristics (hex) |
|---|---|---|
| driver | `0x01e0` | `0x0022` |
| bdll | `0x0160` | `0x2022` |
| adll | `0x0160` | `0x2022` |
| eossdk | `0x0160` | `0x2022` |
| launcher | `0xc160` | `0x0022` |
| svc | `0xc140` | `0x0102` |

## DllCharacteristics flag matrix

| flag | driver | bdll | adll | eossdk | launcher | svc |
|---|---|---|---|---|---|---|
| HIGH_ENTROPY_VA | YES | YES | YES | YES | YES | - |
| DYNAMIC_BASE (ASLR) | YES | YES | YES | YES | YES | YES |
| FORCE_INTEGRITY | YES | - | - | - | - | - |
| NX_COMPAT (DEP) | YES | YES | YES | YES | YES | YES |
| NO_ISOLATION | - | - | - | - | - | - |
| NO_SEH | - | - | - | - | - | - |
| NO_BIND | - | - | - | - | - | - |
| APPCONTAINER | - | - | - | - | - | - |
| WDM_DRIVER | - | - | - | - | - | - |
| GUARD_CF (Control Flow Guard) | - | - | - | - | YES | YES |
| TERMINAL_SERVER_AWARE | - | - | - | - | YES | YES |

## FileCharacteristics flag matrix

| flag | driver | bdll | adll | eossdk | launcher | svc |
|---|---|---|---|---|---|---|
| RELOCS_STRIPPED | - | - | - | - | - | - |
| EXECUTABLE_IMAGE | YES | YES | YES | YES | YES | YES |
| LINE_NUMS_STRIPPED | - | - | - | - | - | - |
| LOCAL_SYMS_STRIPPED | - | - | - | - | - | - |
| AGGRESSIVE_WS_TRIM | - | - | - | - | - | - |
| LARGE_ADDRESS_AWARE | YES | YES | YES | YES | YES | - |
| BYTES_REVERSED_LO | - | - | - | - | - | - |
| 32BIT_MACHINE | - | - | - | - | - | YES |
| DEBUG_STRIPPED | - | - | - | - | - | - |
| REMOVABLE_RUN_FROM_SWAP | - | - | - | - | - | - |
| NET_RUN_FROM_SWAP | - | - | - | - | - | - |
| SYSTEM | - | - | - | - | - | - |
| DLL | - | YES | YES | YES | - | - |
| UP_SYSTEM_ONLY | - | - | - | - | - | - |
| BYTES_REVERSED_HI | - | - | - | - | - | - |

## Image sizing and linker metadata

| binary | ImageBase | SizeOfImage | StackRes | StackCom | HeapRes | HeapCom | Linker | Subsys | OSVer |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| driver | `0x140000000` | 46,493,696 | 1,048,576 | 4,096 | 1,048,576 | 4,096 | 14.0 | 1 | 10.0 |
| bdll | `0x180000000` | 24,748,032 | 1,048,576 | 4,096 | 1,048,576 | 4,096 | 14.0 | 2 | 6.0 |
| adll | `0x180000000` | 36,687,872 | 1,048,576 | 4,096 | 1,048,576 | 4,096 | 14.0 | 2 | 6.0 |
| eossdk | `0x180000000` | 48,832,512 | 12,000,000 | 4,096 | 1,048,576 | 4,096 | 14.51 | 3 | 6.0 |
| launcher | `0x140000000` | 5,251,072 | 1,048,576 | 4,096 | 1,048,576 | 4,096 | 14.0 | 2 | 10.0 |
| svc | `0x400000` | 1,060,864 | 1,048,576 | 4,096 | 1,048,576 | 4,096 | 14.0 | 3 | 6.0 |

