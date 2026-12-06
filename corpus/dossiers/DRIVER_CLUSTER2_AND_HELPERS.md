# driver Cluster #2 + Shared Helpers

Cluster #2 span: `0x140247b90..0x140248178`
Dispatchers found: 23

## Cluster #2 dispatchers

| # | VA | jmp -> | setup head |
|---:|---|---|---|
| 1 | `0x140247b90` | `0x140492358` | `jmp 0x140492358 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 2 | `0x140247be8` | `0x1403c1c68` | `jmp 0x1403c1c68 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 3 | `0x140247c14` | `0x1403a1eb8` | `jmp 0x1403a1eb8 ; mov rax, qword ptr [r12 + 0x118] ; mov ecx, 0x3c554c` |
| 4 | `0x140247c43` | `0x1404874a5` | `jmp 0x1404874a5 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0x18` |
| 5 | `0x140247c75` | `0x1403dde18` | `jmp 0x1403dde18 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 6 | `0x140247ca1` | `0x1403f5e57` | `jmp 0x1403f5e57 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffff98` |
| 7 | `0x140247cd6` | `0x1403c2d73` | `jmp 0x1403c2d73 ; mov rax, qword ptr [r12 + 0xe8] ; cmp rax, qword ptr [r12 + 0x40]` |
| 8 | `0x140247d02` | `0x1403bc68c` | `jmp 0x1403bc68c ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 9 | `0x140247d2e` | `0x140494e1c` | `jmp 0x140494e1c ; mov rax, qword ptr [r12 + 0xa0] ; mov ecx, 0x3c0d67` |
| 10 | `0x140247d5d` | `0x140476426` | `jmp 0x140476426 ; mov rax, qword ptr [r12 + 0x150] ; cmp qword ptr [r12 + 0xe8], 0` |
| 11 | `0x140247dd1` | `0x14045a2f5` | `jmp 0x14045a2f5 ; mov rax, qword ptr [r12] ; movabs rcx, 0xa8901415c56aee9d` |
| 12 | `0x140247e1a` | `0x14041ae10` | `jmp 0x14041ae10 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffff78` |
| 13 | `0x140247e4c` | `0x14049bb8a` | `jmp 0x14049bb8a ; mov rax, qword ptr [r12] ; movabs rcx, 0xcebc8e4c36795b2d` |
| 14 | `0x140247ea3` | `0x14044bb2c` | `jmp 0x14044bb2c ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffff58` |
| 15 | `0x140247f16` | `0x14044400c` | `jmp 0x14044400c ; mov rax, qword ptr [r12] ; movabs rcx, 0x1696fe7ffbf22ac8` |
| 16 | `0x140247f6d` | `0x140409a18` | `jmp 0x140409a18 ; mov rax, qword ptr [r12] ; movabs rcx, 0x36056b0f3dff4a18` |
| 17 | `0x140247fc7` | `0x14049ded8` | `jmp 0x14049ded8 ; mov rax, qword ptr [r12 + 0xa0] ; mov ecx, 0x392813` |
| 18 | `0x140247ff9` | `0x140455816` | `jmp 0x140455816 ; mov rax, qword ptr [r12 + 0xa0] ; movups xmm0, xmmword ptr [r12 + 0xd0]` |
| 19 | `0x14024803c` | `0x1403de7a9` | `jmp 0x1403de7a9 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0x80], rax` |
| 20 | `0x140248068` | `0x1404995f6` | `jmp 0x1404995f6 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12], 3` |
| 21 | `0x14024809a` | `0x1403f55b7` | `jmp 0x1403f55b7 ; mov rax, qword ptr [r12] ; movabs rcx, 0x3d3d0f6b58975be` |
| 22 | `0x1402480e4` | `0x14038d940` | `jmp 0x14038d940 ; mov rax, qword ptr [r12 + 0x80] ; mov rcx, qword ptr [r12 + 0xa0]` |
| 23 | `0x140248148` | `0x1403c394a` | `jmp 0x1403c394a ; mov rax, qword ptr [r12 + 0xb8] ; mov rcx, qword ptr [r12 + 0x118]` |

## Shared helpers (top 10 most-called from chain targets)

| rank | helper VA | call-count |
|---:|---|---:|
| 1 | `0x14038d063` | 41 |
| 2 | `0x14038d18e` | 17 |
| 3 | `0x14038d3d8` | 6 |
| 4 | `0x14038d2b0` | 4 |
| 5 | `0x1403902ad` | 1 |

## Top-2 helper byte-decoded

### Helper at `0x14038d063` (called 41 times from cluster #2 chains)

```asm
0x14038d063  48894c2410                mov      qword ptr [rsp + 0x10], rcx
0x14038d068  0f11542418                movups   xmmword ptr [rsp + 0x18], xmm2
0x14038d06d  440f11642428              movups   xmmword ptr [rsp + 0x28], xmm12
0x14038d073  4c89442438                mov      qword ptr [rsp + 0x38], r8
0x14038d078  440f114c2440              movups   xmmword ptr [rsp + 0x40], xmm9
0x14038d07e  4c89642450                mov      qword ptr [rsp + 0x50], r12
0x14038d083  4c89742458                mov      qword ptr [rsp + 0x58], r14
0x14038d088  0f115c2460                movups   xmmword ptr [rsp + 0x60], xmm3
0x14038d08d  440f11442470              movups   xmmword ptr [rsp + 0x70], xmm8
0x14038d093  0f11ac2480000000          movups   xmmword ptr [rsp + 0x80], xmm5
0x14038d09b  4889b42490000000          mov      qword ptr [rsp + 0x90], rsi
0x14038d0a3  50                        push     rax
0x14038d0a4  9c                        pushfq   
0x14038d0a5  58                        pop      rax
0x14038d0a6  48898424a0000000          mov      qword ptr [rsp + 0xa0], rax
0x14038d0ae  58                        pop      rax
0x14038d0af  440f11bc24a0000000        movups   xmmword ptr [rsp + 0xa0], xmm15
0x14038d0b8  50                        push     rax
0x14038d0b9  488d8424d0010000          lea      rax, [rsp + 0x1d0]
0x14038d0c1  48898424b8000000          mov      qword ptr [rsp + 0xb8], rax
0x14038d0c9  58                        pop      rax
0x14038d0ca  0f11bc24b8000000          movups   xmmword ptr [rsp + 0xb8], xmm7
0x14038d0d2  e89a000000                call     0x14038d171
0x14038d0d7  440f11b424d0000000        movups   xmmword ptr [rsp + 0xd0], xmm14
0x14038d0e0  0f11b424e0000000          movups   xmmword ptr [rsp + 0xe0], xmm6
0x14038d0e8  4c898c24f0000000          mov      qword ptr [rsp + 0xf0], r9
0x14038d0f0  48898424f8000000          mov      qword ptr [rsp + 0xf8], rax
0x14038d0f8  4c89ac2400010000          mov      qword ptr [rsp + 0x100], r13
0x14038d100  4c89bc2408010000          mov      qword ptr [rsp + 0x108], r15
0x14038d108  4c899c2410010000          mov      qword ptr [rsp + 0x110], r11
```

### Helper at `0x14038d18e` (called 17 times from cluster #2 chains)

```asm
0x14038d18e  488b4c2410                mov      rcx, qword ptr [rsp + 0x10]
0x14038d193  0f10542418                movups   xmm2, xmmword ptr [rsp + 0x18]
0x14038d198  440f10642428              movups   xmm12, xmmword ptr [rsp + 0x28]
0x14038d19e  4c8b442438                mov      r8, qword ptr [rsp + 0x38]
0x14038d1a3  440f104c2440              movups   xmm9, xmmword ptr [rsp + 0x40]
0x14038d1a9  4c8b642450                mov      r12, qword ptr [rsp + 0x50]
0x14038d1ae  4c8b742458                mov      r14, qword ptr [rsp + 0x58]
0x14038d1b3  0f105c2460                movups   xmm3, xmmword ptr [rsp + 0x60]
0x14038d1b8  440f10442470              movups   xmm8, xmmword ptr [rsp + 0x70]
0x14038d1be  0f10ac2480000000          movups   xmm5, xmmword ptr [rsp + 0x80]
0x14038d1c6  488bb42490000000          mov      rsi, qword ptr [rsp + 0x90]
0x14038d1ce  440f10bc24a0000000        movups   xmm15, xmmword ptr [rsp + 0xa0]
0x14038d1d7  0f10bc24b8000000          movups   xmm7, xmmword ptr [rsp + 0xb8]
0x14038d1df  440f10b424d0000000        movups   xmm14, xmmword ptr [rsp + 0xd0]
0x14038d1e8  0f10b424e0000000          movups   xmm6, xmmword ptr [rsp + 0xe0]
0x14038d1f0  4c8b8c24f0000000          mov      r9, qword ptr [rsp + 0xf0]
0x14038d1f8  488b8424f8000000          mov      rax, qword ptr [rsp + 0xf8]
0x14038d200  4c8bac2400010000          mov      r13, qword ptr [rsp + 0x100]
0x14038d208  4c8bbc2408010000          mov      r15, qword ptr [rsp + 0x108]
0x14038d210  4c8b9c2410010000          mov      r11, qword ptr [rsp + 0x110]
0x14038d218  440f109c2418010000        movups   xmm11, xmmword ptr [rsp + 0x118]
0x14038d221  488bac2428010000          mov      rbp, qword ptr [rsp + 0x128]
0x14038d229  4c8b942430010000          mov      r10, qword ptr [rsp + 0x130]
0x14038d231  0f10a42438010000          movups   xmm4, xmmword ptr [rsp + 0x138]
0x14038d239  440f10942448010000        movups   xmm10, xmmword ptr [rsp + 0x148]
0x14038d242  488b9c2458010000          mov      rbx, qword ptr [rsp + 0x158]
0x14038d24a  488bbc2460010000          mov      rdi, qword ptr [rsp + 0x160]
0x14038d252  0f10842468010000          movups   xmm0, xmmword ptr [rsp + 0x168]
0x14038d25a  488b942478010000          mov      rdx, qword ptr [rsp + 0x178]
0x14038d262  0f108c2480010000          movups   xmm1, xmmword ptr [rsp + 0x180]
```

