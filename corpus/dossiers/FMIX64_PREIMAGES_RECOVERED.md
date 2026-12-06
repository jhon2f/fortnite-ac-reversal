# Stage 19 — fmix64 Transitive Up-Call-Graph Preimage Recovery

Generated: 2026-11-24 22:57:31

All 41 direct callers of fmix64 helpers (Stage 12) have symbolic rcx:
rcx is loaded from a prior argument register. The actual preimage
constant lives further up the call tree. This stage walks the reverse
call graph UP to depth 4 and attempts to resolve each
caller's rcx dataflow source (lea rip+disp32, mov imm64, mov [rip+disp32]).

## Inputs

- Driver: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
- M1 sites: **1176**  (orphans with no .pdata entry: 88)
- Unique fmix64-containing fns: **1087**
- Runtime fns total: 5602
- Reverse call graph: 218 callee nodes, 1141 edges
- Noise imm64 pool (Stage 12): **1059**
- TLV class_ids (Stage 17): **115**
- AntiCheat.* event names: **24**

## BFS up-walk fan-out

| depth | new callers | call sites classified |
|------:|------------:|----------------------:|
| 1 | 57 | 87 |
| 2 | 1 | 1 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |

## Per-depth rcx-source classification

| depth | lea_rip | imm | mov_rdata | symbolic | live_on_entry | decode_error | chain_depth_exceeded |
|------:|--------:|----:|----------:|---------:|--------------:|-------------:|---------------------:|
| 1 | 0 | 8 | 24 | 55 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Recovered strings

Direct = classified from rcx/rdx/r8/r9 dataflow at each call site.  
Auxiliary = every `lea reg, [rip+disp32]` to a printable .rdata C-string found ANYWHERE within the body of a caller fn at depth 1..4. These are strings the caller fn references (log messages, format strings, class names), useful preimage context even when they don't directly feed the fmix64 input register.

Direct string-recovery events:        **0**  
Auxiliary caller-scoped .rdata refs:  **0**  
Unique strings (direct + auxiliary):  **0**  
Hash/literal matches (all strings):   **0**  
Unique matched strings:               **0**

### Recovered strings per depth

| depth | count |
|------:|------:|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |

### Top-20 recovered API/event names

| rank | count | string |
|---:|---:|--------|

## Hash matches — .text function-pointer candidates vs noise pool

Unique .text fn-ptr candidate VAs hashed: **257**  
Matches against 1,059-imm64 noise pool:  **0**


## Hash / literal matches against target sets

_No hash or literal matches against the target sets. Either the hashing routine takes different seed/variant, or the recovered strings are not the hashed preimages._

## Direct recovery — full listing (first 500)

_No rcx/rdx/r8/r9 dataflow source at any depth 1..4 call site resolved to a printable .rdata C-string pointer. All classifications ended in `symbolic` (loaded from struct field / stack slot not statically resolvable) or `mov [rip+disp32]` landing in uninitialized `.data` BSS. This is consistent with the hypothesis that the preimage strings are NOT stored as driver constants — they're read from kernel memory at runtime (e.g. export-name strings walked from PsLoadedModuleList / module export tables), and the driver only stores the PRE-HASHED values (the Stage 12 noise pool)._

## Caller-fn `lea reg, [rip+disp32]` target distribution

Every rip-relative `lea` across every caller fn (depth 1..4), grouped by target section:

| target section | count |
|---|---:|
| `.text` | 279 |
| `.rdata` | 16 |
| `.data` | 2 |
| `?` | 1 |

**Function-pointer `lea` targets (.text): 279** — these resolve to other driver functions. In an integrity-check / runtime-patch-detection scheme, the driver would `lea reg, [rip+fn_addr]`, pass the pointer into a hash wrapper, and compare the result against a precomputed table of expected hashes. The dominance of .text targets over .rdata string targets strongly suggests the 1,059 noise imm64s in `FMIX64_NAME_HASHES.txt` include many **function-address hashes** alongside name hashes.

### Top-30 .text lea targets by frequency

| rank | count | target_fn_va |
|---:|---:|---|
| 1 | 1 | `0x1402493c0` |
| 2 | 1 | `0x140248b50` |
| 3 | 1 | `0x140248f00` |
| 4 | 1 | `0x1402494a0` |
| 5 | 1 | `0x1402491b0` |
| 6 | 1 | `0x1402493b0` |
| 7 | 1 | `0x140249490` |
| 8 | 1 | `0x1402493e0` |
| 9 | 1 | `0x1402493f0` |
| 10 | 1 | `0x1402494c0` |
| 11 | 1 | `0x1402494d0` |
| 12 | 1 | `0x140248b30` |
| 13 | 1 | `0x140248b70` |
| 14 | 1 | `0x140248b90` |
| 15 | 1 | `0x140248ef0` |
| 16 | 1 | `0x140248f20` |
| 17 | 1 | `0x1402491a0` |
| 18 | 1 | `0x140248f70` |
| 19 | 1 | `0x140248f50` |
| 20 | 1 | `0x140248f90` |
| 21 | 1 | `0x140248fb0` |
| 22 | 1 | `0x1402491d0` |
| 23 | 1 | `0x140248c40` |
| 24 | 1 | `0x140248c70` |

## Auxiliary caller-scoped .rdata strings — top 100 by frequency

_No printable .rdata string references in caller fns._
