# svc.exe — TPM/NCrypt call site disasm

15 TPM/NCrypt call sites. Each shown with 40 bytes preceding + 20 after.

---

## site `0x425113` → `ncrypt.dll!NCryptOpenStorageProvider`

```asm
0x4250f3  c745d400000000  mov dword ptr [ebp - 0x2c], 0
0x4250fa  c745d800000000  mov dword ptr [ebp - 0x28], 0
0x425101  c745b400000000  mov dword ptr [ebp - 0x4c], 0
0x425108  8d5db4        lea ebx, [ebp - 0x4c]
0x42510b  6a00          push 0
0x42510d  68aad34b00    push 0x4bd3aa
0x425112  53            push ebx
0x425113  e8d8ac0800    call 0x4afdf0  <-- TPM call
0x425118  85c0          test eax, eax
0x42511a  7420          je 0x42513c
0x42511c  be03000000    mov esi, 3
0x425121  e9fc010000    jmp 0x425322
```

---

## site `0x425178` → `ncrypt.dll!NCryptImportKey`

```asm
0x425158  e000          loopne 0x42515a
0x42515a  0000          add byte ptr [eax], al
0x42515c  008d8544ffff  add byte ptr [ebp - 0xbb7b], cl
0x425162  ff8d4de06a00  dec dword ptr [ebp + 0x6ae04d]
0x425168  6a0c          push 0xc
0x42516a  50            push eax
0x42516b  51            push ecx
0x42516c  6a00          push 0
0x42516e  6894e04b00    push 0x4be094
0x425173  6a00          push 0
0x425175  ff75b4        push dword ptr [ebp - 0x4c]
0x425178  e879ac0800    call 0x4afdf6  <-- TPM call
0x42517d  85c0          test eax, eax
0x42517f  7416          je 0x425197
0x425181  ff75b4        push dword ptr [ebp - 0x4c]
0x425184  89c6          mov esi, eax
```

---

## site `0x425186` → `ncrypt.dll!NCryptFreeObject`

```asm
0x425166  6a00          push 0
0x425168  6a0c          push 0xc
0x42516a  50            push eax
0x42516b  51            push ecx
0x42516c  6a00          push 0
0x42516e  6894e04b00    push 0x4be094
0x425173  6a00          push 0
0x425175  ff75b4        push dword ptr [ebp - 0x4c]
0x425178  e879ac0800    call 0x4afdf6
0x42517d  85c0          test eax, eax
0x42517f  7416          je 0x425197
0x425181  ff75b4        push dword ptr [ebp - 0x4c]
0x425184  89c6          mov esi, eax
0x425186  e871ac0800    call 0x4afdfc  <-- TPM call
0x42518b  89f0          mov eax, esi
0x42518d  be04000000    mov esi, 4
```

---

## site `0x4251b4` → `ncrypt.dll!NCryptExportKey`

```asm
0x425194  0100          add dword ptr [eax], eax
0x425196  00c7          add bh, al
0x425198  45            inc ebp
0x425199  dc00          fadd qword ptr [eax]
0x42519b  0000          add byte ptr [eax], al
0x42519d  008d75dc6a00  add byte ptr [ebp + 0x6adc75], cl
0x4251a3  56            push esi
0x4251a4  6a00          push 0
0x4251a6  6a00          push 0
0x4251a8  6a00          push 0
0x4251aa  68c4e04b00    push 0x4be0c4
0x4251af  6a00          push 0
0x4251b1  ff75e0        push dword ptr [ebp - 0x20]
0x4251b4  e849ac0800    call 0x4afe02  <-- TPM call
0x4251b9  85c0          test eax, eax
0x4251bb  7409          je 0x4251c6
```

---

## site `0x42520d` → `ncrypt.dll!NCryptExportKey`

```asm
0x4251ed  eb04          jmp 0x4251f3
0x4251ef  31c0          xor eax, eax
0x4251f1  31c9          xor ecx, ecx
0x4251f3  c745dc00000000  mov dword ptr [ebp - 0x24], 0
0x4251fa  29c1          sub ecx, eax
0x4251fc  6a00          push 0
0x4251fe  56            push esi
0x4251ff  51            push ecx
0x425200  50            push eax
0x425201  6a00          push 0
0x425203  68c4e04b00    push 0x4be0c4
0x425208  6a00          push 0
0x42520a  ff75e0        push dword ptr [ebp - 0x20]
0x42520d  e8f0ab0800    call 0x4afe02  <-- TPM call
0x425212  31c9          xor ecx, ecx
0x425214  89c7          mov edi, eax
```

---

## site `0x425225` → `ncrypt.dll!NCryptFreeObject`

```asm
0x425205  e04b          loopne 0x425252
0x425207  006a00        add byte ptr [edx], ch
0x42520a  ff75e0        push dword ptr [ebp - 0x20]
0x42520d  e8f0ab0800    call 0x4afe02
0x425212  31c9          xor ecx, ecx
0x425214  89c7          mov edi, eax
0x425216  85c0          test eax, eax
0x425218  0f95c1        setne cl
0x42521b  8d348d01000000  lea esi, [ecx*4 + 1]
0x425222  ff75e0        push dword ptr [ebp - 0x20]
0x425225  e8d2ab0800    call 0x4afdfc  <-- TPM call
0x42522a  ff75b4        push dword ptr [ebp - 0x4c]
0x42522d  e8caab0800    call 0x4afdfc
0x425232  83fe01        cmp esi, 1
```

---

## site `0x42522d` → `ncrypt.dll!NCryptFreeObject`

```asm
0x42520d  e8f0ab0800    call 0x4afe02
0x425212  31c9          xor ecx, ecx
0x425214  89c7          mov edi, eax
0x425216  85c0          test eax, eax
0x425218  0f95c1        setne cl
0x42521b  8d348d01000000  lea esi, [ecx*4 + 1]
0x425222  ff75e0        push dword ptr [ebp - 0x20]
0x425225  e8d2ab0800    call 0x4afdfc
0x42522a  ff75b4        push dword ptr [ebp - 0x4c]
0x42522d  e8caab0800    call 0x4afdfc  <-- TPM call
0x425232  83fe01        cmp esi, 1
0x425235  0f85e5000000  jne 0x425320
0x42523b  8b45d0        mov eax, dword ptr [ebp - 0x30]
0x42523e  3b45d4        cmp eax, dword ptr [ebp - 0x2c]
```

---

## site `0x42539a` → `ncrypt.dll!NCryptFreeObject`

```asm
0x42537a  c744241000000000  mov dword ptr [esp + 0x10], 0
0x425382  e8730b0700    call 0x495efa
0x425387  660f1f840000000000  nop word ptr [eax + eax]
0x425390  55            push ebp
0x425391  83ec20        sub esp, 0x20
0x425394  83c50c        add ebp, 0xc
0x425397  ff75e0        push dword ptr [ebp - 0x20]
0x42539a  e85daa0800    call 0x4afdfc  <-- TPM call
0x42539f  ff75b4        push dword ptr [ebp - 0x4c]
0x4253a2  e855aa0800    call 0x4afdfc
0x4253a7  8d4dd0        lea ecx, [ebp - 0x30]
```

---

## site `0x4253a2` → `ncrypt.dll!NCryptFreeObject`

```asm
0x425382  e8730b0700    call 0x495efa
0x425387  660f1f840000000000  nop word ptr [eax + eax]
0x425390  55            push ebp
0x425391  83ec20        sub esp, 0x20
0x425394  83c50c        add ebp, 0xc
0x425397  ff75e0        push dword ptr [ebp - 0x20]
0x42539a  e85daa0800    call 0x4afdfc
0x42539f  ff75b4        push dword ptr [ebp - 0x4c]
0x4253a2  e855aa0800    call 0x4afdfc  <-- TPM call
0x4253a7  8d4dd0        lea ecx, [ebp - 0x30]
0x4253aa  e861bdfdff    call 0x401110
0x4253af  83c420        add esp, 0x20
0x4253b2  5d            pop ebp
0x4253b3  c3            ret 
0x4253b4  cc            int3 
0x4253b5  cc            int3 
```

---

## site `0x433af2` → `tbs.dll!Tbsip_Submit_Command`

```asm
0x433ad2  20ff          and bh, bh
0x433ad4  7553          jne 0x433b29
0x433ad6  8b5c241c      mov ebx, dword ptr [esp + 0x1c]
0x433ada  85db          test ebx, ebx
0x433adc  7443          je 0x433b21
0x433ade  8b2f          mov ebp, dword ptr [edi]
0x433ae0  57            push edi
0x433ae1  53            push ebx
0x433ae2  ff7650        push dword ptr [esi + 0x50]
0x433ae5  ff764c        push dword ptr [esi + 0x4c]
0x433ae8  68c8000000    push 0xc8
0x433aed  6a00          push 0
0x433aef  ff7648        push dword ptr [esi + 0x48]
0x433af2  e847c30700    call 0x4afe3e  <-- TPM call
0x433af7  89c1          mov ecx, eax
0x433af9  b80a000a00    mov eax, 0xa000a
```

---

## site `0x433b66` → `tbs.dll!Tbsip_Context_Close`

```asm
0x433b46  330e          xor ecx, dword ptr [esi]
0x433b48  09c1          or ecx, eax
0x433b4a  7526          jne 0x433b72
0x433b4c  8b464c        mov eax, dword ptr [esi + 0x4c]
0x433b4f  85c0          test eax, eax
0x433b51  7410          je 0x433b63
0x433b53  50            push eax
0x433b54  e817680600    call 0x49a370
0x433b59  83c404        add esp, 4
0x433b5c  c7464c00000000  mov dword ptr [esi + 0x4c], 0
0x433b63  ff7648        push dword ptr [esi + 0x48]
0x433b66  e8d9c20700    call 0x4afe44  <-- TPM call
0x433b6b  c7463000000000  mov dword ptr [esi + 0x30], 0
0x433b72  5e            pop esi
0x433b73  c3            ret 
0x433b74  cc            int3 
```

---

## site `0x433b87` → `tbs.dll!Tbsip_Cancel_Commands`

```asm
0x433b67  d9c2          fld st(2)
0x433b69  07            pop es
0x433b6a  00c7          add bh, al
0x433b6c  46            inc esi
0x433b6d  3000          xor byte ptr [eax], al
0x433b6f  0000          add byte ptr [eax], al
0x433b71  005ec3        add byte ptr [esi - 0x3d], bl
0x433b74  cc            int3 
0x433b75  cc            int3 
0x433b76  cc            int3 
0x433b77  cc            int3 
0x433b78  cc            int3 
0x433b79  cc            int3 
0x433b7a  cc            int3 
0x433b7b  cc            int3 
0x433b7c  cc            int3 
```

---

## site `0x433c3f` → `tbs.dll!Tbsi_Context_Create`

```asm
0x433c1f  47            inc edi
0x433c20  34f2          xor al, 0xf2
0x433c22  0f114739      movups xmmword ptr [edi + 0x39], xmm0
0x433c26  c744241404000000  mov dword ptr [esp + 0x14], 4
0x433c2e  c744241002000000  mov dword ptr [esp + 0x10], 2
0x433c36  8d5f48        lea ebx, [edi + 0x48]
0x433c39  8d442410      lea eax, [esp + 0x10]
0x433c3d  53            push ebx
0x433c3e  50            push eax
0x433c3f  e80cc20700    call 0x4afe50  <-- TPM call
0x433c44  be0a000a00    mov esi, 0xa000a
0x433c49  85c0          test eax, eax
0x433c4b  7550          jne 0x433c9d
0x433c4d  89e0          mov eax, esp
0x433c4f  50            push eax
0x433c50  6a10          push 0x10
```

---

## site `0x433c52` → `tbs.dll!Tbsi_GetDeviceInfo`

```asm
0x433c32  0200          add al, byte ptr [eax]
0x433c34  0000          add byte ptr [eax], al
0x433c36  8d5f48        lea ebx, [edi + 0x48]
0x433c39  8d442410      lea eax, [esp + 0x10]
0x433c3d  53            push ebx
0x433c3e  50            push eax
0x433c3f  e80cc20700    call 0x4afe50
0x433c44  be0a000a00    mov esi, 0xa000a
0x433c49  85c0          test eax, eax
0x433c4b  7550          jne 0x433c9d
0x433c4d  89e0          mov eax, esp
0x433c4f  50            push eax
0x433c50  6a10          push 0x10
0x433c52  e8ffc10700    call 0x4afe56  <-- TPM call
0x433c57  85c0          test eax, eax
0x433c59  751d          jne 0x433c78
```

---

## site `0x433c7a` → `tbs.dll!Tbsip_Context_Close`

```asm
0x433c5a  1d837c2404    sbb eax, 0x4247c83
0x433c5f  027516        add dh, byte ptr [ebp + 0x16]
0x433c62  6800100000    push 0x1000
0x433c67  e874770600    call 0x49b3e0
0x433c6c  83c404        add esp, 4
0x433c6f  89474c        mov dword ptr [edi + 0x4c], eax
0x433c72  31f6          xor esi, esi
0x433c74  85c0          test eax, eax
0x433c76  7525          jne 0x433c9d
0x433c78  ff33          push dword ptr [ebx]
0x433c7a  e8c5c10700    call 0x4afe44  <-- TPM call
0x433c7f  be0a000a00    mov esi, 0xa000a
0x433c84  eb17          jmp 0x433c9d
0x433c86  8b442430      mov eax, dword ptr [esp + 0x30]
0x433c8a  85c0          test eax, eax
0x433c8c  740a          je 0x433c98
```

---

