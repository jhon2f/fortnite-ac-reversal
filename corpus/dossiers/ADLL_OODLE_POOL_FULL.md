# adll Oodle Pool — Full Codec Dispatcher Trace

Static pool VA: `0x1821d0500` (`.data+0x20cd500`)  
Runtime loaded base inferred: `0x7ffd94a80000`  
Pool scan window: 6000 slots (first 6000 from pool base)  
Non-null pool pointers: **2102** (adll-internal=1625, other/heap=477, zero slots skipped=3898)

## 1. Pool entry classification

| class | count |
|---|---:|
| data | 974 |
| sub_pool | 605 |
| string | 39 |
| fn_ptr | 6 |
| unmapped | 1 |
| other (heap pointer, runtime-allocated) | 477 |
| zero (empty slot) | 3898 |

## 2. Pool entries by target section

| section | count |
|---|---:|
| `.data` | 1580 |
| `.rdata` | 39 |
| `.text` | 6 |

## 3. Unique codec / preset strings pointed to by the pool (38 primary unique)

| first target VA | refs | string |
|---|---:|---|
| `0x1801005ec` | 1 | `raw` |
| `0x1801005f0` | 1 | `Fast` |
| `0x180100600` | 1 | `Kraken` |
| `0x180100610` | 1 | `normal` |
| `0x180100618` | 1 | `Normal` |
| `0x180100624` | 2 | `None` |
| `0x18010062c` | 1 | `Selkie` |
| `0x180100634` | 1 | `lamsub` |
| `0x18010063c` | 1 | `sub` |
| `0x180100640` | 1 | `Hydra` |
| `0x180100648` | 1 | `LZHLW` |
| `0x180100650` | 1 | `LZBLW` |
| `0x18010065c` | 1 | `LZH` |
| `0x180100660` | 1 | `LZNIB` |
| `0x180100668` | 1 | `LZA` |
| `0x18010066c` | 1 | `LZNA` |
| `0x180100674` | 1 | `LZB16` |
| `0x18010067c` | 1 | `o1` |
| `0x180100690` | 1 | `VeryFast` |
| `0x1801006a0` | 1 | `SuperFast` |
| `0x1801006b0` | 1 | `default` |
| `0x1801006b8` | 1 | `BitKnit` |
| `0x1801006c0` | 1 | `Leviathan` |
| `0x1801006d0` | 1 | `Too High` |
| `0x1801006e0` | 1 | `subandf` |
| `0x1801006e8` | 1 | `aggressive` |
| `0x1801006f8` | 1 | `disable` |
| `0x180100700` | 1 | `Mermaid` |
| `0x180100708` | 1 | `Optimal5` |
| `0x180100718` | 1 | `HyperFast4` |
| `0x180100728` | 1 | `Optimal4` |
| `0x180100738` | 1 | `HyperFast3` |
| `0x180100748` | 1 | `Optimal3` |
| `0x180100758` | 1 | `suband3` |
| `0x180100760` | 1 | `HyperFast2` |
| `0x180100770` | 1 | `Optimal2` |
| `0x180100780` | 1 | `HyperFast1` |
| `0x180100790` | 1 | `Optimal1` |

### 3a. All ASCII strings extracted from pool target 128-byte windows (59 unique — Scout A-equivalent set)

| count | string |
|---:|---|
| 20 | `FtH` |
| 17 | `o1` |
| 16 | `LZA` |
| 16 | `LZNA` |
| 16 | `LZB16` |
| 16 | ` identity` |
| 16 | `VeryFast` |
| 15 | `LZNIB` |
| 15 | `n=v_` |
| 14 | `LZH` |
| 14 | `SuperFast` |
| 13 | `LZBLW` |
| 13 | `NaN` |
| 13 | `default` |
| 13 | `BitKnit` |
| 12 | `LZHLW` |
| 12 | `Leviathan` |
| 12 | `Too High` |
| 11 | `Optimal4` |
| 11 | `Hydra` |
| 11 | `subandf` |
| 11 | `Optimal5` |
| 10 | `HyperFast4` |
| 10 | `Optimal3` |
| 10 | `suband3` |
| 10 | `Optimal2` |
| 10 | `sub` |
| 10 | `aggressive` |
| 10 | `Mermaid` |
| 9 | `HyperFast3` |
| 9 | `HyperFast2` |
| 9 | `Optimal1` |
| 9 | `lamsub` |
| 9 | `disable` |
| 8 | `HyperFast1` |
| 8 | `Selkie` |
| 7 | `None` |
| 5 | `Normal` |
| 5 | `Inf` |
| 4 | `HyperFas` |
| 4 | `normal` |
| 3 | `Kraken` |
| 3 | `null` |
| 2 | `Supe` |
| 2 | `Fast` |
| 2 | `_kmgt` |
| 1 | `newlz chunk type` |
| 1 | `newlzf c` |
| 1 | `newlzf chunk type %d = %` |
| 1 | `newlz chunk type %d = %s [%d->%d` |
| 1 | `%s (%d) ` |
| 1 | `multiarr` |
| 1 | `Leviatha` |
| 1 | `aggr` |
| 1 | `BitK` |
| 1 | `raw` |
| 1 | `defa` |
| 1 | `newlz ch` |
| 1 | `disa` |

## 4. Pool-reader call sites in `.text` (81 sites)

Byte-pattern: REX.W + {0x8B mov, 0x8D lea, 0x89 mov-store} with ModR/M of RIP-relative (rm=101, mod=00) + disp32 landing in pool. Also included: `FF 15`/`FF 25` indirect call/jmp.

Showing first 200:

| site VA | mnemonic | pool slot VA | slot idx |
|---|---|---|---:|
| `0x180011dd8` | lea | `0x1821d09a8` | 149 |
| `0x18002d5bb` | lea | `0x1821d0c20` | 228 |
| `0x180035064` | lea | `0x1821d3dd0` | 1818 |
| `0x180036f16` | lea | `0x1821d3d60` | 1804 |
| `0x18003c5bf` | lea | `0x1821d0cb0` | 246 |
| `0x18003d1ba` | lea | `0x1821d0cd0` | 250 |
| `0x180046689` | lea | `0x1821d0830` | 102 |
| `0x180046785` | lea | `0x1821d0838` | 103 |
| `0x180046827` | lea | `0x1821d0840` | 104 |
| `0x180053908` | lea | `0x1821d34c8` | 1529 |
| `0x18005392d` | lea | `0x1821d3010` | 1378 |
| `0x180053a76` | lea | `0x1821d3090` | 1394 |
| `0x180053acd` | lea | `0x1821d30a0` | 1396 |
| `0x180053eb1` | lea | `0x1821d32c8` | 1465 |
| `0x180053f8c` | lea | `0x1821d3358` | 1483 |
| `0x180053fd1` | lea | `0x1821d33e8` | 1501 |
| `0x18005420b` | lea | `0x1821d3dd0` | 1818 |
| `0x180054312` | lea | `0x1821d34c8` | 1529 |
| `0x180054352` | lea | `0x1821d3010` | 1378 |
| `0x180054403` | lea | `0x1821d34c8` | 1529 |
| `0x180054443` | lea | `0x1821d3010` | 1378 |
| `0x180054547` | lea | `0x1821d34c8` | 1529 |
| `0x18005458f` | lea | `0x1821d3010` | 1378 |
| `0x180056e41` | lea | `0x1821d34d8` | 1531 |
| `0x180066375` | mov | `0x1821d3e18` | 1827 |
| `0x180066397` | mov | `0x1821d3e18` | 1827 |
| `0x1800663a9` | mov | `0x1821d3e10` | 1826 |
| `0x1800663bb` | mov | `0x1821d3e18` | 1827 |
| `0x1800663dd` | mov | `0x1821d3e18` | 1827 |
| `0x1800663ef` | mov | `0x1821d3e10` | 1826 |
| `0x180066401` | mov | `0x1821d3e18` | 1827 |
| `0x180066423` | mov | `0x1821d3e18` | 1827 |
| `0x180066435` | mov | `0x1821d3e10` | 1826 |
| `0x180066447` | mov | `0x1821d3e18` | 1827 |
| `0x180066469` | mov | `0x1821d3e18` | 1827 |
| `0x18006647a` | mov | `0x1821d3e10` | 1826 |
| `0x1800664f2` | lea | `0x1821d0848` | 105 |
| `0x180066561` | lea | `0x1821d0868` | 109 |
| `0x1800665d0` | lea | `0x1821d0888` | 113 |
| `0x18006663f` | lea | `0x1821d08a8` | 117 |
| `0x18006991c` | lea | `0x1821d0cc0` | 248 |
| `0x18007f550` | lea | `0x1821d0cc0` | 248 |
| `0x18008f39e` | lea | `0x1821d0848` | 105 |
| `0x18008f3de` | lea | `0x1821d0868` | 109 |
| `0x18008f41b` | lea | `0x1821d0888` | 113 |
| `0x18008f467` | lea | `0x1821d08a8` | 117 |
| `0x18008f530` | mov | `0x1821d0d38` | 263 |
| `0x18008f541` | mov | `0x1821d0d38` | 263 |
| `0x18008f571` | mov_store | `0x1821d0d30` | 262 |
| `0x18008f616` | mov | `0x1821d0dc0` | 280 |
| `0x18008f632` | mov_store | `0x1821d0dc0` | 280 |
| `0x18008f671` | mov_store | `0x1821d0d30` | 262 |
| `0x18008f69b` | mov | `0x1821d0d38` | 263 |
| `0x180090495` | mov | `0x1821d3b10` | 1730 |
| `0x18009049c` | mov | `0x1821d3b18` | 1731 |
| `0x1800c9ca9` | call_ind | `0x1821d0670` | 46 |
| `0x1800c9ecf` | mov | `0x1821d0960` | 140 |
| `0x1800c9efc` | mov | `0x1821d0968` | 141 |
| `0x1800c9fdb` | mov | `0x1821d0968` | 141 |
| `0x1800ca19c` | mov | `0x1821d0978` | 143 |
| `0x1800ca2d5` | mov | `0x1821d0980` | 144 |
| `0x1800ca453` | mov | `0x1821d0988` | 145 |
| `0x1800ca9cc` | mov | `0x1821d0950` | 138 |
| `0x1800caab6` | mov | `0x1821d0668` | 45 |
| `0x1800cab60` | mov | `0x1821d0678` | 47 |
| `0x1800cad00` | mov | `0x1821d0910` | 130 |
| `0x1800cad20` | mov | `0x1821d0918` | 131 |
| `0x1800ccaba` | lea | `0x1821d0698` | 51 |
| `0x1800d4001` | lea | `0x1821d0698` | 51 |
| `0x1800da1f7` | lea | `0x1821d0698` | 51 |
| `0x1800dc4ea` | lea | `0x1821d07f8` | 95 |
| `0x1800dc4f3` | lea | `0x1821d07e0` | 92 |
| `0x1800dc7c5` | lea | `0x1821d07f8` | 95 |
| `0x1800dc7ce` | lea | `0x1821d07e0` | 92 |
| `0x1800dc905` | lea | `0x1821d07f8` | 95 |
| `0x1800dc90e` | lea | `0x1821d07e0` | 92 |
| `0x1800dcb3a` | lea | `0x1821d07f8` | 95 |
| `0x1800dcb43` | lea | `0x1821d07e0` | 92 |
| `0x1800dcb75` | lea | `0x1821d07f8` | 95 |
| `0x1800dcba8` | lea | `0x1821d07f8` | 95 |
| `0x1800dcbb1` | lea | `0x1821d07e0` | 92 |

## 5. Enclosing dispatcher functions (24 unique)

Each function below contains at least one `.text` instruction that reads/writes a pool slot. These are the codec-dispatcher functions.

| fn start VA | fn end VA | size | pool reads |
|---|---|---:|---:|
| `0x18008f1b6` | `0x1800969b4` | 30718 | 13 |
| `0x1800dc060` | `0x1800ddd84` | 7460 | 11 |
| `0x18005394a` | `0x180054284` | 2362 | 6 |
| `0x1800c9ce0` | `0x1800ca51c` | 2108 | 6 |
| `0x180034dc0` | `0x18003b148` | 25480 | 2 |
| `0x180053865` | `0x18005394a` | 229 | 2 |
| `0x180054284` | `0x18005436a` | 230 | 2 |
| `0x18005436a` | `0x1800544b5` | 331 | 2 |
| `0x1800544b5` | `0x1800545aa` | 245 | 2 |
| `0x18002d090` | `0x18002ddb1` | 3361 | 1 |
| `0x18003c544` | `0x18003c675` | 305 | 1 |
| `0x18003d13f` | `0x18003d28c` | 333 | 1 |
| `0x1800465f5` | `0x18004669c` | 167 | 1 |
| `0x18004669c` | `0x180046796` | 250 | 1 |
| `0x180046796` | `0x18004683a` | 164 | 1 |
| `0x180056cd0` | `0x18005700a` | 826 | 1 |
| `0x180066ce2` | `0x18006aa70` | 15758 | 1 |
| `0x18007e860` | `0x18008dfc3` | 63331 | 1 |
| `0x1800c9960` | `0x1800c9cc5` | 869 | 1 |
| `0x1800ca980` | `0x1800caa5c` | 220 | 1 |
| `0x1800caa60` | `0x1800cab52` | 242 | 1 |
| `0x1800cca80` | `0x1800cd247` | 1991 | 1 |
| `0x1800d3fc0` | `0x1800d49f2` | 2610 | 1 |
| `0x1800da1c0` | `0x1800da892` | 1746 | 1 |

## 6. Oodle API strings in image (24 unique)

| string VA | string | xref count |
|---|---|---:|
| `0x180100600` | `Kraken` | 0 |
| `0x18010062c` | `Selkie` | 0 |
| `0x180100640` | `Hydra` | 0 |
| `0x180100648` | `LZHLW` | 0 |
| `0x180100650` | `LZBLW` | 0 |
| `0x18010065c` | `LZH` | 0 |
| `0x180100660` | `LZNIB` | 0 |
| `0x180100668` | `LZA` | 0 |
| `0x18010066c` | `LZNA` | 0 |
| `0x180100674` | `LZB16` | 0 |
| `0x180100690` | `VeryFast` | 0 |
| `0x1801006a0` | `SuperFast` | 0 |
| `0x1801006b8` | `BitKnit` | 0 |
| `0x1801006c0` | `Leviathan` | 0 |
| `0x180100700` | `Mermaid` | 0 |
| `0x180100708` | `Optimal5` | 0 |
| `0x180100718` | `HyperFast4` | 0 |
| `0x180100728` | `Optimal4` | 0 |
| `0x180100738` | `HyperFast3` | 0 |
| `0x180100748` | `Optimal3` | 0 |
| `0x180100760` | `HyperFast2` | 0 |
| `0x180100770` | `Optimal2` | 0 |
| `0x180100780` | `HyperFast1` | 0 |
| `0x180100790` | `Optimal1` | 0 |

## 7. Oodle API call sites referenced from pool-dispatchers (0 sites)

Any `.text` instruction whose RIP-relative target is an Oodle string VA, AND whose enclosing RUNTIME_FUNCTION is one of the dispatcher functions.

| site VA | mnemonic | Oodle target VA | enclosing fn |
|---|---|---|---|

## 8. Oodle version hint

**Version inference**: `Oodle 2.6.x - 2.8.x (pre-2.9.0): Leviathan + BitKnit + legacy LZ co-present`

Evidence:
- codec names present in pool / image: `BitKnit`, `Kraken`, `LZA`, `LZBLW`, `LZH`, `LZHLW`, `LZNA`, `LZNIB`, `Leviathan`, `Mermaid`, `Selkie`
- `Leviathan` present → Oodle >= 2.6.0
- `BitKnit` present → Oodle < 2.9.0 (BitKnit removed in 2.9.0)
- Legacy LZ codec names present → Oodle < 2.9.0 (LZA / LZH / LZHLW / LZBLW / LZNA / LZNIB removed in 2.9.0)

No `Oodle`-prefixed version banner found; version derived from codec co-presence only.
