# EAC Function Boundaries — every RUNTIME_FUNCTION entry

Generated: 2026-12-06 13:18:34

The PE Exception Directory (`.pdata`) lists every function the compiler recognized with structured exception / unwind information.  **This is the authoritative function-boundary list for every x64 PE** — the real boundaries the Windows unwinder uses at runtime.  Every entry below is the pair (BeginAddress, EndAddress) of a real function recognized by the PE.

| binary | RUNTIME_FUNCTION entries | smallest | largest | mean size | bytes covered |
|---|---:|---:|---:|---:|---:|
| driver | 5,602 | 5 | 31,744 | 282 | 1,583,717 |
| bdll | 2,894 | 1 | 105,038 | 712 | 2,061,339 |
| adll | 689 | 5 | 63,331 | 1,313 | 905,057 |
| eossdk | 80,826 | 1 | 41,490 | 309 | 24,992,355 |
| launcher | 12,995 | 1 | 31,541 | 220 | 2,868,877 |
| **TOTAL** | **103,006** | — | — | — | — |

## Function-size distribution per PE

| binary | tiny (≤32 B) | small (33-128 B) | medium (129-512 B) | large (513-2048 B) | big (2k-16k B) | huge (≥16k B) |
|---|---:|---:|---:|---:|---:|---:|
| driver | 61 | 4210 | 737 | 458 | 133 | 3 |
| bdll | 95 | 850 | 1053 | 657 | 234 | 5 |
| adll | 25 | 46 | 286 | 256 | 67 | 9 |
| eossdk | 13161 | 35028 | 22290 | 8139 | 2182 | 26 |
| launcher | 2477 | 5765 | 3606 | 1015 | 130 | 2 |

## Top-5 largest functions per PE (potential dispatcher / VMP region)

### driver

| rank | begin VA | end VA | size |
|---:|---|---|---:|
| 1 | `0x140385000` | `0x14038cc00` | 31,744 |
| 2 | `0x1401ef684` | `0x1401f488e` | 21,002 |
| 3 | `0x1402058f2` | `0x14020a6b3` | 19,905 |
| 4 | `0x14020065c` | `0x140204346` | 15,594 |
| 5 | `0x1400c7788` | `0x1400cb129` | 14,753 |

### bdll

| rank | begin VA | end VA | size |
|---:|---|---|---:|
| 1 | `0x1800ac576` | `0x1800c5fc4` | 105,038 |
| 2 | `0x1800f4d14` | `0x1800fa26e` | 21,850 |
| 3 | `0x1801ede68` | `0x1801f2937` | 19,151 |
| 4 | `0x18006093e` | `0x180064cae` | 17,264 |
| 5 | `0x18017cb02` | `0x180180cb5` | 16,819 |

### adll

| rank | begin VA | end VA | size |
|---:|---|---|---:|
| 1 | `0x18007e860` | `0x18008dfc3` | 63,331 |
| 2 | `0x18008f1b6` | `0x1800969b4` | 30,718 |
| 3 | `0x180077d06` | `0x18007e4cc` | 26,566 |
| 4 | `0x18002e840` | `0x180034c93` | 25,683 |
| 5 | `0x180034dc0` | `0x18003b148` | 25,480 |

### eossdk

| rank | begin VA | end VA | size |
|---:|---|---|---:|
| 1 | `0x18095e9c0` | `0x180968bd2` | 41,490 |
| 2 | `0x18085c6d0` | `0x1808639d4` | 29,444 |
| 3 | `0x180309670` | `0x18031096c` | 29,436 |
| 4 | `0x1803b0640` | `0x1803b7720` | 28,896 |
| 5 | `0x180eb8016` | `0x180ebec25` | 27,663 |

### launcher

| rank | begin VA | end VA | size |
|---:|---|---|---:|
| 1 | `0x14004caa0` | `0x1400545d5` | 31,541 |
| 2 | `0x140171450` | `0x14017639c` | 20,300 |
| 3 | `0x1400ed410` | `0x1400f112d` | 15,645 |
| 4 | `0x140049260` | `0x14004bf78` | 11,544 |
| 5 | `0x140146bc0` | `0x1401497b4` | 11,252 |

Full list for `driver`: `RUNTIME_FUNCTIONS_driver.txt` (5,602 entries)

Full list for `bdll`: `RUNTIME_FUNCTIONS_bdll.txt` (2,894 entries)

Full list for `adll`: `RUNTIME_FUNCTIONS_adll.txt` (689 entries)

Full list for `eossdk`: `RUNTIME_FUNCTIONS_eossdk.txt` (80,826 entries)

Full list for `launcher`: `RUNTIME_FUNCTIONS_launcher.txt` (12,995 entries)

