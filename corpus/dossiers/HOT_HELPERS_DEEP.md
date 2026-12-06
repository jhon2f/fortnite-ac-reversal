# EAC — hot helper functions deep analysis

Each entry: full disasm of a function called hundreds/thousands of times across its binary.

---

## bdll `0x1802925d0` — 1674x hottest b.dll helper (904B)

```asm
0x1802925d0  488bc1          mov rax, rcx
0x1802925d3  4c8bc9          mov r9, rcx
0x1802925d6  4c8d1523dad6ff  lea r10, [rip - 0x2925dd]
0x1802925dd  0fb6d2          movzx edx, dl
0x1802925e0  49bb0101010101010101  movabs r11, 0x101010101010101
0x1802925ea  4c0fafda        imul r11, rdx
0x1802925ee  66490f6ec3      movq xmm0, r11
0x1802925f3  4983f80f        cmp r8, 0xf
0x1802925f7  0f8783000000    ja 0x180292680
0x1802925fd  0f1f00          nop dword ptr [rax]
0x180292600  4903c8          add rcx, r8
0x180292603  478b8c82d0343000  mov r9d, dword ptr [r10 + r8*4 + 0x3034d0]
0x18029260b  4d03ca          add r9, r10
0x18029260e  41ffe1          jmp r9
0x180292611  4c8959f1        mov qword ptr [rcx - 0xf], r11
0x180292615  448959f9        mov dword ptr [rcx - 7], r11d
0x180292619  66448959fd      mov word ptr [rcx - 3], r11w
0x18029261e  448859ff        mov byte ptr [rcx - 1], r11b
0x180292622  c3              ret 
```

---

## bdll `0x180292970` — 88x b.dll helper (168B)

```asm
0x180292970  488bc1          mov rax, rcx
0x180292973  48f7d9          neg rcx
0x180292976  48a907000000    test rax, 7
0x18029297c  740f            je 0x18029298d
0x18029297e  6690            nop 
0x180292980  8a10            mov dl, byte ptr [rax]
0x180292982  48ffc0          inc rax
0x180292985  84d2            test dl, dl
0x180292987  745f            je 0x1802929e8
0x180292989  a807            test al, 7
0x18029298b  75f3            jne 0x180292980
0x18029298d  49b8fffefefefefefe7e  movabs r8, 0x7efefefefefefeff
0x180292997  49bb0001010101010181  movabs r11, 0x8101010101010100
0x1802929a1  488b10          mov rdx, qword ptr [rax]
0x1802929a4  4d8bc8          mov r9, r8
0x1802929a7  4883c008        add rax, 8
0x1802929ab  4c03ca          add r9, rdx
0x1802929ae  48f7d2          not rdx
0x1802929b1  4933d1          xor rdx, r9
0x1802929b4  4923d3          and rdx, r11
0x1802929b7  74e8            je 0x1802929a1
0x1802929b9  488b50f8        mov rdx, qword ptr [rax - 8]
0x1802929bd  84d2            test dl, dl
0x1802929bf  7451            je 0x180292a12
0x1802929c1  84f6            test dh, dh
0x1802929c3  7447            je 0x180292a0c
0x1802929c5  48c1ea10        shr rdx, 0x10
0x1802929c9  84d2            test dl, dl
0x1802929cb  7439            je 0x180292a06
0x1802929cd  84f6            test dh, dh
0x1802929cf  742f            je 0x180292a00
0x1802929d1  48c1ea10        shr rdx, 0x10
0x1802929d5  84d2            test dl, dl
0x1802929d7  7421            je 0x1802929fa
0x1802929d9  84f6            test dh, dh
0x1802929db  7417            je 0x1802929f4
0x1802929dd  c1ea10          shr edx, 0x10
0x1802929e0  84d2            test dl, dl
0x1802929e2  740a            je 0x1802929ee
0x1802929e4  84f6            test dh, dh
0x1802929e6  75b9            jne 0x1802929a1
0x1802929e8  488d4408ff      lea rax, [rax + rcx - 1]
0x1802929ed  c3              ret 
```

---

## bdll `0x180185f38` — 20x b.dll helper (445B)

```asm
0x180185f38  4157            push r15
0x180185f3a  4156            push r14
0x180185f3c  4155            push r13
0x180185f3e  4154            push r12
0x180185f40  56              push rsi
0x180185f41  57              push rdi
0x180185f42  53              push rbx
0x180185f43  4883ec20        sub rsp, 0x20
0x180185f47  4c89ce          mov rsi, r9
0x180185f4a  4889cf          mov rdi, rcx
0x180185f4d  49beeb113113bb49d094  movabs r14, 0x94d049bb133111eb
0x180185f57  4989cf          mov r15, rcx
0x180185f5a  4d0faffe        imul r15, r14
0x180185f5e  4d89fd          mov r13, r15
0x180185f61  49c1ed20        shr r13, 0x20
0x180185f65  4c89fb          mov rbx, r15
0x180185f68  48c1eb3c        shr rbx, 0x3c
0x180185f6c  4d89ec          mov r12, r13
0x180185f6f  89d9            mov ecx, ebx
0x180185f71  49d3ec          shr r12, cl
0x180185f74  4d31fc          xor r12, r15
0x180185f77  4d0fafe6        imul r12, r14
0x180185f7b  4931fc          xor r12, rdi
0x180185f7e  48c1e609        shl rsi, 9
0x180185f82  4c09c6          or rsi, r8
0x180185f85  7410            je 0x180185f97
0x180185f87  4889d0          mov rax, rdx
0x180185f8a  4889f1          mov rcx, rsi
0x180185f8d  31d2            xor edx, edx
0x180185f8f  4989c0          mov r8, rax
0x180185f92  e839c61000      call 0x1802925d0
0x180185f97  89d9            mov ecx, ebx
0x180185f99  49d3ed          shr r13, cl
0x180185f9c  4d31ef          xor r15, r13
0x180185f9f  4d0faffe        imul r15, r14
0x180185fa3  4931ff          xor r15, rdi
0x180185fa6  48b8cbc40706ecc71f13  movabs rax, 0x131fc7ec0607c4cb
0x180185fb0  490fafc4        imul rax, r12
0x180185fb4  488b0dbdb61700  mov rcx, qword ptr [rip + 0x17b6bd]
0x180185fbb  48f7d8          neg rax
0x180185fbe  488b1c01        mov rbx, qword ptr [rcx + rax]
0x180185fc2  48b849086e48393f47a1  movabs rax, 0xa1473f39486e0849
0x180185fcc  490fafc4        imul rax, r12
0x180185fd0  488b0da9b61700  mov rcx, qword ptr [rip + 0x17b6a9]
0x180185fd7  48f7d8          neg rax
0x180185fda  488b0c01        mov rcx, qword ptr [rcx + rax]
0x180185fde  48b8d77affbbe04f487b  movabs rax, 0x7b484fe0bbff7ad7
0x180185fe8  490fafc4        imul rax, r12
0x180185fec  488b1595b61700  mov rdx, qword ptr [rip + 0x17b695]
0x180185ff3  48f7d8          neg rax
0x180185ff6  4c8b3402        mov r14, qword ptr [rdx + rax]
0x180185ffa  48b8859e2d283f9a4719  movabs rax, 0x19479a3f282d9e85
0x180186004  490fafc4        imul rax, r12
0x180186008  488b1581b61700  mov rdx, qword ptr [rip + 0x17b681]
0x18018600f  48f7d8          neg rax
0x180186012  488b1402        mov rdx, qword ptr [rdx + rax]
0x180186016  48b84e890976b1d1ae25  movabs rax, 0x25aed1b17609894e
0x180186020  490fafc7        imul rax, r15
0x180186024  49b833d8de2b3da6fef0  movabs r8, 0xf0fea63d2bded833
0x18018602e  4931f8          xor r8, rdi
```

---

## driver `0x14027c200` — 875x driver helper (263B)

```asm
0x14027c200  488bc1          mov rax, rcx
0x14027c203  0fb6d2          movzx edx, dl
0x14027c206  49b90101010101010101  movabs r9, 0x101010101010101
0x14027c210  490fafd1        imul rdx, r9
0x14027c214  66480f6ec2      movq xmm0, rdx
0x14027c219  0f16c0          movlhps xmm0, xmm0
0x14027c21c  4983f840        cmp r8, 0x40
0x14027c220  726e            jb 0x14027c290
0x14027c222  f60517b00a0002  test byte ptr [rip + 0xab017], 2
0x14027c229  740d            je 0x14027c238
0x14027c22b  4981f820030000  cmp r8, 0x320
0x14027c232  0f8308010000    jae 0x14027c340
0x14027c238  0f1101          movups xmmword ptr [rcx], xmm0
0x14027c23b  4c03c1          add r8, rcx
0x14027c23e  4883c110        add rcx, 0x10
0x14027c242  4883e1f0        and rcx, 0xfffffffffffffff0
0x14027c246  4c2bc1          sub r8, rcx
0x14027c249  4983f840        cmp r8, 0x40
0x14027c24d  7247            jb 0x14027c296
0x14027c24f  4a8d5401f0      lea rdx, [rcx + r8 - 0x10]
0x14027c254  4e8d4c01d0      lea r9, [rcx + r8 - 0x30]
0x14027c259  4983e1f0        and r9, 0xfffffffffffffff0
0x14027c25d  49c1e806        shr r8, 6
0x14027c261  0f2901          movaps xmmword ptr [rcx], xmm0
0x14027c264  0f294110        movaps xmmword ptr [rcx + 0x10], xmm0
0x14027c268  4883c140        add rcx, 0x40
0x14027c26c  49ffc8          dec r8
0x14027c26f  0f2941e0        movaps xmmword ptr [rcx - 0x20], xmm0
0x14027c273  0f2941f0        movaps xmmword ptr [rcx - 0x10], xmm0
0x14027c277  75e8            jne 0x14027c261
0x14027c279  410f2901        movaps xmmword ptr [r9], xmm0
0x14027c27d  410f294110      movaps xmmword ptr [r9 + 0x10], xmm0
0x14027c282  410f294120      movaps xmmword ptr [r9 + 0x20], xmm0
0x14027c287  0f1102          movups xmmword ptr [rdx], xmm0
0x14027c28a  c3              ret 
```

---

## adll `0x1800e88a0` — 959x a.dll helper (904B)

```asm
0x1800e88a0  488bc1          mov rax, rcx
0x1800e88a3  4c8bc9          mov r9, rcx
0x1800e88a6  4c8d155377f1ff  lea r10, [rip - 0xe88ad]
0x1800e88ad  0fb6d2          movzx edx, dl
0x1800e88b0  49bb0101010101010101  movabs r11, 0x101010101010101
0x1800e88ba  4c0fafda        imul r11, rdx
0x1800e88be  66490f6ec3      movq xmm0, r11
0x1800e88c3  4983f80f        cmp r8, 0xf
0x1800e88c7  0f8783000000    ja 0x1800e8950
0x1800e88cd  0f1f00          nop dword ptr [rax]
0x1800e88d0  4903c8          add rcx, r8
0x1800e88d3  478b8c8230e30f00  mov r9d, dword ptr [r10 + r8*4 + 0xfe330]
0x1800e88db  4d03ca          add r9, r10
0x1800e88de  41ffe1          jmp r9
0x1800e88e1  4c8959f1        mov qword ptr [rcx - 0xf], r11
0x1800e88e5  448959f9        mov dword ptr [rcx - 7], r11d
0x1800e88e9  66448959fd      mov word ptr [rcx - 3], r11w
0x1800e88ee  448859ff        mov byte ptr [rcx - 1], r11b
0x1800e88f2  c3              ret 
```

---

## adll `0x1800e8c60` — 503x a.dll helper (1645B)

```asm
0x1800e8c60  488bc1          mov rax, rcx
0x1800e8c63  4c8d159673f1ff  lea r10, [rip - 0xe8c6a]
0x1800e8c6a  4983f80f        cmp r8, 0xf
0x1800e8c6e  0f870c010000    ja 0x1800e8d80
0x1800e8c74  666666660f1f840000000000  nop word ptr [rax + rax]
0x1800e8c80  478b8c82e0e30f00  mov r9d, dword ptr [r10 + r8*4 + 0xfe3e0]
0x1800e8c88  4d03ca          add r9, r10
0x1800e8c8b  41ffe1          jmp r9
0x1800e8c8e  c3              ret 
```

---

## adll `0x1800e87c0` — 75x a.dll helper (168B)

```asm
0x1800e87c0  488bc1          mov rax, rcx
0x1800e87c3  48f7d9          neg rcx
0x1800e87c6  48a907000000    test rax, 7
0x1800e87cc  740f            je 0x1800e87dd
0x1800e87ce  6690            nop 
0x1800e87d0  8a10            mov dl, byte ptr [rax]
0x1800e87d2  48ffc0          inc rax
0x1800e87d5  84d2            test dl, dl
0x1800e87d7  745f            je 0x1800e8838
0x1800e87d9  a807            test al, 7
0x1800e87db  75f3            jne 0x1800e87d0
0x1800e87dd  49b8fffefefefefefe7e  movabs r8, 0x7efefefefefefeff
0x1800e87e7  49bb0001010101010181  movabs r11, 0x8101010101010100
0x1800e87f1  488b10          mov rdx, qword ptr [rax]
0x1800e87f4  4d8bc8          mov r9, r8
0x1800e87f7  4883c008        add rax, 8
0x1800e87fb  4c03ca          add r9, rdx
0x1800e87fe  48f7d2          not rdx
0x1800e8801  4933d1          xor rdx, r9
0x1800e8804  4923d3          and rdx, r11
0x1800e8807  74e8            je 0x1800e87f1
0x1800e8809  488b50f8        mov rdx, qword ptr [rax - 8]
0x1800e880d  84d2            test dl, dl
0x1800e880f  7451            je 0x1800e8862
0x1800e8811  84f6            test dh, dh
0x1800e8813  7447            je 0x1800e885c
0x1800e8815  48c1ea10        shr rdx, 0x10
0x1800e8819  84d2            test dl, dl
0x1800e881b  7439            je 0x1800e8856
0x1800e881d  84f6            test dh, dh
0x1800e881f  742f            je 0x1800e8850
0x1800e8821  48c1ea10        shr rdx, 0x10
0x1800e8825  84d2            test dl, dl
0x1800e8827  7421            je 0x1800e884a
0x1800e8829  84f6            test dh, dh
0x1800e882b  7417            je 0x1800e8844
0x1800e882d  c1ea10          shr edx, 0x10
0x1800e8830  84d2            test dl, dl
0x1800e8832  740a            je 0x1800e883e
0x1800e8834  84f6            test dh, dh
0x1800e8836  75b9            jne 0x1800e87f1
0x1800e8838  488d4408ff      lea rax, [rax + rcx - 1]
0x1800e883d  c3              ret 
```

---

