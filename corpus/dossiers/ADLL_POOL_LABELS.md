# adll Pool — Runtime-Decoded Internal Label Table

Dump: `adll_loaded.dmp` (78,524,557 bytes)
Pool pointers: 1626
Unique target VAs: 320
Unique ASCII strings extracted: **59**

## HUGE finding

The pool slot values do NOT point to kernel-API jump stubs. They point to **ASCII string literals** — EAC's internal classification/category/event labels. Each `(K, S)` dispatch pair in §5cv resolves to an **internal label**, not an API function pointer.

## All unique strings in pool targets (sorted by frequency)

| count | string |
|---:|---|
| 16 | `o1` |
| 15 | `LZA` |
| 15 | `LZNA` |
| 15 | `LZB16` |
| 15 | ` identity` |
| 15 | `VeryFast` |
| 14 | `LZNIB` |
| 14 | `SuperFast` |
| 13 | `LZH` |
| 13 | `default` |
| 13 | `BitKnit` |
| 12 | `LZBLW` |
| 12 | `NaN` |
| 12 | `Leviathan` |
| 12 | `Too High` |
| 11 | `Optimal4` |
| 11 | `LZHLW` |
| 11 | `subandf` |
| 11 | `Optimal5` |
| 10 | `HyperFast4` |
| 10 | `Optimal3` |
| 10 | `suband3` |
| 10 | `Optimal2` |
| 10 | `Hydra` |
| 10 | `aggressive` |
| 10 | `Mermaid` |
| 9 | `HyperFast3` |
| 9 | `HyperFast2` |
| 9 | `Optimal1` |
| 9 | `sub` |
| 9 | `disable` |
| 8 | `HyperFast1` |
| 8 | `lamsub` |
| 7 | `Selkie` |
| 6 | `None` |
| 5 | `Normal` |
| 5 | `Inf` |
| 4 | `HyperFas` |
| 4 | `normal` |
| 4 | `FtH` |
| 4 | `n=v_` |
| 3 | `Kraken` |
| 3 | `null` |
| 2 | `Fast` |
| 2 | `_kmgt` |
| 1 | `newlz chunk type` |
| 1 | `newlzf c` |
| 1 | `Supe` |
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

## Pool pointer → label mapping (first 300 unique targets)

| pool target VA | adll canonical RVA | label |
|---|---|---|
| `0x7ffd94b80718` | `0x100718` | `HyperFast4` |
| `0x7ffd94b80738` | `0x100738` | `HyperFast3` |
| `0x7ffd94b80760` | `0x100760` | `newlz chunk type` |
| `0x7ffd94b80780` | `0x100780` | `HyperFast1` |
| `0x7ffd94b80624` | `0x100624` | ` identity` |
| `0x7ffd94b806a0` | `0x1006a0` | `aggressive` |
| `0x7ffd94b80690` | `0x100690` | `aggressive` |
| `0x7ffd94b805f0` | `0x1005f0` | `Kraken` |
| `0x7ffd94b80618` | `0x100618` | ` identity` |
| `0x7ffd94b80790` | `0x100790` | `newlzf chunk type %d = %` |
| `0x7ffd94b80770` | `0x100770` | `newlz chunk type %d = %s [%d->%d` |
| `0x7ffd94b80748` | `0x100748` | `HyperFast2` |
| `0x7ffd94b80728` | `0x100728` | `HyperFast3` |
| `0x7ffd94b80708` | `0x100708` | `HyperFast4` |
| `0x7ffd94b806d0` | `0x1006d0` | `aggressive` |
| `0x7ffd94b8065c` | `0x10065c` | ` identity` |
| `0x7ffd94b80648` | `0x100648` | ` identity` |
| `0x7ffd94b80660` | `0x100660` | ` identity` |
| `0x7ffd94b80674` | `0x100674` | `aggressive` |
| `0x7ffd94b80650` | `0x100650` | ` identity` |
| `0x7ffd94b80668` | `0x100668` | ` identity` |
| `0x7ffd94b8066c` | `0x10066c` | ` identity` |
| `0x7ffd94b80600` | `0x100600` | `Kraken` |
| `0x7ffd94b80700` | `0x100700` | `HyperFast4` |
| `0x7ffd94b806b8` | `0x1006b8` | `aggressive` |
| `0x7ffd94b8062c` | `0x10062c` | ` identity` |
| `0x7ffd94b80640` | `0x100640` | ` identity` |
| `0x7ffd94b806c0` | `0x1006c0` | `aggressive` |
| `0x7ffd94b806b0` | `0x1006b0` | `aggressive` |
| `0x7ffd94b806f8` | `0x1006f8` | `HyperFast4` |
| `0x7ffd94b80610` | `0x100610` | ` identity` |
| `0x7ffd94b806e8` | `0x1006e8` | `aggressive` |
| `0x7ffd94b8063c` | `0x10063c` | ` identity` |
| `0x7ffd94b805ec` | `0x1005ec` | `Kraken` |
| `0x7ffd94b80634` | `0x100634` | ` identity` |
| `0x7ffd94b80758` | `0x100758` | `HyperFast2` |
| `0x7ffd94b8067c` | `0x10067c` | `aggressive` |
| `0x7ffd94b806e0` | `0x1006e0` | `aggressive` |
| `0x7ffd96c549e0` | `0x21d49e0` | `FtH` |
| `0x7ffd96c54a00` | `0x21d4a00` | `FtH` |
| `0x7ffd96c549c0` | `0x21d49c0` | `FtH` |
| `0x7ffd96c549a0` | `0x21d49a0` | `FtH` |
| `0x7ffd96c56da0` | `0x21d6da0` | `n=v_` |
| `0x7ffd96c56dc0` | `0x21d6dc0` | `n=v_` |
| `0x7ffd96c56de0` | `0x21d6de0` | `n=v_` |
| `0x7ffd96c56d80` | `0x21d6d80` | `n=v_` |
