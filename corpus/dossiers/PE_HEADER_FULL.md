# EAC Every PE Header — Byte-Exact Dump

Generated: 2026-12-06 13:18:13

## driver

### IMAGE_FILE_HEADER

| field | value |
|---|---|
| Machine | `0x8664` (AMD64 (x64)) |
| NumberOfSections | 9 |
| TimeDateStamp | `0x6afbe7dd` (2026-11-17 05:36:29 UTC) |
| PointerToSymbolTable | `0x0` |
| NumberOfSymbols | 0 |
| SizeOfOptionalHeader | `0xf0` |
| Characteristics | `0x22` → EXECUTABLE_IMAGE, LARGE_ADDRESS_AWARE |

### IMAGE_OPTIONAL_HEADER

| field | value |
|---|---|
| Magic | `0x20b` (PE32+) |
| MajorLinkerVersion | 14 |
| MinorLinkerVersion | 0 |
| SizeOfCode | `0x2b3c600` (45,336,064 bytes) |
| SizeOfInitializedData | `0xd0200` |
| SizeOfUninitializedData | `0x0` |
| AddressOfEntryPoint | `0x27c438` |
| BaseOfCode | `0x1000` |
| ImageBase | `0x140000000` |
| SectionAlignment | `0x1000` |
| FileAlignment | `0x200` |
| Subsystem | 1 (NATIVE (driver)) |
| DllCharacteristics | `0x1e0` → HIGH_ENTROPY_VA, DYNAMIC_BASE, FORCE_INTEGRITY, NX_COMPAT |
| SizeOfStackReserve | `0x100000` |
| SizeOfStackCommit | `0x1000` |
| SizeOfHeapReserve | `0x100000` |
| SizeOfHeapCommit | `0x1000` |
| Checksum | `0x2c11e7d` |

### Sections (9)

| section | VA | raw off | raw size | virt size | Characteristics |
|---|---|---:|---:|---:|---|
| `..text` | `0x140001000` | 0x400 | 2,602,496 | 2,602,084 | `0x68000020` → CODE, NOT_PAGED, EXECUTE, READ |
| `..rdata` | `0x14027d000` | 0x27ba00 | 694,784 | 694,324 | `0x48000040` → INITIALIZED_DATA, NOT_PAGED, READ |
| `..data` | `0x140327000` | 0x325400 | 8,704 | 331,056 | `0xc8000040` → INITIALIZED_DATA, NOT_PAGED, READ, WRITE |
| `.<anon>` | `0x140378000` | 0x327600 | 32,256 | 32,076 | `0x48000040` → INITIALIZED_DATA, NOT_PAGED, READ |
| `..rsrc` | `0x140380000` | 0x32f400 | 1,024 | 816 | `0x48000040` → INITIALIZED_DATA, NOT_PAGED, READ |
| `..reloc` | `0x140381000` | 0x32f800 | 13,312 | 12,868 | `0x42000040` → INITIALIZED_DATA, DISCARDABLE, READ |
| `.<anon>` | `0x140385000` | 0x332c00 | 31,744 | 31,744 | `0x68000020` → CODE, NOT_PAGED, EXECUTE, READ |
| `.<anon>` | `0x14038d000` | 0x33a800 | 42,697,728 | 42,700,800 | `0x68000000` → NOT_PAGED, EXECUTE, READ |
| `..pdata` | `0x142c46000` | 0x2bf2c00 | 67,584 | 69,632 | `0x48000000` → NOT_PAGED, READ |

## bdll

### IMAGE_FILE_HEADER

| field | value |
|---|---|
| Machine | `0x8664` (AMD64 (x64)) |
| NumberOfSections | 8 |
| TimeDateStamp | `0x6afc57fa` (2026-11-17 13:34:50 UTC) |
| PointerToSymbolTable | `0x0` |
| NumberOfSymbols | 0 |
| SizeOfOptionalHeader | `0xf0` |
| Characteristics | `0x2022` → EXECUTABLE_IMAGE, LARGE_ADDRESS_AWARE, DLL |

### IMAGE_OPTIONAL_HEADER

| field | value |
|---|---|
| Magic | `0x20b` (PE32+) |
| MajorLinkerVersion | 14 |
| MinorLinkerVersion | 0 |
| SizeOfCode | `0x1692c00` (23,669,760 bytes) |
| SizeOfInitializedData | `0x8d000` |
| SizeOfUninitializedData | `0x0` |
| AddressOfEntryPoint | `0xa9ee` |
| BaseOfCode | `0x1000` |
| ImageBase | `0x180000000` |
| SectionAlignment | `0x1000` |
| FileAlignment | `0x200` |
| Subsystem | 2 (WINDOWS_GUI) |
| DllCharacteristics | `0x160` → HIGH_ENTROPY_VA, DYNAMIC_BASE, NX_COMPAT |
| SizeOfStackReserve | `0x100000` |
| SizeOfStackCommit | `0x1000` |
| SizeOfHeapReserve | `0x100000` |
| SizeOfHeapCommit | `0x1000` |
| Checksum | `0x32219f` |

### Sections (8)

| section | VA | raw off | raw size | virt size | Characteristics |
|---|---|---:|---:|---:|---|
| `..text` | `0x180001000` | 0x400 | 2,694,144 | 2,693,658 | `0x60000020` → CODE, EXECUTE, READ |
| `..rdata` | `0x180293000` | 0x292000 | 487,424 | 487,404 | `0x40000040` → INITIALIZED_DATA, READ |
| `..data` | `0x18030a000` | 0x309000 | 512 | 487,316 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `.<anon>` | `0x180381000` | 0x309200 | 33,792 | 33,612 | `0x40000040` → INITIALIZED_DATA, READ |
| `._RDATA` | `0x18038a000` | 0x311600 | 512 | 504 | `0x40000040` → INITIALIZED_DATA, READ |
| `..reloc` | `0x18038b000` | 0x311800 | 18,432 | 18,072 | `0x42000040` → INITIALIZED_DATA, DISCARDABLE, READ |
| `.<anon>` | `0x180390000` | 0x316000 | 20,975,104 | 20,975,616 | `0x68000000` → NOT_PAGED, EXECUTE, READ |
| `..pdata` | `0x181791000` | 0x1716e00 | 34,816 | 36,864 | `0x48000000` → NOT_PAGED, READ |

## adll

### IMAGE_FILE_HEADER

| field | value |
|---|---|
| Machine | `0x8664` (AMD64 (x64)) |
| NumberOfSections | 7 |
| TimeDateStamp | `0x6afc593e` (2026-11-17 13:40:14 UTC) |
| PointerToSymbolTable | `0x0` |
| NumberOfSymbols | 0 |
| SizeOfOptionalHeader | `0xf0` |
| Characteristics | `0x2022` → EXECUTABLE_IMAGE, LARGE_ADDRESS_AWARE, DLL |

### IMAGE_OPTIONAL_HEADER

| field | value |
|---|---|
| Magic | `0x20b` (PE32+) |
| MajorLinkerVersion | 14 |
| MinorLinkerVersion | 0 |
| SizeOfCode | `0x1cb600` (1,881,600 bytes) |
| SizeOfInitializedData | `0x20ea200` |
| SizeOfUninitializedData | `0x0` |
| AddressOfEntryPoint | `0x545aa` |
| BaseOfCode | `0x1000` |
| ImageBase | `0x180000000` |
| SectionAlignment | `0x1000` |
| FileAlignment | `0x200` |
| Subsystem | 2 (WINDOWS_GUI) |
| DllCharacteristics | `0x160` → HIGH_ENTROPY_VA, DYNAMIC_BASE, NX_COMPAT |
| SizeOfStackReserve | `0x100000` |
| SizeOfStackCommit | `0x1000` |
| SizeOfHeapReserve | `0x100000` |
| SizeOfHeapCommit | `0x1000` |
| Checksum | `0x22c1f05` |

### Sections (7)

| section | VA | raw off | raw size | virt size | Characteristics |
|---|---|---:|---:|---:|---|
| `..text` | `0x180001000` | 0x400 | 951,808 | 951,498 | `0x60000020` → CODE, EXECUTE, READ |
| `..rdata` | `0x1800ea000` | 0xe8a00 | 100,352 | 99,864 | `0x40000040` → INITIALIZED_DATA, READ |
| `..data` | `0x180103000` | 0x101200 | 34,396,672 | 34,672,320 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `..pdata` | `0x182214000` | 0x21cec00 | 9,728 | 9,480 | `0x40000040` → INITIALIZED_DATA, READ |
| `._RDATA` | `0x182217000` | 0x21d1200 | 512 | 500 | `0x40000040` → INITIALIZED_DATA, READ |
| `..reloc` | `0x182218000` | 0x21d1400 | 6,144 | 5,824 | `0x42000040` → INITIALIZED_DATA, DISCARDABLE, READ |
| `.<anon>` | `0x18221a000` | 0x21d2c00 | 926,208 | 929,792 | `0x68000000` → NOT_PAGED, EXECUTE, READ |

## eossdk

### IMAGE_FILE_HEADER

| field | value |
|---|---|
| Machine | `0x8664` (AMD64 (x64)) |
| NumberOfSections | 10 |
| TimeDateStamp | `0x6af2442b` (2026-11-09 22:07:39 UTC) |
| PointerToSymbolTable | `0x0` |
| NumberOfSymbols | 0 |
| SizeOfOptionalHeader | `0xf0` |
| Characteristics | `0x2022` → EXECUTABLE_IMAGE, LARGE_ADDRESS_AWARE, DLL |

### IMAGE_OPTIONAL_HEADER

| field | value |
|---|---|
| Magic | `0x20b` (PE32+) |
| MajorLinkerVersion | 14 |
| MinorLinkerVersion | 51 |
| SizeOfCode | `0x1a7fe00` (27,786,752 bytes) |
| SizeOfInitializedData | `0x1419000` |
| SizeOfUninitializedData | `0x0` |
| AddressOfEntryPoint | `0x1a77ca0` |
| BaseOfCode | `0x1000` |
| ImageBase | `0x180000000` |
| SectionAlignment | `0x1000` |
| FileAlignment | `0x200` |
| Subsystem | 3 (WINDOWS_CUI) |
| DllCharacteristics | `0x160` → HIGH_ENTROPY_VA, DYNAMIC_BASE, NX_COMPAT |
| SizeOfStackReserve | `0xb71b00` |
| SizeOfStackCommit | `0x1000` |
| SizeOfHeapReserve | `0x100000` |
| SizeOfHeapCommit | `0x1000` |
| Checksum | `0x2db86a6` |

### Sections (10)

| section | VA | raw off | raw size | virt size | Characteristics |
|---|---|---:|---:|---:|---|
| `..text` | `0x180001000` | 0x400 | 27,782,144 | 27,782,065 | `0x60000020` → CODE, EXECUTE, READ |
| `.malloc_h` | `0x181a80000` | 0x1a7f000 | 2,048 | 2,009 | `0x60000020` → CODE, EXECUTE, READ |
| `..rodata` | `0x181a81000` | 0x1a7f800 | 2,560 | 2,240 | `0x60000020` → CODE, EXECUTE, READ |
| `..rdata` | `0x181a82000` | 0x1a80200 | 18,790,912 | 18,790,714 | `0x40000040` → INITIALIZED_DATA, READ |
| `..data` | `0x182c6e000` | 0x2c6bc00 | 169,472 | 1,161,048 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `..pdata` | `0x182d8a000` | 0x2c95200 | 970,240 | 969,912 | `0x40000040` → INITIALIZED_DATA, READ |
| `..eos` | `0x182e77000` | 0x2d82000 | 512 | 164 | `0x40000040` → INITIALIZED_DATA, READ |
| `._RDATA` | `0x182e78000` | 0x2d82200 | 9,216 | 8,968 | `0x40000040` → INITIALIZED_DATA, READ |
| `..rsrc` | `0x182e7b000` | 0x2d84600 | 27,136 | 26,792 | `0x40000040` → INITIALIZED_DATA, READ |
| `..reloc` | `0x182e82000` | 0x2d8b000 | 114,688 | 114,472 | `0x42000040` → INITIALIZED_DATA, DISCARDABLE, READ |

## launcher

### IMAGE_FILE_HEADER

| field | value |
|---|---|
| Machine | `0x8664` (AMD64 (x64)) |
| NumberOfSections | 9 |
| TimeDateStamp | `0x6ae1dd7a` (2026-10-28 11:33:14 UTC) |
| PointerToSymbolTable | `0x0` |
| NumberOfSymbols | 0 |
| SizeOfOptionalHeader | `0xf0` |
| Characteristics | `0x22` → EXECUTABLE_IMAGE, LARGE_ADDRESS_AWARE |

### IMAGE_OPTIONAL_HEADER

| field | value |
|---|---|
| Magic | `0x20b` (PE32+) |
| MajorLinkerVersion | 14 |
| MinorLinkerVersion | 0 |
| SizeOfCode | `0x2e3e00` (3,030,528 bytes) |
| SizeOfInitializedData | `0x211200` |
| SizeOfUninitializedData | `0x0` |
| AddressOfEntryPoint | `0x2a37c0` |
| BaseOfCode | `0x1000` |
| ImageBase | `0x140000000` |
| SectionAlignment | `0x1000` |
| FileAlignment | `0x200` |
| Subsystem | 2 (WINDOWS_GUI) |
| DllCharacteristics | `0xc160` → HIGH_ENTROPY_VA, DYNAMIC_BASE, NX_COMPAT, GUARD_CF, TERMINAL_SERVER_AWARE |
| SizeOfStackReserve | `0x100000` |
| SizeOfStackCommit | `0x1000` |
| SizeOfHeapReserve | `0x100000` |
| SizeOfHeapCommit | `0x1000` |
| Checksum | `0x4fc9b9` |

### Sections (9)

| section | VA | raw off | raw size | virt size | Characteristics |
|---|---|---:|---:|---:|---|
| `..text` | `0x140001000` | 0x600 | 3,030,528 | 3,030,422 | `0x60000020` → CODE, EXECUTE, READ |
| `..rdata` | `0x1402e5000` | 0x2e4400 | 1,802,240 | 1,801,972 | `0x40000040` → INITIALIZED_DATA, READ |
| `..data` | `0x14049d000` | 0x49c400 | 39,936 | 72,664 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `..pdata` | `0x1404af000` | 0x4a6000 | 156,160 | 155,940 | `0x40000040` → INITIALIZED_DATA, READ |
| `..fptable` | `0x1404d6000` | 0x4cc200 | 512 | 256 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `..tls` | `0x1404d7000` | 0x4cc400 | 512 | 9 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `._RDATA` | `0x1404d8000` | 0x4cc600 | 512 | 500 | `0x40000040` → INITIALIZED_DATA, READ |
| `..rsrc` | `0x1404d9000` | 0x4cc800 | 138,752 | 138,584 | `0x40000040` → INITIALIZED_DATA, READ |
| `..reloc` | `0x1404fb000` | 0x4ee600 | 28,672 | 28,260 | `0x42000040` → INITIALIZED_DATA, DISCARDABLE, READ |

## svc

### IMAGE_FILE_HEADER

| field | value |
|---|---|
| Machine | `0x14c` (I386 (x86 32-bit)) |
| NumberOfSections | 7 |
| TimeDateStamp | `0x6aa16b40` (2026-09-09 14:20:48 UTC) |
| PointerToSymbolTable | `0x0` |
| NumberOfSymbols | 0 |
| SizeOfOptionalHeader | `0xe0` |
| Characteristics | `0x102` → EXECUTABLE_IMAGE, 32BIT_MACHINE |

### IMAGE_OPTIONAL_HEADER

| field | value |
|---|---|
| Magic | `0x10b` (PE32) |
| MajorLinkerVersion | 14 |
| MinorLinkerVersion | 0 |
| SizeOfCode | `0xaf000` (716,800 bytes) |
| SizeOfInitializedData | `0x4c600` |
| SizeOfUninitializedData | `0x0` |
| AddressOfEntryPoint | `0x83840` |
| BaseOfCode | `0x1000` |
| ImageBase | `0x400000` |
| SectionAlignment | `0x1000` |
| FileAlignment | `0x200` |
| Subsystem | 3 (WINDOWS_CUI) |
| DllCharacteristics | `0xc140` → DYNAMIC_BASE, NX_COMPAT, GUARD_CF, TERMINAL_SERVER_AWARE |
| SizeOfStackReserve | `0x100000` |
| SizeOfStackCommit | `0x1000` |
| SizeOfHeapReserve | `0x100000` |
| SizeOfHeapCommit | `0x1000` |
| Checksum | `0x101010` |

### Sections (7)

| section | VA | raw off | raw size | virt size | Characteristics |
|---|---|---:|---:|---:|---|
| `..text` | `0x401000` | 0x400 | 716,800 | 716,380 | `0x60000020` → CODE, EXECUTE, READ |
| `..rdata` | `0x4b0000` | 0xaf400 | 135,680 | 135,412 | `0x40000040` → INITIALIZED_DATA, READ |
| `..data` | `0x4d2000` | 0xd0600 | 7,168 | 14,568 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `..fptable` | `0x4d6000` | 0xd2200 | 512 | 128 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `..tls` | `0x4d7000` | 0xd2400 | 512 | 9 | `0xc0000040` → INITIALIZED_DATA, READ, WRITE |
| `..rsrc` | `0x4d8000` | 0xd2600 | 139,776 | 139,736 | `0x40000040` → INITIALIZED_DATA, READ |
| `..reloc` | `0x4fb000` | 0xf4800 | 29,184 | 28,884 | `0x42000040` → INITIALIZED_DATA, DISCARDABLE, READ |

