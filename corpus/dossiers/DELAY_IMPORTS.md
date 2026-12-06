# EAC Delay-Load Import Directory Byte-Enumeration

Generated: 2026-11-23 15:21:27

Parsed from IMAGE_DIRECTORY_ENTRY_DELAY_IMPORT. Delay-load imports are DLLs resolved lazily at first-use.

| binary | delay-load DLLs | total delay-load functions |
|---|---:|---:|
| driver | 0 | 0 |
| bdll | 0 | 0 |
| adll | 0 | 0 |
| eossdk | 6 | 18 |
| launcher | 0 | 0 |
| svc | 0 | 0 |

## eossdk

### `DSOUND.dll` (5 imports)

| ordinal | name | IAT slot |
|---:|---|---|
| 6 | `ord_6` | 0x182c8b490 |
| 1 | `ord_1` | 0x182c8b498 |
| 3 | `ord_3` | 0x182c8b4a0 |
| 9 | `ord_9` | 0x182c8b4a8 |
| 8 | `ord_8` | 0x182c8b4b0 |

### `XAudio2_9Redist.dll` (1 imports)

| ordinal | name | IAT slot |
|---:|---|---|
| 1 | `ord_1` | 0x182c8b508 |

### `MFPlat.DLL` (8 imports)

| ordinal | name | IAT slot |
|---:|---|---|
| - | `MFStartup` | 0x182c8b4c0 |
| - | `MFCreateMemoryBuffer` | 0x182c8b4c8 |
| - | `MFShutdown` | 0x182c8b4d0 |
| - | `MFTEnumEx` | 0x182c8b4d8 |
| - | `MFCreateMediaType` | 0x182c8b4e0 |
| - | `MFCreateDXGIDeviceManager` | 0x182c8b4e8 |
| - | `MFCreateSample` | 0x182c8b4f0 |
| - | `MFCreateDXGISurfaceBuffer` | 0x182c8b4f8 |

### `dxgi.dll` (2 imports)

| ordinal | name | IAT slot |
|---:|---|---|
| - | `CreateDXGIFactory` | 0x182c8b538 |
| - | `CreateDXGIFactory1` | 0x182c8b540 |

### `d3d11.dll` (1 imports)

| ordinal | name | IAT slot |
|---:|---|---|
| - | `D3D11CreateDevice` | 0x182c8b518 |

### `d3d12.dll` (1 imports)

| ordinal | name | IAT slot |
|---:|---|---|
| 101 | `ord_101` | 0x182c8b528 |

