# Stage 99 — Driver VMP alt dispatcher 0x14038d2b0 deep carve

> **AUDIT NOTE (2026-12-04):** The `0x14004DCC3` / `−0x389565E` alt-dispatcher base below is byte-refuted. Sample bytes: alt seed sub @0x14038d3bb = `mov rax, 0xFFC76AA2` (−0x38955E), retaddr 0x14038d321 → base **0x140003DC3** (same as primary). See `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`, `audit/dispatcher_base_check.json`, `_AUDIT_REPORT.md`.

PE: `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys`  AMD64, image base `0x140000000`.

Alt dispatcher VA: `0x14038d2b0`  Primary dispatcher VA: `0x14038d063`  Seed sub VA: `0x14038d3bb`.

Disassembly window: `0x300` bytes from the alt dispatcher head.


## Full alt dispatcher head disassembly (0x300 bytes)


```asm
0x14038d2b0: mov      qword ptr [rsp + 8], rcx
0x14038d2b5: movups   xmmword ptr [rsp + 0x10], xmm2
0x14038d2ba: movups   xmmword ptr [rsp + 0x20], xmm12
0x14038d2c0: mov      qword ptr [rsp + 0x30], r8
0x14038d2c5: movups   xmmword ptr [rsp + 0x38], xmm9
0x14038d2cb: mov      qword ptr [rsp + 0x48], r12
0x14038d2d0: mov      qword ptr [rsp + 0x50], r14
0x14038d2d5: movups   xmmword ptr [rsp + 0x58], xmm3
0x14038d2da: movups   xmmword ptr [rsp + 0x68], xmm8
0x14038d2e0: movups   xmmword ptr [rsp + 0x78], xmm5
0x14038d2e5: mov      qword ptr [rsp + 0x88], rsi
0x14038d2ed: push     rax
0x14038d2ee: pushfq   
0x14038d2ef: pop      rax
0x14038d2f0: mov      qword ptr [rsp + 0x98], rax
0x14038d2f8: pop      rax
0x14038d2f9: movups   xmmword ptr [rsp + 0x98], xmm15
0x14038d302: push     rax
0x14038d303: lea      rax, [rsp + 0x1d0]
0x14038d30b: mov      qword ptr [rsp + 0xb0], rax
0x14038d313: pop      rax
0x14038d314: movups   xmmword ptr [rsp + 0xb0], xmm7
0x14038d31c: call     0x14038d3bb
0x14038d321: movups   xmmword ptr [rsp + 0xc8], xmm14
0x14038d32a: movups   xmmword ptr [rsp + 0xd8], xmm6
0x14038d332: mov      qword ptr [rsp + 0xe8], r9
0x14038d33a: mov      qword ptr [rsp + 0xf0], rax
0x14038d342: mov      qword ptr [rsp + 0xf8], r13
0x14038d34a: mov      qword ptr [rsp + 0x100], r15
0x14038d352: mov      qword ptr [rsp + 0x108], r11
0x14038d35a: movups   xmmword ptr [rsp + 0x110], xmm11
0x14038d363: mov      qword ptr [rsp + 0x120], rbp
0x14038d36b: mov      qword ptr [rsp + 0x128], r10
0x14038d373: movups   xmmword ptr [rsp + 0x130], xmm4
0x14038d37b: movups   xmmword ptr [rsp + 0x140], xmm10
0x14038d384: mov      qword ptr [rsp + 0x150], rbx
0x14038d38c: mov      qword ptr [rsp + 0x158], rdi
0x14038d394: movups   xmmword ptr [rsp + 0x160], xmm0
0x14038d39c: mov      qword ptr [rsp + 0x170], rdx
0x14038d3a4: movups   xmmword ptr [rsp + 0x178], xmm1
0x14038d3ac: movups   xmmword ptr [rsp + 0x188], xmm13
0x14038d3b5: lea      r12, [rsp + 8]
0x14038d3ba: ret      
0x14038d3bb: push     rax
0x14038d3bc: push     rbx
0x14038d3bd: mov      rax, 0xffffffffffc76aa2
0x14038d3c4: mov      rbx, qword ptr [rsp + 0x10]
0x14038d3c9: lea      rbx, [rbx + rax]
0x14038d3cd: mov      qword ptr [rsp + 0xd8], rbx
0x14038d3d5: pop      rbx
0x14038d3d6: pop      rax
0x14038d3d7: ret      
0x14038d3d8: mov      rcx, qword ptr [rsp + 8]
0x14038d3dd: movups   xmm2, xmmword ptr [rsp + 0x10]
0x14038d3e2: movups   xmm12, xmmword ptr [rsp + 0x20]
0x14038d3e8: mov      r8, qword ptr [rsp + 0x30]
0x14038d3ed: movups   xmm9, xmmword ptr [rsp + 0x38]
0x14038d3f3: mov      r12, qword ptr [rsp + 0x48]
0x14038d3f8: mov      r14, qword ptr [rsp + 0x50]
0x14038d3fd: movups   xmm3, xmmword ptr [rsp + 0x58]
0x14038d402: movups   xmm8, xmmword ptr [rsp + 0x68]
0x14038d408: movups   xmm5, xmmword ptr [rsp + 0x78]
0x14038d40d: mov      rsi, qword ptr [rsp + 0x88]
0x14038d415: movups   xmm15, xmmword ptr [rsp + 0x98]
0x14038d41e: movups   xmm7, xmmword ptr [rsp + 0xb0]
0x14038d426: movups   xmm14, xmmword ptr [rsp + 0xc8]
0x14038d42f: movups   xmm6, xmmword ptr [rsp + 0xd8]
0x14038d437: mov      r9, qword ptr [rsp + 0xe8]
0x14038d43f: mov      rax, qword ptr [rsp + 0xf0]
0x14038d447: mov      r13, qword ptr [rsp + 0xf8]
0x14038d44f: mov      r15, qword ptr [rsp + 0x100]
0x14038d457: mov      r11, qword ptr [rsp + 0x108]
0x14038d45f: movups   xmm11, xmmword ptr [rsp + 0x110]
0x14038d468: mov      rbp, qword ptr [rsp + 0x120]
0x14038d470: mov      r10, qword ptr [rsp + 0x128]
0x14038d478: movups   xmm4, xmmword ptr [rsp + 0x130]
0x14038d480: movups   xmm10, xmmword ptr [rsp + 0x140]
0x14038d489: mov      rbx, qword ptr [rsp + 0x150]
0x14038d491: mov      rdi, qword ptr [rsp + 0x158]
0x14038d499: movups   xmm0, xmmword ptr [rsp + 0x160]
0x14038d4a1: mov      rdx, qword ptr [rsp + 0x170]
0x14038d4a9: movups   xmm1, xmmword ptr [rsp + 0x178]
0x14038d4b1: movups   xmm13, xmmword ptr [rsp + 0x188]
0x14038d4ba: ret      
0x14038d4bb: mov      rsp, r12
0x14038d4be: call     0x14038d3d8
0x14038d4c3: lea      rsp, [rsp + 0x1c0]
0x14038d4cb: call     qword ptr [rsp + 8]
0x14038d4cf: lea      rsp, [rsp - 0x1c0]
0x14038d4d7: call     0x14038d2b0
0x14038d4dc: and      rsp, 0xfffffffffffffff0
0x14038d4e0: sub      rsp, 8
0x14038d4e4: jmp      0x1400af751
0x14038d4e9: mov      rbp, qword ptr [r12 + 0x1a0]
0x14038d4f1: mov      rax, qword ptr [r12 + 0x198]
0x14038d4f9: mov      rax, qword ptr [rax]
0x14038d4fc: mov      qword ptr [r12 + 0x198], rax
0x14038d504: xor      rbx, rbx
0x14038d507: mov      qword ptr [r12 + 0x1a0], rbx
0x14038d50f: jmp      rbp
0x14038d511: mov      rbx, 1
0x14038d518: jmp      0x14038d507
0x14038d51d: mov      rax, qword ptr [r12 + 0x198]
0x14038d525: mov      rbx, qword ptr [r12 + 0x1a0]
0x14038d52d: mov      rcx, 0x1a0
0x14038d534: mov      rsp, r12
0x14038d537: lea      rdx, [r12 + rax]
0x14038d53b: test     rax, rax
0x14038d53e: js       0x14038d554
0x14038d540: sub      rcx, 0x10
0x14038d544: movups   xmm0, xmmword ptr [r12 + rcx]
0x14038d549: movups   xmmword ptr [rdx + rcx], xmm0
0x14038d54d: jne      0x14038d540
0x14038d54f: add      rsp, rax
0x14038d552: jmp      0x14038d56b
0x14038d554: add      rsp, rax
0x14038d557: xor      edi, edi
0x14038d559: movups   xmm0, xmmword ptr [r12 + rdi]
0x14038d55e: movups   xmmword ptr [rdx + rdi], xmm0
0x14038d562: add      rdi, 0x10
0x14038d566: cmp      rdi, rcx
0x14038d569: jne      0x14038d559
0x14038d56b: mov      r12, rsp
0x14038d56e: and      rsp, 0xfffffffffffffff0
0x14038d572: sub      rsp, 8
0x14038d576: jmp      rbx
0x14038d578: jmp      0x14000ae9c
0x14038d57d: jmp      0x14000aedd
0x14038d582: lea      rsp, [rsp - 0x1c0]
0x14038d58a: call     0x14038d2b0
0x14038d58f: and      rsp, 0xfffffffffffffff0
0x14038d593: sub      rsp, 8
0x14038d597: jmp      0x14000af30
0x14038d59c: jmp      0x14000af5b
0x14038d5a1: jmp      0x14000afd2
0x14038d5a6: mov      rbp, qword ptr [r12 + 0x198]
```

## Alt prologue (head → first `call 0x14038d3bb`)


Alt prologue instruction count: **23**.

```asm
0x14038d2b0: mov      qword ptr [rsp + 8], rcx
0x14038d2b5: movups   xmmword ptr [rsp + 0x10], xmm2
0x14038d2ba: movups   xmmword ptr [rsp + 0x20], xmm12
0x14038d2c0: mov      qword ptr [rsp + 0x30], r8
0x14038d2c5: movups   xmmword ptr [rsp + 0x38], xmm9
0x14038d2cb: mov      qword ptr [rsp + 0x48], r12
0x14038d2d0: mov      qword ptr [rsp + 0x50], r14
0x14038d2d5: movups   xmmword ptr [rsp + 0x58], xmm3
0x14038d2da: movups   xmmword ptr [rsp + 0x68], xmm8
0x14038d2e0: movups   xmmword ptr [rsp + 0x78], xmm5
0x14038d2e5: mov      qword ptr [rsp + 0x88], rsi
0x14038d2ed: push     rax
0x14038d2ee: pushfq   
0x14038d2ef: pop      rax
0x14038d2f0: mov      qword ptr [rsp + 0x98], rax
0x14038d2f8: pop      rax
0x14038d2f9: movups   xmmword ptr [rsp + 0x98], xmm15
0x14038d302: push     rax
0x14038d303: lea      rax, [rsp + 0x1d0]
0x14038d30b: mov      qword ptr [rsp + 0xb0], rax
0x14038d313: pop      rax
0x14038d314: movups   xmmword ptr [rsp + 0xb0], xmm7
0x14038d31c: call     0x14038d3bb
```

## Primary dispatcher head (same window) for comparison


Primary prologue instruction count (until first `ret` or 60 insns): **43**.

```asm
0x14038d063: mov      qword ptr [rsp + 0x10], rcx
0x14038d068: movups   xmmword ptr [rsp + 0x18], xmm2
0x14038d06d: movups   xmmword ptr [rsp + 0x28], xmm12
0x14038d073: mov      qword ptr [rsp + 0x38], r8
0x14038d078: movups   xmmword ptr [rsp + 0x40], xmm9
0x14038d07e: mov      qword ptr [rsp + 0x50], r12
0x14038d083: mov      qword ptr [rsp + 0x58], r14
0x14038d088: movups   xmmword ptr [rsp + 0x60], xmm3
0x14038d08d: movups   xmmword ptr [rsp + 0x70], xmm8
0x14038d093: movups   xmmword ptr [rsp + 0x80], xmm5
0x14038d09b: mov      qword ptr [rsp + 0x90], rsi
0x14038d0a3: push     rax
0x14038d0a4: pushfq   
0x14038d0a5: pop      rax
0x14038d0a6: mov      qword ptr [rsp + 0xa0], rax
0x14038d0ae: pop      rax
0x14038d0af: movups   xmmword ptr [rsp + 0xa0], xmm15
0x14038d0b8: push     rax
0x14038d0b9: lea      rax, [rsp + 0x1d0]
0x14038d0c1: mov      qword ptr [rsp + 0xb8], rax
0x14038d0c9: pop      rax
0x14038d0ca: movups   xmmword ptr [rsp + 0xb8], xmm7
0x14038d0d2: call     0x14038d171
0x14038d0d7: movups   xmmword ptr [rsp + 0xd0], xmm14
0x14038d0e0: movups   xmmword ptr [rsp + 0xe0], xmm6
0x14038d0e8: mov      qword ptr [rsp + 0xf0], r9
0x14038d0f0: mov      qword ptr [rsp + 0xf8], rax
0x14038d0f8: mov      qword ptr [rsp + 0x100], r13
0x14038d100: mov      qword ptr [rsp + 0x108], r15
0x14038d108: mov      qword ptr [rsp + 0x110], r11
0x14038d110: movups   xmmword ptr [rsp + 0x118], xmm11
0x14038d119: mov      qword ptr [rsp + 0x128], rbp
0x14038d121: mov      qword ptr [rsp + 0x130], r10
0x14038d129: movups   xmmword ptr [rsp + 0x138], xmm4
0x14038d131: movups   xmmword ptr [rsp + 0x148], xmm10
0x14038d13a: mov      qword ptr [rsp + 0x158], rbx
0x14038d142: mov      qword ptr [rsp + 0x160], rdi
0x14038d14a: movups   xmmword ptr [rsp + 0x168], xmm0
0x14038d152: mov      qword ptr [rsp + 0x178], rdx
0x14038d15a: movups   xmmword ptr [rsp + 0x180], xmm1
0x14038d162: movups   xmmword ptr [rsp + 0x190], xmm13
0x14038d16b: lea      r12, [rsp + 8]
0x14038d170: ret      
```

## Prologue diff: primary vs alt (position-by-position)


Length: primary prologue = 43 insns, alt prologue = 23 insns.

Positional mismatches in the common prefix: **16**. Tail-length delta: **20**. Combined diff count: **36**.

| # | primary | alt |
|---|---|---|
| 0 | `mov qword ptr [rsp + 0x10], rcx` | `mov qword ptr [rsp + 8], rcx` |
| 1 | `movups xmmword ptr [rsp + 0x18], xmm2` | `movups xmmword ptr [rsp + 0x10], xmm2` |
| 2 | `movups xmmword ptr [rsp + 0x28], xmm12` | `movups xmmword ptr [rsp + 0x20], xmm12` |
| 3 | `mov qword ptr [rsp + 0x38], r8` | `mov qword ptr [rsp + 0x30], r8` |
| 4 | `movups xmmword ptr [rsp + 0x40], xmm9` | `movups xmmword ptr [rsp + 0x38], xmm9` |
| 5 | `mov qword ptr [rsp + 0x50], r12` | `mov qword ptr [rsp + 0x48], r12` |
| 6 | `mov qword ptr [rsp + 0x58], r14` | `mov qword ptr [rsp + 0x50], r14` |
| 7 | `movups xmmword ptr [rsp + 0x60], xmm3` | `movups xmmword ptr [rsp + 0x58], xmm3` |
| 8 | `movups xmmword ptr [rsp + 0x70], xmm8` | `movups xmmword ptr [rsp + 0x68], xmm8` |
| 9 | `movups xmmword ptr [rsp + 0x80], xmm5` | `movups xmmword ptr [rsp + 0x78], xmm5` |
| 10 | `mov qword ptr [rsp + 0x90], rsi` | `mov qword ptr [rsp + 0x88], rsi` |
| 14 | `mov qword ptr [rsp + 0xa0], rax` | `mov qword ptr [rsp + 0x98], rax` |
| 16 | `movups xmmword ptr [rsp + 0xa0], xmm15` | `movups xmmword ptr [rsp + 0x98], xmm15` |
| 19 | `mov qword ptr [rsp + 0xb8], rax` | `mov qword ptr [rsp + 0xb0], rax` |
| 21 | `movups xmmword ptr [rsp + 0xb8], xmm7` | `movups xmmword ptr [rsp + 0xb0], xmm7` |
| 22 | `call 0x14038d171` | `call 0x14038d3bb` |

## Alt dispatcher memory-write slots (writes against `[rsp+N]`)


Unique slot offsets written in the alt head: **30**.

| slot | writes | last source | last VA |
|---|---|---|---|
| `0x10` | 1 | `xmm2` | `0x14038d2b5` |
| `0x20` | 1 | `xmm12` | `0x14038d2ba` |
| `0x30` | 1 | `r8` | `0x14038d2c0` |
| `0x38` | 1 | `xmm9` | `0x14038d2c5` |
| `0x48` | 1 | `r12` | `0x14038d2cb` |
| `0x50` | 1 | `r14` | `0x14038d2d0` |
| `0x58` | 1 | `xmm3` | `0x14038d2d5` |
| `0x68` | 1 | `xmm8` | `0x14038d2da` |
| `0x78` | 1 | `xmm5` | `0x14038d2e0` |
| `0x88` | 1 | `rsi` | `0x14038d2e5` |
| `0x98` | 2 | `xmm15` | `0x14038d2f9` |
| `0xb0` | 2 | `xmm7` | `0x14038d314` |
| `0xc8` | 1 | `xmm14` | `0x14038d321` |
| `0xd8` | 2 | `rbx` | `0x14038d3cd` |
| `0xe8` | 1 | `r9` | `0x14038d332` |
| `0xf0` | 1 | `rax` | `0x14038d33a` |
| `0xf8` | 1 | `r13` | `0x14038d342` |
| `0x100` | 1 | `r15` | `0x14038d34a` |
| `0x108` | 1 | `r11` | `0x14038d352` |
| `0x110` | 1 | `xmm11` | `0x14038d35a` |
| `0x120` | 1 | `rbp` | `0x14038d363` |
| `0x128` | 1 | `r10` | `0x14038d36b` |
| `0x130` | 1 | `xmm4` | `0x14038d373` |
| `0x140` | 1 | `xmm10` | `0x14038d37b` |
| `0x150` | 1 | `rbx` | `0x14038d384` |
| `0x158` | 1 | `rdi` | `0x14038d38c` |
| `0x160` | 1 | `xmm0` | `0x14038d394` |
| `0x170` | 1 | `rdx` | `0x14038d39c` |
| `0x178` | 1 | `xmm1` | `0x14038d3a4` |
| `0x188` | 1 | `xmm13` | `0x14038d3ac` |

## VIP0 source identification (where the alt dispatcher gets the initial VIP from)


Stage 8 proved the alt dispatcher does *not* read the caller's RAX
directly — the caller's RAX is saved by `push rax` and then popped by
the dispatcher's own save sequence. However, the *restored* RAX value
(which is still the caller's RAX because the push/pop pair preserves
it) is written to the context slot that becomes VIP0 for the first
alt handler.

Write(s) into `[rsp+0xf0]` found in the alt dispatcher body: **1**.

```asm
0x14038d33a: mov      qword ptr [rsp + 0xf0], rax
```

After `call 0x14038d3bb` returns, the dispatcher executes

```asm
0x14038d33a: mov    [rsp+0xf0], rax
```

That is the slot the **first alt handler** picks up as its initial
VIP via `mov rdx, [r12+0xf0]; … ; mov [r12], rdx` (see
`0x1400af774`/`0x1400af78d`).

RAX at that instant is whatever `sub_0x14038d3bb` left in it. Since
that subroutine does `push rax; …; pop rax; ret`, it preserves the
caller's RAX. The caller's RAX at VMENTER is itself the alt chain's
per-call-site seed. Therefore:

**VIP0 source = context slot `[rsp+0xf0]` (== `[r12+0xf0]` after the
handler relabels rsp as r12), populated from the preserved caller
RAX round-tripped through `sub_0x14038d3bb`.**

This is *not* a direct read of caller-RAX — the alt dispatcher reads
a memory slot. Caller-RAX is only the *value provider*; the slot is
the *source*. That reconciles Stage 8's finding that VIP0 is not
sourced from a register with the earlier observation that
caller-RAX ultimately supplies the number.


## sub_0x14038d3bb — role inside the alt dispatcher


Instruction count: **9**.

```asm
0x14038d3bb: push     rax
0x14038d3bc: push     rbx
0x14038d3bd: mov      rax, 0xffffffffffc76aa2
0x14038d3c4: mov      rbx, qword ptr [rsp + 0x10]
0x14038d3c9: lea      rbx, [rbx + rax]
0x14038d3cd: mov      qword ptr [rsp + 0xd8], rbx
0x14038d3d5: pop      rbx
0x14038d3d6: pop      rax
0x14038d3d7: ret      
```

Per instruction:

- `push rax` / `push rbx`             — save registers so we can
  compute without clobbering the caller's RAX (crucial: preserves the
  VIP0 seed).
- `mov rax, 0xffffffffffc76aa2`       — load the signed delta
  `-0x389565e` (= `-3,773,278`).
- `mov rbx, [rsp+0x10]`               — fetch the subroutine's *own*
  return address (which is always `0x14038d321` because only
  `0x14038d31c` calls here).
- `lea rbx, [rbx+rax]`                — derived = `0x14038d321 + (-0x389565e)` = **`0x14004dcc3`**.
- `mov [rsp+0xd8], rbx`               — writes into slot `0xd8`
  relative to *inner* rsp. After unwinding the two pushes that
  resolves to **slot `0xc0` of the outer dispatcher frame**, which is
  the `add rcx, [r12+0xc0]` dispatcher-base term that every ADD-chain
  (primary and alt) uses.
- `pop rbx` / `pop rax`               — restore. RAX exits unchanged
  → the caller's RAX survives and becomes VIP0 after
  `mov [rsp+0xf0], rax` at `0x14038d33a`.
- `ret`                               — return to `0x14038d321`.

**Role**: `sub_0x14038d3bb` is a *fixed-constant installer*. It
computes the alt-chain dispatcher base `0x14004dcc3` from its own
return address (RIP-derived constant obfuscation) and writes it into
VM context slot `0xc0`. It does **not** touch VIP0 — that one travels
transparently through RAX.


## Calls emitted from the alt dispatcher body


Calls in the first `0x300` bytes: **5**.

| va | target | insn |
|---|---|---|
| `0x14038d31c` | `0x14038d3bb` | `0x14038d31c: call     0x14038d3bb` |
| `0x14038d4be` | `0x14038d3d8` | `0x14038d4be: call     0x14038d3d8` |
| `0x14038d4cb` | `(indirect)` | `0x14038d4cb: call     qword ptr [rsp + 8]` |
| `0x14038d4d7` | `0x14038d2b0` | `0x14038d4d7: call     0x14038d2b0` |
| `0x14038d58a` | `0x14038d2b0` | `0x14038d58a: call     0x14038d2b0` |

## Exit sites in the alt dispatcher head


ret/jmp count: **13**.

| kind | va | insn |
|---|---|---|
| ret | `0x14038d3ba` | `0x14038d3ba: ret      ` |
| ret | `0x14038d3d7` | `0x14038d3d7: ret      ` |
| ret | `0x14038d4ba` | `0x14038d4ba: ret      ` |
| jmp | `0x14038d4e4` | `0x14038d4e4: jmp      0x1400af751` |
| jmp | `0x14038d50f` | `0x14038d50f: jmp      rbp` |
| jmp | `0x14038d518` | `0x14038d518: jmp      0x14038d507` |
| jmp | `0x14038d552` | `0x14038d552: jmp      0x14038d56b` |
| jmp | `0x14038d576` | `0x14038d576: jmp      rbx` |
| jmp | `0x14038d578` | `0x14038d578: jmp      0x14000ae9c` |
| jmp | `0x14038d57d` | `0x14038d57d: jmp      0x14000aedd` |
| jmp | `0x14038d597` | `0x14038d597: jmp      0x14000af30` |
| jmp | `0x14038d59c` | `0x14038d59c: jmp      0x14000af5b` |
| jmp | `0x14038d5a1` | `0x14038d5a1: jmp      0x14000afd2` |

## Alt dispatch formula vs primary



**Primary dispatcher (0x14038d063)**

1. Caller emits an inline `movabs rax, <seed>; mov [r12], rax` immediately before `call 0x14038d063`.
2. Dispatcher body saves registers into the stack frame it owns.
3. Dispatcher installs its dispatcher-base constant into `[r12+0xc0]` directly (no intermediate subroutine).
4. Hands off to a uniform first handler that already knows VIP0 via `[r12]`.

Per-handler key schedule in primary chains:
```
rax = [r12]                       ; VIP
rcx = K1 + rax                    ; (ADD, 64-bit)
[r12] = rcx                       ; new VIP
rdx = K2 + rax
[r12+0x198] = rdx                 ; vector result slot (PRIMARY: 0x198)
rcx = rcx + [r12+0xc0]            ; + dispatcher base
rax = K3 + rcx
jmp rax                           ; -> next handler
```

**Alt dispatcher (0x14038d2b0)**

1. Caller sets RAX to the per-call-site VIP0 seed **before** `lea rsp, [rsp-0x1c0]; call 0x14038d2b0`. No inline writable `movabs rax, <seed>` next to the call — the load is upstream in the caller's basic block.
2. Dispatcher body saves a richer GPR+XMM set with deliberate double-writes to `[rsp+0x98]` and `[rsp+0xb0]` (RFLAGS→xmm15, saved-RSP→xmm7).
3. Dispatcher invokes `sub_0x14038d3bb` which:
   - installs the fixed alt dispatcher base `0x14004dcc3` into context slot `[rsp+0xc0]` (which becomes `[r12+0xc0]` once the first handler relabels rsp as r12);
   - preserves caller RAX through push/pop.
4. On return, dispatcher writes `mov [rsp+0xf0], rax` — persisting caller RAX as **VIP0** in slot `0xf0`.
5. First alt handler reads `[r12+0xf0]` to get VIP0 and stores it to `[r12]` (the live-VIP slot). From there execution follows per-handler custom entries (non-uniform; 2,865 variants).

Per-handler key schedule (where an alt chain uses the canonical ADD template, e.g. 0x1400af79b):
```
rax = [r12]                       ; VIP (sourced from slot 0xf0 once)
rcx = K1 + rax
[r12] = rcx                       ; new VIP
rdx = K2 + rax
[r12+0x1b0] = rdx                 ; vector result slot (ALT: 0x1b0, not 0x198!)
rcx = rcx + [r12+0xc0]            ; + dispatcher base (0x14004dcc3)
rax = K3 + rcx
jmp rax
```

### Differences at a glance

| axis | primary | alt |
|---|---|---|
| seed delivery | inline `movabs rax, imm64` next to call | caller's RAX at VMENTER, hidden in a register |
| seed install | direct `mov [r12], rax` by caller | `mov [rsp+0xf0], rax` by dispatcher, then handler copies to `[r12]` |
| dispatcher base install | literal/inline (direct) | RIP-relative subroutine `sub_0x14038d3bb` |
| dispatcher base value | varies per chain | fixed `0x14004dcc3` |
| vector result slot | `[r12+0x198]` | `[r12+0x1b0]` |
| handler entry template | uniform ADD-chain | non-uniform; 2,865 custom entries |
| save set | GPR only | GPR + XMM2/3/4/5/6/7/8/9/10/11/14/15 |
| save-slot double-writes | none | `[rsp+0x98]` and `[rsp+0xb0]` double-written |
| 2nd result-vector slot | n/a | `0x1b0` (while primary uses `0x198`) |

### Combined alt dispatch formula

```
VIP0        := caller_RAX_at_VMENTER
disp_base   := 0x14004dcc3              ; installed into [r12+0xc0] by sub_0x14038d3bb
VIP_{n+1}   := K1_n + VIP_n             ; stored to [r12]
VEC_n       := K2_n + VIP_n             ; stored to [r12+0x1b0]
next_hdlr   := K3_n + (K1_n + VIP_n + disp_base)
```


## Counts


```json
{
  "alt_prologue_insns": 23,
  "vip_source_slots": 1,
  "sub_dispatcher_calls": 5,
  "exit_sites": 13,
  "alt_vs_primary_diff_count": 36,
  "sub_instructions": 9,
  "unique_memory_slots": 30,
  "alt_disasm_bytes": 768,
  "alt_insns_total": 136
}
```