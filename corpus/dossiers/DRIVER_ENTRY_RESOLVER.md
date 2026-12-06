# Driver DriverEntry runtime-resolver carve (Stage 79)

Generated: 2026-11-25 00:36:50

- binary: `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys`
- ImageBase: `0x140000000`
- DriverEntry (EP) VA: `0x14027c438`
- Real DriverEntry (via CRT->tail-jmp): `0x14046e812`
- Master dispatch table: `0x1403137f8` .. `0x140318228` (2374 qwords)
- fmix64 name-hash corpus: 1490 hashes

## 1. DriverEntry disassembly (first 48 insns)

```asm
0x14027c438  48895c2408                mov      qword ptr [rsp + 8], rbx
0x14027c43d  57                        push     rdi
0x14027c43e  4883ec20                  sub      rsp, 0x20
0x14027c442  488bda                    mov      rbx, rdx
0x14027c445  488bf9                    mov      rdi, rcx
0x14027c448  e8bbffffff                call     0x14027c408
0x14027c44d  488bd3                    mov      rdx, rbx
0x14027c450  488bcf                    mov      rcx, rdi
0x14027c453  e82914f0ff                call     0x14017d881
0x14027c458  488b5c2430                mov      rbx, qword ptr [rsp + 0x30]
0x14027c45d  4883c420                  add      rsp, 0x20
0x14027c461  5f                        pop      rdi
0x14027c462  c3                        ret      
0x14027c463  cc                        int3     
0x14027c464  cc                        int3     
0x14027c465  cc                        int3     
0x14027c466  cc                        int3     
0x14027c467  cc                        int3     
0x14027c468  cc                        int3     
0x14027c469  cc                        int3     
0x14027c46a  cc                        int3     
0x14027c46b  cc                        int3     
0x14027c46c  cc                        int3     
0x14027c46d  cc                        int3     
0x14027c46e  cc                        int3     
0x14027c46f  cc                        int3     
0x14027c470  cc                        int3     
0x14027c471  cc                        int3     
0x14027c472  cc                        int3     
0x14027c473  cc                        int3     
0x14027c474  cc                        int3     
0x14027c475  cc                        int3     
0x14027c476  cc                        int3     
0x14027c477  cc                        int3     
0x14027c478  cc                        int3     
0x14027c479  cc                        int3     
0x14027c47a  cc                        int3     
0x14027c47b  cc                        int3     
0x14027c47c  cc                        int3     
0x14027c47d  cc                        int3     
0x14027c47e  cc                        int3     
0x14027c47f  cc                        int3     
0x14027c480  cc                        int3     
0x14027c481  cc                        int3     
0x14027c482  cc                        int3     
0x14027c483  cc                        int3     
0x14027c484  cc                        int3     
0x14027c485  cc                        int3     
```

## 2. Real DriverEntry 0x14046e812 (first 48 insns)

The CRT stub `__security_init_cookie` chain at the PE entry point tail-jumps into this function, which is VMProtect-virtualised: every instruction below that is `call` / `jmp` into `0x1403..` or `0x142..` is a VMP vmenter / handler.

```asm
0x14046e812  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x14046e81a  e844e8f1ff                call     0x14038d063
0x14046e81f  48b898ae4491d2aadf43      movabs   rax, 0x43dfaad29144ae98
0x14046e829  49890424                  mov      qword ptr [r12], rax
0x14046e82d  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x14046e831  4883ec08                  sub      rsp, 8
0x14046e835  e9de8e0a02                jmp      0x142517718
0x14046e83a  e91a8f0a02                jmp      0x142517759
0x14046e83f  e9568f0a02                jmp      0x14251779a
0x14046e844  498bac24a0010000          mov      rbp, qword ptr [r12 + 0x1a0]
0x14046e84c  498b842498010000          mov      rax, qword ptr [r12 + 0x198]
0x14046e854  488b00                    mov      rax, qword ptr [rax]
0x14046e857  4989842498010000          mov      qword ptr [r12 + 0x198], rax
0x14046e85f  4831db                    xor      rbx, rbx
0x14046e862  49899c24a8010000          mov      qword ptr [r12 + 0x1a8], rbx
0x14046e86a  49898424a0010000          mov      qword ptr [r12 + 0x1a0], rax
0x14046e872  ffe5                      jmp      rbp
0x14046e874  48c7c301000000            mov      rbx, 1
0x14046e87b  e9e2ffffff                jmp      0x14046e862
0x14046e880  4c89e4                    mov      rsp, r12
0x14046e883  e850ebf1ff                call     0x14038d3d8
0x14046e888  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x14046e890  ff542408                  call     qword ptr [rsp + 8]
0x14046e894  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x14046e89c  e80feaf1ff                call     0x14038d2b0
0x14046e8a1  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x14046e8a5  4883ec08                  sub      rsp, 8
0x14046e8a9  e9dc1e4d02                jmp      0x14294078a
0x14046e8ae  e9288f0a02                jmp      0x1425177db
0x14046e8b3  4c89e4                    mov      rsp, r12
0x14046e8b6  e81debf1ff                call     0x14038d3d8
0x14046e8bb  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x14046e8c3  ff542408                  call     qword ptr [rsp + 8]
0x14046e8c7  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x14046e8cf  48c784249001000000000000  mov      qword ptr [rsp + 0x190], 0
0x14046e8db  e8cd19f2ff                call     0x1403902ad
0x14046e8e0  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x14046e8e4  4883ec08                  sub      rsp, 8
0x14046e8e8  e9daefee01                jmp      0x14235d8c7
0x14046e8ed  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x14046e8f5  48c784249001000001000000  mov      qword ptr [rsp + 0x190], 1
0x14046e901  e9d5ffffff                jmp      0x14046e8db
0x14046e906  e945a20a02                jmp      0x142518b50
0x14046e90b  498bac24a4010000          mov      rbp, qword ptr [r12 + 0x1a4]
0x14046e913  498b8424f0000000          mov      rax, qword ptr [r12 + 0xf0]
0x14046e91b  418b9c2498010000          mov      ebx, dword ptr [r12 + 0x198]
0x14046e923  498b8c249c010000          mov      rcx, qword ptr [r12 + 0x19c]
0x14046e92b  f00fb119                  lock cmpxchg dword ptr [rcx], ebx
```

## 3. Bootstrap-pattern candidates

Static imports in the PE: **1** (`FltRegisterFilter` only). `MmGetSystemRoutineAddress` is NOT statically imported, so the first kernel-API address must be obtained either by walking the DRIVER_OBJECT (DriverObject->DriverSection -> LDR_DATA_TABLE_ENTRY -> PsLoadedModuleList) or by consuming an address written into the filter-driver's dispatch slots by FltMgr during registration.

Candidate functions near real DriverEntry inspected: 267

Bootstrap-pattern instructions found: 1

| fn_va | insn_va | instruction |
|---|---|---|
| `0x14046dec8` | `0x14046ded8` | `mov rbx, qword ptr [r12 + 0x48]` |

## 4. Master-table writer / resolver-loop candidates

Total rip-relative references into the master dispatch table: **20**

Unique slot VAs referenced: **14**

Unique containing functions: **11**

Top 20 candidate functions by distinct slot coverage:

| rank | fn_va | refs | slots | writes/leas |
|---:|---|---:|---:|---:|
| 1 | `0x14000f9c6` | 3 | 3 | 0 |
| 2 | `0x0` | 2 | 2 | 0 |
| 3 | `0x14000aa94` | 3 | 1 | 0 |
| 4 | `0x14000b5aa` | 2 | 1 | 0 |
| 5 | `0x14000b67c` | 1 | 1 | 0 |
| 6 | `0x14000f24c` | 2 | 1 | 0 |
| 7 | `0x14000f314` | 1 | 1 | 0 |
| 8 | `0x14000f5d0` | 2 | 1 | 0 |
| 9 | `0x14000f698` | 1 | 1 | 0 |
| 10 | `0x14000fb7c` | 2 | 1 | 0 |
| 11 | `0x14000fc44` | 1 | 1 | 0 |

## 5. fmix64 name-hash -> master-table slot pairings

Recovered hash->slot pairs: **0**

Distinct slots written: **0**

## 6. Interpretation

The real DriverEntry is VMProtect-virtualised, so the resolver loop itself is not present as classical x86 in `.text` -- it is a sequence of VMP handlers executed from the unnamed executable section `0x14038d000 ..`.  Static x86 writes into the master dispatch table are therefore sparse: the only places where a resolved kernel-API address is stored into the table are the VMP vmexit stubs that return to native code to perform the store.  This script enumerates every one of those sites and pairs each with its most recently loaded fmix64 name-hash.

Where the table shows zero in-image static writers, the resolver loop lives entirely inside the VMP VM and writes the table via arithmetic pointer computation that has no `[rip+disp]` form visible to a byte-level disassembler.
