# EAC Byte Accounting — every byte of every PE accounted for

Generated: 2026-11-23 12:50:34

For each PE, every byte of the on-disk file is classified into:

- **`exec_bytes`** — bytes inside sections flagged `IMAGE_SCN_MEM_EXECUTE`.
- **`live_exec_bytes`** — exec bytes excluding 0xCC padding.
- **`rdata_bytes`** — read-only initialized data (`.rdata`, etc).
- **`writable_bytes`** — read-write data (`.data`, `.bss`, etc).
- **`overlay_bytes`** — bytes past the last section (certificate / debug overlays).
- **`zero_tail_bytes`** — trailing-zero padding at section ends.
- **`padding_cc_bytes`** — 0xCC debug-interrupt filler inside exec sections.
- **`vmp_region_bytes`** — the large anonymous exec blob EAC stores VMP-protected code in.
- **`devirted_approx_bytes`** — sum(insns_emulated) × 4 across all successfully devirted chains (upper bound on native-equivalent-covered bytes).

| binary | file size | exec | live exec | rdata | writable | overlay | padding (CC) | VMP region | devirt covered | unexplained |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| driver | 46,171,808 | 45,331,968 | 45,268,865 | 808,960 | 8,704 | 21,152 | 63,103 | 42,697,728 | 4,161,468 (1100 chains) | 0 |
| bdll | 24,245,760 | 23,669,248 | 23,634,271 | 574,976 | 512 | 0 | 34,977 | 20,975,104 | 7,988,236 (299 chains) | 0 |
| adll | 36,403,128 | 1,878,016 | 1,872,875 | 116,736 | 34,396,672 | 10,680 | 5,141 | 0 | 4,027,712 (157 chains) | 0 |
| eossdk | 47,839,632 | 27,745,280 | 27,306,288 | 19,902,464 | 169,472 | 21,392 | 438,992 | 27,740,672 | 0 (0 chains) | 0 |
| launcher | 5,210,040 | 3,030,528 | 2,956,687 | 2,126,336 | 40,960 | 10,680 | 73,841 | 0 | 0 (0 chains) | 0 |
| svc | 1,041,336 | 716,800 | 701,441 | 304,640 | 8,192 | 10,680 | 15,359 | 0 | 0 (0 chains) | 0 |
| **TOTAL** | **160,911,704** | **102,371,840** | **101,740,427** | **23,834,112** | **34,624,512** | **74,584** | **631,413** | **91,413,504** | **16,177,416** | **0** |

## driver

Total file bytes: 46,171,808

| section | raw off | raw size | virt size | exec? | writable? | characteristics |
|---|---:|---:|---:|---|---|---|
| `..text` | 0x400 | 2,602,496 | 2,602,084 | yes | no | 0x68000020 |
| `..rdata` | 0x27ba00 | 694,784 | 694,324 | no | no | 0x48000040 |
| `..data` | 0x325400 | 8,704 | 331,056 | no | yes | 0xc8000040 |
| `.<anon>` | 0x327600 | 32,256 | 32,076 | no | no | 0x48000040 |
| `..rsrc` | 0x32f400 | 1,024 | 816 | no | no | 0x48000040 |
| `..reloc` | 0x32f800 | 13,312 | 12,868 | no | no | 0x42000040 |
| `.<anon>` | 0x332c00 | 31,744 | 31,744 | yes | no | 0x68000020 |
| `.<anon>` | 0x33a800 | 42,697,728 | 42,700,800 | yes | no | 0x68000000 |
| `..pdata` | 0x2bf2c00 | 67,584 | 69,632 | no | no | 0x48000000 |

**Large exec-flagged section acting as VMP region**: `.<anon>` (42,697,728 bytes = 92.5% of file).


**Every byte accounted for** (unexplained = 0).

## bdll

Total file bytes: 24,245,760

| section | raw off | raw size | virt size | exec? | writable? | characteristics |
|---|---:|---:|---:|---|---|---|
| `..text` | 0x400 | 2,694,144 | 2,693,658 | yes | no | 0x60000020 |
| `..rdata` | 0x292000 | 487,424 | 487,404 | no | no | 0x40000040 |
| `..data` | 0x309000 | 512 | 487,316 | no | yes | 0xc0000040 |
| `.<anon>` | 0x309200 | 33,792 | 33,612 | no | no | 0x40000040 |
| `._RDATA` | 0x311600 | 512 | 504 | no | no | 0x40000040 |
| `..reloc` | 0x311800 | 18,432 | 18,072 | no | no | 0x42000040 |
| `.<anon>` | 0x316000 | 20,975,104 | 20,975,616 | yes | no | 0x68000000 |
| `..pdata` | 0x1716e00 | 34,816 | 36,864 | no | no | 0x48000000 |

**Large exec-flagged section acting as VMP region**: `.<anon>` (20,975,104 bytes = 86.5% of file).


**Every byte accounted for** (unexplained = 0).

## adll

Total file bytes: 36,403,128

| section | raw off | raw size | virt size | exec? | writable? | characteristics |
|---|---:|---:|---:|---|---|---|
| `..text` | 0x400 | 951,808 | 951,498 | yes | no | 0x60000020 |
| `..rdata` | 0xe8a00 | 100,352 | 99,864 | no | no | 0x40000040 |
| `..data` | 0x101200 | 34,396,672 | 34,672,320 | no | yes | 0xc0000040 |
| `..pdata` | 0x21cec00 | 9,728 | 9,480 | no | no | 0x40000040 |
| `._RDATA` | 0x21d1200 | 512 | 500 | no | no | 0x40000040 |
| `..reloc` | 0x21d1400 | 6,144 | 5,824 | no | no | 0x42000040 |
| `.<anon>` | 0x21d2c00 | 926,208 | 929,792 | yes | no | 0x68000000 |

**Every byte accounted for** (unexplained = 0).

## eossdk

Total file bytes: 47,839,632

| section | raw off | raw size | virt size | exec? | writable? | characteristics |
|---|---:|---:|---:|---|---|---|
| `..text` | 0x400 | 27,740,672 | 27,740,417 | yes | no | 0x60000020 |
| `.malloc_h` | 0x1a74e00 | 2,048 | 2,009 | yes | no | 0x60000020 |
| `..rodata` | 0x1a75600 | 2,560 | 2,240 | yes | no | 0x60000020 |
| `..rdata` | 0x1a76000 | 18,782,720 | 18,782,514 | no | no | 0x40000040 |
| `..data` | 0x2c5fa00 | 169,472 | 1,161,096 | no | yes | 0xc0000040 |
| `..pdata` | 0x2c89000 | 968,192 | 968,172 | no | no | 0x40000040 |
| `..eos` | 0x2d75600 | 512 | 164 | no | no | 0x40000040 |
| `._RDATA` | 0x2d75800 | 9,216 | 8,968 | no | no | 0x40000040 |
| `..rsrc` | 0x2d77c00 | 27,136 | 26,792 | no | no | 0x40000040 |
| `..reloc` | 0x2d7e600 | 114,688 | 114,372 | no | no | 0x42000040 |

**Large exec-flagged section acting as VMP region**: `..text` (27,740,672 bytes = 58.0% of file).


**Every byte accounted for** (unexplained = 0).

## launcher

Total file bytes: 5,210,040

| section | raw off | raw size | virt size | exec? | writable? | characteristics |
|---|---:|---:|---:|---|---|---|
| `..text` | 0x600 | 3,030,528 | 3,030,422 | yes | no | 0x60000020 |
| `..rdata` | 0x2e4400 | 1,802,240 | 1,801,972 | no | no | 0x40000040 |
| `..data` | 0x49c400 | 39,936 | 72,664 | no | yes | 0xc0000040 |
| `..pdata` | 0x4a6000 | 156,160 | 155,940 | no | no | 0x40000040 |
| `..fptable` | 0x4cc200 | 512 | 256 | no | yes | 0xc0000040 |
| `..tls` | 0x4cc400 | 512 | 9 | no | yes | 0xc0000040 |
| `._RDATA` | 0x4cc600 | 512 | 500 | no | no | 0x40000040 |
| `..rsrc` | 0x4cc800 | 138,752 | 138,584 | no | no | 0x40000040 |
| `..reloc` | 0x4ee600 | 28,672 | 28,260 | no | no | 0x42000040 |

**Every byte accounted for** (unexplained = 0).

## svc

Total file bytes: 1,041,336

| section | raw off | raw size | virt size | exec? | writable? | characteristics |
|---|---:|---:|---:|---|---|---|
| `..text` | 0x400 | 716,800 | 716,380 | yes | no | 0x60000020 |
| `..rdata` | 0xaf400 | 135,680 | 135,412 | no | no | 0x40000040 |
| `..data` | 0xd0600 | 7,168 | 14,568 | no | yes | 0xc0000040 |
| `..fptable` | 0xd2200 | 512 | 128 | no | yes | 0xc0000040 |
| `..tls` | 0xd2400 | 512 | 9 | no | yes | 0xc0000040 |
| `..rsrc` | 0xd2600 | 139,776 | 139,736 | no | no | 0x40000040 |
| `..reloc` | 0xf4800 | 29,184 | 28,884 | no | no | 0x42000040 |

**Every byte accounted for** (unexplained = 0).

