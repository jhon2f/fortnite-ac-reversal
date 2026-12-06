# bdll VMP Shared Enter / Exit Helper Disassembly

Called by every VMP chain in bdll (§5cm). Dumping first 80 instructions of each.

## VMP enter helper at `0x180390136`

- File offset: `0x316136`
- Host section: `(unnamed)`

```asm
0x180390136  48897c2410                mov      qword ptr [rsp + 0x10], rdi
0x18039013b  50                        push     rax
0x18039013c  9c                        pushfq   
0x18039013d  58                        pop      rax
0x18039013e  4889442420                mov      qword ptr [rsp + 0x20], rax
0x180390143  58                        pop      rax
0x180390144  0f11542420                movups   xmmword ptr [rsp + 0x20], xmm2
0x180390149  0f115c2430                movups   xmmword ptr [rsp + 0x30], xmm3
0x18039014e  4c89442440                mov      qword ptr [rsp + 0x40], r8
0x180390153  440f115c2448              movups   xmmword ptr [rsp + 0x48], xmm11
0x180390159  e8e9000000                call     0x180390247
0x18039015e  440f11442460              movups   xmmword ptr [rsp + 0x60], xmm8
0x180390164  0f117c2470                movups   xmmword ptr [rsp + 0x70], xmm7
0x180390169  48898c2480000000          mov      qword ptr [rsp + 0x80], rcx
0x180390171  4889942488000000          mov      qword ptr [rsp + 0x88], rdx
0x180390179  4c899c2490000000          mov      qword ptr [rsp + 0x90], r11
0x180390181  440f11942498000000        movups   xmmword ptr [rsp + 0x98], xmm10
0x18039018a  4c89bc24a8000000          mov      qword ptr [rsp + 0xa8], r15
0x180390192  440f11ac24b0000000        movups   xmmword ptr [rsp + 0xb0], xmm13
0x18039019b  4c89b424c0000000          mov      qword ptr [rsp + 0xc0], r14
0x1803901a3  50                        push     rax
0x1803901a4  488d8424d0010000          lea      rax, [rsp + 0x1d0]
0x1803901ac  48898424d0000000          mov      qword ptr [rsp + 0xd0], rax
0x1803901b4  58                        pop      rax
0x1803901b5  4c898c24d0000000          mov      qword ptr [rsp + 0xd0], r9
0x1803901bd  440f11b424d8000000        movups   xmmword ptr [rsp + 0xd8], xmm14
0x1803901c6  0f11a424e8000000          movups   xmmword ptr [rsp + 0xe8], xmm4
0x1803901ce  48899c24f8000000          mov      qword ptr [rsp + 0xf8], rbx
0x1803901d6  4c89a42400010000          mov      qword ptr [rsp + 0x100], r12
0x1803901de  440f11bc2408010000        movups   xmmword ptr [rsp + 0x108], xmm15
0x1803901e7  0f11ac2418010000          movups   xmmword ptr [rsp + 0x118], xmm5
0x1803901ef  4889b42428010000          mov      qword ptr [rsp + 0x128], rsi
0x1803901f7  440f118c2430010000        movups   xmmword ptr [rsp + 0x130], xmm9
0x180390200  4c89ac2440010000          mov      qword ptr [rsp + 0x140], r13
0x180390208  0f118c2448010000          movups   xmmword ptr [rsp + 0x148], xmm1
0x180390210  0f11b42458010000          movups   xmmword ptr [rsp + 0x158], xmm6
0x180390218  440f11a42468010000        movups   xmmword ptr [rsp + 0x168], xmm12
0x180390221  4889842478010000          mov      qword ptr [rsp + 0x178], rax
0x180390229  4889ac2480010000          mov      qword ptr [rsp + 0x180], rbp
0x180390231  0f11842488010000          movups   xmmword ptr [rsp + 0x188], xmm0
0x180390239  4c89942498010000          mov      qword ptr [rsp + 0x198], r10
0x180390241  4c8d642408                lea      r12, [rsp + 8]
0x180390246  c3                        ret      
0x180390247  50                        push     rax
0x180390248  53                        push     rbx
0x180390249  48c7c00bb5c6ff            mov      rax, 0xffffffffffc6b50b
0x180390250  488b5c2410                mov      rbx, qword ptr [rsp + 0x10]
0x180390255  488d1c03                  lea      rbx, [rbx + rax]
0x180390259  48895c2470                mov      qword ptr [rsp + 0x70], rbx
0x18039025e  5b                        pop      rbx
0x18039025f  58                        pop      rax
0x180390260  c3                        ret      
0x180390261  4c89e4                    mov      rsp, r12
0x180390264  e8d0fdffff                call     0x180390039
0x180390269  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x180390271  41ffd2                    call     r10
0x180390274  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x18039027c  e8b5feffff                call     0x180390136
0x180390281  48b8b3be48baead5e4cd      movabs   rax, 0xcde4d5eaba48beb3
0x18039028b  49890424                  mov      qword ptr [r12], rax
0x18039028f  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x180390293  4883ec08                  sub      rsp, 8
0x180390297  e97d493901                jmp      0x181724c19
0x18039029c  e9e397c7ff                jmp      0x180009a84
0x1803902a1  498bac2498010000          mov      rbp, qword ptr [r12 + 0x198]
0x1803902a9  498b842490010000          mov      rax, qword ptr [r12 + 0x190]
0x1803902b1  488b00                    mov      rax, qword ptr [rax]
0x1803902b4  4989842490010000          mov      qword ptr [r12 + 0x190], rax
0x1803902bc  4831db                    xor      rbx, rbx
0x1803902bf  49899c24a0010000          mov      qword ptr [r12 + 0x1a0], rbx
0x1803902c7  4989842498010000          mov      qword ptr [r12 + 0x198], rax
0x1803902cf  ffe5                      jmp      rbp
0x1803902d1  48c7c301000000            mov      rbx, 1
0x1803902d8  e9e2ffffff                jmp      0x1803902bf
0x1803902dd  48897c2408                mov      qword ptr [rsp + 8], rdi
0x1803902e2  50                        push     rax
0x1803902e3  9c                        pushfq   
0x1803902e4  58                        pop      rax
0x1803902e5  4889442418                mov      qword ptr [rsp + 0x18], rax
0x1803902ea  58                        pop      rax
```

## VMP exit helper at `0x180390039`

- File offset: `0x316039`
- Host section: `(unnamed)`

```asm
0x180390039  488b7c2410                mov      rdi, qword ptr [rsp + 0x10]
0x18039003e  0f10542420                movups   xmm2, xmmword ptr [rsp + 0x20]
0x180390043  0f105c2430                movups   xmm3, xmmword ptr [rsp + 0x30]
0x180390048  4c8b442440                mov      r8, qword ptr [rsp + 0x40]
0x18039004d  440f105c2448              movups   xmm11, xmmword ptr [rsp + 0x48]
0x180390053  440f10442460              movups   xmm8, xmmword ptr [rsp + 0x60]
0x180390059  0f107c2470                movups   xmm7, xmmword ptr [rsp + 0x70]
0x18039005e  488b8c2480000000          mov      rcx, qword ptr [rsp + 0x80]
0x180390066  488b942488000000          mov      rdx, qword ptr [rsp + 0x88]
0x18039006e  4c8b9c2490000000          mov      r11, qword ptr [rsp + 0x90]
0x180390076  440f10942498000000        movups   xmm10, xmmword ptr [rsp + 0x98]
0x18039007f  4c8bbc24a8000000          mov      r15, qword ptr [rsp + 0xa8]
0x180390087  440f10ac24b0000000        movups   xmm13, xmmword ptr [rsp + 0xb0]
0x180390090  4c8bb424c0000000          mov      r14, qword ptr [rsp + 0xc0]
0x180390098  4c8b8c24d0000000          mov      r9, qword ptr [rsp + 0xd0]
0x1803900a0  440f10b424d8000000        movups   xmm14, xmmword ptr [rsp + 0xd8]
0x1803900a9  0f10a424e8000000          movups   xmm4, xmmword ptr [rsp + 0xe8]
0x1803900b1  488b9c24f8000000          mov      rbx, qword ptr [rsp + 0xf8]
0x1803900b9  4c8ba42400010000          mov      r12, qword ptr [rsp + 0x100]
0x1803900c1  440f10bc2408010000        movups   xmm15, xmmword ptr [rsp + 0x108]
0x1803900ca  0f10ac2418010000          movups   xmm5, xmmword ptr [rsp + 0x118]
0x1803900d2  488bb42428010000          mov      rsi, qword ptr [rsp + 0x128]
0x1803900da  440f108c2430010000        movups   xmm9, xmmword ptr [rsp + 0x130]
0x1803900e3  4c8bac2440010000          mov      r13, qword ptr [rsp + 0x140]
0x1803900eb  0f108c2448010000          movups   xmm1, xmmword ptr [rsp + 0x148]
0x1803900f3  0f10b42458010000          movups   xmm6, xmmword ptr [rsp + 0x158]
0x1803900fb  440f10a42468010000        movups   xmm12, xmmword ptr [rsp + 0x168]
0x180390104  488b842478010000          mov      rax, qword ptr [rsp + 0x178]
0x18039010c  488bac2480010000          mov      rbp, qword ptr [rsp + 0x180]
0x180390114  0f10842488010000          movups   xmm0, xmmword ptr [rsp + 0x188]
0x18039011c  4c8b942498010000          mov      r10, qword ptr [rsp + 0x198]
0x180390124  c3                        ret      
0x180390125  4c89e4                    mov      rsp, r12
0x180390128  e80cffffff                call     0x180390039
0x18039012d  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x180390135  c3                        ret      
0x180390136  48897c2410                mov      qword ptr [rsp + 0x10], rdi
0x18039013b  50                        push     rax
0x18039013c  9c                        pushfq   
0x18039013d  58                        pop      rax
0x18039013e  4889442420                mov      qword ptr [rsp + 0x20], rax
0x180390143  58                        pop      rax
0x180390144  0f11542420                movups   xmmword ptr [rsp + 0x20], xmm2
0x180390149  0f115c2430                movups   xmmword ptr [rsp + 0x30], xmm3
0x18039014e  4c89442440                mov      qword ptr [rsp + 0x40], r8
0x180390153  440f115c2448              movups   xmmword ptr [rsp + 0x48], xmm11
0x180390159  e8e9000000                call     0x180390247
0x18039015e  440f11442460              movups   xmmword ptr [rsp + 0x60], xmm8
0x180390164  0f117c2470                movups   xmmword ptr [rsp + 0x70], xmm7
0x180390169  48898c2480000000          mov      qword ptr [rsp + 0x80], rcx
0x180390171  4889942488000000          mov      qword ptr [rsp + 0x88], rdx
0x180390179  4c899c2490000000          mov      qword ptr [rsp + 0x90], r11
0x180390181  440f11942498000000        movups   xmmword ptr [rsp + 0x98], xmm10
0x18039018a  4c89bc24a8000000          mov      qword ptr [rsp + 0xa8], r15
0x180390192  440f11ac24b0000000        movups   xmmword ptr [rsp + 0xb0], xmm13
0x18039019b  4c89b424c0000000          mov      qword ptr [rsp + 0xc0], r14
0x1803901a3  50                        push     rax
0x1803901a4  488d8424d0010000          lea      rax, [rsp + 0x1d0]
0x1803901ac  48898424d0000000          mov      qword ptr [rsp + 0xd0], rax
0x1803901b4  58                        pop      rax
0x1803901b5  4c898c24d0000000          mov      qword ptr [rsp + 0xd0], r9
0x1803901bd  440f11b424d8000000        movups   xmmword ptr [rsp + 0xd8], xmm14
0x1803901c6  0f11a424e8000000          movups   xmmword ptr [rsp + 0xe8], xmm4
0x1803901ce  48899c24f8000000          mov      qword ptr [rsp + 0xf8], rbx
0x1803901d6  4c89a42400010000          mov      qword ptr [rsp + 0x100], r12
0x1803901de  440f11bc2408010000        movups   xmmword ptr [rsp + 0x108], xmm15
0x1803901e7  0f11ac2418010000          movups   xmmword ptr [rsp + 0x118], xmm5
0x1803901ef  4889b42428010000          mov      qword ptr [rsp + 0x128], rsi
0x1803901f7  440f118c2430010000        movups   xmmword ptr [rsp + 0x130], xmm9
0x180390200  4c89ac2440010000          mov      qword ptr [rsp + 0x140], r13
0x180390208  0f118c2448010000          movups   xmmword ptr [rsp + 0x148], xmm1
0x180390210  0f11b42458010000          movups   xmmword ptr [rsp + 0x158], xmm6
0x180390218  440f11a42468010000        movups   xmmword ptr [rsp + 0x168], xmm12
0x180390221  4889842478010000          mov      qword ptr [rsp + 0x178], rax
0x180390229  4889ac2480010000          mov      qword ptr [rsp + 0x180], rbp
0x180390231  0f11842488010000          movups   xmmword ptr [rsp + 0x188], xmm0
0x180390239  4c89942498010000          mov      qword ptr [rsp + 0x198], r10
0x180390241  4c8d642408                lea      r12, [rsp + 8]
0x180390246  c3                        ret      
0x180390247  50                        push     rax
```

