# EAC driver — alt-pool chain program graph (Stage 18)

Static walk of the alt-handler pool, built on the verified post-call pattern from Stage 8:

```
48 83 e4 f0        and  rsp, -0x10
48 83 ec 08        sub  rsp, 8
e9 rel32           jmp  <alt_first_handler>
```

Every occurrence of this 13-byte template in `.text`/exec sections is a micro-trampoline whose rel32 target is an alt first-handler VA — not just the 2,865 occurrences that follow a `call 0x14038d2b0`.

## Pattern-site scan

| Metric | Value |
|---|---:|
| Pattern sites (9-byte anchor hits) | 12674 |
| Unique alt first-handler VAs | 12674 |
| Classified bodies (<= 2500 insns linear) | 12674 |

## Body-exit distribution

First unconditional control-transfer encountered in linear disasm:

| Exit kind | Count | % |
|---|---:|---:|
| `jmp_reg` | 12638 | 99.72% |
| `jmp_rel` | 36 | 0.28% |

 - `jmp_rel` = direct `E9 rel32` (chain-continuation — resolvable).
 - `jmp_reg` = indirect (e.g., `jmp rax`); target is VIP-dependent.
 - `jmp_mem` = indirect via memory.
 - `ret` / `iret` = pool exit.
 - `truncated` = ran past the 2,500-insn ceiling with no exit.

## Alt K-schedule shape

- Handlers whose body starts with `mov rax, [r12]` AND ends with `jmp reg` (primary-template shape): **9472 / 12674** (74.74%)
- Handlers from which a terminal three-`movabs imm64` K-triple could be extracted: **9566**
- K-triple distribution: unique K1 values = **9547**, unique K2 values = **9537**, unique K3 values = **5281**

**Verdict:**

- **No uniform K.** Each alt handler carries its OWN K constants — of 9566 handlers with a K-triple, there are 9547 distinct K1, 9537 distinct K2, 5281 distinct K3. The alt pool reuses the primary-pool K-FORMULA SHAPE (`next = K3 + K1 + VIP + base`) but NOT the primary pool's K-TABLE. Each alt handler encodes its own K constants inline as `movabs r64, imm64` instructions.

  Top-3 K1 by frequency (should be ~1 each if truly per-handler):
  - `0x51d0ffcdae721313`: 7
  - `0xffffffffff`: 5
  - `0xd65534a3365b1b7b`: 4

  Top-3 K3 by frequency:
  - `0x716144b5f2efe44c`: 17
  - `0xffffffffffff`: 7
  - `0xb43cb514f5fcba6a`: 5

## Chain-length distribution (up to 10 hops)

For each unique alt first-handler, we walked the chain by following direct `jmp rel32` exits. Indirect `jmp reg` / `jmp mem` / `ret` / `truncated` all terminate a chain.

| Chain length | Count | % |
|---:|---:|---:|
| 1 | 12638 | 99.72% |
| 2 | 36 | 0.28% |

- Max chain length observed: **2**
- Chains reaching a LONG handler (161 known): **0**

### Termination reasons

| Reason | Count |
|---|---:|
| `jmp_reg` | 12638 |
| `not_classified` | 36 |

## Top-10 most-visited alt handlers

Visit-count across all chains walked. These are hot-path candidates — the program's arithmetic / control-flow backbone.

| Rank | VA | Visits | Exit | Insns | K-triple (truncated) |
|---:|---|---:|---|---:|---|
| 1 | `0x14000ad87` | 1 | `jmp_reg` | 11 | `0x7fe59f46f8a41126…` / `0x89df036df5766867…` / `0x800dcad75dc6926f…` |
| 2 | `0x14000adc8` | 1 | `jmp_rel` | 19 | — |
| 3 | `0x14000ae3e` | 1 | `?` | ? | — |
| 4 | `0x14000aedd` | 1 | `jmp_reg` | 13 | `0x524ce45482016158…` / `0xa3f176bc138b6872…` / `0x19387cf133bc0bc7…` |
| 5 | `0x14000af30` | 1 | `jmp_reg` | 6 | — |
| 6 | `0x14000af5b` | 1 | `jmp_reg` | 17 | `0x20286903e6dbffc0…` / `0xe8618477541de54e…` / `0x933c3563d412e33d…` |
| 7 | `0x14000b044` | 1 | `jmp_reg` | 11 | `0x5ca88ff559c91b4…` / `0xf9175198c84de3ac…` / `0x4685969067dba02…` |
| 8 | `0x14000b085` | 1 | `jmp_reg` | 11 | `0x8114403fb0be54b6…` / `0xb8d110cf7d8b4291…` / `0xb8d1ae0cff4c911a…` |
| 9 | `0x14000b107` | 1 | `jmp_reg` | 13 | `0x6539fe99d5a178af…` / `0xa0b8fa56339f30e9…` / `0x4a61fa1999d5c525…` |
| 10 | `0x14000b15a` | 1 | `jmp_reg` | 11 | `0xefff746448f17cd1…` / `0xd7ceb5b84e9fc4c8…` / `0xf0ccd9d703816999…` |

## Sample alt first-handler bodies (first 20)

| handler_va | insns | size | r12_rd | r12_wr | other_mem | calls | exit | K1 | K2 | K3 |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `0x14000ad87` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0x7fe59f46f8a41126` | `0x89df036df5766867` | `0x800dcad75dc6926f` |
| `0x14000adc8` | 19 | 100 | 6 | 0 | 0 | 0 | `jmp_rel` | — | — | — |
| `0x14000aedd` | 13 | 83 | 2 | 3 | 0 | 0 | `jmp_reg` | `0x524ce45482016158` | `0xa3f176bc138b6872` | `0x19387cf133bc0bc7` |
| `0x14000af30` | 6 | 43 | 1 | 2 | 1 | 0 | `jmp_reg` | — | — | — |
| `0x14000af5b` | 17 | 119 | 2 | 5 | 0 | 0 | `jmp_reg` | `0x20286903e6dbffc0` | `0xe8618477541de54e` | `0x933c3563d412e33d` |
| `0x14000b044` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0x5ca88ff559c91b4` | `0xf9175198c84de3ac` | `0x4685969067dba02` |
| `0x14000b085` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0x8114403fb0be54b6` | `0xb8d110cf7d8b4291` | `0xb8d1ae0cff4c911a` |
| `0x14000b107` | 13 | 83 | 2 | 3 | 0 | 0 | `jmp_reg` | `0x6539fe99d5a178af` | `0xa0b8fa56339f30e9` | `0x4a61fa1999d5c525` |
| `0x14000b15a` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0xefff746448f17cd1` | `0xd7ceb5b84e9fc4c8` | `0xf0ccd9d703816999` |
| `0x14000b19b` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0xafe1448c0961f905` | `0x75a06360b10f0cb9` | `0x33eeb1cf8eb453a1` |
| `0x14000b1dc` | 20 | 105 | 4 | 3 | 1 | 0 | `jmp_reg` | — | — | — |
| `0x14000b245` | 50 | 276 | 9 | 7 | 9 | 0 | `jmp_reg` | — | — | — |
| `0x14000b359` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0xd1b37852a0b279cb` | `0x6846f8998706e8a5` | `0xf2bd8af62dd5a455` |
| `0x14000b42b` | 14 | 91 | 4 | 3 | 2 | 0 | `jmp_reg` | — | — | — |
| `0x14000b4d9` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0x7b752a05ed15697e` | `0xf5bc9a72a0a025ba` | `0x30a8484dff50d5b7` |
| `0x14000b51a` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0x58423556622e06e6` | `0x4ff8a7233e5eeebb` | `0xe652767610b76523` |
| `0x14000b55b` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0x343ffb45761e5c82` | `0x5577c5699174d19f` | `0x3e44fa7be3e961ca` |
| `0x14000b70f` | 20 | 135 | 6 | 7 | 4 | 0 | `jmp_reg` | — | — | — |
| `0x14000b796` | 11 | 65 | 2 | 2 | 0 | 0 | `jmp_reg` | `0x26daf7bfa0095869` | `0xff21647cd272f61e` | `0x1a021a08bd992bd` |
| `0x14000b82a` | 16 | 113 | 2 | 5 | 0 | 0 | `jmp_reg` | `0xca577e4b5d924db7` | `0xa4669de033ea9d27` | `0xc06d8ac6553acb84` |

## Methodology

1. Load `EasyAntiCheat_EOS.sys` (AMD64, ImageBase 0x140000000).
2. Scan every executable section for the 9-byte anchor `48 83 e4 f0 48 83 ec 08 e9`. For each hit, the trailing rel32 resolves to `site + 13 + rel32` — the alt first-handler VA.
3. Dedup target VAs (keep only those in executable sections).
4. For each unique target, Capstone-disasm linearly up to 2500 instructions, stopping at the first unconditional control transfer (`ret`, `jmp`, `iret`). Classify the exit kind.
5. Count r12-slot reads/writes (mem operands with base `r12`), stack-local accesses (base `rsp`/`rbp`), other mem derefs, and direct / indirect calls.
6. Look for the primary-pool K-pattern: three `movabs r64, imm64` within the tail followed by `jmp reg`. Record the K-triple.
7. For each handler, walk the chain by following direct `jmp rel32` exits up to 10 hops. Indirect exits terminate the chain (their target is VIP-dependent — not statically resolvable).
8. Cross-reference every chain-reached VA against `VMP_LONG_HANDLERS_CLASSIFIED.md` (161 LONG VMs with 500–2000 B bodies).
