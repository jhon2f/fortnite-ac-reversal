# svc.exe — Winsock-using functions deep disasm

35 svc functions call WS2_32 (Winsock) imports. First 30 insns per function.

---

## `0x438cb0` (272B)

IAT: `WS2_32.dll!closesocket`

```asm
0x438cb0  55            push ebp
0x438cb1  8bec          mov ebp, esp
0x438cb3  53            push ebx
0x438cb4  8b5d08        mov ebx, dword ptr [ebp + 8]
0x438cb7  85db          test ebx, ebx
0x438cb9  0f84f3000000  je 0x438db2
0x438cbf  813b1eab0b00  cmp dword ptr [ebx], 0xbab1e
0x438cc5  0f85e7000000  jne 0x438db2
0x438ccb  80bbe600000000  cmp byte ptr [ebx + 0xe6], 0
0x438cd2  7408          je 0x438cdc
0x438cd4  b808000000    mov eax, 8
0x438cd9  5b            pop ebx
0x438cda  5d            pop ebp
0x438cdb  c3            ret 
0x438cdc  56            push esi
0x438cdd  8b7304        mov esi, dword ptr [ebx + 4]
0x438ce0  c70300000000  mov dword ptr [ebx], 0
0x438ce6  85f6          test esi, esi
0x438ce8  745c          je 0x438d46
0x438cea  57            push edi
0x438ceb  0f1f440000    nop dword ptr [eax + eax]
0x438cf0  80be3010000000  cmp byte ptr [esi + 0x1030], 0
0x438cf7  8b3e          mov edi, dword ptr [esi]
0x438cf9  7513          jne 0x438d0e
0x438cfb  837e0800      cmp dword ptr [esi + 8], 0
0x438cff  740d          je 0x438d0e
0x438d01  6a01          push 1
0x438d03  6a00          push 0
0x438d05  56            push esi
0x438d06  e8750f0000    call 0x439c80
```

---

## `0x43937b` (278B)

IAT: `WS2_32.dll!closesocket`

```asm
0x43937b  8bf0          mov esi, eax
0x43937d  83c408        add esp, 8
0x439380  85f6          test esi, esi
0x439382  7503          jne 0x439387
0x439384  5e            pop esi
0x439385  5d            pop ebp
0x439386  c3            ret 
0x439387  57            push edi
0x439388  8d7e44        lea edi, [esi + 0x44]
0x43938b  c7061eab0b00  mov dword ptr [esi], 0xbab1e
0x439391  57            push edi
0x439392  e899b70100    call 0x454b30
0x439397  83c404        add esp, 4
0x43939a  85c0          test eax, eax
0x43939c  0f85d2000000  jne 0x439474
0x4393a2  ff7508        push dword ptr [ebp + 8]
0x4393a5  8d4660        lea eax, [esi + 0x60]
0x4393a8  50            push eax
0x4393a9  e882080000    call 0x439c30
0x4393ae  83c408        add esp, 8
0x4393b1  85c0          test eax, eax
0x4393b3  0f85bb000000  jne 0x439474
0x4393b9  ff750c        push dword ptr [ebp + 0xc]
0x4393bc  8d4678        lea eax, [esi + 0x78]
0x4393bf  50            push eax
0x4393c0  e81b6d0000    call 0x4400e0
0x4393c5  83c408        add esp, 8
0x4393c8  85c0          test eax, eax
0x4393ca  0f85a4000000  jne 0x439474
0x4393d0  50            push eax
```

---

## `0x43a263` (1245B)

IAT: `WS2_32.dll!recv`

```asm
0x43a263  81ecd8000000  sub esp, 0xd8
0x43a269  a140234d00    mov eax, dword ptr [0x4d2340]
0x43a26e  33c5          xor eax, ebp
0x43a270  8945fc        mov dword ptr [ebp - 4], eax
0x43a273  8b450c        mov eax, dword ptr [ebp + 0xc]
0x43a276  53            push ebx
0x43a277  8b5d08        mov ebx, dword ptr [ebp + 8]
0x43a27a  56            push esi
0x43a27b  898544ffffff  mov dword ptr [ebp - 0xbc], eax
0x43a281  8db558ffffff  lea esi, [ebp - 0xa8]
0x43a287  8b4510        mov eax, dword ptr [ebp + 0x10]
0x43a28a  57            push edi
0x43a28b  33ff          xor edi, edi
0x43a28d  89853cffffff  mov dword ptr [ebp - 0xc4], eax
0x43a293  8b4518        mov eax, dword ptr [ebp + 0x18]
0x43a296  899d40ffffff  mov dword ptr [ebp - 0xc0], ebx
0x43a29c  898528ffffff  mov dword ptr [ebp - 0xd8], eax
0x43a2a2  89bd38ffffff  mov dword ptr [ebp - 0xc8], edi
0x43a2a8  c68557ffffff00  mov byte ptr [ebp - 0xa9], 0
0x43a2af  89bd34ffffff  mov dword ptr [ebp - 0xcc], edi
0x43a2b5  89b54cffffff  mov dword ptr [ebp - 0xb4], esi
0x43a2bb  85db          test ebx, ebx
0x43a2bd  0f8460040000  je 0x43a723
0x43a2c3  813b1eab0b00  cmp dword ptr [ebx], 0xbab1e
0x43a2c9  0f8554040000  jne 0x43a723
0x43a2cf  80bbe600000000  cmp byte ptr [ebx + 0xe6], 0
0x43a2d6  7414          je 0x43a2ec
0x43a2d8  8d4708        lea eax, [edi + 8]
0x43a2db  5f            pop edi
0x43a2dc  5e            pop esi
```

---

## `0x43dd7a` (198B)

IAT: `KERNEL32.dll!EnterCriticalSection, KERNEL32.dll!LeaveCriticalSection, WS2_32.dll!closesocket`

```asm
0x43dd7a  56            push esi
0x43dd7b  57            push edi
0x43dd7c  8b7b10        mov edi, dword ptr [ebx + 0x10]
0x43dd7f  85ff          test edi, edi
0x43dd81  0f8481000000  je 0x43de08
0x43dd87  8b4724        mov eax, dword ptr [edi + 0x24]
0x43dd8a  ff7710        push dword ptr [edi + 0x10]
0x43dd8d  8945fc        mov dword ptr [ebp - 4], eax
0x43dd90  8b4720        mov eax, dword ptr [edi + 0x20]
0x43dd93  8945f8        mov dword ptr [ebp - 8], eax
0x43dd96  ff1564bf4c00  call dword ptr [0x4cbf64]
0x43dd9c  8b7714        mov esi, dword ptr [edi + 0x14]
0x43dd9f  ff7710        push dword ptr [edi + 0x10]
0x43dda2  c7471401000000  mov dword ptr [edi + 0x14], 1
0x43dda9  ff15acc04c00  call dword ptr [0x4cc0ac]
0x43ddaf  85f6          test esi, esi
0x43ddb1  7509          jne 0x43ddbc
0x43ddb3  ff37          push dword ptr [edi]
0x43ddb5  e8e63a0200    call 0x4618a0
0x43ddba  eb2d          jmp 0x43dde9
0x43ddbc  833f00        cmp dword ptr [edi], 0
0x43ddbf  7409          je 0x43ddca
0x43ddc1  57            push edi
0x43ddc2  e8e93a0200    call 0x4618b0
0x43ddc7  83c404        add esp, 4
0x43ddca  8d4710        lea eax, [edi + 0x10]
0x43ddcd  50            push eax
0x43ddce  e8bd010000    call 0x43df90
0x43ddd3  8b3598224d00  mov esi, dword ptr [0x4d2298]
0x43ddd9  83c404        add esp, 4
```

---

## `0x43df93` (109B)

IAT: `KERNEL32.dll!DeleteCriticalSection, WS2_32.dll!closesocket`

```asm
0x43df93  56            push esi
0x43df94  57            push edi
0x43df95  8b7d08        mov edi, dword ptr [ebp + 8]
0x43df98  8b07          mov eax, dword ptr [edi]
0x43df9a  85c0          test eax, eax
0x43df9c  741c          je 0x43dfba
0x43df9e  50            push eax
0x43df9f  ff1554bf4c00  call dword ptr [0x4cbf54]
0x43dfa5  ff37          push dword ptr [edi]
0x43dfa7  8b3598224d00  mov esi, dword ptr [0x4d2298]
0x43dfad  8bce          mov ecx, esi
0x43dfaf  ff15d8b94c00  call dword ptr [0x4cb9d8]
0x43dfb5  ffd6          call esi
0x43dfb7  83c404        add esp, 4
0x43dfba  ff7708        push dword ptr [edi + 8]
0x43dfbd  8b3598224d00  mov esi, dword ptr [0x4d2298]
0x43dfc3  8bce          mov ecx, esi
0x43dfc5  ff15d8b94c00  call dword ptr [0x4cb9d8]
0x43dfcb  ffd6          call esi
0x43dfcd  8b4720        mov eax, dword ptr [edi + 0x20]
0x43dfd0  83c404        add esp, 4
0x43dfd3  85c0          test eax, eax
0x43dfd5  7409          je 0x43dfe0
0x43dfd7  50            push eax
0x43dfd8  e853310200    call 0x461130
0x43dfdd  83c404        add esp, 4
0x43dfe0  8b4718        mov eax, dword ptr [edi + 0x18]
0x43dfe3  83f8ff        cmp eax, -1
0x43dfe6  7407          je 0x43dfef
0x43dfe8  50            push eax
```

---

## `0x43e0f3` (237B)

IAT: `KERNEL32.dll!EnterCriticalSection, KERNEL32.dll!LeaveCriticalSection, WS2_32.dll!WSAGetLastError, WS2_32.dll!send`

```asm
0x43e0f3  83ec14        sub esp, 0x14
0x43e0f6  a140234d00    mov eax, dword ptr [0x4d2340]
0x43e0fb  33c5          xor eax, ebp
0x43e0fd  8945fc        mov dword ptr [ebp - 4], eax
0x43e100  53            push ebx
0x43e101  56            push esi
0x43e102  8b7508        mov esi, dword ptr [ebp + 8]
0x43e105  8d45f0        lea eax, [ebp - 0x10]
0x43e108  57            push edi
0x43e109  ff760c        push dword ptr [esi + 0xc]
0x43e10c  8b5e44        mov ebx, dword ptr [esi + 0x44]
0x43e10f  6824284c00    push 0x4c2824
0x43e114  6a0c          push 0xc
0x43e116  50            push eax
0x43e117  e834ce0000    call 0x44af50
0x43e11c  8d4620        lea eax, [esi + 0x20]
0x43e11f  50            push eax
0x43e120  8d4624        lea eax, [esi + 0x24]
0x43e123  50            push eax
0x43e124  8d45f0        lea eax, [ebp - 0x10]
0x43e127  50            push eax
0x43e128  ff7608        push dword ptr [esi + 8]
0x43e12b  e860300200    call 0x461190
0x43e130  8bf8          mov edi, eax
0x43e132  83c420        add esp, 0x20
0x43e135  85ff          test edi, edi
0x43e137  7422          je 0x43e15b
0x43e139  ff1568c24c00  call dword ptr [0x4cc268]
0x43e13f  85c0          test eax, eax
0x43e141  7415          je 0x43e158
```

---

## `0x447db0` (80B)

IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!recv`

```asm
0x447db0  55            push ebp
0x447db1  8bec          mov ebp, esp
0x447db3  6a00          push 0
0x447db5  ff7510        push dword ptr [ebp + 0x10]
0x447db8  ff750c        push dword ptr [ebp + 0xc]
0x447dbb  ff7508        push dword ptr [ebp + 8]
0x447dbe  ff15b4c24c00  call dword ptr [0x4cc2b4]
0x447dc4  8bc8          mov ecx, eax
0x447dc6  83f9ff        cmp ecx, -1
0x447dc9  7523          jne 0x447dee
0x447dcb  ff1568c24c00  call dword ptr [0x4cc268]
0x447dd1  8b4d14        mov ecx, dword ptr [ebp + 0x14]
0x447dd4  3d33270000    cmp eax, 0x2733
0x447dd9  b838000000    mov eax, 0x38
0x447dde  c70100000000  mov dword ptr [ecx], 0
0x447de4  b951000000    mov ecx, 0x51
0x447de9  0f44c1        cmove eax, ecx
0x447dec  5d            pop ebp
0x447ded  c3            ret 
0x447dee  8b4514        mov eax, dword ptr [ebp + 0x14]
0x447df1  8908          mov dword ptr [eax], ecx
0x447df3  33c0          xor eax, eax
0x447df5  5d            pop ebp
0x447df6  c3            ret 
0x447df7  cc            int3 
0x447df8  cc            int3 
0x447df9  cc            int3 
0x447dfa  cc            int3 
0x447dfb  cc            int3 
0x447dfc  cc            int3 
```

---

## `0x447e03` (237B)

IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!recv`

```asm
0x447e03  81ec08010000  sub esp, 0x108
0x447e09  a140234d00    mov eax, dword ptr [0x4d2340]
0x447e0e  33c5          xor eax, ebp
0x447e10  8945fc        mov dword ptr [ebp - 4], eax
0x447e13  8b450c        mov eax, dword ptr [ebp + 0xc]
0x447e16  53            push ebx
0x447e17  8b5d08        mov ebx, dword ptr [ebp + 8]
0x447e1a  56            push esi
0x447e1b  8b7518        mov esi, dword ptr [ebp + 0x18]
0x447e1e  57            push edi
0x447e1f  ff7514        push dword ptr [ebp + 0x14]
0x447e22  8b7d10        mov edi, dword ptr [ebp + 0x10]
0x447e25  8b8c8320040000  mov ecx, dword ptr [ebx + eax*4 + 0x420]
0x447e2c  57            push edi
0x447e2d  50            push eax
0x447e2e  53            push ebx
0x447e2f  898df8feffff  mov dword ptr [ebp - 0x108], ecx
0x447e35  e816040000    call 0x448250
0x447e3a  83c410        add esp, 0x10
0x447e3d  85c0          test eax, eax
0x447e3f  7e17          jle 0x447e58
0x447e41  5f            pop edi
0x447e42  c70600000000  mov dword ptr [esi], 0
0x447e48  5e            pop esi
0x447e49  5b            pop ebx
0x447e4a  8b4dfc        mov ecx, dword ptr [ebp - 4]
0x447e4d  33cd          xor ecx, ebp
0x447e4f  e81d490000    call 0x44c771
0x447e54  8be5          mov esp, ebp
0x447e56  5d            pop ebp
```

---

## `0x447ef3` (205B)

IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!send`

```asm
0x447ef3  81ec08010000  sub esp, 0x108
0x447ef9  a140234d00    mov eax, dword ptr [0x4d2340]
0x447efe  33c5          xor eax, ebp
0x447f00  8945fc        mov dword ptr [ebp - 4], eax
0x447f03  8b4d08        mov ecx, dword ptr [ebp + 8]
0x447f06  8b450c        mov eax, dword ptr [ebp + 0xc]
0x447f09  53            push ebx
0x447f0a  8b5d18        mov ebx, dword ptr [ebp + 0x18]
0x447f0d  56            push esi
0x447f0e  8bb48120040000  mov esi, dword ptr [ecx + eax*4 + 0x420]
0x447f15  57            push edi
0x447f16  8b7d10        mov edi, dword ptr [ebp + 0x10]
0x447f19  50            push eax
0x447f1a  51            push ecx
0x447f1b  898df8feffff  mov dword ptr [ebp - 0x108], ecx
0x447f21  e84a020000    call 0x448170
0x447f26  83c408        add esp, 8
0x447f29  6a00          push 0
0x447f2b  ff7514        push dword ptr [ebp + 0x14]
0x447f2e  57            push edi
0x447f2f  56            push esi
0x447f30  ff15bcc24c00  call dword ptr [0x4cc2bc]
0x447f36  8bf0          mov esi, eax
0x447f38  c70300000000  mov dword ptr [ebx], 0
0x447f3e  83feff        cmp esi, -1
0x447f41  7567          jne 0x447faa
0x447f43  ff1568c24c00  call dword ptr [0x4cc268]
0x447f49  8bf8          mov edi, eax
0x447f4b  81ff33270000  cmp edi, 0x2733
0x447f51  7519          jne 0x447f6c
```

---

## `0x44817b` (213B)

IAT: `WS2_32.dll!recv`

```asm
0x44817b  56            push esi
0x44817c  57            push edi
0x44817d  8d7944        lea edi, [ecx + 0x44]
0x448180  8b8340050000  mov eax, dword ptr [ebx + 0x540]
0x448186  c1e704        shl edi, 4
0x448189  03fb          add edi, ebx
0x44818b  8b7704        mov esi, dword ptr [edi + 4]
0x44818e  2b7708        sub esi, dword ptr [edi + 8]
0x448191  f6404003      test byte ptr [eax + 0x40], 3
0x448195  0f84a9000000  je 0x448244
0x44819b  81bc8b30040000007e4400  cmp dword ptr [ebx + ecx*4 + 0x430], 0x447e00
0x4481a6  0f8598000000  jne 0x448244
0x4481ac  833f00        cmp dword ptr [edi], 0
0x4481af  7408          je 0x4481b9
0x4481b1  85f6          test esi, esi
0x4481b3  0f848b000000  je 0x448244
0x4481b9  8b848b20040000  mov eax, dword ptr [ebx + ecx*4 + 0x420]
0x4481c0  6a00          push 0
0x4481c2  6a00          push 0
0x4481c4  6aff          push -1
0x4481c6  6aff          push -1
0x4481c8  50            push eax
0x4481c9  8945fc        mov dword ptr [ebp - 4], eax
0x4481cc  e8cf550100    call 0x45d7a0
0x4481d1  83c414        add esp, 0x14
0x4481d4  83f8ff        cmp eax, -1
0x4481d7  746b          je 0x448244
0x4481d9  a801          test al, 1
0x4481db  7467          je 0x448244
0x4481dd  8b0f          mov ecx, dword ptr [edi]
```

---

## `0x448782` (766B)

IAT: `WS2_32.dll!WSASetLastError`

```asm
0x448782  83ec10        sub esp, 0x10
0x448785  0f1100        movups xmmword ptr [eax], xmm0
0x448788  8bc4          mov eax, esp
0x44878a  0f1085bcfeffff  movups xmm0, xmmword ptr [ebp - 0x144]
0x448791  0f1100        movups xmmword ptr [eax], xmm0
0x448794  e8a7b80000    call 0x454040
0x448799  8985a4feffff  mov dword ptr [ebp - 0x15c], eax
0x44879f  8bca          mov ecx, edx
0x4487a1  8b85b0feffff  mov eax, dword ptr [ebp - 0x150]
0x4487a7  83c420        add esp, 0x20
0x4487aa  8b804c060000  mov eax, dword ptr [eax + 0x64c]
0x4487b0  99            cdq 
0x4487b1  3bca          cmp ecx, edx
0x4487b3  7c7b          jl 0x448830
0x4487b5  7f08          jg 0x4487bf
0x4487b7  3985a4feffff  cmp dword ptr [ebp - 0x15c], eax
0x4487bd  7271          jb 0x448830
0x4487bf  6a01          push 1
0x4487c1  ffb5acfeffff  push dword ptr [ebp - 0x154]
0x4487c7  56            push esi
0x4487c8  e823170000    call 0x449ef0
0x4487cd  83c40c        add esp, 0xc
0x4487d0  eb5e          jmp 0x448830
0x4487d2  83f802        cmp eax, 2
0x4487d5  7422          je 0x4487f9
0x4487d7  80be1805000000  cmp byte ptr [esi + 0x518], 0
0x4487de  7519          jne 0x4487f9
0x4487e0  a804          test al, 4
0x4487e2  744c          je 0x448830
0x4487e4  8d85b4feffff  lea eax, [ebp - 0x14c]
```

---

## `0x448d80` (160B)

IAT: `WS2_32.dll!ntohs`

```asm
0x448d80  55            push ebp
0x448d81  8bec          mov ebp, esp
0x448d83  56            push esi
0x448d84  8b7508        mov esi, dword ptr [ebp + 8]
0x448d87  57            push edi
0x448d88  8b7d10        mov edi, dword ptr [ebp + 0x10]
0x448d8b  0fb706        movzx eax, word ptr [esi]
0x448d8e  83e802        sub eax, 2
0x448d91  7433          je 0x448dc6
0x448d93  83e815        sub eax, 0x15
0x448d96  755c          jne 0x448df4
0x448d98  6a2e          push 0x2e
0x448d9a  57            push edi
0x448d9b  8d4608        lea eax, [esi + 8]
0x448d9e  50            push eax
0x448d9f  6a17          push 0x17
0x448da1  e84afc0100    call 0x4689f0
0x448da6  83c410        add esp, 0x10
0x448da9  85c0          test eax, eax
0x448dab  7447          je 0x448df4
0x448dad  0fb74602      movzx eax, word ptr [esi + 2]
0x448db1  50            push eax
0x448db2  ff15b0c24c00  call dword ptr [0x4cc2b0]
0x448db8  0fb7c8        movzx ecx, ax
0x448dbb  8b4514        mov eax, dword ptr [ebp + 0x14]
0x448dbe  5f            pop edi
0x448dbf  5e            pop esi
0x448dc0  8908          mov dword ptr [eax], ecx
0x448dc2  b001          mov al, 1
0x448dc4  5d            pop ebp
```

---

## `0x448e23` (157B)

IAT: `WS2_32.dll!getsockopt, WS2_32.dll!setsockopt`

```asm
0x448e23  83ec0c        sub esp, 0xc
0x448e26  a1d4484d00    mov eax, dword ptr [0x4d48d4]
0x448e2b  c745f820400000  mov dword ptr [ebp - 8], 0x4020
0x448e32  c745fc00000000  mov dword ptr [ebp - 4], 0
0x448e39  c745f404000000  mov dword ptr [ebp - 0xc], 4
0x448e40  85c0          test eax, eax
0x448e42  752d          jne 0x448e71
0x448e44  6a03          push 3
0x448e46  6a02          push 2
0x448e48  50            push eax
0x448e49  6a06          push 6
0x448e4b  e8d0160000    call 0x44a520
0x448e50  83c410        add esp, 0x10
0x448e53  84c0          test al, al
0x448e55  740e          je 0x448e65
0x448e57  c705d4484d0002000000  mov dword ptr [0x4d48d4], 2
0x448e61  8be5          mov esp, ebp
0x448e63  5d            pop ebp
0x448e64  c3            ret 
0x448e65  c705d4484d0001000000  mov dword ptr [0x4d48d4], 1
0x448e6f  eb05          jmp 0x448e76
0x448e71  83f802        cmp eax, 2
0x448e74  7440          je 0x448eb6
0x448e76  8d45f4        lea eax, [ebp - 0xc]
0x448e79  50            push eax
0x448e7a  8d45fc        lea eax, [ebp - 4]
0x448e7d  50            push eax
0x448e7e  6801100000    push 0x1001
0x448e83  68ffff0000    push 0xffff
0x448e88  ff7508        push dword ptr [ebp + 8]
```

---

## `0x448ec3` (573B)

IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!getpeername, WS2_32.dll!getsockname`

```asm
0x448ec3  81ec0c020000  sub esp, 0x20c
0x448ec9  a140234d00    mov eax, dword ptr [0x4d2340]
0x448ece  33c5          xor eax, ebp
0x448ed0  8945fc        mov dword ptr [ebp - 4], eax
0x448ed3  56            push esi
0x448ed4  8b7508        mov esi, dword ptr [ebp + 8]
0x448ed7  83bef802000003  cmp dword ptr [esi + 0x2f8], 3
0x448ede  0f8506020000  jne 0x4490ea
0x448ee4  80be0105000000  cmp byte ptr [esi + 0x501], 0
0x448eeb  53            push ebx
0x448eec  57            push edi
0x448eed  0f85ec010000  jne 0x4490df
0x448ef3  80be1805000000  cmp byte ptr [esi + 0x518], 0
0x448efa  0f85df010000  jne 0x4490df
0x448f00  8b7d0c        mov edi, dword ptr [ebp + 0xc]
0x448f03  8d85f8fdffff  lea eax, [ebp - 0x208]
0x448f09  8b1e          mov ebx, dword ptr [esi]
0x448f0b  50            push eax
0x448f0c  8d85fcfdffff  lea eax, [ebp - 0x204]
0x448f12  c785f8fdffff80000000  mov dword ptr [ebp - 0x208], 0x80
0x448f1c  50            push eax
0x448f1d  57            push edi
0x448f1e  ff1594c24c00  call dword ptr [0x4cc294]
0x448f24  85c0          test eax, eax
0x448f26  743b          je 0x448f63
0x448f28  ff1568c24c00  call dword ptr [0x4cc268]
0x448f2e  8bf0          mov esi, eax
0x448f30  8d85fcfeffff  lea eax, [ebp - 0x104]
0x448f36  6800010000    push 0x100
0x448f3b  50            push eax
```

---

## `0x4491e0` (144B)

IAT: `WS2_32.dll!closesocket`

```asm
0x4491e0  55            push ebp
0x4491e1  8bec          mov ebp, esp
0x4491e3  56            push esi
0x4491e4  8b750c        mov esi, dword ptr [ebp + 0xc]
0x4491e7  57            push edi
0x4491e8  8b7d08        mov edi, dword ptr [ebp + 8]
0x4491eb  85ff          test edi, edi
0x4491ed  742c          je 0x44921b
0x4491ef  83bfa802000000  cmp dword ptr [edi + 0x2a8], 0
0x4491f6  7418          je 0x449210
0x4491f8  3bb724040000  cmp esi, dword ptr [edi + 0x424]
0x4491fe  7528          jne 0x449228
0x449200  80bfe407000000  cmp byte ptr [edi + 0x7e4], 0
0x449207  741f          je 0x449228
0x449209  c687e407000000  mov byte ptr [edi + 0x7e4], 0
0x449210  56            push esi
0x449211  ff37          push dword ptr [edi]
0x449213  e80803ffff    call 0x439520
0x449218  83c408        add esp, 8
0x44921b  56            push esi
0x44921c  ff1584c24c00  call dword ptr [0x4cc284]
0x449222  5f            pop edi
0x449223  33c0          xor eax, eax
0x449225  5e            pop esi
0x449226  5d            pop ebp
0x449227  c3            ret 
0x449228  56            push esi
0x449229  ff37          push dword ptr [edi]
0x44922b  e8f002ffff    call 0x439520
0x449230  6a01          push 1
```

---

## `0x449292` (286B)

IAT: `WS2_32.dll!socket`

```asm
0x449292  56            push esi
0x449293  57            push edi
0x449294  8dbd6cffffff  lea edi, [ebp - 0x94]
0x44929a  899568ffffff  mov dword ptr [ebp - 0x98], edx
0x4492a0  8b33          mov esi, dword ptr [ebx]
0x4492a2  0f45f8        cmovne edi, eax
0x4492a5  8b4104        mov eax, dword ptr [ecx + 4]
0x4492a8  89b564ffffff  mov dword ptr [ebp - 0x9c], esi
0x4492ae  8907          mov dword ptr [edi], eax
0x4492b0  33c0          xor eax, eax
0x4492b2  83bbf802000003  cmp dword ptr [ebx + 0x2f8], 3
0x4492b9  0f95c0        setne al
0x4492bc  40            inc eax
0x4492bd  894704        mov dword ptr [edi + 4], eax
0x4492c0  b811000000    mov eax, 0x11
0x4492c5  83bbf802000003  cmp dword ptr [ebx + 0x2f8], 3
0x4492cc  7503          jne 0x4492d1
0x4492ce  8b410c        mov eax, dword ptr [ecx + 0xc]
0x4492d1  894708        mov dword ptr [edi + 8], eax
0x4492d4  8b4110        mov eax, dword ptr [ecx + 0x10]
0x4492d7  89470c        mov dword ptr [edi + 0xc], eax
0x4492da  3d80000000    cmp eax, 0x80
0x4492df  760c          jbe 0x4492ed
0x4492e1  c7470c80000000  mov dword ptr [edi + 0xc], 0x80
0x4492e8  b880000000    mov eax, 0x80
0x4492ed  50            push eax
0x4492ee  ff7118        push dword ptr [ecx + 0x18]
0x4492f1  8d4710        lea eax, [edi + 0x10]
0x4492f4  50            push eax
0x4492f5  e826c40300    call 0x485720
```

---

## `0x449463` (109B)

IAT: `KERNEL32.dll!SleepEx, WS2_32.dll!WSAGetLastError, WS2_32.dll!getsockopt`

```asm
0x449463  83ec08        sub esp, 8
0x449466  6a00          push 0
0x449468  6a00          push 0
0x44946a  c745fc00000000  mov dword ptr [ebp - 4], 0
0x449471  c745f804000000  mov dword ptr [ebp - 8], 4
0x449478  ff1530c14c00  call dword ptr [0x4cc130]
0x44947e  8d45f8        lea eax, [ebp - 8]
0x449481  50            push eax
0x449482  8d45fc        lea eax, [ebp - 4]
0x449485  50            push eax
0x449486  6807100000    push 0x1007
0x44948b  68ffff0000    push 0xffff
0x449490  ff7508        push dword ptr [ebp + 8]
0x449493  ff159cc24c00  call dword ptr [0x4cc29c]
0x449499  85c0          test eax, eax
0x44949b  7408          je 0x4494a5
0x44949d  ff1568c24c00  call dword ptr [0x4cc268]
0x4494a3  eb03          jmp 0x4494a8
0x4494a5  8b45fc        mov eax, dword ptr [ebp - 4]
0x4494a8  85c0          test eax, eax
0x4494aa  740b          je 0x4494b7
0x4494ac  3d48270000    cmp eax, 0x2748
0x4494b1  7404          je 0x4494b7
0x4494b3  32c9          xor cl, cl
0x4494b5  eb02          jmp 0x4494b9
0x4494b7  b101          mov cl, 1
0x4494b9  8b550c        mov edx, dword ptr [ebp + 0xc]
0x4494bc  85d2          test edx, edx
0x4494be  7402          je 0x4494c2
0x4494c0  8902          mov dword ptr [edx], eax
```

---

## `0x4494d3` (221B)

IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!WSAIoctl, WS2_32.dll!setsockopt`

```asm
0x4494d3  83ec18        sub esp, 0x18
0x4494d6  a140234d00    mov eax, dword ptr [0x4d2340]
0x4494db  33c5          xor eax, ebp
0x4494dd  8945fc        mov dword ptr [ebp - 4], eax
0x4494e0  56            push esi
0x4494e1  8b7508        mov esi, dword ptr [ebp + 8]
0x4494e4  33c0          xor eax, eax
0x4494e6  57            push edi
0x4494e7  8b7d0c        mov edi, dword ptr [ebp + 0xc]
0x4494ea  6a04          push 4
0x4494ec  38860f0b0000  cmp byte ptr [esi + 0xb0f], al
0x4494f2  0f95c0        setne al
0x4494f5  8945ec        mov dword ptr [ebp - 0x14], eax
0x4494f8  8d45ec        lea eax, [ebp - 0x14]
0x4494fb  50            push eax
0x4494fc  6a08          push 8
0x4494fe  68ffff0000    push 0xffff
0x449503  57            push edi
0x449504  ff15c0c24c00  call dword ptr [0x4cc2c0]
0x44950a  85c0          test eax, eax
0x44950c  791f          jns 0x44952d
0x44950e  57            push edi
0x44950f  6898624c00    push 0x4c6298
0x449514  56            push esi
0x449515  e896e6ffff    call 0x447bb0
0x44951a  83c40c        add esp, 0xc
0x44951d  5f            pop edi
0x44951e  5e            pop esi
0x44951f  8b4dfc        mov ecx, dword ptr [ebp - 4]
0x449522  33cd          xor ecx, ebp
```

---

## `0x4495d2` (894B)

IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!connect`

```asm
0x4495d2  56            push esi
0x4495d3  57            push edi
0x4495d4  8d0483        lea eax, [ebx + eax*4]
0x4495d7  c6853bfeffff00  mov byte ptr [ebp - 0x1c5], 0
0x4495de  8b3b          mov edi, dword ptr [ebx]
0x4495e0  898524feffff  mov dword ptr [ebp - 0x1dc], eax
0x4495e6  c700ffffffff  mov dword ptr [eax], 0xffffffff
0x4495ec  8d8530feffff  lea eax, [ebp - 0x1d0]
0x4495f2  50            push eax
0x4495f3  8d853cfeffff  lea eax, [ebp - 0x1c4]
0x4495f9  89bd34feffff  mov dword ptr [ebp - 0x1cc], edi
0x4495ff  50            push eax
0x449600  51            push ecx
0x449601  53            push ebx
0x449602  e869fcffff    call 0x449270
0x449607  8bf0          mov esi, eax
0x449609  83c410        add esp, 0x10
0x44960c  89b528feffff  mov dword ptr [ebp - 0x1d8], esi
0x449612  85f6          test esi, esi
0x449614  0f8518030000  jne 0x449932
0x44961a  8d852cfeffff  lea eax, [ebp - 0x1d4]
0x449620  50            push eax
0x449621  8d45cc        lea eax, [ebp - 0x34]
0x449624  50            push eax
0x449625  ffb548feffff  push dword ptr [ebp - 0x1b8]
0x44962b  8d854cfeffff  lea eax, [ebp - 0x1b4]
0x449631  50            push eax
0x449632  e849f7ffff    call 0x448d80
0x449637  83c410        add esp, 0x10
0x44963a  84c0          test al, al
```

---

## `0x449967` (1417B)

IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!bind, WS2_32.dll!getsockname, WS2_32.dll!htons, WS2_32.dll!ntohs`

```asm
0x449967  56            push esi
0x449968  57            push edi
0x449969  8b38          mov edi, dword ptr [eax]
0x44996b  c78570fdffff00000000  mov dword ptr [ebp - 0x290], 0
0x449975  898568fdffff  mov dword ptr [ebp - 0x298], eax
0x44997b  c7856cfdffff00000000  mov dword ptr [ebp - 0x294], 0
0x449985  8b9f68090000  mov ebx, dword ptr [edi + 0x968]
0x44998b  8b87ec050000  mov eax, dword ptr [edi + 0x5ec]
0x449991  0fb7b7e8050000  movzx esi, word ptr [edi + 0x5e8]
0x449998  898564fdffff  mov dword ptr [ebp - 0x29c], eax
0x44999e  85db          test ebx, ebx
0x4499a0  7509          jne 0x4499ab
0x4499a2  6685f6        test si, si
0x4499a5  0f842b050000  je 0x449ed6
0x4499ab  6880000000    push 0x80
0x4499b0  8d857cfdffff  lea eax, [ebp - 0x284]
0x4499b6  6a00          push 0
0x4499b8  50            push eax
0x4499b9  e8e2c20300    call 0x485ca0
0x4499be  83c40c        add esp, 0xc
0x4499c1  85db          test ebx, ebx
0x4499c3  0f846a030000  je 0x449d33
0x4499c9  8bcb          mov ecx, ebx
0x4499cb  8d5101        lea edx, [ecx + 1]
0x4499ce  6690          nop 
0x4499d0  8a01          mov al, byte ptr [ecx]
0x4499d2  41            inc ecx
0x4499d3  84c0          test al, al
0x4499d5  75f9          jne 0x4499d0
0x4499d7  2bca          sub ecx, edx
```

---

## `0x44a123` (125B)

IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!setsockopt`

```asm
0x44a123  81ec08010000  sub esp, 0x108
0x44a129  a140234d00    mov eax, dword ptr [0x4d2340]
0x44a12e  33c5          xor eax, ebp
0x44a130  8945fc        mov dword ptr [ebp - 4], eax
0x44a133  8b4508        mov eax, dword ptr [ebp + 8]
0x44a136  56            push esi
0x44a137  6a04          push 4
0x44a139  c785f8feffff01000000  mov dword ptr [ebp - 0x108], 1
0x44a143  8b30          mov esi, dword ptr [eax]
0x44a145  8d85f8feffff  lea eax, [ebp - 0x108]
0x44a14b  50            push eax
0x44a14c  6a01          push 1
0x44a14e  6a06          push 6
0x44a150  ff750c        push dword ptr [ebp + 0xc]
0x44a153  ff15c0c24c00  call dword ptr [0x4cc2c0]
0x44a159  85c0          test eax, eax
0x44a15b  7927          jns 0x44a184
0x44a15d  6800010000    push 0x100
0x44a162  8d85fcfeffff  lea eax, [ebp - 0x104]
0x44a168  50            push eax
0x44a169  ff1568c24c00  call dword ptr [0x4cc268]
0x44a16f  50            push eax
0x44a170  e80bdbfeff    call 0x437c80
0x44a175  50            push eax
0x44a176  6848594c00    push 0x4c5948
0x44a17b  56            push esi
0x44a17c  e82fdaffff    call 0x447bb0
0x44a181  83c418        add esp, 0x18
0x44a184  8b4dfc        mov ecx, dword ptr [ebp - 4]
0x44a187  33cd          xor ecx, ebp
```

---

## `0x44a453` (205B)

IAT: `KERNEL32.dll!GetProcAddress, KERNEL32.dll!QueryPerformanceFrequency, WS2_32.dll!WSACleanup, WS2_32.dll!WSAStartup`

```asm
0x44a453  81ec94010000  sub esp, 0x194
0x44a459  a140234d00    mov eax, dword ptr [0x4d2340]
0x44a45e  33c5          xor eax, ebp
0x44a460  8945fc        mov dword ptr [ebp - 4], eax
0x44a463  f6450802      test byte ptr [ebp + 8], 2
0x44a467  7440          je 0x44a4a9
0x44a469  8d856cfeffff  lea eax, [ebp - 0x194]
0x44a46f  50            push eax
0x44a470  6802020000    push 0x202
0x44a475  ff1574c24c00  call dword ptr [0x4cc274]
0x44a47b  85c0          test eax, eax
0x44a47d  7517          jne 0x44a496
0x44a47f  8b856cfeffff  mov eax, dword ptr [ebp - 0x194]
0x44a485  3c02          cmp al, 2
0x44a487  7507          jne 0x44a490
0x44a489  c1e808        shr eax, 8
0x44a48c  3c02          cmp al, 2
0x44a48e  7419          je 0x44a4a9
0x44a490  ff1564c24c00  call dword ptr [0x4cc264]
0x44a496  b802000000    mov eax, 2
0x44a49b  8b4dfc        mov ecx, dword ptr [ebp - 4]
0x44a49e  33cd          xor ecx, ebp
0x44a4a0  e8cc220000    call 0x44c771
0x44a4a5  8be5          mov esp, ebp
0x44a4a7  5d            pop ebp
0x44a4a8  c3            ret 
0x44a4a9  e832f40100    call 0x4698e0
0x44a4ae  85c0          test eax, eax
0x44a4b0  7559          jne 0x44a50b
0x44a4b2  68e47f4c00    push 0x4c7fe4
```

---

## `0x4547f0` (64B)

IAT: `WS2_32.dll!socket`

```asm
0x4547f0  55            push ebp
0x4547f1  8bec          mov ebp, esp
0x4547f3  8b4508        mov eax, dword ptr [ebp + 8]
0x4547f6  85c0          test eax, eax
0x4547f8  740d          je 0x454807
0x4547fa  8b00          mov eax, dword ptr [eax]
0x4547fc  8b4078        mov eax, dword ptr [eax + 0x78]
0x4547ff  8a80e7000000  mov al, byte ptr [eax + 0xe7]
0x454805  5d            pop ebp
0x454806  c3            ret 
0x454807  6a00          push 0
0x454809  6a02          push 2
0x45480b  6a17          push 0x17
0x45480d  ff15c4c24c00  call dword ptr [0x4cc2c4]
0x454813  83f8ff        cmp eax, -1
0x454816  7504          jne 0x45481c
0x454818  32c0          xor al, al
0x45481a  5d            pop ebp
0x45481b  c3            ret 
0x45481c  50            push eax
0x45481d  6a00          push 0
0x45481f  e8bc49ffff    call 0x4491e0
0x454824  83c408        add esp, 8
0x454827  b001          mov al, 1
0x454829  5d            pop ebp
0x45482a  c3            ret 
0x45482b  cc            int3 
0x45482c  cc            int3 
0x45482d  cc            int3 
0x45482e  cc            int3 
```

---

## `0x45a4e3` (509B)

IAT: `WS2_32.dll!accept, WS2_32.dll!bind, WS2_32.dll!closesocket, WS2_32.dll!connect, WS2_32.dll!getsockname, WS2_32.dll!htonl`

```asm
0x45a4e3  83ec34        sub esp, 0x34
0x45a4e6  a140234d00    mov eax, dword ptr [0x4d2340]
0x45a4eb  33c5          xor eax, ebp
0x45a4ed  8945fc        mov dword ptr [ebp - 4], eax
0x45a4f0  53            push ebx
0x45a4f1  8b5d14        mov ebx, dword ptr [ebp + 0x14]
0x45a4f4  57            push edi
0x45a4f5  6a06          push 6
0x45a4f7  6a01          push 1
0x45a4f9  6a02          push 2
0x45a4fb  c745cc10000000  mov dword ptr [ebp - 0x34], 0x10
0x45a502  c745d001000000  mov dword ptr [ebp - 0x30], 1
0x45a509  ff15c4c24c00  call dword ptr [0x4cc2c4]
0x45a50f  8bf8          mov edi, eax
0x45a511  83ffff        cmp edi, -1
0x45a514  7512          jne 0x45a528
0x45a516  5f            pop edi
0x45a517  0bc0          or eax, eax
0x45a519  5b            pop ebx
0x45a51a  8b4dfc        mov ecx, dword ptr [ebp - 4]
0x45a51d  33cd          xor ecx, ebp
0x45a51f  e84d22ffff    call 0x44c771
0x45a524  8be5          mov esp, ebp
0x45a526  5d            pop ebp
0x45a527  c3            ret 
0x45a528  56            push esi
0x45a529  0f57c0        xorps xmm0, xmm0
0x45a52c  b802000000    mov eax, 2
0x45a531  680100007f    push 0x7f000001
0x45a536  660f1345dc    movlpd qword ptr [ebp - 0x24], xmm0
```

---

## `0x45c0d3` (77B)

IAT: `WS2_32.dll!WSAIoctl, WS2_32.dll!setsockopt`

```asm
0x45c0d3  83ec08        sub esp, 8
0x45c0d6  8d45f8        lea eax, [ebp - 8]
0x45c0d9  6a00          push 0
0x45c0db  6a00          push 0
0x45c0dd  50            push eax
0x45c0de  6a04          push 4
0x45c0e0  8d45fc        lea eax, [ebp - 4]
0x45c0e3  50            push eax
0x45c0e4  6a00          push 0
0x45c0e6  6a00          push 0
0x45c0e8  687b740440    push 0x4004747b
0x45c0ed  ff7508        push dword ptr [ebp + 8]
0x45c0f0  ff156cc24c00  call dword ptr [0x4cc26c]
0x45c0f6  85c0          test eax, eax
0x45c0f8  7519          jne 0x45c113
0x45c0fa  6a04          push 4
0x45c0fc  8d45fc        lea eax, [ebp - 4]
0x45c0ff  50            push eax
0x45c100  6801100000    push 0x1001
0x45c105  68ffff0000    push 0xffff
0x45c10a  ff7508        push dword ptr [ebp + 8]
0x45c10d  ff15c0c24c00  call dword ptr [0x4cc2c0]
0x45c113  8be5          mov esp, ebp
0x45c115  5d            pop ebp
0x45c116  c3            ret 
0x45c117  cc            int3 
0x45c118  cc            int3 
0x45c119  cc            int3 
0x45c11a  cc            int3 
0x45c11b  cc            int3 
```

---

## `0x45c480` (48B)

IAT: `WS2_32.dll!ioctlsocket`

```asm
0x45c480  55            push ebp
0x45c481  8bec          mov ebp, esp
0x45c483  51            push ecx
0x45c484  33c0          xor eax, eax
0x45c486  39450c        cmp dword ptr [ebp + 0xc], eax
0x45c489  0f95c0        setne al
0x45c48c  8945fc        mov dword ptr [ebp - 4], eax
0x45c48f  8d45fc        lea eax, [ebp - 4]
0x45c492  50            push eax
0x45c493  687e660480    push 0x8004667e
0x45c498  ff7508        push dword ptr [ebp + 8]
0x45c49b  ff15a8c24c00  call dword ptr [0x4cc2a8]
0x45c4a1  8be5          mov esp, ebp
0x45c4a3  5d            pop ebp
0x45c4a4  c3            ret 
0x45c4a5  cc            int3 
0x45c4a6  cc            int3 
0x45c4a7  cc            int3 
0x45c4a8  cc            int3 
0x45c4a9  cc            int3 
0x45c4aa  cc            int3 
0x45c4ab  cc            int3 
0x45c4ac  cc            int3 
0x45c4ad  cc            int3 
0x45c4ae  cc            int3 
0x45c4af  cc            int3 
```

---

## `0x45d7a3` (841B)

IAT: `WS2_32.dll!select`

```asm
0x45d7a3  81ec28030000  sub esp, 0x328
0x45d7a9  a140234d00    mov eax, dword ptr [0x4d2340]
0x45d7ae  33c5          xor eax, ebp
0x45d7b0  8945fc        mov dword ptr [ebp - 4], eax
0x45d7b3  8b4518        mov eax, dword ptr [ebp + 0x18]
0x45d7b6  c785dcfcffff00000000  mov dword ptr [ebp - 0x324], 0
0x45d7c0  8985e0fcffff  mov dword ptr [ebp - 0x320], eax
0x45d7c6  85c0          test eax, eax
0x45d7c8  7c1c          jl 0x45d7e6
0x45d7ca  7f0b          jg 0x45d7d7
0x45d7cc  8b5514        mov edx, dword ptr [ebp + 0x14]
0x45d7cf  81faffffff7f  cmp edx, 0x7fffffff
0x45d7d5  7212          jb 0x45d7e9
0x45d7d7  33c0          xor eax, eax
0x45d7d9  baffffff7f    mov edx, 0x7fffffff
0x45d7de  8985e0fcffff  mov dword ptr [ebp - 0x320], eax
0x45d7e4  eb03          jmp 0x45d7e9
0x45d7e6  8b5514        mov edx, dword ptr [ebp + 0x14]
0x45d7e9  8b4d08        mov ecx, dword ptr [ebp + 8]
0x45d7ec  53            push ebx
0x45d7ed  8b5d10        mov ebx, dword ptr [ebp + 0x10]
0x45d7f0  57            push edi
0x45d7f1  8b7d0c        mov edi, dword ptr [ebp + 0xc]
0x45d7f4  83f9ff        cmp ecx, -1
0x45d7f7  7522          jne 0x45d81b
0x45d7f9  83ffff        cmp edi, -1
0x45d7fc  751d          jne 0x45d81b
0x45d7fe  3bdf          cmp ebx, edi
0x45d800  7519          jne 0x45d81b
0x45d802  52            push edx
```

---

## `0x45db03` (797B)

IAT: `WS2_32.dll!select`

```asm
0x45db03  81ec28030000  sub esp, 0x328
0x45db09  a140234d00    mov eax, dword ptr [0x4d2340]
0x45db0e  33c5          xor eax, ebp
0x45db10  8945fc        mov dword ptr [ebp - 4], eax
0x45db13  8b5508        mov edx, dword ptr [ebp + 8]
0x45db16  8995e8fcffff  mov dword ptr [ebp - 0x318], edx
0x45db1c  53            push ebx
0x45db1d  8b5d10        mov ebx, dword ptr [ebp + 0x10]
0x45db20  899ddcfcffff  mov dword ptr [ebp - 0x324], ebx
0x45db26  85d2          test edx, edx
0x45db28  7414          je 0x45db3e
0x45db2a  8b4d0c        mov ecx, dword ptr [ebp + 0xc]
0x45db2d  33c0          xor eax, eax
0x45db2f  85c9          test ecx, ecx
0x45db31  740b          je 0x45db3e
0x45db33  833cc2ff      cmp dword ptr [edx + eax*8], -1
0x45db37  751d          jne 0x45db56
0x45db39  40            inc eax
0x45db3a  3bc1          cmp eax, ecx
0x45db3c  72f5          jb 0x45db33
0x45db3e  53            push ebx
0x45db3f  e8dc020000    call 0x45de20
0x45db44  83c404        add esp, 4
0x45db47  5b            pop ebx
0x45db48  8b4dfc        mov ecx, dword ptr [ebp - 4]
0x45db4b  33cd          xor ecx, ebp
0x45db4d  e81fecfeff    call 0x44c771
0x45db52  8be5          mov esp, ebp
0x45db54  5d            pop ebp
0x45db55  c3            ret 
```

---

## `0x45de20` (48B)

IAT: `KERNEL32.dll!Sleep, WS2_32.dll!WSASetLastError`

```asm
0x45de20  55            push ebp
0x45de21  8bec          mov ebp, esp
0x45de23  8b4508        mov eax, dword ptr [ebp + 8]
0x45de26  85c0          test eax, eax
0x45de28  7419          je 0x45de43
0x45de2a  7910          jns 0x45de3c
0x45de2c  6826270000    push 0x2726
0x45de31  ff1570c24c00  call dword ptr [0x4cc270]
0x45de37  83c8ff        or eax, 0xffffffff
0x45de3a  5d            pop ebp
0x45de3b  c3            ret 
0x45de3c  50            push eax
0x45de3d  ff1528c14c00  call dword ptr [0x4cc128]
0x45de43  33c0          xor eax, eax
0x45de45  5d            pop ebp
0x45de46  c3            ret 
0x45de47  cc            int3 
0x45de48  cc            int3 
0x45de49  cc            int3 
0x45de4a  cc            int3 
0x45de4b  cc            int3 
0x45de4c  cc            int3 
0x45de4d  cc            int3 
0x45de4e  cc            int3 
0x45de4f  cc            int3 
```

---

## `0x461199` (503B)

IAT: `WS2_32.dll!WSASetLastError, WS2_32.dll!freeaddrinfo, WS2_32.dll!getaddrinfo`

```asm
0x461199  56            push esi
0x46119a  57            push edi
0x46119b  33ff          xor edi, edi
0x46119d  8938          mov dword ptr [eax], edi
0x46119f  8d45ec        lea eax, [ebp - 0x14]
0x4611a2  50            push eax
0x4611a3  ff7510        push dword ptr [ebp + 0x10]
0x4611a6  897df8        mov dword ptr [ebp - 8], edi
0x4611a9  ff750c        push dword ptr [ebp + 0xc]
0x4611ac  897df0        mov dword ptr [ebp - 0x10], edi
0x4611af  ff7508        push dword ptr [ebp + 8]
0x4611b2  ff1590c24c00  call dword ptr [0x4cc290]
0x4611b8  8bf0          mov esi, eax
0x4611ba  8975fc        mov dword ptr [ebp - 4], esi
0x4611bd  85f6          test esi, esi
0x4611bf  0f853d010000  jne 0x461302
0x4611c5  8b75ec        mov esi, dword ptr [ebp - 0x14]
0x4611c8  85f6          test esi, esi
0x4611ca  0f84a1010000  je 0x461371
0x4611d0  53            push ebx
0x4611d1  8b4604        mov eax, dword ptr [esi + 4]
0x4611d4  83f802        cmp eax, 2
0x4611d7  7507          jne 0x4611e0
0x4611d9  b810000000    mov eax, 0x10
0x4611de  eb0e          jmp 0x4611ee
0x4611e0  83f817        cmp eax, 0x17
0x4611e3  0f85dd000000  jne 0x4612c6
0x4611e9  b81c000000    mov eax, 0x1c
0x4611ee  837e1800      cmp dword ptr [esi + 0x18], 0
0x4611f2  8945f4        mov dword ptr [ebp - 0xc], eax
```

---

## `0x461393` (397B)

IAT: `WS2_32.dll!htons`

```asm
0x461393  83ec14        sub esp, 0x14
0x461396  53            push ebx
0x461397  8b5d08        mov ebx, dword ptr [ebp + 8]
0x46139a  33c9          xor ecx, ecx
0x46139c  c745f000000000  mov dword ptr [ebp - 0x10], 0
0x4613a3  894dfc        mov dword ptr [ebp - 4], ecx
0x4613a6  85db          test ebx, ebx
0x4613a8  7507          jne 0x4613b1
0x4613aa  33c0          xor eax, eax
0x4613ac  5b            pop ebx
0x4613ad  8be5          mov esp, ebp
0x4613af  5d            pop ebp
0x4613b0  c3            ret 
0x4613b1  8b430c        mov eax, dword ptr [ebx + 0xc]
0x4613b4  8b00          mov eax, dword ptr [eax]
0x4613b6  8945f8        mov dword ptr [ebp - 8], eax
0x4613b9  85c0          test eax, eax
0x4613bb  0f844b010000  je 0x46150c
0x4613c1  56            push esi
0x4613c2  894dec        mov dword ptr [ebp - 0x14], ecx
0x4613c5  ba10000000    mov edx, 0x10
0x4613ca  57            push edi
0x4613cb  0f1f440000    nop dword ptr [eax + eax]
0x4613d0  66837b0817    cmp word ptr [ebx + 8], 0x17
0x4613d5  b81c000000    mov eax, 0x1c
0x4613da  8b35a4224d00  mov esi, dword ptr [0x4d22a4]
0x4613e0  8bce          mov ecx, esi
0x4613e2  6a20          push 0x20
0x4613e4  0f45c2        cmovne eax, edx
0x4613e7  6a01          push 1
```

---

## `0x4624f3` (653B)

IAT: `WS2_32.dll!WSAGetLastError`

```asm
0x4624f3  83ec58        sub esp, 0x58
0x4624f6  a140234d00    mov eax, dword ptr [0x4d2340]
0x4624fb  33c5          xor eax, ebp
0x4624fd  8945fc        mov dword ptr [ebp - 4], eax
0x462500  8b550c        mov edx, dword ptr [ebp + 0xc]
0x462503  8b4d10        mov ecx, dword ptr [ebp + 0x10]
0x462506  8b4508        mov eax, dword ptr [ebp + 8]
0x462509  894db8        mov dword ptr [ebp - 0x48], ecx
0x46250c  8b4d18        mov ecx, dword ptr [ebp + 0x18]
0x46250f  894dc8        mov dword ptr [ebp - 0x38], ecx
0x462512  8d4a46        lea ecx, [edx + 0x46]
0x462515  c1e104        shl ecx, 4
0x462518  03c8          add ecx, eax
0x46251a  8955bc        mov dword ptr [ebp - 0x44], edx
0x46251d  53            push ebx
0x46251e  8b5d14        mov ebx, dword ptr [ebp + 0x14]
0x462521  56            push esi
0x462522  8b5108        mov edx, dword ptr [ecx + 8]
0x462525  83ceff        or esi, 0xffffffff
0x462528  57            push edi
0x462529  8945b4        mov dword ptr [ebp - 0x4c], eax
0x46252c  894dc4        mov dword ptr [ebp - 0x3c], ecx
0x46252f  837a1000      cmp dword ptr [edx + 0x10], 0
0x462533  753e          jne 0x462573
0x462535  8d4208        lea eax, [edx + 8]
0x462538  50            push eax
0x462539  a15c4f4d00    mov eax, dword ptr [0x4d4f5c]
0x46253e  6a04          push 4
0x462540  ff7204        push dword ptr [edx + 4]
0x462543  8b782c        mov edi, dword ptr [eax + 0x2c]
```

---

## `0x46501a` (518B)

IAT: `WS2_32.dll!WSAGetLastError`

```asm
0x46501a  56            push esi
0x46501b  57            push edi
0x46501c  8b7d0c        mov edi, dword ptr [ebp + 0xc]
0x46501f  8b0b          mov ecx, dword ptr [ebx]
0x465021  894dfc        mov dword ptr [ebp - 4], ecx
0x465024  8b84bb20040000  mov eax, dword ptr [ebx + edi*4 + 0x420]
0x46502b  8d7746        lea esi, [edi + 0x46]
0x46502e  c1e604        shl esi, 4
0x465031  03f3          add esi, ebx
0x465033  8945f8        mov dword ptr [ebp - 8], eax
0x465036  833e02        cmp dword ptr [esi], 2
0x465039  750f          jne 0x46504a
0x46503b  8b4514        mov eax, dword ptr [ebp + 0x14]
0x46503e  5f            pop edi
0x46503f  5e            pop esi
0x465040  5b            pop ebx
0x465041  c60001        mov byte ptr [eax], 1
0x465044  33c0          xor eax, eax
0x465046  8be5          mov esp, ebp
0x465048  5d            pop ebp
0x465049  c3            ret 
0x46504a  837e0400      cmp dword ptr [esi + 4], 0
0x46504e  7534          jne 0x465084
0x465050  6a01          push 1
0x465052  6a00          push 0
0x465054  51            push ecx
0x465055  e8863bfeff    call 0x448be0
0x46505a  83c40c        add esp, 0xc
0x46505d  85d2          test edx, edx
0x46505f  0f8c99010000  jl 0x4651fe
```

---

## `0x47e643` (397B)

IAT: `WS2_32.dll!htons`

```asm
0x47e643  83ec14        sub esp, 0x14
0x47e646  8b4508        mov eax, dword ptr [ebp + 8]
0x47e649  53            push ebx
0x47e64a  33db          xor ebx, ebx
0x47e64c  c745f400000000  mov dword ptr [ebp - 0xc], 0
0x47e653  85c0          test eax, eax
0x47e655  7505          jne 0x47e65c
0x47e657  5b            pop ebx
0x47e658  8be5          mov esp, ebp
0x47e65a  5d            pop ebp
0x47e65b  c3            ret 
0x47e65c  895df0        mov dword ptr [ebp - 0x10], ebx
0x47e65f  395804        cmp dword ptr [eax + 4], ebx
0x47e662  0f8e5c010000  jle 0x47e7c4
0x47e668  ba02000000    mov edx, 2
0x47e66d  83c00c        add eax, 0xc
0x47e670  56            push esi
0x47e671  8945fc        mov dword ptr [ebp - 4], eax
0x47e674  57            push edi
0x47e675  8d720e        lea esi, [edx + 0xe]
0x47e678  0f1f840000000000  nop dword ptr [eax + eax]
0x47e680  8b48fc        mov ecx, dword ptr [eax - 4]
0x47e683  b817000000    mov eax, 0x17
0x47e688  83f91c        cmp ecx, 0x1c
0x47e68b  6a20          push 0x20
0x47e68d  0f45c2        cmovne eax, edx
0x47e690  0fb7c0        movzx eax, ax
0x47e693  8945ec        mov dword ptr [ebp - 0x14], eax
0x47e696  b81c000000    mov eax, 0x1c
0x47e69b  0f45c6        cmovne eax, esi
```

---

## `0x47f69f` (2907B)

IAT: `WS2_32.dll!htons, WS2_32.dll!ntohs`

```asm
0x47f69f  56            push esi
0x47f6a0  57            push edi
0x47f6a1  c7856cffffff00000000  mov dword ptr [ebp - 0x94], 0
0x47f6ab  8b3b          mov edi, dword ptr [ebx]
0x47f6ad  8b848320040000  mov eax, dword ptr [ebx + eax*4 + 0x420]
0x47f6b4  8945ac        mov dword ptr [ebp - 0x54], eax
0x47f6b7  89bd70ffffff  mov dword ptr [ebp - 0x90], edi
0x47f6bd  8b872c0a0000  mov eax, dword ptr [edi + 0xa2c]
0x47f6c3  85c0          test eax, eax
0x47f6c5  c78574ffffff00000000  mov dword ptr [ebp - 0x8c], 0
0x47f6cf  0f45c8        cmovne ecx, eax
0x47f6d2  8bf1          mov esi, ecx
0x47f6d4  894d90        mov dword ptr [ebp - 0x70], ecx
0x47f6d7  8d5601        lea edx, [esi + 1]
0x47f6da  660f1f440000  nop word ptr [eax + eax]
0x47f6e0  8a06          mov al, byte ptr [esi]
0x47f6e2  46            inc esi
0x47f6e3  84c0          test al, al
0x47f6e5  75f9          jne 0x47f6e0
0x47f6e7  2bf2          sub esi, edx
0x47f6e9  6a2f          push 0x2f
0x47f6eb  51            push ecx
0x47f6ec  89758c        mov dword ptr [ebp - 0x74], esi
0x47f6ef  e80c670000    call 0x485e00
0x47f6f4  83c408        add esp, 8
0x47f6f7  85c0          test eax, eax
0x47f6f9  7437          je 0x47f732
0x47f6fb  ff7590        push dword ptr [ebp - 0x70]
0x47f6fe  8b35a0224d00  mov esi, dword ptr [0x4d22a0]
0x47f704  8bce          mov ecx, esi
```

---

