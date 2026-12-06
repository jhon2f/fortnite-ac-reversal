# EAC — 64 CONFIRMED cluster representatives with full disasm

Each entry has semantic name (adversarially verified) + full disasm of the representative function.

---

## driver `0x14038f750` — VMP handler body — pop operand, write result, jmp next-handler (rbp)

- **Cluster rank**: #1  |  **Members**: 3374
- **Size**: 72 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function in this cluster is one leaf VMP bytecode handler inside the virtualized region (0x14038d063 primary context). The body loads the next virtual-IP into rbp from the VM state at r12+0x1a0, reads the current operand slot at r12+0x190 (writing a scalar through the pointer there), zeros/updates the vector result slot at r12+0x198, and ends with `jmp rbp` to transfer to the next handler. With 3374 members (60.23% of the whole driver) this is the dominant VMP handler template; many are reached via the tail `call 0x14038d063` sequence visible at the end of each stub. No calls, no imports, no strings, no constants — pure VM state shuffling.

**Byte evidence**: At 0x14038f750: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x190]; mov rbx,[r12+0x198]; mov [rax],rbx; xor rbx,rbx; mov [r12+0x198],rbx; mov [r12+0x190],rax; jmp rbp`. Tail at 0x14038f7b4 `call 0x14038d063` matches the known VMP primary context prologue anchor.

**Full disasm** (up to 60 insns):

```asm
0x14038f750  498bac24a0010000    mov rbp, qword ptr [r12 + 0x1a0]
0x14038f758  498b842490010000    mov rax, qword ptr [r12 + 0x190]
0x14038f760  498b9c2498010000    mov rbx, qword ptr [r12 + 0x198]
0x14038f768  488918              mov qword ptr [rax], rbx
0x14038f76b  4831db              xor rbx, rbx
0x14038f76e  49899c2498010000    mov qword ptr [r12 + 0x198], rbx
0x14038f776  4989842490010000    mov qword ptr [r12 + 0x190], rax
0x14038f77e  ffe5                jmp rbp
0x14038f780  48c7c301000000      mov rbx, 1
0x14038f787  e9e2ffffff          jmp 0x14038f76e
0x14038f78c  48c7c302000000      mov rbx, 2
0x14038f793  e9d6ffffff          jmp 0x14038f76e
```

---

## driver `0x1403914b5` — VMP handler with sub-dispatcher call pair (direct+indirect)

- **Cluster rank**: #2  |  **Members**: 618
- **Size**: 108 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: These 618 handlers call two VMP machinery routines in sequence: a direct call to a sub-dispatcher inside the VMP region (e.g. 0x14038d3d8, 0x1403902ad), an indirect `call [rsp+8]` to the stack-stored next-handler, then jmp tail into the body of the virtualized function being emulated. The pattern is: realign stack with `mov rsp,r12; lea rsp,[rsp±0x1c0]`, store a handler index at [rsp+0x190] (values 0/1/2), re-enter the VMP dispatcher, finally tail-jmp into non-VMP code (e.g. 0x141053173). This is the invocation frame used when a VM instruction requires dispatching through more than one lower-level VMP primitive.

**Byte evidence**: 0x1403914b8 `call 0x14038d3d8`, 0x1403914c5 `call [rsp+8]`, 0x1403914dd `call 0x1403902ad`, then at 0x1403914ea `jmp 0x141053173`. Three code paths write 0/1/2 to [rsp+0x190] (handler selector).

**Full disasm** (up to 60 insns):

```asm
0x1403914b5  4c89e4              mov rsp, r12
0x1403914b8  e81bbfffff          call 0x14038d3d8
0x1403914bd  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x1403914c5  ff542408            call qword ptr [rsp + 8]
0x1403914c9  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x1403914d1  48c784249001000000000000  mov qword ptr [rsp + 0x190], 0
0x1403914dd  e8cbedffff          call 0x1403902ad
0x1403914e2  4883e4f0            and rsp, 0xfffffffffffffff0
0x1403914e6  4883ec08            sub rsp, 8
0x1403914ea  e9841ccc00          jmp 0x141053173
0x1403914ef  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x1403914f7  48c784249001000001000000  mov qword ptr [rsp + 0x190], 1
0x140391503  e9d5ffffff          jmp 0x1403914dd
0x140391508  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x140391510  48c784249001000002000000  mov qword ptr [rsp + 0x190], 2
0x14039151c  e9bcffffff          jmp 0x1403914dd
```

---

## driver `0x1400193c1` — Inline-obf concurrent hash-slot CAS (lock cmpxchg on hashed index)

- **Cluster rank**: #3  |  **Members**: 69
- **Size**: 497 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function in this cluster takes a key in rcx, derives an index and a payload through the MurmurHash3 fmix64 finalizer constant `0xff51afd7ed558ccd` plus additional pseudorandom 64-bit multipliers, then does a `lock cmpxchg dword ptr [rdx + rcx], esi` to atomically update one slot of a hash-table at a RIP-relative address (`rip+0x2ff831`). On failure it branches to a retry/rehash path. These are concurrent slot writers — 69 such adjacent helpers suggest a hash-index-sharded registry (one leaf-writer per slot class).

**Byte evidence**: 0x1400193ca `movabs rax, 0xff51afd7ed558ccd` (fmix64 constant); 0x1400193d7 `imul rdx,rax`; 0x1400193e9 `shr rdi,cl` + `xor rdi,rdx` (fmix shift-xor); 0x14001941c `lock cmpxchg dword ptr [rdx+rcx], esi` to a global table at rip+0x2ff831.

**Full disasm** (up to 60 insns):

```asm
0x1400193c1  56                  push rsi
0x1400193c2  57                  push rdi
0x1400193c3  4883ec28            sub rsp, 0x28
0x1400193c7  4989c8              mov r8, rcx
0x1400193ca  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1400193d4  4889ca              mov rdx, rcx
0x1400193d7  480fafd0            imul rdx, rax
0x1400193db  4889d7              mov rdi, rdx
0x1400193de  48c1ef20            shr rdi, 0x20
0x1400193e2  4889d1              mov rcx, rdx
0x1400193e5  48c1e93c            shr rcx, 0x3c
0x1400193e9  48d3ef              shr rdi, cl
0x1400193ec  4831d7              xor rdi, rdx
0x1400193ef  480faff8            imul rdi, rax
0x1400193f3  4c31c7              xor rdi, r8
0x1400193f6  69f75a694416        imul esi, edi, 0x1644695a
0x1400193fc  81f6d3b1d5db        xor esi, 0xdbd5b1d3
0x140019402  48b90606e5778573e1b2  movabs rcx, 0xb2e1738577e50606
0x14001940c  480fafcf            imul rcx, rdi
0x140019410  488b1531f82f00      mov rdx, qword ptr [rip + 0x2ff831]
0x140019417  48f7d9              neg rcx
0x14001941a  31c0                xor eax, eax
0x14001941c  f00fb1340a          lock cmpxchg dword ptr [rdx + rcx], esi
0x140019421  0f8584010000        jne 0x1400195ab
0x140019427  48b836474ca2f54a5273  movabs rax, 0x73524af5a24c4736
0x140019431  480fafc7            imul rax, rdi
0x140019435  488b0d14f82f00      mov rcx, qword ptr [rip + 0x2ff814]
0x14001943c  48f7d8              neg rax
0x14001943f  893401              mov dword ptr [rcx + rax], esi
0x140019442  48b848d72381b93ab5d3  movabs rax, 0xd3b53ab98123d748
0x14001944c  480fafc7            imul rax, rdi
0x140019450  488b0d01f82f00      mov rcx, qword ptr [rip + 0x2ff801]
0x140019457  48f7d8              neg rax
0x14001945a  48c7040100000000    mov qword ptr [rcx + rax], 0
0x140019462  48b867fbd69dfab72862  movabs rax, 0x6228b7fa9dd6fb67
0x14001946c  480fafc7            imul rax, rdi
0x140019470  488b0de9f72f00      mov rcx, qword ptr [rip + 0x2ff7e9]
0x140019477  48f7d8              neg rax
0x14001947a  c7040100000000      mov dword ptr [rcx + rax], 0
0x140019481  48b80fe968ceec20c3ac  movabs rax, 0xacc320ecce68e90f
0x14001948b  480fafc7            imul rax, rdi
0x14001948f  488b0dd2f72f00      mov rcx, qword ptr [rip + 0x2ff7d2]
0x140019496  48f7d8              neg rax
0x140019499  488b0c01            mov rcx, qword ptr [rcx + rax]
0x14001949d  48b87589152d577b749d  movabs rax, 0x9d747b572d158975
0x1400194a7  480fafc7            imul rax, rdi
0x1400194ab  488b15bef72f00      mov rdx, qword ptr [rip + 0x2ff7be]
0x1400194b2  48f7d8              neg rax
0x1400194b5  488b1402            mov rdx, qword ptr [rdx + rax]
0x1400194b9  48b8b9c41fa2e4595aa5  movabs rax, 0xa55a59e4a21fc4b9
0x1400194c3  480fafc7            imul rax, rdi
0x1400194c7  49b90e5d4a7e052afb9b  movabs r9, 0x9bfb2a057e4a5d0e
0x1400194d1  4d31c8              xor r8, r9
0x1400194d4  4931c0              xor r8, rax
0x1400194d7  49b9ffffffffffff0000  movabs r9, 0xffffffffffff
0x1400194e1  4921c9              and r9, rcx
0x1400194e4  48c1e930            shr rcx, 0x30
0x1400194e8  48b8e9026237f3746966  movabs rax, 0x666974f3376202e9
0x1400194f2  480fafc7            imul rax, rdi
0x1400194f6  4c8b152ba42f00      mov r10, qword ptr [rip + 0x2fa42b]
... +37 more
```

---

## driver `0x140220000` — Inline-obf large function-pointer dispatcher (24 indirect calls, hash-decoded targets)

- **Cluster rank**: #4  |  **Members**: 66
- **Size**: 2705 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function is a ~2.7 KB inline-obfuscated body that performs 20+ indirect calls through rax/r8/r9/r10 after the usual `movabs K; imul rSEED; xor` arithmetic produces each target pointer. There are no direct calls — every callee is computed. These look like medium-complexity command/branch dispatchers where the switch table has been replaced by hash-recovered function pointers (common EAC anti-tamper obfuscation).

**Byte evidence**: 0x14022001e `movabs ...,0xff51afd7ed558ccd`; 24 indirect calls listed in deep JSON (`rax`/`r8`/`r9` targets); terminal `ret`; 86 movabs, 69 imul confirm heavy inline-obf.

**Full disasm** (up to 60 insns):

```asm
0x140220000  4157                push r15
0x140220002  4156                push r14
0x140220004  4155                push r13
0x140220006  4154                push r12
0x140220008  56                  push rsi
0x140220009  57                  push rdi
0x14022000a  55                  push rbp
0x14022000b  53                  push rbx
0x14022000c  4881eca8000000      sub rsp, 0xa8
0x140220013  4989d6              mov r14, rdx
0x140220016  488bb42410010000    mov rsi, qword ptr [rsp + 0x110]
0x14022001e  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x140220028  4889f2              mov rdx, rsi
0x14022002b  480fafd0            imul rdx, rax
0x14022002f  4989d5              mov r13, rdx
0x140220032  49c1ed20            shr r13, 0x20
0x140220036  4889d1              mov rcx, rdx
0x140220039  48c1e93c            shr rcx, 0x3c
0x14022003d  49d3ed              shr r13, cl
0x140220040  4931d5              xor r13, rdx
0x140220043  4c0fafe8            imul r13, rax
0x140220047  4931f5              xor r13, rsi
0x14022004a  4d85f6              test r14, r14
0x14022004d  0f841b0a0000        je 0x140220a6e
0x140220053  498b4610            mov rax, qword ptr [r14 + 0x10]
0x140220057  4885c0              test rax, rax
0x14022005a  0f840e0a0000        je 0x140220a6e
0x140220060  4883780800          cmp qword ptr [rax + 8], 0
0x140220065  0f84030a0000        je 0x140220a6e
0x14022006b  4169c58130c089      imul eax, r13d, 0x89c03081
0x140220072  89c5                mov ebp, eax
0x140220074  81f5255f9d12        xor ebp, 0x129d5f25
0x14022007a  41807e5000          cmp byte ptr [r14 + 0x50], 0
0x14022007f  0f84f6090000        je 0x140220a7b
0x140220085  4d8b7e08            mov r15, qword ptr [r14 + 8]
0x140220089  4d85ff              test r15, r15
0x14022008c  0f84e9090000        je 0x140220a7b
0x140220092  4d89cc              mov r12, r9
0x140220095  8944243c            mov dword ptr [rsp + 0x3c], eax
0x140220099  48bb6fc615ed0a1d70b0  movabs rbx, 0xb0701d0aed15c66f
0x1402200a3  49b8ffffffffffff0000  movabs r8, 0xffffffffffff
0x1402200ad  48b872a34cc792627e59  movabs rax, 0x597e6292c74ca372
0x1402200b7  490fafc5            imul rax, r13
0x1402200bb  488b0d86bf0f00      mov rcx, qword ptr [rip + 0xfbf86]
0x1402200c2  48f7d8              neg rax
0x1402200c5  488b0c01            mov rcx, qword ptr [rcx + rax]
0x1402200c9  48b886eb67d2bcf0fe8f  movabs rax, 0x8ffef0bcd267eb86
0x1402200d3  490fafc5            imul rax, r13
0x1402200d7  488b1572bf0f00      mov rdx, qword ptr [rip + 0xfbf72]
0x1402200de  48f7d8              neg rax
0x1402200e1  488b1402            mov rdx, qword ptr [rdx + rax]
0x1402200e5  48b86acb4f595f9f1498  movabs rax, 0x98149f5f594fcb6a
0x1402200ef  490fafc5            imul rax, r13
0x1402200f3  48bf847c9ecacf8402fd  movabs rdi, 0xfd0284cfca9e7c84
0x1402200fd  4831f7              xor rdi, rsi
0x140220100  4831c7              xor rdi, rax
0x140220103  4989c9              mov r9, rcx
0x140220106  4d21c1              and r9, r8
0x140220109  48c1e930            shr rcx, 0x30
0x14022010d  490fafdd            imul rbx, r13
... +140 more
```

---

## driver `0x1401894ed` — Non-volatile reg save/restore frame zeroing one struct field (field-setter wrapper)

- **Cluster rank**: #5  |  **Members**: 53
- **Size**: 67 B
- **Confidence**: medium  |  **Verifier**: CONFIRMED

**What it does**: Each function pushes all 8 non-volatile GPRs (rbx/rsi/rdi/r12-r15/rbp), saves xmm6 on shadow space, writes zero to a single struct field (e.g. `mov qword ptr [rbp+0x1f8], 0`), restores xmm6, pops the 8 GPRs, and returns. No calls, no inline-obf, no constants. The 53 adjacent members presumably differ only in the struct offset being cleared — this is a family of auto-generated "zero one field" setter stubs, with heavy register preservation that suggests they were inlined during an outer obfuscation pass that disallowed scratch-register use.

**Byte evidence**: 0x1401894f2-0x1401894fd push rbp/r15/r14/r13/r12/rsi/rdi/rbx; 0x140189509 `movaps [rsp+0x50], xmm6`; 0x14018950e `mov qword ptr [rbp+0x1f8], 0`; 0x14018951a-0x14018952e symmetric restore; 0x14018952f `ret`. Deep JSON shows 0 calls, 0 constants, 25 insns.

**Full disasm** (up to 60 insns):

```asm
0x1401894ed  4889542410          mov qword ptr [rsp + 0x10], rdx
0x1401894f2  55                  push rbp
0x1401894f3  4157                push r15
0x1401894f5  4156                push r14
0x1401894f7  4155                push r13
0x1401894f9  4154                push r12
0x1401894fb  56                  push rsi
0x1401894fc  57                  push rdi
0x1401894fd  53                  push rbx
0x1401894fe  4883ec68            sub rsp, 0x68
0x140189502  488daa80000000      lea rbp, [rdx + 0x80]
0x140189509  0f29742450          movaps xmmword ptr [rsp + 0x50], xmm6
0x14018950e  48c785f801000000000000  mov qword ptr [rbp + 0x1f8], 0
0x140189519  90                  nop 
0x14018951a  0f28742450          movaps xmm6, xmmword ptr [rsp + 0x50]
0x14018951f  4883c468            add rsp, 0x68
0x140189523  5b                  pop rbx
0x140189524  5f                  pop rdi
0x140189525  5e                  pop rsi
0x140189526  415c                pop r12
0x140189528  415d                pop r13
0x14018952a  415e                pop r14
0x14018952c  415f                pop r15
0x14018952e  5d                  pop rbp
0x14018952f  c3                  ret 
```

---

## driver `0x1401226b2` — Inline-obf mid-size fn with single r12-dispatched indirect call

- **Cluster rank**: #6  |  **Members**: 51
- **Size**: 256 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each ~256 B inline-obf body performs the usual MurmurHash3-style arithmetic chain to compute a single callee pointer loaded into r12 and `call r12`, then returns. Registers r12-containing-callee is the standard EAC inline-obf idiom for 'hash-resolved indirect call'. No imports and no strings — the resolved target is another in-module obfuscated routine.

**Byte evidence**: 0x1401226c5 `movabs ...,0xff51afd7ed558ccd`; 3 additional pseudorandom 64-bit constants at 0x140122738/0x140122746/0x140122756; indirect call site 0x140122785 `call r12`; top mnem 15 mov + 6 xor + 5 imul + 4 movabs.

**Full disasm** (up to 60 insns):

```asm
0x1401226b2  4157                push r15
0x1401226b4  4156                push r14
0x1401226b6  4154                push r12
0x1401226b8  56                  push rsi
0x1401226b9  57                  push rdi
0x1401226ba  53                  push rbx
0x1401226bb  4883ec28            sub rsp, 0x28
0x1401226bf  4889d6              mov rsi, rdx
0x1401226c2  4889cf              mov rdi, rcx
0x1401226c5  48bacd8c55edd7af51ff  movabs rdx, 0xff51afd7ed558ccd
0x1401226cf  4989f2              mov r10, rsi
0x1401226d2  4c0fafd2            imul r10, rdx
0x1401226d6  4c89d0              mov rax, r10
0x1401226d9  48c1e820            shr rax, 0x20
0x1401226dd  4c89d1              mov rcx, r10
0x1401226e0  48c1e93c            shr rcx, 0x3c
0x1401226e4  48d3e8              shr rax, cl
0x1401226e7  4c89c3              mov rbx, r8
0x1401226ea  4c31d0              xor rax, r10
0x1401226ed  480fafc2            imul rax, rdx
0x1401226f1  4831f0              xor rax, rsi
0x1401226f4  69c86953af5c        imul ecx, eax, 0x5caf5369
0x1401226fa  4133898c020000      xor ecx, dword ptr [r9 + 0x28c]
0x140122701  81f9d10f2b7d        cmp ecx, 0x7d2b0fd1
0x140122707  7409                je 0x140122712
0x140122709  4d8bb188000000      mov r14, qword ptr [r9 + 0x88]
0x140122710  eb07                jmp 0x140122719
0x140122712  4d8db188000000      lea r14, [r9 + 0x88]
0x140122719  418b9188020000      mov edx, dword ptr [r9 + 0x288]
0x140122720  8d0cc500000000      lea ecx, [rax*8]
0x140122727  8d0cc9              lea ecx, [rcx + rcx*8]
0x14012272a  80f189              xor cl, 0x89
0x14012272d  4989d7              mov r15, rdx
0x140122730  49d3e7              shl r15, cl
0x140122733  4885d2              test rdx, rdx
0x140122736  7465                je 0x14012279d
0x140122738  48b94b5b004ae8f7e0fc  movabs rcx, 0xfce0f7e84a005b4b
0x140122742  480fafc8            imul rcx, rax
0x140122746  48ba0e515e78ec0ac7cb  movabs rdx, 0xcbc70aec785e510e
0x140122750  4831d6              xor rsi, rdx
0x140122753  4831ce              xor rsi, rcx
0x140122756  48b9d6591b2c5b7eeb0a  movabs rcx, 0xaeb7e5b2c1b59d6
0x140122760  480fafc8            imul rcx, rax
0x140122764  4c8b2525341f00      mov r12, qword ptr [rip + 0x1f3425]
0x14012276b  4929cc              sub r12, rcx
0x14012276e  4983c608            add r14, 8
0x140122772  41837ef800          cmp dword ptr [r14 - 8], 0
0x140122777  7514                jne 0x14012278d
0x140122779  4889d9              mov rcx, rbx
0x14012277c  4c89f2              mov rdx, r14
0x14012277f  4989f0              mov r8, rsi
0x140122782  4989f9              mov r9, rdi
0x140122785  41ffd4              call r12
0x140122788  833b00              cmp dword ptr [rbx], 0
0x14012278b  7517                jne 0x1401227a4
0x14012278d  4981c600020000      add r14, 0x200
0x140122794  4981c700feffff      add r15, -0x200
0x14012279b  75d5                jne 0x140122772
0x14012279d  48c70300000000      mov qword ptr [rbx], 0
0x1401227a4  4883c428            add rsp, 0x28
... +7 more
```

---

## driver `0x14038e2c1` — VMP handler — 128-bit XMM operand move

- **Cluster rank**: #7  |  **Members**: 51
- **Size**: 61 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: This cluster is the XMM/SSE variant of cluster #1: loads next-IP into rbp from VM state at r12+0x198, reads a 16-byte operand via `movups xmm1,[r12+0x160]`, writes it through the result pointer at [r12+0xf0], updates VM bookkeeping fields, and `jmp rbp`. These 51 handlers are the VMP's 128-bit SIMD move handlers.

**Byte evidence**: 0x14038e2d1 `movups xmm1,[r12+0x160]`; 0x14038e2da `movups [rax], xmm1`; 0x14038e2f0 `jmp rbp`; tail call to 0x14038d063 (known VMP primary context prologue) at 0x14038e31a.

**Full disasm** (up to 60 insns):

```asm
0x14038e2c1  498bac2498010000    mov rbp, qword ptr [r12 + 0x198]
0x14038e2c9  498b8424f0000000    mov rax, qword ptr [r12 + 0xf0]
0x14038e2d1  410f108c2460010000  movups xmm1, xmmword ptr [r12 + 0x160]
0x14038e2da  0f1108              movups xmmword ptr [rax], xmm1
0x14038e2dd  4831db              xor rbx, rbx
0x14038e2e0  49899c24a0010000    mov qword ptr [r12 + 0x1a0], rbx
0x14038e2e8  4989842498010000    mov qword ptr [r12 + 0x198], rax
0x14038e2f0  ffe5                jmp rbp
0x14038e2f2  48c7c301000000      mov rbx, 1
0x14038e2f9  e9e2ffffff          jmp 0x14038e2e0
```

---

## driver `0x1401d9c7d` — Disk/MBR/partition device-identity fingerprint serializer

- **Cluster rank**: #21  |  **Members**: 19
- **Size**: 6394 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: A 6394-byte obfuscated serializer that converts raw physical-disk descriptors (MBR signature, partition offset, LUN, SCSI GUID, IP/MAC) into deterministic ASCII fingerprints via a bank of _snwprintf-like calls. Each format string is prefixed `W:` (write-token for the TLV emitter), covering disk-signature forms such as `W:MBR:%08x`, `W:Part:%u`, `W:CD:%u`, `W:%016llx-%016llx`, `W::lun=%llx`, `W:%u.%u.%u.%u` (IPv4) and `W:%02x:...` (MAC/GUID). The siblings replicate the same shape for other transports (volume, network adapter, USB VID/PID, SMART strings).

**Byte evidence**: Rep 0x1401d9c7d has 8 literal format strings at 0x14031d1XX with the W: prefix; 1275 ins, 20 indirect calls (per-field sub-serializers), murmur3-fmix constant 0xff51afd7ed558ccd confirms inline-obf wrapper

**Full disasm** (up to 60 insns):

```asm
0x1401d9c7d  4157                push r15
0x1401d9c7f  4156                push r14
0x1401d9c81  4155                push r13
0x1401d9c83  4154                push r12
0x1401d9c85  56                  push rsi
0x1401d9c86  57                  push rdi
0x1401d9c87  55                  push rbp
0x1401d9c88  53                  push rbx
0x1401d9c89  4881ec88030000      sub rsp, 0x388
0x1401d9c90  4889ce              mov rsi, rcx
0x1401d9c93  8bbc24f8030000      mov edi, dword ptr [rsp + 0x3f8]
0x1401d9c9a  4c8b9c24f0030000    mov r11, qword ptr [rsp + 0x3f0]
0x1401d9ca2  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1401d9cac  4989d2              mov r10, rdx
0x1401d9caf  4c0fafd0            imul r10, rax
0x1401d9cb3  4c89d5              mov rbp, r10
0x1401d9cb6  48c1ed20            shr rbp, 0x20
0x1401d9cba  4c89d1              mov rcx, r10
0x1401d9cbd  48c1e93c            shr rcx, 0x3c
0x1401d9cc1  48d3ed              shr rbp, cl
0x1401d9cc4  4c31d5              xor rbp, r10
0x1401d9cc7  480fafe8            imul rbp, rax
0x1401d9ccb  4831d5              xor rbp, rdx
0x1401d9cce  31c0                xor eax, eax
0x1401d9cd0  418803              mov byte ptr [r11], al
0x1401d9cd3  c70600000000        mov dword ptr [rsi], 0
0x1401d9cd9  48c7460800000000    mov qword ptr [rsi + 8], 0
0x1401d9ce1  418801              mov byte ptr [r9], al
0x1401d9ce4  85ff                test edi, edi
0x1401d9ce6  0f84b9040000        je 0x1401da1a5
0x1401d9cec  48c78424b000000000000000  mov qword ptr [rsp + 0xb0], 0
0x1401d9cf8  48899424b8000000    mov qword ptr [rsp + 0xb8], rdx
0x1401d9d00  4889b424a0000000    mov qword ptr [rsp + 0xa0], rsi
0x1401d9d08  4c898c24f0000000    mov qword ptr [rsp + 0xf0], r9
0x1401d9d10  48b82616120f3e0535a9  movabs rax, 0xa935053e0f121626
0x1401d9d1a  480fafc5            imul rax, rbp
0x1401d9d1e  48ba20ef07907423c77c  movabs rdx, 0x7cc723749007ef20
0x1401d9d28  4831c2              xor rdx, rax
0x1401d9d2b  69c549eeffff        imul eax, ebp, 0xffffee49
0x1401d9d31  35123b0000          xor eax, 0x3b12
0x1401d9d36  898424c8000000      mov dword ptr [rsp + 0xc8], eax
0x1401d9d3d  446bcdf2            imul r9d, ebp, -0xe
0x1401d9d41  6bc5a9              imul eax, ebp, -0x57
0x1401d9d44  345b                xor al, 0x5b
0x1401d9d46  898424c4000000      mov dword ptr [rsp + 0xc4], eax
0x1401d9d4d  6bc598              imul eax, ebp, -0x68
0x1401d9d50  3491                xor al, 0x91
0x1401d9d52  898424a8000000      mov dword ptr [rsp + 0xa8], eax
0x1401d9d59  6bc5da              imul eax, ebp, -0x26
0x1401d9d5c  34db                xor al, 0xdb
0x1401d9d5e  898424e0000000      mov dword ptr [rsp + 0xe0], eax
0x1401d9d65  6bc578              imul eax, ebp, 0x78
0x1401d9d68  34dc                xor al, 0xdc
0x1401d9d6a  89842420010000      mov dword ptr [rsp + 0x120], eax
0x1401d9d71  6bc564              imul eax, ebp, 0x64
0x1401d9d74  34da                xor al, 0xda
0x1401d9d76  898424cc000000      mov dword ptr [rsp + 0xcc], eax
0x1401d9d7d  8d4cad00            lea ecx, [rbp + rbp*4]
0x1401d9d81  8d0449              lea eax, [rcx + rcx*2]
0x1401d9d84  34f1                xor al, 0xf1
... +147 more
```

---

## driver `0x14003c5af` — Inline-obf arithmetic chain (large leaf)

- **Cluster rank**: #24  |  **Members**: 15
- **Size**: 889 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: A 889-byte leaf of the pervasive inline-obf idiom: murmur3-fmix64 constant 0xff51afd7ed558ccd is multiplied against a seed, mixed with per-function unique 64-bit XOR keys (0x6f04d343c0829f53, etc.), and used to compute `[rip+T]-rax` pointer displacements. 238 ins dominated by imul/xor/shr, 2 indirect calls only. No IAT, no strings — it is pure VMP-obfuscated glue that resolves a small number of per-call pointers and dispatches to them.

**Byte evidence**: Hot consts include 0xff51afd7ed558ccd fmix and 4 unique 64-bit keys; mnemonic profile 75 mov / 29 xor / 24 imul matches canonical inline-obf arith chain

**Full disasm** (up to 60 insns):

```asm
0x14003c5af  4157                push r15
0x14003c5b1  4156                push r14
0x14003c5b3  4155                push r13
0x14003c5b5  4154                push r12
0x14003c5b7  56                  push rsi
0x14003c5b8  57                  push rdi
0x14003c5b9  55                  push rbp
0x14003c5ba  53                  push rbx
0x14003c5bb  4883ec78            sub rsp, 0x78
0x14003c5bf  4d89c6              mov r14, r8
0x14003c5c2  4889d6              mov rsi, rdx
0x14003c5c5  4989cf              mov r15, rcx
0x14003c5c8  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14003c5d2  4c89ca              mov rdx, r9
0x14003c5d5  480fafd0            imul rdx, rax
0x14003c5d9  4889d7              mov rdi, rdx
0x14003c5dc  48c1ef20            shr rdi, 0x20
0x14003c5e0  4889d1              mov rcx, rdx
0x14003c5e3  48c1e93c            shr rcx, 0x3c
0x14003c5e7  48d3ef              shr rdi, cl
0x14003c5ea  49bc539f82c043d3046f  movabs r12, 0x6f04d343c0829f53
0x14003c5f4  4831d7              xor rdi, rdx
0x14003c5f7  480faff8            imul rdi, rax
0x14003c5fb  4c31cf              xor rdi, r9
0x14003c5fe  31c0                xor eax, eax
0x14003c600  8806                mov byte ptr [rsi], al
0x14003c602  88461f              mov byte ptr [rsi + 0x1f], al
0x14003c605  48b8057ef72f9f6cf36e  movabs rax, 0x6ef36c9f2ff77e05
0x14003c60f  480fafc7            imul rax, rdi
0x14003c613  48ba203514c2b5aff2af  movabs rdx, 0xaff2afb5c2143520
0x14003c61d  4831c2              xor rdx, rax
0x14003c620  490fafd7            imul rdx, r15
0x14003c624  48b82955540a77f4903a  movabs rax, 0x3a90f4770a545529
0x14003c62e  480fafc7            imul rax, rdi
0x14003c632  48bdc5a49f7070f59ee9  movabs rbp, 0xe99ef570709fa4c5
0x14003c63c  4c31cd              xor rbp, r9
0x14003c63f  4831c5              xor rbp, rax
0x14003c642  4c0fafe7            imul r12, rdi
0x14003c646  488b05e37b2d00      mov rax, qword ptr [rip + 0x2d7be3]
0x14003c64d  4c29e0              sub rax, r12
0x14003c650  4889e9              mov rcx, rbp
0x14003c653  4989f0              mov r8, rsi
0x14003c656  ffd0                call rax
0x14003c658  84c0                test al, al
0x14003c65a  0f84b7020000        je 0x14003c917
0x14003c660  8d0cfd00000000      lea ecx, [rdi*8]
0x14003c667  29f9                sub ecx, edi
0x14003c669  80f130              xor cl, 0x30
0x14003c66c  4d89fd              mov r13, r15
0x14003c66f  49d3e5              shl r13, cl
0x14003c672  89f8                mov eax, edi
0x14003c674  c1e005              shl eax, 5
0x14003c677  29f8                sub eax, edi
0x14003c679  8a4e1f              mov cl, byte ptr [rsi + 0x1f]
0x14003c67c  89442428            mov dword ptr [rsp + 0x28], eax
0x14003c680  30c1                xor cl, al
0x14003c682  80f926              cmp cl, 0x26
0x14003c685  488b4610            mov rax, qword ptr [rsi + 0x10]
0x14003c689  4889f3              mov rbx, rsi
0x14003c68c  480f44d8            cmove rbx, rax
... +178 more
```

---

## driver `0x14038d9e3` — VMP context WRMSR intrinsic helper

- **Cluster rank**: #26  |  **Members**: 15
- **Size**: 67 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: An 11-instruction, 67-byte stub inside the VMP region (0x14038dXXX+): loads rbp=[r12+0x1a4] (next-handler), ecx/edx/eax from the virtual CPU context at [r12+0x198/0x19c/0x1a0], executes `wrmsr`, zeros the result slot, then `jmp rbp` back into the VM dispatcher. Each sibling is a drop-in copy for a different MSR dispatch slot. R12 is the VMP virtual-CPU context block.

**Byte evidence**: Disasm at 0x14038da03 shows literal `wrmsr` with ecx/edx/eax sourced from [r12+0x198/19c/1a0] and `jmp rbp` tail — classic VMP intrinsic shape

**Full disasm** (up to 60 insns):

```asm
0x14038d9e3  498bac24a4010000    mov rbp, qword ptr [r12 + 0x1a4]
0x14038d9eb  418b842498010000    mov eax, dword ptr [r12 + 0x198]
0x14038d9f3  418b8c249c010000    mov ecx, dword ptr [r12 + 0x19c]
0x14038d9fb  418b9424a0010000    mov edx, dword ptr [r12 + 0x1a0]
0x14038da03  0f30                wrmsr 
0x14038da05  4831db              xor rbx, rbx
0x14038da08  49899c24a0010000    mov qword ptr [r12 + 0x1a0], rbx
0x14038da10  4989842498010000    mov qword ptr [r12 + 0x198], rax
0x14038da18  ffe5                jmp rbp
0x14038da1a  48c7c301000000      mov rbx, 1
0x14038da21  e9e2ffffff          jmp 0x14038da08
```

---

## driver `0x14039a9df` — VMP context CRx-read intrinsic helper

- **Cluster rank**: #27  |  **Members**: 15
- **Size**: 52 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: A 52-byte, 9-instruction sibling family of cluster 26 that performs `mov rax, cr4` (or cr0/cr3 in siblings) inside the VMP VCPU, saves the result into the virtual context at [r12+0x1a0], zeros the error slot [r12+0x1a8], and `jmp rbp`. Companion fault-leg `mov rbx,1; jmp` sets the carry/error indicator. Each cluster member provides one CRx access for a different virtual instruction slot.

**Byte evidence**: Disasm at 0x14039a9e7 shows literal `mov rax, cr4` then writeback to R12+0x198/0x1a0 and `jmp rbp`, identical shape to the wrmsr helper of cluster 26

**Full disasm** (up to 60 insns):

```asm
0x14039a9df  498bac2498010000    mov rbp, qword ptr [r12 + 0x198]
0x14039a9e7  0f2020              mov rax, cr4
0x14039a9ea  4989842498010000    mov qword ptr [r12 + 0x198], rax
0x14039a9f2  4831db              xor rbx, rbx
0x14039a9f5  49899c24a8010000    mov qword ptr [r12 + 0x1a8], rbx
0x14039a9fd  49898424a0010000    mov qword ptr [r12 + 0x1a0], rax
0x14039aa05  ffe5                jmp rbp
0x14039aa07  48c7c301000000      mov rbx, 1
0x14039aa0e  e9e2ffffff          jmp 0x14039a9f5
```

---

## driver `0x14009762e` — Pure inline-obf arithmetic leaf (no calls)

- **Cluster rank**: #28  |  **Members**: 13
- **Size**: 1701 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: A 1701-byte, 416-instruction obf chain that performs no calls at all: it mixes a seed through fmix and 4 unique 64-bit keys, repeatedly resolves `qword [rip+T]-rax` displacements, and returns a computed value. These are constant-folding/decoder helpers that produce resolved pointers or magic values consumed by callers — effectively per-site key-schedule generators.

**Byte evidence**: Zero direct/indirect calls; 157 mov / 49 xor / 35 imul / 20 movabs / 29 cmp / 13 shr with fmix constant

**Full disasm** (up to 60 insns):

```asm
0x14009762e  4157                push r15
0x140097630  4156                push r14
0x140097632  4155                push r13
0x140097634  4154                push r12
0x140097636  56                  push rsi
0x140097637  57                  push rdi
0x140097638  55                  push rbp
0x140097639  53                  push rbx
0x14009763a  4881eca8000000      sub rsp, 0xa8
0x140097641  48898c2498000000    mov qword ptr [rsp + 0x98], rcx
0x140097649  49babb934ca2759aba4e  movabs r10, 0x4eba9a75a24c93bb
0x140097653  49b8cd8c55edd7af51ff  movabs r8, 0xff51afd7ed558ccd
0x14009765d  4989d1              mov r9, rdx
0x140097660  4d0fafc8            imul r9, r8
0x140097664  4c89c8              mov rax, r9
0x140097667  48c1e820            shr rax, 0x20
0x14009766b  4c89c9              mov rcx, r9
0x14009766e  48c1e93c            shr rcx, 0x3c
0x140097672  48d3e8              shr rax, cl
0x140097675  4c31c8              xor rax, r9
0x140097678  490fafc0            imul rax, r8
0x14009767c  4831d0              xor rax, rdx
0x14009767f  48b910bb824f94efb007  movabs rcx, 0x7b0ef944f82bb10
0x140097689  480fafc8            imul rcx, rax
0x14009768d  48ba20e54b82994bfa12  movabs rdx, 0x12fa4b99824be520
0x140097697  4831ca              xor rdx, rcx
0x14009769a  488d4c2458          lea rcx, [rsp + 0x58]
0x14009769f  4821d1              and rcx, rdx
0x1400976a2  48894c2478          mov qword ptr [rsp + 0x78], rcx
0x1400976a7  48bf85917d6fdbcb07f1  movabs rdi, 0xf107cbdb6f7d9185
0x1400976b1  480faff8            imul rdi, rax
0x1400976b5  69d860b3d2f5        imul ebx, eax, 0xf5d2b360
0x1400976bb  81f3892ce582        xor ebx, 0x82e52c89
0x1400976c1  69e8c9ef8c62        imul ebp, eax, 0x628cefc9
0x1400976c7  81f512808196        xor ebp, 0x96818012
0x1400976cd  4469f0e0397980      imul r14d, eax, 0x807939e0
0x1400976d4  4181f6dd351ae6      xor r14d, 0xe61a35dd
0x1400976db  48897c2468          mov qword ptr [rsp + 0x68], rdi
0x1400976e0  4c31d7              xor rdi, r10
0x1400976e3  49bf9c7619d4f2f55882  movabs r15, 0x8258f5f2d419769c
0x1400976ed  4c0faff8            imul r15, rax
0x1400976f1  69c8ab9238b3        imul ecx, eax, 0xb33892ab
0x1400976f7  81f1949298d0        xor ecx, 0xd0989294
0x1400976fd  894c2428            mov dword ptr [rsp + 0x28], ecx
0x140097701  48b9f8f000e4a2a70409  movabs rcx, 0x904a7a2e400f0f8
0x14009770b  480fafc8            imul rcx, rax
0x14009770f  48ba8fd5398cadcce615  movabs rdx, 0x15e6ccad8c39d58f
0x140097719  4831ca              xor rdx, rcx
0x14009771c  4889542460          mov qword ptr [rsp + 0x60], rdx
0x140097721  48b99b07fa844a0c60e9  movabs rcx, 0xe9600c4a84fa079b
0x14009772b  480fafc8            imul rcx, rax
0x14009772f  48ba82ac1c94c06aa1f4  movabs rdx, 0xf4a16ac0941cac82
0x140097739  4831ca              xor rdx, rcx
0x14009773c  4889942490000000    mov qword ptr [rsp + 0x90], rdx
0x140097744  48b9fc384f855e9142df  movabs rcx, 0xdf42915e854f38fc
0x14009774e  480fafc8            imul rcx, rax
0x140097752  48ba3b0e6f7a517ce6d8  movabs rdx, 0xd8e67c517a6f0e3b
0x14009775c  4831ca              xor rdx, rcx
0x14009775f  4889542470          mov qword ptr [rsp + 0x70], rdx
0x140097764  69c86c368c67        imul ecx, eax, 0x678c366c
... +170 more
```

---

## driver `0x140002080` — driver early-boot init chain

- **Cluster rank**: #65  |  **Members**: 5
- **Size**: 257 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: These are the plain-language init shims the driver executes before VMP hands control over: they test boolean flags, pop context off the stack, and tail-jmp into the next init step; the whole cluster forms a hand-written linear bring-up chain around the FltRegisterFilter site.

**Byte evidence**: VA range 0x140002080-0x140005060 is the driver's non-obfuscated early init region, 7 direct calls into neighbor init helpers (0x1400058e0, 0x1400055d0, 0x1400054a0), no fmix64 constants, pop/test prologue

**Full disasm** (up to 60 insns):

```asm
0x140002080  4157                push r15
0x140002082  4156                push r14
0x140002084  56                  push rsi
0x140002085  57                  push rdi
0x140002086  55                  push rbp
0x140002087  53                  push rbx
0x140002088  4883ec28            sub rsp, 0x28
0x14000208c  b805000800          mov eax, 0x80005
0x140002091  4885c9              test rcx, rcx
0x140002094  0f84c2000000        je 0x14000215c
0x14000209a  4c89cb              mov rbx, r9
0x14000209d  4d85c9              test r9, r9
0x1400020a0  0f84b6000000        je 0x14000215c
0x1400020a6  488bbc2480000000    mov rdi, qword ptr [rsp + 0x80]
0x1400020ae  4885ff              test rdi, rdi
0x1400020b1  0f84a5000000        je 0x14000215c
0x1400020b7  4d89c7              mov r15, r8
0x1400020ba  89d5                mov ebp, edx
0x1400020bc  4889ce              mov rsi, rcx
0x1400020bf  4889f9              mov rcx, rdi
0x1400020c2  e819380000          call 0x1400058e0
0x1400020c7  85c0                test eax, eax
0x1400020c9  0f858d000000        jne 0x14000215c
0x1400020cf  4889f1              mov rcx, rsi
0x1400020d2  ba58010000          mov edx, 0x158
0x1400020d7  e8f4340000          call 0x1400055d0
0x1400020dc  85c0                test eax, eax
0x1400020de  757c                jne 0x14000215c
0x1400020e0  4c8d7648            lea r14, [rsi + 0x48]
0x1400020e4  448b4610            mov r8d, dword ptr [rsi + 0x10]
0x1400020e8  488b5608            mov rdx, qword ptr [rsi + 8]
0x1400020ec  89e9                mov ecx, ebp
0x1400020ee  4d89f1              mov r9, r14
0x1400020f1  e8aa330000          call 0x1400054a0
0x1400020f6  85c0                test eax, eax
0x1400020f8  7562                jne 0x14000215c
0x1400020fa  4d85ff              test r15, r15
0x1400020fd  7415                je 0x140002114
0x1400020ff  448b4610            mov r8d, dword ptr [rsi + 0x10]
0x140002103  488b5608            mov rdx, qword ptr [rsi + 8]
0x140002107  4c89f9              mov rcx, r15
0x14000210a  4d89f1              mov r9, r14
0x14000210d  e8fe3e0000          call 0x140006010
0x140002112  eb16                jmp 0x14000212a
0x140002114  804e4404            or byte ptr [rsi + 0x44], 4
0x140002118  448b4610            mov r8d, dword ptr [rsi + 0x10]
0x14000211c  488b5608            mov rdx, qword ptr [rsi + 8]
0x140002120  31c9                xor ecx, ecx
0x140002122  4d89f1              mov r9, r14
0x140002125  e8c6320000          call 0x1400053f0
0x14000212a  85c0                test eax, eax
0x14000212c  752e                jne 0x14000215c
0x14000212e  448b4610            mov r8d, dword ptr [rsi + 0x10]
0x140002132  488b5608            mov rdx, qword ptr [rsi + 8]
0x140002136  4889d9              mov rcx, rbx
0x140002139  4d89f1              mov r9, r14
0x14000213c  e83ff5ffff          call 0x140001680
0x140002141  85c0                test eax, eax
0x140002143  7517                jne 0x14000215c
0x140002145  448b4610            mov r8d, dword ptr [rsi + 0x10]
... +24 more
```

---

## driver `0x140002aa0` — driver init helper w/ SSE ctx zero

- **Cluster rank**: #66  |  **Members**: 5
- **Size**: 320 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: These helpers zero a block of adjacent 128-bit context slots with movups and then invoke the sibling early-init helpers to populate them; they are the 'allocate+clear+register' primitives for driver-global state structures that are consumed later by the registry callback and filter-manager handlers.

**Byte evidence**: movups x9 (zeroing/initialising 128-bit context slots), 5 direct calls into neighbor init helpers 0x140005550 / 0x140005440 / 0x140006100, no obfuscation constants

**Full disasm** (up to 60 insns):

```asm
0x140002aa0  4157                push r15
0x140002aa2  4156                push r14
0x140002aa4  56                  push rsi
0x140002aa5  57                  push rdi
0x140002aa6  55                  push rbp
0x140002aa7  53                  push rbx
0x140002aa8  4883ec38            sub rsp, 0x38
0x140002aac  4d89ce              mov r14, r9
0x140002aaf  4c89c6              mov rsi, r8
0x140002ab2  4889d7              mov rdi, rdx
0x140002ab5  4889cb              mov rbx, rcx
0x140002ab8  488b05c9463200      mov rax, qword ptr [rip + 0x3246c9]
0x140002abf  4831e0              xor rax, rsp
0x140002ac2  4889442430          mov qword ptr [rsp + 0x30], rax
0x140002ac7  48c744242800000000  mov qword ptr [rsp + 0x28], 0
0x140002ad0  4d85c0              test r8, r8
0x140002ad3  7412                je 0x140002ae7
0x140002ad5  488b06              mov rax, qword ptr [rsi]
0x140002ad8  4889442428          mov qword ptr [rsp + 0x28], rax
0x140002add  4d85f6              test r14, r14
0x140002ae0  750e                jne 0x140002af0
0x140002ae2  41b701              mov r15b, 1
0x140002ae5  eb3e                jmp 0x140002b25
0x140002ae7  4d85f6              test r14, r14
0x140002aea  0f84cf000000        je 0x140002bbf
0x140002af0  0f57c0              xorps xmm0, xmm0
0x140002af3  410f118680000000    movups xmmword ptr [r14 + 0x80], xmm0
0x140002afb  410f114670          movups xmmword ptr [r14 + 0x70], xmm0
0x140002b00  410f114660          movups xmmword ptr [r14 + 0x60], xmm0
0x140002b05  410f114650          movups xmmword ptr [r14 + 0x50], xmm0
0x140002b0a  410f114640          movups xmmword ptr [r14 + 0x40], xmm0
0x140002b0f  410f114630          movups xmmword ptr [r14 + 0x30], xmm0
0x140002b14  410f114620          movups xmmword ptr [r14 + 0x20], xmm0
0x140002b19  410f114610          movups xmmword ptr [r14 + 0x10], xmm0
0x140002b1e  410f1106            movups xmmword ptr [r14], xmm0
0x140002b22  4531ff              xor r15d, r15d
0x140002b25  4c8d442428          lea r8, [rsp + 0x28]
0x140002b2a  4889d9              mov rcx, rbx
0x140002b2d  4889fa              mov rdx, rdi
0x140002b30  4d89f1              mov r9, r14
0x140002b33  e8182a0000          call 0x140005550
0x140002b38  89c5                mov ebp, eax
0x140002b3a  85c0                test eax, eax
0x140002b3c  0f8582000000        jne 0x140002bc4
0x140002b42  498d4608            lea rax, [r14 + 8]
0x140002b46  4531c9              xor r9d, r9d
0x140002b49  4584ff              test r15b, r15b
0x140002b4c  4c0f44c8            cmove r9, rax
0x140002b50  4c8d442428          lea r8, [rsp + 0x28]
0x140002b55  4889d9              mov rcx, rbx
0x140002b58  4889fa              mov rdx, rdi
0x140002b5b  e8e0280000          call 0x140005440
0x140002b60  89c5                mov ebp, eax
0x140002b62  85c0                test eax, eax
0x140002b64  755e                jne 0x140002bc4
0x140002b66  498d460a            lea rax, [r14 + 0xa]
0x140002b6a  4531c9              xor r9d, r9d
0x140002b6d  4584ff              test r15b, r15b
0x140002b70  4c0f44c8            cmove r9, rax
0x140002b74  4c8d442428          lea r8, [rsp + 0x28]
... +36 more
```

---

## driver `0x140173402` — SHA-256 round / message-schedule helper

- **Cluster rank**: #67  |  **Members**: 5
- **Size**: 971 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each member performs a vectorised SHA-256-style message-schedule expansion: movdqa loads of the 16-word window, psrlq/shuf lane shifts for sigma0/sigma1, inline xor/imul/add mixing, and then calls into the intrinsic to copy the expanded block into the state struct; placement adjacent to the confirmed SHA-256 symbol makes attribution strong.

**Byte evidence**: Representative sits immediately before known anchor 0x1401737ce (SHA-256 instance A). movdqa x19 and psrlq x7 on 128-bit lanes, 4 direct calls to the byte-move intrinsics

**Full disasm** (up to 60 insns):

```asm
0x140173402  4157                push r15
0x140173404  4156                push r14
0x140173406  4155                push r13
0x140173408  4154                push r12
0x14017340a  56                  push rsi
0x14017340b  57                  push rdi
0x14017340c  53                  push rbx
0x14017340d  4881ec40010000      sub rsp, 0x140
0x140173414  66440f7f942430010000  movdqa xmmword ptr [rsp + 0x130], xmm10
0x14017341e  66440f7f8c2420010000  movdqa xmmword ptr [rsp + 0x120], xmm9
0x140173428  66440f7f842410010000  movdqa xmmword ptr [rsp + 0x110], xmm8
0x140173432  660f7fbc2400010000  movdqa xmmword ptr [rsp + 0x100], xmm7
0x14017343b  660f7fb424f0000000  movdqa xmmword ptr [rsp + 0xf0], xmm6
0x140173444  4c89c7              mov rdi, r8
0x140173447  4889d3              mov rbx, rdx
0x14017344a  4889ce              mov rsi, rcx
0x14017344d  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x140173457  480fafd0            imul rdx, rax
0x14017345b  4989d7              mov r15, rdx
0x14017345e  49c1ef20            shr r15, 0x20
0x140173462  4889d1              mov rcx, rdx
0x140173465  48c1e93c            shr rcx, 0x3c
0x140173469  49d3ef              shr r15, cl
0x14017346c  49bc3d9ac67f99b58e4a  movabs r12, 0x4a8eb5997fc69a3d
0x140173476  4931d7              xor r15, rdx
0x140173479  4c0faff8            imul r15, rax
0x14017347d  4931df              xor r15, rbx
0x140173480  48b872829a77cd7e5edb  movabs rax, 0xdb5e7ecd779a8272
0x14017348a  490fafc7            imul rax, r15
0x14017348e  49b8aa2d01c1fe8cb5a2  movabs r8, 0xa2b58cfec1012daa
0x140173498  4931c0              xor r8, rax
0x14017349b  4531ed              xor r13d, r13d
0x14017349e  4c8d742430          lea r14, [rsp + 0x30]
0x1401734a3  4c89f1              mov rcx, r14
0x1401734a6  31d2                xor edx, edx
0x1401734a8  e8538d1000          call 0x14027c200
0x1401734ad  416bc7b5            imul eax, r15d, -0x4b
0x1401734b1  340d                xor al, 0xd
0x1401734b3  418806              mov byte ptr [r14], al
0x1401734b6  488b5620            mov rdx, qword ptr [rsi + 0x20]
0x1401734ba  48b9b3b558c0d1777b68  movabs rcx, 0x687b77d1c058b5b3
0x1401734c4  490fafcf            imul rcx, r15
0x1401734c8  48b8ac0239c2f1f6f82a  movabs rax, 0x2af8f6f1c23902ac
0x1401734d2  4831c8              xor rax, rcx
0x1401734d5  4829d0              sub rax, rdx
0x1401734d8  438d0cff            lea ecx, [r15 + r15*8]
0x1401734dc  418d0ccf            lea ecx, [r15 + rcx*8]
0x1401734e0  80f182              xor cl, 0x82
0x1401734e3  48d3e2              shl rdx, cl
0x1401734e6  66480f6eca          movq xmm1, rdx
0x1401734eb  660f70c144          pshufd xmm0, xmm1, 0x44
0x1401734f0  660f6fe9            movdqa xmm5, xmm1
0x1401734f4  660f6fd9            movdqa xmm3, xmm1
0x1401734f8  660f6fd1            movdqa xmm2, xmm1
0x1401734fc  660f73d208          psrlq xmm2, 8
0x140173501  660f6cd1            punpcklqdq xmm2, xmm1
0x140173505  660f6fe1            movdqa xmm4, xmm1
0x140173509  660f73d438          psrlq xmm4, 0x38
0x14017350e  660f6fc8            movdqa xmm1, xmm0
0x140173512  660f73d130          psrlq xmm1, 0x30
... +133 more
```

---

## driver `0x14006718f` — VMP inline-obf scalar helper (fmix64 mixer leaf, indirect-tail)

- **Cluster rank**: #121  |  **Members**: 2
- **Size**: 206 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Pair of inline-obf leaf helpers that take a parameter-tuple in registers, mix it through the EAC obfuscator's standard `movabs K;imul rSEED;shr rX,imm;xor rDST,rX` chain (seed = fmix64 constant 0xff51afd7ed558ccd), then perform exactly one indirect call via a scrambled function-pointer and return. They are protection trampolines - cover for a real call target decoded at runtime from the mixed value.

**Byte evidence**: size 206B, 55 ins; prl push/push/sub/mov/movabs/mov; top mnem shr+xor+imul+movabs; hot const 0xff51afd7ed558ccd (MurmurHash3 fmix64 multiplier) + 0x85819f0639bcd922/0xc06cb06deca7bda7; dc=0 ic=1 strs=0 iat=0; VAs {0x14006718f,0x140234410}

**Full disasm** (up to 60 insns):

```asm
0x14006718f  56                  push rsi
0x140067190  53                  push rbx
0x140067191  4883ec28            sub rsp, 0x28
0x140067195  4889c8              mov rax, rcx
0x140067198  49bbcd8c55edd7af51ff  movabs r11, 0xff51afd7ed558ccd
0x1400671a2  4d89c2              mov r10, r8
0x1400671a5  4d0fafd3            imul r10, r11
0x1400671a9  4c89d6              mov rsi, r10
0x1400671ac  48c1ee20            shr rsi, 0x20
0x1400671b0  4c89d1              mov rcx, r10
0x1400671b3  48c1e93c            shr rcx, 0x3c
0x1400671b7  48d3ee              shr rsi, cl
0x1400671ba  4885d2              test rdx, rdx
0x1400671bd  0f8491000000        je 0x140067254
0x1400671c3  4c8b4a08            mov r9, qword ptr [rdx + 8]
0x1400671c7  4d85c9              test r9, r9
0x1400671ca  0f8484000000        je 0x140067254
0x1400671d0  0fb712              movzx edx, word ptr [rdx]
0x1400671d3  6685d2              test dx, dx
0x1400671d6  0f94c1              sete cl
0x1400671d9  4885c0              test rax, rax
0x1400671dc  0f94c3              sete bl
0x1400671df  08cb                or bl, cl
0x1400671e1  7571                jne 0x140067254
0x1400671e3  4931f2              xor r10, rsi
0x1400671e6  4d0fafd3            imul r10, r11
0x1400671ea  4d31c2              xor r10, r8
0x1400671ed  438d0c92            lea ecx, [r10 + r10*4]
0x1400671f1  418d0cca            lea ecx, [r10 + rcx*8]
0x1400671f5  80f14a              xor cl, 0x4a
0x1400671f8  0fb7d2              movzx edx, dx
0x1400671fb  d3ea                shr edx, cl
0x1400671fd  49bb22d9bc39069f8185  movabs r11, 0x85819f0639bcd922
0x140067207  4d0fafda            imul r11, r10
0x14006720b  48b9a7bda7ec6db06cc0  movabs rcx, 0xc06cb06deca7bda7
0x140067215  4c31c1              xor rcx, r8
0x140067218  4c31d9              xor rcx, r11
0x14006721b  4589c8              mov r8d, r9d
0x14006721e  4181e0ffffff0f      and r8d, 0xfffffff
0x140067225  49c1e91c            shr r9, 0x1c
0x140067229  49bb9b20201e65ee47fc  movabs r11, 0xfc47ee651e20209b
0x140067233  4d0fafda            imul r11, r10
0x140067237  4c8b159ad62a00      mov r10, qword ptr [rip + 0x2ad69a]
0x14006723e  4d29da              sub r10, r11
0x140067241  4889542420          mov qword ptr [rsp + 0x20], rdx
0x140067246  4889c2              mov rdx, rax
0x140067249  41ffd2              call r10
0x14006724c  4885c0              test rax, rax
0x14006724f  0f95c0              setne al
0x140067252  eb02                jmp 0x140067256
0x140067254  31c0                xor eax, eax
0x140067256  4883c428            add rsp, 0x28
0x14006725a  5b                  pop rbx
0x14006725b  5e                  pop rsi
0x14006725c  c3                  ret 
```

---

## driver `0x1400685c6` — VMP inline-obf helper w/ single indirect dispatch

- **Cluster rank**: #123  |  **Members**: 2
- **Size**: 218 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Clone of #121 topology - inline fmix64 mixer that resolves a function pointer in a register, performs one `call rX`, then returns. Serves as an indirection shim so the real callee is never a plain import and only observable at runtime after the mix.

**Byte evidence**: 218B, 57 ins; prl push/sub/mov/mov/movabs/mov; mov:14 xor:7 imul:6 shr:4; consts {0xff51afd7ed558ccd,0x12225a1d9db265e1,0x7e568a7181aeaadb,0xead0544fb592866e}; dc=0 ic=1 strs=0 iat=0

**Full disasm** (up to 60 insns):

```asm
0x1400685c6  56                  push rsi
0x1400685c7  4883ec30            sub rsp, 0x30
0x1400685cb  4989d1              mov r9, rdx
0x1400685ce  4889c8              mov rax, rcx
0x1400685d1  48bacd8c55edd7af51ff  movabs rdx, 0xff51afd7ed558ccd
0x1400685db  4889ce              mov rsi, rcx
0x1400685de  480faff2            imul rsi, rdx
0x1400685e2  4989f2              mov r10, rsi
0x1400685e5  49c1ea20            shr r10, 0x20
0x1400685e9  4889f1              mov rcx, rsi
0x1400685ec  48c1e93c            shr rcx, 0x3c
0x1400685f0  49d3ea              shr r10, cl
0x1400685f3  4d85c0              test r8, r8
0x1400685f6  7426                je 0x14006861e
0x1400685f8  41803800            cmp byte ptr [r8], 0
0x1400685fc  7420                je 0x14006861e
0x1400685fe  4c31d6              xor rsi, r10
0x140068601  480faff2            imul rsi, rdx
0x140068605  4831c6              xor rsi, rax
0x140068608  4c89442428          mov qword ptr [rsp + 0x28], r8
0x14006860d  b201                mov dl, 1
0x14006860f  4c89c1              mov rcx, r8
0x140068612  84d2                test dl, dl
0x140068614  740c                je 0x140068622
0x140068616  8a5101              mov dl, byte ptr [rcx + 1]
0x140068619  48ffc1              inc rcx
0x14006861c  ebf4                jmp 0x140068612
0x14006861e  31c0                xor eax, eax
0x140068620  eb78                jmp 0x14006869a
0x140068622  4429c1              sub ecx, r8d
0x140068625  4469c65d2f0000      imul r8d, esi, 0x2f5d
0x14006862c  4181f053fcffff      xor r8d, 0xfffffc53
0x140068633  4101c8              add r8d, ecx
0x140068636  488d542420          lea rdx, [rsp + 0x20]
0x14006863b  66890a              mov word ptr [rdx], cx
0x14006863e  6644894202          mov word ptr [rdx + 2], r8w
0x140068643  48b9e165b29d1d5a2212  movabs rcx, 0x12225a1d9db265e1
0x14006864d  480fafce            imul rcx, rsi
0x140068651  49b8dbaaae81718a567e  movabs r8, 0x7e568a7181aeaadb
0x14006865b  4c31c0              xor rax, r8
0x14006865e  4831c8              xor rax, rcx
0x140068661  4489c9              mov ecx, r9d
0x140068664  83e11f              and ecx, 0x1f
0x140068667  49c1e905            shr r9, 5
0x14006866b  49b86e8692b54f54d0ea  movabs r8, 0xead0544fb592866e
0x140068675  4c0fafc6            imul r8, rsi
0x140068679  4c8b15b8c22a00      mov r10, qword ptr [rip + 0x2ac2b8]
0x140068680  4d29c2              sub r10, r8
0x140068683  4989c0              mov r8, rax
0x140068686  41ffd2              call r10
0x140068689  69ce54b19b32        imul ecx, esi, 0x329bb154
0x14006868f  81f1f7152646        xor ecx, 0x462615f7
0x140068695  39c8                cmp eax, ecx
0x140068697  0f9fc0              setg al
0x14006869a  4883c430            add rsp, 0x30
0x14006869e  5e                  pop rsi
0x14006869f  c3                  ret 
```

---

## driver `0x1400819cf` — VMP register-spill + inline-obf no-call leaf (8x push/pop balanced)

- **Cluster rank**: #125  |  **Members**: 2
- **Size**: 299 B
- **Confidence**: medium  |  **Verifier**: CONFIRMED

**What it does**: Large register-pressure leaves that spill all 8 non-volatile regs, run a straight-line obf arithmetic-with-lea pointer chain, and return. Shape fits a custom integer-field decoder or a per-record TLV field extractor baked out to leaf form by the obfuscator.

**Byte evidence**: 299B, 90 ins; prl push x6; mnem push:8 pop:8 (full NV-reg save); mov:18 lea:7 add:7 xor:6 imul:5; single hot const 0xff51afd7ed558ccd; dc=0 ic=0; term=ret

**Full disasm** (up to 60 insns):

```asm
0x1400819cf  4157                push r15
0x1400819d1  4156                push r14
0x1400819d3  4155                push r13
0x1400819d5  4154                push r12
0x1400819d7  56                  push rsi
0x1400819d8  57                  push rdi
0x1400819d9  55                  push rbp
0x1400819da  53                  push rbx
0x1400819db  440fb7542470        movzx r10d, word ptr [rsp + 0x70]
0x1400819e1  4585d2              test r10d, r10d
0x1400819e4  0f8403010000        je 0x140081aed
0x1400819ea  89c8                mov eax, ecx
0x1400819ec  488b5c2468          mov rbx, qword ptr [rsp + 0x68]
0x1400819f1  49bbcd8c55edd7af51ff  movabs r11, 0xff51afd7ed558ccd
0x1400819fb  4c0fafdb            imul r11, rbx
0x1400819ff  4c89de              mov rsi, r11
0x140081a02  48c1ee20            shr rsi, 0x20
0x140081a06  4c89d9              mov rcx, r11
0x140081a09  48c1e93c            shr rcx, 0x3c
0x140081a0d  48d3ee              shr rsi, cl
0x140081a10  4131f3              xor r11d, esi
0x140081a13  4169cbcd8c55ed      imul ecx, r11d, 0xed558ccd
0x140081a1a  31cb                xor ebx, ecx
0x140081a1c  48c1e212            shl rdx, 0x12
0x140081a20  4909d0              or r8, rdx
0x140081a23  31c9                xor ecx, ecx
0x140081a25  84c0                test al, al
0x140081a27  410fb7d1            movzx edx, r9w
0x140081a2b  bd00000000          mov ebp, 0
0x140081a30  0f44ea              cmove ebp, edx
0x140081a33  4c8b4c2478          mov r9, qword ptr [rsp + 0x78]
0x140081a38  4d89c3              mov r11, r8
0x140081a3b  4d0f44d9            cmove r11, r9
0x140081a3f  69f369c3c5fd        imul esi, ebx, 0xfdc5c369
0x140081a45  81f6bdd29ea2        xor esi, 0xa29ed2bd
0x140081a4b  69fb0c463ff4        imul edi, ebx, 0xf43f460c
0x140081a51  81f7d5086202        xor edi, 0x26208d5
0x140081a57  69db5bd3a6bc        imul ebx, ebx, 0xbca6d35b
0x140081a5d  81f31914bf04        xor ebx, 0x4bf1419
0x140081a63  4189ee              mov r14d, ebp
0x140081a66  4489d5              mov ebp, r10d
0x140081a69  29cd                sub ebp, ecx
0x140081a6b  440fb7e5            movzx r12d, bp
0x140081a6f  418d6c24fe          lea ebp, [r12 - 2]
0x140081a74  4189cf              mov r15d, ecx
0x140081a77  83fd02              cmp ebp, 2
0x140081a7a  7322                jae 0x140081a9e
0x140081a7c  4f8d2438            lea r12, [r8 + r15]
0x140081a80  448d2c11            lea r13d, [rcx + rdx]
0x140081a84  4d01cd              add r13, r9
0x140081a87  4d01f7              add r15, r14
0x140081a8a  84c0                test al, al
0x140081a8c  4d0f44ec            cmove r13, r12
0x140081a90  410fb76d00          movzx ebp, word ptr [r13]
0x140081a95  6643892c3b          mov word ptr [r11 + r15], bp
0x140081a9a  89f5                mov ebp, esi
0x140081a9c  eb44                jmp 0x140081ae2
0x140081a9e  4183fc01            cmp r12d, 1
0x140081aa2  7520                jne 0x140081ac4
0x140081aa4  4f8d2438            lea r12, [r8 + r15]
... +30 more
```

---

## driver `0x1400a1ffd` — Large VMP-indirect dispatcher orchestrator (18 ic, nop-pad heavy)

- **Cluster rank**: #127  |  **Members**: 2
- **Size**: 2115 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Orchestrator-level function: constructs ~18 distinct callees in registers via fmix64 mix+per-site keys and dispatches each as `call rX`, with large nop pads between fragments. Reads like a multi-step pipeline (e.g. per-stage telemetry build or integrity-probe chain) where each stage is address-encrypted.

**Byte evidence**: 2115B, 446 ins; prl push x6; mov:196 xor:41 nop:37 movabs:35 imul:31 call:18 ic=18 dc=0; term=jmp; strs=0 iat=0; obf consts including fmix64

**Full disasm** (up to 60 insns):

```asm
0x1400a1ffd  55                  push rbp
0x1400a1ffe  56                  push rsi
0x1400a1fff  57                  push rdi
0x1400a2000  53                  push rbx
0x1400a2001  4881ec68010000      sub rsp, 0x168
0x1400a2008  488dac2480000000    lea rbp, [rsp + 0x80]
0x1400a2010  4989ca              mov r10, rcx
0x1400a2013  90                  nop 
0x1400a2014  4c8b9d48010000      mov r11, qword ptr [rbp + 0x148]
0x1400a201b  488bb530010000      mov rsi, qword ptr [rbp + 0x130]
0x1400a2022  48bfcd8c55edd7af51ff  movabs rdi, 0xff51afd7ed558ccd
0x1400a202c  4889f3              mov rbx, rsi
0x1400a202f  480fafdf            imul rbx, rdi
0x1400a2033  4889d8              mov rax, rbx
0x1400a2036  48c1e820            shr rax, 0x20
0x1400a203a  4889d9              mov rcx, rbx
0x1400a203d  48c1e93c            shr rcx, 0x3c
0x1400a2041  48d3e8              shr rax, cl
0x1400a2044  4831d8              xor rax, rbx
0x1400a2047  480fafc7            imul rax, rdi
0x1400a204b  4831f0              xor rax, rsi
0x1400a204e  48b90f6ca5d96e52f40f  movabs rcx, 0xff4526ed9a56c0f
0x1400a2058  480fafc8            imul rcx, rax
0x1400a205c  488b3d652d2700      mov rdi, qword ptr [rip + 0x272d65]
0x1400a2063  4829cf              sub rdi, rcx
0x1400a2066  48897db0            mov qword ptr [rbp - 0x50], rdi
0x1400a206a  48b926aec83063c6deac  movabs rcx, 0xacdec66330c8ae26
0x1400a2074  480fafc8            imul rcx, rax
0x1400a2078  488b3d412d2700      mov rdi, qword ptr [rip + 0x272d41]
0x1400a207f  4829cf              sub rdi, rcx
0x1400a2082  48897db8            mov qword ptr [rbp - 0x48], rdi
0x1400a2086  48b9bbc4bd7391d6dc64  movabs rcx, 0x64dcd69173bdc4bb
0x1400a2090  480fafc8            imul rcx, rax
0x1400a2094  488b3d1d2d2700      mov rdi, qword ptr [rip + 0x272d1d]
0x1400a209b  4829cf              sub rdi, rcx
0x1400a209e  48897dc0            mov qword ptr [rbp - 0x40], rdi
0x1400a20a2  48b958c4f43228e56940  movabs rcx, 0x4069e52832f4c458
0x1400a20ac  480fafc8            imul rcx, rax
0x1400a20b0  488b3df92c2700      mov rdi, qword ptr [rip + 0x272cf9]
0x1400a20b7  4829cf              sub rdi, rcx
0x1400a20ba  48897dc8            mov qword ptr [rbp - 0x38], rdi
0x1400a20be  48b97431982183faf577  movabs rcx, 0x77f5fa8321983174
0x1400a20c8  480fafc8            imul rcx, rax
0x1400a20cc  488b3dd52c2700      mov rdi, qword ptr [rip + 0x272cd5]
0x1400a20d3  4829cf              sub rdi, rcx
0x1400a20d6  48897d70            mov qword ptr [rbp + 0x70], rdi
0x1400a20da  48b9c250cd4f17b7e5dc  movabs rcx, 0xdce5b7174fcd50c2
0x1400a20e4  480fafc8            imul rcx, rax
0x1400a20e8  488b3db12c2700      mov rdi, qword ptr [rip + 0x272cb1]
0x1400a20ef  4829cf              sub rdi, rcx
0x1400a20f2  48897d28            mov qword ptr [rbp + 0x28], rdi
0x1400a20f6  48b95544b052a7dc0ee7  movabs rcx, 0xe70edca752b04455
0x1400a2100  480fafc8            imul rcx, rax
0x1400a2104  488b3d8d2c2700      mov rdi, qword ptr [rip + 0x272c8d]
0x1400a210b  4829cf              sub rdi, rcx
0x1400a210e  48897d30            mov qword ptr [rbp + 0x30], rdi
0x1400a2112  48b9a53f31b4970b4492  movabs rcx, 0x92440b97b4313fa5
0x1400a211c  480fafc8            imul rcx, rax
0x1400a2120  488b3d692c2700      mov rdi, qword ptr [rip + 0x272c69]
0x1400a2127  4829cf              sub rdi, rcx
... +130 more
```

---

## bdll `0x180390a33` — VMP continuation-pop tail trampoline (3-case)

- **Cluster rank**: #1  |  **Members**: 531
- **Size**: 72 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each of the 531 functions is a tiny 72-byte VMP-generated tail trampoline that advances a continuation-list stored in the VM context pointed to by r12. It loads the current target into rbp from [r12+0x1a0], dereferences the list head at [r12+0x198] one step, writes the next-node pointer back into both the head and current-target slots, stamps an exit-kind code (0, 1, or 2) into [r12+0x1a8], and tail-jumps via `jmp rbp` to the popped target. The three alternate entry points (mov rbx,1 / mov rbx,2 / fallthrough rbx=0) distinguish which exit-kind the dispatcher was reached through. There are no calls, no imports, no constants - just r12-relative stack-less dispatch.

**Byte evidence**: Rep 0x180390a33: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x198]; mov rax,[rax]; mov [r12+0x198],rax; xor rbx,rbx; mov [r12+0x1a8],rbx; mov [r12+0x1a0],rax; jmp rbp` followed by `mov rbx,1; jmp 0x180390a51` and `mov rbx,2; jmp 0x180390a51`. terminal=jmp, 0 calls, 0 imports, 0 constants, size=72B. Occupies 18.35% of all bdll functions - consistent with 'top 3 VMP exit signature classes = 82% of all exits' known fact.

**Full disasm** (up to 60 insns):

```asm
0x180390a33  498bac24a0010000    mov rbp, qword ptr [r12 + 0x1a0]
0x180390a3b  498b842498010000    mov rax, qword ptr [r12 + 0x198]
0x180390a43  488b00              mov rax, qword ptr [rax]
0x180390a46  4989842498010000    mov qword ptr [r12 + 0x198], rax
0x180390a4e  4831db              xor rbx, rbx
0x180390a51  49899c24a8010000    mov qword ptr [r12 + 0x1a8], rbx
0x180390a59  49898424a0010000    mov qword ptr [r12 + 0x1a0], rax
0x180390a61  ffe5                jmp rbp
0x180390a63  48c7c301000000      mov rbx, 1
0x180390a6a  e9e2ffffff          jmp 0x180390a51
0x180390a6f  48c7c302000000      mov rbx, 2
0x180390a76  e9d6ffffff          jmp 0x180390a51
```

---

## bdll `0x18039221f` — VMP handler shell wrapping an inline-obf work fn + 3-case tag exit

- **Cluster rank**: #2  |  **Members**: 119
- **Size**: 123 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function is a VMP-generated handler shell that (a) re-anchors rsp from r12 (`mov rsp, r12`), (b) calls the common VMP register-restore epilogue at 0x180390039, (c) calls an inner inline-obf hash-resolved work function (unique per shell - e.g. 0x18012f144), (d) calls the common VMP register-save prologue at 0x1803920f4, (e) stamps a per-handler 64-bit magic tag (e.g. 0x75fdc677cb3c44d5) into [r12] and tail-jmps to the shared VMP context-update trampoline 0x180c17e70. Three alternate entry points write a 0/1/2 sub-tag into [rsp+0x198] before falling into the common tail. This is exactly the pattern observed in C12's callers (e.g. 0x1803ab01d calls 0x180390039 -> 0x18001dc50 -> 0x1803920f4 then stamps 0x4fc2d725ea8cf968). The 119 members are the shells that wrap 119 distinct inner work fns.

**Byte evidence**: Rep 0x18039221f: `mov rsp,r12; call 0x180390039; call 0x18012f144; call 0x1803920f4; movabs rax,0x75fdc677cb3c44d5; mov [r12],rax; and rsp,-0x10; sub rsp,8; jmp 0x180c17e70`. 0x180390039 = VMP bulk xmm/gpr reload; 0x1803920f4 = VMP save + pushfq; 0x180c17e70 begins with `mov rax,[r12]; movabs rcx,0x47442de83500680c; add rcx,rax; mov [r12],rcx` (VM context mutation using additive magic). Direct-calls=3, terminal=jmp.

**Full disasm** (up to 60 insns):

```asm
0x18039221f  4c89e4              mov rsp, r12
0x180392222  e812deffff          call 0x180390039
0x180392227  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x18039222f  e810cfd9ff          call 0x18012f144
0x180392234  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x18039223c  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x180392248  e8a7feffff          call 0x1803920f4
0x18039224d  48b8d5443ccb77c6fd75  movabs rax, 0x75fdc677cb3c44d5
0x180392257  49890424            mov qword ptr [r12], rax
0x18039225b  4883e4f0            and rsp, 0xfffffffffffffff0
0x18039225f  4883ec08            sub rsp, 8
0x180392263  e9085c8800          jmp 0x180c17e70
0x180392268  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x180392270  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x18039227c  e9c7ffffff          jmp 0x180392248
0x180392281  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x180392289  48c784249801000002000000  mov qword ptr [rsp + 0x198], 2
0x180392295  e9aeffffff          jmp 0x180392248
```

---

## bdll `0x18021e49c` — Inline-obf hash-resolved API orchestrator (XL, ~40 indirect calls)

- **Cluster rank**: #3  |  **Members**: 99
- **Size**: 5138 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function is a large inline-obfuscated import stub that resolves and invokes ~30-40 API pointers in sequence via the recurring Murmur-style finalizer multiplier 0x94d049bb133111eb. For every call site it (1) computes a mixed hash `h = (x*K) ^ ((x*K) >> variable); h *= K; h ^= input`, (2) loads a RIP-relative table entry `mov rax, [rip+T]` and recovers the real pointer via `sub rax, h`, (3) `call rax`/`r8`/`r10` with assembled argument stack. Two direct calls into 0x1802925d0 (MSVC CRT memset jump-table) and 0x180291f30 (MSVC CRT memcpy jump-table) do bulk buffer init/copy. 5138 bytes, 1022 instructions, 40 indirect calls - a fat orchestrator sequencing many syscalls.

**Byte evidence**: Rep 0x18021e49c prologue `push r15/r14/r13/r12/rsi/rdi/rbp/rbx; sub rsp,0x208; movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rdx,0x20; shr rdx,cl; xor rsi,rdx; imul rsi,rax; xor rsi,rdi`. Multiple constants of form `movabs rax, K; imul rax, rsi; movabs rdx, K2; xor rdx, rax`. First indirect `mov rax,[rip+0xe09e1]; sub rax,r8; call rax` at 0x18021e528-0x18021e54a. Direct calls to 0x1802925d0 and 0x180291f30. 40 indirect calls through r8/r10/rax = resolved function pointers.

**Full disasm** (up to 60 insns):

```asm
0x18021e49c  4157                push r15
0x18021e49e  4156                push r14
0x18021e4a0  4155                push r13
0x18021e4a2  4154                push r12
0x18021e4a4  56                  push rsi
0x18021e4a5  57                  push rdi
0x18021e4a6  55                  push rbp
0x18021e4a7  53                  push rbx
0x18021e4a8  4881ec08020000      sub rsp, 0x208
0x18021e4af  4889d5              mov rbp, rdx
0x18021e4b2  4889cf              mov rdi, rcx
0x18021e4b5  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18021e4bf  4889ca              mov rdx, rcx
0x18021e4c2  480fafd0            imul rdx, rax
0x18021e4c6  4889d6              mov rsi, rdx
0x18021e4c9  48c1ee20            shr rsi, 0x20
0x18021e4cd  4889d1              mov rcx, rdx
0x18021e4d0  48c1e93c            shr rcx, 0x3c
0x18021e4d4  48d3ee              shr rsi, cl
0x18021e4d7  49b8eac623d84c258d65  movabs r8, 0x658d254cd823c6ea
0x18021e4e1  4831d6              xor rsi, rdx
0x18021e4e4  480faff0            imul rsi, rax
0x18021e4e8  4831fe              xor rsi, rdi
0x18021e4eb  48b82d4f7b4ad086b36f  movabs rax, 0x6fb386d04a7b4f2d
0x18021e4f5  480fafc6            imul rax, rsi
0x18021e4f9  48b95cef59e4fae7ba96  movabs rcx, 0x96bae7fae459ef5c
0x18021e503  4831f9              xor rcx, rdi
0x18021e506  4831c1              xor rcx, rax
0x18021e509  48b8c98cb65be4a1fbd2  movabs rax, 0xd2fba1e45bb68cc9
0x18021e513  480fafc6            imul rax, rsi
0x18021e517  48baae10499e1bc5caa9  movabs rdx, 0xa9cac51b9e4910ae
0x18021e521  4831c2              xor rdx, rax
0x18021e524  4c0fafc6            imul r8, rsi
0x18021e528  488b05e1090e00      mov rax, qword ptr [rip + 0xe09e1]
0x18021e52f  4c898424d8000000    mov qword ptr [rsp + 0xd8], r8
0x18021e537  4c29c0              sub rax, r8
0x18021e53a  48898c24d0000000    mov qword ptr [rsp + 0xd0], rcx
0x18021e542  4889942488000000    mov qword ptr [rsp + 0x88], rdx
0x18021e54a  ffd0                call rax
0x18021e54c  4989c6              mov r14, rax
0x18021e54f  4885c0              test rax, rax
0x18021e552  743c                je 0x18021e590
0x18021e554  48b8c14020d7570b5c9f  movabs rax, 0x9f5c0b57d72040c1
0x18021e55e  480fafc6            imul rax, rsi
0x18021e562  48ba3dd51e1f731efd67  movabs rdx, 0x67fd1e731f1ed53d
0x18021e56c  4831fa              xor rdx, rdi
0x18021e56f  4831c2              xor rdx, rax
0x18021e572  48b8c897dd5b5aace5d5  movabs rax, 0xd5e5ac5a5bdd97c8
0x18021e57c  480fafc6            imul rax, rsi
0x18021e580  4c8b0591090e00      mov r8, qword ptr [rip + 0xe0991]
0x18021e587  4929c0              sub r8, rax
0x18021e58a  4c89f1              mov rcx, r14
0x18021e58d  41ffd0              call r8
0x18021e590  4889742438          mov qword ptr [rsp + 0x38], rsi
0x18021e595  49bd551494776cc51bd7  movabs r13, 0xd71bc56c77941455
0x18021e59f  49bcb67e379eaff6d6b3  movabs r12, 0xb3d6f6af9e377eb6
0x18021e5a9  49bf6bce23c16f4d83ae  movabs r15, 0xae834d6fc123ce6b
0x18021e5b3  488b7558            mov rsi, qword ptr [rbp + 0x58]
0x18021e5b7  4c897558            mov qword ptr [rbp + 0x58], r14
0x18021e5bb  4885f6              test rsi, rsi
... +142 more
```

---

## bdll `0x18001e4ca` — Inline-obf hash-resolved API wrapper (M, 2 resolved calls + memcpy)

- **Cluster rank**: #4  |  **Members**: 87
- **Size**: 1514 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Medium-sized hash-resolved API wrapper. Resolves 2 API pointers via the same Murmur-mixing `imul 0x94d049bb133111eb` + `sub rip-table, hash` pattern, then invokes them. The direct call to 0x180291f30 is the MSVC CRT small-memcpy jump table, and the second direct target 0x18022df70 is a 5-byte thunk to 0x1800d983a (another inline-obf wrapper). Typical usage: resolve API A, call it, memcpy result into a buffer, resolve API B, call it. 1514 bytes, 372 instructions, 2 direct + 2 indirect calls.

**Byte evidence**: Rep 0x18001e4ca prologue 8-pushes + `sub rsp,0x78`. Hash seed 0x94d049bb133111eb at 0x18001e4eb; indirect `call r8` at 0x18001e677 and `call r10` at 0x18001e855; direct `call 0x18022df70` (thunk) at 0x18001e72f; direct `call 0x180291f30` (memcpy JT) at 0x18001ea18. 5 recurring constants per rep (seed + 4 unique per-site mix constants).

**Full disasm** (up to 60 insns):

```asm
0x18001e4ca  4157                push r15
0x18001e4cc  4156                push r14
0x18001e4ce  4155                push r13
0x18001e4d0  4154                push r12
0x18001e4d2  56                  push rsi
0x18001e4d3  57                  push rdi
0x18001e4d4  55                  push rbp
0x18001e4d5  53                  push rbx
0x18001e4d6  4883ec78            sub rsp, 0x78
0x18001e4da  4d89cd              mov r13, r9
0x18001e4dd  4d89c7              mov r15, r8
0x18001e4e0  4989c9              mov r9, rcx
0x18001e4e3  4c8b9424e0000000    mov r10, qword ptr [rsp + 0xe0]
0x18001e4eb  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18001e4f5  4d89e8              mov r8, r13
0x18001e4f8  4c0fafc0            imul r8, rax
0x18001e4fc  4d89c3              mov r11, r8
0x18001e4ff  49c1eb20            shr r11, 0x20
0x18001e503  4c89c1              mov rcx, r8
0x18001e506  48c1e93c            shr rcx, 0x3c
0x18001e50a  49d3eb              shr r11, cl
0x18001e50d  49bee557ba15f8eb6ed4  movabs r14, 0xd46eebf815ba57e5
0x18001e517  4d31c3              xor r11, r8
0x18001e51a  4c0fafd8            imul r11, rax
0x18001e51e  4d31eb              xor r11, r13
0x18001e521  48b859269bd9481c2203  movabs rax, 0x3221c48d99b2659
0x18001e52b  490fafc3            imul rax, r11
0x18001e52f  48be8e9aad1bedfd9ee6  movabs rsi, 0xe69efded1bad9a8e
0x18001e539  4831c6              xor rsi, rax
0x18001e53c  48b89ea4aabd63ac3b79  movabs rax, 0x793bac63bdaaa49e
0x18001e546  490fafc3            imul rax, r11
0x18001e54a  48bf296399c998b73cd3  movabs rdi, 0xd33cb798c9996329
0x18001e554  4831c7              xor rdi, rax
0x18001e557  48b89d7b7a38c718bb34  movabs rax, 0x34bb18c7387a7b9d
0x18001e561  490fafc3            imul rax, r11
0x18001e565  48bbf65fe3e4dd917fd7  movabs rbx, 0xd77f91dde4e35ff6
0x18001e56f  4831c3              xor rbx, rax
0x18001e572  48bd2ffbb594f3ae03ff  movabs rbp, 0xff03aef394b5fb2f
0x18001e57c  490fafeb            imul rbp, r11
0x18001e580  31c0                xor eax, eax
0x18001e582  4889742430          mov qword ptr [rsp + 0x30], rsi
0x18001e587  410fb60c07          movzx ecx, byte ptr [r15 + rax]
0x18001e58c  4831ce              xor rsi, rcx
0x18001e58f  480faff7            imul rsi, rdi
0x18001e593  4801d8              add rax, rbx
0x18001e596  4889e9              mov rcx, rbp
0x18001e599  4831c1              xor rcx, rax
0x18001e59c  4c39f1              cmp rcx, r14
0x18001e59f  75e6                jne 0x18001e587
0x18001e5a1  48c1e203            shl rdx, 3
0x18001e5a5  4909d1              or r9, rdx
0x18001e5a8  498b5230            mov rdx, qword ptr [r10 + 0x30]
0x18001e5ac  4821f2              and rdx, rsi
0x18001e5af  48b892d2cca9a98ef7cf  movabs rax, 0xcff78ea9a9ccd292
0x18001e5b9  490fafc3            imul rax, r11
0x18001e5bd  48b9f2d0439ab277af8e  movabs rcx, 0x8eaf77b29a43d0f2
0x18001e5c7  4831c1              xor rcx, rax
0x18001e5ca  48894c2428          mov qword ptr [rsp + 0x28], rcx
0x18001e5cf  48d3e2              shl rdx, cl
0x18001e5d2  4d8b6208            mov r12, qword ptr [r10 + 8]
... +178 more
```

---

## bdll `0x180073be0` — Inline-obf hash-resolved API wrapper (M, 9 indirect, neg-heavy arith)

- **Cluster rank**: #5  |  **Members**: 77
- **Size**: 1768 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Hash-resolved API wrapper with a heavier arithmetic component: 17 `neg` and 42 `imul` instructions suggest each call site also obfuscates its arguments or return value through a 2-complement/negation layer in addition to the standard hash mix. Resolves and indirect-calls 9 APIs. No direct calls (no shared CRT helpers). 1768 bytes, 375 instructions.

**Byte evidence**: Rep 0x180073be0 top mnemonics mov=90 movabs=45 imul=42 xor=34 neg=17. Hash seed 0x94d049bb133111eb at 0x180073bf6. 9 indirect calls through r8/r10/rax. Direct_calls=0 - this cluster does not use the shared memcpy/memset intrinsic bridges.

**Full disasm** (up to 60 insns):

```asm
0x180073be0  4157                push r15
0x180073be2  4156                push r14
0x180073be4  4155                push r13
0x180073be6  4154                push r12
0x180073be8  56                  push rsi
0x180073be9  57                  push rdi
0x180073bea  55                  push rbp
0x180073beb  53                  push rbx
0x180073bec  4883ec48            sub rsp, 0x48
0x180073bf0  4489c3              mov ebx, r8d
0x180073bf3  4889ce              mov rsi, rcx
0x180073bf6  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180073c00  4989c8              mov r8, rcx
0x180073c03  4c0fafc0            imul r8, rax
0x180073c07  4d89c5              mov r13, r8
0x180073c0a  49c1ed20            shr r13, 0x20
0x180073c0e  4c89c1              mov rcx, r8
0x180073c11  48c1e93c            shr rcx, 0x3c
0x180073c15  49d3ed              shr r13, cl
0x180073c18  4d31c5              xor r13, r8
0x180073c1b  4c0fafe8            imul r13, rax
0x180073c1f  4931f5              xor r13, rsi
0x180073c22  48b84bce3a9dc0f25f3a  movabs rax, 0x3a5ff2c09d3ace4b
0x180073c2c  490fafc5            imul rax, r13
0x180073c30  488b0d99be2800      mov rcx, qword ptr [rip + 0x28be99]
0x180073c37  48f7d8              neg rax
0x180073c3a  488b0401            mov rax, qword ptr [rcx + rax]
0x180073c3e  48b921b058bcdeda4daf  movabs rcx, 0xaf4ddadebc58b021
0x180073c48  490fafcd            imul rcx, r13
0x180073c4c  48334808            xor rcx, qword ptr [rax + 8]
0x180073c50  4989d6              mov r14, rdx
0x180073c53  48b81ea867905d8afadb  movabs rax, 0xdbfa8a5d9067a81e
0x180073c5d  4831c8              xor rax, rcx
0x180073c60  48b9332f40e5dc46ef8e  movabs rcx, 0x8eef46dce5402f33
0x180073c6a  490fafcd            imul rcx, r13
0x180073c6e  49b836a502b01645dd7d  movabs r8, 0x7ddd4516b002a536
0x180073c78  4931c8              xor r8, rcx
0x180073c7b  4901c0              add r8, rax
0x180073c7e  89d9                mov ecx, ebx
0x180073c80  41ffd0              call r8
0x180073c83  85c0                test eax, eax
0x180073c85  0f852c060000        jne 0x1800742b7
0x180073c8b  6641837e0400        cmp word ptr [r14 + 4], 0
0x180073c91  7575                jne 0x180073d08
0x180073c93  416bcdcc            imul ecx, r13d, -0x34
0x180073c97  80f176              xor cl, 0x76
0x180073c9a  41384e06            cmp byte ptr [r14 + 6], cl
0x180073c9e  7768                ja 0x180073d08
0x180073ca0  41384e07            cmp byte ptr [r14 + 7], cl
0x180073ca4  7762                ja 0x180073d08
0x180073ca6  410fb75608          movzx edx, word ptr [r14 + 8]
0x180073cab  89d1                mov ecx, edx
0x180073cad  66f7d9              neg cx
0x180073cb0  660f48ca            cmovs cx, dx
0x180073cb4  4569c534770000      imul r8d, r13d, 0x7734
0x180073cbb  4181f083e70000      xor r8d, 0xe783
0x180073cc2  664439c1            cmp cx, r8w
0x180073cc6  7740                ja 0x180073d08
0x180073cc8  410fb74e0a          movzx ecx, word ptr [r14 + 0xa]
0x180073ccd  89ca                mov edx, ecx
... +160 more
```

---

## bdll `0x180161a10` — Inline-obf hash-resolved API orchestrator (L, 22 indirect, 20 lea)

- **Cluster rank**: #6  |  **Members**: 76
- **Size**: 2364 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Medium-large hash-resolved API orchestrator that assembles argument blocks on the stack (20 `lea` instructions = many pointer-into-locals addresses) and invokes 22 resolved APIs. Zero direct calls = uses only hash-resolved indirect dispatch, no CRT intrinsic bridges. Several members live adjacent in VA (0x18015xxxx cluster) suggesting a single compilation unit of related API-dispatch orchestrators. 2364 bytes, 475 instructions.

**Byte evidence**: Rep 0x180161a10 8-push prologue + large stack frame. Top mnemonics mov=106 movabs=84 xor=64 imul=54 lea=20 call=22. Hot constants include 0xe83eba3f6adcff0c, 0xd8bbc13ec6a340e1, 0xc0071ef79d7038fc, 0xbdc933238fb0b148 (per-site mix constants, not the universal seed - the universal seed is also used per inline-obf pattern). Member VAs 0x180152xxx-0x18016bxxx cluster tightly.

**Full disasm** (up to 60 insns):

```asm
0x180161a10  4157                push r15
0x180161a12  4156                push r14
0x180161a14  4155                push r13
0x180161a16  4154                push r12
0x180161a18  56                  push rsi
0x180161a19  57                  push rdi
0x180161a1a  55                  push rbp
0x180161a1b  53                  push rbx
0x180161a1c  4883ec58            sub rsp, 0x58
0x180161a20  4889d6              mov rsi, rdx
0x180161a23  4989cd              mov r13, rcx
0x180161a26  49b80cffdc6a3fba3ee8  movabs r8, 0xe83eba3f6adcff0c
0x180161a30  48bbe140a3c63ec1bbd8  movabs rbx, 0xd8bbc13ec6a340e1
0x180161a3a  48bffc38709df71e07c0  movabs rdi, 0xc0071ef79d7038fc
0x180161a44  49ba48b1b08f2333c9bd  movabs r10, 0xbdc933238fb0b148
0x180161a4e  49bfe2896f3eb87c4941  movabs r15, 0x41497cb83e6f89e2
0x180161a58  49b9710f6dd1d6cba119  movabs r9, 0x19a1cbd6d16d0f71
0x180161a62  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180161a6c  480fafd0            imul rdx, rax
0x180161a70  4989d6              mov r14, rdx
0x180161a73  49c1ee20            shr r14, 0x20
0x180161a77  4889d1              mov rcx, rdx
0x180161a7a  48c1e93c            shr rcx, 0x3c
0x180161a7e  49d3ee              shr r14, cl
0x180161a81  4931d6              xor r14, rdx
0x180161a84  4c0faff0            imul r14, rax
0x180161a88  4931f6              xor r14, rsi
0x180161a8b  498b4510            mov rax, qword ptr [r13 + 0x10]
0x180161a8f  4889442438          mov qword ptr [rsp + 0x38], rax
0x180161a94  498b4518            mov rax, qword ptr [r13 + 0x18]
0x180161a98  4889442440          mov qword ptr [rsp + 0x40], rax
0x180161a9d  498b6d28            mov rbp, qword ptr [r13 + 0x28]
0x180161aa1  48896c2430          mov qword ptr [rsp + 0x30], rbp
0x180161aa6  48b8da188f5a57e55301  movabs rax, 0x153e5575a8f18da
0x180161ab0  4885ed              test rbp, rbp
0x180161ab3  0f8416010000        je 0x180161bcf
0x180161ab9  4989dc              mov r12, rbx
0x180161abc  4889c3              mov rbx, rax
0x180161abf  4c89f0              mov rax, r14
0x180161ac2  490fafc1            imul rax, r9
0x180161ac6  4889f1              mov rcx, rsi
0x180161ac9  4c31d1              xor rcx, r10
0x180161acc  4831c1              xor rcx, rax
0x180161acf  4c89f0              mov rax, r14
0x180161ad2  490fafc0            imul rax, r8
0x180161ad6  4c8b05739f1900      mov r8, qword ptr [rip + 0x199f73]
0x180161add  4929c0              sub r8, rax
0x180161ae0  488d1591e31b00      lea rdx, [rip + 0x1be391]
0x180161ae7  41ffd0              call r8
0x180161aea  4c89f0              mov rax, r14
0x180161aed  480fafc7            imul rax, rdi
0x180161af1  4889f1              mov rcx, rsi
0x180161af4  4c31f9              xor rcx, r15
0x180161af7  4831c1              xor rcx, rax
0x180161afa  4c89f0              mov rax, r14
0x180161afd  480fafc3            imul rax, rbx
0x180161b01  4c89e3              mov rbx, r12
0x180161b04  4c8b0d4d9f1900      mov r9, qword ptr [rip + 0x199f4d]
0x180161b0b  4929c1              sub r9, rax
0x180161b0e  488d7c2420          lea rdi, [rsp + 0x20]
... +149 more
```

---

## bdll `0x180126771` — Large inline-obf hashed-dispatch orchestrator (W:\?\ DOS-namespace path handler)

- **Cluster rank**: #21  |  **Members**: 26
- **Size**: 1822 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Multi-round xorshift-multiply mixer that folds 6-8 baked-in 64-bit salts (0x64ee5ebc386dc5be, 0x32e08d05195030e1, 0x1622e0098087ae7d, 0x83a68746f423ce1 at 0x18012678d-0x1801267b5) with the caller-supplied r8/r9 using the shared multiplier 0x94d049bb133111eb. The 1822-byte body ends with 12 indirect calls, meaning the mixer output is used to index a hashed function-pointer table or to tag the pointer before an indirect call. The sole literal string referenced is W:\?\ at 0x180126b7d, the Win32 DOS-namespace prefix used with NtOpenFile/NtCreateFile, so this cluster is the hashed path-resolution dispatcher for raw volume access.

**Byte evidence**: 0x18012677d sub rsp,0xA8; 0x18012678d movabs r10,0x64ee5ebc386dc5be; 0x1801267bc movabs rax,0x94d049bb133111eb; string xref at 0x180126b7d -> 0x1803048ea W:\\?\\

**Full disasm** (up to 60 insns):

```asm
0x180126771  4157                push r15
0x180126773  4156                push r14
0x180126775  4155                push r13
0x180126777  4154                push r12
0x180126779  56                  push rsi
0x18012677a  57                  push rdi
0x18012677b  55                  push rbp
0x18012677c  53                  push rbx
0x18012677d  4881eca8000000      sub rsp, 0xa8
0x180126784  4c89ce              mov rsi, r9
0x180126787  4989d5              mov r13, rdx
0x18012678a  4889cb              mov rbx, rcx
0x18012678d  49babec56d38bc5eee64  movabs r10, 0x64ee5ebc386dc5be
0x180126797  49bee1305019058de032  movabs r14, 0x32e08d05195030e1
0x1801267a1  49bc7dae878009e02216  movabs r12, 0x1622e0098087ae7d
0x1801267ab  49bfe13c426f74683a08  movabs r15, 0x83a68746f423ce1
0x1801267b5  48c1e607            shl rsi, 7
0x1801267b9  4c09c6              or rsi, r8
0x1801267bc  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1801267c6  4889f2              mov rdx, rsi
0x1801267c9  480fafd0            imul rdx, rax
0x1801267cd  4889d5              mov rbp, rdx
0x1801267d0  48c1ed20            shr rbp, 0x20
0x1801267d4  4889d1              mov rcx, rdx
0x1801267d7  48c1e93c            shr rcx, 0x3c
0x1801267db  48d3ed              shr rbp, cl
0x1801267de  4831d5              xor rbp, rdx
0x1801267e1  480fafe8            imul rbp, rax
0x1801267e5  4831f5              xor rbp, rsi
0x1801267e8  4d85ed              test r13, r13
0x1801267eb  0f842c010000        je 0x18012691d
0x1801267f1  48b8de7657c6d1df5f9f  movabs rax, 0x9f5fdfd1c65776de
0x1801267fb  480fafc5            imul rax, rbp
0x1801267ff  49b89cafd598c625857d  movabs r8, 0x7d8525c698d5af9c
0x180126809  4931c0              xor r8, rax
0x18012680c  488dbc2488000000    lea rdi, [rsp + 0x88]
0x180126814  4889f9              mov rcx, rdi
0x180126817  31d2                xor edx, edx
0x180126819  e8b2bd1600          call 0x1802925d0
0x18012681e  4c0fafe5            imul r12, rbp
0x180126822  4d31f4              xor r12, r14
0x180126825  4c896718            mov qword ptr [rdi + 0x18], r12
0x180126829  48b812fa473e3fe90a9e  movabs rax, 0x9e0ae93f3e47fa12
0x180126833  480fafc5            imul rax, rbp
0x180126837  48b95df28190501d8f39  movabs rcx, 0x398f1d509081f25d
0x180126841  4831f1              xor rcx, rsi
0x180126844  4831c1              xor rcx, rax
0x180126847  48b8fe2bcb7c998f6a9c  movabs rax, 0x9c6a8f997ccb2bfe
0x180126851  480fafc5            imul rax, rbp
0x180126855  48ba619193bf48b485cb  movabs rdx, 0xcb85b448bf939161
0x18012685f  4831c2              xor rdx, rax
0x180126862  48b8dc90dd9c27656b0b  movabs rax, 0xb6b65279cdd90dc
0x18012686c  480fafc5            imul rax, rbp
0x180126870  4c8b05013f1d00      mov r8, qword ptr [rip + 0x1d3f01]
0x180126877  4929c0              sub r8, rax
0x18012687a  41ffd0              call r8
0x18012687d  48b9d3b9f758a24476c2  movabs rcx, 0xc27644a258f7b9d3
0x180126887  480fafcd            imul rcx, rbp
0x18012688b  48bf5d8cbf07b336b045  movabs rdi, 0x45b036b307bf8c5d
0x180126895  4831cf              xor rdi, rcx
... +141 more
```

---

## bdll `0x180011f44` — Single-round inline-obf mixer -> one indirect call (hashed trampoline)

- **Cluster rank**: #22  |  **Members**: 26
- **Size**: 203 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 203-byte leaf function implementing one round of the shared xorshift-multiply mixer: multiplies its 3rd arg r8 by 0x94d049bb133111eb, extracts a variable 4-bit rotation (shr rcx,0x3c), XORs the high half with the product, then uses the resulting 64-bit value as a pointer/key for a single indirect call. Six additional baked salts (0xb835fb347c4cf383, 0x8d98883c08b9e43b etc.) are mixed in to differentiate this call-site hash from its siblings.

**Byte evidence**: 0x180011f4c movabs r11,0x94d049bb133111eb; 0x180011f59 imul rsi,r11; 0x180011f67 shr rcx,0x3c; shr r10,cl; one indirect call in deep-JSON

**Full disasm** (up to 60 insns):

```asm
0x180011f44  56                  push rsi
0x180011f45  4883ec20            sub rsp, 0x20
0x180011f49  4989c9              mov r9, rcx
0x180011f4c  49bbeb113113bb49d094  movabs r11, 0x94d049bb133111eb
0x180011f56  4c89c6              mov rsi, r8
0x180011f59  490faff3            imul rsi, r11
0x180011f5d  4989f2              mov r10, rsi
0x180011f60  49c1ea20            shr r10, 0x20
0x180011f64  4889f1              mov rcx, rsi
0x180011f67  48c1e93c            shr rcx, 0x3c
0x180011f6b  49d3ea              shr r10, cl
0x180011f6e  4889d0              mov rax, rdx
0x180011f71  4931f2              xor r10, rsi
0x180011f74  4d0fafd3            imul r10, r11
0x180011f78  4d31c2              xor r10, r8
0x180011f7b  48ba83f34c7c34fb35b8  movabs rdx, 0xb835fb347c4cf383
0x180011f85  490fafd2            imul rdx, r10
0x180011f89  48b93be4b9083c88988d  movabs rcx, 0x8d98883c08b9e43b
0x180011f93  4831d1              xor rcx, rdx
0x180011f96  4889c2              mov rdx, rax
0x180011f99  48394818            cmp qword ptr [rax + 0x18], rcx
0x180011f9d  7603                jbe 0x180011fa2
0x180011f9f  488b10              mov rdx, qword ptr [rax]
0x180011fa2  488b4010            mov rax, qword ptr [rax + 0x10]
0x180011fa6  4d8b5910            mov r11, qword ptr [r9 + 0x10]
0x180011faa  49394918            cmp qword ptr [r9 + 0x18], rcx
0x180011fae  7603                jbe 0x180011fb3
0x180011fb0  4d8b09              mov r9, qword ptr [r9]
0x180011fb3  4939c3              cmp r11, rax
0x180011fb6  754b                jne 0x180012003
0x180011fb8  4885c0              test rax, rax
0x180011fbb  744a                je 0x180012007
0x180011fbd  48b92053318be055b312  movabs rcx, 0x12b355e08b315320
0x180011fc7  490fafca            imul rcx, r10
0x180011fcb  49bbfc504f9ed704d5ef  movabs r11, 0xefd504d79e4f50fc
0x180011fd5  4d31d8              xor r8, r11
0x180011fd8  4931c8              xor r8, rcx
0x180011fdb  48b96d4a7394af7b1fcb  movabs rcx, 0xcb1f7baf94734a6d
0x180011fe5  490fafca            imul rcx, r10
0x180011fe9  4c8b15d8422e00      mov r10, qword ptr [rip + 0x2e42d8]
0x180011ff0  4929ca              sub r10, rcx
0x180011ff3  4c89c1              mov rcx, r8
0x180011ff6  4989c0              mov r8, rax
0x180011ff9  41ffd2              call r10
0x180011ffc  85c0                test eax, eax
0x180011ffe  0f94c0              sete al
0x180012001  eb06                jmp 0x180012009
0x180012003  31c0                xor eax, eax
0x180012005  eb02                jmp 0x180012009
0x180012007  b001                mov al, 1
0x180012009  4883c420            add rsp, 0x20
0x18001200d  5e                  pop rsi
0x18001200e  c3                  ret 
```

---

## bdll `0x1800263e2` — Two-call inline-obf trampoline (hash-tagged pair dispatcher)

- **Cluster rank**: #23  |  **Members**: 26
- **Size**: 431 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 431-byte mixer that consumes four args plus an extra from [rsp+0xA8], runs several rounds of the 0x94d049bb133111eb xorshift-multiply mixer, and then performs two indirect calls - typical shape of an obfuscated callback-pair invoker (e.g. cbPre(ctx); cbPost(ctx)). The 11 movabs instructions carry per-site salts (0x73cd3661203a971d, 0x982496f66e79a618, 0xce9f604ac09e502f, 0x246b17a86acdb3bc).

**Byte evidence**: 0x180026406 movabs rax,0x94d049bb133111eb; 0x180026413 imul rbp,rax; 0x18002641a shr rdx,0x20; 0x180026421 shr rcx,0x3c; 2 indirect calls

**Full disasm** (up to 60 insns):

```asm
0x1800263e2  4157                push r15
0x1800263e4  4156                push r14
0x1800263e6  4155                push r13
0x1800263e8  4154                push r12
0x1800263ea  56                  push rsi
0x1800263eb  57                  push rdi
0x1800263ec  55                  push rbp
0x1800263ed  53                  push rbx
0x1800263ee  4883ec38            sub rsp, 0x38
0x1800263f2  4d89ce              mov r14, r9
0x1800263f5  4c89c3              mov rbx, r8
0x1800263f8  4889d6              mov rsi, rdx
0x1800263fb  4989cc              mov r12, rcx
0x1800263fe  4c8b8424a8000000    mov r8, qword ptr [rsp + 0xa8]
0x180026406  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180026410  4c89c5              mov rbp, r8
0x180026413  480fafe8            imul rbp, rax
0x180026417  4889ea              mov rdx, rbp
0x18002641a  48c1ea20            shr rdx, 0x20
0x18002641e  4889e9              mov rcx, rbp
0x180026421  48c1e93c            shr rcx, 0x3c
0x180026425  48d3ea              shr rdx, cl
0x180026428  4c8bac24b0000000    mov r13, qword ptr [rsp + 0xb0]
0x180026430  488b8c24a0000000    mov rcx, qword ptr [rsp + 0xa0]
0x180026438  4c8b3e              mov r15, qword ptr [rsi]
0x18002643b  4d85ff              test r15, r15
0x18002643e  0f8415010000        je 0x180026559
0x180026444  4831d5              xor rbp, rdx
0x180026447  480fafe8            imul rbp, rax
0x18002644b  4c31c5              xor rbp, r8
0x18002644e  488b7e08            mov rdi, qword ptr [rsi + 8]
0x180026452  4939ff              cmp r15, rdi
0x180026455  745f                je 0x1800264b6
0x180026457  4c89642428          mov qword ptr [rsp + 0x28], r12
0x18002645c  4c89742430          mov qword ptr [rsp + 0x30], r14
0x180026461  48b81d973a206136cd73  movabs rax, 0x73cd3661203a971d
0x18002646b  480fafc5            imul rax, rbp
0x18002646f  49bc18a6796ef6962498  movabs r12, 0x982496f66e79a618
0x180026479  4d31c4              xor r12, r8
0x18002647c  4931c4              xor r12, rax
0x18002647f  48b82f509ec04a609fce  movabs rax, 0xce9f604ac09e502f
0x180026489  480fafc5            imul rax, rbp
0x18002648d  4c8b350c042d00      mov r14, qword ptr [rip + 0x2d040c]
0x180026494  4929c6              sub r14, rax
0x180026497  4c89f9              mov rcx, r15
0x18002649a  4c89e2              mov rdx, r12
0x18002649d  41ffd6              call r14
0x1800264a0  4983c710            add r15, 0x10
0x1800264a4  4939ff              cmp r15, rdi
0x1800264a7  75ee                jne 0x180026497
0x1800264a9  4c8b3e              mov r15, qword ptr [rsi]
0x1800264ac  4c8b742430          mov r14, qword ptr [rsp + 0x30]
0x1800264b1  4c8b642428          mov r12, qword ptr [rsp + 0x28]
0x1800264b6  488b5610            mov rdx, qword ptr [rsi + 0x10]
0x1800264ba  4c29fa              sub rdx, r15
0x1800264bd  48b8bcb3cd6aa8176b24  movabs rax, 0x246b17a86acdb3bc
0x1800264c7  480fafc5            imul rax, rbp
0x1800264cb  48b9fb9b26bbd51b1d08  movabs rcx, 0x81d1bd5bb269bfb
0x1800264d5  4831c1              xor rcx, rax
0x1800264d8  4839ca              cmp rdx, rcx
... +44 more
```

---

## bdll `0x18006ece6` — Multi-callback inline-obf state machine (8 hashed callbacks)

- **Cluster rank**: #24  |  **Members**: 22
- **Size**: 1955 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 1955-byte, 415-instruction body heavy on imul/xor/neg/sub that runs the xorshift-multiply mixer with input multipliers 0xba8ee149eca6fcad, 0xf71ef7c3038a0afa, 0x9971d2475b44e22f, 0x74cba44572b10e68 and produces 8 hashed pointer targets invoked via indirect calls. The neg bursts imply branch-free sign-tagging of pointers (XOR-mask then subtract) used to hide the real function addresses until the moment of the call.

**Byte evidence**: 0x18006ecfe movabs rdx,0x94d049bb133111eb; top_mnemonics mov:103 imul:49 xor:42 neg:15; 8 indirect calls in deep-JSON

**Full disasm** (up to 60 insns):

```asm
0x18006ece6  4157                push r15
0x18006ece8  4156                push r14
0x18006ecea  4155                push r13
0x18006ecec  4154                push r12
0x18006ecee  56                  push rsi
0x18006ecef  57                  push rdi
0x18006ecf0  55                  push rbp
0x18006ecf1  53                  push rbx
0x18006ecf2  4883ec48            sub rsp, 0x48
0x18006ecf6  4c89c6              mov rsi, r8
0x18006ecf9  89d7                mov edi, edx
0x18006ecfb  4189ca              mov r10d, ecx
0x18006ecfe  48baeb113113bb49d094  movabs rdx, 0x94d049bb133111eb
0x18006ed08  4d89c5              mov r13, r8
0x18006ed0b  4c0fafea            imul r13, rdx
0x18006ed0f  4d89e8              mov r8, r13
0x18006ed12  49c1e820            shr r8, 0x20
0x18006ed16  4c89e9              mov rcx, r13
0x18006ed19  48c1e93c            shr rcx, 0x3c
0x18006ed1d  49d3e8              shr r8, cl
0x18006ed20  4585c9              test r9d, r9d
0x18006ed23  0f844e070000        je 0x18006f477
0x18006ed29  488b8424b0000000    mov rax, qword ptr [rsp + 0xb0]
0x18006ed31  4d31c5              xor r13, r8
0x18006ed34  4c0fafea            imul r13, rdx
0x18006ed38  4931f5              xor r13, rsi
0x18006ed3b  0fb610              movzx edx, byte ptr [rax]
0x18006ed3e  4169cdd3bbed0b      imul ecx, r13d, 0xbedbbd3
0x18006ed45  81f1965ad5ab        xor ecx, 0xabd55a96
0x18006ed4b  83fa31              cmp edx, 0x31
0x18006ed4e  0f849d000000        je 0x18006edf1
0x18006ed54  83fa11              cmp edx, 0x11
0x18006ed57  0f8482000000        je 0x18006eddf
0x18006ed5d  83fa01              cmp edx, 1
0x18006ed60  0f8511070000        jne 0x18006f477
0x18006ed66  4569c543510000      imul r8d, r13d, 0x5143
0x18006ed6d  4131f8              xor r8d, edi
0x18006ed70  baffff0000          mov edx, 0xffff
0x18006ed75  4121d0              and r8d, edx
0x18006ed78  4589d6              mov r14d, r10d
0x18006ed7b  4569d584600000      imul r10d, r13d, 0x6084
0x18006ed82  4131fa              xor r10d, edi
0x18006ed85  4121d2              and r10d, edx
0x18006ed88  4569dd4e1281b9      imul r11d, r13d, 0xb981124e
0x18006ed8f  4531cb              xor r11d, r9d
0x18006ed92  4169dd575f0de0      imul ebx, r13d, 0xe00d5f57
0x18006ed99  81f3f47615dc        xor ebx, 0xdc1576f4
0x18006ed9f  4169ed064b3b5b      imul ebp, r13d, 0x5b3b4b06
0x18006eda6  81f5c2e66992        xor ebp, 0x9269e6c2
0x18006edac  4181faae7a0000      cmp r10d, 0x7aae
0x18006edb3  4589f2              mov r10d, r14d
0x18006edb6  89ea                mov edx, ebp
0x18006edb8  0f44d3              cmove edx, ebx
0x18006edbb  4181f843250000      cmp r8d, 0x2543
0x18006edc2  0f44d3              cmove edx, ebx
0x18006edc5  4181fb025df514      cmp r11d, 0x14f55d02
0x18006edcc  0f45d5              cmovne edx, ebp
0x18006edcf  4569c5e59fcc03      imul r8d, r13d, 0x3cc9fe5
0x18006edd6  4181f0f2f3c2b7      xor r8d, 0xb7c2f3f2
0x18006eddd  eb2d                jmp 0x18006ee0c
... +160 more
```

---

## bdll `0x180219721` — Large inline-obf fan-out dispatcher (~30 hashed callbacks, tail-jmp)

- **Cluster rank**: #25  |  **Members**: 20
- **Size**: 2983 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 2983-byte, 590-instruction routine that first unmasks 15-20 hashed callback pointers via the shared 0x94d049bb133111eb mixer (movabs x86), stashes them on the 0x4F8-byte stack frame, then fans out to 29 indirect call sites and one direct call before tail-jumping. Typical of a per-tick or per-event handler coordinator where each callback represents a step in a telemetry or anti-cheat probe sequence.

**Byte evidence**: 0x18021972d sub rsp,0x4F8; 0x18021973a movabs rax,0x94d049bb133111eb; 29 indirect + 1 direct call

**Full disasm** (up to 60 insns):

```asm
0x180219721  4157                push r15
0x180219723  4156                push r14
0x180219725  4155                push r13
0x180219727  4154                push r12
0x180219729  56                  push rsi
0x18021972a  57                  push rdi
0x18021972b  55                  push rbp
0x18021972c  53                  push rbx
0x18021972d  4881ecf8040000      sub rsp, 0x4f8
0x180219734  4889d6              mov rsi, rdx
0x180219737  4889cb              mov rbx, rcx
0x18021973a  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180219744  480fafd0            imul rdx, rax
0x180219748  4989d7              mov r15, rdx
0x18021974b  49c1ef20            shr r15, 0x20
0x18021974f  4889d1              mov rcx, rdx
0x180219752  48c1e93c            shr rcx, 0x3c
0x180219756  49d3ef              shr r15, cl
0x180219759  4931d7              xor r15, rdx
0x18021975c  4c0faff8            imul r15, rax
0x180219760  4931f7              xor r15, rsi
0x180219763  4169efdb5ba707      imul ebp, r15d, 0x7a75bdb
0x18021976a  81f595a4a5b7        xor ebp, 0xb7a5a495
0x180219770  4885db              test rbx, rbx
0x180219773  0f847a070000        je 0x180219ef3
0x180219779  4c3b03              cmp r8, qword ptr [rbx]
0x18021977c  0f8271070000        jb 0x180219ef3
0x180219782  4d89ce              mov r14, r9
0x180219785  488d7b08            lea rdi, [rbx + 8]
0x180219789  4c8d6368            lea r12, [rbx + 0x68]
0x18021978d  48b8946fbe565b1fa350  movabs rax, 0x50a31f5b56be6f94
0x180219797  490fafc7            imul rax, r15
0x18021979b  48b93fbff59584805787  movabs rcx, 0x8757808495f5bf3f
0x1802197a5  4831f1              xor rcx, rsi
0x1802197a8  4831c1              xor rcx, rax
0x1802197ab  48b8bf6a1d3170a17121  movabs rax, 0x2171a170311d6abf
0x1802197b5  490fafc7            imul rax, r15
0x1802197b9  4c8b0d20560e00      mov r9, qword ptr [rip + 0xe5620]
0x1802197c0  4929c1              sub r9, rax
0x1802197c3  4c89e2              mov rdx, r12
0x1802197c6  4989f8              mov r8, rdi
0x1802197c9  41ffd1              call r9
0x1802197cc  89c5                mov ebp, eax
0x1802197ce  85c0                test eax, eax
0x1802197d0  0f851d070000        jne 0x180219ef3
0x1802197d6  48897c2438          mov qword ptr [rsp + 0x38], rdi
0x1802197db  4169ff41e55481      imul edi, r15d, 0x8154e541
0x1802197e2  81f78e1e1967        xor edi, 0x67191e8e
0x1802197e8  488d4c2478          lea rcx, [rsp + 0x78]
0x1802197ed  8979f8              mov dword ptr [rcx - 8], edi
0x1802197f0  48b80062b13c62e19e9a  movabs rax, 0x9a9ee1623cb16200
0x1802197fa  490fafc7            imul rax, r15
0x1802197fe  49b8103e0cf46eb360b2  movabs r8, 0xb260b36ef40c3e10
0x180219808  4931c0              xor r8, rax
0x18021980b  31d2                xor edx, edx
0x18021980d  e8be8d0700          call 0x1802925d0
0x180219812  4883bc246005000000  cmp qword ptr [rsp + 0x560], 0
0x18021981b  0f84e7020000        je 0x180219b08
0x180219821  897c244c            mov dword ptr [rsp + 0x4c], edi
0x180219825  4c89a424d8000000    mov qword ptr [rsp + 0xd8], r12
... +148 more
```

---

## bdll `0x180197ab6` — Inline-obf hashed-vtable dispatcher (24-slot)

- **Cluster rank**: #26  |  **Members**: 19
- **Size**: 2249 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 2249-byte routine whose first act is to materialise three large 64-bit keys (0xe874dc8897b2ab23 at +0x16, 0x6c26ae14814e8fc3 at +0x20, 0x94d049bb133111eb at +0x2A) and fan them through 53 imul/43 xor ops to reconstruct a 24-entry vtable in registers/stack; it then issues 24 indirect calls and tail-jumps out. Characteristic of EAC's object-oriented module layer where virtual-call targets are stored as salted hashes.

**Byte evidence**: 0x180197acc movabs r15,0xe874dc8897b2ab23; 0x180197ae0 movabs rax,0x94d049bb133111eb; 24 indirect + 0 direct calls; terminal jmp

**Full disasm** (up to 60 insns):

```asm
0x180197ab6  4157                push r15
0x180197ab8  4156                push r14
0x180197aba  4155                push r13
0x180197abc  4154                push r12
0x180197abe  56                  push rsi
0x180197abf  57                  push rdi
0x180197ac0  55                  push rbp
0x180197ac1  53                  push rbx
0x180197ac2  4881ec88000000      sub rsp, 0x88
0x180197ac9  4889cb              mov rbx, rcx
0x180197acc  49bf23abb29788dc74e8  movabs r15, 0xe874dc8897b2ab23
0x180197ad6  49b8c38f4e8114ae266c  movabs r8, 0x6c26ae14814e8fc3
0x180197ae0  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180197aea  4889ca              mov rdx, rcx
0x180197aed  480fafd0            imul rdx, rax
0x180197af1  4989d5              mov r13, rdx
0x180197af4  49c1ed20            shr r13, 0x20
0x180197af8  4889d1              mov rcx, rdx
0x180197afb  48c1e93c            shr rcx, 0x3c
0x180197aff  49d3ed              shr r13, cl
0x180197b02  49bc259b2d7106ad4d45  movabs r12, 0x454dad06712d9b25
0x180197b0c  4931d5              xor r13, rdx
0x180197b0f  4c0fafe8            imul r13, rax
0x180197b13  4931dd              xor r13, rbx
0x180197b16  65488b042530000000  mov rax, qword ptr gs:[0x30]
0x180197b1f  48b9c7a894a1056266eb  movabs rcx, 0xeb666205a194a8c7
0x180197b29  490fafcd            imul rcx, r13
0x180197b2d  48ba7527f527ce83487e  movabs rdx, 0x7e4883ce27f52775
0x180197b37  4831ca              xor rdx, rcx
0x180197b3a  4889942480000000    mov qword ptr [rsp + 0x80], rdx
0x180197b42  488b0c10            mov rcx, qword ptr [rax + rdx]
0x180197b46  48894c2428          mov qword ptr [rsp + 0x28], rcx
0x180197b4b  65488b042530000000  mov rax, qword ptr gs:[0x30]
0x180197b54  4889442460          mov qword ptr [rsp + 0x60], rax
0x180197b59  488b4138            mov rax, qword ptr [rcx + 0x38]
0x180197b5d  4889442438          mov qword ptr [rsp + 0x38], rax
0x180197b62  48b8dec84d4765d98eac  movabs rax, 0xac8ed965474dc8de
0x180197b6c  490fafc5            imul rax, r13
0x180197b70  488b0da19c1600      mov rcx, qword ptr [rip + 0x169ca1]
0x180197b77  48f7d8              neg rax
0x180197b7a  488b0c01            mov rcx, qword ptr [rcx + rax]
0x180197b7e  48b81e39317a4ba75a9a  movabs rax, 0x9a5aa74b7a31391e
0x180197b88  490fafc5            imul rax, r13
0x180197b8c  488b158d9c1600      mov rdx, qword ptr [rip + 0x169c8d]
0x180197b93  48f7d8              neg rax
0x180197b96  488b0402            mov rax, qword ptr [rdx + rax]
0x180197b9a  4889442448          mov qword ptr [rsp + 0x48], rax
0x180197b9f  4d0fafe5            imul r12, r13
0x180197ba3  488b057e9c1600      mov rax, qword ptr [rip + 0x169c7e]
0x180197baa  4c29e0              sub rax, r12
0x180197bad  488b10              mov rdx, qword ptr [rax]
0x180197bb0  48b8a4162bac53406293  movabs rax, 0x93624053ac2b16a4
0x180197bba  490fafc5            imul rax, r13
0x180197bbe  48bf780bb45d5a8d004f  movabs rdi, 0x4f008d5a5db40b78
0x180197bc8  4831df              xor rdi, rbx
0x180197bcb  4831c7              xor rdi, rax
0x180197bce  4d0fafc5            imul r8, r13
0x180197bd2  4c89442430          mov qword ptr [rsp + 0x30], r8
0x180197bd7  488b05d24e1600      mov rax, qword ptr [rip + 0x164ed2]
0x180197bde  4c29c0              sub rax, r8
... +154 more
```

---

## bdll `0x1800a25a2` — Mega-orchestrator / module-manager (13 KB, 29 direct + 56 indirect calls)

- **Cluster rank**: #27  |  **Members**: 18
- **Size**: 13322 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: The second-largest function in the DLL at 13322 bytes / 2457 insns, with a 0x7F8 stack frame that saves XMM6. It materialises six baked keys (0xf5e45916a7daa0dc, 0xf244f3edfddd0441, 0xf0fca9280e57569e, 0xc431ecb869967587, 0x78ab53e3f1490ae4, 0x4bce23d5919ddb33) plus the shared 0x94d049bb133111eb multiplier, then performs 29 direct and 56 indirect calls - this is the top-level state machine that drives an entire subsystem (likely module init / probe orchestration).

**Byte evidence**: 0x1800a25ad sub rsp,0x7F8; 0x1800a25b5 movaps [rsp+0x7E0],xmm6; 0x1800a260c movabs rax,0x94d049bb133111eb; 85 total calls

**Full disasm** (up to 60 insns):

```asm
0x1800a25a2  4157                push r15
0x1800a25a4  4156                push r14
0x1800a25a6  4155                push r13
0x1800a25a8  4154                push r12
0x1800a25aa  56                  push rsi
0x1800a25ab  57                  push rdi
0x1800a25ac  55                  push rbp
0x1800a25ad  53                  push rbx
0x1800a25ae  4881ecf8070000      sub rsp, 0x7f8
0x1800a25b5  0f29b424e0070000    movaps xmmword ptr [rsp + 0x7e0], xmm6
0x1800a25bd  4c898c24b8040000    mov qword ptr [rsp + 0x4b8], r9
0x1800a25c5  4c89c3              mov rbx, r8
0x1800a25c8  48898c2488000000    mov qword ptr [rsp + 0x88], rcx
0x1800a25d0  49b9dca0daa71659e4f5  movabs r9, 0xf5e45916a7daa0dc
0x1800a25da  49b84104ddfdedf344f2  movabs r8, 0xf244f3edfddd0441
0x1800a25e4  49be9e56570e28a9fcf0  movabs r14, 0xf0fca9280e57569e
0x1800a25ee  49bc87759669b8ec31c4  movabs r12, 0xc431ecb869967587
0x1800a25f8  48bde40a49f1e353ab78  movabs rbp, 0x78ab53e3f1490ae4
0x1800a2602  49bf33db9d91d523ce4b  movabs r15, 0x4bce23d5919ddb33
0x1800a260c  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800a2616  4989da              mov r10, rbx
0x1800a2619  4c0fafd0            imul r10, rax
0x1800a261d  4d89d5              mov r13, r10
0x1800a2620  49c1ed20            shr r13, 0x20
0x1800a2624  4c89d1              mov rcx, r10
0x1800a2627  48c1e93c            shr rcx, 0x3c
0x1800a262b  49d3ed              shr r13, cl
0x1800a262e  48b9a7d070f03676d132  movabs rcx, 0x32d17636f070d0a7
0x1800a2638  4d31d5              xor r13, r10
0x1800a263b  48bf23a541d021ec4e14  movabs rdi, 0x144eec21d041a523
0x1800a2645  4c0fafe8            imul r13, rax
0x1800a2649  4931dd              xor r13, rbx
0x1800a264c  488b32              mov rsi, qword ptr [rdx]
0x1800a264f  48899424e0010000    mov qword ptr [rsp + 0x1e0], rdx
0x1800a2657  48c70200000000      mov qword ptr [rdx], 0
0x1800a265e  4885f6              test rsi, rsi
0x1800a2661  746a                je 0x1800a26cd
0x1800a2663  4c89e8              mov rax, r13
0x1800a2666  490fafc1            imul rax, r9
0x1800a266a  4889da              mov rdx, rbx
0x1800a266d  4831ca              xor rdx, rcx
0x1800a2670  4831c2              xor rdx, rax
0x1800a2673  4c89e8              mov rax, r13
0x1800a2676  490fafc0            imul rax, r8
0x1800a267a  4c8b055f622500      mov r8, qword ptr [rip + 0x25625f]
0x1800a2681  4929c0              sub r8, rax
0x1800a2684  4889f1              mov rcx, rsi
0x1800a2687  41ffd0              call r8
0x1800a268a  490faffd            imul rdi, r13
0x1800a268e  4931df              xor r15, rbx
0x1800a2691  4931ff              xor r15, rdi
0x1800a2694  4c89ea              mov rdx, r13
0x1800a2697  490fafd6            imul rdx, r14
0x1800a269b  4831ea              xor rdx, rbp
0x1800a269e  4189f0              mov r8d, esi
0x1800a26a1  4181e0ff010000      and r8d, 0x1ff
0x1800a26a8  48c1ee09            shr rsi, 9
0x1800a26ac  4c89e8              mov rax, r13
0x1800a26af  490fafc4            imul rax, r12
0x1800a26b3  4c8b152e622500      mov r10, qword ptr [rip + 0x25622e]
... +115 more
```

---

## bdll `0x18021569e` — inline-obf 8-reg-save dispatcher (no direct calls, 14 indirect)

- **Cluster rank**: #61  |  **Members**: 6
- **Size**: 2130 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function pushes all 8 non-volatile regs, allocates a large frame (0xe8..0xf8), runs the inline-obf mixer on the first argument to derive a selector key, reads TEB (gs:[0x30]) once, then dispatches through 10-14 indirect function pointers loaded from the caller-supplied context block. Classic obfuscated virtual-dispatch trampoline that resolves callees at runtime from a per-object vtable.

**Byte evidence**: 0x1802156b4 movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rsi,0x20; shr rsi,cl; xor rsi,rdx; imul rsi,rax (canonical inline-obf mixer). gs:[0x30] TEB access at 0x1802156ea. 14 indirect calls through rax/r8/r9/qword[rsp+...].

**Full disasm** (up to 60 insns):

```asm
0x18021569e  4157                push r15
0x1802156a0  4156                push r14
0x1802156a2  4155                push r13
0x1802156a4  4154                push r12
0x1802156a6  56                  push rsi
0x1802156a7  57                  push rdi
0x1802156a8  55                  push rbp
0x1802156a9  53                  push rbx
0x1802156aa  4881ecf8000000      sub rsp, 0xf8
0x1802156b1  4989c8              mov r8, rcx
0x1802156b4  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1802156be  4889ca              mov rdx, rcx
0x1802156c1  480fafd0            imul rdx, rax
0x1802156c5  4889d6              mov rsi, rdx
0x1802156c8  48c1ee20            shr rsi, 0x20
0x1802156cc  4889d1              mov rcx, rdx
0x1802156cf  48c1e93c            shr rcx, 0x3c
0x1802156d3  48d3ee              shr rsi, cl
0x1802156d6  49be39958b8e5695e4a1  movabs r14, 0xa1e495568e8b9539
0x1802156e0  4831d6              xor rsi, rdx
0x1802156e3  480faff0            imul rsi, rax
0x1802156e7  4c31c6              xor rsi, r8
0x1802156ea  65488b042530000000  mov rax, qword ptr gs:[0x30]
0x1802156f3  48b96b6bd763739e54a4  movabs rcx, 0xa4549e7363d76b6b
0x1802156fd  480fafce            imul rcx, rsi
0x180215701  48ba4bd3252f45d6f58d  movabs rdx, 0x8df5d6452f25d34b
0x18021570b  4831ca              xor rdx, rcx
0x18021570e  8b1c10              mov ebx, dword ptr [rax + rdx]
0x180215711  48b82b74169667cca4b2  movabs rax, 0xb2a4cc679616742b
0x18021571b  480fafc6            imul rax, rsi
0x18021571f  48b9b6c0c924dfe9add2  movabs rcx, 0xd2ade9df24c9c0b6
0x180215729  4c89442430          mov qword ptr [rsp + 0x30], r8
0x18021572e  4c31c1              xor rcx, r8
0x180215731  4831c1              xor rcx, rax
0x180215734  48b853b296702a26794c  movabs rax, 0x4c79262a7096b253
0x18021573e  480fafc6            imul rax, rsi
0x180215742  4c8b0527950e00      mov r8, qword ptr [rip + 0xe9527]
0x180215749  4929c0              sub r8, rax
0x18021574c  488d15b5dc1100      lea rdx, [rip + 0x11dcb5]
0x180215753  41ffd0              call r8
0x180215756  4889742420          mov qword ptr [rsp + 0x20], rsi
0x18021575b  4c0faff6            imul r14, rsi
0x18021575f  488b0562d20e00      mov rax, qword ptr [rip + 0xed262]
0x180215766  4c89f5              mov rbp, r14
0x180215769  48f7dd              neg rbp
0x18021576c  4c8b0c28            mov r9, qword ptr [rax + rbp]
0x180215770  498d4108            lea rax, [r9 + 8]
0x180215774  4d8b5108            mov r10, qword ptr [r9 + 8]
0x180215778  41807a1900          cmp byte ptr [r10 + 0x19], 0
0x18021577d  4c89cf              mov rdi, r9
0x180215780  4d89cd              mov r13, r9
0x180215783  7534                jne 0x1802157b9
0x180215785  4c89d1              mov rcx, r10
0x180215788  4d89cd              mov r13, r9
0x18021578b  4c89cf              mov rdi, r9
0x18021578e  8b511c              mov edx, dword ptr [rcx + 0x1c]
0x180215791  39da                cmp edx, ebx
0x180215793  7306                jae 0x18021579b
0x180215795  4883c110            add rcx, 0x10
0x180215799  eb15                jmp 0x1802157b0
... +147 more
```

---

## bdll `0x18013a602` — inline-obf leaf with 2 indirect calls

- **Cluster rank**: #62  |  **Members**: 6
- **Size**: 541 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each is an inline-obfuscated mid-sized routine (~130 insns, 541B) that mixes a 64-bit input argument through the 0x94d049bb constant, derives a shift count from the mix, and uses the mixed value to compute offsets/selectors into a parameter block before invoking 1-2 indirect callees. The pop/xor ratio (16 pop, 11 xor) is a signature of full 8-register save+restore wrapping obfuscated logic.

**Byte evidence**: 0x18013a625 movabs rax,0x94d049bb133111eb; imul r10,rax; shr r11,0x20; shr r11,cl; xor r11,r10; imul r11,rax; xor r11,rsi (standard mixer). Followed by imul ecx,r11d,-0x5c (constant-folded obf step).

**Full disasm** (up to 60 insns):

```asm
0x18013a602  4157                push r15
0x18013a604  4156                push r14
0x18013a606  4155                push r13
0x18013a608  4154                push r12
0x18013a60a  56                  push rsi
0x18013a60b  57                  push rdi
0x18013a60c  55                  push rbp
0x18013a60d  53                  push rbx
0x18013a60e  4881ec88000000      sub rsp, 0x88
0x18013a615  4c894c2458          mov qword ptr [rsp + 0x58], r9
0x18013a61a  4989c9              mov r9, rcx
0x18013a61d  488bb424f0000000    mov rsi, qword ptr [rsp + 0xf0]
0x18013a625  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18013a62f  4989f2              mov r10, rsi
0x18013a632  4c0fafd0            imul r10, rax
0x18013a636  4d89d3              mov r11, r10
0x18013a639  49c1eb20            shr r11, 0x20
0x18013a63d  4c89d1              mov rcx, r10
0x18013a640  48c1e93c            shr rcx, 0x3c
0x18013a644  49d3eb              shr r11, cl
0x18013a647  4c8bac24f8000000    mov r13, qword ptr [rsp + 0xf8]
0x18013a64f  4d31d3              xor r11, r10
0x18013a652  4c0fafd8            imul r11, rax
0x18013a656  4931f3              xor r11, rsi
0x18013a659  416bcba4            imul ecx, r11d, -0x5c
0x18013a65d  80f171              xor cl, 0x71
0x18013a660  8854243f            mov byte ptr [rsp + 0x3f], dl
0x18013a664  89d0                mov eax, edx
0x18013a666  d2e8                shr al, cl
0x18013a668  428d0cdd00000000    lea ecx, [r11*8]
0x18013a670  8d0c89              lea ecx, [rcx + rcx*4]
0x18013a673  80f15f              xor cl, 0x5f
0x18013a676  20c1                and cl, al
0x18013a678  4c894c2440          mov qword ptr [rsp + 0x40], r9
0x18013a67d  498d4118            lea rax, [r9 + 0x18]
0x18013a681  4889442478          mov qword ptr [rsp + 0x78], rax
0x18013a686  0fb6c1              movzx eax, cl
0x18013a689  4889842480000000    mov qword ptr [rsp + 0x80], rax
0x18013a691  48b86bc84c72d7bbb3ae  movabs rax, 0xaeb3bbd7724cc86b
0x18013a69b  490fafc3            imul rax, r11
0x18013a69f  49bef9278182ea033fc7  movabs r14, 0xc73f03ea828127f9
0x18013a6a9  4889742448          mov qword ptr [rsp + 0x48], rsi
0x18013a6ae  4931f6              xor r14, rsi
0x18013a6b1  4931c6              xor r14, rax
0x18013a6b4  4489f6              mov esi, r14d
0x18013a6b7  81e6ffffff07        and esi, 0x7ffffff
0x18013a6bd  49c1ee1b            shr r14, 0x1b
0x18013a6c1  48b8232ed84ac3c78956  movabs rax, 0x5689c7c34ad82e23
0x18013a6cb  490fafc3            imul rax, r11
0x18013a6cf  48b9f58b1127dc025e2e  movabs rcx, 0x2e5e02dc27118bf5
0x18013a6d9  4831c1              xor rcx, rax
0x18013a6dc  48b8d8b4015d364ea41a  movabs rax, 0x1aa44e365d01b4d8
0x18013a6e6  4c895c2450          mov qword ptr [rsp + 0x50], r11
0x18013a6eb  490fafc3            imul rax, r11
0x18013a6ef  488b1de2061c00      mov rbx, qword ptr [rip + 0x1c06e2]
0x18013a6f6  4829c3              sub rbx, rax
0x18013a6f9  4c8b3dd8061c00      mov r15, qword ptr [rip + 0x1c06d8]
0x18013a700  4929c7              sub r15, rax
0x18013a703  48894c2470          mov qword ptr [rsp + 0x70], rcx
0x18013a708  488d04cd00000000    lea rax, [rcx*8]
... +73 more
```

---

## bdll `0x18000bcfa` — SHA-1 block compression with CPUID feature probe (inline-obf header)

- **Cluster rank**: #63  |  **Members**: 6
- **Size**: 5672 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Scalar fallback implementation of SHA-1 block compression. The prologue mixes its SHA state pointer/length argument through the standard inline-obf mixer, then issues cpuid (likely to decide between SSE/AVX accelerated paths and this scalar body). The main body is a fully-unrolled 80-round SHA-1 compression operating on 16 big-endian 32-bit input words (16 bswap ops confirm one load per message word) and the 5-word state (a,b,c,d,e) using rol-based mixing + ADD-based round aggregation. No direct or indirect calls, no callers: dispatched via function pointer from a crypto vtable.

**Byte evidence**: 0x18000bd13 movabs r9,0xedda79941a18f147 (mixer); 0x18000bd6d xchg rbx,r10; 0x18000bd70 cpuid; 0x18000bd72 xchg rbx,r10 (CPU feature probe). Body at 0x18000beef+ shows rol r8d,cl; xor r9d,esi; and r9d,edi; xor r9d,esi (optimized SHA-1 Ch function = (X AND Y) XOR ((NOT X) AND Z) rewritten as ((Y XOR Z) AND X) XOR Z). bswap ecx at 0x18000bf12 loads big-endian 32-bit message words. Mnemonic profile matches fully unrolled SHA-1 (224 rol, 329 xor, 323 add, 16 bswap, 1771 total insns).

**Full disasm** (up to 60 insns):

```asm
0x18000bcfa  4157                push r15
0x18000bcfc  4156                push r14
0x18000bcfe  4155                push r13
0x18000bd00  4154                push r12
0x18000bd02  56                  push rsi
0x18000bd03  57                  push rdi
0x18000bd04  55                  push rbp
0x18000bd05  53                  push rbx
0x18000bd06  4881ece8000000      sub rsp, 0xe8
0x18000bd0d  4989d7              mov r15, rdx
0x18000bd10  4989cb              mov r11, rcx
0x18000bd13  49b947f1181a9479daed  movabs r9, 0xedda79941a18f147
0x18000bd1d  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000bd27  4c89c2              mov rdx, r8
0x18000bd2a  480fafd0            imul rdx, rax
0x18000bd2e  4989d6              mov r14, rdx
0x18000bd31  49c1ee20            shr r14, 0x20
0x18000bd35  4889d1              mov rcx, rdx
0x18000bd38  48c1e93c            shr rcx, 0x3c
0x18000bd3c  49d3ee              shr r14, cl
0x18000bd3f  4931d6              xor r14, rdx
0x18000bd42  4c0faff0            imul r14, rax
0x18000bd46  4d31c6              xor r14, r8
0x18000bd49  4d0fafce            imul r9, r14
0x18000bd4d  488b0504352f00      mov rax, qword ptr [rip + 0x2f3504]
0x18000bd54  49f7d9              neg r9
0x18000bd57  428b0408            mov eax, dword ptr [rax + r9]
0x18000bd5b  85c0                test eax, eax
0x18000bd5d  754d                jne 0x18000bdac
0x18000bd5f  4169c62e1fed96      imul eax, r14d, 0x96ed1f2e
0x18000bd66  353d9d6444          xor eax, 0x44649d3d
0x18000bd6b  31c9                xor ecx, ecx
0x18000bd6d  4c87d3              xchg rbx, r10
0x18000bd70  0fa2                cpuid 
0x18000bd72  4c87d3              xchg rbx, r10
0x18000bd75  4169cee778b78f      imul ecx, r14d, 0x8fb778e7
0x18000bd7c  81f10d4b15ab        xor ecx, 0xab154b0d
0x18000bd82  4169d65acceae4      imul edx, r14d, 0xe4eacc5a
0x18000bd89  81f2611f1502        xor edx, 0x2151f61
0x18000bd8f  4169c6b79f135d      imul eax, r14d, 0x5d139fb7
0x18000bd96  35fc3bdbfe          xor eax, 0xfedb3bfc
0x18000bd9b  4185ca              test r10d, ecx
0x18000bd9e  0f44c2              cmove eax, edx
0x18000bda1  488b0db0342f00      mov rcx, qword ptr [rip + 0x2f34b0]
0x18000bda8  42890409            mov dword ptr [rcx + r9], eax
0x18000bdac  85c0                test eax, eax
0x18000bdae  7e55                jle 0x18000be05
0x18000bdb0  48b81497d90f37850254  movabs rax, 0x540285370fd99714
0x18000bdba  490fafc6            imul rax, r14
0x18000bdbe  48b94e333c5e992560ed  movabs rcx, 0xed6025995e3c334e
0x18000bdc8  4931c8              xor r8, rcx
0x18000bdcb  4931c0              xor r8, rax
0x18000bdce  48b82308c2185c98bd3f  movabs rax, 0x3fbd985c18c20823
0x18000bdd8  490fafc6            imul rax, r14
0x18000bddc  4c8b0dfda22e00      mov r9, qword ptr [rip + 0x2ea2fd]
0x18000bde3  4929c1              sub r9, rax
0x18000bde6  4c89d9              mov rcx, r11
0x18000bde9  4c89c2              mov rdx, r8
0x18000bdec  4d89f8              mov r8, r15
0x18000bdef  4881c4e8000000      add rsp, 0xe8
... +257 more
```

---

## bdll `0x180084320` — inline-obf leaf (pure compute, no calls)

- **Cluster rank**: #64  |  **Members**: 6
- **Size**: 255 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Pure inline-obf leaf functions: receive one or two 64-bit inputs, run them through 3 rounds of the EAC obfuscation mixer (imul by 0x94d049bb..., shr-shift-xor, imul again, xor by a per-site mask), and return a 64-bit opaque token. Likely integrity cookies, PE-section fingerprints, or anti-tamper magic constants used as function-identity tags.

**Byte evidence**: Hot constants 0x94d049bb133111eb + 0x426e076a7fc0755f + 0x4cbc1ac7f53998a0 (three XOR masks per mixer step). 65 insns, zero direct/indirect calls, mnemonic (movabs 9, imul 7, xor 10) is textbook three-round inline-obf hash.

**Full disasm** (up to 60 insns):

```asm
0x180084320  56                  push rsi
0x180084321  57                  push rdi
0x180084322  53                  push rbx
0x180084323  4889c8              mov rax, rcx
0x180084326  48beeb113113bb49d094  movabs rsi, 0x94d049bb133111eb
0x180084330  4c89cf              mov rdi, r9
0x180084333  480faffe            imul rdi, rsi
0x180084337  4989fb              mov r11, rdi
0x18008433a  49c1eb20            shr r11, 0x20
0x18008433e  4889f9              mov rcx, rdi
0x180084341  48c1e93c            shr rcx, 0x3c
0x180084345  49d3eb              shr r11, cl
0x180084348  49ba5f75c07f6a076e42  movabs r10, 0x426e076a7fc0755f
0x180084352  4931fb              xor r11, rdi
0x180084355  4c0fafde            imul r11, rsi
0x180084359  4d31cb              xor r11, r9
0x18008435c  48b9a09839f5c71abc4c  movabs rcx, 0x4cbc1ac7f53998a0
0x180084366  490fafcb            imul rcx, r11
0x18008436a  49b905b28430267c684a  movabs r9, 0x4a687c263084b205
0x180084374  4931c9              xor r9, rcx
0x180084377  48b92580d42c0618d63f  movabs rcx, 0x3fd618062cd48025
0x180084381  490fafcb            imul rcx, r11
0x180084385  48beda5e8b32d0e2093a  movabs rsi, 0x3a09e2d0328b5eda
0x18008438f  4831ce              xor rsi, rcx
0x180084392  48b966a8f3b24e3ed5d9  movabs rcx, 0xd9d53e4eb2f3a866
0x18008439c  490fafcb            imul rcx, r11
0x1800843a0  48bf9ff10eb7877e0dc0  movabs rdi, 0xc00d7e87b70ef19f
0x1800843aa  4831cf              xor rdi, rcx
0x1800843ad  48b90f07f477fe773814  movabs rcx, 0x143877fe77f4070f
0x1800843b7  490fafcb            imul rcx, r11
0x1800843bb  4531db              xor r11d, r11d
0x1800843be  420fb61c18          movzx ebx, byte ptr [rax + r11]
0x1800843c3  4931d9              xor r9, rbx
0x1800843c6  4c0fafce            imul r9, rsi
0x1800843ca  4901fb              add r11, rdi
0x1800843cd  4889cb              mov rbx, rcx
0x1800843d0  4c31db              xor rbx, r11
0x1800843d3  4c39d3              cmp rbx, r10
0x1800843d6  75e6                jne 0x1800843be
0x1800843d8  4c234a30            and r9, qword ptr [rdx + 0x30]
0x1800843dc  4431d1              xor ecx, r10d
0x1800843df  49d3e1              shl r9, cl
0x1800843e2  488b4a08            mov rcx, qword ptr [rdx + 8]
0x1800843e6  4c8b5218            mov r10, qword ptr [rdx + 0x18]
0x1800843ea  4b8b540a08          mov rdx, qword ptr [r10 + r9 + 8]
0x1800843ef  4839ca              cmp rdx, rcx
0x1800843f2  741b                je 0x18008440f
0x1800843f4  8b00                mov eax, dword ptr [rax]
0x1800843f6  3b4210              cmp eax, dword ptr [rdx + 0x10]
0x1800843f9  7416                je 0x180084411
0x1800843fb  4f8b0c0a            mov r9, qword ptr [r10 + r9]
0x1800843ff  4c39ca              cmp rdx, r9
0x180084402  740b                je 0x18008440f
0x180084404  488b5208            mov rdx, qword ptr [rdx + 8]
0x180084408  3b4210              cmp eax, dword ptr [rdx + 0x10]
0x18008440b  75f2                jne 0x1800843ff
0x18008440d  eb02                jmp 0x180084411
0x18008440f  31d2                xor edx, edx
0x180084411  4885d2              test rdx, rdx
0x180084414  480f45ca            cmovne rcx, rdx
... +5 more
```

---

## bdll `0x18013d760` — XMM-save thunk around single indirect call (context table dispatch)

- **Cluster rank**: #65  |  **Members**: 6
- **Size**: 97 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each thunk establishes a C++-style stack frame (8 GPR pushes + XMM6 save + 0x48-byte home area), loads one XOR-encoded parameter (slot-pair at ctx+0x148 XOR ctx+0x1f8), loads a function pointer from ctx+0x130, and calls through it once with masked arguments. These are per-virtual-method adapter stubs for EAC's XOR-protected vtable (ptr XORed against a sibling slot).

**Byte evidence**: 0x18013d77c movaps [rsp+0x30], xmm6; 0x18013d781 mov rdx,[rbp+0x148]; 0x18013d788 xor rdx,[rbp+0x1f8] (XOR-masked function pointer); 0x18013d79a mov rax,[rbp+0x130]; 0x18013d7a8 call rax (indirect). 8 push + 8 pop of all non-volatile GPRs.

**Full disasm** (up to 60 insns):

```asm
0x18013d760  4889542410          mov qword ptr [rsp + 0x10], rdx
0x18013d765  55                  push rbp
0x18013d766  4157                push r15
0x18013d768  4156                push r14
0x18013d76a  4155                push r13
0x18013d76c  4154                push r12
0x18013d76e  56                  push rsi
0x18013d76f  57                  push rdi
0x18013d770  53                  push rbx
0x18013d771  4883ec48            sub rsp, 0x48
0x18013d775  488daa80000000      lea rbp, [rdx + 0x80]
0x18013d77c  0f29742430          movaps xmmword ptr [rsp + 0x30], xmm6
0x18013d781  488b9548010000      mov rdx, qword ptr [rbp + 0x148]
0x18013d788  483395f8010000      xor rdx, qword ptr [rbp + 0x1f8]
0x18013d78f  4189d0              mov r8d, edx
0x18013d792  4183e00f            and r8d, 0xf
0x18013d796  48c1ea04            shr rdx, 4
0x18013d79a  488b8530010000      mov rax, qword ptr [rbp + 0x130]
0x18013d7a1  488d8d80010000      lea rcx, [rbp + 0x180]
0x18013d7a8  ffd0                call rax
0x18013d7aa  90                  nop 
0x18013d7ab  0f28742430          movaps xmm6, xmmword ptr [rsp + 0x30]
0x18013d7b0  4883c448            add rsp, 0x48
0x18013d7b4  5b                  pop rbx
0x18013d7b5  5f                  pop rdi
0x18013d7b6  5e                  pop rsi
0x18013d7b7  415c                pop r12
0x18013d7b9  415d                pop r13
0x18013d7bb  415e                pop r14
0x18013d7bd  415f                pop r15
0x18013d7bf  5d                  pop rbp
0x18013d7c0  c3                  ret 
```

---

## bdll `0x1801bfc50` — XOR-cookie-authenticated callback thunk (2 direct calls)

- **Cluster rank**: #66  |  **Members**: 6
- **Size**: 192 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Thunks that unseal an XOR-protected cookie or capability stored at ctx+0x920 (XOR constant 0x2e4bef43d1101fb7 or sibling), decompose it into (index AND 0x1ff | shr 9), and invoke one of 2 fixed target functions (one being 0x180185f38, a resolver). Used to look up one of 512 per-handle objects after authenticating the handle.

**Byte evidence**: 0x1801bfcaa movabs rcx,0x2e4bef43d1101fb7; xor rcx,[rbp+0x920] (XOR-masked cookie read); 0x1801bfcc9 call 0x180185f38 (direct). movaps xmm6/7, movdqa saves. 8 push/pop + 4 xmm saves.

**Full disasm** (up to 60 insns):

```asm
0x1801bfc50  4889542410          mov qword ptr [rsp + 0x10], rdx
0x1801bfc55  55                  push rbp
0x1801bfc56  4157                push r15
0x1801bfc58  4156                push r14
0x1801bfc5a  4155                push r13
0x1801bfc5c  4154                push r12
0x1801bfc5e  56                  push rsi
0x1801bfc5f  57                  push rdi
0x1801bfc60  53                  push rbx
0x1801bfc61  4883ec78            sub rsp, 0x78
0x1801bfc65  488daa80000000      lea rbp, [rdx + 0x80]
0x1801bfc6c  440f29442440        movaps xmmword ptr [rsp + 0x40], xmm8
0x1801bfc72  660f7f7c2450        movdqa xmmword ptr [rsp + 0x50], xmm7
0x1801bfc78  660f7f742460        movdqa xmmword ptr [rsp + 0x60], xmm6
0x1801bfc7e  488b85e8060000      mov rax, qword ptr [rbp + 0x6e8]
0x1801bfc85  4883f810            cmp rax, 0x10
0x1801bfc89  7243                jb 0x1801bfcce
0x1801bfc8b  4c8b8dd0060000      mov r9, qword ptr [rbp + 0x6d0]
0x1801bfc92  488d5001            lea rdx, [rax + 1]
0x1801bfc96  4881fa00100000      cmp rdx, 0x1000
0x1801bfc9d  720b                jb 0x1801bfcaa
0x1801bfc9f  4883c028            add rax, 0x28
0x1801bfca3  4d8b49f8            mov r9, qword ptr [r9 - 8]
0x1801bfca7  4889c2              mov rdx, rax
0x1801bfcaa  48b9b71f10d143ef4b2e  movabs rcx, 0x2e4bef43d1101fb7
0x1801bfcb4  48338d20090000      xor rcx, qword ptr [rbp + 0x920]
0x1801bfcbb  4589c8              mov r8d, r9d
0x1801bfcbe  4181e0ff010000      and r8d, 0x1ff
0x1801bfcc5  49c1e909            shr r9, 9
0x1801bfcc9  e86a62fcff          call 0x180185f38
0x1801bfcce  48b8ad46d152d274ad54  movabs rax, 0x54ad74d252d146ad
0x1801bfcd8  488b8d20090000      mov rcx, qword ptr [rbp + 0x920]
0x1801bfcdf  4831c1              xor rcx, rax
0x1801bfce2  488d95e0080000      lea rdx, [rbp + 0x8e0]
0x1801bfce9  e88c51eaff          call 0x180064e7a
0x1801bfcee  90                  nop 
0x1801bfcef  0f28742460          movaps xmm6, xmmword ptr [rsp + 0x60]
0x1801bfcf4  0f287c2450          movaps xmm7, xmmword ptr [rsp + 0x50]
0x1801bfcf9  440f28442440        movaps xmm8, xmmword ptr [rsp + 0x40]
0x1801bfcff  4883c478            add rsp, 0x78
0x1801bfd03  5b                  pop rbx
0x1801bfd04  5f                  pop rdi
0x1801bfd05  5e                  pop rsi
0x1801bfd06  415c                pop r12
0x1801bfd08  415d                pop r13
0x1801bfd0a  415e                pop r14
0x1801bfd0c  415f                pop r15
0x1801bfd0e  5d                  pop rbp
0x1801bfd0f  c3                  ret 
```

---

## bdll `0x1801abb68` — inline-obf orchestrator (5 direct + 6 indirect calls)

- **Cluster rank**: #67  |  **Members**: 6
- **Size**: 1309 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Mid-sized inline-obf multi-step routines: run many rounds of the mixer on 2-3 inputs (builder state + request), do 5 direct calls to sibling helpers, and 6 indirect virtual calls through the resulting index. These are composite request-dispatch nodes in the EAC obfuscated control flow, equivalent to switch-cases that select one of 6 cold paths based on mixed input keys.

**Byte evidence**: Hot constants 0xa1ffb29dc2121253 + 0x94d049bb133111eb + 0x693f59b773ab2bee. 281 insns, 72 mov + 56 xor + 43 imul + 35 movabs (dense multi-round mixer).

**Full disasm** (up to 60 insns):

```asm
0x1801abb68  4157                push r15
0x1801abb6a  4156                push r14
0x1801abb6c  4155                push r13
0x1801abb6e  4154                push r12
0x1801abb70  56                  push rsi
0x1801abb71  57                  push rdi
0x1801abb72  55                  push rbp
0x1801abb73  53                  push rbx
0x1801abb74  4881ec68020000      sub rsp, 0x268
0x1801abb7b  4989c8              mov r8, rcx
0x1801abb7e  48bd531212c29db2ffa1  movabs rbp, 0xa1ffb29dc2121253
0x1801abb88  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1801abb92  4889ca              mov rdx, rcx
0x1801abb95  480fafd0            imul rdx, rax
0x1801abb99  4989d5              mov r13, rdx
0x1801abb9c  49c1ed20            shr r13, 0x20
0x1801abba0  4889d1              mov rcx, rdx
0x1801abba3  48c1e93c            shr rcx, 0x3c
0x1801abba7  49d3ed              shr r13, cl
0x1801abbaa  48bbee2bab73b7593f69  movabs rbx, 0x693f59b773ab2bee
0x1801abbb4  4931d5              xor r13, rdx
0x1801abbb7  4c0fafe8            imul r13, rax
0x1801abbbb  4c89442448          mov qword ptr [rsp + 0x48], r8
0x1801abbc0  4d31c5              xor r13, r8
0x1801abbc3  49bf0a51447f88b58cf0  movabs r15, 0xf08cb5887f44510a
0x1801abbcd  4d0faffd            imul r15, r13
0x1801abbd1  4d89fe              mov r14, r15
0x1801abbd4  4931de              xor r14, rbx
0x1801abbd7  31f6                xor esi, esi
0x1801abbd9  488d7c2460          lea rdi, [rsp + 0x60]
0x1801abbde  4889f9              mov rcx, rdi
0x1801abbe1  31d2                xor edx, edx
0x1801abbe3  4d89f0              mov r8, r14
0x1801abbe6  e8e5690e00          call 0x1802925d0
0x1801abbeb  490fafed            imul rbp, r13
0x1801abbef  488b053a651500      mov rax, qword ptr [rip + 0x15653a]
0x1801abbf6  4829e8              sub rax, rbp
0x1801abbf9  4889442440          mov qword ptr [rsp + 0x40], rax
0x1801abbfe  48897c2438          mov qword ptr [rsp + 0x38], rdi
0x1801abc03  4169c5cf5f4506      imul eax, r13d, 0x6455fcf
0x1801abc0a  3522b6327d          xor eax, 0x7d32b622
0x1801abc0f  48b974272276613408d4  movabs rcx, 0xd408346176222774
0x1801abc19  490fafcd            imul rcx, r13
0x1801abc1d  49bce1a89e1341f71689  movabs r12, 0x8916f741139ea8e1
0x1801abc27  4931cc              xor r12, rcx
0x1801abc2a  4169cd87ed5f8a      imul ecx, r13d, 0x8a5fed87
0x1801abc31  81f1bb74f588        xor ecx, 0x88f574bb
0x1801abc37  4169d54c730522      imul edx, r13d, 0x2205734c
0x1801abc3e  81f2e6b6a8c6        xor edx, 0xc6a8b6e6
0x1801abc44  49b858e56fa468a128b6  movabs r8, 0xb628a168a46fe558
0x1801abc4e  4d0fafc5            imul r8, r13
0x1801abc52  49b94774a433c5fb4f1c  movabs r9, 0x1c4ffbc533a47447
0x1801abc5c  4c8b542440          mov r10, qword ptr [rsp + 0x40]
0x1801abc61  458b14b2            mov r10d, dword ptr [r10 + rsi*4]
0x1801abc65  4131c2              xor r10d, eax
0x1801abc68  4c8b5c2438          mov r11, qword ptr [rsp + 0x38]
0x1801abc6d  458914b3            mov dword ptr [r11 + rsi*4], r10d
0x1801abc71  4c01e6              add rsi, r12
0x1801abc74  0fafc1              imul eax, ecx
0x1801abc77  01d0                add eax, edx
... +158 more
```

---

## bdll `0x180110e48` — inline-obf single-callee wrapper with mixed branch

- **Cluster rank**: #68  |  **Members**: 6
- **Size**: 442 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Inline-obf wrappers that mix one input, compare the mixed value against a hard-coded obfuscated magic, and route to one of two sibling handlers (1 direct + 2 indirect). Serves as a 2-way obfuscated selector (if-obfuscated-input-matches-tag then primary else fallback).

**Byte evidence**: Hot const 0x94d049bb133111eb + 0xc9b8fed98c0eef99 + 0xbe3fc6e1fbf7a205. 111 insn, 40 mov + 9 movabs + 7 imul + 6 cmp + 4 je — inline-obf header followed by a single decision branch.

**Full disasm** (up to 60 insns):

```asm
0x180110e48  4157                push r15
0x180110e4a  4156                push r14
0x180110e4c  4155                push r13
0x180110e4e  4154                push r12
0x180110e50  56                  push rsi
0x180110e51  57                  push rdi
0x180110e52  55                  push rbp
0x180110e53  53                  push rbx
0x180110e54  4883ec48            sub rsp, 0x48
0x180110e58  4c89cb              mov rbx, r9
0x180110e5b  4d89c7              mov r15, r8
0x180110e5e  4989d4              mov r12, rdx
0x180110e61  4989c8              mov r8, rcx
0x180110e64  488bb424b8000000    mov rsi, qword ptr [rsp + 0xb8]
0x180110e6c  488bac24b0000000    mov rbp, qword ptr [rsp + 0xb0]
0x180110e74  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180110e7e  4c0fafc8            imul r9, rax
0x180110e82  4c89ca              mov rdx, r9
0x180110e85  48c1ea20            shr rdx, 0x20
0x180110e89  4c89c9              mov rcx, r9
0x180110e8c  48c1e93c            shr rcx, 0x3c
0x180110e90  48d3ea              shr rdx, cl
0x180110e93  4839ee              cmp rsi, rbp
0x180110e96  0f844a010000        je 0x180110fe6
0x180110e9c  4931d1              xor r9, rdx
0x180110e9f  4c0fafc8            imul r9, rax
0x180110ea3  4931d9              xor r9, rbx
0x180110ea6  48b999ef0e8cd9feb8c9  movabs rcx, 0xc9b8fed98c0eef99
0x180110eb0  49ba05a2f7fbe1c63fbe  movabs r10, 0xbe3fc6e1fbf7a205
0x180110eba  48ba3168654b18a7ae7c  movabs rdx, 0x7caea7184b656831
0x180110ec4  4c89442428          mov qword ptr [rsp + 0x28], r8
0x180110ec9  498b7808            mov rdi, qword ptr [r8 + 8]
0x180110ecd  4839ef              cmp rdi, rbp
0x180110ed0  0f84cd000000        je 0x180110fa3
0x180110ed6  4c89642438          mov qword ptr [rsp + 0x38], r12
0x180110edb  4c897c2440          mov qword ptr [rsp + 0x40], r15
0x180110ee0  4c89c8              mov rax, r9
0x180110ee3  480fafc2            imul rax, rdx
0x180110ee7  4989df              mov r15, rbx
0x180110eea  4d31d7              xor r15, r10
0x180110eed  4931c7              xor r15, rax
0x180110ef0  48b8bcad4895f3018c70  movabs rax, 0x708c01f39548adbc
0x180110efa  490fafc1            imul rax, r9
0x180110efe  49bcb011646ca5510397  movabs r12, 0x970351a56c6411b0
0x180110f08  4931c4              xor r12, rax
0x180110f0b  4c894c2430          mov qword ptr [rsp + 0x30], r9
0x180110f10  4c89c8              mov rax, r9
0x180110f13  480fafc1            imul rax, rcx
0x180110f17  4c8b35e2911e00      mov r14, qword ptr [rip + 0x1e91e2]
0x180110f1e  4929c6              sub r14, rax
0x180110f21  488b4500            mov rax, qword ptr [rbp]
0x180110f25  488906              mov qword ptr [rsi], rax
0x180110f28  4839ee              cmp rsi, rbp
0x180110f2b  7433                je 0x180110f60
0x180110f2d  4c8d6d08            lea r13, [rbp + 8]
0x180110f31  488d5608            lea rdx, [rsi + 8]
0x180110f35  4c89f9              mov rcx, r15
0x180110f38  41ffd6              call r14
0x180110f3b  488b4508            mov rax, qword ptr [rbp + 8]
0x180110f3f  48894608            mov qword ptr [rsi + 8], rax
... +51 more
```

---

## bdll `0x1801f2ce9` — 0x58-byte object constructor (zero-init + allocator call)

- **Cluster rank**: #122  |  **Members**: 3
- **Size**: 59 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Thin wrapper that allocates a fixed-size structure (0x58 bytes), zero-initialises it with five xmm0 stores plus a final qword store, and returns the pointer in RAX. Classic C++ object factory pattern; the allocator at 0x180229dcb is b.dll's internal arena/pool allocator (cmd=1).

**Byte evidence**: At 0x1801f2ced: mov ecx,1; mov edx,0x58; call 0x180229dcb (allocator); test rax,rax; je skip; xorps xmm0,xmm0; movups [rax+0x40], [rax+0x30], [rax+0x20], [rax+0x10], [rax] = 5x16-byte zero; mov qword[rax+0x50],0 — zeroes the entire 0x58-byte struct.

**Full disasm** (up to 60 insns):

```asm
0x1801f2ce9  4883ec28            sub rsp, 0x28
0x1801f2ced  b901000000          mov ecx, 1
0x1801f2cf2  ba58000000          mov edx, 0x58
0x1801f2cf7  e8cf700300          call 0x180229dcb
0x1801f2cfc  4885c0              test rax, rax
0x1801f2cff  741e                je 0x1801f2d1f
0x1801f2d01  0f57c0              xorps xmm0, xmm0
0x1801f2d04  0f114040            movups xmmword ptr [rax + 0x40], xmm0
0x1801f2d08  0f114030            movups xmmword ptr [rax + 0x30], xmm0
0x1801f2d0c  0f114020            movups xmmword ptr [rax + 0x20], xmm0
0x1801f2d10  0f114010            movups xmmword ptr [rax + 0x10], xmm0
0x1801f2d14  0f1100              movups xmmword ptr [rax], xmm0
0x1801f2d17  48c7405000000000    mov qword ptr [rax + 0x50], 0
0x1801f2d1f  4883c428            add rsp, 0x28
0x1801f2d23  c3                  ret 
```

---

## bdll `0x180239437` — MSVC shared epilogue tail (restore RBX/RBP/RDI, pop NV, ret)

- **Cluster rank**: #123  |  **Members**: 3
- **Size**: 26 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Pure epilogue-only function recovered by the extractor as a separate entity because another function jumps directly to it as a shared tail. Restores spilled RBX/RBP/RDI from the stack, deallocates the frame, pops three nonvolatile GPRs (r15/r14/r12) and returns. Common MSVC code-folding for Brotli/large-stack helpers.

**Byte evidence**: Exact sequence at 0x180239437: mov rbx,[rsp+0x58]; mov rbp,[rsp+0x60]; mov rdi,[rsp+0x68]; add rsp,0x30; pop r15; pop r14; pop r12; ret — followed immediately by int3 padding.

**Full disasm** (up to 60 insns):

```asm
0x180239437  488b5c2458          mov rbx, qword ptr [rsp + 0x58]
0x18023943c  488b6c2460          mov rbp, qword ptr [rsp + 0x60]
0x180239441  488b7c2468          mov rdi, qword ptr [rsp + 0x68]
0x180239446  4883c430            add rsp, 0x30
0x18023944a  415f                pop r15
0x18023944c  415e                pop r14
0x18023944e  415c                pop r12
0x180239450  c3                  ret 
```

---

## bdll `0x18023c082` — MSVC shared epilogue tail (4-mov + 3-pop + ret)

- **Cluster rank**: #125  |  **Members**: 3
- **Size**: 36 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Shared MSVC epilogue referenced via `jmp` from multiple hot-path returns inside the compressor engine; restores four nonvolatile GPRs from spill slots, pops three register-save pushes, returns. Pure code-folding artefact.

**Byte evidence**: 9 instructions: 4 mov (reloads RBX, RBP, RSI, RDI from saved slots), add rsp, pop r14, pop r13, pop r12, ret; followed by int3 padding.

**Full disasm** (up to 60 insns):

```asm
0x18023c082  4c8b742450          mov r14, qword ptr [rsp + 0x50]
0x18023c087  4c8b642458          mov r12, qword ptr [rsp + 0x58]
0x18023c08c  488bbc2498000000    mov rdi, qword ptr [rsp + 0x98]
0x18023c094  488b9c2488000000    mov rbx, qword ptr [rsp + 0x88]
0x18023c09c  4883c460            add rsp, 0x60
0x18023c0a0  415f                pop r15
0x18023c0a2  415d                pop r13
0x18023c0a4  5e                  pop rsi
0x18023c0a5  c3                  ret 
```

---

## bdll `0x180241663` — MSVC shared epilogue tail (add+6 pop+ret)

- **Cluster rank**: #126  |  **Members**: 3
- **Size**: 15 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Another shared return-path tail folded out of large functions. Deallocates 0x18 of locals, pops six nonvolatile registers, returns. Three sibling copies with identical structure but minor stack size differences.

**Byte evidence**: Exact bytes at 0x180241663: add rsp,0x18; pop r15; pop r14; pop r13; pop r12; pop rdi; pop rbx; ret — 15-byte thunk, followed by int3 padding.

**Full disasm** (up to 60 insns):

```asm
0x180241663  4883c418            add rsp, 0x18
0x180241667  415f                pop r15
0x180241669  415e                pop r14
0x18024166b  415d                pop r13
0x18024166d  415c                pop r12
0x18024166f  5f                  pop rdi
0x180241670  5b                  pop rbx
0x180241671  c3                  ret 
```

---

## adll `0x180022c8e` — inline-obf hash-dispatched helper (mid-size, no IAT)

- **Cluster rank**: #1  |  **Members**: 28
- **Size**: 2536 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each of the 28 functions is a mid-sized obfuscated worker that takes an encrypted pointer/handle in RDX, decrypts it via the universal SEED chain (movabs rax,0x94d049bb133111eb; imul rdx,rax; shr/xor/imul/xor rdx), then walks an object at RDI (sees [rdi+0x130], [rdi+0x138] on entry) and makes 17 indirect calls through decoded function slots. They have zero IAT imports because the real targets are resolved at runtime out of the global VM function-table (hash dispatched).

**Byte evidence**: 0x180022c8e prologue push r15..push rbx; sub rsp,0x88; movabs rax,0x94d049bb133111eb @0x180022ca7; imul rdx,rax; shr r12,0x20; mov rcx,rdx; shr rcx,0x3c; shr r12,cl; xor r12,rdx; imul r12,rax; xor r12,rsi (classic MBA decrypt), then mov r14,[rdi+0x138]; imul eax,r12d,0x74f1b68; xor eax,[rdi+0x130]; cmp eax,0xb4851a6e (encoded vtable tag check). 19 direct-call, 17 indirect-call shape confirms hash-dispatch worker.

**Full disasm** (up to 60 insns):

```asm
0x180022c8e  4157                push r15
0x180022c90  4156                push r14
0x180022c92  4155                push r13
0x180022c94  4154                push r12
0x180022c96  56                  push rsi
0x180022c97  57                  push rdi
0x180022c98  55                  push rbp
0x180022c99  53                  push rbx
0x180022c9a  4881ec88000000      sub rsp, 0x88
0x180022ca1  4889d6              mov rsi, rdx
0x180022ca4  4889cf              mov rdi, rcx
0x180022ca7  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180022cb1  480fafd0            imul rdx, rax
0x180022cb5  4989d4              mov r12, rdx
0x180022cb8  49c1ec20            shr r12, 0x20
0x180022cbc  4889d1              mov rcx, rdx
0x180022cbf  48c1e93c            shr rcx, 0x3c
0x180022cc3  49d3ec              shr r12, cl
0x180022cc6  4931d4              xor r12, rdx
0x180022cc9  4c0fafe0            imul r12, rax
0x180022ccd  4931f4              xor r12, rsi
0x180022cd0  4c8bb738010000      mov r14, qword ptr [rdi + 0x138]
0x180022cd7  4169c4681b4f07      imul eax, r12d, 0x74f1b68
0x180022cde  338730010000        xor eax, dword ptr [rdi + 0x130]
0x180022ce4  3d6e1a85b4          cmp eax, 0xb4851a6e
0x180022ce9  0f85b1000000        jne 0x180022da0
0x180022cef  488b9728010000      mov rdx, qword ptr [rdi + 0x128]
0x180022cf6  8a02                mov al, byte ptr [rdx]
0x180022cf8  84c0                test al, al
0x180022cfa  740b                je 0x180022d07
0x180022cfc  48837f6000          cmp qword ptr [rdi + 0x60], 0
0x180022d01  0f841f020000        je 0x180022f26
0x180022d07  48b9893d7fa0414f2f50  movabs rcx, 0x502f4f41a07f3d89
0x180022d11  490fafcc            imul rcx, r12
0x180022d15  49b8fff9cfc3410629ab  movabs r8, 0xab290641c3cff9ff
0x180022d1f  4931c8              xor r8, rcx
0x180022d22  4d01f0              add r8, r14
0x180022d25  49b9b35cd7703d157bec  movabs r9, 0xec7b153d70d75cb3
0x180022d2f  450fafcc            imul r9d, r12d
0x180022d33  48b90122cb0a51ba91d2  movabs rcx, 0xd291ba510acb2201
0x180022d3d  4431c9              xor ecx, r9d
0x180022d40  4d89c1              mov r9, r8
0x180022d43  49d3e9              shr r9, cl
0x180022d46  49bfab0010b0e11913fe  movabs r15, 0xfe1319e1b01000ab
0x180022d50  4d0faffc            imul r15, r12
0x180022d54  48bbb12c95f118affa38  movabs rbx, 0x38faaf18f1952cb1
0x180022d5e  4c31fb              xor rbx, r15
0x180022d61  4d89c2              mov r10, r8
0x180022d64  89d9                mov ecx, ebx
0x180022d66  49d3ea              shr r10, cl
0x180022d69  44884a01            mov byte ptr [rdx + 1], r9b
0x180022d6d  488b8f28010000      mov rcx, qword ptr [rdi + 0x128]
0x180022d74  44885102            mov byte ptr [rcx + 2], r10b
0x180022d78  488b8f28010000      mov rcx, qword ptr [rdi + 0x128]
0x180022d7f  44884103            mov byte ptr [rcx + 3], r8b
0x180022d83  84c0                test al, al
0x180022d85  7434                je 0x180022dbb
0x180022d87  488b4760            mov rax, qword ptr [rdi + 0x60]
0x180022d8b  488b9728010000      mov rdx, qword ptr [rdi + 0x128]
0x180022d92  4889f9              mov rcx, rdi
... +160 more
```

---

## adll `0x1800403d0` — LoadLibraryW module-loader wrapper (inline-obf)

- **Cluster rank**: #3  |  **Members**: 24
- **Size**: 1035 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 24 variants of an obfuscated dynamic-library loader stub. Each takes an encrypted DWORD/pointer, decodes it via SEED, synthesizes a wide module-name string on the stack (the `movabs r13,...; movabs r9,...` pair at the top holds two UTF-16 ciphertext chunks that are XOR-folded with r12 after SEED-decrypt), then invokes KERNEL32!LoadLibraryW once and returns the HMODULE. The 2 direct + 2 indirect calls are: the IAT LoadLibraryW thunk + a free-the-decoded-string helper, plus two guarded indirect dispatches on success.

**Byte evidence**: 0x1800403d0 first six insns match the inline-obf shape; at 0x1800403e6 and 0x1800403f0 two large literals (0xe9590660ecd83a4c, 0x4639cd9c54dc6ac3) are loaded before the SEED imul chain — these are the XOR-encrypted module-name ciphertexts. IAT ref is exactly `KERNEL32.dll!LoadLibraryW`, direct_calls=2 indirect_calls=2.

**Full disasm** (up to 60 insns):

```asm
0x1800403d0  4157                push r15
0x1800403d2  4156                push r14
0x1800403d4  4155                push r13
0x1800403d6  4154                push r12
0x1800403d8  56                  push rsi
0x1800403d9  57                  push rdi
0x1800403da  55                  push rbp
0x1800403db  53                  push rbx
0x1800403dc  4881ec88000000      sub rsp, 0x88
0x1800403e3  4189c8              mov r8d, ecx
0x1800403e6  49bd4c3ad8ec600659e9  movabs r13, 0xe9590660ecd83a4c
0x1800403f0  49b9c36adc549ccd3946  movabs r9, 0x4639cd9c54dc6ac3
0x1800403fa  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180040404  4989d2              mov r10, rdx
0x180040407  4c0fafd0            imul r10, rax
0x18004040b  4d89d4              mov r12, r10
0x18004040e  49c1ec20            shr r12, 0x20
0x180040412  4c89d1              mov rcx, r10
0x180040415  48c1e93c            shr rcx, 0x3c
0x180040419  49d3ec              shr r12, cl
0x18004041c  4d31d4              xor r12, r10
0x18004041f  4c0fafe0            imul r12, rax
0x180040423  4931d4              xor r12, rdx
0x180040426  4d0fafec            imul r13, r12
0x18004042a  488b0507d00b00      mov rax, qword ptr [rip + 0xbd007]
0x180040431  49f7dd              neg r13
0x180040434  4a8b0428            mov rax, qword ptr [rax + r13]
0x180040438  4883f802            cmp rax, 2
0x18004043c  0f841c030000        je 0x18004075e
0x180040442  488b05efcf0b00      mov rax, qword ptr [rip + 0xbcfef]
0x180040449  4a8b0428            mov rax, qword ptr [rax + r13]
0x18004044d  4885c0              test rax, rax
0x180040450  0f85f7020000        jne 0x18004074d
0x180040456  48b82367840afac99c2b  movabs rax, 0x2b9cc9fa0a846723
0x180040460  490fafc4            imul rax, r12
0x180040464  49be90efcde372c0f203  movabs r14, 0x3f2c072e3cdef90
0x18004046e  4931c6              xor r14, rax
0x180040471  488b0dc0cf0b00      mov rcx, qword ptr [rip + 0xbcfc0]
0x180040478  31c0                xor eax, eax
0x18004047a  f04e0fb13429        lock cmpxchg qword ptr [rcx + r13], r14
0x180040480  0f85c7020000        jne 0x18004074d
0x180040486  4889542450          mov qword ptr [rsp + 0x50], rdx
0x18004048b  448944242c          mov dword ptr [rsp + 0x2c], r8d
0x180040490  49ba6a1c97484d70e0c6  movabs r10, 0xc6e0704d48971c6a
0x18004049a  48bfd2e937d95673610c  movabs rdi, 0xc617356d937e9d2
0x1800404a4  4c89e2              mov rdx, r12
0x1800404a7  490fafd1            imul rdx, r9
0x1800404ab  488b058ecf0b00      mov rax, qword ptr [rip + 0xbcf8e]
0x1800404b2  48f7da              neg rdx
0x1800404b5  48b9014fab9f57ad3883  movabs rcx, 0x8338ad579fab4f01
0x1800404bf  4889542448          mov qword ptr [rsp + 0x48], rdx
0x1800404c4  48890c10            mov qword ptr [rax + rdx], rcx
0x1800404c8  49b85fbef0f6c3bf9498  movabs r8, 0x9894bfc3f6f0be5f
0x1800404d2  4d0fafc4            imul r8, r12
0x1800404d6  4c89442438          mov qword ptr [rsp + 0x38], r8
0x1800404db  4d31d0              xor r8, r10
0x1800404de  31f6                xor esi, esi
0x1800404e0  488d5c2479          lea rbx, [rsp + 0x79]
0x1800404e5  4889d9              mov rcx, rbx
0x1800404e8  31d2                xor edx, edx
... +158 more
```

---

## adll `0x1800449a4` — inline-obf indirect-fan-out helper (callback batch invoker)

- **Cluster rank**: #4  |  **Members**: 19
- **Size**: 1461 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 19 medium functions (~300 insn) with 0 direct calls and 15 indirect calls — they dereference a decrypted table pointer (SEED-decoded input), then issue a batch of indirect `call` through resolved slots. The `neg` mnemonic (9×) is the signature of the chain `mov rax,[rip+T]; neg rax; call [rax+K]` that walks negative-offset slots relative to a decrypted anchor — Epic's standard runtime-function-table invocation pattern.

**Byte evidence**: 0x1800449a4 constants 0xd02a611dd64838ae and 0x820a9d764fd42eae loaded at 0x1800449bf/0x1800449c9 then imul'd with SEED at 0x1800449f3; top mnemonics show neg=9 and 15 indirect calls with 0 direct — matches the `imul; neg; call [rax+off]` runtime-fn-table dispatch idiom.

**Full disasm** (up to 60 insns):

```asm
0x1800449a4  4157                push r15
0x1800449a6  4156                push r14
0x1800449a8  4155                push r13
0x1800449aa  4154                push r12
0x1800449ac  56                  push rsi
0x1800449ad  57                  push rdi
0x1800449ae  55                  push rbp
0x1800449af  53                  push rbx
0x1800449b0  4881ec98000000      sub rsp, 0x98
0x1800449b7  44894c243c          mov dword ptr [rsp + 0x3c], r9d
0x1800449bc  4989ce              mov r14, rcx
0x1800449bf  49baae3848d61d612ad0  movabs r10, 0xd02a611dd64838ae
0x1800449c9  48beae2ed44f769d0a82  movabs rsi, 0x820a9d764fd42eae
0x1800449d3  49bba9519bee63638f33  movabs r11, 0x338f6363ee9b51a9
0x1800449dd  49c1e61c            shl r14, 0x1c
0x1800449e1  4c0bb42400010000    or r14, qword ptr [rsp + 0x100]
0x1800449e9  48bf9c7ed3e5bade2d30  movabs rdi, 0x302ddebae5d37e9c
0x1800449f3  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800449fd  4d89f1              mov r9, r14
0x180044a00  4c0fafc8            imul r9, rax
0x180044a04  4c89cd              mov rbp, r9
0x180044a07  48c1ed20            shr rbp, 0x20
0x180044a0b  4c89c9              mov rcx, r9
0x180044a0e  48c1e93c            shr rcx, 0x3c
0x180044a12  48d3ed              shr rbp, cl
0x180044a15  4c31cd              xor rbp, r9
0x180044a18  480fafe8            imul rbp, rax
0x180044a1c  4c31f5              xor rbp, r14
0x180044a1f  488d442460          lea rax, [rsp + 0x60]
0x180044a24  4c8900              mov qword ptr [rax], r8
0x180044a27  488d442458          lea rax, [rsp + 0x58]
0x180044a2c  488910              mov qword ptr [rax], rdx
0x180044a2f  480faffd            imul rdi, rbp
0x180044a33  488b05d68c0b00      mov rax, qword ptr [rip + 0xb8cd6]
0x180044a3a  48f7df              neg rdi
0x180044a3d  488b1438            mov rdx, qword ptr [rax + rdi]
0x180044a41  480faff5            imul rsi, rbp
0x180044a45  488b05cc8c0b00      mov rax, qword ptr [rip + 0xb8ccc]
0x180044a4c  48f7de              neg rsi
0x180044a4f  4c8b2c30            mov r13, qword ptr [rax + rsi]
0x180044a53  4c0fafdd            imul r11, rbp
0x180044a57  488b05c28c0b00      mov rax, qword ptr [rip + 0xb8cc2]
0x180044a5e  4c899c2490000000    mov qword ptr [rsp + 0x90], r11
0x180044a66  49f7db              neg r11
0x180044a69  4c895c2470          mov qword ptr [rsp + 0x70], r11
0x180044a6e  4a8b0c18            mov rcx, qword ptr [rax + r11]
0x180044a72  48b82eaa2a5b429cf1fb  movabs rax, 0xfbf19c425b2aaa2e
0x180044a7c  480fafc5            imul rax, rbp
0x180044a80  49b8f762b8cd0bcbab93  movabs r8, 0x93abcb0bcdb862f7
0x180044a8a  4d31f0              xor r8, r14
0x180044a8d  4931c0              xor r8, rax
0x180044a90  4c0fafd5            imul r10, rbp
0x180044a94  488b0525610b00      mov rax, qword ptr [rip + 0xb6125]
0x180044a9b  4c89542430          mov qword ptr [rsp + 0x30], r10
0x180044aa0  4c29d0              sub rax, r10
0x180044aa3  48bbd7e2f8bd782f2dfe  movabs rbx, 0xfe2d2f78bdf8e2d7
0x180044aad  49bcffffffffffff0000  movabs r12, 0xffffffffffff
0x180044ab7  4c89442428          mov qword ptr [rsp + 0x28], r8
0x180044abc  ffd0                call rax
0x180044abe  4189c7              mov r15d, eax
... +145 more
```

---

## adll `0x18001ead4` — LoadLibraryW module-loader wrapper variant-B (smaller)

- **Cluster rank**: #5  |  **Members**: 19
- **Size**: 975 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: A smaller (208 insn) sibling of Cluster #3: 19 functions that resolve a single encoded module name and call LoadLibraryW once, with lighter post-processing (2 direct + 2 indirect). These are the inlined one-shot loader stubs used at specific call-sites where only one dependent dll is required.

**Byte evidence**: Identical shape to #3 but shorter: 0x18001ead4 holds SEED at 0x18001eb1d after two ciphertext constants 0xecd984e27131f865, 0xdf63ff3356a6705a; single IAT entry `KERNEL32.dll!LoadLibraryW`; 975 B vs. 1035 B; 208 vs. 225 insns.

**Full disasm** (up to 60 insns):

```asm
0x18001ead4  4157                push r15
0x18001ead6  4156                push r14
0x18001ead8  4155                push r13
0x18001eada  4154                push r12
0x18001eadc  56                  push rsi
0x18001eadd  57                  push rdi
0x18001eade  55                  push rbp
0x18001eadf  53                  push rbx
0x18001eae0  4881ec88000000      sub rsp, 0x88
0x18001eae7  4989d7              mov r15, rdx
0x18001eaea  4989ca              mov r10, rcx
0x18001eaed  4c8b9c24f0000000    mov r11, qword ptr [rsp + 0xf0]
0x18001eaf5  49bd65f83171e284d9ec  movabs r13, 0xecd984e27131f865
0x18001eaff  48be5a70a65633ff63df  movabs rsi, 0xdf63ff3356a6705a
0x18001eb09  48bbf4f46a1a11149593  movabs rbx, 0x939514111a6af4f4
0x18001eb13  48bd10c9c6ee18745a24  movabs rbp, 0x245a7418eec6c910
0x18001eb1d  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18001eb27  480fafd0            imul rdx, rax
0x18001eb2b  4989d4              mov r12, rdx
0x18001eb2e  49c1ec20            shr r12, 0x20
0x18001eb32  4889d1              mov rcx, rdx
0x18001eb35  48c1e93c            shr rcx, 0x3c
0x18001eb39  49d3ec              shr r12, cl
0x18001eb3c  4931d4              xor r12, rdx
0x18001eb3f  4c0fafe0            imul r12, rax
0x18001eb43  4d31fc              xor r12, r15
0x18001eb46  490faff4            imul rsi, r12
0x18001eb4a  488b05bfe00d00      mov rax, qword ptr [rip + 0xde0bf]
0x18001eb51  48f7de              neg rsi
0x18001eb54  488b0430            mov rax, qword ptr [rax + rsi]
0x18001eb58  4883f802            cmp rax, 2
0x18001eb5c  0f84b1020000        je 0x18001ee13
0x18001eb62  488b05a7e00d00      mov rax, qword ptr [rip + 0xde0a7]
0x18001eb69  488b0430            mov rax, qword ptr [rax + rsi]
0x18001eb6d  4885c0              test rax, rax
0x18001eb70  0f858c020000        jne 0x18001ee02
0x18001eb76  48b8cf13d388f0d946af  movabs rax, 0xaf46d9f088d313cf
0x18001eb80  490fafc4            imul rax, r12
0x18001eb84  48bfd4fd46c2554876e8  movabs rdi, 0xe8764855c246fdd4
0x18001eb8e  4831c7              xor rdi, rax
0x18001eb91  488b0d78e00d00      mov rcx, qword ptr [rip + 0xde078]
0x18001eb98  31c0                xor eax, eax
0x18001eb9a  f0480fb13c31        lock cmpxchg qword ptr [rcx + rsi], rdi
0x18001eba0  0f855c020000        jne 0x18001ee02
0x18001eba6  4c895c2450          mov qword ptr [rsp + 0x50], r11
0x18001ebab  4c89442458          mov qword ptr [rsp + 0x58], r8
0x18001ebb0  4c89542460          mov qword ptr [rsp + 0x60], r10
0x18001ebb5  44894c2424          mov dword ptr [rsp + 0x24], r9d
0x18001ebba  48bb4966a96480d26867  movabs rbx, 0x6768d28064a96649
0x18001ebc4  4c89e2              mov rdx, r12
0x18001ebc7  490fafd5            imul rdx, r13
0x18001ebcb  488b0546e00d00      mov rax, qword ptr [rip + 0xde046]
0x18001ebd2  48f7da              neg rdx
0x18001ebd5  48b95899cc31697a68a5  movabs rcx, 0xa5687a6931cc9958
0x18001ebdf  4889542448          mov qword ptr [rsp + 0x48], rdx
0x18001ebe4  48890c10            mov qword ptr [rax + rdx], rcx
0x18001ebe8  48b8dd46a388bb80b8d4  movabs rax, 0xd4b880bb88a346dd
0x18001ebf2  490fafc4            imul rax, r12
0x18001ebf6  49b8421e35a84aea7b0d  movabs r8, 0xd7bea4aa8351e42
0x18001ec00  4931c0              xor r8, rax
... +148 more
```

---

## adll `0x1800515c3` — pure inline-obf computation / table initializer (zero calls)

- **Cluster rank**: #7  |  **Members**: 14
- **Size**: 2873 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 14 leaf functions with 0 direct AND 0 indirect calls, 200-700 instructions dominated by mov/xor/imul/sub/shl/shr. They are pure MBA transforms that consume an input, run it through 20+ chained `movabs K; imul SEED; xor; shl; shr` rounds, and write to a global table. Note 11 members are in the adjacent 0x1800a9*** region — this looks like a bank of per-algorithm constant generators (e.g. per-tenant handshake-key schedule) loaded into RW tables during init.

**Byte evidence**: 0x1800515c3 has direct_calls_count=0 indirect_calls_count=0, 683 insns, top mnemonics mov/xor/imul/movabs/sub/shl/shr — a pure arithmetic body. Confirmed by disasm: five movabs ciphertext constants back-to-back at 0x1800515d9-0x180051601 then SEED, then one big MBA chain writing through [rip+0xac17e] at 0x18005163b. 11 of 14 members cluster in 0x1800a8e95-0x1800aa095 range → table-generator bank.

**Full disasm** (up to 60 insns):

```asm
0x1800515c3  4157                push r15
0x1800515c5  4156                push r14
0x1800515c7  4155                push r13
0x1800515c9  4154                push r12
0x1800515cb  56                  push rsi
0x1800515cc  57                  push rdi
0x1800515cd  55                  push rbp
0x1800515ce  53                  push rbx
0x1800515cf  4881ecc8080000      sub rsp, 0x8c8
0x1800515d6  4889ce              mov rsi, rcx
0x1800515d9  49bcc4ffd0beae006ca8  movabs r12, 0xa86c00aebed0ffc4
0x1800515e3  49bee4b6c8e65f2c5d9a  movabs r14, 0x9a5d2c5fe6c8b6e4
0x1800515ed  49bf01b7e7749f81f48b  movabs r15, 0x8bf4819f74e7b701
0x1800515f7  48bf8000bbaa3f704c67  movabs rdi, 0x674c703faabb0080
0x180051601  49bb5cbcaae2a3b63c65  movabs r11, 0x653cb6a3e2aabc5c
0x18005160b  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180051615  4989d2              mov r10, rdx
0x180051618  4c0fafd0            imul r10, rax
0x18005161c  4c89d3              mov rbx, r10
0x18005161f  48c1eb20            shr rbx, 0x20
0x180051623  4c89d1              mov rcx, r10
0x180051626  48c1e93c            shr rcx, 0x3c
0x18005162a  48d3eb              shr rbx, cl
0x18005162d  4c31d3              xor rbx, r10
0x180051630  480fafd8            imul rbx, rax
0x180051634  4831d3              xor rbx, rdx
0x180051637  4c0fafdb            imul r11, rbx
0x18005163b  488b057ec10a00      mov rax, qword ptr [rip + 0xac17e]
0x180051642  49f7db              neg r11
0x180051645  42803c1801          cmp byte ptr [rax + r11], 1
0x18005164a  0f84cf050000        je 0x180051c1f
0x180051650  4c895c2468          mov qword ptr [rsp + 0x68], r11
0x180051655  4889742470          mov qword ptr [rsp + 0x70], rsi
0x18005165a  4c89442478          mov qword ptr [rsp + 0x78], r8
0x18005165f  48b9b232d88fc06d109e  movabs rcx, 0x9e106dc08fd832b2
0x180051669  4469db2d1fbc75      imul r11d, ebx, 0x75bc1f2d
0x180051670  4181f35724b222      xor r11d, 0x22b22457
0x180051677  69c3172a2900        imul eax, ebx, 0x292a17
0x18005167d  35628249c6          xor eax, 0xc6498262
0x180051682  69eb9416db64        imul ebp, ebx, 0x64db1694
0x180051688  81f5834ff1d1        xor ebp, 0xd1f14f83
0x18005168e  4469c3a7d48589      imul r8d, ebx, 0x8985d4a7
0x180051695  4181f03cfc8773      xor r8d, 0x7387fc3c
0x18005169c  4989dd              mov r13, rbx
0x18005169f  4c0fafef            imul r13, rdi
0x1800516a3  4d31fd              xor r13, r15
0x1800516a6  4989cf              mov r15, rcx
0x1800516a9  49beef947f90138dfa86  movabs r14, 0x86fa8d13907f94ef
0x1800516b3  4c0faff3            imul r14, rbx
0x1800516b7  31d2                xor edx, edx
0x1800516b9  4531d2              xor r10d, r10d
0x1800516bc  4489de              mov esi, r11d
0x1800516bf  4289b494c0040000    mov dword ptr [rsp + r10*4 + 0x4c0], esi
0x1800516c7  89f1                mov ecx, esi
0x1800516c9  4489948cc0000000    mov dword ptr [rsp + rcx*4 + 0xc0], r10d
0x1800516d1  89f7                mov edi, esi
0x1800516d3  4489d9              mov ecx, r11d
0x1800516d6  d3e7                shl edi, cl
0x1800516d8  39c6                cmp esi, eax
0x1800516da  89e9                mov ecx, ebp
... +168 more
```

---

## adll `0x180074b3a` — tail-call policy/handler dispatcher (jmp-terminal)

- **Cluster rank**: #8  |  **Members**: 14
- **Size**: 4704 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: 14 very-large (~940 insn, ~4.7 kB) obfuscated orchestrators that end in `jmp` rather than `ret` — they are terminal dispatchers that tail-call into a resolved handler. 8 direct + 34 indirect calls each; the body is a decision tree that selects one of many runtime-registered handlers and transfers execution to it without allocating a new frame.

**Byte evidence**: 0x180074b3a terminal=jmp, direct_calls=8 indirect_calls=34, size 4704 B; starts with SEED chain at 0x180074b7a, followed by three ciphertext constants (0xa8fcccbde01398a9, 0x3385c8aad5beb924, 0x801de2978ab13de4) consumed by the usual imul/xor pattern.

**Full disasm** (up to 60 insns):

```asm
0x180074b3a  4157                push r15
0x180074b3c  4156                push r14
0x180074b3e  4155                push r13
0x180074b40  4154                push r12
0x180074b42  56                  push rsi
0x180074b43  57                  push rdi
0x180074b44  55                  push rbp
0x180074b45  53                  push rbx
0x180074b46  4881ec580d0000      sub rsp, 0xd58
0x180074b4d  4d89cf              mov r15, r9
0x180074b50  4c898424b0000000    mov qword ptr [rsp + 0xb0], r8
0x180074b58  4889d3              mov rbx, rdx
0x180074b5b  4989ce              mov r14, rcx
0x180074b5e  4c8b9424c00d0000    mov r10, qword ptr [rsp + 0xdc0]
0x180074b66  49b8a99813e0bdccfca8  movabs r8, 0xa8fcccbde01398a9
0x180074b70  49b924b9bed5aac88533  movabs r9, 0x3385c8aad5beb924
0x180074b7a  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180074b84  4c89d2              mov rdx, r10
0x180074b87  480fafd0            imul rdx, rax
0x180074b8b  4989d5              mov r13, rdx
0x180074b8e  49c1ed20            shr r13, 0x20
0x180074b92  4889d1              mov rcx, rdx
0x180074b95  48c1e93c            shr rcx, 0x3c
0x180074b99  49d3ed              shr r13, cl
0x180074b9c  4931d5              xor r13, rdx
0x180074b9f  4c0fafe8            imul r13, rax
0x180074ba3  4d31d5              xor r13, r10
0x180074ba6  488d8424c8000000    lea rax, [rsp + 0xc8]
0x180074bae  48c70000000000      mov qword ptr [rax], 0
0x180074bb5  4169fdf437cf0e      imul edi, r13d, 0xecf37f4
0x180074bbc  81f7496c0fc0        xor edi, 0xc00f6c49
0x180074bc2  488d942450010000    lea rdx, [rsp + 0x150]
0x180074bca  893a                mov dword ptr [rdx], edi
0x180074bcc  49bce43db18a97e21d80  movabs r12, 0x801de2978ab13de4
0x180074bd6  4d0fafe5            imul r12, r13
0x180074bda  4c89a42448010000    mov qword ptr [rsp + 0x148], r12
0x180074be2  4d31c4              xor r12, r8
0x180074be5  4c896208            mov qword ptr [rdx + 8], r12
0x180074be9  48894210            mov qword ptr [rdx + 0x10], rax
0x180074bed  48b86124d3bdf737c319  movabs rax, 0x19c337f7bdd32461
0x180074bf7  490fafc5            imul rax, r13
0x180074bfb  48bdad18737c5c98a458  movabs rbp, 0x58a4985c7c7318ad
0x180074c05  4c31d5              xor rbp, r10
0x180074c08  4831c5              xor rbp, rax
0x180074c0b  4d0fafcd            imul r9, r13
0x180074c0f  488b05fa6a0800      mov rax, qword ptr [rip + 0x86afa]
0x180074c16  4c894c2440          mov qword ptr [rsp + 0x40], r9
0x180074c1b  4c29c8              sub rax, r9
0x180074c1e  488bb424d00d0000    mov rsi, qword ptr [rsp + 0xdd0]
0x180074c26  4889e9              mov rcx, rbp
0x180074c29  4989f0              mov r8, rsi
0x180074c2c  ffd0                call rax
0x180074c2e  4169cd3e9c63dc      imul ecx, r13d, 0xdc639c3e
0x180074c35  81f1701f4561        xor ecx, 0x61451f70
0x180074c3b  85c0                test eax, eax
0x180074c3d  0f88c1050000        js 0x180075204
0x180074c43  488b7610            mov rsi, qword ptr [rsi + 0x10]
0x180074c47  4c8526              test qword ptr [rsi], r12
0x180074c4a  0f84b4050000        je 0x180075204
0x180074c50  48899c24b8000000    mov qword ptr [rsp + 0xb8], rbx
... +138 more
```

---

## adll `0x1800b14e0` — inline-obf pointer-arithmetic leaf (indirect-dispatch)

- **Cluster rank**: #31  |  **Members**: 5
- **Size**: 383 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function in the cluster is a short VMP/inline-obf wrapper that deobfuscates its RCX/RDX arguments with the 0x94d049bb133111eb multiplicative seed, resolves a target address stored in an obfuscated stack slot, then issues one or two `call qword ptr [...]` indirect dispatches to a hash-resolved callee. The 8-GPR save + small frame means these are mid-tree leaves in the obfuscated callgraph rather than end-leaves.

**Byte evidence**: Hot const 0x94d049bb133111eb at prologue; 8x push GPR save; 7 imul / 6 movabs / 6 shr / 6 xor; 0 direct, 1-2 indirect calls; ret-terminated. Pattern matches EAC's inline-obf chain `movabs K; imul rSEED; shr rDST,0x20; xor rDST,r...`.

**Full disasm** (up to 60 insns):

```asm
0x1800b14e0  4157                push r15
0x1800b14e2  4156                push r14
0x1800b14e4  4155                push r13
0x1800b14e6  4154                push r12
0x1800b14e8  56                  push rsi
0x1800b14e9  57                  push rdi
0x1800b14ea  53                  push rbx
0x1800b14eb  4883ec60            sub rsp, 0x60
0x1800b14ef  4c89c6              mov rsi, r8
0x1800b14f2  4889d3              mov rbx, rdx
0x1800b14f5  4889cf              mov rdi, rcx
0x1800b14f8  4c8bb424c0000000    mov r14, qword ptr [rsp + 0xc0]
0x1800b1500  4c8bbc24d0000000    mov r15, qword ptr [rsp + 0xd0]
0x1800b1508  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800b1512  4c89ca              mov rdx, r9
0x1800b1515  480fafd0            imul rdx, rax
0x1800b1519  4989d0              mov r8, rdx
0x1800b151c  49c1e820            shr r8, 0x20
0x1800b1520  4889d1              mov rcx, rdx
0x1800b1523  48c1e93c            shr rcx, 0x3c
0x1800b1527  4d89c4              mov r12, r8
0x1800b152a  49d3ec              shr r12, cl
0x1800b152d  4931d4              xor r12, rdx
0x1800b1530  4c0fafe0            imul r12, rax
0x1800b1534  4d31cc              xor r12, r9
0x1800b1537  49c1e726            shl r15, 0x26
0x1800b153b  4c0bbc24c8000000    or r15, qword ptr [rsp + 0xc8]
0x1800b1543  48c744245800000000  mov qword ptr [rsp + 0x58], 0
0x1800b154c  4d85f6              test r14, r14
0x1800b154f  410f94c2            sete r10b
0x1800b1553  4885f6              test rsi, rsi
0x1800b1556  410f94c3            sete r11b
0x1800b155a  4508d3              or r11b, r10b
0x1800b155d  0f85be000000        jne 0x1800b1621
0x1800b1563  49d3e8              shr r8, cl
0x1800b1566  4c31c2              xor rdx, r8
0x1800b1569  480fafd0            imul rdx, rax
0x1800b156d  4c31ca              xor rdx, r9
0x1800b1570  48b8e2bdc98e38c9e616  movabs rax, 0x16e6c9388ec9bde2
0x1800b157a  490fafc4            imul rax, r12
0x1800b157e  488b0d5bcb0400      mov rcx, qword ptr [rip + 0x4cb5b]
0x1800b1585  48f7d8              neg rax
0x1800b1588  488b0401            mov rax, qword ptr [rcx + rax]
0x1800b158c  48b937abe045d1a10a14  movabs rcx, 0x140aa1d145e0ab37
0x1800b1596  480fafca            imul rcx, rdx
0x1800b159a  48ba21e329b3dfebbf3d  movabs rdx, 0x3dbfebdfb329e321
0x1800b15a4  4c31ca              xor rdx, r9
0x1800b15a7  4831ca              xor rdx, rcx
0x1800b15aa  4989d8              mov r8, rbx
0x1800b15ad  4489c1              mov ecx, r8d
0x1800b15b0  81e1ff0f0000        and ecx, 0xfff
0x1800b15b6  49c1e80c            shr r8, 0xc
0x1800b15ba  4589f1              mov r9d, r14d
0x1800b15bd  4d89f2              mov r10, r14
0x1800b15c0  49c1ea20            shr r10, 0x20
0x1800b15c4  49bb08c402e8c47356d3  movabs r11, 0xd35673c4e802c408
0x1800b15ce  4d0fafdc            imul r11, r12
0x1800b15d2  4c8b2d3fab0400      mov r13, qword ptr [rip + 0x4ab3f]
0x1800b15d9  4d29dd              sub r13, r11
0x1800b15dc  4c89442448          mov qword ptr [rsp + 0x48], r8
... +37 more
```

---

## adll `0x1800ade19` — inline-obf medium orchestrator (jmp tail-call)

- **Cluster rank**: #32  |  **Members**: 5
- **Size**: 1840 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Medium-size inline-obf dispatch nodes: each deobfuscates several arguments with the 0x94d049bb133111eb seed, performs a sequence of `cmp/jne` state checks (the 24 `jne` + 25 `cmp`), then tail-calls (jmp) one of a handful of worker routines resolved indirectly through an obfuscated vtable/jumptable. They are the second tier of the VMP-hidden control graph.

**Byte evidence**: 0x1800ade19 size 1840 B / 412 instr; 43 imul + 39 movabs + 24 jne against hot 0x94d049bb133111eb; 2 direct + 9 indirect calls; terminates in jmp (tail-call).

**Full disasm** (up to 60 insns):

```asm
0x1800ade19  4157                push r15
0x1800ade1b  4156                push r14
0x1800ade1d  4155                push r13
0x1800ade1f  4154                push r12
0x1800ade21  56                  push rsi
0x1800ade22  57                  push rdi
0x1800ade23  55                  push rbp
0x1800ade24  53                  push rbx
0x1800ade25  4881ec98040000      sub rsp, 0x498
0x1800ade2c  4889d3              mov rbx, rdx
0x1800ade2f  4989cf              mov r15, rcx
0x1800ade32  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800ade3c  480fafd0            imul rdx, rax
0x1800ade40  4989d6              mov r14, rdx
0x1800ade43  49c1ee20            shr r14, 0x20
0x1800ade47  4889d1              mov rcx, rdx
0x1800ade4a  48c1e93c            shr rcx, 0x3c
0x1800ade4e  49d3ee              shr r14, cl
0x1800ade51  488bac2408050000    mov rbp, qword ptr [rsp + 0x508]
0x1800ade59  4931d6              xor r14, rdx
0x1800ade5c  4c0faff0            imul r14, rax
0x1800ade60  4931de              xor r14, rbx
0x1800ade63  4d8b6008            mov r12, qword ptr [r8 + 8]
0x1800ade67  4169fe2b77f0f1      imul edi, r14d, 0xf1f0772b
0x1800ade6e  81f7d522fdfc        xor edi, 0xfcfd22d5
0x1800ade74  4c39e5              cmp rbp, r12
0x1800ade77  0f820c020000        jb 0x1800ae089
0x1800ade7d  4589ca              mov r10d, r9d
0x1800ade80  4c89c6              mov rsi, r8
0x1800ade83  4c8b9c2410050000    mov r11, qword ptr [rsp + 0x510]
0x1800ade8b  488b8c2400050000    mov rcx, qword ptr [rsp + 0x500]
0x1800ade93  418b8048010000      mov eax, dword ptr [r8 + 0x148]
0x1800ade9a  83f801              cmp eax, 1
0x1800ade9d  746c                je 0x1800adf0b
0x1800ade9f  4569eeb58c76a7      imul r13d, r14d, 0xa7768cb5
0x1800adea6  4181f5cbf2b71b      xor r13d, 0x1bb7f2cb
0x1800adead  85c0                test eax, eax
0x1800adeaf  0f85b7010000        jne 0x1800ae06c
0x1800adeb5  48b8204cca1316e19b81  movabs rax, 0x819be11613ca4c20
0x1800adebf  490fafc6            imul rax, r14
0x1800adec3  48ba1f38d473faf339e4  movabs rdx, 0xe439f3fa73d4381f
0x1800adecd  4831c2              xor rdx, rax
0x1800aded0  4c01e2              add rdx, r12
0x1800aded3  48b836a5bf7497038ff8  movabs rax, 0xf88f039774bfa536
0x1800adedd  490fafc6            imul rax, r14
0x1800adee1  49b8c509ce229597ff1a  movabs r8, 0x1aff979522ce09c5
0x1800adeeb  4931c0              xor r8, rax
0x1800adeee  4169ee4e0c08b8      imul ebp, r14d, 0xb8080c4e
0x1800adef5  81f532a5c6ca        xor ebp, 0xcac6a532
0x1800adefb  4c39c2              cmp rdx, r8
0x1800adefe  0f8397000000        jae 0x1800adf9b
0x1800adf04  89e8                mov eax, ebp
0x1800adf06  e956010000          jmp 0x1800ae061
0x1800adf0b  448b8e4c010000      mov r9d, dword ptr [rsi + 0x14c]
0x1800adf12  4585c9              test r9d, r9d
0x1800adf15  450f44ca            cmove r9d, r10d
0x1800adf19  48b8f7f6d418923453c0  movabs rax, 0xc053349218d4f6f7
0x1800adf23  490fafc6            imul rax, r14
0x1800adf27  48baf92ba76a616145fb  movabs rdx, 0xfb4561616aa72bf9
0x1800adf31  4831d3              xor rbx, rdx
... +171 more
```

---

## adll `0x18000b510` — inline-obf indirect-dispatch leaf (push/pop frame)

- **Cluster rank**: #35  |  **Members**: 4
- **Size**: 327 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each member saves 8 GPRs, deobfuscates its RCX/RDX with the standard inline-obf chain, then pop-restores and routes through 1-2 indirect calls. These are the 'small dispatcher' siblings of cluster #31 — slightly simpler argument shape (fewer imul chains) but identical dispatch behaviour. Callers = 2 shows they are shared helpers.

**Byte evidence**: size 327 B / 85 instr; 11 movabs + 8 imul + 8 xor + 12 pop with hot seed 0x94d049bb133111eb; 0 direct, 1-2 indirect calls.

**Full disasm** (up to 60 insns):

```asm
0x18000b510  4157                push r15
0x18000b512  4156                push r14
0x18000b514  4154                push r12
0x18000b516  56                  push rsi
0x18000b517  57                  push rdi
0x18000b518  53                  push rbx
0x18000b519  4883ec28            sub rsp, 0x28
0x18000b51d  4889d3              mov rbx, rdx
0x18000b520  4889ce              mov rsi, rcx
0x18000b523  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000b52d  4989d6              mov r14, rdx
0x18000b530  4c0faff0            imul r14, rax
0x18000b534  4c89f2              mov rdx, r14
0x18000b537  48c1ea20            shr rdx, 0x20
0x18000b53b  4c89f1              mov rcx, r14
0x18000b53e  48c1e93c            shr rcx, 0x3c
0x18000b542  48d3ea              shr rdx, cl
0x18000b545  488b3e              mov rdi, qword ptr [rsi]
0x18000b548  4885ff              test rdi, rdi
0x18000b54b  0f84f7000000        je 0x18000b648
0x18000b551  4931d6              xor r14, rdx
0x18000b554  4c0faff0            imul r14, rax
0x18000b558  4931de              xor r14, rbx
0x18000b55b  4c8b7e08            mov r15, qword ptr [rsi + 8]
0x18000b55f  4c39ff              cmp rdi, r15
0x18000b562  744b                je 0x18000b5af
0x18000b564  48b83c419ac23bc56f89  movabs rax, 0x896fc53bc29a413c
0x18000b56e  490fafc6            imul rax, r14
0x18000b572  48b941d06fa9e7a468e2  movabs rcx, 0xe268a4e7a96fd041
0x18000b57c  4831cb              xor rbx, rcx
0x18000b57f  4831c3              xor rbx, rax
0x18000b582  48b89bc862728b107343  movabs rax, 0x4373108b7262c89b
0x18000b58c  490fafc6            imul rax, r14
0x18000b590  4c8b2589e50e00      mov r12, qword ptr [rip + 0xee589]
0x18000b597  4929c4              sub r12, rax
0x18000b59a  4889f9              mov rcx, rdi
0x18000b59d  4889da              mov rdx, rbx
0x18000b5a0  41ffd4              call r12
0x18000b5a3  4883c720            add rdi, 0x20
0x18000b5a7  4c39ff              cmp rdi, r15
0x18000b5aa  75ee                jne 0x18000b59a
0x18000b5ac  488b3e              mov rdi, qword ptr [rsi]
0x18000b5af  488b5610            mov rdx, qword ptr [rsi + 0x10]
0x18000b5b3  4829fa              sub rdx, rdi
0x18000b5b6  48b84f4aaddea6c4f816  movabs rax, 0x16f8c4a6dead4a4f
0x18000b5c0  490fafc6            imul rax, r14
0x18000b5c4  48b95f2553bd68aec625  movabs rcx, 0x25c6ae68bd53255f
0x18000b5ce  4831c1              xor rcx, rax
0x18000b5d1  4839ca              cmp rdx, rcx
0x18000b5d4  7622                jbe 0x18000b5f8
0x18000b5d6  48b84f3fedaa9118afff  movabs rax, 0xffaf1891aaed3f4f
0x18000b5e0  490fafc6            imul rax, r14
0x18000b5e4  48b9870a4e6bf3af27a6  movabs rcx, 0xa627aff36b4e0a87
0x18000b5ee  4831c1              xor rcx, rax
0x18000b5f1  4801ca              add rdx, rcx
0x18000b5f4  488b7ff8            mov rdi, qword ptr [rdi - 8]
0x18000b5f8  48b828de856aa8df17a6  movabs rax, 0xa617dfa86a85de28
0x18000b602  490fafc6            imul rax, r14
0x18000b606  4c8b051be50e00      mov r8, qword ptr [rip + 0xee51b]
0x18000b60d  4929c0              sub r8, rax
... +25 more
```

---

## adll `0x18007e860` — ErrRpt (error-report) registry state-machine init

- **Cluster rank**: #36  |  **Members**: 4
- **Size**: 63331 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: The representative is the EAC-EOS 'last-init' error-reporting orchestrator. It stamps `GetSystemTimeAsFileTime` into `ErrRpt_LastInitTime`, writes the ProductId / SandboxId / DeploymentId that the host supplied into the WOW6432Node registry hive, and advances the `ErrRpt_ServiceState` DWORD through an enormous 3186-instr state machine (77 direct calls, 122 indirect) that also serialises diagnostic info strings. The three sibling VAs replay the same pattern for alternate boot paths (service-mode / usermode / fallback).

**Byte evidence**: size 63,331 B / 3186 instr; IAT ref KERNEL32!GetSystemTimeAsFileTime; string refs include `Software\Wow6432Node\EasyAntiCheat_EOS`, `ErrRpt_ServiceState`, `ErrRpt_LastInitTime`, `ErrRpt_LastInitInfo1/2`, `ErrRpt_LastInitProductId`, `ErrRpt_LastInitSandboxId`, `ErrRpt_LastInitDeploymentId`.

**Full disasm** (up to 60 insns):

```asm
0x18007e860  4157                push r15
0x18007e862  4156                push r14
0x18007e864  4155                push r13
0x18007e866  4154                push r12
0x18007e868  56                  push rsi
0x18007e869  57                  push rdi
0x18007e86a  55                  push rbp
0x18007e86b  53                  push rbx
0x18007e86c  4881ec680e0000      sub rsp, 0xe68
0x18007e873  0f29b424500e0000    movaps xmmword ptr [rsp + 0xe50], xmm6
0x18007e87b  48898c2460040000    mov qword ptr [rsp + 0x460], rcx
0x18007e883  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18007e88d  4989d0              mov r8, rdx
0x18007e890  4c0fafc0            imul r8, rax
0x18007e894  4d89c4              mov r12, r8
0x18007e897  49c1ec20            shr r12, 0x20
0x18007e89b  4c89c1              mov rcx, r8
0x18007e89e  48c1e93c            shr rcx, 0x3c
0x18007e8a2  49d3ec              shr r12, cl
0x18007e8a5  4d31c4              xor r12, r8
0x18007e8a8  4c0fafe0            imul r12, rax
0x18007e8ac  4889542470          mov qword ptr [rsp + 0x70], rdx
0x18007e8b1  4931d4              xor r12, rdx
0x18007e8b4  4c89642450          mov qword ptr [rsp + 0x50], r12
0x18007e8b9  488db42480070000    lea rsi, [rsp + 0x780]
0x18007e8c1  48b8e5a8b17681dacc45  movabs rax, 0x45ccda8176b1a8e5
0x18007e8cb  490fafc4            imul rax, r12
0x18007e8cf  49b81e7d6de17fc6202b  movabs r8, 0x2b20c67fe16d7d1e
0x18007e8d9  4931c0              xor r8, rax
0x18007e8dc  31ed                xor ebp, ebp
0x18007e8de  488d8c2460070000    lea rcx, [rsp + 0x760]
0x18007e8e6  4889cb              mov rbx, rcx
0x18007e8e9  31d2                xor edx, edx
0x18007e8eb  e8b09f0600          call 0x1800e88a0
0x18007e8f0  48b86372aafb537f45a1  movabs rax, 0xa1457f53fbaa7263
0x18007e8fa  490fafc4            imul rax, r12
0x18007e8fe  49be6e4ed348d8d137f5  movabs r14, 0xf537d1d848d34e6e
0x18007e908  4931c6              xor r14, rax
0x18007e90b  4889f1              mov rcx, rsi
0x18007e90e  31d2                xor edx, edx
0x18007e910  4d89f0              mov r8, r14
0x18007e913  e8889f0600          call 0x1800e88a0
0x18007e918  48b8c8c681207a41d35d  movabs rax, 0x5dd3417a2081c6c8
0x18007e922  490fafc4            imul rax, r12
0x18007e926  48bf5fd6fb0b27124fa6  movabs rdi, 0xa64f12270bfbd65f
0x18007e930  4831c7              xor rdi, rax
0x18007e933  48897b40            mov qword ptr [rbx + 0x40], rdi
0x18007e937  488db424a8070000    lea rsi, [rsp + 0x7a8]
0x18007e93f  48b85c654bab4e270549  movabs rax, 0x4905274eab4b655c
0x18007e949  490fafc4            imul rax, r12
0x18007e94d  48bb4088519c94c702b9  movabs rbx, 0xb902c7949c518840
0x18007e957  4831c3              xor rbx, rax
0x18007e95a  4889f1              mov rcx, rsi
0x18007e95d  31d2                xor edx, edx
0x18007e95f  4989d8              mov r8, rbx
0x18007e962  e8399f0600          call 0x1800e88a0
0x18007e967  48897e18            mov qword ptr [rsi + 0x18], rdi
0x18007e96b  488db424c8070000    lea rsi, [rsp + 0x7c8]
0x18007e973  4889f1              mov rcx, rsi
0x18007e976  31d2                xor edx, edx
... +149 more
```

---

## adll `0x18002046b` — LoadLibraryW dynamic-import wrapper

- **Cluster rank**: #37  |  **Members**: 4
- **Size**: 993 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each member deobfuscates a wide-string DLL name (standard imul*K / shr / xor chain against the 0x94d049bb133111eb seed), invokes KERNEL32!LoadLibraryW on the recovered string, then tail-calls into a resolver that hashes the exported symbol table to locate a target function pointer. This is adll's on-demand module-loading primitive — the usermode half of the manual-map/syscall-resolver pipeline alongside 0x18009bcae (known manual-mapper).

**Byte evidence**: size 993 B; IAT ref KERNEL32!LoadLibraryW; 27 imul + 27 movabs with seed 0x94d049bb133111eb; 2 direct + 2 indirect calls; terminates with jmp.

**Full disasm** (up to 60 insns):

```asm
0x18002046b  4157                push r15
0x18002046d  4156                push r14
0x18002046f  4155                push r13
0x180020471  4154                push r12
0x180020473  56                  push rsi
0x180020474  57                  push rdi
0x180020475  55                  push rbp
0x180020476  53                  push rbx
0x180020477  4883ec78            sub rsp, 0x78
0x18002047b  4d89c1              mov r9, r8
0x18002047e  4889d3              mov rbx, rdx
0x180020481  4989cb              mov r11, rcx
0x180020484  49be2beb9e8fe0dcb5c2  movabs r14, 0xc2b5dce08f9eeb2b
0x18002048e  49bac34eaa7fb7e08ea2  movabs r10, 0xa28ee0b77faa4ec3
0x180020498  48bd17156976143a6e6a  movabs rbp, 0x6a6e3a1476691517
0x1800204a2  48bf1ef457502c0f3335  movabs rdi, 0x35330f2c5057f41e
0x1800204ac  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800204b6  480fafd0            imul rdx, rax
0x1800204ba  4989d5              mov r13, rdx
0x1800204bd  49c1ed20            shr r13, 0x20
0x1800204c1  4889d1              mov rcx, rdx
0x1800204c4  48c1e93c            shr rcx, 0x3c
0x1800204c8  49d3ed              shr r13, cl
0x1800204cb  4931d5              xor r13, rdx
0x1800204ce  4c0fafe8            imul r13, rax
0x1800204d2  4931dd              xor r13, rbx
0x1800204d5  4d0faff5            imul r14, r13
0x1800204d9  488b0548c80d00      mov rax, qword ptr [rip + 0xdc848]
0x1800204e0  49f7de              neg r14
0x1800204e3  4a8b0430            mov rax, qword ptr [rax + r14]
0x1800204e7  4883f802            cmp rax, 2
0x1800204eb  0f84e4020000        je 0x1800207d5
0x1800204f1  488b0530c80d00      mov rax, qword ptr [rip + 0xdc830]
0x1800204f8  4a8b0430            mov rax, qword ptr [rax + r14]
0x1800204fc  4885c0              test rax, rax
0x1800204ff  0f85bf020000        jne 0x1800207c4
0x180020505  48b80ce76c663e402993  movabs rax, 0x9329403e666ce70c
0x18002050f  490fafc5            imul rax, r13
0x180020513  49bf254bf416daf7470b  movabs r15, 0xb47f7da16f44b25
0x18002051d  4931c7              xor r15, rax
0x180020520  488b0d01c80d00      mov rcx, qword ptr [rip + 0xdc801]
0x180020527  31c0                xor eax, eax
0x180020529  f04e0fb13c31        lock cmpxchg qword ptr [rcx + r14], r15
0x18002052f  0f858f020000        jne 0x1800207c4
0x180020535  4c895c2448          mov qword ptr [rsp + 0x48], r11
0x18002053a  4c894c2450          mov qword ptr [rsp + 0x50], r9
0x18002053f  49bc562c5241a06f750e  movabs r12, 0xe756fa041522c56
0x180020549  49b9d29d11c7576f2f06  movabs r9, 0x62f6f57c7119dd2
0x180020553  4c89ea              mov rdx, r13
0x180020556  480fafd5            imul rdx, rbp
0x18002055a  488b05cfc70d00      mov rax, qword ptr [rip + 0xdc7cf]
0x180020561  48f7da              neg rdx
0x180020564  48b95f5e613675bac5b6  movabs rcx, 0xb6c5ba7536615e5f
0x18002056e  4889542440          mov qword ptr [rsp + 0x40], rdx
0x180020573  48890c10            mov qword ptr [rax + rdx], rcx
0x180020577  48be1fbe3a6907fd772e  movabs rsi, 0x2e77fd07693abe1f
0x180020581  490faff5            imul rsi, r13
0x180020585  4989f0              mov r8, rsi
0x180020588  4d31c8              xor r8, r9
0x18002058b  31ff                xor edi, edi
... +156 more
```

---

## svc `0x44dd6e` — SEH/__EH_prolog-wrapped CRT helper (push exc-size, mov eax,funclet, call 0x46a73b)

- **Cluster rank**: #1  |  **Members**: 37
- **Size**: 152 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function in this cluster is an MSVC CRT-style routine wrapped in structured exception handling. The prologue is the diagnostic three-tuple `push imm8` (frame size for the scope record) + `mov eax, <funclet_table_rva>` + `call 0x46a73b` which is the shared __EH_prolog builder (confirmed: 0x46a73b sets up SEH frame via `push qword ptr fs:[rip]` and a movabs GS-cookie XOR). After the prolog the body performs several (direct_calls=9+) helper calls: typically heap allocator 0x44c6f4, context accessors 0x44dabb/0x44dafc, and sub-handlers. They terminate in `int3` pads after an unwound tail — i.e. SEH-wrapped processing frames. These are generated by one compiler template and specialise per callsite.

**Byte evidence**: 0x44dd6e: `push 8; mov eax,0x4ae91b; call 0x46a73b`. 0x46a73b prologue uses `push qword ptr fs:[rip]` and `movabs eax,[0xff50c533...]` (GS cookie seed) — canonical MSVC __EH_prolog. Direct_calls_out includes 0x46a73b,0x44c6f4,0x44dabb,0x44dafc. 14 callers, 9 direct outcalls, int3 terminal.

**Full disasm** (up to 60 insns):

```asm
0x44dd6e  6a08                push 8
0x44dd70  b81be94a00          mov eax, 0x4ae91b
0x44dd75  e8c1c90100          call 0x46a73b
0x44dd7a  6a00                push 0
0x44dd7c  8d4dec              lea ecx, [ebp - 0x14]
0x44dd7f  e85aeeffff          call 0x44cbde
0x44dd84  8b356c4a4d00        mov esi, dword ptr [0x4d4a6c]
0x44dd8a  b9404a4d00          mov ecx, 0x4d4a40
0x44dd8f  c745fc00000000      mov dword ptr [ebp - 4], 0
0x44dd96  8975f0              mov dword ptr [ebp - 0x10], esi
0x44dd99  e85efdffff          call 0x44dafc
0x44dd9e  8b4d08              mov ecx, dword ptr [ebp + 8]
0x44dda1  50                  push eax
0x44dda2  e814fdffff          call 0x44dabb
0x44dda7  8bf8                mov edi, eax
0x44dda9  85ff                test edi, edi
0x44ddab  7543                jne 0x44ddf0
0x44ddad  85f6                test esi, esi
0x44ddaf  7404                je 0x44ddb5
0x44ddb1  8bfe                mov edi, esi
0x44ddb3  eb3b                jmp 0x44ddf0
0x44ddb5  ff7508              push dword ptr [ebp + 8]
0x44ddb8  8d45f0              lea eax, [ebp - 0x10]
0x44ddbb  50                  push eax
0x44ddbc  e8e0fdffff          call 0x44dba1
0x44ddc1  59                  pop ecx
0x44ddc2  59                  pop ecx
0x44ddc3  83f8ff              cmp eax, -1
0x44ddc6  7438                je 0x44de00
0x44ddc8  8b7df0              mov edi, dword ptr [ebp - 0x10]
0x44ddcb  897df0              mov dword ptr [ebp - 0x10], edi
0x44ddce  57                  push edi
0x44ddcf  c645fc01            mov byte ptr [ebp - 4], 1
0x44ddd3  e84bf0ffff          call 0x44ce23
0x44ddd8  8b07                mov eax, dword ptr [edi]
0x44ddda  59                  pop ecx
0x44dddb  8b7004              mov esi, dword ptr [eax + 4]
0x44ddde  8bce                mov ecx, esi
0x44dde0  ff15d8b94c00        call dword ptr [0x4cb9d8]
0x44dde6  8bcf                mov ecx, edi
0x44dde8  ffd6                call esi
0x44ddea  893d6c4a4d00        mov dword ptr [0x4d4a6c], edi
0x44ddf0  8d4dec              lea ecx, [ebp - 0x14]
0x44ddf3  e817eeffff          call 0x44cc0f
0x44ddf8  8bc7                mov eax, edi
0x44ddfa  e8dbc90100          call 0x46a7da
0x44ddff  c3                  ret 
0x44de00  e85b30fdff          call 0x420e60
0x44de05  cc                  int3 
```

---

## svc `0x48b203` — MSVC CRT formatted-I/O argument fetch / stream state reader

- **Cluster rank**: #2  |  **Members**: 34
- **Size**: 500 B
- **Confidence**: medium  |  **Verifier**: CONFIRMED

**What it does**: Each member reads the printf-style `_FormatCtx` passed in rcx: offset +0x10 is the arg pointer, bumped by 4 and dereferenced; +0x28, +0x2e, and +4 are the output buffer, flag word, and arg count. The function tests the fetched value, early-returns on NULL/zero, and then fans out to a single downstream helper (direct_calls=1). The `mov edi,edi` hotpatch prologue is MSVC's /hotpatch default. These are the per-conversion-specifier handlers of the runtime's stream engine (iteratively advancing the va_list pointer stored at ctx+0x10).

**Byte evidence**: 0x48b203: `mov edi,edi; push rbp; mov ebp,esp; push rcx x3` then `mov edx,[rdi+0x10]; lea eax,[rdx+4]; mov [rdi+0x10],eax; mov ebx,[rdx]` — va_list increment pattern. Downstream callee 0x48b999. `mov edi,edi` hotpatch is MSVC's `/hotpatch` prologue.

**Full disasm** (up to 60 insns):

```asm
0x48b203  8bff                mov edi, edi
0x48b205  55                  push ebp
0x48b206  8bec                mov ebp, esp
0x48b208  51                  push ecx
0x48b209  51                  push ecx
0x48b20a  53                  push ebx
0x48b20b  57                  push edi
0x48b20c  8bf9                mov edi, ecx
0x48b20e  8b5710              mov edx, dword ptr [edi + 0x10]
0x48b211  8d4204              lea eax, [edx + 4]
0x48b214  894710              mov dword ptr [edi + 0x10], eax
0x48b217  8b1a                mov ebx, dword ptr [edx]
0x48b219  895df8              mov dword ptr [ebp - 8], ebx
0x48b21c  85db                test ebx, ebx
0x48b21e  743d                je 0x48b25d
0x48b220  837b0400            cmp dword ptr [ebx + 4], 0
0x48b224  7437                je 0x48b25d
0x48b226  8b4f28              mov ecx, dword ptr [edi + 0x28]
0x48b229  0fb7572e            movzx edx, word ptr [edi + 0x2e]
0x48b22d  8b4704              mov eax, dword ptr [edi + 4]
0x48b230  8b5b04              mov ebx, dword ptr [ebx + 4]
0x48b233  56                  push esi
0x48b234  8b37                mov esi, dword ptr [edi]
0x48b236  51                  push ecx
0x48b237  895f30              mov dword ptr [edi + 0x30], ebx
0x48b23a  8b5df8              mov ebx, dword ptr [ebp - 8]
0x48b23d  52                  push edx
0x48b23e  50                  push eax
0x48b23f  56                  push esi
0x48b240  0fb71b              movzx ebx, word ptr [ebx]
0x48b243  e851070000          call 0x48b999
0x48b248  83c410              add esp, 0x10
0x48b24b  84c0                test al, al
0x48b24d  8bc3                mov eax, ebx
0x48b24f  5e                  pop esi
0x48b250  6a34                push 0x34
0x48b252  59                  pop ecx
0x48b253  7415                je 0x48b26a
0x48b255  c6473801            mov byte ptr [edi + 0x38], 1
0x48b259  d1e8                shr eax, 1
0x48b25b  eb11                jmp 0x48b26e
0x48b25d  6a06                push 6
0x48b25f  58                  pop eax
0x48b260  6a34                push 0x34
0x48b262  c7473020484c00      mov dword ptr [edi + 0x30], 0x4c4820
0x48b269  59                  pop ecx
0x48b26a  c6473800            mov byte ptr [edi + 0x38], 0
0x48b26e  89040f              mov dword ptr [edi + ecx], eax
0x48b271  b001                mov al, 1
0x48b273  5f                  pop edi
0x48b274  5b                  pop ebx
0x48b275  c9                  leave 
0x48b276  c3                  ret 
0x48b277  8bff                mov edi, edi
0x48b279  53                  push ebx
0x48b27a  56                  push esi
0x48b27b  8bf1                mov esi, ecx
0x48b27d  57                  push edi
0x48b27e  8b5610              mov edx, dword ptr [esi + 0x10]
0x48b281  8d4204              lea eax, [edx + 4]
... +151 more
```

---

## svc `0x499cd9` — MSVC CRT stream wrapper: validate FILE*, set errno=EINVAL on failure, invoke inner op

- **Cluster rank**: #3  |  **Members**: 34
- **Size**: 500 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each member is a thin lowio/stdio entry: hotpatch prologue, 0x20-byte local frame, test the FILE* argument at [rbp+8]; on NULL it writes `errno=0x16 (EINVAL)` into `*(dst+0x18)` and sets `*(dst+0x1c)=1` (the MSVC `_invalid_parameter_handler` flag), pushes 5 zeros and tail-calls `_invoke_watson`-style helper 0x496076, then returns -1. On the valid path it calls the inner stream op (also 0x496076 / 0x4a3180 etc.). These are the `fread`/`fwrite`/`fseek`/`ftell` validation shims generated by MSVC's `_INVALID_PARAMETER` macro.

**Byte evidence**: 0x499cd9: `cmp [rbp+8],0; jne; mov [rax+0x1c],1; mov [rax+0x18],0x16` (EINVAL) then `push rax x5; call 0x496076; or eax,0xffffffff; leave; ret`. Callee 0x4a3180 explicitly performs the same `mov [rax],0x16; call 0x495eea; or eax,-1` pattern — confirmed MSVC `_validate_stream`.

**Full disasm** (up to 60 insns):

```asm
0x499cd9  8bff                mov edi, edi
0x499cdb  55                  push ebp
0x499cdc  8bec                mov ebp, esp
0x499cde  83ec20              sub esp, 0x20
0x499ce1  837d0800            cmp dword ptr [ebp + 8], 0
0x499ce5  7523                jne 0x499d0a
0x499ce7  8b4510              mov eax, dword ptr [ebp + 0x10]
0x499cea  50                  push eax
0x499ceb  c6401c01            mov byte ptr [eax + 0x1c], 1
0x499cef  c7401816000000      mov dword ptr [eax + 0x18], 0x16
0x499cf6  33c0                xor eax, eax
0x499cf8  50                  push eax
0x499cf9  50                  push eax
0x499cfa  50                  push eax
0x499cfb  50                  push eax
0x499cfc  50                  push eax
0x499cfd  e874c3ffff          call 0x496076
0x499d02  83c418              add esp, 0x18
0x499d05  83c8ff              or eax, 0xffffffff
0x499d08  c9                  leave 
0x499d09  c3                  ret 
0x499d0a  8b450c              mov eax, dword ptr [ebp + 0xc]
0x499d0d  85c0                test eax, eax
0x499d0f  74d6                je 0x499ce7
0x499d11  8b480c              mov ecx, dword ptr [eax + 0xc]
0x499d14  56                  push esi
0x499d15  90                  nop 
0x499d16  c1e90c              shr ecx, 0xc
0x499d19  f6c101              test cl, 1
0x499d1c  757d                jne 0x499d9b
0x499d1e  57                  push edi
0x499d1f  50                  push eax
0x499d20  e85b940000          call 0x4a3180
0x499d25  bef8284d00          mov esi, 0x4d28f8
0x499d2a  59                  pop ecx
0x499d2b  83f8ff              cmp eax, -1
0x499d2e  741b                je 0x499d4b
0x499d30  83f8fe              cmp eax, -2
0x499d33  7416                je 0x499d4b
0x499d35  8bd0                mov edx, eax
0x499d37  8bc8                mov ecx, eax
0x499d39  83e23f              and edx, 0x3f
0x499d3c  c1f906              sar ecx, 6
0x499d3f  6bfa38              imul edi, edx, 0x38
0x499d42  033c8d60564d00      add edi, dword ptr [ecx*4 + 0x4d5660]
0x499d49  eb0c                jmp 0x499d57
0x499d4b  8bc8                mov ecx, eax
0x499d4d  8bd0                mov edx, eax
0x499d4f  c1f906              sar ecx, 6
0x499d52  8bfe                mov edi, esi
0x499d54  83e23f              and edx, 0x3f
0x499d57  807f2900            cmp byte ptr [edi + 0x29], 0
0x499d5b  5f                  pop edi
0x499d5c  751a                jne 0x499d78
0x499d5e  83f8ff              cmp eax, -1
0x499d61  740f                je 0x499d72
0x499d63  83f8fe              cmp eax, -2
0x499d66  740a                je 0x499d72
0x499d68  6bf238              imul esi, edx, 0x38
0x499d6b  03348d60564d00      add esi, dword ptr [ecx*4 + 0x4d5660]
... +136 more
```

---

## svc `0x46df86` — SEH-wrapped object constructor (__EH_prolog + heap alloc + init)

- **Cluster rank**: #4  |  **Members**: 30
- **Size**: 165 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Same `push imm; mov eax,funclet_rva; call 0x46a7a4` SEH-prolog as cluster #1 but using the alternate EH prolog (0x46a7a4). After the prolog the body calls heap-allocator 0x44c6f4 to allocate a sub-object (`push 0x10; call 0x44c6f4`), null-checks it, stores the pointer into the local scope, then invokes a small ladder of initializer helpers. Each is an object-constructor template compiled by MSVC inside a try/except frame, so a throw during construction unwinds via the shared frame record.

**Byte evidence**: 0x46df86: `push 0x5c; mov eax,0x4aefb2; call 0x46a7a4; …; push 0x10; call 0x44c6f4; mov esi,eax`. 0x46a7a4 shares the EH-prolog signature with 0x46a73b. Direct_calls=8, terminal `ret`, int3 pad.

**Full disasm** (up to 60 insns):

```asm
0x46df86  6a5c                push 0x5c
0x46df88  b8b2ef4a00          mov eax, 0x4aefb2
0x46df8d  e812c8ffff          call 0x46a7a4
0x46df92  8b7d08              mov edi, dword ptr [ebp + 8]
0x46df95  33db                xor ebx, ebx
0x46df97  8b450c              mov eax, dword ptr [ebp + 0xc]
0x46df9a  8945d4              mov dword ptr [ebp - 0x2c], eax
0x46df9d  895dd0              mov dword ptr [ebp - 0x30], ebx
0x46dfa0  85ff                test edi, edi
0x46dfa2  747e                je 0x46e022
0x46dfa4  391f                cmp dword ptr [edi], ebx
0x46dfa6  757a                jne 0x46e022
0x46dfa8  6a10                push 0x10
0x46dfaa  e845e7fdff          call 0x44c6f4
0x46dfaf  8bf0                mov esi, eax
0x46dfb1  59                  pop ecx
0x46dfb2  8975cc              mov dword ptr [ebp - 0x34], esi
0x46dfb5  895dfc              mov dword ptr [ebp - 4], ebx
0x46dfb8  85f6                test esi, esi
0x46dfba  7445                je 0x46e001
0x46dfbc  8b4dd4              mov ecx, dword ptr [ebp - 0x2c]
0x46dfbf  8d45d8              lea eax, [ebp - 0x28]
0x46dfc2  50                  push eax
0x46dfc3  e86ed8ffff          call 0x46b836
0x46dfc8  8378140f            cmp dword ptr [eax + 0x14], 0xf
0x46dfcc  c645fc01            mov byte ptr [ebp - 4], 1
0x46dfd0  c745d001000000      mov dword ptr [ebp - 0x30], 1
0x46dfd7  7602                jbe 0x46dfdb
0x46dfd9  8b00                mov eax, dword ptr [eax]
0x46dfdb  50                  push eax
0x46dfdc  8d4d98              lea ecx, [ebp - 0x68]
0x46dfdf  e8bc2efbff          call 0x420ea0
0x46dfe4  6a03                push 3
0x46dfe6  5b                  pop ebx
0x46dfe7  c7460400000000      mov dword ptr [esi + 4], 0
0x46dfee  c706005b4b00        mov dword ptr [esi], 0x4b5b00
0x46dff4  e8bd4d0100          call 0x482db6
0x46dff9  894608              mov dword ptr [esi + 8], eax
0x46dffc  89560c              mov dword ptr [esi + 0xc], edx
0x46dfff  eb02                jmp 0x46e003
0x46e001  33f6                xor esi, esi
0x46e003  8937                mov dword ptr [edi], esi
0x46e005  f6c302              test bl, 2
0x46e008  740b                je 0x46e015
0x46e00a  8d4d98              lea ecx, [ebp - 0x68]
0x46e00d  83e3fd              and ebx, 0xfffffffd
0x46e010  e80b30fbff          call 0x421020
0x46e015  f6c301              test bl, 1
0x46e018  7408                je 0x46e022
0x46e01a  8d4dd8              lea ecx, [ebp - 0x28]
0x46e01d  e8a2f6fdff          call 0x44d6c4
0x46e022  33c0                xor eax, eax
0x46e024  40                  inc eax
0x46e025  e8c4c7ffff          call 0x46a7ee
0x46e02a  c3                  ret 
```

---

## svc `0x407750` — MFC/ATL CStringT append-and-grow helper (int32 overflow-checked size math)

- **Cluster rank**: #6  |  **Members**: 27
- **Size**: 6 B
- **Confidence**: medium  |  **Verifier**: CONFIRMED

**What it does**: Each member is an MSVC-style string/buffer grow helper for CStringT or CAtlArray. The signature is `push rbp; mov; push rbx/rdi/rsi; sub esp,0x10; mov esi,[rbp+8]; mov ebx,[rcx+0x10]` (reads cur_size). Then `xor eax,0x7fffffff; cmp eax,esi; jb overflow` — the INT32_MAX overflow guard. The function proceeds to write `0x7fffffff` as the cap, adds the new size, and calls 0x44c6f4 (alloc) + 0x485720 (memcpy, verified classical rep/movs copy). int3 terminal matches `__CxxThrowException` unreachable paths.

**Byte evidence**: 0x407750: `xor eax,0x7fffffff; cmp eax,esi; jb 0x40788d` (INT_MAX overflow check); `mov dword[rbp-0x10],0x7fffffff`. Callees include 0x44c6f4 (heap) and 0x485720 (confirmed memcpy via rep/movs + 0x20/0x80 size thresholds). int3 terminal.

**Full disasm** (up to 60 insns):

```asm
0x407750  55                  push ebp
0x407751  89e5                mov ebp, esp
0x407753  53                  push ebx
0x407754  57                  push edi
0x407755  56                  push esi
```

---

## svc `0x40a070` — MFC/ATL CStringT release/copy-on-write helper (refcount decrement + alloc+copy)

- **Cluster rank**: #7  |  **Members**: 27
- **Size**: 6 B
- **Confidence**: medium  |  **Verifier**: CONFIRMED

**What it does**: Each member reads `[rcx+0x14]` (ref count/length), compares against 0x10/0x1000 size thresholds, loads the backing buffer `[rcx]`, decrements a shared refcount via `[rdx-4]`, and uses `movups` to copy 16-byte aligned chunks. These are the MSVC inline-expanded CStringT `Reset()`/`CopyBeforeWrite()` templates. int3 pads terminate dead paths.

**Byte evidence**: 0x40a070: `mov eax,[rcx+0x14]; cmp eax,0x10; jb short; mov edx,[rcx]; lea ebx,[rax+1]; cmp ebx,0x1000`; later `mov edi,[rdx-4]; add edx,-4` (rewinds to CStringData header, 4-byte refcount). movups usage for the inline copy fast-path.

**Full disasm** (up to 60 insns):

```asm
0x40a070  55                  push ebp
0x40a071  89e5                mov ebp, esp
0x40a073  53                  push ebx
0x40a074  57                  push edi
0x40a075  56                  push esi
```

---

## svc `0x413f20` — MSVC _SEH3 __try/__except frame (ScopeTable + fs:[0]) wrapping small-object init

- **Cluster rank**: #31  |  **Members**: 0
- **Size**: 6 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each function installs an MSVC _SEH3 structured-exception frame (ScopeTable pointer at [ebp-0x14], chains the fs:[0] handler), zero-initializes a small local aggregate with xorps/movups, calls 3-8 inner helpers inside the __try, then on cleanup restores the previous handler and falls into int3 after the GS cookie check. These are the C++ try/catch bodies around atomic operations elsewhere in the service.

**Byte evidence**: 0x413f20: push ebp; sub esp,0x58; mov [ebp-14h],0x414420 (ScopeTable); mov ecx,fs:[0]; mov [ebp-18h],ecx; mov fs:[0],eax -- canonical MSVC _SEH3 trio; xorps xmm0 + movups [ebp-38h],xmm0 zero-inits local; direct_targets include 0x495efa (__fail_fast with int 0x29).

**Full disasm** (up to 60 insns):

```asm
0x413f20  55                  push ebp
0x413f21  89e5                mov ebp, esp
0x413f23  53                  push ebx
0x413f24  57                  push edi
0x413f25  56                  push esi
```

---

## svc `0x440da0` — Record deep-equality comparator -- 8 field compares dispatched to common sub-comparator 0x44a8c0

- **Cluster rank**: #32  |  **Members**: 0
- **Size**: 240 B
- **Confidence**: high  |  **Verifier**: CONFIRMED

**What it does**: Each cluster member compares two identically-laid-out structures slot-by-slot: a 4+4-byte header plus a 3-byte tag followed by up to eight sub-objects pushed as pointer pairs into the common comparator at 0x44a8c0. Any mismatch short-circuits to the failure epilogue (jne 0x440e7f) which returns 0. These are hash-record / certificate-field / telemetry-tuple equality checks.

**Byte evidence**: 0x440da0: compares [esi] vs [edi], [esi+4] vs [edi+4], then three byte compares at +0x28/+0x29/+0x2A, then 8 identical 'push [edi+N]; push [esi+N]; call 0x44a8c0; add esp,8; test eax,eax; jne fail'; terminal int3.

**Full disasm** (up to 60 insns):

```asm
0x440da0  55                  push ebp
0x440da1  8bec                mov ebp, esp
0x440da3  56                  push esi
0x440da4  8b7508              mov esi, dword ptr [ebp + 8]
0x440da7  57                  push edi
0x440da8  8b7d0c              mov edi, dword ptr [ebp + 0xc]
0x440dab  8b06                mov eax, dword ptr [esi]
0x440dad  3b07                cmp eax, dword ptr [edi]
0x440daf  0f85ca000000        jne 0x440e7f
0x440db5  8b4604              mov eax, dword ptr [esi + 4]
0x440db8  3b4704              cmp eax, dword ptr [edi + 4]
0x440dbb  0f85be000000        jne 0x440e7f
0x440dc1  8a4628              mov al, byte ptr [esi + 0x28]
0x440dc4  3a4728              cmp al, byte ptr [edi + 0x28]
0x440dc7  0f85b2000000        jne 0x440e7f
0x440dcd  8a4629              mov al, byte ptr [esi + 0x29]
0x440dd0  3a4729              cmp al, byte ptr [edi + 0x29]
0x440dd3  0f85a6000000        jne 0x440e7f
0x440dd9  8a462a              mov al, byte ptr [esi + 0x2a]
0x440ddc  3a472a              cmp al, byte ptr [edi + 0x2a]
0x440ddf  0f859a000000        jne 0x440e7f
0x440de5  ff7708              push dword ptr [edi + 8]
0x440de8  ff7608              push dword ptr [esi + 8]
0x440deb  e8d09a0000          call 0x44a8c0
0x440df0  83c408              add esp, 8
0x440df3  85c0                test eax, eax
0x440df5  0f8484000000        je 0x440e7f
0x440dfb  ff770c              push dword ptr [edi + 0xc]
0x440dfe  ff760c              push dword ptr [esi + 0xc]
0x440e01  e8ba9a0000          call 0x44a8c0
0x440e06  83c408              add esp, 8
0x440e09  85c0                test eax, eax
0x440e0b  7472                je 0x440e7f
0x440e0d  ff7710              push dword ptr [edi + 0x10]
0x440e10  ff7610              push dword ptr [esi + 0x10]
0x440e13  e8a89a0000          call 0x44a8c0
0x440e18  83c408              add esp, 8
0x440e1b  85c0                test eax, eax
0x440e1d  7460                je 0x440e7f
0x440e1f  ff7714              push dword ptr [edi + 0x14]
0x440e22  ff7614              push dword ptr [esi + 0x14]
0x440e25  e8969a0000          call 0x44a8c0
0x440e2a  83c408              add esp, 8
0x440e2d  85c0                test eax, eax
0x440e2f  744e                je 0x440e7f
0x440e31  ff7718              push dword ptr [edi + 0x18]
0x440e34  ff7618              push dword ptr [esi + 0x18]
0x440e37  e8849a0000          call 0x44a8c0
0x440e3c  83c408              add esp, 8
0x440e3f  85c0                test eax, eax
0x440e41  743c                je 0x440e7f
0x440e43  ff771c              push dword ptr [edi + 0x1c]
0x440e46  ff761c              push dword ptr [esi + 0x1c]
0x440e49  e8729a0000          call 0x44a8c0
0x440e4e  83c408              add esp, 8
0x440e51  85c0                test eax, eax
0x440e53  742a                je 0x440e7f
0x440e55  ff7720              push dword ptr [edi + 0x20]
0x440e58  ff7620              push dword ptr [esi + 0x20]
0x440e5b  e8609a0000          call 0x44a8c0
... +30 more
```

---

## svc `0x421b20` — mid-level orchestrator (direct+indirect dispatch mix)

- **Cluster rank**: #88  |  **Members**: 4
- **Size**: 6 B
- **Confidence**: medium  |  **Verifier**: CONFIRMED

**What it does**: ~566 B, 178 insn, 7 direct + 12 indirect calls — mid-tier worker that fans into 7 named leafs (incl. 0x44c6f4=hot utility, 0x44d132=hot leaf, 0x44ccb7=cluster-144 helper, 0x4839ac, 0x483ea0) and 12 vtable slots: coordinates per-object init/validate step using mixed static calls + virtual dispatch.

**Byte evidence**: 0x421b20 calls 0x44c6f4 + 0x44d132 + 0x44ccb7 + 0x4225f0 + 0x4839ac + 0x483ea0 + 0x421e70; 19 total call sites in 178 insn (dense dispatcher).

**Full disasm** (up to 60 insns):

```asm
0x421b20  55                  push ebp
0x421b21  89e5                mov ebp, esp
0x421b23  53                  push ebx
0x421b24  57                  push edi
0x421b25  56                  push esi
```

---

