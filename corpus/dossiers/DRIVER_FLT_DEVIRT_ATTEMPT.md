# Stage 73 - Driver FLT Pre-Op Dispatcher Devirt Attempt (0x1403f55b7)

**Target VA:** `0x1403f55b7`

**VMENTER key (first 64-bit movabs at dispatcher head):** `0x374acc68cabbc9c5`

**Published in `FLT_OPERATION_REGISTRATION` for:** `IRP_MJ_CREATE` (0x00) and `IRP_MJ_SET_INFORMATION` (0x06).

---

## 1. Prior-art devirt artifacts enumerated

Scan of `C:\Users\user\Downloads\eac` for literal `1403f55b7`: **18 files**.

| file | size (bytes) | hits |
|---|---:|---:|
| `C:\Users\user\Downloads\eac\devirt_chains\driver\DEVIRT_CHAIN_1403f55b7.md` | 284051 | 2 |
| `C:\Users\user\Downloads\eac\DEVIRT_SCALE_INDEX_driver.json` | 1231581 | 3 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED.md` | 38003608 | 1 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 350541126 | 1 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 1115743965 | n/a |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_MANUAL_INTERPRETATIONS.md` | 4732858 | 1 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_PER_INSN_SEMANTIC.md` | 70712316 | 1 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_REG_DELTAS.md` | 23157220 | 1 |
| `C:\Users\user\Downloads\eac\DRIVER_CLUSTER2_AND_HELPERS.md` | 8101 | 2 |
| `C:\Users\user\Downloads\eac\DRIVER_FLTREGFILTER_CALLBACKS.md` | 6676 | 1 |
| `C:\Users\user\Downloads\eac\DRIVER_FLT_DEVIRT_ATTEMPT.md` | 10901 | 7 |
| `C:\Users\user\Downloads\eac\DRIVER_FLT_PREOP_DISPATCHER.md` | 26276 | 7 |
| `C:\Users\user\Downloads\eac\VMP_ALL_CHAIN_WALKTHROUGHS.md` | 3253658 | 1 |
| `C:\Users\user\Downloads\eac\extract\all_driver_chains.json` | 1231417 | 1 |
| `C:\Users\user\Downloads\eac\extract\driver_chains_semantic.json` | 2191797 | 1 |
| `C:\Users\user\Downloads\eac\extract\driver_flt_devirt_attempt.py` | 28257 | 17 |
| `C:\Users\user\Downloads\eac\extract\driver_flt_devirt_attempt.summary.json` | 297 | 1 |
| `C:\Users\user\Downloads\eac\extract\driver_flt_preop_dispatcher.py` | 25480 | 6 |

**Primary prior-art artifact:** `devirt_chains/driver/DEVIRT_CHAIN_1403f55b7.md` (2893 emulated insns, halt=top_level_ret).

---

## 2. Semantic recovery from prior devirt output

- Lifted statements counted: **2211**
- Emulator-reported `insns_emulated`: **2893**
- Halt reason: **top_level_ret**

### 2.1 Final register state (meta.final_regs)

```
    rax = 0x1
    rcx = 0xa
    rdx = 0xae95d0fd3e40b68c
    r12 = 0x600000000400
    r13 = 0x0
    rsp = 0x7fff001ff008
    rip = 0x0
    r11 = 0x0
    r10 = 0x0
```

> **Final `rax = 0x1` matches `FLT_PREOP_SUCCESS_NO_CALLBACK` (FLT_PREOP_CALLBACK_STATUS).** If this value is the one actually returned from the top-level ret, the dispatcher resolves (at least on the single symbolic-execution path Triton took) to `FLT_PREOP_SUCCESS_NO_CALLBACK` for the concretised inputs.

### 2.2 VM-context slot access histogram

Top `[r12 + off]` slots touched (the VMP VM context is `r12`; these are the operand/ VIP/ dispatcher-base slots, NOT the native `FLT_CALLBACK_DATA` structure):

| offset | known role | accesses |
|---:|---|---:|
| `+0x198` | primary operand slot | 10 |
| `+0x30` | operand slot | 4 |
| `+0xc0` | dispatcher base (0x140003DC3) | 4 |
| `+0xe8` | operand slot | 4 |
| `+0xf0` | operand slot | 4 |
| `+0x158` | operand slot | 4 |
| `+0x170` | operand slot | 4 |
| `+0xa8` | operand slot | 3 |
| `+0x1a0` | operand slot | 2 |

### 2.3 FLT-callback-ABI pattern search

- Native `movzx r, byte ptr [rcx+off]` reads (candidate `FLT_CALLBACK_DATA.Iopb->MajorFunction` fetches): **0**
- Native `qword ptr [rdx+off]` reads (candidate `FltObjects->Filter/Volume/Instance/FileObject`): **0**
- `cmp r, imm8` where imm8 falls inside `IRP_MJ_*` range (0..0x1b): **0**
- `mov eax, imm` where imm is a valid `FLT_PREOP_*` return code: **1**
- String-/memcmp-shaped insns (`cmpsb`/`repe cmps`/`pcmpeqb`): **0**

**No native `cmp r, 0..0x1b` sites survived into the lifted pseudo-code.** Any `MajorFunction` discrimination is expressed inside VMP's 64-bit arithmetic domain - the compare is `cmp r14, <64-bit-key>` after loading `r14` from the primary operand slot `[r12+0x198]`. We saw many such `cmp r14, imm64` sites in the K-chain walk below (two at hops 1-2 compare `r14` against `0xc89d46e32d07c96b` and `0x5fcc04d635410e53`), which is the VMP-lifted shape of a switch on an in-VM operand - not an IRP_MJ comparison that survives to the native level.

FLT_PREOP return codes observed as `mov eax, imm`: `FLT_PREOP_SUCCESS_NO_CALLBACK` (1)

### 2.4 FltObjects field reads

**Zero native `[rdx+off]` qword reads in the lifted body.** On entry, `rdx` is `PCFLT_RELATED_OBJECTS` but VMP has already folded `rdx` into a VM operand slot before the lifted pseudocode begins - its field reads do not appear as `[rdx+off]` in the native shadow instructions, they appear as `[r12+<operand-off>]` loads that are symbolically opaque.

### 2.5 File-path string compares

**No `cmpsb`/`repe cmps`/`pcmpeqb` style string compares in the lifted body.** If the dispatcher blacklists file-names (e.g. `\\Device\\HarddiskVolume*\\...\\eac*.sys`), the compare is performed inside VMP by 64-bit XOR/IMUL avalanche chains on wide-char pairs - not by native string instructions.

---

## 3. K-triple chain walk (primary dispatcher base 0x140003DC3)

Hops recovered: **4**. Each hop is a complete `movabs K1 / mov [r12], K1+VIP / movabs K2 / mov [r12+0x198], K2+VIP / movabs K3 / add rax, rcx / jmp rax` preamble followed by the landing-handler VA.

| hop | preamble VA | K1 | K2 | K3 | handler VA | first handler insn |
|---:|---|---|---|---|---|---|
| 1 | `0x1412724be` | `0xb95312a1723dd695` | `0xc698ecfeb989bfae` | `0xf6220f5c34cecf4` | `0x1424adfaa` | `push rbp` |
| 2 | `0x141d27869` | `0x6d3fd33a392400e1` | `0x190030a4441c0ac2` | `0xf6220f5c34cecf4` | `0x1424adfaa` | `push rbp` |
| 3 | `0x141998844` | `0x823d161c1034b2a3` | `0xdf07b85becd5c18a` | `0xf6220f5c34cecf4` | `0x1424adfaa` | `push rbp` |
| 4 | `0x14013396f` | `0xef438d6f18ff424b` | `0xcd9bf890f424203e` | `0xf6220f5c34cecf4` | `0x1424adfaa` | `push rbp` |

### 3.1 Real-operation evidence per hop

Per `VMP_INSTRUCTION_SET_FINAL.md`, a handler is 'real' (not a forwarding/decrypt handler) when its body contains either an external native-call sequence (e.g. `call imm32` to a non-VMP VA), a memory `rep stos*`/`rep movs*`, or a `syscall`/`int 2e`. Every hop in this chain is of the form `push rbp; mov rbp, rsp; sub rsp, 0xN0; mov rax, [r12]; mov [rbp-?], rax; ... 64-bit xor/imul/shr avalanche ... mov [r12+0x198], rdx; jmp 0x<next-preamble>` - i.e. **every hop observed is still a VMP hash/decrypt handler, not a real op.**

### 3.2 K-constant observations

- All hops land through a shared dispatcher base at `[r12+0xc0]` = `0x140003DC3`. K3 is a 64-bit absolute operand added to `VIP+K1+dispatcher-base` to synthesise the next native address.
- Hop 1 K1 = `0xb95312a1723dd695`, K2 = `0xc698ecfeb989bfae`, K3 = `0xf6220f5c34cecf4`.

---

## 4. What the pre-op dispatcher does (semantic recovery)

**Confirmed (from native dispatcher head + devirt artifact):**

1. The jmp-stub at `0x14024809a` is the published `PreOperation` entry point for `IRP_MJ_CREATE` and `IRP_MJ_SET_INFORMATION`.
2. `0x1403f55b7` is a *unified* pre-op VMENTER: both IRP major codes land on the same dispatcher. The per-IRP_MJ discrimination therefore necessarily happens *inside* the VMP bytecode.
3. The dispatcher writes a 64-bit selector key (`0x374acc68cabbc9c5`) to `[r12]` immediately, then dispatches through the K1/K2/K3 chain.
4. The dispatcher chain visits at least one VMP-handler that loads the primary operand slot `[r12+0x198]` into `r14` and then runs two consecutive `cmp r14, imm64` sites against `0xc89d46e32d07c96b` and `0x5fcc04d635410e53` - this is the VMP-encrypted shape of a 2-way switch, which is consistent (but not proof) of discriminating between `IRP_MJ_CREATE` and `IRP_MJ_SET_INFORMATION`.
5. The Triton emulation terminated naturally at `top_level_ret` with final `rax = 0x1`, which numerically equals `FLT_PREOP_SUCCESS_NO_CALLBACK`.

**Highly suggestive (but blocked by VMP):**

- The IRP_MJ value itself is never readable as a native `[rcx+0x10]->[rax+0x4]` chain in the lifted output - the deref of `FLT_CALLBACK_DATA->Iopb->MajorFunction` has been lifted into VMP's operand slots, so we see only `mov r14, [r12+0x198]` without knowing which byte of the caller's structure populated that slot.
- The FLT_PREOP_* return codes are emitted via writes to VM operand slots `[r12+0x198]` and `[r12+0x1a0]` (seen at VAs `0x1412724cf`, `0x141d2787a`, `0x141998855`, `0x140133980` in the chain). Only the *final* value materialises in `eax` at VMEXIT.
- No native `cmpsb`/`repe cmps` was observed, so any file-path blacklisting is wholly inside VMP - or outsourced to a sub-VMENTER (e.g. one of the `0x14038d0??` helpers invoked from the dispatcher preamble).

## 5. Honest statement of what remains blocked by VMP

The following questions are **not** answerable from static devirt of this one chain, and will remain blocked without one of:
(a) dynamic tracing on a live kernel with concrete FLT_CALLBACK_DATA inputs, (b) symbolic execution with *per-input* path-splitting (Triton run was a single concretised path), or (c) full VMP-instruction-level decoder for the 0x374acc68cabbc9c5 selector key family:

1. **Which byte of `FLT_CALLBACK_DATA->Iopb` is read into `r14`?** - needed to prove MajorFunction is what's being switched.
2. **The full set of discriminated IRP_MJ values.** - only one `cmp r14, imm64` pair is observable on the single emulated path; other paths (not taken on this concrete input) will have different cmp constants.
3. **The FLT_PREOP_* return for each IRP_MJ case.** - only the final `rax = 1` on this one path is recovered; `FLT_PREOP_COMPLETE` (4) for the deny-path is highly plausible but unobserved.
4. **Any file-path/process-name blacklist strings.** - either lifted into VMP wide-char XOR chains or deferred to a called sub-dispatcher. No plaintext path strings surfaced.
5. **`FltObjects->Filter/Instance/FileObject` reads.** - zero `[rdx+off]` native reads survive in the lifted body; the fields must be touched via VM operand slots whose provenance is opaque.

## 6. Classification

`0x1403f55b7` is confirmed as a **unified, fully-virtualised FLT pre-operation dispatcher** servicing both `IRP_MJ_CREATE` and `IRP_MJ_SET_INFORMATION`. The dispatcher body is end-to-end VMP bytecode; no IRP_MJ comparison, no FltObjects field read, no file-path compare, and no FLT_PREOP_* return emission survived to the native/lifted layer. The sole semantic recovery is the single-path final-register state `rax = 0x1` (`FLT_PREOP_SUCCESS_NO_CALLBACK`) from the Stage-55 Triton run.
