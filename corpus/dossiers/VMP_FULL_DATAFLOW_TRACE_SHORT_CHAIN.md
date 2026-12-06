# VMP full dataflow trace — one complete VM program

Byte-verified end-to-end execution of a short VMP chain.

## Chain identity

- VMENTER VA: `0x14046f73c`
- Initial VIP seed: `0x8ea2345f65759de4`
- First handler: `0x1416d9281`
- Dispatcher base: `0x140003DC3`
- Instructions executed: 683
- Reached natural VMEXIT (ret): **True**

## Context-slot access trace

All reads/writes to [r12+offset] during execution:

| Step | Kind | Slot | Value (for WRITE) |
|---|---|---|---|
| 1 | READ | 0x0 | ? |
| 4 | WRITE | 0x0 | 0x76beec79c45d4a04 |
| 6 | WRITE | 0x198 | 0x7e985fb74f1213d4 |
| 9 | WRITE | 0x1a0 | 0x22abc2e62e8f76c3 |
| 10 | READ | 0xc0 | ? |
| 19 | READ | 0xa8 | ? |
| 20 | READ | 0xf0 | ? |
| 21 | READ | 0x1a0 | ? |
| 573 | WRITE | 0x0 | 0xe4687ac06092dc1 |
| 574 | WRITE | 0x8 | 0x10000000 |
| 595 | WRITE | 0x50 | 0x10000000 |
| 605 | WRITE | 0xf0 | -0xc6ddebbbb17e9f2 |
| 618 | WRITE | 0x198 | 0x1c3f3c63a6d2fe38 |
| 628 | WRITE | 0x1a0 | 0x14040458a |
| 652 | READ | 0x8 | ? |
| 653 | READ | 0x10 | ? |
| 653 | READ | 0x18 | ? |
| 654 | READ | 0x20 | ? |
| 654 | READ | 0x28 | ? |
| 655 | READ | 0x30 | ? |
| 656 | READ | 0x38 | ? |
| 656 | READ | 0x40 | ? |
| 657 | READ | 0x48 | ? |

## Full per-instruction execution trace with register deltas

```
[   1] 0x1416d9281: mov rax, qword ptr [r12]                           → (no reg change)
[   2] 0x1416d9285: movabs rcx, 0xe81cb81a5ee7ac20                     → rax=0x8ea2345f65759de4
[   3] 0x1416d928f: add rcx, rax                                       → rcx=0xe81cb81a5ee7ac20
[   4] 0x1416d9292: mov qword ptr [r12], rcx                           → rcx=0x76beec79c45d4a04
[   5] 0x1416d9296: movabs rdx, 0x7e985fb74f1213d4                     → (no reg change)
[   6] 0x1416d92a0: mov qword ptr [r12 + 0x198], rdx                   → rdx=0x7e985fb74f1213d4
[   7] 0x1416d92a8: movabs rdx, 0x94098e86c919d8df                     → (no reg change)
[   8] 0x1416d92b2: add rdx, rax                                       → rdx=0x94098e86c919d8df
[   9] 0x1416d92b5: mov qword ptr [r12 + 0x1a0], rdx                   → rdx=0x22abc2e62e8f76c3
[  10] 0x1416d92bd: add rcx, qword ptr [r12 + 0xc0]                    → (no reg change)
[  11] 0x1416d92c5: movabs rax, 0x894113863bde6367                     → rcx=0x76beec7b045d87c7
[  12] 0x1416d92cf: add rax, rcx                                       → rax=0x894113863bde6367
[  13] 0x1416d92d2: jmp rax                                            → rax=0x1403beb2e
[  14] 0x1403beb2e: jmp 0x140b05bcf                                    → (no reg change)
[  15] 0x140b05bcf: push rbp                                           → (no reg change)
[  16] 0x140b05bd0: mov rbp, rsp                                       → rsp=0x7fff07fffff8
[  17] 0x140b05bd3: sub rsp, 0xc0                                      → rbp=0x7fff07fffff8
[  18] 0x140b05bda: mov qword ptr [rbp - 0x40], r12                    → rsp=0x7fff07ffff38
[  19] 0x140b05bde: mov rax, qword ptr [r12 + 0xa8]                    → (no reg change)
[  20] 0x140b05be6: mov r13, qword ptr [r12 + 0xf0]                    → rax=0x10000000
[  21] 0x140b05bee: mov rsi, qword ptr [r12 + 0x1a0]                   → r13=0x10000000
[  22] 0x140b05bf6: movabs r8, 0xd7431bdfe88f8ef0                      → rsi=0x22abc2e62e8f76c3
[  23] 0x140b05c00: xor r8, rsi                                        → r8=0xd7431bdfe88f8ef0
[  24] 0x140b05c03: movabs rcx, 0x69dbbf3375e8de72                     → r8=0xf5e8d939c600f833
[  25] 0x140b05c0d: cmp rsi, rcx                                       → rcx=0x69dbbf3375e8de72
[  26] 0x140b05c10: setb byte ptr [rbp - 1]                            → (no reg change)
[  27] 0x140b05c14: movabs rcx, 0x69dbbf3375e8de71                     → (no reg change)
[  28] 0x140b05c1e: xor edi, edi                                       → rcx=0x69dbbf3375e8de71
[  29] 0x140b05c20: cmp rsi, rcx                                       → (no reg change)
[  30] 0x140b05c23: mov qword ptr [rbp - 0x20], rsi                    → (no reg change)
[  31] 0x140b05c27: seta dil                                           → (no reg change)
[  32] 0x140b05c2b: mov qword ptr [rbp - 0x10], rdi                    → (no reg change)
[  33] 0x140b05c2f: lea rcx, [rbp - 0xc0]                              → (no reg change)
[  34] 0x140b05c36: sub rcx, rax                                       → rcx=0x7fff07ffff38
[  35] 0x140b05c39: sub rcx, r8                                        → rcx=0x7ffef7ffff38
[  36] 0x140b05c3c: movabs rdx, 0xf5e8d939c600f82b                     → rcx=0xa17a6c531ff0705
[  37] 0x140b05c46: add rdx, rcx                                       → rdx=0xf5e8d939c600f82b
[  38] 0x140b05c49: imul rdx, rdi                                      → rdx=0x7ffef7ffff30
[  39] 0x140b05c4d: movabs rcx, 0xd824caa874eb0239                     → rdx=0x0
[  40] 0x140b05c57: xor edi, edi                                       → rcx=0xd824caa874eb0239
[  41] 0x140b05c59: cmp rsi, rcx                                       → (no reg change)
[  42] 0x140b05c5c: seta dil                                           → (no reg change)
[  43] 0x140b05c60: mov qword ptr [rbp - 0x68], rdi                    → (no reg change)
[  44] 0x140b05c64: movabs rcx, 0x553f7e2e08eb7540                     → (no reg change)
[  45] 0x140b05c6e: xor rcx, rsi                                       → rcx=0x553f7e2e08eb7540
[  46] 0x140b05c71: sub rcx, r8                                        → rcx=0x7794bcc826640383
[  47] 0x140b05c74: sub rcx, rdx                                       → rcx=0x81abe38e60630b50
[  48] 0x140b05c77: movabs rsi, 0x463815d510668244                     → (no reg change)
[  49] 0x140b05c81: add rsi, rcx                                       → rsi=0x463815d510668244
[  50] 0x140b05c84: imul rsi, rdi                                      → rsi=0xc7e3f96370c98d94
[  51] 0x140b05c88: add r8, rax                                        → rsi=0x0
[  52] 0x140b05c8b: add r8, rdx                                        → r8=0xf5e8d939d600f833
[  53] 0x140b05c8e: add r8, rsi                                        → (no reg change)
[  54] 0x140b05c91: mov qword ptr [rbp - 0x18], r8                     → (no reg change)
[  55] 0x140b05c95: movabs rcx, 0x1ffffffff                            → (no reg change)
[  56] 0x140b05c9f: mov rsi, r13                                       → rcx=0x1ffffffff
[  57] 0x140b05ca2: shr rsi, 0x21                                      → rsi=0x10000000
[  58] 0x140b05ca6: movabs rdx, 0xb6a9dd2200000000                     → rsi=0x0
[  59] 0x140b05cb0: mov rax, rsi                                       → rdx=0xb6a9dd2200000000
[  60] 0x140b05cb3: mul rdx                                            → rax=0x0
[  61] 0x140b05cb6: mov rdi, rax                                       → rdx=0x0
[  62] 0x140b05cb9: and rcx, r13                                       → (no reg change)
[  63] 0x140b05cbc: lea r9, [rsi + rsi*2]                              → rcx=0x10000000
[  64] 0x140b05cc0: add r9d, edx                                       → (no reg change)
[  65] 0x140b05cc3: lea rsi, [rcx + rcx*2]                             → (no reg change)
[  66] 0x140b05cc7: movabs rdx, 0x81ffc347db54ee91                     → rsi=0x30000000
[  67] 0x140b05cd1: mov rax, rcx                                       → rdx=0x81ffc347db54ee91
[  68] 0x140b05cd4: mul rdx                                            → rax=0x10000000
[  69] 0x140b05cd7: add edx, esi                                       → rax=0x7db54ee910000000, rdx=0x81ffc34
[  70] 0x140b05cd9: add rax, rdi                                       → rdx=0x381ffc34
[  71] 0x140b05cdc: movabs rsi, 0x154e8160e                            → (no reg change)
[  72] 0x140b05ce6: lea rdi, [rax + rsi]                               → rsi=0x154e8160e
[  73] 0x140b05cea: adc edx, r9d                                       → rdi=0x7db54eea64e8160e
[  74] 0x140b05ced: mov rcx, rax                                       → (no reg change)
[  75] 0x140b05cf0: and rcx, rsi                                       → rcx=0x7db54ee910000000
[  76] 0x140b05cf3: add rcx, rcx                                       → rcx=0x110000000
[  77] 0x140b05cf6: mov r9, rdi                                        → rcx=0x220000000
[  78] 0x140b05cf9: sub rdi, rcx                                       → r9=0x7db54eea64e8160e
[  79] 0x140b05cfc: shl edx, 0x1e                                      → rdi=0x7db54ee844e8160e
[  80] 0x140b05cff: mov r12, rax                                       → rdx=0x0
[  81] 0x140b05d02: shr r12, 0x22                                      → r12=0x7db54ee910000000
[  82] 0x140b05d06: or r12d, edx                                       → r12=0x1f6d53ba
[  83] 0x140b05d09: movabs r8, 0x3ffffffff                             → (no reg change)
[  84] 0x140b05d13: and r9, r8                                         → r8=0x3ffffffff
[  85] 0x140b05d16: shr rax, 0x21                                      → r9=0x264e8160e
[  86] 0x140b05d1a: and eax, 0x713b7d6                                 → rax=0x3edaa774
[  87] 0x140b05d1f: and rdi, r8                                        → rax=0x612a754
[  88] 0x140b05d22: xor edx, edx                                       → rdi=0x44e8160e
[  89] 0x140b05d24: cmp rdi, r9                                        → (no reg change)
[  90] 0x140b05d27: seta dl                                            → (no reg change)
[  91] 0x140b05d2a: or edx, eax                                        → (no reg change)
[  92] 0x140b05d2c: cmp r9, rsi                                        → rdx=0x612a754
[  93] 0x140b05d2f: adc r12d, 0                                        → (no reg change)
[  94] 0x140b05d33: sub r12d, edx                                      → (no reg change)
[  95] 0x140b05d36: add r12d, 0x2389dbeb                               → r12=0x195aac66
[  96] 0x140b05d3d: shl r12, 0x22                                      → r12=0x3ce48851
[  97] 0x140b05d41: or r12, rdi                                        → r12=0xf392214400000000
[  98] 0x140b05d44: mov eax, 0x7fffffff                                → r12=0xf392214444e8160e
[  99] 0x140b05d49: mov r14, r13                                       → rax=0x7fffffff
[ 100] 0x140b05d4c: and r14, rax                                       → r14=0x10000000
[ 101] 0x140b05d4f: mov r15, r13                                       → (no reg change)
[ 102] 0x140b05d52: shr r15, 0x1f                                      → r15=0x10000000
[ 103] 0x140b05d56: and r15, rax                                       → r15=0x0
[ 104] 0x140b05d59: imul rbx, r15, 0x3beb5b51                          → (no reg change)
[ 105] 0x140b05d60: mov r11, rbx                                       → (no reg change)
[ 106] 0x140b05d63: shl r11, 0x1f                                      → (no reg change)
[ 107] 0x140b05d67: imul r9, r14, 0x3beb5b51                           → (no reg change)
[ 108] 0x140b05d6e: add r11, r9                                        → r9=0x3beb5b510000000
[ 109] 0x140b05d71: imul r10, r14, 0x4fe06034                          → r11=0x3beb5b510000000
[ 110] 0x140b05d78: mov rax, r10                                       → r10=0x4fe060340000000
[ 111] 0x140b05d7b: shl rax, 0x1f                                      → rax=0x4fe060340000000
[ 112] 0x140b05d7f: add rax, r11                                       → rax=0xa000000000000000
[ 113] 0x140b05d82: add rsi, 0x27b233c0                                → rax=0xa3beb5b510000000
[ 114] 0x140b05d89: and rsi, rax                                       → rsi=0x17c9a49ce
[ 115] 0x140b05d8c: add rsi, rsi                                       → rsi=0x110000000
[ 116] 0x140b05d8f: movabs rdi, 0x37c9a49ce                            → rsi=0x220000000
[ 117] 0x140b05d99: lea rdx, [rax + rdi]                               → rdi=0x37c9a49ce
[ 118] 0x140b05d9d: mov rcx, rdx                                       → rdx=0xa3beb5b88c9a49ce
[ 119] 0x140b05da0: sub rdx, rsi                                       → rcx=0xa3beb5b88c9a49ce
[ 120] 0x140b05da3: mov rsi, r13                                       → rdx=0xa3beb5b66c9a49ce
[ 121] 0x140b05da6: shr rsi, 0x3e                                      → rsi=0x10000000
[ 122] 0x140b05daa: imul esi, esi, 0x3beb5b51                          → rsi=0x0
[ 123] 0x140b05db0: add esi, r14d                                      → (no reg change)
[ 124] 0x140b05db3: imul r14d, r15d, 0x4fe06034                        → rsi=0x10000000
[ 125] 0x140b05dba: add esi, r14d                                      → r14=0x0
[ 126] 0x140b05dbd: shr rbx, 0x1f                                      → (no reg change)
[ 127] 0x140b05dc1: add ebx, esi                                       → (no reg change)
[ 128] 0x140b05dc3: shr r10, 0x1f                                      → rbx=0x10000000
[ 129] 0x140b05dc7: add r10d, ebx                                      → r10=0x9fc0c06
[ 130] 0x140b05dca: movabs rbx, 0x3fffffffffffffff                     → r10=0x19fc0c06
[ 131] 0x140b05dd4: and r11, rbx                                       → rbx=0x3fffffffffffffff
[ 132] 0x140b05dd7: and rbx, rax                                       → (no reg change)
[ 133] 0x140b05dda: and rcx, r8                                        → rbx=0x23beb5b510000000
[ 134] 0x140b05ddd: mov rsi, rbx                                       → rcx=0x8c9a49ce
[ 135] 0x140b05de0: shr rsi, 0x22                                      → rsi=0x23beb5b510000000
[ 136] 0x140b05de4: xor r14d, r14d                                     → rsi=0x8efad6d
[ 137] 0x140b05de7: cmp r9, r11                                        → (no reg change)
[ 138] 0x140b05dea: seta r14b                                          → (no reg change)
[ 139] 0x140b05dee: add r14d, r10d                                     → (no reg change)
[ 140] 0x140b05df1: xor r9d, r9d                                       → r14=0x19fc0c06
[ 141] 0x140b05df4: cmp r11, rbx                                       → r9=0x0
[ 142] 0x140b05df7: seta r9b                                           → (no reg change)
[ 143] 0x140b05dfb: add r9d, r14d                                      → (no reg change)
[ 144] 0x140b05dfe: shl r9d, 0x1c                                      → r9=0x19fc0c06
[ 145] 0x140b05e02: shr rax, 0x21                                      → r9=0x60000000
[ 146] 0x140b05e06: and eax, 0x1c90f3f7                                → rax=0x51df5ada
[ 147] 0x140b05e0b: cmp rcx, rdi                                       → rax=0x109052d2
[ 148] 0x140b05e0e: adc esi, r9d                                       → (no reg change)
[ 149] 0x140b05e11: and rdx, r8                                        → rsi=0x68efad6e
[ 150] 0x140b05e14: mov r14, qword ptr [rbp - 0x40]                    → rdx=0x26c9a49ce
[ 151] 0x140b05e18: mov rdi, qword ptr [r14 + 0x88]                    → r14=0x7fff08000008
[ 152] 0x140b05e1f: cmp rcx, rdx                                       → rdi=0x10000000
[ 153] 0x140b05e22: sbb esi, eax                                       → (no reg change)
[ 154] 0x140b05e24: add esi, 0xe4879fb                                 → rsi=0x585f5a9b
[ 155] 0x140b05e2a: shl rsi, 0x22                                      → rsi=0x66a7d496
[ 156] 0x140b05e2e: mov qword ptr [rbp - 0xb0], r12                    → rsi=0x9a9f525800000000
[ 157] 0x140b05e35: sub rdx, r12                                       → (no reg change)
[ 158] 0x140b05e38: add rdx, rsi                                       → rdx=0xc6ddebe27b233c0
[ 159] 0x140b05e3b: mov r11, rdx                                       → rdx=0xa70d311627b233c0
[ 160] 0x140b05e3e: mov qword ptr [rbp - 0xb8], rdx                    → r11=0xa70d311627b233c0
[ 161] 0x140b05e45: movabs rax, 0xecc8da7664d1a629                     → (no reg change)
[ 162] 0x140b05e4f: mov rdx, rdi                                       → rax=0xecc8da7664d1a629
[ 163] 0x140b05e52: mov r8, rdi                                        → rdx=0x10000000
[ 164] 0x140b05e55: xor rdx, rax                                       → r8=0x10000000
[ 165] 0x140b05e58: imul rdx, rax                                      → rdx=0xecc8da7674d1a629
[ 166] 0x140b05e5c: mov rcx, rdx                                       → rdx=0xc65491af52cb3291
[ 167] 0x140b05e5f: shr rcx, 0x3c                                      → rcx=0xc65491af52cb3291
[ 168] 0x140b05e63: mov rsi, rdx                                       → rcx=0xc
[ 169] 0x140b05e66: shr rsi, 0x20                                      → rsi=0xc65491af52cb3291
[ 170] 0x140b05e6a: shr rsi, cl                                        → rsi=0xc65491af
[ 171] 0x140b05e6d: movabs rdi, 0x596273a3b3476b23                     → rsi=0xc6549
[ 172] 0x140b05e77: mov r9, r8                                         → rdi=0x596273a3b3476b23
[ 173] 0x140b05e7a: xor r9, rdi                                        → r9=0x10000000
[ 174] 0x140b05e7d: imul r9, rdi                                       → r9=0x596273a3a3476b23
[ 175] 0x140b05e81: mov rcx, r9                                        → r9=0x16585d9f5c4046c9
[ 176] 0x140b05e84: shr rcx, 0x3c                                      → rcx=0x16585d9f5c4046c9
[ 177] 0x140b05e88: mov r10, r9                                        → rcx=0x1
[ 178] 0x140b05e8b: shr r10, 0x20                                      → r10=0x16585d9f5c4046c9
[ 179] 0x140b05e8f: shr r10, cl                                        → r10=0x16585d9f
[ 180] 0x140b05e92: xor rsi, rdx                                       → r10=0xb2c2ecf
[ 181] 0x140b05e95: imul rsi, rax                                      → rsi=0xc65491af52c757d8
[ 182] 0x140b05e99: xor r10, r9                                        → rsi=0xafebe5609c3b2198
[ 183] 0x140b05e9c: imul r10, rdi                                      → r10=0x16585d9f576c6806
[ 184] 0x140b05ea0: xor r10, rsi                                       → r10=0xa3955ff24ef6bad2
[ 185] 0x140b05ea3: movabs rdx, 0x70be1feabba98299                     → r10=0xc7eba92d2cd9b4a
[ 186] 0x140b05ead: add rdx, r10                                       → rdx=0x70be1feabba98299
[ 187] 0x140b05eb0: movabs rax, 0xc5b9988d5daa29a9                     → rdx=0x7d3cda7d8e771de3
[ 188] 0x140b05eba: mov rdi, r8                                        → rax=0xc5b9988d5daa29a9
[ 189] 0x140b05ebd: xor rdi, rax                                       → rdi=0x10000000
[ 190] 0x140b05ec0: imul rdi, rax                                      → rdi=0xc5b9988d4daa29a9
[ 191] 0x140b05ec4: mov rcx, rdi                                       → rdi=0xdb9704ef953b9191
[ 192] 0x140b05ec7: shr rcx, 0x3c                                      → rcx=0xdb9704ef953b9191
[ 193] 0x140b05ecb: mov r10, rdi                                       → rcx=0xd
[ 194] 0x140b05ece: shr r10, 0x20                                      → r10=0xdb9704ef953b9191
[ 195] 0x140b05ed2: shr r10, cl                                        → r10=0xdb9704ef
[ 196] 0x140b05ed5: xor r10, rdi                                       → r10=0x6dcb8
[ 197] 0x140b05ed8: imul r10, rax                                      → r10=0xdb9704ef953d4d29
[ 198] 0x140b05edc: xor r10, rsi                                       → r10=0x5f01d862790d8111
[ 199] 0x140b05edf: movabs r9, 0xa6a791546a73e8a5                      → r10=0xf0ea3d02e536a089
[ 200] 0x140b05ee9: xor r9, r10                                        → r9=0xa6a791546a73e8a5
[ 201] 0x140b05eec: movabs rax, 0x35ccac67299b6eed                     → r9=0x564dac568f45482c
[ 202] 0x140b05ef6: mov rdi, r8                                        → rax=0x35ccac67299b6eed
[ 203] 0x140b05ef9: mov qword ptr [rbp - 0xa8], r8                     → rdi=0x10000000
[ 204] 0x140b05f00: xor rdi, rax                                       → (no reg change)
[ 205] 0x140b05f03: imul rdi, rax                                      → rdi=0x35ccac67399b6eed
[ 206] 0x140b05f07: mov rcx, rdi                                       → rdi=0xbd36998c3d0e8769
[ 207] 0x140b05f0a: shr rcx, 0x3c                                      → rcx=0xbd36998c3d0e8769
[ 208] 0x140b05f0e: mov r10, rdi                                       → rcx=0xb
[ 209] 0x140b05f11: shr r10, 0x20                                      → r10=0xbd36998c3d0e8769
[ 210] 0x140b05f15: shr r10, cl                                        → r10=0xbd36998c
[ 211] 0x140b05f18: xor r10, rdi                                       → r10=0x17a6d3
[ 212] 0x140b05f1b: imul r10, rax                                      → r10=0xbd36998c3d1921ba
[ 213] 0x140b05f1f: xor r10, rsi                                       → r10=0xe935f78992602532
[ 214] 0x140b05f22: movabs rcx, 0x2f8769b72165af72                     → r10=0x46de12e90e5b04aa
[ 215] 0x140b05f2c: xor rcx, r10                                       → rcx=0x2f8769b72165af72
[ 216] 0x140b05f2f: mov rax, r11                                       → rcx=0x69597b5e2f3eabd8
[ 217] 0x140b05f32: imul rax, qword ptr [rbp - 0x68]                   → rax=0xa70d311627b233c0
[ 218] 0x140b05f37: add rax, r12                                       → rax=0x0
[ 219] 0x140b05f3a: xor edi, edi                                       → rax=0xf392214444e8160e
[ 220] 0x140b05f3c: or rcx, r9                                         → rdi=0x0
[ 221] 0x140b05f3f: sete dil                                           → rcx=0x7f5dff5eaf7febfc
[ 222] 0x140b05f43: movabs r9, 0x1233695bb972ea9b                      → (no reg change)
[ 223] 0x140b05f4d: mov r10, r8                                        → r9=0x1233695bb972ea9b
[ 224] 0x140b05f50: xor r10, r9                                        → r10=0x10000000
[ 225] 0x140b05f53: imul r10, r9                                       → r10=0x1233695ba972ea9b
[ 226] 0x140b05f57: mov rcx, r10                                       → r10=0x2ca80c321f0bb9d9
[ 227] 0x140b05f5a: shr rcx, 0x3c                                      → rcx=0x2ca80c321f0bb9d9
[ 228] 0x140b05f5e: mov r11, r10                                       → rcx=0x2
[ 229] 0x140b05f61: shr r11, 0x20                                      → r11=0x2ca80c321f0bb9d9
[ 230] 0x140b05f65: shr r11, cl                                        → r11=0x2ca80c32
[ 231] 0x140b05f68: xor r11, r10                                       → r11=0xb2a030c
[ 232] 0x140b05f6b: imul r11, r9                                       → r11=0x2ca80c321421bad5
[ 233] 0x140b05f6f: xor r11, rsi                                       → r11=0x73cc4679250cd0f7
[ 234] 0x140b05f72: movabs rcx, 0x828b3b5f623d7476                     → r11=0xdc27a319b937f16f
[ 235] 0x140b05f7c: cmp r11, rcx                                       → rcx=0x828b3b5f623d7476
[ 236] 0x140b05f7f: mov ecx, 0                                         → (no reg change)
[ 237] 0x140b05f84: sete cl                                            → rcx=0x0
[ 238] 0x140b05f87: and ecx, edi                                       → (no reg change)
[ 239] 0x140b05f89: mov r8, rcx                                        → (no reg change)
[ 240] 0x140b05f8c: mov qword ptr [rbp - 0x90], rcx                    → r8=0x0
[ 241] 0x140b05f93: movabs rdi, 0x6e2a63b888896755                     → (no reg change)
[ 242] 0x140b05f9d: mov r9, r13                                        → rdi=0x6e2a63b888896755
[ 243] 0x140b05fa0: xor r9, rdi                                        → r9=0x10000000
[ 244] 0x140b05fa3: imul r9, rdi                                       → r9=0x6e2a63b898896755
[ 245] 0x140b05fa7: mov rcx, r9                                        → r9=0x50af262f62af8239
[ 246] 0x140b05faa: shr rcx, 0x3c                                      → rcx=0x50af262f62af8239
[ 247] 0x140b05fae: mov rsi, r9                                        → rcx=0x5
[ 248] 0x140b05fb1: shr rsi, 0x20                                      → rsi=0x50af262f62af8239
[ 249] 0x140b05fb5: shr rsi, cl                                        → rsi=0x50af262f
[ 250] 0x140b05fb8: xor rsi, r9                                        → rsi=0x2857931
[ 251] 0x140b05fbb: movabs r10, 0x1988c9ddc518a92f                     → rsi=0x50af262f602afb08
[ 252] 0x140b05fc5: mov r11, r13                                       → r10=0x1988c9ddc518a92f
[ 253] 0x140b05fc8: xor r11, r10                                       → r11=0x10000000
[ 254] 0x140b05fcb: imul r11, r10                                      → r11=0x1988c9ddd518a92f
[ 255] 0x140b05fcf: mov rcx, r11                                       → r11=0x6a406a7b6e9f16a1
[ 256] 0x140b05fd2: shr rcx, 0x3c                                      → rcx=0x6a406a7b6e9f16a1
[ 257] 0x140b05fd6: mov r9, r11                                        → rcx=0x6
[ 258] 0x140b05fd9: shr r9, 0x20                                       → r9=0x6a406a7b6e9f16a1
[ 259] 0x140b05fdd: shr r9, cl                                         → r9=0x6a406a7b
[ 260] 0x140b05fe0: imul rsi, rdi                                      → r9=0x1a901a9
[ 261] 0x140b05fe4: xor r9, r11                                        → rsi=0x3a3e8f88d08d91a8
[ 262] 0x140b05fe7: imul r9, r10                                       → r9=0x6a406a7b6f361708
[ 263] 0x140b05feb: xor r9, rsi                                        → r9=0x7e4d3fc770e28278
[ 264] 0x140b05fee: movabs rdi, 0x4dddb6e95ceb9a2d                     → r9=0x4473b04fa06f13d0
[ 265] 0x140b05ff8: mov r10, r13                                       → rdi=0x4dddb6e95ceb9a2d
[ 266] 0x140b05ffb: mov r15, r13                                       → r10=0x10000000
[ 267] 0x140b05ffe: xor r10, rdi                                       → r15=0x10000000
[ 268] 0x140b06001: imul r10, rdi                                      → r10=0x4dddb6e94ceb9a2d
[ 269] 0x140b06005: mov rcx, r10                                       → r10=0xf3b417ebf3782be9
[ 270] 0x140b06008: shr rcx, 0x3c                                      → rcx=0xf3b417ebf3782be9
[ 271] 0x140b0600c: mov r11, r10                                       → rcx=0xf
[ 272] 0x140b0600f: shr r11, 0x20                                      → r11=0xf3b417ebf3782be9
[ 273] 0x140b06013: shr r11, cl                                        → r11=0xf3b417eb
[ 274] 0x140b06016: movabs rcx, 0xc049ef0ff63e897a                     → r11=0x1e768
[ 275] 0x140b06020: xor rcx, r9                                        → rcx=0xc049ef0ff63e897a
[ 276] 0x140b06023: mov r9, rcx                                        → rcx=0x843a5f4056519aaa
[ 277] 0x140b06026: mov qword ptr [rbp - 0xa0], rcx                    → r9=0x843a5f4056519aaa
[ 278] 0x140b0602d: xor r11, r10                                       → (no reg change)
[ 279] 0x140b06030: imul r11, rdi                                      → r11=0xf3b417ebf379cc81
[ 280] 0x140b06034: xor r11, rsi                                       → r11=0x77c042a727d98cad
[ 281] 0x140b06037: movabs r10, 0xb85288d9c87842be                     → r11=0x4dfecd2ff7541d05
[ 282] 0x140b06041: xor r10, r11                                       → r10=0xb85288d9c87842be
[ 283] 0x140b06044: mov qword ptr [rbp - 0x98], r10                    → r10=0xf5ac45f63f2c5fbb
[ 284] 0x140b0604b: imul rdx, r8                                       → (no reg change)
[ 285] 0x140b0604f: mov r13, qword ptr [rbp - 0x20]                    → rdx=0x0
[ 286] 0x140b06053: mov ecx, r13d                                      → r13=0x22abc2e62e8f76c3
[ 287] 0x140b06056: mov r8, qword ptr [rbp - 0x10]                     → rcx=0x2e8f76c3
[ 288] 0x140b0605a: and ecx, r8d                                       → (no reg change)
[ 289] 0x140b0605d: mov qword ptr [rbp - 0x60], rcx                    → rcx=0x0
[ 290] 0x140b06061: movabs rdi, 0xcc4aa384e80e201b                     → (no reg change)
[ 291] 0x140b0606b: sub rdi, rdx                                       → rdi=0xcc4aa384e80e201b
[ 292] 0x140b0606e: imul rdi, rcx                                      → (no reg change)
[ 293] 0x140b06072: mov rcx, r9                                        → rdi=0x0
[ 294] 0x140b06075: or rcx, r10                                        → rcx=0x843a5f4056519aaa
[ 295] 0x140b06078: sete bl                                            → rcx=0xf5be5ff67f7ddfbb
[ 296] 0x140b0607b: movabs r9, 0x4a4a72bb344eb92d                      → (no reg change)
[ 297] 0x140b06085: mov r10, r15                                       → r9=0x4a4a72bb344eb92d
[ 298] 0x140b06088: mov qword ptr [rbp - 0x28], r15                    → r10=0x10000000
[ 299] 0x140b0608c: xor r10, r9                                        → (no reg change)
[ 300] 0x140b0608f: imul r10, r9                                       → r10=0x4a4a72bb244eb92d
[ 301] 0x140b06093: mov rcx, r10                                       → r10=0xf15dc39ad55e11e9
[ 302] 0x140b06096: shr rcx, 0x3c                                      → rcx=0xf15dc39ad55e11e9
[ 303] 0x140b0609a: mov r11, r10                                       → rcx=0xf
[ 304] 0x140b0609d: shr r11, 0x20                                      → r11=0xf15dc39ad55e11e9
[ 305] 0x140b060a1: shr r11, cl                                        → r11=0xf15dc39a
[ 306] 0x140b060a4: xor r11, r10                                       → r11=0x1e2bb
[ 307] 0x140b060a7: imul r11, r9                                       → r11=0xf15dc39ad55ff352
[ 308] 0x140b060ab: and r8b, bl                                        → r11=0xdd8007f8a3b0076a
[ 309] 0x140b060ae: xor r11, rsi                                       → (no reg change)
[ 310] 0x140b060b1: movabs r9, 0xc7333f7882edb312                      → r11=0xe7be8870733d96c2
[ 311] 0x140b060bb: xor ecx, ecx                                       → r9=0xc7333f7882edb312
[ 312] 0x140b060bd: xor r9, r11                                        → rcx=0x0
[ 313] 0x140b060c0: mov qword ptr [rbp - 0x88], r9                     → r9=0x208db708f1d025d0
[ 314] 0x140b060c7: sete cl                                            → (no reg change)
[ 315] 0x140b060ca: mov rbx, rcx                                       → (no reg change)
[ 316] 0x140b060cd: movabs r9, 0x1d916b2754b19dcb                      → rbx=0x0
[ 317] 0x140b060d7: mov r10, r15                                       → r9=0x1d916b2754b19dcb
[ 318] 0x140b060da: xor r10, r9                                        → r10=0x10000000
[ 319] 0x140b060dd: imul r10, r9                                       → r10=0x1d916b2744b19dcb
[ 320] 0x140b060e1: mov rcx, r10                                       → r10=0xacb5b6c61bf89ef9
[ 321] 0x140b060e4: shr rcx, 0x3c                                      → rcx=0xacb5b6c61bf89ef9
[ 322] 0x140b060e8: mov r11, r10                                       → rcx=0xa
[ 323] 0x140b060eb: shr r11, 0x20                                      → r11=0xacb5b6c61bf89ef9
[ 324] 0x140b060ef: shr r11, cl                                        → r11=0xacb5b6c6
[ 325] 0x140b060f2: movzx ecx, r8b                                     → r11=0x2b2d6d
[ 326] 0x140b060f6: and ebx, ecx                                       → rcx=0x0
[ 327] 0x140b060f8: mov qword ptr [rbp - 0x78], rbx                    → (no reg change)
[ 328] 0x140b060fc: xor r11, r10                                       → (no reg change)
[ 329] 0x140b060ff: imul r11, r9                                       → r11=0xacb5b6c61bd3b394
[ 330] 0x140b06103: xor r11, rsi                                       → r11=0xf96d5a009f552a5c
[ 331] 0x140b06106: add rdi, rdx                                       → r11=0xc353d5884fd8bbf4
[ 332] 0x140b06109: sub r11, rdi                                       → (no reg change)
[ 333] 0x140b0610c: movabs r12, 0x172f6df6fae15a62                     → (no reg change)
[ 334] 0x140b06116: add r12, r11                                       → r12=0x172f6df6fae15a62
[ 335] 0x140b06119: imul r12, rbx                                      → r12=0xda83437f4aba1656
[ 336] 0x140b0611d: movabs rcx, 0xb31ae9f67b255919                     → r12=0x0
[ 337] 0x140b06127: cmp r13, rcx                                       → rcx=0xb31ae9f67b255919
[ 338] 0x140b0612a: mov r15, r13                                       → (no reg change)
[ 339] 0x140b0612d: seta sil                                           → r15=0x22abc2e62e8f76c3
[ 340] 0x140b06131: add r12, rdi                                       → rsi=0x3a3e8f88d08d9100
[ 341] 0x140b06134: mov rdx, qword ptr [r14 + 0xe8]                    → (no reg change)
[ 342] 0x140b0613b: movabs rdi, 0x8c5cc6ca71356a2d                     → rdx=0x10000000
[ 343] 0x140b06145: mov r8, rdx                                        → rdi=0x8c5cc6ca71356a2d
[ 344] 0x140b06148: xor r8, rdi                                        → r8=0x10000000
[ 345] 0x140b0614b: imul r8, rdi                                       → r8=0x8c5cc6ca61356a2d
[ 346] 0x140b0614f: mov rcx, r8                                        → r8=0x5bde07420cab4be9
[ 347] 0x140b06152: shr rcx, 0x3c                                      → rcx=0x5bde07420cab4be9
[ 348] 0x140b06156: mov r13, r8                                        → rcx=0x5
[ 349] 0x140b06159: shr r13, 0x20                                      → r13=0x5bde07420cab4be9
[ 350] 0x140b0615d: shr r13, cl                                        → r13=0x5bde0742
[ 351] 0x140b06160: movabs r9, 0x92554446b391734b                      → r13=0x2def03a
[ 352] 0x140b0616a: mov r10, rdx                                       → r9=0x92554446b391734b
[ 353] 0x140b0616d: xor r10, r9                                        → r10=0x10000000
[ 354] 0x140b06170: imul r10, r9                                       → r10=0x92554446a391734b
[ 355] 0x140b06174: mov rcx, r10                                       → r10=0xa75487ae00e277f9
[ 356] 0x140b06177: shr rcx, 0x3c                                      → rcx=0xa75487ae00e277f9
[ 357] 0x140b0617b: mov r11, r10                                       → rcx=0xa
[ 358] 0x140b0617e: shr r11, 0x20                                      → r11=0xa75487ae00e277f9
[ 359] 0x140b06182: shr r11, cl                                        → r11=0xa75487ae
[ 360] 0x140b06185: xor r13, r8                                        → r11=0x29d521
[ 361] 0x140b06188: imul r13, rdi                                      → r13=0x5bde07420e75bbd3
[ 362] 0x140b0618c: xor r11, r10                                       → r13=0x1a16fd5f50266217
[ 363] 0x140b0618f: imul r11, r9                                       → r11=0xa75487ae00cba2d8
[ 364] 0x140b06193: xor r11, r13                                       → r11=0x137ba799fa27bd48
[ 365] 0x140b06196: movabs rdi, 0xb210b2eb37910c1d                     → r11=0x96d5ac6aa01df5f
[ 366] 0x140b061a0: xor rdi, r11                                       → rdi=0xb210b2eb37910c1d
[ 367] 0x140b061a3: movabs r8, 0x1d59a933391d4c59                      → rdi=0xbb7de82d9d90d342
[ 368] 0x140b061ad: mov r9, rdx                                        → r8=0x1d59a933391d4c59
[ 369] 0x140b061b0: xor r9, r8                                         → r9=0x10000000
[ 370] 0x140b061b3: imul r9, r8                                        → r9=0x1d59a933291d4c59
[ 371] 0x140b061b7: mov rcx, r9                                        → r9=0x8988280a74eef6f1
[ 372] 0x140b061ba: shr rcx, 0x3c                                      → rcx=0x8988280a74eef6f1
[ 373] 0x140b061be: mov r10, r9                                        → rcx=0x8
[ 374] 0x140b061c1: shr r10, 0x20                                      → r10=0x8988280a74eef6f1
[ 375] 0x140b061c5: shr r10, cl                                        → r10=0x8988280a
[ 376] 0x140b061c8: xor r10, r9                                        → r10=0x898828
[ 377] 0x140b061cb: imul r10, r8                                       → r10=0x8988280a74677ed9
[ 378] 0x140b061cf: xor r10, r13                                       → r10=0x4b1fc763e1388571
[ 379] 0x140b061d2: movabs rcx, 0x1fc86235a6dd0a71                     → r10=0x51093a3cb11ee766
[ 380] 0x140b061dc: xor rcx, r10                                       → rcx=0x1fc86235a6dd0a71
[ 381] 0x140b061df: mov r8d, r15d                                      → rcx=0x4ec1580917c3ed17
[ 382] 0x140b061e2: and r8b, sil                                       → r8=0x2e8f76c3
[ 383] 0x140b061e5: movabs r9, 0x9f8a8b5af2069f25                      → r8=0x2e8f7600
[ 384] 0x140b061ef: sub r9, r12                                        → r9=0x9f8a8b5af2069f25
[ 385] 0x140b061f2: movzx r8d, r8b                                     → (no reg change)
[ 386] 0x140b061f6: mov qword ptr [rbp - 0x10], r8                     → r8=0x0
[ 387] 0x140b061fa: imul r9, r8                                        → (no reg change)
[ 388] 0x140b061fe: mov qword ptr [rbp - 0x30], r9                     → r9=0x0
[ 389] 0x140b06202: or rcx, rdi                                        → (no reg change)
[ 390] 0x140b06205: sete dil                                           → rcx=0xfffdf82d9fd3ff57
[ 391] 0x140b06209: movabs r8, 0x4e32b6318ce92eb9                      → rdi=0xbb7de82d9d90d300
[ 392] 0x140b06213: mov r9, rdx                                        → r8=0x4e32b6318ce92eb9
[ 393] 0x140b06216: xor r9, r8                                         → r9=0x10000000
[ 394] 0x140b06219: imul r9, r8                                        → r9=0x4e32b6319ce92eb9
[ 395] 0x140b0621d: mov rcx, r9                                        → r9=0xe255613dfd4901b1
[ 396] 0x140b06220: shr rcx, 0x3c                                      → rcx=0xe255613dfd4901b1
[ 397] 0x140b06224: mov r10, r9                                        → rcx=0xe
[ 398] 0x140b06227: shr r10, 0x20                                      → r10=0xe255613dfd4901b1
[ 399] 0x140b0622b: shr r10, cl                                        → r10=0xe255613d
[ 400] 0x140b0622e: mov r11, qword ptr [r14]                           → r10=0x38955
... +283 more instructions
```
