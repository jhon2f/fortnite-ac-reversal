# EAC Every `rep` + String-Op Prefix

Generated: 2026-11-23 14:09:52

Every `rep movs/stos/scas/cmps/lods/ins/outs` and bare string-op instruction across every PE.  VMP typically avoids these; their presence indicates native code paths.

## Summary

| binary | total rep/string-op insns |
|---|---:|
| driver | 395 |
| bdll | 360 |
| adll | 132 |
| eossdk | 3 |
| launcher | 170 |
| svc | 598 |
| **TOTAL** | **1,658** |

## driver

| mnemonic | count | sample VA |
|---|---:|---|
| `movsd` | 274 | `0x1404e3098` |
| `movsx` | 80 | `0x14000cedf` |
| `movsxd` | 40 | `0x14000571d` |
| `rep stosq` | 1 | `0x140008381` |

## bdll

| mnemonic | count | sample VA |
|---|---:|---|
| `movsd` | 295 | `0x18000b810` |
| `movsxd` | 50 | `0x180005415` |
| `movsx` | 14 | `0x1800050d4` |
| `cmpsd` | 1 | `0x18000a065` |

## adll

| mnemonic | count | sample VA |
|---|---:|---|
| `movsxd` | 43 | `0x18000f900` |
| `movss` | 36 | `0x18002f5dd` |
| `movsx` | 27 | `0x18000f5d1` |
| `movsd` | 22 | `0x18003f72e` |
| `rep movsd` | 3 | `0x1800a6ca6` |
| `rep stosq` | 1 | `0x180001021` |

## eossdk

| mnemonic | count | sample VA |
|---|---:|---|
| `movsxd` | 3 | `0x180001da8` |

## launcher

| mnemonic | count | sample VA |
|---|---:|---|
| `movsxd` | 147 | `0x140003c6a` |
| `movsx` | 20 | `0x140001b70` |
| `movsd` | 3 | `0x1400518c2` |

## svc

| mnemonic | count | sample VA |
|---|---:|---|
| `movsd` | 570 | `0x402b5f` |
| `movsx` | 17 | `0x401a00` |
| `outsb` | 5 | `0x4375dd` |
| `movss` | 2 | `0x4178b0` |
| `outsd` | 2 | `0x4376e5` |
| `scasb` | 1 | `0x437398` |
| `cmpsb` | 1 | `0x438694` |

