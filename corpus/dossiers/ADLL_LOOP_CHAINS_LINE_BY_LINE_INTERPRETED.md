# adll — 2 loop-dominated chains line-by-line narrated


## Chain 1: `0x18221dd93` (loop-dominated, seed=0x799a8bbdb690a026)

`[  1] 0x182255d41: mov rax, qword ptr [r12]`
> LOAD VIP into rax (rax = 0x0)

`[  2] 0x182255d45: movabs rcx, 0xc41349d50796428d`
> LOAD 0xc41349d50796428d into rcx (K1 — VIP advancement)

`[  3] 0x182255d4f: add rcx, rax`
> ADD — rcx, rax

`[  4] 0x182255d52: mov qword ptr [r12], rcx`
> MOV — qword ptr [r12], rcx

`[  5] 0x182255d56: movabs rdx, 0xc3f139d6075e9181`
> LOAD 0xc3f139d6075e9181 into rdx (K2 — operand mixing)

`[  6] 0x182255d60: mov qword ptr [r12 + 0x198], rdx`
> MOV — qword ptr [r12 + 0x198], rdx

`[  7] 0x182255d68: movabs rdx, 0x7e18130df8a70b05`
> LOAD 0x7e18130df8a70b05 into rdx (K2 — operand mixing)

`[  8] 0x182255d72: mov qword ptr [r12 + 0x1a0], rdx`
> MOV — qword ptr [r12 + 0x1a0], rdx

`[  9] 0x182255d7a: movabs rdx, 0xb9693a22211220f6`
> LOAD 0xb9693a22211220f6 into rdx (K2 — operand mixing)

`[ 10] 0x182255d84: mov qword ptr [r12 + 0x1a8], rdx`
> MOV — qword ptr [r12 + 0x1a8], rdx

`[ 11] 0x182255d8c: movabs rdx, 0x6e4fd943ec3d9f7b`
> LOAD 0x6e4fd943ec3d9f7b into rdx (K2 — operand mixing)

`[ 12] 0x182255d96: add rdx, rax`
> ADD — rdx, rax

`[ 13] 0x182255d99: mov qword ptr [r12 + 0x1b0], rdx`
> MOV — qword ptr [r12 + 0x1b0], rdx

`[ 14] 0x182255da1: add rcx, qword ptr [r12 + 0x190]`
> ADD — rcx, qword ptr [r12 + 0x190]

`[ 15] 0x182255da9: movabs rax, 0xc2522a6d43fb3097`
> LOAD 0xc2522a6d43fb3097 into rax (K3 — jump delta)

`[ 16] 0x182255db3: add rax, rcx`
> ADD — rax, rcx

`[ 17] 0x182255db6: jmp rax`
> JMP to 0xc2522a6d43fb3097

`[ 18] 0x18221d087: jmp 0x182251bc0`
> JMP — 0x182251bc0

`[ 19] 0x182251bc0: push rbp`
> PUSH — rbp

`[ 20] 0x182251bc1: mov rbp, rsp`
> MOV — rbp, rsp

`[ 21] 0x182251bc4: sub rsp, 0x180`
> SUB — rsp, 0x180

`[ 22] 0x182251bcb: mov rdx, qword ptr [r12 + 8]`
> MOV — rdx, qword ptr [r12 + 8]

`[ 23] 0x182251bd0: mov qword ptr [rbp - 0x30], rdx`
> MOV — qword ptr [rbp - 0x30], rdx

`[ 24] 0x182251bd4: mov rcx, qword ptr [r12 + 0x1a8]`
> MOV — rcx, qword ptr [r12 + 0x1a8]

`[ 25] 0x182251bdc: mov rbx, qword ptr [r12 + 0x1b0]`
> MOV — rbx, qword ptr [r12 + 0x1b0]

`[ 26] 0x182251be4: movabs rax, 0xddc457fb58c9fbd2`
> LOAD 0xddc457fb58c9fbd2 into rax

`[ 27] 0x182251bee: cmp rbx, rax`
> CMP — rbx, rax

`[ 28] 0x182251bf1: setb byte ptr [rbp - 2]`
> SETB — byte ptr [rbp - 2]

`[ 29] 0x182251bf5: movabs rax, 0xddc457fb58c9fbd1`
> LOAD 0xddc457fb58c9fbd1 into rax

`[ 30] 0x182251bff: xor r14d, r14d`
> XOR mix — r14d, r14d (hash avalanche)

`[ 31] 0x182251c02: cmp rbx, rax`
> CMP — rbx, rax

`[ 32] 0x182251c05: mov qword ptr [rbp - 0x68], rbx`
> MOV — qword ptr [rbp - 0x68], rbx

`[ 33] 0x182251c09: seta r14b`
> SETA — r14b

`[ 34] 0x182251c0d: lea r8, [rbp - 0xd0]`
> LEA — r8, [rbp - 0xd0]

`[ 35] 0x182251c14: sub rdx, r8`
> SUB — rdx, r8

`[ 36] 0x182251c17: movabs rsi, 0xedaba332ca375b63`
> LOAD 0xedaba332ca375b63 into rsi

`[ 37] 0x182251c21: mov rax, rcx`
> MOV — rax, rcx

`[ 38] 0x182251c24: mov rdi, rcx`
> MOV — rdi, rcx

`[ 39] 0x182251c27: xor rdi, rsi`
> XOR mix — rdi, rsi (hash avalanche)

`[ 40] 0x182251c2a: imul rdi, rsi`
> MULTIPLY — rdi, rsi (hash step)

`[ 41] 0x182251c2e: mov rcx, rdi`
> MOV — rcx, rdi

`[ 42] 0x182251c31: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[ 43] 0x182251c35: mov r9, rdi`
> MOV — r9, rdi

`[ 44] 0x182251c38: shr r9, 0x20`
> SHIFT — r9, 0x20

`[ 45] 0x182251c3c: shr r9, cl`
> SHIFT — r9, cl

`[ 46] 0x182251c3f: xor r9, rdi`
> XOR mix — r9, rdi (hash avalanche)

`[ 47] 0x182251c42: mov r11, r9`
> MOV — r11, r9

`[ 48] 0x182251c45: movabs rdi, 0x469a35312d53b639`
> LOAD 0x469a35312d53b639 into rdi

`[ 49] 0x182251c4f: mov r9, rax`
> MOV — r9, rax

`[ 50] 0x182251c52: xor r9, rdi`
> XOR mix — r9, rdi (hash avalanche)


## Chain 2: `0x182224716` (loop-dominated, seed=0x6dfb7d80a17ff005)

`[  1] 0x1822daf50: mov rax, qword ptr [r12]`
> LOAD VIP into rax (rax = 0x0)

`[  2] 0x1822daf54: movabs rcx, 0x287067a6b7f3304c`
> LOAD 0x287067a6b7f3304c into rcx (K1 — VIP advancement)

`[  3] 0x1822daf5e: add rcx, rax`
> ADD — rcx, rax

`[  4] 0x1822daf61: mov qword ptr [r12], rcx`
> MOV — qword ptr [r12], rcx

`[  5] 0x1822daf65: movabs rdx, 0xcb22c588bd8a5026`
> LOAD 0xcb22c588bd8a5026 into rdx (K2 — operand mixing)

`[  6] 0x1822daf6f: add rdx, rax`
> ADD — rdx, rax

`[  7] 0x1822daf72: mov qword ptr [r12 + 0x198], rdx`
> MOV — qword ptr [r12 + 0x198], rdx

`[  8] 0x1822daf7a: add rcx, qword ptr [r12 + 0x190]`
> ADD — rcx, qword ptr [r12 + 0x190]

`[  9] 0x1822daf82: movabs rax, 0x69941ad8a8af78b3`
> LOAD 0x69941ad8a8af78b3 into rax (K3 — jump delta)

`[ 10] 0x1822daf8c: add rax, rcx`
> ADD — rax, rcx

`[ 11] 0x1822daf8f: jmp rax`
> JMP to 0x69941ad8a8af78b3

`[ 12] 0x182225641: jmp 0x1822f6453`
> JMP — 0x1822f6453

`[ 13] 0x1822f6453: push rbp`
> PUSH — rbp

`[ 14] 0x1822f6454: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1822f6457: sub rsp, 0x260`
> SUB — rsp, 0x260

`[ 16] 0x1822f645e: mov rcx, qword ptr [r12 + 8]`
> MOV — rcx, qword ptr [r12 + 8]

`[ 17] 0x1822f6463: mov rdi, qword ptr [r12 + 0x188]`
> MOV — rdi, qword ptr [r12 + 0x188]

`[ 18] 0x1822f646b: mov qword ptr [rbp - 0x238], rdi`
> MOV — qword ptr [rbp - 0x238], rdi

`[ 19] 0x1822f6472: mov esi, 0xffffff`
> MOV — esi, 0xffffff

`[ 20] 0x1822f6477: mov eax, ecx`
> MOV — eax, ecx

`[ 21] 0x1822f6479: and eax, esi`
> AND — eax, esi

`[ 22] 0x1822f647b: mov dword ptr [rbp - 0xd4], eax`
> MOV — dword ptr [rbp - 0xd4], eax

`[ 23] 0x1822f6481: lea eax, [rcx + 0x40]`
> LEA — eax, [rcx + 0x40]

`[ 24] 0x1822f6484: and eax, esi`
> AND — eax, esi

`[ 25] 0x1822f6486: mov rdx, rcx`
> MOV — rdx, rcx

`[ 26] 0x1822f6489: mov r8, rcx`
> MOV — r8, rcx

`[ 27] 0x1822f648c: mov qword ptr [rbp - 0x68], rcx`
> MOV — qword ptr [rbp - 0x68], rcx

`[ 28] 0x1822f6490: shr rdx, 0x18`
> SHIFT — rdx, 0x18

`[ 29] 0x1822f6494: mov ecx, edx`
> MOV — ecx, edx

`[ 30] 0x1822f6496: mov qword ptr [rbp - 0x160], rdx`
> MOV — qword ptr [rbp - 0x160], rdx

`[ 31] 0x1822f649d: and ecx, esi`
> AND — ecx, esi

`[ 32] 0x1822f649f: mov dword ptr [rbp - 0xd8], ecx`
> MOV — dword ptr [rbp - 0xd8], ecx

`[ 33] 0x1822f64a5: xor ecx, ecx`
> XOR mix — ecx, ecx (hash avalanche)

`[ 34] 0x1822f64a7: cmp eax, 0x40`
> CMP — eax, 0x40

`[ 35] 0x1822f64aa: setb cl`
> SETB — cl

`[ 36] 0x1822f64ad: add edx, ecx`
> ADD — edx, ecx

`[ 37] 0x1822f64af: mov rsi, rdx`
> MOV — rsi, rdx

`[ 38] 0x1822f64b2: shl rsi, 0x18`
> SHIFT — rsi, 0x18

`[ 39] 0x1822f64b6: or rax, rsi`
> OR — rax, rsi

`[ 40] 0x1822f64b9: mov rsi, r8`
> MOV — rsi, r8

`[ 41] 0x1822f64bc: shr rsi, 0x30`
> SHIFT — rsi, 0x30

`[ 42] 0x1822f64c0: mov r8, rsi`
> MOV — r8, rsi

`[ 43] 0x1822f64c3: mov qword ptr [rbp - 0x1b0], rsi`
> MOV — qword ptr [rbp - 0x1b0], rsi

`[ 44] 0x1822f64ca: xor esi, esi`
> XOR mix — esi, esi (hash avalanche)

`[ 45] 0x1822f64cc: test edx, 0xffffff`
> TEST — edx, 0xffffff

`[ 46] 0x1822f64d2: sete sil`
> SETE — sil

`[ 47] 0x1822f64d6: and esi, ecx`
> AND — esi, ecx

`[ 48] 0x1822f64d8: add esi, r8d`
> ADD — esi, r8d

`[ 49] 0x1822f64db: shl rsi, 0x30`
> SHIFT — rsi, 0x30

`[ 50] 0x1822f64df: movabs rcx, 0xffffffffffff`
> LOAD 0xffffffffffff into rcx

