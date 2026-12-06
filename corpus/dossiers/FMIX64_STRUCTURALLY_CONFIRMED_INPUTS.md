# Structurally Confirmed fmix64 Input Values

Produced by `extract/fmix64_structural_filter.py`.

- M1 sites processed: **1176**
- Structurally confirmed inputs: **0**
- Unique confirmed imm64 values: **0**
- Noise discarded: **1176**

Each M1 byte-site VA points two bytes into a 10-byte `REX.W + B8+r + imm64` movabs that loads the fmix64 M1 constant `0xff51afd7ed558ccd` into some register REG_M1.  The next instruction stream is scanned forward for the `imul`/`mul` that consumes REG_M1.  The *other* operand of that imul is the fmix64 INPUT register.  Walking backward (through any `mov REG_IN, ...` in between), the latest write to REG_IN is inspected.  Only when the latest write is itself a `movabs REG_IN, imm64` — and REG_IN is not XOR'd / AND'd / shifted / MUL'd / otherwise mutated between that write and the mix — do we accept the imm64 as a structurally confirmed fmix64 input.

---

## Section 1 — Structurally confirmed (M1_site_va, input_imm64)

_None._

## Section 2 — Unique confirmed imm64 count

Unique confirmed imm64 values: **0**

(Upper bound from scouts' "nearby movabs" survey was 1,059 — this filter should produce a strict subset.)

## Section 3 — Noise discarded

Total noise sites: **1176**

Breakdown by reason (top 25):

| Count | Reason |
|------:|--------|
| 155 | `no-write-found-in-128B-backward` |
| 101 | `reg_in rdx = mov from reg rcx (runtime pass-through, not constant)` |
| 79 | `reg_in r8 = mov from reg rcx (runtime pass-through, not constant)` |
| 75 | `reg_in r9 = mov from reg rcx (runtime pass-through, not constant)` |
| 71 | `reg_in r9 = mov from reg rdx (runtime pass-through, not constant)` |
| 51 | `reg_in r10 = mov from reg rcx (runtime pass-through, not constant)` |
| 49 | `reg_in r10 = mov from reg rdx (runtime pass-through, not constant)` |
| 48 | `reg_in r8 = mov from reg rdx (runtime pass-through, not constant)` |
| 41 | `reg_in rdx = mov from reg r8 (runtime pass-through, not constant)` |
| 39 | `reg_in r10 = mov from reg r8 (runtime pass-through, not constant)` |
| 28 | `reg_in rdx = mov from reg r9 (runtime pass-through, not constant)` |
| 25 | `reg_in r9 = mov from reg r8 (runtime pass-through, not constant)` |
| 18 | `reg_in r11 = mov from reg rcx (runtime pass-through, not constant)` |
| 17 | `reg_in r11 = mov from reg r8 (runtime pass-through, not constant)` |
| 16 | `reg_in r10 = mov from reg r9 (runtime pass-through, not constant)` |
| 16 | `reg_in r11 = mov from reg rdx (runtime pass-through, not constant)` |
| 13 | `reg_in rsi = mov from reg rcx (runtime pass-through, not constant)` |
| 13 | `reg_in rdx = mov from reg rsi (runtime pass-through, not constant)` |
| 12 | `reg_in r14 = mov from reg rcx (runtime pass-through, not constant)` |
| 12 | `reg_in rsi = mov from reg rdx (runtime pass-through, not constant)` |
| 11 | `reg_in r15 = mov from reg rdx (runtime pass-through, not constant)` |
| 10 | `reg_in rdi = mov from reg rcx (runtime pass-through, not constant)` |
| 9 | `reg_in r13 = mov from reg rcx (runtime pass-through, not constant)` |
| 9 | `reg_in r8 = mov from reg rsi (runtime pass-through, not constant)` |
| 9 | `reg_in r8 = mov from reg rax (runtime pass-through, not constant)` |

Sample noise sites (first 25):

| M1 site VA | REG_IN | REG_M1 | reason |
|-----------|--------|--------|--------|
| 0x000000014000aab3 | rdx | rax | reg_in rdx = mov from reg rcx (runtime pass-through, not constant) |
| 0x000000014000b5bb | r10 | r8 | reg_in r10 = mov from reg rdx (runtime pass-through, not constant) |
| 0x000000014000b687 | r9 | r8 | reg_in r9 = mov from reg rdx (runtime pass-through, not constant) |
| 0x000000014000babe | r10 | rax | reg_in r10 = mov from reg r9 (runtime pass-through, not constant) |
| 0x000000014000bb31 | r9 | rdx | reg_in r9 = mov from reg r8 (runtime pass-through, not constant) |
| 0x000000014000bbdc | rbx | rdx | reg_in rbx = mov from reg rax (runtime pass-through, not constant) |
| 0x000000014000eaf4 | r8 | rdx | reg_in r8 = mov from reg rcx (runtime pass-through, not constant) |
| 0x000000014000ecb7 | r9 | r8 | reg_in r9 = mov from reg rcx (runtime pass-through, not constant) |
| 0x000000014000eed3 | r8 | rdx | reg_in r8 = mov from reg rcx (runtime pass-through, not constant) |
| 0x000000014000f264 | r10 | r9 | reg_in r10 = mov from reg r8 (runtime pass-through, not constant) |
| 0x000000014000f31f | r9 | r8 | reg_in r9 = mov from reg rcx (runtime pass-through, not constant) |
| 0x000000014000f5e8 | r10 | r9 | reg_in r10 = mov from reg r8 (runtime pass-through, not constant) |
| 0x000000014000f6a3 | r9 | r8 | reg_in r9 = mov from reg rdx (runtime pass-through, not constant) |
| 0x000000014000f9e7 | r8 | rax | reg_in r8 = mov from reg rcx (runtime pass-through, not constant) |
| 0x000000014000fb94 | r10 | r9 | reg_in r10 = mov from reg r8 (runtime pass-through, not constant) |
| 0x000000014000fc4f | r9 | r8 | reg_in r9 = mov from reg rdx (runtime pass-through, not constant) |
| 0x000000014000fcfe | r8 | rdx | reg_in r8 = mov from reg rcx (runtime pass-through, not constant) |
| 0x00000001400126b8 | r9 | rdx | reg_in r9 = mov from reg r8 (runtime pass-through, not constant) |
| 0x00000001400132ed | rdx | rax | reg_in rdx = mov from reg rcx (runtime pass-through, not constant) |
| 0x0000000140013506 | rdx | rax | reg_in rdx = mov from reg rcx (runtime pass-through, not constant) |
| 0x00000001400152b8 | r10 | r11 | reg_in r10 = mov from reg r9 (runtime pass-through, not constant) |
| 0x00000001400153ee | r8 | rax | reg_in r8 = mov from reg rcx (runtime pass-through, not constant) |
| 0x0000000140015ef2 | r10 | rdx | reg_in r10 = mov from reg r9 (runtime pass-through, not constant) |
| 0x0000000140015fad | r9 | r8 | reg_in r9 = mov from reg rdx (runtime pass-through, not constant) |
| 0x000000014001604b | r10 | r9 | reg_in r10 = mov from reg rcx (runtime pass-through, not constant) |

## Section 4 — Top-10 most common confirmed imm64 values

_None._

---

Any imm64 appearing more than 5 times is flagged as a seed/salt constant (the same hash cannot credibly correspond to many distinct symbols) and should be excluded from name-dictionary attack lists.
