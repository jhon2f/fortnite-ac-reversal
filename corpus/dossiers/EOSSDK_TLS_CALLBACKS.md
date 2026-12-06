# eossdk TLS Callback Disassembly

## Callback VA `0x181a6d630`

```asm
0x181a6d630  83fa02                    cmp      edx, 2
0x181a6d633  7560                      jne      0x181a6d695
0x181a6d635  48895c2408                mov      qword ptr [rsp + 8], rbx
0x181a6d63a  57                        push     rdi
0x181a6d63b  4883ec20                  sub      rsp, 0x20
0x181a6d63f  8b0db7962601              mov      ecx, dword ptr [rip + 0x12696b7]
0x181a6d645  65488b042558000000        mov      rax, qword ptr gs:[0x58]
0x181a6d64e  ba38000000                mov      edx, 0x38
0x181a6d653  488b04c8                  mov      rax, qword ptr [rax + rcx*8]
0x181a6d657  803c1001                  cmp      byte ptr [rax + rdx], 1
0x181a6d65b  742e                      je       0x181a6d68b
0x181a6d65d  c6041001                  mov      byte ptr [rax + rdx], 1
0x181a6d661  488d1d70030100            lea      rbx, [rip + 0x10370]
0x181a6d668  488d3d69030100            lea      rdi, [rip + 0x10369]
0x181a6d66f  483bdf                    cmp      rbx, rdi
0x181a6d672  7417                      je       0x181a6d68b
0x181a6d674  488b03                    mov      rax, qword ptr [rbx]
0x181a6d677  4885c0                    test     rax, rax
0x181a6d67a  7406                      je       0x181a6d682
0x181a6d67c  ff152ebb0000              call     qword ptr [rip + 0xbb2e]
0x181a6d682  4883c308                  add      rbx, 8
0x181a6d686  483bdf                    cmp      rbx, rdi
0x181a6d689  75e9                      jne      0x181a6d674
0x181a6d68b  488b5c2430                mov      rbx, qword ptr [rsp + 0x30]
0x181a6d690  4883c420                  add      rsp, 0x20
0x181a6d694  5f                        pop      rdi
0x181a6d695  c3                        ret      
0x181a6d696  cc                        int3     
0x181a6d697  cc                        int3     
0x181a6d698  cc                        int3     
0x181a6d699  cc                        int3     
0x181a6d69a  cc                        int3     
0x181a6d69b  cc                        int3     
0x181a6d69c  cc                        int3     
0x181a6d69d  cc                        int3     
0x181a6d69e  cc                        int3     
0x181a6d69f  cc                        int3     
0x181a6d6a0  4883ec28                  sub      rsp, 0x28
0x181a6d6a4  85d2                      test     edx, edx
0x181a6d6a6  743f                      je       0x181a6d6e7
```

## Callback VA `0x181a6dd40`

```asm
0x181a6dd40  4883ec28                  sub      rsp, 0x28
0x181a6dd44  83fa03                    cmp      edx, 3
0x181a6dd47  7408                      je       0x181a6dd51
0x181a6dd49  85d2                      test     edx, edx
0x181a6dd4b  0f857f000000              jne      0x181a6ddd0
0x181a6dd51  8b0da58f2601              mov      ecx, dword ptr [rip + 0x1268fa5]
0x181a6dd57  65488b042558000000        mov      rax, qword ptr gs:[0x58]
0x181a6dd60  4889742438                mov      qword ptr [rsp + 0x38], rsi
0x181a6dd65  ba40000000                mov      edx, 0x40
0x181a6dd6a  48897c2420                mov      qword ptr [rsp + 0x20], rdi
0x181a6dd6f  488b34c8                  mov      rsi, qword ptr [rax + rcx*8]
0x181a6dd73  4803f2                    add      rsi, rdx
0x181a6dd76  488b3e                    mov      rdi, qword ptr [rsi]
0x181a6dd79  4885ff                    test     rdi, rdi
0x181a6dd7c  7448                      je       0x181a6ddc6
0x181a6dd7e  48895c2430                mov      qword ptr [rsp + 0x30], rbx
0x181a6dd83  8b1f                      mov      ebx, dword ptr [rdi]
0x181a6dd85  83eb01                    sub      ebx, 1
0x181a6dd88  781b                      js       0x181a6dda5
0x181a6dd8a  660f1f440000              nop      word ptr [rax + rax]
0x181a6dd90  488b44df10                mov      rax, qword ptr [rdi + rbx*8 + 0x10]
0x181a6dd95  4885c0                    test     rax, rax
0x181a6dd98  7406                      je       0x181a6dda0
0x181a6dd9a  ff1510b40000              call     qword ptr [rip + 0xb410]
0x181a6dda0  83eb01                    sub      ebx, 1
0x181a6dda3  79eb                      jns      0x181a6dd90
0x181a6dda5  488b5f08                  mov      rbx, qword ptr [rdi + 8]
0x181a6dda9  4885db                    test     rbx, rbx
0x181a6ddac  7410                      je       0x181a6ddbe
0x181a6ddae  488bcf                    mov      rcx, rdi
0x181a6ddb1  e852040000                call     0x181a6e208
0x181a6ddb6  48891e                    mov      qword ptr [rsi], rbx
0x181a6ddb9  488bfb                    mov      rdi, rbx
0x181a6ddbc  ebc5                      jmp      0x181a6dd83
0x181a6ddbe  48891e                    mov      qword ptr [rsi], rbx
0x181a6ddc1  488b5c2430                mov      rbx, qword ptr [rsp + 0x30]
0x181a6ddc6  488b742438                mov      rsi, qword ptr [rsp + 0x38]
0x181a6ddcb  488b7c2420                mov      rdi, qword ptr [rsp + 0x20]
0x181a6ddd0  4883c428                  add      rsp, 0x28
0x181a6ddd4  c3                        ret      
```

