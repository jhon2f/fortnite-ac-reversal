# EAC driver — alt-pool handler K-decrypt op scan (Stage 51)

Source anchor: 9-byte micro-trampoline `48 83 e4 f0 48 83 ec 08 e9 rel32` in exec sections of `EasyAntiCheat_EOS.sys`.

- Unique alt first-handler VAs: **12674**
- Handlers with 3-movabs K-triple + `jmp reg` exit: **9566**
- Sampled for decrypt-op tracing: **200** (stratified across exec sections)

## Handler-level bucket distribution

Per-handler decrypt pattern, assigned in priority order
`multi_stage > xor_context > xor_vip > sub_base > complex`. One bucket per handler.

| Bucket | Count | % |
|---|---:|---:|
| `xor_vip_pattern` | 44 | 22.0% |
| `xor_context_pattern` | 2 | 1.0% |
| `sub_base_pattern` | 0 | 0.0% |
| `multi_stage_pattern` | 152 | 76.0% |
| `complex_pattern` | 2 | 1.0% |

## Per-K-register bucket distribution (3× handlers)

Each sampled handler has 3 K-defs (K1/K2/K3). This counts each K's op-pattern independently.

| Per-K pattern | Count |
|---|---:|
| `K_op_VIP` | 238 |
| `K_op_chainreg` | 201 |
| `multi_add` | 151 |
| `complex_single` | 4 |
| `no_mutation` | 3 |
| `K_op_ctx` | 2 |
| `multi_mixed` | 1 |

## Arithmetic-op frequency across K-reg mutations

The group operation used to combine K with other quantities.

| Mnemonic | Count |
|---|---:|
| `add` | 736 |
| `xor` | 8 |
| `imul` | 2 |
| `or` | 2 |
| `and` | 1 |
| `lea` | 1 |

## (mnemonic, source-kind) frequency

Maps each op to WHAT it combines K with. `VIP` = register that received `mov r64, [r12]` (disp 0). `[r12+off]` = VM-context memory slot. `reg=other` = a chain-register that itself aggregates VIP+ctx.

| (mnem, source) | Count |
|---|---:|
| `add` / `reg` | 585 |
| `add` / `mem` | 151 |
| `xor` / `reg` | 6 |
| `xor` / `mem` | 2 |
| `or` / `reg` | 2 |
| `and` / `reg` | 1 |
| `imul` / `mem` | 1 |
| `imul` / `reg` | 1 |
| `lea` / `mem` | 1 |

## Representative disasm per handler bucket

### xor_vip_pattern  —  handler `0x140016ffe`

VIP register: `rax`

K-register traces:

- `rdx` ← `0xa4a9a87918e46dac`  →  pattern = `K_op_VIP`
    - `0x14001702f` add rdx, rax  [add, src=reg:VIP]
- `rdx` ← `0x96da449892f91e9b`  →  pattern = `K_op_VIP`
    - `0x14001702f` add rdx, rax  [add, src=reg:VIP]
- `rax` ← `0x196a10ffdc105f96`  →  pattern = `K_op_chainreg`
    - `0x14001704c` add rax, rcx  [add, src=reg:rcx]

Full disasm:

```asm
0x140016ffe: mov rax, qword ptr [r12]
0x140017002: movabs rcx, 0x94296ad18a4beb34
0x14001700c: add rcx, rax
0x14001700f: mov qword ptr [r12], rcx
0x140017013: movabs rdx, 0xa4a9a87918e46dac
0x14001701d: mov qword ptr [r12 + 0x198], rdx
0x140017025: movabs rdx, 0x96da449892f91e9b
0x14001702f: add rdx, rax
0x140017032: mov qword ptr [r12 + 0x1a0], rdx
0x14001703a: add rcx, qword ptr [r12 + 0xc0]
0x140017042: movabs rax, 0x196a10ffdc105f96
0x14001704c: add rax, rcx
0x14001704f: jmp rax
```

### xor_context_pattern  —  handler `0x140112833`

VIP register: `None`

K-register traces:

- `rdx` ← `0x51d0ffcdae721313`  →  pattern = `K_op_ctx`
    - `0x14011284d` xor rdx, qword ptr [r12 + 0xf8]  [xor, src=mem:[r12+0xf8]]
- `rdi` ← `0x96d39565cd369afb`  →  pattern = `complex_single`
    - `0x140112866` imul rdi, qword ptr [r12 + 0xe8]  [imul, src=mem:[r12+0xe8]]
- `rcx` ← `0x716144b5f2efe44c`  →  pattern = `K_op_chainreg`
    - `0x14011288f` xor rcx, rdi  [xor, src=reg:rdi]

Full disasm:

```asm
0x140112833: mov rcx, qword ptr [r12 + 0xa0]
0x14011283b: mov rax, qword ptr [r12 + 0xb8]
0x140112843: movabs rdx, 0x51d0ffcdae721313
0x14011284d: xor rdx, qword ptr [r12 + 0xf8]
0x140112855: lea rsi, [rax + 0x1226d]
0x14011285c: movabs rdi, 0x96d39565cd369afb
0x140112866: imul rdi, qword ptr [r12 + 0xe8]
0x14011286f: mov r8d, 0xf0
0x140112875: add r8, qword ptr [r12 + 0x118]
0x14011287d: mov qword ptr [rcx + 8], rsi
0x140112881: mov qword ptr [r12], rdx
0x140112885: movabs rcx, 0x716144b5f2efe44c
0x14011288f: xor rcx, rdi
0x140112892: mov qword ptr [r12 + 0x28], rcx
0x140112897: mov qword ptr [r12 + 0x148], r8
0x14011289f: mov qword ptr [r12 + 0x168], r8
0x1401128a7: add rax, 0x3a06e6
0x1401128ad: jmp rax
```

### sub_base_pattern

_no occurrences in sample_

### multi_stage_pattern  —  handler `0x14000e7c0`

VIP register: `rax`

K-register traces:

- `rcx` ← `0x6870afa8a9b3df93`  →  pattern = `multi_add`
    - `0x14000e7ce` add rcx, rax  [add, src=reg:VIP]
    - `0x14000e7ea` add rcx, qword ptr [r12 + 0xc0]  [add, src=mem:[r12+0xc0]]
- `rdx` ← `0x2b3641d800c17d5a`  →  pattern = `K_op_VIP`
    - `0x14000e7df` add rdx, rax  [add, src=reg:VIP]
- `rax` ← `0x9c5b5c818e458858`  →  pattern = `K_op_chainreg`
    - `0x14000e7fc` add rax, rcx  [add, src=reg:rcx]

Full disasm:

```asm
0x14000e7c0: mov rax, qword ptr [r12]
0x14000e7c4: movabs rcx, 0x6870afa8a9b3df93
0x14000e7ce: add rcx, rax
0x14000e7d1: mov qword ptr [r12], rcx
0x14000e7d5: movabs rdx, 0x2b3641d800c17d5a
0x14000e7df: add rdx, rax
0x14000e7e2: mov qword ptr [r12 + 0x198], rdx
0x14000e7ea: add rcx, qword ptr [r12 + 0xc0]
0x14000e7f2: movabs rax, 0x9c5b5c818e458858
0x14000e7fc: add rax, rcx
0x14000e7ff: jmp rax
```

### complex_pattern  —  handler `0x14009b346`

VIP register: `None`

K-register traces:

- `r11` ← `0xffffffffff`  →  pattern = `complex_single`
    - `0x14009b436` and r11, r9  [and, src=reg:r9]
- `r10` ← `0x3d90d79816929223`  →  pattern = `K_op_chainreg`
    - `0x14009b443` xor r10, r8  [xor, src=reg:r8]
- `rbx` ← `0x9f0a2760b4ca5ab8`  →  pattern = `K_op_chainreg`
    - `0x14009b454` xor rbx, r8  [xor, src=reg:r8]

Full disasm:

```asm
0x14009b346: push rbp
0x14009b347: mov rbp, rsp
0x14009b34a: sub rsp, 0x70
0x14009b34e: mov rax, qword ptr [r12 + 0x80]
0x14009b356: mov qword ptr [rbp - 0x50], rax
0x14009b35a: mov rdi, qword ptr [r12 + 0xe8]
0x14009b362: mov r8, qword ptr [r12 + 0x148]
0x14009b36a: test rdi, rdi
0x14009b36d: cmove rax, rdi
0x14009b371: mov qword ptr [rbp - 0x60], rax
0x14009b375: mov eax, 0x3db415
0x14009b37a: mov ecx, 0x431fc9
0x14009b37f: cmove rcx, rax
0x14009b383: movabs rax, 0x817703c9cf2e1015
0x14009b38d: xor rax, r8
0x14009b390: test rdi, rdi
0x14009b393: cmove rax, rdi
0x14009b397: mov qword ptr [rbp - 0x58], rax
0x14009b39b: movabs r13, 0x15dd787ddeb9a36c
0x14009b3a5: xor r13, r8
0x14009b3a8: movabs rax, 0xc6d685a978c84a4b
0x14009b3b2: xor rax, r8
0x14009b3b5: mov qword ptr [rbp - 0x10], rax
0x14009b3b9: movabs rax, 0x92d1cde04047aa7f
0x14009b3c3: xor rax, r8
0x14009b3c6: mov qword ptr [rbp - 0x18], rax
0x14009b3ca: movabs rax, 0xbbdb7e34f4eb3885
0x14009b3d4: xor rax, r8
0x14009b3d7: mov qword ptr [rbp - 0x28], rax
0x14009b3db: movabs rax, 0x3081dcc7922cafa7
0x14009b3e5: xor rax, r8
0x14009b3e8: mov qword ptr [rbp - 0x20], rax
0x14009b3ec: movabs rax, 0xc0140bf4ccf5a29e
0x14009b3f6: xor rax, r8
0x14009b3f9: mov qword ptr [rbp - 0x30], rax
0x14009b3fd: movabs rax, 0x7bf762d994f2b5bc
0x14009b407: xor rax, r8
0x14009b40a: mov qword ptr [rbp - 0x38], rax
0x14009b40e: movabs rax, 0x233c6c4ba8604b77
0x14009b418: xor rax, r8
0x14009b41b: mov qword ptr [rbp - 0x40], rax
0x14009b41f: movabs r9, 0x93ed888475acdcc
0x14009b429: xor r9, r8
0x14009b42c: movabs r11, 0xffffffffff
0x14009b436: and r11, r9
0x14009b439: movabs r10, 0x3d90d79816929223
0x14009b443: xor r10, r8
0x14009b446: shr r9, 0x28
0x14009b44a: movabs rbx, 0x9f0a2760b4ca5ab8
0x14009b454: xor rbx, r8
0x14009b457: add rcx, qword ptr [r12 + 0xb8]
0x14009b45f: mov qword ptr [rbp - 0x48], rcx
0x14009b463: xor r14d, r14d
0x14009b466: test rdi, rdi
0x14009b469: cmove r11, qword ptr [r12 + 0x40]
0x14009b46f: cmove r10, qword ptr [r12 + 0xf0]
0x14009b478: cmove r9, qword ptr [r12 + 0xf8]
0x14009b481: cmove rbx, qword ptr [r12 + 0x150]
0x14009b48a: mov rax, qword ptr [r12 + 0x158]
0x14009b492: cmovne rax, r14
0x14009b496: mov qword ptr [rbp - 8], rax
0x14009b49a: cmove r14, qword ptr [r12 + 0x160]
0x14009b4a3: mov r15, qword ptr [r12 + 0x48]
0x14009b4a8: mov rax, qword ptr [r12 + 0x118]
0x14009b4b0: mov qword ptr [rax + 0x140], rdi
0x14009b4b7: lea rcx, [rax + 0x70]
0x14009b4bb: lea rsi, [rbp - 0x70]
0x14009b4bf: cmove rcx, rsi
0x14009b4c3: xorps xmm0, xmm0
0x14009b4c6: lea rdx, [rax + 0x60]
0x14009b4ca: cmove rdx, rsi
0x14009b4ce: movups xmmword ptr [rcx], xmm0
0x14009b4d1: lea rcx, [rax + 0x50]
0x14009b4d5: cmove rcx, rsi
0x14009b4d9: movups xmmword ptr [rdx], xmm0
0x14009b4dc: lea rdx, [rax + 0x100]
0x14009b4e3: cmove rdx, rsi
0x14009b4e7: movups xmmword ptr [rcx], xmm0
0x14009b4ea: lea rcx, [rax + 0x180]
0x14009b4f1: cmove rcx, rsi
0x14009b4f5: mov qword ptr [rdx], r13
0x14009b4f8: lea rdx, [rax + 0xd0]
0x14009b4ff: cmove rdx, rsi
0x14009b503: mov r13, qword ptr [rbp - 0x10]
0x14009b507: mov qword ptr [rcx], r13
0x14009b50a: lea rcx, [rax + 0xd8]
0x14009b511: cmove rcx, rsi
0x14009b515: mov r13, qword ptr [rbp - 0x18]
0x14009b519: mov qword ptr [rdx], r13
0x14009b51c: lea rdx, [rax + 0x118]
0x14009b523: cmove rdx, rsi
0x14009b527: mov r13, qword ptr [rbp - 0x28]
0x14009b52b: mov qword ptr [rcx], r13
0x14009b52e: lea rcx, [rax + 0x120]
0x14009b535: cmove rcx, rsi
0x14009b539: mov r13, qword ptr [rbp - 0x20]
0x14009b53d: mov qword ptr [rdx], r13
0x14009b540: lea rdx, [rax + 0x158]
0x14009b547: cmove rdx, rsi
0x14009b54b: mov r13, qword ptr [rbp - 0x30]
0x14009b54f: mov qword ptr [rcx], r13
0x14009b552: lea rcx, [rax + 0xf0]
0x14009b559: cmove rcx, rsi
0x14009b55d: mov r13, qword ptr [rbp - 0x38]
0x14009b561: mov qword ptr [rdx], r13
0x14009b564: lea rdx, [rax + 0x130]
0x14009b56b: cmove rdx, rsi
0x14009b56f: mov r13, qword ptr [rbp - 0x40]
0x14009b573: mov qword ptr [rcx], r13
0x14009b576: lea rcx, [rax + 0x110]
0x14009b57d: cmove rcx, rsi
0x14009b581: mov qword ptr [rdx], r8
0x14009b584: mov rdx, qword ptr [rbp - 0x50]
0x14009b588: mov qword ptr [rcx], rdx
0x14009b58b: cmove rdx, rsi
0x14009b58f: cmovne r15, qword ptr [rdx]
0x14009b593: add rax, 0x128
0x14009b599: test rdi, rdi
0x14009b59c: cmove rax, rsi
0x14009b5a0: mov qword ptr [rax], 0
0x14009b5a7: mov qword ptr [r12 + 0x40], r11
0x14009b5ac: mov qword ptr [r12 + 0x48], r15
0x14009b5b1: mov rax, qword ptr [rbp - 0x58]
0x14009b5b5: mov qword ptr [r12 + 0x80], rax
0x14009b5bd: mov rax, qword ptr [rbp - 0x60]
0x14009b5c1: mov qword ptr [r12 + 0xe8], rax
0x14009b5c9: mov qword ptr [r12 + 0xf0], r10
0x14009b5d1: mov qword ptr [r12 + 0xf8], r9
0x14009b5d9: mov qword ptr [r12 + 0x150], rbx
0x14009b5e1: mov qword ptr [r12 + 0x160], r14
0x14009b5e9: mov rax, qword ptr [rbp - 8]
0x14009b5ed: mov qword ptr [r12 + 0x158], rax
0x14009b5f5: mov rax, qword ptr [rbp - 0x48]
0x14009b5f9: add rsp, 0x70
0x14009b5fd: pop rbp
0x14009b5fe: jmp rax
```

## Per-sampled-handler table (first 40)

| VA | Section | VIP | K1-pat | K2-pat | K3-pat | Handler bucket |
|---|---|---|---|---|---|---|
| `0x14000e7c0` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140016ffe` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x140019302` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140021e4d` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x14003e097` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140052025` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14005ea9c` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140061072` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14007750c` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400836ea` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400866b8` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14008b1f4` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x14009b346` | `.text` | `None` | `complex_single` | `K_op_chainreg` | `K_op_chainreg` | `complex_pattern` |
| `0x1400a7183` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400aefef` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x1400b8516` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400bea9d` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400c6e04` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400d4ad8` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400d8fcf` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400e735f` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x1400f04c2` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1400f531d` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x140108e9e` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x14010b249` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140112833` | `.text` | `None` | `K_op_ctx` | `complex_single` | `K_op_chainreg` | `xor_context_pattern` |
| `0x140131e33` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x1401338c3` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14014eb2b` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14015693f` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x140165e6f` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14016ee1e` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14017244c` | `.text` | `rax` | `K_op_VIP` | `K_op_VIP` | `K_op_chainreg` | `xor_vip_pattern` |
| `0x1401767be` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140179bee` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140182520` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14018c277` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x14018c941` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140196e58` | `.text` | `rax` | `multi_add` | `K_op_VIP` | `K_op_chainreg` | `multi_stage_pattern` |
| `0x140197c31` | `.text` | `None` | `no_mutation` | `no_mutation` | `no_mutation` | `complex_pattern` |

## Recommendation for dynamic-trace decrypt implementation

Dominant arithmetic op across all K-reg mutations: **`add`** (736 occurrences).

**Dominant handler shape** (observed in the majority of sampled alt handlers):

```
mov   VIP, [r12]                 ; load current VIP into a GPR (rax in template)
movabs K1reg, imm64              ; K1
add    K1reg, VIP                ; K1 += VIP        <-- decrypt step 1
mov   [r12], K1reg               ; store next VIP
movabs K2reg, imm64              ; K2
add    K2reg, VIP                ; K2 += VIP        <-- decrypt step 2 (vector slot)
mov   [r12+0x198], K2reg         ; store into VM vector slot
add    K1reg, [r12+0xc0]         ; K1 += dispatcher ctx base
movabs K3reg, imm64              ; K3
add    K3reg, K1reg              ; K3 += K1 (which already carries VIP + ctx)
jmp    K3reg                     ; jump = K3 + K1_enc + VIP + ctx[0xc0]
```

The decrypt is **additive**, not XOR-based. Every K constant is folded into either the
VIP register or a chain-register that aggregates `VIP + ctx[0xc0]`. The task's XOR-based
bucket labels apply by semantic role (which operand is the decrypt key):

- `xor_vip_pattern` counts handlers where some K is single-op combined with VIP.
- `xor_context_pattern` counts handlers where some K is single-op combined with `[r12+off]`.
- `multi_stage_pattern` counts handlers where some K reg has more than one arithmetic op.

**Dynamic-trace decrypt implementation should therefore emulate**:

1. Read current VIP from `[r12]`.
2. For each `movabs r64, imm64` captured in the handler, add the appropriate operand:
   - K1 += VIP; emit `[r12] <- K1`.
   - K2 += VIP; emit `[r12+0x198] <- K2` (optionally cascaded to `+0x1a0`, `+0x1a8`, ... when the handler writes multiple vector slots).
   - K1 += `[r12+0xc0]`.
   - K3 += K1.
3. The jump target is the final K3 value — this is the next handler VA.

Because every K constant is per-handler unique (Stage 18: 9,547 distinct K1 of 9,566 handlers), the decrypt MUST be done by replaying the handler body against a live VM state — a dictionary lookup is not possible.
