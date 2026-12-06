# VMP Orphan-Exit Reclassification

- Binary: `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys`
- ImageBase: `0x140000000`
- Scan window per handler: **2048 bytes**
- Handler-start signature: `49 8b 04 24` (mov rax, [r12])

## Executable sections enumerated

| Name | VA | Size | Characteristics | CODE flag |
|------|----|------|-----------------|-----------|
| `.text` | `0x140001000` | `0x27b464` | `0x68000020` | yes |
| `<anon>` | `0x140385000` | `0x7c00` | `0x68000020` | yes |
| `<anon>` | `0x14038d000` | `0x28b9000` | `0x68000000` | NO |

> The anon-exec section at `0x14038d000` has characteristics `0x68000000` (READ|EXECUTE|SCN_MEM_NOT_PAGED) and lacks the `IMAGE_SCN_CNT_CODE` bit (`0x00000020`).  Scanners that filter by the CODE flag miss the entire VMP payload.  Filter by `MEM_EXECUTE` (`0x20000000`) instead.

## Handler-start totals

- **Total handler-start sites rebuilt: 16456**
- Unclassified (no exit in 2048 B): 0

## Earliest-exit mnemonic breakdown

| Class | Count | % of total |
|-------|------:|-----------:|
| `jmp_rax` | 8010 | 48.68% |
| `ret` | 1537 | 9.34% |
| `syscall` | 6 | 0.04% |
| `int` | 1256 | 7.63% |
| `tailcall_rel32` | 1444 | 8.77% |
| `call_rel32` | 2675 | 16.26% |
| `jmp_indirect` | 192 | 1.17% |
| `call_indirect` | 136 | 0.83% |
| `hlt` | 1200 | 7.29% |
| `none_found` | 0 | 0.00% |

## Cross-check against the Stage-5 baseline

- `jmp rax` handlers (expected ~13,842): **8010**
- orphan-exit handlers (not jmp rax, expected ~2,615): **8446**

### Methodology note (why these numbers differ from the baseline)

The Stage-5 baseline searched for the FF E0 byte sequence within a 500-byte window and treated any occurrence as the handler's exit.  Here, the task required recording the **earliest** occurrence of *each* exit-shaped byte pattern and classifying the handler by the earliest one.  Because the forwarding template contains three MOVABS imm64 instructions totalling 24 effectively-random bytes per handler, and because `C3`, `E8`, `E9`, `CD`, `F4` are all single-byte opcodes, those imm fields regularly produce **spurious** earliest-exit matches that precede the real `FF E0`.  The resulting classification is therefore a byte-pattern survey of the handler payload, not an instruction-level classification.  In particular the high `call_rel32` / `ret` / `int` / `hlt` counts reflect random immediate bytes much more than real control-flow exits.  Structural classification (what instruction is **actually** at the handler's terminal position) requires full linear disassembly starting from the handler-start VA, which is out of scope for this stage's byte-scan deliverable.

Consequently the 0 count of `tailcall_rel32` targets that land at another known handler start is also expected: the `E9` bytes picked up by this scan are overwhelmingly imm-field false positives, so their resolved rel32 targets are effectively random addresses.  To recover real VM-internal chain continuations the next stage must walk each handler with an x86 disassembler.

## How many exit classes does each handler expose in-window?

| Distinct exit classes seen | handler count |
|---------------------------:|--------------:|
| 2 | 1 |
| 3 | 20 |
| 4 | 310 |
| 5 | 2365 |
| 6 | 5966 |
| 7 | 5987 |
| 8 | 1793 |
| 9 | 14 |

## Deep dive: tail-call (E9 rel32) handlers

- E9-earliest handlers: **1444**
- E9 target lands at ANOTHER known handler-start: **0**
- E9 target lands elsewhere (VMEXIT/dispatcher/gateway): **1444**

### E9 target landing-section distribution

| Section | count |
|---------|------:|
| `<outside-exec>` | 1296 |
| `<anon>` | 146 |
| `.text` | 2 |

### Top 25 shared E9 destinations (candidate gateways)

| Target VA | fan-in | at handler-start? |
|-----------|-------:|:------------------|
| `0x13cd00f09` | 1 | NO |
| `0x196345065` | 1 | NO |
| `0x184fb3179` | 1 | NO |
| `0x189c2baff` | 1 | NO |
| `0xf228ab71` | 1 | NO |
| `0x189c1ebd4` | 1 | NO |
| `0x187ecd8d5` | 1 | NO |
| `0x108024260` | 1 | NO |
| `0x16adfaeb3` | 1 | NO |
| `0x141497c87` | 1 | NO |
| `0x1010276a5` | 1 | NO |
| `0x13fc93159` | 1 | NO |
| `0x13f299c37` | 1 | NO |
| `0x140bfa4ec` | 1 | NO |
| `0x10102b426` | 1 | NO |
| `0x150a53ce8` | 1 | NO |
| `0x1649668bc` | 1 | NO |
| `0x1a4e1e77b` | 1 | NO |
| `0x1885f5848` | 1 | NO |
| `0x13fc9eeec` | 1 | NO |
| `0x189c41c62` | 1 | NO |
| `0x1414c1a59` | 1 | NO |
| `0xcbcc1e86` | 1 | NO |
| `0x1a5d5b47b` | 1 | NO |
| `0x189c4d0e5` | 1 | NO |

## Sample handler VAs per class (first 20)

### `jmp_rax` (8010 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x14000ad87` | +63 | `ffe0` |
| `0x14000ae9c` | +63 | `ffe0` |
| `0x14000b044` | +63 | `ffe0` |
| `0x14000b085` | +63 | `ffe0` |
| `0x14000b15a` | +63 | `ffe0` |
| `0x14000b19b` | +63 | `ffe0` |
| `0x14000b39a` | +143 | `ffe0` |
| `0x14000b486` | +81 | `ffe0` |
| `0x14000b4d9` | +63 | `ffe0` |
| `0x14000b51a` | +63 | `ffe0` |
| `0x14000b796` | +63 | `ffe0` |
| `0x14000b82a` | +111 | `ffe0` |
| `0x14000b89b` | +63 | `ffe0` |
| `0x14000b9d5` | +63 | `ffe0` |
| `0x14000ba16` | +81 | `ffe0` |
| `0x14000ba69` | +63 | `ffe0` |
| `0x14000e7c0` | +63 | `ffe0` |
| `0x14000e854` | +63 | `ffe0` |
| `0x14000e895` | +63 | `ffe0` |
| `0x14000e9be` | +63 | `ffe0` |

### `ret` (1537 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x14000b8dc` | +13 | `c3` |
| `0x14000b91d` | +46 | `c3` |
| `0x14000e801` | +29 | `c3` |
| `0x14000f00e` | +93 | `c3` |
| `0x14000f8d9` | +46 | `c3` |
| `0x140010279` | +11 | `c3` |
| `0x1400131d2` | +6 | `c3` |
| `0x140014fc8` | +133 | `c3` |
| `0x140015894` | +9 | `c3` |
| `0x140015e70` | +42 | `c3` |
| `0x140016bb8` | +45 | `c3` |
| `0x140019192` | +57 | `c3` |
| `0x140019c1a` | +45 | `c3` |
| `0x140019d0e` | +8 | `c3` |
| `0x14001ea31` | +7 | `c3` |
| `0x14001f1c6` | +56 | `c3` |
| `0x140021d8b` | +27 | `c3` |
| `0x14003a9a9` | +29 | `c3` |
| `0x14003ac51` | +12 | `c3` |
| `0x14003b016` | +68 | `c3` |

### `syscall` (6 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x1401749e2` | +53 | `0f05` |
| `0x140a90a50` | +145 | `0f05` |
| `0x1418c67d3` | +27 | `0f05` |
| `0x141a9158a` | +9 | `0f05` |
| `0x1424584f4` | +24 | `0f05` |
| `0x1429b6016` | +53 | `0f05` |

### `int` (1256 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x14000b0c6` | +54 | `cd7d` |
| `0x14000b7d7` | +71 | `cd3e` |
| `0x14000e920` | +29 | `cd8d` |
| `0x1400121e0` | +8 | `cdb3` |
| `0x140012630` | +12 | `cd5d` |
| `0x140012b5c` | +9 | `cd21` |
| `0x140012ef1` | +12 | `cd8a` |
| `0x1400163f4` | +42 | `cd74` |
| `0x14001649a` | +30 | `cd48` |
| `0x140016936` | +28 | `cd24` |
| `0x1400183b3` | +75 | `cd1d` |
| `0x140018fa0` | +57 | `cd26` |
| `0x140019343` | +24 | `cd09` |
| `0x14001e792` | +7 | `cd7e` |
| `0x140033843` | +17 | `cd48` |
| `0x140037ee8` | +8 | `cd60` |
| `0x14003a9ea` | +29 | `cd27` |
| `0x14003aea8` | +12 | `cde0` |
| `0x14003beaf` | +12 | `cd98` |
| `0x14003c20d` | +29 | `cdc5` |

### `tailcall_rel32` (1444 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x14000aedd` | +8 | `e91f60cffc` |
| `0x14000b107` | +41 | `e9309f3356` |
| `0x14000b55b` | +54 | `e9e37bfa44` |
| `0x14000b994` | +30 | `e94801c249` |
| `0x14000e5db` | +23 | `e97ac527b2` |
| `0x14000ea7a` | +13 | `e94801c149` |
| `0x14000f0dd` | +23 | `e9dce7eb47` |
| `0x14000f950` | +58 | `e9d14801c8` |
| `0x1400123ba` | +53 | `e9bf8ade2a` |
| `0x1400124cf` | +28 | `e997574801` |
| `0x140012e45` | +12 | `e94f4801c1` |
| `0x140012fd1` | +59 | `e94801c8ff` |
| `0x140015725` | +108 | `e9a14428ff` |
| `0x140015ca0` | +39 | `e92048be00` |
| `0x140016b36` | +12 | `e9df4801c1` |
| `0x1400197a7` | +9 | `e933a5a310` |
| `0x14001df50` | +30 | `e949899424` |
| `0x14001ec48` | +9 | `e925fbdf64` |
| `0x14001ed23` | +10 | `e9166b5d48` |
| `0x14001ed64` | +59 | `e94801c8ff` |

### `call_rel32` (2675 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x14000af5b` | +84 | `e84801c249` |
| `0x14000b359` | +24 | `e8068799f8` |
| `0x14000ed51` | +13 | `e84801c149` |
| `0x14000f1a0` | +46 | `e86a804801` |
| `0x14001089a` | +157 | `e848baccd8` |
| `0x140014d3b` | +9 | `e89622205b` |
| `0x1400184a3` | +13 | `e84801c149` |
| `0x140018656` | +36 | `e84e63e463` |
| `0x14001912d` | +24 | `e8ccace518` |
| `0x14001e140` | +6 | `e8daa4d106` |
| `0x14001e44f` | +40 | `e809836360` |
| `0x14001ece2` | +6 | `e832737312` |
| `0x140021ab6` | +11 | `e8ffd44801` |
| `0x140037ea7` | +9 | `e8edc06634` |
| `0x14003803d` | +23 | `e8b8edc512` |
| `0x14003a7f9` | +24 | `e8b9241567` |
| `0x14003ab85` | +52 | `e81a929ffc` |
| `0x14003b37c` | +57 | `e8e3634801` |
| `0x14003b3f4` | +8 | `e87b010b5c` |
| `0x14003b58c` | +7 | `e80129bcfe` |

### `jmp_indirect` (192 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x140012d62` | +56 | `ff2568744801` |
| `0x140016d70` | +64 | `ff653b` |
| `0x1400184f3` | +53 | `ffa7f707502b` |
| `0x140039c9b` | +12 | `ff20` |
| `0x140039cdc` | +27 | `ff26` |
| `0x14003b095` | +73 | `ffe2` |
| `0x14003d540` | +52 | `ff23` |
| `0x140048d0d` | +71 | `ff640ac4` |
| `0x140060166` | +25 | `ff21` |
| `0x140066148` | +55 | `ff636b` |
| `0x140077170` | +50 | `ffe1` |
| `0x140083517` | +9 | `ffa7b7a6b948` |
| `0x140089c0d` | +12 | `ffa34801c149` |
| `0x14008afe5` | +27 | `ffa6d2b24989` |
| `0x140094dd3` | +23 | `ffa06215cef1` |
| `0x1400a7650` | +39 | `ffe2` |
| `0x1400af0a7` | +24 | `ffe4` |
| `0x1400b8808` | +24 | `ff64fe86` |
| `0x1400bf289` | +114 | `ffe1` |
| `0x1400c0f04` | +8 | `ffe4` |

### `call_indirect` (136 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x140016ffe` | +74 | `ff10` |
| `0x140019a15` | +8 | `ff9766f39243` |
| `0x140045b7b` | +26 | `ff57d9` |
| `0x14005084a` | +53 | `ff91a6810199` |
| `0x14005bc4e` | +41 | `ffd2` |
| `0x14007712f` | +26 | `ff9554e4f248` |
| `0x140089a99` | +10 | `ff91219e4801` |
| `0x1400b1dac` | +58 | `ff924801c8ff` |
| `0x1400b5698` | +6 | `ff55f3` |
| `0x1400d5d43` | +8 | `ff53bc` |
| `0x1400dddc6` | +56 | `ff10` |
| `0x1400e0565` | +24 | `ff5322` |
| `0x1400ea7bd` | +57 | `ff90344801c8` |
| `0x1400f0d2c` | +6 | `ff10` |
| `0x14011a525` | +25 | `ff525a` |
| `0x1401369a7` | +27 | `ff5773` |
| `0x140143ed2` | +8 | `ff16` |
| `0x14014a74b` | +73 | `ffd3` |
| `0x1401569e5` | +58 | `ff12` |
| `0x14015a3f7` | +24 | `ffd1` |

### `hlt` (1200 total)

| handler VA | exit offset | exit bytes |
|------------|------------:|------------|
| `0x1400127d4` | +47 | `f4` |
| `0x140012a61` | +52 | `f4` |
| `0x140012dfd` | +11 | `f4` |
| `0x140013ac3` | +58 | `f4` |
| `0x140015b4b` | +11 | `f4` |
| `0x140016b77` | +26 | `f4` |
| `0x140016c09` | +12 | `f4` |
| `0x14001894c` | +48 | `f4` |
| `0x1400190ec` | +12 | `f4` |
| `0x14001e9f0` | +9 | `f4` |
| `0x14001eda5` | +59 | `f4` |
| `0x14001ef5a` | +23 | `f4` |
| `0x14001ef9b` | +6 | `f4` |
| `0x140021a22` | +72 | `f4` |
| `0x140021dcc` | +8 | `f4` |
| `0x140037915` | +7 | `f4` |
| `0x140037a25` | +11 | `f4` |
| `0x140037b60` | +10 | `f4` |
| `0x140037cca` | +27 | `f4` |
| `0x140039d2f` | +55 | `f4` |
