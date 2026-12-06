# VMP handlers — per-instruction semantic annotation

Byte-verified line-by-line. 20 representative step-2 handlers.

## DriverEntry_step2_chain1 @ `0x141daf25c` — 460 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| MOV | 134 |
| ARITH_XOR | 79 |
| SHIFT_SHR | 59 |
| LOAD_IMM64 | 55 |
| IMUL_REG | 43 |
| ARITH_ADD | 21 |
| SETxx | 15 |
| ARITH_OR | 12 |
| ARITH_SUB | 9 |
| CMP | 8 |
| ARITH_AND | 8 |
| MOVZX | 5 |
| LOAD_SLOT | 4 |
| IMUL | 4 |
| LEA | 3 |
| PUSH | 1 |

### Per-instruction annotation

```asm
141daf25c: push         rbp                                       ; [PUSH]
141daf25d: mov          rbp, rsp                                  ; [MOV]
141daf260: sub          rsp, 0x108                                ; [ARITH_SUB]
141daf267: mov          rdi, qword ptr [r12 + 0xf0]               ; [LOAD_SLOT]
141daf26f: mov          qword ptr [rbp - 0x48], rdi               ; [MOV]
141daf273: mov          rsi, qword ptr [r12 + 0x120]              ; [LOAD_SLOT]
141daf27b: mov          qword ptr [rbp - 0x60], rsi               ; [MOV]
141daf27f: mov          r15, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
141daf287: movabs       r14, 0x3bcc973cf05dec03                   ; [LOAD_IMM64]
141daf291: xor          r14, r15                                  ; [ARITH_XOR]
141daf294: movabs       rax, 0x3899797761638d20                   ; [LOAD_IMM64]
141daf29e: xor          edx, edx                                  ; [ARITH_XOR]
141daf2a0: cmp          r15, rax                                  ; [CMP]
141daf2a3: setb         dl                                        ; [SETxx]
141daf2a6: mov          qword ptr [rbp - 0x40], rdx               ; [MOV]
141daf2aa: movabs       rax, 0x3899797761638d1f                   ; [LOAD_IMM64]
141daf2b4: xor          edx, edx                                  ; [ARITH_XOR]
141daf2b6: cmp          r15, rax                                  ; [CMP]
141daf2b9: seta         dl                                        ; [SETxx]
141daf2bc: mov          qword ptr [rbp - 0x80], rdx               ; [MOV]
141daf2c0: lea          rax, [rbp - 0x108]                        ; [LEA]
141daf2c7: sub          rax, rsi                                  ; [ARITH_SUB]
141daf2ca: mov          qword ptr [rbp - 0x18], rax               ; [MOV]
141daf2ce: sub          rax, r14                                  ; [ARITH_SUB]
141daf2d1: movabs       rcx, 0x8182bd638602b57                    ; [LOAD_IMM64]
141daf2db: add          rcx, rax                                  ; [ARITH_ADD]
141daf2de: imul         rcx, rdx                                  ; [IMUL_REG]
141daf2e2: add          r14, rsi                                  ; [ARITH_ADD]
141daf2e5: add          r14, rcx                                  ; [ARITH_ADD]
141daf2e8: movzx        ecx, dil                                  ; [MOVZX]
141daf2ec: movabs       rax, 0x77269734b32d5191                   ; [LOAD_IMM64]
141daf2f6: mov          rdx, rcx                                  ; [MOV]
141daf2f9: mov          r9, rcx                                   ; [MOV]
141daf2fc: xor          rdx, rax                                  ; [ARITH_XOR]
141daf2ff: imul         rdx, rax                                  ; [IMUL_REG]
141daf303: mov          rcx, rdx                                  ; [MOV]
141daf306: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf30a: mov          r8, rdx                                   ; [MOV]
141daf30d: shr          r8, 0x20                                  ; [SHIFT_SHR]
141daf311: shr          r8, cl                                    ; [SHIFT_SHR]
141daf314: movabs       rsi, 0x9b4a3262d5b976d1                   ; [LOAD_IMM64]
141daf31e: mov          rdi, r9                                   ; [MOV]
141daf321: xor          rdi, rsi                                  ; [ARITH_XOR]
141daf324: imul         rdi, rsi                                  ; [IMUL_REG]
141daf328: mov          rcx, rdi                                  ; [MOV]
141daf32b: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf32f: mov          r10, rdi                                  ; [MOV]
141daf332: shr          r10, 0x20                                 ; [SHIFT_SHR]
141daf336: shr          r10, cl                                   ; [SHIFT_SHR]
141daf339: xor          r8, rdx                                   ; [ARITH_XOR]
141daf33c: imul         r8, rax                                   ; [IMUL_REG]
141daf340: xor          r10, rdi                                  ; [ARITH_XOR]
141daf343: mov          eax, r15d                                 ; [MOV]
141daf346: xor          al, 0x5c                                  ; [ARITH_XOR]
141daf348: add          al, 0xa7                                  ; [ARITH_ADD]
141daf34a: mov          byte ptr [rbp - 1], al                    ; [MOV]
141daf34d: imul         r10, rsi                                  ; [IMUL_REG]
141daf351: xor          r10, r8                                   ; [ARITH_XOR]
141daf354: movabs       rax, 0x3048ae1e003b4b1b                   ; [LOAD_IMM64]
141daf35e: xor          ecx, ecx                                  ; [ARITH_XOR]
141daf360: xor          rax, r10                                  ; [ARITH_XOR]
141daf363: mov          qword ptr [rbp - 0x38], rax               ; [MOV]
141daf367: setne        cl                                        ; [SETxx]
141daf36a: mov          qword ptr [rbp - 0x20], rcx               ; [MOV]
141daf36e: movabs       rax, 0x495aacb71d65c65d                   ; [LOAD_IMM64]
141daf378: mov          qword ptr [rbp - 0x10], r9                ; [MOV]
141daf37c: mov          rdx, r9                                   ; [MOV]
141daf37f: xor          rdx, rax                                  ; [ARITH_XOR]
141daf382: imul         rdx, rax                                  ; [IMUL_REG]
141daf386: mov          rcx, rdx                                  ; [MOV]
141daf389: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf38d: mov          rsi, rdx                                  ; [MOV]
141daf390: shr          rsi, 0x20                                 ; [SHIFT_SHR]
141daf394: shr          rsi, cl                                   ; [SHIFT_SHR]
141daf397: xor          rsi, rdx                                  ; [ARITH_XOR]
141daf39a: imul         rsi, rax                                  ; [IMUL_REG]
141daf39e: mov          qword ptr [rbp - 0xf0], r8                ; [MOV]
141daf3a5: xor          rsi, r8                                   ; [ARITH_XOR]
141daf3a8: movabs       rax, 0x159190d4d82176b7                   ; [LOAD_IMM64]
141daf3b2: xor          ecx, ecx                                  ; [ARITH_XOR]
141daf3b4: xor          rax, rsi                                  ; [ARITH_XOR]
141daf3b7: mov          qword ptr [rbp - 0x30], rax               ; [MOV]
141daf3bb: setne        cl                                        ; [SETxx]
141daf3be: mov          qword ptr [rbp - 0x50], rcx               ; [MOV]
141daf3c2: movabs       rax, 0x2ad4aa4b6cd5338b                   ; [LOAD_IMM64]
141daf3cc: mov          rdx, r9                                   ; [MOV]
141daf3cf: xor          rdx, rax                                  ; [ARITH_XOR]
141daf3d2: imul         rdx, rax                                  ; [IMUL_REG]
141daf3d6: mov          rcx, rdx                                  ; [MOV]
141daf3d9: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf3dd: mov          rdi, rdx                                  ; [MOV]
141daf3e0: shr          rdi, 0x20                                 ; [SHIFT_SHR]
141daf3e4: shr          rdi, cl                                   ; [SHIFT_SHR]
141daf3e7: xor          rdi, rdx                                  ; [ARITH_XOR]
141daf3ea: imul         rdi, rax                                  ; [IMUL_REG]
141daf3ee: xor          rdi, r8                                   ; [ARITH_XOR]
141daf3f1: movabs       rax, 0x1a3d19fb03fa08ca                   ; [LOAD_IMM64]
141daf3fb: xor          ecx, ecx                                  ; [ARITH_XOR]
141daf3fd: xor          r11d, r11d                                ; [ARITH_XOR]
141daf400: cmp          rdi, rax                                  ; [CMP]
141daf403: sete         cl                                        ; [SETxx]
141daf406: mov          qword ptr [rbp - 0x28], rcx               ; [MOV]
141daf40a: setne        r11b                                      ; [SETxx]
141daf40e: movabs       rax, 0x756dddfc2d368fb9                   ; [LOAD_IMM64]
141daf418: xor          r13d, r13d                                ; [ARITH_XOR]
141daf41b: cmp          r15, rax                                  ; [CMP]
141daf41e: seta         r13b                                      ; [SETxx]
141daf422: mov          rcx, qword ptr [r12 + 0x170]              ; [LOAD_SLOT]
141daf42a: movabs       rax, 0xd5a559b5c4dceddd                   ; [LOAD_IMM64]
141daf434: mov          rdx, rcx                                  ; [MOV]
141daf437: mov          rsi, rcx                                  ; [MOV]
141daf43a: xor          rdx, rax                                  ; [ARITH_XOR]
141daf43d: imul         rdx, rax                                  ; [IMUL_REG]
141daf441: mov          rcx, rdx                                  ; [MOV]
141daf444: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf448: mov          r8, rdx                                   ; [MOV]
141daf44b: shr          r8, 0x20                                  ; [SHIFT_SHR]
141daf44f: shr          r8, cl                                    ; [SHIFT_SHR]
141daf452: movabs       rdi, 0xa775395768e72299                   ; [LOAD_IMM64]
141daf45c: mov          r10, rsi                                  ; [MOV]
141daf45f: xor          r10, rdi                                  ; [ARITH_XOR]
141daf462: imul         r10, rdi                                  ; [IMUL_REG]
141daf466: mov          rcx, r10                                  ; [MOV]
141daf469: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf46d: mov          qword ptr [rbp - 0x70], r12               ; [MOV]
141daf471: mov          r12, r10                                  ; [MOV]
141daf474: shr          r12, 0x20                                 ; [SHIFT_SHR]
141daf478: shr          r12, cl                                   ; [SHIFT_SHR]
141daf47b: xor          r8, rdx                                   ; [ARITH_XOR]
141daf47e: imul         r8, rax                                   ; [IMUL_REG]
141daf482: xor          r12, r10                                  ; [ARITH_XOR]
141daf485: imul         r12, rdi                                  ; [IMUL]
141daf489: xor          r12, r8                                   ; [ARITH_XOR]
141daf48c: movabs       rax, 0x193fa723df41e0c6                   ; [LOAD_IMM64]
141daf496: xor          rax, r12                                  ; [ARITH_XOR]
141daf499: movabs       rdx, 0x9c4d115918dd762b                   ; [LOAD_IMM64]
141daf4a3: mov          qword ptr [rbp - 0x88], rsi               ; [MOV]
141daf4aa: mov          rdi, rsi                                  ; [MOV]
141daf4ad: xor          rdi, rdx                                  ; [ARITH_XOR]
141daf4b0: imul         rdi, rdx                                  ; [IMUL_REG]
141daf4b4: mov          rcx, rdi                                  ; [MOV]
141daf4b7: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf4bb: mov          r10, rdi                                  ; [MOV]
141daf4be: shr          r10, 0x20                                 ; [SHIFT_SHR]
141daf4c2: shr          r10, cl                                   ; [SHIFT_SHR]
141daf4c5: xor          r10, rdi                                  ; [ARITH_XOR]
141daf4c8: imul         r10, rdx                                  ; [IMUL_REG]
141daf4cc: mov          qword ptr [rbp - 0x98], r8                ; [MOV]
141daf4d3: xor          r10, r8                                   ; [ARITH_XOR]
141daf4d6: movabs       rcx, 0x99854fc49c26a0f                    ; [LOAD_IMM64]
141daf4e0: xor          rcx, r10                                  ; [ARITH_XOR]
141daf4e3: mov          edx, r15d                                 ; [MOV]
141daf4e6: and          edx, r13d                                 ; [ARITH_AND]
141daf4e9: mov          qword ptr [rbp - 0x58], rdx               ; [MOV]
141daf4ed: or           rcx, rax                                  ; [ARITH_OR]
141daf4f0: sete         al                                        ; [SETxx]
141daf4f3: movabs       rdx, 0xdc9adab717528949                   ; [LOAD_IMM64]
141daf4fd: mov          rdi, rsi                                  ; [MOV]
141daf500: xor          rdi, rdx                                  ; [ARITH_XOR]
141daf503: imul         rdi, rdx                                  ; [IMUL_REG]
141daf507: mov          rcx, rdi                                  ; [MOV]
141daf50a: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf50e: mov          r10, rdi                                  ; [MOV]
141daf511: shr          r10, 0x20                                 ; [SHIFT_SHR]
141daf515: shr          r10, cl                                   ; [SHIFT_SHR]
141daf518: xor          r10, rdi                                  ; [ARITH_XOR]
141daf51b: imul         r10, rdx                                  ; [IMUL_REG]
141daf51f: and          al, r13b                                  ; [ARITH_AND]
141daf522: xor          r10, r8                                   ; [ARITH_XOR]
141daf525: movabs       rcx, 0x28a3ba8bdf9047a1                   ; [LOAD_IMM64]
141daf52f: cmp          r10, rcx                                  ; [CMP]
141daf532: mov          ebx, 0                                    ; [MOV]
141daf537: sete         bl                                        ; [SETxx]
141daf53a: movzx        eax, al                                   ; [MOVZX]
141daf53d: and          ebx, eax                                  ; [ARITH_AND]
141daf53f: mov          qword ptr [rbp - 0x78], rbx               ; [MOV]
141daf543: movabs       rax, 0x7fb03b05f2bda987                   ; [LOAD_IMM64]
141daf54d: cmp          r15, rax                                  ; [CMP]
141daf550: seta         r10b                                      ; [SETxx]
141daf554: movabs       r8, 0x3299916688b4a293                    ; [LOAD_IMM64]
141daf55e: mov          r9, qword ptr [rbp - 0x48]                ; [MOV]
141daf562: mov          r12, r9                                   ; [MOV]
141daf565: xor          r12, r8                                   ; [ARITH_XOR]
141daf568: imul         r12, r8                                   ; [IMUL]
141daf56c: mov          rcx, r12                                  ; [MOV]
141daf56f: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf573: mov          rax, r12                                  ; [MOV]
141daf576: shr          rax, 0x20                                 ; [SHIFT_SHR]
141daf57a: shr          rax, cl                                   ; [SHIFT_SHR]
141daf57d: movabs       rsi, 0x8b8dd5ab2516a5dd                   ; [LOAD_IMM64]
141daf587: mov          rdx, r9                                   ; [MOV]
141daf58a: xor          rdx, rsi                                  ; [ARITH_XOR]
141daf58d: imul         rdx, rsi                                  ; [IMUL_REG]
141daf591: mov          rcx, rdx                                  ; [MOV]
141daf594: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf598: mov          rdi, rdx                                  ; [MOV]
141daf59b: shr          rdi, 0x20                                 ; [SHIFT_SHR]
141daf59f: shr          rdi, cl                                   ; [SHIFT_SHR]
141daf5a2: xor          rax, r12                                  ; [ARITH_XOR]
141daf5a5: imul         rax, r8                                   ; [IMUL_REG]
141daf5a9: xor          rdi, rdx                                  ; [ARITH_XOR]
141daf5ac: imul         rdi, rsi                                  ; [IMUL_REG]
141daf5b0: xor          rax, rdi                                  ; [ARITH_XOR]
141daf5b3: mov          r8, rdi                                   ; [MOV]
141daf5b6: movabs       rdx, 0x40c1f65f37c76fd3                   ; [LOAD_IMM64]
141daf5c0: xor          rdx, rax                                  ; [ARITH_XOR]
141daf5c3: movabs       rax, 0x1974a44cb29cba29                   ; [LOAD_IMM64]
141daf5cd: mov          rsi, r9                                   ; [MOV]
141daf5d0: xor          rsi, rax                                  ; [ARITH_XOR]
141daf5d3: imul         rsi, rax                                  ; [IMUL_REG]
141daf5d7: mov          rcx, rsi                                  ; [MOV]
141daf5da: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf5de: mov          rdi, rsi                                  ; [MOV]
141daf5e1: shr          rdi, 0x20                                 ; [SHIFT_SHR]
141daf5e5: shr          rdi, cl                                   ; [SHIFT_SHR]
141daf5e8: xor          rdi, rsi                                  ; [ARITH_XOR]
141daf5eb: imul         rdi, rax                                  ; [IMUL_REG]
141daf5ef: xor          rdi, r8                                   ; [ARITH_XOR]
141daf5f2: mov          qword ptr [rbp - 0xb8], r8                ; [MOV]
141daf5f9: movabs       rcx, 0xda3149d2b62dff51                   ; [LOAD_IMM64]
141daf603: xor          rcx, rdi                                  ; [ARITH_XOR]
141daf606: mov          eax, r15d                                 ; [MOV]
141daf609: and          al, r10b                                  ; [ARITH_AND]
141daf60c: or           rcx, rdx                                  ; [ARITH_OR]
141daf60f: sete         dl                                        ; [SETxx]
141daf612: movabs       rsi, 0x566717223b1d265d                   ; [LOAD_IMM64]
141daf61c: xor          r9, rsi                                   ; [ARITH_XOR]
141daf61f: imul         r9, rsi                                   ; [IMUL_REG]
141daf623: mov          rcx, r9                                   ; [MOV]
141daf626: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf62a: mov          r12, r9                                   ; [MOV]
141daf62d: shr          r12, 0x20                                 ; [SHIFT_SHR]
141daf631: shr          r12, cl                                   ; [SHIFT_SHR]
141daf634: xor          r12, r9                                   ; [ARITH_XOR]
141daf637: imul         r12, rsi                                  ; [IMUL]
141daf63b: and          dl, r10b                                  ; [ARITH_AND]
141daf63e: xor          r12, r8                                   ; [ARITH_XOR]
141daf641: movabs       rcx, 0x467e23da1fdd558d                   ; [LOAD_IMM64]
141daf64b: cmp          r12, rcx                                  ; [CMP]
141daf64e: mov          esi, 0                                    ; [MOV]
141daf653: sete         sil                                       ; [SETxx]
141daf657: movzx        ecx, dl                                   ; [MOVZX]
141daf65a: and          esi, ecx                                  ; [ARITH_AND]
141daf65c: mov          qword ptr [rbp - 0x90], rsi               ; [MOV]
141daf663: or           r11, qword ptr [rbp - 0x20]               ; [ARITH_OR]
141daf667: mov          rcx, qword ptr [rbp - 0x50]               ; [MOV]
141daf66b: or           rcx, r11                                  ; [ARITH_OR]
141daf66e: movzx        eax, al                                   ; [MOVZX]
141daf671: mov          qword ptr [rbp - 0x20], rax               ; [MOV]
141daf675: or           rax, qword ptr [rbp - 0x58]               ; [ARITH_OR]
141daf679: mov          qword ptr [rbp - 0xe0], rax               ; [MOV]
141daf680: mov          r12, qword ptr [rbp - 0x40]               ; [MOV]
141daf684: or           rax, r12                                  ; [ARITH_OR]
141daf687: or           rbx, rsi                                  ; [ARITH_OR]
141daf68a: mov          qword ptr [rbp - 0xd8], rbx               ; [MOV]
141daf691: or           rax, rbx                                  ; [ARITH_OR]
141daf694: mov          qword ptr [rbp - 0xc8], rax               ; [MOV]
141daf69b: or           rcx, rax                                  ; [ARITH_OR]
141daf69e: mov          qword ptr [rbp - 0x50], rcx               ; [MOV]
141daf6a2: movabs       rax, 0x221b7f0b0a0e4ec0                   ; [LOAD_IMM64]
141daf6ac: imul         rax, rcx                                  ; [IMUL_REG]
141daf6b0: movabs       rcx, 0xdde480f4f5f1b141                   ; [LOAD_IMM64]
141daf6ba: add          rcx, rax                                  ; [ARITH_ADD]
141daf6bd: mov          rax, qword ptr [rbp - 0x70]               ; [MOV]
141daf6c1: imul         rcx, qword ptr [rax + 0x30]               ; [IMUL_REG]
141daf6c6: mov          qword ptr [rbp - 0xb0], rcx               ; [MOV]
141daf6cd: movabs       rcx, 0x137e6fcbfb61cccd                   ; [LOAD_IMM64]
141daf6d7: add          rcx, qword ptr [rax + 0x88]               ; [ARITH_ADD]
141daf6de: mov          qword ptr [rbp - 0xc0], rcx               ; [MOV]
141daf6e5: mov          rcx, qword ptr [rax]                      ; [MOV]
141daf6e8: mov          qword ptr [rbp - 0xa0], rcx               ; [MOV]
141daf6ef: mov          rcx, qword ptr [rax + 0x50]               ; [MOV]
141daf6f3: mov          qword ptr [rbp - 0xa8], rcx               ; [MOV]
141daf6fa: mov          rcx, qword ptr [rax + 0xc0]               ; [MOV]
141daf701: mov          qword ptr [rbp - 0xf8], rcx               ; [MOV]
141daf708: mov          rcx, qword ptr [rax + 0xf8]               ; [MOV]
141daf70f: mov          qword ptr [rbp - 0xd0], rcx               ; [MOV]
141daf716: mov          rcx, qword ptr [rax + 0x100]              ; [MOV]
141daf71d: mov          qword ptr [rbp - 0xe8], rcx               ; [MOV]
141daf724: movabs       rax, 0xf7e7d429c79fd4a9                   ; [LOAD_IMM64]
141daf72e: mov          cl, byte ptr [rbp - 1]                    ; [MOV]
141daf731: mov          byte ptr [rax + r14], cl                  ; [MOV]
141daf735: movabs       rax, 0xbb9418199d8d4a65                   ; [LOAD_IMM64]
141daf73f: xor          rax, r15                                  ; [ARITH_XOR]
141daf742: mov          r10, qword ptr [rbp - 0x18]               ; [MOV]
141daf746: mov          rcx, r10                                  ; [MOV]
141daf749: sub          rcx, rax                                  ; [ARITH_SUB]
141daf74c: movabs       rdx, 0x8840a4f355b089b8                   ; [LOAD_IMM64]
141daf756: add          rdx, rcx                                  ; [ARITH_ADD]
141daf759: imul         rdx, qword ptr [rbp - 0x80]               ; [IMUL_REG]
141daf75e: mov          r9, qword ptr [rbp - 0x60]                ; [MOV]
141daf762: add          rax, r9                                   ; [ARITH_ADD]
141daf765: add          rax, rdx                                  ; [ARITH_ADD]
141daf768: mov          ecx, r15d                                 ; [MOV]
141daf76b: xor          ecx, 0x715054ee                           ; [ARITH_XOR]
141daf771: add          ecx, 0x46926a16                           ; [ARITH_ADD]
141daf777: movabs       rdx, 0x77bf5b0caa4f7648                   ; [LOAD_IMM64]
141daf781: mov          dword ptr [rdx + rax], ecx                ; [MOV]
141daf784: movabs       rax, 0x609a4ab21651d09d                   ; [LOAD_IMM64]
141daf78e: xor          rax, r15                                  ; [ARITH_XOR]
141daf791: lea          rcx, [rbp - 0x100]                        ; [LEA]
141daf798: sub          rcx, r9                                   ; [ARITH_SUB]
141daf79b: movabs       rdx, 0x2235b638fe58c0b2                   ; [LOAD_IMM64]
141daf7a5: sub          rdx, rax                                  ; [ARITH_SUB]
141daf7a8: xor          esi, esi                                  ; [ARITH_XOR]
141daf7aa: mov          rdi, qword ptr [rbp - 0x30]               ; [MOV]
141daf7ae: or           rdi, qword ptr [rbp - 0x38]               ; [ARITH_OR]
141daf7b2: sete         sil                                       ; [SETxx]
141daf7b6: mov          rdi, qword ptr [rbp - 0x28]               ; [MOV]
141daf7ba: and          edi, esi                                  ; [ARITH_AND]
141daf7bc: mov          rbx, r12                                  ; [MOV]
141daf7bf: or           bl, r13b                                  ; [ARITH_OR]
141daf7c2: lea          rsi, [rdx + rcx]                          ; [LEA]
141daf7c6: imul         rsi, rdi                                  ; [IMUL_REG]
141daf7ca: mov          r12, rdi                                  ; [MOV]
141daf7cd: add          rdx, r10                                  ; [ARITH_ADD]
141daf7d0: sub          rdx, rsi                                  ; [ARITH_SUB]
141daf7d3: add          rax, r9                                   ; [ARITH_ADD]
141daf7d6: add          rax, rsi                                  ; [ARITH_ADD]
141daf7d9: movzx        esi, bl                                   ; [MOVZX]
141daf7dc: imul         rdx, rsi                                  ; [IMUL_REG]
141daf7e0: add          rax, rdx                                  ; [ARITH_ADD]
141daf7e3: movabs       rdx, 0x75f73c7d39d99e96                   ; [LOAD_IMM64]
141daf7ed: mov          r8, r15                                   ; [MOV]
141daf7f0: mov          qword ptr [rbp - 0x68], r15               ; [MOV]
141daf7f4: xor          rdx, r15                                  ; [ARITH_XOR]
141daf7f7: mov          qword ptr [rbp - 0x38], rdx               ; [MOV]
141daf7fb: movabs       rdi, 0xc8a73f082e2f7007                   ; [LOAD_IMM64]
141daf805: add          rdi, rdx                                  ; [ARITH_ADD]
141daf808: movabs       rdx, 0xddca49c701a73f4e                   ; [LOAD_IMM64]
141daf812: mov          qword ptr [rdx + rax], rdi                ; [MOV]
141daf816: mov          r15, rdi                                  ; [MOV]
141daf819: mov          qword ptr [rbp - 0x30], rdi               ; [MOV]
141daf81d: movabs       rax, 0x5dbc7bf3f8e57a2a                   ; [LOAD_IMM64]
141daf827: xor          rax, r8                                   ; [ARITH_XOR]
141daf82a: movabs       rdx, 0x1f13877910ec69ad                   ; [LOAD_IMM64]
141daf834: sub          rdx, rax                                  ; [ARITH_SUB]
141daf837: add          rcx, rdx                                  ; [ARITH_ADD]
141daf83a: add          rdx, r10                                  ; [ARITH_ADD]
141daf83d: imul         rcx, r12                                  ; [IMUL]
141daf841: sub          rdx, rcx                                  ; [ARITH_SUB]
141daf844: imul         rdx, rsi                                  ; [IMUL_REG]
141daf848: add          rax, r9                                   ; [ARITH_ADD]
141daf84b: add          rax, rcx                                  ; [ARITH_ADD]
141daf84e: add          rax, rdx                                  ; [ARITH_ADD]
141daf851: movabs       rdx, 0x12e5dce65ce2d777                   ; [LOAD_IMM64]
141daf85b: mov          r8, qword ptr [rbp - 0x48]                ; [MOV]
141daf85f: mov          rsi, r8                                   ; [MOV]
141daf862: xor          rsi, rdx                                  ; [ARITH_XOR]
141daf865: imul         rsi, rdx                                  ; [IMUL_REG]
141daf869: mov          rcx, rsi                                  ; [MOV]
141daf86c: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf870: mov          r10, rsi                                  ; [MOV]
141daf873: shr          r10, 0x20                                 ; [SHIFT_SHR]
141daf877: shr          r10, cl                                   ; [SHIFT_SHR]
141daf87a: xor          r10, rsi                                  ; [ARITH_XOR]
141daf87d: movabs       rsi, 0xab196975697514bb                   ; [LOAD_IMM64]
141daf887: mov          rdi, r8                                   ; [MOV]
141daf88a: mov          r13, r8                                   ; [MOV]
141daf88d: xor          rdi, rsi                                  ; [ARITH_XOR]
141daf890: imul         rdi, rsi                                  ; [IMUL_REG]
141daf894: mov          rcx, rdi                                  ; [MOV]
141daf897: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf89b: mov          r8, rdi                                   ; [MOV]
141daf89e: shr          r8, 0x20                                  ; [SHIFT_SHR]
141daf8a2: shr          r8, cl                                    ; [SHIFT_SHR]
141daf8a5: imul         r10, rdx                                  ; [IMUL_REG]
141daf8a9: xor          r8, rdi                                   ; [ARITH_XOR]
141daf8ac: imul         r8, rsi                                   ; [IMUL_REG]
141daf8b0: movabs       rdx, 0xd4a45b293511446d                   ; [LOAD_IMM64]
141daf8ba: mov          rsi, r13                                  ; [MOV]
141daf8bd: xor          rsi, rdx                                  ; [ARITH_XOR]
141daf8c0: imul         rsi, rdx                                  ; [IMUL_REG]
141daf8c4: mov          rcx, rsi                                  ; [MOV]
141daf8c7: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf8cb: mov          rdi, rsi                                  ; [MOV]
141daf8ce: shr          rdi, 0x20                                 ; [SHIFT_SHR]
141daf8d2: shr          rdi, cl                                   ; [SHIFT_SHR]
141daf8d5: xor          rdi, rsi                                  ; [ARITH_XOR]
141daf8d8: imul         rdi, rdx                                  ; [IMUL_REG]
141daf8dc: xor          rdi, r10                                  ; [ARITH_XOR]
141daf8df: movabs       r14, 0x3a749280ed9d0696                   ; [LOAD_IMM64]
141daf8e9: xor          r14, rdi                                  ; [ARITH_XOR]
141daf8ec: movabs       rdx, 0xddca2d7669a5164b                   ; [LOAD_IMM64]
141daf8f6: mov          rsi, r13                                  ; [MOV]
141daf8f9: xor          rsi, rdx                                  ; [ARITH_XOR]
141daf8fc: imul         rsi, rdx                                  ; [IMUL_REG]
141daf900: mov          rcx, rsi                                  ; [MOV]
141daf903: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf907: mov          rdi, rsi                                  ; [MOV]
141daf90a: shr          rdi, 0x20                                 ; [SHIFT_SHR]
141daf90e: shr          rdi, cl                                   ; [SHIFT_SHR]
141daf911: xor          rdi, rsi                                  ; [ARITH_XOR]
141daf914: imul         rdi, rdx                                  ; [IMUL_REG]
141daf918: xor          rdi, r10                                  ; [ARITH_XOR]
141daf91b: movabs       rcx, 0xa584dda1621eb326                   ; [LOAD_IMM64]
141daf925: xor          rcx, rdi                                  ; [ARITH_XOR]
141daf928: xor          r8, r10                                   ; [ARITH_XOR]
141daf92b: mov          qword ptr [rbp - 0x40], r8                ; [MOV]
141daf92f: movabs       rdx, 0x99f4035e50437af4                   ; [LOAD_IMM64]
141daf939: add          rdx, r8                                   ; [ARITH_ADD]
141daf93c: xor          ebx, ebx                                  ; [ARITH_XOR]
141daf93e: or           rcx, r14                                  ; [ARITH_OR]
141daf941: sete         bl                                        ; [SETxx]
141daf944: movabs       rsi, 0xb473a289d629934f                   ; [LOAD_IMM64]
141daf94e: mov          rdi, r13                                  ; [MOV]
141daf951: xor          rdi, rsi                                  ; [ARITH_XOR]
141daf954: imul         rdi, rsi                                  ; [IMUL_REG]
141daf958: mov          rcx, rdi                                  ; [MOV]
141daf95b: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf95f: mov          r9, rdi                                   ; [MOV]
141daf962: shr          r9, 0x20                                  ; [SHIFT_SHR]
141daf966: shr          r9, cl                                    ; [SHIFT_SHR]
141daf969: movabs       rcx, 0xe0ec7886ef139653                   ; [LOAD_IMM64]
141daf973: mov          qword ptr [rcx + rax], r15                ; [MOV]
141daf977: xor          r9, rdi                                   ; [ARITH_XOR]
141daf97a: imul         r9, rsi                                   ; [IMUL_REG]
141daf97e: xor          r9, r10                                   ; [ARITH_XOR]
141daf981: movabs       rax, 0xc3a11f196711d32b                   ; [LOAD_IMM64]
141daf98b: xor          ecx, ecx                                  ; [ARITH_XOR]
141daf98d: cmp          r9, rax                                   ; [CMP]
141daf990: sete         cl                                        ; [SETxx]
141daf993: mov          rdi, rcx                                  ; [MOV]
141daf996: movabs       rax, 0x55d736548b5ad8c7                   ; [LOAD_IMM64]
141daf9a0: mov          rsi, r13                                  ; [MOV]
141daf9a3: xor          rsi, rax                                  ; [ARITH_XOR]
141daf9a6: imul         rsi, rax                                  ; [IMUL_REG]
141daf9aa: mov          rcx, rsi                                  ; [MOV]
141daf9ad: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf9b1: mov          r10, rsi                                  ; [MOV]
141daf9b4: shr          r10, 0x20                                 ; [SHIFT_SHR]
141daf9b8: shr          r10, cl                                   ; [SHIFT_SHR]
141daf9bb: and          edi, ebx                                  ; [ARITH_AND]
141daf9bd: mov          r14, rdi                                  ; [MOV]
141daf9c0: mov          qword ptr [rbp - 0x18], rdi               ; [MOV]
141daf9c4: xor          r10, rsi                                  ; [ARITH_XOR]
141daf9c7: imul         r10, rax                                  ; [IMUL_REG]
141daf9cb: movabs       rax, 0x712a9362c64e5b33                   ; [LOAD_IMM64]
141daf9d5: mov          rsi, r13                                  ; [MOV]
141daf9d8: xor          rsi, rax                                  ; [ARITH_XOR]
141daf9db: imul         rsi, rax                                  ; [IMUL_REG]
141daf9df: mov          rcx, rsi                                  ; [MOV]
141daf9e2: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141daf9e6: mov          rdi, rsi                                  ; [MOV]
141daf9e9: shr          rdi, 0x20                                 ; [SHIFT_SHR]
141daf9ed: shr          rdi, cl                                   ; [SHIFT_SHR]
141daf9f0: xor          rdi, rsi                                  ; [ARITH_XOR]
141daf9f3: imul         rdi, rax                                  ; [IMUL_REG]
141daf9f7: xor          rdi, r10                                  ; [ARITH_XOR]
141daf9fa: movabs       rbx, 0xa631e5f03d40ccce                   ; [LOAD_IMM64]
141dafa04: xor          rbx, rdi                                  ; [ARITH_XOR]
141dafa07: movabs       rax, 0xe5d36e945775d491                   ; [LOAD_IMM64]
141dafa11: mov          rsi, r13                                  ; [MOV]
141dafa14: mov          rdi, r13                                  ; [MOV]
141dafa17: xor          rsi, rax                                  ; [ARITH_XOR]
141dafa1a: imul         rsi, rax                                  ; [IMUL_REG]
141dafa1e: mov          rcx, rsi                                  ; [MOV]
141dafa21: shr          rcx, 0x3c                                 ; [SHIFT_SHR]
141dafa25: mov          r15, rsi                                  ; [MOV]
141dafa28: shr          r15, 0x20                                 ; [SHIFT_SHR]
```

## DriverEntry_memory_scan @ `0x1403ca54b` — 40 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| JMP_REL | 10 |
| LEA | 4 |
| STORE_SLOT | 4 |
| LOAD_SLOT | 4 |
| MOV | 2 |
| CALL_0x14038d18e | 2 |
| CALL_NATIVE_VIA_STACK | 2 |
| CALL_0x14038d063 | 2 |
| LOAD_IMM64 | 2 |
| ARITH_AND | 2 |
| ARITH_SUB | 2 |
| LOCK CMPXCHG | 1 |
| PUSHFQ | 1 |
| POP | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
1403ca54b: jmp          0x140cc91a4                               ; [JMP_REL]
1403ca550: jmp          0x1401d345f                               ; [JMP_REL]
1403ca555: jmp          0x1401d34a0                               ; [JMP_REL]
1403ca55a: jmp          0x1401d42fe                               ; [JMP_REL]
1403ca55f: jmp          0x1401d438d                               ; [JMP_REL]
1403ca564: jmp          0x140170119                               ; [JMP_REL]
1403ca569: mov          rsp, r12                                  ; [MOV]
1403ca56c: call         0x14038d18e                               ; [CALL_0x14038d18e]
1403ca571: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
1403ca579: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
1403ca57d: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
1403ca585: call         0x14038d063                               ; [CALL_0x14038d063]
1403ca58a: movabs       rax, 0x40c4b7524805599f                   ; [LOAD_IMM64]
1403ca594: mov          qword ptr [r12], rax                      ; [STORE_SLOT]
1403ca598: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
1403ca59c: sub          rsp, 8                                    ; [ARITH_SUB]
1403ca5a0: jmp          0x141a4be4b                               ; [JMP_REL]
1403ca5a5: jmp          0x1401d43ce                               ; [JMP_REL]
1403ca5aa: mov          rsp, r12                                  ; [MOV]
1403ca5ad: call         0x14038d18e                               ; [CALL_0x14038d18e]
1403ca5b2: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
1403ca5ba: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
1403ca5be: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
1403ca5c6: call         0x14038d063                               ; [CALL_0x14038d063]
1403ca5cb: movabs       rax, 0x2b20661218b4a62b                   ; [LOAD_IMM64]
1403ca5d5: mov          qword ptr [r12], rax                      ; [STORE_SLOT]
1403ca5d9: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
1403ca5dd: sub          rsp, 8                                    ; [ARITH_SUB]
1403ca5e1: jmp          0x140edbc81                               ; [JMP_REL]
1403ca5e6: jmp          0x1401d443f                               ; [JMP_REL]
1403ca5eb: mov          rbp, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
1403ca5f3: mov          rax, qword ptr [r12 + 0xf0]               ; [LOAD_SLOT]
1403ca5fb: mov          rbx, qword ptr [r12 + 0x30]               ; [LOAD_SLOT]
1403ca600: mov          rcx, qword ptr [r12 + 0x170]              ; [LOAD_SLOT]
1403ca608: lock cmpxchg qword ptr [rcx], rbx                      ; [LOCK CMPXCHG]
1403ca60d: mov          qword ptr [r12 + 0x198], rax              ; [STORE_SLOT]
1403ca615: pushfq                                                 ; [PUSHFQ]
1403ca616: pop          rdi                                       ; [POP]
1403ca617: mov          qword ptr [r12 + 0x1a0], rdi              ; [STORE_SLOT]
1403ca61f: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_arith @ `0x14049adb2` — 32 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| LEA | 4 |
| STORE_SLOT | 4 |
| LOAD_SLOT | 4 |
| MOV | 2 |
| CALL_0x14038d18e | 2 |
| CALL_NATIVE_VIA_STACK | 2 |
| CALL_0x14038d063 | 2 |
| LOAD_IMM64 | 2 |
| ARITH_AND | 2 |
| ARITH_SUB | 2 |
| JMP_REL | 2 |
| LOCK CMPXCHG | 1 |
| PUSHFQ | 1 |
| POP | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14049adb2: mov          rsp, r12                                  ; [MOV]
14049adb5: call         0x14038d18e                               ; [CALL_0x14038d18e]
14049adba: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
14049adc2: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
14049adc6: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
14049adce: call         0x14038d063                               ; [CALL_0x14038d063]
14049add3: movabs       rax, 0x48de8cfc75679268                   ; [LOAD_IMM64]
14049addd: mov          qword ptr [r12], rax                      ; [STORE_SLOT]
14049ade1: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
14049ade5: sub          rsp, 8                                    ; [ARITH_SUB]
14049ade9: jmp          0x142ae1b1c                               ; [JMP_REL]
14049adee: mov          rsp, r12                                  ; [MOV]
14049adf1: call         0x14038d18e                               ; [CALL_0x14038d18e]
14049adf6: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
14049adfe: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
14049ae02: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
14049ae0a: call         0x14038d063                               ; [CALL_0x14038d063]
14049ae0f: movabs       rax, 0x358d176b153a8cbe                   ; [LOAD_IMM64]
14049ae19: mov          qword ptr [r12], rax                      ; [STORE_SLOT]
14049ae1d: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
14049ae21: sub          rsp, 8                                    ; [ARITH_SUB]
14049ae25: jmp          0x14125c757                               ; [JMP_REL]
14049ae2a: mov          rbp, qword ptr [r12 + 0x19c]              ; [LOAD_SLOT]
14049ae32: mov          rax, qword ptr [r12 + 0xe8]               ; [LOAD_SLOT]
14049ae3a: mov          ebx, dword ptr [r12 + 0x190]              ; [LOAD_SLOT]
14049ae42: mov          rcx, qword ptr [r12 + 0x194]              ; [LOAD_SLOT]
14049ae4a: lock cmpxchg dword ptr [rcx], ebx                      ; [LOCK CMPXCHG]
14049ae4e: mov          qword ptr [r12 + 0x190], rax              ; [STORE_SLOT]
14049ae56: pushfq                                                 ; [PUSHFQ]
14049ae57: pop          rdi                                       ; [POP]
14049ae58: mov          qword ptr [r12 + 0x198], rdi              ; [STORE_SLOT]
14049ae60: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_complex_ctx @ `0x140493bf5` — 18 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| LOAD_SLOT | 6 |
| JMP_REL | 5 |
| STORE_SLOT | 3 |
| LOCK CMPXCHG16B | 1 |
| PUSHFQ | 1 |
| POP | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
140493bf5: jmp          0x142a19b69                               ; [JMP_REL]
140493bfa: jmp          0x142a1aa79                               ; [JMP_REL]
140493bff: jmp          0x142a1aaba                               ; [JMP_REL]
140493c04: jmp          0x142a1aafb                               ; [JMP_REL]
140493c09: jmp          0x142a1ab3c                               ; [JMP_REL]
140493c0e: mov          rbp, qword ptr [r12 + 0x1a0]              ; [LOAD_SLOT]
140493c16: mov          rax, qword ptr [r12 + 0xf0]               ; [LOAD_SLOT]
140493c1e: mov          rbx, qword ptr [r12 + 0x150]              ; [LOAD_SLOT]
140493c26: mov          rcx, qword ptr [r12 + 8]                  ; [LOAD_SLOT]
140493c2b: mov          rdx, qword ptr [r12 + 0x170]              ; [LOAD_SLOT]
140493c33: mov          rsi, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
140493c3b: lock cmpxchg16b xmmword ptr [rsi]                         ; [LOCK CMPXCHG16B]
140493c40: mov          qword ptr [r12 + 0x198], rax              ; [STORE_SLOT]
140493c48: mov          qword ptr [r12 + 0x1a0], rdx              ; [STORE_SLOT]
140493c50: pushfq                                                 ; [PUSHFQ]
140493c51: pop          rdi                                       ; [POP]
140493c52: mov          qword ptr [r12 + 0x1a8], rdi              ; [STORE_SLOT]
140493c5a: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_full_ctx_update @ `0x14038efb6` — 24 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| MOVUPS | 4 |
| MOV | 3 |
| COND_JMP | 3 |
| ARITH_ADD | 3 |
| LOAD_SLOT | 2 |
| ARITH_SUB | 2 |
| LEA | 1 |
| TEST | 1 |
| JMP_REL | 1 |
| ARITH_XOR | 1 |
| CMP | 1 |
| ARITH_AND | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14038efb6: mov          rax, qword ptr [r12 + 0x190]              ; [LOAD_SLOT]
14038efbe: mov          rbx, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
14038efc6: mov          rcx, 0x190                                ; [MOV]
14038efcd: mov          rsp, r12                                  ; [MOV]
14038efd0: lea          rdx, [r12 + rax]                          ; [LEA]
14038efd4: test         rax, rax                                  ; [TEST]
14038efd7: js           0x14038efed                               ; [COND_JMP]
14038efd9: sub          rcx, 0x10                                 ; [ARITH_SUB]
14038efdd: movups       xmm0, xmmword ptr [r12 + rcx]             ; [MOVUPS]
14038efe2: movups       xmmword ptr [rdx + rcx], xmm0             ; [MOVUPS]
14038efe6: jne          0x14038efd9                               ; [COND_JMP]
14038efe8: add          rsp, rax                                  ; [ARITH_ADD]
14038efeb: jmp          0x14038f004                               ; [JMP_REL]
14038efed: add          rsp, rax                                  ; [ARITH_ADD]
14038eff0: xor          edi, edi                                  ; [ARITH_XOR]
14038eff2: movups       xmm0, xmmword ptr [r12 + rdi]             ; [MOVUPS]
14038eff7: movups       xmmword ptr [rdx + rdi], xmm0             ; [MOVUPS]
14038effb: add          rdi, 0x10                                 ; [ARITH_ADD]
14038efff: cmp          rdi, rcx                                  ; [CMP]
14038f002: jne          0x14038eff2                               ; [COND_JMP]
14038f004: mov          r12, rsp                                  ; [MOV]
14038f007: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
14038f00b: sub          rsp, 8                                    ; [ARITH_SUB]
14038f00f: jmp          rbx                                       ; [JMP_REG_EXIT]
```

## DriverEntry_ctx_rewrite @ `0x14049f96a` — 4 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| LOAD_SLOT | 2 |
| PRIV_SIDT | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14049f96a: mov          rbp, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
14049f972: mov          rax, qword ptr [r12 + 0x190]              ; [LOAD_SLOT]
14049f97a: sidt         [rax]                                     ; [PRIV_SIDT]
14049f97d: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_multi_operand @ `0x14043afc9` — 4 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| MOV | 1 |
| CALL_0x14038d3d8 | 1 |
| LEA | 1 |
| RET | 1 |

### Per-instruction annotation

```asm
14043afc9: mov          rsp, r12                                  ; [MOV]
14043afcc: call         0x14038d3d8                               ; [CALL_0x14038d3d8]
14043afd1: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
14043afd9: ret                                                    ; [RET]
```

## DriverEntry_arith2 @ `0x1403c3632` — 10 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| STORE_SLOT | 3 |
| JMP_REL | 2 |
| LOAD_SLOT | 2 |
| MOV | 1 |
| ARITH_XOR | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
1403c3632: jmp          0x140bb1d5e                               ; [JMP_REL]
1403c3637: jmp          0x140bb2d1d                               ; [JMP_REL]
1403c363c: mov          rbp, qword ptr [r12 + 0x190]              ; [LOAD_SLOT]
1403c3644: mov          rax, qword ptr [r12 + 0xe8]               ; [LOAD_SLOT]
1403c364c: mov          eax, dword ptr [rax]                      ; [MOV]
1403c364e: mov          dword ptr [r12 + 0x190], eax              ; [STORE_SLOT]
1403c3656: xor          rbx, rbx                                  ; [ARITH_XOR]
1403c3659: mov          qword ptr [r12 + 0x19c], rbx              ; [STORE_SLOT]
1403c3661: mov          qword ptr [r12 + 0x194], rax              ; [STORE_SLOT]
1403c3669: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_loop_body_4iter @ `0x140466247` — 9 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| JMP_REL | 2 |
| LOAD_SLOT | 2 |
| STORE_SLOT | 2 |
| MOV | 1 |
| ARITH_XOR | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
140466247: jmp          0x1423b6ea3                               ; [JMP_REL]
14046624c: jmp          0x1423b7b0c                               ; [JMP_REL]
140466251: mov          rbp, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
140466259: mov          rax, qword ptr [r12 + 0x190]              ; [LOAD_SLOT]
140466261: mov          eax, dword ptr [rax]                      ; [MOV]
140466263: mov          dword ptr [r12 + 0x190], eax              ; [STORE_SLOT]
14046626b: xor          rbx, rbx                                  ; [ARITH_XOR]
14046626e: mov          qword ptr [r12 + 0x194], rbx              ; [STORE_SLOT]
140466276: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_loop_body_10iter @ `0x1403e3289` — 19 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| JMP_REL | 3 |
| STORE_SLOT | 3 |
| MOV | 2 |
| LEA | 2 |
| LOAD_SLOT | 2 |
| CALL_0x14038d3d8 | 1 |
| CALL_NATIVE_VIA_STACK | 1 |
| CALL_0x14038d2b0 | 1 |
| ARITH_AND | 1 |
| ARITH_SUB | 1 |
| ARITH_XOR | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
1403e3289: jmp          0x140fe5e77                               ; [JMP_REL]
1403e328e: jmp          0x140fe70d3                               ; [JMP_REL]
1403e3293: mov          rsp, r12                                  ; [MOV]
1403e3296: call         0x14038d3d8                               ; [CALL_0x14038d3d8]
1403e329b: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
1403e32a3: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
1403e32a7: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
1403e32af: call         0x14038d2b0                               ; [CALL_0x14038d2b0]
1403e32b4: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
1403e32b8: sub          rsp, 8                                    ; [ARITH_SUB]
1403e32bc: jmp          0x142598107                               ; [JMP_REL]
1403e32c1: mov          rbp, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
1403e32c9: mov          rax, qword ptr [r12 + 0x190]              ; [LOAD_SLOT]
1403e32d1: mov          eax, dword ptr [rax]                      ; [MOV]
1403e32d3: mov          dword ptr [r12 + 0x190], eax              ; [STORE_SLOT]
1403e32db: xor          rbx, rbx                                  ; [ARITH_XOR]
1403e32de: mov          qword ptr [r12 + 0x19c], rbx              ; [STORE_SLOT]
1403e32e6: mov          qword ptr [r12 + 0x194], rax              ; [STORE_SLOT]
1403e32ee: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_mid_chain @ `0x1404486ed` — 20 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| STORE_SLOT | 4 |
| MOV | 2 |
| LEA | 2 |
| JMP_REL | 2 |
| LOAD_SLOT | 2 |
| CALL_0x14038d18e | 1 |
| CALL_NATIVE_VIA_STACK | 1 |
| CALL_0x14038d063 | 1 |
| LOAD_IMM64 | 1 |
| ARITH_AND | 1 |
| ARITH_SUB | 1 |
| ARITH_XOR | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
1404486ed: mov          rsp, r12                                  ; [MOV]
1404486f0: call         0x14038d18e                               ; [CALL_0x14038d18e]
1404486f5: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
1404486fd: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
140448701: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
140448709: call         0x14038d063                               ; [CALL_0x14038d063]
14044870e: movabs       rax, 0xe6d016386e573c6                    ; [LOAD_IMM64]
140448718: mov          qword ptr [r12], rax                      ; [STORE_SLOT]
14044871c: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
140448720: sub          rsp, 8                                    ; [ARITH_SUB]
140448724: jmp          0x1401145a2                               ; [JMP_REL]
140448729: jmp          0x141f23986                               ; [JMP_REL]
14044872e: mov          rbp, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
140448736: mov          rax, qword ptr [r12 + 0x190]              ; [LOAD_SLOT]
14044873e: mov          rax, qword ptr [rax]                      ; [MOV]
140448741: mov          qword ptr [r12 + 0x190], rax              ; [STORE_SLOT]
140448749: xor          rbx, rbx                                  ; [ARITH_XOR]
14044874c: mov          qword ptr [r12 + 0x1a0], rbx              ; [STORE_SLOT]
140448754: mov          qword ptr [r12 + 0x198], rax              ; [STORE_SLOT]
14044875c: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_mid_chain2 @ `0x14041c88e` — 22 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| JMP_REL | 4 |
| STORE_SLOT | 4 |
| MOV | 2 |
| LEA | 2 |
| LOAD_SLOT | 2 |
| CALL_0x14038d18e | 1 |
| CALL_NATIVE_VIA_STACK | 1 |
| CALL_0x14038d063 | 1 |
| LOAD_IMM64 | 1 |
| ARITH_AND | 1 |
| ARITH_SUB | 1 |
| ARITH_XOR | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14041c88e: jmp          0x141820ac3                               ; [JMP_REL]
14041c893: jmp          0x141820b75                               ; [JMP_REL]
14041c898: mov          rsp, r12                                  ; [MOV]
14041c89b: call         0x14038d18e                               ; [CALL_0x14038d18e]
14041c8a0: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
14041c8a8: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
14041c8ac: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
14041c8b4: call         0x14038d063                               ; [CALL_0x14038d063]
14041c8b9: movabs       rax, 0xaffb8465c79f2e5c                   ; [LOAD_IMM64]
14041c8c3: mov          qword ptr [r12], rax                      ; [STORE_SLOT]
14041c8c7: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
14041c8cb: sub          rsp, 8                                    ; [ARITH_SUB]
14041c8cf: jmp          0x141a3563e                               ; [JMP_REL]
14041c8d4: jmp          0x141820c3f                               ; [JMP_REL]
14041c8d9: mov          rbp, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
14041c8e1: mov          rax, qword ptr [r12 + 0x190]              ; [LOAD_SLOT]
14041c8e9: mov          eax, dword ptr [rax]                      ; [MOV]
14041c8eb: mov          dword ptr [r12 + 0x190], eax              ; [STORE_SLOT]
14041c8f3: xor          rbx, rbx                                  ; [ARITH_XOR]
14041c8f6: mov          qword ptr [r12 + 0x19c], rbx              ; [STORE_SLOT]
14041c8fe: mov          qword ptr [r12 + 0x194], rax              ; [STORE_SLOT]
14041c906: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_mid_chain3 @ `0x140392047` — 8 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| LOAD_SLOT | 3 |
| JMP_REL | 1 |
| MOV | 1 |
| ARITH_XOR | 1 |
| STORE_SLOT | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
140392047: jmp          0x1404d5d66                               ; [JMP_REL]
14039204c: mov          rbp, qword ptr [r12 + 0x1a8]              ; [LOAD_SLOT]
140392054: mov          rax, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
14039205c: mov          rbx, qword ptr [r12 + 0x1a0]              ; [LOAD_SLOT]
140392064: mov          qword ptr [rax], rbx                      ; [MOV]
140392067: xor          rbx, rbx                                  ; [ARITH_XOR]
14039206a: mov          qword ptr [r12 + 0x198], rbx              ; [STORE_SLOT]
140392072: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## DriverEntry_mid_chain4 @ `0x1403a41b6` — 35 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| JMP_REL | 5 |
| LEA | 5 |
| ARITH_AND | 3 |
| ARITH_SUB | 3 |
| MOV | 3 |
| STORE_SLOT | 3 |
| LOAD_SLOT | 3 |
| CALL_0x14038d2b0 | 2 |
| CALL_NATIVE_VIA_STACK | 2 |
| CALL_0x14038d3d8 | 1 |
| CALL_0x14038d18e | 1 |
| CALL_0x14038d063 | 1 |
| LOAD_IMM64 | 1 |
| ARITH_XOR | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
1403a41b6: jmp          0x140725a60                               ; [JMP_REL]
1403a41bb: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
1403a41c3: call         0x14038d2b0                               ; [CALL_0x14038d2b0]
1403a41c8: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
1403a41cc: sub          rsp, 8                                    ; [ARITH_SUB]
1403a41d0: jmp          0x1400a3cfc                               ; [JMP_REL]
1403a41d5: mov          rsp, r12                                  ; [MOV]
1403a41d8: call         0x14038d3d8                               ; [CALL_0x14038d3d8]
1403a41dd: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
1403a41e5: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
1403a41e9: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
1403a41f1: call         0x14038d2b0                               ; [CALL_0x14038d2b0]
1403a41f6: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
1403a41fa: sub          rsp, 8                                    ; [ARITH_SUB]
1403a41fe: jmp          0x14268f75c                               ; [JMP_REL]
1403a4203: jmp          0x1400befce                               ; [JMP_REL]
1403a4208: mov          rsp, r12                                  ; [MOV]
1403a420b: call         0x14038d18e                               ; [CALL_0x14038d18e]
1403a4210: lea          rsp, [rsp + 0x1c0]                        ; [LEA]
1403a4218: call         qword ptr [rsp + 8]                       ; [CALL_NATIVE_VIA_STACK]
1403a421c: lea          rsp, [rsp - 0x1c0]                        ; [LEA]
1403a4224: call         0x14038d063                               ; [CALL_0x14038d063]
1403a4229: movabs       rax, 0xfc49b968ece33ac4                   ; [LOAD_IMM64]
1403a4233: mov          qword ptr [r12], rax                      ; [STORE_SLOT]
1403a4237: and          rsp, 0xfffffffffffffff0                   ; [ARITH_AND]
1403a423b: sub          rsp, 8                                    ; [ARITH_SUB]
1403a423f: jmp          0x142a59416                               ; [JMP_REL]
1403a4244: mov          rbp, qword ptr [r12 + 0x1a0]              ; [LOAD_SLOT]
1403a424c: mov          rax, qword ptr [r12 + 0x190]              ; [LOAD_SLOT]
1403a4254: mov          rbx, qword ptr [r12 + 0x198]              ; [LOAD_SLOT]
1403a425c: mov          qword ptr [rax], rbx                      ; [MOV]
1403a425f: xor          rbx, rbx                                  ; [ARITH_XOR]
1403a4262: mov          qword ptr [r12 + 0x198], rbx              ; [STORE_SLOT]
1403a426a: mov          qword ptr [r12 + 0x190], rax              ; [STORE_SLOT]
1403a4272: jmp          rbp                                       ; [JMP_REG_EXIT]
```

## opcode_class_1_top @ `0x1400ad87` — INVALID

## opcode_class_2_top_multi_write @ `0x14000aedd` — 13 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| LOAD_IMM64 | 4 |
| ARITH_ADD | 4 |
| STORE_SLOT | 3 |
| LOAD_SLOT | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14000aedd: mov          rax, qword ptr [r12]                      ; [LOAD_SLOT]
14000aee1: movabs       rcx, 0xbbfccf601fe94949                   ; [LOAD_IMM64]
14000aeeb: add          rcx, rax                                  ; [ARITH_ADD]
14000aeee: mov          qword ptr [r12], rcx                      ; [STORE_SLOT]
14000aef2: movabs       rdx, 0x524ce45482016158                   ; [LOAD_IMM64]
14000aefc: mov          qword ptr [r12 + 0x198], rdx              ; [STORE_SLOT]
14000af04: movabs       rdx, 0xa3f176bc138b6872                   ; [LOAD_IMM64]
14000af0e: add          rdx, rax                                  ; [ARITH_ADD]
14000af11: mov          qword ptr [r12 + 0x1a0], rdx              ; [STORE_SLOT]
14000af19: add          rcx, qword ptr [r12 + 0xc0]               ; [ARITH_ADD]
14000af21: movabs       rax, 0x19387cf133bc0bc7                   ; [LOAD_IMM64]
14000af2b: add          rax, rcx                                  ; [ARITH_ADD]
14000af2e: jmp          rax                                       ; [JMP_REG_EXIT]
```

## opcode_class_slot_0x1b0 @ `0x14000ee06` — 11 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| ARITH_ADD | 4 |
| LOAD_IMM64 | 3 |
| STORE_SLOT | 2 |
| LOAD_SLOT | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14000ee06: mov          rax, qword ptr [r12]                      ; [LOAD_SLOT]
14000ee0a: movabs       rcx, 0xf728fe4395434bce                   ; [LOAD_IMM64]
14000ee14: add          rcx, rax                                  ; [ARITH_ADD]
14000ee17: mov          qword ptr [r12], rcx                      ; [STORE_SLOT]
14000ee1b: movabs       rdx, 0xfea2413f4c23d97e                   ; [LOAD_IMM64]
14000ee25: add          rdx, rax                                  ; [ARITH_ADD]
14000ee28: mov          qword ptr [r12 + 0x1b0], rdx              ; [STORE_SLOT]
14000ee30: add          rcx, qword ptr [r12 + 0xc0]               ; [ARITH_ADD]
14000ee38: movabs       rax, 0xd65bf630c5dd2f0d                   ; [LOAD_IMM64]
14000ee42: add          rax, rcx                                  ; [ARITH_ADD]
14000ee45: jmp          rax                                       ; [JMP_REG_EXIT]
```

## opcode_quad_write @ `0x14000af5b` — 17 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| LOAD_IMM64 | 6 |
| STORE_SLOT | 5 |
| ARITH_ADD | 4 |
| LOAD_SLOT | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14000af5b: mov          rax, qword ptr [r12]                      ; [LOAD_SLOT]
14000af5f: movabs       rcx, 0xc6b9839ebe4495e0                   ; [LOAD_IMM64]
14000af69: add          rcx, rax                                  ; [ARITH_ADD]
14000af6c: mov          qword ptr [r12], rcx                      ; [STORE_SLOT]
14000af70: movabs       rdx, 0x6de35bcb76a2db78                   ; [LOAD_IMM64]
14000af7a: mov          qword ptr [r12 + 0x198], rdx              ; [STORE_SLOT]
14000af82: movabs       rdx, 0x31a626c485282270                   ; [LOAD_IMM64]
14000af8c: mov          qword ptr [r12 + 0x1a0], rdx              ; [STORE_SLOT]
14000af94: movabs       rdx, 0x20286903e6dbffc0                   ; [LOAD_IMM64]
14000af9e: mov          qword ptr [r12 + 0x1a8], rdx              ; [STORE_SLOT]
14000afa6: movabs       rdx, 0xe8618477541de54e                   ; [LOAD_IMM64]
14000afb0: add          rdx, rax                                  ; [ARITH_ADD]
14000afb3: mov          qword ptr [r12 + 0x1b0], rdx              ; [STORE_SLOT]
14000afbb: add          rcx, qword ptr [r12 + 0xc0]               ; [ARITH_ADD]
14000afc3: movabs       rax, 0x933c3563d412e33d                   ; [LOAD_IMM64]
14000afcd: add          rax, rcx                                  ; [ARITH_ADD]
14000afd0: jmp          rax                                       ; [JMP_REG_EXIT]
```

## opcode_class_7 @ `0x14000b7d7` — 13 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| LOAD_IMM64 | 4 |
| ARITH_ADD | 4 |
| STORE_SLOT | 3 |
| LOAD_SLOT | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14000b7d7: mov          rax, qword ptr [r12]                      ; [LOAD_SLOT]
14000b7db: movabs       rcx, 0xe2d52be4ae6a827d                   ; [LOAD_IMM64]
14000b7e5: add          rcx, rax                                  ; [ARITH_ADD]
14000b7e8: mov          qword ptr [r12], rcx                      ; [STORE_SLOT]
14000b7ec: movabs       rdx, 0x5928d1c282bb5f34                   ; [LOAD_IMM64]
14000b7f6: mov          qword ptr [r12 + 0x1a8], rdx              ; [STORE_SLOT]
14000b7fe: movabs       rdx, 0xb9e251d31dc76861                   ; [LOAD_IMM64]
14000b808: add          rdx, rax                                  ; [ARITH_ADD]
14000b80b: mov          qword ptr [r12 + 0x1b0], rdx              ; [STORE_SLOT]
14000b813: add          rcx, qword ptr [r12 + 0xc0]               ; [ARITH_ADD]
14000b81b: movabs       rax, 0x5529af63b83ecdd0                   ; [LOAD_IMM64]
14000b825: add          rax, rcx                                  ; [ARITH_ADD]
14000b828: jmp          rax                                       ; [JMP_REG_EXIT]
```

## opcode_101b_triple @ `0x14000f00e` — 15 insn

### Semantic tag frequency

| Tag | Count |
|---|---|
| LOAD_IMM64 | 5 |
| ARITH_ADD | 4 |
| STORE_SLOT | 4 |
| LOAD_SLOT | 1 |
| JMP_REG_EXIT | 1 |

### Per-instruction annotation

```asm
14000f00e: mov          rax, qword ptr [r12]                      ; [LOAD_SLOT]
14000f012: movabs       rcx, 0x3e82796596e6c5c9                   ; [LOAD_IMM64]
14000f01c: add          rcx, rax                                  ; [ARITH_ADD]
14000f01f: mov          qword ptr [r12], rcx                      ; [STORE_SLOT]
14000f023: movabs       rdx, 0x73067f2145a31324                   ; [LOAD_IMM64]
14000f02d: mov          qword ptr [r12 + 0x198], rdx              ; [STORE_SLOT]
14000f035: movabs       rdx, 0xf9dec03be1b737bf                   ; [LOAD_IMM64]
14000f03f: mov          qword ptr [r12 + 0x1a0], rdx              ; [STORE_SLOT]
14000f047: movabs       rdx, 0x5797f532598d496e                   ; [LOAD_IMM64]
14000f051: add          rdx, rax                                  ; [ARITH_ADD]
14000f054: mov          qword ptr [r12 + 0x1a8], rdx              ; [STORE_SLOT]
14000f05c: add          rcx, qword ptr [r12 + 0xc0]               ; [ARITH_ADD]
14000f064: movabs       rax, 0x91f3c3e753157ac6                   ; [LOAD_IMM64]
14000f06e: add          rax, rcx                                  ; [ARITH_ADD]
14000f071: jmp          rax                                       ; [JMP_REG_EXIT]
```


## Grand totals

- Handlers decomposed: 19
- Total instructions annotated: 774
