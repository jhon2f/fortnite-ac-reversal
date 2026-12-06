# adll — 2 LOOP-DOMINATED chains per-insn semantic walkthrough

These chains contain internal loops. Traced with 500-insn limit per chain.


## Chain 1: `0x18221dd93` (500 insn, loop-dominated)

```
[   1] 0x182255d41: mov rax, qword ptr [r12]                         ; load_VIP rax=0x0
[   2] 0x182255d45: movabs rcx, 0xc41349d50796428d                   ; load_imm64_constant rax=0x799a8bbdb690a026
[   3] 0x182255d4f: add rcx, rax                                     ; add_arith rax=0x799a8bbdb690a026
[   4] 0x182255d52: mov qword ptr [r12], rcx                         ; store_VIP rax=0x799a8bbdb690a026
[   5] 0x182255d56: movabs rdx, 0xc3f139d6075e9181                   ; load_imm64_constant rax=0x799a8bbdb690a026
[   6] 0x182255d60: mov qword ptr [r12 + 0x198], rdx                 ; store_slot rax=0x799a8bbdb690a026
[   7] 0x182255d68: movabs rdx, 0x7e18130df8a70b05                   ; load_imm64_constant rax=0x799a8bbdb690a026
[   8] 0x182255d72: mov qword ptr [r12 + 0x1a0], rdx                 ; store_slot rax=0x799a8bbdb690a026
[   9] 0x182255d7a: movabs rdx, 0xb9693a22211220f6                   ; load_imm64_constant rax=0x799a8bbdb690a026
[  10] 0x182255d84: mov qword ptr [r12 + 0x1a8], rdx                 ; store_slot rax=0x799a8bbdb690a026
[  11] 0x182255d8c: movabs rdx, 0x6e4fd943ec3d9f7b                   ; load_imm64_constant rax=0x799a8bbdb690a026
[  12] 0x182255d96: add rdx, rax                                     ; add_arith rax=0x799a8bbdb690a026
[  13] 0x182255d99: mov qword ptr [r12 + 0x1b0], rdx                 ; store_slot rax=0x799a8bbdb690a026
[  14] 0x182255da1: add rcx, qword ptr [r12 + 0x190]                 ; add_arith rax=0x799a8bbdb690a026
[  15] 0x182255da9: movabs rax, 0xc2522a6d43fb3097                   ; load_imm64_constant rax=0x799a8bbdb690a026
[  16] 0x182255db3: add rax, rcx                                     ; add_arith rax=0xc2522a6d43fb3097
[  17] 0x182255db6: jmp rax                                          ; jump_to_computed_address rax=0x18221d087
[  18] 0x18221d087: jmp 0x182251bc0                                  ; jmp rax=0x18221d087
[  19] 0x182251bc0: push rbp                                         ; stack_op rax=0x18221d087
[  20] 0x182251bc1: mov rbp, rsp                                     ; mov rax=0x18221d087
[  21] 0x182251bc4: sub rsp, 0x180                                   ; sub_arith rax=0x18221d087
[  22] 0x182251bcb: mov rdx, qword ptr [r12 + 8]                     ; load_slot rax=0x18221d087
[  23] 0x182251bd0: mov qword ptr [rbp - 0x30], rdx                  ; mov rax=0x18221d087
[  24] 0x182251bd4: mov rcx, qword ptr [r12 + 0x1a8]                 ; load_slot rax=0x18221d087
[  25] 0x182251bdc: mov rbx, qword ptr [r12 + 0x1b0]                 ; load_slot rax=0x18221d087
[  26] 0x182251be4: movabs rax, 0xddc457fb58c9fbd2                   ; load_imm64_constant rax=0x18221d087
[  27] 0x182251bee: cmp rbx, rax                                     ; compare rax=0xddc457fb58c9fbd2
[  28] 0x182251bf1: setb byte ptr [rbp - 2]                          ; set_flag_byte rax=0xddc457fb58c9fbd2
[  29] 0x182251bf5: movabs rax, 0xddc457fb58c9fbd1                   ; load_imm64_constant rax=0xddc457fb58c9fbd2
[  30] 0x182251bff: xor r14d, r14d                                   ; xor_mix rax=0xddc457fb58c9fbd1
[  31] 0x182251c02: cmp rbx, rax                                     ; compare rax=0xddc457fb58c9fbd1
[  32] 0x182251c05: mov qword ptr [rbp - 0x68], rbx                  ; mov rax=0xddc457fb58c9fbd1
[  33] 0x182251c09: seta r14b                                        ; set_flag_byte rax=0xddc457fb58c9fbd1
[  34] 0x182251c0d: lea r8, [rbp - 0xd0]                             ; compute_effective_address rax=0xddc457fb58c9fbd1
[  35] 0x182251c14: sub rdx, r8                                      ; sub_arith rax=0xddc457fb58c9fbd1
[  36] 0x182251c17: movabs rsi, 0xedaba332ca375b63                   ; load_imm64_constant rax=0xddc457fb58c9fbd1
[  37] 0x182251c21: mov rax, rcx                                     ; mov rax=0xddc457fb58c9fbd1
[  38] 0x182251c24: mov rdi, rcx                                     ; mov rax=0xb9693a22211220f6
[  39] 0x182251c27: xor rdi, rsi                                     ; xor_mix rax=0xb9693a22211220f6
[  40] 0x182251c2a: imul rdi, rsi                                    ; multiply_arith rax=0xb9693a22211220f6
... +460
```

## Chain 2: `0x182224716` (500 insn, loop-dominated)

```
[   1] 0x1822daf50: mov rax, qword ptr [r12]                         ; load_VIP rax=0x0
[   2] 0x1822daf54: movabs rcx, 0x287067a6b7f3304c                   ; load_imm64_constant rax=0x6dfb7d80a17ff005
[   3] 0x1822daf5e: add rcx, rax                                     ; add_arith rax=0x6dfb7d80a17ff005
[   4] 0x1822daf61: mov qword ptr [r12], rcx                         ; store_VIP rax=0x6dfb7d80a17ff005
[   5] 0x1822daf65: movabs rdx, 0xcb22c588bd8a5026                   ; load_imm64_constant rax=0x6dfb7d80a17ff005
[   6] 0x1822daf6f: add rdx, rax                                     ; add_arith rax=0x6dfb7d80a17ff005
[   7] 0x1822daf72: mov qword ptr [r12 + 0x198], rdx                 ; store_slot rax=0x6dfb7d80a17ff005
[   8] 0x1822daf7a: add rcx, qword ptr [r12 + 0x190]                 ; add_arith rax=0x6dfb7d80a17ff005
[   9] 0x1822daf82: movabs rax, 0x69941ad8a8af78b3                   ; load_imm64_constant rax=0x6dfb7d80a17ff005
[  10] 0x1822daf8c: add rax, rcx                                     ; add_arith rax=0x69941ad8a8af78b3
[  11] 0x1822daf8f: jmp rax                                          ; jump_to_computed_address rax=0x182225641
[  12] 0x182225641: jmp 0x1822f6453                                  ; jmp rax=0x182225641
[  13] 0x1822f6453: push rbp                                         ; stack_op rax=0x182225641
[  14] 0x1822f6454: mov rbp, rsp                                     ; mov rax=0x182225641
[  15] 0x1822f6457: sub rsp, 0x260                                   ; sub_arith rax=0x182225641
[  16] 0x1822f645e: mov rcx, qword ptr [r12 + 8]                     ; load_slot rax=0x182225641
[  17] 0x1822f6463: mov rdi, qword ptr [r12 + 0x188]                 ; load_slot rax=0x182225641
[  18] 0x1822f646b: mov qword ptr [rbp - 0x238], rdi                 ; mov rax=0x182225641
[  19] 0x1822f6472: mov esi, 0xffffff                                ; mov rax=0x182225641
[  20] 0x1822f6477: mov eax, ecx                                     ; mov rax=0x182225641
[  21] 0x1822f6479: and eax, esi                                     ; bit_mask rax=0x10000000
[  22] 0x1822f647b: mov dword ptr [rbp - 0xd4], eax                  ; mov rax=0x0
[  23] 0x1822f6481: lea eax, [rcx + 0x40]                            ; compute_effective_address rax=0x0
[  24] 0x1822f6484: and eax, esi                                     ; bit_mask rax=0x10000040
[  25] 0x1822f6486: mov rdx, rcx                                     ; mov rax=0x40
[  26] 0x1822f6489: mov r8, rcx                                      ; mov rax=0x40
[  27] 0x1822f648c: mov qword ptr [rbp - 0x68], rcx                  ; mov rax=0x40
[  28] 0x1822f6490: shr rdx, 0x18                                    ; shift_mix rax=0x40
[  29] 0x1822f6494: mov ecx, edx                                     ; mov rax=0x40
[  30] 0x1822f6496: mov qword ptr [rbp - 0x160], rdx                 ; mov rax=0x40
[  31] 0x1822f649d: and ecx, esi                                     ; bit_mask rax=0x40
[  32] 0x1822f649f: mov dword ptr [rbp - 0xd8], ecx                  ; mov rax=0x40
[  33] 0x1822f64a5: xor ecx, ecx                                     ; xor_mix rax=0x40
[  34] 0x1822f64a7: cmp eax, 0x40                                    ; compare rax=0x40
[  35] 0x1822f64aa: setb cl                                          ; set_flag_byte rax=0x40
[  36] 0x1822f64ad: add edx, ecx                                     ; add_arith rax=0x40
[  37] 0x1822f64af: mov rsi, rdx                                     ; mov rax=0x40
[  38] 0x1822f64b2: shl rsi, 0x18                                    ; shift_mix rax=0x40
[  39] 0x1822f64b6: or rax, rsi                                      ; bit_combine rax=0x40
[  40] 0x1822f64b9: mov rsi, r8                                      ; mov rax=0x10000040
... +460
```
