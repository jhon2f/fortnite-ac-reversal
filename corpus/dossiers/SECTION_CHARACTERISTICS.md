# EAC Section Characteristics / RWX Matrix

Generated: 2026-11-23 15:23:02

Byte-decoded from IMAGE_SECTION_HEADER.Characteristics per PE.

## driver - 9 sections

| # | name | RWX | Characteristics | VA | VirtSize | RawOff | RawSize | flags |
|---:|---|---|---|---|---:|---|---:|---|
| 0 | `.text` | **R-X** | `0x68000020` | `0x1000` | 2,602,084 | `0x400` | 2,602,496 | CODE NOT_PAGED EXECUTE READ |
| 1 | `.rdata` | **R--** | `0x48000040` | `0x27d000` | 694,324 | `0x27ba00` | 694,784 | INIT_DATA NOT_PAGED READ |
| 2 | `.data` | **RW-** | `0xc8000040` | `0x327000` | 331,056 | `0x325400` | 8,704 | INIT_DATA NOT_PAGED READ WRITE |
| 3 | `` | **R--** | `0x48000040` | `0x378000` | 32,076 | `0x327600` | 32,256 | INIT_DATA NOT_PAGED READ |
| 4 | `.rsrc` | **R--** | `0x48000040` | `0x380000` | 816 | `0x32f400` | 1,024 | INIT_DATA NOT_PAGED READ |
| 5 | `.reloc` | **R--** | `0x42000040` | `0x381000` | 12,868 | `0x32f800` | 13,312 | INIT_DATA DISCARDABLE READ |
| 6 | `` | **R-X** | `0x68000020` | `0x385000` | 31,744 | `0x332c00` | 31,744 | CODE NOT_PAGED EXECUTE READ |
| 7 | `` | **R-X** | `0x68000000` | `0x38d000` | 42,700,800 | `0x33a800` | 42,697,728 | NOT_PAGED EXECUTE READ |
| 8 | `.pdata` | **R--** | `0x48000000` | `0x2c46000` | 69,632 | `0x2bf2c00` | 67,584 | NOT_PAGED READ |

## bdll - 8 sections

| # | name | RWX | Characteristics | VA | VirtSize | RawOff | RawSize | flags |
|---:|---|---|---|---|---:|---|---:|---|
| 0 | `.text` | **R-X** | `0x60000020` | `0x1000` | 2,693,658 | `0x400` | 2,694,144 | CODE EXECUTE READ |
| 1 | `.rdata` | **R--** | `0x40000040` | `0x293000` | 487,404 | `0x292000` | 487,424 | INIT_DATA READ |
| 2 | `.data` | **RW-** | `0xc0000040` | `0x30a000` | 487,316 | `0x309000` | 512 | INIT_DATA READ WRITE |
| 3 | `` | **R--** | `0x40000040` | `0x381000` | 33,612 | `0x309200` | 33,792 | INIT_DATA READ |
| 4 | `_RDATA` | **R--** | `0x40000040` | `0x38a000` | 504 | `0x311600` | 512 | INIT_DATA READ |
| 5 | `.reloc` | **R--** | `0x42000040` | `0x38b000` | 18,072 | `0x311800` | 18,432 | INIT_DATA DISCARDABLE READ |
| 6 | `` | **R-X** | `0x68000000` | `0x390000` | 20,975,616 | `0x316000` | 20,975,104 | NOT_PAGED EXECUTE READ |
| 7 | `.pdata` | **R--** | `0x48000000` | `0x1791000` | 36,864 | `0x1716e00` | 34,816 | NOT_PAGED READ |

## adll - 7 sections

| # | name | RWX | Characteristics | VA | VirtSize | RawOff | RawSize | flags |
|---:|---|---|---|---|---:|---|---:|---|
| 0 | `.text` | **R-X** | `0x60000020` | `0x1000` | 951,498 | `0x400` | 951,808 | CODE EXECUTE READ |
| 1 | `.rdata` | **R--** | `0x40000040` | `0xea000` | 99,864 | `0xe8a00` | 100,352 | INIT_DATA READ |
| 2 | `.data` | **RW-** | `0xc0000040` | `0x103000` | 34,672,320 | `0x101200` | 34,396,672 | INIT_DATA READ WRITE |
| 3 | `.pdata` | **R--** | `0x40000040` | `0x2214000` | 9,480 | `0x21cec00` | 9,728 | INIT_DATA READ |
| 4 | `_RDATA` | **R--** | `0x40000040` | `0x2217000` | 500 | `0x21d1200` | 512 | INIT_DATA READ |
| 5 | `.reloc` | **R--** | `0x42000040` | `0x2218000` | 5,824 | `0x21d1400` | 6,144 | INIT_DATA DISCARDABLE READ |
| 6 | `` | **R-X** | `0x68000000` | `0x221a000` | 929,792 | `0x21d2c00` | 926,208 | NOT_PAGED EXECUTE READ |

## eossdk - 10 sections

| # | name | RWX | Characteristics | VA | VirtSize | RawOff | RawSize | flags |
|---:|---|---|---|---|---:|---|---:|---|
| 0 | `.text` | **R-X** | `0x60000020` | `0x1000` | 27,740,417 | `0x400` | 27,740,672 | CODE EXECUTE READ |
| 1 | `malloc_h` | **R-X** | `0x60000020` | `0x1a76000` | 2,009 | `0x1a74e00` | 2,048 | CODE EXECUTE READ |
| 2 | `.rodata` | **R-X** | `0x60000020` | `0x1a77000` | 2,240 | `0x1a75600` | 2,560 | CODE EXECUTE READ |
| 3 | `.rdata` | **R--** | `0x40000040` | `0x1a78000` | 18,782,514 | `0x1a76000` | 18,782,720 | INIT_DATA READ |
| 4 | `.data` | **RW-** | `0xc0000040` | `0x2c62000` | 1,161,096 | `0x2c5fa00` | 169,472 | INIT_DATA READ WRITE |
| 5 | `.pdata` | **R--** | `0x40000040` | `0x2d7e000` | 968,172 | `0x2c89000` | 968,192 | INIT_DATA READ |
| 6 | `.eos` | **R--** | `0x40000040` | `0x2e6b000` | 164 | `0x2d75600` | 512 | INIT_DATA READ |
| 7 | `_RDATA` | **R--** | `0x40000040` | `0x2e6c000` | 8,968 | `0x2d75800` | 9,216 | INIT_DATA READ |
| 8 | `.rsrc` | **R--** | `0x40000040` | `0x2e6f000` | 26,792 | `0x2d77c00` | 27,136 | INIT_DATA READ |
| 9 | `.reloc` | **R--** | `0x42000040` | `0x2e76000` | 114,372 | `0x2d7e600` | 114,688 | INIT_DATA DISCARDABLE READ |

## launcher - 9 sections

| # | name | RWX | Characteristics | VA | VirtSize | RawOff | RawSize | flags |
|---:|---|---|---|---|---:|---|---:|---|
| 0 | `.text` | **R-X** | `0x60000020` | `0x1000` | 3,030,422 | `0x600` | 3,030,528 | CODE EXECUTE READ |
| 1 | `.rdata` | **R--** | `0x40000040` | `0x2e5000` | 1,801,972 | `0x2e4400` | 1,802,240 | INIT_DATA READ |
| 2 | `.data` | **RW-** | `0xc0000040` | `0x49d000` | 72,664 | `0x49c400` | 39,936 | INIT_DATA READ WRITE |
| 3 | `.pdata` | **R--** | `0x40000040` | `0x4af000` | 155,940 | `0x4a6000` | 156,160 | INIT_DATA READ |
| 4 | `.fptable` | **RW-** | `0xc0000040` | `0x4d6000` | 256 | `0x4cc200` | 512 | INIT_DATA READ WRITE |
| 5 | `.tls` | **RW-** | `0xc0000040` | `0x4d7000` | 9 | `0x4cc400` | 512 | INIT_DATA READ WRITE |
| 6 | `_RDATA` | **R--** | `0x40000040` | `0x4d8000` | 500 | `0x4cc600` | 512 | INIT_DATA READ |
| 7 | `.rsrc` | **R--** | `0x40000040` | `0x4d9000` | 138,584 | `0x4cc800` | 138,752 | INIT_DATA READ |
| 8 | `.reloc` | **R--** | `0x42000040` | `0x4fb000` | 28,260 | `0x4ee600` | 28,672 | INIT_DATA DISCARDABLE READ |

## svc - 7 sections

| # | name | RWX | Characteristics | VA | VirtSize | RawOff | RawSize | flags |
|---:|---|---|---|---|---:|---|---:|---|
| 0 | `.text` | **R-X** | `0x60000020` | `0x1000` | 716,380 | `0x400` | 716,800 | CODE EXECUTE READ |
| 1 | `.rdata` | **R--** | `0x40000040` | `0xb0000` | 135,412 | `0xaf400` | 135,680 | INIT_DATA READ |
| 2 | `.data` | **RW-** | `0xc0000040` | `0xd2000` | 14,568 | `0xd0600` | 7,168 | INIT_DATA READ WRITE |
| 3 | `.fptable` | **RW-** | `0xc0000040` | `0xd6000` | 128 | `0xd2200` | 512 | INIT_DATA READ WRITE |
| 4 | `.tls` | **RW-** | `0xc0000040` | `0xd7000` | 9 | `0xd2400` | 512 | INIT_DATA READ WRITE |
| 5 | `.rsrc` | **R--** | `0x40000040` | `0xd8000` | 139,736 | `0xd2600` | 139,776 | INIT_DATA READ |
| 6 | `.reloc` | **R--** | `0x42000040` | `0xfb000` | 28,884 | `0xf4800` | 29,184 | INIT_DATA DISCARDABLE READ |

## W+X section summary (security red-flag)

| binary | W+X sections |
|---|---|
| driver | (none) |
| bdll | (none) |
| adll | (none) |
| eossdk | (none) |
| launcher | (none) |
| svc | (none) |

_Any W+X anywhere: NO_
