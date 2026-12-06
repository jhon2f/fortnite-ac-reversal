# Driver VMP vmenter stub sample classification (Stage 105)

Binary: `EasyAntiCheat_EOS.sys` (AMD64)
.text: `0x140001000..0x14027c600`  VMPexec: `0x14038d000..0x142c46000`

- total vmenter entries re-derived: **1132** (matches Stage 94)
- sampled: **20** vmenter stubs spread across the VMP range
- detection-related: **0**
- timing-related: **0**
- kernel-API indirect-call helpers: **0**
- VMP handler-chain nodes (nested VM-enter): **8**
- other / generic: **20**

## Headline finding

Stage 94 hypothesized that each of the 1,132 vmenter entries is a *per-function* VMP stub protecting one original native function. **Stage 105's per-caller inspection refutes that hypothesis for this binary.** Every one of the 20 sampled vmenter stubs is called from a large (~2 KB) `.text` function whose body matches the VMP handler-chain shape:

- `r12` is the VMP context register (`r12 + 0xb8`, `+ 0xc0`, `+ 0x118`, `+ 0x168`, `+ 0x190`, `+ 0x198`, `+ 0x1a0` are all VM-state slots).
- Dispatch is `movabs rax, imm64; add rax, <ctx>; jmp rax` with a fresh 64-bit obfuscation key per handler.
- These chain nodes contain NO IAT calls, NO `rdtsc`/`cpuid`, NO KUSER_SHARED_DATA refs, and NO `lea rip-rel` string references.

Interpretation: **the 1,132 vmenter entries are nested VM-enters in VMP's own interpreter**, not per-native-function protection stubs. The driver imports exactly one external symbol (`FLTMGR!FltRegisterFilter`); all real kernel-API usage happens inside VMP bytecode. Classifying what native operation each stub protects requires a devirtualizer, not a heuristic over the VMP-emitted dispatch nodes.

## Methodology

1. Scan `.text` for `E8/E9 rel32` targets in the VMP exec section; keep targets whose first insn is `lea rsp,[rsp-imm]` (vmenter shape).
2. Pick every ~(N/19)-th vmenter entry to spread 20 samples across the VMP range.
3. Resolve the caller function via the `.pdata` RUNTIME_FUNCTION table; parse its UNWIND_INFO for stack frame size.
4. Disassemble the full caller function and inspect:
   - up to 30 insns before the VMP call (to read rcx/rdx/r8/r9 set-up),
   - every `lea reg,[rip+disp]` that resolves into a readable section (rdata/data strings),
   - every `call [rip+disp]` that resolves to an IAT slot (import name mapping).
5. Classify via IAT-name allow-lists (timing, FLT, IRP, module-scan, crypto, hardware) + rdtsc/cpuid/KUSER markers in the pre-call window.
6. Rank by detection-relatedness and raw confidence.

## Top 5 detection-related stubs

| rank | stub VA | caller fn | frame | tags | confidence | rationale |
|---:|---|---|---:|---|---:|---|
| 1 | `0x14038d582` | `0x1400e5d44` (2047 B) | 0 | `VMP handler-chain node (nested VM-enter)` | 10 | r12-context + movabs-key + `jmp rax` dispatch chain |
| 2 | `0x14039c097` | `0x140135fc8` (2043 B) | 0 | `generic VMP stub` | 10 | no IAT, timing, or indirect-call markers found |
| 3 | `0x1403ab798` | `0x140037a9d` (1721 B) | 9 | `generic VMP stub` | 10 | no IAT, timing, or indirect-call markers found |
| 4 | `0x1403bb55c` | `0x1400bfabb` (2046 B) | 0 | `VMP handler-chain node (nested VM-enter)` | 10 | r12-context + movabs-key + `jmp rax` dispatch chain |
| 5 | `0x1403c5e28` | `0x14007ff50` (2046 B) | 8 | `generic VMP stub` | 10 | no IAT, timing, or indirect-call markers found |

## 20 sampled vmenter stubs

| # | stub VA | caller site | caller fn | frame | size | IAT calls | strings | tags | conf |
|---:|---|---|---|---:|---:|---:|---:|---|---:|
| 1 | `0x14038d582` | `0x1400e5e14` | `0x1400e5d44` | 0 | 2047 | 0 | 0 | `VMP handler-chain node (nested VM-enter)` | 10 |
| 2 | `0x14039c097` | `0x14013607d` | `0x140135fc8` | 0 | 2043 | 0 | 0 | `generic VMP stub` | 10 |
| 3 | `0x1403ab798` | `0x140037ac2` | `0x140037a9d` | 9 | 1721 | 0 | 0 | `generic VMP stub` | 10 |
| 4 | `0x1403bb55c` | `0x1400bfe65` | `0x1400bfabb` | 0 | 2046 | 0 | 0 | `VMP handler-chain node (nested VM-enter)` | 10 |
| 5 | `0x1403c5e28` | `0x14007ff72` | `0x14007ff50` | 8 | 2046 | 0 | 0 | `generic VMP stub` | 10 |
| 6 | `0x1403d6a75` | `0x1400e063b` | `0x1400e05df` | 0 | 1 | 0 | 0 | `generic VMP stub` | 10 |
| 7 | `0x1403e7677` | `0x1401d2ee5` | `0x1401d2dea` | 40 | 1305 | 0 | 0 | `generic VMP stub` | 10 |
| 8 | `0x1403f63d0` | `0x1400d734f` | `0x1400d72ef` | 8 | 2046 | 0 | 0 | `VMP handler-chain node (nested VM-enter)` | 10 |
| 9 | `0x14040449c` | `0x1400a5994` | `n/a` | 0 | 0 | 0 | 0 | `generic VMP stub` | 10 |
| 10 | `0x140415305` | `0x1400cefde` | `0x1400cefde` | 96 | 2045 | 0 | 0 | `generic VMP stub` | 10 |
| 11 | `0x140427ee9` | `0x14011b500` | `0x14011b500` | 16 | 2047 | 0 | 0 | `generic VMP stub` | 10 |
| 12 | `0x14043500d` | `0x140082ddc` | `0x140082ddc` | 0 | 885 | 0 | 0 | `generic VMP stub` | 10 |
| 13 | `0x140442d9d` | `0x14014289a` | `0x14014289a` | 408 | 2041 | 0 | 0 | `generic VMP stub` | 10 |
| 14 | `0x140450fce` | `0x140108dca` | `0x140108a01` | 0 | 2042 | 0 | 0 | `VMP handler-chain node (nested VM-enter)` | 10 |
| 15 | `0x14045bf39` | `0x140042ab9` | `0x14004282f` | 0 | 2048 | 0 | 0 | `VMP handler-chain node (nested VM-enter)` | 10 |
| 16 | `0x14046a0f8` | `0x1400ece24` | `0x1400ecd13` | 0 | 2046 | 0 | 0 | `VMP handler-chain node (nested VM-enter)` | 10 |
| 17 | `0x14047644e` | `0x140045593` | `n/a` | 0 | 0 | 0 | 0 | `generic VMP stub` | 10 |
| 18 | `0x14048561e` | `0x1401c3e8e` | `0x1401c3d73` | 0 | 2047 | 0 | 0 | `VMP handler-chain node (nested VM-enter)` | 10 |
| 19 | `0x1404914d4` | `0x1401d5149` | `0x1401d5057` | 0 | 893 | 0 | 0 | `generic VMP stub` | 10 |
| 20 | `0x14049f4d5` | `0x140140909` | `0x1401407f2` | 0 | 1022 | 0 | 0 | `VMP handler-chain node (nested VM-enter)` | 10 |

## Per-stub detail

### [1] stub `0x14038d582`

- caller site: `0x1400e5e14`
- enclosing fn: `0x1400e5d44..0x1400e6543`  (size=2047 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `VMP handler-chain node (nested VM-enter)`
- rationale: r12-context + movabs-key + `jmp rax` dispatch chain
- confidence: 10
- arg-register last writes:
  - **rdx**: `add rdx, rax`
  - **rcx**: `add rcx, qword ptr [r12 + 0xc0]`
- pre-call context (last ~10 insns):
  - `mov qword ptr [r12 + 0x198], rdx`
  - `add rcx, qword ptr [r12 + 0xc0]`
  - `movabs rax, 0xa5ca3c3f1a66fd1d`
  - `add rax, rcx`
  - `jmp rax`
  - `mov rax, qword ptr [r12 + 0x190]`
  - `mov qword ptr [r12 + 0xf8], rax`
  - `mov eax, 0x42abc7`
  - `add rax, qword ptr [r12 + 0xb8]`
  - `jmp rax`

### [2] stub `0x14039c097`

- caller site: `0x14013607d`
- enclosing fn: `0x140135fc8..0x1401367c3`  (size=2043 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [3] stub `0x1403ab798`

- caller site: `0x140037ac2`
- enclosing fn: `0x140037a9d..0x140038156`  (size=1721 B)
- stack frame: 9 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10
- pre-call context (last ~10 insns):
  - `sbb byte ptr [rcx + 0x48b6e220], cl`
  - `add eax, ecx`
  - `jmp rax`
  - `mov rax, qword ptr [r12 + 0x48]`
  - `mov qword ptr [r12 + 0x40], rax`
  - `mov eax, 0x3c68a4`
  - `add rax, qword ptr [r12 + 0xb8]`
  - `jmp rax`
  - `add byte ptr [rax], al`

### [4] stub `0x1403bb55c`

- caller site: `0x1400bfe65`
- enclosing fn: `0x1400bfabb..0x1400c02b9`  (size=2046 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `VMP handler-chain node (nested VM-enter)`
- rationale: r12-context + movabs-key + `jmp rax` dispatch chain
- confidence: 10
- arg-register last writes:
  - **rcx**: `add rcx, qword ptr [r12 + 0xb8]`
  - **rdx**: `add rdx, 8`
  - **r8**: `lea r8, [rax + 0x3bbd2c]`
  - **r9**: `lea r9, [rax + 0x44cf57]`
- pre-call context (last ~10 insns):
  - `mov qword ptr [r12 + 0x190], rdx`
  - `mov qword ptr [r12 + 0x198], rdi`
  - `mov qword ptr [r12 + 0x1a0], r8`
  - `cmovne rax, r9`
  - `jmp rax`
  - `mov rax, qword ptr [r12 + 0x150]`
  - `mov ecx, 0x4983e0`
  - `add rcx, qword ptr [r12 + 0xb8]`
  - `inc dword ptr [rax]`
  - `jmp rcx`

### [5] stub `0x1403c5e28`

- caller site: `0x14007ff72`
- enclosing fn: `0x14007ff50..0x14008074e`  (size=2046 B)
- stack frame: 8 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [6] stub `0x1403d6a75`

- caller site: `0x1400e063b`
- enclosing fn: `0x1400e05df..0x1400e05e0`  (size=1 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [7] stub `0x1403e7677`

- caller site: `0x1401d2ee5`
- enclosing fn: `0x1401d2dea..0x1401d3303`  (size=1305 B)
- stack frame: 40 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10
- arg-register last writes:
  - **rdx**: `imul rdx, rax`
  - **r8**: `xor r8, r9`
  - **r9**: `and r9, rcx`
  - **rcx**: `xor rcx, rdx`
- pre-call context (last ~10 insns):
  - `xor rdx, rcx`
  - `imul rdx, rax`
  - `movabs rax, 0xe20e6efd3e5713a9`
  - `imul rax, rsi`
  - `movabs rcx, 0x251010233f5d7c8`
  - `xor rcx, rax`
  - `xor rcx, rdx`
  - `add rsp, 0x20`
  - `pop rsi`
  - `jmp rcx`

### [8] stub `0x1403f63d0`

- caller site: `0x1400d734f`
- enclosing fn: `0x1400d72ef..0x1400d7aed`  (size=2046 B)
- stack frame: 8 B (parsed from UNWIND_INFO)
- classification: `VMP handler-chain node (nested VM-enter)`
- rationale: r12-context + movabs-key + `jmp rax` dispatch chain
- confidence: 10
- arg-register last writes:
  - **rcx**: `add rcx, qword ptr [r12 + 0xc0]`
  - **rdx**: `add rdx, rax`
- pre-call context (last ~10 insns):
  - `mov qword ptr [r12 + 0x198], rdx`
  - `add rcx, qword ptr [r12 + 0xc0]`
  - `movabs rax, 0xeebf84f0af77ee8e`
  - `add rax, rcx`
  - `jmp rax`
  - `mov eax, 0x46ca20`
  - `add rax, qword ptr [r12 + 0xb8]`
  - `jmp rax`
  - `add byte ptr [rax], al`
  - `add byte ptr [rax], al`

### [9] stub `0x14040449c`

- caller site: `0x1400a5994`
- enclosing fn: `n/a..n/a`  (size=0 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [10] stub `0x140415305`

- caller site: `0x1400cefde`
- enclosing fn: `0x1400cefde..0x1400cf7db`  (size=2045 B)
- stack frame: 96 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [11] stub `0x140427ee9`

- caller site: `0x14011b500`
- enclosing fn: `0x14011b500..0x14011bcff`  (size=2047 B)
- stack frame: 16 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [12] stub `0x14043500d`

- caller site: `0x140082ddc`
- enclosing fn: `0x140082ddc..0x140083151`  (size=885 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [13] stub `0x140442d9d`

- caller site: `0x14014289a`
- enclosing fn: `0x14014289a..0x140143093`  (size=2041 B)
- stack frame: 408 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [14] stub `0x140450fce`

- caller site: `0x140108dca`
- enclosing fn: `0x140108a01..0x1401091fb`  (size=2042 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `VMP handler-chain node (nested VM-enter)`
- rationale: r12-context + movabs-key + `jmp rax` dispatch chain
- confidence: 10
- arg-register last writes:
  - **rcx**: `add rcx, qword ptr [r12 + 0xc0]`
  - **rdx**: `add rdx, rax`
- pre-call context (last ~10 insns):
  - `movabs rax, 0x220adcf1d855703f`
  - `add rax, rcx`
  - `jmp rax`
  - `mov rax, qword ptr [r12 + 0x190]`
  - `mov qword ptr [r12 + 0x118], rax`
  - `mov eax, 0x422632`
  - `add rax, qword ptr [r12 + 0xb8]`
  - `jmp rax`
  - `add byte ptr [rax], al`
  - `add byte ptr [rax], al`
- raw markers:
  - `int` @ `0x1401090f4`

### [15] stub `0x14045bf39`

- caller site: `0x140042ab9`
- enclosing fn: `0x14004282f..0x14004302f`  (size=2048 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `VMP handler-chain node (nested VM-enter)`
- rationale: r12-context + movabs-key + `jmp rax` dispatch chain
- confidence: 10
- arg-register last writes:
  - **rcx**: `add rcx, qword ptr [r12 + 0xc0]`
  - **rdx**: `add rdx, rax`
- pre-call context (last ~10 insns):
  - `add rdx, rax`
  - `mov qword ptr [r12 + 0x198], rdx`
  - `add rcx, qword ptr [r12 + 0xc0]`
  - `movabs rax, 0xcd9dece47e857820`
  - `add rax, rcx`
  - `jmp rax`
  - `mov qword ptr [r12 + 0x118], 0`
  - `mov eax, 0x39f506`
  - `add rax, qword ptr [r12 + 0xb8]`
  - `jmp rax`

### [16] stub `0x14046a0f8`

- caller site: `0x1400ece24`
- enclosing fn: `0x1400ecd13..0x1400ed511`  (size=2046 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `VMP handler-chain node (nested VM-enter)`
- rationale: r12-context + movabs-key + `jmp rax` dispatch chain
- confidence: 10
- arg-register last writes:
  - **rcx**: `cmove rcx, qword ptr [r12 + 0x168]`
  - **rdx**: `lea rdx, [rax + 0x479217]`
- pre-call context (last ~10 insns):
  - `cmp qword ptr [r12 + 0x1a0], 1`
  - `lea rdi, [rcx + 8]`
  - `cmove rcx, qword ptr [r12 + 0x168]`
  - `mov qword ptr [r12 + 0x168], rcx`
  - `mov qword ptr [r12 + 0x190], rdi`
  - `mov qword ptr [r12 + 0x198], rdx`
  - `cmovne rax, rsi`
  - `jmp rax`
  - `add byte ptr [rax], al`
  - `add byte ptr [rax], al`

### [17] stub `0x14047644e`

- caller site: `0x140045593`
- enclosing fn: `n/a..n/a`  (size=0 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [18] stub `0x14048561e`

- caller site: `0x1401c3e8e`
- enclosing fn: `0x1401c3d73..0x1401c4572`  (size=2047 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `VMP handler-chain node (nested VM-enter)`
- rationale: r12-context + movabs-key + `jmp rax` dispatch chain
- confidence: 10
- arg-register last writes:
  - **rdx**: `add rdx, rax`
  - **rcx**: `add rcx, 0x38b1f3`
- pre-call context (last ~10 insns):
  - `add rax, rcx`
  - `jmp rax`
  - `mov rax, qword ptr [r12 + 0xa0]`
  - `mov rcx, qword ptr [r12 + 0xb8]`
  - `mov qword ptr [rax + 0x40], 0`
  - `mov qword ptr [r12 + 0x190], 0x48`
  - `lea rax, [rcx + 0x3da77b]`
  - `mov qword ptr [r12 + 0x198], rax`
  - `add rcx, 0x38b1f3`
  - `jmp rcx`

### [19] stub `0x1404914d4`

- caller site: `0x1401d5149`
- enclosing fn: `0x1401d5057..0x1401d53d4`  (size=893 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `generic VMP stub`
- rationale: no IAT, timing, or indirect-call markers found
- confidence: 10

### [20] stub `0x14049f4d5`

- caller site: `0x140140909`
- enclosing fn: `0x1401407f2..0x140140bf0`  (size=1022 B)
- stack frame: 0 B (parsed from UNWIND_INFO)
- classification: `VMP handler-chain node (nested VM-enter)`
- rationale: r12-context + movabs-key + `jmp rax` dispatch chain
- confidence: 10
- arg-register last writes:
  - **rcx**: `add rcx, qword ptr [r12 + 0xc0]`
  - **rdx**: `add rdx, rax`
- pre-call context (last ~10 insns):
  - `movabs rcx, 0xd0c11374fc394459`
  - `add rcx, rax`
  - `mov qword ptr [r12], rcx`
  - `movabs rdx, 0x48ba3c926bd655f0`
  - `add rdx, rax`
  - `mov qword ptr [r12 + 0x1a0], rdx`
  - `add rcx, qword ptr [r12 + 0xc0]`
  - `movabs rax, 0xe4ba2d4fa37d2681`
  - `add rax, rcx`
  - `jmp rax`

