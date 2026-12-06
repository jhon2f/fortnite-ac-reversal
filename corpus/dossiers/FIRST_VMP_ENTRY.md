# EAC Driver's First VMP Entry — byte-decoded

Generated: 2026-11-23 14:12:48

Called from DriverEntry (§5aq) via `call 0x14017d881`.  This is the first VMP entry point in EAC's kernel driver.  Section: `..text`, file offset: `0x17cc81`

Byte-decoded 32 instructions:

```asm
  0x14017d881: e98c0f2f00             jmp 0x14046e812
  0x14017d886: 55                     push rbp
  0x14017d887: 4889e5                 mov rbp, rsp
  0x14017d88a: 4881ec98010000         sub rsp, 0x198
  0x14017d891: 498b542408             mov rdx, qword ptr [r12 + 8]
  0x14017d896: 48899518ffffff         mov qword ptr [rbp - 0xe8], rdx
  0x14017d89d: 498bb424a8000000       mov rsi, qword ptr [r12 + 0xa8]
  0x14017d8a5: 4889b548ffffff         mov qword ptr [rbp - 0xb8], rsi
  0x14017d8ac: 4d8b8c2498010000       mov r9, qword ptr [r12 + 0x198]
  0x14017d8b4: 48b844b3e3e5443762c4   movabs rax, 0xc4623744e5e3b344
  0x14017d8be: 4939c1                 cmp r9, rax
  0x14017d8c1: 0f9245ff               setb byte ptr [rbp - 1]
  0x14017d8c5: 48b843b3e3e5443762c4   movabs rax, 0xc4623744e5e3b343
  0x14017d8cf: 31ff                   xor edi, edi
  0x14017d8d1: 4939c1                 cmp r9, rax
  0x14017d8d4: 400f97c7               seta dil
  0x14017d8d8: 4989fa                 mov r10, rdi
  0x14017d8db: 488dbd00ffffff         lea rdi, [rbp - 0x100]
  0x14017d8e2: 4829fe                 sub rsi, rdi
  0x14017d8e5: 48b9c42719152a435e1f   movabs rcx, 0x1f5e432a151927c4
  0x14017d8ef: 4c31c9                 xor rcx, r9
  0x14017d8f2: 4801f1                 add rcx, rsi
  0x14017d8f5: 4989f0                 mov r8, rsi
  0x14017d8f8: 4889b568ffffff         mov qword ptr [rbp - 0x98], rsi
  0x14017d8ff: 48b8f73d48acfa02de14   movabs rax, 0x14de02faac483df7
  0x14017d909: 4801c8                 add rax, rcx
  0x14017d90c: 490fafc2               imul rax, r10
  0x14017d910: 4c8955e8               mov qword ptr [rbp - 0x18], r10
  0x14017d914: 48b9d79c1a18f7c83e82   movabs rcx, 0x823ec8f7181a9cd7
  0x14017d91e: 480fafd1               imul rdx, rcx
  0x14017d922: 4889d6                 mov rsi, rdx
  0x14017d925: 488955a8               mov qword ptr [rbp - 0x58], rdx
  0x14017d929: 48b9cb5da3fb961a0947   movabs rcx, 0x47091a96fba35dcb
  0x14017d933: 4c31c9                 xor rcx, r9
  0x14017d936: 48ba8a47f242465b894c   movabs rdx, 0x4c895b4642f2478a
```

**NOTE**: first insn = `jmp 0x14046e812` — not a standard VMENTER.  May be a native wrapper or indirect dispatch.
