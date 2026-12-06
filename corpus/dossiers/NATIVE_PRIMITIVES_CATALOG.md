# EAC Native-Primitive Catalog — Full Population

Generated: 2026-11-23 12:29:03

Capstone linear-sweep + byte-needle secondary pass over every executable section of every EAC PE.  For each hardware-sensitive mnemonic (CPUID / RDMSR / SIDT / SGDT / RDTSC / XGETBV / IN / OUT / SYSCALL / SWAPGS / VMCALL / HLT / UD2 / INVD / WBINVD / etc.), every single byte-decoded instance is listed below.

Instances are split into:

- **DOCUMENTED** — this VA is cited in `EAC_COMPLETE_DETECTION_MAP.md` or a `DETECTION_<category>.md` dossier.
- **UNDOCUMENTED** — the dossier didn't name this site.  Each one widens the detection surface.

## Totals across all binaries

| mnemonic | total | documented | undocumented |
|---|---:|---:|---:|
| `int3` | 11949 | 0 | 11949 |
| `rdtsc` | 1049 | 0 | 1049 |
| `wbinvd` | 912 | 0 | 912 |
| `rdpmc` | 583 | 0 | 583 |
| `syscall` | 443 | 214 | 229 |
| `cpuid` | 320 | 15 | 305 |
| `invd` | 269 | 0 | 269 |
| `wrmsr` | 246 | 0 | 246 |
| `int` | 192 | 0 | 192 |
| `rdmsr` | 190 | 2 | 188 |
| `sysret` | 182 | 0 | 182 |
| `xgetbv` | 51 | 0 | 51 |
| `swapgs` | 15 | 0 | 15 |
| `ud2` | 12 | 0 | 12 |
| `out` | 8 | 0 | 8 |
| `invlpg` | 6 | 0 | 6 |
| `in` | 5 | 0 | 5 |
| `sidt` | 5 | 0 | 5 |
| `xsetbv` | 3 | 0 | 3 |
| `arpl` | 2 | 0 | 2 |
| `sgdt` | 1 | 0 | 1 |
| **TOTAL** | **16443** | **231** | **16212** |

## Per-binary matrix

| binary | `arpl` | `cpuid` | `in` | `int` | `int3` | `invd` | `invlpg` | `out` | `rdmsr` | `rdpmc` | `rdtsc` | `sgdt` | `sidt` | `swapgs` | `syscall` | `sysret` | `ud2` | `wbinvd` | `wrmsr` | `xgetbv` | `xsetbv` | total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| adll | · | 15 | 1 | 2 | 347 | 14 | · | · | 7 | 11 | 15 | · | · | · | 8 | 11 | · | 11 | 7 | 2 | · | **451** |
| bdll | · | 62 | · | 40 | 41 | 78 | · | · | 54 | 39 | 322 | · | · | 5 | 237 | 43 | · | 269 | 52 | 5 | · | **1247** |
| driver | · | 130 | 4 | 149 | 1157 | 95 | 6 | 7 | 105 | 82 | 608 | 1 | 5 | 5 | 115 | 87 | · | 579 | 134 | 22 | 3 | **3294** |
| eossdk | · | 86 | · | · | 145 | 69 | · | · | 23 | 390 | 67 | · | · | · | 37 | 31 | 10 | 37 | 36 | 17 | · | **948** |
| launcher | · | 19 | · | · | 5468 | 13 | · | · | · | 54 | 28 | · | · | · | 20 | 6 | 1 | 13 | 17 | 3 | · | **5642** |
| svc | 2 | 8 | · | 1 | 4791 | · | · | 1 | 1 | 7 | 9 | · | · | 5 | 26 | 4 | 1 | 3 | · | 2 | · | **4861** |

## adll — 451 hits

### `cpuid` — 15 sites (0 documented / 15 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180057014` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18008975a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180089769` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800a2342` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800b2dbc` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800c88b8` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800c88da` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800c895c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800c8981` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800c8991` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800deb09` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800deb60` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800dec55` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1822f9069` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1822fc01c` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |

### `in` — 1 sites (0 documented / 1 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180050db0` | `..text` | ⚠ **UNDOC** | `e548` | `in eax, 0x48` |

### `int` — 2 sites (0 documented / 2 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18005cc45` | `..text` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x18005cd02` | `..text` | ⚠ **UNDOC** | `cd29` | `int 0x29` |

### `int3` — 347 sites (0 documented / 347 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800012d1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012d2` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012d3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012d4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012d5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012d6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012d7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012d8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012d9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012da` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012db` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012dc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012dd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012de` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800012df` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000151a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000151b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000151c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000151d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000151e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000151f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000171a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000171b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000171c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000171d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000171e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000171f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019ab` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019ac` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019ad` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019ae` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019af` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b0` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b2` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019b9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019ba` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019bb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019bc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019bd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019be` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800019bf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001c9c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001c9d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001c9e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001c9f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f89` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f8a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f8b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f8c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f8d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f8e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f8f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f90` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f91` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f92` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f93` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f94` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f95` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f96` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f97` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f98` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f99` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f9a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f9b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f9c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f9d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f9e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001f9f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024ed` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024ee` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024ef` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f0` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f2` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024f9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024fa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024fb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024fc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024fd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024fe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800024ff` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002a79` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002a7a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002a7b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002a7c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002a7d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002a7e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002a7f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002ff7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002ff8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002ff9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002ffa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002ffb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002ffc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002ffd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002ffe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002fff` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180003255` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180003256` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180003257` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180003258` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180003259` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000325a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000325b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000325c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000325d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000325e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000325f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034b6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034b7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034b8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034b9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034ba` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034bb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034bc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034bd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034be` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800034bf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180003967` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180003a6f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180003b1b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800046e7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180004d69` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180004db3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180004df7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180004ef7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000563d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800057b9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180005d0b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180005fe1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180006257` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007257` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007575` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007743` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000b657` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000be59` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000c00b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000c0eb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000c0ef` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000c1fd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000c42f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000d565` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000f949` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000fe47` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000ff67` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180010029` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180010149` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180010447` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180010703` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18001079b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180010a43` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180010a87` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180010bf5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180010e5d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800114c7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180011839` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180011ebd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800126e5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180018c8f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18001a8b5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18001ac3d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002bba7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002be95` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002bfcd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002c311` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002c911` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002d08f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002ddb1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002ddb3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002df17` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002e0d3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002e385` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002e643` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18002e83f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180034c93` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003b35b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003b705` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003b85b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003bbd5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003c675` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003cc03` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003e7b3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003e8fd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18003ea2f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180046f37` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180046f87` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180047007` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |

_(…+147 more; truncated for readability)_

### `invd` — 14 sites (0 documented / 14 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18007a895` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18007ef10` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18007f0f6` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18007f11c` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18007f39b` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18007f3ca` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18007f4bf` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18009d6fd` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1822212b2` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1822212da` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1822212df` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1822212e4` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x182229e21` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x182278bca` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |

### `rdmsr` — 7 sites (0 documented / 7 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800752c7` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180075564` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180075668` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18008f044` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18223410c` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18226a514` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1822bf9d3` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |

### `rdpmc` — 11 sites (0 documented / 11 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800204a9` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18002068c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18002558d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1800d87ac` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1800dec03` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x182247d03` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18224d711` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18226a13c` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x182288a1f` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18228e556` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1822aef76` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |

### `rdtsc` — 15 sites (0 documented / 15 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18000ef14` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18000f888` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18002b14d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18002b19a` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18002b1b1` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18005c1a6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18005c3a0` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180098e78` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1800ac438` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1800c3d00` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1800c7fb9` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18223f739` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x182243dd0` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1822948db` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1822a5e49` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |

### `syscall` — 8 sites (0 documented / 8 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800197f2` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18006b66d` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1800978bd` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18009790b` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x180097c97` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1800aae88` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1800acf80` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18229d77f` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |

### `sysret` — 11 sites (0 documented / 11 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180012e47` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180014d23` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18005bf11` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18008cd07` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18008cd74` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18008cdef` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x182220e61` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x182223b5b` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x182259808` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18225e752` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18229a74c` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |

### `wbinvd` — 11 sites (0 documented / 11 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18002f512` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18004ebc5` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18006a464` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18006a4f0` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18006ccb7` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1800b1452` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x182224676` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18224f559` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18229fced` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1822d4053` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1822f7582` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |

### `wrmsr` — 7 sites (0 documented / 7 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180037be0` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1800628c1` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18008f12c` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1800a2365` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1822fc223` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1822fc252` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1822fcf27` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |

### `xgetbv` — 2 sites (0 documented / 2 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800c89ed` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1800dec06` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |

## bdll — 1247 hits

### `cpuid` — 62 sites (0 documented / 62 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18000828a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18000bd70` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180020ad5` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18005b2ff` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180069e6f` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800a0d39` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800d4c4a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800e2480` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18010865f` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18012d985` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180157013` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1801571c1` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1801ee6df` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1801f8485` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18022b998` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18022b9ba` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18022ba3c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18022ba61` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18022ba71` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1802339d5` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180233a0f` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180233a2e` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18023a0f1` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18023a0fd` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18023a159` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18039716a` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18039d15a` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1803d9e52` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1803dcb97` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1803ec166` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180404937` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180436193` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1804dbe52` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18056d90f` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18057523d` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1805762c9` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180734954` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180762f90` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1808048d8` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1808048ec` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18096cb42` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180a492a5` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180a5c2fd` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180a93a5f` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180b1ffdb` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180b682e3` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180b809c1` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180bc6b91` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180d06ee6` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180d32ed2` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181082c29` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18108dd4d` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18109120f` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1810b2962` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1810c7a38` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18119437a` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18124b084` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181310323` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181334b9c` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181394950` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1814f6d02` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1815445fd` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |

### `int` — 40 sites (0 documented / 40 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180008cec` | `..text` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x180393fc6` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x18039b8d0` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803a2671` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803a49bc` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803a69c9` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803a8951` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803ac494` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803acc70` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803b7770` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803b8818` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803b9950` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803baeb6` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803bef29` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803beff9` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803c01aa` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803c718d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803cee3e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803d5243` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803d6f02` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803da363` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803df87b` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803e301e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803e8ec1` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803ea303` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803efbf2` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803f84e5` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803f8d2f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803f9eaa` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803fb15f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803fb53b` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803fc923` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1803fdb54` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x180400314` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x180403623` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x180404d47` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x18040669a` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x180406a1e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x18040c029` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x18040c976` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |

### `int3` — 41 sites (0 documented / 41 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800011e5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001341` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800014b5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001927` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180002e69` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180005bb7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180005cdb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180006507` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180006725` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180006a23` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007861` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007c1d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f56` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f57` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f58` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f59` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f5a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f5b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f5c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f5d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f5e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180007f5f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000827d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000827f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180008603` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180008fb5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000925b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000a9ed` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000a9f1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000b465` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000b55b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000bae7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000bcf9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000d5e1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000d9c1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000dd13` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000e5b9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000e773` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000e93f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000f057` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000f4d9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |

### `invd` — 78 sites (0 documented / 78 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180042d2b` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18006703d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1800c7836` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1801a58d6` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1803f0e7b` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180404805` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1804976c9` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180526095` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18053d32e` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1805d59b0` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1805e2fde` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180603dd0` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180636c28` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18075b8bd` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1807ce13b` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18083ef90` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180904f5d` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180948cdb` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18095a140` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18098c31b` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1809e7f90` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1809fae61` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180a2913e` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180a693c4` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180a8504d` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180a85bf5` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180a86833` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180a8748c` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180ab2526` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180af6180` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180b15eee` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180b3166f` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180c14835` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180cc16b2` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180cfcebe` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180d010bd` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180d45262` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180d99356` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180e2076b` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180e900e4` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180ea02d8` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180f28ea2` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180fbaba7` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180fc35ce` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180ff0169` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18110ba86` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18112515f` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181199932` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1812a2359` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1812e00e4` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18130ac15` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181313356` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18132cdcf` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181356c0a` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181384510` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18138517c` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181385be9` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1813868e9` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181389df3` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1813a4697` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1813ee23d` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1813ef014` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1813efc6a` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1813efdb9` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1813f0938` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1813fc0a6` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18144651c` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1814a711f` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1815bc300` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1815bd102` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1815bde2f` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1815bdf67` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1815cbf81` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18161a791` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181666f61` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1816f531e` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18175e668` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18177d6e3` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |

### `rdmsr` — 54 sites (0 documented / 54 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180013e69` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180039163` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18003958a` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18007fb34` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18009ffb8` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1800ac3db` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1800d003f` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1800e9321` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1800fee5a` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18017e5ed` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18019591a` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1801959a2` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180195a1d` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1801b67e7` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1803add24` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1803b992e` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180446bb7` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1805ad416` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1806168f3` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1806380fa` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1807358b1` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180756cd8` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18078f7f8` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18078fa99` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1807ed94c` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180866e60` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18087fb8f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18091a404` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1809a7eac` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180a78358` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180ac22b8` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180c0e065` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180d52d9c` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180d8824d` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180dc75ce` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180e139e7` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180e27f2a` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180e932bf` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180ed3e3b` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180f16fdb` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180f7c050` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1810b0720` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18118cf42` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1811dda55` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18126018a` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x181310334` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1813a46b8` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x181465600` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1814a9de5` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x181504029` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18150db69` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x181700525` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1817211cf` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18172c5ec` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |

### `rdpmc` — 39 sites (0 documented / 39 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18021eb91` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180235535` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18025fd0d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1803c3ad4` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1803f38d5` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180475ff5` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1804df4ca` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18050537c` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1805066bb` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18056580c` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180572fc2` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1806f9d05` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18078aeac` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1807c10c7` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1807c31b6` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180828803` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180848aad` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180848ac7` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1809633f7` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1809d2ade` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1809d2be9` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1809db77d` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a22fa7` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b390ef` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c503a9` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ce6100` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180e1378c` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18106ab40` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18109a72a` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810b3335` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811e0e32` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1812549df` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181260f89` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1812e4d35` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1812e4d48` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18133a4de` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1815f45d3` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181640350` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1816f88b9` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |

### `rdtsc` — 322 sites (0 documented / 322 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800048dc` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1800141c1` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18001421b` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180014231` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180029fe2` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18002ba3e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18002cd3f` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18003da57` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18009649e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1800a00e4` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1800c868e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1800edeae` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1800ff8df` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180101fac` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18011c0a2` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18011c1c5` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180124be8` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1801270e4` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18012988d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1801309c5` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180149cf6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180149ef0` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180164d2d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18017330e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18017338e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180173414` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180173678` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1801915e5` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18019d957` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1801b790c` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1801cebb7` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180392c95` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803b2826` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803cde29` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803ecf26` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803f5ff9` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18041a926` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18042b3b8` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180431d9a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18043d57a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180454e09` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18045523f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180469af6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18046dab9` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18046e344` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1804c97d7` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1804cbc6e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1804e5d00` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1804f19da` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18050482e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18051ccfb` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18052ed54` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18056079e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180576a50` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805776de` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18058f410` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805ad94a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805aeb70` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805b79b5` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805cfba8` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805d8b00` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805dadfc` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805e7da5` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1805f1c6d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180620d5a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180622253` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180636418` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18064eaac` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18065b7fb` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180665534` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806826a6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806bbbb1` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806c0256` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806c3a4f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806d70e7` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806db199` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806fb869` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806fb880` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18072a29a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18072bf33` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18072c76c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18072ca65` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18074c573` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18076ac54` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180783b14` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18079cf3c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18079ecfe` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1807bd28c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1807bd5c5` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1807c795f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1807d4295` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1807ef44f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1807f45d0` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180815ab6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180845121` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180854bba` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18085b376` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18085daf3` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18085f69b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180866046` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180867a4f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180869574` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1808835ca` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180884816` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180885552` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180895762` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18089ae66` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1808a704e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1808e1c4c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1808ede99` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1808f1b8e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1808f2151` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1808f6316` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1808fac9e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180921c6d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18098475c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180994963` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809a0015` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809a05af` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809a0611` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809ab37e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809b7bc3` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809b7e21` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809d7610` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809d80ab` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809f60e0` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809f6262` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809f6c57` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a019e6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a13b80` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a165c9` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a1d91f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a2ea10` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a335fd` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a7a2ed` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180aa859b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180abade1` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180ae2bdb` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180af1073` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b079b6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b08067` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b0e073` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b2af8b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b2ca4d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b3a258` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b3b814` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b3e090` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b6a3da` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b6c414` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b6c7d6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b84795` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180b97b4a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180bbed6c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180bc45d2` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180bea17b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180bfa6ec` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c155b3` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c16b76` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c17272` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c1752a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c34bc1` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c38d17` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c5b2f9` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c6ad5f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c79a66` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c7ebab` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c8c449` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180ca2325` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180ca5c94` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180ca6bbc` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180cc3883` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180cdd456` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180ce3dec` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180cf05bf` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180cf7b5a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180cf953a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180cf9574` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180cf9842` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180cfaaf6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180d0162d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180d0a697` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180d0a962` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180d1a23e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180d20682` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180d22043` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180d65c41` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180d65cbd` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180da2a8b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180dc7f80` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180dc8592` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180dc8603` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180dca13c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180dd7541` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180df8ee0` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180e0b55f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180e34408` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180e36ad7` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180e3be7a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180e4dec6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180e6fb67` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |

_(…+122 more; truncated for readability)_

### `swapgs` — 5 sites (0 documented / 5 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18002cced` | `..text` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x1808ed92e` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x18098263d` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x180f7fbb2` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x181549393` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |

### `syscall` — 237 sites (214 documented / 23 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18001916b` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800272f7` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180027410` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180027578` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180029638` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18003bb0d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18003bb15` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800438c9` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180043979` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180043ede` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800441fa` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800443da` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180074cba` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008db82` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008dc36` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008dd0b` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008dde6` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008de9d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008e649` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008e768` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008f219` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008f334` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008f44f` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008f56c` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008f6d9` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008f7f6` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008f913` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18008fa31` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800a9986` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800c6bc4` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800cca6f` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800cd4b4` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1800f47b2` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801099d5` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180126bad` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180177d15` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019770a` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801979b3` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180198c07` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180198d75` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180199367` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019941f` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801999a1` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180199c61` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180199f86` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019a4e0` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019a5ab` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019a653` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019a9f7` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019ab61` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019ac0e` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019adde` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019b031` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019b620` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019b959` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019bca8` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019bedb` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019c106` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019c1af` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019c4fd` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019c6cc` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019ccaa` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019d01d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019d2bd` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019d441` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019d5e3` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019d81d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019d98d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019db10` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019e488` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019e568` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019ed4f` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18019f321` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a1fad` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a216c` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a24c1` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a27f5` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a2c3f` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a2e36` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a31b3` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a34db` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801a362f` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801ab3fe` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801ab8e3` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801ab98c` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801aba20` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801abb5a` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801ac06d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801bb42b` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801bce06` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801cf3df` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801dbf3d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801f63bd` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801f7187` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1801fe15d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180212b90` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180212d2a` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180212ec4` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180213036` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x1802131a8` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18021338d` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180217932` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180217aca` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x18022091c` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180223651` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180240ff0` | `..text` | ✓ doc | `0f05` | `syscall ` |
| `0x180390dcd` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180391758` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180391d87` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180394794` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180394e67` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180395583` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180396368` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18039703c` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180398377` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18039c0e1` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18039c5c8` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18039cd07` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18039d278` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18039db45` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18039ffbd` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803a1578` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803a2f54` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803a4a11` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803a5bed` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803a7584` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803a9589` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803aa089` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803ab17a` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803ac720` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803ae5c9` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803aeca6` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b0542` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b07a0` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b5f68` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b6ff9` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b7bb1` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b8a87` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b96bd` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b9a15` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803b9d77` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803ba07f` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803bbd9e` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803bdcbe` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803be9cd` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803bea88` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803bed54` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803c0b55` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803c0d87` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803c11ef` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803c2d55` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803c7d15` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803c7ff6` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803cdd20` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803cdf72` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803cfbd1` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803d0b0a` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803d1c03` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803d2c64` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803d547a` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803d6092` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803d952c` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803dacbb` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803e3742` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803e46ea` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803e7a2e` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803e8083` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803e849b` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803ec06b` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803ecead` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803ef726` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803f097d` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803f179a` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803f48a2` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803f4f26` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803f4f52` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803f64f4` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803f7a57` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803f979d` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1803fb340` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18040006a` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180400466` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180400535` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180404021` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180404e1a` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180405035` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180408260` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x180409462` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18040a61c` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18040b5ca` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18040b91d` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18043eb9a` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18045b8cd` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1804ae5b2` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1804c56aa` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1804d9e6b` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1804de11c` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x18057d665` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1805b0658` | `.` | ✓ doc | `0f05` | `syscall ` |
| `0x1805f55cc` | `.` | ✓ doc | `0f05` | `syscall ` |

_(…+37 more; truncated for readability)_

### `sysret` — 43 sites (0 documented / 43 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800843af` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180123dba` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1801d445f` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1801f35e4` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1802302a0` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1803a363b` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1803f6750` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18045a1a7` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1804cc7b2` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1805c84b4` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1805d6a19` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18066b30d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1807515df` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1807729b0` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180804448` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18083b122` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180846b08` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1809ab5bc` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1809be17d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180a126d5` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180a7c526` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180c5b402` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cf28ba` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180e42817` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180e4b516` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180ee7ec2` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180ffe153` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18108527c` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18113be82` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181152fda` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181152ff1` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181245314` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18129f113` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18130c6d5` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181361408` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18136141c` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181588295` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1815abe75` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1815f2fab` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1815f3660` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181694402` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1817634c7` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18177b350` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |

### `wbinvd` — 269 sites (0 documented / 269 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180041b49` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18009ed04` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1800cd814` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1800d6bb3` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1800f51a2` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18013023c` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18017228c` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1801ddb7d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180200ffa` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180239bcb` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1803acf45` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1803b0ba0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1803b5c11` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1804284e8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180431893` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180431b66` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180431db6` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180432c90` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1804400f1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1804529f1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180454d17` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18045aec4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18045aeda` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18045cea0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18046901f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180479fed` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18048543f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180499b43` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1804a4bbc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1804c2adc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18051c4a6` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180529d30` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18052d891` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180560712` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180560c5c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1805667fb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180567be7` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180576acb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18057c13e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18059dd20` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1805a45b8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1805d6bb1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1805e63ed` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1805e68a0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1805e7dbd` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1805fb260` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1805fdaf8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180636438` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180636ac5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180636da0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18064675a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806656de` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806b4851` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806b9cb9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806b9f76` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806ba490` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806bad39` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806bb955` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806bff29` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806db543` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806f1813` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806f5070` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18070f2fa` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18072a1b7` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180744910` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18076287e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18076aa88` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180788f17` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1807ad62a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1807ae4d9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1807bc6a2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1807fc85d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18082584d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180832889` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180841f07` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180845396` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180845545` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18084576c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180845817` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18085414b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18085ac83` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18085b0b5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18085b151` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18085b391` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18085b430` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180865d3e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180865fe1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180876391` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1808769f1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18088329a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18088355b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180883649` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18088391c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180895657` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1808956cf` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1808bd416` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1808edeb5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1808edf56` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180908021` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180938b0e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18093f641` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1809579be` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1809739e7` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18097459e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18097b4a5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1809a00a9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1809d1d72` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1809d219a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1809fe14c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180a165ee` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180a4272c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180a506c4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180aa7b6e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180ab76f6` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180ae9a5b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180b29c63` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180b3579d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180b5c668` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180b7fc45` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180b80204` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180b99a7b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180ba0bc1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180bbf2a1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180bd5f97` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180bf1fcb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180bf4763` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180bf9afc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180bfa707` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180c16ba5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180c71dcb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180c7ea43` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180c9fd54` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180ca57e5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180cab2c3` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180cf7771` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180cfc154` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180d47daf` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180d5f6cd` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180d7b387` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180d9ed7a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180dced58` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180dd3887` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180df162c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180df70bc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180df7589` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180df8452` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180e5dc1d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180e69f89` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180e8ff8b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180eb359d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180ee9a2a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180f1905a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180f2bcc1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180f2bf7c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180f2c1f5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180f4bbfc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180f611a3` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180f83b54` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180fa82c9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180fc82c8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181018b35` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18101b886` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18101b9a6` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18101c0ce` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181061b54` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181066af8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18108bbc7` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18108d234` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181097a19` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1810a7a06` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1810bad99` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1810c1556` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1810efc6b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1810f152d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181118ff0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18111b11b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18111b2cd` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18112b950` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18112ca3c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1811590d1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18115dcb5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18116def5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1811833e8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18118d49a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181195c71` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1811960ab` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181196149` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1811963c4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1811d6387` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1811eb5bc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1811fae34` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18120c55b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18122c317` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18124b92e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181256ba9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18126e95b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18128b665` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18128bb22` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18128bcd8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1812cb55b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |

_(…+69 more; truncated for readability)_

### `wrmsr` — 52 sites (0 documented / 52 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18000df5d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18005037e` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1800673c5` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180067941` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180068da7` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18008ca85` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18009ec9d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1800a219f` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1800cbde7` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1800fd303` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18010e845` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18016ca62` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180177bec` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180213953` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1803c522c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18040a3a9` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1804d7244` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1804f215a` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180520fe1` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18056207c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1805990d6` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1805d9819` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fdd4c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18090ae9d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18091008c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180a18287` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180a20c48` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180aec889` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180bf561a` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180cd3b27` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180d7d274` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180d9c7f1` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1810986f1` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1810a29cf` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1810b23b4` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1810c4733` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181105967` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18113af1a` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181188ca9` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18119cd75` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18129766d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18130e3e1` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181432dd5` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181455b8b` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18151301a` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181594cd3` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18164f13d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181676b26` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1816ba68c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1816eb124` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18172a551` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18173a23d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |

### `xgetbv` — 5 sites (0 documented / 5 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18022bacd` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18023a127` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1804fbb2b` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18062217b` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x180af24ba` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |

## driver — 3294 hits

### `cpuid` — 130 sites (1 documented / 129 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14000fd37` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140013ada` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14001b1f9` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14004609a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140052120` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140078104` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14007ab80` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140090439` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14009b720` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1400c2738` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1400c9f6c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1400cbaf1` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14017387a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140197312` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1401b80e4` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1401c8df2` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1401efefe` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14024244c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140242c6b` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1402434b8` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1402455f1` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14025bc26` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14025bc56` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14025c019` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14027201a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140272029` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14027207a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140272109` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140272160` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140272255` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14038771e` | `.` | ✓ doc | `0fa2` | `cpuid ` |
| `0x14039cc10` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403b8a99` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403ddc45` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403e410c` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403e5e21` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403e7ad6` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403e919d` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403ef724` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403ef93f` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403f4c2f` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403f7212` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403fbf55` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403fe812` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1403ffc31` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1404022dc` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14040d7ea` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1404352d3` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14043c965` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14043db4a` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14044a53d` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14044dd39` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14045d8f9` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140467d2a` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14047070e` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140471b2d` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140472d8b` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14047702e` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14047cfa7` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14048df0a` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140490be8` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14049abed` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1404aec5a` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14056cfb3` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140627b75` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14073259f` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140750186` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140798d04` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140943033` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140e17249` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140f0d940` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141053dcf` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1411007e6` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141106f85` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14111fed2` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1411c89c2` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1411d2e9d` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14120c7f4` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141242d71` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1412aaa43` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141420656` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14146ce71` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14152c4df` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141538317` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14153fe98` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1415c31df` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141739b33` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141779a2d` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1417f9554` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141972957` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14198271c` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141a76ff4` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141a9417f` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141aacf18` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141afe3c4` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141bcbd16` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141c7ddf9` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141cb9089` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141d72638` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141de35e2` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x141fedbdc` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1420a856b` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1420aaa73` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14214eaf5` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14217a569` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1421c8c0c` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1421f8dec` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1422cdb80` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1422fdb99` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x142307eaa` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1423cb7bb` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1424bb277` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1424c2fa5` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x142542e3c` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14255957a` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14259844b` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1426a1b27` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14275c92b` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1427b816e` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1427e9cb9` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1427e9cd0` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1428c08ae` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x142938084` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1429471c4` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14297b4f1` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14298e365` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x142a0d672` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x142a4a7d0` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x142af5ba9` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x142be2d69` | `.` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |

### `in` — 4 sites (0 documented / 4 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1403850cf` | `.` | ⚠ **UNDOC** | `e403` | `in al, 3` |
| `0x1403a50bc` | `.` | ⚠ **UNDOC** | `ec` | `in al, dx` |
| `0x1403e9175` | `.` | ⚠ **UNDOC** | `ec` | `in al, dx` |
| `0x140433af5` | `.` | ⚠ **UNDOC** | `66ed` | `in ax, dx` |

### `int` — 149 sites (0 documented / 149 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14038d05f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14038d5b3` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14038d9df` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14038ffa5` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140395143` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14039f6da` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403a82c0` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403aa895` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ab824` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403abab3` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ac960` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403acf92` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ad21d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ae6b6` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403aefd7` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403afd7d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403aff4d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403b0ed9` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403b1e8e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403b2c2f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403b8212` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403bacc5` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403bcfe7` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403befb1` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403bf632` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403c0989` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403c1914` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403c317e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403c64fa` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403c8608` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403cb6d9` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ce187` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ce453` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403d01be` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403d302f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403d48db` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403d528d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403d7330` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403d74f5` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403da87b` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403db82f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403dc046` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403e0d1d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403e218e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403e479f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403e8d51` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403e9081` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403e90d8` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ebf10` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ec2a0` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ee974` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ef42e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403f4c83` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403f61ce` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403fa6bc` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403fb70b` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403fb945` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403fba18` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ff274` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1403ff4e2` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140404964` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140404dbf` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140407454` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140407b99` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404081d8` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140408239` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140408ae3` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140410337` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140411540` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140412e19` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140412e94` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140416411` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404164a9` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140418b94` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14041dd2e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14042253c` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140423fb1` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14042468d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140424b5c` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404253cb` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140427c9c` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14042b024` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14042c027` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14042d4cd` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14042e40f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140431b46` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404327ca` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140436087` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404365db` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404384b4` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14043b135` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14043b4d5` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14043b5de` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14043b67b` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14044077f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140443128` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140446715` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14044708f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140447482` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140447aa1` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14044b6c0` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14044ef72` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140452729` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14045343e` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140454bf2` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140454ff1` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14045517f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404554ea` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404570e2` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140459aef` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14045a602` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14045b397` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14045c0da` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14045c9d3` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14045d89d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140462198` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140462770` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140465cf1` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404698a4` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14046a4bd` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14046adf9` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14046b33f` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14046b460` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14046c633` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14046da0b` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14047033c` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140472d60` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140474457` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140474bb4` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140474fd1` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404766b4` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14047c5dc` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14047e0ed` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14047e956` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14047ffb0` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140482ae8` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404852f7` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140485a2b` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140486573` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140486c0d` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404890dd` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14048bdbe` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14048d1c5` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14048e3d4` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x1404920fd` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140495eda` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x140497e48` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14049c1b5` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |
| `0x14049e8f1` | `.` | ⚠ **UNDOC** | `cd29` | `int 0x29` |

### `int3` — 1157 sites (0 documented / 1157 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14000101e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000101f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001099` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001143` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001144` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001145` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001146` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001147` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001148` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001149` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000114a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000114b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000114c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000114d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000114e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000114f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400011fa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400011fb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400011fc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400011fd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400011fe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400011ff` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400012ef` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400013ce` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400013cf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014d2` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014d3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014d4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014d5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014d6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014d7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014d8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014d9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014da` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014db` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014dc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014dd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014de` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400014df` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001674` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001675` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001676` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001677` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001678` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001679` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000167a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000167b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000167c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000167d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000167e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000167f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400018cd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400018ce` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400018cf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a64` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a65` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a66` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a67` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a68` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a69` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a6a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a6b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a6c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a6d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a6e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001a6f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b51` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b52` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b53` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b54` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b55` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b56` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b57` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b58` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b59` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b5a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b5b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b5c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b5d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b5e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001b5f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001c9c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001c9d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001c9e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001c9f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e2e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e2f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001efd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001efe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001eff` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001fea` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001feb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001fec` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001fed` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001fee` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001fef` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002077` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002078` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002079` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000207a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000207b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000207c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000207d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000207e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000207f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002181` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002182` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002183` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002184` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002185` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002186` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002187` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002188` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002189` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000218a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000218b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000218c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000218d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000218e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000218f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000225a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000225b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000225c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000225d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000225e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000225f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000235a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000235b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000235c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000235d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000235e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000235f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000248b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000248c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000248d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000248e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000248f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400025cb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400025cc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400025cd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400025ce` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400025cf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002695` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002696` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002697` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002698` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002699` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000269a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000269b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000269c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000269d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000269e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000269f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002765` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002766` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002767` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002768` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002769` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000276a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000276b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000276c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000276d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000276e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000276f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000288d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000288e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000288f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002992` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002993` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002994` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002995` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002996` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002997` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002998` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002999` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000299a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000299b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000299c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000299d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000299e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000299f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a91` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a92` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a93` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a94` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a95` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a96` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a97` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a98` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a99` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a9a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a9b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a9c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002a9d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |

_(…+957 more; truncated for readability)_

### `invd` — 95 sites (0 documented / 95 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14001e495` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14011a90f` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14012c976` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1401e2cde` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1401faf78` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1401fb018` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14023b544` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14025c05e` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14054b2f7` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140552dcf` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140660107` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140660115` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140660164` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1406caf99` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1407b2270` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1407c23f6` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1407f0542` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1408c65e0` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1408f80f2` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1409a2031` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140a5140e` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140aac639` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140b776ba` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140bfb737` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140cfdd60` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140d0f5a0` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140f9ebcf` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140fe82bf` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140fe82df` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140fed3f4` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141073e47` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14108ff49` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411ab12f` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411ab13d` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411ab1fe` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411b0b76` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411ba0eb` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411bc509` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411c86eb` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411ec5ea` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1411f6e9f` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141289479` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141326719` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141326746` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141328d7a` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141503961` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141510307` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14159c4da` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1415aa1bb` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141607d56` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141626b06` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141644547` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1416d488d` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1416ee0aa` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1416f8e22` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141794b4d` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1417a3258` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1417ead7a` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14188ee1e` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1418b12b8` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1418e73e2` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141a0b6ae` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141a984d2` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141b8265b` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141bc51f9` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141c5c9e4` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141d610c5` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141d6282a` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141d63ed5` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141d6f1bf` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141e32227` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x141ffa67f` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x142064562` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x142141804` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14224974c` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1422e97e4` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14231ec15` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1424e6144` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1424ffdb3` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14258a7a9` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1425965fe` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1425f71af` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x142625f8a` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14265c6af` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1426cff5a` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1426cff68` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1426d0007` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1427530d7` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x142754b14` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1428570ca` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x142857b7c` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1428ae0b2` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14296bfa9` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1429c3e2f` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x142ac5505` | `.` | ⚠ **UNDOC** | `0f08` | `invd ` |

### `invlpg` — 6 sites (0 documented / 6 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1403b444d` | `.` | ⚠ **UNDOC** | `0f0138` | `invlpg byte ptr [rax]` |
| `0x1403c0ad2` | `.` | ⚠ **UNDOC** | `0f0138` | `invlpg byte ptr [rax]` |
| `0x1403efc41` | `.` | ⚠ **UNDOC** | `0f0138` | `invlpg byte ptr [rax]` |
| `0x1403f2f20` | `.` | ⚠ **UNDOC** | `0f0138` | `invlpg byte ptr [rax]` |
| `0x14042a226` | `.` | ⚠ **UNDOC** | `0f0138` | `invlpg byte ptr [rax]` |
| `0x140475cbf` | `.` | ⚠ **UNDOC** | `0f0138` | `invlpg byte ptr [rax]` |

### `out` — 7 sites (0 documented / 7 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1403996ee` | `.` | ⚠ **UNDOC** | `66ef` | `out dx, ax` |
| `0x1403af31d` | `.` | ⚠ **UNDOC** | `ef` | `out dx, eax` |
| `0x1403f4b84` | `.` | ⚠ **UNDOC** | `ee` | `out dx, al` |
| `0x140403636` | `.` | ⚠ **UNDOC** | `ef` | `out dx, eax` |
| `0x14040fd43` | `.` | ⚠ **UNDOC** | `ef` | `out dx, eax` |
| `0x140452a96` | `.` | ⚠ **UNDOC** | `66ef` | `out dx, ax` |
| `0x140476749` | `.` | ⚠ **UNDOC** | `ee` | `out dx, al` |

### `rdmsr` — 105 sites (2 documented / 103 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14000621e` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14000ef37` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140080908` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1400809a1` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1400809cf` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1400c8ec5` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140170a78` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140197026` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1401971ac` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14019b7b9` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1401ae49e` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14023bd79` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140385232` | `.` | ✓ doc | `0f32` | `rdmsr ` |
| `0x140389e16` | `.` | ✓ doc | `0f32` | `rdmsr ` |
| `0x14039c38f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1403a386e` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1403ae263` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1403af7da` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1403daa03` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1403eabee` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1403eaf80` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14040424e` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1404072a8` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14040b25f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140419a57` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14041e362` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14042a033` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14043fd54` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140446303` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1404479b0` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1404648f9` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140481a4e` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140481a53` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140481aef` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140481af4` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140482d92` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140484c51` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140486611` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140499e50` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1404f749f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14052cdc1` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14078cb95` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140794f6d` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140802d3d` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1408c50d0` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140af018f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140b5951f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140c96dee` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140cdc1ed` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140d3ae4e` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140d3b811` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140d43010` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140dbf216` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140eb1705` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x140f03195` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141096110` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1410f9345` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14110afc4` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1411d04ca` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141256a73` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1412e71ec` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141331dc5` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1413ab6ba` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14144c6b6` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1415010aa` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14157442e` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1416cc63f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141730f4f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14174e5b3` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14185a687` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141a41327` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141a87e67` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141aaa1ef` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141b6fff0` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141bbea8d` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141cef746` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141d3477e` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141dd5a9c` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141e1cf5f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141e2e98d` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141ef18c7` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141ef2915` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x141fa0da6` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14206571c` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1420beb76` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14215c7a8` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x142203f02` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14225ff03` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x142300c09` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14231e056` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1423cb2bf` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1423e681f` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14253de70` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1425b2112` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1425c1e7b` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1426056e9` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x142698b6e` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x142902aba` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x14292f8d7` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x142937135` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x142962360` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1429a196b` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1429cc8b7` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x142a94a98` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x142bea035` | `.` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |

### `rdpmc` — 82 sites (0 documented / 82 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14018209b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14019702c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401971b2` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140197222` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401972ad` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140197336` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401973a1` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401ce197` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401f1e6a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1402117cd` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140230e5f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14026ebec` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140272203` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140407ebb` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1404371ce` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14045efd9` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1404b354b` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140510569` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140699b8b` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14069a131` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1406ec29e` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1406ec4cb` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1406ece8d` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140727ba4` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1408cdf71` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140a4c7f0` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140b65ee4` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140bd69d6` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140c87376` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140d322f1` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140f2629f` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140f9b41a` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1410c218d` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14111c901` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141123e7a` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141168436` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1411dc665` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141363b8e` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1413d59dd` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14150902e` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1415232a6` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1415b2efb` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14160bbe8` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1418b4c51` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1418b7cfe` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1418f9216` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14193cf10` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1419e6dd9` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141a1995b` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141a55816` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141afe51d` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141b22c78` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141c17ea4` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141cbd4d3` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141e568e5` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141ea7862` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x141f96fa3` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142040a73` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14205cd73` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1420a5496` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1420a86eb` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1421d610a` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1421f88d5` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14229cfcb` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142328715` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1423292fa` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14239da68` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14245c992` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1424bd128` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1425d6fb4` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14260d77b` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14265d5fb` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1428bcf36` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1428db7ef` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1428e45fb` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142985ae2` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142a4cc3e` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142aea253` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142aeeaac` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142b44ae4` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142b64a12` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x142c22f12` | `.` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |

### `rdtsc` — 608 sites (0 documented / 608 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14000e611` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14002d358` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14002d398` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14003e0b0` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14006446e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400780f4` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140078120` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140078148` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140078154` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14007ec42` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140097858` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140097a52` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400a82a4` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400c8ffb` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400cccaf` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400fbe51` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14010b85e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1401204bf` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140157baf` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1401583b7` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14015895b` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140158ffd` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14015913d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140159afb` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1401a4e23` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1401a7c9c` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1401aa564` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1401c5c52` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1401eb348` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1401f6b1a` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140207121` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140237f96` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140386521` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140386523` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140387711` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140387741` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14038a4bd` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14038a4bf` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14039de98` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140416572` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140429e49` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140432482` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140490b0e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1404b1f92` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1404b5bb5` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1404e5383` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1404e9973` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140504268` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14050ad50` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140528e8e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140529188` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140529dad` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14052b38d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405331ae` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140534724` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14053538e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140535df0` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14055134c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14056fc99` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140570cab` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405771ec` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140581aaf` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405b32ef` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405b3eb8` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405b635e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405b70fc` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405b9a44` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405b9dea` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405bba23` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405ced73` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405deabd` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405df950` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1405e90fe` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140618a4b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140618dad` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14061a709` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14061af3e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406257b8` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140666aac` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140678346` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140679376` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406a3fc1` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406ba5f6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406bb36d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406c9baf` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406ddac2` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406dde25` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406e04d7` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406e0b23` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406e1285` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406f8589` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1406f8bdc` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140704726` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14072d670` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14074af70` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14074b3de` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14074cc8b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14074d919` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140763c8a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14077aaa3` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140791b51` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14079be81` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1407be3a1` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1407c516a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1407d3f17` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1407eaae6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140824cf5` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14084f0ef` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14085519a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140888507` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408beb3b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408bf4a0` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408c002c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408c1524` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408e282e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408e5cd4` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408e64bb` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408e6c55` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408f1db2` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408fd392` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1408ff11f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140933fa9` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14093c342` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14096628f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140967c20` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140967eba` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x14096f250` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1409938b5` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140995106` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1409960b5` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1409f8327` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1409f8f35` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1409f9ca3` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140a11f54` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140a4d7a1` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140a5919f` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140a631e7` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140a8cb77` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140ad8440` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140adbcc7` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140af26ce` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b02374` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b0e58c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b2498c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b2ee4d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b3efa3` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b57483` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b5aca7` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b64a0e` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140b9f7c8` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140ba364d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140ba3996` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140bbbaba` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140bd155b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140bdca6a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c35647` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c3933c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c3aeef` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c3c85c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c55b02` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c5a323` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c64ba8` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c85c7d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140c8858a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140ca8922` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140cbf329` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140cc5a59` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140cd4cc5` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140cd50db` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d20838` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d2b774` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d2bc6c` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d419e3` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d4fcb0` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d58998` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d66163` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d672e9` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d6807a` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d6f26b` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d7bb54` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d7bd91` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140d7dfa6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140dc23a6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140dca95d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140dcf08d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140ddf839` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e11fba` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e19a9d` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e4d662` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e4dbfa` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e4e4e9` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e5ebd6` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e70e16` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e74e41` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140e74f52` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140eafc67` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140ed0893` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140ee34e3` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140f0a3f7` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140f1d2d0` | `.` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |

_(…+408 more; truncated for readability)_

### `sgdt` — 1 sites (0 documented / 1 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1403e9538` | `.` | ⚠ **UNDOC** | `0f0100` | `sgdt [rax]` |

### `sidt` — 5 sites (0 documented / 5 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1403c5d8b` | `.` | ⚠ **UNDOC** | `0f0108` | `sidt [rax]` |
| `0x14040600f` | `.` | ⚠ **UNDOC** | `0f0108` | `sidt [rax]` |
| `0x140480ef5` | `.` | ⚠ **UNDOC** | `0f0108` | `sidt [rax]` |
| `0x140495ab5` | `.` | ⚠ **UNDOC** | `0f0108` | `sidt [rax]` |
| `0x14049f97a` | `.` | ⚠ **UNDOC** | `0f0108` | `sidt [rax]` |

### `swapgs` — 5 sites (0 documented / 5 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140a43ccc` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x140abc291` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x140f4d36c` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x1416dba61` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x1428f9471` | `.` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |

### `syscall` — 115 sites (0 documented / 115 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14001cc0b` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140030bf5` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14005117b` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1400e70db` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140148cb2` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140174a17` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14019bced` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1401e0d4b` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140240da2` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1403aac77` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1405fee90` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14067946e` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140679571` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1406f50cc` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14073635b` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140746dac` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14075ee9f` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1407a19e5` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140825055` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1408ddeb7` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14094c005` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1409af3ce` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1409ced34` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140a025b6` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140a22ba4` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140a84663` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140a90ae1` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140aef5a0` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140b0203b` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140c64270` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140c70ea2` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140cd0dc7` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140dca583` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140e3bada` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140e5d9ff` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140e70365` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140e819db` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140ec0b5c` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140fd651c` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x140fedfa9` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14107a434` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14125ad5e` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1412acd18` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141307fc9` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141332e88` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141339404` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1413fa8bf` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1414319f7` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141526270` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1415a36da` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1415bc905` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141737651` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141752472` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14175f8b4` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141795c47` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1417e9734` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1417ef6c6` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1418627f2` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1418640c2` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1418c67ee` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14198e807` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141a91593` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141a93a66` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141a9d3a1` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141ad9a4c` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141b7526c` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141bb52f8` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141cd76e8` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141cfeace` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141d3b759` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141d496af` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141deb83b` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141e09656` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141e0a2e4` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141e16f24` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141e4cd14` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141e7356e` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141e7e2df` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141ec2e27` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x141f50261` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1420623c5` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14208f8b8` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142162d98` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1421d724e` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142205b28` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142208e0a` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14223d279` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142270d21` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1422736e3` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142296cac` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1422c99f4` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142361a71` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14245850c` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1424595e0` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1424d25a6` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1424e16e9` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142536814` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14254bfa8` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142567af7` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1425ee5bc` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142628a4a` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142635099` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142880b78` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14288b352` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1428ca6eb` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1429939ae` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1429b604b` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142a06041` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142a0f5f8` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142a65248` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142af2adb` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142af3c0a` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142afec90` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142b3f620` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x142be6d5a` | `.` | ⚠ **UNDOC** | `0f05` | `syscall ` |

### `sysret` — 87 sites (0 documented / 87 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14000ed6b` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1400769f2` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1400aa21b` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1401bc7d3` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1401f83dc` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1401f8568` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1401f8b07` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14021c7d1` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14025e398` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140407db1` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14047c950` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1404f872c` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1404fcaae` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140506d7b` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140571a69` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1405bd705` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1406cf9b6` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1406e8b18` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1407224e2` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140798e0d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14081c1ae` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1408ca966` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140af3b7a` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140af4d06` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140af4e61` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140b2d6b4` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140b68bd2` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140c16ad0` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140c44037` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140c81086` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140c81492` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140c8b670` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140ca9e14` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140da529d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14106918e` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141079d1d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141141e81` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141198a9d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141198b14` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1411b593d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141295975` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1413f9c50` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141469aa7` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1414aa22c` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1414aa867` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1414b07e9` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141536811` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14157d7a7` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14159ce8d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1416579c0` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1417c5775` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1417e418b` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1418ef66d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14198aca5` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14199dc1f` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141adef3b` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141ae4782` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141b104de` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141b8e400` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141bffe08` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141c53683` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141d1cffb` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141e0ffae` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x141e8bf81` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142164210` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142275b44` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1422df542` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1422e1f91` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1425bfc04` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1425db45d` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142604fcc` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1426a852b` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1426dde5e` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142856390` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142867926` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1428a5d92` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14290ea57` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142928518` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142964d2b` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1429b88bb` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1429b90c1` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1429b920f` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142ab718c` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142b1ccfc` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142b88e1c` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142b8ded0` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x142c29524` | `.` | ⚠ **UNDOC** | `0f07` | `sysret ` |

### `wbinvd` — 579 sites (0 documented / 579 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140061fa6` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14007c8bd` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1400a9512` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1400c7cd1` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140130c96` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140136684` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140157fa0` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140158d4d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140158f5f` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14015915b` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140159c63` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14015f3e0` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1401a226b` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1401de04c` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1401eafc6` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402068cc` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140220168` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402235cf` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14023b646` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14025c059` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140394c33` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14040b2d8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1404feb99` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1404febc5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140507453` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14052982e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140529dcb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14052aa98` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14052c1d9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405334c2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405353a9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140535bf0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14053987b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14053f6c4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14053f95d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14053fa29` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140540b5a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14055135f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14056d5ed` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14056e338` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14058ade4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14059dcfc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405b2a6c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405b330a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405b6e86` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405b9661` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405b9bbf` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405b9e07` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405bcc1c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405bd24c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405bd2b2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405bef25` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405cce0e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405cd132` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405dcbb2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405efdd4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1405efe4e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14061a82a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14061aac9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14061af5d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14061b07e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14061fea1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406b9191` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406b92bc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406b952a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406b95cc` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406bd296` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406dda01` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406de90a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406e0a28` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406e11aa` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406ed3fd` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406edd74` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1406f8c7e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14074b92f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14074b9d1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1407783f8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14081a330` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14083b979` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14087bdf5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14088852e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408b36a2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408bea78` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408befa4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408bf4ba` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408c0713` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408c0e55` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408de1dd` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408e3a37` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408e482d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408e4d57` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408e502b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408e63e7` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408f82c5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408fd2c6` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408fd584` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1408fd8e2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14093904b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14094c5d9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14095d5c8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1409785d5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1409818a4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1409856e5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140994c63` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1409994c7` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1409cebfe` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1409f851e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1409f8f50` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a08c4e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a2b06e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a47e24` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a4d6c0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a4e264` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a4e389` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a4fffb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a5991a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a5a6c4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140a79a27` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140aa4b20` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ab0048` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ab050f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140afbe16` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140afc1e3` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b24a68` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b24de4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b3e856` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b3efc1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b43e8d` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b49b02` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b95dbb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b95dd1` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140b9bf8e` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ba35b2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ba3dcb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ba79ff` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ba7a04` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ba7ad5` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ba9c3f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ba9ee0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140be4485` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140be4783` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140be77d8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140bf6e7a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c0df24` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c4186b` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c4368c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c55b2f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c55f64` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c583a0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c64bfe` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c79d6c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c87f88` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c882ba` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140c885a6` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140cd54db` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140cd557f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140cd6451` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140cdd3b2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140cecd4f` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d02879` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d3454a` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d57257` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d631f8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d65b04` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d66180` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d6a5c4` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d6a903` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d6a9e2` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d6ab97` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d6abee` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d8d6a8` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140d8f33c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140dd01dd` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140e0653c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140e4c6cb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140e4ca35` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140e4d67c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140e4e516` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140e7bf74` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140e98d13` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140ebc74c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140eedd87` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f1a500` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f36013` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f3bdda` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f44aee` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f7e648` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f8d412` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f9d5bb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f9d8d6` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x140f9e067` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14101ae34` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x141063c26` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1410640ff` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14106424c` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1410649a9` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x141065b91` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14113db26` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x141162be0` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x141162beb` | `.` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |

_(…+379 more; truncated for readability)_

### `wrmsr` — 134 sites (0 documented / 134 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14002df56` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14002e29a` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14002e5ca` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140040561` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1400809ca` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1400809eb` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1400c7c65` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140113b5b` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140113d32` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14011b288` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140136030` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140160e7f` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140197015` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14019719b` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140197217` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140197286` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140197309` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140197398` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1401ab041` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1401ea28c` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140229a83` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14038da03` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14039aa79` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14039d07f` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403a33a7` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403adf7c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403ae173` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403b28b4` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403b3608` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403b5b6a` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403ba756` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403bcbf8` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403bd57d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403bee03` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403d8bb3` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403dabf1` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403dd22b` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403e3c63` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1403f5420` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14042e8d3` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14043e940` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140448610` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140453d39` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140457c86` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140467027` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14046d37d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14047c2f5` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14047e9bb` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14048084b` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14048088c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140480891` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140485e1e` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140486062` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140490c24` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14049eb89` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1404ef6bf` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1405a89b8` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14066350c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1406dfda1` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14074c6d6` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1407a0e1d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140801480` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140860292` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14093954c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14098c348` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1409f7978` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140a59f47` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140b4f7c0` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140b545e9` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140bfe0f8` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140c4400c` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140c440dc` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140ca6b7d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140cdbe1f` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140cf3a02` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140dff4d2` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140ebc2ea` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140ed863e` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140fd21c2` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140fe1e0d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140fe3c66` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141089300` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1410e4a46` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1411b0549` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1411f9e37` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141307727` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14142093d` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1414d25a0` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1414d46f5` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1414f6945` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1416c51ec` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1416ced61` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14173a34b` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1417a1e70` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1418287c9` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14187b9ea` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1418b0620` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141b02dd8` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141b08a94` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141b4ea34` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141da4ef3` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141e68494` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141fa5549` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x141fb5ed5` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1420c1a57` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1420f513b` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1421489db` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14215869e` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1421656a1` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1421d9e30` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14225c871` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1422e73a5` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1422e89b6` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1422eebf2` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142313ddb` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1423368cc` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142440436` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1424b4540` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14258aede` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14259a55f` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14266e883` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1426ea85e` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142739732` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1428c75ee` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14295d444` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142999907` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1429eee8e` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142a88b7f` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142af2091` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142b55a07` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142b5d4a7` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142bac849` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142bebb1a` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x142c019b0` | `.` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |

### `xgetbv` — 22 sites (0 documented / 22 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14019728c` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x140272053` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x140272206` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x140803f8d` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x140822320` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x140999674` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x140b5984c` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x14105de11` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1411e6c0d` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1412129c1` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x141288a1c` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x141288b5e` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x141289916` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x141b6b1bf` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x141cf35de` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x141e177bb` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x141fc414c` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x141fd6e8f` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1420efd3e` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1424b1c2f` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x14292eeef` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x142aec274` | `.` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |

### `xsetbv` — 3 sites (0 documented / 3 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140396c73` | `.` | ⚠ **UNDOC** | `0f01d1` | `xsetbv ` |
| `0x1403d0113` | `.` | ⚠ **UNDOC** | `0f01d1` | `xsetbv ` |
| `0x140443fd2` | `.` | ⚠ **UNDOC** | `0f01d1` | `xsetbv ` |

## eossdk — 948 hits

### `cpuid` — 86 sites (0 documented / 86 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18004276d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18004d275` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18004d2c5` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180062e68` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180062f59` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180062f97` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18006db8b` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18006dba4` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18006dbcf` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800e1bc0` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800e1bf4` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1800e1c0b` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1801260e6` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1801260f8` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180126137` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18012614e` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180126163` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18012617a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1801c771d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1802515cb` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18026b398` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18026b3a3` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18026b3bd` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18026b3c4` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18036fc8e` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1804e7ceb` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18066310b` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180664d49` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180664da5` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180664db6` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180664dd0` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180664dde` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180664e17` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180664e2c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180664eb6` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1806ba3af` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1806bcdf0` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1806c3edf` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1806c96ed` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1806cdee4` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070cf45` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070cf5f` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070cfb7` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070d171` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070d18b` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070d1d7` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070e912` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070e92c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18070e962` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18071fa95` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18071faaf` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18071faff` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1807f3fad` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1809c4df2` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1809d17a6` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1809d17c6` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1809d1801` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1809d181b` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1809d1835` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1809d1881` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1809d1896` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180c4031d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180ea1b9d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x180fbbc6c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18125219a` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1812521ae` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18129e9b8` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18129ed09` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18129ed10` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18129ed21` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18129ed31` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18129ed3d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181320b6d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181320b82` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181320ba1` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181320bfc` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1813dee3d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1814a2edd` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x18167420d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181681b1d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181a6daa2` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181a6dac7` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181a6db4c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181a6db73` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181a6db85` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x181a6db97` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |

### `int3` — 145 sites (0 documented / 145 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18000100f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000102e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000102f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001047` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001048` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001049` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000104a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000104b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000104c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000104d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000104e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000104f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000105a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000105b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000105c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000105d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000105e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000105f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010c5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010c6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010c7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010c8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010c9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010ca` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010cb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010cc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010cd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010ce` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800010cf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001216` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001217` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001218` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001219` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000121a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000121b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000121c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000121d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000121e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000121f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000139d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000139e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000139f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800014fa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800014fb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800014fc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800014fd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800014fe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800014ff` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000167c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000167d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000167e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000167f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000176b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000176c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000176d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000176e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000176f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001786` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001787` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001788` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001789` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000178a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000178b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000178c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000178d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000178e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x18000178f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018f3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018f4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018f5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018f6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018f7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018f8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018f9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018fa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018fb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018fc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018fd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018fe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1800018ff` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001a7f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001aba` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001abb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001abc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001abd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001abe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001abf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b2c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b2d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b2e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b2f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b8a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b8b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b8c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b8d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b8e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b8f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b98` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b99` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b9a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b9b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b9c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b9d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b9e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001b9f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001ba8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001ba9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001baa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bab` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bac` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bad` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bae` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001baf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bb8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bb9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bba` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bbb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bbc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bbd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bbe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001bbf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d51` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d52` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d53` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d54` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d55` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d56` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d57` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d58` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d59` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d5a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d5b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d5c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d5d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d5e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d5f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d77` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d78` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d79` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d7a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d7b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d7c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d7d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d7e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x180001d7f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |

### `invd` — 69 sites (0 documented / 69 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180095425` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1800a6ac8` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1801c899d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180271e30` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180271e44` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1802bb8e1` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1802bb8f9` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180301ec3` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180301fd3` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18037f4eb` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18037f4f9` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18039cadb` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180437c61` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180437c71` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180437d31` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180437d41` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1804abb45` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1805ec340` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180639ee9` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180639f35` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180639f66` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180639fc0` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180665e97` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1806a6c2c` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1806a6db0` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1806c255e` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1806c4776` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18070711d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1809732c4` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1809ed304` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1809f7678` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1809f771b` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1809fa19a` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1809fd102` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180a6e9d2` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180af139d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180b12b1d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180b12b3d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180b5bb61` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180b611d5` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180b611dc` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180c3b51d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180c41355` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180c5b48d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180d4916d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180e2b19d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180f1d9ad` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180f33f67` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x180f9f762` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1811597bd` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18116fb2f` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18118ba2d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18128f744` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181324164` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18132ec3c` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181344505` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181509619` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181509cd9` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18150a399` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1815282bd` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1815aba9d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181603faa` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18167c135` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x18167d29d` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181718913` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x181740e8f` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1817b81d3` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1817b8436` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1819ff78a` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |

### `rdmsr` — 23 sites (0 documented / 23 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800c534d` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1801a383f` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1806bca98` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1806cd938` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1806fcd01` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1806fcd61` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180a20bb9` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180ca5d8d` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180d3c3d5` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180df5a15` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180e0afad` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180ea94c4` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180f5b052` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180f5b182` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x180fdafad` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x181097500` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18139e955` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18143c90c` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18157dafc` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18169163b` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1816fda84` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x18171437b` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |
| `0x1818daca5` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |

### `rdpmc` — 390 sites (0 documented / 390 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800b9d7d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180100a9b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1803172dd` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18045096d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1804daf19` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1806cc3c5` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1809fa318` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a0f9b0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a1465a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a2795a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a30fea` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a41d4b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a6b983` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a8e180` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180a954a0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180aa4268` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ac4e61` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ac5042` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ad4bce` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180af84d0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180afa760` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b0e5ef` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b1ba5c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b34938` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b5294b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b8890e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b90729` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b9a4f6` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180b9a676` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ba08b9` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ba10b9` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ba1779` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ba2929` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180bcd0a3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c0c270` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c0ca09` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c1d68a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c5c379` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c869e3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c99d4f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c9a369` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c9acb9` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180c9b2d9` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180cb5439` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180cb5665` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180cb5a0f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180cb5ade` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180cc7c9d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180d4757b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180d476e7` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180d47a49` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180d816bd` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180dc38a0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180dc4b6a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180e1773b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180e17904` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180e17b5c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180e1e397` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180e1e55f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180e1e7d4` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ea9566` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ebffed` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ecc7af` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ee87ca` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ee9e8a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180eea9dc` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f11a2f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f1205e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f4ff0c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f67bec` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f9abea` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f9af96` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f9b730` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f9b8c3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180f9ba6d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180faa9af` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fafe43` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb0203` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb03ba` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb056d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb072a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb0ff3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb13b3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb1536` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb18d6` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb1ace` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb2dcb` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb2f93` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb349a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb364d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb3bd0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb3d5b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb3fa3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb4126` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb432b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb44fb` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb46cb` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb489b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb50e3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb52a3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb5463` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb5623` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb5780` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb5913` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb5b93` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb5f6d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fb610e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbafdd` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbb66d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbbb3b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbbcf4` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbbebb` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbc07e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbc25e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbee56` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbf1a7` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbf383` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbf724` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbf8d6` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbfc27` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fbfdcc` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc010d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc02f3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc0673` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc09c6` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc0d23` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc1076` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc13e6` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc4f07` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180fc50d7` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x180ffe040` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181001f44` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181021580` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18103a30d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18103d2fa` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18105b280` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810608a9` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181060ecf` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181061e09` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181062429` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181064444` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181065f7a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810679ea` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181068b5a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181069b4a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18109ba53` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810b4f03` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810b6aaa` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810bfd2c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810c306d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810c9faf` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810d1f10` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810d354f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810d3e9c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810e81ce` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810e933d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810f1faa` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810f26da` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810f3983` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810f3dcb` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810f580e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810fe288` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810fe5b8` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810fe8e8` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810fec18` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810fef48` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810ff278` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810ff51a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810ff82b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810ffaba` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1810ffdcb` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181102034` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811025d7` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811028f8` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18110afc7` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18110b21d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18110b483` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181128100` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18114ca50` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18115aed9` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811b6cf6` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811bb99a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811bc1da` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811bca1a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811bd25a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811bda9a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811d7fcd` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811df51a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811e477a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811ea02a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811eb24a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811ed10a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811ee16a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1811efbd7` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18120fceb` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18122211b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181222f2c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181225c56` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x18123f1a0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x181242fd6` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |

_(…+190 more; truncated for readability)_

### `rdtsc` — 67 sites (0 documented / 67 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180007ac5` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18003b3e2` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180063080` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18008c649` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18010c4a3` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18014b26a` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18019c108` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1801a6433` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1801b7f90` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180240840` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180251015` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180259d4d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180284a9f` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1802ab738` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1802b106c` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1802b64f4` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1802c816c` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1802d2aa6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1802dbe93` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1802dc01b` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1802fcf27` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803887d0` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803c3620` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803c6ea6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803cddf7` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803d475c` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1803f4578` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1804571f0` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1804adcde` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1804b5153` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1804e3c7d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18062f3e0` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18064f945` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180650785` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180652d65` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806571a2` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18065795b` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180663134` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180663f68` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180664d20` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180665039` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180665050` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18066508e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806650a1` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806650bc` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806b3158` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806bd355` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806c5756` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1806e675f` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18074a52d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18074ad2d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18074b66d` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180752deb` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180752f5b` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1809bdae2` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a30b81` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a30bf1` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180a30c61` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180c5b0bf` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x180ddd8b4` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1811bd615` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1812443cd` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1812e41dd` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1816ccce5` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1817b81a5` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1817b81ad` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x18185f7b8` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |

### `syscall` — 37 sites (0 documented / 37 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800d900e` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x180127b74` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1802a6f0c` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x180387bcc` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18049bd6c` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1804beabd` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1806ade2b` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1806b41c5` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1806bc3c3` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1806c540f` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1808cea7b` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1808d1eb1` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x180b65ca7` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x180b6f2af` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x180c85d17` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x180cf0bff` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x180eb1655` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x181021c80` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18102f890` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1810388fc` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x181179115` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18117ad33` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1813d174c` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x181507024` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x181617d13` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1817a501f` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1818bb81d` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1818dc631` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1818e648b` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1819455b7` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1819455f8` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18194b960` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18198ef1d` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x18199e08d` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1819ff765` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x181a1b4bf` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x181a1b9c0` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |

### `sysret` — 31 sites (0 documented / 31 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x18000ea9f` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180033f5d` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1802b125d` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18044168d` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180657f2d` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18084d1df` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0b66` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0b86` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0ba7` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0bbd` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0bd3` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0be9` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0bff` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0c15` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0c2b` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0c41` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x180cd0c61` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18127065c` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1812fc4ed` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1813a23fd` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181545cbd` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181683b85` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181905cb2` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x18190c6a9` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1819aaf12` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1819f0f25` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1819ff786` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181a0ac5a` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181a0ed8e` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181a0ed94` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x181a1036c` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |

### `ud2` — 10 sites (0 documented / 10 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x181a762af` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a762f4` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a7632c` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a76364` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a7639c` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a76441` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a7671e` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a76767` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a7679f` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |
| `0x181a767d7` | `.malloc_h` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |

### `wbinvd` — 37 sites (0 documented / 37 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x180176967` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1801c5cbb` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1801c5d4e` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18036071d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1803c9f2d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1803f892e` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180421c2d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18043601d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18044af9d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806ab809` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1806c5d2a` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180912244` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1809aa080` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180b4b8bf` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180bf1255` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180cb0bee` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180e19b59` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x180f3a77d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1810844bd` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181408b6d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18156ec3d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18159adea` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1815d4fda` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181633f89` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181633fc3` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181633ff3` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181709869` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1818fcae4` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18191bbd9` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18193ca0d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18195db35` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x18196ff9d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1819c69fd` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1819dc13c` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1819ff7a7` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181a1b4c4` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x181a5606c` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |

### `wrmsr` — 36 sites (0 documented / 36 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800b5abd` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180259e4d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180281d66` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180301ee8` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180301ff8` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18037eba9` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18037f517` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18049835d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180639fca` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180639fe3` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806b7a45` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806be5c1` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806c2729` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806c6a7a` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fcc92` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fcca1` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fccb0` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fccbf` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fccce` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fccef` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fcd1e` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fcd26` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fcd2e` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fcd36` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1806fcd55` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1808a18fa` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1808a192e` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18094989e` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180957a9d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180a2691d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x180c98d9d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181074101` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x18111b22b` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181683c79` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181792fd5` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x181947f3d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |

### `xgetbv` — 17 sites (0 documented / 17 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1800e1c21` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1801261d1` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x180126229` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1803e69b9` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1804e7d00` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x180664eea` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18070cf92` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18070cfdd` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18070d1b2` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18070d1fc` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18070e941` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18070e979` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18071fada` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x18071fb25` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x180871606` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x180871bc1` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x181a6dbfe` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |

## launcher — 5642 hits

### `cpuid` — 19 sites (14 documented / 5 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1400c5bdf` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1400c5bf1` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1400c5fd4` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1400c5ff2` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1400c6086` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1400c6096` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1400c60d2` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1400c6112` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1400c6159` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1400e655d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x14011f5b0` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x14011f5d2` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x14011f654` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x14011f679` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x14011f689` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x140200c7d` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x1402d95d7` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1402d9632` | `..text` | ✓ doc | `0fa2` | `cpuid ` |
| `0x1402d9640` | `..text` | ✓ doc | `0fa2` | `cpuid ` |

### `int3` — 5468 sites (0 documented / 5468 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140001069` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000106a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000106b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000106c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000106d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000106e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000106f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001099` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000109f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001187` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001188` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001189` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000118a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000118b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000118c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000118d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000118e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000118f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000148e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000148f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001508` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001509` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000150a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000150b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000150c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000150d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000150e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000150f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000157e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000157f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001d18` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e69` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e6a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e6b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e6c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e6d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e6e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001e6f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001ee5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001ee6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001ee7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001ee8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001ee9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001eea` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001eeb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001eec` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001eed` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001eee` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140001eef` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002084` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002085` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002086` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002087` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002088` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002089` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000208a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000208b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000208c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000208d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000208e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000208f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002105` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002106` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002107` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002108` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002109` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000210a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000210b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000210c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000210d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000210e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000210f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000211f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002272` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002273` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002274` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002275` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002276` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002277` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002278` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140002279` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000227a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000227b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000227c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000227d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000227e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000227f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400024be` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400024bf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004101` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004879` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000487a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000487b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000487c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000487d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000487e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000487f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004912` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004913` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004914` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004915` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004916` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004917` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004918` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004919` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000491a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000491b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000491c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000491d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000491e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000491f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004cf3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d62` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d63` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d64` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d65` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d66` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d67` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d68` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d69` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d6a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d6b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d6c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d6d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d6e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004d6f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e44` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e45` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e46` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e47` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e48` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e49` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e4a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e4b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e4c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e4d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e4e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004e4f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ec3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ec4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ec5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ec6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ec7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ec8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ec9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004eca` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ecb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ecc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ecd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ece` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140004ecf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000594e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d42` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d43` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d44` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d45` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d46` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d47` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d48` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d49` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d4a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d4b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d4c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d4d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d4e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005d4f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005dcc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005dcd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005dce` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005dcf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005eb7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005eb8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005eb9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005eba` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005ebb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005ebc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005ebd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005ebe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140005ebf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x140006121` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000615c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000615d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000615e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000615f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000629b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000629c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000629d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000629e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x14000629f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400063db` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400063dc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400063dd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400063de` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400063df` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x1400064a2` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |

_(…+5268 more; truncated for readability)_

### `invd` — 13 sites (0 documented / 13 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14001f54e` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14001f57c` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14001f5da` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14008000b` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14008267f` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140082dda` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14008321b` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140129b6c` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1401926b0` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1401c5da4` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x1401c991b` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x140293430` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |
| `0x14029e01a` | `..text` | ⚠ **UNDOC** | `0f08` | `invd ` |

### `rdpmc` — 54 sites (0 documented / 54 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14006eb27` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140087f6b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400887d7` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14009d221` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400a3520` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400abd19` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400ad31d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400bd206` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400bfd9d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400e521b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400e5a42` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1400f4e87` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140108c7f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140132c50` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140138cac` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140138cbf` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140138d2c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140138d3f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140144e10` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140145810` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401458f5` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14014e391` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140155c93` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140168963` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140184a5a` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401a54f2` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401acdc0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401ad49f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401d6c44` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401e2480` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401ec914` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401eee8e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401eef7e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401f4048` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1401f82e5` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140206d7d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140212bae` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14021af0f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14021b1d0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14021b491` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14021b752` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140221d2e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1402220b3` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1402221f6` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140222339` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14022247c` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1402225bf` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x14022270e` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140222851` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x140222994` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1402a2725` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1402ca288` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1402ce06f` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x1402d0da2` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |

### `rdtsc` — 28 sites (0 documented / 28 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140012212` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140012275` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400250b6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400250d6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400250f6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025158` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025178` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025198` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025200` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025220` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025240` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400252a8` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400252c8` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400252e8` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025350` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025370` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025390` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400253f6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025416` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140025436` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140045a2e` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140047ecd` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x1400f501c` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140106e32` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140106e98` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140106eb2` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140158d4f` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x140158d68` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |

### `syscall` — 20 sites (0 documented / 20 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140005537` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14001cbfe` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14004b96a` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14006c3ff` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14007d875` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14007d883` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14007d891` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14007d89f` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14007d8ad` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14007d8bb` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14007d8c9` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x14009f28b` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1400d7a60` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1400e2b2f` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1400e2b5e` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1400e2c21` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1400f4245` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1401a83d6` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1401a8416` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x1402a3599` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |

### `sysret` — 6 sites (0 documented / 6 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140005578` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14000be0a` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140045b86` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x140088813` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x14009b642` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x1400c789f` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |

### `ud2` — 1 sites (0 documented / 1 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140021540` | `..text` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |

### `wbinvd` — 13 sites (0 documented / 13 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x14000f598` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1400817b9` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x14009f290` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1401f9d32` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c0508` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c0601` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c0644` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c06a2` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c06da` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c06f2` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c0710` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c071d` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x1402c4b43` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |

### `wrmsr` — 17 sites (0 documented / 17 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x140003858` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14000386b` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1400d2fa5` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1400d7192` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1400dfc2d` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140116e44` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140116e76` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140116e8c` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140128005` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14012c867` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140199785` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x14019e3fa` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1401a0f8a` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1401c96fa` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1401c9861` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x1402740b4` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |
| `0x140274330` | `..text` | ⚠ **UNDOC** | `0f30` | `wrmsr ` |

### `xgetbv` — 3 sites (0 documented / 3 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x1400c6018` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x14011f6e5` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x1402d95f8` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |

## svc — 4861 hits

### `arpl` — 2 sites (0 documented / 2 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x437351` | `..text` | ⚠ **UNDOC** | `634300` | `arpl word ptr [ebx], ax` |
| `0x437395` | `..text` | ⚠ **UNDOC** | `634300` | `arpl word ptr [ebx], ax` |

### `cpuid` — 8 sites (0 documented / 8 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x407918` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x40af13` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x40af1b` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x46a159` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x46a194` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x46a200` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x46a23c` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |
| `0x46a267` | `..text` | ⚠ **UNDOC** | `0fa2` | `cpuid ` |

### `int` — 1 sites (0 documented / 1 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x4383f8` | `..text` | ⚠ **UNDOC** | `cd81` | `int 0x81` |

### `int3` — 4791 sites (0 documented / 4791 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x40110c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40110d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40110e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40110f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401177` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401178` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401179` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40117a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40117b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40117c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40117d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40117e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40117f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40127d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40127e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40127f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40147c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40147d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40147e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40147f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f1` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f2` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014f9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014fa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014fb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014fc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014fd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014fe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4014ff` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c04` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c05` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c06` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c07` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c08` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c09` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c0a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c0b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c0c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c0d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c0e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c0f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c39` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c3a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c3b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c3c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c3d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c3e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c3f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c54` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c55` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c56` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c57` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c58` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c59` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c5a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c5b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c5c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c5d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c5e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401c5f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401cd9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401cda` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401cdb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401cdc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401cdd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401cde` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401cdf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d54` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d55` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d56` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d57` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d58` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d59` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d5a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d5b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d5c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d5d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d5e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401d5f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401dd5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401dd6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401dd7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401dd8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401dd9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401dda` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ddb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ddc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ddd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401dde` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ddf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e43` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e44` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e45` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e46` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e47` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e48` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e49` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e4a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e4b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e4c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e4d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e4e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401e4f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ed2` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ed3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ed4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ed5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ed6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ed7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ed8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ed9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401eda` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401edb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401edc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401edd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401ede` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401edf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f45` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f46` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f47` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f48` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f49` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f4a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f4b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f4c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f4d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f4e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x401f4f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40202f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020f3` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020f4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020f5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020f6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020f7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020f8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020f9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020fa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020fb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020fc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020fd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020fe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x4020ff` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402944` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402945` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402946` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402947` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402948` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402949` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40294a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40294b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40294c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40294d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40294e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x40294f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402ab8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402ab9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402aba` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402abb` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402abc` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402abd` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402abe` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402abf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402b4b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402b4c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402b4d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402b4e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402b4f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c19` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c1a` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c1b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c1c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c1d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c1e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c1f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c8b` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c8c` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c8d` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c8e` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x402c8f` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403ca4` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403ca5` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403ca6` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403ca7` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403ca8` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403ca9` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403caa` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403cab` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403cac` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403cad` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403cae` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x403caf` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x404957` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x404958` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |
| `0x404959` | `..text` | ⚠ **UNDOC** | `cc` | `int3 ` |

_(…+4591 more; truncated for readability)_

### `out` — 1 sites (0 documented / 1 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x438350` | `..text` | ⚠ **UNDOC** | `ee` | `out dx, al` |

### `rdmsr` — 1 sites (0 documented / 1 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x40a4cd` | `..text` | ⚠ **UNDOC** | `0f32` | `rdmsr ` |

### `rdpmc` — 7 sites (0 documented / 7 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x466638` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x48f768` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x496ee1` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x4a2cc0` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x4aa54b` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x4aa71d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |
| `0x4ab66d` | `..text` | ⚠ **UNDOC** | `0f33` | `rdpmc ` |

### `rdtsc` — 9 sites (0 documented / 9 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x40b657` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x40dce6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x416ed4` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x416ee5` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x416ef6` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x419a42` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x420094` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x4219b8` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |
| `0x421a2f` | `..text` | ⚠ **UNDOC** | `0f31` | `rdtsc ` |

### `swapgs` — 5 sites (0 documented / 5 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x405866` | `..text` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x405b30` | `..text` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x406aba` | `..text` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x407831` | `..text` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |
| `0x41702b` | `..text` | ⚠ **UNDOC** | `0f01f8` | `swapgs ` |

### `syscall` — 26 sites (0 documented / 26 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x40449a` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x432d17` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x4347fb` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x43a92c` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x43aeb4` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x440917` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x4440ce` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x4440d4` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x444273` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x44472d` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x445837` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x44584e` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x445859` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x4458fa` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x44688c` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x4469de` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x44b181` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x44b195` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x44b87f` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x456280` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x4567bf` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x45688a` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x457e38` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x4598c4` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x45e016` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |
| `0x46960d` | `..text` | ⚠ **UNDOC** | `0f05` | `syscall ` |

### `sysret` — 4 sites (0 documented / 4 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x4044d0` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x414ca6` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x424fdb` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |
| `0x4477de` | `..text` | ⚠ **UNDOC** | `0f07` | `sysret ` |

### `ud2` — 1 sites (0 documented / 1 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x41a083` | `..text` | ⚠ **UNDOC** | `0f0b` | `ud2 ` |

### `wbinvd` — 3 sites (0 documented / 3 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x404f90` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x43305e` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |
| `0x44b884` | `..text` | ⚠ **UNDOC** | `0f09` | `wbinvd ` |

### `xgetbv` — 2 sites (0 documented / 2 undocumented)

| VA | section | documented? | raw bytes | disasm |
|---|---|---|---|---|
| `0x429e06` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |
| `0x46a2f1` | `..text` | ⚠ **UNDOC** | `0f01d0` | `xgetbv ` |

