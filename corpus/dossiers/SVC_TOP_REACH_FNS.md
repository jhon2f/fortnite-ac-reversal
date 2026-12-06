# svc.exe — top-reach functions (I386)

Each reaches 100+ fns transitively via direct calls. Deep disasm.

---

## `0x4294c6` (169B)


```asm
0x4294c6  83ec08          sub esp, 8
0x4294c9  89ce            mov esi, ecx
0x4294cb  8b7d0c          mov edi, dword ptr [ebp + 0xc]
0x4294ce  8b4508          mov eax, dword ptr [ebp + 8]
0x4294d1  8b0d40234d00    mov ecx, dword ptr [0x4d2340]
0x4294d7  31e9            xor ecx, ebp
0x4294d9  894df0          mov dword ptr [ebp - 0x10], ecx
0x4294dc  ff7004          push dword ptr [eax + 4]
0x4294df  e8d73a0200      call 0x44cfbb
0x4294e4  83c404          add esp, 4
0x4294e7  894604          mov dword ptr [esi + 4], eax
0x4294ea  85ff            test edi, edi
0x4294ec  0f8484000000    je 0x429576
0x4294f2  8b0d344a4d00    mov ecx, dword ptr [0x4d4a34]
0x4294f8  85c9            test ecx, ecx
0x4294fa  7535            jne 0x429531
0x4294fc  89c3            mov ebx, eax
0x4294fe  8d4dec          lea ecx, [ebp - 0x14]
0x429501  6a00            push 0
0x429503  e8d6360200      call 0x44cbde
0x429508  833d344a4d0000  cmp dword ptr [0x4d4a34], 0
0x42950f  7510            jne 0x429521
0x429511  a1284a4d00      mov eax, dword ptr [0x4d4a28]
0x429516  40              inc eax
0x429517  a3284a4d00      mov dword ptr [0x4d4a28], eax
0x42951c  a3344a4d00      mov dword ptr [0x4d4a34], eax
0x429521  8d4dec          lea ecx, [ebp - 0x14]
0x429524  e8e6360200      call 0x44cc0f
0x429529  8b0d344a4d00    mov ecx, dword ptr [0x4d4a34]
0x42952f  89d8            mov eax, ebx
0x429531  51              push ecx
0x429532  57              push edi
0x429533  50              push eax
0x429534  e8ba410200      call 0x44d6f3
0x429539  83c40c          add esp, 0xc
0x42953c  8b4604          mov eax, dword ptr [esi + 4]
0x42953f  c7401000000000  mov dword ptr [eax + 0x10], 0
0x429546  8b7e04          mov edi, dword ptr [esi + 4]
0x429549  8b4718          mov eax, dword ptr [edi + 0x18]
0x42954c  3d3cc34b00      cmp eax, 0x4bc33c
0x429551  7423            je 0x429576
0x429553  85c0            test eax, eax
0x429555  7409            je 0x429560
0x429557  50              push eax
0x429558  e8130e0700      call 0x49a370
0x42955d  83c404          add esp, 4
0x429560  6a02            push 2
0x429562  e8791e0700      call 0x49b3e0
0x429567  83c404          add esp, 4
0x42956a  894718          mov dword ptr [edi + 0x18], eax
0x42956d  85c0            test eax, eax
```

---

## `0x44cfbb` (48B)


```asm
0x44cfbb  6a04            push 4
0x44cfbd  b8e6e74a00      mov eax, 0x4ae7e6
0x44cfc2  e874d70100      call 0x46a73b
0x44cfc7  6a20            push 0x20
0x44cfc9  e826f7ffff      call 0x44c6f4
0x44cfce  59              pop ecx
0x44cfcf  8bc8            mov ecx, eax
0x44cfd1  894df0          mov dword ptr [ebp - 0x10], ecx
0x44cfd4  33c0            xor eax, eax
0x44cfd6  8945fc          mov dword ptr [ebp - 4], eax
0x44cfd9  85c9            test ecx, ecx
0x44cfdb  7408            je 0x44cfe5
0x44cfdd  ff7508          push dword ptr [ebp + 8]
0x44cfe0  e8b8000000      call 0x44d09d
0x44cfe5  e8f0d70100      call 0x46a7da
0x44cfea  c3              ret 
```

---

## `0x44d09d` (115B)


```asm
0x44d09d  6a04            push 4
0x44d09f  b88de74a00      mov eax, 0x4ae78d
0x44d0a4  e892d60100      call 0x46a73b
0x44d0a9  8bf1            mov esi, ecx
0x44d0ab  8975f0          mov dword ptr [ebp - 0x10], esi
0x44d0ae  c7460401000000  mov dword ptr [esi + 4], 1
0x44d0b5  8b7d08          mov edi, dword ptr [ebp + 8]
0x44d0b8  8d4e18          lea ecx, [esi + 0x18]
0x44d0bb  33d2            xor edx, edx
0x44d0bd  c706dc1f4b00    mov dword ptr [esi], 0x4b1fdc
0x44d0c3  895608          mov dword ptr [esi + 8], edx
0x44d0c6  8955fc          mov dword ptr [ebp - 4], edx
0x44d0c9  8b470c          mov eax, dword ptr [edi + 0xc]
0x44d0cc  89460c          mov dword ptr [esi + 0xc], eax
0x44d0cf  8b4710          mov eax, dword ptr [edi + 0x10]
0x44d0d2  894610          mov dword ptr [esi + 0x10], eax
0x44d0d5  8a4714          mov al, byte ptr [edi + 0x14]
0x44d0d8  884614          mov byte ptr [esi + 0x14], al
0x44d0db  8b4718          mov eax, dword ptr [edi + 0x18]
0x44d0de  85c0            test eax, eax
0x44d0e0  7503            jne 0x44d0e5
0x44d0e2  8d471c          lea eax, [edi + 0x1c]
0x44d0e5  50              push eax
0x44d0e6  8911            mov dword ptr [ecx], edx
0x44d0e8  885104          mov byte ptr [ecx + 4], dl
0x44d0eb  e81bfeffff      call 0x44cf0b
0x44d0f0  57              push edi
0x44d0f1  56              push esi
0x44d0f2  c645fc01        mov byte ptr [ebp - 4], 1
0x44d0f6  e8cb060000      call 0x44d7c6
0x44d0fb  59              pop ecx
0x44d0fc  59              pop ecx
0x44d0fd  8bc6            mov eax, esi
0x44d0ff  e8d6d60100      call 0x46a7da
0x44d104  c20400          ret 4
0x44d107  cc              int3 
0x44d108  cc              int3 
0x44d109  cc              int3 
0x44d10a  cc              int3 
0x44d10b  cc              int3 
0x44d10c  cc              int3 
0x44d10d  cc              int3 
0x44d10e  cc              int3 
0x44d10f  cc              int3 
```

---

## `0x44d7c6` (186B)


```asm
0x44d7c6  6a3c            push 0x3c
0x44d7c8  b8bdea4a00      mov eax, 0x4aeabd
0x44d7cd  e869cf0100      call 0x46a73b
0x44d7d2  8b750c          mov esi, dword ptr [ebp + 0xc]
0x44d7d5  3b352c4a4d00    cmp esi, dword ptr [0x4d4a2c]
0x44d7db  7531            jne 0x44d80e
0x44d7dd  6890374c00      push 0x4c3790
0x44d7e2  8d4db8          lea ecx, [ebp - 0x48]
0x44d7e5  e8b636fdff      call 0x420ea0
0x44d7ea  6a00            push 0
0x44d7ec  ff7508          push dword ptr [ebp + 8]
0x44d7ef  8d45b8          lea eax, [ebp - 0x48]
0x44d7f2  c745fc00000000  mov dword ptr [ebp - 4], 0
0x44d7f9  6a3f            push 0x3f
0x44d7fb  50              push eax
0x44d7fc  e87f000000      call 0x44d880
0x44d801  83c410          add esp, 0x10
0x44d804  8d4db8          lea ecx, [ebp - 0x48]
0x44d807  e81438fdff      call 0x421020
0x44d80c  eb66            jmp 0x44d874
0x44d80e  6a00            push 0
0x44d810  8d4dec          lea ecx, [ebp - 0x14]
0x44d813  e8c6f3ffff      call 0x44cbde
0x44d818  8b5d08          mov ebx, dword ptr [ebp + 8]
0x44d81b  c745fc01000000  mov dword ptr [ebp - 4], 1
0x44d822  8b430c          mov eax, dword ptr [ebx + 0xc]
0x44d825  85c0            test eax, eax
0x44d827  7443            je 0x44d86c
0x44d829  c1e002          shl eax, 2
0x44d82c  50              push eax
0x44d82d  e8aedb0400      call 0x49b3e0
0x44d832  894308          mov dword ptr [ebx + 8], eax
0x44d835  59              pop ecx
0x44d836  85c0            test eax, eax
0x44d838  7440            je 0x44d87a
0x44d83a  8b7b0c          mov edi, dword ptr [ebx + 0xc]
0x44d83d  eb29            jmp 0x44d868
0x44d83f  8b4608          mov eax, dword ptr [esi + 8]
0x44d842  4f              dec edi
0x44d843  8b0cb8          mov ecx, dword ptr [eax + edi*4]
0x44d846  8b4308          mov eax, dword ptr [ebx + 8]
0x44d849  894df0          mov dword ptr [ebp - 0x10], ecx
0x44d84c  890cb8          mov dword ptr [eax + edi*4], ecx
0x44d84f  85c9            test ecx, ecx
0x44d851  7415            je 0x44d868
0x44d853  8b01            mov eax, dword ptr [ecx]
0x44d855  8b7004          mov esi, dword ptr [eax + 4]
0x44d858  8bce            mov ecx, esi
0x44d85a  ff15d8b94c00    call dword ptr [0x4cb9d8]
0x44d860  8b4df0          mov ecx, dword ptr [ebp - 0x10]
0x44d863  ffd6            call esi
0x44d865  8b750c          mov esi, dword ptr [ebp + 0xc]
0x44d868  85ff            test edi, edi
0x44d86a  75d3            jne 0x44d83f
0x44d86c  8d4dec          lea ecx, [ebp - 0x14]
0x44d86f  e89bf3ffff      call 0x44cc0f
0x44d874  e861cf0100      call 0x46a7da
0x44d879  c3              ret 
0x44d87a  e8733d0000      call 0x4515f2
0x44d87f  cc              int3 
```

---

## `0x44d880` (504B)


```asm
0x44d880  6a0c            push 0xc
0x44d882  b8ecea4a00      mov eax, 0x4aeaec
0x44d887  e8afce0100      call 0x46a73b
0x44d88c  8b450c          mov eax, dword ptr [ebp + 0xc]
0x44d88f  8b7d10          mov edi, dword ptr [ebp + 0x10]
0x44d892  83e002          and eax, 2
0x44d895  8b5d14          mov ebx, dword ptr [ebp + 0x14]
0x44d898  8945ec          mov dword ptr [ebp - 0x14], eax
0x44d89b  7452            je 0x44d8ef
0x44d89d  b9404a4d00      mov ecx, 0x4d4a40
0x44d8a2  e855020000      call 0x44dafc
0x44d8a7  85db            test ebx, ebx
0x44d8a9  7531            jne 0x44d8dc
0x44d8ab  6a18            push 0x18
0x44d8ad  8945f0          mov dword ptr [ebp - 0x10], eax
0x44d8b0  e83feeffff      call 0x44c6f4
0x44d8b5  8b7508          mov esi, dword ptr [ebp + 8]
0x44d8b8  8945e8          mov dword ptr [ebp - 0x18], eax
0x44d8bb  59              pop ecx
0x44d8bc  85c0            test eax, eax
0x44d8be  740b            je 0x44d8cb
0x44d8c0  53              push ebx
0x44d8c1  56              push esi
0x44d8c2  8bc8            mov ecx, eax
0x44d8c4  e8a2020000      call 0x44db6b
0x44d8c9  eb02            jmp 0x44d8cd
0x44d8cb  33c0            xor eax, eax
0x44d8cd  ff75f0          push dword ptr [ebp - 0x10]
0x44d8d0  50              push eax
0x44d8d1  57              push edi
0x44d8d2  e81cfeffff      call 0x44d6f3
0x44d8d7  83c40c          add esp, 0xc
0x44d8da  eb16            jmp 0x44d8f2
0x44d8dc  53              push ebx
0x44d8dd  8bf0            mov esi, eax
0x44d8df  e88a040000      call 0x44dd6e
0x44d8e4  56              push esi
0x44d8e5  50              push eax
0x44d8e6  57              push edi
0x44d8e7  e807feffff      call 0x44d6f3
0x44d8ec  83c410          add esp, 0x10
0x44d8ef  8b7508          mov esi, dword ptr [ebp + 8]
0x44d8f2  f6450c08        test byte ptr [ebp + 0xc], 8
0x44d8f6  0f84e6000000    je 0x44d9e2
0x44d8fc  b95c4a4d00      mov ecx, 0x4d4a5c
0x44d901  e8f6010000      call 0x44dafc
0x44d906  8945f0          mov dword ptr [ebp - 0x10], eax
0x44d909  85db            test ebx, ebx
0x44d90b  751e            jne 0x44d92b
0x44d90d  6a08            push 8
0x44d90f  e8e0edffff      call 0x44c6f4
0x44d914  8945e8          mov dword ptr [ebp - 0x18], eax
0x44d917  59              pop ecx
0x44d918  85c0            test eax, eax
0x44d91a  740b            je 0x44d927
0x44d91c  895804          mov dword ptr [eax + 4], ebx
0x44d91f  c700a0204b00    mov dword ptr [eax], 0x4b20a0
0x44d925  eb0b            jmp 0x44d932
0x44d927  33c0            xor eax, eax
0x44d929  eb07            jmp 0x44d932
```

---

## `0x46aeca` (1166B)


```asm
0x46aeca  6a0c            push 0xc
0x46aecc  b8bcf44a00      mov eax, 0x4af4bc
0x46aed1  e865f8ffff      call 0x46a73b
0x46aed6  8b450c          mov eax, dword ptr [ebp + 0xc]
0x46aed9  33ff            xor edi, edi
0x46aedb  8b5d14          mov ebx, dword ptr [ebp + 0x14]
0x46aede  83e002          and eax, 2
0x46aee1  8945ec          mov dword ptr [ebp - 0x14], eax
0x46aee4  745f            je 0x46af45
0x46aee6  b93c4a4d00      mov ecx, 0x4d4a3c
0x46aeeb  e80c2cfeff      call 0x44dafc
0x46aef0  85db            test ebx, ebx
0x46aef2  753c            jne 0x46af30
0x46aef4  6a44            push 0x44
0x46aef6  8945f0          mov dword ptr [ebp - 0x10], eax
0x46aef9  e8f617feff      call 0x44c6f4
0x46aefe  8bf0            mov esi, eax
0x46af00  8975e8          mov dword ptr [ebp - 0x18], esi
0x46af03  59              pop ecx
0x46af04  85f6            test esi, esi
0x46af06  7415            je 0x46af1d
0x46af08  ff7508          push dword ptr [ebp + 8]
0x46af0b  8bce            mov ecx, esi
0x46af0d  897e04          mov dword ptr [esi + 4], edi
0x46af10  c706dc594b00    mov dword ptr [esi], 0x4b59dc
0x46af16  e8bf0e0000      call 0x46bdda
0x46af1b  eb02            jmp 0x46af1f
0x46af1d  8bf7            mov esi, edi
0x46af1f  ff75f0          push dword ptr [ebp - 0x10]
0x46af22  56              push esi
0x46af23  ff7510          push dword ptr [ebp + 0x10]
0x46af26  e8c827feff      call 0x44d6f3
0x46af2b  83c40c          add esp, 0xc
0x46af2e  eb15            jmp 0x46af45
0x46af30  53              push ebx
0x46af31  8bf0            mov esi, eax
0x46af33  e8b876fbff      call 0x4225f0
0x46af38  56              push esi
0x46af39  50              push eax
0x46af3a  ff7510          push dword ptr [ebp + 0x10]
0x46af3d  e8b127feff      call 0x44d6f3
0x46af42  83c410          add esp, 0x10
0x46af45  f6450c08        test byte ptr [ebp + 0xc], 8
0x46af49  0f84e8000000    je 0x46b037
0x46af4f  b9c44f4d00      mov ecx, 0x4d4fc4
0x46af54  e8a32bfeff      call 0x44dafc
0x46af59  8945f0          mov dword ptr [ebp - 0x10], eax
0x46af5c  85db            test ebx, ebx
0x46af5e  751e            jne 0x46af7e
0x46af60  6a08            push 8
0x46af62  e88d17feff      call 0x44c6f4
0x46af67  8945e8          mov dword ptr [ebp - 0x18], eax
0x46af6a  59              pop ecx
0x46af6b  85c0            test eax, eax
0x46af6d  740b            je 0x46af7a
0x46af6f  897804          mov dword ptr [eax + 4], edi
0x46af72  c700705a4b00    mov dword ptr [eax], 0x4b5a70
0x46af78  eb0b            jmp 0x46af85
0x46af7a  8bc7            mov eax, edi
0x46af7c  eb07            jmp 0x46af85
```

---

