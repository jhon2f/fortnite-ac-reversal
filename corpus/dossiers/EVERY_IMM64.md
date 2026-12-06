# EAC Every `movabs reg, imm64` — Complete Immediate-64 Inventory

Generated: 2026-11-23 13:23:25

Every `movabs reg, imm64` instruction in every x64 EAC PE (capstone linear-sweep over all exec sections).  Each imm64 is a 64-bit constant the code loads for VMP keys, seeds, target VAs, KUSER_SHARED_DATA offsets, kernel addresses, etc.

## Per-PE totals

| binary | total movabs insns | unique imm64 values |
|---|---:|---:|
| driver | 600,648 | 422,663 |
| bdll | 289,060 | 203,011 |
| adll | 41,814 | 31,357 |
| eossdk | 6 | 3 |
| launcher | 259 | 113 |
| **TOTAL** | **931,787** | — (unique-per-PE; union is smaller) |

## Top-50 imm64 values across all EAC PEs (frequency ≥ 2)

| rank | imm64 | occurrences | annotation |
|---:|---|---:|---|
| 1 | `0x000003ffffffffff` | 2483 | 48-bit |
| 2 | `0x0000ffffffffffff` | 2327 | 48-bit |
| 3 | `0x000000ffffffffff` | 1883 | 48-bit |
| 4 | `0x00ffffffffffffff` | 1876 |  |
| 5 | `0x3fffffffffffffff` | 1489 |  |
| 6 | `0x0000001fffffffff` | 1483 | 48-bit |
| 7 | `0x00000007ffffffff` | 1470 | 48-bit |
| 8 | `0x03ffffffffffffff` | 1468 |  |
| 9 | `0x003fffffffffffff` | 1467 |  |
| 10 | `0x0000000fffffffff` | 1374 | 48-bit |
| 11 | `0x00000fffffffffff` | 1358 | 48-bit |
| 12 | `0x000fffffffffffff` | 1357 |  |
| 13 | `0x0000003fffffffff` | 1354 | 48-bit |
| 14 | `0x00003fffffffffff` | 1343 | 48-bit |
| 15 | `0x0003ffffffffffff` | 1318 |  |
| 16 | `0x0fffffffffffffff` | 1310 |  |
| 17 | `0x000001ffffffffff` | 1259 | 48-bit |
| 18 | `0x00000001ffffffff` | 1244 | 48-bit |
| 19 | `0x00000003ffffffff` | 1231 | 48-bit |
| 20 | `0x0000007fffffffff` | 1156 | 48-bit |
| 21 | `0x94d049bb133111eb` | 643 |  |
| 22 | `0x00001fffffffffff` | 207 | 48-bit |
| 23 | `0x0007ffffffffffff` | 198 |  |
| 24 | `0x001fffffffffffff` | 195 |  |
| 25 | `0x000007ffffffffff` | 190 | 48-bit |
| 26 | `0x07ffffffffffffff` | 165 |  |
| 27 | `0x1fffffffffffffff` | 145 |  |
| 28 | `0xffffffff00000000` | 137 | kernel-space ptr |
| 29 | `0xe0fd9ead98e3533c` | 136 |  |
| 30 | `0xf4850acda30ce372` | 124 |  |
| 31 | `0x7aaf198a88a2976f` | 84 |  |
| 32 | `0x2c061c412a5bcdf0` | 78 |  |
| 33 | `0x5a6eb358da98bb97` | 75 |  |
| 34 | `0x524a515aa4726323` | 74 |  |
| 35 | `0x2babb8968da8ea91` | 74 |  |
| 36 | `0xe688e3b458da562f` | 73 |  |
| 37 | `0x92a4664aa3a26513` | 73 |  |
| 38 | `0x246b34c68c5925d9` | 73 |  |
| 39 | `0x12a8ccd72b173b67` | 73 |  |
| 40 | `0x68e75176a8cc4473` | 73 |  |
| 41 | `0x4e32b6318ce92eb9` | 73 |  |
| 42 | `0x6c559b9c9132d5b1` | 72 |  |
| 43 | `0xcaa657537532575b` | 72 |  |
| 44 | `0x5cdbaa732d3b4e77` | 72 |  |
| 45 | `0xc645a2e7191c7123` | 72 |  |
| 46 | `0x4c48d23b9ad2ddc5` | 71 |  |
| 47 | `0x2356466362a75d2f` | 71 |  |
| 48 | `0xeda5cbb8e9197129` | 71 |  |
| 49 | `0x728bab1b88c54aed` | 71 |  |
| 50 | `0x2712b77533572b2b` | 71 |  |

## driver — top-20 imm64 (by frequency)

| rank | imm64 | occurrences | sample VA | annotation |
|---:|---|---:|---|---|
| 1 | `0x000003ffffffffff` | 1643 | `0x1404bb92c` | 48-bit |
| 2 | `0x0000ffffffffffff` | 1575 | `0x14000ab2f` | 48-bit |
| 3 | `0x00ffffffffffffff` | 1256 | `0x1404b5aff` |  |
| 4 | `0x000000ffffffffff` | 1235 | `0x1404c06a1` | 48-bit |
| 5 | `0x3fffffffffffffff` | 958 | `0x1404b29b8` |  |
| 6 | `0x0000001fffffffff` | 949 | `0x1404e6187` | 48-bit |
| 7 | `0x00000007ffffffff` | 936 | `0x1404a661a` | 48-bit |
| 8 | `0x003fffffffffffff` | 919 | `0x1404c0874` |  |
| 9 | `0x03ffffffffffffff` | 883 | `0x1404bbfc6` |  |
| 10 | `0x0003ffffffffffff` | 880 | `0x1404a2156` |  |
| 11 | `0x0000000fffffffff` | 864 | `0x14000adf9` | 48-bit |
| 12 | `0x0000003fffffffff` | 863 | `0x1404bb981` | 48-bit |
| 13 | `0x0fffffffffffffff` | 854 | `0x1404b0b98` |  |
| 14 | `0x000001ffffffffff` | 833 | `0x1404aa7bc` | 48-bit |
| 15 | `0x000fffffffffffff` | 830 | `0x1404adadc` |  |
| 16 | `0x00003fffffffffff` | 826 | `0x1404c0793` | 48-bit |
| 17 | `0x00000fffffffffff` | 805 | `0x1404a043a` | 48-bit |
| 18 | `0x00000001ffffffff` | 764 | `0x1404a73f6` | 48-bit |
| 19 | `0x0000007fffffffff` | 749 | `0x1404afc7e` | 48-bit |
| 20 | `0x00000003ffffffff` | 744 | `0x1404a5aee` | 48-bit |

Full list: `EVERY_IMM64_driver.txt`

## bdll — top-20 imm64 (by frequency)

| rank | imm64 | occurrences | sample VA | annotation |
|---:|---|---:|---|---|
| 1 | `0x000003ffffffffff` | 800 | `0x18041d289` | 48-bit |
| 2 | `0x0000ffffffffffff` | 623 | `0x1800045da` | 48-bit |
| 3 | `0x000000ffffffffff` | 620 | `0x180004651` | 48-bit |
| 4 | `0x00ffffffffffffff` | 541 | `0x18000e406` |  |
| 5 | `0x003fffffffffffff` | 532 | `0x18000b8e9` |  |
| 6 | `0x00000fffffffffff` | 520 | `0x180412432` | 48-bit |
| 7 | `0x00000007ffffffff` | 502 | `0x18041245e` | 48-bit |
| 8 | `0x00003fffffffffff` | 497 | `0x1804137d0` | 48-bit |
| 9 | `0x000fffffffffffff` | 495 | `0x18041d16a` |  |
| 10 | `0x03ffffffffffffff` | 486 | `0x18000e1ab` |  |
| 11 | `0x0000003fffffffff` | 469 | `0x18040fd79` | 48-bit |
| 12 | `0x00000003ffffffff` | 464 | `0x180001661` | 48-bit |
| 13 | `0x0000001fffffffff` | 460 | `0x180003c5d` | 48-bit |
| 14 | `0x0000000fffffffff` | 447 | `0x1804426b4` | 48-bit |
| 15 | `0x3fffffffffffffff` | 442 | `0x18042a782` |  |
| 16 | `0x0fffffffffffffff` | 418 | `0x180008495` |  |
| 17 | `0x00000001ffffffff` | 416 | `0x180428475` | 48-bit |
| 18 | `0x0003ffffffffffff` | 406 | `0x180413cb8` |  |
| 19 | `0x0000007fffffffff` | 391 | `0x180005de7` | 48-bit |
| 20 | `0x000001ffffffffff` | 391 | `0x18041c575` | 48-bit |

Full list: `EVERY_IMM64_bdll.txt`

## adll — top-20 imm64 (by frequency)

| rank | imm64 | occurrences | sample VA | annotation |
|---:|---|---:|---|---|
| 1 | `0x94d049bb133111eb` | 564 | `0x180003747` |  |
| 2 | `0xe0fd9ead98e3533c` | 136 | `0x18007ead1` |  |
| 3 | `0x0000ffffffffffff` | 129 | `0x18000455b` | 48-bit |
| 4 | `0xf4850acda30ce372` | 124 | `0x18007eac3` |  |
| 5 | `0x03ffffffffffffff` | 94 | `0x18000bed5` |  |
| 6 | `0x3fffffffffffffff` | 88 | `0x180015a5c` |  |
| 7 | `0x7aaf198a88a2976f` | 84 | `0x18007ea4c` |  |
| 8 | `0x00ffffffffffffff` | 79 | `0x18005b1e8` |  |
| 9 | `0x2c061c412a5bcdf0` | 78 | `0x18007ea7d` |  |
| 10 | `0x0000001fffffffff` | 74 | `0x180008114` | 48-bit |
| 11 | `0xb4724d21f00cf4f5` | 69 | `0x180078238` |  |
| 12 | `0xc518702f88c867ee` | 69 | `0x18007824b` |  |
| 13 | `0x12cc26c069a68523` | 69 | `0x180078259` |  |
| 14 | `0x43fe0f3b1bb8a6bf` | 69 | `0x18007826e` |  |
| 15 | `0xd84057a40d417ed6` | 69 | `0x18007827c` |  |
| 16 | `0xc9d41e52217a35f7` | 69 | `0x180078296` |  |
| 17 | `0xe711789a12c805fa` | 68 | `0x18007822a` |  |
| 18 | `0xbee74994aaf71868` | 65 | `0x18007ea73` |  |
| 19 | `0x00000001ffffffff` | 64 | `0x18000bee9` | 48-bit |
| 20 | `0x0000000fffffffff` | 63 | `0x18002f598` | 48-bit |

Full list: `EVERY_IMM64_adll.txt`

## eossdk — top-20 imm64 (by frequency)

| rank | imm64 | occurrences | sample VA | annotation |
|---:|---|---:|---|---|
| 1 | `0x7fffffffffffffff` | 4 | `0x1800010dd` |  |
| 2 | `0x20c49ba5e353f7cf` | 1 | `0x1800016bc` |  |
| 3 | `0x5d65707954677241` | 1 | `0x180001fec` |  |

Full list: `EVERY_IMM64_eossdk.txt`

## launcher — top-20 imm64 (by frequency)

| rank | imm64 | occurrences | sample VA | annotation |
|---:|---|---:|---|---|
| 1 | `0x0492492492492492` | 24 | `0x14004d115` |  |
| 2 | `0x0000000100000001` | 19 | `0x14000d120` | 48-bit |
| 3 | `0xb2f4fc0794908cf3` | 18 | `0x14001fc42` |  |
| 4 | `0x7fffffffffffffff` | 17 | `0x140001f39` |  |
| 5 | `0x7ffffffffffffffe` | 11 | `0x1400070fb` |  |
| 6 | `0x038e38e38e38e38e` | 8 | `0x14000f991` |  |
| 7 | `0x07ffffffffffffff` | 7 | `0x14000cde8` |  |
| 8 | `0x0ffffffffffffffe` | 6 | `0x14000ddd3` |  |
| 9 | `0x7fffffffffffffed` | 6 | `0x140011ebb` |  |
| 10 | `0x0555555555555555` | 6 | `0x140053d3a` |  |
| 11 | `0x03ffffffffffffff` | 5 | `0x14000357f` |  |
| 12 | `0x0fffffffffffffff` | 4 | `0x14000dd84` |  |
| 13 | `0x00000001fffffff8` | 4 | `0x14001e2eb` | 48-bit |
| 14 | `0x431bde82d7b634db` | 4 | `0x140020691` |  |
| 15 | `0x02aaaaaaaaaaaaaa` | 3 | `0x140007e9e` |  |
| 16 | `0x8e38e38e38e38e39` | 3 | `0x14001b4ac` |  |
| 17 | `0x6db6db6db6db6db7` | 3 | `0x14001b65f` |  |
| 18 | `0x6d61472063697045` | 3 | `0x140043116` |  |
| 19 | `0x00005c0000000000` | 3 | `0x140049c47` | 48-bit |
| 20 | `0x7ffffffffffffff0` | 2 | `0x140004a4b` |  |

Full list: `EVERY_IMM64_launcher.txt`

