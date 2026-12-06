# Driver entry chain + IRP dispatch

## Entry chain (from .pdata SizeOfOptionalHeader+AddressOfEntryPoint):

- CRT prologue: `0x14027c438` (calls `__security_init_cookie` at 0x14027c408)
- CRT call: `0x14017d881` (tail-jumps to real DriverEntry)
- Real DriverEntry: `0x14046e812` (candidate)

## `0x14027c438` first 40 insns

```asm
0x14027c438  48895c2408      mov qword ptr [rsp + 8], rbx
0x14027c43d  57              push rdi
0x14027c43e  4883ec20        sub rsp, 0x20
0x14027c442  488bda          mov rbx, rdx
0x14027c445  488bf9          mov rdi, rcx
0x14027c448  e8bbffffff      call 0x14027c408
0x14027c44d  488bd3          mov rdx, rbx
0x14027c450  488bcf          mov rcx, rdi
0x14027c453  e82914f0ff      call 0x14017d881
0x14027c458  488b5c2430      mov rbx, qword ptr [rsp + 0x30]
0x14027c45d  4883c420        add rsp, 0x20
0x14027c461  5f              pop rdi
0x14027c462  c3              ret 
0x14027c463  cc              int3 
0x14027c464  cc              int3 
0x14027c465  cc              int3 
0x14027c466  cc              int3 
0x14027c467  cc              int3 
0x14027c468  cc              int3 
0x14027c469  cc              int3 
0x14027c46a  cc              int3 
0x14027c46b  cc              int3 
0x14027c46c  cc              int3 
0x14027c46d  cc              int3 
0x14027c46e  cc              int3 
0x14027c46f  cc              int3 
0x14027c470  cc              int3 
0x14027c471  cc              int3 
0x14027c472  cc              int3 
0x14027c473  cc              int3 
0x14027c474  cc              int3 
0x14027c475  cc              int3 
0x14027c476  cc              int3 
0x14027c477  cc              int3 
0x14027c478  cc              int3 
0x14027c479  cc              int3 
0x14027c47a  cc              int3 
0x14027c47b  cc              int3 
0x14027c47c  cc              int3 
0x14027c47d  cc              int3 
```

---

## `0x14017d881` first 40 insns

```asm
0x14017d881  e98c0f2f00      jmp 0x14046e812
0x14017d886  55              push rbp
0x14017d887  4889e5          mov rbp, rsp
0x14017d88a  4881ec98010000  sub rsp, 0x198
0x14017d891  498b542408      mov rdx, qword ptr [r12 + 8]
0x14017d896  48899518ffffff  mov qword ptr [rbp - 0xe8], rdx
0x14017d89d  498bb424a8000000  mov rsi, qword ptr [r12 + 0xa8]
0x14017d8a5  4889b548ffffff  mov qword ptr [rbp - 0xb8], rsi
0x14017d8ac  4d8b8c2498010000  mov r9, qword ptr [r12 + 0x198]
0x14017d8b4  48b844b3e3e5443762c4  movabs rax, 0xc4623744e5e3b344
0x14017d8be  4939c1          cmp r9, rax
0x14017d8c1  0f9245ff        setb byte ptr [rbp - 1]
0x14017d8c5  48b843b3e3e5443762c4  movabs rax, 0xc4623744e5e3b343
0x14017d8cf  31ff            xor edi, edi
0x14017d8d1  4939c1          cmp r9, rax
0x14017d8d4  400f97c7        seta dil
0x14017d8d8  4989fa          mov r10, rdi
0x14017d8db  488dbd00ffffff  lea rdi, [rbp - 0x100]
0x14017d8e2  4829fe          sub rsi, rdi
0x14017d8e5  48b9c42719152a435e1f  movabs rcx, 0x1f5e432a151927c4
0x14017d8ef  4c31c9          xor rcx, r9
0x14017d8f2  4801f1          add rcx, rsi
0x14017d8f5  4989f0          mov r8, rsi
0x14017d8f8  4889b568ffffff  mov qword ptr [rbp - 0x98], rsi
0x14017d8ff  48b8f73d48acfa02de14  movabs rax, 0x14de02faac483df7
0x14017d909  4801c8          add rax, rcx
0x14017d90c  490fafc2        imul rax, r10
0x14017d910  4c8955e8        mov qword ptr [rbp - 0x18], r10
0x14017d914  48b9d79c1a18f7c83e82  movabs rcx, 0x823ec8f7181a9cd7
0x14017d91e  480fafd1        imul rdx, rcx
0x14017d922  4889d6          mov rsi, rdx
0x14017d925  488955a8        mov qword ptr [rbp - 0x58], rdx
0x14017d929  48b9cb5da3fb961a0947  movabs rcx, 0x47091a96fba35dcb
0x14017d933  4c31c9          xor rcx, r9
0x14017d936  48ba8a47f242465b894c  movabs rdx, 0x4c895b4642f2478a
0x14017d940  4801ca          add rdx, rcx
0x14017d943  48899570feffff  mov qword ptr [rbp - 0x190], rdx
0x14017d94a  498b4c2448      mov rcx, qword ptr [r12 + 0x48]
0x14017d94f  4801f1          add rcx, rsi
0x14017d952  48898d20ffffff  mov qword ptr [rbp - 0xe0], rcx
```

---

## `0x14046e812` first 40 insns

```asm
0x14046e812  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14046e81a  e844e8f1ff      call 0x14038d063
0x14046e81f  48b898ae4491d2aadf43  movabs rax, 0x43dfaad29144ae98
0x14046e829  49890424        mov qword ptr [r12], rax
0x14046e82d  4883e4f0        and rsp, 0xfffffffffffffff0
0x14046e831  4883ec08        sub rsp, 8
0x14046e835  e9de8e0a02      jmp 0x142517718
0x14046e83a  e91a8f0a02      jmp 0x142517759
0x14046e83f  e9568f0a02      jmp 0x14251779a
0x14046e844  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x14046e84c  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x14046e854  488b00          mov rax, qword ptr [rax]
0x14046e857  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x14046e85f  4831db          xor rbx, rbx
0x14046e862  49899c24a8010000  mov qword ptr [r12 + 0x1a8], rbx
0x14046e86a  49898424a0010000  mov qword ptr [r12 + 0x1a0], rax
0x14046e872  ffe5            jmp rbp
0x14046e874  48c7c301000000  mov rbx, 1
0x14046e87b  e9e2ffffff      jmp 0x14046e862
0x14046e880  4c89e4          mov rsp, r12
0x14046e883  e850ebf1ff      call 0x14038d3d8
0x14046e888  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x14046e890  ff542408        call qword ptr [rsp + 8]
0x14046e894  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14046e89c  e80feaf1ff      call 0x14038d2b0
0x14046e8a1  4883e4f0        and rsp, 0xfffffffffffffff0
0x14046e8a5  4883ec08        sub rsp, 8
0x14046e8a9  e9dc1e4d02      jmp 0x14294078a
0x14046e8ae  e9288f0a02      jmp 0x1425177db
0x14046e8b3  4c89e4          mov rsp, r12
0x14046e8b6  e81debf1ff      call 0x14038d3d8
0x14046e8bb  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x14046e8c3  ff542408        call qword ptr [rsp + 8]
0x14046e8c7  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14046e8cf  48c784249001000000000000  mov qword ptr [rsp + 0x190], 0
0x14046e8db  e8cd19f2ff      call 0x1403902ad
0x14046e8e0  4883e4f0        and rsp, 0xfffffffffffffff0
0x14046e8e4  4883ec08        sub rsp, 8
0x14046e8e8  e9daefee01      jmp 0x14235d8c7
0x14046e8ed  488da42440feffff  lea rsp, [rsp - 0x1c0]
```

---

## Candidate IRP dispatch assignments (0 total patterns)

