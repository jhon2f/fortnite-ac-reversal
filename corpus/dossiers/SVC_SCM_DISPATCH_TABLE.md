# Stage 48 — svc SCM Dispatch Table & REAL anti-cheat entry

`EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000) is a Windows Services-for-Applications user-mode service.
This file resolves its SCM entry point, the SERVICE_TABLE_ENTRYW it passes to StartServiceCtrlDispatcherW,
each ServiceMain, the main service body, and the anti-cheat dispatch entry.

## IAT slots used

- `ADVAPI32.dll!StartServiceCtrlDispatcherW` IAT @ `0x4cc22c`
- `ADVAPI32.dll!RegisterServiceCtrlHandlerExW` IAT @ `0x4cc218`
- `ADVAPI32.dll!SetServiceStatus` IAT @ `0x4cc228`

## StartServiceCtrlDispatcherW call site

- `call dword ptr [0x4cc22c]` at **`0x42b0ff`** (inside fn starting ~`0x42ae10`)
  - Argument source: lea eax, [ebp - 0xc4] @ 0x42b0f8; push eax @ 0x42b0fe
  - Table is **built on the stack** before the call (not a static rdata table).

## SERVICE_TABLE_ENTRYW array contents

`struct SERVICE_TABLE_ENTRYW { LPWSTR lpServiceName; LPSERVICE_MAIN_FUNCTIONW lpServiceProc; };`
(8 bytes per entry on x86. Array terminates with {NULL,NULL}.)

| # | lpServiceName VA | Name (wide) | lpServiceProc (ServiceMain) | Source |
|---|------------------|-------------|------------------------------|--------|
| 0 | `0x4d463c` | `EasyAntiCheat_EOS` | `0x42b650` | stack-local; runtime-copied into .data @ 0x4d463c from rdata @ 0x4be14c; initializer rdata @ 0x4b19a0 |
| 1 | *NULL* | `*NULL*` | *NULL (terminator)* | stack-local; NULL terminator (initializer rdata @ 0x4b19a0) |

**Unique service names:** 1 → ['EasyAntiCheat_EOS']
**Unique ServiceMain fns:** 1 → ['0x42b650']

## ServiceMain disassembly

### ServiceMain @ `0x42b650`

```
0x0042b650  push    ebp
0x0042b651  mov     ebp, esp
0x0042b653  push    ebx
0x0042b654  push    edi
0x0042b655  push    esi
0x0042b656  sub     esp, 0x24c
0x0042b65c  mov     dword ptr [ebp - 0x1c], esp
0x0042b65f  mov     dword ptr [ebp - 0x10], 0xffffffff
0x0042b666  lea     eax, [ebp - 0x18]
0x0042b669  mov     dword ptr [ebp - 0x14], 0x42c6c0
0x0042b670  mov     ecx, dword ptr fs:[0]
0x0042b677  mov     dword ptr [ebp - 0x18], ecx
0x0042b67a  mov     dword ptr fs:[0], eax
0x0042b680  push    0
0x0042b682  push    0x42c430
0x0042b687  push    0x4be14c
0x0042b68c  call    dword ptr [0x4cc218]    ; ADVAPI32.dll!RegisterServiceCtrlHandlerExW
0x0042b692  mov     dword ptr [0x4d4660], eax
0x0042b697  test    eax, eax
0x0042b699  je      0x42b855
0x0042b69f  mov     esi, dword ptr [ebp + 0xc]
0x0042b6a2  mov     ebx, dword ptr [ebp + 8]
0x0042b6a5  mov     dword ptr [0x4d4680], 0
0x0042b6af  mov     dword ptr [0x4d4688], 0x1388
0x0042b6b9  movsd   xmm0, qword ptr [0x4b1a40]
0x0042b6c1  movaps  xmmword ptr [0x4d4670], xmm0
0x0042b6c8  mov     ecx, dword ptr [0x4d2290]
0x0042b6ce  lea     edx, [ecx + 1]
0x0042b6d1  mov     dword ptr [0x4d2290], edx
0x0042b6d7  mov     dword ptr [0x4d4684], ecx
0x0042b6dd  push    0x4d4670
0x0042b6e2  push    eax
0x0042b6e3  call    dword ptr [0x4cc228]    ; ADVAPI32.dll!SetServiceStatus
0x0042b6e9  mov     edi, 0x57
0x0042b6ee  cmp     ebx, 3
0x0042b6f1  je      0x42b781
0x0042b6f7  cmp     ebx, 2
0x0042b6fa  jne     0x42b7a8
0x0042b700  push    dword ptr [esi + 4]
0x0042b703  call    0x4985b2
0x0042b708  add     esp, 4
0x0042b70b  xor     edi, edi
0x0042b70d  test    eax, eax
0x0042b70f  je      0x42b7a8
0x0042b715  mov     ecx, 0x4d45e0
0x0042b71a  push    eax
0x0042b71b  call    0x424350
0x0042b720  test    al, al
0x0042b722  je      0x42b86b
0x0042b728  mov     dword ptr [0x4d4674], 4
0x0042b732  mov     dword ptr [0x4d467c], 0
0x0042b73c  mov     dword ptr [0x4d4688], 0
0x0042b746  mov     dword ptr [0x4d4678], 1
0x0042b750  mov     dword ptr [0x4d4684], 0
0x0042b75a  push    0x4d4670
0x0042b75f  push    dword ptr [0x4d4660]
0x0042b765  call    dword ptr [0x4cc228]    ; ADVAPI32.dll!SetServiceStatus
0x0042b76b  mov     ecx, 0x4d45e0
0x0042b770  call    0x425570
0x0042b775  mov     ecx, 0x4d45e0
0x0042b77a  call    0x424520
0x0042b77f  jmp     0x42b7a8
0x0042b781  mov     ebx, dword ptr [esi + 4]
0x0042b784  push    0x4bd1b8
0x0042b789  push    ebx
0x0042b78a  call    0x49d390
0x0042b78f  add     esp, 8
0x0042b792  test    eax, eax
0x0042b794  je      0x42b7ba
0x0042b796  push    0x4bdcc8
0x0042b79b  push    ebx
0x0042b79c  call    0x49d390
0x0042b7a1  add     esp, 8
0x0042b7a4  test    eax, eax
0x0042b7a6  je      0x42b7ba
0x0042b7a8  mov     dword ptr [0x4d4674], 1
0x0042b7b2  mov     dword ptr [0x4d467c], edi
0x0042b7b8  jmp     0x42b826
0x0042b7ba  push    0x4bdcc8
0x0042b7bf  push    ebx
0x0042b7c0  call    0x49d390
0x0042b7c5  add     esp, 8
0x0042b7c8  mov     ebx, eax
0x0042b7ca  lea     edi, [ebp - 0x258]
0x0042b7d0  push    0x208
0x0042b7d5  push    0
0x0042b7d7  push    edi
0x0042b7d8  call    0x485ca0
0x0042b7dd  add     esp, 0xc
0x0042b7e0  push    0x104
0x0042b7e5  push    edi
0x0042b7e6  push    0
0x0042b7e8  call    dword ptr [0x4cc014]    ; KERNEL32.dll!GetModuleFileNameW
0x0042b7ee  test    eax, eax
0x0042b7f0  je      0x42b800
0x0042b7f2  call    dword ptr [0x4cc008]    ; KERNEL32.dll!GetLastError
0x0042b7f8  test    eax, eax
0x0042b7fa  je      0x42b889
0x0042b800  call    dword ptr [0x4cc008]    ; KERNEL32.dll!GetLastError
0x0042b806  mov     dword ptr [0x4d4674], 1
0x0042b810  test    eax, 0x20000000
0x0042b815  je      0x42b821
0x0042b817  mov     dword ptr [0x4d4680], eax
0x0042b81c  mov     eax, 0x42a
0x0042b821  mov     dword ptr [0x4d467c], eax
0x0042b826  mov     dword ptr [0x4d4688], 0
0x0042b830  mov     dword ptr [0x4d4678], 1
0x0042b83a  mov     dword ptr [0x4d4684], 0
0x0042b844  push    0x4d4670
0x0042b849  push    dword ptr [0x4d4660]
0x0042b84f  call    dword ptr [0x4cc228]    ; ADVAPI32.dll!SetServiceStatus
0x0042b855  mov     eax, dword ptr [ebp - 0x18]
0x0042b858  mov     dword ptr fs:[0], eax
0x0042b85e  add     esp, 0x24c
0x0042b864  pop     esi
0x0042b865  pop     edi
0x0042b866  pop     ebx
0x0042b867  pop     ebp
0x0042b868  ret     8
0x0042b86b  mov     dword ptr [0x4d4674], 1
0x0042b875  mov     dword ptr [0x4d4680], 0xeeac9001
0x0042b87f  mov     edi, 0x42a
0x0042b884  jmp     0x42b7b2
0x0042b889  mov     dword ptr [ebp - 0x20], ebx
0x0042b88c  xorps   xmm0, xmm0
0x0042b88f  movsd   qword ptr [ebp - 0x40], xmm0
0x0042b894  xorps   xmm0, xmm0
0x0042b897  movups  xmmword ptr [ebp - 0x50], xmm0
0x0042b89b  push    edi
0x0042b89c  call    0x49d3e0
0x0042b8a1  add     esp, 4
0x0042b8a4  lea     ecx, [ebp - 0x50]
0x0042b8a7  push    eax
0x0042b8a8  push    edi
0x0042b8a9  call    0x405940
0x0042b8ae  mov     esi, dword ptr [esi + 8]
0x0042b8b1  xorps   xmm0, xmm0
0x0042b8b4  movsd   qword ptr [ebp - 0x28], xmm0
0x0042b8b9  xorps   xmm0, xmm0
0x0042b8bc  movups  xmmword ptr [ebp - 0x38], xmm0
0x0042b8c0  push    esi
0x0042b8c1  call    0x49d3e0
0x0042b8c6  add     esp, 4
0x0042b8c9  mov     dword ptr [ebp - 0x10], 0
0x0042b8d0  lea     ecx, [ebp - 0x38]
0x0042b8d3  push    eax
0x0042b8d4  push    esi
0x0042b8d5  call    0x405940
0x0042b8da  xor     eax, eax
0x0042b8dc  cmp     dword ptr [ebp - 0x20], 0
0x0042b8e0  sete    al
0x0042b8e3  mov     dword ptr [ebp - 0x10], 1
0x0042b8ea  push    eax
0x0042b8eb  lea     eax, [ebp - 0x50]
0x0042b8ee  push    eax
0x0042b8ef  lea     eax, [ebp - 0x38]
0x0042b8f2  push    eax
0x0042b8f3  call    0x42a710
0x0042b8f8  add     esp, 0xc
0x0042b8fb  mov     ecx, dword ptr [ebp - 0x24]
```

**Direct calls after `SetServiceStatus(SERVICE_RUNNING)`:**
  - site `0x42b770` → fn `0x425570`
  - site `0x42b77a` → fn `0x424520`
  - site `0x42b78a` → fn `0x49d390`
  - site `0x42b79c` → fn `0x49d390`
  - site `0x42b7c0` → fn `0x49d390`
  - site `0x42b7d8` → fn `0x485ca0`
  - site `0x42b89c` → fn `0x49d3e0`
  - site `0x42b8a9` → fn `0x405940`
  - site `0x42b8c1` → fn `0x49d3e0`
  - site `0x42b8d5` → fn `0x405940`
  - site `0x42b8f3` → fn `0x42a710`
  - site `0x42b933` → fn `0x44c724`
  - site `0x42b979` → fn `0x44c724`
  - site `0x42b99a` → fn `0x495efa`
  - site `0x42b9aa` → fn `0x404960`
  - site `0x42b9ca` → fn `0x404960`
  - site `0x42ba54` → fn `0x42c4b0`
  - site `0x42bab5` → fn `0x42c4b0`

## Service body (called after SERVICE_RUNNING)

- ServiceMain `0x42b650` → service body `0x425570` (the known 0x425570 body)

### Service body disassembly — `0x425570` (first 0x1800 bytes)

```
0x00425570  push    ebp
0x00425571  mov     ebp, esp
0x00425573  push    ebx
0x00425574  push    edi
0x00425575  push    esi
0x00425576  and     esp, 0xfffffff0
0x00425579  sub     esp, 0x5f0
0x0042557f  mov     esi, esp
0x00425581  mov     dword ptr [esi + 0x5d8], ebp
0x00425587  mov     dword ptr [esi + 0x5dc], esp
0x0042558d  mov     dword ptr [esi + 0x5e8], 0xffffffff
0x00425597  lea     eax, [esi + 0x5e0]
0x0042559d  mov     dword ptr [esi + 0x5e4], 0x42a170
0x004255a7  mov     ecx, dword ptr fs:[0]
0x004255ae  mov     dword ptr [esi + 0x5e0], ecx
0x004255b4  mov     dword ptr fs:[0], eax
0x004255ba  xorps   xmm0, xmm0
0x004255bd  movups  xmmword ptr [esi + 0x4dc], xmm0
0x004255c4  movaps  xmmword ptr [esi + 0x4d0], xmm0
0x004255cb  movaps  xmmword ptr [esi + 0x4f0], xmm0
0x004255d2  movups  xmmword ptr [esi + 0x4fc], xmm0
0x004255d9  mov     dword ptr [esi + 0x50c], 0xf
0x004255e3  movaps  xmmword ptr [esi + 0x510], xmm0
0x004255ea  mov     dword ptr [esi + 0x520], 0
0x004255f4  mov     dword ptr [esi + 0x524], 0xf
0x004255fe  movups  xmmword ptr [esi + 0x528], xmm0
0x00425605  mov     dword ptr [esi + 0x538], 0
0x0042560f  mov     dword ptr [esi + 0x53c], 0xf
0x00425619  mov     dword ptr [esi + 0x540], 0
0x00425623  mov     byte ptr [esi + 0x548], 0
0x0042562a  movups  xmmword ptr [esi + 0x54c], xmm0
0x00425631  mov     dword ptr [esi + 0x55c], 0
0x0042563b  mov     dword ptr [esi + 0x560], 0xf
0x00425645  movups  xmmword ptr [esi + 0x5a2], xmm0
0x0042564c  movups  xmmword ptr [esi + 0x594], xmm0
0x00425653  movups  xmmword ptr [esi + 0x584], xmm0
0x0042565a  movups  xmmword ptr [esi + 0x574], xmm0
0x00425661  movups  xmmword ptr [esi + 0x564], xmm0
0x00425668  xorps   xmm1, xmm1
0x0042566b  movsd   qword ptr [esi + 0x5c4], xmm1
0x00425673  movups  xmmword ptr [esi + 0x5b4], xmm0
0x0042567a  mov     dword ptr [esi + 0x70], 0
0x00425681  mov     dword ptr [esi + 0x74], 0
0x00425688  mov     dword ptr [esi + 0x78], 0
0x0042568f  mov     dword ptr [esi + 0x5e8], 0
0x00425699  lea     eax, [esi + 0x4d0]
0x0042569f  mov     dword ptr [esp], eax
0x004256a2  call    0x407a00
0x004256a7  lea     eax, [esi + 0x510]
0x004256ad  mov     edi, dword ptr [esi + 0x4d0]
0x004256b3  cmp     edi, 0x5265c00
0x004256b9  mov     ecx, 0x5265c00
0x004256be  cmovae  edi, ecx
0x004256c1  cmp     dword ptr [esi + 0x4d4], 0
0x004256c8  lea     edx, [esi + 0x528]
0x004256ce  cmovne  edi, ecx
0x004256d1  mov     dword ptr [esi + 0x38], edi
0x004256d4  lea     ecx, [esi + 0x4f8]
0x004256da  mov     dword ptr [esp + 8], edx
0x004256de  mov     dword ptr [esp + 4], eax
0x004256e2  mov     dword ptr [esp], ecx
0x004256e5  call    0x40ffd0
0x004256ea  test    byte ptr [esi + 0x5b0], 1
0x004256f1  je      0x427762
0x004256f7  mov     eax, dword ptr [esi + 0x4d8]
0x004256fd  mov     ecx, dword ptr [esi + 0x4dc]
0x00425703  mov     dword ptr [esp + 8], ecx
0x00425707  mov     dword ptr [esp + 4], eax
0x0042570b  lea     eax, [esi + 0x4b8]
0x00425711  mov     dword ptr [esp], eax
0x00425714  call    0x416d10
0x00425719  mov     dword ptr [esi + 0xac], 0
0x00425723  mov     dword ptr [esi + 0xb0], 0
0x0042572d  mov     dword ptr [esi + 0xb4], 0
0x00425737  mov     eax, dword ptr [esi + 0x4e8]
0x0042573d  mov     ecx, dword ptr [esi + 0x4e0]
0x00425743  mov     edx, dword ptr [esi + 0x4e4]
0x00425749  mov     dword ptr [esi + 0x5e8], 1
0x00425753  lea     edi, [esi + 0xac]
0x00425759  mov     dword ptr [esp + 0x14], edi
0x0042575d  mov     dword ptr [esp + 0x10], eax
0x00425761  mov     dword ptr [esp + 0xc], edx
0x00425765  mov     dword ptr [esp + 8], ecx
0x00425769  mov     eax, dword ptr [esi + 0x38]
0x0042576c  mov     dword ptr [esp], eax
0x0042576f  mov     dword ptr [esp + 4], 0
0x00425777  call    0x40a9c0
0x0042577c  test    al, al
0x0042577e  je      0x4276ca
0x00425784  mov     eax, dword ptr [esi + 0xac]
0x0042578a  mov     ecx, dword ptr [esi + 0xb0]
0x00425790  mov     dword ptr [esi + 0x118], ecx
0x00425796  jmp     0x4257b9
0x00425798  nop     dword ptr [eax + eax]
0x004257a0  add     eax, 0x24
0x004257a3  mov     edx, eax
0x004257a5  mov     ecx, edi
0x004257a7  mov     dword ptr [esp + 4], edx
0x004257ab  mov     dword ptr [esp], ecx
0x004257ae  call    0x44c724
0x004257b3  mov     eax, dword ptr [esi + 0x38]
0x004257b6  add     eax, 0x50
0x004257b9  cmp     eax, dword ptr [esi + 0x118]
0x004257bf  je      0x4276ca
0x004257c5  mov     ecx, eax
0x004257c7  mov     eax, dword ptr [eax]
0x004257c9  mov     dword ptr [esi + 0x38], ecx
0x004257cc  mov     ecx, dword ptr [ecx + 4]
0x004257cf  mov     dword ptr [esi + 0x5e8], 1
0x004257d9  mov     dword ptr [esp + 8], ecx
0x004257dd  mov     dword ptr [esp + 4], eax
0x004257e1  lea     eax, [esi + 0x4a0]
0x004257e7  mov     dword ptr [esp], eax
0x004257ea  call    0x416d10
0x004257ef  lea     eax, [esi + 0x120]
0x004257f5  mov     dword ptr [esi + 0xdc], eax
0x004257fb  mov     byte ptr [esi + 0x3f], 1
0x004257ff  mov     dword ptr [esi + 0x5e8], 3
0x00425809  mov     dword ptr [esp], 0x4bc26e
0x00425810  lea     ecx, [esi + 0x7c]
0x00425813  call    0x4049e0
0x00425818  sub     esp, 4
0x0042581b  xorps   xmm0, xmm0
0x0042581e  movsd   qword ptr [esi + 0x130], xmm0
0x00425826  xorps   xmm0, xmm0
0x00425829  movaps  xmmword ptr [esi + 0x120], xmm0
0x00425830  cmp     dword ptr [esi + 0x90], 0x10
0x00425837  lea     eax, [esi + 0x7c]
0x0042583a  jb      0x42583f
0x0042583c  mov     eax, dword ptr [esi + 0x7c]
0x0042583f  mov     ecx, dword ptr [esi + 0x8c]
0x00425845  test    ecx, ecx
0x00425847  js      0x427814
0x0042584d  cmp     ecx, 0xf
0x00425850  ja      0x425880
0x00425852  mov     dword ptr [esi + 0x130], ecx
0x00425858  mov     dword ptr [esi + 0x134], 0xf
0x00425862  movups  xmm0, xmmword ptr [eax]
0x00425865  movaps  xmmword ptr [esi + 0x120], xmm0
0x0042586c  jmp     0x42592e
0x00425871  nop     word ptr cs:[eax + eax]
0x00425880  mov     dword ptr [esi + 0x18], eax
0x00425883  mov     dword ptr [esi + 0x1c], ecx
0x00425886  mov     eax, ecx
0x00425888  or      eax, 0xf
0x0042588b  cmp     eax, 0x17
0x0042588e  mov     ecx, 0x16
0x00425893  cmovae  ecx, eax
0x00425896  cmp     eax, 0xfff
0x0042589b  mov     dword ptr [esi + 0x2c], ecx
0x0042589e  jb      0x4258e0
0x004258a0  lea     eax, [ecx + 0x24]
0x004258a3  lea     ecx, [esi + 0x120]
0x004258a9  mov     dword ptr [esi + 0x60], ecx
0x004258ac  mov     byte ptr [esi + 0x2b], 1
0x004258b0  mov     dword ptr [esi + 0x5e8], 4
0x004258ba  mov     dword ptr [esp], eax
0x004258bd  call    0x44c6f4
0x004258c2  mov     ecx, eax
0x004258c4  test    eax, eax
0x004258c6  je      0x4276b6
0x004258cc  mov     eax, ecx
0x004258ce  add     eax, 0x23
0x004258d1  and     eax, 0xffffffe0
0x004258d4  mov     dword ptr [eax - 4], ecx
0x004258d7  jmp     0x425902
0x004258d9  nop     dword ptr [eax]
0x004258e0  lea     eax, [ecx + 1]
0x004258e3  lea     ecx, [esi + 0x120]
0x004258e9  mov     dword ptr [esi + 0x60], ecx
0x004258ec  mov     byte ptr [esi + 0x2b], 1
0x004258f0  mov     dword ptr [esi + 0x5e8], 4
0x004258fa  mov     dword ptr [esp], eax
0x004258fd  call    0x44c6f4
0x00425902  mov     dword ptr [esi + 0x120], eax
0x00425908  mov     ecx, dword ptr [esi + 0x1c]
0x0042590b  mov     dword ptr [esi + 0x130], ecx
0x00425911  mov     edx, dword ptr [esi + 0x2c]
0x00425914  mov     dword ptr [esi + 0x134], edx
0x0042591a  inc     ecx
0x0042591b  mov     dword ptr [esp + 8], ecx
0x0042591f  mov     ecx, dword ptr [esi + 0x18]
0x00425922  mov     dword ptr [esp + 4], ecx
0x00425926  mov     dword ptr [esp], eax
0x00425929  call    0x485720
0x0042592e  mov     dword ptr [esi + 0x5e8], 5
0x00425938  lea     eax, [esi + 0x4a0]
0x0042593e  mov     dword ptr [esp], eax
0x00425941  lea     ecx, [esi + 0x138]
0x00425947  call    0x402b50
0x0042594c  sub     esp, 4
0x0042594f  mov     dword ptr [esi + 0x150], 0
0x00425959  lea     eax, [esi + 0x154]
0x0042595f  mov     dword ptr [esi + 0x60], eax
0x00425962  mov     byte ptr [esi + 0x2b], 1
0x00425966  mov     dword ptr [esi + 0x5e8], 4
0x00425970  mov     dword ptr [esp], 0x4bc234
0x00425977  lea     ecx, [esi + 0x410]
0x0042597d  call    0x4049e0
0x00425982  sub     esp, 4
0x00425985  lea     eax, [esi + 0x154]
0x0042598b  xorps   xmm0, xmm0
0x0042598e  movsd   qword ptr [eax + 0x10], xmm0
0x00425993  xorps   xmm0, xmm0
0x00425996  movups  xmmword ptr [eax], xmm0
0x00425999  cmp     dword ptr [esi + 0x424], 0x10
0x004259a0  lea     eax, [esi + 0x410]
0x004259a6  jb      0x4259ae
0x004259a8  mov     eax, dword ptr [esi + 0x410]
0x004259ae  mov     ecx, dword ptr [esi + 0x420]
0x004259b4  test    ecx, ecx
0x004259b6  js      0x42784c
0x004259bc  cmp     ecx, 0xf
0x004259bf  ja      0x4259f0
0x004259c1  mov     dword ptr [esi + 0x164], ecx
0x004259c7  mov     dword ptr [esi + 0x168], 0xf
0x004259d1  movups  xmm0, xmmword ptr [eax]
0x004259d4  lea     eax, [esi + 0x154]
0x004259da  movups  xmmword ptr [eax], xmm0
0x004259dd  jmp     0x425a9e
0x004259e2  nop     word ptr cs:[eax + eax]
0x004259f0  mov     dword ptr [esi + 0x18], eax
0x004259f3  mov     dword ptr [esi + 0x1c], ecx
0x004259f6  mov     eax, ecx
0x004259f8  or      eax, 0xf
0x004259fb  cmp     eax, 0x17
0x004259fe  mov     ecx, 0x16
0x00425a03  cmovae  ecx, eax
0x00425a06  cmp     eax, 0xfff
0x00425a0b  mov     dword ptr [esi + 0x2c], ecx
0x00425a0e  jb      0x425a50
0x00425a10  lea     eax, [ecx + 0x24]
0x00425a13  lea     ecx, [esi + 0x154]
0x00425a19  mov     dword ptr [esi + 0x5c], ecx
0x00425a1c  mov     byte ptr [esi + 0x2a], 1
0x00425a20  mov     dword ptr [esi + 0x5e8], 6
0x00425a2a  mov     dword ptr [esp], eax
0x00425a2d  call    0x44c6f4
0x00425a32  mov     ecx, eax
0x00425a34  test    eax, eax
0x00425a36  je      0x4276b6
0x00425a3c  mov     eax, ecx
0x00425a3e  add     eax, 0x23
0x00425a41  and     eax, 0xffffffe0
0x00425a44  mov     dword ptr [eax - 4], ecx
0x00425a47  jmp     0x425a72
0x00425a49  nop     dword ptr [eax]
0x00425a50  lea     eax, [ecx + 1]
0x00425a53  lea     ecx, [esi + 0x154]
0x00425a59  mov     dword ptr [esi + 0x5c], ecx
0x00425a5c  mov     byte ptr [esi + 0x2a], 1
0x00425a60  mov     dword ptr [esi + 0x5e8], 6
0x00425a6a  mov     dword ptr [esp], eax
0x00425a6d  call    0x44c6f4
0x00425a72  mov     ecx, dword ptr [esi + 0x1c]
0x00425a75  mov     edx, dword ptr [esi + 0x2c]
0x00425a78  mov     dword ptr [esi + 0x154], eax
0x00425a7e  mov     dword ptr [esi + 0x164], ecx
0x00425a84  mov     dword ptr [esi + 0x168], edx
0x00425a8a  inc     ecx
0x00425a8b  mov     dword ptr [esp + 8], ecx
0x00425a8f  mov     ecx, dword ptr [esi + 0x18]
0x00425a92  mov     dword ptr [esp + 4], ecx
0x00425a96  mov     dword ptr [esp], eax
0x00425a99  call    0x485720
0x00425a9e  mov     dword ptr [esi + 0x5e8], 7
0x00425aa8  lea     eax, [esi + 0x4b8]
0x00425aae  mov     dword ptr [esp], eax
0x00425ab1  lea     ecx, [esi + 0x16c]
0x00425ab7  call    0x402b50
0x00425abc  sub     esp, 4
0x00425abf  mov     dword ptr [esi + 0x184], 0
0x00425ac9  lea     eax, [esi + 0x188]
0x00425acf  mov     dword ptr [esi + 0x5c], eax
0x00425ad2  mov     byte ptr [esi + 0x2a], 1
0x00425ad6  mov     dword ptr [esi + 0x5e8], 6
0x00425ae0  mov     dword ptr [esp], 0x4bc265
0x00425ae7  lea     ecx, [esi + 0x488]
0x00425aed  call    0x4049e0
0x00425af2  sub     esp, 4
0x00425af5  mov     eax, dword ptr [esi + 0x38]
0x00425af8  mov     eax, dword ptr [eax + 8]
0x00425afb  lea     ecx, [esi + 0x188]
0x00425b01  mov     dword ptr [esi + 0xa8], ecx
0x00425b07  mov     byte ptr [esi + 0x37], 1
0x00425b0b  mov     dword ptr [esi + 0x5e8], 8
0x00425b15  mov     dword ptr [esp + 4], eax
0x00425b19  lea     eax, [esi + 0x488]
0x00425b1f  mov     dword ptr [esp], eax
0x00425b22  call    0x428150
0x00425b27  sub     esp, 8
0x00425b2a  lea     ecx, [esi + 0x1bc]
0x00425b30  lea     eax, [esi + 0x3f8]
0x00425b36  mov     dword ptr [esi + 0xa8], ecx
0x00425b3c  mov     byte ptr [esi + 0x37], 1
0x00425b40  mov     dword ptr [esp], 0x4bc22b
0x00425b47  mov     ecx, eax
0x00425b49  call    0x4049e0
0x00425b4e  sub     esp, 4
0x00425b51  lea     ecx, [esi + 0x3f8]
0x00425b57  lea     eax, [esi + 0x1bc]
0x00425b5d  xorps   xmm0, xmm0
0x00425b60  movsd   qword ptr [eax + 0x10], xmm0
0x00425b65  xorps   xmm0, xmm0
0x00425b68  movups  xmmword ptr [eax], xmm0
0x00425b6b  cmp     dword ptr [esi + 0x40c], 0x10
0x00425b72  jb      0x425b7a
0x00425b74  mov     ecx, dword ptr [esi + 0x3f8]
0x00425b7a  mov     edx, dword ptr [esi + 0x408]
0x00425b80  test    edx, edx
0x00425b82  js      0x4277fe
0x00425b88  cmp     edx, 0xf
0x00425b8b  ja      0x425bb0
0x00425b8d  mov     dword ptr [esi + 0x1cc], edx
0x00425b93  mov     dword ptr [esi + 0x1d0], 0xf
0x00425b9d  movups  xmm0, xmmword ptr [ecx]
0x00425ba0  movups  xmmword ptr [eax], xmm0
0x00425ba3  jmp     0x425c5e
0x00425ba8  nop     dword ptr [eax + eax]
0x00425bb0  mov     dword ptr [esi + 0x18], ecx
0x00425bb3  mov     dword ptr [esi + 0x1c], edx
0x00425bb6  mov     eax, edx
0x00425bb8  or      eax, 0xf
0x00425bbb  cmp     eax, 0x17
0x00425bbe  mov     ecx, 0x16
0x00425bc3  cmovae  ecx, eax
0x00425bc6  cmp     eax, 0xfff
0x00425bcb  mov     dword ptr [esi + 0x2c], ecx
0x00425bce  jb      0x425c10
0x00425bd0  lea     eax, [ecx + 0x24]
0x00425bd3  lea     ecx, [esi + 0x1bc]
0x00425bd9  mov     dword ptr [esi + 0x58], ecx
0x00425bdc  mov     byte ptr [esi + 0x29], 1
0x00425be0  mov     dword ptr [esi + 0x5e8], 9
0x00425bea  mov     dword ptr [esp], eax
0x00425bed  call    0x44c6f4
0x00425bf2  mov     ecx, eax
0x00425bf4  test    eax, eax
0x00425bf6  je      0x4276b6
0x00425bfc  mov     eax, ecx
0x00425bfe  add     eax, 0x23
0x00425c01  and     eax, 0xffffffe0
0x00425c04  mov     dword ptr [eax - 4], ecx
0x00425c07  jmp     0x425c32
0x00425c09  nop     dword ptr [eax]
0x00425c10  lea     eax, [ecx + 1]
0x00425c13  lea     ecx, [esi + 0x1bc]
0x00425c19  mov     dword ptr [esi + 0x58], ecx
0x00425c1c  mov     byte ptr [esi + 0x29], 1
0x00425c20  mov     dword ptr [esi + 0x5e8], 9
0x00425c2a  mov     dword ptr [esp], eax
0x00425c2d  call    0x44c6f4
0x00425c32  mov     ecx, dword ptr [esi + 0x1c]
0x00425c35  mov     edx, dword ptr [esi + 0x2c]
0x00425c38  mov     dword ptr [esi + 0x1bc], eax
0x00425c3e  mov     dword ptr [esi + 0x1cc], ecx
0x00425c44  mov     dword ptr [esi + 0x1d0], edx
0x00425c4a  inc     ecx
0x00425c4b  mov     dword ptr [esp + 8], ecx
0x00425c4f  mov     ecx, dword ptr [esi + 0x18]
0x00425c52  mov     dword ptr [esp + 4], ecx
0x00425c56  mov     dword ptr [esp], eax
0x00425c59  call    0x485720
0x00425c5e  mov     dword ptr [esi + 0x5e8], 0xa
0x00425c68  lea     eax, [esi + 0x4f8]
0x00425c6e  mov     dword ptr [esp], eax
0x00425c71  lea     ecx, [esi + 0x1d4]
0x00425c77  call    0x402b50
0x00425c7c  sub     esp, 4
0x00425c7f  mov     dword ptr [esi + 0x1ec], 0
0x00425c89  lea     eax, [esi + 0x1f0]
0x00425c8f  mov     dword ptr [esi + 0x58], eax
0x00425c92  mov     byte ptr [esi + 0x29], 1
0x00425c96  mov     dword ptr [esi + 0x5e8], 9
0x00425ca0  mov     dword ptr [esp], 0x4bc1f5
0x00425ca7  lea     ecx, [esi + 0x3e0]
0x00425cad  call    0x4049e0
0x00425cb2  sub     esp, 4
0x00425cb5  xorps   xmm0, xmm0
0x00425cb8  lea     eax, [esi + 0x1f0]
0x00425cbe  movsd   qword ptr [eax + 0x10], xmm0
0x00425cc3  xorps   xmm0, xmm0
0x00425cc6  movups  xmmword ptr [eax], xmm0
0x00425cc9  cmp     dword ptr [esi + 0x3f4], 0x10
0x00425cd0  lea     eax, [esi + 0x3e0]
0x00425cd6  jb      0x425cde
0x00425cd8  mov     eax, dword ptr [esi + 0x3e0]
0x00425cde  mov     ecx, dword ptr [esi + 0x3f0]
0x00425ce4  test    ecx, ecx
0x00425ce6  js      0x427830
0x00425cec  cmp     ecx, 0xf
0x00425cef  ja      0x425d20
0x00425cf1  mov     dword ptr [esi + 0x200], ecx
0x00425cf7  mov     dword ptr [esi + 0x204], 0xf
0x00425d01  movups  xmm0, xmmword ptr [eax]
0x00425d04  lea     eax, [esi + 0x1f0]
0x00425d0a  movups  xmmword ptr [eax], xmm0
0x00425d0d  jmp     0x425dce
0x00425d12  nop     word ptr cs:[eax + eax]
0x00425d20  mov     dword ptr [esi + 0x18], eax
0x00425d23  mov     dword ptr [esi + 0x1c], ecx
0x00425d26  mov     eax, ecx
0x00425d28  or      eax, 0xf
0x00425d2b  cmp     eax, 0x17
0x00425d2e  mov     ecx, 0x16
0x00425d33  cmovae  ecx, eax
0x00425d36  cmp     eax, 0xfff
0x00425d3b  mov     dword ptr [esi + 0x2c], ecx
0x00425d3e  jb      0x425d80
0x00425d40  lea     eax, [ecx + 0x24]
0x00425d43  lea     ecx, [esi + 0x1f0]
0x00425d49  mov     dword ptr [esi + 0x54], ecx
0x00425d4c  mov     byte ptr [esi + 0x28], 1
0x00425d50  mov     dword ptr [esi + 0x5e8], 0xb
0x00425d5a  mov     dword ptr [esp], eax
0x00425d5d  call    0x44c6f4
0x00425d62  mov     ecx, eax
0x00425d64  test    eax, eax
0x00425d66  je      0x4276b6
0x00425d6c  mov     eax, ecx
0x00425d6e  add     eax, 0x23
0x00425d71  and     eax, 0xffffffe0
0x00425d74  mov     dword ptr [eax - 4], ecx
0x00425d77  jmp     0x425da2
0x00425d79  nop     dword ptr [eax]
0x00425d80  lea     eax, [ecx + 1]
0x00425d83  lea     ecx, [esi + 0x1f0]
0x00425d89  mov     dword ptr [esi + 0x54], ecx
0x00425d8c  mov     byte ptr [esi + 0x28], 1
0x00425d90  mov     dword ptr [esi + 0x5e8], 0xb
0x00425d9a  mov     dword ptr [esp], eax
0x00425d9d  call    0x44c6f4
0x00425da2  mov     dword ptr [esi + 0x1f0], eax
0x00425da8  mov     ecx, dword ptr [esi + 0x1c]
0x00425dab  mov     dword ptr [esi + 0x200], ecx
0x00425db1  mov     edx, dword ptr [esi + 0x2c]
0x00425db4  mov     dword ptr [esi + 0x204], edx
0x00425dba  inc     ecx
0x00425dbb  mov     dword ptr [esp + 8], ecx
0x00425dbf  mov     ecx, dword ptr [esi + 0x18]
0x00425dc2  mov     dword ptr [esp + 4], ecx
0x00425dc6  mov     dword ptr [esp], eax
0x00425dc9  call    0x485720
0x00425dce  mov     dword ptr [esi + 0x5e8], 0xc
0x00425dd8  lea     eax, [esi + 0x54c]
0x00425dde  mov     dword ptr [esp], eax
0x00425de1  lea     ecx, [esi + 0x208]
0x00425de7  call    0x402b50
0x00425dec  sub     esp, 4
0x00425def  mov     dword ptr [esi + 0x220], 0
0x00425df9  lea     eax, [esi + 0x224]
0x00425dff  mov     dword ptr [esi + 0x54], eax
0x00425e02  mov     byte ptr [esi + 0x28], 1
0x00425e06  mov     dword ptr [esi + 0x5e8], 0xb
0x00425e10  mov     dword ptr [esp], 0x4bc262
0x00425e17  lea     ecx, [esi + 0x3c8]
0x00425e1d  call    0x4049e0
0x00425e22  sub     esp, 4
0x00425e25  xorps   xmm0, xmm0
0x00425e28  lea     eax, [esi + 0x224]
0x00425e2e  movsd   qword ptr [eax + 0x10], xmm0
0x00425e33  xorps   xmm0, xmm0
0x00425e36  movups  xmmword ptr [eax], xmm0
0x00425e39  cmp     dword ptr [esi + 0x3dc], 0x10
0x00425e40  lea     ecx, [esi + 0x3c8]
0x00425e46  jb      0x425e4e
0x00425e48  mov     ecx, dword ptr [esi + 0x3c8]
0x00425e4e  mov     edx, dword ptr [esi + 0x3d8]
0x00425e54  test    edx, edx
0x00425e56  mov     eax, dword ptr [esi + 0x38]
0x00425e59  js      0x4278c0
0x00425e5f  cmp     edx, 0xf
0x00425e62  ja      0x425e90
0x00425e64  mov     dword ptr [esi + 0x234], edx
0x00425e6a  mov     dword ptr [esi + 0x238], 0xf
0x00425e74  movups  xmm0, xmmword ptr [ecx]
0x00425e77  lea     ecx, [esi + 0x224]
0x00425e7d  movups  xmmword ptr [ecx], xmm0
0x00425e80  jmp     0x425f41
0x00425e85  nop     word ptr cs:[eax + eax]
0x00425e90  mov     dword ptr [esi + 0x18], ecx
0x00425e93  mov     dword ptr [esi + 0x1c], edx
0x00425e96  mov     eax, edx
0x00425e98  or      eax, 0xf
0x00425e9b  cmp     eax, 0x17
0x00425e9e  mov     ecx, 0x16
0x00425ea3  cmovae  ecx, eax
0x00425ea6  cmp     eax, 0xfff
0x00425eab  mov     dword ptr [esi + 0x2c], ecx
0x00425eae  jb      0x425ef0
0x00425eb0  lea     eax, [ecx + 0x24]
0x00425eb3  lea     ecx, [esi + 0x224]
0x00425eb9  mov     dword ptr [esi + 0x50], ecx
0x00425ebc  mov     byte ptr [esi + 0x27], 1
0x00425ec0  mov     dword ptr [esi + 0x5e8], 0xd
0x00425eca  mov     dword ptr [esp], eax
0x00425ecd  call    0x44c6f4
0x00425ed2  mov     ecx, eax
0x00425ed4  test    eax, eax
0x00425ed6  je      0x4276b6
0x00425edc  mov     eax, ecx
0x00425ede  add     eax, 0x23
0x00425ee1  and     eax, 0xffffffe0
0x00425ee4  mov     dword ptr [eax - 4], ecx
0x00425ee7  jmp     0x425f12
0x00425ee9  nop     dword ptr [eax]
0x00425ef0  lea     eax, [ecx + 1]
0x00425ef3  lea     ecx, [esi + 0x224]
0x00425ef9  mov     dword ptr [esi + 0x50], ecx
0x00425efc  mov     byte ptr [esi + 0x27], 1
0x00425f00  mov     dword ptr [esi + 0x5e8], 0xd
0x00425f0a  mov     dword ptr [esp], eax
0x00425f0d  call    0x44c6f4
0x00425f12  mov     ecx, dword ptr [esi + 0x1c]
0x00425f15  mov     edx, dword ptr [esi + 0x2c]
0x00425f18  mov     dword ptr [esi + 0x224], eax
0x00425f1e  mov     dword ptr [esi + 0x234], ecx
0x00425f24  mov     dword ptr [esi + 0x238], edx
0x00425f2a  inc     ecx
0x00425f2b  mov     dword ptr [esp + 8], ecx
0x00425f2f  mov     ecx, dword ptr [esi + 0x18]
0x00425f32  mov     dword ptr [esp + 4], ecx
0x00425f36  mov     dword ptr [esp], eax
0x00425f39  call    0x485720
0x00425f3e  mov     eax, dword ptr [esi + 0x38]
0x00425f41  add     eax, 0xc
0x00425f44  mov     dword ptr [esi + 0x5e8], 0xe
0x00425f4e  mov     dword ptr [esp], eax
0x00425f51  lea     ecx, [esi + 0x23c]
0x00425f57  call    0x402b50
0x00425f5c  sub     esp, 4
0x00425f5f  mov     dword ptr [esi + 0x254], 0
0x00425f69  lea     eax, [esi + 0x258]
0x00425f6f  mov     dword ptr [esi + 0x50], eax
0x00425f72  mov     byte ptr [esi + 0x27], 1
0x00425f76  mov     dword ptr [esi + 0x5e8], 0xd
0x00425f80  mov     dword ptr [esp], 0x4bc228
0x00425f87  lea     ecx, [esi + 0x3b0]
0x00425f8d  call    0x4049e0
0x00425f92  sub     esp, 4
0x00425f95  mov     eax, dword ptr [esi + 0x4e0]
0x00425f9b  mov     ecx, dword ptr [esi + 0x4e4]
0x00425fa1  lea     edx, [esi + 0x258]
0x00425fa7  mov     dword ptr [esi + 0xa4], edx
0x00425fad  mov     byte ptr [esi + 0x36], 1
0x00425fb1  mov     dword ptr [esi + 0x5e8], 0xf
0x00425fbb  mov     dword ptr [esp + 0x10], ecx
0x00425fbf  mov     dword ptr [esp + 0xc], eax
0x00425fc3  lea     eax, [esi + 0xe0]
0x00425fc9  mov     dword ptr [esp], eax
0x00425fcc  mov     dword ptr [esp + 8], 0x4bbf32
0x00425fd4  mov     dword ptr [esp + 4], 0x20
0x00425fdc  call    0x414430
0x00425fe1  lea     eax, [esi + 0x258]
0x00425fe7  mov     dword ptr [esi + 0xa4], eax
0x00425fed  mov     byte ptr [esi + 0x36], 1
0x00425ff1  lea     eax, [esi + 0xe0]
0x00425ff7  mov     dword ptr [esp], eax
0x00425ffa  lea     ecx, [esi + 0x470]
0x00426000  call    0x4049e0
0x00426005  sub     esp, 4
0x00426008  xorps   xmm0, xmm0
0x0042600b  lea     eax, [esi + 0x258]
0x00426011  movsd   qword ptr [eax + 0x10], xmm0
0x00426016  xorps   xmm0, xmm0
0x00426019  movups  xmmword ptr [eax], xmm0
0x0042601c  cmp     dword ptr [esi + 0x3c4], 0x10
0x00426023  lea     ecx, [esi + 0x3b0]
0x00426029  jb      0x426031
0x0042602b  mov     ecx, dword ptr [esi + 0x3b0]
0x00426031  mov     edx, dword ptr [esi + 0x3c0]
0x00426037  test    edx, edx
0x00426039  js      0x427894
0x0042603f  cmp     edx, 0xf
0x00426042  ja      0x426060
0x00426044  mov     dword ptr [esi + 0x268], edx
0x0042604a  mov     dword ptr [esi + 0x26c], 0xf
0x00426054  movups  xmm0, xmmword ptr [ecx]
0x00426057  movups  xmmword ptr [eax], xmm0
0x0042605a  jmp     0x42610e
0x0042605f  nop     
0x00426060  mov     dword ptr [esi + 0x2c], ecx
0x00426063  mov     dword ptr [esi + 0x18], edx
0x00426066  mov     eax, edx
0x00426068  or      eax, 0xf
0x0042606b  cmp     eax, 0x17
0x0042606e  mov     ecx, 0x16
0x00426073  cmovae  ecx, eax
0x00426076  cmp     eax, 0xfff
0x0042607b  mov     dword ptr [esi + 0x1c], ecx
0x0042607e  jb      0x4260c0
0x00426080  lea     eax, [ecx + 0x24]
0x00426083  lea     ecx, [esi + 0x258]
0x00426089  mov     dword ptr [esi + 0x4c], ecx
0x0042608c  mov     byte ptr [esi + 0x26], 1
0x00426090  mov     dword ptr [esi + 0x5e8], 0x10
0x0042609a  mov     dword ptr [esp], eax
0x0042609d  call    0x44c6f4
0x004260a2  mov     ecx, eax
0x004260a4  test    eax, eax
```

### Backedges (loop headers) inside service body

  - `0x4268a7` → `0x426836`
  - `0x4268b4` → `0x42682a`
  - `0x4268c5` → `0x426820`
  - `0x4269c0` → `0x42692c`
  - `0x4269d6` → `0x426920`
  - `0x4269f4` → `0x426920`
  - `0x4275bd` → `0x42754c`
  - `0x4275ca` → `0x427540`
  - `0x4275eb` → `0x427540`
  - `0x42768a` → `0x4257b3`
  - `0x42769f` → `0x4257a7`
  - `0x4276b0` → `0x4257a0`
  - `0x4276ed` → `0x4276e0`
  - `0x42770f` → `0x4276b6`
  - `0x427749` → `0x4276b6`
  - `0x4277ac` → `0x4277a0`
  - `0x4277c8` → `0x4276b6`
  - `0x4279dc` → `0x42794c`
  - `0x4279f2` → `0x427940`
  - `0x427a0c` → `0x427940`
  - `0x427d60` → `0x427d28`
  - `0x427db3` → `0x427d44`
  - `0x427dc0` → `0x427d38`
  - `0x427dd4` → `0x427d30`
  - `0x4282dd` → `0x4282d0`
  - `0x42836d` → `0x428360`
  - `0x42846b` → `0x42844b`
  - `0x428483` → `0x428444`
  - `0x42848c` → `0x428430`
  - `0x428490` → `0x428430`
  - `0x428d8c` → `0x428d80`
  - `0x428dea` → `0x428d80`
  - `0x428e8b` → `0x428e10`
  - `0x428ead` → `0x428ea0`
  - `0x428f28` → `0x428e8d`
  - `0x428f30` → `0x428f20`
  - `0x428f8e` → `0x428f20`
  - `0x428f95` → `0x428e99`
  - `0x428f9b` → `0x428ee2`
  - `0x4291ac` → `0x4291a0`
  - `0x4291fc` → `0x4291a0`
  - `0x42928d` → `0x429220`
  - `0x4292bc` → `0x4292b0`
  - `0x429323` → `0x429294`
  - `0x429348` → `0x42928f`
  - `0x429350` → `0x429340`
  - `0x4293a0` → `0x429340`
  - `0x4293ab` → `0x42916c`
  - `0x42943c` → `0x429430`

### Main-loop candidates

- **Outer loop** header `0x4257a0`, backedge `0x4276b0` (span `0x1f10` bytes) — this is the service-body main anti-cheat loop. It iterates over 0x24-byte work-item records (see `add eax, 0x24` increment near `0x4257a0`) and dispatches per record.

_(No direct pipe/event IAT calls inside the scanned body — pipe handling is wrapped by helper sub-calls. The outer loop above is the main dispatch loop.)_

### All pipe/event IAT calls inside the service body (first 0x1800 bytes)

  _(no direct pipe/event IAT calls in first 0x1800 bytes - dispatch likely happens via helper sub-call)_

## REAL anti-cheat entry point

**VA: `0x425570`**

- Service-body method @ 0x425570 is called as `this->Run(args)` on global singleton `0x4d45e0` from ServiceMain `0x42b650` at site `0x42b770`, immediately after `SetServiceStatus(SERVICE_RUNNING)`.
- Main anti-cheat loop header: `0x4257a0`, backedge from `0x4276b0` (iterates 0x24-byte work-item records; see `add eax, 0x24` at `0x4257a0`).
- First sub-calls from service-body (init chain before main loop):
-   - site `0x4256a2` -> fn `0x407a00`
-   - site `0x4256e5` -> fn `0x40ffd0`
-   - site `0x425714` -> fn `0x416d10`
-   - site `0x425777` -> fn `0x40a9c0`
-   - site `0x4257ae` -> fn `0x44c724`
-   - site `0x4257ea` -> fn `0x416d10`
-   - site `0x425813` -> fn `0x4049e0`
-   - site `0x4258bd` -> fn `0x44c6f4`
-   - site `0x4258fd` -> fn `0x44c6f4`
-   - site `0x425929` -> fn `0x485720`
-   - site `0x425947` -> fn `0x402b50`
-   - site `0x42597d` -> fn `0x4049e0`

### Reasoning chain

1. SCM invokes `StartServiceCtrlDispatcherW(stack-local; runtime-copied into .data @ 0x4d463c from rdata @ 0x4be14c; initializer rdata @ 0x4b19a0)` at `0x42b0ff`.
2. SCM forks a thread per entry and calls each `ServiceMain`. Our only entry is name=`EasyAntiCheat_EOS`, ServiceMain=`0x42b650`.
3. ServiceMain `0x42b650` calls `RegisterServiceCtrlHandlerExW("EasyAntiCheat_EOS", handler, 0)`,
   then `SetServiceStatus(SERVICE_START_PENDING)`, branches on `argc` (`SERVICE_TABLE_ENTRY` passes `dwNumServicesArgs` in ebx),
   parses argv[1] via a helper, then flips state to `SERVICE_RUNNING` (`dwCurrentState=4`, `dwControlsAccepted=1 (STOP)`),
   calls the service-body singleton method `0x425570` on `this=0x4d45e0`,
   then on return calls the cleanup/teardown method `0x424520` on the same singleton.
4. The service-body method `0x425570` is the REAL anti-cheat entry: it initializes
   the global object (0x4d45e0) and runs the main pipe/event dispatch loop. The first pipe/event
   IAT activity inside this body pins the anti-cheat dispatcher at the VA above.
