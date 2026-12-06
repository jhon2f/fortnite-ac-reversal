# svc.exe — TPM / Service / Crypto function disasm

---

## TPM (0 fns)

## Service (17 fns)

### `0x41b106` (1739B)

IAT: `ADVAPI32.dll!CloseServiceHandle, ADVAPI32.dll!OpenSCManagerW, KERNEL32.dll!GetLastError, KERNEL32.dll!Sleep`

```asm
0x41b106  81eca8000000  sub esp, 0xa8
0x41b10c  894de0        mov dword ptr [ebp - 0x20], ecx
0x41b10f  8b550c        mov edx, dword ptr [ebp + 0xc]
0x41b112  8965e4        mov dword ptr [ebp - 0x1c], esp
0x41b115  c745f0ffffffff  mov dword ptr [ebp - 0x10], 0xffffffff
0x41b11c  8d45e8        lea eax, [ebp - 0x18]
0x41b11f  c745ec10374200  mov dword ptr [ebp - 0x14], 0x423710
0x41b126  648b0d00000000  mov ecx, dword ptr fs:[0]
0x41b12d  894de8        mov dword ptr [ebp - 0x18], ecx
0x41b130  64a300000000  mov dword ptr fs:[0], eax
0x41b136  0f57c0        xorps xmm0, xmm0
0x41b139  0f11854cffffff  movups xmmword ptr [ebp - 0xb4], xmm0
0x41b140  c7855cffffff00000000  mov dword ptr [ebp - 0xa4], 0
0x41b14a  c78560ffffff07000000  mov dword ptr [ebp - 0xa0], 7
0x41b154  0f118564ffffff  movups xmmword ptr [ebp - 0x9c], xmm0
0x41b15b  c78574ffffff00000000  mov dword ptr [ebp - 0x8c], 0
0x41b165  c78578ffffff07000000  mov dword ptr [ebp - 0x88], 7
0x41b16f  0f11857cffffff  movups xmmword ptr [ebp - 0x84], xmm0
0x41b176  c7458c00000000  mov dword ptr [ebp - 0x74], 0
0x41b17d  c7459007000000  mov dword ptr [ebp - 0x70], 7
0x41b184  c7421000000000  mov dword ptr [edx + 0x10], 0
0x41b18b  837a1408      cmp dword ptr [edx + 0x14], 8
0x41b18f  89d0          mov eax, edx
0x41b191  7202          jb 0x41b195
0x41b193  8b02          mov eax, dword ptr [edx]
0x41b195  66c7000000    mov word ptr [eax], 0
0x41b19a  c745f000000000  mov dword ptr [ebp - 0x10], 0
0x41b1a1  8d8564ffffff  lea eax, [ebp - 0x9c]
0x41b1a7  50            push eax
0x41b1a8  6a01          push 1
```

---

### `0x41ed00` (171B)

IAT: `ADVAPI32.dll!CreateServiceW`

```asm
0x41ed00  83ec10        sub esp, 0x10
0x41ed03  89c6          mov esi, eax
0x41ed05  eb1d          jmp 0x41ed24
0x41ed07  8d5001        lea edx, [eax + 1]
0x41ed0a  8955bc        mov dword ptr [ebp - 0x44], edx
0x41ed0d  89f2          mov edx, esi
0x41ed0f  83f908        cmp ecx, 8
0x41ed12  7203          jb 0x41ed17
0x41ed14  8b55ac        mov edx, dword ptr [ebp - 0x54]
0x41ed17  66c704422200  mov word ptr [edx + eax*2], 0x22
0x41ed1d  66c74442020000  mov word ptr [edx + eax*2 + 2], 0
0x41ed24  8b4510        mov eax, dword ptr [ebp + 0x10]
0x41ed27  f20f104610    movsd xmm0, qword ptr [esi + 0x10]
0x41ed2c  f20f1145d8    movsd qword ptr [ebp - 0x28], xmm0
0x41ed31  0f1006        movups xmm0, xmmword ptr [esi]
0x41ed34  0f1145c8      movups xmmword ptr [ebp - 0x38], xmm0
0x41ed38  c7461000000000  mov dword ptr [esi + 0x10], 0
0x41ed3f  c7461407000000  mov dword ptr [esi + 0x14], 7
0x41ed46  66c7060000    mov word ptr [esi], 0
0x41ed4b  837ddc08      cmp dword ptr [ebp - 0x24], 8
0x41ed4f  720e          jb 0x41ed5f
0x41ed51  8b4dc8        mov ecx, dword ptr [ebp - 0x38]
0x41ed54  8b5d0c        mov ebx, dword ptr [ebp + 0xc]
0x41ed57  83781408      cmp dword ptr [eax + 0x14], 8
0x41ed5b  730e          jae 0x41ed6b
0x41ed5d  eb0e          jmp 0x41ed6d
0x41ed5f  8d4dc8        lea ecx, [ebp - 0x38]
0x41ed62  8b5d0c        mov ebx, dword ptr [ebp + 0xc]
0x41ed65  83781408      cmp dword ptr [eax + 0x14], 8
0x41ed69  7202          jb 0x41ed6d
```

---

### `0x41ee81` (39B)

IAT: `ADVAPI32.dll!ChangeServiceConfig2W`

```asm
0x41ee81  83ec08        sub esp, 8
0x41ee84  837ddc08      cmp dword ptr [ebp - 0x24], 8
0x41ee88  7203          jb 0x41ee8d
0x41ee8a  8b7dc8        mov edi, dword ptr [ebp - 0x38]
0x41ee8d  897dc4        mov dword ptr [ebp - 0x3c], edi
0x41ee90  8d45c4        lea eax, [ebp - 0x3c]
0x41ee93  89442408      mov dword ptr [esp + 8], eax
0x41ee97  893424        mov dword ptr [esp], esi
0x41ee9a  c744240401000000  mov dword ptr [esp + 4], 1
0x41eea2  ff159cc14c00  call dword ptr [0x4cc19c]
```

---

### `0x41eea8` (12B)

IAT: `ADVAPI32.dll!CloseServiceHandle`

```asm
0x41eea8  83ec0c        sub esp, 0xc
0x41eeab  893424        mov dword ptr [esp], esi
0x41eeae  ff15a0c14c00  call dword ptr [0x4cc1a0]
```

---

### `0x4241e6` (218B)

IAT: `ADVAPI32.dll!CloseServiceHandle, KERNEL32.dll!CloseHandle, KERNEL32.dll!UnmapViewOfFile`

```asm
0x4241e6  83ec2c        sub esp, 0x2c
0x4241e9  89cf          mov edi, ecx
0x4241eb  8965e4        mov dword ptr [ebp - 0x1c], esp
0x4241ee  c745f0ffffffff  mov dword ptr [ebp - 0x10], 0xffffffff
0x4241f5  8d45e8        lea eax, [ebp - 0x18]
0x4241f8  c745ec20a14200  mov dword ptr [ebp - 0x14], 0x42a120
0x4241ff  648b0d00000000  mov ecx, dword ptr fs:[0]
0x424206  894de8        mov dword ptr [ebp - 0x18], ecx
0x424209  64a300000000  mov dword ptr fs:[0], eax
0x42420f  8b07          mov eax, dword ptr [edi]
0x424211  85c0          test eax, eax
0x424213  7407          je 0x42421c
0x424215  50            push eax
0x424216  ff1530bf4c00  call dword ptr [0x4cbf30]
0x42421c  8b4708        mov eax, dword ptr [edi + 8]
0x42421f  85c0          test eax, eax
0x424221  7407          je 0x42422a
0x424223  50            push eax
0x424224  ff1554c14c00  call dword ptr [0x4cc154]
0x42422a  8b4704        mov eax, dword ptr [edi + 4]
0x42422d  85c0          test eax, eax
0x42422f  7407          je 0x424238
0x424231  50            push eax
0x424232  ff1530bf4c00  call dword ptr [0x4cbf30]
0x424238  8b470c        mov eax, dword ptr [edi + 0xc]
0x42423b  85c0          test eax, eax
0x42423d  7407          je 0x424246
0x42423f  50            push eax
0x424240  ff1530bf4c00  call dword ptr [0x4cbf30]
0x424246  8b4710        mov eax, dword ptr [edi + 0x10]
```

---

### `0x428513` (600B)

IAT: `ADVAPI32.dll!CreateServiceW, ADVAPI32.dll!StartServiceW, KERNEL32.dll!GetLastError`

```asm
0x428513  83ec34        sub esp, 0x34
0x428516  0f57c0        xorps xmm0, xmm0
0x428519  0f11442420    movups xmmword ptr [esp + 0x20], xmm0
0x42851e  8944241c      mov dword ptr [esp + 0x1c], eax
0x428522  0f280540194b00  movaps xmm0, xmmword ptr [0x4b1940]
0x428529  0f1144240c    movups xmmword ptr [esp + 0xc], xmm0
0x42852e  893424        mov dword ptr [esp], esi
0x428531  c744243000000000  mov dword ptr [esp + 0x30], 0
0x428539  c74424084cd24b00  mov dword ptr [esp + 8], 0x4bd24c
0x428541  c74424044cd24b00  mov dword ptr [esp + 4], 0x4bd24c
0x428549  ff15b0c14c00  call dword ptr [0x4cc1b0]
0x42854f  85c0          test eax, eax
0x428551  0f8413010000  je 0x42866a
0x428557  89c7          mov edi, eax
0x428559  6a00          push 0
0x42855b  6a00          push 0
0x42855d  50            push eax
0x42855e  ff1530c24c00  call dword ptr [0x4cc230]
0x428564  85c0          test eax, eax
0x428566  0f853c020000  jne 0x4287a8
0x42856c  ff1508c04c00  call dword ptr [0x4cc008]
0x428572  3d20040000    cmp eax, 0x420
0x428577  0f842b020000  je 0x4287a8
0x42857d  ff1508c04c00  call dword ptr [0x4cc008]
0x428583  8d4ddc        lea ecx, [ebp - 0x24]
0x428586  50            push eax
0x428587  68dae64b00    push 0x4be6da
0x42858c  51            push ecx
0x42858d  e8fe1f0000    call 0x42a590
0x428592  83c40c        add esp, 0xc
```

---

### `0x42876b` (80B)

IAT: `ADVAPI32.dll!CloseServiceHandle, ADVAPI32.dll!DeleteService`

```asm
0x42876b  45            inc ebp
0x42876c  0200          add al, byte ptr [eax]
0x42876e  0000          add byte ptr [eax], al
0x428770  81fb00100000  cmp ebx, 0x1000
0x428776  7216          jb 0x42878e
0x428778  8b51fc        mov edx, dword ptr [ecx - 4]
0x42877b  83c1fc        add ecx, -4
0x42877e  29d1          sub ecx, edx
0x428780  83f920        cmp ecx, 0x20
0x428783  7336          jae 0x4287bb
0x428785  01c0          add eax, eax
0x428787  83c025        add eax, 0x25
0x42878a  89c3          mov ebx, eax
0x42878c  89d1          mov ecx, edx
0x42878e  53            push ebx
0x42878f  51            push ecx
0x428790  e88f3f0200    call 0x44c724
0x428795  83c408        add esp, 8
0x428798  57            push edi
0x428799  ff15d0c14c00  call dword ptr [0x4cc1d0]
0x42879f  57            push edi
0x4287a0  ff15a0c14c00  call dword ptr [0x4cc1a0]
0x4287a6  31ff          xor edi, edi
0x4287a8  56            push esi
0x4287a9  ff15a0c14c00  call dword ptr [0x4cc1a0]
0x4287af  89f8          mov eax, edi
0x4287b1  83c41c        add esp, 0x1c
0x4287b4  5e            pop esi
0x4287b5  5f            pop edi
0x4287b6  5b            pop ebx
```

---

### `0x42b656` (569B)

IAT: `ADVAPI32.dll!RegisterServiceCtrlHandlerExW, ADVAPI32.dll!SetServiceStatus, KERNEL32.dll!GetLastError, KERNEL32.dll!GetModuleFileNameW`

```asm
0x42b656  81ec4c020000  sub esp, 0x24c
0x42b65c  8965e4        mov dword ptr [ebp - 0x1c], esp
0x42b65f  c745f0ffffffff  mov dword ptr [ebp - 0x10], 0xffffffff
0x42b666  8d45e8        lea eax, [ebp - 0x18]
0x42b669  c745ecc0c64200  mov dword ptr [ebp - 0x14], 0x42c6c0
0x42b670  648b0d00000000  mov ecx, dword ptr fs:[0]
0x42b677  894de8        mov dword ptr [ebp - 0x18], ecx
0x42b67a  64a300000000  mov dword ptr fs:[0], eax
0x42b680  6a00          push 0
0x42b682  6830c44200    push 0x42c430
0x42b687  684ce14b00    push 0x4be14c
0x42b68c  ff1518c24c00  call dword ptr [0x4cc218]
0x42b692  a360464d00    mov dword ptr [0x4d4660], eax
0x42b697  85c0          test eax, eax
0x42b699  0f84b6010000  je 0x42b855
0x42b69f  8b750c        mov esi, dword ptr [ebp + 0xc]
0x42b6a2  8b5d08        mov ebx, dword ptr [ebp + 8]
0x42b6a5  c70580464d0000000000  mov dword ptr [0x4d4680], 0
0x42b6af  c70588464d0088130000  mov dword ptr [0x4d4688], 0x1388
0x42b6b9  f20f1005401a4b00  movsd xmm0, qword ptr [0x4b1a40]
0x42b6c1  0f290570464d00  movaps xmmword ptr [0x4d4670], xmm0
0x42b6c8  8b0d90224d00  mov ecx, dword ptr [0x4d2290]
0x42b6ce  8d5101        lea edx, [ecx + 1]
0x42b6d1  891590224d00  mov dword ptr [0x4d2290], edx
0x42b6d7  890d84464d00  mov dword ptr [0x4d4684], ecx
0x42b6dd  6870464d00    push 0x4d4670
0x42b6e2  50            push eax
0x42b6e3  ff1528c24c00  call dword ptr [0x4cc228]
0x42b6e9  bf57000000    mov edi, 0x57
0x42b6ee  83fb03        cmp ebx, 3
```

---

### `0x42c430` (128B)

IAT: `ADVAPI32.dll!SetServiceStatus`

```asm
0x42c430  55            push ebp
0x42c431  89e5          mov ebp, esp
0x42c433  8b4508        mov eax, dword ptr [ebp + 8]
0x42c436  83f804        cmp eax, 4
0x42c439  7464          je 0x42c49f
0x42c43b  83f801        cmp eax, 1
0x42c43e  7556          jne 0x42c496
0x42c440  c70574464d0003000000  mov dword ptr [0x4d4674], 3
0x42c44a  c7057c464d0000000000  mov dword ptr [0x4d467c], 0
0x42c454  c70588464d0000000000  mov dword ptr [0x4d4688], 0
0x42c45e  c70578464d0001000000  mov dword ptr [0x4d4678], 1
0x42c468  a190224d00    mov eax, dword ptr [0x4d2290]
0x42c46d  8d4801        lea ecx, [eax + 1]
0x42c470  890d90224d00  mov dword ptr [0x4d2290], ecx
0x42c476  a384464d00    mov dword ptr [0x4d4684], eax
0x42c47b  6870464d00    push 0x4d4670
0x42c480  ff3560464d00  push dword ptr [0x4d4660]
0x42c486  ff1528c24c00  call dword ptr [0x4cc228]
0x42c48c  b9e0454d00    mov ecx, 0x4d45e0
0x42c491  e86a80ffff    call 0x424500
0x42c496  b878000000    mov eax, 0x78
0x42c49b  5d            pop ebp
0x42c49c  c21000        ret 0x10
0x42c49f  31c0          xor eax, eax
0x42c4a1  5d            pop ebp
0x42c4a2  c21000        ret 0x10
0x42c4a5  cc            int3 
0x42c4a6  cc            int3 
0x42c4a7  cc            int3 
0x42c4a8  cc            int3 
```

---

### `0x430bc6` (254B)

IAT: `ADVAPI32.dll!CloseServiceHandle, ADVAPI32.dll!OpenSCManagerW, ADVAPI32.dll!OpenServiceW`

```asm
0x430bc6  83ec44        sub esp, 0x44
0x430bc9  8b7508        mov esi, dword ptr [ebp + 8]
0x430bcc  837e1000      cmp dword ptr [esi + 0x10], 0
0x430bd0  7475          je 0x430c47
0x430bd2  6a01          push 1
0x430bd4  6a00          push 0
0x430bd6  6a00          push 0
0x430bd8  ff15e8c14c00  call dword ptr [0x4cc1e8]
0x430bde  85c0          test eax, eax
0x430be0  0f840e030000  je 0x430ef4
0x430be6  837e1408      cmp dword ptr [esi + 0x14], 8
0x430bea  7202          jb 0x430bee
0x430bec  8b36          mov esi, dword ptr [esi]
0x430bee  6a04          push 4
0x430bf0  56            push esi
0x430bf1  50            push eax
0x430bf2  89c6          mov esi, eax
0x430bf4  ff15ecc14c00  call dword ptr [0x4cc1ec]
0x430bfa  8945dc        mov dword ptr [ebp - 0x24], eax
0x430bfd  85c0          test eax, eax
0x430bff  744d          je 0x430c4e
0x430c01  8975d8        mov dword ptr [ebp - 0x28], esi
0x430c04  e8bc210200    call 0x452dc5
0x430c09  89c7          mov edi, eax
0x430c0b  89d6          mov esi, edx
0x430c0d  e89c210200    call 0x452dae
0x430c12  89d3          mov ebx, edx
0x430c14  89f9          mov ecx, edi
0x430c16  81f100366e01  xor ecx, 0x16e3600
0x430c1c  09f1          or ecx, esi
```

---

### `0x430d1c` (484B)

IAT: `ADVAPI32.dll!QueryServiceStatus, KERNEL32.dll!Sleep`

```asm
0x430d1c  56            push esi
0x430d1d  57            push edi
0x430d1e  52            push edx
0x430d1f  50            push eax
0x430d20  e81bbb0100    call 0x44c840
0x430d25  0345f0        add eax, dword ptr [ebp - 0x10]
0x430d28  8945f0        mov dword ptr [ebp - 0x10], eax
0x430d2b  1355e0        adc edx, dword ptr [ebp - 0x20]
0x430d2e  8955e0        mov dword ptr [ebp - 0x20], edx
0x430d31  8d45b0        lea eax, [ebp - 0x50]
0x430d34  50            push eax
0x430d35  ff75dc        push dword ptr [ebp - 0x24]
0x430d38  ff15f4c14c00  call dword ptr [0x4cc1f4]
0x430d3e  b301          mov bl, 1
0x430d40  85c0          test eax, eax
0x430d42  753a          jne 0x430d7e
0x430d44  c745ec00000000  mov dword ptr [ebp - 0x14], 0
0x430d4b  e98d010000    jmp 0x430edd
0x430d50  8b750c        mov esi, dword ptr [ebp + 0xc]
0x430d53  29c6          sub esi, eax
0x430d55  8b4510        mov eax, dword ptr [ebp + 0x10]
0x430d58  19d0          sbb eax, edx
0x430d5a  39ce          cmp esi, ecx
0x430d5c  83d800        sbb eax, 0
0x430d5f  0f4df1        cmovge esi, ecx
0x430d62  56            push esi
0x430d63  ff1528c14c00  call dword ptr [0x4cc128]
0x430d69  8d45b0        lea eax, [ebp - 0x50]
0x430d6c  50            push eax
0x430d6d  ff75dc        push dword ptr [ebp - 0x24]
```

---

### `0x430f06` (121B)

IAT: `ADVAPI32.dll!CloseServiceHandle, ADVAPI32.dll!OpenSCManagerW, ADVAPI32.dll!OpenServiceW`

```asm
0x430f06  83ec1c        sub esp, 0x1c
0x430f09  8b750c        mov esi, dword ptr [ebp + 0xc]
0x430f0c  8b7d08        mov edi, dword ptr [ebp + 8]
0x430f0f  c7461000000000  mov dword ptr [esi + 0x10], 0
0x430f16  837e1408      cmp dword ptr [esi + 0x14], 8
0x430f1a  89f0          mov eax, esi
0x430f1c  7202          jb 0x430f20
0x430f1e  8b06          mov eax, dword ptr [esi]
0x430f20  66c7000000    mov word ptr [eax], 0
0x430f25  837f1000      cmp dword ptr [edi + 0x10], 0
0x430f29  744a          je 0x430f75
0x430f2b  6a01          push 1
0x430f2d  6a00          push 0
0x430f2f  6a00          push 0
0x430f31  ff15e8c14c00  call dword ptr [0x4cc1e8]
0x430f37  85c0          test eax, eax
0x430f39  746a          je 0x430fa5
0x430f3b  837f1408      cmp dword ptr [edi + 0x14], 8
0x430f3f  7202          jb 0x430f43
0x430f41  8b3f          mov edi, dword ptr [edi]
0x430f43  6820000100    push 0x10020
0x430f48  57            push edi
0x430f49  8945f0        mov dword ptr [ebp - 0x10], eax
0x430f4c  50            push eax
0x430f4d  ff15ecc14c00  call dword ptr [0x4cc1ec]
0x430f53  85c0          test eax, eax
0x430f55  0f84ec000000  je 0x431047
0x430f5b  89c7          mov edi, eax
0x430f5d  56            push esi
0x430f5e  50            push eax
```

---

### `0x430f7f` (477B)

IAT: `ADVAPI32.dll!CloseServiceHandle, KERNEL32.dll!GetLastError`

```asm
0x430f7f  83ec0c        sub esp, 0xc
0x430f82  0fb645d8      movzx eax, byte ptr [ebp - 0x28]
0x430f86  88442404      mov byte ptr [esp + 4], al
0x430f8a  c7442408cad24b00  mov dword ptr [esp + 8], 0x4bd2ca
0x430f92  c7042412000000  mov dword ptr [esp], 0x12
0x430f99  89f1          mov ecx, esi
0x430f9b  e810a5fdff    call 0x40b4b0
0x430fa0  e99b000000    jmp 0x431040
0x430fa5  ff1508c04c00  call dword ptr [0x4cc008]
0x430fab  8d7dd8        lea edi, [ebp - 0x28]
0x430fae  50            push eax
0x430faf  68aad74b00    push 0x4bd7aa
0x430fb4  57            push edi
0x430fb5  e8d695ffff    call 0x42a590
0x430fba  83c40c        add esp, 0xc
0x430fbd  39fe          cmp esi, edi
0x430fbf  0f8405010000  je 0x4310ca
0x430fc5  8b4614        mov eax, dword ptr [esi + 0x14]
0x430fc8  83f808        cmp eax, 8
0x430fcb  7235          jb 0x431002
0x430fcd  8b0e          mov ecx, dword ptr [esi]
0x430fcf  8d3c4502000000  lea edi, [eax*2 + 2]
0x430fd6  81ff00100000  cmp edi, 0x1000
0x430fdc  721a          jb 0x430ff8
0x430fde  8b51fc        mov edx, dword ptr [ecx - 4]
0x430fe1  83c1fc        add ecx, -4
0x430fe4  29d1          sub ecx, edx
0x430fe6  83f920        cmp ecx, 0x20
0x430fe9  0f836d010000  jae 0x43115c
0x430fef  01c0          add eax, eax
```

---

### `0x431186` (204B)

IAT: `ADVAPI32.dll!ControlService, ADVAPI32.dll!DeleteService, KERNEL32.dll!GetLastError`

```asm
0x431186  83ec34        sub esp, 0x34
0x431189  8b750c        mov esi, dword ptr [ebp + 0xc]
0x43118c  8b7d08        mov edi, dword ptr [ebp + 8]
0x43118f  c7461000000000  mov dword ptr [esi + 0x10], 0
0x431196  837e1408      cmp dword ptr [esi + 0x14], 8
0x43119a  89f0          mov eax, esi
0x43119c  7202          jb 0x4311a0
0x43119e  8b06          mov eax, dword ptr [esi]
0x4311a0  66c7000000    mov word ptr [eax], 0
0x4311a5  85ff          test edi, edi
0x4311a7  0f849f000000  je 0x43124c
0x4311ad  8d45c0        lea eax, [ebp - 0x40]
0x4311b0  50            push eax
0x4311b1  6a01          push 1
0x4311b3  57            push edi
0x4311b4  ff15a4c14c00  call dword ptr [0x4cc1a4]
0x4311ba  57            push edi
0x4311bb  ff15d0c14c00  call dword ptr [0x4cc1d0]
0x4311c1  b301          mov bl, 1
0x4311c3  85c0          test eax, eax
0x4311c5  0f85d7000000  jne 0x4312a2
0x4311cb  ff1508c04c00  call dword ptr [0x4cc008]
0x4311d1  3d30040000    cmp eax, 0x430
0x4311d6  0f84c6000000  je 0x4312a2
0x4311dc  ff1508c04c00  call dword ptr [0x4cc008]
0x4311e2  8d7ddc        lea edi, [ebp - 0x24]
0x4311e5  50            push eax
0x4311e6  68c4d94b00    push 0x4bd9c4
0x4311eb  57            push edi
0x4311ec  e89f93ffff    call 0x42a590
```

---

### `0x431306` (362B)

IAT: `ADVAPI32.dll!GetSecurityDescriptorDacl, ADVAPI32.dll!LookupAccountSidW, ADVAPI32.dll!OpenSCManagerW, ADVAPI32.dll!OpenServiceW, ADVAPI32.dll!QueryServiceObjectSecurity`

```asm
0x431306  81ec80000000  sub esp, 0x80
0x43130c  8b7d0c        mov edi, dword ptr [ebp + 0xc]
0x43130f  8b7508        mov esi, dword ptr [ebp + 8]
0x431312  c745c000000000  mov dword ptr [ebp - 0x40], 0
0x431319  c745c400000000  mov dword ptr [ebp - 0x3c], 0
0x431320  c745d000000000  mov dword ptr [ebp - 0x30], 0
0x431327  c745b408000000  mov dword ptr [ebp - 0x4c], 8
0x43132e  0f57c0        xorps xmm0, xmm0
0x431331  0f114584      movups xmmword ptr [ebp - 0x7c], xmm0
0x431335  0f118574ffffff  movups xmmword ptr [ebp - 0x8c], xmm0
0x43133c  0f114594      movups xmmword ptr [ebp - 0x6c], xmm0
0x431340  c745a400000000  mov dword ptr [ebp - 0x5c], 0
0x431347  c745d400000000  mov dword ptr [ebp - 0x2c], 0
0x43134e  c745b800000000  mov dword ptr [ebp - 0x48], 0
0x431355  c745c800000000  mov dword ptr [ebp - 0x38], 0
0x43135c  c745a800000000  mov dword ptr [ebp - 0x58], 0
0x431363  c745ac00000000  mov dword ptr [ebp - 0x54], 0
0x43136a  c745bc00000000  mov dword ptr [ebp - 0x44], 0
0x431371  c7471000000000  mov dword ptr [edi + 0x10], 0
0x431378  837f1408      cmp dword ptr [edi + 0x14], 8
0x43137c  89f8          mov eax, edi
0x43137e  7202          jb 0x431382
0x431380  8b07          mov eax, dword ptr [edi]
0x431382  66c7000000    mov word ptr [eax], 0
0x431387  837e1000      cmp dword ptr [esi + 0x10], 0
0x43138b  0f84d5000000  je 0x431466
0x431391  6a01          push 1
0x431393  6a00          push 0
0x431395  6a00          push 0
0x431397  ff15e8c14c00  call dword ptr [0x4cc1e8]
```

---

### `0x4315bf` (380B)

IAT: `ADVAPI32.dll!CloseServiceHandle, ADVAPI32.dll!QueryServiceObjectSecurity, KERNEL32.dll!GetLastError, KERNEL32.dll!GetProcessHeap, KERNEL32.dll!HeapAlloc`

```asm
0x4315bf  66c745d80000  mov word ptr [ebp - 0x28], 0
0x4315c5  e9ee000000    jmp 0x4316b8
0x4315ca  ff1508c04c00  call dword ptr [0x4cc008]
0x4315d0  83f87a        cmp eax, 0x7a
0x4315d3  0f85ed000000  jne 0x4316c6
0x4315d9  8b5dbc        mov ebx, dword ptr [ebp - 0x44]
0x4315dc  ff152cc04c00  call dword ptr [0x4cc02c]
0x4315e2  53            push ebx
0x4315e3  6a08          push 8
0x4315e5  50            push eax
0x4315e6  ff1560c04c00  call dword ptr [0x4cc060]
0x4315ec  8945d4        mov dword ptr [ebp - 0x2c], eax
0x4315ef  85c0          test eax, eax
0x4315f1  0f847b020000  je 0x431872
0x4315f7  56            push esi
0x4315f8  53            push ebx
0x4315f9  50            push eax
0x4315fa  6a04          push 4
0x4315fc  ff75cc        push dword ptr [ebp - 0x34]
0x4315ff  ff15f0c14c00  call dword ptr [0x4cc1f0]
0x431605  85c0          test eax, eax
0x431607  0f85d8fdffff  jne 0x4313e5
0x43160d  ff1508c04c00  call dword ptr [0x4cc008]
0x431613  8d75d8        lea esi, [ebp - 0x28]
0x431616  50            push eax
0x431617  68c2d54b00    push 0x4bd5c2
0x43161c  e960020000    jmp 0x431881
0x431621  8b45ec        mov eax, dword ptr [ebp - 0x14]
0x431624  83f808        cmp eax, 8
0x431627  7236          jb 0x43165f
```

---

### `0x43173b` (719B)

IAT: `ADVAPI32.dll!BuildExplicitAccessWithNameW, ADVAPI32.dll!InitializeSecurityDescriptor, ADVAPI32.dll!LookupAccountSidW, ADVAPI32.dll!SetEntriesInAclW, ADVAPI32.dll!SetSecurityDescriptorDacl`

```asm
0x43173b  66c745d80000  mov word ptr [ebp - 0x28], 0
0x431741  e953010000    jmp 0x431899
0x431746  ff1508c04c00  call dword ptr [0x4cc008]
0x43174c  8d75d8        lea esi, [ebp - 0x28]
0x43174f  50            push eax
0x431750  6878da4b00    push 0x4bda78
0x431755  56            push esi
0x431756  e8358effff    call 0x42a590
0x43175b  83c40c        add esp, 0xc
0x43175e  39f7          cmp edi, esi
0x431760  7453          je 0x4317b5
0x431762  8b4714        mov eax, dword ptr [edi + 0x14]
0x431765  83f808        cmp eax, 8
0x431768  7235          jb 0x43179f
0x43176a  8b0f          mov ecx, dword ptr [edi]
0x43176c  8d344502000000  lea esi, [eax*2 + 2]
0x431773  81fe00100000  cmp esi, 0x1000
0x431779  721a          jb 0x431795
0x43177b  8b51fc        mov edx, dword ptr [ecx - 4]
0x43177e  83c1fc        add ecx, -4
0x431781  29d1          sub ecx, edx
0x431783  83f920        cmp ecx, 0x20
0x431786  0f837e020000  jae 0x431a0a
0x43178c  01c0          add eax, eax
0x43178e  83c025        add eax, 0x25
0x431791  89c6          mov esi, eax
0x431793  89d1          mov ecx, edx
0x431795  56            push esi
0x431796  51            push ecx
0x431797  e888af0100    call 0x44c724
```

---

## Crypto (7 fns)

### `0x461dd0` (96B)

IAT: `ADVAPI32.dll!CryptAcquireContextW, ADVAPI32.dll!CryptGenRandom, ADVAPI32.dll!CryptReleaseContext`

```asm
0x461dd0  55            push ebp
0x461dd1  8bec          mov ebp, esp
0x461dd3  51            push ecx
0x461dd4  68400000f0    push 0xf0000040
0x461dd9  6a01          push 1
0x461ddb  6a00          push 0
0x461ddd  6a00          push 0
0x461ddf  8d45fc        lea eax, [ebp - 4]
0x461de2  c745fc00000000  mov dword ptr [ebp - 4], 0
0x461de9  50            push eax
0x461dea  ff15b4c14c00  call dword ptr [0x4cc1b4]
0x461df0  85c0          test eax, eax
0x461df2  741e          je 0x461e12
0x461df4  ff750c        push dword ptr [ebp + 0xc]
0x461df7  ff7510        push dword ptr [ebp + 0x10]
0x461dfa  ff75fc        push dword ptr [ebp - 4]
0x461dfd  ff15c0c14c00  call dword ptr [0x4cc1c0]
0x461e03  6a00          push 0
0x461e05  ff75fc        push dword ptr [ebp - 4]
0x461e08  85c0          test eax, eax
0x461e0a  750f          jne 0x461e1b
0x461e0c  ff15ccc14c00  call dword ptr [0x4cc1cc]
0x461e12  b802000000    mov eax, 2
0x461e17  8be5          mov esp, ebp
0x461e19  5d            pop ebp
0x461e1a  c3            ret 
0x461e1b  ff15ccc14c00  call dword ptr [0x4cc1cc]
0x461e21  33c0          xor eax, eax
0x461e23  8be5          mov esp, ebp
0x461e25  5d            pop ebp
```

---

### `0x4639dc` (2612B)

IAT: `CRYPT32.dll!CertCloseStore, CRYPT32.dll!CertFindCertificateInStore, CRYPT32.dll!CertFreeCertificateContext, CRYPT32.dll!CertOpenStore, CRYPT32.dll!CryptStringToBinaryW`

```asm
0x4639dc  56            push esi
0x4639dd  57            push edi
0x4639de  8b7d08        mov edi, dword ptr [ebp + 8]
0x4639e1  8bd8          mov ebx, eax
0x4639e3  c1e304        shl ebx, 4
0x4639e6  03df          add ebx, edi
0x4639e8  898530feffff  mov dword ptr [ebp - 0x1d0], eax
0x4639ee  c7852cfeffffffffffff  mov dword ptr [ebp - 0x1d4], 0xffffffff
0x4639f8  83bf5803000002  cmp dword ptr [edi + 0x358], 2
0x4639ff  8b37          mov esi, dword ptr [edi]
0x463a01  89b550feffff  mov dword ptr [ebp - 0x1b0], esi
0x463a07  c7854cfeffff00000000  mov dword ptr [ebp - 0x1b4], 0
0x463a11  c78538feffff00000000  mov dword ptr [ebp - 0x1c8], 0
0x463a1b  898d54feffff  mov dword ptr [ebp - 0x1ac], ecx
0x463a21  751d          jne 0x463a40
0x463a23  83bf24040000ff  cmp dword ptr [edi + 0x424], -1
0x463a2a  b880040000    mov eax, 0x480
0x463a2f  0f45c1        cmovne eax, ecx
0x463a32  833c3802      cmp dword ptr [eax + edi], 2
0x463a36  7408          je 0x463a40
0x463a38  8b874c030000  mov eax, dword ptr [edi + 0x34c]
0x463a3e  eb06          jmp 0x463a46
0x463a40  8b8704030000  mov eax, dword ptr [edi + 0x304]
0x463a46  6a01          push 1
0x463a48  6a02          push 2
0x463a4a  6a01          push 1
0x463a4c  6a05          push 5
0x463a4e  898540feffff  mov dword ptr [ebp - 0x1c0], eax
0x463a54  e8c76afeff    call 0x44a520
0x463a59  83c410        add esp, 0x10
```

---

### `0x465223` (221B)

IAT: `ADVAPI32.dll!CryptAcquireContextW, ADVAPI32.dll!CryptCreateHash, ADVAPI32.dll!CryptDestroyHash, ADVAPI32.dll!CryptGetHashParam, ADVAPI32.dll!CryptHashData`

```asm
0x465223  83ec14        sub esp, 0x14
0x465226  56            push esi
0x465227  8b7514        mov esi, dword ptr [ebp + 0x14]
0x46522a  56            push esi
0x46522b  6a00          push 0
0x46522d  ff7510        push dword ptr [ebp + 0x10]
0x465230  c745f800000000  mov dword ptr [ebp - 8], 0
0x465237  c745fc00000000  mov dword ptr [ebp - 4], 0
0x46523e  c745f400000000  mov dword ptr [ebp - 0xc], 0
0x465245  c745f004000000  mov dword ptr [ebp - 0x10], 4
0x46524c  8975ec        mov dword ptr [ebp - 0x14], esi
0x46524f  e84c0a0200    call 0x485ca0
0x465254  83c40c        add esp, 0xc
0x465257  8d45f8        lea eax, [ebp - 8]
0x46525a  68000000f0    push 0xf0000000
0x46525f  ff7518        push dword ptr [ebp + 0x18]
0x465262  6a00          push 0
0x465264  6a00          push 0
0x465266  50            push eax
0x465267  ff15b4c14c00  call dword ptr [0x4cc1b4]
0x46526d  85c0          test eax, eax
0x46526f  747d          je 0x4652ee
0x465271  8d45fc        lea eax, [ebp - 4]
0x465274  50            push eax
0x465275  6a00          push 0
0x465277  6a00          push 0
0x465279  ff751c        push dword ptr [ebp + 0x1c]
0x46527c  ff75f8        push dword ptr [ebp - 8]
0x46527f  ff15b8c14c00  call dword ptr [0x4cc1b8]
0x465285  85c0          test eax, eax
```

---

### `0x465560` (64B)

IAT: `ADVAPI32.dll!CryptAcquireContextW, ADVAPI32.dll!CryptCreateHash`

```asm
0x465560  55            push ebp
0x465561  8bec          mov ebp, esp
0x465563  56            push esi
0x465564  8b7508        mov esi, dword ptr [ebp + 8]
0x465567  68000000f0    push 0xf0000000
0x46556c  6a01          push 1
0x46556e  6a00          push 0
0x465570  6a00          push 0
0x465572  56            push esi
0x465573  ff15b4c14c00  call dword ptr [0x4cc1b4]
0x465579  85c0          test eax, eax
0x46557b  7415          je 0x465592
0x46557d  8d4604        lea eax, [esi + 4]
0x465580  50            push eax
0x465581  6a00          push 0
0x465583  6a00          push 0
0x465585  6803800000    push 0x8003
0x46558a  ff36          push dword ptr [esi]
0x46558c  ff15b8c14c00  call dword ptr [0x4cc1b8]
0x465592  5e            pop esi
0x465593  5d            pop ebp
0x465594  c3            ret 
0x465595  cc            int3 
0x465596  cc            int3 
0x465597  cc            int3 
0x465598  cc            int3 
0x465599  cc            int3 
0x46559a  cc            int3 
0x46559b  cc            int3 
0x46559c  cc            int3 
```

---

### `0x4655a0` (32B)

IAT: `ADVAPI32.dll!CryptHashData`

```asm
0x4655a0  55            push ebp
0x4655a1  8bec          mov ebp, esp
0x4655a3  8b4508        mov eax, dword ptr [ebp + 8]
0x4655a6  6a00          push 0
0x4655a8  ff7510        push dword ptr [ebp + 0x10]
0x4655ab  ff750c        push dword ptr [ebp + 0xc]
0x4655ae  ff7004        push dword ptr [eax + 4]
0x4655b1  ff15c8c14c00  call dword ptr [0x4cc1c8]
0x4655b7  5d            pop ebp
0x4655b8  c3            ret 
0x4655b9  cc            int3 
0x4655ba  cc            int3 
0x4655bb  cc            int3 
0x4655bc  cc            int3 
0x4655bd  cc            int3 
0x4655be  cc            int3 
0x4655bf  cc            int3 
```

---

### `0x4655c0` (96B)

IAT: `ADVAPI32.dll!CryptDestroyHash, ADVAPI32.dll!CryptGetHashParam, ADVAPI32.dll!CryptReleaseContext`

```asm
0x4655c0  55            push ebp
0x4655c1  8bec          mov ebp, esp
0x4655c3  51            push ecx
0x4655c4  56            push esi
0x4655c5  8b750c        mov esi, dword ptr [ebp + 0xc]
0x4655c8  8d45fc        lea eax, [ebp - 4]
0x4655cb  6a00          push 0
0x4655cd  50            push eax
0x4655ce  6a00          push 0
0x4655d0  6a02          push 2
0x4655d2  ff7604        push dword ptr [esi + 4]
0x4655d5  c745fc00000000  mov dword ptr [ebp - 4], 0
0x4655dc  ff15c4c14c00  call dword ptr [0x4cc1c4]
0x4655e2  837dfc10      cmp dword ptr [ebp - 4], 0x10
0x4655e6  7514          jne 0x4655fc
0x4655e8  6a00          push 0
0x4655ea  8d45fc        lea eax, [ebp - 4]
0x4655ed  50            push eax
0x4655ee  ff7508        push dword ptr [ebp + 8]
0x4655f1  6a02          push 2
0x4655f3  ff7604        push dword ptr [esi + 4]
0x4655f6  ff15c4c14c00  call dword ptr [0x4cc1c4]
0x4655fc  8b4604        mov eax, dword ptr [esi + 4]
0x4655ff  85c0          test eax, eax
0x465601  7407          je 0x46560a
0x465603  50            push eax
0x465604  ff15bcc14c00  call dword ptr [0x4cc1bc]
0x46560a  8b06          mov eax, dword ptr [esi]
0x46560c  5e            pop esi
0x46560d  85c0          test eax, eax
```

---

### `0x480d8c` (452B)

IAT: `CRYPT32.dll!CertFindExtension, CRYPT32.dll!CertGetNameStringW, CRYPT32.dll!CryptDecodeObjectEx`

```asm
0x480d8c  c745f800000000  mov dword ptr [ebp - 8], 0
0x480d93  c745ec00000000  mov dword ptr [ebp - 0x14], 0
0x480d9a  e88197fcff    call 0x44a520
0x480d9f  83c410        add esp, 0x10
0x480da2  84c0          test al, al
0x480da4  741c          je 0x480dc2
0x480da6  ff7514        push dword ptr [ebp + 0x14]
0x480da9  ff7510        push dword ptr [ebp + 0x10]
0x480dac  6a00          push 0
0x480dae  6802000100    push 0x10002
0x480db3  6a06          push 6
0x480db5  ff750c        push dword ptr [ebp + 0xc]
0x480db8  ff15f4c24c00  call dword ptr [0x4cc2f4]
0x480dbe  8be5          mov esp, ebp
0x480dc0  5d            pop ebp
0x480dc1  c3            ret 
0x480dc2  56            push esi
0x480dc3  8b7510        mov esi, dword ptr [ebp + 0x10]
0x480dc6  85f6          test esi, esi
0x480dc8  7414          je 0x480dde
0x480dca  837d1400      cmp dword ptr [ebp + 0x14], 0
0x480dce  740e          je 0x480dde
0x480dd0  33c0          xor eax, eax
0x480dd2  c745f001000000  mov dword ptr [ebp - 0x10], 1
0x480dd9  668906        mov word ptr [esi], ax
0x480ddc  eb07          jmp 0x480de5
0x480dde  c745f000000000  mov dword ptr [ebp - 0x10], 0
0x480de5  8b450c        mov eax, dword ptr [ebp + 0xc]
0x480de8  85c0          test eax, eax
0x480dea  7507          jne 0x480df3
```

---

