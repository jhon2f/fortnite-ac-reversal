# EAC Driver — VMP sub-dispatcher + helper full disasm

Every VMP machinery helper in the driver, fully disassembled.

---

## `0x14038d3d8` — VMP sub-dispatcher 1 (called from cluster#2 handlers)

```asm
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
0x14038d4a1  488b942470010000    mov rdx, qword ptr [rsp + 0x170]
0x14038d4a9  0f108c2478010000    movups xmm1, xmmword ptr [rsp + 0x178]
0x14038d4b1  440f10ac2488010000  movups xmm13, xmmword ptr [rsp + 0x188]
0x14038d4ba  c3                  ret 
```

---

## `0x1403902ad` — VMP sub-dispatcher 2 (called from cluster#2 handlers)

```asm
0x1403902ad  48894c2408          mov qword ptr [rsp + 8], rcx
0x1403902b2  0f11542410          movups xmmword ptr [rsp + 0x10], xmm2
0x1403902b7  440f11642420        movups xmmword ptr [rsp + 0x20], xmm12
0x1403902bd  4c89442430          mov qword ptr [rsp + 0x30], r8
0x1403902c2  440f114c2438        movups xmmword ptr [rsp + 0x38], xmm9
0x1403902c8  4c89642448          mov qword ptr [rsp + 0x48], r12
0x1403902cd  4c89742450          mov qword ptr [rsp + 0x50], r14
0x1403902d2  0f115c2458          movups xmmword ptr [rsp + 0x58], xmm3
0x1403902d7  440f11442468        movups xmmword ptr [rsp + 0x68], xmm8
0x1403902dd  0f116c2478          movups xmmword ptr [rsp + 0x78], xmm5
0x1403902e2  4889b42488000000    mov qword ptr [rsp + 0x88], rsi
0x1403902ea  50                  push rax
0x1403902eb  9c                  pushfq 
0x1403902ec  58                  pop rax
0x1403902ed  4889842498000000    mov qword ptr [rsp + 0x98], rax
0x1403902f5  58                  pop rax
0x1403902f6  440f11bc2498000000  movups xmmword ptr [rsp + 0x98], xmm15
0x1403902ff  50                  push rax
0x140390300  488d8424d0010000    lea rax, [rsp + 0x1d0]
0x140390308  48898424b0000000    mov qword ptr [rsp + 0xb0], rax
0x140390310  58                  pop rax
0x140390311  0f11bc24b0000000    movups xmmword ptr [rsp + 0xb0], xmm7
0x140390319  e89a000000          call 0x1403903b8
0x14039031e  440f11b424c8000000  movups xmmword ptr [rsp + 0xc8], xmm14
0x140390327  0f11b424d8000000    movups xmmword ptr [rsp + 0xd8], xmm6
0x14039032f  4c898c24e8000000    mov qword ptr [rsp + 0xe8], r9
0x140390337  48898424f0000000    mov qword ptr [rsp + 0xf0], rax
0x14039033f  4c89ac24f8000000    mov qword ptr [rsp + 0xf8], r13
0x140390347  4c89bc2400010000    mov qword ptr [rsp + 0x100], r15
0x14039034f  4c899c2408010000    mov qword ptr [rsp + 0x108], r11
0x140390357  440f119c2410010000  movups xmmword ptr [rsp + 0x110], xmm11
0x140390360  4889ac2420010000    mov qword ptr [rsp + 0x120], rbp
0x140390368  4c89942428010000    mov qword ptr [rsp + 0x128], r10
0x140390370  0f11a42430010000    movups xmmword ptr [rsp + 0x130], xmm4
0x140390378  440f11942440010000  movups xmmword ptr [rsp + 0x140], xmm10
0x140390381  48899c2450010000    mov qword ptr [rsp + 0x150], rbx
0x140390389  4889bc2458010000    mov qword ptr [rsp + 0x158], rdi
0x140390391  0f11842460010000    movups xmmword ptr [rsp + 0x160], xmm0
0x140390399  4889942470010000    mov qword ptr [rsp + 0x170], rdx
0x1403903a1  0f118c2478010000    movups xmmword ptr [rsp + 0x178], xmm1
0x1403903a9  440f11ac2488010000  movups xmmword ptr [rsp + 0x188], xmm13
0x1403903b2  4c8d642408          lea r12, [rsp + 8]
0x1403903b7  c3                  ret 
```

---

## `0x14038d18e` — VMP saved-RAX accessor (230B)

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
```

---

## `0x14038d3bb` — VMP pop-return / PC helper (29B)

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
```

---

## `0x14038d559` — VMP XMM memcpy loop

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
```

---

