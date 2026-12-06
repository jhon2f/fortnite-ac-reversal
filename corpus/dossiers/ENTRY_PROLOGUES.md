# EAC Every PE Entry-Point Prologue (byte-decoded)

Generated: 2026-11-23 14:11:15

For every PE, decoded the first 24 instructions at `AddressOfEntryPoint` — what the binary executes first.

## driver

- `AddressOfEntryPoint` RVA: `0x27c438`
- Entry VA: `0x14027c438`
- Resides in `..text`
- Raw file offset: `0x27b838`

Byte-decoded first 24 instructions:

```asm
  0x14027c438: 48895c2408          mov qword ptr [rsp + 8], rbx
  0x14027c43d: 57                  push rdi
  0x14027c43e: 4883ec20            sub rsp, 0x20
  0x14027c442: 488bda              mov rbx, rdx
  0x14027c445: 488bf9              mov rdi, rcx
  0x14027c448: e8bbffffff          call 0x14027c408
  0x14027c44d: 488bd3              mov rdx, rbx
  0x14027c450: 488bcf              mov rcx, rdi
  0x14027c453: e82914f0ff          call 0x14017d881
  0x14027c458: 488b5c2430          mov rbx, qword ptr [rsp + 0x30]
  0x14027c45d: 4883c420            add rsp, 0x20
  0x14027c461: 5f                  pop rdi
  0x14027c462: c3                  ret 
  0x14027c463: cc                  int3 
  0x14027c464: cc                  int3 
  0x14027c465: cc                  int3 
  0x14027c466: cc                  int3 
  0x14027c467: cc                  int3 
  0x14027c468: cc                  int3 
  0x14027c469: cc                  int3 
  0x14027c46a: cc                  int3 
  0x14027c46b: cc                  int3 
  0x14027c46c: cc                  int3 
  0x14027c46d: cc                  int3 
  0x14027c46e: cc                  int3 
  0x14027c46f: cc                  int3 
  0x14027c470: cc                  int3 
  0x14027c471: cc                  int3 
  0x14027c472: cc                  int3 
  0x14027c473: cc                  int3 
  0x14027c474: cc                  int3 
  0x14027c475: cc                  int3 
  0x14027c476: cc                  int3 
  0x14027c477: cc                  int3 
  0x14027c478: cc                  int3 
  0x14027c479: cc                  int3 
  0x14027c47a: cc                  int3 
  0x14027c47b: cc                  int3 
  0x14027c47c: cc                  int3 
  0x14027c47d: cc                  int3 
  0x14027c47e: cc                  int3 
  0x14027c47f: cc                  int3 
  0x14027c480: cc                  int3 
  0x14027c481: cc                  int3 
  0x14027c482: cc                  int3 
  0x14027c483: cc                  int3 
  0x14027c484: cc                  int3 
  0x14027c485: cc                  int3 
  0x14027c486: cc                  int3 
  0x14027c487: cc                  int3 
  0x14027c488: cc                  int3 
  0x14027c489: cc                  int3 
  0x14027c48a: cc                  int3 
  0x14027c48b: cc                  int3 
  0x14027c48c: cc                  int3 
  0x14027c48d: cc                  int3 
  0x14027c48e: cc                  int3 
  0x14027c48f: cc                  int3 
  0x14027c490: cc                  int3 
  0x14027c491: cc                  int3 
  0x14027c492: cc                  int3 
  0x14027c493: cc                  int3 
  0x14027c494: cc                  int3 
  0x14027c495: cc                  int3 
  0x14027c496: cc                  int3 
  0x14027c497: cc                  int3 
  0x14027c498: cc                  int3 
  0x14027c499: cc                  int3 
  0x14027c49a: cc                  int3 
  0x14027c49b: cc                  int3 
  0x14027c49c: cc                  int3 
  0x14027c49d: cc                  int3 
```

## bdll

- `AddressOfEntryPoint` RVA: `0xa9ee`
- Entry VA: `0x18000a9ee`
- Resides in `..text`
- Raw file offset: `0x9dee`

Byte-decoded first 24 instructions:

```asm
  0x18000a9ee: 31c0                xor eax, eax
  0x18000a9f0: c3                  ret 
  0x18000a9f1: cc                  int3 
  0x18000a9f2: 4157                push r15
  0x18000a9f4: 4156                push r14
  0x18000a9f6: 4155                push r13
  0x18000a9f8: 4154                push r12
  0x18000a9fa: 56                  push rsi
  0x18000a9fb: 57                  push rdi
  0x18000a9fc: 55                  push rbp
  0x18000a9fd: 53                  push rbx
  0x18000a9fe: 4883ec78            sub rsp, 0x78
  0x18000aa02: 4589cc              mov r12d, r9d
  0x18000aa05: 4c89c6              mov rsi, r8
  0x18000aa08: 89d5                mov ebp, edx
  0x18000aa0a: 4889cb              mov rbx, rcx
  0x18000aa0d: 48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
  0x18000aa17: 4c89c2              mov rdx, r8
  0x18000aa1a: 480fafd0            imul rdx, rax
  0x18000aa1e: 4989d7              mov r15, rdx
  0x18000aa21: 49c1ef20            shr r15, 0x20
  0x18000aa25: 4889d1              mov rcx, rdx
  0x18000aa28: 48c1e93c            shr rcx, 0x3c
  0x18000aa2c: 49d3ef              shr r15, cl
  0x18000aa2f: 448bac24e8000000    mov r13d, dword ptr [rsp + 0xe8]
  0x18000aa37: 4c8bb424e0000000    mov r14, qword ptr [rsp + 0xe0]
  0x18000aa3f: 4931d7              xor r15, rdx
  0x18000aa42: 4c0faff8            imul r15, rax
  0x18000aa46: 4d31c7              xor r15, r8
  0x18000aa49: 498b7e08            mov rdi, qword ptr [r14 + 8]
  0x18000aa4d: 493b7e10            cmp rdi, qword ptr [r14 + 0x10]
  0x18000aa51: 7457                je 0x18000aaaa
  0x18000aa53: 48b8a9a9bfea58d98f00  movabs rax, 0x8fd958eabfa9a9
```

## adll

- `AddressOfEntryPoint` RVA: `0x545aa`
- Entry VA: `0x1800545aa`
- Resides in `..text`
- Raw file offset: `0x539aa`

Byte-decoded first 24 instructions:

```asm
  0x1800545aa: e9348e1c02          jmp 0x18221d3e3
  0x1800545af: 498b0424            mov rax, qword ptr [r12]
  0x1800545b3: 48b970cd98d41f024e91  movabs rcx, 0x914e021fd498cd70
  0x1800545bd: 4801c1              add rcx, rax
  0x1800545c0: 49890c24            mov qword ptr [r12], rcx
  0x1800545c4: 48ba233fd616e263e6b7  movabs rdx, 0xb7e663e216d63f23
  0x1800545ce: 4801c2              add rdx, rax
  0x1800545d1: 4989942498010000    mov qword ptr [r12 + 0x198], rdx
  0x1800545d9: 49038c2490010000    add rcx, qword ptr [r12 + 0x190]
  0x1800545e1: 48b8f10a31a352a7eae0  movabs rax, 0xe0eaa752a3310af1
  0x1800545eb: 4801c8              add rax, rcx
  0x1800545ee: ffe0                jmp rax
  0x1800545f0: b86a6f2202          mov eax, 0x2226f6a
  0x1800545f5: 4903842488010000    add rax, qword ptr [r12 + 0x188]
  0x1800545fd: ffe0                jmp rax
  0x1800545ff: 498b442448          mov rax, qword ptr [r12 + 0x48]
  0x180054604: b9218e2202          mov ecx, 0x2228e21
  0x180054609: 49038c2488010000    add rcx, qword ptr [r12 + 0x188]
  0x180054611: 498b942410010000    mov rdx, qword ptr [r12 + 0x110]
```

## eossdk

- `AddressOfEntryPoint` RVA: `0x1a6d9f0`
- Entry VA: `0x181a6d9f0`
- Resides in `..text`
- Raw file offset: `0x1a6cdf0`

Byte-decoded first 24 instructions:

```asm
  0x181a6d9f0: 48895c2408          mov qword ptr [rsp + 8], rbx
  0x181a6d9f5: 4889742410          mov qword ptr [rsp + 0x10], rsi
  0x181a6d9fa: 57                  push rdi
  0x181a6d9fb: 4883ec20            sub rsp, 0x20
  0x181a6d9ff: 498bf8              mov rdi, r8
  0x181a6da02: 8bda                mov ebx, edx
  0x181a6da04: 488bf1              mov rsi, rcx
  0x181a6da07: 83fa01              cmp edx, 1
  0x181a6da0a: 7505                jne 0x181a6da11
  0x181a6da0c: e8ef050000          call 0x181a6e000
  0x181a6da11: 4c8bc7              mov r8, rdi
  0x181a6da14: 8bd3                mov edx, ebx
  0x181a6da16: 488bce              mov rcx, rsi
  0x181a6da19: 488b5c2430          mov rbx, qword ptr [rsp + 0x30]
  0x181a6da1e: 488b742438          mov rsi, qword ptr [rsp + 0x38]
  0x181a6da23: 4883c420            add rsp, 0x20
  0x181a6da27: 5f                  pop rdi
  0x181a6da28: e983feffff          jmp 0x181a6d8b0
  0x181a6da2d: cc                  int3 
  0x181a6da2e: cc                  int3 
  0x181a6da2f: cc                  int3 
  0x181a6da30: cc                  int3 
  0x181a6da31: cc                  int3 
  0x181a6da32: cc                  int3 
  0x181a6da33: cc                  int3 
  0x181a6da34: cc                  int3 
  0x181a6da35: cc                  int3 
  0x181a6da36: 66660f1f840000000000  nop word ptr [rax + rax]
  0x181a6da40: 4883ec10            sub rsp, 0x10
  0x181a6da44: 4c891424            mov qword ptr [rsp], r10
  0x181a6da48: 4c895c2408          mov qword ptr [rsp + 8], r11
  0x181a6da4d: 4d33db              xor r11, r11
  0x181a6da50: 4c8d542418          lea r10, [rsp + 0x18]
  0x181a6da55: 4c2bd0              sub r10, rax
```

## launcher

- `AddressOfEntryPoint` RVA: `0x2a37c0`
- Entry VA: `0x1402a37c0`
- Resides in `..text`
- Raw file offset: `0x2a2dc0`

Byte-decoded first 24 instructions:

```asm
  0x1402a37c0: 4883ec28            sub rsp, 0x28
  0x1402a37c4: e80b000000          call 0x1402a37d4
  0x1402a37c9: 4883c428            add rsp, 0x28
  0x1402a37cd: e97afeffff          jmp 0x1402a364c
  0x1402a37d2: cc                  int3 
  0x1402a37d3: cc                  int3 
  0x1402a37d4: 48895c2418          mov qword ptr [rsp + 0x18], rbx
  0x1402a37d9: 55                  push rbp
  0x1402a37da: 488bec              mov rbp, rsp
  0x1402a37dd: 4883ec30            sub rsp, 0x30
  0x1402a37e1: 488b0518b51f00      mov rax, qword ptr [rip + 0x1fb518]
  0x1402a37e8: 48bb32a2df2d992b0000  movabs rbx, 0x2b992ddfa232
  0x1402a37f2: 483bc3              cmp rax, rbx
  0x1402a37f5: 7577                jne 0x1402a386e
  0x1402a37f7: 488d4d10            lea rcx, [rbp + 0x10]
  0x1402a37fb: 48c7451000000000    mov qword ptr [rbp + 0x10], 0
  0x1402a3803: ff150f771c00        call qword ptr [rip + 0x1c770f]
  0x1402a3809: 488b4510            mov rax, qword ptr [rbp + 0x10]
  0x1402a380d: 488945f0            mov qword ptr [rbp - 0x10], rax
  0x1402a3811: ff1509761c00        call qword ptr [rip + 0x1c7609]
  0x1402a3817: 8bc0                mov eax, eax
  0x1402a3819: 483145f0            xor qword ptr [rbp - 0x10], rax
  0x1402a381d: ff15ed751c00        call qword ptr [rip + 0x1c75ed]
  0x1402a3823: 8bc0                mov eax, eax
  0x1402a3825: 488d4d18            lea rcx, [rbp + 0x18]
```

## svc

- `AddressOfEntryPoint` RVA: `0x83840`
- Entry VA: `0x483840`
- Resides in `..text`
- Raw file offset: `0x82c40`

Byte-decoded first 24 instructions:

```asm
  0x483840: e805000000          call 0x48384a
  0x483845: e968feffff          jmp 0x4836b2
  0x48384a: 8b0d40234d00        mov ecx, dword ptr [0x4d2340]
  0x483850: 56                  push esi
  0x483851: 57                  push edi
  0x483852: bf4ee640bb          mov edi, 0xbb40e64e
  0x483857: be0000ffff          mov esi, 0xffff0000
  0x48385c: 3bcf                cmp ecx, edi
  0x48385e: 7404                je 0x483864
  0x483860: 85ce                test esi, ecx
  0x483862: 7526                jne 0x48388a
  0x483864: e82c000000          call 0x483895
  0x483869: 8bc8                mov ecx, eax
  0x48386b: 3bcf                cmp ecx, edi
  0x48386d: 7507                jne 0x483876
  0x48386f: b94fe640bb          mov ecx, 0xbb40e64f
  0x483874: eb0e                jmp 0x483884
  0x483876: 85ce                test esi, ecx
  0x483878: 750a                jne 0x483884
  0x48387a: 0d11470000          or eax, 0x4711
  0x48387f: c1e010              shl eax, 0x10
  0x483882: 0bc8                or ecx, eax
  0x483884: 890d40234d00        mov dword ptr [0x4d2340], ecx
  0x48388a: f7d1                not ecx
  0x48388c: 5f                  pop edi
  0x48388d: 890d80234d00        mov dword ptr [0x4d2380], ecx
  0x483893: 5e                  pop esi
  0x483894: c3                  ret 
  0x483895: 55                  push ebp
  0x483896: 8bec                mov ebp, esp
  0x483898: 83ec14              sub esp, 0x14
  0x48389b: 8d45f4              lea eax, [ebp - 0xc]
  0x48389e: 0f57c0              xorps xmm0, xmm0
  0x4838a1: 50                  push eax
  0x4838a2: 660f1345f4          movlpd qword ptr [ebp - 0xc], xmm0
  0x4838a7: ff1544c04c00        call dword ptr [0x4cc044]
```

