# bdll + adll Export Disassembly

## bdll - internal DLL `b.dll`

### ord 1 `(by ordinal)` -> `0x18004fea3` (section `.text`)

```asm
0x18004fea3  e9bdd33500                jmp      0x1803ad265
0x18004fea8  498b0424                  mov      rax, qword ptr [r12]
0x18004feac  48b9334de8bc7f1c7b74      movabs   rcx, 0x747b1c7fbce84d33
0x18004feb6  4801c1                    add      rcx, rax
0x18004feb9  49890c24                  mov      qword ptr [r12], rcx
0x18004febd  48ba1b1e144d11aba127      movabs   rdx, 0x27a1ab114d141e1b
0x18004fec7  4989942498010000          mov      qword ptr [r12 + 0x198], rdx
0x18004fecf  48ba58304f886b966f66      movabs   rdx, 0x666f966b884f3058
0x18004fed9  4801c2                    add      rdx, rax
0x18004fedc  49899424a0010000          mov      qword ptr [r12 + 0x1a0], rdx
0x18004fee4  49034c2450                add      rcx, qword ptr [r12 + 0x50]
0x18004fee9  48b8c4193c7b7200b21e      movabs   rax, 0x1eb200727b3c19c4
0x18004fef3  4801c8                    add      rax, rcx
0x18004fef6  ffe0                      jmp      rax
0x18004fef8  498b0424                  mov      rax, qword ptr [r12]
0x18004fefc  48b94d6166b025b57793      movabs   rcx, 0x9377b525b066614d
0x18004ff06  4801c1                    add      rcx, rax
0x18004ff09  49890c24                  mov      qword ptr [r12], rcx
0x18004ff0d  48baf02001cd566c7fd2      movabs   rdx, 0xd27f6c56cd0120f0
0x18004ff17  49899424a8010000          mov      qword ptr [r12 + 0x1a8], rdx
0x18004ff1f  48ba4fbf1c9cbd28144f      movabs   rdx, 0x4f1428bd9c1cbf4f
0x18004ff29  4801c2                    add      rdx, rax
0x18004ff2c  49899424b0010000          mov      qword ptr [r12 + 0x1b0], rdx
0x18004ff34  49034c2450                add      rcx, qword ptr [r12 + 0x50]
0x18004ff39  48b843aace10c4864511      movabs   rax, 0x114586c410ceaa43
0x18004ff43  4801c8                    add      rax, rcx
0x18004ff46  ffe0                      jmp      rax
0x18004ff48  498b0424                  mov      rax, qword ptr [r12]
0x18004ff4c  48b99852aa43fb9c435b      movabs   rcx, 0x5b439cfb43aa5298
0x18004ff56  4801c1                    add      rcx, rax
```

### ord 2 `(by ordinal)` -> `0x18022de30` (section `.text`)

```asm
0x18022de30  4881ecb8000000            sub      rsp, 0xb8
0x18022de37  48890424                  mov      qword ptr [rsp], rax
0x18022de3b  48894c2408                mov      qword ptr [rsp + 8], rcx
0x18022de40  4889542410                mov      qword ptr [rsp + 0x10], rdx
0x18022de45  48896c2418                mov      qword ptr [rsp + 0x18], rbp
0x18022de4a  4c89442420                mov      qword ptr [rsp + 0x20], r8
0x18022de4f  4c894c2428                mov      qword ptr [rsp + 0x28], r9
0x18022de54  4c89542430                mov      qword ptr [rsp + 0x30], r10
0x18022de59  4c895c2438                mov      qword ptr [rsp + 0x38], r11
0x18022de5e  4889742440                mov      qword ptr [rsp + 0x40], rsi
0x18022de63  48897c2448                mov      qword ptr [rsp + 0x48], rdi
0x18022de68  48895c2450                mov      qword ptr [rsp + 0x50], rbx
0x18022de6d  0f11442458                movups   xmmword ptr [rsp + 0x58], xmm0
0x18022de72  0f114c2468                movups   xmmword ptr [rsp + 0x68], xmm1
0x18022de77  0f11542478                movups   xmmword ptr [rsp + 0x78], xmm2
0x18022de7c  0f119c2488000000          movups   xmmword ptr [rsp + 0x88], xmm3
0x18022de84  0f11a42498000000          movups   xmmword ptr [rsp + 0x98], xmm4
0x18022de8c  0f11ac24a8000000          movups   xmmword ptr [rsp + 0xa8], xmm5
0x18022de94  488bcc                    mov      rcx, rsp
0x18022de97  488bec                    mov      rbp, rsp
0x18022de9a  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x18022de9e  4883ec20                  sub      rsp, 0x20
0x18022dea2  e8a9b1ffff                call     0x180229050
0x18022dea7  488be5                    mov      rsp, rbp
0x18022deaa  488b4c2408                mov      rcx, qword ptr [rsp + 8]
0x18022deaf  488b542410                mov      rdx, qword ptr [rsp + 0x10]
0x18022deb4  488b6c2418                mov      rbp, qword ptr [rsp + 0x18]
0x18022deb9  4c8b442420                mov      r8, qword ptr [rsp + 0x20]
0x18022debe  4c8b4c2428                mov      r9, qword ptr [rsp + 0x28]
0x18022dec3  4c8b542430                mov      r10, qword ptr [rsp + 0x30]
```

### ord 3 `(by ordinal)` -> `0x18030a0e0` (section `.data`)

Data bytes (first 64): `a0dd2280010000000000000000000000b0dd2280010000000000000000000000c0dd228001000000000000000000000000de2280010000000000000000000000`

### ord 4 `(by ordinal)` -> `0x18004fce2` (section `.text`)

```asm
0x18004fce2  e9f23a3500                jmp      0x1803a37d9
0x18004fce7  498b0424                  mov      rax, qword ptr [r12]
0x18004fceb  48b9699afb49edff9545      movabs   rcx, 0x4595ffed49fb9a69
0x18004fcf5  4801c1                    add      rcx, rax
0x18004fcf8  49890c24                  mov      qword ptr [r12], rcx
0x18004fcfc  48ba7106ae20791279e4      movabs   rdx, 0xe479127920ae0671
0x18004fd06  4989942498010000          mov      qword ptr [r12 + 0x198], rdx
0x18004fd0e  48ba1218fd7ce377c97c      movabs   rdx, 0x7cc977e37cfd1812
0x18004fd18  4801c2                    add      rdx, rax
0x18004fd1b  49899424a0010000          mov      qword ptr [r12 + 0x1a0], rdx
0x18004fd23  49034c2450                add      rcx, qword ptr [r12 + 0x50]
0x18004fd28  48b8e0f2fafa2ce35aa2      movabs   rax, 0xa25ae32cfafaf2e0
0x18004fd32  4801c8                    add      rax, rcx
0x18004fd35  ffe0                      jmp      rax
0x18004fd37  498b0424                  mov      rax, qword ptr [r12]
0x18004fd3b  48b9944ac1e7933a8469      movabs   rcx, 0x69843a93e7c14a94
0x18004fd45  4801c1                    add      rcx, rax
0x18004fd48  49890c24                  mov      qword ptr [r12], rcx
0x18004fd4c  48bacb13f15917b0993c      movabs   rdx, 0x3c99b01759f113cb
0x18004fd56  4801c2                    add      rdx, rax
0x18004fd59  49899424a0010000          mov      qword ptr [r12 + 0x1a0], rdx
0x18004fd61  49034c2450                add      rcx, qword ptr [r12 + 0x50]
0x18004fd66  48b86c19f2db9f02d57b      movabs   rax, 0x7bd5029fdbf2196c
0x18004fd70  4801c8                    add      rax, rcx
0x18004fd73  ffe0                      jmp      rax
0x18004fd75  498b0424                  mov      rax, qword ptr [r12]
0x18004fd79  48b908d44a6da30e5b64      movabs   rcx, 0x645b0ea36d4ad408
0x18004fd83  4801c1                    add      rcx, rax
0x18004fd86  49890c24                  mov      qword ptr [r12], rcx
0x18004fd8a  48ba80aa3cf193f16ca3      movabs   rdx, 0xa36cf193f13caa80
```

### ord 5 `(by ordinal)` -> `0x1802f2760` (section `.rdata`)

```asm
0x1802f2760  0400                      add      al, 0
0x1802f2762  0000                      add      byte ptr [rax], al
0x1802f2764  d900                      fld      dword ptr [rax]
0x1802f2766  0000                      add      byte ptr [rax], al
0x1802f2768  110b                      adc      dword ptr [rbx], ecx
```

## adll - internal DLL `a.dll`

### ord 1 `a` -> `0x1800c7837` (section `.text`)

```asm
0x1800c7837  e9ff551502                jmp      0x18221ce3b
0x1800c783c  0000                      add      byte ptr [rax], al
0x1800c783e  0000                      add      byte ptr [rax], al
0x1800c7840  0000                      add      byte ptr [rax], al
0x1800c7842  0000                      add      byte ptr [rax], al
0x1800c7844  0000                      add      byte ptr [rax], al
0x1800c7846  0000                      add      byte ptr [rax], al
0x1800c7848  0000                      add      byte ptr [rax], al
0x1800c784a  0000                      add      byte ptr [rax], al
0x1800c784c  0000                      add      byte ptr [rax], al
0x1800c784e  0000                      add      byte ptr [rax], al
0x1800c7850  0000                      add      byte ptr [rax], al
0x1800c7852  0000                      add      byte ptr [rax], al
0x1800c7854  0000                      add      byte ptr [rax], al
0x1800c7856  0000                      add      byte ptr [rax], al
0x1800c7858  0000                      add      byte ptr [rax], al
0x1800c785a  0000                      add      byte ptr [rax], al
0x1800c785c  0000                      add      byte ptr [rax], al
0x1800c785e  0000                      add      byte ptr [rax], al
0x1800c7860  0000                      add      byte ptr [rax], al
0x1800c7862  0000                      add      byte ptr [rax], al
0x1800c7864  0000                      add      byte ptr [rax], al
0x1800c7866  e9c9db1502                jmp      0x182225434
0x1800c786b  0000                      add      byte ptr [rax], al
0x1800c786d  0000                      add      byte ptr [rax], al
0x1800c786f  0000                      add      byte ptr [rax], al
0x1800c7871  0000                      add      byte ptr [rax], al
0x1800c7873  0000                      add      byte ptr [rax], al
0x1800c7875  0000                      add      byte ptr [rax], al
0x1800c7877  0000                      add      byte ptr [rax], al
```

### ord 2 `b` -> `0x1800c7892` (section `.text`)

```asm
0x1800c7892  e9567e1502                jmp      0x18221f6ed
0x1800c7897  0000                      add      byte ptr [rax], al
0x1800c7899  0000                      add      byte ptr [rax], al
0x1800c789b  0000                      add      byte ptr [rax], al
0x1800c789d  0000                      add      byte ptr [rax], al
0x1800c789f  0000                      add      byte ptr [rax], al
0x1800c78a1  0000                      add      byte ptr [rax], al
0x1800c78a3  0000                      add      byte ptr [rax], al
0x1800c78a5  0000                      add      byte ptr [rax], al
0x1800c78a7  0000                      add      byte ptr [rax], al
0x1800c78a9  0000                      add      byte ptr [rax], al
0x1800c78ab  0000                      add      byte ptr [rax], al
0x1800c78ad  0000                      add      byte ptr [rax], al
0x1800c78af  0000                      add      byte ptr [rax], al
0x1800c78b1  0000                      add      byte ptr [rax], al
0x1800c78b3  0000                      add      byte ptr [rax], al
0x1800c78b5  0000                      add      byte ptr [rax], al
0x1800c78b7  0000                      add      byte ptr [rax], al
0x1800c78b9  0000                      add      byte ptr [rax], al
0x1800c78bb  0000                      add      byte ptr [rax], al
0x1800c78bd  0000                      add      byte ptr [rax], al
0x1800c78bf  0000                      add      byte ptr [rax], al
0x1800c78c1  e9788f1502                jmp      0x18222083e
0x1800c78c6  0000                      add      byte ptr [rax], al
0x1800c78c8  0000                      add      byte ptr [rax], al
0x1800c78ca  0000                      add      byte ptr [rax], al
0x1800c78cc  0000                      add      byte ptr [rax], al
0x1800c78ce  0000                      add      byte ptr [rax], al
0x1800c78d0  0000                      add      byte ptr [rax], al
0x1800c78d2  0000                      add      byte ptr [rax], al
```

### ord 3 `c` -> `0x1800c78c1` (section `.text`)

```asm
0x1800c78c1  e9788f1502                jmp      0x18222083e
0x1800c78c6  0000                      add      byte ptr [rax], al
0x1800c78c8  0000                      add      byte ptr [rax], al
0x1800c78ca  0000                      add      byte ptr [rax], al
0x1800c78cc  0000                      add      byte ptr [rax], al
0x1800c78ce  0000                      add      byte ptr [rax], al
0x1800c78d0  0000                      add      byte ptr [rax], al
0x1800c78d2  0000                      add      byte ptr [rax], al
0x1800c78d4  0000                      add      byte ptr [rax], al
0x1800c78d6  0000                      add      byte ptr [rax], al
0x1800c78d8  0000                      add      byte ptr [rax], al
0x1800c78da  0000                      add      byte ptr [rax], al
0x1800c78dc  0000                      add      byte ptr [rax], al
0x1800c78de  0000                      add      byte ptr [rax], al
0x1800c78e0  0000                      add      byte ptr [rax], al
0x1800c78e2  0000                      add      byte ptr [rax], al
0x1800c78e4  0000                      add      byte ptr [rax], al
0x1800c78e6  0000                      add      byte ptr [rax], al
0x1800c78e8  0000                      add      byte ptr [rax], al
0x1800c78ea  0000                      add      byte ptr [rax], al
0x1800c78ec  0000                      add      byte ptr [rax], al
0x1800c78ee  0000                      add      byte ptr [rax], al
0x1800c78f0  0000                      add      byte ptr [rax], al
0x1800c78f2  00e9                      add      cl, ch
```

### ord 4 `d` -> `0x18002ddb2` (section `.text`)

```asm
0x18002ddb2  c3                        ret      
0x18002ddb3  cc                        int3     
0x18002ddb4  4157                      push     r15
0x18002ddb6  4156                      push     r14
0x18002ddb8  4155                      push     r13
0x18002ddba  4154                      push     r12
0x18002ddbc  56                        push     rsi
0x18002ddbd  57                        push     rdi
0x18002ddbe  53                        push     rbx
0x18002ddbf  4883ec30                  sub      rsp, 0x30
0x18002ddc3  4889d6                    mov      rsi, rdx
0x18002ddc6  4889cb                    mov      rbx, rcx
0x18002ddc9  48b8eb113113bb49d094      movabs   rax, 0x94d049bb133111eb
0x18002ddd3  4989cc                    mov      r12, rcx
0x18002ddd6  4c0fafe0                  imul     r12, rax
0x18002ddda  4c89e2                    mov      rdx, r12
0x18002dddd  48c1ea20                  shr      rdx, 0x20
0x18002dde1  4c89e1                    mov      rcx, r12
0x18002dde4  48c1e93c                  shr      rcx, 0x3c
0x18002dde8  48d3ea                    shr      rdx, cl
0x18002ddeb  4885f6                    test     rsi, rsi
0x18002ddee  0f840d010000              je       0x18002df01
0x18002ddf4  4d89ce                    mov      r14, r9
0x18002ddf7  4c89c7                    mov      rdi, r8
0x18002ddfa  4931d4                    xor      r12, rdx
0x18002ddfd  4c0fafe0                  imul     r12, rax
0x18002de01  4931dc                    xor      r12, rbx
0x18002de04  4c8d4608                  lea      r8, [rsi + 8]
0x18002de08  48b84a27deaecc2fb9dd      movabs   rax, 0xddb92fccaede274a
0x18002de12  490fafc4                  imul     rax, r12
```

### ord 5 `e` -> `0x1800c78f3` (section `.text`)

```asm
0x1800c78f3  e98eba1502                jmp      0x182223386
0x1800c78f8  0000                      add      byte ptr [rax], al
0x1800c78fa  0000                      add      byte ptr [rax], al
0x1800c78fc  0000                      add      byte ptr [rax], al
0x1800c78fe  0000                      add      byte ptr [rax], al
0x1800c7900  0000                      add      byte ptr [rax], al
0x1800c7902  0000                      add      byte ptr [rax], al
0x1800c7904  0000                      add      byte ptr [rax], al
0x1800c7906  0000                      add      byte ptr [rax], al
0x1800c7908  0000                      add      byte ptr [rax], al
0x1800c790a  0000                      add      byte ptr [rax], al
0x1800c790c  0000                      add      byte ptr [rax], al
0x1800c790e  0000                      add      byte ptr [rax], al
0x1800c7910  0000                      add      byte ptr [rax], al
0x1800c7912  0000                      add      byte ptr [rax], al
0x1800c7914  0000                      add      byte ptr [rax], al
0x1800c7916  0000                      add      byte ptr [rax], al
0x1800c7918  0000                      add      byte ptr [rax], al
0x1800c791a  0000                      add      byte ptr [rax], al
0x1800c791c  0000                      add      byte ptr [rax], al
0x1800c791e  00e9                      add      cl, ch
```

