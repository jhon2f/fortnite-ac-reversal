# adll Oodle Dispatcher Deep Classification (Stage 24)

Dispatcher set identified in Stage 14 (24 .text functions that read the Oodle pool at `0x1821d0500`).  This report classifies each dispatcher's codec role, downstream call graph, and upstream consumers.

Dispatchers analyzed: **24**

## 1. Top-5 dispatcher deep-dive

| fn VA | size | pool reads | insns | branches | calls (direct) | indirect calls | mem refs | role |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `0x18008f1b6` | 30718 | 13 | 572 | 48 | 45 | 1 | 243 | decompress |
| `0x1800dc060` | 7460 | 11 | 813 | 130 | 2 | 0 | 269 | decompress |
| `0x18005394a` | 2362 | 6 | 445 | 5 | 13 | 0 | 112 | decompress |
| `0x1800c9ce0` | 2108 | 6 | 504 | 91 | 20 | 0 | 187 | decompress |
| `0x180034dc0` | 25480 | 2 | 561 | 22 | 12 | 5 | 187 | decompress |

### 1.1. Dispatcher `0x18008f1b6`

- Range: `0x18008f1b6` .. `0x1800969b4` (30718 bytes)
- Disassembled first 3072 bytes (572 instructions)
- Branches: 48  |  Memory refs: 243
- Direct calls: 45; indirect call sites: 1
- Pool-slot reads: 13
- Codec signatures hit: (none)
- Buffer-size immediates observed just-before CALL: 0x4d55×1
- Role classification: **decompress**

### 1.2. Dispatcher `0x1800dc060`

- Range: `0x1800dc060` .. `0x1800ddd84` (7460 bytes)
- Disassembled first 3072 bytes (813 instructions)
- Branches: 130  |  Memory refs: 269
- Direct calls: 2; indirect call sites: 0
- Pool-slot reads: 11
- Codec signatures hit: (none)
- Buffer-size immediates: (none in r8/rdx just before CALL)
- Role classification: **decompress**

### 1.3. Dispatcher `0x18005394a`

- Range: `0x18005394a` .. `0x180054284` (2362 bytes)
- Disassembled first 2362 bytes (445 instructions)
- Branches: 5  |  Memory refs: 112
- Direct calls: 13; indirect call sites: 0
- Pool-slot reads: 6
- Codec signatures hit: (none)
- Buffer-size immediates: (none in r8/rdx just before CALL)
- Role classification: **decompress**

### 1.4. Dispatcher `0x1800c9ce0`

- Range: `0x1800c9ce0` .. `0x1800ca51c` (2108 bytes)
- Disassembled first 2108 bytes (504 instructions)
- Branches: 91  |  Memory refs: 187
- Direct calls: 20; indirect call sites: 0
- Pool-slot reads: 6
- Codec signatures hit: kraken_chunk_min×1
- Buffer-size immediates: (none in r8/rdx just before CALL)
- Role classification: **decompress**

### 1.5. Dispatcher `0x180034dc0`

- Range: `0x180034dc0` .. `0x18003b148` (25480 bytes)
- Disassembled first 3072 bytes (561 instructions)
- Branches: 22  |  Memory refs: 187
- Direct calls: 12; indirect call sites: 5
- Pool-slot reads: 2
- Codec signatures hit: (none)
- Buffer-size immediates: (none in r8/rdx just before CALL)
- Role classification: **decompress**

## 2. Codec-operation classification (all dispatchers)

| fn VA | size | pool reads | role | top signature | buf-size immediates |
|---|---:|---:|---|---|---|
| `0x18008f1b6` | 30718 | 13 | decompress | - | 0x4d55 |
| `0x1800dc060` | 7460 | 11 | decompress | - | - |
| `0x18005394a` | 2362 | 6 | decompress | - | - |
| `0x1800c9ce0` | 2108 | 6 | decompress | kraken_chunk_min | - |
| `0x180034dc0` | 25480 | 2 | decompress | - | - |
| `0x18005436a` | 331 | 2 | query | - | - |
| `0x1800544b5` | 245 | 2 | query | - | - |
| `0x180054284` | 230 | 2 | query | - | - |
| `0x180053865` | 229 | 2 | query | - | - |
| `0x18007e860` | 63331 | 1 | decompress | - | - |
| `0x180066ce2` | 15758 | 1 | decompress | - | - |
| `0x18002d090` | 3361 | 1 | decompress | - | - |
| `0x1800d3fc0` | 2610 | 1 | decompress | - | - |
| `0x1800cca80` | 1991 | 1 | unknown | - | - |
| `0x1800da1c0` | 1746 | 1 | unknown | - | - |
| `0x1800c9960` | 869 | 1 | init | - | - |
| `0x180056cd0` | 826 | 1 | unknown | - | - |
| `0x18003d13f` | 333 | 1 | query | - | - |
| `0x18003c544` | 305 | 1 | query | - | - |
| `0x18004669c` | 250 | 1 | query | - | - |
| `0x1800caa60` | 242 | 1 | unknown | - | - |
| `0x1800ca980` | 220 | 1 | unknown | - | - |
| `0x1800465f5` | 167 | 1 | query | - | - |
| `0x180046796` | 164 | 1 | query | - | - |

## 3. Dispatcher -> downstream call graph (one hop)

For each dispatcher, direct E8-relative call targets (first 8) and indirect-call site count.

| fn VA | direct targets (first 8) | indirect call sites |
|---|---|---:|
| `0x18008f1b6` | `0x180004462`, `0x1800e87c0`, `0x18000afec`, `0x1800e87c0`, `0x18000afec`, `0x1800e87c0`, `0x18000afec`, `0x180007838` | 1 |
| `0x1800dc060` | `0x1800dbc40`, `0x1800dbc40` | 0 |
| `0x18005394a` | `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0` | 0 |
| `0x1800c9ce0` | `0x1800cad70`, `0x1800cad00`, `0x1800cad20`, `0x1800cad80`, `0x1800cad80`, `0x1800cad00`, `0x1800cad20`, `0x1800ca980` | 0 |
| `0x180034dc0` | `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e8c60` | 5 |
| `0x18005436a` | - | 0 |
| `0x1800544b5` | - | 0 |
| `0x180054284` | - | 0 |
| `0x180053865` | - | 0 |
| `0x18007e860` | `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0` | 1 |
| `0x180066ce2` | `0x1800e88a0`, `0x1800e88a0`, `0x1800e87c0`, `0x1800e88a0` | 0 |
| `0x18002d090` | `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0`, `0x1800e88a0` | 0 |
| `0x1800d3fc0` | `0x1800cc300`, `0x1800df860`, `0x1800dfa40`, `0x1800dfa40`, `0x1800df860`, `0x1800dfa40`, `0x1800df860`, `0x1800dfa40` | 0 |
| `0x1800cca80` | `0x1800cc300`, `0x1800cc900`, `0x1800cc900`, `0x1800dfa40`, `0x1800dfa40`, `0x1800dfa40`, `0x1800dfa40`, `0x1800e1740` | 0 |
| `0x1800da1c0` | `0x1800cc300`, `0x1800cc900`, `0x1800cc900`, `0x1800dfa40`, `0x1800dfa40`, `0x1800e3940`, `0x1800e8c60`, `0x1800d5240` | 0 |
| `0x1800c9960` | `0x1800ca520`, `0x1800cad80`, `0x1800cad00`, `0x1800cad20`, `0x1800cab60`, `0x1800ca980`, `0x1800dbbe0`, `0x1800caa60` | 1 |
| `0x180056cd0` | `0x1800e8c60` | 0 |
| `0x18003d13f` | - | 0 |
| `0x18003c544` | - | 0 |
| `0x18004669c` | - | 0 |
| `0x1800caa60` | `0x1800cad30`, `0x1800cad70`, `0x1800cb4b0`, `0x1800cad70` | 0 |
| `0x1800ca980` | `0x1800cad00`, `0x1800cad20` | 0 |
| `0x1800465f5` | - | 0 |
| `0x180046796` | - | 0 |

## 4. Consumer map (who calls each dispatcher)

Direct callers resolved by E8-rel32 scan across `.text`.  Where a caller resolves to an enclosing RUNTIME_FUNCTION, that function VA is shown; otherwise the raw call-site VA is shown.

| dispatcher VA | caller count | caller fns / sites (first 6) |
|---|---:|---|
| `0x18008f1b6` | 0 | (no direct caller / indirect-only) |
| `0x1800dc060` | 2 | fn `0x1800dde20`, fn `0x1800ddf00` |
| `0x18005394a` | 0 | (no direct caller / indirect-only) |
| `0x1800c9ce0` | 1 | fn `0x1800c9960` |
| `0x180034dc0` | 0 | (no direct caller / indirect-only) |
| `0x18005436a` | 0 | (no direct caller / indirect-only) |
| `0x1800544b5` | 0 | (no direct caller / indirect-only) |
| `0x180054284` | 0 | (no direct caller / indirect-only) |
| `0x180053865` | 0 | (no direct caller / indirect-only) |
| `0x18007e860` | 1 | fn `0x18008f1b6` |
| `0x180066ce2` | 1 | fn `0x18006ca22` |
| `0x18002d090` | 0 | (no direct caller / indirect-only) |
| `0x1800d3fc0` | 1 | fn `0x1800d39e0` |
| `0x1800cca80` | 1 | fn `0x1800cc320` |
| `0x1800da1c0` | 1 | fn `0x1800d4ce0` |
| `0x1800c9960` | 1 | fn `0x1800a3aca` |
| `0x180056cd0` | 0 | (no direct caller / indirect-only) |
| `0x18003d13f` | 0 | (no direct caller / indirect-only) |
| `0x18003c544` | 0 | (no direct caller / indirect-only) |
| `0x18004669c` | 0 | (no direct caller / indirect-only) |
| `0x1800caa60` | 1 | fn `0x1800c9960` |
| `0x1800ca980` | 2 | fn `0x1800c9960`, fn `0x1800c9ce0` |
| `0x1800465f5` | 0 | (no direct caller / indirect-only) |
| `0x180046796` | 0 | (no direct caller / indirect-only) |

Total direct call-sites across all dispatchers: **12**

## 5. Role tally

- decompress: 9
- query: 9
- unknown: 5
- init: 1
