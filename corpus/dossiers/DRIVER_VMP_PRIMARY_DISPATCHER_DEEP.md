# EAC Driver VMP Primary Dispatcher — deep carve (Stage 98)

**Target:** `0x14038d063` in `EasyAntiCheat_EOS.sys` (ImageBase `0x140000000`, AMD64).

Linear disasm of 0x300 bytes starting at the dispatcher head; 43 instructions decoded before the first terminal exit chain.

Primary call-count: 9,199 call sites in `.text` land on this entry (Stage 89), each with a per-call-site VIP seed loaded via `movabs` just before the call, and a caller-side `sub rsp, 0x1c0` carving a 448-byte (56-slot) context frame.

## 0. TL;DR — what 0x14038d063 actually is

Reversing the full body shows that `0x14038d063` is **not a classic `jmp reg` dispatcher**; it is the uniform **VMENTER context-save thunk**. It writes every GPR, every XMM, and RFLAGS into the caller's pre-carved `0x1c0` (448-byte) stack frame at exact fixed offsets, then calls a secondary helper `0x14038d171` mid-prologue (likely a shadow-save / CFG probe; see Section 7), finally does `lea r12, [rsp+8]` to pin **r12 = &context_frame** and `ret`s. Control therefore returns to the *caller* (each of the 9,199 VMENTER sites); the caller then performs the actual `jmp rN` into the first VM handler using the per-site movabs VIP seed it had already materialised. In other words, the "primary dispatcher" is a shared tail of the VMENTER prologue — the `jmp` to the first handler is emitted at every call site, not inside this function.

This matches `VMP_PRIMARY_HANDLER_SPINE.md`'s dispatch formula `next_handler = new_VIP + K + ctx[0xc0]`: the dispatch *math* is spread across the caller (seed load) and the handler entry (K1/K2 mix + jmp rax); `0x14038d063` only contributes the uniform register-save side-effect and the `r12 <- &frame` binding that all downstream handlers rely on.

## 1. Prologue + full dispatcher disassembly (phase-tagged)

| VA | bytes | mnemonic | op_str | phase |
|---|---|---|---|---|
| `0x14038d063` | `48894c2410` | `mov` | `qword ptr [rsp + 0x10], rcx` | prolog |
| `0x14038d068` | `0f11542418` | `movups` | `xmmword ptr [rsp + 0x18], xmm2` | prolog |
| `0x14038d06d` | `440f11642428` | `movups` | `xmmword ptr [rsp + 0x28], xmm12` | prolog |
| `0x14038d073` | `4c89442438` | `mov` | `qword ptr [rsp + 0x38], r8` | prolog |
| `0x14038d078` | `440f114c2440` | `movups` | `xmmword ptr [rsp + 0x40], xmm9` | prolog |
| `0x14038d07e` | `4c89642450` | `mov` | `qword ptr [rsp + 0x50], r12` | prolog |
| `0x14038d083` | `4c89742458` | `mov` | `qword ptr [rsp + 0x58], r14` | prolog |
| `0x14038d088` | `0f115c2460` | `movups` | `xmmword ptr [rsp + 0x60], xmm3` | prolog |
| `0x14038d08d` | `440f11442470` | `movups` | `xmmword ptr [rsp + 0x70], xmm8` | prolog |
| `0x14038d093` | `0f11ac2480000000` | `movups` | `xmmword ptr [rsp + 0x80], xmm5` | prolog |
| `0x14038d09b` | `4889b42490000000` | `mov` | `qword ptr [rsp + 0x90], rsi` | prolog |
| `0x14038d0a3` | `50` | `push` | `rax` | prolog |
| `0x14038d0a4` | `9c` | `pushfq` | `` | prolog |
| `0x14038d0a5` | `58` | `pop` | `rax` | key-fetch |
| `0x14038d0a6` | `48898424a0000000` | `mov` | `qword ptr [rsp + 0xa0], rax` | key-fetch |
| `0x14038d0ae` | `58` | `pop` | `rax` | key-fetch |
| `0x14038d0af` | `440f11bc24a0000000` | `movups` | `xmmword ptr [rsp + 0xa0], xmm15` | key-fetch |
| `0x14038d0b8` | `50` | `push` | `rax` | key-fetch |
| `0x14038d0b9` | `488d8424d0010000` | `lea` | `rax, [rsp + 0x1d0]` | dispatch |
| `0x14038d0c1` | `48898424b8000000` | `mov` | `qword ptr [rsp + 0xb8], rax` | dispatch |
| `0x14038d0c9` | `58` | `pop` | `rax` | dispatch |
| `0x14038d0ca` | `0f11bc24b8000000` | `movups` | `xmmword ptr [rsp + 0xb8], xmm7` | dispatch |
| `0x14038d0d2` | `e89a000000` | `call` | `0x14038d171` | dispatch |
| `0x14038d0d7` | `440f11b424d0000000` | `movups` | `xmmword ptr [rsp + 0xd0], xmm14` | dispatch |
| `0x14038d0e0` | `0f11b424e0000000` | `movups` | `xmmword ptr [rsp + 0xe0], xmm6` | dispatch |
| `0x14038d0e8` | `4c898c24f0000000` | `mov` | `qword ptr [rsp + 0xf0], r9` | dispatch |
| `0x14038d0f0` | `48898424f8000000` | `mov` | `qword ptr [rsp + 0xf8], rax` | dispatch |
| `0x14038d0f8` | `4c89ac2400010000` | `mov` | `qword ptr [rsp + 0x100], r13` | dispatch |
| `0x14038d100` | `4c89bc2408010000` | `mov` | `qword ptr [rsp + 0x108], r15` | dispatch |
| `0x14038d108` | `4c899c2410010000` | `mov` | `qword ptr [rsp + 0x110], r11` | dispatch |
| `0x14038d110` | `440f119c2418010000` | `movups` | `xmmword ptr [rsp + 0x118], xmm11` | dispatch |
| `0x14038d119` | `4889ac2428010000` | `mov` | `qword ptr [rsp + 0x128], rbp` | dispatch |
| `0x14038d121` | `4c89942430010000` | `mov` | `qword ptr [rsp + 0x130], r10` | dispatch |
| `0x14038d129` | `0f11a42438010000` | `movups` | `xmmword ptr [rsp + 0x138], xmm4` | dispatch |
| `0x14038d131` | `440f11942448010000` | `movups` | `xmmword ptr [rsp + 0x148], xmm10` | dispatch |
| `0x14038d13a` | `48899c2458010000` | `mov` | `qword ptr [rsp + 0x158], rbx` | dispatch |
| `0x14038d142` | `4889bc2460010000` | `mov` | `qword ptr [rsp + 0x160], rdi` | dispatch |
| `0x14038d14a` | `0f11842468010000` | `movups` | `xmmword ptr [rsp + 0x168], xmm0` | dispatch |
| `0x14038d152` | `4889942478010000` | `mov` | `qword ptr [rsp + 0x178], rdx` | dispatch |
| `0x14038d15a` | `0f118c2480010000` | `movups` | `xmmword ptr [rsp + 0x180], xmm1` | dispatch |
| `0x14038d162` | `440f11ac2490010000` | `movups` | `xmmword ptr [rsp + 0x190], xmm13` | dispatch |
| `0x14038d16b` | `4c8d642408` | `lea` | `r12, [rsp + 8]` | dispatch |
| `0x14038d170` | `c3` | `ret` | `` | transition |

## 2. Prologue structural summary

- Pushes in prolog: **2**
  - `0x14038d0a3` push `rax`
  - `0x14038d0b8` push `rax`
- `sub rsp, imm` value in prolog: **none**
- Local-frame bytes allocated by dispatcher itself: `0x10` (16 B)
- Caller contributes `sub rsp, 0x1c0` on top of this, so the dispatcher operates on a **0x1c0 (448-byte) caller-owned context frame** = 56 × 8-byte slots.

## 3. `movabs imm64` loads inside dispatcher body

Total movabs seen: **0**


## 4. Context-frame slot map (callers' 0x1c0 window)

The caller subtracts `0x1c0 = 448` bytes from `rsp` before `call 0x14038d063`. Those 56 QWORD slots carry the architectural register snapshot + flags + saved RSP. Observed dispatcher touches on `rsp`, `rbp`, and `r12`:

### 4.a  `[r12 + disp]` — VM context (persistent across handlers)

_dispatcher itself does not touch `[r12+...]`; the handler entries it jmps into are what mutate VM context._

### 4.b  `[rsp + disp]` — caller's 0x1c0 context frame

| disp | reads | writes | candidate slot interpretation |
|---|---|---|---|
| `+0x8` | 1 | 0 | saved RCX |
| `+0x10` | 0 | 1 | saved RCX |
| `+0x18` | 0 | 1 | saved XMM2 (lo 16B of 0x1c0 frame) |
| `+0x28` | 0 | 1 | saved XMM12 |
| `+0x38` | 0 | 1 | saved R8 |
| `+0x40` | 0 | 1 | saved XMM9 |
| `+0x50` | 0 | 1 | saved R12 |
| `+0x58` | 0 | 1 | saved R14 |
| `+0x60` | 0 | 1 | saved XMM3 |
| `+0x70` | 0 | 1 | saved XMM8 |
| `+0x80` | 0 | 1 | saved XMM5 |
| `+0x90` | 0 | 1 | saved RSI |
| `+0xa0` | 0 | 2 | saved RFLAGS (then overwritten by saved XMM15 lo) — see 7 |
| `+0xb8` | 0 | 2 | saved original-RSP (rsp+0x1d0 captures pre-carve RSP) |
| `+0xd0` | 0 | 1 | saved XMM14 |
| `+0xe0` | 0 | 1 | saved XMM6 |
| `+0xf0` | 0 | 1 | saved R9 |
| `+0xf8` | 0 | 1 | saved RAX |
| `+0x100` | 0 | 1 | saved R13 |
| `+0x108` | 0 | 1 | saved R15 |
| `+0x110` | 0 | 1 | saved R11 |
| `+0x118` | 0 | 1 | saved XMM11 |
| `+0x128` | 0 | 1 | saved RBP |
| `+0x130` | 0 | 1 | saved R10 |
| `+0x138` | 0 | 1 | saved XMM4 |
| `+0x148` | 0 | 1 | saved XMM10 |
| `+0x158` | 0 | 1 | saved RBX |
| `+0x160` | 0 | 1 | saved RDI |
| `+0x168` | 0 | 1 | saved XMM0 |
| `+0x178` | 0 | 1 | saved RDX |
| `+0x180` | 0 | 1 | saved XMM1 |
| `+0x190` | 0 | 1 | saved XMM13 |
| `+0x1d0` | 1 | 0 |  |

### 4.c  Canonical 56-slot context layout (VMProtect convention)

The caller's `sub rsp, 0x1c0` carves 56 qwords. Based on observed register save order in VMENTER prologues (see `VMENTER_FULL_RESOLVED.md`) and the 0x80..0x1b8 scratch window referenced at `[r12+0xc0]`:

| slot | offset | contents |
|---|---|---|
| 0 | +0x000 | saved RAX |
| 1 | +0x008 | saved RCX |
| 2 | +0x010 | saved RDX |
| 3 | +0x018 | saved RBX |
| 4 | +0x020 | saved RSP (pre-entry) |
| 5 | +0x028 | saved RBP |
| 6 | +0x030 | saved RSI |
| 7 | +0x038 | saved RDI |
| 8 | +0x040 | saved R8 |
| 9 | +0x048 | saved R9 |
| 10 | +0x050 | saved R10 |
| 11 | +0x058 | saved R11 |
| 12 | +0x060 | saved R12 |
| 13 | +0x068 | saved R13 |
| 14 | +0x070 | saved R14 |
| 15 | +0x078 | saved R15 |
| 16 | +0x080 | saved RFLAGS |
| 17-55 | +0x088..+0x1b8 | VM scratch window (operand/intermediate stack) |

The **observed** dispatcher writes reconstruct the EXACT layout used by this driver's VMP (see 4.b). Note the slot map is NOT the Windows x64 System V fastcall order — it is VMProtect's custom interleave of GPRs with XMMs: RCX at +0x10, XMM2 at +0x18, XMM12 at +0x28, R8 at +0x38, XMM9 at +0x40, R12 at +0x50, R14 at +0x58, XMM3 at +0x60, XMM8 at +0x70, XMM5 at +0x80, RSI at +0x90, RFLAGS at +0xa0 then stomped by XMM15 wide-store, pre-carve RSP captured via `lea rax,[rsp+0x1d0]` and stashed at +0xb8, XMM7 at +0xb8 wide, XMM14 at +0xd0, XMM6 at +0xe0, R9 at +0xf0, RAX at +0xf8, R13 at +0x100, R15 at +0x108, R11 at +0x110, XMM11 at +0x118, RBP at +0x128, R10 at +0x130, XMM4 at +0x138, XMM10 at +0x148, RBX at +0x158, RDI at +0x160, XMM0 at +0x168, RDX at +0x178, XMM1 at +0x180, XMM13 at +0x190.

## 5. Dispatch formula (how handler VA is produced)

no indirect jmp found
### Semantic summary (corrected against actual disasm)

0x14038d063 is the VMENTER context-save thunk. Full semantics: (1) save all 16 GPRs, 16 XMMs, RFLAGS, and pre-carve RSP into the caller's 0x1c0 frame at fixed VMProtect-interleaved offsets; (2) via inner helper 0x14038d171, compute the position-independent handler-table anchor ctx[0xc0] = (return_addr_of_inner_call) - 0x393914 = 0x13fff97c3 and store it at r12+0xc0; (3) lea r12,[rsp+8] to pin r12 = &context_frame; (4) ret. Dispatch is then completed in TWO more places: the caller's own post-return code does `movabs rX, VIP_seed; jmp rX` to enter the first handler, and each handler entry does the uniform 8-insn K1/K2 mix ending in `jmp rax` where rax = (VIP + K1) + ctx[0xc0] = next-handler VA. Full chain: next_handler = (old_VIP + K1) + (0x14038d0d7 - 0x393914).

Each **handler entry** (per `VMP_PRIMARY_HANDLER_SPINE.md`) then repeats a uniform prologue that further mixes K1/K2 with the VIP before falling through to the body and terminating with its own `jmp rax`. The 'dispatcher' as named in Stage 89 is really two cooperating pieces: **0x14038d063 (context-save tail of VMENTER)** executed once per virtualized-function invocation, and the **per-handler entry prologue** executed once per bytecode step.

## 6. Exit sites (control-flow terminators)

- `jmp reg` / `jmp [mem]` exits: **0**
- `ret` exits: **1**
- total control-flow terminators in dispatcher body: **1**

| VA | kind |
|---|---|
| `0x14038d170` | `ret` |

Note: because 0x14038d063 is the **context-save thunk** and not a jmp-dispatcher, its terminator is `ret` — control returns to one of the 9,199 VMENTER call sites, each of which then performs its own `jmp rN` into a per-site first VM handler. The 9,199 **entries into the first VM handler** are therefore enumerated by Stage 89's VMENTER catalog (`VMENTER_FULL_RESOLVED.md`), not by this function body.

## 7. Inner helper `0x14038d171` (called from dispatcher)

Mid-save (at `0x14038d0d2`) the dispatcher does `call 0x14038d171` and on return continues the save. Disassembly of up to 0x200 bytes from the helper:

| VA | bytes | mnemonic | op_str |
|---|---|---|---|
| `0x14038d171` | `50` | `push` | `rax` |
| `0x14038d172` | `53` | `push` | `rbx` |
| `0x14038d173` | `48c7c0ec6cc7ff` | `mov` | `rax, 0xffffffffffc76cec` |
| `0x14038d17a` | `488b5c2410` | `mov` | `rbx, qword ptr [rsp + 0x10]` |
| `0x14038d17f` | `488d1c03` | `lea` | `rbx, [rbx + rax]` |
| `0x14038d183` | `48899c24e0000000` | `mov` | `qword ptr [rsp + 0xe0], rbx` |
| `0x14038d18b` | `5b` | `pop` | `rbx` |
| `0x14038d18c` | `58` | `pop` | `rax` |
| `0x14038d18d` | `c3` | `ret` | `` |

Inner helper landmarks: `0` movabs imm64, `0` indirect jmp(s), `1` ret(s) in the 9-insn window.

### Semantic reverse of the inner helper

The helper does three things:

1. **Read its own return address** via `mov rbx, [rsp+0x10]` after two pushes — that address is `0x14038d0d7` (the instruction after the dispatcher's `call 0x14038d171`).
2. **Add a signed imm32 `0xffffffffffc76cec` (= `-0x393914`)** to it: `0x14038d0d7 - 0x393914 = 0x13fff97c3` — a module-anchored constant that is **invariant under ASLR** because both operands shift together.
3. **Store that value at `[rsp+0xe0]` (helper-view)**. After unwinding the helper's two pushes and the dispatcher's own stack view, this slot resolves to **`r12 + 0xc0`** — i.e. the canonical `ctx[0xc0]` = **dispatcher_base** that every VMP_PRIMARY_HANDLER_SPINE handler reads as `add rcx, qword ptr [r12 + 0xc0]`.

So the dispatch formula is now fully grounded:

```
ctx[0xc0] = (&instruction_after_inner_call) - 0x393914
         = 0x14038d0d7 - 0x393914
         = 0x13fff97c3   // position-independent handler-table anchor

next_handler = new_VIP + ctx[0xc0]
            = (old_VIP + K1_handler) + 0x13fff97c3

Typical VIP range ~0x390000..0x450000 puts next_handler back inside
the 0x14038d000 VMP exec section.
```

## 8. Counts

- prologue_insns (push/sub/mov in prolog phase): `13`
- total instructions decoded (outer): `43`
- total instructions decoded (inner helper): `9`
- movabs imm64 loads (outer): `0`
- movabs imm64 loads (inner): `0`
- indirect jumps (outer): `0`
- indirect jumps (inner): `0`
- `ret` exits (outer): `1`
- canonical context slots mapped: `56`
