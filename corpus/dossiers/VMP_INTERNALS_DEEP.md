# EAC VMP Internals — full disasm + annotation

Every VMP helper function in the driver, fully disassembled and annotated.

---

## `0x14038d063` — VMP primary prologue

```asm
0x14038d063  48894c2410          mov qword ptr [rsp + 0x10], rcx
0x14038d068  0f11542418          movups xmmword ptr [rsp + 0x18], xmm2
0x14038d06d  440f11642428        movups xmmword ptr [rsp + 0x28], xmm12
0x14038d073  4c89442438          mov qword ptr [rsp + 0x38], r8
0x14038d078  440f114c2440        movups xmmword ptr [rsp + 0x40], xmm9
0x14038d07e  4c89642450          mov qword ptr [rsp + 0x50], r12
0x14038d083  4c89742458          mov qword ptr [rsp + 0x58], r14
0x14038d088  0f115c2460          movups xmmword ptr [rsp + 0x60], xmm3
0x14038d08d  440f11442470        movups xmmword ptr [rsp + 0x70], xmm8
0x14038d093  0f11ac2480000000    movups xmmword ptr [rsp + 0x80], xmm5
0x14038d09b  4889b42490000000    mov qword ptr [rsp + 0x90], rsi
0x14038d0a3  50                  push rax
0x14038d0a4  9c                  pushfq 
0x14038d0a5  58                  pop rax
0x14038d0a6  48898424a0000000    mov qword ptr [rsp + 0xa0], rax
0x14038d0ae  58                  pop rax
0x14038d0af  440f11bc24a0000000  movups xmmword ptr [rsp + 0xa0], xmm15
0x14038d0b8  50                  push rax
0x14038d0b9  488d8424d0010000    lea rax, [rsp + 0x1d0]
0x14038d0c1  48898424b8000000    mov qword ptr [rsp + 0xb8], rax
0x14038d0c9  58                  pop rax
0x14038d0ca  0f11bc24b8000000    movups xmmword ptr [rsp + 0xb8], xmm7
0x14038d0d2  e89a000000          call 0x14038d171
0x14038d0d7  440f11b424d0000000  movups xmmword ptr [rsp + 0xd0], xmm14
0x14038d0e0  0f11b424e0000000    movups xmmword ptr [rsp + 0xe0], xmm6
0x14038d0e8  4c898c24f0000000    mov qword ptr [rsp + 0xf0], r9
0x14038d0f0  48898424f8000000    mov qword ptr [rsp + 0xf8], rax
0x14038d0f8  4c89ac2400010000    mov qword ptr [rsp + 0x100], r13
0x14038d100  4c89bc2408010000    mov qword ptr [rsp + 0x108], r15
0x14038d108  4c899c2410010000    mov qword ptr [rsp + 0x110], r11
0x14038d110  440f119c2418010000  movups xmmword ptr [rsp + 0x118], xmm11
0x14038d119  4889ac2428010000    mov qword ptr [rsp + 0x128], rbp
0x14038d121  4c89942430010000    mov qword ptr [rsp + 0x130], r10
0x14038d129  0f11a42438010000    movups xmmword ptr [rsp + 0x138], xmm4
0x14038d131  440f11942448010000  movups xmmword ptr [rsp + 0x148], xmm10
0x14038d13a  48899c2458010000    mov qword ptr [rsp + 0x158], rbx
0x14038d142  4889bc2460010000    mov qword ptr [rsp + 0x160], rdi
0x14038d14a  0f11842468010000    movups xmmword ptr [rsp + 0x168], xmm0
0x14038d152  4889942478010000    mov qword ptr [rsp + 0x178], rdx
0x14038d15a  0f118c2480010000    movups xmmword ptr [rsp + 0x180], xmm1
0x14038d162  440f11ac2490010000  movups xmmword ptr [rsp + 0x190], xmm13
0x14038d16b  4c8d642408          lea r12, [rsp + 8]
0x14038d170  c3                  ret 
0x14038d171  50                  push rax
0x14038d172  53                  push rbx
0x14038d173  48c7c0ec6cc7ff      mov rax, 0xffffffffffc76cec
0x14038d17a  488b5c2410          mov rbx, qword ptr [rsp + 0x10]
0x14038d17f  488d1c03            lea rbx, [rbx + rax]
0x14038d183  48899c24e0000000    mov qword ptr [rsp + 0xe0], rbx
0x14038d18b  5b                  pop rbx
0x14038d18c  58                  pop rax
0x14038d18d  c3                  ret 
0x14038d18e  488b4c2410          mov rcx, qword ptr [rsp + 0x10]
0x14038d193  0f10542418          movups xmm2, xmmword ptr [rsp + 0x18]
0x14038d198  440f10642428        movups xmm12, xmmword ptr [rsp + 0x28]
0x14038d19e  4c8b442438          mov r8, qword ptr [rsp + 0x38]
0x14038d1a3  440f104c2440        movups xmm9, xmmword ptr [rsp + 0x40]
0x14038d1a9  4c8b642450          mov r12, qword ptr [rsp + 0x50]
0x14038d1ae  4c8b742458          mov r14, qword ptr [rsp + 0x58]
0x14038d1b3  0f105c2460          movups xmm3, xmmword ptr [rsp + 0x60]
0x14038d1b8  440f10442470        movups xmm8, xmmword ptr [rsp + 0x70]
0x14038d1be  0f10ac2480000000    movups xmm5, xmmword ptr [rsp + 0x80]
0x14038d1c6  488bb42490000000    mov rsi, qword ptr [rsp + 0x90]
0x14038d1ce  440f10bc24a0000000  movups xmm15, xmmword ptr [rsp + 0xa0]
0x14038d1d7  0f10bc24b8000000    movups xmm7, xmmword ptr [rsp + 0xb8]
0x14038d1df  440f10b424d0000000  movups xmm14, xmmword ptr [rsp + 0xd0]
0x14038d1e8  0f10b424e0000000    movups xmm6, xmmword ptr [rsp + 0xe0]
0x14038d1f0  4c8b8c24f0000000    mov r9, qword ptr [rsp + 0xf0]
0x14038d1f8  488b8424f8000000    mov rax, qword ptr [rsp + 0xf8]
0x14038d200  4c8bac2400010000    mov r13, qword ptr [rsp + 0x100]
0x14038d208  4c8bbc2408010000    mov r15, qword ptr [rsp + 0x108]
0x14038d210  4c8b9c2410010000    mov r11, qword ptr [rsp + 0x110]
0x14038d218  440f109c2418010000  movups xmm11, xmmword ptr [rsp + 0x118]
0x14038d221  488bac2428010000    mov rbp, qword ptr [rsp + 0x128]
0x14038d229  4c8b942430010000    mov r10, qword ptr [rsp + 0x130]
0x14038d231  0f10a42438010000    movups xmm4, xmmword ptr [rsp + 0x138]
0x14038d239  440f10942448010000  movups xmm10, xmmword ptr [rsp + 0x148]
0x14038d242  488b9c2458010000    mov rbx, qword ptr [rsp + 0x158]
0x14038d24a  488bbc2460010000    mov rdi, qword ptr [rsp + 0x160]
```

**What it does**: Entry prologue. Pushes GPRs + RFLAGS + XMMs, sets r12 = rsp+8 as VM context base. Handles 9191 handlers (primary pool).

---

## `0x14038d2b0` — VMP alternate prologue

```asm
0x14038d2b0  48894c2408          mov qword ptr [rsp + 8], rcx
0x14038d2b5  0f11542410          movups xmmword ptr [rsp + 0x10], xmm2
0x14038d2ba  440f11642420        movups xmmword ptr [rsp + 0x20], xmm12
0x14038d2c0  4c89442430          mov qword ptr [rsp + 0x30], r8
0x14038d2c5  440f114c2438        movups xmmword ptr [rsp + 0x38], xmm9
0x14038d2cb  4c89642448          mov qword ptr [rsp + 0x48], r12
0x14038d2d0  4c89742450          mov qword ptr [rsp + 0x50], r14
0x14038d2d5  0f115c2458          movups xmmword ptr [rsp + 0x58], xmm3
0x14038d2da  440f11442468        movups xmmword ptr [rsp + 0x68], xmm8
0x14038d2e0  0f116c2478          movups xmmword ptr [rsp + 0x78], xmm5
0x14038d2e5  4889b42488000000    mov qword ptr [rsp + 0x88], rsi
0x14038d2ed  50                  push rax
0x14038d2ee  9c                  pushfq 
0x14038d2ef  58                  pop rax
0x14038d2f0  4889842498000000    mov qword ptr [rsp + 0x98], rax
0x14038d2f8  58                  pop rax
0x14038d2f9  440f11bc2498000000  movups xmmword ptr [rsp + 0x98], xmm15
0x14038d302  50                  push rax
0x14038d303  488d8424d0010000    lea rax, [rsp + 0x1d0]
0x14038d30b  48898424b0000000    mov qword ptr [rsp + 0xb0], rax
0x14038d313  58                  pop rax
0x14038d314  0f11bc24b0000000    movups xmmword ptr [rsp + 0xb0], xmm7
0x14038d31c  e89a000000          call 0x14038d3bb
0x14038d321  440f11b424c8000000  movups xmmword ptr [rsp + 0xc8], xmm14
0x14038d32a  0f11b424d8000000    movups xmmword ptr [rsp + 0xd8], xmm6
0x14038d332  4c898c24e8000000    mov qword ptr [rsp + 0xe8], r9
0x14038d33a  48898424f0000000    mov qword ptr [rsp + 0xf0], rax
0x14038d342  4c89ac24f8000000    mov qword ptr [rsp + 0xf8], r13
0x14038d34a  4c89bc2400010000    mov qword ptr [rsp + 0x100], r15
0x14038d352  4c899c2408010000    mov qword ptr [rsp + 0x108], r11
0x14038d35a  440f119c2410010000  movups xmmword ptr [rsp + 0x110], xmm11
0x14038d363  4889ac2420010000    mov qword ptr [rsp + 0x120], rbp
0x14038d36b  4c89942428010000    mov qword ptr [rsp + 0x128], r10
0x14038d373  0f11a42430010000    movups xmmword ptr [rsp + 0x130], xmm4
0x14038d37b  440f11942440010000  movups xmmword ptr [rsp + 0x140], xmm10
0x14038d384  48899c2450010000    mov qword ptr [rsp + 0x150], rbx
0x14038d38c  4889bc2458010000    mov qword ptr [rsp + 0x158], rdi
0x14038d394  0f11842460010000    movups xmmword ptr [rsp + 0x160], xmm0
0x14038d39c  4889942470010000    mov qword ptr [rsp + 0x170], rdx
0x14038d3a4  0f118c2478010000    movups xmmword ptr [rsp + 0x178], xmm1
0x14038d3ac  440f11ac2488010000  movups xmmword ptr [rsp + 0x188], xmm13
0x14038d3b5  4c8d642408          lea r12, [rsp + 8]
0x14038d3ba  c3                  ret 
0x14038d3bb  50                  push rax
0x14038d3bc  53                  push rbx
0x14038d3bd  48c7c0a26ac7ff      mov rax, 0xffffffffffc76aa2
0x14038d3c4  488b5c2410          mov rbx, qword ptr [rsp + 0x10]
0x14038d3c9  488d1c03            lea rbx, [rbx + rax]
0x14038d3cd  48899c24d8000000    mov qword ptr [rsp + 0xd8], rbx
0x14038d3d5  5b                  pop rbx
0x14038d3d6  58                  pop rax
0x14038d3d7  c3                  ret 
0x14038d3d8  488b4c2408          mov rcx, qword ptr [rsp + 8]
0x14038d3dd  0f10542410          movups xmm2, xmmword ptr [rsp + 0x10]
0x14038d3e2  440f10642420        movups xmm12, xmmword ptr [rsp + 0x20]
0x14038d3e8  4c8b442430          mov r8, qword ptr [rsp + 0x30]
0x14038d3ed  440f104c2438        movups xmm9, xmmword ptr [rsp + 0x38]
0x14038d3f3  4c8b642448          mov r12, qword ptr [rsp + 0x48]
0x14038d3f8  4c8b742450          mov r14, qword ptr [rsp + 0x50]
0x14038d3fd  0f105c2458          movups xmm3, xmmword ptr [rsp + 0x58]
0x14038d402  440f10442468        movups xmm8, xmmword ptr [rsp + 0x68]
0x14038d408  0f106c2478          movups xmm5, xmmword ptr [rsp + 0x78]
0x14038d40d  488bb42488000000    mov rsi, qword ptr [rsp + 0x88]
0x14038d415  440f10bc2498000000  movups xmm15, xmmword ptr [rsp + 0x98]
0x14038d41e  0f10bc24b0000000    movups xmm7, xmmword ptr [rsp + 0xb0]
0x14038d426  440f10b424c8000000  movups xmm14, xmmword ptr [rsp + 0xc8]
0x14038d42f  0f10b424d8000000    movups xmm6, xmmword ptr [rsp + 0xd8]
0x14038d437  4c8b8c24e8000000    mov r9, qword ptr [rsp + 0xe8]
0x14038d43f  488b8424f0000000    mov rax, qword ptr [rsp + 0xf0]
0x14038d447  4c8bac24f8000000    mov r13, qword ptr [rsp + 0xf8]
0x14038d44f  4c8bbc2400010000    mov r15, qword ptr [rsp + 0x100]
0x14038d457  4c8b9c2408010000    mov r11, qword ptr [rsp + 0x108]
0x14038d45f  440f109c2410010000  movups xmm11, xmmword ptr [rsp + 0x110]
0x14038d468  488bac2420010000    mov rbp, qword ptr [rsp + 0x120]
0x14038d470  4c8b942428010000    mov r10, qword ptr [rsp + 0x128]
0x14038d478  0f10a42430010000    movups xmm4, xmmword ptr [rsp + 0x130]
0x14038d480  440f10942440010000  movups xmm10, xmmword ptr [rsp + 0x140]
0x14038d489  488b9c2450010000    mov rbx, qword ptr [rsp + 0x150]
0x14038d491  488bbc2458010000    mov rdi, qword ptr [rsp + 0x158]
0x14038d499  0f10842460010000    movups xmm0, xmmword ptr [rsp + 0x160]
```

**What it does**: Alternate entry prologue — near-identical to primary but different register save order / base offset. Handles 2865 handlers (alternate pool).

---

## `0x14038d576` — VMP primary dispatcher

```asm
0x14038d576  ffe3                jmp rbx
0x14038d578  e91fd9c7ff          jmp 0x14000ae9c
0x14038d57d  e95bd9c7ff          jmp 0x14000aedd
0x14038d582  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038d58a  e821fdffff          call 0x14038d2b0
0x14038d58f  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d593  4883ec08            sub rsp, 8
0x14038d597  e994d9c7ff          jmp 0x14000af30
0x14038d59c  e9bad9c7ff          jmp 0x14000af5b
0x14038d5a1  e92cdac7ff          jmp 0x14000afd2
0x14038d5a6  498bac2498010000    mov rbp, qword ptr [r12 + 0x198]
0x14038d5ae  498b442408          mov rax, qword ptr [r12 + 8]
0x14038d5b3  cd29                int 0x29
0x14038d5b5  ffe5                jmp rbp
0x14038d5b7  e988dac7ff          jmp 0x14000b044
0x14038d5bc  4c89e4              mov rsp, r12
0x14038d5bf  e8cafbffff          call 0x14038d18e
0x14038d5c4  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038d5cc  ff542408            call qword ptr [rsp + 8]
0x14038d5d0  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038d5d8  e886faffff          call 0x14038d063
0x14038d5dd  48b81dfa74d2db4a0256  movabs rax, 0x56024adbd274fa1d
0x14038d5e7  49890424            mov qword ptr [r12], rax
0x14038d5eb  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d5ef  4883ec08            sub rsp, 8
0x14038d5f3  e949a22302          jmp 0x1425c7841
0x14038d5f8  e988dac7ff          jmp 0x14000b085
0x14038d5fd  e9c4dac7ff          jmp 0x14000b0c6
0x14038d602  4c89e4              mov rsp, r12
0x14038d605  e884fbffff          call 0x14038d18e
0x14038d60a  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038d612  ff542408            call qword ptr [rsp + 8]
0x14038d616  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038d61e  e840faffff          call 0x14038d063
0x14038d623  48b8b3d90d0c4399c2eb  movabs rax, 0xebc299430c0dd9b3
0x14038d62d  49890424            mov qword ptr [r12], rax
0x14038d631  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d635  4883ec08            sub rsp, 8
0x14038d639  e9a7d1b300          jmp 0x140eca7e5
0x14038d63e  e9c4dac7ff          jmp 0x14000b107
0x14038d643  498b8424a0010000    mov rax, qword ptr [r12 + 0x1a0]
0x14038d64b  498b9c24a8010000    mov rbx, qword ptr [r12 + 0x1a8]
0x14038d653  48c7c1a0010000      mov rcx, 0x1a0
0x14038d65a  4c89e4              mov rsp, r12
0x14038d65d  498d1404            lea rdx, [r12 + rax]
0x14038d661  4885c0              test rax, rax
0x14038d664  7814                js 0x14038d67a
0x14038d666  4883e910            sub rcx, 0x10
0x14038d66a  410f10040c          movups xmm0, xmmword ptr [r12 + rcx]
0x14038d66f  0f11040a            movups xmmword ptr [rdx + rcx], xmm0
0x14038d673  75f1                jne 0x14038d666
0x14038d675  4801c4              add rsp, rax
0x14038d678  eb17                jmp 0x14038d691
0x14038d67a  4801c4              add rsp, rax
0x14038d67d  31ff                xor edi, edi
0x14038d67f  410f10043c          movups xmm0, xmmword ptr [r12 + rdi]
0x14038d684  0f11043a            movups xmmword ptr [rdx + rdi], xmm0
0x14038d688  4883c710            add rdi, 0x10
0x14038d68c  4839cf              cmp rdi, rcx
0x14038d68f  75ee                jne 0x14038d67f
0x14038d691  4989e4              mov r12, rsp
0x14038d694  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d698  4883ec08            sub rsp, 8
0x14038d69c  ffe3                jmp rbx
0x14038d69e  4c89e4              mov rsp, r12
0x14038d6a1  e832fdffff          call 0x14038d3d8
0x14038d6a6  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038d6ae  ff542408            call qword ptr [rsp + 8]
0x14038d6b2  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038d6ba  e8f1fbffff          call 0x14038d2b0
0x14038d6bf  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d6c3  4883ec08            sub rsp, 8
0x14038d6c7  e99fbe3a01          jmp 0x14173956b
0x14038d6cc  e989dac7ff          jmp 0x14000b15a
0x14038d6d1  4c89e4              mov rsp, r12
0x14038d6d4  e8b5faffff          call 0x14038d18e
0x14038d6d9  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038d6e1  c3                  ret 
0x14038d6e2  e9b4dac7ff          jmp 0x14000b19b
0x14038d6e7  e9f0dac7ff          jmp 0x14000b1dc
0x14038d6ec  498bac2498010000    mov rbp, qword ptr [r12 + 0x198]
0x14038d6f4  498b842490010000    mov rax, qword ptr [r12 + 0x190]
0x14038d6fc  488b00              mov rax, qword ptr [rax]
0x14038d6ff  4989842490010000    mov qword ptr [r12 + 0x190], rax
0x14038d707  4831db              xor rbx, rbx
0x14038d70a  49899c24a0010000    mov qword ptr [r12 + 0x1a0], rbx
0x14038d712  4989842498010000    mov qword ptr [r12 + 0x198], rax
0x14038d71a  ffe5                jmp rbp
0x14038d71c  48c7c301000000      mov rbx, 1
0x14038d723  e9e2ffffff          jmp 0x14038d70a
0x14038d728  e918dbc7ff          jmp 0x14000b245
0x14038d72d  4c89e4              mov rsp, r12
0x14038d730  e859faffff          call 0x14038d18e
0x14038d735  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038d73d  ff542408            call qword ptr [rsp + 8]
0x14038d741  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038d749  e815f9ffff          call 0x14038d063
0x14038d74e  48b845e8d5b6f5780adc  movabs rax, 0xdc0a78f5b6d5e845
0x14038d758  49890424            mov qword ptr [r12], rax
0x14038d75c  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d760  4883ec08            sub rsp, 8
0x14038d764  e9f5d8ae01          jmp 0x141e7b05e
```

**What it does**: Primary dispatcher. Reads next VIP from VM-state, decodes handler index via ctx[0xc0] + new_VIP + KEY3, final JMP RBX fetches handler body.

---

## `0x14038f00f` — VMP alternate dispatcher

```asm
0x14038f00f  ffe3                jmp rbx
0x14038f011  4c89e4              mov rsp, r12
0x14038f014  e875e1ffff          call 0x14038d18e
0x14038f019  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038f021  ff542408            call qword ptr [rsp + 8]
0x14038f025  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038f02d  e831e0ffff          call 0x14038d063
0x14038f032  48b813ea3f778feca3bb  movabs rax, 0xbba3ec8f773fea13
0x14038f03c  49890424            mov qword ptr [r12], rax
0x14038f040  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038f044  4883ec08            sub rsp, 8
0x14038f048  e95956d8ff          jmp 0x1401146a6
0x14038f04d  e9503ac8ff          jmp 0x140012aa2
0x14038f052  498bac24a0010000    mov rbp, qword ptr [r12 + 0x1a0]
0x14038f05a  498b842498010000    mov rax, qword ptr [r12 + 0x198]
0x14038f062  498b9c24f0000000    mov rbx, qword ptr [r12 + 0xf0]
0x14038f06a  488918              mov qword ptr [rax], rbx
0x14038f06d  4831db              xor rbx, rbx
0x14038f070  49899c24a0010000    mov qword ptr [r12 + 0x1a0], rbx
0x14038f078  4989842498010000    mov qword ptr [r12 + 0x198], rax
0x14038f080  ffe5                jmp rbp
0x14038f082  48c7c301000000      mov rbx, 1
0x14038f089  e9e2ffffff          jmp 0x14038f070
0x14038f08e  e96d3bc8ff          jmp 0x140012c00
0x14038f093  4c89e4              mov rsp, r12
0x14038f096  e8f3e0ffff          call 0x14038d18e
0x14038f09b  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038f0a3  ff542408            call qword ptr [rsp + 8]
0x14038f0a7  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038f0af  e8afdfffff          call 0x14038d063
0x14038f0b4  48b8008c1d8e45a55bd9  movabs rax, 0xd95ba5458e1d8c00
0x14038f0be  49890424            mov qword ptr [r12], rax
0x14038f0c2  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038f0c6  4883ec08            sub rsp, 8
0x14038f0ca  e98e37d500          jmp 0x1410e285d
0x14038f0cf  e9883ac8ff          jmp 0x140012b5c
0x14038f0d4  4c89e4              mov rsp, r12
0x14038f0d7  e8b2e0ffff          call 0x14038d18e
0x14038f0dc  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038f0e4  ff542408            call qword ptr [rsp + 8]
0x14038f0e8  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038f0f0  e86edfffff          call 0x14038d063
0x14038f0f5  48b8d47420c17a208fae  movabs rax, 0xae8f207ac12074d4
0x14038f0ff  49890424            mov qword ptr [r12], rax
0x14038f103  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038f107  4883ec08            sub rsp, 8
0x14038f10b  e92b38d6ff          jmp 0x1400f293b
0x14038f110  4c89e4              mov rsp, r12
0x14038f113  e876e0ffff          call 0x14038d18e
0x14038f118  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038f120  c3                  ret 
0x14038f121  e9eb3bc8ff          jmp 0x140012d11
0x14038f126  e9723ac8ff          jmp 0x140012b9d
0x14038f12b  e9323cc8ff          jmp 0x140012d62
0x14038f130  e9474edbff          jmp 0x140143f7c
0x14038f135  498bac24a0010000    mov rbp, qword ptr [r12 + 0x1a0]
0x14038f13d  498b842498010000    mov rax, qword ptr [r12 + 0x198]
0x14038f145  488b00              mov rax, qword ptr [rax]
0x14038f148  4989842498010000    mov qword ptr [r12 + 0x198], rax
0x14038f150  4831db              xor rbx, rbx
0x14038f153  49899c24a8010000    mov qword ptr [r12 + 0x1a8], rbx
0x14038f15b  49898424a0010000    mov qword ptr [r12 + 0x1a0], rax
0x14038f163  ffe5                jmp rbp
0x14038f165  48c7c301000000      mov rbx, 1
0x14038f16c  e9e2ffffff          jmp 0x14038f153
0x14038f171  e9c046c8ff          jmp 0x140013836
0x14038f176  e92458c8ff          jmp 0x14001499f
0x14038f17b  4c89e4              mov rsp, r12
0x14038f17e  e80be0ffff          call 0x14038d18e
0x14038f183  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038f18b  c3                  ret 
0x14038f18c  e9123cc8ff          jmp 0x140012da3
0x14038f191  498bac24a0010000    mov rbp, qword ptr [r12 + 0x1a0]
0x14038f199  498b842490010000    mov rax, qword ptr [r12 + 0x190]
0x14038f1a1  498b9c2498010000    mov rbx, qword ptr [r12 + 0x198]
0x14038f1a9  488918              mov qword ptr [rax], rbx
0x14038f1ac  4831db              xor rbx, rbx
0x14038f1af  49899c2498010000    mov qword ptr [r12 + 0x198], rbx
0x14038f1b7  4989842490010000    mov qword ptr [r12 + 0x190], rax
0x14038f1bf  ffe5                jmp rbp
0x14038f1c1  48c7c301000000      mov rbx, 1
0x14038f1c8  e9e2ffffff          jmp 0x14038f1af
0x14038f1cd  e92b3cc8ff          jmp 0x140012dfd
0x14038f1d2  4c89e4              mov rsp, r12
0x14038f1d5  e8b4dfffff          call 0x14038d18e
0x14038f1da  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038f1e2  ff542408            call qword ptr [rsp + 8]
0x14038f1e6  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038f1ee  e870deffff          call 0x14038d063
0x14038f1f3  48b8f095548b01e96769  movabs rax, 0x6967e9018b5495f0
0x14038f1fd  49890424            mov qword ptr [r12], rax
```

**What it does**: Alternate dispatcher. Serves the smaller handler pool (2865 handlers) connected via the alt prologue. Also ends in JMP RBX.

---

## `0x14038d559` — VMP XMM memcpy

```asm
0x14038d559  410f10043c          movups xmm0, xmmword ptr [r12 + rdi]
0x14038d55e  0f11043a            movups xmmword ptr [rdx + rdi], xmm0
0x14038d562  4883c710            add rdi, 0x10
0x14038d566  4839cf              cmp rdi, rcx
0x14038d569  75ee                jne 0x14038d559
0x14038d56b  4989e4              mov r12, rsp
0x14038d56e  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d572  4883ec08            sub rsp, 8
0x14038d576  ffe3                jmp rbx
0x14038d578  e91fd9c7ff          jmp 0x14000ae9c
0x14038d57d  e95bd9c7ff          jmp 0x14000aedd
0x14038d582  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038d58a  e821fdffff          call 0x14038d2b0
0x14038d58f  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d593  4883ec08            sub rsp, 8
0x14038d597  e994d9c7ff          jmp 0x14000af30
0x14038d59c  e9bad9c7ff          jmp 0x14000af5b
0x14038d5a1  e92cdac7ff          jmp 0x14000afd2
0x14038d5a6  498bac2498010000    mov rbp, qword ptr [r12 + 0x198]
0x14038d5ae  498b442408          mov rax, qword ptr [r12 + 8]
0x14038d5b3  cd29                int 0x29
0x14038d5b5  ffe5                jmp rbp
0x14038d5b7  e988dac7ff          jmp 0x14000b044
0x14038d5bc  4c89e4              mov rsp, r12
0x14038d5bf  e8cafbffff          call 0x14038d18e
0x14038d5c4  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038d5cc  ff542408            call qword ptr [rsp + 8]
0x14038d5d0  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038d5d8  e886faffff          call 0x14038d063
0x14038d5dd  48b81dfa74d2db4a0256  movabs rax, 0x56024adbd274fa1d
0x14038d5e7  49890424            mov qword ptr [r12], rax
0x14038d5eb  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d5ef  4883ec08            sub rsp, 8
0x14038d5f3  e949a22302          jmp 0x1425c7841
0x14038d5f8  e988dac7ff          jmp 0x14000b085
0x14038d5fd  e9c4dac7ff          jmp 0x14000b0c6
0x14038d602  4c89e4              mov rsp, r12
0x14038d605  e884fbffff          call 0x14038d18e
0x14038d60a  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038d612  ff542408            call qword ptr [rsp + 8]
0x14038d616  488da42440feffff    lea rsp, [rsp - 0x1c0]
```

**What it does**: XMM memcpy loop (16-byte stride). Used across the driver for bulk-copy operations during VM state save/restore.

---

## `0x14038d3bb` — VMP pop-return helper

```asm
0x14038d3bb  50                  push rax
0x14038d3bc  53                  push rbx
0x14038d3bd  48c7c0a26ac7ff      mov rax, 0xffffffffffc76aa2
0x14038d3c4  488b5c2410          mov rbx, qword ptr [rsp + 0x10]
0x14038d3c9  488d1c03            lea rbx, [rbx + rax]
0x14038d3cd  48899c24d8000000    mov qword ptr [rsp + 0xd8], rbx
0x14038d3d5  5b                  pop rbx
0x14038d3d6  58                  pop rax
0x14038d3d7  c3                  ret 
0x14038d3d8  488b4c2408          mov rcx, qword ptr [rsp + 8]
0x14038d3dd  0f10542410          movups xmm2, xmmword ptr [rsp + 0x10]
0x14038d3e2  440f10642420        movups xmm12, xmmword ptr [rsp + 0x20]
0x14038d3e8  4c8b442430          mov r8, qword ptr [rsp + 0x30]
0x14038d3ed  440f104c2438        movups xmm9, xmmword ptr [rsp + 0x38]
0x14038d3f3  4c8b642448          mov r12, qword ptr [rsp + 0x48]
0x14038d3f8  4c8b742450          mov r14, qword ptr [rsp + 0x50]
0x14038d3fd  0f105c2458          movups xmm3, xmmword ptr [rsp + 0x58]
0x14038d402  440f10442468        movups xmm8, xmmword ptr [rsp + 0x68]
0x14038d408  0f106c2478          movups xmm5, xmmword ptr [rsp + 0x78]
0x14038d40d  488bb42488000000    mov rsi, qword ptr [rsp + 0x88]
0x14038d415  440f10bc2498000000  movups xmm15, xmmword ptr [rsp + 0x98]
```

**What it does**: Pop-return / PC helper. Classic push imm / call next / pop reg trick to materialize PC or embedded constant into RAX.

---

## `0x14038d18e` — VMP saved-RAX accessor

```asm
0x14038d18e  488b4c2410          mov rcx, qword ptr [rsp + 0x10]
0x14038d193  0f10542418          movups xmm2, xmmword ptr [rsp + 0x18]
0x14038d198  440f10642428        movups xmm12, xmmword ptr [rsp + 0x28]
0x14038d19e  4c8b442438          mov r8, qword ptr [rsp + 0x38]
0x14038d1a3  440f104c2440        movups xmm9, xmmword ptr [rsp + 0x40]
0x14038d1a9  4c8b642450          mov r12, qword ptr [rsp + 0x50]
0x14038d1ae  4c8b742458          mov r14, qword ptr [rsp + 0x58]
0x14038d1b3  0f105c2460          movups xmm3, xmmword ptr [rsp + 0x60]
0x14038d1b8  440f10442470        movups xmm8, xmmword ptr [rsp + 0x70]
0x14038d1be  0f10ac2480000000    movups xmm5, xmmword ptr [rsp + 0x80]
0x14038d1c6  488bb42490000000    mov rsi, qword ptr [rsp + 0x90]
0x14038d1ce  440f10bc24a0000000  movups xmm15, xmmword ptr [rsp + 0xa0]
0x14038d1d7  0f10bc24b8000000    movups xmm7, xmmword ptr [rsp + 0xb8]
0x14038d1df  440f10b424d0000000  movups xmm14, xmmword ptr [rsp + 0xd0]
0x14038d1e8  0f10b424e0000000    movups xmm6, xmmword ptr [rsp + 0xe0]
0x14038d1f0  4c8b8c24f0000000    mov r9, qword ptr [rsp + 0xf0]
0x14038d1f8  488b8424f8000000    mov rax, qword ptr [rsp + 0xf8]
0x14038d200  4c8bac2400010000    mov r13, qword ptr [rsp + 0x100]
0x14038d208  4c8bbc2408010000    mov r15, qword ptr [rsp + 0x108]
0x14038d210  4c8b9c2410010000    mov r11, qword ptr [rsp + 0x110]
0x14038d218  440f109c2418010000  movups xmm11, xmmword ptr [rsp + 0x118]
0x14038d221  488bac2428010000    mov rbp, qword ptr [rsp + 0x128]
0x14038d229  4c8b942430010000    mov r10, qword ptr [rsp + 0x130]
0x14038d231  0f10a42438010000    movups xmm4, xmmword ptr [rsp + 0x138]
0x14038d239  440f10942448010000  movups xmm10, xmmword ptr [rsp + 0x148]
0x14038d242  488b9c2458010000    mov rbx, qword ptr [rsp + 0x158]
0x14038d24a  488bbc2460010000    mov rdi, qword ptr [rsp + 0x160]
0x14038d252  0f10842468010000    movups xmm0, xmmword ptr [rsp + 0x168]
0x14038d25a  488b942478010000    mov rdx, qword ptr [rsp + 0x178]
0x14038d262  0f108c2480010000    movups xmm1, xmmword ptr [rsp + 0x180]
0x14038d26a  440f10ac2490010000  movups xmm13, xmmword ptr [rsp + 0x190]
0x14038d273  c3                  ret 
0x14038d274  4c89e4              mov rsp, r12
0x14038d277  e812ffffff          call 0x14038d18e
0x14038d27c  488da424c0010000    lea rsp, [rsp + 0x1c0]
0x14038d284  ff542408            call qword ptr [rsp + 8]
0x14038d288  488da42440feffff    lea rsp, [rsp - 0x1c0]
0x14038d290  e8cefdffff          call 0x14038d063
0x14038d295  48b861fdc7c8fd88b50c  movabs rax, 0xcb588fdc8c7fd61
0x14038d29f  49890424            mov qword ptr [r12], rax
0x14038d2a3  4883e4f0            and rsp, 0xfffffffffffffff0
0x14038d2a7  4883ec08            sub rsp, 8
0x14038d2ab  e9403b0001          jmp 0x141390df0
0x14038d2b0  48894c2408          mov qword ptr [rsp + 8], rcx
0x14038d2b5  0f11542410          movups xmmword ptr [rsp + 0x10], xmm2
```

**What it does**: Saved-RAX accessor. Returns value at [rsp+0xf8] = saved RAX slot in primary frame. 230-byte size suggests additional layout selection logic.

---

