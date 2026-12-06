# EAC Driver Resolver-Site Enumeration

Byte-pattern: `imul reg32, reg32, K32; xor reg32, S32` scan over all exec sections.

- Total resolver sites found: **3343**
- Unique K multipliers: **2835**
- Unique S xor-constants: **2836**
- Unique (K, S) pairs: **2837**

## Section distribution

| section | sites |
|---|---:|
| `.text` | 3315 |
| `` | 28 |

## Top-30 most-frequent (K, S) pairs

| K (imul const) | S (xor const) | occurrences |
|---|---|---:|
| `0xd0c7b254` | `0xbfe862b6` | 28 |
| `0x85f049ea` | `0x9a676c1b` | 26 |
| `0x7317d2b0` | `0x74813138` | 19 |
| `0x35dc` | `0x57ef` | 17 |
| `0xd2f85c54` | `0x1a5fc1b4` | 12 |
| `0xa775b761` | `0x50389ff4` | 10 |
| `0x61cccc0` | `0xac31b6ca` | 8 |
| `0x9f03eaa0` | `0xf3779b81` | 8 |
| `0x328518d` | `0x759727ea` | 7 |
| `0x5222ffa5` | `0x6aa250c5` | 7 |
| `0x5e35` | `0xaab2` | 7 |
| `0xb6918295` | `0x52e43ae2` | 7 |
| `0x33650fdd` | `0xcd26965d` | 7 |
| `0x5f85a5f8` | `0x1bf2b321` | 7 |
| `0xf4dc2118` | `0x7b90276d` | 7 |
| `0xf020271` | `0x1f0d2b69` | 7 |
| `0xd8ab6a2a` | `0xf361d3b8` | 7 |
| `0x4de248d8` | `0x3b5d1c1b` | 6 |
| `0x8147c296` | `0xbba41c61` | 6 |
| `0x67d766c8` | `0x56a5cea2` | 6 |
| `0x35c913f7` | `0x85d0d3d2` | 6 |
| `0xf361a29` | `0x1878eb1f` | 6 |
| `0xab93ce` | `0x5221efeb` | 6 |
| `0x1a8a69ed` | `0x942a5ab9` | 5 |
| `0x89f68833` | `0x59cef3cb` | 5 |
| `0xb549a0e4` | `0xf012813b` | 5 |
| `0x7400a2d5` | `0xcd8237be` | 5 |
| `0x39103d0a` | `0xbebf2a27` | 5 |
| `0x8532478e` | `0xd387dde1` | 5 |
| `0x478521bd` | `0xad78a8b0` | 5 |

## First 50 resolver sites — detailed

| # | VA | section | K | S | pattern |
|---:|---|---|---|---|---|
| 1 | `0x14000aaf5` | `.text` | `0xcfbd0e71` | `0xc3355c41` | `ebx, r14d, 0xcfbd0e71; ebx, 0xc3355c41` |
| 2 | `0x14000ad24` | `.text` | `0x26146284` | `0x8d2fa101` | `ecx, r14d, 0x26146284; ecx, 0x8d2fa101` |
| 3 | `0x14000ad5a` | `.text` | `0x495c6179` | `0x2447e1bf` | `eax, r14d, 0x495c6179; eax, 0x2447e1bf` |
| 4 | `0x14000bc18` | `.text` | `0x57ef6fbd` | `0x4e336891` | `ecx, edi, 0x57ef6fbd; ecx, 0x4e336891` |
| 5 | `0x14000bd6e` | `.text` | `0x3773ca3e` | `0xc225333` | `edx, edi, 0x3773ca3e; edx, 0xc225333` |
| 6 | `0x14000bdb6` | `.text` | `0xa4cedf56` | `0x88b9a304` | `eax, edi, 0xa4cedf56; eax, 0x88b9a304` |
| 7 | `0x14000be38` | `.text` | `0x7317d2b0` | `0x74813138` | `eax, edi, 0x7317d2b0; eax, 0x74813138` |
| 8 | `0x14000beae` | `.text` | `0x7317d2b0` | `0x74813138` | `eax, edi, 0x7317d2b0; eax, 0x74813138` |
| 9 | `0x14000bf20` | `.text` | `0x7317d2b0` | `0x74813138` | `eax, edi, 0x7317d2b0; eax, 0x74813138` |
| 10 | `0x14000bfaa` | `.text` | `0x4de248d8` | `0x3b5d1c1b` | `eax, dword ptr [rip - 0x38970000], 0x4de248d8; eax, 0x3b5d1c1b` |
| 11 | `0x14000c0c6` | `.text` | `0x85f049ea` | `0x9a676c1b` | `eax, edi, 0x85f049ea; eax, 0x9a676c1b` |
| 12 | `0x14000c138` | `.text` | `0x7317d2b0` | `0x74813138` | `eax, edi, 0x7317d2b0; eax, 0x74813138` |
| 13 | `0x14000c146` | `.text` | `0x8147c296` | `0xbba41c61` | `eax, edi, 0x8147c296; eax, 0xbba41c61` |
| 14 | `0x14000c187` | `.text` | `0x7317d2b0` | `0x74813138` | `ecx, edi, 0x7317d2b0; ecx, 0x74813138` |
| 15 | `0x14000c19c` | `.text` | `0x640bfe56` | `0x4c280a39` | `ebx, edi, 0x640bfe56; r11d, 0x4c280a39` |
| 16 | `0x14000c1bf` | `.text` | `0x328518d` | `0x759727ea` | `edx, edi, 0x328518d; edx, 0x759727ea` |
| 17 | `0x14000c1f6` | `.text` | `0x5a668e6e` | `0xfd52e35a` | `eax, edi, 0x5a668e6e; eax, 0xfd52e35a` |
| 18 | `0x14000c202` | `.text` | `0x85f049ea` | `0x9a676c1b` | `esi, edi, 0x85f049ea; r14d, 0x9a676c1b` |
| 19 | `0x14000c21c` | `.text` | `0xd0c7b254` | `0xbfe862b6` | `eax, edi, 0xd0c7b254; eax, 0xbfe862b6` |
| 20 | `0x14000c227` | `.text` | `0x1a8a69ed` | `0x942a5ab9` | `ecx, edi, 0x1a8a69ed; ecx, 0x942a5ab9` |
| 21 | `0x14000c233` | `.text` | `0x85f049ea` | `0x9a676c1b` | `edx, edi, 0x85f049ea; edx, 0x9a676c1b` |
| 22 | `0x14000c251` | `.text` | `0x4de248d8` | `0x3b5d1c1b` | `eax, edi, 0x4de248d8; eax, 0x3b5d1c1b` |
| 23 | `0x14000c2bc` | `.text` | `0x7317d2b0` | `0x74813138` | `eax, edi, 0x7317d2b0; eax, 0x74813138` |
| 24 | `0x14000c2e1` | `.text` | `0x5222ffa5` | `0x6aa250c5` | `eax, edi, 0x5222ffa5; eax, 0x6aa250c5` |
| 25 | `0x14000c357` | `.text` | `0xd0c7b254` | `0xbfe862b6` | `eax, edi, 0xd0c7b254; eax, 0xbfe862b6` |
| 26 | `0x14000c362` | `.text` | `0x85f049ea` | `0x9a676c1b` | `ecx, edi, 0x85f049ea; ecx, 0x9a676c1b` |
| 27 | `0x14000c36e` | `.text` | `0x1a8a69ed` | `0x942a5ab9` | `edx, edi, 0x1a8a69ed; edx, 0x942a5ab9` |
| 28 | `0x14000c3a6` | `.text` | `0x596795f7` | `0x84121a00` | `edx, edi, 0x596795f7; edx, 0x84121a00` |
| 29 | `0x14000c3bc` | `.text` | `0xa8f38e15` | `0x1d934f2d` | `edx, edi, 0xa8f38e15; r10d, 0x1d934f2d` |
| 30 | `0x14000c3e2` | `.text` | `0x5a668e6e` | `0xfd52e35a` | `eax, edi, 0x5a668e6e; eax, 0xfd52e35a` |
| 31 | `0x14000c3ee` | `.text` | `0x85f049ea` | `0x9a676c1b` | `esi, edi, 0x85f049ea; r14d, 0x9a676c1b` |
| 32 | `0x14000c431` | `.text` | `0x85f049ea` | `0x9a676c1b` | `eax, edi, 0x85f049ea; eax, 0x9a676c1b` |
| 33 | `0x14000c479` | `.text` | `0xd0c7b254` | `0xbfe862b6` | `eax, edi, 0xd0c7b254; eax, 0xbfe862b6` |
| 34 | `0x14000c484` | `.text` | `0x3c8a1f37` | `0x80e389ba` | `ecx, edi, 0x3c8a1f37; ecx, 0x80e389ba` |
| 35 | `0x14000c492` | `.text` | `0xd0c7b254` | `0xbfe862b6` | `eax, edi, 0xd0c7b254; eax, 0xbfe862b6` |
| 36 | `0x14000c49d` | `.text` | `0x3bc78c01` | `0xb1348999` | `ecx, edi, 0x3bc78c01; ecx, 0xb1348999` |
| 37 | `0x14000c4a9` | `.text` | `0x1a8a69ed` | `0x942a5ab9` | `edx, edi, 0x1a8a69ed; edx, 0x942a5ab9` |
| 38 | `0x14000c4b6` | `.text` | `0x85f049ea` | `0x9a676c1b` | `ecx, edi, 0x85f049ea; r9d, 0x9a676c1b` |
| 39 | `0x14000c4f4` | `.text` | `0xa4cedf56` | `0x88b9a304` | `eax, edi, 0xa4cedf56; eax, 0x88b9a304` |
| 40 | `0x14000c52c` | `.text` | `0x6efdb915` | `0x7749eda` | `edx, edi, 0x6efdb915; edx, 0x7749eda` |
| 41 | `0x14000c569` | `.text` | `0xd0c7b254` | `0xbfe862b6` | `eax, edi, 0xd0c7b254; eax, 0xbfe862b6` |
| 42 | `0x14000c574` | `.text` | `0x111d1d78` | `0x969ee3be` | `ecx, edi, 0x111d1d78; ecx, 0x969ee3be` |
| 43 | `0x14000c585` | `.text` | `0x6efdb915` | `0x7749eda` | `edx, edi, 0x6efdb915; edx, 0x7749eda` |
| 44 | `0x14000c5c2` | `.text` | `0xd0c7b254` | `0xbfe862b6` | `eax, edi, 0xd0c7b254; eax, 0xbfe862b6` |
| 45 | `0x14000c5cd` | `.text` | `0x6f86ba54` | `0xfddd2a9d` | `ecx, edi, 0x6f86ba54; ecx, 0xfddd2a9d` |
| 46 | `0x14000c620` | `.text` | `0x52cf67c0` | `0xc792b9f5` | `eax, edi, 0x52cf67c0; eax, 0xc792b9f5` |
| 47 | `0x14000c698` | `.text` | `0xd0c7b254` | `0xbfe862b6` | `eax, edi, 0xd0c7b254; eax, 0xbfe862b6` |
| 48 | `0x14000c6a3` | `.text` | `0xb066c36d` | `0x5a95d2e3` | `ecx, edi, 0xb066c36d; ecx, 0x5a95d2e3` |
| 49 | `0x14000c6b4` | `.text` | `0x6add1f17` | `0x1d52d296` | `eax, edi, 0x6add1f17; eax, 0x1d52d296` |
| 50 | `0x14000c6bf` | `.text` | `0xd0c7b254` | `0xbfe862b6` | `ecx, edi, 0xd0c7b254; ecx, 0xbfe862b6` |

