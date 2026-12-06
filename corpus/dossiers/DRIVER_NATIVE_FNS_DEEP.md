# driver — native (non-VMP, non-obf) functions, top 50 by size

124 candidate native functions. Top 50 with full disasm (up to 50 insns each).

---

## `0x1402058f2` (19905B, 3079 insns)
- Direct calls: 49  Indirect: 121  Callers: 0

```asm
0x1402058f2  4157            push r15
0x1402058f4  4156            push r14
0x1402058f6  4155            push r13
0x1402058f8  4154            push r12
0x1402058fa  56              push rsi
0x1402058fb  57              push rdi
0x1402058fc  55              push rbp
0x1402058fd  53              push rbx
0x1402058fe  4881ec68050000  sub rsp, 0x568
0x140205905  4d89c4          mov r12, r8
0x140205908  4889542468      mov qword ptr [rsp + 0x68], rdx
0x14020590d  4189cf          mov r15d, ecx
0x140205910  488bac24d0050000  mov rbp, qword ptr [rsp + 0x5d0]
0x140205918  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x140205922  4889ea          mov rdx, rbp
0x140205925  480fafd0        imul rdx, rax
0x140205929  4889d3          mov rbx, rdx
0x14020592c  48c1eb20        shr rbx, 0x20
0x140205930  4889d1          mov rcx, rdx
0x140205933  48c1e93c        shr rcx, 0x3c
0x140205937  48d3eb          shr rbx, cl
0x14020593a  448bb424d8050000  mov r14d, dword ptr [rsp + 0x5d8]
0x140205942  4831d3          xor rbx, rdx
0x140205945  480fafd8        imul rbx, rax
0x140205949  4831eb          xor rbx, rbp
0x14020594c  4469ebc12febca  imul r13d, ebx, 0xcaeb2fc1
0x140205953  4489e8          mov eax, r13d
0x140205956  35e4e0dff3      xor eax, 0xf3dfe0e4
0x14020595b  4139c6          cmp r14d, eax
0x14020595e  7726            ja 0x140205986
0x140205960  4c89cf          mov rdi, r9
0x140205963  488bb424e0050000  mov rsi, qword ptr [rsp + 0x5e0]
0x14020596b  31c9            xor ecx, ecx
0x14020596d  4489fa          mov edx, r15d
0x140205970  e83ba00500      call 0x14025f9b0
0x140205975  69cb4f110000    imul ecx, ebx, 0x114f
0x14020597b  81f1008d0000    xor ecx, 0x8d00
0x140205981  6639c8          cmp ax, cx
0x140205984  7338            jae 0x1402059be
0x140205986  48b8fc898e0947e5645b  movabs rax, 0x5b64e547098e89fc
0x140205990  480fafd8        imul rbx, rax
0x140205994  49b8a05c38cf0c2c324e  movabs r8, 0x4e322c0ccf385ca0
0x14020599e  4931d8          xor r8, rbx
0x1402059a1  4c89e1          mov rcx, r12
0x1402059a4  31d2            xor edx, edx
0x1402059a6  4881c468050000  add rsp, 0x568
0x1402059ad  5b              pop rbx
0x1402059ae  5d              pop rbp
0x1402059af  5f              pop rdi
0x1402059b0  5e              pop rsi
```

---

## `0x1401fa019` (12205B, 2116 insns)
- Direct calls: 36  Indirect: 72  Callers: 0

```asm
0x1401fa019  4157            push r15
0x1401fa01b  4156            push r14
0x1401fa01d  4155            push r13
0x1401fa01f  4154            push r12
0x1401fa021  56              push rsi
0x1401fa022  57              push rdi
0x1401fa023  55              push rbp
0x1401fa024  53              push rbx
0x1401fa025  4881ecc8080000  sub rsp, 0x8c8
0x1401fa02c  4989c9          mov r9, rcx
0x1401fa02f  8bac2438090000  mov ebp, dword ptr [rsp + 0x938]
0x1401fa036  4c8bbc2430090000  mov r15, qword ptr [rsp + 0x930]
0x1401fa03e  4c8bb42440090000  mov r14, qword ptr [rsp + 0x940]
0x1401fa046  49c1e63c        shl r14, 0x3c
0x1401fa04a  4909d6          or r14, rdx
0x1401fa04d  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1401fa057  4c89f2          mov rdx, r14
0x1401fa05a  480fafd0        imul rdx, rax
0x1401fa05e  4889d3          mov rbx, rdx
0x1401fa061  48c1eb20        shr rbx, 0x20
0x1401fa065  4889d1          mov rcx, rdx
0x1401fa068  48c1e93c        shr rcx, 0x3c
0x1401fa06c  48d3eb          shr rbx, cl
0x1401fa06f  4831d3          xor rbx, rdx
0x1401fa072  480fafd8        imul rbx, rax
0x1401fa076  4c31f3          xor rbx, r14
0x1401fa079  4469db9aa55542  imul r11d, ebx, 0x4255a59a
0x1401fa080  4489d8          mov eax, r11d
0x1401fa083  35c6cafebd      xor eax, 0xbdfecac6
0x1401fa088  01e8            add eax, ebp
0x1401fa08a  49394718        cmp qword ptr [r15 + 0x18], rax
0x1401fa08e  0f8297010000    jb 0x1401fa22b
0x1401fa094  498b4710        mov rax, qword ptr [r15 + 0x10]
0x1401fa098  48b97c43046424694b13  movabs rcx, 0x134b69246404437c
0x1401fa0a2  480fafcb        imul rcx, rbx
0x1401fa0a6  48be597750b28c16576d  movabs rsi, 0x6d57168cb2507759
0x1401fa0b0  4831ce          xor rsi, rcx
0x1401fa0b3  4889c2          mov rdx, rax
0x1401fa0b6  89f1            mov ecx, esi
0x1401fa0b8  48d3e2          shl rdx, cl
0x1401fa0bb  89ef            mov edi, ebp
0x1401fa0bd  48b90ee3eb1fd1409816  movabs rcx, 0x169840d11febe30e
0x1401fa0c7  480fafcb        imul rcx, rbx
0x1401fa0cb  49bace4e5dadaaa33df3  movabs r10, 0xf33da3aaad5d4ece
0x1401fa0d5  4931ca          xor r10, rcx
0x1401fa0d8  4901fa          add r10, rdi
0x1401fa0db  4901d2          add r10, rdx
0x1401fa0de  48b985a5aeb960e6f36d  movabs rcx, 0x6df3e660b9aea585
0x1401fa0e8  480fafcb        imul rcx, rbx
0x1401fa0ec  48ba6dee18dc55717770  movabs rdx, 0x70777155dc18ee6d
```

---

## `0x1401b2db2` (10125B, 1850 insns)
- Direct calls: 25  Indirect: 63  Callers: 0

```asm
0x1401b2db2  4157            push r15
0x1401b2db4  4156            push r14
0x1401b2db6  4155            push r13
0x1401b2db8  4154            push r12
0x1401b2dba  56              push rsi
0x1401b2dbb  57              push rdi
0x1401b2dbc  55              push rbp
0x1401b2dbd  53              push rbx
0x1401b2dbe  4881ec78060000  sub rsp, 0x678
0x1401b2dc5  4c89ce          mov rsi, r9
0x1401b2dc8  4989cb          mov r11, rcx
0x1401b2dcb  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1401b2dd5  4c0fafc8        imul r9, rax
0x1401b2dd9  4d89ce          mov r14, r9
0x1401b2ddc  49c1ee20        shr r14, 0x20
0x1401b2de0  4c89c9          mov rcx, r9
0x1401b2de3  48c1e93c        shr rcx, 0x3c
0x1401b2de7  49d3ee          shr r14, cl
0x1401b2dea  4889942400010000  mov qword ptr [rsp + 0x100], rdx
0x1401b2df2  4d31ce          xor r14, r9
0x1401b2df5  4c0faff0        imul r14, rax
0x1401b2df9  4931f6          xor r14, rsi
0x1401b2dfc  4169c6861ab78e  imul eax, r14d, 0x8eb71a86
0x1401b2e03  338424e8060000  xor eax, dword ptr [rsp + 0x6e8]
0x1401b2e0a  3d844e6b7d      cmp eax, 0x7d6b4e84
0x1401b2e0f  7543            jne 0x1401b2e54
0x1401b2e11  4c8b9424e0060000  mov r10, qword ptr [rsp + 0x6e0]
0x1401b2e19  4d85d2          test r10, r10
0x1401b2e1c  745a            je 0x1401b2e78
0x1401b2e1e  41837a3000      cmp dword ptr [r10 + 0x30], 0
0x1401b2e23  7477            je 0x1401b2e9c
0x1401b2e25  4d8b8b60060000  mov r9, qword ptr [r11 + 0x660]
0x1401b2e2c  418b4104        mov eax, dword ptr [r9 + 4]
0x1401b2e30  4169ce0472a9a4  imul ecx, r14d, 0xa4a97204
0x1401b2e37  81f177fe3c9f    xor ecx, 0x9f3cfe77
0x1401b2e3d  39c8            cmp eax, ecx
0x1401b2e3f  0f8690000000    jbe 0x1401b2ed5
0x1401b2e45  48b908000000aa030000  movabs rcx, 0x3aa00000008
0x1401b2e4f  e9a7000000      jmp 0x1401b2efb
0x1401b2e54  4169c6433a3bca  imul eax, r14d, 0xca3b3a43
0x1401b2e5b  35596dca75      xor eax, 0x75ca6d59
0x1401b2e60  488b8c2400010000  mov rcx, qword ptr [rsp + 0x100]
0x1401b2e68  8901            mov dword ptr [rcx], eax
0x1401b2e6a  4169c6b63ba5d4  imul eax, r14d, 0xd4a53bb6
0x1401b2e71  35444ab37b      xor eax, 0x7bb34a44
0x1401b2e76  eb46            jmp 0x1401b2ebe
0x1401b2e78  4169c6433a3bca  imul eax, r14d, 0xca3b3a43
0x1401b2e7f  35596dca75      xor eax, 0x75ca6d59
0x1401b2e84  488b8c2400010000  mov rcx, qword ptr [rsp + 0x100]
0x1401b2e8c  8901            mov dword ptr [rcx], eax
```

---

## `0x140068ad2` (9537B, 1864 insns)
- Direct calls: 34  Indirect: 64  Callers: 0

```asm
0x140068ad2  4157            push r15
0x140068ad4  4156            push r14
0x140068ad6  4155            push r13
0x140068ad8  4154            push r12
0x140068ada  56              push rsi
0x140068adb  57              push rdi
0x140068adc  55              push rbp
0x140068add  53              push rbx
0x140068ade  4881ec18050000  sub rsp, 0x518
0x140068ae5  4c89cf          mov rdi, r9
0x140068ae8  4989cd          mov r13, rcx
0x140068aeb  4c8ba42480050000  mov r12, qword ptr [rsp + 0x580]
0x140068af3  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x140068afd  4d89e1          mov r9, r12
0x140068b00  4c0fafc8        imul r9, rax
0x140068b04  4c89cd          mov rbp, r9
0x140068b07  48c1ed20        shr rbp, 0x20
0x140068b0b  4c89c9          mov rcx, r9
0x140068b0e  48c1e93c        shr rcx, 0x3c
0x140068b12  48d3ed          shr rbp, cl
0x140068b15  4589c6          mov r14d, r8d
0x140068b18  4c31cd          xor rbp, r9
0x140068b1b  480fafe8        imul rbp, rax
0x140068b1f  4c31e5          xor rbp, r12
0x140068b22  48c1e72c        shl rdi, 0x2c
0x140068b26  4809d7          or rdi, rdx
0x140068b29  488d5f13        lea rbx, [rdi + 0x13]
0x140068b2d  48b8aa0a29a39f19df38  movabs rax, 0x38df199fa3290aaa
0x140068b37  480fafc5        imul rax, rbp
0x140068b3b  48be6e409f8565df4032  movabs rsi, 0x3240df65859f406e
0x140068b45  4831c6          xor rsi, rax
0x140068b48  4889d9          mov rcx, rbx
0x140068b4b  31d2            xor edx, edx
0x140068b4d  4989f0          mov r8, rsi
0x140068b50  e8ab362100      call 0x14027c200
0x140068b55  488b5733        mov rdx, qword ptr [rdi + 0x33]
0x140068b59  4885d2          test rdx, rdx
0x140068b5c  7467            je 0x140068bc5
0x140068b5e  69c50a941ae0    imul eax, ebp, 0xe01a940a
0x140068b64  356f77693d      xor eax, 0x3d69776f
0x140068b69  f7d8            neg eax
0x140068b6b  f00fc102        lock xadd dword ptr [rdx], eax
0x140068b6f  69cd0f6aa4f6    imul ecx, ebp, 0xf6a46a0f
0x140068b75  81f1dac80da7    xor ecx, 0xa70dc8da
0x140068b7b  01c1            add ecx, eax
0x140068b7d  783d            js 0x140068bbc
0x140068b7f  753c            jne 0x140068bbd
0x140068b81  48b83e6061323a21a04b  movabs rax, 0x4ba0213a3261603e
0x140068b8b  480fafc5        imul rax, rbp
0x140068b8f  48b91a4bc93490b56b4d  movabs rcx, 0x4d6bb59034c94b1a
```

---

## `0x14002acb8` (7800B, 1575 insns)
- Direct calls: 23  Indirect: 57  Callers: 0

```asm
0x14002acb8  4157            push r15
0x14002acba  4156            push r14
0x14002acbc  4155            push r13
0x14002acbe  4154            push r12
0x14002acc0  56              push rsi
0x14002acc1  57              push rdi
0x14002acc2  55              push rbp
0x14002acc3  53              push rbx
0x14002acc4  4881ec28020000  sub rsp, 0x228
0x14002accb  4d89cc          mov r12, r9
0x14002acce  4c89c3          mov rbx, r8
0x14002acd1  4889d7          mov rdi, rdx
0x14002acd4  4989c8          mov r8, rcx
0x14002acd7  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14002ace1  4c89ca          mov rdx, r9
0x14002ace4  480fafd0        imul rdx, rax
0x14002ace8  4889d5          mov rbp, rdx
0x14002aceb  48c1ed20        shr rbp, 0x20
0x14002acef  4889d1          mov rcx, rdx
0x14002acf2  48c1e93c        shr rcx, 0x3c
0x14002acf6  48d3ed          shr rbp, cl
0x14002acf9  4831d5          xor rbp, rdx
0x14002acfc  480fafe8        imul rbp, rax
0x14002ad00  4c31cd          xor rbp, r9
0x14002ad03  8b03            mov eax, dword ptr [rbx]
0x14002ad05  83f801          cmp eax, 1
0x14002ad08  0f8437090000    je 0x14002b645
0x14002ad0e  85c0            test eax, eax
0x14002ad10  0f858c1d0000    jne 0x14002caa2
0x14002ad16  4c898424e8010000  mov qword ptr [rsp + 0x1e8], r8
0x14002ad1e  49be481af17a8751aa40  movabs r14, 0x40aa51877af11a48
0x14002ad28  488d7708        lea rsi, [rdi + 8]
0x14002ad2c  488b4720        mov rax, qword ptr [rdi + 0x20]
0x14002ad30  488983f0010000  mov qword ptr [rbx + 0x1f0], rax
0x14002ad37  8b4718          mov eax, dword ptr [rdi + 0x18]
0x14002ad3a  034728          add eax, dword ptr [rdi + 0x28]
0x14002ad3d  8983f8010000    mov dword ptr [rbx + 0x1f8], eax
0x14002ad43  488d4f30        lea rcx, [rdi + 0x30]
0x14002ad47  48b85c627c8c1fa37e50  movabs rax, 0x507ea31f8c7c625c
0x14002ad51  480fafc5        imul rax, rbp
0x14002ad55  49bf43aa78b36360e887  movabs r15, 0x87e86063b378aa43
0x14002ad5f  4d31e7          xor r15, r12
0x14002ad62  4931c7          xor r15, rax
0x14002ad65  4c0faff5        imul r14, rbp
0x14002ad69  488b0508912e00  mov rax, qword ptr [rip + 0x2e9108]
0x14002ad70  4c29f0          sub rax, r14
0x14002ad73  48898c24e0010000  mov qword ptr [rsp + 0x1e0], rcx
0x14002ad7b  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x14002ad80  4531ed          xor r13d, r13d
0x14002ad83  4889f1          mov rcx, rsi
```

---

## `0x140046024` (5717B, 1803 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x140046024  4157            push r15
0x140046026  4156            push r14
0x140046028  4155            push r13
0x14004602a  4154            push r12
0x14004602c  56              push rsi
0x14004602d  57              push rdi
0x14004602e  55              push rbp
0x14004602f  53              push rbx
0x140046030  4881ece8000000  sub rsp, 0xe8
0x140046037  4989d3          mov r11, rdx
0x14004603a  4989cf          mov r15, rcx
0x14004603d  49b999b2494be97b91e9  movabs r9, 0xe9917be94b49b299
0x140046047  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x140046051  4c89c2          mov rdx, r8
0x140046054  480fafd0        imul rdx, rax
0x140046058  4989d6          mov r14, rdx
0x14004605b  49c1ee20        shr r14, 0x20
0x14004605f  4889d1          mov rcx, rdx
0x140046062  48c1e93c        shr rcx, 0x3c
0x140046066  49d3ee          shr r14, cl
0x140046069  4931d6          xor r14, rdx
0x14004606c  4c0faff0        imul r14, rax
0x140046070  4d31c6          xor r14, r8
0x140046073  4d0fafce        imul r9, r14
0x140046077  488b059a332d00  mov rax, qword ptr [rip + 0x2d339a]
0x14004607e  49f7d9          neg r9
0x140046081  428b0408        mov eax, dword ptr [rax + r9]
0x140046085  85c0            test eax, eax
0x140046087  754d            jne 0x1400460d6
0x140046089  4169c60a8dbe12  imul eax, r14d, 0x12be8d0a
0x140046090  35f7fcfc4d      xor eax, 0x4dfcfcf7
0x140046095  31c9            xor ecx, ecx
0x140046097  4c87d3          xchg rbx, r10
0x14004609a  0fa2            cpuid 
0x14004609c  4c87d3          xchg rbx, r10
0x14004609f  4169cea9ae7d35  imul ecx, r14d, 0x357daea9
0x1400460a6  81f1d869f3b4    xor ecx, 0xb4f369d8
0x1400460ac  4169d6a9894411  imul edx, r14d, 0x114489a9
0x1400460b3  81f2270e8a10    xor edx, 0x108a0e27
0x1400460b9  4169c63a0c8dca  imul eax, r14d, 0xca8d0c3a
0x1400460c0  3571c96d89      xor eax, 0x896dc971
0x1400460c5  4185ca          test r10d, ecx
0x1400460c8  0f44c2          cmove eax, edx
0x1400460cb  488b0d46332d00  mov rcx, qword ptr [rip + 0x2d3346]
0x1400460d2  42890409        mov dword ptr [rcx + r9], eax
0x1400460d6  85c0            test eax, eax
0x1400460d8  7e52            jle 0x14004612c
0x1400460da  48b8c098290a12478aaf  movabs rax, 0xaf8a47120a2998c0
0x1400460e4  490fafc6        imul rax, r14
0x1400460e8  48b92b022822c5171ca8  movabs rcx, 0xa81c17c52228022b
```

---

## `0x1400c26c2` (5713B, 1787 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x1400c26c2  4157            push r15
0x1400c26c4  4156            push r14
0x1400c26c6  4155            push r13
0x1400c26c8  4154            push r12
0x1400c26ca  56              push rsi
0x1400c26cb  57              push rdi
0x1400c26cc  55              push rbp
0x1400c26cd  53              push rbx
0x1400c26ce  4881ece8000000  sub rsp, 0xe8
0x1400c26d5  4889d7          mov rdi, rdx
0x1400c26d8  4989ca          mov r10, rcx
0x1400c26db  49bb6d3b655bbbed21bb  movabs r11, 0xbb21edbb5b653b6d
0x1400c26e5  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1400c26ef  4889ca          mov rdx, rcx
0x1400c26f2  480fafd0        imul rdx, rax
0x1400c26f6  4989d6          mov r14, rdx
0x1400c26f9  49c1ee20        shr r14, 0x20
0x1400c26fd  4889d1          mov rcx, rdx
0x1400c2700  48c1e93c        shr rcx, 0x3c
0x1400c2704  49d3ee          shr r14, cl
0x1400c2707  4931d6          xor r14, rdx
0x1400c270a  4c0faff0        imul r14, rax
0x1400c270e  4d31d6          xor r14, r10
0x1400c2711  4d0fafde        imul r11, r14
0x1400c2715  488b05bc772500  mov rax, qword ptr [rip + 0x2577bc]
0x1400c271c  49f7db          neg r11
0x1400c271f  428b0418        mov eax, dword ptr [rax + r11]
0x1400c2723  85c0            test eax, eax
0x1400c2725  754d            jne 0x1400c2774
0x1400c2727  4169c6deb62d76  imul eax, r14d, 0x762db6de
0x1400c272e  3527a5140b      xor eax, 0xb14a527
0x1400c2733  31c9            xor ecx, ecx
0x1400c2735  4c87cb          xchg rbx, r9
0x1400c2738  0fa2            cpuid 
0x1400c273a  4c87cb          xchg rbx, r9
0x1400c273d  4169ce557a9a99  imul ecx, r14d, 0x999a7a55
0x1400c2744  81f130ebb266    xor ecx, 0x66b2eb30
0x1400c274a  4169d699472c0d  imul edx, r14d, 0xd2c4799
0x1400c2751  81f20f8f328f    xor edx, 0x8f328f0f
0x1400c2757  4169c687c13303  imul eax, r14d, 0x333c187
0x1400c275e  35114daee0      xor eax, 0xe0ae4d11
0x1400c2763  4185c9          test r9d, ecx
0x1400c2766  0f44c2          cmove eax, edx
0x1400c2769  488b0d68772500  mov rcx, qword ptr [rip + 0x257768]
0x1400c2770  42890419        mov dword ptr [rcx + r11], eax
0x1400c2774  85c0            test eax, eax
0x1400c2776  7e55            jle 0x1400c27cd
0x1400c2778  48b86f49592e9c3900ef  movabs rax, 0xef00399c2e59496f
0x1400c2782  490fafc6        imul rax, r14
0x1400c2786  48b94ade754496192841  movabs rcx, 0x412819964475de4a
```

---

## `0x1401c8d7c` (5675B, 1794 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x1401c8d7c  4157            push r15
0x1401c8d7e  4156            push r14
0x1401c8d80  4155            push r13
0x1401c8d82  4154            push r12
0x1401c8d84  56              push rsi
0x1401c8d85  57              push rdi
0x1401c8d86  55              push rbp
0x1401c8d87  53              push rbx
0x1401c8d88  4881ece8000000  sub rsp, 0xe8
0x1401c8d8f  4989d4          mov r12, rdx
0x1401c8d92  4989ca          mov r10, rcx
0x1401c8d95  49bba5c10ec2c59a9506  movabs r11, 0x6959ac5c20ec1a5
0x1401c8d9f  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1401c8da9  4889ca          mov rdx, rcx
0x1401c8dac  480fafd0        imul rdx, rax
0x1401c8db0  4989d6          mov r14, rdx
0x1401c8db3  49c1ee20        shr r14, 0x20
0x1401c8db7  4889d1          mov rcx, rdx
0x1401c8dba  48c1e93c        shr rcx, 0x3c
0x1401c8dbe  49d3ee          shr r14, cl
0x1401c8dc1  4931d6          xor r14, rdx
0x1401c8dc4  4c0faff0        imul r14, rax
0x1401c8dc8  4d31d6          xor r14, r10
0x1401c8dcb  4d0fafde        imul r11, r14
0x1401c8dcf  488b05422b1500  mov rax, qword ptr [rip + 0x152b42]
0x1401c8dd6  49f7db          neg r11
0x1401c8dd9  428b0418        mov eax, dword ptr [rax + r11]
0x1401c8ddd  85c0            test eax, eax
0x1401c8ddf  754d            jne 0x1401c8e2e
0x1401c8de1  4169c66c07463a  imul eax, r14d, 0x3a46076c
0x1401c8de8  35db6c6c0b      xor eax, 0xb6c6cdb
0x1401c8ded  31c9            xor ecx, ecx
0x1401c8def  4c87cb          xchg rbx, r9
0x1401c8df2  0fa2            cpuid 
0x1401c8df4  4c87cb          xchg rbx, r9
0x1401c8df7  4169ce43c2100c  imul ecx, r14d, 0xc10c243
0x1401c8dfe  81f1bf3107c4    xor ecx, 0xc40731bf
0x1401c8e04  4169d61cd038bd  imul edx, r14d, 0xbd38d01c
0x1401c8e0b  81f2b398e1e2    xor edx, 0xe2e198b3
0x1401c8e11  4169c68c00ba66  imul eax, r14d, 0x66ba008c
0x1401c8e18  357db40046      xor eax, 0x4600b47d
0x1401c8e1d  4185c9          test r9d, ecx
0x1401c8e20  0f44c2          cmove eax, edx
0x1401c8e23  488b0dee2a1500  mov rcx, qword ptr [rip + 0x152aee]
0x1401c8e2a  42890419        mov dword ptr [rcx + r11], eax
0x1401c8e2e  85c0            test eax, eax
0x1401c8e30  7e55            jle 0x1401c8e87
0x1401c8e32  48b8a1ccd0912856909e  movabs rax, 0x9e90562891d0cca1
0x1401c8e3c  490fafc6        imul rax, r14
0x1401c8e40  48b929f76f0aacbf438d  movabs rcx, 0x8d43bfac0a6ff729
```

---

## `0x1400903c6` (5648B, 1765 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x1400903c6  4157            push r15
0x1400903c8  4156            push r14
0x1400903ca  4155            push r13
0x1400903cc  4154            push r12
0x1400903ce  56              push rsi
0x1400903cf  57              push rdi
0x1400903d0  55              push rbp
0x1400903d1  53              push rbx
0x1400903d2  4881ece8000000  sub rsp, 0xe8
0x1400903d9  4989d2          mov r10, rdx
0x1400903dc  4989cf          mov r15, rcx
0x1400903df  49bb56dafdfd909dc9eb  movabs r11, 0xebc99d90fdfdda56
0x1400903e9  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1400903f3  480fafd0        imul rdx, rax
0x1400903f7  4989d6          mov r14, rdx
0x1400903fa  49c1ee20        shr r14, 0x20
0x1400903fe  4889d1          mov rcx, rdx
0x140090401  48c1e93c        shr rcx, 0x3c
0x140090405  49d3ee          shr r14, cl
0x140090408  4931d6          xor r14, rdx
0x14009040b  4c0faff0        imul r14, rax
0x14009040f  4d31d6          xor r14, r10
0x140090412  4d0fafde        imul r11, r14
0x140090416  488b05bb942800  mov rax, qword ptr [rip + 0x2894bb]
0x14009041d  49f7db          neg r11
0x140090420  428b0418        mov eax, dword ptr [rax + r11]
0x140090424  85c0            test eax, eax
0x140090426  754d            jne 0x140090475
0x140090428  4169c6f18e56e8  imul eax, r14d, 0xe8568ef1
0x14009042f  35cb15e21d      xor eax, 0x1de215cb
0x140090434  31c9            xor ecx, ecx
0x140090436  4c87cb          xchg rbx, r9
0x140090439  0fa2            cpuid 
0x14009043b  4c87cb          xchg rbx, r9
0x14009043e  4169ce74f9fe6f  imul ecx, r14d, 0x6ffef974
0x140090445  81f170f3803e    xor ecx, 0x3e80f370
0x14009044b  4169d62f6500ce  imul edx, r14d, 0xce00652f
0x140090452  81f24b54fbc2    xor edx, 0xc2fb544b
0x140090458  4169c62fc4612e  imul eax, r14d, 0x2e61c42f
0x14009045f  35b59f7a51      xor eax, 0x517a9fb5
0x140090464  4185c9          test r9d, ecx
0x140090467  0f44c2          cmove eax, edx
0x14009046a  488b0d67942800  mov rcx, qword ptr [rip + 0x289467]
0x140090471  42890419        mov dword ptr [rcx + r11], eax
0x140090475  85c0            test eax, eax
0x140090477  7e55            jle 0x1400904ce
0x140090479  48b85bd7bd0773fa4e9b  movabs rax, 0x9b4efa7307bdd75b
0x140090483  490fafc6        imul rax, r14
0x140090487  48b991c9ef0ddcd604dd  movabs rcx, 0xdd04d6dc0defc991
0x140090491  4931ca          xor r10, rcx
```

---

## `0x14026b9c0` (5337B, 1395 insns)
- Direct calls: 4  Indirect: 0  Callers: 1

```asm
0x14026b9c0  488bc4          mov rax, rsp
0x14026b9c3  48895820        mov qword ptr [rax + 0x20], rbx
0x14026b9c7  4c894018        mov qword ptr [rax + 0x18], r8
0x14026b9cb  48894808        mov qword ptr [rax + 8], rcx
0x14026b9cf  55              push rbp
0x14026b9d0  56              push rsi
0x14026b9d1  57              push rdi
0x14026b9d2  4154            push r12
0x14026b9d4  4155            push r13
0x14026b9d6  4156            push r14
0x14026b9d8  4157            push r15
0x14026b9da  488da8e8feffff  lea rbp, [rax - 0x118]
0x14026b9e1  4881ece0010000  sub rsp, 0x1e0
0x14026b9e8  4c8b8548010000  mov r8, qword ptr [rbp + 0x148]
0x14026b9ef  488bd9          mov rbx, rcx
0x14026b9f2  488bbd50010000  mov rdi, qword ptr [rbp + 0x150]
0x14026b9f9  4803ca          add rcx, rdx
0x14026b9fc  48894c2460      mov qword ptr [rsp + 0x60], rcx
0x14026ba01  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x14026ba05  498b4850        mov rcx, qword ptr [r8 + 0x50]
0x14026ba09  498b4040        mov rax, qword ptr [r8 + 0x40]
0x14026ba0d  4d8b8888000000  mov r9, qword ptr [r8 + 0x88]
0x14026ba14  498b7010        mov rsi, qword ptr [r8 + 0x10]
0x14026ba18  4d8b7878        mov r15, qword ptr [r8 + 0x78]
0x14026ba1c  4d8b6038        mov r12, qword ptr [r8 + 0x38]
0x14026ba20  4d8b7020        mov r14, qword ptr [r8 + 0x20]
0x14026ba24  4d8b6848        mov r13, qword ptr [r8 + 0x48]
0x14026ba28  8b3f            mov edi, dword ptr [rdi]
0x14026ba2a  660f6f353e470600  movdqa xmm6, xmmword ptr [rip + 0x6473e]
0x14026ba32  48894c2430      mov qword ptr [rsp + 0x30], rcx
0x14026ba37  48894d88        mov qword ptr [rbp - 0x78], rcx
0x14026ba3b  498b4818        mov rcx, qword ptr [r8 + 0x18]
0x14026ba3f  48894c2448      mov qword ptr [rsp + 0x48], rcx
0x14026ba44  498b8880000000  mov rcx, qword ptr [r8 + 0x80]
0x14026ba4b  4c8bc0          mov r8, rax
0x14026ba4e  48894c2470      mov qword ptr [rsp + 0x70], rcx
0x14026ba53  4d2bc4          sub r8, r12
0x14026ba56  b971000000      mov ecx, 0x71
0x14026ba5b  4889442458      mov qword ptr [rsp + 0x58], rax
0x14026ba60  4c3bc1          cmp r8, rcx
0x14026ba63  48894580        mov qword ptr [rbp - 0x80], rax
0x14026ba67  4c894c2478      mov qword ptr [rsp + 0x78], r9
0x14026ba6c  4c0f4fc1        cmovg r8, rcx
0x14026ba70  4889742420      mov qword ptr [rsp + 0x20], rsi
0x14026ba75  492bc0          sub rax, r8
0x14026ba78  4c897c2428      mov qword ptr [rsp + 0x28], r15
0x14026ba7d  488d4d51        lea rcx, [rbp + 0x51]
0x14026ba81  4889442440      mov qword ptr [rsp + 0x40], rax
0x14026ba86  488bd0          mov rdx, rax
0x14026ba89  492bc8          sub rcx, r8
```

---

## `0x14001b184` (5240B, 1674 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x14001b184  4157            push r15
0x14001b186  4156            push r14
0x14001b188  4155            push r13
0x14001b18a  4154            push r12
0x14001b18c  56              push rsi
0x14001b18d  57              push rdi
0x14001b18e  55              push rbp
0x14001b18f  53              push rbx
0x14001b190  4881ecd8000000  sub rsp, 0xd8
0x14001b197  4889d6          mov rsi, rdx
0x14001b19a  4989ca          mov r10, rcx
0x14001b19d  49bb8c8442141cbdd776  movabs r11, 0x76d7bd1c1442848c
0x14001b1a7  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14001b1b1  4889ca          mov rdx, rcx
0x14001b1b4  480fafd0        imul rdx, rax
0x14001b1b8  4889d3          mov rbx, rdx
0x14001b1bb  48c1eb20        shr rbx, 0x20
0x14001b1bf  4889d1          mov rcx, rdx
0x14001b1c2  48c1e93c        shr rcx, 0x3c
0x14001b1c6  48d3eb          shr rbx, cl
0x14001b1c9  4831d3          xor rbx, rdx
0x14001b1cc  480fafd8        imul rbx, rax
0x14001b1d0  4c31d3          xor rbx, r10
0x14001b1d3  4c0fafdb        imul r11, rbx
0x14001b1d7  488b05d2da2f00  mov rax, qword ptr [rip + 0x2fdad2]
0x14001b1de  49f7db          neg r11
0x14001b1e1  428b0418        mov eax, dword ptr [rax + r11]
0x14001b1e5  85c0            test eax, eax
0x14001b1e7  7549            jne 0x14001b232
0x14001b1e9  69c33504427f    imul eax, ebx, 0x7f420435
0x14001b1ef  35a78b36ca      xor eax, 0xca368ba7
0x14001b1f4  31c9            xor ecx, ecx
0x14001b1f6  4c87cb          xchg rbx, r9
0x14001b1f9  0fa2            cpuid 
0x14001b1fb  4c87cb          xchg rbx, r9
0x14001b1fe  69cb6ae3bc16    imul ecx, ebx, 0x16bce36a
0x14001b204  81f14077935b    xor ecx, 0x5b937740
0x14001b20a  69d348aeb456    imul edx, ebx, 0x56b4ae48
0x14001b210  81f2ff6e939b    xor edx, 0x9b936eff
0x14001b216  69c3587a6b52    imul eax, ebx, 0x526b7a58
0x14001b21c  3501231bb1      xor eax, 0xb11b2301
0x14001b221  4185c9          test r9d, ecx
0x14001b224  0f44c2          cmove eax, edx
0x14001b227  488b0d82da2f00  mov rcx, qword ptr [rip + 0x2fda82]
0x14001b22e  42890419        mov dword ptr [rcx + r11], eax
0x14001b232  85c0            test eax, eax
0x14001b234  7e55            jle 0x14001b28b
0x14001b236  48b8f1ed5b1219e0eddb  movabs rax, 0xdbede019125bedf1
0x14001b240  480fafc3        imul rax, rbx
0x14001b244  48b9cd24df31c8765086  movabs rcx, 0x865076c831df24cd
```

---

## `0x1400e7799` (5081B, 1144 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x1400e7799  4157            push r15
0x1400e779b  4156            push r14
0x1400e779d  4155            push r13
0x1400e779f  4154            push r12
0x1400e77a1  56              push rsi
0x1400e77a2  57              push rdi
0x1400e77a3  55              push rbp
0x1400e77a4  53              push rbx
0x1400e77a5  4881eca8020000  sub rsp, 0x2a8
0x1400e77ac  4d89ce          mov r14, r9
0x1400e77af  4889942430020000  mov qword ptr [rsp + 0x230], rdx
0x1400e77b7  89ce            mov esi, ecx
0x1400e77b9  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1400e77c3  490fafc1        imul rax, r9
0x1400e77c7  4989c1          mov r9, rax
0x1400e77ca  49c1e920        shr r9, 0x20
0x1400e77ce  4889c1          mov rcx, rax
0x1400e77d1  48c1e93c        shr rcx, 0x3c
0x1400e77d5  49d3e9          shr r9, cl
0x1400e77d8  4431c8          xor eax, r9d
0x1400e77db  69c0cd8c55ed    imul eax, eax, 0xed558ccd
0x1400e77e1  4131c6          xor r14d, eax
0x1400e77e4  4169c6c7527925  imul eax, r14d, 0x257952c7
0x1400e77eb  35f10727a9      xor eax, 0xa92707f1
0x1400e77f0  4889842488020000  mov qword ptr [rsp + 0x288], rax
0x1400e77f8  428d04b500000000  lea eax, [r14*4]
0x1400e7800  48898424a0010000  mov qword ptr [rsp + 0x1a0], rax
0x1400e7808  8d0440          lea eax, [rax + rax*2]
0x1400e780b  89842428020000  mov dword ptr [rsp + 0x228], eax
0x1400e7812  83f013          xor eax, 0x13
0x1400e7815  89842424020000  mov dword ptr [rsp + 0x224], eax
0x1400e781c  4169c64c8b8f44  imul eax, r14d, 0x448f8b4c
0x1400e7823  35a211beff      xor eax, 0xffbe11a2
0x1400e7828  4889842480020000  mov qword ptr [rsp + 0x280], rax
0x1400e7830  428d04f500000000  lea eax, [r14*8]
0x1400e7838  4889842498010000  mov qword ptr [rsp + 0x198], rax
0x1400e7840  4169c65e6b84a4  imul eax, r14d, 0xa4846b5e
0x1400e7847  359938a789      xor eax, 0x89a73899
0x1400e784c  4889842478020000  mov qword ptr [rsp + 0x278], rax
0x1400e7854  4169c660b6f5c8  imul eax, r14d, 0xc8f5b660
0x1400e785b  354ed5248e      xor eax, 0x8e24d54e
0x1400e7860  4889842470020000  mov qword ptr [rsp + 0x270], rax
0x1400e7868  4569ee77c65d51  imul r13d, r14d, 0x515dc677
0x1400e786f  4169c6091aa096  imul eax, r14d, 0x96a01a09
0x1400e7876  4889842490010000  mov qword ptr [rsp + 0x190], rax
0x1400e787e  438d0476        lea eax, [r14 + r14*2]
0x1400e7882  418d0486        lea eax, [r14 + rax*4]
0x1400e7886  89442438        mov dword ptr [rsp + 0x38], eax
0x1400e788a  4169c67ad1e18b  imul eax, r14d, 0x8be1d17a
0x1400e7891  4889842488010000  mov qword ptr [rsp + 0x188], rax
```

---

## `0x14026cea0` (4995B, 1320 insns)
- Direct calls: 5  Indirect: 0  Callers: 1

```asm
0x14026cea0  488bc4          mov rax, rsp
0x14026cea3  48895820        mov qword ptr [rax + 0x20], rbx
0x14026cea7  4c894018        mov qword ptr [rax + 0x18], r8
0x14026ceab  48894808        mov qword ptr [rax + 8], rcx
0x14026ceaf  55              push rbp
0x14026ceb0  56              push rsi
0x14026ceb1  57              push rdi
0x14026ceb2  4154            push r12
0x14026ceb4  4155            push r13
0x14026ceb6  4156            push r14
0x14026ceb8  4157            push r15
0x14026ceba  488da8e8feffff  lea rbp, [rax - 0x118]
0x14026cec1  4881ece0010000  sub rsp, 0x1e0
0x14026cec8  4c8b8548010000  mov r8, qword ptr [rbp + 0x148]
0x14026cecf  488bd9          mov rbx, rcx
0x14026ced2  488bbd50010000  mov rdi, qword ptr [rbp + 0x150]
0x14026ced9  4803ca          add rcx, rdx
0x14026cedc  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x14026cee1  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x14026cee5  498b4850        mov rcx, qword ptr [r8 + 0x50]
0x14026cee9  498b4040        mov rax, qword ptr [r8 + 0x40]
0x14026ceed  4d8b8888000000  mov r9, qword ptr [r8 + 0x88]
0x14026cef4  498b7010        mov rsi, qword ptr [r8 + 0x10]
0x14026cef8  4d8b7878        mov r15, qword ptr [r8 + 0x78]
0x14026cefc  4d8b6038        mov r12, qword ptr [r8 + 0x38]
0x14026cf00  4d8b7020        mov r14, qword ptr [r8 + 0x20]
0x14026cf04  4d8b6848        mov r13, qword ptr [r8 + 0x48]
0x14026cf08  8b3f            mov edi, dword ptr [rdi]
0x14026cf0a  660f6f355e320600  movdqa xmm6, xmmword ptr [rip + 0x6325e]
0x14026cf12  48894c2428      mov qword ptr [rsp + 0x28], rcx
0x14026cf17  48894d88        mov qword ptr [rbp - 0x78], rcx
0x14026cf1b  498b4818        mov rcx, qword ptr [r8 + 0x18]
0x14026cf1f  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x14026cf24  498b8880000000  mov rcx, qword ptr [r8 + 0x80]
0x14026cf2b  4c8bc0          mov r8, rax
0x14026cf2e  48894c2470      mov qword ptr [rsp + 0x70], rcx
0x14026cf33  4d2bc4          sub r8, r12
0x14026cf36  b971000000      mov ecx, 0x71
0x14026cf3b  4889442438      mov qword ptr [rsp + 0x38], rax
0x14026cf40  4c3bc1          cmp r8, rcx
0x14026cf43  48894580        mov qword ptr [rbp - 0x80], rax
0x14026cf47  4c894c2478      mov qword ptr [rsp + 0x78], r9
0x14026cf4c  4c0f4fc1        cmovg r8, rcx
0x14026cf50  4889742430      mov qword ptr [rsp + 0x30], rsi
0x14026cf55  492bc0          sub rax, r8
0x14026cf58  4c897c2460      mov qword ptr [rsp + 0x60], r15
0x14026cf5d  488d4d51        lea rcx, [rbp + 0x51]
0x14026cf61  4889442448      mov qword ptr [rsp + 0x48], rax
0x14026cf66  488bd0          mov rdx, rax
0x14026cf69  492bc8          sub rcx, r8
```

---

## `0x14026e240` (4751B, 1264 insns)
- Direct calls: 4  Indirect: 0  Callers: 1

```asm
0x14026e240  488bc4          mov rax, rsp
0x14026e243  4c894820        mov qword ptr [rax + 0x20], r9
0x14026e247  4c894018        mov qword ptr [rax + 0x18], r8
0x14026e24b  55              push rbp
0x14026e24c  53              push rbx
0x14026e24d  56              push rsi
0x14026e24e  57              push rdi
0x14026e24f  4154            push r12
0x14026e251  4155            push r13
0x14026e253  4156            push r14
0x14026e255  4157            push r15
0x14026e257  488da818ffffff  lea rbp, [rax - 0xe8]
0x14026e25e  4881eca8010000  sub rsp, 0x1a8
0x14026e265  488bb520010000  mov rsi, qword ptr [rbp + 0x120]
0x14026e26c  488d5908        lea rbx, [rcx + 8]
0x14026e270  4803ca          add rcx, rdx
0x14026e273  0f2970a8        movaps xmmword ptr [rax - 0x58], xmm6
0x14026e277  660f6f35f11e0600  movdqa xmm6, xmmword ptr [rip + 0x61ef1]
0x14026e27f  4d8be9          mov r13, r9
0x14026e282  4c8b8d18010000  mov r9, qword ptr [rbp + 0x118]
0x14026e289  8b36            mov esi, dword ptr [rsi]
0x14026e28b  48894c2448      mov qword ptr [rsp + 0x48], rcx
0x14026e290  498b4140        mov rax, qword ptr [r9 + 0x40]
0x14026e294  498b4950        mov rcx, qword ptr [r9 + 0x50]
0x14026e298  4d8b8188000000  mov r8, qword ptr [r9 + 0x88]
0x14026e29f  498b7938        mov rdi, qword ptr [r9 + 0x38]
0x14026e2a3  4d8b6120        mov r12, qword ptr [r9 + 0x20]
0x14026e2a7  4d8b7148        mov r14, qword ptr [r9 + 0x48]
0x14026e2ab  4d8b7910        mov r15, qword ptr [r9 + 0x10]
0x14026e2af  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x14026e2b4  48894c2458      mov qword ptr [rsp + 0x58], rcx
0x14026e2b9  498b4918        mov rcx, qword ptr [r9 + 0x18]
0x14026e2bd  4c89442440      mov qword ptr [rsp + 0x40], r8
0x14026e2c2  4c8bc0          mov r8, rax
0x14026e2c5  48894c2438      mov qword ptr [rsp + 0x38], rcx
0x14026e2ca  4c2bc7          sub r8, rdi
0x14026e2cd  b971000000      mov ecx, 0x71
0x14026e2d2  488985f8000000  mov qword ptr [rbp + 0xf8], rax
0x14026e2d9  4c3bc1          cmp r8, rcx
0x14026e2dc  4889442450      mov qword ptr [rsp + 0x50], rax
0x14026e2e1  4c0f4fc1        cmovg r8, rcx
0x14026e2e5  488d4d11        lea rcx, [rbp + 0x11]
0x14026e2e9  492bc0          sub rax, r8
0x14026e2ec  492bc8          sub rcx, r8
0x14026e2ef  488bd0          mov rdx, rax
0x14026e2f2  4889442430      mov qword ptr [rsp + 0x30], rax
0x14026e2f7  e844dc0000      call 0x14027bf40
0x14026e2fc  0f57c0          xorps xmm0, xmm0
0x14026e2ff  33c0            xor eax, eax
0x14026e301  888581000000    mov byte ptr [rbp + 0x81], al
```

---

## `0x140275900` (4567B, 1101 insns)
- Direct calls: 16  Indirect: 0  Callers: 3
- Strings: `A: identity` 

```asm
0x140275900  363636363636363636364c894c2420  mov qword ptr ss:[rsp + 0x20], r9
0x14027590f  4c89442418      mov qword ptr [rsp + 0x18], r8
0x140275914  48894c2408      mov qword ptr [rsp + 8], rcx
0x140275919  55              push rbp
0x14027591a  53              push rbx
0x14027591b  56              push rsi
0x14027591c  57              push rdi
0x14027591d  4154            push r12
0x14027591f  4155            push r13
0x140275921  4156            push r14
0x140275923  4157            push r15
0x140275925  488dac24a8fbffff  lea rbp, [rsp - 0x458]
0x14027592d  4881ec58050000  sub rsp, 0x558
0x140275934  488bc2          mov rax, rdx
0x140275937  4d8bf8          mov r15, r8
0x14027593a  482bc1          sub rax, rcx
0x14027593d  488bf2          mov rsi, rdx
0x140275940  4883f803        cmp rax, 3
0x140275944  0f8c72110000    jl 0x140276abc
0x14027594a  0fb619          movzx ebx, byte ptr [rcx]
0x14027594d  488d7901        lea rdi, [rcx + 1]
0x140275951  81fb80000000    cmp ebx, 0x80
0x140275957  0f825f110000    jb 0x140276abc
0x14027595d  4c8b85d0040000  mov r8, qword ptr [rbp + 0x4d0]
0x140275964  83e33f          and ebx, 0x3f
0x140275967  4c8bb5e8040000  mov r14, qword ptr [rbp + 0x4e8]
0x14027596e  418bc0          mov eax, r8d
0x140275971  4c8b9df0040000  mov r11, qword ptr [rbp + 0x4f0]
0x140275978  0f45c3          cmovne eax, ebx
0x14027597b  89442478        mov dword ptr [rsp + 0x78], eax
0x14027597f  895c2448        mov dword ptr [rsp + 0x48], ebx
0x140275983  4d3bfe          cmp r15, r14
0x140275986  7525            jne 0x1402759ad
0x140275988  498bc3          mov rax, r11
0x14027598b  492bc6          sub rax, r14
0x14027598e  482d00e80000    sub rax, 0xe800
0x140275994  4899            cqo 
0x140275996  482bc2          sub rax, rdx
0x140275999  48d1f8          sar rax, 1
0x14027599c  4c03f0          add r14, rax
0x14027599f  8b442478        mov eax, dword ptr [rsp + 0x78]
0x1402759a3  4d8bce          mov r9, r14
0x1402759a6  4c89b5b8040000  mov qword ptr [rbp + 0x4b8], r14
0x1402759ad  85db            test ebx, ebx
0x1402759af  7511            jne 0x1402759c2
0x1402759b1  3e3e4d8be7      mov r12, r15
0x1402759b6  4c894da0        mov qword ptr [rbp - 0x60], r9
0x1402759ba  889da8040000    mov byte ptr [rbp + 0x4a8], bl
0x1402759c0  eb0e            jmp 0x1402759d0
0x1402759c2  4d8be6          mov r12, r14
```

---

## `0x14012c032` (4456B, 863 insns)
- Direct calls: 12  Indirect: 27  Callers: 0

```asm
0x14012c032  4157            push r15
0x14012c034  4156            push r14
0x14012c036  4155            push r13
0x14012c038  4154            push r12
0x14012c03a  56              push rsi
0x14012c03b  57              push rdi
0x14012c03c  55              push rbp
0x14012c03d  53              push rbx
0x14012c03e  4881ecf8020000  sub rsp, 0x2f8
0x14012c045  4d89cf          mov r15, r9
0x14012c048  4989d4          mov r12, rdx
0x14012c04b  89c8            mov eax, ecx
0x14012c04d  48bacd8c55edd7af51ff  movabs rdx, 0xff51afd7ed558ccd
0x14012c057  4d89e1          mov r9, r12
0x14012c05a  4c0fafca        imul r9, rdx
0x14012c05e  4d89cd          mov r13, r9
0x14012c061  49c1ed20        shr r13, 0x20
0x14012c065  4c89c9          mov rcx, r9
0x14012c068  48c1e93c        shr rcx, 0x3c
0x14012c06c  49d3ed          shr r13, cl
0x14012c06f  49baae0fc44eb8e3de01  movabs r10, 0x1dee3b84ec40fae
0x14012c079  4d31cd          xor r13, r9
0x14012c07c  4c0fafea        imul r13, rdx
0x14012c080  4d31e5          xor r13, r12
0x14012c083  488d8c24f0020000  lea rcx, [rsp + 0x2f0]
0x14012c08b  4c8941d0        mov qword ptr [rcx - 0x30], r8
0x14012c08f  8901            mov dword ptr [rcx], eax
0x14012c091  4c8db424c8020000  lea r14, [rsp + 0x2c8]
0x14012c099  48b85df147e3509fcb2e  movabs rax, 0x2ecb9f50e347f15d
0x14012c0a3  490fafc5        imul rax, r13
0x14012c0a7  48bf0973bf7a28a306d6  movabs rdi, 0xd606a3287abf7309
0x14012c0b1  4c31e7          xor rdi, r12
0x14012c0b4  4831c7          xor rdi, rax
0x14012c0b7  4d0fafd5        imul r10, r13
0x14012c0bb  488b05269d1e00  mov rax, qword ptr [rip + 0x1e9d26]
0x14012c0c2  4c89942490000000  mov qword ptr [rsp + 0x90], r10
0x14012c0ca  4c29d0          sub rax, r10
0x14012c0cd  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x14012c0d2  31ed            xor ebp, ebp
0x14012c0d4  4c8d8c24c0020000  lea r9, [rsp + 0x2c0]
0x14012c0dc  4c89f1          mov rcx, r14
0x14012c0df  31d2            xor edx, edx
0x14012c0e1  4989f8          mov r8, rdi
0x14012c0e4  ffd0            call rax
0x14012c0e6  84c0            test al, al
0x14012c0e8  0f84c1090000    je 0x14012caaf
0x14012c0ee  488b8424d0020000  mov rax, qword ptr [rsp + 0x2d0]
0x14012c0f6  488d9c2430020000  lea rbx, [rsp + 0x230]
0x14012c0fe  488943f8        mov qword ptr [rbx - 8], rax
0x14012c102  48b841cc6fe17e651e2b  movabs rax, 0x2b1e657ee16fcc41
```

---

## `0x14026f4e0` (4369B, 1186 insns)
- Direct calls: 5  Indirect: 0  Callers: 1

```asm
0x14026f4e0  488bc4          mov rax, rsp
0x14026f4e3  4c894820        mov qword ptr [rax + 0x20], r9
0x14026f4e7  4c894018        mov qword ptr [rax + 0x18], r8
0x14026f4eb  55              push rbp
0x14026f4ec  53              push rbx
0x14026f4ed  56              push rsi
0x14026f4ee  57              push rdi
0x14026f4ef  4154            push r12
0x14026f4f1  4155            push r13
0x14026f4f3  4156            push r14
0x14026f4f5  4157            push r15
0x14026f4f7  488da818ffffff  lea rbp, [rax - 0xe8]
0x14026f4fe  4881eca8010000  sub rsp, 0x1a8
0x14026f505  488bb520010000  mov rsi, qword ptr [rbp + 0x120]
0x14026f50c  488d5908        lea rbx, [rcx + 8]
0x14026f510  4803ca          add rcx, rdx
0x14026f513  0f2970a8        movaps xmmword ptr [rax - 0x58], xmm6
0x14026f517  660f6f35510c0600  movdqa xmm6, xmmword ptr [rip + 0x60c51]
0x14026f51f  4d8be9          mov r13, r9
0x14026f522  4c8b8d18010000  mov r9, qword ptr [rbp + 0x118]
0x14026f529  8b36            mov esi, dword ptr [rsi]
0x14026f52b  48894c2438      mov qword ptr [rsp + 0x38], rcx
0x14026f530  498b4140        mov rax, qword ptr [r9 + 0x40]
0x14026f534  498b4950        mov rcx, qword ptr [r9 + 0x50]
0x14026f538  4d8b8188000000  mov r8, qword ptr [r9 + 0x88]
0x14026f53f  498b7938        mov rdi, qword ptr [r9 + 0x38]
0x14026f543  4d8b6120        mov r12, qword ptr [r9 + 0x20]
0x14026f547  4d8b7148        mov r14, qword ptr [r9 + 0x48]
0x14026f54b  4d8b7910        mov r15, qword ptr [r9 + 0x10]
0x14026f54f  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x14026f554  48894c2458      mov qword ptr [rsp + 0x58], rcx
0x14026f559  498b4918        mov rcx, qword ptr [r9 + 0x18]
0x14026f55d  4c89442448      mov qword ptr [rsp + 0x48], r8
0x14026f562  4c8bc0          mov r8, rax
0x14026f565  48894c2440      mov qword ptr [rsp + 0x40], rcx
0x14026f56a  4c2bc7          sub r8, rdi
0x14026f56d  b971000000      mov ecx, 0x71
0x14026f572  488985f8000000  mov qword ptr [rbp + 0xf8], rax
0x14026f579  4c3bc1          cmp r8, rcx
0x14026f57c  4889442450      mov qword ptr [rsp + 0x50], rax
0x14026f581  4c0f4fc1        cmovg r8, rcx
0x14026f585  488d4d11        lea rcx, [rbp + 0x11]
0x14026f589  492bc0          sub rax, r8
0x14026f58c  492bc8          sub rcx, r8
0x14026f58f  488bd0          mov rdx, rax
0x14026f592  4889442430      mov qword ptr [rsp + 0x30], rax
0x14026f597  e8a4c90000      call 0x14027bf40
0x14026f59c  0f57c0          xorps xmm0, xmm0
0x14026f59f  33c0            xor eax, eax
0x14026f5a1  888581000000    mov byte ptr [rbp + 0x81], al
```

---

## `0x140270f60` (4264B, 1114 insns)
- Direct calls: 21  Indirect: 0  Callers: 0

```asm
0x140270f60  48895c2418      mov qword ptr [rsp + 0x18], rbx
0x140270f65  48894c2408      mov qword ptr [rsp + 8], rcx
0x140270f6a  55              push rbp
0x140270f6b  56              push rsi
0x140270f6c  57              push rdi
0x140270f6d  4154            push r12
0x140270f6f  4155            push r13
0x140270f71  4156            push r14
0x140270f73  4157            push r15
0x140270f75  488d6c24e1      lea rbp, [rsp - 0x1f]
0x140270f7a  4881eca0000000  sub rsp, 0xa0
0x140270f81  4c8b557f        mov r10, qword ptr [rbp + 0x7f]
0x140270f85  4f8d2c08        lea r13, [r8 + r9]
0x140270f89  b814000000      mov eax, 0x14
0x140270f8e  4c8d5ac2        lea r11, [rdx - 0x3e]
0x140270f92  4c3bc8          cmp r9, rax
0x140270f95  4c895d67        mov qword ptr [rbp + 0x67], r11
0x140270f99  4d8be5          mov r12, r13
0x140270f9c  498bf8          mov rdi, r8
0x140270f9f  4c0f4fc8        cmovg r9, rax
0x140270fa3  4c8bfa          mov r15, rdx
0x140270fa6  4d2be1          sub r12, r9
0x140270fa9  488bf1          mov rsi, rcx
0x140270fac  488bd9          mov rbx, rcx
0x140270faf  4d3bc4          cmp r8, r12
0x140270fb2  0f83df080000    jae 0x140271897
0x140270fb8  4c8d3541f0d8ff  lea r14, [rip - 0x270fbf]
0x140270fbf  90              nop 
0x140270fc0  493bdb          cmp rbx, r11
0x140270fc3  724a            jb 0x14027100f
0x140270fc5  493bdf          cmp rbx, r15
0x140270fc8  0f8305100000    jae 0x140271fd3
0x140270fce  488d451f        lea rax, [rbp + 0x1f]
0x140270fd2  4c3bf8          cmp r15, rax
0x140270fd5  0f84f80f0000    je 0x140271fd3
0x140270fdb  4c2bfb          sub r15, rbx
0x140270fde  488d4d9f        lea rcx, [rbp - 0x61]
0x140270fe2  4d8bc7          mov r8, r15
0x140270fe5  488bd3          mov rdx, rbx
0x140270fe8  e853af0000      call 0x14027bf40
0x140270fed  4c8b557f        mov r10, qword ptr [rbp + 0x7f]
0x140270ff1  488d459f        lea rax, [rbp - 0x61]
0x140270ff5  482bc3          sub rax, rbx
0x140270ff8  4c8d5dd1        lea r11, [rbp - 0x2f]
0x140270ffc  4803f0          add rsi, rax
0x140270fff  4c895d67        mov qword ptr [rbp + 0x67], r11
0x140271003  4889755f        mov qword ptr [rbp + 0x5f], rsi
0x140271007  4c8d7d0f        lea r15, [rbp + 0xf]
0x14027100b  488d5d9f        lea rbx, [rbp - 0x61]
0x14027100f  3e3e3e0fb633    movzx esi, byte ptr ds:[rbx]
```

---

## `0x140269060` (3490B, 786 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140269060  48895c2408      mov qword ptr [rsp + 8], rbx
0x140269065  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x14026906a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x14026906f  55              push rbp
0x140269070  56              push rsi
0x140269071  57              push rdi
0x140269072  4154            push r12
0x140269074  4155            push r13
0x140269076  4156            push r14
0x140269078  4157            push r15
0x14026907a  4881ec30020000  sub rsp, 0x230
0x140269081  488d6c2460      lea rbp, [rsp + 0x60]
0x140269086  4883e5c0        and rbp, 0xffffffffffffffc0
0x14026908a  4c8bf1          mov r14, rcx
0x14026908d  498bf0          mov rsi, r8
0x140269090  488b4918        mov rcx, qword ptr [rcx + 0x18]
0x140269094  48f7de          neg rsi
0x140269097  4d8be0          mov r12, r8
0x14026909a  48894d78        mov qword ptr [rbp + 0x78], rcx
0x14026909e  bf01000000      mov edi, 1
0x1402690a3  bb02000000      mov ebx, 2
0x1402690a8  498b4620        mov rax, qword ptr [r14 + 0x20]
0x1402690ac  492bf8          sub rdi, r8
0x1402690af  4d8b7e28        mov r15, qword ptr [r14 + 0x28]
0x1402690b3  492bd8          sub rbx, r8
0x1402690b6  41bb03000000    mov r11d, 3
0x1402690bc  4c897d00        mov qword ptr [rbp], r15
0x1402690c0  4d2bd8          sub r11, r8
0x1402690c3  41ba04000000    mov r10d, 4
0x1402690c9  488d0481        lea rax, [rcx + rax*4]
0x1402690cd  4d2bd0          sub r10, r8
0x1402690d0  48898588010000  mov qword ptr [rbp + 0x188], rax
0x1402690d7  41b905000000    mov r9d, 5
0x1402690dd  498b86c8010000  mov rax, qword ptr [r14 + 0x1c8]
0x1402690e4  4d2bc8          sub r9, r8
0x1402690e7  48894550        mov qword ptr [rbp + 0x50], rax
0x1402690eb  41b806000000    mov r8d, 6
0x1402690f1  488bc6          mov rax, rsi
0x1402690f4  4d2bc4          sub r8, r12
0x1402690f7  83e007          and eax, 7
0x1402690fa  83e60f          and esi, 0xf
0x1402690fd  b907000000      mov ecx, 7
0x140269102  492bcc          sub rcx, r12
0x140269105  498b84c640010000  mov rax, qword ptr [r14 + rax*8 + 0x140]
0x14026910d  48898590010000  mov qword ptr [rbp + 0x190], rax
0x140269114  488bc7          mov rax, rdi
0x140269117  83e007          and eax, 7
0x14026911a  83e70f          and edi, 0xf
0x14026911d  498b84c640010000  mov rax, qword ptr [r14 + rax*8 + 0x140]
0x140269125  4d8b64fe38      mov r12, qword ptr [r14 + rdi*8 + 0x38]
```

---

## `0x14027ad40` (3316B, 910 insns)
- Direct calls: 13  Indirect: 0  Callers: 1

```asm
0x14027ad40  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x14027ad45  4c89442418      mov qword ptr [rsp + 0x18], r8
0x14027ad4a  48894c2408      mov qword ptr [rsp + 8], rcx
0x14027ad4f  55              push rbp
0x14027ad50  56              push rsi
0x14027ad51  57              push rdi
0x14027ad52  4154            push r12
0x14027ad54  4155            push r13
0x14027ad56  4156            push r14
0x14027ad58  4157            push r15
0x14027ad5a  488dac2410fcffff  lea rbp, [rsp - 0x3f0]
0x14027ad62  4881ecf0040000  sub rsp, 0x4f0
0x14027ad69  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x14027ad6d  33ff            xor edi, edi
0x14027ad6f  4c8b7908        mov r15, qword ptr [rcx + 8]
0x14027ad73  4d8bf5          mov r14, r13
0x14027ad76  488b7110        mov rsi, qword ptr [rcx + 0x10]
0x14027ad7a  448be2          mov r12d, edx
0x14027ad7d  488b19          mov rbx, qword ptr [rcx]
0x14027ad80  498bcf          mov rcx, r15
0x14027ad83  49c1fe03        sar r14, 3
0x14027ad87  482bcb          sub rcx, rbx
0x14027ad8a  4c897c2448      mov qword ptr [rsp + 0x48], r15
0x14027ad8f  4883f908        cmp rcx, 8
0x14027ad93  7c10            jl 0x14027ada5
0x14027ad95  3e3e3e3e3e488b13  mov rdx, qword ptr ds:[rbx]
0x14027ad9d  480fca          bswap rdx
0x14027ada0  e9cc000000      jmp 0x14027ae71
0x14027ada5  4885c9          test rcx, rcx
0x14027ada8  7e05            jle 0x14027adaf
0x14027adaa  0fb613          movzx edx, byte ptr [rbx]
0x14027adad  eb03            jmp 0x14027adb2
0x14027adaf  488bd7          mov rdx, rdi
0x14027adb2  488d41ff        lea rax, [rcx - 1]
0x14027adb6  4885c0          test rax, rax
0x14027adb9  7e07            jle 0x14027adc2
0x14027adbb  440fb64b01      movzx r9d, byte ptr [rbx + 1]
0x14027adc0  eb03            jmp 0x14027adc5
0x14027adc2  4c8bcf          mov r9, rdi
0x14027adc5  488d41fe        lea rax, [rcx - 2]
0x14027adc9  4885c0          test rax, rax
0x14027adcc  7e07            jle 0x14027add5
0x14027adce  440fb64302      movzx r8d, byte ptr [rbx + 2]
0x14027add3  eb03            jmp 0x14027add8
0x14027add5  4c8bc7          mov r8, rdi
0x14027add8  3e3e3e3e488d41fd  lea rax, ds:[rcx - 3]
0x14027ade0  4885c0          test rax, rax
0x14027ade3  7e06            jle 0x14027adeb
0x14027ade5  0fb64303        movzx eax, byte ptr [rbx + 3]
0x14027ade9  eb03            jmp 0x14027adee
```

---

## `0x140265a80` (3266B, 729 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140265a80  48895c2408      mov qword ptr [rsp + 8], rbx
0x140265a85  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x140265a8a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x140265a8f  55              push rbp
0x140265a90  56              push rsi
0x140265a91  57              push rdi
0x140265a92  4154            push r12
0x140265a94  4155            push r13
0x140265a96  4156            push r14
0x140265a98  4157            push r15
0x140265a9a  4881ec10020000  sub rsp, 0x210
0x140265aa1  488d6c2460      lea rbp, [rsp + 0x60]
0x140265aa6  4883e5c0        and rbp, 0xffffffffffffffc0
0x140265aaa  488b5918        mov rbx, qword ptr [rcx + 0x18]
0x140265aae  498bf0          mov rsi, r8
0x140265ab1  488b4120        mov rax, qword ptr [rcx + 0x20]
0x140265ab5  4d8bd1          mov r10, r9
0x140265ab8  4c8b89c8010000  mov r9, qword ptr [rcx + 0x1c8]
0x140265abf  49c7c3f8ffffff  mov r11, 0xfffffffffffffff8
0x140265ac6  4c8bb9c0010000  mov r15, qword ptr [rcx + 0x1c0]
0x140265acd  4c8b6128        mov r12, qword ptr [rcx + 0x28]
0x140265ad1  488d0483        lea rax, [rbx + rax*4]
0x140265ad5  4c898d10010000  mov qword ptr [rbp + 0x110], r9
0x140265adc  488985a8010000  mov qword ptr [rbp + 0x1a8], rax
0x140265ae3  4b8d0439        lea rax, [r9 + r15]
0x140265ae7  48899d80000000  mov qword ptr [rbp + 0x80], rbx
0x140265aee  48898518010000  mov qword ptr [rbp + 0x118], rax
0x140265af5  488b4130        mov rax, qword ptr [rcx + 0x30]
0x140265af9  4d8d2c84        lea r13, [r12 + rax*4]
0x140265afd  498bc0          mov rax, r8
0x140265b00  48f7d8          neg rax
0x140265b03  4c89ad20010000  mov qword ptr [rbp + 0x120], r13
0x140265b0a  83e00f          and eax, 0xf
0x140265b0d  4c8b74c138      mov r14, qword ptr [rcx + rax*8 + 0x38]
0x140265b12  b801000000      mov eax, 1
0x140265b17  492bc0          sub rax, r8
0x140265b1a  4c89b590000000  mov qword ptr [rbp + 0x90], r14
0x140265b21  83e00f          and eax, 0xf
0x140265b24  488b7cc138      mov rdi, qword ptr [rcx + rax*8 + 0x38]
0x140265b29  b802000000      mov eax, 2
0x140265b2e  492bc0          sub rax, r8
0x140265b31  48897d70        mov qword ptr [rbp + 0x70], rdi
0x140265b35  83e00f          and eax, 0xf
0x140265b38  4889bd98000000  mov qword ptr [rbp + 0x98], rdi
0x140265b3f  4c8b44c138      mov r8, qword ptr [rcx + rax*8 + 0x38]
0x140265b44  b803000000      mov eax, 3
0x140265b49  482bc6          sub rax, rsi
0x140265b4c  4c894568        mov qword ptr [rbp + 0x68], r8
0x140265b50  83e00f          and eax, 0xf
0x140265b53  4c8985a0000000  mov qword ptr [rbp + 0xa0], r8
```

---

## `0x1400d92b5` (3207B, 806 insns)
- Direct calls: 1  Indirect: 0  Callers: 0

```asm
0x1400d92b5  4157            push r15
0x1400d92b7  4156            push r14
0x1400d92b9  4155            push r13
0x1400d92bb  4154            push r12
0x1400d92bd  56              push rsi
0x1400d92be  57              push rdi
0x1400d92bf  55              push rbp
0x1400d92c0  53              push rbx
0x1400d92c1  4881ec98000000  sub rsp, 0x98
0x1400d92c8  4c89c5          mov rbp, r8
0x1400d92cb  4889c8          mov rax, rcx
0x1400d92ce  49b8cd8c55edd7af51ff  movabs r8, 0xff51afd7ed558ccd
0x1400d92d8  4989c9          mov r9, rcx
0x1400d92db  4d0fafc8        imul r9, r8
0x1400d92df  4c89ce          mov rsi, r9
0x1400d92e2  48c1ee20        shr rsi, 0x20
0x1400d92e6  4c89c9          mov rcx, r9
0x1400d92e9  48c1e93c        shr rcx, 0x3c
0x1400d92ed  48d3ee          shr rsi, cl
0x1400d92f0  4889d1          mov rcx, rdx
0x1400d92f3  4c31ce          xor rsi, r9
0x1400d92f6  490faff0        imul rsi, r8
0x1400d92fa  4831c6          xor rsi, rax
0x1400d92fd  48b84677bd38fd892ade  movabs rax, 0xde2a89fd38bd7746
0x1400d9307  480fafc6        imul rax, rsi
0x1400d930b  49b8b85eaf33b773a58c  movabs r8, 0x8ca573b733af5eb8
0x1400d9315  4931c0          xor r8, rax
0x1400d9318  31ff            xor edi, edi
0x1400d931a  4889d3          mov rbx, rdx
0x1400d931d  31d2            xor edx, edx
0x1400d931f  e8dc2e1a00      call 0x14027c200
0x1400d9324  6bc6a1          imul eax, esi, -0x5f
0x1400d9327  89842488000000  mov dword ptr [rsp + 0x88], eax
0x1400d932e  4189c1          mov r9d, eax
0x1400d9331  4180f156        xor r9b, 0x56
0x1400d9335  6bc66b          imul eax, esi, 0x6b
0x1400d9338  3465            xor al, 0x65
0x1400d933a  6bcebe          imul ecx, esi, -0x42
0x1400d933d  80f112          xor cl, 0x12
0x1400d9340  6bd6cd          imul edx, esi, -0x33
0x1400d9343  80f246          xor dl, 0x46
0x1400d9346  8954245c        mov dword ptr [rsp + 0x5c], edx
0x1400d934a  6bd696          imul edx, esi, -0x6a
0x1400d934d  80f2c4          xor dl, 0xc4
0x1400d9350  446bde8a        imul r11d, esi, -0x76
0x1400d9354  4180f3cc        xor r11b, 0xcc
0x1400d9358  446bc6a4        imul r8d, esi, -0x5c
0x1400d935c  4489842484000000  mov dword ptr [rsp + 0x84], r8d
0x1400d9364  4180f0f8        xor r8b, 0xf8
0x1400d9368  4488442438      mov byte ptr [rsp + 0x38], r8b
```

---

## `0x1401a367d` (3187B, 831 insns)
- Direct calls: 1  Indirect: 0  Callers: 0

```asm
0x1401a367d  4157            push r15
0x1401a367f  4156            push r14
0x1401a3681  4155            push r13
0x1401a3683  4154            push r12
0x1401a3685  56              push rsi
0x1401a3686  57              push rdi
0x1401a3687  55              push rbp
0x1401a3688  53              push rbx
0x1401a3689  4881ec88000000  sub rsp, 0x88
0x1401a3690  4989cf          mov r15, rcx
0x1401a3693  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1401a369d  4989d1          mov r9, rdx
0x1401a36a0  4c0fafc8        imul r9, rax
0x1401a36a4  4c89cb          mov rbx, r9
0x1401a36a7  48c1eb20        shr rbx, 0x20
0x1401a36ab  4c89c9          mov rcx, r9
0x1401a36ae  48c1e93c        shr rcx, 0x3c
0x1401a36b2  48d3eb          shr rbx, cl
0x1401a36b5  4c89c6          mov rsi, r8
0x1401a36b8  4c31cb          xor rbx, r9
0x1401a36bb  480fafd8        imul rbx, rax
0x1401a36bf  4831d3          xor rbx, rdx
0x1401a36c2  48b8f44e1747bdbddad1  movabs rax, 0xd1dabdbd47174ef4
0x1401a36cc  480fafc3        imul rax, rbx
0x1401a36d0  49b8b160401a408da93d  movabs r8, 0x3da98d401a4060b1
0x1401a36da  4931c0          xor r8, rax
0x1401a36dd  31ed            xor ebp, ebp
0x1401a36df  4889f1          mov rcx, rsi
0x1401a36e2  31d2            xor edx, edx
0x1401a36e4  e8178b0d00      call 0x14027c200
0x1401a36e9  448d04db        lea r8d, [rbx + rbx*8]
0x1401a36ed  468d0cc3        lea r9d, [rbx + r8*8]
0x1401a36f1  4180f101        xor r9b, 1
0x1401a36f5  438d0c40        lea ecx, [r8 + r8*2]
0x1401a36f9  80f114          xor cl, 0x14
0x1401a36fc  8d041b          lea eax, [rbx + rbx]
0x1401a36ff  8d1480          lea edx, [rax + rax*4]
0x1401a3702  80f23c          xor dl, 0x3c
0x1401a3705  6bc3e2          imul eax, ebx, -0x1e
0x1401a3708  34fa            xor al, 0xfa
0x1401a370a  89442450        mov dword ptr [rsp + 0x50], eax
0x1401a370e  6bc3ba          imul eax, ebx, -0x46
0x1401a3711  89442428        mov dword ptr [rsp + 0x28], eax
0x1401a3715  4189c6          mov r14d, eax
0x1401a3718  4180f6ca        xor r14b, 0xca
0x1401a371c  6bfb8c          imul edi, ebx, -0x74
0x1401a371f  4080f71c        xor dil, 0x1c
0x1401a3723  6bc384          imul eax, ebx, -0x7c
0x1401a3726  8944247c        mov dword ptr [rsp + 0x7c], eax
0x1401a372a  3484            xor al, 0x84
```

---

## `0x140267c60` (2823B, 679 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140267c60  48895c2408      mov qword ptr [rsp + 8], rbx
0x140267c65  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x140267c6a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x140267c6f  55              push rbp
0x140267c70  56              push rsi
0x140267c71  57              push rdi
0x140267c72  4154            push r12
0x140267c74  4155            push r13
0x140267c76  4156            push r14
0x140267c78  4157            push r15
0x140267c7a  4881ec30010000  sub rsp, 0x130
0x140267c81  488d6c2460      lea rbp, [rsp + 0x60]
0x140267c86  4883e5c0        and rbp, 0xffffffffffffffc0
0x140267c8a  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x140267c8e  498bd8          mov rbx, r8
0x140267c91  488b4120        mov rax, qword ptr [rcx + 0x20]
0x140267c95  4c8bd9          mov r11, rcx
0x140267c98  4c8b6128        mov r12, qword ptr [rcx + 0x28]
0x140267c9c  4d8bd0          mov r10, r8
0x140267c9f  4c8bb1c8010000  mov r14, qword ptr [rcx + 0x1c8]
0x140267ca6  49f7da          neg r10
0x140267ca9  41b801000000    mov r8d, 1
0x140267caf  4c896d30        mov qword ptr [rbp + 0x30], r13
0x140267cb3  488d048500000000  lea rax, [rax*4]
0x140267cbb  4c896508        mov qword ptr [rbp + 8], r12
0x140267cbf  4903c5          add rax, r13
0x140267cc2  4c2bc3          sub r8, rbx
0x140267cc5  48898580000000  mov qword ptr [rbp + 0x80], rax
0x140267ccc  498bf9          mov rdi, r9
0x140267ccf  4d8b4b38        mov r9, qword ptr [r11 + 0x38]
0x140267cd3  498bc2          mov rax, r10
0x140267cd6  83e007          and eax, 7
0x140267cd9  4c894d00        mov qword ptr [rbp], r9
0x140267cdd  4183e203        and r10d, 3
0x140267ce1  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140267ce9  48898590000000  mov qword ptr [rbp + 0x90], rax
0x140267cf0  498bc0          mov rax, r8
0x140267cf3  83e007          and eax, 7
0x140267cf6  4183e003        and r8d, 3
0x140267cfa  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140267d02  48898598000000  mov qword ptr [rbp + 0x98], rax
0x140267d09  b802000000      mov eax, 2
0x140267d0e  482bc3          sub rax, rbx
0x140267d11  83e007          and eax, 7
0x140267d14  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140267d1c  488985a0000000  mov qword ptr [rbp + 0xa0], rax
0x140267d23  b803000000      mov eax, 3
0x140267d28  482bc3          sub rax, rbx
0x140267d2b  83e007          and eax, 7
0x140267d2e  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
```

---

## `0x14026a400` (2610B, 619 insns)
- Direct calls: 15  Indirect: 0  Callers: 1

```asm
0x14026a400  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x14026a405  4889742418      mov qword ptr [rsp + 0x18], rsi
0x14026a40a  48897c2420      mov qword ptr [rsp + 0x20], rdi
0x14026a40f  894c2408        mov dword ptr [rsp + 8], ecx
0x14026a413  55              push rbp
0x14026a414  4154            push r12
0x14026a416  4155            push r13
0x14026a418  4156            push r14
0x14026a41a  4157            push r15
0x14026a41c  488d6c24d0      lea rbp, [rsp - 0x30]
0x14026a421  4881ec30010000  sub rsp, 0x130
0x14026a428  4d8bd1          mov r10, r9
0x14026a42b  498bf8          mov rdi, r8
0x14026a42e  488bda          mov rbx, rdx
0x14026a431  83f905          cmp ecx, 5
0x14026a434  0f8fd0090000    jg 0x14026ae0a
0x14026a43a  4c8ba580000000  mov r12, qword ptr [rbp + 0x80]
0x14026a441  488d1588cd0b00  lea rdx, [rip + 0xbcd88]
0x14026a448  4c63c1          movsxd r8, ecx
0x14026a44b  8bc7            mov eax, edi
0x14026a44d  2bc3            sub eax, ebx
0x14026a44f  4d8bcc          mov r9, r12
0x14026a452  89442420        mov dword ptr [rsp + 0x20], eax
0x14026a456  4e8b04c2        mov r8, qword ptr [rdx + r8*8]
0x14026a45a  8bd1            mov edx, ecx
0x14026a45c  488d0df5380b00  lea rcx, [rip + 0xb38f5]
0x14026a463  e8d882ffff      call 0x140262740
0x14026a468  4c8bbda0000000  mov r15, qword ptr [rbp + 0xa0]
0x14026a46f  488b8590000000  mov rax, qword ptr [rbp + 0x90]
0x14026a476  4c8bb598000000  mov r14, qword ptr [rbp + 0x98]
0x14026a47d  49894708        mov qword ptr [r15 + 8], rax
0x14026a481  488bc7          mov rax, rdi
0x14026a484  482bc3          sub rax, rbx
0x14026a487  4d8917          mov qword ptr [r15], r10
0x14026a48a  4d897710        mov qword ptr [r15 + 0x10], r14
0x14026a48e  4883f80d        cmp rax, 0xd
0x14026a492  0f8c72090000    jl 0x14026ae0a
0x14026a498  4883bd8800000000  cmp qword ptr [rbp + 0x88], 0
0x14026a4a0  750a            jne 0x14026a4ac
0x14026a4a2  488b03          mov rax, qword ptr [rbx]
0x14026a4a5  4883c308        add rbx, 8
0x14026a4a9  498902          mov qword ptr [r10], rax
0x14026a4ac  48b85655555555555555  movabs rax, 0x5555555555555556
0x14026a4b6  49f7ec          imul r12
0x14026a4b9  48b86766666666666666  movabs rax, 0x6666666666666667
0x14026a4c3  4c8bca          mov r9, rdx
0x14026a4c6  49c1e93f        shr r9, 0x3f
0x14026a4ca  4c03ca          add r9, rdx
0x14026a4cd  49f7ec          imul r12
0x14026a4d0  4c8bea          mov r13, rdx
```

---

## `0x1402648c0` (2567B, 605 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1402648c0  48895c2408      mov qword ptr [rsp + 8], rbx
0x1402648c5  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1402648ca  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1402648cf  55              push rbp
0x1402648d0  56              push rsi
0x1402648d1  57              push rdi
0x1402648d2  4154            push r12
0x1402648d4  4155            push r13
0x1402648d6  4156            push r14
0x1402648d8  4157            push r15
0x1402648da  4881ec30010000  sub rsp, 0x130
0x1402648e1  488d6c2460      lea rbp, [rsp + 0x60]
0x1402648e6  4883e5c0        and rbp, 0xffffffffffffffc0
0x1402648ea  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1402648ee  4d8bf0          mov r14, r8
0x1402648f1  4c8b6128        mov r12, qword ptr [rcx + 0x28]
0x1402648f5  4d8bd9          mov r11, r9
0x1402648f8  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x1402648fc  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x140264903  488b4120        mov rax, qword ptr [rcx + 0x20]
0x140264907  488bb9c0010000  mov rdi, qword ptr [rcx + 0x1c0]
0x14026490e  4c8b81c8010000  mov r8, qword ptr [rcx + 0x1c8]
0x140264915  660f6f0543b80600  movdqa xmm0, xmmword ptr [rip + 0x6b843]
0x14026491d  488d048500000000  lea rax, [rax*4]
0x140264925  4c896d30        mov qword ptr [rbp + 0x30], r13
0x140264929  4903c5          add rax, r13
0x14026492c  4c896508        mov qword ptr [rbp + 8], r12
0x140264930  488985c0000000  mov qword ptr [rbp + 0xc0], rax
0x140264937  498d0438        lea rax, [r8 + rdi]
0x14026493b  48894540        mov qword ptr [rbp + 0x40], rax
0x14026493f  488b4130        mov rax, qword ptr [rcx + 0x30]
0x140264943  4c894d00        mov qword ptr [rbp], r9
0x140264947  660f7f85a0000000  movdqa xmmword ptr [rbp + 0xa0], xmm0
0x14026494f  448995b0000000  mov dword ptr [rbp + 0xb0], r10d
0x140264956  4d8d3c84        lea r15, [r12 + rax*4]
0x14026495a  448995b4000000  mov dword ptr [rbp + 0xb4], r10d
0x140264961  498bc6          mov rax, r14
0x140264964  448995b8000000  mov dword ptr [rbp + 0xb8], r10d
0x14026496b  48f7d8          neg rax
0x14026496e  83e003          and eax, 3
0x140264971  8b44c138        mov eax, dword ptr [rcx + rax*8 + 0x38]
0x140264975  412bc1          sub eax, r9d
0x140264978  894510          mov dword ptr [rbp + 0x10], eax
0x14026497b  b801000000      mov eax, 1
0x140264980  492bc6          sub rax, r14
0x140264983  83e003          and eax, 3
0x140264986  8b44c138        mov eax, dword ptr [rcx + rax*8 + 0x38]
0x14026498a  412bc1          sub eax, r9d
0x14026498d  894514          mov dword ptr [rbp + 0x14], eax
0x140264990  48c7c0feffffff  mov rax, 0xfffffffffffffffe
```

---

## `0x140268780` (2257B, 548 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140268780  488bc4          mov rax, rsp
0x140268783  48895808        mov qword ptr [rax + 8], rbx
0x140268787  4c894820        mov qword ptr [rax + 0x20], r9
0x14026878b  4c894018        mov qword ptr [rax + 0x18], r8
0x14026878f  55              push rbp
0x140268790  56              push rsi
0x140268791  57              push rdi
0x140268792  4154            push r12
0x140268794  4155            push r13
0x140268796  4156            push r14
0x140268798  4157            push r15
0x14026879a  4881ecd0010000  sub rsp, 0x1d0
0x1402687a1  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x1402687a5  0f2978a8        movaps xmmword ptr [rax - 0x58], xmm7
0x1402687a9  488d6c2460      lea rbp, [rsp + 0x60]
0x1402687ae  4883e5c0        and rbp, 0xffffffffffffffc0
0x1402687b2  4c8b5918        mov r11, qword ptr [rcx + 0x18]
0x1402687b6  498bd8          mov rbx, r8
0x1402687b9  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1402687bd  0f104138        movups xmm0, xmmword ptr [rcx + 0x38]
0x1402687c1  4c8b6128        mov r12, qword ptr [rcx + 0x28]
0x1402687c5  0f104948        movups xmm1, xmmword ptr [rcx + 0x48]
0x1402687c9  498d0483        lea rax, [r11 + rax*4]
0x1402687cd  4c8bb1c8010000  mov r14, qword ptr [rcx + 0x1c8]
0x1402687d4  48898508010000  mov qword ptr [rbp + 0x108], rax
0x1402687db  498bc0          mov rax, r8
0x1402687de  0f105158        movups xmm2, xmmword ptr [rcx + 0x58]
0x1402687e2  48f7d8          neg rax
0x1402687e5  4c895d10        mov qword ptr [rbp + 0x10], r11
0x1402687e9  0f105968        movups xmm3, xmmword ptr [rcx + 0x68]
0x1402687ed  83e007          and eax, 7
0x1402687f0  0f106178        movups xmm4, xmmword ptr [rcx + 0x78]
0x1402687f4  0f10a988000000  movups xmm5, xmmword ptr [rcx + 0x88]
0x1402687fb  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140268803  0f10b198000000  movups xmm6, xmmword ptr [rcx + 0x98]
0x14026880a  48898510010000  mov qword ptr [rbp + 0x110], rax
0x140268811  b801000000      mov eax, 1
0x140268816  0f10b9a8000000  movups xmm7, xmmword ptr [rcx + 0xa8]
0x14026881d  492bc0          sub rax, r8
0x140268820  83e007          and eax, 7
0x140268823  0f114520        movups xmmword ptr [rbp + 0x20], xmm0
0x140268827  0f114d30        movups xmmword ptr [rbp + 0x30], xmm1
0x14026882b  0f115540        movups xmmword ptr [rbp + 0x40], xmm2
0x14026882f  0f115d50        movups xmmword ptr [rbp + 0x50], xmm3
0x140268833  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x14026883b  48898518010000  mov qword ptr [rbp + 0x118], rax
0x140268842  b802000000      mov eax, 2
0x140268847  492bc0          sub rax, r8
0x14026884a  0f116560        movups xmmword ptr [rbp + 0x60], xmm4
0x14026884e  83e007          and eax, 7
```

---

## `0x140277fe0` (2242B, 633 insns)
- Direct calls: 0  Indirect: 0  Callers: 1

```asm
0x140277fe0  363636364c89442418  mov qword ptr ss:[rsp + 0x18], r8
0x140277fe9  4889542410      mov qword ptr [rsp + 0x10], rdx
0x140277fee  48894c2408      mov qword ptr [rsp + 8], rcx
0x140277ff3  53              push rbx
0x140277ff4  55              push rbp
0x140277ff5  56              push rsi
0x140277ff6  57              push rdi
0x140277ff7  4154            push r12
0x140277ff9  4155            push r13
0x140277ffb  4156            push r14
0x140277ffd  4157            push r15
0x140277fff  4883ec38        sub rsp, 0x38
0x140278003  4c8b5908        mov r11, qword ptr [rcx + 8]
0x140278007  4c8be2          mov r12, rdx
0x14027800a  488b5110        mov rdx, qword ptr [rcx + 0x10]
0x14027800e  4d8be8          mov r13, r8
0x140278011  4c8b09          mov r9, qword ptr [rcx]
0x140278014  4c8bc1          mov r8, rcx
0x140278017  488b4918        mov rcx, qword ptr [rcx + 0x18]
0x14027801b  4c895c2408      mov qword ptr [rsp + 8], r11
0x140278020  4885d2          test rdx, rdx
0x140278023  0f896c060000    jns 0x140278695
0x140278029  3e3e3e3e3e488d6903  lea rbp, ds:[rcx + 3]
0x140278032  b814000000      mov eax, 0x14
0x140278037  488d34d500000000  lea rsi, [rdx*8]
0x14027803f  41be01000000    mov r14d, 1
0x140278045  48c1ea3d        shr rdx, 0x3d
0x140278049  488bfd          mov rdi, rbp
0x14027804c  83e203          and edx, 3
0x14027804f  48c1ff03        sar rdi, 3
0x140278053  8bca            mov ecx, edx
0x140278055  4889542418      mov qword ptr [rsp + 0x18], rdx
0x14027805a  d3e8            shr eax, cl
0x14027805c  4533ff          xor r15d, r15d
0x14027805f  b93f000000      mov ecx, 0x3f
0x140278064  41bd20000000    mov r13d, 0x20
0x14027806a  2bc8            sub ecx, eax
0x14027806c  8d4201          lea eax, [rdx + 1]
0x14027806f  49d3e6          shl r14, cl
0x140278072  498bcb          mov rcx, r11
0x140278075  492bc9          sub rcx, r9
0x140278078  4c89742410      mov qword ptr [rsp + 0x10], r14
0x14027807d  890424          mov dword ptr [rsp], eax
0x140278080  4883f908        cmp rcx, 8
0x140278084  7c0b            jl 0x140278091
0x140278086  498b11          mov rdx, qword ptr [r9]
0x140278089  480fca          bswap rdx
0x14027808c  e9d1000000      jmp 0x140278162
0x140278091  4885c9          test rcx, rcx
0x140278094  7e06            jle 0x14027809c
```

---

## `0x1402795e0` (2213B, 552 insns)
- Direct calls: 9  Indirect: 0  Callers: 1

```asm
0x1402795e0  3e3e3e3e488bc4  mov rax, rsp
0x1402795e7  48895808        mov qword ptr [rax + 8], rbx
0x1402795eb  4c894820        mov qword ptr [rax + 0x20], r9
0x1402795ef  4c894018        mov qword ptr [rax + 0x18], r8
0x1402795f3  48895010        mov qword ptr [rax + 0x10], rdx
0x1402795f7  55              push rbp
0x1402795f8  56              push rsi
0x1402795f9  57              push rdi
0x1402795fa  4154            push r12
0x1402795fc  4155            push r13
0x1402795fe  4156            push r14
0x140279600  4157            push r15
0x140279602  488da828feffff  lea rbp, [rax - 0x1d8]
0x140279609  4881eca0020000  sub rsp, 0x2a0
0x140279610  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x140279614  4d8bd1          mov r10, r9
0x140279617  4d8be0          mov r12, r8
0x14027961a  4c8bf2          mov r14, rdx
0x14027961d  488bf1          mov rsi, rcx
0x140279620  4883fa01        cmp rdx, 1
0x140279624  0f8e3b080000    jle 0x140279e65
0x14027962a  4d85c9          test r9, r9
0x14027962d  0f8eb7000000    jle 0x1402796ea
0x140279633  4c8d0c11        lea r9, [rcx + rdx]
0x140279637  4533ed          xor r13d, r13d
0x14027963a  0fb611          movzx edx, byte ptr [rcx]
0x14027963d  488d7901        lea rdi, [rcx + 1]
0x140279641  84d2            test dl, dl
0x140279643  0f8487010000    je 0x1402797d0
0x140279649  4c8b9500020000  mov r10, qword ptr [rbp + 0x200]
0x140279650  8bc2            mov eax, edx
0x140279652  4c8b8508020000  mov r8, qword ptr [rbp + 0x208]
0x140279659  418bdd          mov ebx, r13d
0x14027965c  4d8bf8          mov r15, r8
0x14027965f  c1e804          shr eax, 4
0x140279662  4d2bfa          sub r15, r10
0x140279665  4c89542448      mov qword ptr [rsp + 0x48], r10
0x14027966a  48895c2440      mov qword ptr [rsp + 0x40], rbx
0x14027966f  8bca            mov ecx, edx
0x140279671  80fa80          cmp dl, 0x80
0x140279674  7249            jb 0x1402796bf
0x140279676  83e007          and eax, 7
0x140279679  0f85da000000    jne 0x140279759
0x14027967f  0fb71e          movzx ebx, word ptr [rsi]
0x140279682  488d7e02        lea rdi, [rsi + 2]
0x140279686  66c1cb08        ror bx, 8
0x14027968a  81e3ff0f0000    and ebx, 0xfff
0x140279690  493bdf          cmp rbx, r15
0x140279693  7f55            jg 0x1402796ea
0x140279695  488d043b        lea rax, [rbx + rdi]
```

---

## `0x1401043ae` (2142B, 505 insns)
- Direct calls: 4  Indirect: 0  Callers: 0

```asm
0x1401043ae  4157            push r15
0x1401043b0  4156            push r14
0x1401043b2  4155            push r13
0x1401043b4  4154            push r12
0x1401043b6  56              push rsi
0x1401043b7  57              push rdi
0x1401043b8  55              push rbp
0x1401043b9  53              push rbx
0x1401043ba  4881ec18010000  sub rsp, 0x118
0x1401043c1  4c89c6          mov rsi, r8
0x1401043c4  49bc0282028202820282  movabs r12, 0x8202820282028202
0x1401043ce  488d842410010000  lea rax, [rsp + 0x110]
0x1401043d6  48c7003d32ac0e  mov qword ptr [rax], 0xeac323d
0x1401043dd  48890534392700  mov qword ptr [rip + 0x273934], rax
0x1401043e4  4c8dba00002000  lea r15, [rdx + 0x200000]
0x1401043eb  41be00002000    mov r14d, 0x200000
0x1401043f1  31c0            xor eax, eax
0x1401043f3  4c8b0402        mov r8, qword ptr [rdx + rax]
0x1401043f7  4d31e0          xor r8, r12
0x1401043fa  4c8b4c0208      mov r9, qword ptr [rdx + rax + 8]
0x1401043ff  4d31e1          xor r9, r12
0x140104402  4d09c1          or r9, r8
0x140104405  7410            je 0x140104417
0x140104407  48ffc0          inc rax
0x14010440a  41ffce          dec r14d
0x14010440d  483df1ff1f00    cmp rax, 0x1ffff1
0x140104413  75de            jne 0x1401043f3
0x140104415  eb4c            jmp 0x140104463
0x140104417  488d2c02        lea rbp, [rdx + rax]
0x14010441b  4883c510        add rbp, 0x10
0x14010441f  48896c2438      mov qword ptr [rsp + 0x38], rbp
0x140104424  4183c6f0        add r14d, -0x10
0x140104428  4489742434      mov dword ptr [rsp + 0x34], r14d
0x14010442d  7434            je 0x140104463
0x14010442f  4883c010        add rax, 0x10
0x140104433  c644243201      mov byte ptr [rsp + 0x32], 1
0x140104438  31d2            xor edx, edx
0x14010443a  4889542450      mov qword ptr [rsp + 0x50], rdx
0x14010443f  4889542440      mov qword ptr [rsp + 0x40], rdx
0x140104444  4889542448      mov qword ptr [rsp + 0x48], rdx
0x140104449  88542430        mov byte ptr [rsp + 0x30], dl
0x14010444d  88542433        mov byte ptr [rsp + 0x33], dl
0x140104451  88542431        mov byte ptr [rsp + 0x31], dl
0x140104455  4489f7          mov edi, r14d
0x140104458  4801f8          add rax, rdi
0x14010445b  483d00002000    cmp rax, 0x200000
0x140104461  7620            jbe 0x140104483
0x140104463  48c784241001000000000000  mov qword ptr [rsp + 0x110], 0
0x14010446f  4881c418010000  add rsp, 0x118
0x140104476  5b              pop rbx
```

---

## `0x14025fe80` (2108B, 504 insns)
- Direct calls: 20  Indirect: 6  Callers: 1

```asm
0x14025fe80  48895c2408      mov qword ptr [rsp + 8], rbx
0x14025fe85  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x14025fe8a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x14025fe8f  55              push rbp
0x14025fe90  56              push rsi
0x14025fe91  57              push rdi
0x14025fe92  4154            push r12
0x14025fe94  4155            push r13
0x14025fe96  4156            push r14
0x14025fe98  4157            push r15
0x14025fe9a  4881eca0000000  sub rsp, 0xa0
0x14025fea1  498bf1          mov rsi, r9
0x14025fea4  4d8be0          mov r12, r8
0x14025fea7  4c8bf2          mov r14, rdx
0x14025feaa  488bf9          mov rdi, rcx
0x14025fead  4885d2          test rdx, rdx
0x14025feb0  0f846f010000    je 0x140260025
0x14025feb6  3e3eba10000000  mov edx, 0x10
0x14025febd  498bce          mov rcx, r14
0x14025fec0  e8eb120000      call 0x1402611b0
0x14025fec5  ff4728          inc dword ptr [rdi + 0x28]
0x14025fec8  817f28e8030000  cmp dword ptr [rdi + 0x28], 0x3e8
0x14025fecf  0f8d41010000    jge 0x140260016
0x14025fed5  3e3e3e3e3e3e3e488b6f08  mov rbp, qword ptr ds:[rdi + 8]
0x14025fee0  4885ed          test rbp, rbp
0x14025fee3  0f8e2d010000    jle 0x140260016
0x14025fee9  488b9c2400010000  mov rbx, qword ptr [rsp + 0x100]
0x14025fef1  483bdd          cmp rbx, rbp
0x14025fef4  7d13            jge 0x14025ff09
0x14025fef6  e845120000      call 0x140261140
0x14025fefb  0f1f440000      nop dword ptr [rax + rax]
0x14025ff00  e85b120000      call 0x140261160
0x14025ff05  488b6f08        mov rbp, qword ptr [rdi + 8]
0x14025ff09  4c8b842408010000  mov r8, qword ptr [rsp + 0x108]
0x14025ff11  ba00000400      mov edx, 0x40000
0x14025ff16  4c8b0f          mov r9, qword ptr [rdi]
0x14025ff19  488bcb          mov rcx, rbx
0x14025ff1c  482bce          sub rcx, rsi
0x14025ff1f  483bca          cmp rcx, rdx
0x14025ff22  488bc1          mov rax, rcx
0x14025ff25  480f4fc2        cmovg rax, rdx
0x14025ff29  493bc0          cmp rax, r8
0x14025ff2c  7d08            jge 0x14025ff36
0x14025ff2e  483bca          cmp rcx, rdx
0x14025ff31  0f4fca          cmovg ecx, edx
0x14025ff34  eb03            jmp 0x14025ff39
0x14025ff36  418bc8          mov ecx, r8d
0x14025ff39  3e3e3e3e3e492be9  sub rbp, r9
0x14025ff41  4863c1          movsxd rax, ecx
0x14025ff44  4d8bd1          mov r10, r9
```

---

## `0x14002e662` (2093B, 459 insns)
- Direct calls: 4  Indirect: 15  Callers: 0

```asm
0x14002e662  4157            push r15
0x14002e664  4156            push r14
0x14002e666  4155            push r13
0x14002e668  4154            push r12
0x14002e66a  56              push rsi
0x14002e66b  57              push rdi
0x14002e66c  55              push rbp
0x14002e66d  53              push rbx
0x14002e66e  4881ec78010000  sub rsp, 0x178
0x14002e675  4889d7          mov rdi, rdx
0x14002e678  4989ce          mov r14, rcx
0x14002e67b  8b8424e0010000  mov eax, dword ptr [rsp + 0x1e0]
0x14002e682  48c1e720        shl rdi, 0x20
0x14002e686  4c09cf          or rdi, r9
0x14002e689  48bacd8c55edd7af51ff  movabs rdx, 0xff51afd7ed558ccd
0x14002e693  4989f9          mov r9, rdi
0x14002e696  4c0fafca        imul r9, rdx
0x14002e69a  4c89cd          mov rbp, r9
0x14002e69d  48c1ed20        shr rbp, 0x20
0x14002e6a1  4c89c9          mov rcx, r9
0x14002e6a4  48c1e93c        shr rcx, 0x3c
0x14002e6a8  48d3ed          shr rbp, cl
0x14002e6ab  48be47507b98bb7e653d  movabs rsi, 0x3d657ebb987b5047
0x14002e6b5  4c31cd          xor rbp, r9
0x14002e6b8  480fafea        imul rbp, rdx
0x14002e6bc  4831fd          xor rbp, rdi
0x14002e6bf  488d8c2470010000  lea rcx, [rsp + 0x170]
0x14002e6c7  4c8941d0        mov qword ptr [rcx - 0x30], r8
0x14002e6cb  8901            mov dword ptr [rcx], eax
0x14002e6cd  4c8dac2448010000  lea r13, [rsp + 0x148]
0x14002e6d5  48b832d36ba82cfb6a45  movabs rax, 0x456afb2ca86bd332
0x14002e6df  480fafc5        imul rax, rbp
0x14002e6e3  48bbd2748be7ba38cff9  movabs rbx, 0xf9cf38bae78b74d2
0x14002e6ed  4831fb          xor rbx, rdi
0x14002e6f0  4831c3          xor rbx, rax
0x14002e6f3  480faff5        imul rsi, rbp
0x14002e6f7  488b057a582e00  mov rax, qword ptr [rip + 0x2e587a]
0x14002e6fe  4829f0          sub rax, rsi
0x14002e701  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x14002e706  4531e4          xor r12d, r12d
0x14002e709  4c8d8c2440010000  lea r9, [rsp + 0x140]
0x14002e711  4c89e9          mov rcx, r13
0x14002e714  31d2            xor edx, edx
0x14002e716  4989d8          mov r8, rbx
0x14002e719  ffd0            call rax
0x14002e71b  84c0            test al, al
0x14002e71d  0f8495010000    je 0x14002e8b8
0x14002e723  4c89742430      mov qword ptr [rsp + 0x30], r14
0x14002e728  488b842450010000  mov rax, qword ptr [rsp + 0x150]
0x14002e730  4c8db42480000000  lea r14, [rsp + 0x80]
```

---

## `0x14025d120` (2015B, 531 insns)
- Direct calls: 11  Indirect: 0  Callers: 0

```asm
0x14025d120  48895c2418      mov qword ptr [rsp + 0x18], rbx
0x14025d125  48894c2408      mov qword ptr [rsp + 8], rcx
0x14025d12a  55              push rbp
0x14025d12b  56              push rsi
0x14025d12c  57              push rdi
0x14025d12d  4154            push r12
0x14025d12f  4155            push r13
0x14025d131  4156            push r14
0x14025d133  4157            push r15
0x14025d135  4883ec20        sub rsp, 0x20
0x14025d139  488bd9          mov rbx, rcx
0x14025d13c  498be9          mov rbp, r9
0x14025d13f  488b0a          mov rcx, qword ptr [rdx]
0x14025d142  4d8bf0          mov r14, r8
0x14025d145  4c8bfa          mov r15, rdx
0x14025d148  e81b3f0000      call 0x140261068
0x14025d14d  440fb6942480000000  movzx r10d, byte ptr [rsp + 0x80]
0x14025d156  4c8be8          mov r13, rax
0x14025d159  4c8bcd          mov r9, rbp
0x14025d15c  4f8d1c92        lea r11, [r10 + r10*4]
0x14025d160  49c1e304        shl r11, 4
0x14025d164  4d85db          test r11, r11
0x14025d167  740d            je 0x14025d176
0x14025d169  41c60100        mov byte ptr [r9], 0
0x14025d16d  49ffc1          inc r9
0x14025d170  4983eb01        sub r11, 1
0x14025d174  75f3            jne 0x14025d169
0x14025d176  4032f6          xor sil, sil
0x14025d179  4532e4          xor r12b, r12b
0x14025d17c  41b808000000    mov r8d, 8
0x14025d182  4088742468      mov byte ptr [rsp + 0x68], sil
0x14025d187  4038b42480000000  cmp byte ptr [rsp + 0x80], sil
0x14025d18f  0f8628070000    jbe 0x14025d8bd
0x14025d195  410fb6c4        movzx eax, r12b
0x14025d199  4c8d0d602edaff  lea r9, [rip - 0x25d1a0]
0x14025d1a0  41ba30000000    mov r10d, 0x30
0x14025d1a6  bac4000000      mov edx, 0xc4
0x14025d1ab  488d3c80        lea rdi, [rax + rax*4]
0x14025d1af  48c1e704        shl rdi, 4
0x14025d1b3  4803fd          add rdi, rbp
0x14025d1b6  448827          mov byte ptr [rdi], r12b
0x14025d1b9  410fb64500      movzx eax, byte ptr [r13]
0x14025d1be  c1e806          shr eax, 6
0x14025d1c1  894704          mov dword ptr [rdi + 4], eax
0x14025d1c4  418a4501        mov al, byte ptr [r13 + 1]
0x14025d1c8  240f            and al, 0xf
0x14025d1ca  884708          mov byte ptr [rdi + 8], al
0x14025d1cd  410fb64d00      movzx ecx, byte ptr [r13]
0x14025d1d2  83e13f          and ecx, 0x3f
0x14025d1d5  83e901          sub ecx, 1
```

---

## `0x140262ec0` (1991B, 507 insns)
- Direct calls: 12  Indirect: 0  Callers: 1

```asm
0x140262ec0  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x140262ec5  4889742418      mov qword ptr [rsp + 0x18], rsi
0x140262eca  48897c2420      mov qword ptr [rsp + 0x20], rdi
0x140262ecf  55              push rbp
0x140262ed0  4154            push r12
0x140262ed2  4155            push r13
0x140262ed4  4156            push r14
0x140262ed6  4157            push r15
0x140262ed8  488d6c24f1      lea rbp, [rsp - 0xf]
0x140262edd  4881ecd0000000  sub rsp, 0xd0
0x140262ee4  4d8bd1          mov r10, r9
0x140262ee7  498bf0          mov rsi, r8
0x140262eea  488bda          mov rbx, rdx
0x140262eed  83f901          cmp ecx, 1
0x140262ef0  0f8f69070000    jg 0x14026365f
0x140262ef6  4c8b4d5f        mov r9, qword ptr [rbp + 0x5f]
0x140262efa  488d15cf420c00  lea rdx, [rip + 0xc42cf]
0x140262f01  4c63c1          movsxd r8, ecx
0x140262f04  8bc6            mov eax, esi
0x140262f06  2bc3            sub eax, ebx
0x140262f08  89442420        mov dword ptr [rsp + 0x20], eax
0x140262f0c  4e8b04c2        mov r8, qword ptr [rdx + r8*8]
0x140262f10  8bd1            mov edx, ecx
0x140262f12  488d0defad0b00  lea rcx, [rip + 0xbadef]
0x140262f19  e822f8ffff      call 0x140262740
0x140262f1e  4b8d040a        lea rax, [r10 + r9]
0x140262f22  483bd8          cmp rbx, rax
0x140262f25  770a            ja 0x140262f31
0x140262f27  4c3bd6          cmp r10, rsi
0x140262f2a  7705            ja 0x140262f31
0x140262f2c  41b701          mov r15b, 1
0x140262f2f  eb03            jmp 0x140262f34
0x140262f31  4532ff          xor r15b, r15b
0x140262f34  4c8b657f        mov r12, qword ptr [rbp + 0x7f]
0x140262f38  488bc6          mov rax, rsi
0x140262f3b  4c8b756f        mov r14, qword ptr [rbp + 0x6f]
0x140262f3f  482bc3          sub rax, rbx
0x140262f42  4d891424        mov qword ptr [r12], r10
0x140262f46  4d89742408      mov qword ptr [r12 + 8], r14
0x140262f4b  4883f80d        cmp rax, 0xd
0x140262f4f  0f8c0a070000    jl 0x14026365f
0x140262f55  48837d6700      cmp qword ptr [rbp + 0x67], 0
0x140262f5a  750a            jne 0x140262f66
0x140262f5c  488b03          mov rax, qword ptr [rbx]
0x140262f5f  4883c308        add rbx, 8
0x140262f63  498902          mov qword ptr [r10], rax
0x140262f66  33ff            xor edi, edi
0x140262f68  c6453f00        mov byte ptr [rbp + 0x3f], 0
0x140262f6c  448bef          mov r13d, edi
0x140262f6f  483bde          cmp rbx, rsi
```

---

## `0x140267480` (1991B, 478 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140267480  48895c2408      mov qword ptr [rsp + 8], rbx
0x140267485  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x14026748a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x14026748f  55              push rbp
0x140267490  56              push rsi
0x140267491  57              push rdi
0x140267492  4154            push r12
0x140267494  4155            push r13
0x140267496  4156            push r14
0x140267498  4157            push r15
0x14026749a  4881ec40010000  sub rsp, 0x140
0x1402674a1  488d6c2460      lea rbp, [rsp + 0x60]
0x1402674a6  4883e5c0        and rbp, 0xffffffffffffffc0
0x1402674aa  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1402674ae  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x1402674b5  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1402674b9  4d8bd9          mov r11, r9
0x1402674bc  488b7928        mov rdi, qword ptr [rcx + 0x28]
0x1402674c0  4c8bb9c8010000  mov r15, qword ptr [rcx + 0x1c8]
0x1402674c7  488d048500000000  lea rax, [rax*4]
0x1402674cf  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x1402674d3  4903c5          add rax, r13
0x1402674d6  660f6f05828c0600  movdqa xmm0, xmmword ptr [rip + 0x68c82]
0x1402674de  48898580000000  mov qword ptr [rbp + 0x80], rax
0x1402674e5  498bc0          mov rax, r8
0x1402674e8  48f7d8          neg rax
0x1402674eb  660f7f4560      movdqa xmmword ptr [rbp + 0x60], xmm0
0x1402674f0  83e007          and eax, 7
0x1402674f3  44895570        mov dword ptr [rbp + 0x70], r10d
0x1402674f7  44895574        mov dword ptr [rbp + 0x74], r10d
0x1402674fb  44895578        mov dword ptr [rbp + 0x78], r10d
0x1402674ff  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140267507  48898590000000  mov qword ptr [rbp + 0x90], rax
0x14026750e  b801000000      mov eax, 1
0x140267513  492bc0          sub rax, r8
0x140267516  83e007          and eax, 7
0x140267519  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140267521  48898598000000  mov qword ptr [rbp + 0x98], rax
0x140267528  b802000000      mov eax, 2
0x14026752d  492bc0          sub rax, r8
0x140267530  83e007          and eax, 7
0x140267533  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x14026753b  488985a0000000  mov qword ptr [rbp + 0xa0], rax
0x140267542  b803000000      mov eax, 3
0x140267547  492bc0          sub rax, r8
0x14026754a  83e007          and eax, 7
0x14026754d  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140267555  488985a8000000  mov qword ptr [rbp + 0xa8], rax
0x14026755c  48c7c0fcffffff  mov rax, 0xfffffffffffffffc
0x140267563  492bc0          sub rax, r8
```

---

## `0x14025f0b4` (1990B, 554 insns)
- Direct calls: 20  Indirect: 0  Callers: 1

```asm
0x14025f0b4  48895c2408      mov qword ptr [rsp + 8], rbx
0x14025f0b9  55              push rbp
0x14025f0ba  56              push rsi
0x14025f0bb  57              push rdi
0x14025f0bc  4154            push r12
0x14025f0be  4155            push r13
0x14025f0c0  4156            push r14
0x14025f0c2  4157            push r15
0x14025f0c4  488bec          mov rbp, rsp
0x14025f0c7  4883ec30        sub rsp, 0x30
0x14025f0cb  4533e4          xor r12d, r12d
0x14025f0ce  4c8d2dcff10100  lea r13, [rip + 0x1f1cf]
0x14025f0d5  458bfc          mov r15d, r12d
0x14025f0d8  488bda          mov rbx, rdx
0x14025f0db  488bf1          mov rsi, rcx
0x14025f0de  41bb03000000    mov r11d, 3
0x14025f0e4  41b800001000    mov r8d, 0x100000
0x14025f0ea  458d53fe        lea r10d, [r11 - 2]
0x14025f0ee  458d4b04        lea r9d, [r11 + 4]
0x14025f0f2  418d53ff        lea edx, [r11 - 1]
0x14025f0f6  450fb67500      movzx r14d, byte ptr [r13]
0x14025f0fb  410fb7fc        movzx edi, r12w
0x14025f0ff  66448965f0      mov word ptr [rbp - 0x10], r12w
0x14025f104  4183fe0f        cmp r14d, 0xf
0x14025f108  0f87f5030000    ja 0x14025f503
0x14025f10e  0f84ca030000    je 0x14025f4de
0x14025f114  453bf1          cmp r14d, r9d
0x14025f117  0f8777010000    ja 0x14025f294
0x14025f11d  0f845d010000    je 0x14025f280
0x14025f123  418bce          mov ecx, r14d
0x14025f126  4585f6          test r14d, r14d
0x14025f129  0f8408010000    je 0x14025f237
0x14025f12f  83e901          sub ecx, 1
0x14025f132  0f84ce000000    je 0x14025f206
0x14025f138  83e901          sub ecx, 1
0x14025f13b  0f84ab000000    je 0x14025f1ec
0x14025f141  83e901          sub ecx, 1
0x14025f144  7468            je 0x14025f1ae
0x14025f146  83e901          sub ecx, 1
0x14025f149  744b            je 0x14025f196
0x14025f14b  83e901          sub ecx, 1
0x14025f14e  7418            je 0x14025f168
0x14025f150  83f901          cmp ecx, 1
0x14025f153  0f85c7040000    jne 0x14025f620
0x14025f159  443923          cmp dword ptr [rbx], r12d
0x14025f15c  418bfc          mov edi, r12d
0x14025f15f  400f95c7        setne dil
0x14025f163  e996040000      jmp 0x14025f5fe
0x14025f168  8b0b            mov ecx, dword ptr [rbx]
0x14025f16a  85c9            test ecx, ecx
```

---

## `0x1402652e0` (1937B, 482 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1402652e0  488bc4          mov rax, rsp
0x1402652e3  48895808        mov qword ptr [rax + 8], rbx
0x1402652e7  4c894820        mov qword ptr [rax + 0x20], r9
0x1402652eb  4c894018        mov qword ptr [rax + 0x18], r8
0x1402652ef  55              push rbp
0x1402652f0  56              push rsi
0x1402652f1  57              push rdi
0x1402652f2  4154            push r12
0x1402652f4  4155            push r13
0x1402652f6  4156            push r14
0x1402652f8  4157            push r15
0x1402652fa  4881eca0010000  sub rsp, 0x1a0
0x140265301  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x140265305  0f2978a8        movaps xmmword ptr [rax - 0x58], xmm7
0x140265309  488d6c2460      lea rbp, [rsp + 0x60]
0x14026530e  4883e5c0        and rbp, 0xffffffffffffffc0
0x140265312  4c8b5918        mov r11, qword ptr [rcx + 0x18]
0x140265316  488b4120        mov rax, qword ptr [rcx + 0x20]
0x14026531a  0f104138        movups xmm0, xmmword ptr [rcx + 0x38]
0x14026531e  4c8b7928        mov r15, qword ptr [rcx + 0x28]
0x140265322  488b99c0010000  mov rbx, qword ptr [rcx + 0x1c0]
0x140265329  488bb9c8010000  mov rdi, qword ptr [rcx + 0x1c8]
0x140265330  498d0483        lea rax, [r11 + rax*4]
0x140265334  0f104948        movups xmm1, xmmword ptr [rcx + 0x48]
0x140265338  48898510010000  mov qword ptr [rbp + 0x110], rax
0x14026533f  488b4130        mov rax, qword ptr [rcx + 0x30]
0x140265343  0f105158        movups xmm2, xmmword ptr [rcx + 0x58]
0x140265347  4c8d341f        lea r14, [rdi + rbx]
0x14026534b  4c895d18        mov qword ptr [rbp + 0x18], r11
0x14026534f  0f105968        movups xmm3, xmmword ptr [rcx + 0x68]
0x140265353  4d8d2487        lea r12, [r15 + rax*4]
0x140265357  4c897510        mov qword ptr [rbp + 0x10], r14
0x14026535b  0f106178        movups xmm4, xmmword ptr [rcx + 0x78]
0x14026535f  0f10a988000000  movups xmm5, xmmword ptr [rcx + 0x88]
0x140265366  0f10b198000000  movups xmm6, xmmword ptr [rcx + 0x98]
0x14026536d  0f10b9a8000000  movups xmm7, xmmword ptr [rcx + 0xa8]
0x140265374  0f114530        movups xmmword ptr [rbp + 0x30], xmm0
0x140265378  66480f7ec1      movq rcx, xmm0
0x14026537d  0f114d40        movups xmmword ptr [rbp + 0x40], xmm1
0x140265381  0f115550        movups xmmword ptr [rbp + 0x50], xmm2
0x140265385  0f115d60        movups xmmword ptr [rbp + 0x60], xmm3
0x140265389  0fb601          movzx eax, byte ptr [rcx]
0x14026538c  48ffc1          inc rcx
0x14026538f  48894d30        mov qword ptr [rbp + 0x30], rcx
0x140265393  488b4d38        mov rcx, qword ptr [rbp + 0x38]
0x140265397  884500          mov byte ptr [rbp], al
0x14026539a  0f116570        movups xmmword ptr [rbp + 0x70], xmm4
0x14026539e  0f11ad80000000  movups xmmword ptr [rbp + 0x80], xmm5
0x1402653a5  0fb601          movzx eax, byte ptr [rcx]
0x1402653a8  48ffc1          inc rcx
```

---

## `0x14012f92a` (1917B, 430 insns)
- Direct calls: 6  Indirect: 14  Callers: 0

```asm
0x14012f92a  4157            push r15
0x14012f92c  4156            push r14
0x14012f92e  4155            push r13
0x14012f930  4154            push r12
0x14012f932  56              push rsi
0x14012f933  57              push rdi
0x14012f934  55              push rbp
0x14012f935  53              push rbx
0x14012f936  4881ec38010000  sub rsp, 0x138
0x14012f93d  4d89cf          mov r15, r9
0x14012f940  4989ce          mov r14, rcx
0x14012f943  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14012f94d  4c0fafc8        imul r9, rax
0x14012f951  4d89cd          mov r13, r9
0x14012f954  49c1ed20        shr r13, 0x20
0x14012f958  4c89c9          mov rcx, r9
0x14012f95b  48c1e93c        shr rcx, 0x3c
0x14012f95f  49d3ed          shr r13, cl
0x14012f962  48be9f643237364f5500  movabs rsi, 0x554f363732649f
0x14012f96c  4d31cd          xor r13, r9
0x14012f96f  4c0fafe8        imul r13, rax
0x14012f973  4d31fd          xor r13, r15
0x14012f976  488d842430010000  lea rax, [rsp + 0x130]
0x14012f97e  488950d0        mov qword ptr [rax - 0x30], rdx
0x14012f982  448900          mov dword ptr [rax], r8d
0x14012f985  488d9c2408010000  lea rbx, [rsp + 0x108]
0x14012f98d  48b902fa1d501af458ed  movabs rcx, 0xed58f41a501dfa02
0x14012f997  490fafcd        imul rcx, r13
0x14012f99b  48bfb07f1b99ddd1656c  movabs rdi, 0x6c65d1dd991b7fb0
0x14012f9a5  4c31ff          xor rdi, r15
0x14012f9a8  4831cf          xor rdi, rcx
0x14012f9ab  490faff5        imul rsi, r13
0x14012f9af  4c8b154a651e00  mov r10, qword ptr [rip + 0x1e654a]
0x14012f9b6  4929f2          sub r10, rsi
0x14012f9b9  4889442420      mov qword ptr [rsp + 0x20], rax
0x14012f9be  31ed            xor ebp, ebp
0x14012f9c0  4c8d8c2400010000  lea r9, [rsp + 0x100]
0x14012f9c8  4889d9          mov rcx, rbx
0x14012f9cb  31d2            xor edx, edx
0x14012f9cd  4989f8          mov r8, rdi
0x14012f9d0  41ffd2          call r10
0x14012f9d3  84c0            test al, al
0x14012f9d5  0f847e010000    je 0x14012fb59
0x14012f9db  4c89742440      mov qword ptr [rsp + 0x40], r14
0x14012f9e0  488b842410010000  mov rax, qword ptr [rsp + 0x110]
0x14012f9e8  4c8da424d0000000  lea r12, [rsp + 0xd0]
0x14012f9f0  49894424f8      mov qword ptr [r12 - 8], rax
0x14012f9f5  48b89e8069bcd72f760a  movabs rax, 0xa762fd7bc69809e
0x14012f9ff  490fafc5        imul rax, r13
0x14012fa03  49beae6b35d576391fbb  movabs r14, 0xbb1f3976d5356bae
```

---

## `0x140261fe0` (1880B, 450 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140261fe0  3636363636363636363648895c2408  mov qword ptr ss:[rsp + 8], rbx
0x140261fef  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x140261ff4  4c89442418      mov qword ptr [rsp + 0x18], r8
0x140261ff9  55              push rbp
0x140261ffa  56              push rsi
0x140261ffb  57              push rdi
0x140261ffc  4154            push r12
0x140261ffe  4155            push r13
0x140262000  4156            push r14
0x140262002  4157            push r15
0x140262004  4881ec30020000  sub rsp, 0x230
0x14026200b  488d6c2440      lea rbp, [rsp + 0x40]
0x140262010  4883e5e0        and rbp, 0xffffffffffffffe0
0x140262014  488bda          mov rbx, rdx
0x140262017  4d8bd1          mov r10, r9
0x14026201a  498bd1          mov rdx, r9
0x14026201d  492bd0          sub rdx, r8
0x140262020  4883fa10        cmp rdx, 0x10
0x140262024  0f8cf1060000    jl 0x14026271b
0x14026202a  488b4110        mov rax, qword ptr [rcx + 0x10]
0x14026202e  48c7c6f8ffffff  mov rsi, 0xfffffffffffffff8
0x140262035  4c8b4118        mov r8, qword ptr [rcx + 0x18]
0x140262039  4c8be8          mov r13, rax
0x14026203c  4c8b7930        mov r15, qword ptr [rcx + 0x30]
0x140262040  4c8b7120        mov r14, qword ptr [rcx + 0x20]
0x140262044  4c8b4928        mov r9, qword ptr [rcx + 0x28]
0x140262048  488b7940        mov rdi, qword ptr [rcx + 0x40]
0x14026204c  48894550        mov qword ptr [rbp + 0x50], rax
0x140262050  48894548        mov qword ptr [rbp + 0x48], rax
0x140262054  488b4138        mov rax, qword ptr [rcx + 0x38]
0x140262058  4903c7          add rax, r15
0x14026205b  4c894558        mov qword ptr [rbp + 0x58], r8
0x14026205f  4c8b4148        mov r8, qword ptr [rcx + 0x48]
0x140262063  897530          mov dword ptr [rbp + 0x30], esi
0x140262066  897534          mov dword ptr [rbp + 0x34], esi
0x140262069  897538          mov dword ptr [rbp + 0x38], esi
0x14026206c  48894540        mov qword ptr [rbp + 0x40], rax
0x140262070  4881fa50010000  cmp rdx, 0x150
0x140262077  7c0f            jl 0x140262088
0x140262079  498d82b0feffff  lea rax, [r10 - 0x150]
0x140262080  4889842480020000  mov qword ptr [rsp + 0x280], rax
0x140262088  4b8d048e        lea rax, [r14 + r9*4]
0x14026208c  4d8d2438        lea r12, [r8 + rdi]
0x140262090  c70003000000    mov dword ptr [rax], 3
0x140262096  48894508        mov qword ptr [rbp + 8], rax
0x14026209a  488d8d28010000  lea rcx, [rbp + 0x128]
0x1402620a1  c7400403000000  mov dword ptr [rax + 4], 3
0x1402620a8  498bd4          mov rdx, r12
0x1402620ab  c7400803000000  mov dword ptr [rax + 8], 3
0x1402620b2  c7400c03000000  mov dword ptr [rax + 0xc], 3
```

---

## `0x140243e06` (1848B, 588 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x140243e06  4157            push r15
0x140243e08  4156            push r14
0x140243e0a  4155            push r13
0x140243e0c  4154            push r12
0x140243e0e  56              push rsi
0x140243e0f  57              push rdi
0x140243e10  55              push rbp
0x140243e11  53              push rbx
0x140243e12  4881ecb0000000  sub rsp, 0xb0
0x140243e19  4889c8          mov rax, rcx
0x140243e1c  49b9cd8c55edd7af51ff  movabs r9, 0xff51afd7ed558ccd
0x140243e26  4989ca          mov r10, rcx
0x140243e29  4d0fafd1        imul r10, r9
0x140243e2d  4d89d3          mov r11, r10
0x140243e30  49c1eb20        shr r11, 0x20
0x140243e34  4c89d1          mov rcx, r10
0x140243e37  48c1e93c        shr rcx, 0x3c
0x140243e3b  49d3eb          shr r11, cl
0x140243e3e  4d31d3          xor r11, r10
0x140243e41  4d0fafd9        imul r11, r9
0x140243e45  4931c3          xor r11, rax
0x140243e48  48899424a8000000  mov qword ptr [rsp + 0xa8], rdx
0x140243e50  8b0a            mov ecx, dword ptr [rdx]
0x140243e52  48898c24a0000000  mov qword ptr [rsp + 0xa0], rcx
0x140243e5a  448b5204        mov r10d, dword ptr [rdx + 4]
0x140243e5e  448b4a08        mov r9d, dword ptr [rdx + 8]
0x140243e62  8b420c          mov eax, dword ptr [rdx + 0xc]
0x140243e65  4189c7          mov r15d, eax
0x140243e68  4531cf          xor r15d, r9d
0x140243e6b  4521d7          and r15d, r10d
0x140243e6e  4131c7          xor r15d, eax
0x140243e71  4889c6          mov rsi, rax
0x140243e74  4889842498000000  mov qword ptr [rsp + 0x98], rax
0x140243e7c  418b00          mov eax, dword ptr [r8]
0x140243e7f  4889442438      mov qword ptr [rsp + 0x38], rax
0x140243e84  418b5804        mov ebx, dword ptr [r8 + 4]
0x140243e88  48895c2470      mov qword ptr [rsp + 0x70], rbx
0x140243e8d  01c8            add eax, ecx
0x140243e8f  4101c7          add r15d, eax
0x140243e92  438d049b        lea eax, [r11 + r11*4]
0x140243e96  418d0c83        lea ecx, [r11 + rax*4]
0x140243e9a  83f113          xor ecx, 0x13
0x140243e9d  89cd            mov ebp, ecx
0x140243e9f  41d3c7          rol r15d, cl
0x140243ea2  4489ca          mov edx, r9d
0x140243ea5  4431d2          xor edx, r10d
0x140243ea8  4421fa          and edx, r15d
0x140243eab  4431ca          xor edx, r9d
0x140243eae  4c89cf          mov rdi, r9
0x140243eb1  4c898c2490000000  mov qword ptr [rsp + 0x90], r9
```

---

## `0x140266d80` (1762B, 439 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140266d80  48895c2408      mov qword ptr [rsp + 8], rbx
0x140266d85  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x140266d8a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x140266d8f  55              push rbp
0x140266d90  56              push rsi
0x140266d91  57              push rdi
0x140266d92  4154            push r12
0x140266d94  4155            push r13
0x140266d96  4156            push r14
0x140266d98  4157            push r15
0x140266d9a  4881ecf0000000  sub rsp, 0xf0
0x140266da1  488d6c2460      lea rbp, [rsp + 0x60]
0x140266da6  4883e5c0        and rbp, 0xffffffffffffffc0
0x140266daa  488b4120        mov rax, qword ptr [rcx + 0x20]
0x140266dae  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x140266db5  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x140266db9  4d8bd9          mov r11, r9
0x140266dbc  4c8b7128        mov r14, qword ptr [rcx + 0x28]
0x140266dc0  4d8bc8          mov r9, r8
0x140266dc3  660f6f0595930600  movdqa xmm0, xmmword ptr [rip + 0x69395]
0x140266dcb  488d048500000000  lea rax, [rax*4]
0x140266dd3  4c8ba1c8010000  mov r12, qword ptr [rcx + 0x1c8]
0x140266dda  4903c5          add rax, r13
0x140266ddd  660f7f4520      movdqa xmmword ptr [rbp + 0x20], xmm0
0x140266de2  48894540        mov qword ptr [rbp + 0x40], rax
0x140266de6  498bc0          mov rax, r8
0x140266de9  48f7d8          neg rax
0x140266dec  44895530        mov dword ptr [rbp + 0x30], r10d
0x140266df0  83e007          and eax, 7
0x140266df3  44895534        mov dword ptr [rbp + 0x34], r10d
0x140266df7  44895538        mov dword ptr [rbp + 0x38], r10d
0x140266dfb  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140266e03  48894550        mov qword ptr [rbp + 0x50], rax
0x140266e07  b801000000      mov eax, 1
0x140266e0c  492bc0          sub rax, r8
0x140266e0f  83e007          and eax, 7
0x140266e12  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140266e1a  48894558        mov qword ptr [rbp + 0x58], rax
0x140266e1e  b802000000      mov eax, 2
0x140266e23  492bc0          sub rax, r8
0x140266e26  83e007          and eax, 7
0x140266e29  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140266e31  48894560        mov qword ptr [rbp + 0x60], rax
0x140266e35  b803000000      mov eax, 3
0x140266e3a  492bc0          sub rax, r8
0x140266e3d  83e007          and eax, 7
0x140266e40  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x140266e48  48894568        mov qword ptr [rbp + 0x68], rax
0x140266e4c  48c7c0fcffffff  mov rax, 0xfffffffffffffffc
0x140266e53  492bc0          sub rax, r8
```

---

## `0x140270600` (1746B, 454 insns)
- Direct calls: 12  Indirect: 0  Callers: 1

```asm
0x140270600  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x140270605  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x14027060a  55              push rbp
0x14027060b  56              push rsi
0x14027060c  57              push rdi
0x14027060d  4154            push r12
0x14027060f  4155            push r13
0x140270611  4156            push r14
0x140270613  4157            push r15
0x140270615  488d6c24f9      lea rbp, [rsp - 7]
0x14027061a  4881ec90000000  sub rsp, 0x90
0x140270621  4d8bd1          mov r10, r9
0x140270624  498bf8          mov rdi, r8
0x140270627  488bda          mov rbx, rdx
0x14027062a  83f901          cmp ecx, 1
0x14027062d  0f8f7d060000    jg 0x140270cb0
0x140270633  4c8b6567        mov r12, qword ptr [rbp + 0x67]
0x140270637  488d15926b0b00  lea rdx, [rip + 0xb6b92]
0x14027063e  4c63c1          movsxd r8, ecx
0x140270641  8bc7            mov eax, edi
0x140270643  2bc3            sub eax, ebx
0x140270645  4d8bcc          mov r9, r12
0x140270648  89442420        mov dword ptr [rsp + 0x20], eax
0x14027064c  4e8b04c2        mov r8, qword ptr [rdx + r8*8]
0x140270650  8bd1            mov edx, ecx
0x140270652  488d0dd7d60a00  lea rcx, [rip + 0xad6d7]
0x140270659  e8e220ffff      call 0x140262740
0x14027065e  4b8d0422        lea rax, [r10 + r12]
0x140270662  483bd8          cmp rbx, rax
0x140270665  770a            ja 0x140270671
0x140270667  4c3bd7          cmp r10, rdi
0x14027066a  7705            ja 0x140270671
0x14027066c  40b601          mov sil, 1
0x14027066f  eb03            jmp 0x140270674
0x140270671  4032f6          xor sil, sil
0x140270674  3e3e488bc7      mov rax, rdi
0x140270679  40887547        mov byte ptr [rbp + 0x47], sil
0x14027067d  482bc3          sub rax, rbx
0x140270680  4883f80a        cmp rax, 0xa
0x140270684  0f8c1c060000    jl 0x140270ca6
0x14027068a  48837d6f00      cmp qword ptr [rbp + 0x6f], 0
0x14027068f  750a            jne 0x14027069b
0x140270691  488b03          mov rax, qword ptr [rbx]
0x140270694  4883c308        add rbx, 8
0x140270698  498902          mov qword ptr [r10], rax
0x14027069b  4c8b7577        mov r14, qword ptr [rbp + 0x77]
0x14027069f  4c8d4dff        lea r9, [rbp - 1]
0x1402706a3  4c8b6d7f        mov r13, qword ptr [rbp + 0x7f]
0x1402706a7  488d4df7        lea rcx, [rbp - 9]
0x1402706ab  4c896c2438      mov qword ptr [rsp + 0x38], r13
```

---

## `0x140274d40` (1731B, 431 insns)
- Direct calls: 10  Indirect: 0  Callers: 2

```asm
0x140274d40  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x140274d45  4c89442418      mov qword ptr [rsp + 0x18], r8
0x140274d4a  4889542410      mov qword ptr [rsp + 0x10], rdx
0x140274d4f  48894c2408      mov qword ptr [rsp + 8], rcx
0x140274d54  55              push rbp
0x140274d55  53              push rbx
0x140274d56  56              push rsi
0x140274d57  57              push rdi
0x140274d58  4154            push r12
0x140274d5a  4155            push r13
0x140274d5c  4156            push r14
0x140274d5e  4157            push r15
0x140274d60  488dac2488f7ffff  lea rbp, [rsp - 0x878]
0x140274d68  4881ec78090000  sub rsp, 0x978
0x140274d6f  4c8bf9          mov r15, rcx
0x140274d72  483bca          cmp rcx, rdx
0x140274d75  720f            jb 0x140274d86
0x140274d77  3e3e80bd1809000000  cmp byte ptr ds:[rbp + 0x918], 0
0x140274d80  0f8464060000    je 0x1402753ea
0x140274d86  48638d20090000  movsxd rcx, dword ptr [rbp + 0x920]
0x140274d8d  488bc2          mov rax, rdx
0x140274d90  492bc7          sub rax, r15
0x140274d93  483bc8          cmp rcx, rax
0x140274d96  0f8f40060000    jg 0x1402753dc
0x140274d9c  3e3e3e3e4533d2  xor r10d, r10d
0x140274da3  498d4740        lea rax, [r15 + 0x40]
0x140274da7  4c8be2          mov r12, rdx
0x140274daa  4c89542438      mov qword ptr [rsp + 0x38], r10
0x140274daf  4c2be1          sub r12, rcx
0x140274db2  4488542430      mov byte ptr [rsp + 0x30], r10b
0x140274db7  458bda          mov r11d, r10d
0x140274dba  498bf7          mov rsi, r15
0x140274dbd  4d8bf4          mov r14, r12
0x140274dc0  4c3be0          cmp r12, rax
0x140274dc3  7752            ja 0x140274e17
0x140274dc5  c644243001      mov byte ptr [rsp + 0x30], 1
0x140274dca  4d3be7          cmp r12, r15
0x140274dcd  0f8209060000    jb 0x1402753dc
0x140274dd3  bb30000000      mov ebx, 0x30
0x140274dd8  498bfc          mov rdi, r12
0x140274ddb  492bff          sub rdi, r15
0x140274dde  41b8a0000000    mov r8d, 0xa0
0x140274de4  483bcb          cmp rcx, rbx
0x140274de7  480f4cd9        cmovl rbx, rcx
0x140274deb  33d2            xor edx, edx
0x140274ded  488d4db0        lea rcx, [rbp - 0x50]
0x140274df1  e80a740000      call 0x14027c200
0x140274df6  4c8d043b        lea r8, [rbx + rdi]
0x140274dfa  498bd7          mov rdx, r15
0x140274dfd  488d4de0        lea rcx, [rbp - 0x20]
```

---

## `0x140261940` (1665B, 410 insns)
- Direct calls: 3  Indirect: 0  Callers: 1

```asm
0x140261940  3636363648895c2408  mov qword ptr ss:[rsp + 8], rbx
0x140261949  4889742410      mov qword ptr [rsp + 0x10], rsi
0x14026194e  48897c2418      mov qword ptr [rsp + 0x18], rdi
0x140261953  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x140261958  55              push rbp
0x140261959  4154            push r12
0x14026195b  4155            push r13
0x14026195d  4156            push r14
0x14026195f  4157            push r15
0x140261961  4881ec30020000  sub rsp, 0x230
0x140261968  488d6c2440      lea rbp, [rsp + 0x40]
0x14026196d  4883e5e0        and rbp, 0xffffffffffffffe0
0x140261971  488bda          mov rbx, rdx
0x140261974  4d8bd1          mov r10, r9
0x140261977  498bd1          mov rdx, r9
0x14026197a  4d8be0          mov r12, r8
0x14026197d  492bd0          sub rdx, r8
0x140261980  4883fa10        cmp rdx, 0x10
0x140261984  0f8c13060000    jl 0x140261f9d
0x14026198a  488b4110        mov rax, qword ptr [rcx + 0x10]
0x14026198e  4c8b4118        mov r8, qword ptr [rcx + 0x18]
0x140261992  4c8b7130        mov r14, qword ptr [rcx + 0x30]
0x140261996  488b7120        mov rsi, qword ptr [rcx + 0x20]
0x14026199a  4c8b4928        mov r9, qword ptr [rcx + 0x28]
0x14026199e  488b7940        mov rdi, qword ptr [rcx + 0x40]
0x1402619a2  48894550        mov qword ptr [rbp + 0x50], rax
0x1402619a6  48894500        mov qword ptr [rbp], rax
0x1402619aa  488b4138        mov rax, qword ptr [rcx + 0x38]
0x1402619ae  4903c6          add rax, r14
0x1402619b1  4c894558        mov qword ptr [rbp + 0x58], r8
0x1402619b5  4c8b4148        mov r8, qword ptr [rcx + 0x48]
0x1402619b9  c74530f8ffffff  mov dword ptr [rbp + 0x30], 0xfffffff8
0x1402619c0  c74534f8ffffff  mov dword ptr [rbp + 0x34], 0xfffffff8
0x1402619c7  c74538f8ffffff  mov dword ptr [rbp + 0x38], 0xfffffff8
0x1402619ce  48894548        mov qword ptr [rbp + 0x48], rax
0x1402619d2  4881fa50010000  cmp rdx, 0x150
0x1402619d9  7c07            jl 0x1402619e2
0x1402619db  4d8da2b0feffff  lea r12, [r10 - 0x150]
0x1402619e2  4a8d048e        lea rax, [rsi + r9*4]
0x1402619e6  4d8d2c38        lea r13, [r8 + rdi]
0x1402619ea  c70003000000    mov dword ptr [rax], 3
0x1402619f0  48894508        mov qword ptr [rbp + 8], rax
0x1402619f4  488d8d28010000  lea rcx, [rbp + 0x128]
0x1402619fb  c7400403000000  mov dword ptr [rax + 4], 3
0x140261a02  4d8bfd          mov r15, r13
0x140261a05  c7400803000000  mov dword ptr [rax + 8], 3
0x140261a0c  c7400c03000000  mov dword ptr [rax + 0xc], 3
0x140261a13  c7401003000000  mov dword ptr [rax + 0x10], 3
0x140261a1a  c7401403000000  mov dword ptr [rax + 0x14], 3
0x140261a21  c7401803000000  mov dword ptr [rax + 0x18], 3
```

---

## `0x14025dd60` (1661B, 414 insns)
- Direct calls: 0  Indirect: 0  Callers: 1

```asm
0x14025dd60  48895c2408      mov qword ptr [rsp + 8], rbx
0x14025dd65  4889742410      mov qword ptr [rsp + 0x10], rsi
0x14025dd6a  48897c2418      mov qword ptr [rsp + 0x18], rdi
0x14025dd6f  4c8bd1          mov r10, rcx
0x14025dd72  498bd8          mov rbx, r8
0x14025dd75  8b4a0c          mov ecx, dword ptr [rdx + 0xc]
0x14025dd78  4c8bca          mov r9, rdx
0x14025dd7b  83e902          sub ecx, 2
0x14025dd7e  0f8430060000    je 0x14025e3b4
0x14025dd84  83e901          sub ecx, 1
0x14025dd87  0f84f0050000    je 0x14025e37d
0x14025dd8d  83e901          sub ecx, 1
0x14025dd90  0f8446030000    je 0x14025e0dc
0x14025dd96  83f901          cmp ecx, 1
0x14025dd99  0f852e060000    jne 0x14025e3cd
0x14025dd9f  66c742380002    mov word ptr [rdx + 0x38], 0x200
0x14025dda5  8d710a          lea esi, [rcx + 0xa]
0x14025dda8  458a400f        mov r8b, byte ptr [r8 + 0xf]
0x14025ddac  8d7903          lea edi, [rcx + 3]
0x14025ddaf  41c0e807        shr r8b, 7
0x14025ddb3  448d5902        lea r11d, [rcx + 2]
0x14025ddb7  4584c0          test r8b, r8b
0x14025ddba  753c            jne 0x14025ddf8
0x14025ddbc  f6431007        test byte ptr [rbx + 0x10], 7
0x14025ddc0  7436            je 0x14025ddf8
0x14025ddc2  884a44          mov byte ptr [rdx + 0x44], cl
0x14025ddc5  0fb64b10        movzx ecx, byte ptr [rbx + 0x10]
0x14025ddc9  83e107          and ecx, 7
0x14025ddcc  83e901          sub ecx, 1
0x14025ddcf  7420            je 0x14025ddf1
0x14025ddd1  83e901          sub ecx, 1
0x14025ddd4  7416            je 0x14025ddec
0x14025ddd6  41b002          mov r8b, 2
0x14025ddd9  83f901          cmp ecx, 1
0x14025dddc  7405            je 0x14025dde3
0x14025ddde  897248          mov dword ptr [rdx + 0x48], esi
0x14025dde1  eb15            jmp 0x14025ddf8
0x14025dde3  c742480a000000  mov dword ptr [rdx + 0x48], 0xa
0x14025ddea  eb0c            jmp 0x14025ddf8
0x14025ddec  897a48          mov dword ptr [rdx + 0x48], edi
0x14025ddef  eb04            jmp 0x14025ddf5
0x14025ddf1  44895a48        mov dword ptr [rdx + 0x48], r11d
0x14025ddf5  41b001          mov r8b, 1
0x14025ddf8  0fb64b0f        movzx ecx, byte ptr [rbx + 0xf]
0x14025ddfc  b810000000      mov eax, 0x10
0x14025de01  83e11f          and ecx, 0x1f
0x14025de04  3bc8            cmp ecx, eax
0x14025de06  0f8790000000    ja 0x14025de9c
0x14025de0c  746b            je 0x14025de79
0x14025de0e  3bce            cmp ecx, esi
```

---

## `0x140264240` (1648B, 403 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140264240  48895c2408      mov qword ptr [rsp + 8], rbx
0x140264245  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x14026424a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x14026424f  55              push rbp
0x140264250  56              push rsi
0x140264251  57              push rdi
0x140264252  4154            push r12
0x140264254  4155            push r13
0x140264256  4156            push r14
0x140264258  4157            push r15
0x14026425a  4881ece0000000  sub rsp, 0xe0
0x140264261  488d6c2460      lea rbp, [rsp + 0x60]
0x140264266  4883e5c0        and rbp, 0xffffffffffffffc0
0x14026426a  488b4120        mov rax, qword ptr [rcx + 0x20]
0x14026426e  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x140264275  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x140264279  498bd9          mov rbx, r9
0x14026427c  488bb1c0010000  mov rsi, qword ptr [rcx + 0x1c0]
0x140264283  4c8bb1c8010000  mov r14, qword ptr [rcx + 0x1c8]
0x14026428a  4c8b7928        mov r15, qword ptr [rcx + 0x28]
0x14026428e  488d048500000000  lea rax, [rax*4]
0x140264296  4c8b5940        mov r11, qword ptr [rcx + 0x40]
0x14026429a  4903c5          add rax, r13
0x14026429d  660f6f05bbbe0600  movdqa xmm0, xmmword ptr [rip + 0x6bebb]
0x1402642a5  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x1402642a9  48894510        mov qword ptr [rbp + 0x10], rax
0x1402642ad  498d0436        lea rax, [r14 + rsi]
0x1402642b1  48894508        mov qword ptr [rbp + 8], rax
0x1402642b5  488b4130        mov rax, qword ptr [rcx + 0x30]
0x1402642b9  4c895d00        mov qword ptr [rbp], r11
0x1402642bd  660f7f4560      movdqa xmmword ptr [rbp + 0x60], xmm0
0x1402642c2  44895570        mov dword ptr [rbp + 0x70], r10d
0x1402642c6  4d8d2487        lea r12, [r15 + rax*4]
0x1402642ca  44895574        mov dword ptr [rbp + 0x74], r10d
0x1402642ce  488bc3          mov rax, rbx
0x1402642d1  44895578        mov dword ptr [rbp + 0x78], r10d
0x1402642d5  492bc0          sub rax, r8
0x1402642d8  4883f810        cmp rax, 0x10
0x1402642dc  7c0c            jl 0x1402642ea
0x1402642de  4c8d43f0        lea r8, [rbx - 0x10]
0x1402642e2  4c89842430010000  mov qword ptr [rsp + 0x130], r8
0x1402642ea  498bc8          mov rcx, r8
0x1402642ed  498bde          mov rbx, r14
0x1402642f0  482bca          sub rcx, rdx
0x1402642f3  48c1f906        sar rcx, 6
0x1402642f7  493bce          cmp rcx, r14
0x1402642fa  480f4ed9        cmovle rbx, rcx
0x1402642fe  4803de          add rbx, rsi
0x140264301  483bf3          cmp rsi, rbx
0x140264304  0f8392020000    jae 0x14026459c
```

---

## `0x1401b2045` (1598B, 440 insns)
- Direct calls: 21  Indirect: 5  Callers: 0

```asm
0x1401b2045  4157            push r15
0x1401b2047  4156            push r14
0x1401b2049  4155            push r13
0x1401b204b  4154            push r12
0x1401b204d  56              push rsi
0x1401b204e  57              push rdi
0x1401b204f  55              push rbp
0x1401b2050  53              push rbx
0x1401b2051  4881ec48010000  sub rsp, 0x148
0x1401b2058  4d89c7          mov r15, r8
0x1401b205b  4889542440      mov qword ptr [rsp + 0x40], rdx
0x1401b2060  4889cf          mov rdi, rcx
0x1401b2063  49bbcf1b38a9bcf8fcb9  movabs r11, 0xb9fcf8bca9381bcf
0x1401b206d  49be59d5fb91be68f7ae  movabs r14, 0xaef768be91fbd559
0x1401b2077  48b8a214864fdfc03a58  movabs rax, 0x583ac0df4f8614a2
0x1401b2081  48bab4d811e8e073d523  movabs rdx, 0x23d573e0e811d8b4
0x1401b208b  49b8cd8c55edd7af51ff  movabs r8, 0xff51afd7ed558ccd
0x1401b2095  4d89fa          mov r10, r15
0x1401b2098  4d0fafd0        imul r10, r8
0x1401b209c  4d89d5          mov r13, r10
0x1401b209f  49c1ed20        shr r13, 0x20
0x1401b20a3  4c89d1          mov rcx, r10
0x1401b20a6  48c1e93c        shr rcx, 0x3c
0x1401b20aa  49d3ed          shr r13, cl
0x1401b20ad  49bc9f1c2f51ecb1ec10  movabs r12, 0x10ecb1ec512f1c9f
0x1401b20b7  4d31d5          xor r13, r10
0x1401b20ba  4d0fafe8        imul r13, r8
0x1401b20be  4d31fd          xor r13, r15
0x1401b20c1  4889fb          mov rbx, rdi
0x1401b20c4  4c29cb          sub rbx, r9
0x1401b20c7  416bcd52        imul ecx, r13d, 0x52
0x1401b20cb  80f1f5          xor cl, 0xf5
0x1401b20ce  48d3fb          sar rbx, cl
0x1401b20d1  48c1e308        shl rbx, 8
0x1401b20d5  4c01cb          add rbx, r9
0x1401b20d8  488daf00ffffff  lea rbp, [rdi - 0x100]
0x1401b20df  4889ee          mov rsi, rbp
0x1401b20e2  4c29ce          sub rsi, r9
0x1401b20e5  416bcd74        imul ecx, r13d, 0x74
0x1401b20e9  80f150          xor cl, 0x50
0x1401b20ec  48d3fe          sar rsi, cl
0x1401b20ef  48b96012f16bc6debe1d  movabs rcx, 0x1dbedec66bf11260
0x1401b20f9  490fafcd        imul rcx, r13
0x1401b20fd  49b86869fdaa64919be3  movabs r8, 0xe39b9164aafd6968
0x1401b2107  4931c8          xor r8, rcx
0x1401b210a  4c39c6          cmp rsi, r8
0x1401b210d  4c894c2430      mov qword ptr [rsp + 0x30], r9
0x1401b2112  48897c2428      mov qword ptr [rsp + 0x28], rdi
0x1401b2117  0f8eba000000    jle 0x1401b21d7
0x1401b211d  4d0faff5        imul r14, r13
```

---

## `0x14027248b` (1598B, 349 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x14027248b  0f2970e8        movaps xmmword ptr [rax - 0x18], xmm6
0x14027248f  488bc1          mov rax, rcx
0x140272492  660f6ec3        movd xmm0, ebx
0x140272496  4883e0f0        and rax, 0xfffffffffffffff0
0x14027249a  660f70c000      pshufd xmm0, xmm0, 0
0x14027249f  66440ffec0      paddd xmm8, xmm0
0x1402724a4  66440ffac8      psubd xmm9, xmm0
0x1402724a9  483bc1          cmp rax, rcx
0x1402724ac  0f85ea020000    jne 0x14027279c
0x1402724b2  4881fa80010000  cmp rdx, 0x180
0x1402724b9  0f8275010000    jb 0x140272634
0x1402724bf  498bc0          mov rax, r8
0x1402724c2  48f7e3          mul rbx
0x1402724c5  48c1ea08        shr rdx, 8
0x1402724c9  4869c280feffff  imul rax, rdx, -0x180
0x1402724d0  4803d8          add rbx, rax
0x1402724d3  b908000000      mov ecx, 8
0x1402724d8  0f1f840000000000  nop dword ptr [rax + rax]
0x1402724e0  3e3e3ef20f7007b1  pshuflw xmm0, xmmword ptr ds:[rdi], 0xb1
0x1402724e8  f30f70f0b1      pshufhw xmm6, xmm0, 0xb1
0x1402724ed  f20f704710b1    pshuflw xmm0, xmmword ptr [rdi + 0x10], 0xb1
0x1402724f3  660f6fee        movdqa xmm5, xmm6
0x1402724f7  f30f70e0b1      pshufhw xmm4, xmm0, 0xb1
0x1402724fc  f20f704720b1    pshuflw xmm0, xmmword ptr [rdi + 0x20], 0xb1
0x140272502  660f6fd4        movdqa xmm2, xmm4
0x140272506  f30f70d8b1      pshufhw xmm3, xmm0, 0xb1
0x14027250b  4883c730        add rdi, 0x30
0x14027250f  660f71d508      psrlw xmm5, 8
0x140272514  660f6fcb        movdqa xmm1, xmm3
0x140272518  660f71d108      psrlw xmm1, 8
0x14027251d  660f71f308      psllw xmm3, 8
0x140272522  660f71f608      psllw xmm6, 8
0x140272527  0f56d9          orps xmm3, xmm1
0x14027252a  660f71d208      psrlw xmm2, 8
0x14027252f  66440ffecb      paddd xmm9, xmm3
0x140272534  660f71f408      psllw xmm4, 8
0x140272539  66410f6fc1      movdqa xmm0, xmm9
0x14027253e  660f72d01c      psrld xmm0, 0x1c
0x140272543  66410f6fc9      movdqa xmm1, xmm9
0x140272548  660f72f104      pslld xmm1, 4
0x14027254d  0f56f5          orps xmm6, xmm5
0x140272550  0f56c8          orps xmm1, xmm0
0x140272553  66440ffec6      paddd xmm8, xmm6
0x140272558  66450ffac1      psubd xmm8, xmm9
0x14027255d  0f56e2          orps xmm4, xmm2
0x140272560  440f57c1        xorps xmm8, xmm1
0x140272564  660ffefc        paddd xmm7, xmm4
0x140272568  66440ffecf      paddd xmm9, xmm7
0x14027256d  66410ffaf8      psubd xmm7, xmm8
0x140272572  66410f6fc0      movdqa xmm0, xmm8
```

---

## `0x140266760` (1549B, 396 insns)
- Direct calls: 3  Indirect: 0  Callers: 1

```asm
0x140266760  48895c2408      mov qword ptr [rsp + 8], rbx
0x140266765  4889742410      mov qword ptr [rsp + 0x10], rsi
0x14026676a  48897c2418      mov qword ptr [rsp + 0x18], rdi
0x14026676f  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x140266774  55              push rbp
0x140266775  4154            push r12
0x140266777  4155            push r13
0x140266779  4156            push r14
0x14026677b  4157            push r15
0x14026677d  4881ecf0000000  sub rsp, 0xf0
0x140266784  488d6c2460      lea rbp, [rsp + 0x60]
0x140266789  4883e5c0        and rbp, 0xffffffffffffffc0
0x14026678d  4c8b6118        mov r12, qword ptr [rcx + 0x18]
0x140266791  4c8bd1          mov r10, rcx
0x140266794  660f6f05c4990600  movdqa xmm0, xmmword ptr [rip + 0x699c4]
0x14026679c  488bc2          mov rax, rdx
0x14026679f  488b5120        mov rdx, qword ptr [rcx + 0x20]
0x1402667a3  4d8bd9          mov r11, r9
0x1402667a6  4d8be8          mov r13, r8
0x1402667a9  660f7f4520      movdqa xmmword ptr [rbp + 0x20], xmm0
0x1402667ae  498b7a28        mov rdi, qword ptr [r10 + 0x28]
0x1402667b2  4d8bbac8010000  mov r15, qword ptr [r10 + 0x1c8]
0x1402667b9  4d8b4a38        mov r9, qword ptr [r10 + 0x38]
0x1402667bd  498d0c94        lea rcx, [r12 + rdx*4]
0x1402667c1  48894d40        mov qword ptr [rbp + 0x40], rcx
0x1402667c5  498bd0          mov rdx, r8
0x1402667c8  b901000000      mov ecx, 1
0x1402667cd  c74530f8ffffff  mov dword ptr [rbp + 0x30], 0xfffffff8
0x1402667d4  492bc8          sub rcx, r8
0x1402667d7  c74534f8ffffff  mov dword ptr [rbp + 0x34], 0xfffffff8
0x1402667de  83e107          and ecx, 7
0x1402667e1  c74538f8ffffff  mov dword ptr [rbp + 0x38], 0xfffffff8
0x1402667e8  48f7da          neg rdx
0x1402667eb  83e207          and edx, 7
0x1402667ee  498b8cca40010000  mov rcx, qword ptr [r10 + rcx*8 + 0x140]
0x1402667f6  48894d58        mov qword ptr [rbp + 0x58], rcx
0x1402667fa  b902000000      mov ecx, 2
0x1402667ff  498b94d240010000  mov rdx, qword ptr [r10 + rdx*8 + 0x140]
0x140266807  492bc8          sub rcx, r8
0x14026680a  83e107          and ecx, 7
0x14026680d  48895550        mov qword ptr [rbp + 0x50], rdx
0x140266811  498b8cca40010000  mov rcx, qword ptr [r10 + rcx*8 + 0x140]
0x140266819  48894d60        mov qword ptr [rbp + 0x60], rcx
0x14026681d  b903000000      mov ecx, 3
0x140266822  492bc8          sub rcx, r8
0x140266825  83e107          and ecx, 7
0x140266828  498b8cca40010000  mov rcx, qword ptr [r10 + rcx*8 + 0x140]
0x140266830  48894d68        mov qword ptr [rbp + 0x68], rcx
0x140266834  48c7c1fcffffff  mov rcx, 0xfffffffffffffffc
0x14026683b  492bc8          sub rcx, r8
```

---

## `0x140263c40` (1520B, 371 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x140263c40  48895c2408      mov qword ptr [rsp + 8], rbx
0x140263c45  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x140263c4a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x140263c4f  55              push rbp
0x140263c50  56              push rsi
0x140263c51  57              push rdi
0x140263c52  4154            push r12
0x140263c54  4155            push r13
0x140263c56  4156            push r14
0x140263c58  4157            push r15
0x140263c5a  4881ece0000000  sub rsp, 0xe0
0x140263c61  488d6c2460      lea rbp, [rsp + 0x60]
0x140263c66  4883e5c0        and rbp, 0xffffffffffffffc0
0x140263c6a  488b4120        mov rax, qword ptr [rcx + 0x20]
0x140263c6e  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x140263c75  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x140263c79  4d8bf8          mov r15, r8
0x140263c7c  488bb9c0010000  mov rdi, qword ptr [rcx + 0x1c0]
0x140263c83  4c8ba1c8010000  mov r12, qword ptr [rcx + 0x1c8]
0x140263c8a  4c8b7128        mov r14, qword ptr [rcx + 0x28]
0x140263c8e  488d048500000000  lea rax, [rax*4]
0x140263c96  660f6f05c2c40600  movdqa xmm0, xmmword ptr [rip + 0x6c4c2]
0x140263c9e  4903c5          add rax, r13
0x140263ca1  4c8b4138        mov r8, qword ptr [rcx + 0x38]
0x140263ca5  48894508        mov qword ptr [rbp + 8], rax
0x140263ca9  498d043c        lea rax, [r12 + rdi]
0x140263cad  48894500        mov qword ptr [rbp], rax
0x140263cb1  488b4130        mov rax, qword ptr [rcx + 0x30]
0x140263cb5  660f7f4560      movdqa xmmword ptr [rbp + 0x60], xmm0
0x140263cba  44895570        mov dword ptr [rbp + 0x70], r10d
0x140263cbe  44895574        mov dword ptr [rbp + 0x74], r10d
0x140263cc2  498d3486        lea rsi, [r14 + rax*4]
0x140263cc6  44895578        mov dword ptr [rbp + 0x78], r10d
0x140263cca  498bc1          mov rax, r9
0x140263ccd  492bc7          sub rax, r15
0x140263cd0  4883f810        cmp rax, 0x10
0x140263cd4  7c0c            jl 0x140263ce2
0x140263cd6  4d8d79f0        lea r15, [r9 - 0x10]
0x140263cda  4c89bc2430010000  mov qword ptr [rsp + 0x130], r15
0x140263ce2  3e3e3e3e3e3e3e498bcf  mov rcx, r15
0x140263cec  4d8bdc          mov r11, r12
0x140263cef  482bca          sub rcx, rdx
0x140263cf2  48c1f906        sar rcx, 6
0x140263cf6  493bcc          cmp rcx, r12
0x140263cf9  4c0f4ed9        cmovle r11, rcx
0x140263cfd  4c03df          add r11, rdi
0x140263d00  493bfb          cmp rdi, r11
0x140263d03  0f8368020000    jae 0x140263f71
0x140263d09  0f1f8000000000  nop dword ptr [rax]
0x140263d10  440fb60f        movzx r9d, byte ptr [rdi]
```

---

