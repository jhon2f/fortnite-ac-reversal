# EAC driver — 200 chains line-by-line interpreted

Each instruction annotated with its role in the chain's computation.


## Chain 1: `0x14041bf98` (seed=0x950cd9e11932a8f7)

`[  1] 0x140095216: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14009521a: movabs rcx, 0x2eb3b2116251a925`
> LOAD 64-bit constant 0x2eb3b2116251a925 into rcx (K1 — VIP advancement constant)

`[  3] 0x140095224: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140095227: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14009522b: movabs rdx, 0xb5896bbcc8601a50`
> LOAD 64-bit constant 0xb5896bbcc8601a50 into rdx (K2 — operand mixing constant)

`[  6] 0x140095235: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140095238: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140095240: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140095248: movabs rax, 0x3c3f740d84bcab4b`
> LOAD 64-bit constant 0x3c3f740d84bcab4b into rax (K3 — next-handler jump delta)

`[ 10] 0x140095252: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140095255: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x3c3f740d84bcab4b (handler transition)

`[ 12] 0x140413b2a: jmp 0x1416d8e21`
> JMP — 0x1416d8e21

`[ 13] 0x1416d8e21: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1416d8e22: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1416d8e25: sub rsp, 0x28`
> SUBTRACT — rsp, 0x28

`[ 16] 0x1416d8e29: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140413b2a)

`[ 17] 0x1416d8e2d: mov qword ptr [rbp - 8], rax`
> MOV — qword ptr [rbp - 8], rax

`[ 18] 0x1416d8e31: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1416d8e36: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 20] 0x1416d8e3a: mov rdi, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into rdi

`[ 21] 0x1416d8e3f: mov rax, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rax (dispatcher base — adds base to compute next-handler address)

`[ 22] 0x1416d8e47: mov qword ptr [rbp - 0x20], rax`
> MOV — qword ptr [rbp - 0x20], rax

`[ 23] 0x1416d8e4b: mov rax, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rax

`[ 24] 0x1416d8e53: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 25] 0x1416d8e5b: movabs rcx, 0x81a7c847d955204b`
> LOAD 64-bit constant 0x81a7c847d955204b into rcx

`[ 26] 0x1416d8e65: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 27] 0x1416d8e68: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 28] 0x1416d8e6b: seta r11b`
> SET FLAG BYTE — r11b

`[ 29] 0x1416d8e6f: mov rcx, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rcx

`[ 30] 0x1416d8e77: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx

`[ 31] 0x1416d8e7b: lea rcx, [rbp - 0x28]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x28]

`[ 32] 0x1416d8e7f: mov r9, rcx`
> MOV — r9, rcx

`[ 33] 0x1416d8e82: sub r9, rax`
> SUBTRACT — r9, rax

`[ 34] 0x1416d8e85: movabs r14, 0x9d76b116694fefb7`
> LOAD 64-bit constant 0x9d76b116694fefb7 into r14

`[ 35] 0x1416d8e8f: xor r14, r8`
> XOR MIX — r14, r8 (hash avalanche step)

`[ 36] 0x1416d8e92: add r14, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — r14, qword ptr [r12 + 0xa8] (accumulator update)

`[ 37] 0x1416d8e9a: imul r9, r11`
> MULTIPLY — r9, r11 (hash mixing step; produces avalanche)

`[ 38] 0x1416d8e9e: mov rdx, qword ptr [r9 + rax]`
> MOV — rdx, qword ptr [r9 + rax]

`[ 39] 0x1416d8ea2: sub rcx, r14`
> SUBTRACT — rcx, r14

`[ 40] 0x1416d8ea5: movabs rax, 0xd7e0f48b88dd2ce8`
> LOAD 64-bit constant 0xd7e0f48b88dd2ce8 into rax

`[ 41] 0x1416d8eaf: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 42] 0x1416d8eb2: imul rax, r11`
> MULTIPLY — rax, r11 (hash mixing step; produces avalanche)

`[ 43] 0x1416d8eb6: add rax, r14`
> ARITHMETIC ADD — rax, r14 (accumulator update)

`[ 44] 0x1416d8eb9: movabs r14, 0xdcd751dda3b64ea9`
> LOAD 64-bit constant 0xdcd751dda3b64ea9 into r14

`[ 45] 0x1416d8ec3: mov r15, rdx`
> MOV — r15, rdx

`[ 46] 0x1416d8ec6: xor r15, r14`
> XOR MIX — r15, r14 (hash avalanche step)

`[ 47] 0x1416d8ec9: imul r15, r14`
> MULTIPLY — r15, r14 (hash mixing step; produces avalanche)

`[ 48] 0x1416d8ecd: mov rcx, r15`
> MOV — rcx, r15

`[ 49] 0x1416d8ed0: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 50] 0x1416d8ed4: mov r9, r15`
> MOV — r9, r15


## Chain 2: `0x1403b1abb` (seed=0x7415d670b07a25db)

`[  1] 0x140012e45: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140012e49: movabs rcx, 0x4fe932bac6f0dede`
> LOAD 64-bit constant 0x4fe932bac6f0dede into rcx (K1 — VIP advancement constant)

`[  3] 0x140012e53: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140012e56: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140012e5a: movabs rdx, 0x219ebaba8cb60401`
> LOAD 64-bit constant 0x219ebaba8cb60401 into rdx (K2 — operand mixing constant)

`[  6] 0x140012e64: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x140012e6c: movabs rdx, 0xda8498af45fcac10`
> LOAD 64-bit constant 0xda8498af45fcac10 into rdx (K2 — operand mixing constant)

`[  8] 0x140012e76: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x140012e79: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x140012e81: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x140012e89: movabs rax, 0x3c00f6d488d8640f`
> LOAD 64-bit constant 0x3c00f6d488d8640f into rax (K3 — next-handler jump delta)

`[ 12] 0x140012e93: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x140012e96: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x3c00f6d488d8640f (handler transition)

`[ 14] 0x14043a68b: jmp 0x141ca0876`
> JMP — 0x141ca0876

`[ 15] 0x141ca0876: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141ca0877: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141ca087a: sub rsp, 0x28`
> SUBTRACT — rsp, 0x28

`[ 18] 0x141ca087e: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9

`[ 19] 0x141ca0886: mov rdi, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into rdi

`[ 20] 0x141ca088e: mov r10, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r10

`[ 21] 0x141ca0896: movabs rax, 0xb955edd5d2871c7c`
> LOAD 64-bit constant 0xb955edd5d2871c7c into rax

`[ 22] 0x141ca08a0: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 23] 0x141ca08a3: movabs rcx, 0x7e222941ec1e794f`
> LOAD 64-bit constant 0x7e222941ec1e794f into rcx

`[ 24] 0x141ca08ad: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 25] 0x141ca08b0: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 26] 0x141ca08b3: seta r11b`
> SET FLAG BYTE — r11b

`[ 27] 0x141ca08b7: mov r8, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into r8

`[ 28] 0x141ca08bf: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 29] 0x141ca08c7: lea rcx, [rbp - 0x28]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x28]

`[ 30] 0x141ca08cb: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 31] 0x141ca08ce: movabs rsi, 0xf7cf82ca24f1cd8f`
> LOAD 64-bit constant 0xf7cf82ca24f1cd8f into rsi

`[ 32] 0x141ca08d8: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 33] 0x141ca08db: imul rsi, r11`
> MULTIPLY — rsi, r11 (hash mixing step; produces avalanche)

`[ 34] 0x141ca08df: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 35] 0x141ca08e2: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 36] 0x141ca08e6: movabs rax, 0x7ffffffff`
> LOAD 64-bit constant 0x7ffffffff into rax

`[ 37] 0x141ca08f0: mov qword ptr [rbp - 0x18], r9`
> MOV — qword ptr [rbp - 0x18], r9

`[ 38] 0x141ca08f4: mov rcx, r9`
> MOV — rcx, r9

`[ 39] 0x141ca08f7: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 40] 0x141ca08fa: and rax, rdi`
> BITWISE AND — rax, rdi

`[ 41] 0x141ca08fd: mul rcx`
> MUL — rcx

`[ 42] 0x141ca0900: mov rcx, r9`
> MOV — rcx, r9

`[ 43] 0x141ca0903: shr rcx, 0x23`
> BIT SHIFT — rcx, 0x23 (hash avalanche step)

`[ 44] 0x141ca0907: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 45] 0x141ca090b: shr rdi, 0x23`
> BIT SHIFT — rdi, 0x23 (hash avalanche step)

`[ 46] 0x141ca090f: imul rdi, r9`
> MULTIPLY — rdi, r9 (hash mixing step; produces avalanche)

`[ 47] 0x141ca0913: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 48] 0x141ca0916: mov rcx, rdi`
> MOV — rcx, rdi

`[ 49] 0x141ca0919: shl rcx, 0x23`
> BIT SHIFT — rcx, 0x23 (hash avalanche step)

`[ 50] 0x141ca091d: shr rdi, 0x1d`
> BIT SHIFT — rdi, 0x1d (hash avalanche step)


## Chain 3: `0x1403b9904` (seed=0x293db6e53c0aac2)

`[  1] 0x140089a99: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140089a9d: movabs rcx, 0x9e2191ff7fe5408f`
> LOAD 64-bit constant 0x9e2191ff7fe5408f into rcx (K1 — VIP advancement constant)

`[  3] 0x140089aa7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140089aaa: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140089aae: movabs rdx, 0x7ba81c07d4315705`
> LOAD 64-bit constant 0x7ba81c07d4315705 into rdx (K2 — operand mixing constant)

`[  6] 0x140089ab8: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x140089ac0: movabs rdx, 0xc6d8963a6014f855`
> LOAD 64-bit constant 0xc6d8963a6014f855 into rdx (K2 — operand mixing constant)

`[  8] 0x140089aca: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x140089acd: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x140089ad5: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x140089add: movabs rax, 0x5f4a92922c943642`
> LOAD 64-bit constant 0x5f4a92922c943642 into rax (K3 — next-handler jump delta)

`[ 12] 0x140089ae7: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x140089aea: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x5f4a92922c943642 (handler transition)

`[ 14] 0x1403a5f56: jmp 0x1400d2a6e`
> JMP — 0x1400d2a6e

`[ 15] 0x1400d2a6e: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1400d2a6f: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1400d2a72: sub rsp, 0x30`
> SUBTRACT — rsp, 0x30

`[ 18] 0x1400d2a76: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 19] 0x1400d2a7e: mov rdx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdx

`[ 20] 0x1400d2a86: mov r8, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r8

`[ 21] 0x1400d2a8e: movabs rcx, 0x9c78665cb79cf032`
> LOAD 64-bit constant 0x9c78665cb79cf032 into rcx

`[ 22] 0x1400d2a98: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 23] 0x1400d2a9b: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 24] 0x1400d2a9f: movabs rcx, 0x9c78665cb79cf031`
> LOAD 64-bit constant 0x9c78665cb79cf031 into rcx

`[ 25] 0x1400d2aa9: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 26] 0x1400d2aab: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 27] 0x1400d2aae: seta sil`
> SET FLAG BYTE — sil

`[ 28] 0x1400d2ab2: mov rdi, rsi`
> MOV — rdi, rsi

`[ 29] 0x1400d2ab5: movabs rcx, 0x2a95c01ca3ac68f0`
> LOAD 64-bit constant 0x2a95c01ca3ac68f0 into rcx

`[ 30] 0x1400d2abf: xor rcx, r8`
> XOR MIX — rcx, r8 (hash avalanche step)

`[ 31] 0x1400d2ac2: lea rsi, [rbp - 0x30]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x30]

`[ 32] 0x1400d2ac6: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 33] 0x1400d2ac9: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 34] 0x1400d2acc: movabs rcx, 0x1c064e4bef863421`
> LOAD 64-bit constant 0x1c064e4bef863421 into rcx

`[ 35] 0x1400d2ad6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 36] 0x1400d2ad9: mov r10, rcx`
> MOV — r10, rcx

`[ 37] 0x1400d2adc: mov eax, edx`
> MOV — eax, edx

`[ 38] 0x1400d2ade: mov r9, rdx`
> MOV — r9, rdx

`[ 39] 0x1400d2ae1: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[ 40] 0x1400d2ae5: mov edx, 0xa80fc54f`
> MOV — edx, 0xa80fc54f

`[ 41] 0x1400d2aea: lea rsi, [rdx - 0xcebb28d]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rdx - 0xcebb28d]

`[ 42] 0x1400d2af1: imul rsi, rax`
> MULTIPLY — rsi, rax (hash mixing step; produces avalanche)

`[ 43] 0x1400d2af5: mov ecx, r8d`
> MOV — ecx, r8d

`[ 44] 0x1400d2af8: mov qword ptr [rbp - 0x18], r8`
> MOV — qword ptr [rbp - 0x18], r8

`[ 45] 0x1400d2afc: xor cl, 0x7b`
> XOR MIX — cl, 0x7b (hash avalanche step)

`[ 46] 0x1400d2aff: add cl, 0xb4`
> ARITHMETIC ADD — cl, 0xb4 (accumulator update)

`[ 47] 0x1400d2b02: shl rsi, cl`
> BIT SHIFT — rsi, cl (hash avalanche step)

`[ 48] 0x1400d2b05: imul r10, rdi`
> MULTIPLY — r10, rdi (hash mixing step; produces avalanche)

`[ 49] 0x1400d2b09: mov qword ptr [rbp - 0x20], r10`
> MOV — qword ptr [rbp - 0x20], r10

`[ 50] 0x1400d2b0d: mov rbx, rdi`
> MOV — rbx, rdi


## Chain 4: `0x140396fbc` (seed=0x2bee9b5009adce3b)

`[  1] 0x141204feb: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141204fef: movabs rcx, 0x52a091de591dcbc1`
> LOAD 64-bit constant 0x52a091de591dcbc1 into rcx (K1 — VIP advancement constant)

`[  3] 0x141204ff9: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141204ffc: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141205000: movabs rdx, 0x54c9645c3eec7ed6`
> LOAD 64-bit constant 0x54c9645c3eec7ed6 into rdx (K2 — operand mixing constant)

`[  6] 0x14120500a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14120500d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141205015: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14120501d: movabs rax, 0x8170d2d19d6e7aaf`
> LOAD 64-bit constant 0x8170d2d19d6e7aaf into rax (K3 — next-handler jump delta)

`[ 10] 0x141205027: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14120502a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x8170d2d19d6e7aaf (handler transition)

`[ 12] 0x1403a526e: jmp 0x1400cefe3`
> JMP — 0x1400cefe3

`[ 13] 0x1400cefe3: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400cefe4: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400cefe7: sub rsp, 0x58`
> SUBTRACT — rsp, 0x58

`[ 16] 0x1400cefeb: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403a526e)

`[ 17] 0x1400cefef: mov qword ptr [rbp - 0x30], rax`
> MOV — qword ptr [rbp - 0x30], rax

`[ 18] 0x1400ceff3: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1400ceff8: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 20] 0x1400ceffc: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1400cf001: mov qword ptr [rbp - 0x50], rax`
> MOV — qword ptr [rbp - 0x50], rax

`[ 22] 0x1400cf005: mov rax, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rax

`[ 23] 0x1400cf00a: mov rsi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rsi

`[ 24] 0x1400cf012: mov qword ptr [rbp - 0x38], rsi`
> MOV — qword ptr [rbp - 0x38], rsi

`[ 25] 0x1400cf016: mov rcx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rcx (dispatcher base — adds base to compute next-handler address)

`[ 26] 0x1400cf01e: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 27] 0x1400cf022: mov rcx, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rcx

`[ 28] 0x1400cf02a: mov qword ptr [rbp - 0x40], rcx`
> MOV — qword ptr [rbp - 0x40], rcx

`[ 29] 0x1400cf02e: mov rbx, qword ptr [r12 + 0x170]`
> LOAD VM context[0x170] into rbx

`[ 30] 0x1400cf036: mov rdi, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdi

`[ 31] 0x1400cf03e: movabs rcx, 0x81350f209a974ca1`
> LOAD 64-bit constant 0x81350f209a974ca1 into rcx

`[ 32] 0x1400cf048: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 33] 0x1400cf04b: cmp rdi, rcx`
> COMPARE — rdi, rcx (condition flag setup)

`[ 34] 0x1400cf04e: seta r13b`
> SET FLAG BYTE — r13b

`[ 35] 0x1400cf052: lea rcx, [rbp - 0x58]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x58]

`[ 36] 0x1400cf056: mov rdx, rcx`
> MOV — rdx, rcx

`[ 37] 0x1400cf059: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 38] 0x1400cf05c: imul rdx, r13`
> MULTIPLY — rdx, r13 (hash mixing step; produces avalanche)

`[ 39] 0x1400cf060: mov rax, qword ptr [rdx + rax]`
> MOV — rax, qword ptr [rdx + rax]

`[ 40] 0x1400cf064: movabs rdx, 0xa71e8ff77cdd1b6e`
> LOAD 64-bit constant 0xa71e8ff77cdd1b6e into rdx

`[ 41] 0x1400cf06e: xor rdx, rdi`
> XOR MIX — rdx, rdi (hash avalanche step)

`[ 42] 0x1400cf071: mov r8, rdi`
> MOV — r8, rdi

`[ 43] 0x1400cf074: mov qword ptr [rbp - 8], rdi`
> MOV — qword ptr [rbp - 8], rdi

`[ 44] 0x1400cf078: add rdx, rsi`
> ARITHMETIC ADD — rdx, rsi (accumulator update)

`[ 45] 0x1400cf07b: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 46] 0x1400cf07e: movabs r9, 0x27a9705b34475677`
> LOAD 64-bit constant 0x27a9705b34475677 into r9

`[ 47] 0x1400cf088: add r9, rcx`
> ARITHMETIC ADD — r9, rcx (accumulator update)

`[ 48] 0x1400cf08b: imul r9, r13`
> MULTIPLY — r9, r13 (hash mixing step; produces avalanche)

`[ 49] 0x1400cf08f: add r9, rdx`
> ARITHMETIC ADD — r9, rdx (accumulator update)

`[ 50] 0x1400cf092: movabs rdx, 0xb72d125dcd33562f`
> LOAD 64-bit constant 0xb72d125dcd33562f into rdx


## Chain 5: `0x14047b6cc` (seed=0x34104828caff9709)

`[  1] 0x142ab0a36: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142ab0a3a: movabs rcx, 0xfecf0337be8d013d`
> LOAD 64-bit constant 0xfecf0337be8d013d into rcx (K1 — VIP advancement constant)

`[  3] 0x142ab0a44: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142ab0a47: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142ab0a4b: movabs rdx, 0x448d55dc7588a50d`
> LOAD 64-bit constant 0x448d55dc7588a50d into rdx (K2 — operand mixing constant)

`[  6] 0x142ab0a55: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x142ab0a5d: movabs rdx, 0x2444d09877c0e2c4`
> LOAD 64-bit constant 0x2444d09877c0e2c4 into rdx (K2 — operand mixing constant)

`[  8] 0x142ab0a67: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x142ab0a6a: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x142ab0a72: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x142ab0a7a: movabs rax, 0xcd20b49f76b88e76`
> LOAD 64-bit constant 0xcd20b49f76b88e76 into rax (K3 — next-handler jump delta)

`[ 12] 0x142ab0a84: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x142ab0a87: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xcd20b49f76b88e76 (handler transition)

`[ 14] 0x14045647f: jmp 0x142160e99`
> JMP — 0x142160e99

`[ 15] 0x142160e99: push rbp`
> PUSH to stack — rbp

`[ 16] 0x142160e9a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x142160e9d: sub rsp, 0x78`
> SUBTRACT — rsp, 0x78

`[ 18] 0x142160ea1: mov rdi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdi

`[ 19] 0x142160ea9: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 20] 0x142160eb1: mov qword ptr [rbp - 0x70], rsi`
> MOV — qword ptr [rbp - 0x70], rsi

`[ 21] 0x142160eb5: mov r9, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into r9

`[ 22] 0x142160ebd: mov r8, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r8

`[ 23] 0x142160ec5: movabs r10, 0xf204734477733a04`
> LOAD 64-bit constant 0xf204734477733a04 into r10

`[ 24] 0x142160ecf: xor r10, r8`
> XOR MIX — r10, r8 (hash avalanche step)

`[ 25] 0x142160ed2: movabs rax, 0xa6c42c865a5c646b`
> LOAD 64-bit constant 0xa6c42c865a5c646b into rax

`[ 26] 0x142160edc: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 27] 0x142160ede: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 28] 0x142160ee1: seta dl`
> SET FLAG BYTE — dl

`[ 29] 0x142160ee4: mov r11, rdx`
> MOV — r11, rdx

`[ 30] 0x142160ee7: lea rax, [rbp - 0x78]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x78]

`[ 31] 0x142160eeb: sub rax, rdi`
> SUBTRACT — rax, rdi

`[ 32] 0x142160eee: mov rcx, rax`
> MOV — rcx, rax

`[ 33] 0x142160ef1: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 34] 0x142160ef4: movabs rdx, 0xaa516b8535b343a1`
> LOAD 64-bit constant 0xaa516b8535b343a1 into rdx

`[ 35] 0x142160efe: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 36] 0x142160f01: imul rdx, r11`
> MULTIPLY — rdx, r11 (hash mixing step; produces avalanche)

`[ 37] 0x142160f05: add r10, rdi`
> ARITHMETIC ADD — r10, rdi (accumulator update)

`[ 38] 0x142160f08: mov qword ptr [rbp - 0x68], rdi`
> MOV — qword ptr [rbp - 0x68], rdi

`[ 39] 0x142160f0c: add r10, rdx`
> ARITHMETIC ADD — r10, rdx (accumulator update)

`[ 40] 0x142160f0f: movabs rdx, 0x989d14712dd6b576`
> LOAD 64-bit constant 0x989d14712dd6b576 into rdx

`[ 41] 0x142160f19: xor rdx, r8`
> XOR MIX — rdx, r8 (hash avalanche step)

`[ 42] 0x142160f1c: sub rax, rdx`
> SUBTRACT — rax, rdx

`[ 43] 0x142160f1f: movabs rcx, 0xc0c80cb06f16ccb3`
> LOAD 64-bit constant 0xc0c80cb06f16ccb3 into rcx

`[ 44] 0x142160f29: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 45] 0x142160f2c: imul rcx, r11`
> MULTIPLY — rcx, r11 (hash mixing step; produces avalanche)

`[ 46] 0x142160f30: mov r15, r11`
> MOV — r15, r11

`[ 47] 0x142160f33: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 48] 0x142160f36: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 49] 0x142160f39: mov qword ptr [rbp - 0x50], rdx`
> MOV — qword ptr [rbp - 0x50], rdx

`[ 50] 0x142160f3d: movabs rax, 0x6220ecdab3106641`
> LOAD 64-bit constant 0x6220ecdab3106641 into rax


## Chain 6: `0x1404748b6` (seed=0x1e59192763470193)

`[  1] 0x140fd9bca: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140fd9bce: movabs rcx, 0xd27807dcba24bd1`
> LOAD 64-bit constant 0xd27807dcba24bd1 into rcx (K1 — VIP advancement constant)

`[  3] 0x140fd9bd8: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140fd9bdb: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140fd9bdf: movabs rdx, 0xb82ff8d82f9cdab0`
> LOAD 64-bit constant 0xb82ff8d82f9cdab0 into rdx (K2 — operand mixing constant)

`[  6] 0x140fd9be9: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140fd9bec: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140fd9bf4: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140fd9bfc: movabs rax, 0xd47f665ad15c3813`
> LOAD 64-bit constant 0xd47f665ad15c3813 into rax (K3 — next-handler jump delta)

`[ 10] 0x140fd9c06: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140fd9c09: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd47f665ad15c3813 (handler transition)

`[ 12] 0x14045c33a: jmp 0x142246f7b`
> JMP — 0x142246f7b

`[ 13] 0x142246f7b: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142246f7c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142246f7f: sub rsp, 0x48`
> SUBTRACT — rsp, 0x48

`[ 16] 0x142246f83: mov rdx, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rdx

`[ 17] 0x142246f8b: mov rsi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rsi

`[ 18] 0x142246f93: mov qword ptr [rbp - 0x40], rsi`
> MOV — qword ptr [rbp - 0x40], rsi

`[ 19] 0x142246f97: mov r14, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r14

`[ 20] 0x142246f9f: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 21] 0x142246fa7: movabs rax, 0xcd4b142f05b106fd`
> LOAD 64-bit constant 0xcd4b142f05b106fd into rax

`[ 22] 0x142246fb1: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 23] 0x142246fb3: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 24] 0x142246fb6: seta cl`
> SET FLAG BYTE — cl

`[ 25] 0x142246fb9: mov r8, rcx`
> MOV — r8, rcx

`[ 26] 0x142246fbc: mov rcx, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rcx

`[ 27] 0x142246fc4: movabs rax, 0x57f7a208e82d97ff`
> LOAD 64-bit constant 0x57f7a208e82d97ff into rax

`[ 28] 0x142246fce: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 29] 0x142246fd1: mov qword ptr [rbp - 0x10], r11`
> MOV — qword ptr [rbp - 0x10], r11

`[ 30] 0x142246fd5: lea rdi, [rbp - 0x48]`
> COMPUTE EFFECTIVE ADDRESS — rdi, [rbp - 0x48]

`[ 31] 0x142246fd9: sub rsi, rdi`
> SUBTRACT — rsi, rdi

`[ 32] 0x142246fdc: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 33] 0x142246fdf: movabs rax, 0x7e814c088531b44c`
> LOAD 64-bit constant 0x7e814c088531b44c into rax

`[ 34] 0x142246fe9: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)

`[ 35] 0x142246fec: imul rax, r8`
> MULTIPLY — rax, r8 (hash mixing step; produces avalanche)

`[ 36] 0x142246ff0: mov qword ptr [rbp - 0x38], rax`
> MOV — qword ptr [rbp - 0x38], rax

`[ 37] 0x142246ff4: mov r13, r8`
> MOV — r13, r8

`[ 38] 0x142246ff7: movabs rsi, 0xfffffffff`
> LOAD 64-bit constant 0xfffffffff into rsi

`[ 39] 0x142247001: movabs rdi, 0x3ffffffff`
> LOAD 64-bit constant 0x3ffffffff into rdi

`[ 40] 0x14224700b: mov rax, r14`
> MOV — rax, r14

`[ 41] 0x14224700e: and rax, rdi`
> BITWISE AND — rax, rdi

`[ 42] 0x142247011: and rdi, rdx`
> BITWISE AND — rdi, rdx

`[ 43] 0x142247014: mov r8, r14`
> MOV — r8, r14

`[ 44] 0x142247017: shr r8, 0x22`
> BIT SHIFT — r8, 0x22 (hash avalanche step)

`[ 45] 0x14224701b: imul r8, rdx`
> MULTIPLY — r8, rdx (hash mixing step; produces avalanche)

`[ 46] 0x14224701f: shr rdx, 0x22`
> BIT SHIFT — rdx, 0x22 (hash avalanche step)

`[ 47] 0x142247023: imul rdx, r14`
> MULTIPLY — rdx, r14 (hash mixing step; produces avalanche)

`[ 48] 0x142247027: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 49] 0x14224702a: mov r9, rcx`
> MOV — r9, rcx

`[ 50] 0x14224702d: and r9, rsi`
> BITWISE AND — r9, rsi


## Chain 7: `0x14047e572` (seed=0x6b71d67e88cb2f7b)

`[  1] 0x14009bb48: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14009bb4c: movabs rcx, 0x8552b5ca2f4f4d80`
> LOAD 64-bit constant 0x8552b5ca2f4f4d80 into rcx (K1 — VIP advancement constant)

`[  3] 0x14009bb56: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14009bb59: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14009bb5d: movabs rdx, 0xdfdb993590169dea`
> LOAD 64-bit constant 0xdfdb993590169dea into rdx (K2 — operand mixing constant)

`[  6] 0x14009bb67: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14009bb6a: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14009bb72: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14009bb7a: movabs rax, 0xf3b73b7482acec3`
> LOAD 64-bit constant 0xf3b73b7482acec3 into rax (K3 — next-handler jump delta)

`[ 10] 0x14009bb84: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14009bb87: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf3b73b7482acec3 (handler transition)

`[ 12] 0x140458981: jmp 0x1421c0d76`
> JMP — 0x1421c0d76

`[ 13] 0x1421c0d76: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1421c0d77: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1421c0d7a: sub rsp, 0x40`
> SUBTRACT — rsp, 0x40

`[ 16] 0x1421c0d7e: mov r9, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r9

`[ 17] 0x1421c0d83: mov rsi, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rsi

`[ 18] 0x1421c0d8b: movabs rax, 0x790ecfb472153dda`
> LOAD 64-bit constant 0x790ecfb472153dda into rax

`[ 19] 0x1421c0d95: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 20] 0x1421c0d98: movabs rcx, 0x68d35522244d535f`
> LOAD 64-bit constant 0x68d35522244d535f into rcx

`[ 21] 0x1421c0da2: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 22] 0x1421c0da5: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 23] 0x1421c0da8: seta r10b`
> SET FLAG BYTE — r10b

`[ 24] 0x1421c0dac: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 25] 0x1421c0db4: mov rdx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdx (dispatcher base — adds base to compute next-handler address)

`[ 26] 0x1421c0dbc: mov qword ptr [rbp - 0x38], rdx`
> MOV — qword ptr [rbp - 0x38], rdx

`[ 27] 0x1421c0dc0: lea rcx, [rbp - 0x40]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x40]

`[ 28] 0x1421c0dc4: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 29] 0x1421c0dc7: movabs rdi, 0x3243a0006af4f0b7`
> LOAD 64-bit constant 0x3243a0006af4f0b7 into rdi

`[ 30] 0x1421c0dd1: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 31] 0x1421c0dd4: imul rdi, r10`
> MULTIPLY — rdi, r10 (hash mixing step; produces avalanche)

`[ 32] 0x1421c0dd8: add rdi, rax`
> ARITHMETIC ADD — rdi, rax (accumulator update)

`[ 33] 0x1421c0ddb: mov qword ptr [rbp - 0x30], rdi`
> MOV — qword ptr [rbp - 0x30], rdi

`[ 34] 0x1421c0ddf: movabs rax, 0x32bb82fa5f4a968b`
> LOAD 64-bit constant 0x32bb82fa5f4a968b into rax

`[ 35] 0x1421c0de9: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 36] 0x1421c0dec: mov rbx, rsi`
> MOV — rbx, rsi

`[ 37] 0x1421c0def: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 38] 0x1421c0df3: movabs rcx, 0x860912b1b855c74b`
> LOAD 64-bit constant 0x860912b1b855c74b into rcx

`[ 39] 0x1421c0dfd: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 40] 0x1421c0e00: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 41] 0x1421c0e03: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 42] 0x1421c0e07: movabs rdx, 0xdc5da62c6ed52ed7`
> LOAD 64-bit constant 0xdc5da62c6ed52ed7 into rdx

`[ 43] 0x1421c0e11: mov rsi, r9`
> MOV — rsi, r9

`[ 44] 0x1421c0e14: xor rsi, rdx`
> XOR MIX — rsi, rdx (hash avalanche step)

`[ 45] 0x1421c0e17: imul rsi, rdx`
> MULTIPLY — rsi, rdx (hash mixing step; produces avalanche)

`[ 46] 0x1421c0e1b: mov rcx, rsi`
> MOV — rcx, rsi

`[ 47] 0x1421c0e1e: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 48] 0x1421c0e22: mov r11, rsi`
> MOV — r11, rsi

`[ 49] 0x1421c0e25: shr r11, 0x20`
> BIT SHIFT — r11, 0x20 (hash avalanche step)

`[ 50] 0x1421c0e29: shr r11, cl`
> BIT SHIFT — r11, cl (hash avalanche step)


## Chain 8: `0x1403fba71` (seed=0x671d9742760d8f8a)

`[  1] 0x140133473: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140133477: movabs rcx, 0xb82dfdf3bb339a85`
> LOAD 64-bit constant 0xb82dfdf3bb339a85 into rcx (K1 — VIP advancement constant)

`[  3] 0x140133481: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140133484: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140133488: movabs rdx, 0x5ee90f00e716458d`
> LOAD 64-bit constant 0x5ee90f00e716458d into rdx (K2 — operand mixing constant)

`[  6] 0x140133492: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140133495: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14013349d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1401334a5: movabs rax, 0xe0b46ac9cefcf4ec`
> LOAD 64-bit constant 0xe0b46ac9cefcf4ec into rax (K3 — next-handler jump delta)

`[ 10] 0x1401334af: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1401334b2: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe0b46ac9cefcf4ec (handler transition)

`[ 12] 0x1403e5cbe: jmp 0x14104f6e8`
> JMP — 0x14104f6e8

`[ 13] 0x14104f6e8: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14104f6e9: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14104f6ec: sub rsp, 0x60`
> SUBTRACT — rsp, 0x60

`[ 16] 0x14104f6f0: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403e5cbe)

`[ 17] 0x14104f6f4: mov qword ptr [rbp - 0x40], rax`
> MOV — qword ptr [rbp - 0x40], rax

`[ 18] 0x14104f6f8: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x14104f6fd: mov qword ptr [rbp - 0x50], rax`
> MOV — qword ptr [rbp - 0x50], rax

`[ 20] 0x14104f701: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x14104f706: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 22] 0x14104f70a: mov rbx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rbx

`[ 23] 0x14104f70f: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 24] 0x14104f717: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 25] 0x14104f71b: mov rax, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rax

`[ 26] 0x14104f723: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 27] 0x14104f72b: movabs rsi, 0x1fffffffff`
> LOAD 64-bit constant 0x1fffffffff into rsi

`[ 28] 0x14104f735: mov rcx, rax`
> MOV — rcx, rax

`[ 29] 0x14104f738: and rcx, rsi`
> BITWISE AND — rcx, rsi

`[ 30] 0x14104f73b: lea rdx, [rax + 6]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rax + 6]

`[ 31] 0x14104f73f: and rdx, rsi`
> BITWISE AND — rdx, rsi

`[ 32] 0x14104f742: mov rsi, rax`
> MOV — rsi, rax

`[ 33] 0x14104f745: shr rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 34] 0x14104f749: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 35] 0x14104f74c: adc esi, 0`
> ADC — esi, 0

`[ 36] 0x14104f74f: shl rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 37] 0x14104f753: or rsi, rdx`
> BITWISE OR — rsi, rdx

`[ 38] 0x14104f756: movabs rcx, 0xe8b3f46097ca2387`
> LOAD 64-bit constant 0xe8b3f46097ca2387 into rcx

`[ 39] 0x14104f760: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 40] 0x14104f762: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 41] 0x14104f765: seta dl`
> SET FLAG BYTE — dl

`[ 42] 0x14104f768: lea rcx, [rbp - 0x60]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x60]

`[ 43] 0x14104f76c: mov rdi, rcx`
> MOV — rdi, rcx

`[ 44] 0x14104f76f: sub rdi, rsi`
> SUBTRACT — rdi, rsi

`[ 45] 0x14104f772: imul rdi, rdx`
> MULTIPLY — rdi, rdx (hash mixing step; produces avalanche)

`[ 46] 0x14104f776: mov r14, rdx`
> MOV — r14, rdx

`[ 47] 0x14104f779: mov qword ptr [rbp - 0x20], rdx`
> MOV — qword ptr [rbp - 0x20], rdx

`[ 48] 0x14104f77d: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 49] 0x14104f785: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 50] 0x14104f78d: mov qword ptr [rbp - 0x38], r10`
> MOV — qword ptr [rbp - 0x38], r10


## Chain 9: `0x14039e93a` (seed=0xf742ebf3ae305474)

`[  1] 0x1400f54b5: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400f54b9: movabs rcx, 0x5a5763bcfb89abd0`
> LOAD 64-bit constant 0x5a5763bcfb89abd0 into rcx (K1 — VIP advancement constant)

`[  3] 0x1400f54c3: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400f54c6: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400f54ca: movabs rdx, 0xf8f982d547d71403`
> LOAD 64-bit constant 0xf8f982d547d71403 into rdx (K2 — operand mixing constant)

`[  6] 0x1400f54d4: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1400f54d7: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1400f54df: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1400f54e7: movabs rax, 0xae65b04f567f480f`
> LOAD 64-bit constant 0xae65b04f567f480f into rax (K3 — next-handler jump delta)

`[ 10] 0x1400f54f1: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1400f54f4: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xae65b04f567f480f (handler transition)

`[ 12] 0x140398616: jmp 0x1400731e7`
> JMP — 0x1400731e7

`[ 13] 0x1400731e7: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400731e8: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400731eb: sub rsp, 0x78`
> SUBTRACT — rsp, 0x78

`[ 16] 0x1400731ef: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 17] 0x1400731f7: mov qword ptr [rbp - 0x68], rdx`
> MOV — qword ptr [rbp - 0x68], rdx

`[ 18] 0x1400731fb: mov r11, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r11

`[ 19] 0x140073203: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 20] 0x14007320b: movabs rax, 0x268874717ac96b90`
> LOAD 64-bit constant 0x268874717ac96b90 into rax

`[ 21] 0x140073215: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 22] 0x140073218: movabs rcx, 0xcce927d4da867f5d`
> LOAD 64-bit constant 0xcce927d4da867f5d into rcx

`[ 23] 0x140073222: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 24] 0x140073224: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 25] 0x140073227: seta sil`
> SET FLAG BYTE — sil

`[ 26] 0x14007322b: mov rdi, rsi`
> MOV — rdi, rsi

`[ 27] 0x14007322e: mov qword ptr [rbp - 8], rsi`
> MOV — qword ptr [rbp - 8], rsi

`[ 28] 0x140073232: mov rcx, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rcx

`[ 29] 0x14007323a: mov qword ptr [rbp - 0x70], rcx`
> MOV — qword ptr [rbp - 0x70], rcx

`[ 30] 0x14007323e: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 31] 0x140073241: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 32] 0x140073244: lea rcx, [rbp - 0x78]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x78]

`[ 33] 0x140073248: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 34] 0x14007324b: movabs r15, 0x782fdc0ebaa98e89`
> LOAD 64-bit constant 0x782fdc0ebaa98e89 into r15

`[ 35] 0x140073255: add r15, rcx`
> ARITHMETIC ADD — r15, rcx (accumulator update)

`[ 36] 0x140073258: movabs rdx, 0xd8b272927545988b`
> LOAD 64-bit constant 0xd8b272927545988b into rdx

`[ 37] 0x140073262: mov rsi, r11`
> MOV — rsi, r11

`[ 38] 0x140073265: xor rsi, rdx`
> XOR MIX — rsi, rdx (hash avalanche step)

`[ 39] 0x140073268: imul rsi, rdx`
> MULTIPLY — rsi, rdx (hash mixing step; produces avalanche)

`[ 40] 0x14007326c: mov rcx, rsi`
> MOV — rcx, rsi

`[ 41] 0x14007326f: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 42] 0x140073273: mov r14, rsi`
> MOV — r14, rsi

`[ 43] 0x140073276: shr r14, 0x20`
> BIT SHIFT — r14, 0x20 (hash avalanche step)

`[ 44] 0x14007327a: shr r14, cl`
> BIT SHIFT — r14, cl (hash avalanche step)

`[ 45] 0x14007327d: imul r15, rdi`
> MULTIPLY — r15, rdi (hash mixing step; produces avalanche)

`[ 46] 0x140073281: add r15, rax`
> ARITHMETIC ADD — r15, rax (accumulator update)

`[ 47] 0x140073284: xor r14, rsi`
> XOR MIX — r14, rsi (hash avalanche step)

`[ 48] 0x140073287: imul r14, rdx`
> MULTIPLY — r14, rdx (hash mixing step; produces avalanche)

`[ 49] 0x14007328b: movabs rdx, 0x62753b7555d88aa5`
> LOAD 64-bit constant 0x62753b7555d88aa5 into rdx

`[ 50] 0x140073295: mov rsi, r11`
> MOV — rsi, r11


## Chain 10: `0x1403c3922` (seed=0x3b879348f1d1ecad)

`[  1] 0x140110b0c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140110b10: movabs rcx, 0x4107637c7cc08e76`
> LOAD 64-bit constant 0x4107637c7cc08e76 into rcx (K1 — VIP advancement constant)

`[  3] 0x140110b1a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140110b1d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140110b21: movabs rdx, 0x6e19cad18254576c`
> LOAD 64-bit constant 0x6e19cad18254576c into rdx (K2 — operand mixing constant)

`[  6] 0x140110b2b: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140110b2e: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140110b36: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140110b3e: movabs rax, 0x8371093a91b706b5`
> LOAD 64-bit constant 0x8371093a91b706b5 into rax (K3 — next-handler jump delta)

`[ 10] 0x140110b48: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140110b4b: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x8371093a91b706b5 (handler transition)

`[ 12] 0x14049bf9b: jmp 0x142b91e72`
> JMP — 0x142b91e72

`[ 13] 0x142b91e72: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142b91e73: sub rsp, 0x40`
> SUBTRACT — rsp, 0x40

`[ 15] 0x142b91e77: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14049bf9b)

`[ 16] 0x142b91e7b: mov qword ptr [rsp + 0x18], rax`
> MOV — qword ptr [rsp + 0x18], rax

`[ 17] 0x142b91e80: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 18] 0x142b91e85: mov qword ptr [rsp + 8], rax`
> MOV — qword ptr [rsp + 8], rax

`[ 19] 0x142b91e8a: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 20] 0x142b91e8f: mov qword ptr [rsp + 0x20], rax`
> MOV — qword ptr [rsp + 0x20], rax

`[ 21] 0x142b91e94: mov r13, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into r13

`[ 22] 0x142b91e99: mov r15, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r15

`[ 23] 0x142b91ea1: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 24] 0x142b91ea9: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 25] 0x142b91eb1: mov qword ptr [rsp + 0x28], r8`
> MOV — qword ptr [rsp + 0x28], r8

`[ 26] 0x142b91eb6: mov rax, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rax

`[ 27] 0x142b91ebe: mov qword ptr [rsp + 0x38], rax`
> MOV — qword ptr [rsp + 0x38], rax

`[ 28] 0x142b91ec3: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 29] 0x142b91ecb: movabs rdx, 0x70b7420fb5808db3`
> LOAD 64-bit constant 0x70b7420fb5808db3 into rdx

`[ 30] 0x142b91ed5: xor rdx, r11`
> XOR MIX — rdx, r11 (hash avalanche step)

`[ 31] 0x142b91ed8: movabs rax, 0x9b2d90665046240d`
> LOAD 64-bit constant 0x9b2d90665046240d into rax

`[ 32] 0x142b91ee2: xor ebp, ebp`
> XOR MIX — ebp, ebp (hash avalanche step)

`[ 33] 0x142b91ee4: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 34] 0x142b91ee7: seta bpl`
> SET FLAG BYTE — bpl

`[ 35] 0x142b91eeb: mov rax, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rax

`[ 36] 0x142b91ef3: movabs rsi, 0x3fc70f72657ece6`
> LOAD 64-bit constant 0x3fc70f72657ece6 into rsi

`[ 37] 0x142b91efd: xor rsi, r11`
> XOR MIX — rsi, r11 (hash avalanche step)

`[ 38] 0x142b91f00: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 39] 0x142b91f03: movabs rdi, 0x7f1094c3b1e2227a`
> LOAD 64-bit constant 0x7f1094c3b1e2227a into rdi

`[ 40] 0x142b91f0d: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 41] 0x142b91f10: mov rsi, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rsi

`[ 42] 0x142b91f18: mov qword ptr [rsp + 0x10], rsi`
> MOV — qword ptr [rsp + 0x10], rsi

`[ 43] 0x142b91f1d: imul rdi, rbp`
> MULTIPLY — rdi, rbp (hash mixing step; produces avalanche)

`[ 44] 0x142b91f21: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 45] 0x142b91f24: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 46] 0x142b91f27: mov rsi, qword ptr [r12 + 0x170]`
> LOAD VM context[0x170] into rsi

`[ 47] 0x142b91f2f: mov qword ptr [rsp + 0x30], rsi`
> MOV — qword ptr [rsp + 0x30], rsi

`[ 48] 0x142b91f34: movabs rsi, 0xd6923c4efbac348e`
> LOAD 64-bit constant 0xd6923c4efbac348e into rsi

`[ 49] 0x142b91f3e: mov dl, byte ptr [rsi + rdx]`
> MOV — dl, byte ptr [rsi + rdx]

`[ 50] 0x142b91f41: mov byte ptr [rsp + 7], dl`
> MOV — byte ptr [rsp + 7], dl


## Chain 11: `0x1404693df` (seed=0xa64f2f5ebc4aa5f1)

`[  1] 0x1428194ae: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1428194b2: movabs rcx, 0xd63fc766b247d532`
> LOAD 64-bit constant 0xd63fc766b247d532 into rcx (K1 — VIP advancement constant)

`[  3] 0x1428194bc: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1428194bf: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1428194c3: movabs rdx, 0xb38b525ff588a0da`
> LOAD 64-bit constant 0xb38b525ff588a0da into rdx (K2 — operand mixing constant)

`[  6] 0x1428194cd: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1428194d0: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1428194d8: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1428194e0: movabs rax, 0x8371093a91b706b5`
> LOAD 64-bit constant 0x8371093a91b706b5 into rax (K3 — next-handler jump delta)

`[ 10] 0x1428194ea: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1428194ed: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x8371093a91b706b5 (handler transition)

`[ 12] 0x14049bf9b: jmp 0x142b91e72`
> JMP — 0x142b91e72

`[ 13] 0x142b91e72: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142b91e73: sub rsp, 0x40`
> SUBTRACT — rsp, 0x40

`[ 15] 0x142b91e77: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14049bf9b)

`[ 16] 0x142b91e7b: mov qword ptr [rsp + 0x18], rax`
> MOV — qword ptr [rsp + 0x18], rax

`[ 17] 0x142b91e80: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 18] 0x142b91e85: mov qword ptr [rsp + 8], rax`
> MOV — qword ptr [rsp + 8], rax

`[ 19] 0x142b91e8a: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 20] 0x142b91e8f: mov qword ptr [rsp + 0x20], rax`
> MOV — qword ptr [rsp + 0x20], rax

`[ 21] 0x142b91e94: mov r13, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into r13

`[ 22] 0x142b91e99: mov r15, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r15

`[ 23] 0x142b91ea1: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 24] 0x142b91ea9: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 25] 0x142b91eb1: mov qword ptr [rsp + 0x28], r8`
> MOV — qword ptr [rsp + 0x28], r8

`[ 26] 0x142b91eb6: mov rax, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rax

`[ 27] 0x142b91ebe: mov qword ptr [rsp + 0x38], rax`
> MOV — qword ptr [rsp + 0x38], rax

`[ 28] 0x142b91ec3: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 29] 0x142b91ecb: movabs rdx, 0x70b7420fb5808db3`
> LOAD 64-bit constant 0x70b7420fb5808db3 into rdx

`[ 30] 0x142b91ed5: xor rdx, r11`
> XOR MIX — rdx, r11 (hash avalanche step)

`[ 31] 0x142b91ed8: movabs rax, 0x9b2d90665046240d`
> LOAD 64-bit constant 0x9b2d90665046240d into rax

`[ 32] 0x142b91ee2: xor ebp, ebp`
> XOR MIX — ebp, ebp (hash avalanche step)

`[ 33] 0x142b91ee4: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 34] 0x142b91ee7: seta bpl`
> SET FLAG BYTE — bpl

`[ 35] 0x142b91eeb: mov rax, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rax

`[ 36] 0x142b91ef3: movabs rsi, 0x3fc70f72657ece6`
> LOAD 64-bit constant 0x3fc70f72657ece6 into rsi

`[ 37] 0x142b91efd: xor rsi, r11`
> XOR MIX — rsi, r11 (hash avalanche step)

`[ 38] 0x142b91f00: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 39] 0x142b91f03: movabs rdi, 0x7f1094c3b1e2227a`
> LOAD 64-bit constant 0x7f1094c3b1e2227a into rdi

`[ 40] 0x142b91f0d: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 41] 0x142b91f10: mov rsi, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rsi

`[ 42] 0x142b91f18: mov qword ptr [rsp + 0x10], rsi`
> MOV — qword ptr [rsp + 0x10], rsi

`[ 43] 0x142b91f1d: imul rdi, rbp`
> MULTIPLY — rdi, rbp (hash mixing step; produces avalanche)

`[ 44] 0x142b91f21: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 45] 0x142b91f24: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 46] 0x142b91f27: mov rsi, qword ptr [r12 + 0x170]`
> LOAD VM context[0x170] into rsi

`[ 47] 0x142b91f2f: mov qword ptr [rsp + 0x30], rsi`
> MOV — qword ptr [rsp + 0x30], rsi

`[ 48] 0x142b91f34: movabs rsi, 0xd6923c4efbac348e`
> LOAD 64-bit constant 0xd6923c4efbac348e into rsi

`[ 49] 0x142b91f3e: mov dl, byte ptr [rsi + rdx]`
> MOV — dl, byte ptr [rsi + rdx]

`[ 50] 0x142b91f41: mov byte ptr [rsp + 7], dl`
> MOV — byte ptr [rsp + 7], dl


## Chain 12: `0x1403c920b` (seed=0x87fc45e662e5ffd)

`[  1] 0x142474b37: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142474b3b: movabs rcx, 0x7b737cdc41f24a6d`
> LOAD 64-bit constant 0x7b737cdc41f24a6d into rcx (K1 — VIP advancement constant)

`[  3] 0x142474b45: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142474b48: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142474b4c: movabs rdx, 0xf29e8e464d815578`
> LOAD 64-bit constant 0xf29e8e464d815578 into rdx (K2 — operand mixing constant)

`[  6] 0x142474b56: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142474b59: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142474b61: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142474b69: movabs rax, 0x7c0cbec558268aa1`
> LOAD 64-bit constant 0x7c0cbec558268aa1 into rax (K3 — next-handler jump delta)

`[ 10] 0x142474b73: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142474b76: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x7c0cbec558268aa1 (handler transition)

`[ 12] 0x1404772ce: jmp 0x1426662d4`
> JMP — 0x1426662d4

`[ 13] 0x1426662d4: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1426662d5: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1426662d8: sub rsp, 0x68`
> SUBTRACT — rsp, 0x68

`[ 16] 0x1426662dc: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 17] 0x1426662e4: mov qword ptr [rbp - 8], rcx`
> MOV — qword ptr [rbp - 8], rcx

`[ 18] 0x1426662e8: mov r15, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r15 (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x1426662f0: mov r10, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r10

`[ 20] 0x1426662f8: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 21] 0x142666300: movabs rax, 0xf788c4504e9c44ad`
> LOAD 64-bit constant 0xf788c4504e9c44ad into rax

`[ 22] 0x14266630a: xor ebx, ebx`
> XOR MIX — ebx, ebx (hash avalanche step)

`[ 23] 0x14266630c: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 24] 0x14266630f: seta bl`
> SET FLAG BYTE — bl

`[ 25] 0x142666312: movabs rax, 0x85be4a297f2573a7`
> LOAD 64-bit constant 0x85be4a297f2573a7 into rax

`[ 26] 0x14266631c: xor rax, r9`
> XOR MIX — rax, r9 (hash avalanche step)

`[ 27] 0x14266631f: lea rsi, [rbp - 0x68]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x68]

`[ 28] 0x142666323: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 29] 0x142666326: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 30] 0x142666329: movabs rax, 0x815fe77233753936`
> LOAD 64-bit constant 0x815fe77233753936 into rax

`[ 31] 0x142666333: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 32] 0x142666336: mov r11, rax`
> MOV — r11, rax

`[ 33] 0x142666339: movabs rax, 0xd16b7d21b354c593`
> LOAD 64-bit constant 0xd16b7d21b354c593 into rax

`[ 34] 0x142666343: xor rax, r9`
> XOR MIX — rax, r9 (hash avalanche step)

`[ 35] 0x142666346: movabs rcx, 0xd58ad07aff213acb`
> LOAD 64-bit constant 0xd58ad07aff213acb into rcx

`[ 36] 0x142666350: add rcx, r15`
> ARITHMETIC ADD — rcx, r15 (accumulator update)

`[ 37] 0x142666353: mov qword ptr [rbp - 0x40], r15`
> MOV — qword ptr [rbp - 0x40], r15

`[ 38] 0x142666357: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 39] 0x14266635a: mov qword ptr [rbp - 0x60], rcx`
> MOV — qword ptr [rbp - 0x60], rcx

`[ 40] 0x14266635e: movabs rsi, 0x6895c59b175cc52d`
> LOAD 64-bit constant 0x6895c59b175cc52d into rsi

`[ 41] 0x142666368: mov rax, r10`
> MOV — rax, r10

`[ 42] 0x14266636b: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 43] 0x14266636e: imul rax, rsi`
> MULTIPLY — rax, rsi (hash mixing step; produces avalanche)

`[ 44] 0x142666372: mov rcx, rax`
> MOV — rcx, rax

`[ 45] 0x142666375: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 46] 0x142666379: mov rdx, rax`
> MOV — rdx, rax

`[ 47] 0x14266637c: shr rdx, 0x20`
> BIT SHIFT — rdx, 0x20 (hash avalanche step)

`[ 48] 0x142666380: shr rdx, cl`
> BIT SHIFT — rdx, cl (hash avalanche step)

`[ 49] 0x142666383: xor rdx, rax`
> XOR MIX — rdx, rax (hash avalanche step)

`[ 50] 0x142666386: movabs rdi, 0xe8993539ae2d6d23`
> LOAD 64-bit constant 0xe8993539ae2d6d23 into rdi


## Chain 13: `0x14045980b` (seed=0x3b59d8bb4f6237f9)

`[  1] 0x140095364: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140095368: movabs rcx, 0xc88c29412762a7bb`
> LOAD 64-bit constant 0xc88c29412762a7bb into rcx (K1 — VIP advancement constant)

`[  3] 0x140095372: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140095375: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140095379: movabs rdx, 0xc6b37530582a460`
> LOAD 64-bit constant 0xc6b37530582a460 into rdx (K2 — operand mixing constant)

`[  6] 0x140095383: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140095386: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14009538e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140095396: movabs rax, 0xfc19fe03897bfc23`
> LOAD 64-bit constant 0xfc19fe03897bfc23 into rax (K3 — next-handler jump delta)

`[ 10] 0x1400953a0: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1400953a3: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xfc19fe03897bfc23 (handler transition)

`[ 12] 0x14041199a: jmp 0x14169bd50`
> JMP — 0x14169bd50

`[ 13] 0x14169bd50: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14169bd51: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14169bd54: sub rsp, 0x70`
> SUBTRACT — rsp, 0x70

`[ 16] 0x14169bd58: mov rbx, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rbx

`[ 17] 0x14169bd60: mov rdx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdx (dispatcher base — adds base to compute next-handler address)

`[ 18] 0x14169bd68: mov qword ptr [rbp - 0x68], rdx`
> MOV — qword ptr [rbp - 0x68], rdx

`[ 19] 0x14169bd6c: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 20] 0x14169bd74: movabs rax, 0x65bbe21a7a666744`
> LOAD 64-bit constant 0x65bbe21a7a666744 into rax

`[ 21] 0x14169bd7e: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 22] 0x14169bd81: movabs rcx, 0x71e288700ad0ba81`
> LOAD 64-bit constant 0x71e288700ad0ba81 into rcx

`[ 23] 0x14169bd8b: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 24] 0x14169bd8e: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 25] 0x14169bd91: seta r10b`
> SET FLAG BYTE — r10b

`[ 26] 0x14169bd95: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 27] 0x14169bd9d: lea rcx, [rbp - 0x70]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x70]

`[ 28] 0x14169bda1: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 29] 0x14169bda4: movabs rsi, 0x227ef2142e82bb15`
> LOAD 64-bit constant 0x227ef2142e82bb15 into rsi

`[ 30] 0x14169bdae: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 31] 0x14169bdb1: imul rsi, r10`
> MULTIPLY — rsi, r10 (hash mixing step; produces avalanche)

`[ 32] 0x14169bdb5: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 33] 0x14169bdb8: mov qword ptr [rbp - 0x60], rsi`
> MOV — qword ptr [rbp - 0x60], rsi

`[ 34] 0x14169bdbc: movabs rax, 0xc83ee68af1ba0ba6`
> LOAD 64-bit constant 0xc83ee68af1ba0ba6 into rax

`[ 35] 0x14169bdc6: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 36] 0x14169bdc9: movabs rcx, 0x7004097b5aa86c28`
> LOAD 64-bit constant 0x7004097b5aa86c28 into rcx

`[ 37] 0x14169bdd3: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 38] 0x14169bdd6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 39] 0x14169bdd9: mov qword ptr [rbp - 0x58], rcx`
> MOV — qword ptr [rbp - 0x58], rcx

`[ 40] 0x14169bddd: movabs rax, 0x649736e532b96dcd`
> LOAD 64-bit constant 0x649736e532b96dcd into rax

`[ 41] 0x14169bde7: mov rsi, rbx`
> MOV — rsi, rbx

`[ 42] 0x14169bdea: xor rsi, rax`
> XOR MIX — rsi, rax (hash avalanche step)

`[ 43] 0x14169bded: imul rsi, rax`
> MULTIPLY — rsi, rax (hash mixing step; produces avalanche)

`[ 44] 0x14169bdf1: mov rcx, rsi`
> MOV — rcx, rsi

`[ 45] 0x14169bdf4: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 46] 0x14169bdf8: mov rdx, rsi`
> MOV — rdx, rsi

`[ 47] 0x14169bdfb: shr rdx, 0x20`
> BIT SHIFT — rdx, 0x20 (hash avalanche step)

`[ 48] 0x14169bdff: shr rdx, cl`
> BIT SHIFT — rdx, cl (hash avalanche step)

`[ 49] 0x14169be02: xor rdx, rsi`
> XOR MIX — rdx, rsi (hash avalanche step)

`[ 50] 0x14169be05: movabs rsi, 0xd1775d4b263554cd`
> LOAD 64-bit constant 0xd1775d4b263554cd into rsi


## Chain 14: `0x140428c16` (seed=0xbe88ef2ac44d10df)

`[  1] 0x141b3acd3: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141b3acd7: movabs rcx, 0x2cdf7bfa55f7b61c`
> LOAD 64-bit constant 0x2cdf7bfa55f7b61c into rcx (K1 — VIP advancement constant)

`[  3] 0x141b3ace1: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141b3ace4: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141b3ace8: movabs rdx, 0x3e5e2216df79d24b`
> LOAD 64-bit constant 0x3e5e2216df79d24b into rdx (K2 — operand mixing constant)

`[  6] 0x141b3acf2: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141b3acfa: movabs rdx, 0x2ffa8f2bcb62acb0`
> LOAD 64-bit constant 0x2ffa8f2bcb62acb0 into rdx (K2 — operand mixing constant)

`[  8] 0x141b3ad04: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141b3ad07: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x141b3ad0f: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141b3ad17: movabs rax, 0x149794dae5fbcb62`
> LOAD 64-bit constant 0x149794dae5fbcb62 into rax (K3 — next-handler jump delta)

`[ 12] 0x141b3ad21: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141b3ad24: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x149794dae5fbcb62 (handler transition)

`[ 14] 0x14040d020: jmp 0x1415b2cf9`
> JMP — 0x1415b2cf9

`[ 15] 0x1415b2cf9: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1415b2cfa: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1415b2cfd: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 18] 0x1415b2d04: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 19] 0x1415b2d0c: mov r10, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r10

`[ 20] 0x1415b2d14: mov rcx, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rcx

`[ 21] 0x1415b2d1c: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx

`[ 22] 0x1415b2d20: movabs rax, 0xcf46a32e1ded3a0c`
> LOAD 64-bit constant 0xcf46a32e1ded3a0c into rax

`[ 23] 0x1415b2d2a: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 24] 0x1415b2d2d: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 25] 0x1415b2d31: movabs rax, 0xcf46a32e1ded3a0b`
> LOAD 64-bit constant 0xcf46a32e1ded3a0b into rax

`[ 26] 0x1415b2d3b: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 27] 0x1415b2d3d: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 28] 0x1415b2d40: seta sil`
> SET FLAG BYTE — sil

`[ 29] 0x1415b2d44: mov qword ptr [rbp - 0x40], rsi`
> MOV — qword ptr [rbp - 0x40], rsi

`[ 30] 0x1415b2d48: movabs r11, 0xc6ce4f9bda45a2a5`
> LOAD 64-bit constant 0xc6ce4f9bda45a2a5 into r11

`[ 31] 0x1415b2d52: xor r11, rcx`
> XOR MIX — r11, rcx (hash avalanche step)

`[ 32] 0x1415b2d55: lea r8, [rbp - 0x88]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rbp - 0x88]

`[ 33] 0x1415b2d5c: sub r8, rdx`
> SUBTRACT — r8, rdx

`[ 34] 0x1415b2d5f: mov rcx, r8`
> MOV — rcx, r8

`[ 35] 0x1415b2d62: sub rcx, r11`
> SUBTRACT — rcx, r11

`[ 36] 0x1415b2d65: movabs rax, 0x284d31cd55ea1eee`
> LOAD 64-bit constant 0x284d31cd55ea1eee into rax

`[ 37] 0x1415b2d6f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 38] 0x1415b2d72: movabs rdi, 0x5a6eb358da98bb97`
> LOAD 64-bit constant 0x5a6eb358da98bb97 into rdi

`[ 39] 0x1415b2d7c: mov r9, r10`
> MOV — r9, r10

`[ 40] 0x1415b2d7f: xor r9, rdi`
> XOR MIX — r9, rdi (hash avalanche step)

`[ 41] 0x1415b2d82: imul r9, rdi`
> MULTIPLY — r9, rdi (hash mixing step; produces avalanche)

`[ 42] 0x1415b2d86: mov rcx, r9`
> MOV — rcx, r9

`[ 43] 0x1415b2d89: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 44] 0x1415b2d8d: mov rsi, r9`
> MOV — rsi, r9

`[ 45] 0x1415b2d90: shr rsi, 0x20`
> BIT SHIFT — rsi, 0x20 (hash avalanche step)

`[ 46] 0x1415b2d94: shr rsi, cl`
> BIT SHIFT — rsi, cl (hash avalanche step)

`[ 47] 0x1415b2d97: xor rsi, r9`
> XOR MIX — rsi, r9 (hash avalanche step)

`[ 48] 0x1415b2d9a: movabs rbx, 0x136d56a92926aa55`
> LOAD 64-bit constant 0x136d56a92926aa55 into rbx

`[ 49] 0x1415b2da4: mov r14, r10`
> MOV — r14, r10

`[ 50] 0x1415b2da7: xor r14, rbx`
> XOR MIX — r14, rbx (hash avalanche step)


## Chain 15: `0x1403eeef5` (seed=0xd789f33e88f8c5ac)

`[  1] 0x141244967: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14124496b: movabs rcx, 0xf367879b14903a79`
> LOAD 64-bit constant 0xf367879b14903a79 into rcx (K1 — VIP advancement constant)

`[  3] 0x141244975: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141244978: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14124497c: movabs rdx, 0x626eb6eb82fdd43f`
> LOAD 64-bit constant 0x626eb6eb82fdd43f into rdx (K2 — operand mixing constant)

`[  6] 0x141244986: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141244989: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141244991: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141244999: movabs rax, 0x350e852662bd1b26`
> LOAD 64-bit constant 0x350e852662bd1b26 into rax (K3 — next-handler jump delta)

`[ 10] 0x1412449a3: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1412449a6: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x350e852662bd1b26 (handler transition)

`[ 12] 0x14046590e: jmp 0x1423a7a83`
> JMP — 0x1423a7a83

`[ 13] 0x1423a7a83: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1423a7a84: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1423a7a87: sub rsp, 0x78`
> SUBTRACT — rsp, 0x78

`[ 16] 0x1423a7a8b: mov r11, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r11

`[ 17] 0x1423a7a93: mov r15, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r15

`[ 18] 0x1423a7a9b: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x1423a7aa3: mov qword ptr [rbp - 0x28], r8`
> MOV — qword ptr [rbp - 0x28], r8

`[ 20] 0x1423a7aa7: mov r14, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r14

`[ 21] 0x1423a7aaf: movabs rax, 0x64e0d4f358947cce`
> LOAD 64-bit constant 0x64e0d4f358947cce into rax

`[ 22] 0x1423a7ab9: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 23] 0x1423a7abc: setb dil`
> SET FLAG BYTE — dil

`[ 24] 0x1423a7ac0: movabs rax, 0x64e0d4f358947ccd`
> LOAD 64-bit constant 0x64e0d4f358947ccd into rax

`[ 25] 0x1423a7aca: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 26] 0x1423a7acc: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 27] 0x1423a7acf: seta cl`
> SET FLAG BYTE — cl

`[ 28] 0x1423a7ad2: mov rax, rcx`
> MOV — rax, rcx

`[ 29] 0x1423a7ad5: movabs rcx, 0x52566441484459b2`
> LOAD 64-bit constant 0x52566441484459b2 into rcx

`[ 30] 0x1423a7adf: xor rcx, r14`
> XOR MIX — rcx, r14 (hash avalanche step)

`[ 31] 0x1423a7ae2: lea rdx, [rbp - 0x70]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0x70]

`[ 32] 0x1423a7ae6: mov rsi, r15`
> MOV — rsi, r15

`[ 33] 0x1423a7ae9: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 34] 0x1423a7aec: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 35] 0x1423a7aef: movabs rdx, 0x125d229030f3e5db`
> LOAD 64-bit constant 0x125d229030f3e5db into rdx

`[ 36] 0x1423a7af9: add rdx, rsi`
> ARITHMETIC ADD — rdx, rsi (accumulator update)

`[ 37] 0x1423a7afc: movabs rcx, 0x40079a4f6ffc0328`
> LOAD 64-bit constant 0x40079a4f6ffc0328 into rcx

`[ 38] 0x1423a7b06: xor rcx, r14`
> XOR MIX — rcx, r14 (hash avalanche step)

`[ 39] 0x1423a7b09: movabs rsi, 0xcdc9e17793a84`
> LOAD 64-bit constant 0xcdc9e17793a84 into rsi

`[ 40] 0x1423a7b13: add rsi, r8`
> ARITHMETIC ADD — rsi, r8 (accumulator update)

`[ 41] 0x1423a7b16: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 42] 0x1423a7b19: movabs r9, 0x1d1658ad52d1dba3`
> LOAD 64-bit constant 0x1d1658ad52d1dba3 into r9

`[ 43] 0x1423a7b23: mov r10, r11`
> MOV — r10, r11

`[ 44] 0x1423a7b26: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)

`[ 45] 0x1423a7b29: imul r10, r9`
> MULTIPLY — r10, r9 (hash mixing step; produces avalanche)

`[ 46] 0x1423a7b2d: mov rcx, r10`
> MOV — rcx, r10

`[ 47] 0x1423a7b30: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 48] 0x1423a7b34: mov r8, r10`
> MOV — r8, r10

`[ 49] 0x1423a7b37: shr r8, 0x20`
> BIT SHIFT — r8, 0x20 (hash avalanche step)

`[ 50] 0x1423a7b3b: shr r8, cl`
> BIT SHIFT — r8, cl (hash avalanche step)


## Chain 16: `0x1403aa502` (seed=0xb4dbcc9e61f7fd01)

`[  1] 0x14153b5b0: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14153b5b4: movabs rcx, 0x52573914a3c19b2b`
> LOAD 64-bit constant 0x52573914a3c19b2b into rcx (K1 — VIP advancement constant)

`[  3] 0x14153b5be: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14153b5c1: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14153b5c5: movabs rdx, 0xd3fc52c34a77dbc2`
> LOAD 64-bit constant 0xd3fc52c34a77dbc2 into rdx (K2 — operand mixing constant)

`[  6] 0x14153b5cf: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14153b5d2: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14153b5da: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14153b5e2: movabs rax, 0xf8ccfa4cfa813069`
> LOAD 64-bit constant 0xf8ccfa4cfa813069 into rax (K3 — next-handler jump delta)

`[ 10] 0x14153b5ec: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14153b5ef: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf8ccfa4cfa813069 (handler transition)

`[ 12] 0x1403b0658: jmp 0x14011485c`
> JMP — 0x14011485c

`[ 13] 0x14011485c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14011485d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140114860: sub rsp, 0x78`
> SUBTRACT — rsp, 0x78

`[ 16] 0x140114864: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403b0658)

`[ 17] 0x140114868: mov qword ptr [rbp - 0x20], rax`
> MOV — qword ptr [rbp - 0x20], rax

`[ 18] 0x14011486c: mov r10, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r10

`[ 19] 0x140114874: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 20] 0x14011487c: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 21] 0x140114880: movabs rax, 0x618f8c5acbd520c3`
> LOAD 64-bit constant 0x618f8c5acbd520c3 into rax

`[ 22] 0x14011488a: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 23] 0x14011488d: movabs rcx, 0x9694d95642a18074`
> LOAD 64-bit constant 0x9694d95642a18074 into rcx

`[ 24] 0x140114897: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 25] 0x14011489a: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 26] 0x14011489e: movabs rcx, 0x9694d95642a18073`
> LOAD 64-bit constant 0x9694d95642a18073 into rcx

`[ 27] 0x1401148a8: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 28] 0x1401148ab: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 29] 0x1401148ae: seta r8b`
> SET FLAG BYTE — r8b

`[ 30] 0x1401148b2: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 31] 0x1401148ba: lea rcx, [rbp - 0x78]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x78]

`[ 32] 0x1401148be: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 33] 0x1401148c1: movabs r11, 0xe957933b67baf7f8`
> LOAD 64-bit constant 0xe957933b67baf7f8 into r11

`[ 34] 0x1401148cb: add r11, rcx`
> ARITHMETIC ADD — r11, rcx (accumulator update)

`[ 35] 0x1401148ce: imul r11, r8`
> MULTIPLY — r11, r8 (hash mixing step; produces avalanche)

`[ 36] 0x1401148d2: add r11, rax`
> ARITHMETIC ADD — r11, rax (accumulator update)

`[ 37] 0x1401148d5: movabs rcx, 0x7ffffffff`
> LOAD 64-bit constant 0x7ffffffff into rcx

`[ 38] 0x1401148df: and rcx, r10`
> BITWISE AND — rcx, r10

`[ 39] 0x1401148e2: mov rsi, r10`
> MOV — rsi, r10

`[ 40] 0x1401148e5: shr rsi, 0x23`
> BIT SHIFT — rsi, 0x23 (hash avalanche step)

`[ 41] 0x1401148e9: movabs rdx, 0x6e73d2b800000000`
> LOAD 64-bit constant 0x6e73d2b800000000 into rdx

`[ 42] 0x1401148f3: mov rax, rsi`
> MOV — rax, rsi

`[ 43] 0x1401148f6: mul rdx`
> MUL — rdx

`[ 44] 0x1401148f9: mov rdi, rax`
> MOV — rdi, rax

`[ 45] 0x1401148fc: lea rsi, [rsi + rsi*4]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rsi + rsi*4]

`[ 46] 0x140114900: add esi, edx`
> ARITHMETIC ADD — esi, edx (accumulator update)

`[ 47] 0x140114902: movabs rdx, 0x460c9508adce7a57`
> LOAD 64-bit constant 0x460c9508adce7a57 into rdx

`[ 48] 0x14011490c: mov rax, rcx`
> MOV — rax, rcx

`[ 49] 0x14011490f: mul rdx`
> MUL — rdx

`[ 50] 0x140114912: add rax, rdi`
> ARITHMETIC ADD — rax, rdi (accumulator update)


## Chain 17: `0x14041828f` (seed=0x493d13479b309ab8)

`[  1] 0x14192bc01: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14192bc05: movabs rcx, 0x26b293ca141f4590`
> LOAD 64-bit constant 0x26b293ca141f4590 into rcx (K1 — VIP advancement constant)

`[  3] 0x14192bc0f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14192bc12: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14192bc16: movabs rdx, 0xa5afca751723075`
> LOAD 64-bit constant 0xa5afca751723075 into rdx (K2 — operand mixing constant)

`[  6] 0x14192bc20: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14192bc23: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14192bc2b: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14192bc33: movabs rax, 0x901058ee50f2505b`
> LOAD 64-bit constant 0x901058ee50f2505b into rax (K3 — next-handler jump delta)

`[ 10] 0x14192bc3d: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14192bc40: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x901058ee50f2505b (handler transition)

`[ 12] 0x140426e66: jmp 0x1419981b1`
> JMP — 0x1419981b1

`[ 13] 0x1419981b1: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1419981b2: sub rsp, 0x70`
> SUBTRACT — rsp, 0x70

`[ 15] 0x1419981b6: mov r9, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into r9

`[ 16] 0x1419981bb: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 17] 0x1419981c3: mov qword ptr [rsp + 0x60], r8`
> MOV — qword ptr [rsp + 0x60], r8

`[ 18] 0x1419981c8: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 19] 0x1419981d0: movabs rax, 0x476f6c4067bf6d34`
> LOAD 64-bit constant 0x476f6c4067bf6d34 into rax

`[ 20] 0x1419981da: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 21] 0x1419981dd: movabs rcx, 0x724ac0335c19e630`
> LOAD 64-bit constant 0x724ac0335c19e630 into rcx

`[ 22] 0x1419981e7: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 23] 0x1419981ea: setb byte ptr [rsp + 7]`
> SET FLAG BYTE — byte ptr [rsp + 7]

`[ 24] 0x1419981ef: movabs rcx, 0x724ac0335c19e62f`
> LOAD 64-bit constant 0x724ac0335c19e62f into rcx

`[ 25] 0x1419981f9: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 26] 0x1419981fb: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 27] 0x1419981fe: seta sil`
> SET FLAG BYTE — sil

`[ 28] 0x141998202: mov rbx, rsi`
> MOV — rbx, rsi

`[ 29] 0x141998205: movabs rcx, 0x7b88a37f2bdcd9b8`
> LOAD 64-bit constant 0x7b88a37f2bdcd9b8 into rcx

`[ 30] 0x14199820f: inc rcx`
> INC — rcx

`[ 31] 0x141998212: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash mixing step; produces avalanche)

`[ 32] 0x141998216: lea rdx, [rcx + 8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rcx + 8]

`[ 33] 0x14199821a: shr rcx, 0x27`
> BIT SHIFT — rcx, 0x27 (hash avalanche step)

`[ 34] 0x14199821e: movabs rsi, 0x7fffffffff`
> LOAD 64-bit constant 0x7fffffffff into rsi

`[ 35] 0x141998228: and rsi, rdx`
> BITWISE AND — rsi, rdx

`[ 36] 0x14199822b: cmp rsi, 8`
> COMPARE — rsi, 8 (condition flag setup)

`[ 37] 0x14199822f: adc ecx, 0`
> ADC — ecx, 0

`[ 38] 0x141998232: mov rdi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdi (dispatcher base — adds base to compute next-handler address)

`[ 39] 0x14199823a: mov qword ptr [rsp + 0x68], rdi`
> MOV — qword ptr [rsp + 0x68], rdi

`[ 40] 0x14199823f: shl rcx, 0x27`
> BIT SHIFT — rcx, 0x27 (hash avalanche step)

`[ 41] 0x141998243: add rax, r8`
> ARITHMETIC ADD — rax, r8 (accumulator update)

`[ 42] 0x141998246: or rcx, rsi`
> BITWISE OR — rcx, rsi

`[ 43] 0x141998249: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 44] 0x14199824c: movabs r14, 0x14f763ae8b1da611`
> LOAD 64-bit constant 0x14f763ae8b1da611 into r14

`[ 45] 0x141998256: add r14, rcx`
> ARITHMETIC ADD — r14, rcx (accumulator update)

`[ 46] 0x141998259: imul r14, rbx`
> MULTIPLY — r14, rbx (hash mixing step; produces avalanche)

`[ 47] 0x14199825d: add r14, rax`
> ARITHMETIC ADD — r14, rax (accumulator update)

`[ 48] 0x141998260: movabs rax, 0x6574bcdd313f20b4`
> LOAD 64-bit constant 0x6574bcdd313f20b4 into rax

`[ 49] 0x14199826a: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 50] 0x14199826d: movabs rcx, 0x77aea1ae916efde1`
> LOAD 64-bit constant 0x77aea1ae916efde1 into rcx


## Chain 18: `0x14048823b` (seed=0x8f380a386166bc4c)

`[  1] 0x141a4d0b2: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141a4d0b6: movabs rcx, 0x9568c44cfd7eddf3`
> LOAD 64-bit constant 0x9568c44cfd7eddf3 into rcx (K1 — VIP advancement constant)

`[  3] 0x141a4d0c0: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141a4d0c3: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141a4d0c7: movabs rdx, 0x90a8881afb143119`
> LOAD 64-bit constant 0x90a8881afb143119 into rdx (K2 — operand mixing constant)

`[  6] 0x141a4d0d1: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141a4d0d4: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141a4d0dc: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141a4d0e4: movabs rax, 0xdb5f317aa1535696`
> LOAD 64-bit constant 0xdb5f317aa1535696 into rax (K3 — next-handler jump delta)

`[ 10] 0x141a4d0ee: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141a4d0f1: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xdb5f317aa1535696 (handler transition)

`[ 12] 0x140392e98: jmp 0x140039d70`
> JMP — 0x140039d70

`[ 13] 0x140039d70: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140039d71: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140039d74: sub rsp, 0x58`
> SUBTRACT — rsp, 0x58

`[ 16] 0x140039d78: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 17] 0x140039d80: mov qword ptr [rbp - 0x50], rdx`
> MOV — qword ptr [rbp - 0x50], rdx

`[ 18] 0x140039d84: movabs rax, 0x1740c657dab7b90b`
> LOAD 64-bit constant 0x1740c657dab7b90b into rax

`[ 19] 0x140039d8e: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 20] 0x140039d91: movabs rcx, 0x75767895d2d00130`
> LOAD 64-bit constant 0x75767895d2d00130 into rcx

`[ 21] 0x140039d9b: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 22] 0x140039d9e: setb byte ptr [rbp - 8]`
> SET FLAG BYTE — byte ptr [rbp - 8]

`[ 23] 0x140039da2: movabs rcx, 0x75767895d2d0012f`
> LOAD 64-bit constant 0x75767895d2d0012f into rcx

`[ 24] 0x140039dac: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 25] 0x140039daf: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 26] 0x140039db2: seta r11b`
> SET FLAG BYTE — r11b

`[ 27] 0x140039db6: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 28] 0x140039dbe: mov rdx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdx

`[ 29] 0x140039dc6: lea rcx, [rbp - 0x58]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x58]

`[ 30] 0x140039dca: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 31] 0x140039dcd: movabs rsi, 0x8a0540486cd5466`
> LOAD 64-bit constant 0x8a0540486cd5466 into rsi

`[ 32] 0x140039dd7: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 33] 0x140039dda: imul rsi, r11`
> MULTIPLY — rsi, r11 (hash mixing step; produces avalanche)

`[ 34] 0x140039dde: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 35] 0x140039de1: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 36] 0x140039de5: movabs rcx, 0x3ffffffffff`
> LOAD 64-bit constant 0x3ffffffffff into rcx

`[ 37] 0x140039def: mov rsi, rdx`
> MOV — rsi, rdx

`[ 38] 0x140039df2: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 39] 0x140039df6: and rcx, rdx`
> BITWISE AND — rcx, rdx

`[ 40] 0x140039df9: shr rsi, 0x2a`
> BIT SHIFT — rsi, 0x2a (hash avalanche step)

`[ 41] 0x140039dfd: movabs rdx, 0x42b9e40000000000`
> LOAD 64-bit constant 0x42b9e40000000000 into rdx

`[ 42] 0x140039e07: mov rax, rsi`
> MOV — rax, rsi

`[ 43] 0x140039e0a: mul rdx`
> MUL — rdx

`[ 44] 0x140039e0d: mov rdi, rax`
> MOV — rdi, rax

`[ 45] 0x140039e10: imul esi, esi, 0xacc53`
> MULTIPLY — esi, esi, 0xacc53 (hash mixing step; produces avalanche)

`[ 46] 0x140039e16: add esi, edx`
> ARITHMETIC ADD — esi, edx (accumulator update)

`[ 47] 0x140039e18: movabs rdx, 0x33447eb314d0ae79`
> LOAD 64-bit constant 0x33447eb314d0ae79 into rdx

`[ 48] 0x140039e22: mov rax, rcx`
> MOV — rax, rcx

`[ 49] 0x140039e25: mul rdx`
> MUL — rdx

`[ 50] 0x140039e28: add rax, rdi`
> ARITHMETIC ADD — rax, rdi (accumulator update)


## Chain 19: `0x140416c28` (seed=0xb423b74fa65844cd)

`[  1] 0x14145f273: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14145f277: movabs rcx, 0xf9e3d08cb2d844a4`
> LOAD 64-bit constant 0xf9e3d08cb2d844a4 into rcx (K1 — VIP advancement constant)

`[  3] 0x14145f281: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14145f284: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14145f288: movabs rdx, 0x59ac2d16bdff5545`
> LOAD 64-bit constant 0x59ac2d16bdff5545 into rdx (K2 — operand mixing constant)

`[  6] 0x14145f292: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14145f29a: movabs rdx, 0xf0a1de993501d1d8`
> LOAD 64-bit constant 0xf0a1de993501d1d8 into rdx (K2 — operand mixing constant)

`[  8] 0x14145f2a4: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14145f2a7: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14145f2af: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14145f2b7: movabs rax, 0x51f87823a713c1dd`
> LOAD 64-bit constant 0x51f87823a713c1dd into rax (K3 — next-handler jump delta)

`[ 12] 0x14145f2c1: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x14145f2c4: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x51f87823a713c1dd (handler transition)

`[ 14] 0x140448911: jmp 0x141f2b7f9`
> JMP — 0x141f2b7f9

`[ 15] 0x141f2b7f9: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141f2b7fa: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141f2b7fd: sub rsp, 0x80`
> SUBTRACT — rsp, 0x80

`[ 18] 0x141f2b804: mov rcx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rcx

`[ 19] 0x141f2b809: mov r13, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r13

`[ 20] 0x141f2b811: movabs rax, 0x71206792f47b85ea`
> LOAD 64-bit constant 0x71206792f47b85ea into rax

`[ 21] 0x141f2b81b: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 22] 0x141f2b81e: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 23] 0x141f2b822: movabs rax, 0x71206792f47b85e9`
> LOAD 64-bit constant 0x71206792f47b85e9 into rax

`[ 24] 0x141f2b82c: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 25] 0x141f2b82f: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 26] 0x141f2b832: seta r15b`
> SET FLAG BYTE — r15b

`[ 27] 0x141f2b836: mov esi, 0x7fffffff`
> MOV — esi, 0x7fffffff

`[ 28] 0x141f2b83b: lea eax, [rcx + 0x1c4]`
> COMPUTE EFFECTIVE ADDRESS — eax, [rcx + 0x1c4]

`[ 29] 0x141f2b841: mov rdx, rcx`
> MOV — rdx, rcx

`[ 30] 0x141f2b844: mov rdi, rcx`
> MOV — rdi, rcx

`[ 31] 0x141f2b847: mov r8d, ecx`
> MOV — r8d, ecx

`[ 32] 0x141f2b84a: and r8d, esi`
> BITWISE AND — r8d, esi

`[ 33] 0x141f2b84d: and eax, esi`
> BITWISE AND — eax, esi

`[ 34] 0x141f2b84f: shr rdx, 0x1f`
> BIT SHIFT — rdx, 0x1f (hash avalanche step)

`[ 35] 0x141f2b853: mov r9d, edx`
> MOV — r9d, edx

`[ 36] 0x141f2b856: and r9d, esi`
> BITWISE AND — r9d, esi

`[ 37] 0x141f2b859: cmp eax, r8d`
> COMPARE — eax, r8d (condition flag setup)

`[ 38] 0x141f2b85c: mov r8d, edx`
> MOV — r8d, edx

`[ 39] 0x141f2b85f: adc r8d, 0`
> ADC — r8d, 0

`[ 40] 0x141f2b863: mov r10d, r8d`
> MOV — r10d, r8d

`[ 41] 0x141f2b866: and r10d, esi`
> BITWISE AND — r10d, esi

`[ 42] 0x141f2b869: shl r8, 0x1f`
> BIT SHIFT — r8, 0x1f (hash avalanche step)

`[ 43] 0x141f2b86d: or rax, r8`
> BITWISE OR — rax, r8

`[ 44] 0x141f2b870: shr rdi, 0x3e`
> BIT SHIFT — rdi, 0x3e (hash avalanche step)

`[ 45] 0x141f2b874: cmp r10d, r9d`
> COMPARE — r10d, r9d (condition flag setup)

`[ 46] 0x141f2b877: mov r9d, edi`
> MOV — r9d, edi

`[ 47] 0x141f2b87a: adc r9b, 0`
> ADC — r9b, 0

`[ 48] 0x141f2b87e: mov r10d, 0x1bc`
> MOV — r10d, 0x1bc

`[ 49] 0x141f2b884: lea r8d, [rcx + r10]`
> COMPUTE EFFECTIVE ADDRESS — r8d, [rcx + r10]

`[ 50] 0x141f2b888: movzx r14d, r9b`
> MOVZX — r14d, r9b


## Chain 20: `0x1403d4a55` (seed=0x823bfee505d2aa6c)

`[  1] 0x141af57a4: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141af57a8: movabs rcx, 0xbcecf1ceea8ff02a`
> LOAD 64-bit constant 0xbcecf1ceea8ff02a into rcx (K1 — VIP advancement constant)

`[  3] 0x141af57b2: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141af57b5: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141af57b9: movabs rdx, 0x4b8b18fc778e91f1`
> LOAD 64-bit constant 0x4b8b18fc778e91f1 into rdx (K2 — operand mixing constant)

`[  6] 0x141af57c3: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141af57c6: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141af57ce: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141af57d6: movabs rax, 0xc0d70f4c0fe1e59f`
> LOAD 64-bit constant 0xc0d70f4c0fe1e59f into rax (K3 — next-handler jump delta)

`[ 10] 0x141af57e0: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141af57e3: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xc0d70f4c0fe1e59f (handler transition)

`[ 12] 0x14044bdf8: jmp 0x141faf627`
> JMP — 0x141faf627

`[ 13] 0x141faf627: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141faf628: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141faf62b: sub rsp, 0x80`
> SUBTRACT — rsp, 0x80

`[ 16] 0x141faf632: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 17] 0x141faf63a: mov qword ptr [rbp - 0x78], rcx`
> MOV — qword ptr [rbp - 0x78], rcx

`[ 18] 0x141faf63e: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 19] 0x141faf646: mov r8, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into r8

`[ 20] 0x141faf64e: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 21] 0x141faf656: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[ 22] 0x141faf65a: movabs rax, 0xa4bd3cb2247f2762`
> LOAD 64-bit constant 0xa4bd3cb2247f2762 into rax

`[ 23] 0x141faf664: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 24] 0x141faf667: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 25] 0x141faf66b: movabs rax, 0xa4bd3cb2247f2761`
> LOAD 64-bit constant 0xa4bd3cb2247f2761 into rax

`[ 26] 0x141faf675: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 27] 0x141faf677: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 28] 0x141faf67a: seta dil`
> SET FLAG BYTE — dil

`[ 29] 0x141faf67e: mov qword ptr [rbp - 0x18], rdi`
> MOV — qword ptr [rbp - 0x18], rdi

`[ 30] 0x141faf682: movabs rax, 0x54eba2606da334c6`
> LOAD 64-bit constant 0x54eba2606da334c6 into rax

`[ 31] 0x141faf68c: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 32] 0x141faf68f: lea rdx, [rbp - 0x80]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0x80]

`[ 33] 0x141faf693: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 34] 0x141faf696: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 35] 0x141faf699: movabs rax, 0x66d34a7eef3df76d`
> LOAD 64-bit constant 0x66d34a7eef3df76d into rax

`[ 36] 0x141faf6a3: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 37] 0x141faf6a6: mov qword ptr [rbp - 0x20], rax`
> MOV — qword ptr [rbp - 0x20], rax

`[ 38] 0x141faf6aa: mov ecx, 0x3fffff`
> MOV — ecx, 0x3fffff

`[ 39] 0x141faf6af: mov rdi, r8`
> MOV — rdi, r8

`[ 40] 0x141faf6b2: mov qword ptr [rbp - 0x10], r8`
> MOV — qword ptr [rbp - 0x10], r8

`[ 41] 0x141faf6b6: mov rdx, r8`
> MOV — rdx, r8

`[ 42] 0x141faf6b9: and rdx, rcx`
> BITWISE AND — rdx, rcx

`[ 43] 0x141faf6bc: mov rax, rsi`
> MOV — rax, rsi

`[ 44] 0x141faf6bf: and rax, rcx`
> BITWISE AND — rax, rcx

`[ 45] 0x141faf6c2: mov r8, rsi`
> MOV — r8, rsi

`[ 46] 0x141faf6c5: mov r15, rsi`
> MOV — r15, rsi

`[ 47] 0x141faf6c8: mov qword ptr [rbp - 0x70], rsi`
> MOV — qword ptr [rbp - 0x70], rsi

`[ 48] 0x141faf6cc: shr r8, 0x16`
> BIT SHIFT — r8, 0x16 (hash avalanche step)

`[ 49] 0x141faf6d0: and r8, rcx`
> BITWISE AND — r8, rcx

`[ 50] 0x141faf6d3: mov rsi, rdi`
> MOV — rsi, rdi


## Chain 21: `0x14044f8bd` (seed=0x2808efbe582c9947)

`[  1] 0x14146338c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141463390: movabs rcx, 0xc4c62003beb87c58`
> LOAD 64-bit constant 0xc4c62003beb87c58 into rcx (K1 — VIP advancement constant)

`[  3] 0x14146339a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14146339d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1414633a1: movabs rdx, 0x158d19629d5ca2dc`
> LOAD 64-bit constant 0x158d19629d5ca2dc into rdx (K2 — operand mixing constant)

`[  6] 0x1414633ab: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1414633ae: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1414633b6: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1414633be: movabs rax, 0x1330f03de95a9ad3`
> LOAD 64-bit constant 0x1330f03de95a9ad3 into rax (K3 — next-handler jump delta)

`[ 10] 0x1414633c8: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1414633cb: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x1330f03de95a9ad3 (handler transition)

`[ 12] 0x1403fee35: jmp 0x1413b0329`
> JMP — 0x1413b0329

`[ 13] 0x1413b0329: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1413b032a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1413b032d: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 16] 0x1413b0334: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403fee35)

`[ 17] 0x1413b0338: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 18] 0x1413b033c: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1413b0341: mov qword ptr [rbp - 0x40], rax`
> MOV — qword ptr [rbp - 0x40], rax

`[ 20] 0x1413b0345: mov r14, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r14

`[ 21] 0x1413b034d: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 22] 0x1413b0355: movabs rdx, 0x40a6c912062498a1`
> LOAD 64-bit constant 0x40a6c912062498a1 into rdx

`[ 23] 0x1413b035f: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 24] 0x1413b0362: movabs rcx, 0x8cabce37fe2a5247`
> LOAD 64-bit constant 0x8cabce37fe2a5247 into rcx

`[ 25] 0x1413b036c: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 26] 0x1413b036e: cmp rbx, rcx`
> COMPARE — rbx, rcx (condition flag setup)

`[ 27] 0x1413b0371: seta al`
> SET FLAG BYTE — al

`[ 28] 0x1413b0374: lea r15, [rbp - 0x88]`
> COMPUTE EFFECTIVE ADDRESS — r15, [rbp - 0x88]

`[ 29] 0x1413b037b: mov rcx, r15`
> MOV — rcx, r15

`[ 30] 0x1413b037e: sub rcx, r14`
> SUBTRACT — rcx, r14

`[ 31] 0x1413b0381: mov rsi, rcx`
> MOV — rsi, rcx

`[ 32] 0x1413b0384: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 33] 0x1413b0387: movabs rdi, 0x7d30c032f3ada452`
> LOAD 64-bit constant 0x7d30c032f3ada452 into rdi

`[ 34] 0x1413b0391: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 35] 0x1413b0394: imul rdi, rax`
> MULTIPLY — rdi, rax (hash mixing step; produces avalanche)

`[ 36] 0x1413b0398: add rdx, r14`
> ARITHMETIC ADD — rdx, r14 (accumulator update)

`[ 37] 0x1413b039b: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 38] 0x1413b039e: movabs rsi, 0x464d6c1e6cd2e883`
> LOAD 64-bit constant 0x464d6c1e6cd2e883 into rsi

`[ 39] 0x1413b03a8: xor rsi, rbx`
> XOR MIX — rsi, rbx (hash avalanche step)

`[ 40] 0x1413b03ab: movabs rdi, 0x84249ac166a42b60`
> LOAD 64-bit constant 0x84249ac166a42b60 into rdi

`[ 41] 0x1413b03b5: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 42] 0x1413b03b8: mov r8, rdi`
> MOV — r8, rdi

`[ 43] 0x1413b03bb: movabs rdi, 0x7bdb653e995bd4a0`
> LOAD 64-bit constant 0x7bdb653e995bd4a0 into rdi

`[ 44] 0x1413b03c5: sub rdi, rsi`
> SUBTRACT — rdi, rsi

`[ 45] 0x1413b03c8: mov rsi, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rsi

`[ 46] 0x1413b03cd: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 47] 0x1413b03d0: mov qword ptr [rbp - 0x78], rsi`
> MOV — qword ptr [rbp - 0x78], rsi

`[ 48] 0x1413b03d4: add rdi, qword ptr [r12 + 0xe8]`
> ARITHMETIC ADD — rdi, qword ptr [r12 + 0xe8] (accumulator update)

`[ 49] 0x1413b03dc: mov qword ptr [rbp - 0x80], rdi`
> MOV — qword ptr [rbp - 0x80], rdi

`[ 50] 0x1413b03e0: mov rsi, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rsi


## Chain 22: `0x14049a144` (seed=0x89f709c1723d7f82)

`[  1] 0x1423d422f: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1423d4233: movabs rcx, 0x62d80600a4a7961d`
> LOAD 64-bit constant 0x62d80600a4a7961d into rcx (K1 — VIP advancement constant)

`[  3] 0x1423d423d: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1423d4240: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1423d4244: movabs rdx, 0xc3abdb28e9e0377`
> LOAD 64-bit constant 0xc3abdb28e9e0377 into rdx (K2 — operand mixing constant)

`[  6] 0x1423d424e: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1423d4251: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1423d4259: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1423d4261: movabs rax, 0x1330f03de95a9ad3`
> LOAD 64-bit constant 0x1330f03de95a9ad3 into rax (K3 — next-handler jump delta)

`[ 10] 0x1423d426b: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1423d426e: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x1330f03de95a9ad3 (handler transition)

`[ 12] 0x1403fee35: jmp 0x1413b0329`
> JMP — 0x1413b0329

`[ 13] 0x1413b0329: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1413b032a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1413b032d: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 16] 0x1413b0334: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403fee35)

`[ 17] 0x1413b0338: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 18] 0x1413b033c: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1413b0341: mov qword ptr [rbp - 0x40], rax`
> MOV — qword ptr [rbp - 0x40], rax

`[ 20] 0x1413b0345: mov r14, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r14

`[ 21] 0x1413b034d: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 22] 0x1413b0355: movabs rdx, 0x40a6c912062498a1`
> LOAD 64-bit constant 0x40a6c912062498a1 into rdx

`[ 23] 0x1413b035f: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 24] 0x1413b0362: movabs rcx, 0x8cabce37fe2a5247`
> LOAD 64-bit constant 0x8cabce37fe2a5247 into rcx

`[ 25] 0x1413b036c: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 26] 0x1413b036e: cmp rbx, rcx`
> COMPARE — rbx, rcx (condition flag setup)

`[ 27] 0x1413b0371: seta al`
> SET FLAG BYTE — al

`[ 28] 0x1413b0374: lea r15, [rbp - 0x88]`
> COMPUTE EFFECTIVE ADDRESS — r15, [rbp - 0x88]

`[ 29] 0x1413b037b: mov rcx, r15`
> MOV — rcx, r15

`[ 30] 0x1413b037e: sub rcx, r14`
> SUBTRACT — rcx, r14

`[ 31] 0x1413b0381: mov rsi, rcx`
> MOV — rsi, rcx

`[ 32] 0x1413b0384: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 33] 0x1413b0387: movabs rdi, 0x7d30c032f3ada452`
> LOAD 64-bit constant 0x7d30c032f3ada452 into rdi

`[ 34] 0x1413b0391: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 35] 0x1413b0394: imul rdi, rax`
> MULTIPLY — rdi, rax (hash mixing step; produces avalanche)

`[ 36] 0x1413b0398: add rdx, r14`
> ARITHMETIC ADD — rdx, r14 (accumulator update)

`[ 37] 0x1413b039b: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 38] 0x1413b039e: movabs rsi, 0x464d6c1e6cd2e883`
> LOAD 64-bit constant 0x464d6c1e6cd2e883 into rsi

`[ 39] 0x1413b03a8: xor rsi, rbx`
> XOR MIX — rsi, rbx (hash avalanche step)

`[ 40] 0x1413b03ab: movabs rdi, 0x84249ac166a42b60`
> LOAD 64-bit constant 0x84249ac166a42b60 into rdi

`[ 41] 0x1413b03b5: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 42] 0x1413b03b8: mov r8, rdi`
> MOV — r8, rdi

`[ 43] 0x1413b03bb: movabs rdi, 0x7bdb653e995bd4a0`
> LOAD 64-bit constant 0x7bdb653e995bd4a0 into rdi

`[ 44] 0x1413b03c5: sub rdi, rsi`
> SUBTRACT — rdi, rsi

`[ 45] 0x1413b03c8: mov rsi, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rsi

`[ 46] 0x1413b03cd: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 47] 0x1413b03d0: mov qword ptr [rbp - 0x78], rsi`
> MOV — qword ptr [rbp - 0x78], rsi

`[ 48] 0x1413b03d4: add rdi, qword ptr [r12 + 0xe8]`
> ARITHMETIC ADD — rdi, qword ptr [r12 + 0xe8] (accumulator update)

`[ 49] 0x1413b03dc: mov qword ptr [rbp - 0x80], rdi`
> MOV — qword ptr [rbp - 0x80], rdi

`[ 50] 0x1413b03e0: mov rsi, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rsi


## Chain 23: `0x1403dce6a` (seed=0xb34e388ea13e2e54)

`[  1] 0x141462f08: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141462f0c: movabs rcx, 0x9c02a6eb285fecb4`
> LOAD 64-bit constant 0x9c02a6eb285fecb4 into rcx (K1 — VIP advancement constant)

`[  3] 0x141462f16: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141462f19: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141462f1d: movabs rdx, 0x4472d992b8db6753`
> LOAD 64-bit constant 0x4472d992b8db6753 into rdx (K2 — operand mixing constant)

`[  6] 0x141462f27: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141462f2a: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141462f32: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141462f3a: movabs rax, 0xb0af2086369c3c38`
> LOAD 64-bit constant 0xb0af2086369c3c38 into rax (K3 — next-handler jump delta)

`[ 10] 0x141462f44: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141462f47: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xb0af2086369c3c38 (handler transition)

`[ 12] 0x1403a9503: jmp 0x1400f8b1f`
> JMP — 0x1400f8b1f

`[ 13] 0x1400f8b1f: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400f8b20: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400f8b23: sub rsp, 0x90`
> SUBTRACT — rsp, 0x90

`[ 16] 0x1400f8b2a: mov r10, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r10

`[ 17] 0x1400f8b32: mov qword ptr [rbp - 0x18], r10`
> MOV — qword ptr [rbp - 0x18], r10

`[ 18] 0x1400f8b36: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 19] 0x1400f8b3e: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 20] 0x1400f8b42: mov rcx, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into rcx

`[ 21] 0x1400f8b4a: mov qword ptr [rbp - 0x70], rcx`
> MOV — qword ptr [rbp - 0x70], rcx

`[ 22] 0x1400f8b4e: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 23] 0x1400f8b56: movabs rax, 0xe62fa101d5642fe4`
> LOAD 64-bit constant 0xe62fa101d5642fe4 into rax

`[ 24] 0x1400f8b60: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 25] 0x1400f8b63: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 26] 0x1400f8b67: movabs rax, 0xe62fa101d5642fe3`
> LOAD 64-bit constant 0xe62fa101d5642fe3 into rax

`[ 27] 0x1400f8b71: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 28] 0x1400f8b73: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 29] 0x1400f8b76: seta dl`
> SET FLAG BYTE — dl

`[ 30] 0x1400f8b79: mov r9, rdx`
> MOV — r9, rdx

`[ 31] 0x1400f8b7c: movabs rax, 0x1e33a4d3cc1a8ad7`
> LOAD 64-bit constant 0x1e33a4d3cc1a8ad7 into rax

`[ 32] 0x1400f8b86: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 33] 0x1400f8b89: lea r14, [rbp - 0x84]`
> COMPUTE EFFECTIVE ADDRESS — r14, [rbp - 0x84]

`[ 34] 0x1400f8b90: sub rcx, r14`
> SUBTRACT — rcx, r14

`[ 35] 0x1400f8b93: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 36] 0x1400f8b96: movabs rdi, 0x160d490d69fce194`
> LOAD 64-bit constant 0x160d490d69fce194 into rdi

`[ 37] 0x1400f8ba0: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 38] 0x1400f8ba3: movabs rdx, 0x2e86ce96bcf1696a`
> LOAD 64-bit constant 0x2e86ce96bcf1696a into rdx

`[ 39] 0x1400f8bad: xor rdx, r13`
> XOR MIX — rdx, r13 (hash avalanche step)

`[ 40] 0x1400f8bb0: lea r8, [rbp - 0x90]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rbp - 0x90]

`[ 41] 0x1400f8bb7: sub r8, r10`
> SUBTRACT — r8, r10

`[ 42] 0x1400f8bba: sub r8, rdx`
> SUBTRACT — r8, rdx

`[ 43] 0x1400f8bbd: movzx ebx, sil`
> MOVZX — ebx, sil

`[ 44] 0x1400f8bc1: movabs r10, 0x6bab745db3b74b33`
> LOAD 64-bit constant 0x6bab745db3b74b33 into r10

`[ 45] 0x1400f8bcb: mov r11, rbx`
> MOV — r11, rbx

`[ 46] 0x1400f8bce: xor r11, r10`
> XOR MIX — r11, r10 (hash avalanche step)

`[ 47] 0x1400f8bd1: imul r11, r10`
> MULTIPLY — r11, r10 (hash mixing step; produces avalanche)

`[ 48] 0x1400f8bd5: mov rcx, r11`
> MOV — rcx, r11

`[ 49] 0x1400f8bd8: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 50] 0x1400f8bdc: mov rax, r11`
> MOV — rax, r11


## Chain 24: `0x14042976a` (seed=0x1e27d0967d3f98f5)

`[  1] 0x140247dd6: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140247dda: movabs rcx, 0xa8901415c56aee9d`
> LOAD 64-bit constant 0xa8901415c56aee9d into rcx (K1 — VIP advancement constant)

`[  3] 0x140247de4: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140247de7: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140247deb: movabs rdx, 0x1b14b09029ff47f2`
> LOAD 64-bit constant 0x1b14b09029ff47f2 into rdx (K2 — operand mixing constant)

`[  6] 0x140247df5: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140247df8: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140247e00: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140247e08: movabs rax, 0x39481b53bd93c64f`
> LOAD 64-bit constant 0x39481b53bd93c64f into rax (K3 — next-handler jump delta)

`[ 10] 0x140247e12: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140247e15: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x39481b53bd93c64f (handler transition)

`[ 12] 0x1403e8ba4: jmp 0x1410ac5e6`
> JMP — 0x1410ac5e6

`[ 13] 0x1410ac5e6: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1410ac5e7: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1410ac5ea: sub rsp, 0x48`
> SUBTRACT — rsp, 0x48

`[ 16] 0x1410ac5ee: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 17] 0x1410ac5f6: mov qword ptr [rbp - 8], rdx`
> MOV — qword ptr [rbp - 8], rdx

`[ 18] 0x1410ac5fa: movabs rax, 0x29853471782c0c60`
> LOAD 64-bit constant 0x29853471782c0c60 into rax

`[ 19] 0x1410ac604: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 20] 0x1410ac607: movabs rcx, 0x3f5424b32605599b`
> LOAD 64-bit constant 0x3f5424b32605599b into rcx

`[ 21] 0x1410ac611: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 22] 0x1410ac614: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 23] 0x1410ac617: seta r14b`
> SET FLAG BYTE — r14b

`[ 24] 0x1410ac61b: mov rbx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rbx

`[ 25] 0x1410ac623: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 26] 0x1410ac62b: lea rcx, [rbp - 0x48]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x48]

`[ 27] 0x1410ac62f: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 28] 0x1410ac632: movabs r11, 0x10b9b557df12ec7f`
> LOAD 64-bit constant 0x10b9b557df12ec7f into r11

`[ 29] 0x1410ac63c: add r11, rcx`
> ARITHMETIC ADD — r11, rcx (accumulator update)

`[ 30] 0x1410ac63f: imul r11, r14`
> MULTIPLY — r11, r14 (hash mixing step; produces avalanche)

`[ 31] 0x1410ac643: add r11, rax`
> ARITHMETIC ADD — r11, rax (accumulator update)

`[ 32] 0x1410ac646: movabs rcx, 0x1ffffffffff`
> LOAD 64-bit constant 0x1ffffffffff into rcx

`[ 33] 0x1410ac650: mov rsi, rbx`
> MOV — rsi, rbx

`[ 34] 0x1410ac653: shr rsi, 0x29`
> BIT SHIFT — rsi, 0x29 (hash avalanche step)

`[ 35] 0x1410ac657: movabs rdx, 0x1f45820000000000`
> LOAD 64-bit constant 0x1f45820000000000 into rdx

`[ 36] 0x1410ac661: mov rax, rsi`
> MOV — rax, rsi

`[ 37] 0x1410ac664: mul rdx`
> MUL — rdx

`[ 38] 0x1410ac667: mov rdi, rax`
> MOV — rdi, rax

`[ 39] 0x1410ac66a: mov r8, rdx`
> MOV — r8, rdx

`[ 40] 0x1410ac66d: and rcx, rbx`
> BITWISE AND — rcx, rbx

`[ 41] 0x1410ac670: imul esi, esi, 0x386fb`
> MULTIPLY — esi, esi, 0x386fb (hash mixing step; produces avalanche)

`[ 42] 0x1410ac676: movabs rdx, 0x63c57bc37d8fa2c1`
> LOAD 64-bit constant 0x63c57bc37d8fa2c1 into rdx

`[ 43] 0x1410ac680: mov rax, rcx`
> MOV — rax, rcx

`[ 44] 0x1410ac683: mul rdx`
> MUL — rdx

`[ 45] 0x1410ac686: add esi, r8d`
> ARITHMETIC ADD — esi, r8d (accumulator update)

`[ 46] 0x1410ac689: add rax, rdi`
> ARITHMETIC ADD — rax, rdi (accumulator update)

`[ 47] 0x1410ac68c: adc edx, esi`
> ADC — edx, esi

`[ 48] 0x1410ac68e: mov edi, 0x7fffff`
> MOV — edi, 0x7fffff

`[ 49] 0x1410ac693: mov r8d, eax`
> MOV — r8d, eax

`[ 50] 0x1410ac696: and r8d, edi`
> BITWISE AND — r8d, edi


## Chain 25: `0x1404461d4` (seed=0xb46c5953320845ce)

`[  1] 0x1419fff3b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1419fff3f: movabs rcx, 0x5b146f7e10024b44`
> LOAD 64-bit constant 0x5b146f7e10024b44 into rcx (K1 — VIP advancement constant)

`[  3] 0x1419fff49: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1419fff4c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1419fff50: movabs rdx, 0x1110a28469973165`
> LOAD 64-bit constant 0x1110a28469973165 into rdx (K2 — operand mixing constant)

`[  6] 0x1419fff5a: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1419fff62: movabs rdx, 0x40d93ff86e45ab85`
> LOAD 64-bit constant 0x40d93ff86e45ab85 into rdx (K2 — operand mixing constant)

`[  8] 0x1419fff6c: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1419fff6f: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1419fff77: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1419fff7f: movabs rax, 0xf07f372ebe3b3e86`
> LOAD 64-bit constant 0xf07f372ebe3b3e86 into rax (K3 — next-handler jump delta)

`[ 12] 0x1419fff89: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1419fff8c: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf07f372ebe3b3e86 (handler transition)

`[ 14] 0x140460d5b: jmp 0x14230119b`
> JMP — 0x14230119b

`[ 15] 0x14230119b: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14230119c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14230119f: sub rsp, 0x70`
> SUBTRACT — rsp, 0x70

`[ 18] 0x1423011a3: mov qword ptr [rbp - 0x40], r12`
> MOV — qword ptr [rbp - 0x40], r12

`[ 19] 0x1423011a7: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 20] 0x1423011af: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 21] 0x1423011b7: mov rdx, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rdx

`[ 22] 0x1423011bf: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 23] 0x1423011c3: movabs rcx, 0xbdfdfe8ecb3d48e1`
> LOAD 64-bit constant 0xbdfdfe8ecb3d48e1 into rcx

`[ 24] 0x1423011cd: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 25] 0x1423011cf: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 26] 0x1423011d2: seta dil`
> SET FLAG BYTE — dil

`[ 27] 0x1423011d6: mov qword ptr [rbp - 0x10], rdi`
> MOV — qword ptr [rbp - 0x10], rdi

`[ 28] 0x1423011da: movabs rcx, 0x536ec6e2ee811abf`
> LOAD 64-bit constant 0x536ec6e2ee811abf into rcx

`[ 29] 0x1423011e4: xor rcx, rdx`
> XOR MIX — rcx, rdx (hash avalanche step)

`[ 30] 0x1423011e7: lea rdx, [rbp - 0x70]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0x70]

`[ 31] 0x1423011eb: sub rax, rdx`
> SUBTRACT — rax, rdx

`[ 32] 0x1423011ee: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 33] 0x1423011f1: movabs rcx, 0x59d4a056b133141c`
> LOAD 64-bit constant 0x59d4a056b133141c into rcx

`[ 34] 0x1423011fb: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 35] 0x1423011fe: mov r15, rcx`
> MOV — r15, rcx

`[ 36] 0x142301201: mov eax, 0x3fffff`
> MOV — eax, 0x3fffff

`[ 37] 0x142301206: mov r12, rsi`
> MOV — r12, rsi

`[ 38] 0x142301209: mov r11, rsi`
> MOV — r11, rsi

`[ 39] 0x14230120c: and r11, rax`
> BITWISE AND — r11, rax

`[ 40] 0x14230120f: imul rdx, r11, 0x197871`
> MULTIPLY — rdx, r11, 0x197871 (hash mixing step; produces avalanche)

`[ 41] 0x142301216: imul r8, r11, 0x14edae`
> MULTIPLY — r8, r11, 0x14edae (hash mixing step; produces avalanche)

`[ 42] 0x14230121d: mov r9, r8`
> MOV — r9, r8

`[ 43] 0x142301220: shl r9, 0x16`
> BIT SHIFT — r9, 0x16 (hash avalanche step)

`[ 44] 0x142301224: add r9, rdx`
> ARITHMETIC ADD — r9, rdx (accumulator update)

`[ 45] 0x142301227: mov rbx, rsi`
> MOV — rbx, rsi

`[ 46] 0x14230122a: shr rbx, 0x16`
> BIT SHIFT — rbx, 0x16 (hash avalanche step)

`[ 47] 0x14230122e: and rbx, rax`
> BITWISE AND — rbx, rax

`[ 48] 0x142301231: imul r10, rbx, 0x197871`
> MULTIPLY — r10, rbx, 0x197871 (hash mixing step; produces avalanche)

`[ 49] 0x142301238: mov rax, r10`
> MOV — rax, r10

`[ 50] 0x14230123b: shl rax, 0x16`
> BIT SHIFT — rax, 0x16 (hash avalanche step)


## Chain 26: `0x14049a9fb` (seed=0x18308f2f096dcb0a)

`[  1] 0x1420be8b1: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1420be8b5: movabs rcx, 0xc3ab139e331f9899`
> LOAD 64-bit constant 0xc3ab139e331f9899 into rcx (K1 — VIP advancement constant)

`[  3] 0x1420be8bf: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1420be8c2: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1420be8c6: movabs rdx, 0xbe72328c425526cf`
> LOAD 64-bit constant 0xbe72328c425526cf into rdx (K2 — operand mixing constant)

`[  6] 0x1420be8d0: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1420be8d3: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1420be8db: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1420be8e3: movabs rax, 0x24245d32c3acad7b`
> LOAD 64-bit constant 0x24245d32c3acad7b into rax (K3 — next-handler jump delta)

`[ 10] 0x1420be8ed: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1420be8f0: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x24245d32c3acad7b (handler transition)

`[ 12] 0x1403a4ee1: jmp 0x1400cfb91`
> JMP — 0x1400cfb91

`[ 13] 0x1400cfb91: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400cfb92: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400cfb95: sub rsp, 0x80`
> SUBTRACT — rsp, 0x80

`[ 16] 0x1400cfb9c: mov r8, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r8

`[ 17] 0x1400cfba4: mov qword ptr [rbp - 0x38], r8`
> MOV — qword ptr [rbp - 0x38], r8

`[ 18] 0x1400cfba8: mov r10, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r10

`[ 19] 0x1400cfbb0: mov qword ptr [rbp - 0x70], r10`
> MOV — qword ptr [rbp - 0x70], r10

`[ 20] 0x1400cfbb4: mov rdx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdx

`[ 21] 0x1400cfbbc: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 22] 0x1400cfbc0: mov rsi, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rsi

`[ 23] 0x1400cfbc8: lea r9, [rbp - 0x80]`
> COMPUTE EFFECTIVE ADDRESS — r9, [rbp - 0x80]

`[ 24] 0x1400cfbcc: sub r8, r9`
> SUBTRACT — r8, r9

`[ 25] 0x1400cfbcf: movabs rax, 0x7b4dd7ebbaad32d3`
> LOAD 64-bit constant 0x7b4dd7ebbaad32d3 into rax

`[ 26] 0x1400cfbd9: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 27] 0x1400cfbdb: cmp rsi, rax`
> COMPARE — rsi, rax (condition flag setup)

`[ 28] 0x1400cfbde: mov qword ptr [rbp - 0x30], rsi`
> MOV — qword ptr [rbp - 0x30], rsi

`[ 29] 0x1400cfbe2: seta cl`
> SET FLAG BYTE — cl

`[ 30] 0x1400cfbe5: mov r15, rcx`
> MOV — r15, rcx

`[ 31] 0x1400cfbe8: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 32] 0x1400cfbec: lea r13, [rbp - 0x78]`
> COMPUTE EFFECTIVE ADDRESS — r13, [rbp - 0x78]

`[ 33] 0x1400cfbf0: movabs rcx, 0xfc870e2f0370922d`
> LOAD 64-bit constant 0xfc870e2f0370922d into rcx

`[ 34] 0x1400cfbfa: xor rcx, rsi`
> XOR MIX — rcx, rsi (hash avalanche step)

`[ 35] 0x1400cfbfd: sub r10, r13`
> SUBTRACT — r10, r13

`[ 36] 0x1400cfc00: add rcx, r10`
> ARITHMETIC ADD — rcx, r10 (accumulator update)

`[ 37] 0x1400cfc03: movabs rsi, 0xd5da306bb74d9c2c`
> LOAD 64-bit constant 0xd5da306bb74d9c2c into rsi

`[ 38] 0x1400cfc0d: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 39] 0x1400cfc10: movzx eax, dl`
> MOVZX — eax, dl

`[ 40] 0x1400cfc13: movabs rdi, 0x524eeae88e925a8d`
> LOAD 64-bit constant 0x524eeae88e925a8d into rdi

`[ 41] 0x1400cfc1d: mov r14, rax`
> MOV — r14, rax

`[ 42] 0x1400cfc20: xor r14, rdi`
> XOR MIX — r14, rdi (hash avalanche step)

`[ 43] 0x1400cfc23: imul r14, rdi`
> MULTIPLY — r14, rdi (hash mixing step; produces avalanche)

`[ 44] 0x1400cfc27: mov rcx, r14`
> MOV — rcx, r14

`[ 45] 0x1400cfc2a: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 46] 0x1400cfc2e: mov rbx, r14`
> MOV — rbx, r14

`[ 47] 0x1400cfc31: shr rbx, 0x20`
> BIT SHIFT — rbx, 0x20 (hash avalanche step)

`[ 48] 0x1400cfc35: shr rbx, cl`
> BIT SHIFT — rbx, cl (hash avalanche step)

`[ 49] 0x1400cfc38: movabs rdx, 0x2dce954511589691`
> LOAD 64-bit constant 0x2dce954511589691 into rdx

`[ 50] 0x1400cfc42: mov r11, rax`
> MOV — r11, rax


## Chain 27: `0x1403a9b1d` (seed=0x9b06ae614eac91af)

`[  1] 0x14139d119: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14139d11d: movabs rcx, 0xd02f6044c128f445`
> LOAD 64-bit constant 0xd02f6044c128f445 into rcx (K1 — VIP advancement constant)

`[  3] 0x14139d127: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14139d12a: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14139d12e: movabs rdx, 0xe943a5ab30ede4ba`
> LOAD 64-bit constant 0xe943a5ab30ede4ba into rdx (K2 — operand mixing constant)

`[  6] 0x14139d138: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14139d13b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14139d143: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14139d14b: movabs rax, 0x94c9f159f06617de`
> LOAD 64-bit constant 0x94c9f159f06617de into rax (K3 — next-handler jump delta)

`[ 10] 0x14139d155: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14139d158: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x94c9f159f06617de (handler transition)

`[ 12] 0x1403bdb95: jmp 0x140187c80`
> JMP — 0x140187c80

`[ 13] 0x140187c80: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140187c81: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140187c84: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x140187c8b: mov r14, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r14

`[ 17] 0x140187c93: mov r15, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r15

`[ 18] 0x140187c9b: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 19] 0x140187ca3: movabs r9, 0xb9915e5ca52d61a`
> LOAD 64-bit constant 0xb9915e5ca52d61a into r9

`[ 20] 0x140187cad: xor r9, rbx`
> XOR MIX — r9, rbx (hash avalanche step)

`[ 21] 0x140187cb0: lea rdx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xc8]

`[ 22] 0x140187cb7: sub rdx, r14`
> SUBTRACT — rdx, r14

`[ 23] 0x140187cba: movabs rdi, 0x8fd341e9b5c8a053`
> LOAD 64-bit constant 0x8fd341e9b5c8a053 into rdi

`[ 24] 0x140187cc4: sub rdi, r9`
> SUBTRACT — rdi, r9

`[ 25] 0x140187cc7: movabs r8, 0x64d646d76a72769d`
> LOAD 64-bit constant 0x64d646d76a72769d into r8

`[ 26] 0x140187cd1: mov rsi, r15`
> MOV — rsi, r15

`[ 27] 0x140187cd4: xor rsi, r8`
> XOR MIX — rsi, r8 (hash avalanche step)

`[ 28] 0x140187cd7: imul rsi, r8`
> MULTIPLY — rsi, r8 (hash mixing step; produces avalanche)

`[ 29] 0x140187cdb: mov rcx, rsi`
> MOV — rcx, rsi

`[ 30] 0x140187cde: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 31] 0x140187ce2: mov rax, rsi`
> MOV — rax, rsi

`[ 32] 0x140187ce5: shr rax, 0x20`
> BIT SHIFT — rax, 0x20 (hash avalanche step)

`[ 33] 0x140187ce9: shr rax, cl`
> BIT SHIFT — rax, cl (hash avalanche step)

`[ 34] 0x140187cec: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 35] 0x140187cef: movabs r10, 0xba6cce6d62497129`
> LOAD 64-bit constant 0xba6cce6d62497129 into r10

`[ 36] 0x140187cf9: mov r11, r15`
> MOV — r11, r15

`[ 37] 0x140187cfc: xor r11, r10`
> XOR MIX — r11, r10 (hash avalanche step)

`[ 38] 0x140187cff: imul r11, r10`
> MULTIPLY — r11, r10 (hash mixing step; produces avalanche)

`[ 39] 0x140187d03: mov rcx, r11`
> MOV — rcx, r11

`[ 40] 0x140187d06: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 41] 0x140187d0a: mov rsi, r11`
> MOV — rsi, r11

`[ 42] 0x140187d0d: shr rsi, 0x20`
> BIT SHIFT — rsi, 0x20 (hash avalanche step)

`[ 43] 0x140187d11: shr rsi, cl`
> BIT SHIFT — rsi, cl (hash avalanche step)

`[ 44] 0x140187d14: imul rax, r8`
> MULTIPLY — rax, r8 (hash mixing step; produces avalanche)

`[ 45] 0x140187d18: xor rsi, r11`
> XOR MIX — rsi, r11 (hash avalanche step)

`[ 46] 0x140187d1b: imul rsi, r10`
> MULTIPLY — rsi, r10 (hash mixing step; produces avalanche)

`[ 47] 0x140187d1f: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 48] 0x140187d22: movabs r8, 0xc766e1e378d541e2`
> LOAD 64-bit constant 0xc766e1e378d541e2 into r8

`[ 49] 0x140187d2c: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 50] 0x140187d2e: xor r8, rax`
> XOR MIX — r8, rax (hash avalanche step)


## Chain 28: `0x1403f6c5c` (seed=0x5855b03bf88b5215)

`[  1] 0x142c05668: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142c0566c: movabs rcx, 0xd63fbf26094ffd08`
> LOAD 64-bit constant 0xd63fbf26094ffd08 into rcx (K1 — VIP advancement constant)

`[  3] 0x142c05676: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142c05679: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142c0567d: movabs rdx, 0x629ba1b70fc2b0a2`
> LOAD 64-bit constant 0x629ba1b70fc2b0a2 into rdx (K2 — operand mixing constant)

`[  6] 0x142c05687: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142c0568a: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142c05692: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142c0569a: movabs rax, 0xd16a909dfe68b01f`
> LOAD 64-bit constant 0xd16a909dfe68b01f into rax (K3 — next-handler jump delta)

`[ 10] 0x142c056a4: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142c056a7: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd16a909dfe68b01f (handler transition)

`[ 12] 0x140443cff: jmp 0x141e5cf42`
> JMP — 0x141e5cf42

`[ 13] 0x141e5cf42: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141e5cf43: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141e5cf46: sub rsp, 0x98`
> SUBTRACT — rsp, 0x98

`[ 16] 0x141e5cf4d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140443cff)

`[ 17] 0x141e5cf51: mov qword ptr [rbp - 0x38], rax`
> MOV — qword ptr [rbp - 0x38], rax

`[ 18] 0x141e5cf55: mov rax, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rax

`[ 19] 0x141e5cf5a: mov qword ptr [rbp - 0x30], rax`
> MOV — qword ptr [rbp - 0x30], rax

`[ 20] 0x141e5cf5e: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 21] 0x141e5cf66: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 22] 0x141e5cf6d: mov rax, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rax

`[ 23] 0x141e5cf75: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 24] 0x141e5cf7d: movabs rdx, 0x29e54d8e1f44817`
> LOAD 64-bit constant 0x29e54d8e1f44817 into rdx

`[ 25] 0x141e5cf87: xor rdx, r8`
> XOR MIX — rdx, r8 (hash avalanche step)

`[ 26] 0x141e5cf8a: movabs rcx, 0xc7ce7d1992943f6b`
> LOAD 64-bit constant 0xc7ce7d1992943f6b into rcx

`[ 27] 0x141e5cf94: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 28] 0x141e5cf96: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 29] 0x141e5cf99: seta sil`
> SET FLAG BYTE — sil

`[ 30] 0x141e5cf9d: mov r9, rsi`
> MOV — r9, rsi

`[ 31] 0x141e5cfa0: lea rsi, [rbp - 0x98]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x98]

`[ 32] 0x141e5cfa7: sub rsi, rax`
> SUBTRACT — rsi, rax

`[ 33] 0x141e5cfaa: mov rcx, rsi`
> MOV — rcx, rsi

`[ 34] 0x141e5cfad: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 35] 0x141e5cfb0: movabs rdi, 0xb86f052be9ba4a44`
> LOAD 64-bit constant 0xb86f052be9ba4a44 into rdi

`[ 36] 0x141e5cfba: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 37] 0x141e5cfbd: imul rdi, r9`
> MULTIPLY — rdi, r9 (hash mixing step; produces avalanche)

`[ 38] 0x141e5cfc1: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 39] 0x141e5cfc4: movabs rcx, 0x5941913f2b4c91d3`
> LOAD 64-bit constant 0x5941913f2b4c91d3 into rcx

`[ 40] 0x141e5cfce: imul rcx, qword ptr [r12 + 8]`
> MULTIPLY — rcx, qword ptr [r12 + 8] (hash mixing step; produces avalanche)

`[ 41] 0x141e5cfd4: mov qword ptr [rbp - 0x20], rcx`
> MOV — qword ptr [rbp - 0x20], rcx

`[ 42] 0x141e5cfd8: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 43] 0x141e5cfdb: movabs rcx, 0x4c69ab11412fa701`
> LOAD 64-bit constant 0x4c69ab11412fa701 into rcx

`[ 44] 0x141e5cfe5: imul rcx, qword ptr [r12 + 0x30]`
> MULTIPLY — rcx, qword ptr [r12 + 0x30] (hash mixing step; produces avalanche)

`[ 45] 0x141e5cfeb: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 46] 0x141e5cfef: movabs rcx, 0xab42eb25dfaebb4f`
> LOAD 64-bit constant 0xab42eb25dfaebb4f into rcx

`[ 47] 0x141e5cff9: imul rcx, qword ptr [r12 + 0x170]`
> MULTIPLY — rcx, qword ptr [r12 + 0x170] (hash mixing step; produces avalanche)

`[ 48] 0x141e5d002: mov qword ptr [rbp - 0x90], rcx`
> MOV — qword ptr [rbp - 0x90], rcx

`[ 49] 0x141e5d009: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 50] 0x141e5d011: mov qword ptr [rbp - 0x80], r10`
> MOV — qword ptr [rbp - 0x80], r10


## Chain 29: `0x1404647f8` (seed=0x1b86ed1e9d742e37)

`[  1] 0x1416dd372: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1416dd376: movabs rcx, 0x45906c9ee3710c6f`
> LOAD 64-bit constant 0x45906c9ee3710c6f into rcx (K1 — VIP advancement constant)

`[  3] 0x1416dd380: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1416dd383: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1416dd387: movabs rdx, 0x4244f434a53b938`
> LOAD 64-bit constant 0x4244f434a53b938 into rdx (K2 — operand mixing constant)

`[  6] 0x1416dd391: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1416dd394: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1416dd39c: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1416dd3a4: movabs rax, 0x9ee8a6427f57d382`
> LOAD 64-bit constant 0x9ee8a6427f57d382 into rax (K3 — next-handler jump delta)

`[ 10] 0x1416dd3ae: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1416dd3b1: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9ee8a6427f57d382 (handler transition)

`[ 12] 0x1403d4beb: jmp 0x140232147`
> JMP — 0x140232147

`[ 13] 0x140232147: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140232148: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14023214b: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x140232152: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 17] 0x14023215a: mov qword ptr [rbp - 0xb0], r8`
> MOV — qword ptr [rbp - 0xb0], r8

`[ 18] 0x140232161: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x140232169: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 20] 0x140232171: movabs rax, 0xaf349d42bc455f1e`
> LOAD 64-bit constant 0xaf349d42bc455f1e into rax

`[ 21] 0x14023217b: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 22] 0x14023217e: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 23] 0x140232182: movabs rax, 0xaf349d42bc455f1d`
> LOAD 64-bit constant 0xaf349d42bc455f1d into rax

`[ 24] 0x14023218c: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 25] 0x14023218f: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 26] 0x140232192: seta r13b`
> SET FLAG BYTE — r13b

`[ 27] 0x140232196: movabs rcx, 0x5b996692429eb186`
> LOAD 64-bit constant 0x5b996692429eb186 into rcx

`[ 28] 0x1402321a0: xor rcx, rdx`
> XOR MIX — rcx, rdx (hash avalanche step)

`[ 29] 0x1402321a3: mov rax, rdx`
> MOV — rax, rdx

`[ 30] 0x1402321a6: lea r9, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — r9, [rbp - 0xd0]

`[ 31] 0x1402321ad: mov rdx, rsi`
> MOV — rdx, rsi

`[ 32] 0x1402321b0: mov rdi, rsi`
> MOV — rdi, rsi

`[ 33] 0x1402321b3: mov qword ptr [rbp - 0xc8], rsi`
> MOV — qword ptr [rbp - 0xc8], rsi

`[ 34] 0x1402321ba: sub rdx, r9`
> SUBTRACT — rdx, r9

`[ 35] 0x1402321bd: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 36] 0x1402321c0: movabs r10, 0x62ef3a01c4a5b16c`
> LOAD 64-bit constant 0x62ef3a01c4a5b16c into r10

`[ 37] 0x1402321ca: add r10, rcx`
> ARITHMETIC ADD — r10, rcx (accumulator update)

`[ 38] 0x1402321cd: movabs rcx, 0xec92c9b315d173d1`
> LOAD 64-bit constant 0xec92c9b315d173d1 into rcx

`[ 39] 0x1402321d7: xor rcx, rax`
> XOR MIX — rcx, rax (hash avalanche step)

`[ 40] 0x1402321da: movabs rbx, 0x77443ed3b194e173`
> LOAD 64-bit constant 0x77443ed3b194e173 into rbx

`[ 41] 0x1402321e4: add rbx, rcx`
> ARITHMETIC ADD — rbx, rcx (accumulator update)

`[ 42] 0x1402321e7: movabs rcx, 0x2e3295dd7f953719`
> LOAD 64-bit constant 0x2e3295dd7f953719 into rcx

`[ 43] 0x1402321f1: xor rcx, rax`
> XOR MIX — rcx, rax (hash avalanche step)

`[ 44] 0x1402321f4: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 45] 0x1402321f7: movabs r15, 0x1744c94ef9ab3407`
> LOAD 64-bit constant 0x1744c94ef9ab3407 into r15

`[ 46] 0x140232201: add r15, rcx`
> ARITHMETIC ADD — r15, rcx (accumulator update)

`[ 47] 0x140232204: movabs rsi, 0xb6a0d193cbb582f8`
> LOAD 64-bit constant 0xb6a0d193cbb582f8 into rsi

`[ 48] 0x14023220e: xor rsi, rax`
> XOR MIX — rsi, rax (hash avalanche step)

`[ 49] 0x140232211: movabs rcx, 0x40a9dfbf7f3da242`
> LOAD 64-bit constant 0x40a9dfbf7f3da242 into rcx

`[ 50] 0x14023221b: xor rcx, rax`
> XOR MIX — rcx, rax (hash avalanche step)


## Chain 30: `0x14040da84` (seed=0xaaff9b82973417ba)

`[  1] 0x140077f88: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140077f8c: movabs rcx, 0x1f426733f3230e98`
> LOAD 64-bit constant 0x1f426733f3230e98 into rcx (K1 — VIP advancement constant)

`[  3] 0x140077f96: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140077f99: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140077f9d: movabs rdx, 0xf076e3fa0ff7ec9c`
> LOAD 64-bit constant 0xf076e3fa0ff7ec9c into rdx (K2 — operand mixing constant)

`[  6] 0x140077fa7: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x140077faf: movabs rdx, 0xe604ccc09fa0dd82`
> LOAD 64-bit constant 0xe604ccc09fa0dd82 into rdx (K2 — operand mixing constant)

`[  8] 0x140077fb9: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x140077fc1: movabs rdx, 0xfa2b34927420aec1`
> LOAD 64-bit constant 0xfa2b34927420aec1 into rdx (K2 — operand mixing constant)

`[ 10] 0x140077fcb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 11] 0x140077fce: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 12] 0x140077fd6: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 13] 0x140077fde: movabs rax, 0x35bdfd4975eb047e`
> LOAD 64-bit constant 0x35bdfd4975eb047e into rax (K3 — next-handler jump delta)

`[ 14] 0x140077fe8: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 15] 0x140077feb: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x35bdfd4975eb047e (handler transition)

`[ 16] 0x140426893: jmp 0x141990267`
> JMP — 0x141990267

`[ 17] 0x141990267: push rbp`
> PUSH to stack — rbp

`[ 18] 0x141990268: mov rbp, rsp`
> MOV — rbp, rsp

`[ 19] 0x14199026b: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 20] 0x141990272: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 21] 0x14199027a: mov r14, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into r14

`[ 22] 0x141990282: mov rdx, qword ptr [r12 + 0x1a8]`
> LOAD VM context[0x1a8] into rdx

`[ 23] 0x14199028a: movabs rax, 0x489f9fa0234baa1f`
> LOAD 64-bit constant 0x489f9fa0234baa1f into rax

`[ 24] 0x141990294: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 25] 0x141990297: movabs rcx, 0xabd8c36f9d024c75`
> LOAD 64-bit constant 0xabd8c36f9d024c75 into rcx

`[ 26] 0x1419902a1: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 27] 0x1419902a3: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 28] 0x1419902a6: seta sil`
> SET FLAG BYTE — sil

`[ 29] 0x1419902aa: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 30] 0x1419902ae: add rax, r14`
> ARITHMETIC ADD — rax, r14 (accumulator update)

`[ 31] 0x1419902b1: lea rcx, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb0]

`[ 32] 0x1419902b8: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 33] 0x1419902bb: movabs r8, 0xedb54fb5281f66ec`
> LOAD 64-bit constant 0xedb54fb5281f66ec into r8

`[ 34] 0x1419902c5: add r8, rcx`
> ARITHMETIC ADD — r8, rcx (accumulator update)

`[ 35] 0x1419902c8: imul r8, rsi`
> MULTIPLY — r8, rsi (hash mixing step; produces avalanche)

`[ 36] 0x1419902cc: add r8, rax`
> ARITHMETIC ADD — r8, rax (accumulator update)

`[ 37] 0x1419902cf: movabs rax, 0x7a12b5371410155c`
> LOAD 64-bit constant 0x7a12b5371410155c into rax

`[ 38] 0x1419902d9: mov rcx, rdx`
> MOV — rcx, rdx

`[ 39] 0x1419902dc: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 40] 0x1419902df: lea rdx, [rbp - 0xa8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xa8]

`[ 41] 0x1419902e6: sub r14, rdx`
> SUBTRACT — r14, rdx

`[ 42] 0x1419902e9: add rax, r14`
> ARITHMETIC ADD — rax, r14 (accumulator update)

`[ 43] 0x1419902ec: movabs r15, 0x20c79adde0bb3121`
> LOAD 64-bit constant 0x20c79adde0bb3121 into r15

`[ 44] 0x1419902f6: add r15, rax`
> ARITHMETIC ADD — r15, rax (accumulator update)

`[ 45] 0x1419902f9: movabs rax, 0x2635bacbb2a53113`
> LOAD 64-bit constant 0x2635bacbb2a53113 into rax

`[ 46] 0x141990303: mov rdi, r13`
> MOV — rdi, r13

`[ 47] 0x141990306: xor rdi, rax`
> XOR MIX — rdi, rax (hash avalanche step)

`[ 48] 0x141990309: imul rdi, rax`
> MULTIPLY — rdi, rax (hash mixing step; produces avalanche)

`[ 49] 0x14199030d: mov rdx, rdi`
> MOV — rdx, rdi

`[ 50] 0x141990310: shr rdx, 0x3c`
> BIT SHIFT — rdx, 0x3c (hash avalanche step)


## Chain 31: `0x14038ddb8` (seed=0xe742702d67566a1e)

`[  1] 0x14235a376: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14235a37a: movabs rcx, 0x328acc34dc848d9e`
> LOAD 64-bit constant 0x328acc34dc848d9e into rcx (K1 — VIP advancement constant)

`[  3] 0x14235a384: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14235a387: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14235a38b: movabs rdx, 0xa2c6af4f89ac31d3`
> LOAD 64-bit constant 0xa2c6af4f89ac31d3 into rdx (K2 — operand mixing constant)

`[  6] 0x14235a395: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14235a398: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14235a3a0: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14235a3a8: movabs rax, 0xe632c39dbc669b3a`
> LOAD 64-bit constant 0xe632c39dbc669b3a into rax (K3 — next-handler jump delta)

`[ 10] 0x14235a3b2: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14235a3b5: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe632c39dbc669b3a (handler transition)

`[ 12] 0x14041d0b9: jmp 0x141833ae5`
> JMP — 0x141833ae5

`[ 13] 0x141833ae5: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141833ae6: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141833ae9: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 16] 0x141833af0: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x141833af8: mov qword ptr [rbp - 0x28], rsi`
> MOV — qword ptr [rbp - 0x28], rsi

`[ 18] 0x141833afc: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 19] 0x141833b04: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 20] 0x141833b0c: movabs rax, 0xcb04d542ee682691`
> LOAD 64-bit constant 0xcb04d542ee682691 into rax

`[ 21] 0x141833b16: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 22] 0x141833b19: movabs rcx, 0x69ab410751b5cf62`
> LOAD 64-bit constant 0x69ab410751b5cf62 into rcx

`[ 23] 0x141833b23: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 24] 0x141833b26: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 25] 0x141833b2a: movabs rcx, 0x69ab410751b5cf61`
> LOAD 64-bit constant 0x69ab410751b5cf61 into rcx

`[ 26] 0x141833b34: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 27] 0x141833b37: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 28] 0x141833b3a: mov qword ptr [rbp - 0x20], r8`
> MOV — qword ptr [rbp - 0x20], r8

`[ 29] 0x141833b3e: seta r9b`
> SET FLAG BYTE — r9b

`[ 30] 0x141833b42: lea rcx, [rbp - 0x88]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x88]

`[ 31] 0x141833b49: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 32] 0x141833b4c: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 33] 0x141833b4f: movabs rdx, 0x897545af884169d3`
> LOAD 64-bit constant 0x897545af884169d3 into rdx

`[ 34] 0x141833b59: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 35] 0x141833b5c: imul rdx, r9`
> MULTIPLY — rdx, r9 (hash mixing step; produces avalanche)

`[ 36] 0x141833b60: mov qword ptr [rbp - 0x48], r9`
> MOV — qword ptr [rbp - 0x48], r9

`[ 37] 0x141833b64: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)

`[ 38] 0x141833b67: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 39] 0x141833b6a: movabs rcx, 0x33223ad7f5c6f10d`
> LOAD 64-bit constant 0x33223ad7f5c6f10d into rcx

`[ 40] 0x141833b74: xor rcx, r8`
> XOR MIX — rcx, r8 (hash avalanche step)

`[ 41] 0x141833b77: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 42] 0x141833b7f: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 43] 0x141833b82: movabs rsi, 0xd4aa72de7f158d65`
> LOAD 64-bit constant 0xd4aa72de7f158d65 into rsi

`[ 44] 0x141833b8c: xor rsi, r8`
> XOR MIX — rsi, r8 (hash avalanche step)

`[ 45] 0x141833b8f: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 46] 0x141833b92: movabs rcx, 0x12b03c9805c36000`
> LOAD 64-bit constant 0x12b03c9805c36000 into rcx

`[ 47] 0x141833b9c: add rcx, rsi`
> ARITHMETIC ADD — rcx, rsi (accumulator update)

`[ 48] 0x141833b9f: imul rcx, r9`
> MULTIPLY — rcx, r9 (hash mixing step; produces avalanche)

`[ 49] 0x141833ba3: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 50] 0x141833ba6: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx


## Chain 32: `0x14046e453` (seed=0x12bc1fec23dc222f)

`[  1] 0x142258bcc: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142258bd0: movabs rcx, 0x7111c761ffed58d`
> LOAD 64-bit constant 0x7111c761ffed58d into rcx (K1 — VIP advancement constant)

`[  3] 0x142258bda: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142258bdd: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142258be1: movabs rdx, 0x2fb571014240656a`
> LOAD 64-bit constant 0x2fb571014240656a into rdx (K2 — operand mixing constant)

`[  6] 0x142258beb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142258bee: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142258bf6: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142258bfe: movabs rax, 0xe632c39dbc669b3a`
> LOAD 64-bit constant 0xe632c39dbc669b3a into rax (K3 — next-handler jump delta)

`[ 10] 0x142258c08: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142258c0b: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe632c39dbc669b3a (handler transition)

`[ 12] 0x14041d0b9: jmp 0x141833ae5`
> JMP — 0x141833ae5

`[ 13] 0x141833ae5: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141833ae6: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141833ae9: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 16] 0x141833af0: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x141833af8: mov qword ptr [rbp - 0x28], rsi`
> MOV — qword ptr [rbp - 0x28], rsi

`[ 18] 0x141833afc: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 19] 0x141833b04: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 20] 0x141833b0c: movabs rax, 0xcb04d542ee682691`
> LOAD 64-bit constant 0xcb04d542ee682691 into rax

`[ 21] 0x141833b16: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 22] 0x141833b19: movabs rcx, 0x69ab410751b5cf62`
> LOAD 64-bit constant 0x69ab410751b5cf62 into rcx

`[ 23] 0x141833b23: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 24] 0x141833b26: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 25] 0x141833b2a: movabs rcx, 0x69ab410751b5cf61`
> LOAD 64-bit constant 0x69ab410751b5cf61 into rcx

`[ 26] 0x141833b34: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 27] 0x141833b37: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 28] 0x141833b3a: mov qword ptr [rbp - 0x20], r8`
> MOV — qword ptr [rbp - 0x20], r8

`[ 29] 0x141833b3e: seta r9b`
> SET FLAG BYTE — r9b

`[ 30] 0x141833b42: lea rcx, [rbp - 0x88]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x88]

`[ 31] 0x141833b49: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 32] 0x141833b4c: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 33] 0x141833b4f: movabs rdx, 0x897545af884169d3`
> LOAD 64-bit constant 0x897545af884169d3 into rdx

`[ 34] 0x141833b59: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 35] 0x141833b5c: imul rdx, r9`
> MULTIPLY — rdx, r9 (hash mixing step; produces avalanche)

`[ 36] 0x141833b60: mov qword ptr [rbp - 0x48], r9`
> MOV — qword ptr [rbp - 0x48], r9

`[ 37] 0x141833b64: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)

`[ 38] 0x141833b67: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 39] 0x141833b6a: movabs rcx, 0x33223ad7f5c6f10d`
> LOAD 64-bit constant 0x33223ad7f5c6f10d into rcx

`[ 40] 0x141833b74: xor rcx, r8`
> XOR MIX — rcx, r8 (hash avalanche step)

`[ 41] 0x141833b77: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 42] 0x141833b7f: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 43] 0x141833b82: movabs rsi, 0xd4aa72de7f158d65`
> LOAD 64-bit constant 0xd4aa72de7f158d65 into rsi

`[ 44] 0x141833b8c: xor rsi, r8`
> XOR MIX — rsi, r8 (hash avalanche step)

`[ 45] 0x141833b8f: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 46] 0x141833b92: movabs rcx, 0x12b03c9805c36000`
> LOAD 64-bit constant 0x12b03c9805c36000 into rcx

`[ 47] 0x141833b9c: add rcx, rsi`
> ARITHMETIC ADD — rcx, rsi (accumulator update)

`[ 48] 0x141833b9f: imul rcx, r9`
> MULTIPLY — rcx, r9 (hash mixing step; produces avalanche)

`[ 49] 0x141833ba3: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 50] 0x141833ba6: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx


## Chain 33: `0x1403f30f2` (seed=0xf1687e9d5862f555)

`[  1] 0x140085efa: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140085efe: movabs rcx, 0xa768c3fc21705be6`
> LOAD 64-bit constant 0xa768c3fc21705be6 into rcx (K1 — VIP advancement constant)

`[  3] 0x140085f08: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140085f0b: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140085f0f: movabs rdx, 0x452cf9677668bf8c`
> LOAD 64-bit constant 0x452cf9677668bf8c into rdx (K2 — operand mixing constant)

`[  6] 0x140085f19: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140085f1c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140085f24: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140085f2c: movabs rax, 0x672ebd668673c828`
> LOAD 64-bit constant 0x672ebd668673c828 into rax (K3 — next-handler jump delta)

`[ 10] 0x140085f36: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140085f39: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x672ebd668673c828 (handler transition)

`[ 12] 0x140475726: jmp 0x142628972`
> JMP — 0x142628972

`[ 13] 0x142628972: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142628973: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142628976: sub rsp, 0x78`
> SUBTRACT — rsp, 0x78

`[ 16] 0x14262897a: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x142628982: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9

`[ 18] 0x14262898a: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 19] 0x142628992: movabs r8, 0xd555222565b94796`
> LOAD 64-bit constant 0xd555222565b94796 into r8

`[ 20] 0x14262899c: xor r8, r10`
> XOR MIX — r8, r10 (hash avalanche step)

`[ 21] 0x14262899f: movabs rax, 0x3a7da278debf6ca3`
> LOAD 64-bit constant 0x3a7da278debf6ca3 into rax

`[ 22] 0x1426289a9: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 23] 0x1426289ab: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 24] 0x1426289ae: seta dl`
> SET FLAG BYTE — dl

`[ 25] 0x1426289b1: mov rdi, rdx`
> MOV — rdi, rdx

`[ 26] 0x1426289b4: lea rcx, [rbp - 0x78]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x78]

`[ 27] 0x1426289b8: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 28] 0x1426289bb: mov rax, rcx`
> MOV — rax, rcx

`[ 29] 0x1426289be: sub rax, r8`
> SUBTRACT — rax, r8

`[ 30] 0x1426289c1: movabs rdx, 0xe3c05a21ab3fbf5a`
> LOAD 64-bit constant 0xe3c05a21ab3fbf5a into rdx

`[ 31] 0x1426289cb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 32] 0x1426289ce: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 33] 0x1426289d2: mov rbx, rdi`
> MOV — rbx, rdi

`[ 34] 0x1426289d5: mov qword ptr [rbp - 0x20], rdi`
> MOV — qword ptr [rbp - 0x20], rdi

`[ 35] 0x1426289d9: add r8, rsi`
> ARITHMETIC ADD — r8, rsi (accumulator update)

`[ 36] 0x1426289dc: mov rdi, rsi`
> MOV — rdi, rsi

`[ 37] 0x1426289df: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 38] 0x1426289e3: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 39] 0x1426289e6: movabs rdx, 0xcb0196e6dff9133b`
> LOAD 64-bit constant 0xcb0196e6dff9133b into rdx

`[ 40] 0x1426289f0: xor rdx, r10`
> XOR MIX — rdx, r10 (hash avalanche step)

`[ 41] 0x1426289f3: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 42] 0x1426289fb: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 43] 0x1426289fe: movabs rsi, 0xbcb349e3d944dde6`
> LOAD 64-bit constant 0xbcb349e3d944dde6 into rsi

`[ 44] 0x142628a08: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 45] 0x142628a0b: movabs r11, 0x92424bd843731bac`
> LOAD 64-bit constant 0x92424bd843731bac into r11

`[ 46] 0x142628a15: add r11, rsi`
> ARITHMETIC ADD — r11, rsi (accumulator update)

`[ 47] 0x142628a18: mov r14, r11`
> MOV — r14, r11

`[ 48] 0x142628a1b: movabs r11, 0xa6c22b73907a8561`
> LOAD 64-bit constant 0xa6c22b73907a8561 into r11

`[ 49] 0x142628a25: xor r11, r10`
> XOR MIX — r11, r10 (hash avalanche step)

`[ 50] 0x142628a28: sub rcx, r11`
> SUBTRACT — rcx, r11


## Chain 34: `0x14040d18c` (seed=0xc3c8b67da2a58fcd)

`[  1] 0x14270d66a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14270d66e: movabs rcx, 0xd5088c1bd72dc16e`
> LOAD 64-bit constant 0xd5088c1bd72dc16e into rcx (K1 — VIP advancement constant)

`[  3] 0x14270d678: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14270d67b: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14270d67f: movabs rdx, 0x2c5c2e45d9f5711a`
> LOAD 64-bit constant 0x2c5c2e45d9f5711a into rdx (K2 — operand mixing constant)

`[  6] 0x14270d689: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14270d68c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14270d694: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14270d69c: movabs rax, 0x672ebd668673c828`
> LOAD 64-bit constant 0x672ebd668673c828 into rax (K3 — next-handler jump delta)

`[ 10] 0x14270d6a6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14270d6a9: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x672ebd668673c828 (handler transition)

`[ 12] 0x140475726: jmp 0x142628972`
> JMP — 0x142628972

`[ 13] 0x142628972: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142628973: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142628976: sub rsp, 0x78`
> SUBTRACT — rsp, 0x78

`[ 16] 0x14262897a: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x142628982: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9

`[ 18] 0x14262898a: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 19] 0x142628992: movabs r8, 0xd555222565b94796`
> LOAD 64-bit constant 0xd555222565b94796 into r8

`[ 20] 0x14262899c: xor r8, r10`
> XOR MIX — r8, r10 (hash avalanche step)

`[ 21] 0x14262899f: movabs rax, 0x3a7da278debf6ca3`
> LOAD 64-bit constant 0x3a7da278debf6ca3 into rax

`[ 22] 0x1426289a9: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 23] 0x1426289ab: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 24] 0x1426289ae: seta dl`
> SET FLAG BYTE — dl

`[ 25] 0x1426289b1: mov rdi, rdx`
> MOV — rdi, rdx

`[ 26] 0x1426289b4: lea rcx, [rbp - 0x78]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x78]

`[ 27] 0x1426289b8: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 28] 0x1426289bb: mov rax, rcx`
> MOV — rax, rcx

`[ 29] 0x1426289be: sub rax, r8`
> SUBTRACT — rax, r8

`[ 30] 0x1426289c1: movabs rdx, 0xe3c05a21ab3fbf5a`
> LOAD 64-bit constant 0xe3c05a21ab3fbf5a into rdx

`[ 31] 0x1426289cb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 32] 0x1426289ce: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 33] 0x1426289d2: mov rbx, rdi`
> MOV — rbx, rdi

`[ 34] 0x1426289d5: mov qword ptr [rbp - 0x20], rdi`
> MOV — qword ptr [rbp - 0x20], rdi

`[ 35] 0x1426289d9: add r8, rsi`
> ARITHMETIC ADD — r8, rsi (accumulator update)

`[ 36] 0x1426289dc: mov rdi, rsi`
> MOV — rdi, rsi

`[ 37] 0x1426289df: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 38] 0x1426289e3: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 39] 0x1426289e6: movabs rdx, 0xcb0196e6dff9133b`
> LOAD 64-bit constant 0xcb0196e6dff9133b into rdx

`[ 40] 0x1426289f0: xor rdx, r10`
> XOR MIX — rdx, r10 (hash avalanche step)

`[ 41] 0x1426289f3: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 42] 0x1426289fb: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 43] 0x1426289fe: movabs rsi, 0xbcb349e3d944dde6`
> LOAD 64-bit constant 0xbcb349e3d944dde6 into rsi

`[ 44] 0x142628a08: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 45] 0x142628a0b: movabs r11, 0x92424bd843731bac`
> LOAD 64-bit constant 0x92424bd843731bac into r11

`[ 46] 0x142628a15: add r11, rsi`
> ARITHMETIC ADD — r11, rsi (accumulator update)

`[ 47] 0x142628a18: mov r14, r11`
> MOV — r14, r11

`[ 48] 0x142628a1b: movabs r11, 0xa6c22b73907a8561`
> LOAD 64-bit constant 0xa6c22b73907a8561 into r11

`[ 49] 0x142628a25: xor r11, r10`
> XOR MIX — r11, r10 (hash avalanche step)

`[ 50] 0x142628a28: sub rcx, r11`
> SUBTRACT — rcx, r11


## Chain 35: `0x140498006` (seed=0xa9a4fbeb857d2ddb)

`[  1] 0x141bd9511: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141bd9515: movabs rcx, 0x40903bb11b94ab05`
> LOAD 64-bit constant 0x40903bb11b94ab05 into rcx (K1 — VIP advancement constant)

`[  3] 0x141bd951f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141bd9522: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141bd9526: movabs rdx, 0xe45dce08eb54e17c`
> LOAD 64-bit constant 0xe45dce08eb54e17c into rdx (K2 — operand mixing constant)

`[  6] 0x141bd9530: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141bd9533: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141bd953b: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141bd9543: movabs rax, 0x15cac8635f2a1b62`
> LOAD 64-bit constant 0x15cac8635f2a1b62 into rax (K3 — next-handler jump delta)

`[ 10] 0x141bd954d: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141bd9550: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x15cac8635f2a1b62 (handler transition)

`[ 12] 0x1403c3205: jmp 0x1401ac084`
> JMP — 0x1401ac084

`[ 13] 0x1401ac084: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1401ac085: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1401ac088: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 16] 0x1401ac08f: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 17] 0x1401ac097: movabs rcx, 0x119a39738996d728`
> LOAD 64-bit constant 0x119a39738996d728 into rcx

`[ 18] 0x1401ac0a1: xor rcx, rbx`
> XOR MIX — rcx, rbx (hash avalanche step)

`[ 19] 0x1401ac0a4: add rcx, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xa8] (accumulator update)

`[ 20] 0x1401ac0ac: mov rax, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rax

`[ 21] 0x1401ac0b4: lea rdx, [rbp - 0x40]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0x40]

`[ 22] 0x1401ac0b8: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 23] 0x1401ac0bb: movabs rdi, 0x9f98f087f944d877`
> LOAD 64-bit constant 0x9f98f087f944d877 into rdi

`[ 24] 0x1401ac0c5: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 25] 0x1401ac0c8: movabs rdx, 0x9659625d4095088b`
> LOAD 64-bit constant 0x9659625d4095088b into rdx

`[ 26] 0x1401ac0d2: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 27] 0x1401ac0d4: cmp rbx, rdx`
> COMPARE — rbx, rdx (condition flag setup)

`[ 28] 0x1401ac0d7: seta sil`
> SET FLAG BYTE — sil

`[ 29] 0x1401ac0db: movabs rdx, 0x7b82996a6a186d45`
> LOAD 64-bit constant 0x7b82996a6a186d45 into rdx

`[ 30] 0x1401ac0e5: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 31] 0x1401ac0e8: cmp rbx, rdx`
> COMPARE — rbx, rdx (condition flag setup)

`[ 32] 0x1401ac0eb: seta r10b`
> SET FLAG BYTE — r10b

`[ 33] 0x1401ac0ef: movabs rdx, 0x7b82996a6a186d46`
> LOAD 64-bit constant 0x7b82996a6a186d46 into rdx

`[ 34] 0x1401ac0f9: cmp rbx, rdx`
> COMPARE — rbx, rdx (condition flag setup)

`[ 35] 0x1401ac0fc: setb dl`
> SET FLAG BYTE — dl

`[ 36] 0x1401ac0ff: mov byte ptr [rbp - 0x30], dl`
> MOV — byte ptr [rbp - 0x30], dl

`[ 37] 0x1401ac102: or dl, sil`
> BITWISE OR — dl, sil

`[ 38] 0x1401ac105: mov r13, rsi`
> MOV — r13, rsi

`[ 39] 0x1401ac108: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 40] 0x1401ac10c: movzx edx, dl`
> MOVZX — edx, dl

`[ 41] 0x1401ac10f: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 42] 0x1401ac113: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 43] 0x1401ac116: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 44] 0x1401ac11a: movabs rdx, 0x48f9372c08c4faa`
> LOAD 64-bit constant 0x48f9372c08c4faa into rdx

`[ 45] 0x1401ac124: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 46] 0x1401ac127: movabs r9, 0xce4add14b2a45465`
> LOAD 64-bit constant 0xce4add14b2a45465 into r9

`[ 47] 0x1401ac131: mov r11, rax`
> MOV — r11, rax

`[ 48] 0x1401ac134: xor r11, r9`
> XOR MIX — r11, r9 (hash avalanche step)

`[ 49] 0x1401ac137: imul r11, r9`
> MULTIPLY — r11, r9 (hash mixing step; produces avalanche)

`[ 50] 0x1401ac13b: mov rcx, r11`
> MOV — rcx, r11


## Chain 36: `0x14040dd2a` (seed=0x3e6a1b7dd7600e00)

`[  1] 0x14236a191: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14236a195: movabs rcx, 0xc401a418eafe11e8`
> LOAD 64-bit constant 0xc401a418eafe11e8 into rcx (K1 — VIP advancement constant)

`[  3] 0x14236a19f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14236a1a2: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14236a1a6: movabs rdx, 0xdcc3c2ed15eff263`
> LOAD 64-bit constant 0xdcc3c2ed15eff263 into rdx (K2 — operand mixing constant)

`[  6] 0x14236a1b0: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14236a1b3: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14236a1bb: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14236a1c3: movabs rax, 0xfd9440693ddb733d`
> LOAD 64-bit constant 0xfd9440693ddb733d into rax (K3 — next-handler jump delta)

`[ 10] 0x14236a1cd: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14236a1d0: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xfd9440693ddb733d (handler transition)

`[ 12] 0x14039d0e8: jmp 0x1400931ab`
> JMP — 0x1400931ab

`[ 13] 0x1400931ab: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400931ac: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400931af: sub rsp, 0x78`
> SUBTRACT — rsp, 0x78

`[ 16] 0x1400931b3: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14039d0e8)

`[ 17] 0x1400931b7: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 18] 0x1400931bb: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1400931c0: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 20] 0x1400931c4: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1400931c9: mov qword ptr [rbp - 0x68], rax`
> MOV — qword ptr [rbp - 0x68], rax

`[ 22] 0x1400931cd: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 23] 0x1400931d5: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 24] 0x1400931d9: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 25] 0x1400931e1: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 26] 0x1400931e9: movabs rdx, 0xeb6ce2a770a6e1e1`
> LOAD 64-bit constant 0xeb6ce2a770a6e1e1 into rdx

`[ 27] 0x1400931f3: xor rdx, r13`
> XOR MIX — rdx, r13 (hash avalanche step)

`[ 28] 0x1400931f6: movabs rax, 0x3a01c897ad3cea22`
> LOAD 64-bit constant 0x3a01c897ad3cea22 into rax

`[ 29] 0x140093200: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 30] 0x140093203: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 31] 0x140093207: movabs rsi, 0x3a01c897ad3cea21`
> LOAD 64-bit constant 0x3a01c897ad3cea21 into rsi

`[ 32] 0x140093211: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 33] 0x140093213: cmp r13, rsi`
> COMPARE — r13, rsi (condition flag setup)

`[ 34] 0x140093216: seta al`
> SET FLAG BYTE — al

`[ 35] 0x140093219: lea rsi, [rbp - 0x78]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x78]

`[ 36] 0x14009321d: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 37] 0x140093220: mov rdi, rsi`
> MOV — rdi, rsi

`[ 38] 0x140093223: sub rdi, rdx`
> SUBTRACT — rdi, rdx

`[ 39] 0x140093226: movabs r8, 0xf0413ccd9df6e14a`
> LOAD 64-bit constant 0xf0413ccd9df6e14a into r8

`[ 40] 0x140093230: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)

`[ 41] 0x140093233: imul r8, rax`
> MULTIPLY — r8, rax (hash mixing step; produces avalanche)

`[ 42] 0x140093237: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 43] 0x14009323a: add rdx, r8`
> ARITHMETIC ADD — rdx, r8 (accumulator update)

`[ 44] 0x14009323d: movabs rdi, 0x96fb98730bb1c9b4`
> LOAD 64-bit constant 0x96fb98730bb1c9b4 into rdi

`[ 45] 0x140093247: xor rdi, r13`
> XOR MIX — rdi, r13 (hash avalanche step)

`[ 46] 0x14009324a: movabs r8, 0x7e66b1974fba0daa`
> LOAD 64-bit constant 0x7e66b1974fba0daa into r8

`[ 47] 0x140093254: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)

`[ 48] 0x140093257: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 49] 0x14009325f: mov qword ptr [rbp - 0x30], r9`
> MOV — qword ptr [rbp - 0x30], r9

`[ 50] 0x140093263: mov rdi, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rdi


## Chain 37: `0x14047ef34` (seed=0x18e56c517cc5a377)

`[  1] 0x140246f5c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140246f60: movabs rcx, 0xe986534545987c71`
> LOAD 64-bit constant 0xe986534545987c71 into rcx (K1 — VIP advancement constant)

`[  3] 0x140246f6a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140246f6d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140246f71: movabs rdx, 0x2769c9c69fa49c7a`
> LOAD 64-bit constant 0x2769c9c69fa49c7a into rdx (K2 — operand mixing constant)

`[  6] 0x140246f7b: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140246f7e: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140246f86: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140246f8e: movabs rax, 0xfd9440693ddb733d`
> LOAD 64-bit constant 0xfd9440693ddb733d into rax (K3 — next-handler jump delta)

`[ 10] 0x140246f98: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140246f9b: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xfd9440693ddb733d (handler transition)

`[ 12] 0x14039d0e8: jmp 0x1400931ab`
> JMP — 0x1400931ab

`[ 13] 0x1400931ab: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400931ac: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400931af: sub rsp, 0x78`
> SUBTRACT — rsp, 0x78

`[ 16] 0x1400931b3: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14039d0e8)

`[ 17] 0x1400931b7: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 18] 0x1400931bb: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1400931c0: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 20] 0x1400931c4: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1400931c9: mov qword ptr [rbp - 0x68], rax`
> MOV — qword ptr [rbp - 0x68], rax

`[ 22] 0x1400931cd: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 23] 0x1400931d5: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 24] 0x1400931d9: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 25] 0x1400931e1: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 26] 0x1400931e9: movabs rdx, 0xeb6ce2a770a6e1e1`
> LOAD 64-bit constant 0xeb6ce2a770a6e1e1 into rdx

`[ 27] 0x1400931f3: xor rdx, r13`
> XOR MIX — rdx, r13 (hash avalanche step)

`[ 28] 0x1400931f6: movabs rax, 0x3a01c897ad3cea22`
> LOAD 64-bit constant 0x3a01c897ad3cea22 into rax

`[ 29] 0x140093200: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 30] 0x140093203: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 31] 0x140093207: movabs rsi, 0x3a01c897ad3cea21`
> LOAD 64-bit constant 0x3a01c897ad3cea21 into rsi

`[ 32] 0x140093211: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 33] 0x140093213: cmp r13, rsi`
> COMPARE — r13, rsi (condition flag setup)

`[ 34] 0x140093216: seta al`
> SET FLAG BYTE — al

`[ 35] 0x140093219: lea rsi, [rbp - 0x78]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x78]

`[ 36] 0x14009321d: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 37] 0x140093220: mov rdi, rsi`
> MOV — rdi, rsi

`[ 38] 0x140093223: sub rdi, rdx`
> SUBTRACT — rdi, rdx

`[ 39] 0x140093226: movabs r8, 0xf0413ccd9df6e14a`
> LOAD 64-bit constant 0xf0413ccd9df6e14a into r8

`[ 40] 0x140093230: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)

`[ 41] 0x140093233: imul r8, rax`
> MULTIPLY — r8, rax (hash mixing step; produces avalanche)

`[ 42] 0x140093237: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 43] 0x14009323a: add rdx, r8`
> ARITHMETIC ADD — rdx, r8 (accumulator update)

`[ 44] 0x14009323d: movabs rdi, 0x96fb98730bb1c9b4`
> LOAD 64-bit constant 0x96fb98730bb1c9b4 into rdi

`[ 45] 0x140093247: xor rdi, r13`
> XOR MIX — rdi, r13 (hash avalanche step)

`[ 46] 0x14009324a: movabs r8, 0x7e66b1974fba0daa`
> LOAD 64-bit constant 0x7e66b1974fba0daa into r8

`[ 47] 0x140093254: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)

`[ 48] 0x140093257: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 49] 0x14009325f: mov qword ptr [rbp - 0x30], r9`
> MOV — qword ptr [rbp - 0x30], r9

`[ 50] 0x140093263: mov rdi, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rdi


## Chain 38: `0x1403c4c45` (seed=0x4cd6823b243306e)

`[  1] 0x1412ada04: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1412ada08: movabs rcx, 0x510285fb3d4a9c14`
> LOAD 64-bit constant 0x510285fb3d4a9c14 into rcx (K1 — VIP advancement constant)

`[  3] 0x1412ada12: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1412ada15: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1412ada19: movabs rdx, 0x6dec6d8e9e0227eb`
> LOAD 64-bit constant 0x6dec6d8e9e0227eb into rdx (K2 — operand mixing constant)

`[  6] 0x1412ada23: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1412ada26: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1412ada2e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1412ada36: movabs rax, 0xaa3011e110b08b3e`
> LOAD 64-bit constant 0xaa3011e110b08b3e into rax (K3 — next-handler jump delta)

`[ 10] 0x1412ada40: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1412ada43: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xaa3011e110b08b3e (handler transition)

`[ 12] 0x1403e9583: jmp 0x1410ccce2`
> JMP — 0x1410ccce2

`[ 13] 0x1410ccce2: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1410ccce3: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1410ccce6: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 16] 0x1410ccced: mov rax, qword ptr [r12 + 0x18]`
> LOAD VM context[0x18] into rax

`[ 17] 0x1410cccf2: mov qword ptr [rbp - 0x20], rax`
> MOV — qword ptr [rbp - 0x20], rax

`[ 18] 0x1410cccf6: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x10000000)

`[ 19] 0x1410cccfa: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 20] 0x1410cccfe: mov rax, qword ptr [r12 + 0x10]`
> LOAD VM context[0x10] into rax

`[ 21] 0x1410ccd03: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 22] 0x1410ccd07: mov r9, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r9

`[ 23] 0x1410ccd0f: mov rdi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdi (dispatcher base — adds base to compute next-handler address)

`[ 24] 0x1410ccd17: mov qword ptr [rbp - 0xe8], rdi`
> MOV — qword ptr [rbp - 0xe8], rdi

`[ 25] 0x1410ccd1e: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 26] 0x1410ccd26: movabs rax, 0xfada59f976801a3`
> LOAD 64-bit constant 0xfada59f976801a3 into rax

`[ 27] 0x1410ccd30: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 28] 0x1410ccd33: movabs rcx, 0xb7e59f62fde62214`
> LOAD 64-bit constant 0xb7e59f62fde62214 into rcx

`[ 29] 0x1410ccd3d: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 30] 0x1410ccd40: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 31] 0x1410ccd44: movabs rcx, 0xb7e59f62fde62213`
> LOAD 64-bit constant 0xb7e59f62fde62213 into rcx

`[ 32] 0x1410ccd4e: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 33] 0x1410ccd51: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 34] 0x1410ccd54: seta r11b`
> SET FLAG BYTE — r11b

`[ 35] 0x1410ccd58: lea rsi, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xf0]

`[ 36] 0x1410ccd5f: mov rcx, rsi`
> MOV — rcx, rsi

`[ 37] 0x1410ccd62: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 38] 0x1410ccd65: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 39] 0x1410ccd68: movabs rdx, 0x7d14702dc72d59f2`
> LOAD 64-bit constant 0x7d14702dc72d59f2 into rdx

`[ 40] 0x1410ccd72: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 41] 0x1410ccd75: imul rdx, r11`
> MULTIPLY — rdx, r11 (hash mixing step; produces avalanche)

`[ 42] 0x1410ccd79: add rax, r9`
> ARITHMETIC ADD — rax, r9 (accumulator update)

`[ 43] 0x1410ccd7c: mov qword ptr [rbp - 0x40], r9`
> MOV — qword ptr [rbp - 0x40], r9

`[ 44] 0x1410ccd80: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 45] 0x1410ccd83: movabs rcx, 0x6ae890ab27c273f5`
> LOAD 64-bit constant 0x6ae890ab27c273f5 into rcx

`[ 46] 0x1410ccd8d: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 47] 0x1410ccd90: movabs rdx, 0xe7aebae6887a4279`
> LOAD 64-bit constant 0xe7aebae6887a4279 into rdx

`[ 48] 0x1410ccd9a: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 49] 0x1410ccd9d: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 50] 0x1410ccda0: mov rcx, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rcx


## Chain 39: `0x14038fb8a` (seed=0x534c04508e6b3d3d)

`[  1] 0x14015b12a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14015b12e: movabs rcx, 0x50835c2b780d8edb`
> LOAD 64-bit constant 0x50835c2b780d8edb into rcx (K1 — VIP advancement constant)

`[  3] 0x14015b138: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14015b13b: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14015b13f: movabs rdx, 0x34c160821f28f584`
> LOAD 64-bit constant 0x34c160821f28f584 into rdx (K2 — operand mixing constant)

`[  6] 0x14015b149: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14015b14c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14015b154: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14015b15c: movabs rax, 0x5c309f83f9cec6b4`
> LOAD 64-bit constant 0x5c309f83f9cec6b4 into rax (K3 — next-handler jump delta)

`[ 10] 0x14015b166: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14015b169: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x5c309f83f9cec6b4 (handler transition)

`[ 12] 0x14047d08f: jmp 0x1427117e3`
> JMP — 0x1427117e3

`[ 13] 0x1427117e3: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1427117e4: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1427117e7: sub rsp, 0x90`
> SUBTRACT — rsp, 0x90

`[ 16] 0x1427117ee: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 17] 0x1427117f6: movabs rax, 0xaf6c054b469d154c`
> LOAD 64-bit constant 0xaf6c054b469d154c into rax

`[ 18] 0x142711800: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 19] 0x142711803: movabs rcx, 0x44be604c52c7ea03`
> LOAD 64-bit constant 0x44be604c52c7ea03 into rcx

`[ 20] 0x14271180d: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 21] 0x14271180f: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 22] 0x142711812: seta dl`
> SET FLAG BYTE — dl

`[ 23] 0x142711815: mov r8, r12`
> MOV — r8, r12

`[ 24] 0x142711818: mov r12, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r12

`[ 25] 0x142711820: add rax, qword ptr [r8 + 0xf8]`
> ARITHMETIC ADD — rax, qword ptr [r8 + 0xf8] (accumulator update)

`[ 26] 0x142711827: lea rcx, [rbp - 0x1e]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x1e]

`[ 27] 0x14271182b: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 28] 0x14271182e: movabs r14, 0x8ee12737240426d1`
> LOAD 64-bit constant 0x8ee12737240426d1 into r14

`[ 29] 0x142711838: add r14, rcx`
> ARITHMETIC ADD — r14, rcx (accumulator update)

`[ 30] 0x14271183b: imul r14, rdx`
> MULTIPLY — r14, rdx (hash mixing step; produces avalanche)

`[ 31] 0x14271183f: mov r15, rdx`
> MOV — r15, rdx

`[ 32] 0x142711842: add r14, rax`
> ARITHMETIC ADD — r14, rax (accumulator update)

`[ 33] 0x142711845: mov ecx, 0x1fff`
> MOV — ecx, 0x1fff

`[ 34] 0x14271184a: mov eax, r12d`
> MOV — eax, r12d

`[ 35] 0x14271184d: and eax, ecx`
> BITWISE AND — eax, ecx

`[ 36] 0x14271184f: mov edx, r12d`
> MOV — edx, r12d

`[ 37] 0x142711852: and edx, 0x4df`
> BITWISE AND — edx, 0x4df

`[ 38] 0x142711858: add edx, edx`
> ARITHMETIC ADD — edx, edx (accumulator update)

`[ 39] 0x14271185a: lea r9d, [r12 + 0x14df]`
> COMPUTE EFFECTIVE ADDRESS — r9d, [r12 + 0x14df]

`[ 40] 0x142711862: and r9d, ecx`
> BITWISE AND — r9d, ecx

`[ 41] 0x142711865: neg edx`
> NEG — edx

`[ 42] 0x142711867: lea ebx, [r12 + rdx]`
> COMPUTE EFFECTIVE ADDRESS — ebx, [r12 + rdx]

`[ 43] 0x14271186b: add ebx, 0x14df`
> ARITHMETIC ADD — ebx, 0x14df (accumulator update)

`[ 44] 0x142711871: and ebx, ecx`
> BITWISE AND — ebx, ecx

`[ 45] 0x142711873: mov edx, r12d`
> MOV — edx, r12d

`[ 46] 0x142711876: shr edx, 0xd`
> BIT SHIFT — edx, 0xd (hash avalanche step)

`[ 47] 0x142711879: mov esi, edx`
> MOV — esi, edx

`[ 48] 0x14271187b: and esi, ecx`
> BITWISE AND — esi, ecx

`[ 49] 0x14271187d: mov edi, r12d`
> MOV — edi, r12d

`[ 50] 0x142711880: shr edi, 0xc`
> BIT SHIFT — edi, 0xc (hash avalanche step)


## Chain 40: `0x1403a6c2a` (seed=0x16f0921280debf41)

`[  1] 0x1402352ad: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1402352b1: movabs rcx, 0x8cdece69859a0cd7`
> LOAD 64-bit constant 0x8cdece69859a0cd7 into rcx (K1 — VIP advancement constant)

`[  3] 0x1402352bb: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1402352be: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1402352c2: movabs rdx, 0xa9c9069e1ba647e`
> LOAD 64-bit constant 0xa9c9069e1ba647e into rdx (K2 — operand mixing constant)

`[  6] 0x1402352cc: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1402352cf: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1402352d7: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1402352df: movabs rax, 0x5c309f83f9cec6b4`
> LOAD 64-bit constant 0x5c309f83f9cec6b4 into rax (K3 — next-handler jump delta)

`[ 10] 0x1402352e9: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1402352ec: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x5c309f83f9cec6b4 (handler transition)

`[ 12] 0x14047d08f: jmp 0x1427117e3`
> JMP — 0x1427117e3

`[ 13] 0x1427117e3: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1427117e4: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1427117e7: sub rsp, 0x90`
> SUBTRACT — rsp, 0x90

`[ 16] 0x1427117ee: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 17] 0x1427117f6: movabs rax, 0xaf6c054b469d154c`
> LOAD 64-bit constant 0xaf6c054b469d154c into rax

`[ 18] 0x142711800: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 19] 0x142711803: movabs rcx, 0x44be604c52c7ea03`
> LOAD 64-bit constant 0x44be604c52c7ea03 into rcx

`[ 20] 0x14271180d: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 21] 0x14271180f: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 22] 0x142711812: seta dl`
> SET FLAG BYTE — dl

`[ 23] 0x142711815: mov r8, r12`
> MOV — r8, r12

`[ 24] 0x142711818: mov r12, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r12

`[ 25] 0x142711820: add rax, qword ptr [r8 + 0xf8]`
> ARITHMETIC ADD — rax, qword ptr [r8 + 0xf8] (accumulator update)

`[ 26] 0x142711827: lea rcx, [rbp - 0x1e]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x1e]

`[ 27] 0x14271182b: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 28] 0x14271182e: movabs r14, 0x8ee12737240426d1`
> LOAD 64-bit constant 0x8ee12737240426d1 into r14

`[ 29] 0x142711838: add r14, rcx`
> ARITHMETIC ADD — r14, rcx (accumulator update)

`[ 30] 0x14271183b: imul r14, rdx`
> MULTIPLY — r14, rdx (hash mixing step; produces avalanche)

`[ 31] 0x14271183f: mov r15, rdx`
> MOV — r15, rdx

`[ 32] 0x142711842: add r14, rax`
> ARITHMETIC ADD — r14, rax (accumulator update)

`[ 33] 0x142711845: mov ecx, 0x1fff`
> MOV — ecx, 0x1fff

`[ 34] 0x14271184a: mov eax, r12d`
> MOV — eax, r12d

`[ 35] 0x14271184d: and eax, ecx`
> BITWISE AND — eax, ecx

`[ 36] 0x14271184f: mov edx, r12d`
> MOV — edx, r12d

`[ 37] 0x142711852: and edx, 0x4df`
> BITWISE AND — edx, 0x4df

`[ 38] 0x142711858: add edx, edx`
> ARITHMETIC ADD — edx, edx (accumulator update)

`[ 39] 0x14271185a: lea r9d, [r12 + 0x14df]`
> COMPUTE EFFECTIVE ADDRESS — r9d, [r12 + 0x14df]

`[ 40] 0x142711862: and r9d, ecx`
> BITWISE AND — r9d, ecx

`[ 41] 0x142711865: neg edx`
> NEG — edx

`[ 42] 0x142711867: lea ebx, [r12 + rdx]`
> COMPUTE EFFECTIVE ADDRESS — ebx, [r12 + rdx]

`[ 43] 0x14271186b: add ebx, 0x14df`
> ARITHMETIC ADD — ebx, 0x14df (accumulator update)

`[ 44] 0x142711871: and ebx, ecx`
> BITWISE AND — ebx, ecx

`[ 45] 0x142711873: mov edx, r12d`
> MOV — edx, r12d

`[ 46] 0x142711876: shr edx, 0xd`
> BIT SHIFT — edx, 0xd (hash avalanche step)

`[ 47] 0x142711879: mov esi, edx`
> MOV — esi, edx

`[ 48] 0x14271187b: and esi, ecx`
> BITWISE AND — esi, ecx

`[ 49] 0x14271187d: mov edi, r12d`
> MOV — edi, r12d

`[ 50] 0x142711880: shr edi, 0xc`
> BIT SHIFT — edi, 0xc (hash avalanche step)


## Chain 41: `0x140407218` (seed=0xd04fd6649b899b1c)

`[  1] 0x1429dcacb: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1429dcacf: movabs rcx, 0xa698dd4d37a580c`
> LOAD 64-bit constant 0xa698dd4d37a580c into rcx (K1 — VIP advancement constant)

`[  3] 0x1429dcad9: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1429dcadc: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1429dcae0: movabs rdx, 0x1e3d40e085fab1b6`
> LOAD 64-bit constant 0x1e3d40e085fab1b6 into rdx (K2 — operand mixing constant)

`[  6] 0x1429dcaea: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1429dcaf2: movabs rdx, 0x17c5d4fdcd7ed969`
> LOAD 64-bit constant 0x17c5d4fdcd7ed969 into rdx (K2 — operand mixing constant)

`[  8] 0x1429dcafc: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1429dcaff: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1429dcb07: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1429dcb0f: movabs rax, 0x25469bc6913dacdf`
> LOAD 64-bit constant 0x25469bc6913dacdf into rax (K3 — next-handler jump delta)

`[ 12] 0x1429dcb19: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1429dcb1c: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x25469bc6913dacdf (handler transition)

`[ 14] 0x14041ddca: jmp 0x141854012`
> JMP — 0x141854012

`[ 15] 0x141854012: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141854013: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141854016: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 18] 0x14185401d: mov rax, r12`
> MOV — rax, r12

`[ 19] 0x141854020: mov qword ptr [rbp - 0x68], r12`
> MOV — qword ptr [rbp - 0x68], r12

`[ 20] 0x141854024: mov r15, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r15

`[ 21] 0x14185402c: mov r12, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r12

`[ 22] 0x141854034: mov rcx, qword ptr [rax + 0x1a0]`
> MOV — rcx, qword ptr [rax + 0x1a0]

`[ 23] 0x14185403b: mov qword ptr [rbp - 0x18], rcx`
> MOV — qword ptr [rbp - 0x18], rcx

`[ 24] 0x14185403f: movabs rax, 0xd1073de3da15a064`
> LOAD 64-bit constant 0xd1073de3da15a064 into rax

`[ 25] 0x141854049: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 26] 0x14185404c: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 27] 0x141854050: movabs rax, 0xd1073de3da15a063`
> LOAD 64-bit constant 0xd1073de3da15a063 into rax

`[ 28] 0x14185405a: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 29] 0x14185405c: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 30] 0x14185405f: seta dl`
> SET FLAG BYTE — dl

`[ 31] 0x141854062: mov rsi, rdx`
> MOV — rsi, rdx

`[ 32] 0x141854065: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 33] 0x141854069: movabs rax, 0x788c642d67e6e2bd`
> LOAD 64-bit constant 0x788c642d67e6e2bd into rax

`[ 34] 0x141854073: xor rax, rcx`
> XOR MIX — rax, rcx (hash avalanche step)

`[ 35] 0x141854076: lea rdx, [rbp - 0x88]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0x88]

`[ 36] 0x14185407d: mov rcx, r15`
> MOV — rcx, r15

`[ 37] 0x141854080: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 38] 0x141854083: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 39] 0x141854086: movabs rax, 0x6f6630b0f11169d0`
> LOAD 64-bit constant 0x6f6630b0f11169d0 into rax

`[ 40] 0x141854090: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 41] 0x141854093: imul rax, rsi`
> MULTIPLY — rax, rsi (hash mixing step; produces avalanche)

`[ 42] 0x141854097: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 43] 0x14185409b: movabs rcx, 0x1ffffffffff`
> LOAD 64-bit constant 0x1ffffffffff into rcx

`[ 44] 0x1418540a5: mov rsi, r12`
> MOV — rsi, r12

`[ 45] 0x1418540a8: shr rsi, 0x29`
> BIT SHIFT — rsi, 0x29 (hash avalanche step)

`[ 46] 0x1418540ac: movabs rdx, 0x4b9dca0000000000`
> LOAD 64-bit constant 0x4b9dca0000000000 into rdx

`[ 47] 0x1418540b6: mov rax, rsi`
> MOV — rax, rsi

`[ 48] 0x1418540b9: mul rdx`
> MUL — rdx

`[ 49] 0x1418540bc: mov rdi, rax`
> MOV — rdi, rax

`[ 50] 0x1418540bf: mov r8, rdx`
> MOV — r8, rdx


## Chain 42: `0x1403b4c75` (seed=0xbc6702a92f09659d)

`[  1] 0x1424d8f76: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1424d8f7a: movabs rcx, 0x318ee04f7e12a4c6`
> LOAD 64-bit constant 0x318ee04f7e12a4c6 into rcx (K1 — VIP advancement constant)

`[  3] 0x1424d8f84: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1424d8f87: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1424d8f8b: movabs rdx, 0x239d1d50b6fc9f5c`
> LOAD 64-bit constant 0x239d1d50b6fc9f5c into rdx (K2 — operand mixing constant)

`[  6] 0x1424d8f95: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1424d8f98: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1424d8fa0: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1424d8fa8: movabs rax, 0x120a1d07531e3655`
> LOAD 64-bit constant 0x120a1d07531e3655 into rax (K3 — next-handler jump delta)

`[ 10] 0x1424d8fb2: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1424d8fb5: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x120a1d07531e3655 (handler transition)

`[ 12] 0x1403a7e7b: jmp 0x1400dbbfd`
> JMP — 0x1400dbbfd

`[ 13] 0x1400dbbfd: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400dbbfe: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400dbc01: sub rsp, 0x48`
> SUBTRACT — rsp, 0x48

`[ 16] 0x1400dbc05: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x1400dbc0d: mov qword ptr [rbp - 0x40], r8`
> MOV — qword ptr [rbp - 0x40], r8

`[ 18] 0x1400dbc11: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 19] 0x1400dbc19: movabs rax, 0xa7e14b7549b4cffc`
> LOAD 64-bit constant 0xa7e14b7549b4cffc into rax

`[ 20] 0x1400dbc23: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 21] 0x1400dbc26: movabs rcx, 0xda2b672894759a8d`
> LOAD 64-bit constant 0xda2b672894759a8d into rcx

`[ 22] 0x1400dbc30: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 23] 0x1400dbc32: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 24] 0x1400dbc35: seta dl`
> SET FLAG BYTE — dl

`[ 25] 0x1400dbc38: mov r11, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r11

`[ 26] 0x1400dbc40: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 27] 0x1400dbc48: lea rcx, [rbp - 0x48]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x48]

`[ 28] 0x1400dbc4c: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 29] 0x1400dbc4f: movabs rsi, 0xf5dbdd1a951dee35`
> LOAD 64-bit constant 0xf5dbdd1a951dee35 into rsi

`[ 30] 0x1400dbc59: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 31] 0x1400dbc5c: imul rsi, rdx`
> MULTIPLY — rsi, rdx (hash mixing step; produces avalanche)

`[ 32] 0x1400dbc60: mov r9, rdx`
> MOV — r9, rdx

`[ 33] 0x1400dbc63: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 34] 0x1400dbc66: mov qword ptr [rbp - 0x38], rsi`
> MOV — qword ptr [rbp - 0x38], rsi

`[ 35] 0x1400dbc6a: movabs rax, 0xf9ccf7620c6f42d1`
> LOAD 64-bit constant 0xf9ccf7620c6f42d1 into rax

`[ 36] 0x1400dbc74: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 37] 0x1400dbc77: movabs r10, 0x54099ef22f546d08`
> LOAD 64-bit constant 0x54099ef22f546d08 into r10

`[ 38] 0x1400dbc81: movabs rdx, 0xc5931ddcd11da88d`
> LOAD 64-bit constant 0xc5931ddcd11da88d into rdx

`[ 39] 0x1400dbc8b: mov rdi, r11`
> MOV — rdi, r11

`[ 40] 0x1400dbc8e: xor rdi, rdx`
> XOR MIX — rdi, rdx (hash avalanche step)

`[ 41] 0x1400dbc91: imul rdi, rdx`
> MULTIPLY — rdi, rdx (hash mixing step; produces avalanche)

`[ 42] 0x1400dbc95: mov rcx, rdi`
> MOV — rcx, rdi

`[ 43] 0x1400dbc98: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 44] 0x1400dbc9c: mov rsi, rdi`
> MOV — rsi, rdi

`[ 45] 0x1400dbc9f: shr rsi, 0x20`
> BIT SHIFT — rsi, 0x20 (hash avalanche step)

`[ 46] 0x1400dbca3: shr rsi, cl`
> BIT SHIFT — rsi, cl (hash avalanche step)

`[ 47] 0x1400dbca6: add r10, r8`
> ARITHMETIC ADD — r10, r8 (accumulator update)

`[ 48] 0x1400dbca9: add r10, rax`
> ARITHMETIC ADD — r10, rax (accumulator update)

`[ 49] 0x1400dbcac: mov qword ptr [rbp - 0x20], r10`
> MOV — qword ptr [rbp - 0x20], r10

`[ 50] 0x1400dbcb0: xor rsi, rdi`
> XOR MIX — rsi, rdi (hash avalanche step)


## Chain 43: `0x14047780c` (seed=0xcc51279e73696c5d)

`[  1] 0x141b99513: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141b99517: movabs rcx, 0xe0128166e735f453`
> LOAD 64-bit constant 0xe0128166e735f453 into rcx (K1 — VIP advancement constant)

`[  3] 0x141b99521: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141b99524: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141b99528: movabs rdx, 0x43bdede416b8ef2e`
> LOAD 64-bit constant 0x43bdede416b8ef2e into rdx (K2 — operand mixing constant)

`[  6] 0x141b99532: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141b9953a: movabs rdx, 0xbc85633a3b4f128a`
> LOAD 64-bit constant 0xbc85633a3b4f128a into rdx (K2 — operand mixing constant)

`[  8] 0x141b99544: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141b99547: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x141b9954f: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141b99557: movabs rax, 0x539c56faa59a638b`
> LOAD 64-bit constant 0x539c56faa59a638b into rax (K3 — next-handler jump delta)

`[ 12] 0x141b99561: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141b99564: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x539c56faa59a638b (handler transition)

`[ 14] 0x1403a01fe: jmp 0x1400a3504`
> JMP — 0x1400a3504

`[ 15] 0x1400a3504: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1400a3505: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1400a3508: sub rsp, 0x98`
> SUBTRACT — rsp, 0x98

`[ 18] 0x1400a350f: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 19] 0x1400a3517: mov qword ptr [rbp - 0x90], rcx`
> MOV — qword ptr [rbp - 0x90], rcx

`[ 20] 0x1400a351e: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 21] 0x1400a3526: mov rsi, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rsi

`[ 22] 0x1400a352e: mov qword ptr [rbp - 0x28], rsi`
> MOV — qword ptr [rbp - 0x28], rsi

`[ 23] 0x1400a3532: movabs rax, 0x8a4bc007fe12b9ac`
> LOAD 64-bit constant 0x8a4bc007fe12b9ac into rax

`[ 24] 0x1400a353c: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 25] 0x1400a353f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 26] 0x1400a3542: lea rcx, [rbp - 0x98]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x98]

`[ 27] 0x1400a3549: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 28] 0x1400a354c: movabs rdx, 0x29d4adf50aac743`
> LOAD 64-bit constant 0x29d4adf50aac743 into rdx

`[ 29] 0x1400a3556: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 30] 0x1400a3559: movabs rcx, 0x8984bd9b82029cd7`
> LOAD 64-bit constant 0x8984bd9b82029cd7 into rcx

`[ 31] 0x1400a3563: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 32] 0x1400a3566: seta bl`
> SET FLAG BYTE — bl

`[ 33] 0x1400a3569: mov byte ptr [rbp - 1], bl`
> MOV — byte ptr [rbp - 1], bl

`[ 34] 0x1400a356c: movabs rcx, 0x8768e08c33ef326b`
> LOAD 64-bit constant 0x8768e08c33ef326b into rcx

`[ 35] 0x1400a3576: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 36] 0x1400a3579: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 37] 0x1400a357c: seta r8b`
> SET FLAG BYTE — r8b

`[ 38] 0x1400a3580: mov dword ptr [rbp - 0x18], r8d`
> MOV — dword ptr [rbp - 0x18], r8d

`[ 39] 0x1400a3584: movabs rcx, 0x8768e08c33ef326c`
> LOAD 64-bit constant 0x8768e08c33ef326c into rcx

`[ 40] 0x1400a358e: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 41] 0x1400a3591: setb cl`
> SET FLAG BYTE — cl

`[ 42] 0x1400a3594: mov byte ptr [rbp - 2], cl`
> MOV — byte ptr [rbp - 2], cl

`[ 43] 0x1400a3597: or cl, bl`
> BITWISE OR — cl, bl

`[ 44] 0x1400a3599: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 45] 0x1400a359c: imul rcx, rdx`
> MULTIPLY — rcx, rdx (hash mixing step; produces avalanche)

`[ 46] 0x1400a35a0: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 47] 0x1400a35a3: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx

`[ 48] 0x1400a35a7: mov eax, 0x1fffffff`
> MOV — eax, 0x1fffffff

`[ 49] 0x1400a35ac: mov qword ptr [rbp - 0x38], r13`
> MOV — qword ptr [rbp - 0x38], r13

`[ 50] 0x1400a35b0: mov r15, r13`
> MOV — r15, r13


## Chain 44: `0x14049c60b` (seed=0x54bf7259c6b46687)

`[  1] 0x1425dc8a0: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1425dc8a4: movabs rcx, 0xc47d298af92aa515`
> LOAD 64-bit constant 0xc47d298af92aa515 into rcx (K1 — VIP advancement constant)

`[  3] 0x1425dc8ae: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1425dc8b1: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1425dc8b5: movabs rdx, 0x3428051da73e25ea`
> LOAD 64-bit constant 0x3428051da73e25ea into rdx (K2 — operand mixing constant)

`[  6] 0x1425dc8bf: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1425dc8c2: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1425dc8ca: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1425dc8d2: movabs rax, 0xe6c3641b405dc44d`
> LOAD 64-bit constant 0xe6c3641b405dc44d into rax (K3 — next-handler jump delta)

`[ 10] 0x1425dc8dc: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1425dc8df: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe6c3641b405dc44d (handler transition)

`[ 12] 0x1403d0dac: jmp 0x140d7416c`
> JMP — 0x140d7416c

`[ 13] 0x140d7416c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140d7416d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140d74170: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 16] 0x140d74177: mov r9, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r9

`[ 17] 0x140d7417f: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 18] 0x140d74187: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 19] 0x140d7418f: movabs rax, 0x19baf09d02cf8f58`
> LOAD 64-bit constant 0x19baf09d02cf8f58 into rax

`[ 20] 0x140d74199: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 21] 0x140d7419c: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 22] 0x140d741a0: movabs rax, 0x19baf09d02cf8f57`
> LOAD 64-bit constant 0x19baf09d02cf8f57 into rax

`[ 23] 0x140d741aa: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 24] 0x140d741ac: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 25] 0x140d741af: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[ 26] 0x140d741b3: seta sil`
> SET FLAG BYTE — sil

`[ 27] 0x140d741b7: mov qword ptr [rbp - 0x38], rsi`
> MOV — qword ptr [rbp - 0x38], rsi

`[ 28] 0x140d741bb: movabs rsi, 0x9a3e7e45a61d8b6f`
> LOAD 64-bit constant 0x9a3e7e45a61d8b6f into rsi

`[ 29] 0x140d741c5: xor rsi, rdx`
> XOR MIX — rsi, rdx (hash avalanche step)

`[ 30] 0x140d741c8: lea rax, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xc8]

`[ 31] 0x140d741cf: sub rax, r9`
> SUBTRACT — rax, r9

`[ 32] 0x140d741d2: mov qword ptr [rbp - 0xc0], r9`
> MOV — qword ptr [rbp - 0xc0], r9

`[ 33] 0x140d741d9: mov rcx, rax`
> MOV — rcx, rax

`[ 34] 0x140d741dc: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 35] 0x140d741df: movabs rdi, 0x12d90932cbef06fe`
> LOAD 64-bit constant 0x12d90932cbef06fe into rdi

`[ 36] 0x140d741e9: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 37] 0x140d741ec: movabs rdx, 0x34c8dc4758e55aa7`
> LOAD 64-bit constant 0x34c8dc4758e55aa7 into rdx

`[ 38] 0x140d741f6: mov r8, r13`
> MOV — r8, r13

`[ 39] 0x140d741f9: xor r8, rdx`
> XOR MIX — r8, rdx (hash avalanche step)

`[ 40] 0x140d741fc: imul r8, rdx`
> MULTIPLY — r8, rdx (hash mixing step; produces avalanche)

`[ 41] 0x140d74200: mov rcx, r8`
> MOV — rcx, r8

`[ 42] 0x140d74203: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 43] 0x140d74207: mov r10, r8`
> MOV — r10, r8

`[ 44] 0x140d7420a: shr r10, 0x20`
> BIT SHIFT — r10, 0x20 (hash avalanche step)

`[ 45] 0x140d7420e: shr r10, cl`
> BIT SHIFT — r10, cl (hash avalanche step)

`[ 46] 0x140d74211: xor r10, r8`
> XOR MIX — r10, r8 (hash avalanche step)

`[ 47] 0x140d74214: movabs r8, 0x71119dcb154975d5`
> LOAD 64-bit constant 0x71119dcb154975d5 into r8

`[ 48] 0x140d7421e: mov r11, r13`
> MOV — r11, r13

`[ 49] 0x140d74221: xor r11, r8`
> XOR MIX — r11, r8 (hash avalanche step)

`[ 50] 0x140d74224: imul r11, r8`
> MULTIPLY — r11, r8 (hash mixing step; produces avalanche)


## Chain 45: `0x1403c54fb` (seed=0x151242be2f1ee554)

`[  1] 0x1400e0565: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400e0569: movabs rcx, 0xfbf2dc48d9e596b6`
> LOAD 64-bit constant 0xfbf2dc48d9e596b6 into rcx (K1 — VIP advancement constant)

`[  3] 0x1400e0573: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400e0576: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400e057a: movabs rdx, 0xa9431c682253ffa5`
> LOAD 64-bit constant 0xa9431c682253ffa5 into rdx (K2 — operand mixing constant)

`[  6] 0x1400e0584: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1400e0587: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1400e058f: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1400e0597: movabs rax, 0xeefae0f8f73e166d`
> LOAD 64-bit constant 0xeefae0f8f73e166d into rax (K3 — next-handler jump delta)

`[ 10] 0x1400e05a1: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1400e05a4: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xeefae0f8f73e166d (handler transition)

`[ 12] 0x14042d03a: jmp 0x141a818a1`
> JMP — 0x141a818a1

`[ 13] 0x141a818a1: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141a818a2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141a818a5: sub rsp, 0xa0`
> SUBTRACT — rsp, 0xa0

`[ 16] 0x141a818ac: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14042d03a)

`[ 17] 0x141a818b0: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 18] 0x141a818b4: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x141a818b9: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 20] 0x141a818c0: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 21] 0x141a818c8: mov qword ptr [rbp - 0x98], rax`
> MOV — qword ptr [rbp - 0x98], rax

`[ 22] 0x141a818cf: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 23] 0x141a818d7: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 24] 0x141a818df: movabs rdx, 0x31e90614d13880eb`
> LOAD 64-bit constant 0x31e90614d13880eb into rdx

`[ 25] 0x141a818e9: xor rdx, r8`
> XOR MIX — rdx, r8 (hash avalanche step)

`[ 26] 0x141a818ec: movabs rcx, 0x88f867ca1a73f447`
> LOAD 64-bit constant 0x88f867ca1a73f447 into rcx

`[ 27] 0x141a818f6: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 28] 0x141a818f8: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 29] 0x141a818fb: seta sil`
> SET FLAG BYTE — sil

`[ 30] 0x141a818ff: mov r15, rsi`
> MOV — r15, rsi

`[ 31] 0x141a81902: mov rcx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rcx (dispatcher base — adds base to compute next-handler address)

`[ 32] 0x141a8190a: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 33] 0x141a8190e: lea rcx, [rbp - 0xa0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xa0]

`[ 34] 0x141a81915: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 35] 0x141a81918: mov rsi, rcx`
> MOV — rsi, rcx

`[ 36] 0x141a8191b: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 37] 0x141a8191e: movabs rdi, 0x206c1131deb22322`
> LOAD 64-bit constant 0x206c1131deb22322 into rdi

`[ 38] 0x141a81928: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 39] 0x141a8192b: imul rdi, r15`
> MULTIPLY — rdi, r15 (hash mixing step; produces avalanche)

`[ 40] 0x141a8192f: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 41] 0x141a81932: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 42] 0x141a81935: movabs rsi, 0xb24bbc740c96c5eb`
> LOAD 64-bit constant 0xb24bbc740c96c5eb into rsi

`[ 43] 0x141a8193f: xor rsi, r8`
> XOR MIX — rsi, r8 (hash avalanche step)

`[ 44] 0x141a81942: movabs rdi, 0xde26b0b0b20af3d3`
> LOAD 64-bit constant 0xde26b0b0b20af3d3 into rdi

`[ 45] 0x141a8194c: xor rdi, r8`
> XOR MIX — rdi, r8 (hash avalanche step)

`[ 46] 0x141a8194f: movabs r10, 0x78673e63353bbcde`
> LOAD 64-bit constant 0x78673e63353bbcde into r10

`[ 47] 0x141a81959: add r10, rdi`
> ARITHMETIC ADD — r10, rdi (accumulator update)

`[ 48] 0x141a8195c: movabs rdi, 0x5c3154aefce399ae`
> LOAD 64-bit constant 0x5c3154aefce399ae into rdi

`[ 49] 0x141a81966: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 50] 0x141a81969: mov r9, rdi`
> MOV — r9, rdi


## Chain 46: `0x1403cc955` (seed=0x2ec40cdcd3e7c99b)

`[  1] 0x1401acbe6: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401acbea: movabs rcx, 0xe241122a351cb26f`
> LOAD 64-bit constant 0xe241122a351cb26f into rcx (K1 — VIP advancement constant)

`[  3] 0x1401acbf4: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401acbf7: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401acbfb: movabs rdx, 0xe2c10a483ba2da1e`
> LOAD 64-bit constant 0xe2c10a483ba2da1e into rdx (K2 — operand mixing constant)

`[  6] 0x1401acc05: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1401acc08: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1401acc10: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1401acc18: movabs rax, 0xeefae0f8f73e166d`
> LOAD 64-bit constant 0xeefae0f8f73e166d into rax (K3 — next-handler jump delta)

`[ 10] 0x1401acc22: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1401acc25: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xeefae0f8f73e166d (handler transition)

`[ 12] 0x14042d03a: jmp 0x141a818a1`
> JMP — 0x141a818a1

`[ 13] 0x141a818a1: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141a818a2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141a818a5: sub rsp, 0xa0`
> SUBTRACT — rsp, 0xa0

`[ 16] 0x141a818ac: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14042d03a)

`[ 17] 0x141a818b0: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 18] 0x141a818b4: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x141a818b9: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 20] 0x141a818c0: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 21] 0x141a818c8: mov qword ptr [rbp - 0x98], rax`
> MOV — qword ptr [rbp - 0x98], rax

`[ 22] 0x141a818cf: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 23] 0x141a818d7: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 24] 0x141a818df: movabs rdx, 0x31e90614d13880eb`
> LOAD 64-bit constant 0x31e90614d13880eb into rdx

`[ 25] 0x141a818e9: xor rdx, r8`
> XOR MIX — rdx, r8 (hash avalanche step)

`[ 26] 0x141a818ec: movabs rcx, 0x88f867ca1a73f447`
> LOAD 64-bit constant 0x88f867ca1a73f447 into rcx

`[ 27] 0x141a818f6: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 28] 0x141a818f8: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 29] 0x141a818fb: seta sil`
> SET FLAG BYTE — sil

`[ 30] 0x141a818ff: mov r15, rsi`
> MOV — r15, rsi

`[ 31] 0x141a81902: mov rcx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rcx (dispatcher base — adds base to compute next-handler address)

`[ 32] 0x141a8190a: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 33] 0x141a8190e: lea rcx, [rbp - 0xa0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xa0]

`[ 34] 0x141a81915: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 35] 0x141a81918: mov rsi, rcx`
> MOV — rsi, rcx

`[ 36] 0x141a8191b: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 37] 0x141a8191e: movabs rdi, 0x206c1131deb22322`
> LOAD 64-bit constant 0x206c1131deb22322 into rdi

`[ 38] 0x141a81928: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 39] 0x141a8192b: imul rdi, r15`
> MULTIPLY — rdi, r15 (hash mixing step; produces avalanche)

`[ 40] 0x141a8192f: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 41] 0x141a81932: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 42] 0x141a81935: movabs rsi, 0xb24bbc740c96c5eb`
> LOAD 64-bit constant 0xb24bbc740c96c5eb into rsi

`[ 43] 0x141a8193f: xor rsi, r8`
> XOR MIX — rsi, r8 (hash avalanche step)

`[ 44] 0x141a81942: movabs rdi, 0xde26b0b0b20af3d3`
> LOAD 64-bit constant 0xde26b0b0b20af3d3 into rdi

`[ 45] 0x141a8194c: xor rdi, r8`
> XOR MIX — rdi, r8 (hash avalanche step)

`[ 46] 0x141a8194f: movabs r10, 0x78673e63353bbcde`
> LOAD 64-bit constant 0x78673e63353bbcde into r10

`[ 47] 0x141a81959: add r10, rdi`
> ARITHMETIC ADD — r10, rdi (accumulator update)

`[ 48] 0x141a8195c: movabs rdi, 0x5c3154aefce399ae`
> LOAD 64-bit constant 0x5c3154aefce399ae into rdi

`[ 49] 0x141a81966: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 50] 0x141a81969: mov r9, rdi`
> MOV — r9, rdi


## Chain 47: `0x14045df98` (seed=0x61f289f6a83cf3b6)

`[  1] 0x14229a71c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14229a720: movabs rcx, 0xd8ca1a90e4907186`
> LOAD 64-bit constant 0xd8ca1a90e4907186 into rcx (K1 — VIP advancement constant)

`[  3] 0x14229a72a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14229a72d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14229a731: movabs rdx, 0xe77dab6a5f037d09`
> LOAD 64-bit constant 0xe77dab6a5f037d09 into rdx (K2 — operand mixing constant)

`[  6] 0x14229a73b: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14229a73e: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14229a746: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14229a74e: movabs rax, 0xc5435b78737902e1`
> LOAD 64-bit constant 0xc5435b78737902e1 into rax (K3 — next-handler jump delta)

`[ 10] 0x14229a758: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14229a75b: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xc5435b78737902e1 (handler transition)

`[ 12] 0x14046a5e0: jmp 0x142461044`
> JMP — 0x142461044

`[ 13] 0x142461044: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142461045: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142461048: sub rsp, 0x90`
> SUBTRACT — rsp, 0x90

`[ 16] 0x14246104f: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 17] 0x142461057: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[ 18] 0x14246105b: movabs rax, 0xbeca77de347b0d2d`
> LOAD 64-bit constant 0xbeca77de347b0d2d into rax

`[ 19] 0x142461065: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 20] 0x142461068: movabs rcx, 0x7c70b34a9f02377e`
> LOAD 64-bit constant 0x7c70b34a9f02377e into rcx

`[ 21] 0x142461072: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 22] 0x142461075: setb byte ptr [rbp - 0x10]`
> SET FLAG BYTE — byte ptr [rbp - 0x10]

`[ 23] 0x142461079: movabs rcx, 0x7c70b34a9f02377d`
> LOAD 64-bit constant 0x7c70b34a9f02377d into rcx

`[ 24] 0x142461083: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 25] 0x142461085: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 26] 0x142461088: seta sil`
> SET FLAG BYTE — sil

`[ 27] 0x14246108c: mov qword ptr [rbp - 0x88], rsi`
> MOV — qword ptr [rbp - 0x88], rsi

`[ 28] 0x142461093: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 29] 0x14246109b: mov qword ptr [rbp - 0x18], r12`
> MOV — qword ptr [rbp - 0x18], r12

`[ 30] 0x14246109f: mov r11, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r11

`[ 31] 0x1424610a7: lea rcx, [rbp - 0x90]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x90]

`[ 32] 0x1424610ae: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 33] 0x1424610b1: movabs rdx, 0xf7ba42bf333b7d8a`
> LOAD 64-bit constant 0xf7ba42bf333b7d8a into rdx

`[ 34] 0x1424610bb: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 35] 0x1424610be: imul rdx, rsi`
> MULTIPLY — rdx, rsi (hash mixing step; produces avalanche)

`[ 36] 0x1424610c2: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 37] 0x1424610c5: mov qword ptr [rbp - 0x80], rdx`
> MOV — qword ptr [rbp - 0x80], rdx

`[ 38] 0x1424610c9: mov eax, 0x1fffff`
> MOV — eax, 0x1fffff

`[ 39] 0x1424610ce: mov rsi, r11`
> MOV — rsi, r11

`[ 40] 0x1424610d1: and rsi, rax`
> BITWISE AND — rsi, rax

`[ 41] 0x1424610d4: imul rdi, rsi, 0x103247`
> MULTIPLY — rdi, rsi, 0x103247 (hash mixing step; produces avalanche)

`[ 42] 0x1424610db: mov qword ptr [rbp - 8], rdi`
> MOV — qword ptr [rbp - 8], rdi

`[ 43] 0x1424610df: mov r8, r11`
> MOV — r8, r11

`[ 44] 0x1424610e2: mov qword ptr [rbp - 0x20], r11`
> MOV — qword ptr [rbp - 0x20], r11

`[ 45] 0x1424610e6: shr r8, 0x15`
> BIT SHIFT — r8, 0x15 (hash avalanche step)

`[ 46] 0x1424610ea: and r8, rax`
> BITWISE AND — r8, rax

`[ 47] 0x1424610ed: imul rdx, r8, 0x103247`
> MULTIPLY — rdx, r8, 0x103247 (hash mixing step; produces avalanche)

`[ 48] 0x1424610f4: mov r15, rdx`
> MOV — r15, rdx

`[ 49] 0x1424610f7: shl r15, 0x15`
> BIT SHIFT — r15, 0x15 (hash avalanche step)

`[ 50] 0x1424610fb: add r15, rdi`
> ARITHMETIC ADD — r15, rdi (accumulator update)


## Chain 48: `0x14044a746` (seed=0x6f0bec1a5d2c7f56)

`[  1] 0x140193c32: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140193c36: movabs rcx, 0x24aacdde713163b`
> LOAD 64-bit constant 0x24aacdde713163b into rcx (K1 — VIP advancement constant)

`[  3] 0x140193c40: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140193c43: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140193c47: movabs rdx, 0x740c269e938d94ad`
> LOAD 64-bit constant 0x740c269e938d94ad into rdx (K2 — operand mixing constant)

`[  6] 0x140193c51: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140193c54: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140193c5c: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140193c64: movabs rax, 0x8ea96707bc0555ce`
> LOAD 64-bit constant 0x8ea96707bc0555ce into rax (K3 — next-handler jump delta)

`[ 10] 0x140193c6e: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140193c71: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x8ea96707bc0555ce (handler transition)

`[ 12] 0x140452922: jmp 0x1420d80a7`
> JMP — 0x1420d80a7

`[ 13] 0x1420d80a7: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1420d80a8: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1420d80ab: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x1420d80b2: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 17] 0x1420d80ba: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 18] 0x1420d80c2: movabs rcx, 0xe1443a2e03caa4cd`
> LOAD 64-bit constant 0xe1443a2e03caa4cd into rcx

`[ 19] 0x1420d80cc: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 20] 0x1420d80cf: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 21] 0x1420d80d2: seta r14b`
> SET FLAG BYTE — r14b

`[ 22] 0x1420d80d6: mov rbx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rbx

`[ 23] 0x1420d80de: movabs rdi, 0x8c472f01980283d3`
> LOAD 64-bit constant 0x8c472f01980283d3 into rdi

`[ 24] 0x1420d80e8: xor rdi, r15`
> XOR MIX — rdi, r15 (hash avalanche step)

`[ 25] 0x1420d80eb: lea rcx, [rbp - 0x48]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x48]

`[ 26] 0x1420d80ef: mov rdx, rax`
> MOV — rdx, rax

`[ 27] 0x1420d80f2: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 28] 0x1420d80f5: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 29] 0x1420d80f8: movabs rsi, 0x90a0c24697476860`
> LOAD 64-bit constant 0x90a0c24697476860 into rsi

`[ 30] 0x1420d8102: movabs r8, 0x231d16dd6ea34d4b`
> LOAD 64-bit constant 0x231d16dd6ea34d4b into r8

`[ 31] 0x1420d810c: mov r9, rbx`
> MOV — r9, rbx

`[ 32] 0x1420d810f: xor r9, r8`
> XOR MIX — r9, r8 (hash avalanche step)

`[ 33] 0x1420d8112: imul r9, r8`
> MULTIPLY — r9, r8 (hash mixing step; produces avalanche)

`[ 34] 0x1420d8116: mov rcx, r9`
> MOV — rcx, r9

`[ 35] 0x1420d8119: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 36] 0x1420d811d: mov r10, r9`
> MOV — r10, r9

`[ 37] 0x1420d8120: shr r10, 0x20`
> BIT SHIFT — r10, 0x20 (hash avalanche step)

`[ 38] 0x1420d8124: shr r10, cl`
> BIT SHIFT — r10, cl (hash avalanche step)

`[ 39] 0x1420d8127: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 40] 0x1420d812a: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)

`[ 41] 0x1420d812d: imul r10, r8`
> MULTIPLY — r10, r8 (hash mixing step; produces avalanche)

`[ 42] 0x1420d8131: mov r13, r10`
> MOV — r13, r10

`[ 43] 0x1420d8134: movabs r9, 0xdd6b73b48a37126d`
> LOAD 64-bit constant 0xdd6b73b48a37126d into r9

`[ 44] 0x1420d813e: mov r8, rbx`
> MOV — r8, rbx

`[ 45] 0x1420d8141: xor r8, r9`
> XOR MIX — r8, r9 (hash avalanche step)

`[ 46] 0x1420d8144: imul r8, r9`
> MULTIPLY — r8, r9 (hash mixing step; produces avalanche)

`[ 47] 0x1420d8148: mov rcx, r8`
> MOV — rcx, r8

`[ 48] 0x1420d814b: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 49] 0x1420d814f: mov rdi, r8`
> MOV — rdi, r8

`[ 50] 0x1420d8152: shr rdi, 0x20`
> BIT SHIFT — rdi, 0x20 (hash avalanche step)


## Chain 49: `0x140456eac` (seed=0x97e00f9ef283cec4)

`[  1] 0x140fab2d7: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140fab2db: movabs rcx, 0xd976895951bbc6cd`
> LOAD 64-bit constant 0xd976895951bbc6cd into rcx (K1 — VIP advancement constant)

`[  3] 0x140fab2e5: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140fab2e8: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140fab2ec: movabs rdx, 0x292d3777510da8bf`
> LOAD 64-bit constant 0x292d3777510da8bf into rdx (K2 — operand mixing constant)

`[  6] 0x140fab2f6: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140fab2f9: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140fab301: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140fab309: movabs rax, 0x8ea96707bc0555ce`
> LOAD 64-bit constant 0x8ea96707bc0555ce into rax (K3 — next-handler jump delta)

`[ 10] 0x140fab313: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140fab316: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x8ea96707bc0555ce (handler transition)

`[ 12] 0x140452922: jmp 0x1420d80a7`
> JMP — 0x1420d80a7

`[ 13] 0x1420d80a7: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1420d80a8: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1420d80ab: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x1420d80b2: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 17] 0x1420d80ba: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 18] 0x1420d80c2: movabs rcx, 0xe1443a2e03caa4cd`
> LOAD 64-bit constant 0xe1443a2e03caa4cd into rcx

`[ 19] 0x1420d80cc: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 20] 0x1420d80cf: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 21] 0x1420d80d2: seta r14b`
> SET FLAG BYTE — r14b

`[ 22] 0x1420d80d6: mov rbx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rbx

`[ 23] 0x1420d80de: movabs rdi, 0x8c472f01980283d3`
> LOAD 64-bit constant 0x8c472f01980283d3 into rdi

`[ 24] 0x1420d80e8: xor rdi, r15`
> XOR MIX — rdi, r15 (hash avalanche step)

`[ 25] 0x1420d80eb: lea rcx, [rbp - 0x48]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x48]

`[ 26] 0x1420d80ef: mov rdx, rax`
> MOV — rdx, rax

`[ 27] 0x1420d80f2: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 28] 0x1420d80f5: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 29] 0x1420d80f8: movabs rsi, 0x90a0c24697476860`
> LOAD 64-bit constant 0x90a0c24697476860 into rsi

`[ 30] 0x1420d8102: movabs r8, 0x231d16dd6ea34d4b`
> LOAD 64-bit constant 0x231d16dd6ea34d4b into r8

`[ 31] 0x1420d810c: mov r9, rbx`
> MOV — r9, rbx

`[ 32] 0x1420d810f: xor r9, r8`
> XOR MIX — r9, r8 (hash avalanche step)

`[ 33] 0x1420d8112: imul r9, r8`
> MULTIPLY — r9, r8 (hash mixing step; produces avalanche)

`[ 34] 0x1420d8116: mov rcx, r9`
> MOV — rcx, r9

`[ 35] 0x1420d8119: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 36] 0x1420d811d: mov r10, r9`
> MOV — r10, r9

`[ 37] 0x1420d8120: shr r10, 0x20`
> BIT SHIFT — r10, 0x20 (hash avalanche step)

`[ 38] 0x1420d8124: shr r10, cl`
> BIT SHIFT — r10, cl (hash avalanche step)

`[ 39] 0x1420d8127: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 40] 0x1420d812a: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)

`[ 41] 0x1420d812d: imul r10, r8`
> MULTIPLY — r10, r8 (hash mixing step; produces avalanche)

`[ 42] 0x1420d8131: mov r13, r10`
> MOV — r13, r10

`[ 43] 0x1420d8134: movabs r9, 0xdd6b73b48a37126d`
> LOAD 64-bit constant 0xdd6b73b48a37126d into r9

`[ 44] 0x1420d813e: mov r8, rbx`
> MOV — r8, rbx

`[ 45] 0x1420d8141: xor r8, r9`
> XOR MIX — r8, r9 (hash avalanche step)

`[ 46] 0x1420d8144: imul r8, r9`
> MULTIPLY — r8, r9 (hash mixing step; produces avalanche)

`[ 47] 0x1420d8148: mov rcx, r8`
> MOV — rcx, r8

`[ 48] 0x1420d814b: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 49] 0x1420d814f: mov rdi, r8`
> MOV — rdi, r8

`[ 50] 0x1420d8152: shr rdi, 0x20`
> BIT SHIFT — rdi, 0x20 (hash avalanche step)


## Chain 50: `0x14045d45f` (seed=0xc21e0bfc2359d666)

`[  1] 0x140088934: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140088938: movabs rcx, 0x879b9ccf9b005941`
> LOAD 64-bit constant 0x879b9ccf9b005941 into rcx (K1 — VIP advancement constant)

`[  3] 0x140088942: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140088945: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140088949: movabs rdx, 0x94e56f6dc53d39bb`
> LOAD 64-bit constant 0x94e56f6dc53d39bb into rdx (K2 — operand mixing constant)

`[  6] 0x140088953: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140088956: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14008895e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140088966: movabs rax, 0xb646573441e5ba18`
> LOAD 64-bit constant 0xb646573441e5ba18 into rax (K3 — next-handler jump delta)

`[ 10] 0x140088970: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140088973: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xb646573441e5ba18 (handler transition)

`[ 12] 0x140402782: jmp 0x14143c4f8`
> JMP — 0x14143c4f8

`[ 13] 0x14143c4f8: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14143c4f9: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14143c4fc: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 16] 0x14143c503: mov rdi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdi

`[ 17] 0x14143c50b: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 18] 0x14143c513: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 19] 0x14143c51b: movabs rbx, 0x2b93b36e5bbbf811`
> LOAD 64-bit constant 0x2b93b36e5bbbf811 into rbx

`[ 20] 0x14143c525: xor rbx, rdx`
> XOR MIX — rbx, rdx (hash avalanche step)

`[ 21] 0x14143c528: movabs rax, 0x7e8693deaf63c0bb`
> LOAD 64-bit constant 0x7e8693deaf63c0bb into rax

`[ 22] 0x14143c532: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 23] 0x14143c535: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 24] 0x14143c538: seta r10b`
> SET FLAG BYTE — r10b

`[ 25] 0x14143c53c: lea rax, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xb8]

`[ 26] 0x14143c543: sub rax, rdi`
> SUBTRACT — rax, rdi

`[ 27] 0x14143c546: sub rax, rbx`
> SUBTRACT — rax, rbx

`[ 28] 0x14143c549: movabs rcx, 0x7c90c807b32ce828`
> LOAD 64-bit constant 0x7c90c807b32ce828 into rcx

`[ 29] 0x14143c553: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 30] 0x14143c556: imul rcx, r10`
> MULTIPLY — rcx, r10 (hash mixing step; produces avalanche)

`[ 31] 0x14143c55a: movabs rax, 0xe34fa6367bc057d3`
> LOAD 64-bit constant 0xe34fa6367bc057d3 into rax

`[ 32] 0x14143c564: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 33] 0x14143c567: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 34] 0x14143c56a: seta r8b`
> SET FLAG BYTE — r8b

`[ 35] 0x14143c56e: mov r9, r8`
> MOV — r9, r8

`[ 36] 0x14143c571: movabs rax, 0x40fe21b11250bb36`
> LOAD 64-bit constant 0x40fe21b11250bb36 into rax

`[ 37] 0x14143c57b: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 38] 0x14143c57e: mov r8, rdx`
> MOV — r8, rdx

`[ 39] 0x14143c581: sub rax, rbx`
> SUBTRACT — rax, rbx

`[ 40] 0x14143c584: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 41] 0x14143c587: movabs rdx, 0xd2938e7c73d65cb7`
> LOAD 64-bit constant 0xd2938e7c73d65cb7 into rdx

`[ 42] 0x14143c591: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 43] 0x14143c594: imul rdx, r9`
> MULTIPLY — rdx, r9 (hash mixing step; produces avalanche)

`[ 44] 0x14143c598: mov r11, r9`
> MOV — r11, r9

`[ 45] 0x14143c59b: mov qword ptr [rbp - 0x20], r9`
> MOV — qword ptr [rbp - 0x20], r9

`[ 46] 0x14143c59f: add rbx, rdi`
> ARITHMETIC ADD — rbx, rdi (accumulator update)

`[ 47] 0x14143c5a2: mov r14, rdi`
> MOV — r14, rdi

`[ 48] 0x14143c5a5: mov qword ptr [rbp - 0x40], rdi`
> MOV — qword ptr [rbp - 0x40], rdi

`[ 49] 0x14143c5a9: add rbx, rcx`
> ARITHMETIC ADD — rbx, rcx (accumulator update)

`[ 50] 0x14143c5ac: add rbx, rdx`
> ARITHMETIC ADD — rbx, rdx (accumulator update)


## Chain 51: `0x14048b380` (seed=0xf3c2dc19aa564b1e)

`[  1] 0x141fb237d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141fb2381: movabs rcx, 0x55f6ccb21403e489`
> LOAD 64-bit constant 0x55f6ccb21403e489 into rcx (K1 — VIP advancement constant)

`[  3] 0x141fb238b: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141fb238e: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141fb2392: movabs rdx, 0xf5403c2082afe531`
> LOAD 64-bit constant 0xf5403c2082afe531 into rdx (K2 — operand mixing constant)

`[  6] 0x141fb239c: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141fb239f: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141fb23a7: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141fb23af: movabs rax, 0xb646573441e5ba18`
> LOAD 64-bit constant 0xb646573441e5ba18 into rax (K3 — next-handler jump delta)

`[ 10] 0x141fb23b9: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141fb23bc: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xb646573441e5ba18 (handler transition)

`[ 12] 0x140402782: jmp 0x14143c4f8`
> JMP — 0x14143c4f8

`[ 13] 0x14143c4f8: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14143c4f9: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14143c4fc: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 16] 0x14143c503: mov rdi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdi

`[ 17] 0x14143c50b: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 18] 0x14143c513: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 19] 0x14143c51b: movabs rbx, 0x2b93b36e5bbbf811`
> LOAD 64-bit constant 0x2b93b36e5bbbf811 into rbx

`[ 20] 0x14143c525: xor rbx, rdx`
> XOR MIX — rbx, rdx (hash avalanche step)

`[ 21] 0x14143c528: movabs rax, 0x7e8693deaf63c0bb`
> LOAD 64-bit constant 0x7e8693deaf63c0bb into rax

`[ 22] 0x14143c532: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 23] 0x14143c535: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 24] 0x14143c538: seta r10b`
> SET FLAG BYTE — r10b

`[ 25] 0x14143c53c: lea rax, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xb8]

`[ 26] 0x14143c543: sub rax, rdi`
> SUBTRACT — rax, rdi

`[ 27] 0x14143c546: sub rax, rbx`
> SUBTRACT — rax, rbx

`[ 28] 0x14143c549: movabs rcx, 0x7c90c807b32ce828`
> LOAD 64-bit constant 0x7c90c807b32ce828 into rcx

`[ 29] 0x14143c553: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 30] 0x14143c556: imul rcx, r10`
> MULTIPLY — rcx, r10 (hash mixing step; produces avalanche)

`[ 31] 0x14143c55a: movabs rax, 0xe34fa6367bc057d3`
> LOAD 64-bit constant 0xe34fa6367bc057d3 into rax

`[ 32] 0x14143c564: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 33] 0x14143c567: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 34] 0x14143c56a: seta r8b`
> SET FLAG BYTE — r8b

`[ 35] 0x14143c56e: mov r9, r8`
> MOV — r9, r8

`[ 36] 0x14143c571: movabs rax, 0x40fe21b11250bb36`
> LOAD 64-bit constant 0x40fe21b11250bb36 into rax

`[ 37] 0x14143c57b: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 38] 0x14143c57e: mov r8, rdx`
> MOV — r8, rdx

`[ 39] 0x14143c581: sub rax, rbx`
> SUBTRACT — rax, rbx

`[ 40] 0x14143c584: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 41] 0x14143c587: movabs rdx, 0xd2938e7c73d65cb7`
> LOAD 64-bit constant 0xd2938e7c73d65cb7 into rdx

`[ 42] 0x14143c591: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 43] 0x14143c594: imul rdx, r9`
> MULTIPLY — rdx, r9 (hash mixing step; produces avalanche)

`[ 44] 0x14143c598: mov r11, r9`
> MOV — r11, r9

`[ 45] 0x14143c59b: mov qword ptr [rbp - 0x20], r9`
> MOV — qword ptr [rbp - 0x20], r9

`[ 46] 0x14143c59f: add rbx, rdi`
> ARITHMETIC ADD — rbx, rdi (accumulator update)

`[ 47] 0x14143c5a2: mov r14, rdi`
> MOV — r14, rdi

`[ 48] 0x14143c5a5: mov qword ptr [rbp - 0x40], rdi`
> MOV — qword ptr [rbp - 0x40], rdi

`[ 49] 0x14143c5a9: add rbx, rcx`
> ARITHMETIC ADD — rbx, rcx (accumulator update)

`[ 50] 0x14143c5ac: add rbx, rdx`
> ARITHMETIC ADD — rbx, rdx (accumulator update)


## Chain 52: `0x14045b5c1` (seed=0xb950f87767748f36)

`[  1] 0x142546f5e: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142546f62: movabs rcx, 0xc9575a54b4a642f2`
> LOAD 64-bit constant 0xc9575a54b4a642f2 into rcx (K1 — VIP advancement constant)

`[  3] 0x142546f6c: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142546f6f: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142546f73: movabs rdx, 0xa9433e82ece451d`
> LOAD 64-bit constant 0xa9433e82ece451d into rdx (K2 — operand mixing constant)

`[  6] 0x142546f7d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142546f80: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142546f88: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142546f90: movabs rax, 0x7d57ad33e4217310`
> LOAD 64-bit constant 0x7d57ad33e4217310 into rax (K3 — next-handler jump delta)

`[ 10] 0x142546f9a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142546f9d: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x7d57ad33e4217310 (handler transition)

`[ 12] 0x1403c82fb: jmp 0x140c657c4`
> JMP — 0x140c657c4

`[ 13] 0x140c657c4: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140c657c5: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140c657c8: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 16] 0x140c657cf: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403c82fb)

`[ 17] 0x140c657d3: mov qword ptr [rbp - 0x40], rax`
> MOV — qword ptr [rbp - 0x40], rax

`[ 18] 0x140c657d7: mov r15, qword ptr [r12 + 8]`
> MOV — r15, qword ptr [r12 + 8]

`[ 19] 0x140c657dc: mov qword ptr [rbp - 0x58], r15`
> MOV — qword ptr [rbp - 0x58], r15

`[ 20] 0x140c657e0: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x140c657e5: mov qword ptr [rbp - 0xd8], rax`
> MOV — qword ptr [rbp - 0xd8], rax

`[ 22] 0x140c657ec: mov rax, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into rax

`[ 23] 0x140c657f1: mov qword ptr [rbp - 0xe8], rax`
> MOV — qword ptr [rbp - 0xe8], rax

`[ 24] 0x140c657f8: mov rsi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rsi

`[ 25] 0x140c65800: mov rdi, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rdi

`[ 26] 0x140c65808: mov qword ptr [rbp - 0xc8], rdi`
> MOV — qword ptr [rbp - 0xc8], rdi

`[ 27] 0x140c6580f: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 28] 0x140c65817: movabs rax, 0x2c4fd54676df439a`
> LOAD 64-bit constant 0x2c4fd54676df439a into rax

`[ 29] 0x140c65821: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 30] 0x140c65824: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 31] 0x140c65828: movabs rax, 0x2c4fd54676df4399`
> LOAD 64-bit constant 0x2c4fd54676df4399 into rax

`[ 32] 0x140c65832: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 33] 0x140c65835: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 34] 0x140c65838: seta r8b`
> SET FLAG BYTE — r8b

`[ 35] 0x140c6583c: movabs rax, 0x96f8c72c4e3e5ac4`
> LOAD 64-bit constant 0x96f8c72c4e3e5ac4 into rax

`[ 36] 0x140c65846: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 37] 0x140c65849: lea rdx, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xf0]

`[ 38] 0x140c65850: mov rcx, rsi`
> MOV — rcx, rsi

`[ 39] 0x140c65853: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 40] 0x140c65856: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 41] 0x140c65859: movabs rax, 0xaae2148c27837189`
> LOAD 64-bit constant 0xaae2148c27837189 into rax

`[ 42] 0x140c65863: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 43] 0x140c65866: imul rax, r8`
> MULTIPLY — rax, r8 (hash mixing step; produces avalanche)

`[ 44] 0x140c6586a: movabs rcx, 0xcd945b883aae782d`
> LOAD 64-bit constant 0xcd945b883aae782d into rcx

`[ 45] 0x140c65874: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 46] 0x140c65878: add rcx, qword ptr [r12 + 0xf0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xf0] (accumulator update)

`[ 47] 0x140c65880: mov qword ptr [rbp - 0xc0], rcx`
> MOV — qword ptr [rbp - 0xc0], rcx

`[ 48] 0x140c65887: mov rcx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rcx

`[ 49] 0x140c6588c: mov qword ptr [rbp - 0xa0], rcx`
> MOV — qword ptr [rbp - 0xa0], rcx

`[ 50] 0x140c65893: mov rcx, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rcx


## Chain 53: `0x1403c7c92` (seed=0x5940add6dab095f6)

`[  1] 0x14264c524: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14264c528: movabs rcx, 0x66b047f960b9cb17`
> LOAD 64-bit constant 0x66b047f960b9cb17 into rcx (K1 — VIP advancement constant)

`[  3] 0x14264c532: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14264c535: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14264c539: movabs rdx, 0xe6cabbb5564289e3`
> LOAD 64-bit constant 0xe6cabbb5564289e3 into rdx (K2 — operand mixing constant)

`[  6] 0x14264c543: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14264c546: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14264c54e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14264c556: movabs rax, 0x400f0a2fc4dcd8e6`
> LOAD 64-bit constant 0x400f0a2fc4dcd8e6 into rax (K3 — next-handler jump delta)

`[ 10] 0x14264c560: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14264c563: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x400f0a2fc4dcd8e6 (handler transition)

`[ 12] 0x1404777b6: jmp 0x142669ec3`
> JMP — 0x142669ec3

`[ 13] 0x142669ec3: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142669ec4: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142669ec7: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x142669ece: mov rdx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdx (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x142669ed6: mov rbx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rbx

`[ 18] 0x142669ede: mov r14, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r14

`[ 19] 0x142669ee6: movabs rax, 0xc1a33670657a7d27`
> LOAD 64-bit constant 0xc1a33670657a7d27 into rax

`[ 20] 0x142669ef0: xor rax, r14`
> XOR MIX — rax, r14 (hash avalanche step)

`[ 21] 0x142669ef3: lea r15, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — r15, [rbp - 0xb8]

`[ 22] 0x142669efa: mov rcx, rdx`
> MOV — rcx, rdx

`[ 23] 0x142669efd: mov r11, rdx`
> MOV — r11, rdx

`[ 24] 0x142669f00: mov qword ptr [rbp - 0x90], rdx`
> MOV — qword ptr [rbp - 0x90], rdx

`[ 25] 0x142669f07: sub rcx, r15`
> SUBTRACT — rcx, r15

`[ 26] 0x142669f0a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 27] 0x142669f0d: movabs rdi, 0x7e57a003aaa97e2f`
> LOAD 64-bit constant 0x7e57a003aaa97e2f into rdi

`[ 28] 0x142669f17: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 29] 0x142669f1a: movzx edx, bl`
> MOVZX — edx, bl

`[ 30] 0x142669f1d: movabs rax, 0xc71d4b9d8c5c6a4d`
> LOAD 64-bit constant 0xc71d4b9d8c5c6a4d into rax

`[ 31] 0x142669f27: mov r8, rdx`
> MOV — r8, rdx

`[ 32] 0x142669f2a: xor r8, rax`
> XOR MIX — r8, rax (hash avalanche step)

`[ 33] 0x142669f2d: imul r8, rax`
> MULTIPLY — r8, rax (hash mixing step; produces avalanche)

`[ 34] 0x142669f31: mov rcx, r8`
> MOV — rcx, r8

`[ 35] 0x142669f34: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 36] 0x142669f38: mov rsi, r8`
> MOV — rsi, r8

`[ 37] 0x142669f3b: shr rsi, 0x20`
> BIT SHIFT — rsi, 0x20 (hash avalanche step)

`[ 38] 0x142669f3f: shr rsi, cl`
> BIT SHIFT — rsi, cl (hash avalanche step)

`[ 39] 0x142669f42: xor rsi, r8`
> XOR MIX — rsi, r8 (hash avalanche step)

`[ 40] 0x142669f45: movabs r8, 0x4637655271ac4589`
> LOAD 64-bit constant 0x4637655271ac4589 into r8

`[ 41] 0x142669f4f: mov r9, rdx`
> MOV — r9, rdx

`[ 42] 0x142669f52: xor r9, r8`
> XOR MIX — r9, r8 (hash avalanche step)

`[ 43] 0x142669f55: imul r9, r8`
> MULTIPLY — r9, r8 (hash mixing step; produces avalanche)

`[ 44] 0x142669f59: mov rcx, r9`
> MOV — rcx, r9

`[ 45] 0x142669f5c: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 46] 0x142669f60: mov r10, r9`
> MOV — r10, r9

`[ 47] 0x142669f63: shr r10, 0x20`
> BIT SHIFT — r10, 0x20 (hash avalanche step)

`[ 48] 0x142669f67: shr r10, cl`
> BIT SHIFT — r10, cl (hash avalanche step)

`[ 49] 0x142669f6a: imul rsi, rax`
> MULTIPLY — rsi, rax (hash mixing step; produces avalanche)

`[ 50] 0x142669f6e: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)


## Chain 54: `0x140393152` (seed=0x5340ce6c408afb30)

`[  1] 0x14003e097: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14003e09b: movabs rcx, 0x43da831200a837d`
> LOAD 64-bit constant 0x43da831200a837d into rcx (K1 — VIP advancement constant)

`[  3] 0x14003e0a5: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14003e0a8: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14003e0ac: movabs rdx, 0x2b7df3d310ffc09`
> LOAD 64-bit constant 0x2b7df3d310ffc09 into rdx (K2 — operand mixing constant)

`[  6] 0x14003e0b6: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14003e0b9: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14003e0c1: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14003e0c9: movabs rax, 0xa88189629fa8fc1c`
> LOAD 64-bit constant 0xa88189629fa8fc1c into rax (K3 — next-handler jump delta)

`[ 10] 0x14003e0d3: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14003e0d6: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa88189629fa8fc1c (handler transition)

`[ 12] 0x1403eb88c: jmp 0x141106976`
> JMP — 0x141106976

`[ 13] 0x141106976: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141106977: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14110697a: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x141106981: mov r9, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into r9

`[ 17] 0x141106986: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 18] 0x14110698e: movabs rax, 0x95e528cf981a1ecc`
> LOAD 64-bit constant 0x95e528cf981a1ecc into rax

`[ 19] 0x141106998: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 20] 0x14110699b: setb byte ptr [rbp - 4]`
> SET FLAG BYTE — byte ptr [rbp - 4]

`[ 21] 0x14110699f: movabs rax, 0x95e528cf981a1ecb`
> LOAD 64-bit constant 0x95e528cf981a1ecb into rax

`[ 22] 0x1411069a9: xor ebx, ebx`
> XOR MIX — ebx, ebx (hash avalanche step)

`[ 23] 0x1411069ab: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 24] 0x1411069ae: seta bl`
> SET FLAG BYTE — bl

`[ 25] 0x1411069b1: mov rcx, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rcx

`[ 26] 0x1411069b9: mov qword ptr [rbp - 0x18], rcx`
> MOV — qword ptr [rbp - 0x18], rcx

`[ 27] 0x1411069bd: mov r13, r12`
> MOV — r13, r12

`[ 28] 0x1411069c0: mov qword ptr [rbp - 0x40], r12`
> MOV — qword ptr [rbp - 0x40], r12

`[ 29] 0x1411069c4: movabs rsi, 0x94007a5c70d8afa5`
> LOAD 64-bit constant 0x94007a5c70d8afa5 into rsi

`[ 30] 0x1411069ce: xor rsi, rdx`
> XOR MIX — rsi, rdx (hash avalanche step)

`[ 31] 0x1411069d1: mov r12, rdx`
> MOV — r12, rdx

`[ 32] 0x1411069d4: lea rax, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xc0]

`[ 33] 0x1411069db: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 34] 0x1411069de: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 35] 0x1411069e1: mov r8, rsi`
> MOV — r8, rsi

`[ 36] 0x1411069e4: mov qword ptr [rbp - 0x78], rsi`
> MOV — qword ptr [rbp - 0x78], rsi

`[ 37] 0x1411069e8: movabs rcx, 0xc1f8d7f501425894`
> LOAD 64-bit constant 0xc1f8d7f501425894 into rcx

`[ 38] 0x1411069f2: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 39] 0x1411069f5: mov r14, rcx`
> MOV — r14, rcx

`[ 40] 0x1411069f8: mov r11d, r12d`
> MOV — r11d, r12d

`[ 41] 0x1411069fb: xor r11b, 0x9c`
> XOR MIX — r11b, 0x9c (hash avalanche step)

`[ 42] 0x1411069ff: add r11b, 0x7b`
> ARITHMETIC ADD — r11b, 0x7b (accumulator update)

`[ 43] 0x141106a03: movabs rax, 0x326b2cda74644d6f`
> LOAD 64-bit constant 0x326b2cda74644d6f into rax

`[ 44] 0x141106a0d: mov rsi, r9`
> MOV — rsi, r9

`[ 45] 0x141106a10: xor rsi, rax`
> XOR MIX — rsi, rax (hash avalanche step)

`[ 46] 0x141106a13: imul rsi, rax`
> MULTIPLY — rsi, rax (hash mixing step; produces avalanche)

`[ 47] 0x141106a17: mov rdx, rsi`
> MOV — rdx, rsi

`[ 48] 0x141106a1a: shr rdx, 0x3c`
> BIT SHIFT — rdx, 0x3c (hash avalanche step)

`[ 49] 0x141106a1e: mov rdi, rsi`
> MOV — rdi, rsi

`[ 50] 0x141106a21: mov ecx, r11d`
> MOV — ecx, r11d


## Chain 55: `0x1403f7405` (seed=0xcecba0fda69666f0)

`[  1] 0x141ab4f61: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141ab4f65: movabs rcx, 0x8148cf6ac512762b`
> LOAD 64-bit constant 0x8148cf6ac512762b into rcx (K1 — VIP advancement constant)

`[  3] 0x141ab4f6f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141ab4f72: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141ab4f76: movabs rdx, 0x6429826d19a341b6`
> LOAD 64-bit constant 0x6429826d19a341b6 into rdx (K2 — operand mixing constant)

`[  6] 0x141ab4f80: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141ab4f88: movabs rdx, 0x28de2b0aea55fc65`
> LOAD 64-bit constant 0x28de2b0aea55fc65 into rdx (K2 — operand mixing constant)

`[  8] 0x141ab4f92: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141ab4f95: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x141ab4f9d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141ab4fa5: movabs rax, 0xafeb8f979494e656`
> LOAD 64-bit constant 0xafeb8f979494e656 into rax (K3 — next-handler jump delta)

`[ 12] 0x141ab4faf: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141ab4fb2: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xafeb8f979494e656 (handler transition)

`[ 14] 0x1403e0134: jmp 0x140f8bb3a`
> JMP — 0x140f8bb3a

`[ 15] 0x140f8bb3a: push rbp`
> PUSH to stack — rbp

`[ 16] 0x140f8bb3b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x140f8bb3e: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 18] 0x140f8bb45: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 19] 0x140f8bb4d: mov r10, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r10

`[ 20] 0x140f8bb55: movabs rax, 0x4a4f69a3621a4aa9`
> LOAD 64-bit constant 0x4a4f69a3621a4aa9 into rax

`[ 21] 0x140f8bb5f: imul rax, r11`
> MULTIPLY — rax, r11 (hash mixing step; produces avalanche)

`[ 22] 0x140f8bb63: mov r14, rax`
> MOV — r14, rax

`[ 23] 0x140f8bb66: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 24] 0x140f8bb6a: movabs r9, 0x3471ac5d16b66fa9`
> LOAD 64-bit constant 0x3471ac5d16b66fa9 into r9

`[ 25] 0x140f8bb74: xor r9, r10`
> XOR MIX — r9, r10 (hash avalanche step)

`[ 26] 0x140f8bb77: movabs rax, 0x8e68f15a44078508`
> LOAD 64-bit constant 0x8e68f15a44078508 into rax

`[ 27] 0x140f8bb81: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 28] 0x140f8bb84: setb byte ptr [rbp - 2]`
> SET FLAG BYTE — byte ptr [rbp - 2]

`[ 29] 0x140f8bb88: movabs rax, 0x8e68f15a44078507`
> LOAD 64-bit constant 0x8e68f15a44078507 into rax

`[ 30] 0x140f8bb92: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 31] 0x140f8bb94: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 32] 0x140f8bb97: seta dl`
> SET FLAG BYTE — dl

`[ 33] 0x140f8bb9a: movabs rdi, 0xb5b0965c9de5b558`
> LOAD 64-bit constant 0xb5b0965c9de5b558 into rdi

`[ 34] 0x140f8bba4: lea rax, [rdi - 1]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rdi - 1]

`[ 35] 0x140f8bba8: imul rax, r11`
> MULTIPLY — rax, r11 (hash mixing step; produces avalanche)

`[ 36] 0x140f8bbac: lea rcx, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xd0]

`[ 37] 0x140f8bbb3: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 38] 0x140f8bbb6: mov rsi, rax`
> MOV — rsi, rax

`[ 39] 0x140f8bbb9: sub rsi, r9`
> SUBTRACT — rsi, r9

`[ 40] 0x140f8bbbc: movabs rcx, 0x63a0879039e509e2`
> LOAD 64-bit constant 0x63a0879039e509e2 into rcx

`[ 41] 0x140f8bbc6: add rcx, rsi`
> ARITHMETIC ADD — rcx, rsi (accumulator update)

`[ 42] 0x140f8bbc9: imul rcx, rdx`
> MULTIPLY — rcx, rdx (hash mixing step; produces avalanche)

`[ 43] 0x140f8bbcd: movabs rsi, 0xe1bb23a00d6e709e`
> LOAD 64-bit constant 0xe1bb23a00d6e709e into rsi

`[ 44] 0x140f8bbd7: cmp r10, rsi`
> COMPARE — r10, rsi (condition flag setup)

`[ 45] 0x140f8bbda: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 46] 0x140f8bbde: movabs r8, 0xe1bb23a00d6e709d`
> LOAD 64-bit constant 0xe1bb23a00d6e709d into r8

`[ 47] 0x140f8bbe8: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 48] 0x140f8bbea: cmp r10, r8`
> COMPARE — r10, r8 (condition flag setup)

`[ 49] 0x140f8bbed: seta sil`
> SET FLAG BYTE — sil

`[ 50] 0x140f8bbf1: mov rbx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rbx (dispatcher base — adds base to compute next-handler address)


## Chain 56: `0x140414f9d` (seed=0x8f40b6678c55cd11)

`[  1] 0x142513b59: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142513b5d: movabs rcx, 0x14906833dc64cc8f`
> LOAD 64-bit constant 0x14906833dc64cc8f into rcx (K1 — VIP advancement constant)

`[  3] 0x142513b67: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142513b6a: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142513b6e: movabs rdx, 0xae51c05e8a350a26`
> LOAD 64-bit constant 0xae51c05e8a350a26 into rdx (K2 — operand mixing constant)

`[  6] 0x142513b78: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142513b7b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142513b83: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142513b8b: movabs rax, 0x5c2ee16497836619`
> LOAD 64-bit constant 0x5c2ee16497836619 into rax (K3 — next-handler jump delta)

`[ 10] 0x142513b95: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142513b98: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x5c2ee16497836619 (handler transition)

`[ 12] 0x1403e3d7c: jmp 0x140ffdd99`
> JMP — 0x140ffdd99

`[ 13] 0x140ffdd99: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140ffdd9a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140ffdd9d: sub rsp, 0xa8`
> SUBTRACT — rsp, 0xa8

`[ 16] 0x140ffdda4: mov rsi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rsi

`[ 17] 0x140ffddac: mov qword ptr [rbp - 0x48], rsi`
> MOV — qword ptr [rbp - 0x48], rsi

`[ 18] 0x140ffddb0: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 19] 0x140ffddb8: mov qword ptr [rbp - 0x30], rdx`
> MOV — qword ptr [rbp - 0x30], rdx

`[ 20] 0x140ffddbc: movabs rax, 0x408830d2611ea1d2`
> LOAD 64-bit constant 0x408830d2611ea1d2 into rax

`[ 21] 0x140ffddc6: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 22] 0x140ffddc9: movabs rcx, 0x6289d8843d0f8abd`
> LOAD 64-bit constant 0x6289d8843d0f8abd into rcx

`[ 23] 0x140ffddd3: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 24] 0x140ffddd5: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 25] 0x140ffddd8: seta dil`
> SET FLAG BYTE — dil

`[ 26] 0x140ffdddc: mov qword ptr [rbp - 8], rdi`
> MOV — qword ptr [rbp - 8], rdi

`[ 27] 0x140ffdde0: mov rdx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdx

`[ 28] 0x140ffdde8: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)

`[ 29] 0x140ffddeb: lea rcx, [rbp - 0x50]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x50]

`[ 30] 0x140ffddef: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 31] 0x140ffddf2: movabs rsi, 0x7d1a4614779476dd`
> LOAD 64-bit constant 0x7d1a4614779476dd into rsi

`[ 32] 0x140ffddfc: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 33] 0x140ffddff: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)

`[ 34] 0x140ffde03: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 35] 0x140ffde06: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 36] 0x140ffde0a: mov ecx, 0x1fffff`
> MOV — ecx, 0x1fffff

`[ 37] 0x140ffde0f: mov r8, rdx`
> MOV — r8, rdx

`[ 38] 0x140ffde12: and r8, rcx`
> BITWISE AND — r8, rcx

`[ 39] 0x140ffde15: imul r10, r8, 0xd3613`
> MULTIPLY — r10, r8, 0xd3613 (hash mixing step; produces avalanche)

`[ 40] 0x140ffde1c: imul rax, r8, 0x1f6f64`
> MULTIPLY — rax, r8, 0x1f6f64 (hash mixing step; produces avalanche)

`[ 41] 0x140ffde23: mov r9, rax`
> MOV — r9, rax

`[ 42] 0x140ffde26: shl r9, 0x15`
> BIT SHIFT — r9, 0x15 (hash avalanche step)

`[ 43] 0x140ffde2a: add r9, r10`
> ARITHMETIC ADD — r9, r10 (accumulator update)

`[ 44] 0x140ffde2d: mov rbx, rdx`
> MOV — rbx, rdx

`[ 45] 0x140ffde30: mov r13, rdx`
> MOV — r13, rdx

`[ 46] 0x140ffde33: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 47] 0x140ffde37: shr rbx, 0x15`
> BIT SHIFT — rbx, 0x15 (hash avalanche step)

`[ 48] 0x140ffde3b: and rbx, rcx`
> BITWISE AND — rbx, rcx

`[ 49] 0x140ffde3e: imul rdi, rbx, 0xd3613`
> MULTIPLY — rdi, rbx, 0xd3613 (hash mixing step; produces avalanche)

`[ 50] 0x140ffde45: mov rdx, rdi`
> MOV — rdx, rdi


## Chain 57: `0x14041ded4` (seed=0xad91ae19c05da3f9)

`[  1] 0x141b21cf7: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141b21cfb: movabs rcx, 0x4a140b651edbe20d`
> LOAD 64-bit constant 0x4a140b651edbe20d into rcx (K1 — VIP advancement constant)

`[  3] 0x141b21d05: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141b21d08: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141b21d0c: movabs rdx, 0xeea1dac11bca8d1e`
> LOAD 64-bit constant 0xeea1dac11bca8d1e into rdx (K2 — operand mixing constant)

`[  6] 0x141b21d16: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141b21d19: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141b21d21: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141b21d29: movabs rax, 0x85a468120ff6ad4`
> LOAD 64-bit constant 0x85a468120ff6ad4 into rax (K3 — next-handler jump delta)

`[ 10] 0x141b21d33: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141b21d36: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x85a468120ff6ad4 (handler transition)

`[ 12] 0x140392e9d: jmp 0x140076065`
> JMP — 0x140076065

`[ 13] 0x140076065: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140076066: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140076069: sub rsp, 0x128`
> SUBTRACT — rsp, 0x128

`[ 16] 0x140076070: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 17] 0x140076078: mov rsi, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rsi

`[ 18] 0x140076080: movabs rdi, 0x34358aecc252d8aa`
> LOAD 64-bit constant 0x34358aecc252d8aa into rdi

`[ 19] 0x14007608a: xor rdi, rsi`
> XOR MIX — rdi, rsi (hash avalanche step)

`[ 20] 0x14007608d: movabs rax, 0xab4cf5a26545d51d`
> LOAD 64-bit constant 0xab4cf5a26545d51d into rax

`[ 21] 0x140076097: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 22] 0x140076099: cmp rsi, rax`
> COMPARE — rsi, rax (condition flag setup)

`[ 23] 0x14007609c: seta dl`
> SET FLAG BYTE — dl

`[ 24] 0x14007609f: mov r10, rdx`
> MOV — r10, rdx

`[ 25] 0x1400760a2: mov rdx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdx (dispatcher base — adds base to compute next-handler address)

`[ 26] 0x1400760aa: mov qword ptr [rbp - 0x120], rdx`
> MOV — qword ptr [rbp - 0x120], rdx

`[ 27] 0x1400760b1: movabs r9, 0x362b57d96fbc08a6`
> LOAD 64-bit constant 0x362b57d96fbc08a6 into r9

`[ 28] 0x1400760bb: mov rcx, r8`
> MOV — rcx, r8

`[ 29] 0x1400760be: imul rcx, r9`
> MULTIPLY — rcx, r9 (hash mixing step; produces avalanche)

`[ 30] 0x1400760c2: mov qword ptr [rbp - 0x118], rcx`
> MOV — qword ptr [rbp - 0x118], rcx

`[ 31] 0x1400760c9: movabs rax, 0x33920de4dfb3d88c`
> LOAD 64-bit constant 0x33920de4dfb3d88c into rax

`[ 32] 0x1400760d3: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 33] 0x1400760d6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 34] 0x1400760d9: sub rax, rdi`
> SUBTRACT — rax, rdi

`[ 35] 0x1400760dc: movabs rcx, 0xe4dfa8b758adb634`
> LOAD 64-bit constant 0xe4dfa8b758adb634 into rcx

`[ 36] 0x1400760e6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 37] 0x1400760e9: imul rcx, r10`
> MULTIPLY — rcx, r10 (hash mixing step; produces avalanche)

`[ 38] 0x1400760ed: mov r11, r10`
> MOV — r11, r10

`[ 39] 0x1400760f0: mov qword ptr [rbp - 0x40], r10`
> MOV — qword ptr [rbp - 0x40], r10

`[ 40] 0x1400760f4: add rdi, r8`
> ARITHMETIC ADD — rdi, r8 (accumulator update)

`[ 41] 0x1400760f7: mov r10, r8`
> MOV — r10, r8

`[ 42] 0x1400760fa: mov qword ptr [rbp - 0x108], r8`
> MOV — qword ptr [rbp - 0x108], r8

`[ 43] 0x140076101: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 44] 0x140076104: mov qword ptr [rbp - 0x30], rdi`
> MOV — qword ptr [rbp - 0x30], rdi

`[ 45] 0x140076108: movabs rax, 0x2f073ba1fcef5dd4`
> LOAD 64-bit constant 0x2f073ba1fcef5dd4 into rax

`[ 46] 0x140076112: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 47] 0x140076115: movabs rcx, 0xb0df14e3e3f5f376`
> LOAD 64-bit constant 0xb0df14e3e3f5f376 into rcx

`[ 48] 0x14007611f: xor rcx, rsi`
> XOR MIX — rcx, rsi (hash avalanche step)

`[ 49] 0x140076122: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 50] 0x140076125: sub rcx, rax`
> SUBTRACT — rcx, rax


## Chain 58: `0x140480109` (seed=0xfa2e6ff725f4d5f7)

`[  1] 0x1400a581d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400a5821: movabs rcx, 0x5fd2f63471bb2b5e`
> LOAD 64-bit constant 0x5fd2f63471bb2b5e into rcx (K1 — VIP advancement constant)

`[  3] 0x1400a582b: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400a582e: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400a5832: movabs rdx, 0xccac29c5e2b58ce8`
> LOAD 64-bit constant 0xccac29c5e2b58ce8 into rdx (K2 — operand mixing constant)

`[  6] 0x1400a583c: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1400a583f: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1400a5847: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1400a584f: movabs rax, 0xa5fe99d4688a6224`
> LOAD 64-bit constant 0xa5fe99d4688a6224 into rax (K3 — next-handler jump delta)

`[ 10] 0x1400a5859: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1400a585c: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa5fe99d4688a6224 (handler transition)

`[ 12] 0x1403aa13c: jmp 0x14016dca1`
> JMP — 0x14016dca1

`[ 13] 0x14016dca1: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14016dca2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14016dca5: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x14016dcac: mov rsi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rsi

`[ 17] 0x14016dcb4: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 18] 0x14016dcb8: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 19] 0x14016dcc0: movabs rbx, 0xd34ada0a1594ae25`
> LOAD 64-bit constant 0xd34ada0a1594ae25 into rbx

`[ 20] 0x14016dcca: xor rbx, r9`
> XOR MIX — rbx, r9 (hash avalanche step)

`[ 21] 0x14016dccd: movabs rax, 0x70365de637155b32`
> LOAD 64-bit constant 0x70365de637155b32 into rax

`[ 22] 0x14016dcd7: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 23] 0x14016dcda: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 24] 0x14016dcde: movabs rax, 0x70365de637155b31`
> LOAD 64-bit constant 0x70365de637155b31 into rax

`[ 25] 0x14016dce8: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 26] 0x14016dcea: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 27] 0x14016dced: seta dl`
> SET FLAG BYTE — dl

`[ 28] 0x14016dcf0: mov rdi, rdx`
> MOV — rdi, rdx

`[ 29] 0x14016dcf3: mov qword ptr [rbp - 0x20], rdx`
> MOV — qword ptr [rbp - 0x20], rdx

`[ 30] 0x14016dcf7: mov rdx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdx

`[ 31] 0x14016dcff: movabs rax, 0xbe88246faa18d824`
> LOAD 64-bit constant 0xbe88246faa18d824 into rax

`[ 32] 0x14016dd09: xor rax, r9`
> XOR MIX — rax, r9 (hash avalanche step)

`[ 33] 0x14016dd0c: sub rax, rbx`
> SUBTRACT — rax, rbx

`[ 34] 0x14016dd0f: movabs rcx, 0x688db5c8fc2f052f`
> LOAD 64-bit constant 0x688db5c8fc2f052f into rcx

`[ 35] 0x14016dd19: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 36] 0x14016dd1c: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 37] 0x14016dd20: add rbx, rsi`
> ARITHMETIC ADD — rbx, rsi (accumulator update)

`[ 38] 0x14016dd23: add rbx, rcx`
> ARITHMETIC ADD — rbx, rcx (accumulator update)

`[ 39] 0x14016dd26: movabs rax, 0x84dd0dbe608ee5c1`
> LOAD 64-bit constant 0x84dd0dbe608ee5c1 into rax

`[ 40] 0x14016dd30: xor rax, r9`
> XOR MIX — rax, r9 (hash avalanche step)

`[ 41] 0x14016dd33: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 42] 0x14016dd37: movabs rcx, 0x1fffffffff`
> LOAD 64-bit constant 0x1fffffffff into rcx

`[ 43] 0x14016dd41: mov rsi, rdx`
> MOV — rsi, rdx

`[ 44] 0x14016dd44: mov qword ptr [rbp - 0x30], rdx`
> MOV — qword ptr [rbp - 0x30], rdx

`[ 45] 0x14016dd48: and rcx, rdx`
> BITWISE AND — rcx, rdx

`[ 46] 0x14016dd4b: shr rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 47] 0x14016dd4f: movabs rdx, 0x8ea1602000000000`
> LOAD 64-bit constant 0x8ea1602000000000 into rdx

`[ 48] 0x14016dd59: mov rax, rsi`
> MOV — rax, rsi

`[ 49] 0x14016dd5c: mul rdx`
> MUL — rdx

`[ 50] 0x14016dd5f: mov r10, rax`
> MOV — r10, rax


## Chain 59: `0x1403aabf4` (seed=0x42ea105b7754ee05)

`[  1] 0x1418c2913: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1418c2917: movabs rcx, 0x781176a59c9a68b7`
> LOAD 64-bit constant 0x781176a59c9a68b7 into rcx (K1 — VIP advancement constant)

`[  3] 0x1418c2921: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1418c2924: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1418c2928: movabs rdx, 0x9e86267b9bbf6e1c`
> LOAD 64-bit constant 0x9e86267b9bbf6e1c into rdx (K2 — operand mixing constant)

`[  6] 0x1418c2932: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1418c2935: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1418c293d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1418c2945: movabs rax, 0x450478feec55cb03`
> LOAD 64-bit constant 0x450478feec55cb03 into rax (K3 — next-handler jump delta)

`[ 10] 0x1418c294f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1418c2952: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x450478feec55cb03 (handler transition)

`[ 12] 0x140455f82: jmp 0x14214d46c`
> JMP — 0x14214d46c

`[ 13] 0x14214d46c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14214d46d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14214d470: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 16] 0x14214d477: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140455f82)

`[ 17] 0x14214d47b: mov qword ptr [rbp - 0x20], rax`
> MOV — qword ptr [rbp - 0x20], rax

`[ 18] 0x14214d47f: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x14214d484: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 20] 0x14214d488: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x14214d48d: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 22] 0x14214d491: mov rbx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rbx

`[ 23] 0x14214d496: mov qword ptr [rbp - 0x88], rbx`
> MOV — qword ptr [rbp - 0x88], rbx

`[ 24] 0x14214d49d: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 25] 0x14214d4a5: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 26] 0x14214d4ad: movabs rcx, 0x97cd98c88cba764a`
> LOAD 64-bit constant 0x97cd98c88cba764a into rcx

`[ 27] 0x14214d4b7: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 28] 0x14214d4ba: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 29] 0x14214d4be: movabs rcx, 0x97cd98c88cba7649`
> LOAD 64-bit constant 0x97cd98c88cba7649 into rcx

`[ 30] 0x14214d4c8: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 31] 0x14214d4cb: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 32] 0x14214d4ce: seta r14b`
> SET FLAG BYTE — r14b

`[ 33] 0x14214d4d2: lea rcx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc8]

`[ 34] 0x14214d4d9: mov rdx, rax`
> MOV — rdx, rax

`[ 35] 0x14214d4dc: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 36] 0x14214d4df: movabs rsi, 0x31ba143a35d77e66`
> LOAD 64-bit constant 0x31ba143a35d77e66 into rsi

`[ 37] 0x14214d4e9: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 38] 0x14214d4ec: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 39] 0x14214d4ef: movabs r8, 0x2f35dd12d93cdde9`
> LOAD 64-bit constant 0x2f35dd12d93cdde9 into r8

`[ 40] 0x14214d4f9: add r8, rsi`
> ARITHMETIC ADD — r8, rsi (accumulator update)

`[ 41] 0x14214d4fc: mov rsi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rsi

`[ 42] 0x14214d504: mov qword ptr [rbp - 0x38], rsi`
> MOV — qword ptr [rbp - 0x38], rsi

`[ 43] 0x14214d508: imul r8, r14`
> MULTIPLY — r8, r14 (hash mixing step; produces avalanche)

`[ 44] 0x14214d50c: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 45] 0x14214d514: mov qword ptr [rbp - 0xa8], r9`
> MOV — qword ptr [rbp - 0xa8], r9

`[ 46] 0x14214d51b: mov rsi, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rsi

`[ 47] 0x14214d523: mov qword ptr [rbp - 0x90], rsi`
> MOV — qword ptr [rbp - 0x90], rsi

`[ 48] 0x14214d52a: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 49] 0x14214d532: mov qword ptr [rbp - 0x50], rsi`
> MOV — qword ptr [rbp - 0x50], rsi

`[ 50] 0x14214d536: mov rsi, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into rsi


## Chain 60: `0x14047204a` (seed=0x61a470c77bf1409)

`[  1] 0x1414c66ac: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1414c66b0: movabs rcx, 0xb4e13ff49c3042b3`
> LOAD 64-bit constant 0xb4e13ff49c3042b3 into rcx (K1 — VIP advancement constant)

`[  3] 0x1414c66ba: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1414c66bd: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1414c66c1: movabs rdx, 0x6ef19e24a10cfb3a`
> LOAD 64-bit constant 0x6ef19e24a10cfb3a into rdx (K2 — operand mixing constant)

`[  6] 0x1414c66cb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1414c66ce: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1414c66d6: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1414c66de: movabs rax, 0x450478feec55cb03`
> LOAD 64-bit constant 0x450478feec55cb03 into rax (K3 — next-handler jump delta)

`[ 10] 0x1414c66e8: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1414c66eb: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x450478feec55cb03 (handler transition)

`[ 12] 0x140455f82: jmp 0x14214d46c`
> JMP — 0x14214d46c

`[ 13] 0x14214d46c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14214d46d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14214d470: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 16] 0x14214d477: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140455f82)

`[ 17] 0x14214d47b: mov qword ptr [rbp - 0x20], rax`
> MOV — qword ptr [rbp - 0x20], rax

`[ 18] 0x14214d47f: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x14214d484: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 20] 0x14214d488: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x14214d48d: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 22] 0x14214d491: mov rbx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rbx

`[ 23] 0x14214d496: mov qword ptr [rbp - 0x88], rbx`
> MOV — qword ptr [rbp - 0x88], rbx

`[ 24] 0x14214d49d: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 25] 0x14214d4a5: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 26] 0x14214d4ad: movabs rcx, 0x97cd98c88cba764a`
> LOAD 64-bit constant 0x97cd98c88cba764a into rcx

`[ 27] 0x14214d4b7: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 28] 0x14214d4ba: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 29] 0x14214d4be: movabs rcx, 0x97cd98c88cba7649`
> LOAD 64-bit constant 0x97cd98c88cba7649 into rcx

`[ 30] 0x14214d4c8: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 31] 0x14214d4cb: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 32] 0x14214d4ce: seta r14b`
> SET FLAG BYTE — r14b

`[ 33] 0x14214d4d2: lea rcx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc8]

`[ 34] 0x14214d4d9: mov rdx, rax`
> MOV — rdx, rax

`[ 35] 0x14214d4dc: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 36] 0x14214d4df: movabs rsi, 0x31ba143a35d77e66`
> LOAD 64-bit constant 0x31ba143a35d77e66 into rsi

`[ 37] 0x14214d4e9: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 38] 0x14214d4ec: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 39] 0x14214d4ef: movabs r8, 0x2f35dd12d93cdde9`
> LOAD 64-bit constant 0x2f35dd12d93cdde9 into r8

`[ 40] 0x14214d4f9: add r8, rsi`
> ARITHMETIC ADD — r8, rsi (accumulator update)

`[ 41] 0x14214d4fc: mov rsi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rsi

`[ 42] 0x14214d504: mov qword ptr [rbp - 0x38], rsi`
> MOV — qword ptr [rbp - 0x38], rsi

`[ 43] 0x14214d508: imul r8, r14`
> MULTIPLY — r8, r14 (hash mixing step; produces avalanche)

`[ 44] 0x14214d50c: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 45] 0x14214d514: mov qword ptr [rbp - 0xa8], r9`
> MOV — qword ptr [rbp - 0xa8], r9

`[ 46] 0x14214d51b: mov rsi, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rsi

`[ 47] 0x14214d523: mov qword ptr [rbp - 0x90], rsi`
> MOV — qword ptr [rbp - 0x90], rsi

`[ 48] 0x14214d52a: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 49] 0x14214d532: mov qword ptr [rbp - 0x50], rsi`
> MOV — qword ptr [rbp - 0x50], rsi

`[ 50] 0x14214d536: mov rsi, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into rsi


## Chain 61: `0x140410017` (seed=0x4634b2d4fd8a8c59)

`[  1] 0x1401a9903: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401a9907: movabs rcx, 0x681b3dcc8871b5f9`
> LOAD 64-bit constant 0x681b3dcc8871b5f9 into rcx (K1 — VIP advancement constant)

`[  3] 0x1401a9911: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401a9914: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401a9918: movabs rdx, 0x355d32620eee43c0`
> LOAD 64-bit constant 0x355d32620eee43c0 into rdx (K2 — operand mixing constant)

`[  6] 0x1401a9922: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1401a9925: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1401a992d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1401a9935: movabs rax, 0x51b00f5e7a3fe00a`
> LOAD 64-bit constant 0x51b00f5e7a3fe00a into rax (K3 — next-handler jump delta)

`[ 10] 0x1401a993f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1401a9942: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x51b00f5e7a3fe00a (handler transition)

`[ 12] 0x1403c601f: jmp 0x140c1099d`
> JMP — 0x140c1099d

`[ 13] 0x140c1099d: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140c1099e: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140c109a1: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x140c109a8: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403c601f)

`[ 17] 0x140c109ac: mov qword ptr [rbp - 0x38], rax`
> MOV — qword ptr [rbp - 0x38], rax

`[ 18] 0x140c109b0: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x140c109b5: mov qword ptr [rbp - 0xa8], rax`
> MOV — qword ptr [rbp - 0xa8], rax

`[ 20] 0x140c109bc: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x140c109c1: mov qword ptr [rbp - 0xc0], rax`
> MOV — qword ptr [rbp - 0xc0], rax

`[ 22] 0x140c109c8: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 23] 0x140c109d0: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 24] 0x140c109d8: movabs rcx, 0x9cbf756f176ebffb`
> LOAD 64-bit constant 0x9cbf756f176ebffb into rcx

`[ 25] 0x140c109e2: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 26] 0x140c109e5: movabs rdx, 0xb64e786ff045bf5a`
> LOAD 64-bit constant 0xb64e786ff045bf5a into rdx

`[ 27] 0x140c109ef: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 28] 0x140c109f2: setb byte ptr [rbp - 4]`
> SET FLAG BYTE — byte ptr [rbp - 4]

`[ 29] 0x140c109f6: movabs rdx, 0xb64e786ff045bf59`
> LOAD 64-bit constant 0xb64e786ff045bf59 into rdx

`[ 30] 0x140c10a00: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 31] 0x140c10a02: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 32] 0x140c10a05: seta dil`
> SET FLAG BYTE — dil

`[ 33] 0x140c10a09: mov r10, rdi`
> MOV — r10, rdi

`[ 34] 0x140c10a0c: lea rsi, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xe0]

`[ 35] 0x140c10a13: mov rdx, rsi`
> MOV — rdx, rsi

`[ 36] 0x140c10a16: mov rbx, rsi`
> MOV — rbx, rsi

`[ 37] 0x140c10a19: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 38] 0x140c10a1c: mov rsi, rdx`
> MOV — rsi, rdx

`[ 39] 0x140c10a1f: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 40] 0x140c10a22: movabs rdi, 0xe72e90581b166f6a`
> LOAD 64-bit constant 0xe72e90581b166f6a into rdi

`[ 41] 0x140c10a2c: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 42] 0x140c10a2f: mov r14, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r14

`[ 43] 0x140c10a37: imul rdi, r10`
> MULTIPLY — rdi, r10 (hash mixing step; produces avalanche)

`[ 44] 0x140c10a3b: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 45] 0x140c10a3e: add rcx, rdi`
> ARITHMETIC ADD — rcx, rdi (accumulator update)

`[ 46] 0x140c10a41: mov r15, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r15 (dispatcher base — adds base to compute next-handler address)

`[ 47] 0x140c10a49: mov rsi, qword ptr [r12 + 0xe0]`
> LOAD VM context[0xe0] into rsi

`[ 48] 0x140c10a51: mov qword ptr [rbp - 0xb8], rsi`
> MOV — qword ptr [rbp - 0xb8], rsi

`[ 49] 0x140c10a58: mov rsi, qword ptr [r12 + 0xd8]`
> LOAD VM context[0xd8] into rsi

`[ 50] 0x140c10a60: mov qword ptr [rbp - 0xb0], rsi`
> MOV — qword ptr [rbp - 0xb0], rsi


## Chain 62: `0x14043c34e` (seed=0x9b9ef2583db98979)

`[  1] 0x1411530bd: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1411530c1: movabs rcx, 0x659f579d994c9b4c`
> LOAD 64-bit constant 0x659f579d994c9b4c into rcx (K1 — VIP advancement constant)

`[  3] 0x1411530cb: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1411530ce: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1411530d2: movabs rdx, 0x300adff14c1ade1c`
> LOAD 64-bit constant 0x300adff14c1ade1c into rdx (K2 — operand mixing constant)

`[  6] 0x1411530dc: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1411530df: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1411530e7: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1411530ef: movabs rax, 0xfec1b60a29371f42`
> LOAD 64-bit constant 0xfec1b60a29371f42 into rax (K3 — next-handler jump delta)

`[ 10] 0x1411530f9: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1411530fc: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xfec1b60a29371f42 (handler transition)

`[ 12] 0x1403d81ca: jmp 0x140e7fbce`
> JMP — 0x140e7fbce

`[ 13] 0x140e7fbce: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140e7fbcf: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140e7fbd2: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x140e7fbd9: mov r15, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r15

`[ 17] 0x140e7fbe1: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 18] 0x140e7fbe9: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 19] 0x140e7fbf1: mov qword ptr [rbp - 0x48], r12`
> MOV — qword ptr [rbp - 0x48], r12

`[ 20] 0x140e7fbf5: movabs rax, 0x392b1e188065bae8`
> LOAD 64-bit constant 0x392b1e188065bae8 into rax

`[ 21] 0x140e7fbff: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 22] 0x140e7fc02: setb byte ptr [rbp - 0x38]`
> SET FLAG BYTE — byte ptr [rbp - 0x38]

`[ 23] 0x140e7fc06: movabs rax, 0x392b1e188065bae7`
> LOAD 64-bit constant 0x392b1e188065bae7 into rax

`[ 24] 0x140e7fc10: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 25] 0x140e7fc13: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 26] 0x140e7fc16: seta r14b`
> SET FLAG BYTE — r14b

`[ 27] 0x140e7fc1a: movabs rax, 0xe151ba0d956131ab`
> LOAD 64-bit constant 0xe151ba0d956131ab into rax

`[ 28] 0x140e7fc24: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 29] 0x140e7fc27: lea rsi, [rbp - 0x70]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x70]

`[ 30] 0x140e7fc2b: mov rcx, r15`
> MOV — rcx, r15

`[ 31] 0x140e7fc2e: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 32] 0x140e7fc31: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 33] 0x140e7fc34: movabs rax, 0xd50797bbe34aa9f2`
> LOAD 64-bit constant 0xd50797bbe34aa9f2 into rax

`[ 34] 0x140e7fc3e: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 35] 0x140e7fc41: mov rbx, rax`
> MOV — rbx, rax

`[ 36] 0x140e7fc44: movabs rsi, 0x19ab76ced49c8e6b`
> LOAD 64-bit constant 0x19ab76ced49c8e6b into rsi

`[ 37] 0x140e7fc4e: mov r8, rdi`
> MOV — r8, rdi

`[ 38] 0x140e7fc51: mov r11, rdi`
> MOV — r11, rdi

`[ 39] 0x140e7fc54: xor r8, rsi`
> XOR MIX — r8, rsi (hash avalanche step)

`[ 40] 0x140e7fc57: imul r8, rsi`
> MULTIPLY — r8, rsi (hash mixing step; produces avalanche)

`[ 41] 0x140e7fc5b: mov rcx, r8`
> MOV — rcx, r8

`[ 42] 0x140e7fc5e: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 43] 0x140e7fc62: mov r13, r8`
> MOV — r13, r8

`[ 44] 0x140e7fc65: shr r13, 0x20`
> BIT SHIFT — r13, 0x20 (hash avalanche step)

`[ 45] 0x140e7fc69: shr r13, cl`
> BIT SHIFT — r13, cl (hash avalanche step)

`[ 46] 0x140e7fc6c: xor r13, r8`
> XOR MIX — r13, r8 (hash avalanche step)

`[ 47] 0x140e7fc6f: movabs r9, 0x18e572366ee99915`
> LOAD 64-bit constant 0x18e572366ee99915 into r9

`[ 48] 0x140e7fc79: xor rdi, r9`
> XOR MIX — rdi, r9 (hash avalanche step)

`[ 49] 0x140e7fc7c: imul rdi, r9`
> MULTIPLY — rdi, r9 (hash mixing step; produces avalanche)

`[ 50] 0x140e7fc80: mov rcx, rdi`
> MOV — rcx, rdi


## Chain 63: `0x140483c67` (seed=0x8b848820f467f062)

`[  1] 0x14208a6c0: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14208a6c4: movabs rcx, 0x75b9c1d4e29e3463`
> LOAD 64-bit constant 0x75b9c1d4e29e3463 into rcx (K1 — VIP advancement constant)

`[  3] 0x14208a6ce: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14208a6d1: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14208a6d5: movabs rdx, 0x95e2e412a0ec1627`
> LOAD 64-bit constant 0x95e2e412a0ec1627 into rdx (K2 — operand mixing constant)

`[  6] 0x14208a6df: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14208a6e2: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14208a6ea: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14208a6f2: movabs rax, 0xfec1b60a29371f42`
> LOAD 64-bit constant 0xfec1b60a29371f42 into rax (K3 — next-handler jump delta)

`[ 10] 0x14208a6fc: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14208a6ff: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xfec1b60a29371f42 (handler transition)

`[ 12] 0x1403d81ca: jmp 0x140e7fbce`
> JMP — 0x140e7fbce

`[ 13] 0x140e7fbce: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140e7fbcf: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140e7fbd2: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x140e7fbd9: mov r15, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r15

`[ 17] 0x140e7fbe1: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 18] 0x140e7fbe9: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 19] 0x140e7fbf1: mov qword ptr [rbp - 0x48], r12`
> MOV — qword ptr [rbp - 0x48], r12

`[ 20] 0x140e7fbf5: movabs rax, 0x392b1e188065bae8`
> LOAD 64-bit constant 0x392b1e188065bae8 into rax

`[ 21] 0x140e7fbff: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 22] 0x140e7fc02: setb byte ptr [rbp - 0x38]`
> SET FLAG BYTE — byte ptr [rbp - 0x38]

`[ 23] 0x140e7fc06: movabs rax, 0x392b1e188065bae7`
> LOAD 64-bit constant 0x392b1e188065bae7 into rax

`[ 24] 0x140e7fc10: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 25] 0x140e7fc13: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 26] 0x140e7fc16: seta r14b`
> SET FLAG BYTE — r14b

`[ 27] 0x140e7fc1a: movabs rax, 0xe151ba0d956131ab`
> LOAD 64-bit constant 0xe151ba0d956131ab into rax

`[ 28] 0x140e7fc24: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 29] 0x140e7fc27: lea rsi, [rbp - 0x70]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x70]

`[ 30] 0x140e7fc2b: mov rcx, r15`
> MOV — rcx, r15

`[ 31] 0x140e7fc2e: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 32] 0x140e7fc31: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 33] 0x140e7fc34: movabs rax, 0xd50797bbe34aa9f2`
> LOAD 64-bit constant 0xd50797bbe34aa9f2 into rax

`[ 34] 0x140e7fc3e: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 35] 0x140e7fc41: mov rbx, rax`
> MOV — rbx, rax

`[ 36] 0x140e7fc44: movabs rsi, 0x19ab76ced49c8e6b`
> LOAD 64-bit constant 0x19ab76ced49c8e6b into rsi

`[ 37] 0x140e7fc4e: mov r8, rdi`
> MOV — r8, rdi

`[ 38] 0x140e7fc51: mov r11, rdi`
> MOV — r11, rdi

`[ 39] 0x140e7fc54: xor r8, rsi`
> XOR MIX — r8, rsi (hash avalanche step)

`[ 40] 0x140e7fc57: imul r8, rsi`
> MULTIPLY — r8, rsi (hash mixing step; produces avalanche)

`[ 41] 0x140e7fc5b: mov rcx, r8`
> MOV — rcx, r8

`[ 42] 0x140e7fc5e: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 43] 0x140e7fc62: mov r13, r8`
> MOV — r13, r8

`[ 44] 0x140e7fc65: shr r13, 0x20`
> BIT SHIFT — r13, 0x20 (hash avalanche step)

`[ 45] 0x140e7fc69: shr r13, cl`
> BIT SHIFT — r13, cl (hash avalanche step)

`[ 46] 0x140e7fc6c: xor r13, r8`
> XOR MIX — r13, r8 (hash avalanche step)

`[ 47] 0x140e7fc6f: movabs r9, 0x18e572366ee99915`
> LOAD 64-bit constant 0x18e572366ee99915 into r9

`[ 48] 0x140e7fc79: xor rdi, r9`
> XOR MIX — rdi, r9 (hash avalanche step)

`[ 49] 0x140e7fc7c: imul rdi, r9`
> MULTIPLY — rdi, r9 (hash mixing step; produces avalanche)

`[ 50] 0x140e7fc80: mov rcx, rdi`
> MOV — rcx, rdi


## Chain 64: `0x1403ba1bb` (seed=0xaa373a919f34bb63)

`[  1] 0x1429a29e4: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1429a29e8: movabs rcx, 0x848f4dda8504fa98`
> LOAD 64-bit constant 0x848f4dda8504fa98 into rcx (K1 — VIP advancement constant)

`[  3] 0x1429a29f2: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1429a29f5: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1429a29f9: movabs rdx, 0xd84e6ba768ddb8d4`
> LOAD 64-bit constant 0xd84e6ba768ddb8d4 into rdx (K2 — operand mixing constant)

`[  6] 0x1429a2a03: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1429a2a06: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1429a2a0e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1429a2a16: movabs rax, 0xd1397793dc0f9e5a`
> LOAD 64-bit constant 0xd1397793dc0f9e5a into rax (K3 — next-handler jump delta)

`[ 10] 0x1429a2a20: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1429a2a23: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd1397793dc0f9e5a (handler transition)

`[ 12] 0x140499218: jmp 0x142b2498c`
> JMP — 0x142b2498c

`[ 13] 0x142b2498c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142b2498d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142b24990: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x142b24997: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140499218)

`[ 17] 0x142b2499b: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 18] 0x142b2499f: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x142b249a4: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 20] 0x142b249a8: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 21] 0x142b249b0: movabs rsi, 0xb49f01521dbe0164`
> LOAD 64-bit constant 0xb49f01521dbe0164 into rsi

`[ 22] 0x142b249ba: xor rsi, r8`
> XOR MIX — rsi, r8 (hash avalanche step)

`[ 23] 0x142b249bd: movabs rax, 0x73c993fd197ff362`
> LOAD 64-bit constant 0x73c993fd197ff362 into rax

`[ 24] 0x142b249c7: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 25] 0x142b249c9: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 26] 0x142b249cc: setb dl`
> SET FLAG BYTE — dl

`[ 27] 0x142b249cf: mov qword ptr [rbp - 0x78], rdx`
> MOV — qword ptr [rbp - 0x78], rdx

`[ 28] 0x142b249d3: movabs rax, 0x73c993fd197ff361`
> LOAD 64-bit constant 0x73c993fd197ff361 into rax

`[ 29] 0x142b249dd: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 30] 0x142b249e0: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 31] 0x142b249e3: seta r11b`
> SET FLAG BYTE — r11b

`[ 32] 0x142b249e7: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 33] 0x142b249ef: lea rcx, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc0]

`[ 34] 0x142b249f6: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 35] 0x142b249f9: mov rdx, rcx`
> MOV — rdx, rcx

`[ 36] 0x142b249fc: sub rdx, rsi`
> SUBTRACT — rdx, rsi

`[ 37] 0x142b249ff: movabs rdi, 0xd8fe3a59f652a52f`
> LOAD 64-bit constant 0xd8fe3a59f652a52f into rdi

`[ 38] 0x142b24a09: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 39] 0x142b24a0c: imul rdi, r11`
> MULTIPLY — rdi, r11 (hash mixing step; produces avalanche)

`[ 40] 0x142b24a10: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 41] 0x142b24a13: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 42] 0x142b24a16: movabs rdi, 0xf0c48252ebe785cc`
> LOAD 64-bit constant 0xf0c48252ebe785cc into rdi

`[ 43] 0x142b24a20: xor rdi, r8`
> XOR MIX — rdi, r8 (hash avalanche step)

`[ 44] 0x142b24a23: movabs r9, 0x542ae4b2bf3aa65c`
> LOAD 64-bit constant 0x542ae4b2bf3aa65c into r9

`[ 45] 0x142b24a2d: xor r9, r8`
> XOR MIX — r9, r8 (hash avalanche step)

`[ 46] 0x142b24a30: mov qword ptr [rbp - 0x50], r8`
> MOV — qword ptr [rbp - 0x50], r8

`[ 47] 0x142b24a34: sub r9, rdi`
> SUBTRACT — r9, rdi

`[ 48] 0x142b24a37: movabs rdx, 0xc5f676cd48e24f64`
> LOAD 64-bit constant 0xc5f676cd48e24f64 into rdx

`[ 49] 0x142b24a41: add rdx, r9`
> ARITHMETIC ADD — rdx, r9 (accumulator update)

`[ 50] 0x142b24a44: imul rdx, r11`
> MULTIPLY — rdx, r11 (hash mixing step; produces avalanche)


## Chain 65: `0x14045eb3d` (seed=0xee030170ab1cc48a)

`[  1] 0x14291c986: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14291c98a: movabs rcx, 0x898d57a30fe9c9c2`
> LOAD 64-bit constant 0x898d57a30fe9c9c2 into rcx (K1 — VIP advancement constant)

`[  3] 0x14291c994: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14291c997: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14291c99b: movabs rdx, 0x829ebf0d00cd08f9`
> LOAD 64-bit constant 0x829ebf0d00cd08f9 into rdx (K2 — operand mixing constant)

`[  6] 0x14291c9a5: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14291c9a8: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14291c9b0: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14291c9b8: movabs rax, 0x886fa6ec453a3f82`
> LOAD 64-bit constant 0x886fa6ec453a3f82 into rax (K3 — next-handler jump delta)

`[ 10] 0x14291c9c2: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14291c9c5: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x886fa6ec453a3f82 (handler transition)

`[ 12] 0x140410b91: jmp 0x141674d2e`
> JMP — 0x141674d2e

`[ 13] 0x141674d2e: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141674d2f: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141674d32: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x141674d39: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 17] 0x141674d41: mov rax, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rax (dispatcher base — adds base to compute next-handler address)

`[ 18] 0x141674d49: mov qword ptr [rbp - 0xa8], rax`
> MOV — qword ptr [rbp - 0xa8], rax

`[ 19] 0x141674d50: mov rdx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdx

`[ 20] 0x141674d58: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 21] 0x141674d60: movabs rbx, 0x5486599899ee7cdb`
> LOAD 64-bit constant 0x5486599899ee7cdb into rbx

`[ 22] 0x141674d6a: xor rbx, r10`
> XOR MIX — rbx, r10 (hash avalanche step)

`[ 23] 0x141674d6d: movabs rsi, 0x6f8cdb14fbbe0609`
> LOAD 64-bit constant 0x6f8cdb14fbbe0609 into rsi

`[ 24] 0x141674d77: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 25] 0x141674d7a: cmp r10, rsi`
> COMPARE — r10, rsi (condition flag setup)

`[ 26] 0x141674d7d: seta r15b`
> SET FLAG BYTE — r15b

`[ 27] 0x141674d81: movabs rsi, 0x10c657f293ae1288`
> LOAD 64-bit constant 0x10c657f293ae1288 into rsi

`[ 28] 0x141674d8b: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 29] 0x141674d8e: sub rsi, rbx`
> SUBTRACT — rsi, rbx

`[ 30] 0x141674d91: movabs rdi, 0xbf332cf60bed77bd`
> LOAD 64-bit constant 0xbf332cf60bed77bd into rdi

`[ 31] 0x141674d9b: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 32] 0x141674d9e: imul rdi, r15`
> MULTIPLY — rdi, r15 (hash mixing step; produces avalanche)

`[ 33] 0x141674da2: movabs rsi, 0xa632dc49b6c87473`
> LOAD 64-bit constant 0xa632dc49b6c87473 into rsi

`[ 34] 0x141674dac: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 35] 0x141674daf: cmp r10, rsi`
> COMPARE — r10, rsi (condition flag setup)

`[ 36] 0x141674db2: seta r8b`
> SET FLAG BYTE — r8b

`[ 37] 0x141674db6: mov r11, r8`
> MOV — r11, r8

`[ 38] 0x141674db9: mov qword ptr [rbp - 0x10], r8`
> MOV — qword ptr [rbp - 0x10], r8

`[ 39] 0x141674dbd: lea r8, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rbp - 0xb0]

`[ 40] 0x141674dc4: sub r8, rbx`
> SUBTRACT — r8, rbx

`[ 41] 0x141674dc7: sub r8, rdi`
> SUBTRACT — r8, rdi

`[ 42] 0x141674dca: sub r8, rcx`
> SUBTRACT — r8, rcx

`[ 43] 0x141674dcd: movabs rsi, 0x1f9ac485443556c0`
> LOAD 64-bit constant 0x1f9ac485443556c0 into rsi

`[ 44] 0x141674dd7: add rsi, r8`
> ARITHMETIC ADD — rsi, r8 (accumulator update)

`[ 45] 0x141674dda: imul rsi, r11`
> MULTIPLY — rsi, r11 (hash mixing step; produces avalanche)

`[ 46] 0x141674dde: add rbx, rcx`
> ARITHMETIC ADD — rbx, rcx (accumulator update)

`[ 47] 0x141674de1: add rbx, rdi`
> ARITHMETIC ADD — rbx, rdi (accumulator update)

`[ 48] 0x141674de4: add rbx, rsi`
> ARITHMETIC ADD — rbx, rsi (accumulator update)

`[ 49] 0x141674de7: movabs rcx, 0x7b88404cdb8e7a74`
> LOAD 64-bit constant 0x7b88404cdb8e7a74 into rcx

`[ 50] 0x141674df1: xor rcx, r10`
> XOR MIX — rcx, r10 (hash avalanche step)


## Chain 66: `0x14039f4d0` (seed=0xbd1afc2d481fcde8)

`[  1] 0x14104547a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14104547e: movabs rcx, 0xffbb39e9d4912231`
> LOAD 64-bit constant 0xffbb39e9d4912231 into rcx (K1 — VIP advancement constant)

`[  3] 0x141045488: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14104548b: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14104548f: movabs rdx, 0x43f3eef12ef5b7a1`
> LOAD 64-bit constant 0x43f3eef12ef5b7a1 into rdx (K2 — operand mixing constant)

`[  6] 0x141045499: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1410454a1: movabs rdx, 0xfc4ad4fdf269b773`
> LOAD 64-bit constant 0xfc4ad4fdf269b773 into rdx (K2 — operand mixing constant)

`[  8] 0x1410454ab: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1410454ae: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1410454b6: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1410454be: movabs rax, 0x4329c9e8e38902cd`
> LOAD 64-bit constant 0x4329c9e8e38902cd into rax (K3 — next-handler jump delta)

`[ 12] 0x1410454c8: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1410454cb: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x4329c9e8e38902cd (handler transition)

`[ 14] 0x1403a30a9: jmp 0x14015ddc1`
> JMP — 0x14015ddc1

`[ 15] 0x14015ddc1: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14015ddc2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14015ddc5: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 18] 0x14015ddcc: mov r9, r12`
> MOV — r9, r12

`[ 19] 0x14015ddcf: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403a30a9)

`[ 20] 0x14015ddd3: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 21] 0x14015ddda: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 22] 0x14015dddf: mov qword ptr [rbp - 0x90], rax`
> MOV — qword ptr [rbp - 0x90], rax

`[ 23] 0x14015dde6: mov r11, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r11

`[ 24] 0x14015ddee: movabs rax, 0x82986d29c432a21c`
> LOAD 64-bit constant 0x82986d29c432a21c into rax

`[ 25] 0x14015ddf8: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 26] 0x14015ddfb: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 27] 0x14015ddff: movabs rax, 0x82986d29c432a21b`
> LOAD 64-bit constant 0x82986d29c432a21b into rax

`[ 28] 0x14015de09: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 29] 0x14015de0b: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 30] 0x14015de0e: seta dil`
> SET FLAG BYTE — dil

`[ 31] 0x14015de12: mov rsi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rsi

`[ 32] 0x14015de1a: movabs rax, 0x838f6fe5cc66e98`
> LOAD 64-bit constant 0x838f6fe5cc66e98 into rax

`[ 33] 0x14015de24: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 34] 0x14015de27: lea rcx, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb0]

`[ 35] 0x14015de2e: mov rdx, rsi`
> MOV — rdx, rsi

`[ 36] 0x14015de31: mov r10, rsi`
> MOV — r10, rsi

`[ 37] 0x14015de34: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 38] 0x14015de37: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 39] 0x14015de3a: movabs rsi, 0x4ea2d82a99b0149d`
> LOAD 64-bit constant 0x4ea2d82a99b0149d into rsi

`[ 40] 0x14015de44: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 41] 0x14015de47: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)

`[ 42] 0x14015de4b: movabs r12, 0x3cd620f7090e932f`
> LOAD 64-bit constant 0x3cd620f7090e932f into r12

`[ 43] 0x14015de55: xor r12, r11`
> XOR MIX — r12, r11 (hash avalanche step)

`[ 44] 0x14015de58: movabs rax, 0x51d06239694435a1`
> LOAD 64-bit constant 0x51d06239694435a1 into rax

`[ 45] 0x14015de62: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 46] 0x14015de65: seta r13b`
> SET FLAG BYTE — r13b

`[ 47] 0x14015de69: mov rax, qword ptr [r9 + 0x48]`
> MOV — rax, qword ptr [r9 + 0x48]

`[ 48] 0x14015de6d: movabs rdx, 0xe7706172a7c0669`
> LOAD 64-bit constant 0xe7706172a7c0669 into rdx

`[ 49] 0x14015de77: xor ebx, ebx`
> XOR MIX — ebx, ebx (hash avalanche step)

`[ 50] 0x14015de79: cmp r11, rdx`
> COMPARE — r11, rdx (condition flag setup)


## Chain 67: `0x14045ccb7` (seed=0xfd8c816d850563af)

`[  1] 0x141e2aed5: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141e2aed9: movabs rcx, 0x2705b38294532db1`
> LOAD 64-bit constant 0x2705b38294532db1 into rcx (K1 — VIP advancement constant)

`[  3] 0x141e2aee3: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141e2aee6: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141e2aeea: movabs rdx, 0xa3109c749e6d77b`
> LOAD 64-bit constant 0xa3109c749e6d77b into rdx (K2 — operand mixing constant)

`[  6] 0x141e2aef4: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141e2aefc: movabs rdx, 0x90577afff7d7a35d`
> LOAD 64-bit constant 0x90577afff7d7a35d into rdx (K2 — operand mixing constant)

`[  8] 0x141e2af06: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x141e2af0e: movabs rdx, 0xbaf9f2a42367c53e`
> LOAD 64-bit constant 0xbaf9f2a42367c53e into rdx (K2 — operand mixing constant)

`[ 10] 0x141e2af18: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 11] 0x141e2af20: movabs rdx, 0x4d4104804f4837ce`
> LOAD 64-bit constant 0x4d4104804f4837ce into rdx (K2 — operand mixing constant)

`[ 12] 0x141e2af2a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 13] 0x141e2af2d: mov qword ptr [r12 + 0x1b0], rdx`
> STORE rdx to VM context[0x1b0] (alt operand slot)

`[ 14] 0x141e2af35: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 15] 0x141e2af3d: movabs rax, 0xdb6dcb0fe6edd510`
> LOAD 64-bit constant 0xdb6dcb0fe6edd510 into rax (K3 — next-handler jump delta)

`[ 16] 0x141e2af47: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 17] 0x141e2af4a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xdb6dcb0fe6edd510 (handler transition)

`[ 18] 0x14046a433: jmp 0x14245cc28`
> JMP — 0x14245cc28

`[ 19] 0x14245cc28: push rbp`
> PUSH to stack — rbp

`[ 20] 0x14245cc29: mov rbp, rsp`
> MOV — rbp, rsp

`[ 21] 0x14245cc2c: sub rsp, 0xa0`
> SUBTRACT — rsp, 0xa0

`[ 22] 0x14245cc33: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 23] 0x14245cc3b: mov rax, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rax

`[ 24] 0x14245cc43: mov rsi, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rsi

`[ 25] 0x14245cc4b: mov r9, qword ptr [r12 + 0x1b0]`
> LOAD VM context[0x1b0] into r9

`[ 26] 0x14245cc53: movabs r15, 0xba49ec3d24de852e`
> LOAD 64-bit constant 0xba49ec3d24de852e into r15

`[ 27] 0x14245cc5d: xor r15, r9`
> XOR MIX — r15, r9 (hash avalanche step)

`[ 28] 0x14245cc60: mov edi, eax`
> MOV — edi, eax

`[ 29] 0x14245cc62: shr edi, 0x1f`
> BIT SHIFT — edi, 0x1f (hash avalanche step)

`[ 30] 0x14245cc65: movabs r8, 0xf08469d0f0931ccb`
> LOAD 64-bit constant 0xf08469d0f0931ccb into r8

`[ 31] 0x14245cc6f: sub r8, rsi`
> SUBTRACT — r8, rsi

`[ 32] 0x14245cc72: lea rdx, [rbp - 0x98]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0x98]

`[ 33] 0x14245cc79: lea r10, [r8 + rdx]`
> COMPUTE EFFECTIVE ADDRESS — r10, [r8 + rdx]

`[ 34] 0x14245cc7d: sub r10, r15`
> SUBTRACT — r10, r15

`[ 35] 0x14245cc80: imul r10, rdi`
> MULTIPLY — r10, rdi (hash mixing step; produces avalanche)

`[ 36] 0x14245cc84: movabs r11, 0x76c307554cd52fc5`
> LOAD 64-bit constant 0x76c307554cd52fc5 into r11

`[ 37] 0x14245cc8e: cmp r9, r11`
> COMPARE — r9, r11 (condition flag setup)

`[ 38] 0x14245cc91: seta r13b`
> SET FLAG BYTE — r13b

`[ 39] 0x14245cc95: mov byte ptr [rbp - 0x10], r13b`
> MOV — byte ptr [rbp - 0x10], r13b

`[ 40] 0x14245cc99: movabs r11, 0x3f89b1f11ee540eb`
> LOAD 64-bit constant 0x3f89b1f11ee540eb into r11

`[ 41] 0x14245cca3: xor ebx, ebx`
> XOR MIX — ebx, ebx (hash avalanche step)

`[ 42] 0x14245cca5: cmp r9, r11`
> COMPARE — r9, r11 (condition flag setup)

`[ 43] 0x14245cca8: seta bl`
> SET FLAG BYTE — bl

`[ 44] 0x14245ccab: movabs r11, 0x3f89b1f11ee540ec`
> LOAD 64-bit constant 0x3f89b1f11ee540ec into r11

`[ 45] 0x14245ccb5: cmp r9, r11`
> COMPARE — r9, r11 (condition flag setup)

`[ 46] 0x14245ccb8: setb r14b`
> SET FLAG BYTE — r14b

`[ 47] 0x14245ccbc: mov byte ptr [rbp - 5], r14b`
> MOV — byte ptr [rbp - 5], r14b

`[ 48] 0x14245ccc0: lea r11, [rbp - 0xa0]`
> COMPUTE EFFECTIVE ADDRESS — r11, [rbp - 0xa0]

`[ 49] 0x14245ccc7: add r8, r11`
> ARITHMETIC ADD — r8, r11 (accumulator update)

`[ 50] 0x14245ccca: sub r8, r15`
> SUBTRACT — r8, r15


## Chain 68: `0x1403f0c66` (seed=0x76d0f54f5f667997)

`[  1] 0x142878c5b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142878c5f: movabs rcx, 0xe878fc9d9b39bc65`
> LOAD 64-bit constant 0xe878fc9d9b39bc65 into rcx (K1 — VIP advancement constant)

`[  3] 0x142878c69: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142878c6c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142878c70: movabs rdx, 0x1d56d4e6cd241e32`
> LOAD 64-bit constant 0x1d56d4e6cd241e32 into rdx (K2 — operand mixing constant)

`[  6] 0x142878c7a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142878c7d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142878c85: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142878c8d: movabs rax, 0xa0b60e13059ed013`
> LOAD 64-bit constant 0xa0b60e13059ed013 into rax (K3 — next-handler jump delta)

`[ 10] 0x142878c97: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142878c9a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa0b60e13059ed013 (handler transition)

`[ 12] 0x1403f43d2: jmp 0x14124a457`
> JMP — 0x14124a457

`[ 13] 0x14124a457: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14124a458: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14124a45b: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x14124a462: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403f43d2)

`[ 17] 0x14124a466: mov qword ptr [rbp - 0x40], rax`
> MOV — qword ptr [rbp - 0x40], rax

`[ 18] 0x14124a46a: mov r14, qword ptr [r12 + 8]`
> MOV — r14, qword ptr [r12 + 8]

`[ 19] 0x14124a46f: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 20] 0x14124a474: mov qword ptr [rbp - 0x90], rax`
> MOV — qword ptr [rbp - 0x90], rax

`[ 21] 0x14124a47b: mov rsi, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rsi

`[ 22] 0x14124a480: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 23] 0x14124a488: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 24] 0x14124a48c: mov r13, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r13 (dispatcher base — adds base to compute next-handler address)

`[ 25] 0x14124a494: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 26] 0x14124a49c: movabs rdi, 0x920738f6c6cd8977`
> LOAD 64-bit constant 0x920738f6c6cd8977 into rdi

`[ 27] 0x14124a4a6: xor rdi, r10`
> XOR MIX — rdi, r10 (hash avalanche step)

`[ 28] 0x14124a4a9: movabs rax, 0x9982cd0595dd7623`
> LOAD 64-bit constant 0x9982cd0595dd7623 into rax

`[ 29] 0x14124a4b3: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 30] 0x14124a4b5: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 31] 0x14124a4b8: seta dl`
> SET FLAG BYTE — dl

`[ 32] 0x14124a4bb: lea rcx, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc0]

`[ 33] 0x14124a4c2: mov rax, rcx`
> MOV — rax, rcx

`[ 34] 0x14124a4c5: sub rax, r13`
> SUBTRACT — rax, r13

`[ 35] 0x14124a4c8: sub rax, rdi`
> SUBTRACT — rax, rdi

`[ 36] 0x14124a4cb: movabs r8, 0x620f2c0ea14a271`
> LOAD 64-bit constant 0x620f2c0ea14a271 into r8

`[ 37] 0x14124a4d5: add r8, rax`
> ARITHMETIC ADD — r8, rax (accumulator update)

`[ 38] 0x14124a4d8: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 39] 0x14124a4e0: imul r8, rdx`
> MULTIPLY — r8, rdx (hash mixing step; produces avalanche)

`[ 40] 0x14124a4e4: add rdi, r13`
> ARITHMETIC ADD — rdi, r13 (accumulator update)

`[ 41] 0x14124a4e7: mov qword ptr [rbp - 0x78], r13`
> MOV — qword ptr [rbp - 0x78], r13

`[ 42] 0x14124a4eb: add rdi, r8`
> ARITHMETIC ADD — rdi, r8 (accumulator update)

`[ 43] 0x14124a4ee: mov r8, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into r8

`[ 44] 0x14124a4f6: mov qword ptr [rbp - 0xb0], r8`
> MOV — qword ptr [rbp - 0xb0], r8

`[ 45] 0x14124a4fd: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 46] 0x14124a505: mov qword ptr [rbp - 0x30], r8`
> MOV — qword ptr [rbp - 0x30], r8

`[ 47] 0x14124a509: mov r8, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into r8

`[ 48] 0x14124a511: mov qword ptr [rbp - 0xb8], r8`
> MOV — qword ptr [rbp - 0xb8], r8

`[ 49] 0x14124a518: mov r15, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into r15

`[ 50] 0x14124a520: mov r11, qword ptr [r12 + 0x170]`
> LOAD VM context[0x170] into r11


## Chain 69: `0x140468c71` (seed=0x3b45acd2d764b639)

`[  1] 0x1401e1f17: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401e1f1b: movabs rcx, 0x65379a4cfd4b228`
> LOAD 64-bit constant 0x65379a4cfd4b228 into rcx (K1 — VIP advancement constant)

`[  3] 0x1401e1f25: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401e1f28: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401e1f2c: movabs rdx, 0x854193e1b0c37744`
> LOAD 64-bit constant 0x854193e1b0c37744 into rdx (K2 — operand mixing constant)

`[  6] 0x1401e1f36: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1401e1f39: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1401e1f41: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1401e1f49: movabs rax, 0xbe66d9885902f897`
> LOAD 64-bit constant 0xbe66d9885902f897 into rax (K3 — next-handler jump delta)

`[ 10] 0x1401e1f53: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1401e1f56: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xbe66d9885902f897 (handler transition)

`[ 12] 0x1403c9ebb: jmp 0x140cb7f2f`
> JMP — 0x140cb7f2f

`[ 13] 0x140cb7f2f: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140cb7f30: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140cb7f33: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x140cb7f3a: mov rdx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdx (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x140cb7f42: mov qword ptr [rbp - 0x68], rdx`
> MOV — qword ptr [rbp - 0x68], rdx

`[ 18] 0x140cb7f46: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 19] 0x140cb7f4e: mov rsi, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rsi

`[ 20] 0x140cb7f56: movabs rax, 0x6b9f86d40e3c891d`
> LOAD 64-bit constant 0x6b9f86d40e3c891d into rax

`[ 21] 0x140cb7f60: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 22] 0x140cb7f63: movabs rcx, 0xb6d0de483ea93dbc`
> LOAD 64-bit constant 0xb6d0de483ea93dbc into rcx

`[ 23] 0x140cb7f6d: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 24] 0x140cb7f70: setb byte ptr [rbp - 0x18]`
> SET FLAG BYTE — byte ptr [rbp - 0x18]

`[ 25] 0x140cb7f74: movabs rcx, 0xb6d0de483ea93dbb`
> LOAD 64-bit constant 0xb6d0de483ea93dbb into rcx

`[ 26] 0x140cb7f7e: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 27] 0x140cb7f80: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 28] 0x140cb7f83: seta dil`
> SET FLAG BYTE — dil

`[ 29] 0x140cb7f87: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 30] 0x140cb7f8a: lea rcx, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb8]

`[ 31] 0x140cb7f91: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 32] 0x140cb7f94: movabs rdx, 0x10037fe9b504b0f7`
> LOAD 64-bit constant 0x10037fe9b504b0f7 into rdx

`[ 33] 0x140cb7f9e: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 34] 0x140cb7fa1: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 35] 0x140cb7fa5: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 36] 0x140cb7fa8: mov qword ptr [rbp - 0x70], rdx`
> MOV — qword ptr [rbp - 0x70], rdx

`[ 37] 0x140cb7fac: mov eax, esi`
> MOV — eax, esi

`[ 38] 0x140cb7fae: mov r15, rsi`
> MOV — r15, rsi

`[ 39] 0x140cb7fb1: xor al, 0x38`
> XOR MIX — al, 0x38 (hash avalanche step)

`[ 40] 0x140cb7fb3: add al, 0x20`
> ARITHMETIC ADD — al, 0x20 (accumulator update)

`[ 41] 0x140cb7fb5: mov byte ptr [rbp - 0x20], al`
> MOV — byte ptr [rbp - 0x20], al

`[ 42] 0x140cb7fb8: movabs rdx, 0xad698dc6d4eb3249`
> LOAD 64-bit constant 0xad698dc6d4eb3249 into rdx

`[ 43] 0x140cb7fc2: mov r9, r8`
> MOV — r9, r8

`[ 44] 0x140cb7fc5: xor r9, rdx`
> XOR MIX — r9, rdx (hash avalanche step)

`[ 45] 0x140cb7fc8: imul r9, rdx`
> MULTIPLY — r9, rdx (hash mixing step; produces avalanche)

`[ 46] 0x140cb7fcc: mov rcx, r9`
> MOV — rcx, r9

`[ 47] 0x140cb7fcf: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 48] 0x140cb7fd3: mov rax, r9`
> MOV — rax, r9

`[ 49] 0x140cb7fd6: shr rax, 0x20`
> BIT SHIFT — rax, 0x20 (hash avalanche step)

`[ 50] 0x140cb7fda: shr rax, cl`
> BIT SHIFT — rax, cl (hash avalanche step)


## Chain 70: `0x140392457` (seed=0x44b62b09f17bc933)

`[  1] 0x141a33f36: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141a33f3a: movabs rcx, 0xf029a5d469ea947d`
> LOAD 64-bit constant 0xf029a5d469ea947d into rcx (K1 — VIP advancement constant)

`[  3] 0x141a33f44: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141a33f47: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141a33f4b: movabs rdx, 0xad7a46b7fe368f1e`
> LOAD 64-bit constant 0xad7a46b7fe368f1e into rdx (K2 — operand mixing constant)

`[  6] 0x141a33f55: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141a33f58: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141a33f60: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141a33f68: movabs rax, 0xcb202f21a4dfeab6`
> LOAD 64-bit constant 0xcb202f21a4dfeab6 into rax (K3 — next-handler jump delta)

`[ 10] 0x141a33f72: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141a33f75: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xcb202f21a4dfeab6 (handler transition)

`[ 12] 0x140468629: jmp 0x142412eb5`
> JMP — 0x142412eb5

`[ 13] 0x142412eb5: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142412eb6: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142412eb9: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x142412ec0: mov r9, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r9

`[ 17] 0x142412ec5: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 18] 0x142412ecd: mov qword ptr [rbp - 0x38], rdx`
> MOV — qword ptr [rbp - 0x38], rdx

`[ 19] 0x142412ed1: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 20] 0x142412ed9: movabs rsi, 0xa85a48f4e9241cfe`
> LOAD 64-bit constant 0xa85a48f4e9241cfe into rsi

`[ 21] 0x142412ee3: xor rsi, r11`
> XOR MIX — rsi, r11 (hash avalanche step)

`[ 22] 0x142412ee6: movabs rax, 0x9d701f2bd8986459`
> LOAD 64-bit constant 0x9d701f2bd8986459 into rax

`[ 23] 0x142412ef0: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 24] 0x142412ef3: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 25] 0x142412ef6: seta r15b`
> SET FLAG BYTE — r15b

`[ 26] 0x142412efa: lea rax, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xe0]

`[ 27] 0x142412f01: sub rax, rdx`
> SUBTRACT — rax, rdx

`[ 28] 0x142412f04: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 29] 0x142412f07: movabs rcx, 0x32f468f943f3b2b1`
> LOAD 64-bit constant 0x32f468f943f3b2b1 into rcx

`[ 30] 0x142412f11: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 31] 0x142412f14: imul rcx, r15`
> MULTIPLY — rcx, r15 (hash mixing step; produces avalanche)

`[ 32] 0x142412f18: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 33] 0x142412f1b: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 34] 0x142412f1e: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 35] 0x142412f22: movabs rax, 0xd4aef3a54dd8c2f3`
> LOAD 64-bit constant 0xd4aef3a54dd8c2f3 into rax

`[ 36] 0x142412f2c: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 37] 0x142412f2f: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 38] 0x142412f32: seta r14b`
> SET FLAG BYTE — r14b

`[ 39] 0x142412f36: movabs rdx, 0x5499cba4dc553177`
> LOAD 64-bit constant 0x5499cba4dc553177 into rdx

`[ 40] 0x142412f40: mov rsi, r9`
> MOV — rsi, r9

`[ 41] 0x142412f43: xor rsi, rdx`
> XOR MIX — rsi, rdx (hash avalanche step)

`[ 42] 0x142412f46: imul rsi, rdx`
> MULTIPLY — rsi, rdx (hash mixing step; produces avalanche)

`[ 43] 0x142412f4a: mov rcx, rsi`
> MOV — rcx, rsi

`[ 44] 0x142412f4d: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 45] 0x142412f51: mov rax, rsi`
> MOV — rax, rsi

`[ 46] 0x142412f54: shr rax, 0x20`
> BIT SHIFT — rax, 0x20 (hash avalanche step)

`[ 47] 0x142412f58: shr rax, cl`
> BIT SHIFT — rax, cl (hash avalanche step)

`[ 48] 0x142412f5b: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 49] 0x142412f5e: movabs rsi, 0x25ba89ce2c76266d`
> LOAD 64-bit constant 0x25ba89ce2c76266d into rsi

`[ 50] 0x142412f68: mov rdi, r9`
> MOV — rdi, r9


## Chain 71: `0x1403ebbd6` (seed=0x1af895839d6b49be)

`[  1] 0x141cde77a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141cde77e: movabs rcx, 0x19e73b5abdfb13f2`
> LOAD 64-bit constant 0x19e73b5abdfb13f2 into rcx (K1 — VIP advancement constant)

`[  3] 0x141cde788: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141cde78b: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141cde78f: movabs rdx, 0xb68d98b2b5bf1197`
> LOAD 64-bit constant 0xb68d98b2b5bf1197 into rdx (K2 — operand mixing constant)

`[  6] 0x141cde799: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141cde79c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141cde7a4: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141cde7ac: movabs rax, 0xcb202f21a4dfeab6`
> LOAD 64-bit constant 0xcb202f21a4dfeab6 into rax (K3 — next-handler jump delta)

`[ 10] 0x141cde7b6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141cde7b9: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xcb202f21a4dfeab6 (handler transition)

`[ 12] 0x140468629: jmp 0x142412eb5`
> JMP — 0x142412eb5

`[ 13] 0x142412eb5: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142412eb6: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142412eb9: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x142412ec0: mov r9, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r9

`[ 17] 0x142412ec5: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 18] 0x142412ecd: mov qword ptr [rbp - 0x38], rdx`
> MOV — qword ptr [rbp - 0x38], rdx

`[ 19] 0x142412ed1: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 20] 0x142412ed9: movabs rsi, 0xa85a48f4e9241cfe`
> LOAD 64-bit constant 0xa85a48f4e9241cfe into rsi

`[ 21] 0x142412ee3: xor rsi, r11`
> XOR MIX — rsi, r11 (hash avalanche step)

`[ 22] 0x142412ee6: movabs rax, 0x9d701f2bd8986459`
> LOAD 64-bit constant 0x9d701f2bd8986459 into rax

`[ 23] 0x142412ef0: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 24] 0x142412ef3: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 25] 0x142412ef6: seta r15b`
> SET FLAG BYTE — r15b

`[ 26] 0x142412efa: lea rax, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xe0]

`[ 27] 0x142412f01: sub rax, rdx`
> SUBTRACT — rax, rdx

`[ 28] 0x142412f04: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 29] 0x142412f07: movabs rcx, 0x32f468f943f3b2b1`
> LOAD 64-bit constant 0x32f468f943f3b2b1 into rcx

`[ 30] 0x142412f11: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 31] 0x142412f14: imul rcx, r15`
> MULTIPLY — rcx, r15 (hash mixing step; produces avalanche)

`[ 32] 0x142412f18: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 33] 0x142412f1b: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 34] 0x142412f1e: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 35] 0x142412f22: movabs rax, 0xd4aef3a54dd8c2f3`
> LOAD 64-bit constant 0xd4aef3a54dd8c2f3 into rax

`[ 36] 0x142412f2c: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 37] 0x142412f2f: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 38] 0x142412f32: seta r14b`
> SET FLAG BYTE — r14b

`[ 39] 0x142412f36: movabs rdx, 0x5499cba4dc553177`
> LOAD 64-bit constant 0x5499cba4dc553177 into rdx

`[ 40] 0x142412f40: mov rsi, r9`
> MOV — rsi, r9

`[ 41] 0x142412f43: xor rsi, rdx`
> XOR MIX — rsi, rdx (hash avalanche step)

`[ 42] 0x142412f46: imul rsi, rdx`
> MULTIPLY — rsi, rdx (hash mixing step; produces avalanche)

`[ 43] 0x142412f4a: mov rcx, rsi`
> MOV — rcx, rsi

`[ 44] 0x142412f4d: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 45] 0x142412f51: mov rax, rsi`
> MOV — rax, rsi

`[ 46] 0x142412f54: shr rax, 0x20`
> BIT SHIFT — rax, 0x20 (hash avalanche step)

`[ 47] 0x142412f58: shr rax, cl`
> BIT SHIFT — rax, cl (hash avalanche step)

`[ 48] 0x142412f5b: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 49] 0x142412f5e: movabs rsi, 0x25ba89ce2c76266d`
> LOAD 64-bit constant 0x25ba89ce2c76266d into rsi

`[ 50] 0x142412f68: mov rdi, r9`
> MOV — rdi, r9


## Chain 72: `0x1404017d7` (seed=0x424d5779829bf0fe)

`[  1] 0x14242b69e: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14242b6a2: movabs rcx, 0xea7026e1fcc5059b`
> LOAD 64-bit constant 0xea7026e1fcc5059b into rcx (K1 — VIP advancement constant)

`[  3] 0x14242b6ac: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14242b6af: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14242b6b3: movabs rdx, 0x33fff0d93a6959bd`
> LOAD 64-bit constant 0x33fff0d93a6959bd into rdx (K2 — operand mixing constant)

`[  6] 0x14242b6bd: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14242b6c0: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14242b6c8: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14242b6d0: movabs rax, 0xd34281a480e155f3`
> LOAD 64-bit constant 0xd34281a480e155f3 into rax (K3 — next-handler jump delta)

`[ 10] 0x14242b6da: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14242b6dd: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd34281a480e155f3 (handler transition)

`[ 12] 0x140428a4f: jmp 0x1419e9712`
> JMP — 0x1419e9712

`[ 13] 0x1419e9712: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1419e9713: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1419e9716: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 16] 0x1419e971d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140428a4f)

`[ 17] 0x1419e9721: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 18] 0x1419e9725: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1419e972a: mov qword ptr [rbp - 0x90], rax`
> MOV — qword ptr [rbp - 0x90], rax

`[ 20] 0x1419e9731: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1419e9736: mov qword ptr [rbp - 0xa0], rax`
> MOV — qword ptr [rbp - 0xa0], rax

`[ 22] 0x1419e973d: mov r13, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r13

`[ 23] 0x1419e9742: mov rbx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rbx

`[ 24] 0x1419e974a: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 25] 0x1419e9752: movabs rax, 0xd3b64def5105e14c`
> LOAD 64-bit constant 0xd3b64def5105e14c into rax

`[ 26] 0x1419e975c: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 27] 0x1419e975f: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 28] 0x1419e9763: movabs rax, 0xd3b64def5105e14b`
> LOAD 64-bit constant 0xd3b64def5105e14b into rax

`[ 29] 0x1419e976d: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 30] 0x1419e976f: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 31] 0x1419e9772: seta cl`
> SET FLAG BYTE — cl

`[ 32] 0x1419e9775: mov r8, rcx`
> MOV — r8, rcx

`[ 33] 0x1419e9778: movabs rcx, 0xbf49912de3b14e0e`
> LOAD 64-bit constant 0xbf49912de3b14e0e into rcx

`[ 34] 0x1419e9782: xor rcx, r15`
> XOR MIX — rcx, r15 (hash avalanche step)

`[ 35] 0x1419e9785: lea rax, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xc8]

`[ 36] 0x1419e978c: mov rdx, rbx`
> MOV — rdx, rbx

`[ 37] 0x1419e978f: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 38] 0x1419e9792: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 39] 0x1419e9795: movabs rsi, 0xabf4c8e24e3f46e9`
> LOAD 64-bit constant 0xabf4c8e24e3f46e9 into rsi

`[ 40] 0x1419e979f: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 41] 0x1419e97a2: mov rcx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rcx

`[ 42] 0x1419e97a7: mov qword ptr [rbp - 0xa8], rcx`
> MOV — qword ptr [rbp - 0xa8], rcx

`[ 43] 0x1419e97ae: imul rsi, r8`
> MULTIPLY — rsi, r8 (hash mixing step; produces avalanche)

`[ 44] 0x1419e97b2: mov rcx, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rcx

`[ 45] 0x1419e97ba: mov qword ptr [rbp - 0x80], rcx`
> MOV — qword ptr [rbp - 0x80], rcx

`[ 46] 0x1419e97be: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 47] 0x1419e97c6: mov qword ptr [rbp - 0xc0], r9`
> MOV — qword ptr [rbp - 0xc0], r9

`[ 48] 0x1419e97cd: mov rcx, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rcx

`[ 49] 0x1419e97d5: mov qword ptr [rbp - 0xb0], rcx`
> MOV — qword ptr [rbp - 0xb0], rcx

`[ 50] 0x1419e97dc: mov rcx, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into rcx


## Chain 73: `0x14047bd83` (seed=0x98bfef9576aa2270)

`[  1] 0x141958cc1: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141958cc5: movabs rcx, 0x93fd8ec608b6d429`
> LOAD 64-bit constant 0x93fd8ec608b6d429 into rcx (K1 — VIP advancement constant)

`[  3] 0x141958ccf: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141958cd2: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141958cd6: movabs rdx, 0x5282b69adbc7d4c1`
> LOAD 64-bit constant 0x5282b69adbc7d4c1 into rdx (K2 — operand mixing constant)

`[  6] 0x141958ce0: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141958ce3: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141958ceb: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141958cf3: movabs rax, 0xd34281a480e155f3`
> LOAD 64-bit constant 0xd34281a480e155f3 into rax (K3 — next-handler jump delta)

`[ 10] 0x141958cfd: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141958d00: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd34281a480e155f3 (handler transition)

`[ 12] 0x140428a4f: jmp 0x1419e9712`
> JMP — 0x1419e9712

`[ 13] 0x1419e9712: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1419e9713: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1419e9716: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 16] 0x1419e971d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140428a4f)

`[ 17] 0x1419e9721: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 18] 0x1419e9725: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1419e972a: mov qword ptr [rbp - 0x90], rax`
> MOV — qword ptr [rbp - 0x90], rax

`[ 20] 0x1419e9731: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1419e9736: mov qword ptr [rbp - 0xa0], rax`
> MOV — qword ptr [rbp - 0xa0], rax

`[ 22] 0x1419e973d: mov r13, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r13

`[ 23] 0x1419e9742: mov rbx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rbx

`[ 24] 0x1419e974a: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 25] 0x1419e9752: movabs rax, 0xd3b64def5105e14c`
> LOAD 64-bit constant 0xd3b64def5105e14c into rax

`[ 26] 0x1419e975c: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 27] 0x1419e975f: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 28] 0x1419e9763: movabs rax, 0xd3b64def5105e14b`
> LOAD 64-bit constant 0xd3b64def5105e14b into rax

`[ 29] 0x1419e976d: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 30] 0x1419e976f: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 31] 0x1419e9772: seta cl`
> SET FLAG BYTE — cl

`[ 32] 0x1419e9775: mov r8, rcx`
> MOV — r8, rcx

`[ 33] 0x1419e9778: movabs rcx, 0xbf49912de3b14e0e`
> LOAD 64-bit constant 0xbf49912de3b14e0e into rcx

`[ 34] 0x1419e9782: xor rcx, r15`
> XOR MIX — rcx, r15 (hash avalanche step)

`[ 35] 0x1419e9785: lea rax, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xc8]

`[ 36] 0x1419e978c: mov rdx, rbx`
> MOV — rdx, rbx

`[ 37] 0x1419e978f: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 38] 0x1419e9792: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 39] 0x1419e9795: movabs rsi, 0xabf4c8e24e3f46e9`
> LOAD 64-bit constant 0xabf4c8e24e3f46e9 into rsi

`[ 40] 0x1419e979f: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 41] 0x1419e97a2: mov rcx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rcx

`[ 42] 0x1419e97a7: mov qword ptr [rbp - 0xa8], rcx`
> MOV — qword ptr [rbp - 0xa8], rcx

`[ 43] 0x1419e97ae: imul rsi, r8`
> MULTIPLY — rsi, r8 (hash mixing step; produces avalanche)

`[ 44] 0x1419e97b2: mov rcx, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rcx

`[ 45] 0x1419e97ba: mov qword ptr [rbp - 0x80], rcx`
> MOV — qword ptr [rbp - 0x80], rcx

`[ 46] 0x1419e97be: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 47] 0x1419e97c6: mov qword ptr [rbp - 0xc0], r9`
> MOV — qword ptr [rbp - 0xc0], r9

`[ 48] 0x1419e97cd: mov rcx, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rcx

`[ 49] 0x1419e97d5: mov qword ptr [rbp - 0xb0], rcx`
> MOV — qword ptr [rbp - 0xb0], rcx

`[ 50] 0x1419e97dc: mov rcx, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into rcx


## Chain 74: `0x1403afdae` (seed=0x3e34c8f2de294cdd)

`[  1] 0x14016c333: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14016c337: movabs rcx, 0xcc3fa9c57bcfdad3`
> LOAD 64-bit constant 0xcc3fa9c57bcfdad3 into rcx (K1 — VIP advancement constant)

`[  3] 0x14016c341: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14016c344: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14016c348: movabs rdx, 0x6e8e97cd20cf58ee`
> LOAD 64-bit constant 0x6e8e97cd20cf58ee into rdx (K2 — operand mixing constant)

`[  6] 0x14016c352: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14016c355: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14016c35d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14016c365: movabs rax, 0xf58b8d47a644e7d9`
> LOAD 64-bit constant 0xf58b8d47a644e7d9 into rax (K3 — next-handler jump delta)

`[ 10] 0x14016c36f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14016c372: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf58b8d47a644e7d9 (handler transition)

`[ 12] 0x1403e4d4c: jmp 0x141020e8f`
> JMP — 0x141020e8f

`[ 13] 0x141020e8f: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141020e90: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141020e93: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x141020e9a: mov rcx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rcx (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x141020ea2: mov qword ptr [rbp - 0x48], rcx`
> MOV — qword ptr [rbp - 0x48], rcx

`[ 18] 0x141020ea6: movzx r8d, byte ptr [r12 + 0xf0]`
> MOVZX — r8d, byte ptr [r12 + 0xf0]

`[ 19] 0x141020eaf: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 20] 0x141020eb7: movabs rax, 0x4795b466bc2a1dbc`
> LOAD 64-bit constant 0x4795b466bc2a1dbc into rax

`[ 21] 0x141020ec1: xor rax, rdx`
> XOR MIX — rax, rdx (hash avalanche step)

`[ 22] 0x141020ec4: lea rsi, [rbp - 0x50]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x50]

`[ 23] 0x141020ec8: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 24] 0x141020ecb: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 25] 0x141020ecf: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 26] 0x141020ed2: movabs r14, 0x14a92b26bd607d4e`
> LOAD 64-bit constant 0x14a92b26bd607d4e into r14

`[ 27] 0x141020edc: add r14, rax`
> ARITHMETIC ADD — r14, rax (accumulator update)

`[ 28] 0x141020edf: movabs r9, 0x22dc5c74cc526e9d`
> LOAD 64-bit constant 0x22dc5c74cc526e9d into r9

`[ 29] 0x141020ee9: mov r10, r8`
> MOV — r10, r8

`[ 30] 0x141020eec: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)

`[ 31] 0x141020eef: imul r10, r9`
> MULTIPLY — r10, r9 (hash mixing step; produces avalanche)

`[ 32] 0x141020ef3: mov rcx, r10`
> MOV — rcx, r10

`[ 33] 0x141020ef6: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 34] 0x141020efa: mov rax, r10`
> MOV — rax, r10

`[ 35] 0x141020efd: shr rax, 0x20`
> BIT SHIFT — rax, 0x20 (hash avalanche step)

`[ 36] 0x141020f01: shr rax, cl`
> BIT SHIFT — rax, cl (hash avalanche step)

`[ 37] 0x141020f04: movabs r11, 0xe8d63354534d19dd`
> LOAD 64-bit constant 0xe8d63354534d19dd into r11

`[ 38] 0x141020f0e: mov rbx, r8`
> MOV — rbx, r8

`[ 39] 0x141020f11: xor rbx, r11`
> XOR MIX — rbx, r11 (hash avalanche step)

`[ 40] 0x141020f14: imul rbx, r11`
> MULTIPLY — rbx, r11 (hash mixing step; produces avalanche)

`[ 41] 0x141020f18: mov rcx, rbx`
> MOV — rcx, rbx

`[ 42] 0x141020f1b: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 43] 0x141020f1f: mov rdi, rbx`
> MOV — rdi, rbx

`[ 44] 0x141020f22: shr rdi, 0x20`
> BIT SHIFT — rdi, 0x20 (hash avalanche step)

`[ 45] 0x141020f26: shr rdi, cl`
> BIT SHIFT — rdi, cl (hash avalanche step)

`[ 46] 0x141020f29: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 47] 0x141020f2c: imul rax, r9`
> MULTIPLY — rax, r9 (hash mixing step; produces avalanche)

`[ 48] 0x141020f30: xor rdi, rbx`
> XOR MIX — rdi, rbx (hash avalanche step)

`[ 49] 0x141020f33: imul rdi, r11`
> MULTIPLY — rdi, r11 (hash mixing step; produces avalanche)

`[ 50] 0x141020f37: xor rax, rdi`
> XOR MIX — rax, rdi (hash avalanche step)


## Chain 75: `0x14047945d` (seed=0x9f3205126a87cd4c)

`[  1] 0x140f03369: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140f0336d: movabs rcx, 0x52853f78c56a8a0a`
> LOAD 64-bit constant 0x52853f78c56a8a0a into rcx (K1 — VIP advancement constant)

`[  3] 0x140f03377: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140f0337a: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140f0337e: movabs rdx, 0x57bc8e2cd616009d`
> LOAD 64-bit constant 0x57bc8e2cd616009d into rdx (K2 — operand mixing constant)

`[  6] 0x140f03388: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140f0338b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140f03393: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140f0339b: movabs rax, 0xe48bb74d04aa2cf`
> LOAD 64-bit constant 0xe48bb74d04aa2cf into rax (K3 — next-handler jump delta)

`[ 10] 0x140f033a5: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140f033a8: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe48bb74d04aa2cf (handler transition)

`[ 12] 0x1403d37e8: jmp 0x140deb8bb`
> JMP — 0x140deb8bb

`[ 13] 0x140deb8bb: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140deb8bc: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140deb8bf: sub rsp, 0xa8`
> SUBTRACT — rsp, 0xa8

`[ 16] 0x140deb8c6: mov rsi, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rsi

`[ 17] 0x140deb8ce: movabs r8, 0x2ddd99859c8b0c8b`
> LOAD 64-bit constant 0x2ddd99859c8b0c8b into r8

`[ 18] 0x140deb8d8: xor r8, rsi`
> XOR MIX — r8, rsi (hash avalanche step)

`[ 19] 0x140deb8db: movabs rax, 0x3fdb31724cb24c71`
> LOAD 64-bit constant 0x3fdb31724cb24c71 into rax

`[ 20] 0x140deb8e5: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 21] 0x140deb8e7: cmp rsi, rax`
> COMPARE — rsi, rax (condition flag setup)

`[ 22] 0x140deb8ea: seta dl`
> SET FLAG BYTE — dl

`[ 23] 0x140deb8ed: mov rdi, rdx`
> MOV — rdi, rdx

`[ 24] 0x140deb8f0: mov qword ptr [rbp - 0x20], rdx`
> MOV — qword ptr [rbp - 0x20], rdx

`[ 25] 0x140deb8f4: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 26] 0x140deb8fc: mov qword ptr [rbp - 0x30], r12`
> MOV — qword ptr [rbp - 0x30], r12

`[ 27] 0x140deb900: lea rcx, [rbp - 0xa8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xa8]

`[ 28] 0x140deb907: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 29] 0x140deb90a: sub rcx, r8`
> SUBTRACT — rcx, r8

`[ 30] 0x140deb90d: movabs rdx, 0x1abda4a8e7dde5d4`
> LOAD 64-bit constant 0x1abda4a8e7dde5d4 into rdx

`[ 31] 0x140deb917: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 32] 0x140deb91a: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 33] 0x140deb91e: movabs rcx, 0xb50bcc023889eed1`
> LOAD 64-bit constant 0xb50bcc023889eed1 into rcx

`[ 34] 0x140deb928: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 35] 0x140deb92a: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 36] 0x140deb92d: seta dil`
> SET FLAG BYTE — dil

`[ 37] 0x140deb931: mov r9, rdi`
> MOV — r9, rdi

`[ 38] 0x140deb934: mov qword ptr [rbp - 0x18], rdi`
> MOV — qword ptr [rbp - 0x18], rdi

`[ 39] 0x140deb938: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 40] 0x140deb940: movabs rcx, 0x9338dc5338db2123`
> LOAD 64-bit constant 0x9338dc5338db2123 into rcx

`[ 41] 0x140deb94a: xor rcx, rsi`
> XOR MIX — rcx, rsi (hash avalanche step)

`[ 42] 0x140deb94d: mov r11, rsi`
> MOV — r11, rsi

`[ 43] 0x140deb950: mov qword ptr [rbp - 0x48], rsi`
> MOV — qword ptr [rbp - 0x48], rsi

`[ 44] 0x140deb954: sub rcx, r8`
> SUBTRACT — rcx, r8

`[ 45] 0x140deb957: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 46] 0x140deb95a: movabs rsi, 0xb4e7553c6f96f912`
> LOAD 64-bit constant 0xb4e7553c6f96f912 into rsi

`[ 47] 0x140deb964: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 48] 0x140deb967: imul rsi, r9`
> MULTIPLY — rsi, r9 (hash mixing step; produces avalanche)

`[ 49] 0x140deb96b: add r8, rax`
> ARITHMETIC ADD — r8, rax (accumulator update)

`[ 50] 0x140deb96e: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)


## Chain 76: `0x1403a352e` (seed=0x8f6e0bc3b8b4c995)

`[  1] 0x14017b7d2: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14017b7d6: movabs rcx, 0xc069b1ce2c4de383`
> LOAD 64-bit constant 0xc069b1ce2c4de383 into rcx (K1 — VIP advancement constant)

`[  3] 0x14017b7e0: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14017b7e3: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14017b7e7: movabs rdx, 0x5cdb1bda758f9ee2`
> LOAD 64-bit constant 0x5cdb1bda758f9ee2 into rdx (K2 — operand mixing constant)

`[  6] 0x14017b7f1: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14017b7f4: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14017b7fc: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14017b804: movabs rax, 0xb028426e1b3ca52b`
> LOAD 64-bit constant 0xb028426e1b3ca52b into rax (K3 — next-handler jump delta)

`[ 10] 0x14017b80e: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14017b811: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xb028426e1b3ca52b (handler transition)

`[ 12] 0x1403f9006: jmp 0x14130a4c7`
> JMP — 0x14130a4c7

`[ 13] 0x14130a4c7: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14130a4c8: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14130a4cb: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 16] 0x14130a4d2: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403f9006)

`[ 17] 0x14130a4d6: mov qword ptr [rbp - 0x98], rax`
> MOV — qword ptr [rbp - 0x98], rax

`[ 18] 0x14130a4dd: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 19] 0x14130a4e2: mov qword ptr [rbp - 0xb0], rax`
> MOV — qword ptr [rbp - 0xb0], rax

`[ 20] 0x14130a4e9: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 21] 0x14130a4f1: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 22] 0x14130a4f5: mov rbx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rbx

`[ 23] 0x14130a4fd: lea rcx, [rax + 0x18]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rax + 0x18]

`[ 24] 0x14130a501: shr rax, 0x26`
> BIT SHIFT — rax, 0x26 (hash avalanche step)

`[ 25] 0x14130a505: movabs r14, 0x3fffffffff`
> LOAD 64-bit constant 0x3fffffffff into r14

`[ 26] 0x14130a50f: and rcx, r14`
> BITWISE AND — rcx, r14

`[ 27] 0x14130a512: cmp rcx, 0x18`
> COMPARE — rcx, 0x18 (condition flag setup)

`[ 28] 0x14130a516: adc eax, 0`
> ADC — eax, 0

`[ 29] 0x14130a519: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 30] 0x14130a521: shl rax, 0x26`
> BIT SHIFT — rax, 0x26 (hash avalanche step)

`[ 31] 0x14130a525: or rax, rcx`
> BITWISE OR — rax, rcx

`[ 32] 0x14130a528: movabs rcx, 0xc6dbf197ad2670f9`
> LOAD 64-bit constant 0xc6dbf197ad2670f9 into rcx

`[ 33] 0x14130a532: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 34] 0x14130a535: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 35] 0x14130a538: seta r10b`
> SET FLAG BYTE — r10b

`[ 36] 0x14130a53c: mov rdi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdi (dispatcher base — adds base to compute next-handler address)

`[ 37] 0x14130a544: mov qword ptr [rbp - 0xb8], rdi`
> MOV — qword ptr [rbp - 0xb8], rdi

`[ 38] 0x14130a54b: lea rcx, [rbp - 0x28]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x28]

`[ 39] 0x14130a54f: mov rdx, rcx`
> MOV — rdx, rcx

`[ 40] 0x14130a552: mov r11, rcx`
> MOV — r11, rcx

`[ 41] 0x14130a555: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 42] 0x14130a558: movabs rcx, 0x93eacebc2946e791`
> LOAD 64-bit constant 0x93eacebc2946e791 into rcx

`[ 43] 0x14130a562: xor rcx, r8`
> XOR MIX — rcx, r8 (hash avalanche step)

`[ 44] 0x14130a565: add rcx, qword ptr [r12 + 0x100]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0x100] (accumulator update)

`[ 45] 0x14130a56d: imul rdx, r10`
> MULTIPLY — rdx, r10 (hash mixing step; produces avalanche)

`[ 46] 0x14130a571: mov rsi, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rsi

`[ 47] 0x14130a579: mov qword ptr [rbp - 0xa0], rsi`
> MOV — qword ptr [rbp - 0xa0], rsi

`[ 48] 0x14130a580: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 49] 0x14130a588: mov qword ptr [rbp - 0x40], rsi`
> MOV — qword ptr [rbp - 0x40], rsi

`[ 50] 0x14130a58c: mov rsi, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into rsi


## Chain 77: `0x14038f332` (seed=0x1132f29a97d9f12b)

`[  1] 0x1413541bb: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1413541bf: movabs rcx, 0x579232dadbd19acd`
> LOAD 64-bit constant 0x579232dadbd19acd into rcx (K1 — VIP advancement constant)

`[  3] 0x1413541c9: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1413541cc: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1413541d0: movabs rdx, 0xcede4c07068090a0`
> LOAD 64-bit constant 0xcede4c07068090a0 into rdx (K2 — operand mixing constant)

`[  6] 0x1413541da: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1413541dd: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1413541e5: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1413541ed: movabs rax, 0x973ada8a8c99fb42`
> LOAD 64-bit constant 0x973ada8a8c99fb42 into rax (K3 — next-handler jump delta)

`[ 10] 0x1413541f7: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1413541fa: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x973ada8a8c99fb42 (handler transition)

`[ 12] 0x14045c4fd: jmp 0x142249de2`
> JMP — 0x142249de2

`[ 13] 0x142249de2: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142249de3: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142249de6: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x142249ded: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 17] 0x142249df5: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 18] 0x142249dfd: movabs rax, 0x24fdb88e19194c99`
> LOAD 64-bit constant 0x24fdb88e19194c99 into rax

`[ 19] 0x142249e07: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 20] 0x142249e0a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 21] 0x142249e0d: lea rdx, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xb0]

`[ 22] 0x142249e14: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 23] 0x142249e17: movabs rsi, 0x4e50bb0ddcc71ed6`
> LOAD 64-bit constant 0x4e50bb0ddcc71ed6 into rsi

`[ 24] 0x142249e21: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 25] 0x142249e24: movabs rdx, 0xbd261f573f855b1f`
> LOAD 64-bit constant 0xbd261f573f855b1f into rdx

`[ 26] 0x142249e2e: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 27] 0x142249e30: cmp r8, rdx`
> COMPARE — r8, rdx (condition flag setup)

`[ 28] 0x142249e33: seta dil`
> SET FLAG BYTE — dil

`[ 29] 0x142249e37: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9

`[ 30] 0x142249e3f: movabs rdx, 0x5528cb5412d67165`
> LOAD 64-bit constant 0x5528cb5412d67165 into rdx

`[ 31] 0x142249e49: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 32] 0x142249e4c: cmp r8, rdx`
> COMPARE — r8, rdx (condition flag setup)

`[ 33] 0x142249e4f: seta r10b`
> SET FLAG BYTE — r10b

`[ 34] 0x142249e53: mov qword ptr [rbp - 0x58], r10`
> MOV — qword ptr [rbp - 0x58], r10

`[ 35] 0x142249e57: movabs rdx, 0x5528cb5412d67166`
> LOAD 64-bit constant 0x5528cb5412d67166 into rdx

`[ 36] 0x142249e61: cmp r8, rdx`
> COMPARE — r8, rdx (condition flag setup)

`[ 37] 0x142249e64: setb dl`
> SET FLAG BYTE — dl

`[ 38] 0x142249e67: mov byte ptr [rbp - 0x20], dl`
> MOV — byte ptr [rbp - 0x20], dl

`[ 39] 0x142249e6a: or dl, dil`
> BITWISE OR — dl, dil

`[ 40] 0x142249e6d: movzx edx, dl`
> MOVZX — edx, dl

`[ 41] 0x142249e70: imul rdx, rsi`
> MULTIPLY — rdx, rsi (hash mixing step; produces avalanche)

`[ 42] 0x142249e74: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 43] 0x142249e77: mov qword ptr [rbp - 0x30], rdx`
> MOV — qword ptr [rbp - 0x30], rdx

`[ 44] 0x142249e7b: movabs r13, 0x8bb5589ddc277c14`
> LOAD 64-bit constant 0x8bb5589ddc277c14 into r13

`[ 45] 0x142249e85: xor r13, r8`
> XOR MIX — r13, r8 (hash avalanche step)

`[ 46] 0x142249e88: movabs rdx, 0x92c7ee440e41c7cb`
> LOAD 64-bit constant 0x92c7ee440e41c7cb into rdx

`[ 47] 0x142249e92: xor rdx, r8`
> XOR MIX — rdx, r8 (hash avalanche step)

`[ 48] 0x142249e95: mov qword ptr [rbp - 0x10], r8`
> MOV — qword ptr [rbp - 0x10], r8

`[ 49] 0x142249e99: sub rdx, r13`
> SUBTRACT — rdx, r13

`[ 50] 0x142249e9c: movabs rsi, 0xbd76fa46fa1fbf3d`
> LOAD 64-bit constant 0xbd76fa46fa1fbf3d into rsi


## Chain 78: `0x1403cb7cb` (seed=0x71c62e98f2794206)

`[  1] 0x1418abbdf: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1418abbe3: movabs rcx, 0x732169ceb2f1a753`
> LOAD 64-bit constant 0x732169ceb2f1a753 into rcx (K1 — VIP advancement constant)

`[  3] 0x1418abbed: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1418abbf0: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1418abbf4: movabs rdx, 0x9ed2b5b16cc9ace`
> LOAD 64-bit constant 0x9ed2b5b16cc9ace into rdx (K2 — operand mixing constant)

`[  6] 0x1418abbfe: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1418abc06: movabs rdx, 0xd6767b28e685e0dd`
> LOAD 64-bit constant 0xd6767b28e685e0dd into rdx (K2 — operand mixing constant)

`[  8] 0x1418abc10: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x1418abc18: movabs rdx, 0xc9c48ebea59ba18b`
> LOAD 64-bit constant 0xc9c48ebea59ba18b into rdx (K2 — operand mixing constant)

`[ 10] 0x1418abc22: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 11] 0x1418abc2a: movabs rdx, 0x52e6a1db3ef7a0df`
> LOAD 64-bit constant 0x52e6a1db3ef7a0df into rdx (K2 — operand mixing constant)

`[ 12] 0x1418abc34: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 13] 0x1418abc37: mov qword ptr [r12 + 0x1b0], rdx`
> STORE rdx to VM context[0x1b0] (alt operand slot)

`[ 14] 0x1418abc3f: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 15] 0x1418abc47: movabs rax, 0x1b1867985ad08332`
> LOAD 64-bit constant 0x1b1867985ad08332 into rax (K3 — next-handler jump delta)

`[ 16] 0x1418abc51: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 17] 0x1418abc54: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x1b1867985ad08332 (handler transition)

`[ 18] 0x1403baa4e: jmp 0x140a73209`
> JMP — 0x140a73209

`[ 19] 0x140a73209: push rbp`
> PUSH to stack — rbp

`[ 20] 0x140a7320a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 21] 0x140a7320d: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 22] 0x140a73214: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 23] 0x140a7321c: mov r11, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r11 (dispatcher base — adds base to compute next-handler address)

`[ 24] 0x140a73224: mov qword ptr [rbp - 0xc8], r11`
> MOV — qword ptr [rbp - 0xc8], r11

`[ 25] 0x140a7322b: mov r14, qword ptr [r12 + 0x1b0]`
> LOAD VM context[0x1b0] into r14

`[ 26] 0x140a73233: movabs rcx, 0x186477ffd57348b5`
> LOAD 64-bit constant 0x186477ffd57348b5 into rcx

`[ 27] 0x140a7323d: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 28] 0x140a73240: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 29] 0x140a73243: seta r10b`
> SET FLAG BYTE — r10b

`[ 30] 0x140a73247: mov r15, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r15

`[ 31] 0x140a7324f: lea rcx, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xd0]

`[ 32] 0x140a73256: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 33] 0x140a73259: movabs rcx, 0x999ba7d36d26a39f`
> LOAD 64-bit constant 0x999ba7d36d26a39f into rcx

`[ 34] 0x140a73263: xor rcx, r14`
> XOR MIX — rcx, r14 (hash avalanche step)

`[ 35] 0x140a73266: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 36] 0x140a73269: movabs rsi, 0x5d7a9387dad34dc6`
> LOAD 64-bit constant 0x5d7a9387dad34dc6 into rsi

`[ 37] 0x140a73273: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 38] 0x140a73276: imul rsi, r10`
> MULTIPLY — rsi, r10 (hash mixing step; produces avalanche)

`[ 39] 0x140a7327a: movabs rcx, 0xa355f1d84b085f8d`
> LOAD 64-bit constant 0xa355f1d84b085f8d into rcx

`[ 40] 0x140a73284: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 41] 0x140a73286: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 42] 0x140a73289: seta dl`
> SET FLAG BYTE — dl

`[ 43] 0x140a7328c: movabs rcx, 0x96105a424a9ba15d`
> LOAD 64-bit constant 0x96105a424a9ba15d into rcx

`[ 44] 0x140a73296: xor rcx, r14`
> XOR MIX — rcx, r14 (hash avalanche step)

`[ 45] 0x140a73299: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 46] 0x140a7329c: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 47] 0x140a7329f: movabs rdi, 0xad4375c98414bc50`
> LOAD 64-bit constant 0xad4375c98414bc50 into rdi

`[ 48] 0x140a732a9: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 49] 0x140a732ac: imul rdi, rdx`
> MULTIPLY — rdi, rdx (hash mixing step; produces avalanche)

`[ 50] 0x140a732b0: mov rbx, rdx`
> MOV — rbx, rdx


## Chain 79: `0x1403d2910` (seed=0xdc38e541843bd225)

`[  1] 0x140218558: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14021855c: movabs rcx, 0x8aeb326212f1734`
> LOAD 64-bit constant 0x8aeb326212f1734 into rcx (K1 — VIP advancement constant)

`[  3] 0x140218566: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140218569: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14021856d: movabs rdx, 0x30d7c54272c98f13`
> LOAD 64-bit constant 0x30d7c54272c98f13 into rdx (K2 — operand mixing constant)

`[  6] 0x140218577: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14021857f: movabs rdx, 0x9805af976ed89e6b`
> LOAD 64-bit constant 0x9805af976ed89e6b into rdx (K2 — operand mixing constant)

`[  8] 0x140218589: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x140218591: movabs rdx, 0x9e84ee18a18db682`
> LOAD 64-bit constant 0x9e84ee18a18db682 into rdx (K2 — operand mixing constant)

`[ 10] 0x14021859b: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 11] 0x1402185a3: movabs rdx, 0x5ee5e669c3ce3fb8`
> LOAD 64-bit constant 0x5ee5e669c3ce3fb8 into rdx (K2 — operand mixing constant)

`[ 12] 0x1402185ad: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 13] 0x1402185b0: mov qword ptr [r12 + 0x1b0], rdx`
> STORE rdx to VM context[0x1b0] (alt operand slot)

`[ 14] 0x1402185b8: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 15] 0x1402185c0: movabs rax, 0x1b1867985ad08332`
> LOAD 64-bit constant 0x1b1867985ad08332 into rax (K3 — next-handler jump delta)

`[ 16] 0x1402185ca: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 17] 0x1402185cd: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x1b1867985ad08332 (handler transition)

`[ 18] 0x1403baa4e: jmp 0x140a73209`
> JMP — 0x140a73209

`[ 19] 0x140a73209: push rbp`
> PUSH to stack — rbp

`[ 20] 0x140a7320a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 21] 0x140a7320d: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 22] 0x140a73214: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 23] 0x140a7321c: mov r11, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r11 (dispatcher base — adds base to compute next-handler address)

`[ 24] 0x140a73224: mov qword ptr [rbp - 0xc8], r11`
> MOV — qword ptr [rbp - 0xc8], r11

`[ 25] 0x140a7322b: mov r14, qword ptr [r12 + 0x1b0]`
> LOAD VM context[0x1b0] into r14

`[ 26] 0x140a73233: movabs rcx, 0x186477ffd57348b5`
> LOAD 64-bit constant 0x186477ffd57348b5 into rcx

`[ 27] 0x140a7323d: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 28] 0x140a73240: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 29] 0x140a73243: seta r10b`
> SET FLAG BYTE — r10b

`[ 30] 0x140a73247: mov r15, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r15

`[ 31] 0x140a7324f: lea rcx, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xd0]

`[ 32] 0x140a73256: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 33] 0x140a73259: movabs rcx, 0x999ba7d36d26a39f`
> LOAD 64-bit constant 0x999ba7d36d26a39f into rcx

`[ 34] 0x140a73263: xor rcx, r14`
> XOR MIX — rcx, r14 (hash avalanche step)

`[ 35] 0x140a73266: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 36] 0x140a73269: movabs rsi, 0x5d7a9387dad34dc6`
> LOAD 64-bit constant 0x5d7a9387dad34dc6 into rsi

`[ 37] 0x140a73273: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 38] 0x140a73276: imul rsi, r10`
> MULTIPLY — rsi, r10 (hash mixing step; produces avalanche)

`[ 39] 0x140a7327a: movabs rcx, 0xa355f1d84b085f8d`
> LOAD 64-bit constant 0xa355f1d84b085f8d into rcx

`[ 40] 0x140a73284: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 41] 0x140a73286: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 42] 0x140a73289: seta dl`
> SET FLAG BYTE — dl

`[ 43] 0x140a7328c: movabs rcx, 0x96105a424a9ba15d`
> LOAD 64-bit constant 0x96105a424a9ba15d into rcx

`[ 44] 0x140a73296: xor rcx, r14`
> XOR MIX — rcx, r14 (hash avalanche step)

`[ 45] 0x140a73299: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 46] 0x140a7329c: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 47] 0x140a7329f: movabs rdi, 0xad4375c98414bc50`
> LOAD 64-bit constant 0xad4375c98414bc50 into rdi

`[ 48] 0x140a732a9: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 49] 0x140a732ac: imul rdi, rdx`
> MULTIPLY — rdi, rdx (hash mixing step; produces avalanche)

`[ 50] 0x140a732b0: mov rbx, rdx`
> MOV — rbx, rdx


## Chain 80: `0x1403d4ddb` (seed=0x121fc96c962e36ed)

`[  1] 0x14009c058: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14009c05c: movabs rcx, 0x56a55c08dd7d550b`
> LOAD 64-bit constant 0x56a55c08dd7d550b into rcx (K1 — VIP advancement constant)

`[  3] 0x14009c066: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14009c069: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14009c06d: movabs rdx, 0x2c34e7268369f870`
> LOAD 64-bit constant 0x2c34e7268369f870 into rdx (K2 — operand mixing constant)

`[  6] 0x14009c077: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14009c07a: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14009c082: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14009c08a: movabs rax, 0x973ada8a8c99fb42`
> LOAD 64-bit constant 0x973ada8a8c99fb42 into rax (K3 — next-handler jump delta)

`[ 10] 0x14009c094: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14009c097: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x973ada8a8c99fb42 (handler transition)

`[ 12] 0x14045c4fd: jmp 0x142249de2`
> JMP — 0x142249de2

`[ 13] 0x142249de2: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142249de3: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142249de6: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x142249ded: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 17] 0x142249df5: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 18] 0x142249dfd: movabs rax, 0x24fdb88e19194c99`
> LOAD 64-bit constant 0x24fdb88e19194c99 into rax

`[ 19] 0x142249e07: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 20] 0x142249e0a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 21] 0x142249e0d: lea rdx, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xb0]

`[ 22] 0x142249e14: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 23] 0x142249e17: movabs rsi, 0x4e50bb0ddcc71ed6`
> LOAD 64-bit constant 0x4e50bb0ddcc71ed6 into rsi

`[ 24] 0x142249e21: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 25] 0x142249e24: movabs rdx, 0xbd261f573f855b1f`
> LOAD 64-bit constant 0xbd261f573f855b1f into rdx

`[ 26] 0x142249e2e: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 27] 0x142249e30: cmp r8, rdx`
> COMPARE — r8, rdx (condition flag setup)

`[ 28] 0x142249e33: seta dil`
> SET FLAG BYTE — dil

`[ 29] 0x142249e37: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9

`[ 30] 0x142249e3f: movabs rdx, 0x5528cb5412d67165`
> LOAD 64-bit constant 0x5528cb5412d67165 into rdx

`[ 31] 0x142249e49: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 32] 0x142249e4c: cmp r8, rdx`
> COMPARE — r8, rdx (condition flag setup)

`[ 33] 0x142249e4f: seta r10b`
> SET FLAG BYTE — r10b

`[ 34] 0x142249e53: mov qword ptr [rbp - 0x58], r10`
> MOV — qword ptr [rbp - 0x58], r10

`[ 35] 0x142249e57: movabs rdx, 0x5528cb5412d67166`
> LOAD 64-bit constant 0x5528cb5412d67166 into rdx

`[ 36] 0x142249e61: cmp r8, rdx`
> COMPARE — r8, rdx (condition flag setup)

`[ 37] 0x142249e64: setb dl`
> SET FLAG BYTE — dl

`[ 38] 0x142249e67: mov byte ptr [rbp - 0x20], dl`
> MOV — byte ptr [rbp - 0x20], dl

`[ 39] 0x142249e6a: or dl, dil`
> BITWISE OR — dl, dil

`[ 40] 0x142249e6d: movzx edx, dl`
> MOVZX — edx, dl

`[ 41] 0x142249e70: imul rdx, rsi`
> MULTIPLY — rdx, rsi (hash mixing step; produces avalanche)

`[ 42] 0x142249e74: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 43] 0x142249e77: mov qword ptr [rbp - 0x30], rdx`
> MOV — qword ptr [rbp - 0x30], rdx

`[ 44] 0x142249e7b: movabs r13, 0x8bb5589ddc277c14`
> LOAD 64-bit constant 0x8bb5589ddc277c14 into r13

`[ 45] 0x142249e85: xor r13, r8`
> XOR MIX — r13, r8 (hash avalanche step)

`[ 46] 0x142249e88: movabs rdx, 0x92c7ee440e41c7cb`
> LOAD 64-bit constant 0x92c7ee440e41c7cb into rdx

`[ 47] 0x142249e92: xor rdx, r8`
> XOR MIX — rdx, r8 (hash avalanche step)

`[ 48] 0x142249e95: mov qword ptr [rbp - 0x10], r8`
> MOV — qword ptr [rbp - 0x10], r8

`[ 49] 0x142249e99: sub rdx, r13`
> SUBTRACT — rdx, r13

`[ 50] 0x142249e9c: movabs rsi, 0xbd76fa46fa1fbf3d`
> LOAD 64-bit constant 0xbd76fa46fa1fbf3d into rsi


## Chain 81: `0x14043ac54` (seed=0xe252eeb87663d958)

`[  1] 0x1401fe9dd: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401fe9e1: movabs rcx, 0xe971cf44e906ba59`
> LOAD 64-bit constant 0xe971cf44e906ba59 into rcx (K1 — VIP advancement constant)

`[  3] 0x1401fe9eb: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401fe9ee: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401fe9f2: movabs rdx, 0xf54468cb16f45b15`
> LOAD 64-bit constant 0xf54468cb16f45b15 into rdx (K2 — operand mixing constant)

`[  6] 0x1401fe9fc: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1401fea04: movabs rdx, 0x35403a9428c7b0a9`
> LOAD 64-bit constant 0x35403a9428c7b0a9 into rdx (K2 — operand mixing constant)

`[  8] 0x1401fea0e: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x1401fea16: movabs rdx, 0xe85c7fcda908c22a`
> LOAD 64-bit constant 0xe85c7fcda908c22a into rdx (K2 — operand mixing constant)

`[ 10] 0x1401fea20: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 11] 0x1401fea28: movabs rdx, 0x1052ca3a99bfdd2f`
> LOAD 64-bit constant 0x1052ca3a99bfdd2f into rdx (K2 — operand mixing constant)

`[ 12] 0x1401fea32: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 13] 0x1401fea35: mov qword ptr [r12 + 0x1b0], rdx`
> STORE rdx to VM context[0x1b0] (alt operand slot)

`[ 14] 0x1401fea3d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 15] 0x1401fea45: movabs rax, 0x343b4202a0dec33a`
> LOAD 64-bit constant 0x343b4202a0dec33a into rax (K3 — next-handler jump delta)

`[ 16] 0x1401fea4f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 17] 0x1401fea52: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x343b4202a0dec33a (handler transition)

`[ 18] 0x1404994ae: jmp 0x142b345b0`
> JMP — 0x142b345b0

`[ 19] 0x142b345b0: push rbp`
> PUSH to stack — rbp

`[ 20] 0x142b345b1: mov rbp, rsp`
> MOV — rbp, rsp

`[ 21] 0x142b345b4: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 22] 0x142b345bb: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 23] 0x142b345c3: mov r11, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r11

`[ 24] 0x142b345cb: mov rbx, qword ptr [r12 + 0x1b0]`
> LOAD VM context[0x1b0] into rbx

`[ 25] 0x142b345d3: movabs rcx, 0xe75704dbe1cde0e2`
> LOAD 64-bit constant 0xe75704dbe1cde0e2 into rcx

`[ 26] 0x142b345dd: cmp rbx, rcx`
> COMPARE — rbx, rcx (condition flag setup)

`[ 27] 0x142b345e0: setb byte ptr [rbp - 0x28]`
> SET FLAG BYTE — byte ptr [rbp - 0x28]

`[ 28] 0x142b345e4: movabs rcx, 0xe75704dbe1cde0e1`
> LOAD 64-bit constant 0xe75704dbe1cde0e1 into rcx

`[ 29] 0x142b345ee: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 30] 0x142b345f0: cmp rbx, rcx`
> COMPARE — rbx, rcx (condition flag setup)

`[ 31] 0x142b345f3: seta dl`
> SET FLAG BYTE — dl

`[ 32] 0x142b345f6: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 33] 0x142b345fa: movabs rdx, 0xb7dc2795bde9d315`
> LOAD 64-bit constant 0xb7dc2795bde9d315 into rdx

`[ 34] 0x142b34604: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 35] 0x142b34607: lea rcx, [rdx + rax]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rdx + rax]

`[ 36] 0x142b3460b: neg rcx`
> NEG — rcx

`[ 37] 0x142b3460e: lea r8, [rcx + rbp]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rcx + rbp]

`[ 38] 0x142b34612: add r8, -0xc8`
> ARITHMETIC ADD — r8, -0xc8 (accumulator update)

`[ 39] 0x142b34619: movabs rsi, 0x45799f66adca658a`
> LOAD 64-bit constant 0x45799f66adca658a into rsi

`[ 40] 0x142b34623: movabs r9, 0x12caa66946ec538b`
> LOAD 64-bit constant 0x12caa66946ec538b into r9

`[ 41] 0x142b3462d: mov r10, r11`
> MOV — r10, r11

`[ 42] 0x142b34630: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)

`[ 43] 0x142b34633: imul r10, r9`
> MULTIPLY — r10, r9 (hash mixing step; produces avalanche)

`[ 44] 0x142b34637: mov rcx, r10`
> MOV — rcx, r10

`[ 45] 0x142b3463a: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 46] 0x142b3463e: mov rdi, r10`
> MOV — rdi, r10

`[ 47] 0x142b34641: shr rdi, 0x20`
> BIT SHIFT — rdi, 0x20 (hash avalanche step)

`[ 48] 0x142b34645: shr rdi, cl`
> BIT SHIFT — rdi, cl (hash avalanche step)

`[ 49] 0x142b34648: add rsi, r8`
> ARITHMETIC ADD — rsi, r8 (accumulator update)

`[ 50] 0x142b3464b: xor rdi, r10`
> XOR MIX — rdi, r10 (hash avalanche step)


## Chain 82: `0x1404313c3` (seed=0xc4aa585a67cbdd74)

`[  1] 0x14106ed48: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14106ed4c: movabs rcx, 0xb55ad3d6e210c172`
> LOAD 64-bit constant 0xb55ad3d6e210c172 into rcx (K1 — VIP advancement constant)

`[  3] 0x14106ed56: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14106ed59: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14106ed5d: movabs rdx, 0xcfa208fbc6a3b81b`
> LOAD 64-bit constant 0xcfa208fbc6a3b81b into rdx (K2 — operand mixing constant)

`[  6] 0x14106ed67: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14106ed6a: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14106ed72: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14106ed7a: movabs rax, 0x85fad3ceb66a628b`
> LOAD 64-bit constant 0x85fad3ceb66a628b into rax (K3 — next-handler jump delta)

`[ 10] 0x14106ed84: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14106ed87: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x85fad3ceb66a628b (handler transition)

`[ 12] 0x140473f34: jmp 0x1425f4be0`
> JMP — 0x1425f4be0

`[ 13] 0x1425f4be0: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1425f4be1: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1425f4be4: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 16] 0x1425f4beb: mov r10, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r10

`[ 17] 0x1425f4bf3: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 18] 0x1425f4bfb: mov rdx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdx

`[ 19] 0x1425f4c03: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 20] 0x1425f4c0b: movabs r15, 0xfa9bf9ce47948af9`
> LOAD 64-bit constant 0xfa9bf9ce47948af9 into r15

`[ 21] 0x1425f4c15: xor r15, r11`
> XOR MIX — r15, r11 (hash avalanche step)

`[ 22] 0x1425f4c18: mov eax, edx`
> MOV — eax, edx

`[ 23] 0x1425f4c1a: mov r14, rdx`
> MOV — r14, rdx

`[ 24] 0x1425f4c1d: shr eax, 0x1f`
> BIT SHIFT — eax, 0x1f (hash avalanche step)

`[ 25] 0x1425f4c20: movabs rdx, 0x6ed7989869fb1f6e`
> LOAD 64-bit constant 0x6ed7989869fb1f6e into rdx

`[ 26] 0x1425f4c2a: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 27] 0x1425f4c2d: lea rdi, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rdi, [rbp - 0xc0]

`[ 28] 0x1425f4c34: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 29] 0x1425f4c37: sub rdi, r15`
> SUBTRACT — rdi, r15

`[ 30] 0x1425f4c3a: imul rdi, rax`
> MULTIPLY — rdi, rax (hash mixing step; produces avalanche)

`[ 31] 0x1425f4c3e: movabs rsi, 0xa46ef6265425069f`
> LOAD 64-bit constant 0xa46ef6265425069f into rsi

`[ 32] 0x1425f4c48: cmp r11, rsi`
> COMPARE — r11, rsi (condition flag setup)

`[ 33] 0x1425f4c4b: seta r13b`
> SET FLAG BYTE — r13b

`[ 34] 0x1425f4c4f: mov byte ptr [rbp - 8], r13b`
> MOV — byte ptr [rbp - 8], r13b

`[ 35] 0x1425f4c53: movabs r9, 0x7accc1f4ce52f527`
> LOAD 64-bit constant 0x7accc1f4ce52f527 into r9

`[ 36] 0x1425f4c5d: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 37] 0x1425f4c5f: cmp r11, r9`
> COMPARE — r11, r9 (condition flag setup)

`[ 38] 0x1425f4c62: seta sil`
> SET FLAG BYTE — sil

`[ 39] 0x1425f4c66: movabs r9, 0x7accc1f4ce52f528`
> LOAD 64-bit constant 0x7accc1f4ce52f528 into r9

`[ 40] 0x1425f4c70: cmp r11, r9`
> COMPARE — r11, r9 (condition flag setup)

`[ 41] 0x1425f4c73: mov r8d, 0`
> MOV — r8d, 0

`[ 42] 0x1425f4c79: setb r8b`
> SET FLAG BYTE — r8b

`[ 43] 0x1425f4c7d: mov qword ptr [rbp - 0xb0], r8`
> MOV — qword ptr [rbp - 0xb0], r8

`[ 44] 0x1425f4c84: mov ebx, r8d`
> MOV — ebx, r8d

`[ 45] 0x1425f4c87: or bl, r13b`
> BITWISE OR — bl, r13b

`[ 46] 0x1425f4c8a: lea r9, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — r9, [rbp - 0xc8]

`[ 47] 0x1425f4c91: add rdx, r9`
> ARITHMETIC ADD — rdx, r9 (accumulator update)

`[ 48] 0x1425f4c94: movzx r9d, bl`
> MOVZX — r9d, bl

`[ 49] 0x1425f4c98: sub rdx, r15`
> SUBTRACT — rdx, r15

`[ 50] 0x1425f4c9b: sub rdx, rdi`
> SUBTRACT — rdx, rdi


## Chain 83: `0x1404678f5` (seed=0x68a3d3c4a1584b32)

`[  1] 0x141603391: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141603395: movabs rcx, 0xc621ac1097e71e1d`
> LOAD 64-bit constant 0xc621ac1097e71e1d into rcx (K1 — VIP advancement constant)

`[  3] 0x14160339f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1416033a2: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1416033a6: movabs rdx, 0xe1618138b9e337f3`
> LOAD 64-bit constant 0xe1618138b9e337f3 into rdx (K2 — operand mixing constant)

`[  6] 0x1416033b0: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1416033b8: movabs rdx, 0xd3ad458ee5149e19`
> LOAD 64-bit constant 0xd3ad458ee5149e19 into rdx (K2 — operand mixing constant)

`[  8] 0x1416033c2: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1416033c5: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1416033cd: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1416033d5: movabs rax, 0xd13a802ac705a562`
> LOAD 64-bit constant 0xd13a802ac705a562 into rax (K3 — next-handler jump delta)

`[ 12] 0x1416033df: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1416033e2: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd13a802ac705a562 (handler transition)

`[ 14] 0x140454c74: jmp 0x142130bde`
> JMP — 0x142130bde

`[ 15] 0x142130bde: push rbp`
> PUSH to stack — rbp

`[ 16] 0x142130bdf: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x142130be2: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 18] 0x142130be9: mov rax, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rax

`[ 19] 0x142130bf1: mov r11, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r11

`[ 20] 0x142130bf9: movabs r8, 0x19d86239e3ee9e8d`
> LOAD 64-bit constant 0x19d86239e3ee9e8d into r8

`[ 21] 0x142130c03: xor r8, r11`
> XOR MIX — r8, r11 (hash avalanche step)

`[ 22] 0x142130c06: mov ecx, eax`
> MOV — ecx, eax

`[ 23] 0x142130c08: mov rbx, rax`
> MOV — rbx, rax

`[ 24] 0x142130c0b: mov qword ptr [rbp - 0x68], rax`
> MOV — qword ptr [rbp - 0x68], rax

`[ 25] 0x142130c0f: shr ecx, 0x1f`
> BIT SHIFT — ecx, 0x1f (hash avalanche step)

`[ 26] 0x142130c12: mov rdx, rcx`
> MOV — rdx, rcx

`[ 27] 0x142130c15: mov qword ptr [rbp - 0x40], rcx`
> MOV — qword ptr [rbp - 0x40], rcx

`[ 28] 0x142130c19: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 29] 0x142130c21: add rcx, r8`
> ARITHMETIC ADD — rcx, r8 (accumulator update)

`[ 30] 0x142130c24: lea rax, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xe8]

`[ 31] 0x142130c2b: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 32] 0x142130c2e: movabs rdi, 0x25897b6a658277be`
> LOAD 64-bit constant 0x25897b6a658277be into rdi

`[ 33] 0x142130c38: add rax, rdi`
> ARITHMETIC ADD — rax, rdi (accumulator update)

`[ 34] 0x142130c3b: imul rax, rdx`
> MULTIPLY — rax, rdx (hash mixing step; produces avalanche)

`[ 35] 0x142130c3f: movabs rdx, 0x3df3fcdbacbb4d24`
> LOAD 64-bit constant 0x3df3fcdbacbb4d24 into rdx

`[ 36] 0x142130c49: cmp r11, rdx`
> COMPARE — r11, rdx (condition flag setup)

`[ 37] 0x142130c4c: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 38] 0x142130c50: movabs rdx, 0x3df3fcdbacbb4d23`
> LOAD 64-bit constant 0x3df3fcdbacbb4d23 into rdx

`[ 39] 0x142130c5a: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 40] 0x142130c5d: cmp r11, rdx`
> COMPARE — r11, rdx (condition flag setup)

`[ 41] 0x142130c60: seta r13b`
> SET FLAG BYTE — r13b

`[ 42] 0x142130c64: lea rdx, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xf0]

`[ 43] 0x142130c6b: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 44] 0x142130c6e: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 45] 0x142130c71: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 46] 0x142130c74: mov r9, rdx`
> MOV — r9, rdx

`[ 47] 0x142130c77: imul r9, r13`
> MULTIPLY — r9, r13 (hash mixing step; produces avalanche)

`[ 48] 0x142130c7b: movabs r10, 0x7b3c2922b15e6b3f`
> LOAD 64-bit constant 0x7b3c2922b15e6b3f into r10

`[ 49] 0x142130c85: mov rsi, r12`
> MOV — rsi, r12

`[ 50] 0x142130c88: xor r12d, r12d`
> XOR MIX — r12d, r12d (hash avalanche step)


## Chain 84: `0x1403b4a23` (seed=0xf83afb5111205ee8)

`[  1] 0x1414f0476: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1414f047a: movabs rcx, 0x4ac151ada29f265f`
> LOAD 64-bit constant 0x4ac151ada29f265f into rcx (K1 — VIP advancement constant)

`[  3] 0x1414f0484: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1414f0487: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1414f048b: movabs rdx, 0x6ec5706ec489c29d`
> LOAD 64-bit constant 0x6ec5706ec489c29d into rdx (K2 — operand mixing constant)

`[  6] 0x1414f0495: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1414f0498: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1414f04a0: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1414f04a8: movabs rax, 0xbd03b3014c89e756`
> LOAD 64-bit constant 0xbd03b3014c89e756 into rax (K3 — next-handler jump delta)

`[ 10] 0x1414f04b2: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1414f04b5: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xbd03b3014c89e756 (handler transition)

`[ 12] 0x14049aa60: jmp 0x142b6bb24`
> JMP — 0x142b6bb24

`[ 13] 0x142b6bb24: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142b6bb25: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142b6bb28: sub rsp, 0x100`
> SUBTRACT — rsp, 0x100

`[ 16] 0x142b6bb2f: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 17] 0x142b6bb37: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[ 18] 0x142b6bb3b: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9

`[ 19] 0x142b6bb43: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 20] 0x142b6bb4b: movabs rax, 0x879e443bae546d72`
> LOAD 64-bit constant 0x879e443bae546d72 into rax

`[ 21] 0x142b6bb55: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 22] 0x142b6bb58: setb byte ptr [rbp - 4]`
> SET FLAG BYTE — byte ptr [rbp - 4]

`[ 23] 0x142b6bb5c: movabs rax, 0x879e443bae546d71`
> LOAD 64-bit constant 0x879e443bae546d71 into rax

`[ 24] 0x142b6bb66: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 25] 0x142b6bb69: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 26] 0x142b6bb6c: seta r10b`
> SET FLAG BYTE — r10b

`[ 27] 0x142b6bb70: movabs rax, 0xe221429ced8e55fc`
> LOAD 64-bit constant 0xe221429ced8e55fc into rax

`[ 28] 0x142b6bb7a: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 29] 0x142b6bb7d: lea rcx, [rbp - 0x100]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x100]

`[ 30] 0x142b6bb84: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 31] 0x142b6bb87: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 32] 0x142b6bb8b: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 33] 0x142b6bb8e: movabs rcx, 0x8d9f6786eb6ec13d`
> LOAD 64-bit constant 0x8d9f6786eb6ec13d into rcx

`[ 34] 0x142b6bb98: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 35] 0x142b6bb9b: imul rcx, r10`
> MULTIPLY — rcx, r10 (hash mixing step; produces avalanche)

`[ 36] 0x142b6bb9f: mov qword ptr [rbp - 0x30], rcx`
> MOV — qword ptr [rbp - 0x30], rcx

`[ 37] 0x142b6bba3: movabs rdx, 0xe807dafde5e3fc94`
> LOAD 64-bit constant 0xe807dafde5e3fc94 into rdx

`[ 38] 0x142b6bbad: xor rdx, r8`
> XOR MIX — rdx, r8 (hash avalanche step)

`[ 39] 0x142b6bbb0: mov qword ptr [rbp - 0xf0], rdx`
> MOV — qword ptr [rbp - 0xf0], rdx

`[ 40] 0x142b6bbb7: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 41] 0x142b6bbb9: movabs rcx, 0x87b9ffe7e30369c5`
> LOAD 64-bit constant 0x87b9ffe7e30369c5 into rcx

`[ 42] 0x142b6bbc3: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 43] 0x142b6bbc6: mov qword ptr [rbp - 0x60], rcx`
> MOV — qword ptr [rbp - 0x60], rcx

`[ 44] 0x142b6bbca: adc rax, -1`
> ADC — rax, -1

`[ 45] 0x142b6bbce: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 46] 0x142b6bbd2: movabs rax, 0xeb13b545cb54c993`
> LOAD 64-bit constant 0xeb13b545cb54c993 into rax

`[ 47] 0x142b6bbdc: mov rdx, r9`
> MOV — rdx, r9

`[ 48] 0x142b6bbdf: xor rdx, rax`
> XOR MIX — rdx, rax (hash avalanche step)

`[ 49] 0x142b6bbe2: imul rdx, rax`
> MULTIPLY — rdx, rax (hash mixing step; produces avalanche)

`[ 50] 0x142b6bbe6: mov rcx, rdx`
> MOV — rcx, rdx


## Chain 85: `0x1403a1727` (seed=0xe1c5d1eb7d3f4b99)

`[  1] 0x1401fecf2: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401fecf6: movabs rcx, 0x3d3d8adec2f8093d`
> LOAD 64-bit constant 0x3d3d8adec2f8093d into rcx (K1 — VIP advancement constant)

`[  3] 0x1401fed00: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401fed03: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401fed07: movabs rdx, 0x7ecbd3b2601201c7`
> LOAD 64-bit constant 0x7ecbd3b2601201c7 into rdx (K2 — operand mixing constant)

`[  6] 0x1401fed11: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1401fed19: movabs rdx, 0x1ad6dbff7c1b8680`
> LOAD 64-bit constant 0x1ad6dbff7c1b8680 into rdx (K2 — operand mixing constant)

`[  8] 0x1401fed23: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1401fed26: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1401fed2e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1401fed36: movabs rax, 0xe0fca335c00e8e4b`
> LOAD 64-bit constant 0xe0fca335c00e8e4b into rax (K3 — next-handler jump delta)

`[ 12] 0x1401fed40: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1401fed43: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe0fca335c00e8e4b (handler transition)

`[ 14] 0x1404620e4: jmp 0x142320640`
> JMP — 0x142320640

`[ 15] 0x142320640: push rbp`
> PUSH to stack — rbp

`[ 16] 0x142320641: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x142320644: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 18] 0x14232064b: mov r8, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r8

`[ 19] 0x142320653: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 20] 0x14232065b: mov r10, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r10

`[ 21] 0x142320663: mov r11, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r11

`[ 22] 0x14232066b: movabs rax, 0xdd4c290c43d737fc`
> LOAD 64-bit constant 0xdd4c290c43d737fc into rax

`[ 23] 0x142320675: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 24] 0x142320678: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 25] 0x14232067c: movabs rax, 0xdd4c290c43d737fb`
> LOAD 64-bit constant 0xdd4c290c43d737fb into rax

`[ 26] 0x142320686: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 27] 0x142320689: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 28] 0x14232068c: seta r13b`
> SET FLAG BYTE — r13b

`[ 29] 0x142320690: mov edx, 0x1fffffff`
> MOV — edx, 0x1fffffff

`[ 30] 0x142320695: mov esi, r8d`
> MOV — esi, r8d

`[ 31] 0x142320698: and esi, edx`
> BITWISE AND — esi, edx

`[ 32] 0x14232069a: lea eax, [r8 + 0x18]`
> COMPUTE EFFECTIVE ADDRESS — eax, [r8 + 0x18]

`[ 33] 0x14232069e: and eax, edx`
> BITWISE AND — eax, edx

`[ 34] 0x1423206a0: mov rdi, r8`
> MOV — rdi, r8

`[ 35] 0x1423206a3: mov qword ptr [rbp - 0xa8], r8`
> MOV — qword ptr [rbp - 0xa8], r8

`[ 36] 0x1423206aa: shr rdi, 0x1d`
> BIT SHIFT — rdi, 0x1d (hash avalanche step)

`[ 37] 0x1423206ae: mov ebx, edi`
> MOV — ebx, edi

`[ 38] 0x1423206b0: and ebx, edx`
> BITWISE AND — ebx, edx

`[ 39] 0x1423206b2: cmp eax, esi`
> COMPARE — eax, esi (condition flag setup)

`[ 40] 0x1423206b4: adc edi, 0`
> ADC — edi, 0

`[ 41] 0x1423206b7: and edx, edi`
> BITWISE AND — edx, edi

`[ 42] 0x1423206b9: shl rdi, 0x1d`
> BIT SHIFT — rdi, 0x1d (hash avalanche step)

`[ 43] 0x1423206bd: or rax, rdi`
> BITWISE OR — rax, rdi

`[ 44] 0x1423206c0: mov rsi, r8`
> MOV — rsi, r8

`[ 45] 0x1423206c3: shr rsi, 0x3a`
> BIT SHIFT — rsi, 0x3a (hash avalanche step)

`[ 46] 0x1423206c7: cmp edx, ebx`
> COMPARE — edx, ebx (condition flag setup)

`[ 47] 0x1423206c9: adc sil, 0`
> ADC — sil, 0

`[ 48] 0x1423206cd: movzx edx, sil`
> MOVZX — edx, sil

`[ 49] 0x1423206d1: shl rdx, 0x3a`
> BIT SHIFT — rdx, 0x3a (hash avalanche step)

`[ 50] 0x1423206d5: movabs rsi, 0x3ffffffffffffff`
> LOAD 64-bit constant 0x3ffffffffffffff into rsi


## Chain 86: `0x1404212d0` (seed=0x39dc0a3c2b49a7d2)

`[  1] 0x1416e5476: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1416e547a: movabs rcx, 0x2cd73a02b598f0b1`
> LOAD 64-bit constant 0x2cd73a02b598f0b1 into rcx (K1 — VIP advancement constant)

`[  3] 0x1416e5484: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1416e5487: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1416e548b: movabs rdx, 0x7fde08469a8c014d`
> LOAD 64-bit constant 0x7fde08469a8c014d into rdx (K2 — operand mixing constant)

`[  6] 0x1416e5495: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1416e5498: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1416e54a0: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1416e54a8: movabs rax, 0x994cbbc11f5b8728`
> LOAD 64-bit constant 0x994cbbc11f5b8728 into rax (K3 — next-handler jump delta)

`[ 10] 0x1416e54b2: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1416e54b5: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x994cbbc11f5b8728 (handler transition)

`[ 12] 0x1403e5d6e: jmp 0x141050070`
> JMP — 0x141050070

`[ 13] 0x141050070: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141050071: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141050074: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x14105007b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403e5d6e)

`[ 17] 0x14105007f: mov qword ptr [rbp - 0x50], rax`
> MOV — qword ptr [rbp - 0x50], rax

`[ 18] 0x141050083: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x141050088: mov qword ptr [rbp - 0xa8], rax`
> MOV — qword ptr [rbp - 0xa8], rax

`[ 20] 0x14105008f: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 21] 0x141050097: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 22] 0x14105009b: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 23] 0x1410500a3: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 24] 0x1410500ab: mov qword ptr [rbp - 0xb0], r10`
> MOV — qword ptr [rbp - 0xb0], r10

`[ 25] 0x1410500b2: movups xmm0, xmmword ptr [r12 + 0xd8]`
> MOVUPS — xmm0, xmmword ptr [r12 + 0xd8]

`[ 26] 0x1410500bb: mov r14, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r14

`[ 27] 0x1410500c3: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 28] 0x1410500cb: movabs rax, 0xeb6034704443e431`
> LOAD 64-bit constant 0xeb6034704443e431 into rax

`[ 29] 0x1410500d5: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 30] 0x1410500d8: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 31] 0x1410500db: seta r13b`
> SET FLAG BYTE — r13b

`[ 32] 0x1410500df: movabs rax, 0x1c4100093ea973d5`
> LOAD 64-bit constant 0x1c4100093ea973d5 into rax

`[ 33] 0x1410500e9: xor rax, r15`
> XOR MIX — rax, r15 (hash avalanche step)

`[ 34] 0x1410500ec: lea rsi, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xc0]

`[ 35] 0x1410500f3: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 36] 0x1410500f6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 37] 0x1410500f9: movabs rdx, 0x1d93f7ca32524d82`
> LOAD 64-bit constant 0x1d93f7ca32524d82 into rdx

`[ 38] 0x141050103: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 39] 0x141050106: imul rdx, r13`
> MULTIPLY — rdx, r13 (hash mixing step; produces avalanche)

`[ 40] 0x14105010a: mov eax, r15d`
> MOV — eax, r15d

`[ 41] 0x14105010d: xor eax, 0x8c77c25a`
> XOR MIX — eax, 0x8c77c25a (hash avalanche step)

`[ 42] 0x141050112: add eax, 0x808cfce1`
> ARITHMETIC ADD — eax, 0x808cfce1 (accumulator update)

`[ 43] 0x141050117: mov dword ptr [rdx + rsi], eax`
> MOV — dword ptr [rdx + rsi], eax

`[ 44] 0x14105011a: movabs rax, 0x6cd97f217280ef26`
> LOAD 64-bit constant 0x6cd97f217280ef26 into rax

`[ 45] 0x141050124: xor rax, r15`
> XOR MIX — rax, r15 (hash avalanche step)

`[ 46] 0x141050127: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 47] 0x14105012a: movabs rdx, 0x6d0b88e27e7bd227`
> LOAD 64-bit constant 0x6d0b88e27e7bd227 into rdx

`[ 48] 0x141050134: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 49] 0x141050137: imul rdx, r13`
> MULTIPLY — rdx, r13 (hash mixing step; produces avalanche)

`[ 50] 0x14105013b: mov qword ptr [rbp - 0x30], rdx`
> MOV — qword ptr [rbp - 0x30], rdx


## Chain 87: `0x140458306` (seed=0xcdcf07a4fd8f2665)

`[  1] 0x1400a6fd3: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400a6fd7: movabs rcx, 0xd5626bc4c1cb3302`
> LOAD 64-bit constant 0xd5626bc4c1cb3302 into rcx (K1 — VIP advancement constant)

`[  3] 0x1400a6fe1: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400a6fe4: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400a6fe8: movabs rdx, 0x69312769624bae3b`
> LOAD 64-bit constant 0x69312769624bae3b into rdx (K2 — operand mixing constant)

`[  6] 0x1400a6ff2: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1400a6ffa: movabs rdx, 0x182947132591998e`
> LOAD 64-bit constant 0x182947132591998e into rdx (K2 — operand mixing constant)

`[  8] 0x1400a7004: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1400a7007: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1400a700f: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1400a7017: movabs rax, 0x5cce8c9640e2fd9f`
> LOAD 64-bit constant 0x5cce8c9640e2fd9f into rax (K3 — next-handler jump delta)

`[ 12] 0x1400a7021: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1400a7024: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x5cce8c9640e2fd9f (handler transition)

`[ 14] 0x1403d94c9: jmp 0x140eb627c`
> JMP — 0x140eb627c

`[ 15] 0x140eb627c: push rbp`
> PUSH to stack — rbp

`[ 16] 0x140eb627d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x140eb6280: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 18] 0x140eb6287: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 19] 0x140eb628f: mov rdx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdx

`[ 20] 0x140eb6297: mov r14, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r14

`[ 21] 0x140eb629f: movabs rcx, 0xe1047cce0b02eb36`
> LOAD 64-bit constant 0xe1047cce0b02eb36 into rcx

`[ 22] 0x140eb62a9: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 23] 0x140eb62ac: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 24] 0x140eb62b0: movabs rcx, 0xe1047cce0b02eb35`
> LOAD 64-bit constant 0xe1047cce0b02eb35 into rcx

`[ 25] 0x140eb62ba: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 26] 0x140eb62bc: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 27] 0x140eb62bf: seta dil`
> SET FLAG BYTE — dil

`[ 28] 0x140eb62c3: mov qword ptr [rbp - 0x20], rdi`
> MOV — qword ptr [rbp - 0x20], rdi

`[ 29] 0x140eb62c7: movabs rcx, 0x2ecb7443be9035f0`
> LOAD 64-bit constant 0x2ecb7443be9035f0 into rcx

`[ 30] 0x140eb62d1: xor rcx, r14`
> XOR MIX — rcx, r14 (hash avalanche step)

`[ 31] 0x140eb62d4: lea rsi, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xc8]

`[ 32] 0x140eb62db: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 33] 0x140eb62de: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 34] 0x140eb62e1: movabs rcx, 0x34ccc504624f7605`
> LOAD 64-bit constant 0x34ccc504624f7605 into rcx

`[ 35] 0x140eb62eb: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 36] 0x140eb62ee: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 37] 0x140eb62f2: mov qword ptr [rbp - 0x18], rcx`
> MOV — qword ptr [rbp - 0x18], rcx

`[ 38] 0x140eb62f6: movabs rsi, 0x7fffffffff`
> LOAD 64-bit constant 0x7fffffffff into rsi

`[ 39] 0x140eb6300: and rsi, rdx`
> BITWISE AND — rsi, rdx

`[ 40] 0x140eb6303: mov rdi, rdx`
> MOV — rdi, rdx

`[ 41] 0x140eb6306: mov r15, rdx`
> MOV — r15, rdx

`[ 42] 0x140eb6309: shr rdi, 0x27`
> BIT SHIFT — rdi, 0x27 (hash avalanche step)

`[ 43] 0x140eb630d: movabs rcx, 0xf3e2118000000000`
> LOAD 64-bit constant 0xf3e2118000000000 into rcx

`[ 44] 0x140eb6317: mov rax, rdi`
> MOV — rax, rdi

`[ 45] 0x140eb631a: mul rcx`
> MUL — rcx

`[ 46] 0x140eb631d: mov rcx, rax`
> MOV — rcx, rax

`[ 47] 0x140eb6320: imul edi, edi, 0x3462`
> MULTIPLY — edi, edi, 0x3462 (hash mixing step; produces avalanche)

`[ 48] 0x140eb6326: add edi, edx`
> ARITHMETIC ADD — edi, edx (accumulator update)

`[ 49] 0x140eb6328: mov ebx, r15d`
> MOV — ebx, r15d

`[ 50] 0x140eb632b: shl ebx, 0xe`
> BIT SHIFT — ebx, 0xe (hash avalanche step)


## Chain 88: `0x140400ef2` (seed=0xb7d03496ecca1883)

`[  1] 0x1401f81b6: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401f81ba: movabs rcx, 0x7b810f858a859e6e`
> LOAD 64-bit constant 0x7b810f858a859e6e into rcx (K1 — VIP advancement constant)

`[  3] 0x1401f81c4: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401f81c7: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401f81cb: movabs rdx, 0x3218e03f34563397`
> LOAD 64-bit constant 0x3218e03f34563397 into rdx (K2 — operand mixing constant)

`[  6] 0x1401f81d5: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1401f81dd: movabs rdx, 0x818e7fcf3458e7a6`
> LOAD 64-bit constant 0x818e7fcf3458e7a6 into rdx (K2 — operand mixing constant)

`[  8] 0x1401f81e7: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1401f81ea: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1401f81f2: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1401f81fa: movabs rax, 0xccaebbe388eef6b5`
> LOAD 64-bit constant 0xccaebbe388eef6b5 into rax (K3 — next-handler jump delta)

`[ 12] 0x1401f8204: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1401f8207: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xccaebbe388eef6b5 (handler transition)

`[ 14] 0x1403eeb69: jmp 0x141175311`
> JMP — 0x141175311

`[ 15] 0x141175311: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141175312: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141175315: sub rsp, 0xa8`
> SUBTRACT — rsp, 0xa8

`[ 18] 0x14117531c: mov rsi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rsi

`[ 19] 0x141175324: mov rax, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rax

`[ 20] 0x14117532c: mov qword ptr [rbp - 0x98], rax`
> MOV — qword ptr [rbp - 0x98], rax

`[ 21] 0x141175333: mov r13, r12`
> MOV — r13, r12

`[ 22] 0x141175336: mov r12, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r12

`[ 23] 0x14117533e: movabs rbx, 0xfd3c23b924e5f5b7`
> LOAD 64-bit constant 0xfd3c23b924e5f5b7 into rbx

`[ 24] 0x141175348: xor rbx, r12`
> XOR MIX — rbx, r12 (hash avalanche step)

`[ 25] 0x14117534b: movzx edx, al`
> MOVZX — edx, al

`[ 26] 0x14117534e: movabs rdi, 0x8b11956acb48ab8f`
> LOAD 64-bit constant 0x8b11956acb48ab8f into rdi

`[ 27] 0x141175358: mov r8, rdx`
> MOV — r8, rdx

`[ 28] 0x14117535b: xor r8, rdi`
> XOR MIX — r8, rdi (hash avalanche step)

`[ 29] 0x14117535e: imul r8, rdi`
> MULTIPLY — r8, rdi (hash mixing step; produces avalanche)

`[ 30] 0x141175362: mov rcx, r8`
> MOV — rcx, r8

`[ 31] 0x141175365: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 32] 0x141175369: mov rax, r8`
> MOV — rax, r8

`[ 33] 0x14117536c: shr rax, 0x20`
> BIT SHIFT — rax, 0x20 (hash avalanche step)

`[ 34] 0x141175370: shr rax, cl`
> BIT SHIFT — rax, cl (hash avalanche step)

`[ 35] 0x141175373: lea r10, [rbp - 0xa0]`
> COMPUTE EFFECTIVE ADDRESS — r10, [rbp - 0xa0]

`[ 36] 0x14117537a: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 37] 0x14117537d: imul rax, rdi`
> MULTIPLY — rax, rdi (hash mixing step; produces avalanche)

`[ 38] 0x141175381: movabs rdi, 0x1d91199396d92e59`
> LOAD 64-bit constant 0x1d91199396d92e59 into rdi

`[ 39] 0x14117538b: mov r9, rdx`
> MOV — r9, rdx

`[ 40] 0x14117538e: xor r9, rdi`
> XOR MIX — r9, rdi (hash avalanche step)

`[ 41] 0x141175391: imul r9, rdi`
> MULTIPLY — r9, rdi (hash mixing step; produces avalanche)

`[ 42] 0x141175395: mov rcx, r9`
> MOV — rcx, r9

`[ 43] 0x141175398: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 44] 0x14117539c: mov r8, r9`
> MOV — r8, r9

`[ 45] 0x14117539f: shr r8, 0x20`
> BIT SHIFT — r8, 0x20 (hash avalanche step)

`[ 46] 0x1411753a3: shr r8, cl`
> BIT SHIFT — r8, cl (hash avalanche step)

`[ 47] 0x1411753a6: xor r8, r9`
> XOR MIX — r8, r9 (hash avalanche step)

`[ 48] 0x1411753a9: imul r8, rdi`
> MULTIPLY — r8, rdi (hash mixing step; produces avalanche)

`[ 49] 0x1411753ad: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 50] 0x1411753b0: movabs rdi, 0x1cffda722c51716e`
> LOAD 64-bit constant 0x1cffda722c51716e into rdi


## Chain 89: `0x1403fce0b` (seed=0xe4b98c9eac103da8)

`[  1] 0x141bc8568: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141bc856c: movabs rcx, 0x25b7fbb304a9e269`
> LOAD 64-bit constant 0x25b7fbb304a9e269 into rcx (K1 — VIP advancement constant)

`[  3] 0x141bc8576: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141bc8579: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141bc857d: movabs rdx, 0x9e57629e678ee7c3`
> LOAD 64-bit constant 0x9e57629e678ee7c3 into rdx (K2 — operand mixing constant)

`[  6] 0x141bc8587: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141bc858a: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141bc8592: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141bc859a: movabs rax, 0xf58e77ae4f822eb0`
> LOAD 64-bit constant 0xf58e77ae4f822eb0 into rax (K3 — next-handler jump delta)

`[ 10] 0x141bc85a4: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141bc85a7: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf58e77ae4f822eb0 (handler transition)

`[ 12] 0x1403c8c84: jmp 0x140c80c8c`
> JMP — 0x140c80c8c

`[ 13] 0x140c80c8c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140c80c8d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140c80c90: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x140c80c97: mov rsi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rsi

`[ 17] 0x140c80c9f: mov rdi, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdi

`[ 18] 0x140c80ca7: movabs rax, 0x7b504f8d69eb16d4`
> LOAD 64-bit constant 0x7b504f8d69eb16d4 into rax

`[ 19] 0x140c80cb1: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 20] 0x140c80cb3: cmp rdi, rax`
> COMPARE — rdi, rax (condition flag setup)

`[ 21] 0x140c80cb6: setb dl`
> SET FLAG BYTE — dl

`[ 22] 0x140c80cb9: mov qword ptr [rbp - 0xd8], rdx`
> MOV — qword ptr [rbp - 0xd8], rdx

`[ 23] 0x140c80cc0: movabs rax, 0x7b504f8d69eb16d3`
> LOAD 64-bit constant 0x7b504f8d69eb16d3 into rax

`[ 24] 0x140c80cca: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 25] 0x140c80ccc: cmp rdi, rax`
> COMPARE — rdi, rax (condition flag setup)

`[ 26] 0x140c80ccf: seta dl`
> SET FLAG BYTE — dl

`[ 27] 0x140c80cd2: mov r8, rdx`
> MOV — r8, rdx

`[ 28] 0x140c80cd5: mov qword ptr [rbp - 0x38], rdx`
> MOV — qword ptr [rbp - 0x38], rdx

`[ 29] 0x140c80cd9: mov r11, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r11

`[ 30] 0x140c80ce1: movabs rax, 0xd402533fe67e382a`
> LOAD 64-bit constant 0xd402533fe67e382a into rax

`[ 31] 0x140c80ceb: xor rax, rdi`
> XOR MIX — rax, rdi (hash avalanche step)

`[ 32] 0x140c80cee: lea rdx, [rbp - 0x50]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0x50]

`[ 33] 0x140c80cf2: mov qword ptr [rbp - 0xd0], rsi`
> MOV — qword ptr [rbp - 0xd0], rsi

`[ 34] 0x140c80cf9: mov rcx, rsi`
> MOV — rcx, rsi

`[ 35] 0x140c80cfc: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 36] 0x140c80cff: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 37] 0x140c80d02: movabs rax, 0xa8ed43fd0a1ee2c7`
> LOAD 64-bit constant 0xa8ed43fd0a1ee2c7 into rax

`[ 38] 0x140c80d0c: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 39] 0x140c80d0f: imul rax, r8`
> MULTIPLY — rax, r8 (hash mixing step; produces avalanche)

`[ 40] 0x140c80d13: mov rcx, rax`
> MOV — rcx, rax

`[ 41] 0x140c80d16: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 42] 0x140c80d1a: movabs rax, 0x841c87e13fa44ab1`
> LOAD 64-bit constant 0x841c87e13fa44ab1 into rax

`[ 43] 0x140c80d24: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 44] 0x140c80d27: cmp rdi, rax`
> COMPARE — rdi, rax (condition flag setup)

`[ 45] 0x140c80d2a: seta r10b`
> SET FLAG BYTE — r10b

`[ 46] 0x140c80d2e: movabs rax, 0x3bdce651ffcb41f4`
> LOAD 64-bit constant 0x3bdce651ffcb41f4 into rax

`[ 47] 0x140c80d38: lea r8, [rax + 1]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rax + 1]

`[ 48] 0x140c80d3c: imul r8, rsi`
> MULTIPLY — r8, rsi (hash mixing step; produces avalanche)

`[ 49] 0x140c80d40: sub r8, rdx`
> SUBTRACT — r8, rdx

`[ 50] 0x140c80d43: movabs rax, 0x5b82c26da975296b`
> LOAD 64-bit constant 0x5b82c26da975296b into rax


## Chain 90: `0x1403997f2` (seed=0x81902398c70dd034)

`[  1] 0x140fef326: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140fef32a: movabs rcx, 0x12173249caa9e850`
> LOAD 64-bit constant 0x12173249caa9e850 into rcx (K1 — VIP advancement constant)

`[  3] 0x140fef334: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140fef337: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140fef33b: movabs rdx, 0xcdd0b1d70aa8e457`
> LOAD 64-bit constant 0xcdd0b1d70aa8e457 into rdx (K2 — operand mixing constant)

`[  6] 0x140fef345: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x140fef34d: movabs rdx, 0x9eecb167fe226853`
> LOAD 64-bit constant 0x9eecb167fe226853 into rdx (K2 — operand mixing constant)

`[  8] 0x140fef357: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x140fef35a: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x140fef362: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x140fef36a: movabs rax, 0x6c58aa1d6e820ae1`
> LOAD 64-bit constant 0x6c58aa1d6e820ae1 into rax (K3 — next-handler jump delta)

`[ 12] 0x140fef374: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x140fef377: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x6c58aa1d6e820ae1 (handler transition)

`[ 14] 0x1403a0128: jmp 0x1400b1e6c`
> JMP — 0x1400b1e6c

`[ 15] 0x1400b1e6c: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1400b1e6d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1400b1e70: sub rsp, 0xf8`
> SUBTRACT — rsp, 0xf8

`[ 18] 0x1400b1e77: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 19] 0x1400b1e7f: mov r15, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r15

`[ 20] 0x1400b1e87: mov rbx, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rbx

`[ 21] 0x1400b1e8f: mov r13, r12`
> MOV — r13, r12

`[ 22] 0x1400b1e92: movabs r8, 0xe3419ed355e87f59`
> LOAD 64-bit constant 0xe3419ed355e87f59 into r8

`[ 23] 0x1400b1e9c: xor r8, rbx`
> XOR MIX — r8, rbx (hash avalanche step)

`[ 24] 0x1400b1e9f: movabs rdi, 0xc33d4bd390d847d6`
> LOAD 64-bit constant 0xc33d4bd390d847d6 into rdi

`[ 25] 0x1400b1ea9: sub rdi, rdx`
> SUBTRACT — rdi, rdx

`[ 26] 0x1400b1eac: lea r14, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — r14, [rbp - 0xf0]

`[ 27] 0x1400b1eb3: add r14, rdi`
> ARITHMETIC ADD — r14, rdi (accumulator update)

`[ 28] 0x1400b1eb6: sub r14, r8`
> SUBTRACT — r14, r8

`[ 29] 0x1400b1eb9: movabs rsi, 0x3696232ad2baca51`
> LOAD 64-bit constant 0x3696232ad2baca51 into rsi

`[ 30] 0x1400b1ec3: mov r9, r15`
> MOV — r9, r15

`[ 31] 0x1400b1ec6: xor r9, rsi`
> XOR MIX — r9, rsi (hash avalanche step)

`[ 32] 0x1400b1ec9: imul r9, rsi`
> MULTIPLY — r9, rsi (hash mixing step; produces avalanche)

`[ 33] 0x1400b1ecd: mov rcx, r9`
> MOV — rcx, r9

`[ 34] 0x1400b1ed0: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 35] 0x1400b1ed4: mov rax, r9`
> MOV — rax, r9

`[ 36] 0x1400b1ed7: shr rax, 0x20`
> BIT SHIFT — rax, 0x20 (hash avalanche step)

`[ 37] 0x1400b1edb: shr rax, cl`
> BIT SHIFT — rax, cl (hash avalanche step)

`[ 38] 0x1400b1ede: xor rax, r9`
> XOR MIX — rax, r9 (hash avalanche step)

`[ 39] 0x1400b1ee1: movabs r9, 0x925633a8eee51293`
> LOAD 64-bit constant 0x925633a8eee51293 into r9

`[ 40] 0x1400b1eeb: mov r10, r15`
> MOV — r10, r15

`[ 41] 0x1400b1eee: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)

`[ 42] 0x1400b1ef1: imul r10, r9`
> MULTIPLY — r10, r9 (hash mixing step; produces avalanche)

`[ 43] 0x1400b1ef5: mov rcx, r10`
> MOV — rcx, r10

`[ 44] 0x1400b1ef8: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 45] 0x1400b1efc: mov r11, r10`
> MOV — r11, r10

`[ 46] 0x1400b1eff: shr r11, 0x20`
> BIT SHIFT — r11, 0x20 (hash avalanche step)

`[ 47] 0x1400b1f03: shr r11, cl`
> BIT SHIFT — r11, cl (hash avalanche step)

`[ 48] 0x1400b1f06: imul rax, rsi`
> MULTIPLY — rax, rsi (hash mixing step; produces avalanche)

`[ 49] 0x1400b1f0a: xor r11, r10`
> XOR MIX — r11, r10 (hash avalanche step)

`[ 50] 0x1400b1f0d: imul r11, r9`
> MULTIPLY — r11, r9 (hash mixing step; produces avalanche)


## Chain 91: `0x14047aeb0` (seed=0xb3d29aacb9416d2a)

`[  1] 0x1417101fb: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1417101ff: movabs rcx, 0xeca842e74898b110`
> LOAD 64-bit constant 0xeca842e74898b110 into rcx (K1 — VIP advancement constant)

`[  3] 0x141710209: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14171020c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141710210: movabs rdx, 0x2fa4939ee2ff2b7d`
> LOAD 64-bit constant 0x2fa4939ee2ff2b7d into rdx (K2 — operand mixing constant)

`[  6] 0x14171021a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14171021d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141710225: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14171022d: movabs rax, 0x5f85226bfe64987c`
> LOAD 64-bit constant 0x5f85226bfe64987c into rax (K3 — next-handler jump delta)

`[ 10] 0x141710237: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14171023a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x5f85226bfe64987c (handler transition)

`[ 12] 0x1403ef479: jmp 0x141183dd1`
> JMP — 0x141183dd1

`[ 13] 0x141183dd1: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141183dd2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141183dd5: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x141183ddc: mov rcx, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rcx

`[ 17] 0x141183de4: mov r15, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r15

`[ 18] 0x141183dec: mov r14, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r14

`[ 19] 0x141183df4: movabs rdx, 0x304610ba5e21faed`
> LOAD 64-bit constant 0x304610ba5e21faed into rdx

`[ 20] 0x141183dfe: xor rdx, r14`
> XOR MIX — rdx, r14 (hash avalanche step)

`[ 21] 0x141183e01: movabs rax, 0xb43c2efedea1df2`
> LOAD 64-bit constant 0xb43c2efedea1df2 into rax

`[ 22] 0x141183e0b: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 23] 0x141183e0e: imul edx, r15d, 0x5353dbfb`
> MULTIPLY — edx, r15d, 0x5353dbfb (hash mixing step; produces avalanche)

`[ 24] 0x141183e15: movzx edx, dl`
> MOVZX — edx, dl

`[ 25] 0x141183e18: mov qword ptr [rbp - 0xb8], rdx`
> MOV — qword ptr [rbp - 0xb8], rdx

`[ 26] 0x141183e1f: imul rax, rdx`
> MULTIPLY — rax, rdx (hash mixing step; produces avalanche)

`[ 27] 0x141183e23: mov esi, 0x7fffff`
> MOV — esi, 0x7fffff

`[ 28] 0x141183e28: mov r9d, eax`
> MOV — r9d, eax

`[ 29] 0x141183e2b: and r9d, esi`
> BITWISE AND — r9d, esi

`[ 30] 0x141183e2e: lea r11d, [rcx + rax]`
> COMPUTE EFFECTIVE ADDRESS — r11d, [rcx + rax]

`[ 31] 0x141183e32: and r11d, esi`
> BITWISE AND — r11d, esi

`[ 32] 0x141183e35: lea edx, [rax + rcx]`
> COMPUTE EFFECTIVE ADDRESS — edx, [rax + rcx]

`[ 33] 0x141183e38: add edx, 0x14`
> ARITHMETIC ADD — edx, 0x14 (accumulator update)

`[ 34] 0x141183e3b: and edx, esi`
> BITWISE AND — edx, esi

`[ 35] 0x141183e3d: mov r8, rcx`
> MOV — r8, rcx

`[ 36] 0x141183e40: shr r8, 0x17`
> BIT SHIFT — r8, 0x17 (hash avalanche step)

`[ 37] 0x141183e44: mov rdi, rax`
> MOV — rdi, rax

`[ 38] 0x141183e47: shr rdi, 0x17`
> BIT SHIFT — rdi, 0x17 (hash avalanche step)

`[ 39] 0x141183e4b: mov r10d, edi`
> MOV — r10d, edi

`[ 40] 0x141183e4e: and r10d, esi`
> BITWISE AND — r10d, esi

`[ 41] 0x141183e51: xor ebx, ebx`
> XOR MIX — ebx, ebx (hash avalanche step)

`[ 42] 0x141183e53: cmp r9d, r11d`
> COMPARE — r9d, r11d (condition flag setup)

`[ 43] 0x141183e56: seta bl`
> SET FLAG BYTE — bl

`[ 44] 0x141183e59: add r8d, ebx`
> ARITHMETIC ADD — r8d, ebx (accumulator update)

`[ 45] 0x141183e5c: add edi, r8d`
> ARITHMETIC ADD — edi, r8d (accumulator update)

`[ 46] 0x141183e5f: and esi, edi`
> BITWISE AND — esi, edi

`[ 47] 0x141183e61: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 48] 0x141183e64: cmp edx, 0x14`
> COMPARE — edx, 0x14 (condition flag setup)

`[ 49] 0x141183e67: setb r9b`
> SET FLAG BYTE — r9b

`[ 50] 0x141183e6b: add edi, r9d`
> ARITHMETIC ADD — edi, r9d (accumulator update)


## Chain 92: `0x1403b6a83` (seed=0x22837dccc6608a4b)

`[  1] 0x1426f915c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1426f9160: movabs rcx, 0x7c153accdfa44348`
> LOAD 64-bit constant 0x7c153accdfa44348 into rcx (K1 — VIP advancement constant)

`[  3] 0x1426f916a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1426f916d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1426f9171: movabs rdx, 0x395418bcf4289587`
> LOAD 64-bit constant 0x395418bcf4289587 into rdx (K2 — operand mixing constant)

`[  6] 0x1426f917b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1426f9183: movabs rdx, 0xb2f64b0c734acd04`
> LOAD 64-bit constant 0xb2f64b0c734acd04 into rdx (K2 — operand mixing constant)

`[  8] 0x1426f918d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1426f9190: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1426f9198: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1426f91a0: movabs rax, 0x616747665a3855dc`
> LOAD 64-bit constant 0x616747665a3855dc into rax (K3 — next-handler jump delta)

`[ 12] 0x1426f91aa: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1426f91ad: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x616747665a3855dc (handler transition)

`[ 14] 0x1403d6132: jmp 0x140e366de`
> JMP — 0x140e366de

`[ 15] 0x140e366de: push rbp`
> PUSH to stack — rbp

`[ 16] 0x140e366df: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x140e366e2: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 18] 0x140e366e9: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 19] 0x140e366f1: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 20] 0x140e366f9: mov rax, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into rax

`[ 21] 0x140e36701: mov rsi, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rsi

`[ 22] 0x140e36709: mov qword ptr [rbp - 0x28], rsi`
> MOV — qword ptr [rbp - 0x28], rsi

`[ 23] 0x140e3670d: movabs rdx, 0xc73adfabab6dc7dd`
> LOAD 64-bit constant 0xc73adfabab6dc7dd into rdx

`[ 24] 0x140e36717: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 25] 0x140e36719: cmp rsi, rdx`
> COMPARE — rsi, rdx (condition flag setup)

`[ 26] 0x140e3671c: seta dil`
> SET FLAG BYTE — dil

`[ 27] 0x140e36720: mov qword ptr [rbp - 0x40], rdi`
> MOV — qword ptr [rbp - 0x40], rdi

`[ 28] 0x140e36724: movabs rdx, 0xad8ee28bf3bd4cdd`
> LOAD 64-bit constant 0xad8ee28bf3bd4cdd into rdx

`[ 29] 0x140e3672e: xor rdx, rsi`
> XOR MIX — rdx, rsi (hash avalanche step)

`[ 30] 0x140e36731: lea rsi, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xb8]

`[ 31] 0x140e36738: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 32] 0x140e3673b: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 33] 0x140e3673e: movabs rdx, 0x8708d5ad35e9e476`
> LOAD 64-bit constant 0x8708d5ad35e9e476 into rdx

`[ 34] 0x140e36748: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 35] 0x140e3674b: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 36] 0x140e3674f: mov esi, 0x3ffffff`
> MOV — esi, 0x3ffffff

`[ 37] 0x140e36754: mov rdi, rax`
> MOV — rdi, rax

`[ 38] 0x140e36757: and rdi, rsi`
> BITWISE AND — rdi, rsi

`[ 39] 0x140e3675a: mov rcx, r8`
> MOV — rcx, r8

`[ 40] 0x140e3675d: and rcx, rsi`
> BITWISE AND — rcx, rsi

`[ 41] 0x140e36760: mov rdx, rax`
> MOV — rdx, rax

`[ 42] 0x140e36763: shr rdx, 0x1a`
> BIT SHIFT — rdx, 0x1a (hash avalanche step)

`[ 43] 0x140e36767: and rdx, rsi`
> BITWISE AND — rdx, rsi

`[ 44] 0x140e3676a: mov r10, r8`
> MOV — r10, r8

`[ 45] 0x140e3676d: mov r13, r8`
> MOV — r13, r8

`[ 46] 0x140e36770: mov qword ptr [rbp - 0x20], r8`
> MOV — qword ptr [rbp - 0x20], r8

`[ 47] 0x140e36774: shr r10, 0x1a`
> BIT SHIFT — r10, 0x1a (hash avalanche step)

`[ 48] 0x140e36778: and r10, rsi`
> BITWISE AND — r10, rsi

`[ 49] 0x140e3677b: mov rsi, rdi`
> MOV — rsi, rdi

`[ 50] 0x140e3677e: shr r13, 0x34`
> BIT SHIFT — r13, 0x34 (hash avalanche step)


## Chain 93: `0x1403bfe2b` (seed=0xa0ff885f2b761fde)

`[  1] 0x1402181e8: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1402181ec: movabs rcx, 0x147030d0828fda1`
> LOAD 64-bit constant 0x147030d0828fda1 into rcx (K1 — VIP advancement constant)

`[  3] 0x1402181f6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1402181f9: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1402181fd: movabs rdx, 0x4a9ae1be2b1fcf73`
> LOAD 64-bit constant 0x4a9ae1be2b1fcf73 into rdx (K2 — operand mixing constant)

`[  6] 0x140218207: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14021820f: movabs rdx, 0x5230ad172c0b3921`
> LOAD 64-bit constant 0x5230ad172c0b3921 into rdx (K2 — operand mixing constant)

`[  8] 0x140218219: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14021821c: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x140218224: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14021822c: movabs rax, 0x5db97493cc9f6e8c`
> LOAD 64-bit constant 0x5db97493cc9f6e8c into rax (K3 — next-handler jump delta)

`[ 12] 0x140218236: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x140218239: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x5db97493cc9f6e8c (handler transition)

`[ 14] 0x1403ec9ce: jmp 0x14113a38b`
> JMP — 0x14113a38b

`[ 15] 0x14113a38b: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14113a38c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14113a38f: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 18] 0x14113a396: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 19] 0x14113a39e: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 20] 0x14113a3a6: mov r13, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r13

`[ 21] 0x14113a3ae: movabs rbx, 0xdbbaf90e96ba6776`
> LOAD 64-bit constant 0xdbbaf90e96ba6776 into rbx

`[ 22] 0x14113a3b8: xor rbx, r13`
> XOR MIX — rbx, r13 (hash avalanche step)

`[ 23] 0x14113a3bb: movabs rcx, 0x6edbecf8e8cb15d2`
> LOAD 64-bit constant 0x6edbecf8e8cb15d2 into rcx

`[ 24] 0x14113a3c5: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 25] 0x14113a3c8: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 26] 0x14113a3cc: movabs rcx, 0x6edbecf8e8cb15d1`
> LOAD 64-bit constant 0x6edbecf8e8cb15d1 into rcx

`[ 27] 0x14113a3d6: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 28] 0x14113a3d8: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 29] 0x14113a3db: seta dl`
> SET FLAG BYTE — dl

`[ 30] 0x14113a3de: mov rsi, rdx`
> MOV — rsi, rdx

`[ 31] 0x14113a3e1: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 32] 0x14113a3e5: mov r9, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into r9

`[ 33] 0x14113a3ed: lea rcx, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb0]

`[ 34] 0x14113a3f4: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 35] 0x14113a3f7: sub rcx, rbx`
> SUBTRACT — rcx, rbx

`[ 36] 0x14113a3fa: movabs rdx, 0xf69a2a07aea26c01`
> LOAD 64-bit constant 0xf69a2a07aea26c01 into rdx

`[ 37] 0x14113a404: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 38] 0x14113a407: imul rdx, rsi`
> MULTIPLY — rdx, rsi (hash mixing step; produces avalanche)

`[ 39] 0x14113a40b: movabs rcx, 0xc75e591d7b11e0d3`
> LOAD 64-bit constant 0xc75e591d7b11e0d3 into rcx

`[ 40] 0x14113a415: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 41] 0x14113a417: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 42] 0x14113a41a: seta sil`
> SET FLAG BYTE — sil

`[ 43] 0x14113a41e: mov r8, rsi`
> MOV — r8, rsi

`[ 44] 0x14113a421: movabs rcx, 0x94db1f30f0336673`
> LOAD 64-bit constant 0x94db1f30f0336673 into rcx

`[ 45] 0x14113a42b: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 46] 0x14113a42e: sub rcx, rbx`
> SUBTRACT — rcx, rbx

`[ 47] 0x14113a431: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 48] 0x14113a434: movabs rsi, 0x8eaeffc106f02d7d`
> LOAD 64-bit constant 0x8eaeffc106f02d7d into rsi

`[ 49] 0x14113a43e: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 50] 0x14113a441: imul rsi, r8`
> MULTIPLY — rsi, r8 (hash mixing step; produces avalanche)


## Chain 94: `0x1403a0631` (seed=0x34a39d07fa737a9e)

`[  1] 0x14000ba69: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14000ba6d: movabs rcx, 0xfc1657a726460b34`
> LOAD 64-bit constant 0xfc1657a726460b34 into rcx (K1 — VIP advancement constant)

`[  3] 0x14000ba77: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14000ba7a: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14000ba7e: movabs rdx, 0xfbffb8c8ccf6eb8f`
> LOAD 64-bit constant 0xfbffb8c8ccf6eb8f into rdx (K2 — operand mixing constant)

`[  6] 0x14000ba88: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14000ba8b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14000ba93: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14000ba9b: movabs rax, 0xcf460b50df86d0f9`
> LOAD 64-bit constant 0xcf460b50df86d0f9 into rax (K3 — next-handler jump delta)

`[ 10] 0x14000baa5: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14000baa8: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xcf460b50df86d0f9 (handler transition)

`[ 12] 0x14040948e: jmp 0x141512f7e`
> JMP — 0x141512f7e

`[ 13] 0x141512f7e: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141512f7f: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141512f82: sub rsp, 0x100`
> SUBTRACT — rsp, 0x100

`[ 16] 0x141512f89: mov rsi, qword ptr [r12 + 8]`
> MOV — rsi, qword ptr [r12 + 8]

`[ 17] 0x141512f8e: mov rdx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rdx

`[ 18] 0x141512f93: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 19] 0x141512f97: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 20] 0x141512f9f: movabs rax, 0xc70afd5e7bf5ff3e`
> LOAD 64-bit constant 0xc70afd5e7bf5ff3e into rax

`[ 21] 0x141512fa9: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 22] 0x141512fac: setb byte ptr [rbp - 2]`
> SET FLAG BYTE — byte ptr [rbp - 2]

`[ 23] 0x141512fb0: movabs rax, 0x55568a622b0ac4d8`
> LOAD 64-bit constant 0x55568a622b0ac4d8 into rax

`[ 24] 0x141512fba: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 25] 0x141512fbc: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 26] 0x141512fbf: setb cl`
> SET FLAG BYTE — cl

`[ 27] 0x141512fc2: mov qword ptr [rbp - 0x50], rcx`
> MOV — qword ptr [rbp - 0x50], rcx

`[ 28] 0x141512fc6: movabs rax, 0xc70afd5e7bf5ff3d`
> LOAD 64-bit constant 0xc70afd5e7bf5ff3d into rax

`[ 29] 0x141512fd0: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 30] 0x141512fd2: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 31] 0x141512fd5: seta cl`
> SET FLAG BYTE — cl

`[ 32] 0x141512fd8: mov qword ptr [rbp - 0x18], rcx`
> MOV — qword ptr [rbp - 0x18], rcx

`[ 33] 0x141512fdc: movabs rax, 0xba25e9db39ae0adf`
> LOAD 64-bit constant 0xba25e9db39ae0adf into rax

`[ 34] 0x141512fe6: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 35] 0x141512fe9: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 36] 0x141512fec: seta r9b`
> SET FLAG BYTE — r9b

`[ 37] 0x141512ff0: movabs rax, 0x55568a622b0ac4d7`
> LOAD 64-bit constant 0x55568a622b0ac4d7 into rax

`[ 38] 0x141512ffa: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 39] 0x141512ffd: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 40] 0x141513000: seta r14b`
> SET FLAG BYTE — r14b

`[ 41] 0x141513004: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 42] 0x14151300c: mov qword ptr [rbp - 0x20], rcx`
> MOV — qword ptr [rbp - 0x20], rcx

`[ 43] 0x141513010: movabs rax, 0x4f151d9e34da7a1f`
> LOAD 64-bit constant 0x4f151d9e34da7a1f into rax

`[ 44] 0x14151301a: xor rax, r15`
> XOR MIX — rax, r15 (hash avalanche step)

`[ 45] 0x14151301d: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 46] 0x141513020: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 47] 0x141513023: movabs r13, 0xd194a3913e83fcbc`
> LOAD 64-bit constant 0xd194a3913e83fcbc into r13

`[ 48] 0x14151302d: add r13, rcx`
> ARITHMETIC ADD — r13, rcx (accumulator update)

`[ 49] 0x141513030: movabs r8, 0x3b94568948928c51`
> LOAD 64-bit constant 0x3b94568948928c51 into r8

`[ 50] 0x14151303a: mov rax, rsi`
> MOV — rax, rsi


## Chain 95: `0x14042d833` (seed=0xcb78cfc4c247ecd2)

`[  1] 0x14283221b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14283221f: movabs rcx, 0x969d1aadc6872b4f`
> LOAD 64-bit constant 0x969d1aadc6872b4f into rcx (K1 — VIP advancement constant)

`[  3] 0x142832229: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14283222c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142832230: movabs rdx, 0xa13d9e3691a823d9`
> LOAD 64-bit constant 0xa13d9e3691a823d9 into rdx (K2 — operand mixing constant)

`[  6] 0x14283223a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14283223d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142832245: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14283224d: movabs rax, 0x9dea158d7775b1b1`
> LOAD 64-bit constant 0x9dea158d7775b1b1 into rax (K3 — next-handler jump delta)

`[ 10] 0x142832257: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14283225a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9dea158d7775b1b1 (handler transition)

`[ 12] 0x140450795: jmp 0x14207e686`
> JMP — 0x14207e686

`[ 13] 0x14207e686: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14207e687: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14207e68a: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x14207e691: mov r10, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r10

`[ 17] 0x14207e699: mov r14, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r14

`[ 18] 0x14207e6a1: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 19] 0x14207e6a9: movabs r9, 0x2cf65dd5aa0181ac`
> LOAD 64-bit constant 0x2cf65dd5aa0181ac into r9

`[ 20] 0x14207e6b3: xor r9, r15`
> XOR MIX — r9, r15 (hash avalanche step)

`[ 21] 0x14207e6b6: lea rcx, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc0]

`[ 22] 0x14207e6bd: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 23] 0x14207e6c0: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 24] 0x14207e6c4: mov qword ptr [rbp - 0x20], r10`
> MOV — qword ptr [rbp - 0x20], r10

`[ 25] 0x14207e6c8: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 26] 0x14207e6cb: movabs rdi, 0x4040302ef9f190cf`
> LOAD 64-bit constant 0x4040302ef9f190cf into rdi

`[ 27] 0x14207e6d5: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 28] 0x14207e6d8: movabs rcx, 0xa9e763770b47c9fe`
> LOAD 64-bit constant 0xa9e763770b47c9fe into rcx

`[ 29] 0x14207e6e2: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 30] 0x14207e6e5: setb byte ptr [rbp - 0x30]`
> SET FLAG BYTE — byte ptr [rbp - 0x30]

`[ 31] 0x14207e6e9: movabs rcx, 0xa9e763770b47c9fd`
> LOAD 64-bit constant 0xa9e763770b47c9fd into rcx

`[ 32] 0x14207e6f3: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 33] 0x14207e6f5: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 34] 0x14207e6f8: seta al`
> SET FLAG BYTE — al

`[ 35] 0x14207e6fb: mov dword ptr [rbp - 0x14], eax`
> MOV — dword ptr [rbp - 0x14], eax

`[ 36] 0x14207e6fe: movabs rcx, 0x5ca76f5161901967`
> LOAD 64-bit constant 0x5ca76f5161901967 into rcx

`[ 37] 0x14207e708: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 38] 0x14207e70b: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 39] 0x14207e70e: seta r8b`
> SET FLAG BYTE — r8b

`[ 40] 0x14207e712: mov dword ptr [rbp - 0x10], r8d`
> MOV — dword ptr [rbp - 0x10], r8d

`[ 41] 0x14207e716: movabs rcx, 0x5ca76f5161901968`
> LOAD 64-bit constant 0x5ca76f5161901968 into rcx

`[ 42] 0x14207e720: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 43] 0x14207e723: setb cl`
> SET FLAG BYTE — cl

`[ 44] 0x14207e726: mov byte ptr [rbp - 1], cl`
> MOV — byte ptr [rbp - 1], cl

`[ 45] 0x14207e729: or cl, al`
> BITWISE OR — cl, al

`[ 46] 0x14207e72b: movzx eax, cl`
> MOVZX — eax, cl

`[ 47] 0x14207e72e: mov qword ptr [rbp - 0x38], rax`
> MOV — qword ptr [rbp - 0x38], rax

`[ 48] 0x14207e732: imul rdi, rax`
> MULTIPLY — rdi, rax (hash mixing step; produces avalanche)

`[ 49] 0x14207e736: add r9, r10`
> ARITHMETIC ADD — r9, r10 (accumulator update)

`[ 50] 0x14207e739: add r9, rdi`
> ARITHMETIC ADD — r9, rdi (accumulator update)


## Chain 96: `0x1403a6cb8` (seed=0x78ce2c237b8c0c0e)

`[  1] 0x14137d22d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14137d231: movabs rcx, 0xdf852ec9da5dea69`
> LOAD 64-bit constant 0xdf852ec9da5dea69 into rcx (K1 — VIP advancement constant)

`[  3] 0x14137d23b: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14137d23e: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14137d242: movabs rdx, 0x629e2cf9fd2bde54`
> LOAD 64-bit constant 0x629e2cf9fd2bde54 into rdx (K2 — operand mixing constant)

`[  6] 0x14137d24c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14137d254: movabs rdx, 0xf2ad002e8412ca01`
> LOAD 64-bit constant 0xf2ad002e8412ca01 into rdx (K2 — operand mixing constant)

`[  8] 0x14137d25e: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14137d261: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14137d269: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14137d271: movabs rax, 0xa7aca512aa5af3e4`
> LOAD 64-bit constant 0xa7aca512aa5af3e4 into rax (K3 — next-handler jump delta)

`[ 12] 0x14137d27b: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x14137d27e: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa7aca512aa5af3e4 (handler transition)

`[ 14] 0x14045281e: jmp 0x1420d2955`
> JMP — 0x1420d2955

`[ 15] 0x1420d2955: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1420d2956: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1420d2959: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 18] 0x1420d2960: mov r10, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r10

`[ 19] 0x1420d2968: mov r9, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r9

`[ 20] 0x1420d2970: movabs r8, 0x53e9de6b5ed5cffb`
> LOAD 64-bit constant 0x53e9de6b5ed5cffb into r8

`[ 21] 0x1420d297a: xor r8, r9`
> XOR MIX — r8, r9 (hash avalanche step)

`[ 22] 0x1420d297d: movabs rax, 0x762313f65a73e91a`
> LOAD 64-bit constant 0x762313f65a73e91a into rax

`[ 23] 0x1420d2987: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 24] 0x1420d298a: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 25] 0x1420d298e: movabs rax, 0x762313f65a73e919`
> LOAD 64-bit constant 0x762313f65a73e919 into rax

`[ 26] 0x1420d2998: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 27] 0x1420d299a: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 28] 0x1420d299d: mov qword ptr [rbp - 0x38], r9`
> MOV — qword ptr [rbp - 0x38], r9

`[ 29] 0x1420d29a1: seta dl`
> SET FLAG BYTE — dl

`[ 30] 0x1420d29a4: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 31] 0x1420d29a8: lea rax, [rbp - 0x40]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x40]

`[ 32] 0x1420d29ac: sub rax, r10`
> SUBTRACT — rax, r10

`[ 33] 0x1420d29af: mov qword ptr [rbp - 0x18], r10`
> MOV — qword ptr [rbp - 0x18], r10

`[ 34] 0x1420d29b3: sub rax, r8`
> SUBTRACT — rax, r8

`[ 35] 0x1420d29b6: movabs rcx, 0x3892f23aa14b19ec`
> LOAD 64-bit constant 0x3892f23aa14b19ec into rcx

`[ 36] 0x1420d29c0: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 37] 0x1420d29c3: imul rcx, rdx`
> MULTIPLY — rcx, rdx (hash mixing step; produces avalanche)

`[ 38] 0x1420d29c7: movabs rax, 0xb624c0227348be17`
> LOAD 64-bit constant 0xb624c0227348be17 into rax

`[ 39] 0x1420d29d1: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 40] 0x1420d29d3: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 41] 0x1420d29d6: seta dl`
> SET FLAG BYTE — dl

`[ 42] 0x1420d29d9: mov rdi, rdx`
> MOV — rdi, rdx

`[ 43] 0x1420d29dc: mov qword ptr [rbp - 0x60], rdx`
> MOV — qword ptr [rbp - 0x60], rdx

`[ 44] 0x1420d29e0: mov r15, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r15

`[ 45] 0x1420d29e8: movabs rax, 0x9e9ed71cf35898c7`
> LOAD 64-bit constant 0x9e9ed71cf35898c7 into rax

`[ 46] 0x1420d29f2: xor rax, r9`
> XOR MIX — rax, r9 (hash avalanche step)

`[ 47] 0x1420d29f5: sub rax, r8`
> SUBTRACT — rax, r8

`[ 48] 0x1420d29f8: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 49] 0x1420d29fb: movabs rdx, 0xbc3e43124c96379e`
> LOAD 64-bit constant 0xbc3e43124c96379e into rdx

`[ 50] 0x1420d2a05: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)


## Chain 97: `0x1403c20ae` (seed=0x602b6d09b6902e69)

`[  1] 0x141855e86: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141855e8a: movabs rcx, 0x754d8af830dc6cf2`
> LOAD 64-bit constant 0x754d8af830dc6cf2 into rcx (K1 — VIP advancement constant)

`[  3] 0x141855e94: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141855e97: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141855e9b: movabs rdx, 0x11b6ab310b3d180a`
> LOAD 64-bit constant 0x11b6ab310b3d180a into rdx (K2 — operand mixing constant)

`[  6] 0x141855ea5: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141855ea8: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141855eb0: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141855eb8: movabs rax, 0x2a8707fe18db07dd`
> LOAD 64-bit constant 0x2a8707fe18db07dd into rax (K3 — next-handler jump delta)

`[ 10] 0x141855ec2: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141855ec5: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x2a8707fe18db07dd (handler transition)

`[ 12] 0x14047e0fb: jmp 0x142734536`
> JMP — 0x142734536

`[ 13] 0x142734536: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142734537: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14273453a: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x142734541: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14047e0fb)

`[ 17] 0x142734545: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 18] 0x142734549: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x14273454e: mov qword ptr [rbp - 0x60], rax`
> MOV — qword ptr [rbp - 0x60], rax

`[ 20] 0x142734552: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x142734557: mov qword ptr [rbp - 0x20], rax`
> MOV — qword ptr [rbp - 0x20], rax

`[ 22] 0x14273455b: mov rax, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rax

`[ 23] 0x142734560: mov r9, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r9

`[ 24] 0x142734568: mov qword ptr [rbp - 0x88], r9`
> MOV — qword ptr [rbp - 0x88], r9

`[ 25] 0x14273456f: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 26] 0x142734577: movabs rcx, 0x73d86d3180ab370b`
> LOAD 64-bit constant 0x73d86d3180ab370b into rcx

`[ 27] 0x142734581: mov rdi, r12`
> MOV — rdi, r12

`[ 28] 0x142734584: xor r12d, r12d`
> XOR MIX — r12d, r12d (hash avalanche step)

`[ 29] 0x142734587: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 30] 0x14273458a: seta r12b`
> SET FLAG BYTE — r12b

`[ 31] 0x14273458e: mov r10, qword ptr [rdi + 0xa8]`
> MOV — r10, qword ptr [rdi + 0xa8]

`[ 32] 0x142734595: movabs rdx, 0xfe40fe85248df48a`
> LOAD 64-bit constant 0xfe40fe85248df48a into rdx

`[ 33] 0x14273459f: xor rdx, r8`
> XOR MIX — rdx, r8 (hash avalanche step)

`[ 34] 0x1427345a2: lea r13, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — r13, [rbp - 0xb0]

`[ 35] 0x1427345a9: mov rcx, r10`
> MOV — rcx, r10

`[ 36] 0x1427345ac: mov rbx, r10`
> MOV — rbx, r10

`[ 37] 0x1427345af: sub rcx, r13`
> SUBTRACT — rcx, r13

`[ 38] 0x1427345b2: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 39] 0x1427345b5: movabs rsi, 0xd7d94f32a7a1b54f`
> LOAD 64-bit constant 0xd7d94f32a7a1b54f into rsi

`[ 40] 0x1427345bf: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 41] 0x1427345c2: mov qword ptr [rbp - 0x50], rdi`
> MOV — qword ptr [rbp - 0x50], rdi

`[ 42] 0x1427345c6: mov r14, qword ptr [rdi + 0xc0]`
> MOV — r14, qword ptr [rdi + 0xc0]

`[ 43] 0x1427345cd: imul rsi, r12`
> MULTIPLY — rsi, r12 (hash mixing step; produces avalanche)

`[ 44] 0x1427345d1: mov rdx, qword ptr [rdi + 0xe8]`
> MOV — rdx, qword ptr [rdi + 0xe8]

`[ 45] 0x1427345d8: mov qword ptr [rbp - 0x90], rdx`
> MOV — qword ptr [rbp - 0x90], rdx

`[ 46] 0x1427345df: mov r11, qword ptr [rdi + 0xf0]`
> MOV — r11, qword ptr [rdi + 0xf0]

`[ 47] 0x1427345e6: mov rdx, qword ptr [rdi + 0x100]`
> MOV — rdx, qword ptr [rdi + 0x100]

`[ 48] 0x1427345ed: mov r10, qword ptr [rdi + 0x128]`
> MOV — r10, qword ptr [rdi + 0x128]

`[ 49] 0x1427345f4: mov qword ptr [rbp - 0x98], r10`
> MOV — qword ptr [rbp - 0x98], r10

`[ 50] 0x1427345fb: mov r10, qword ptr [rdi + 0x150]`
> MOV — r10, qword ptr [rdi + 0x150]


## Chain 98: `0x14038e312` (seed=0x59624c1fc1f3c511)

`[  1] 0x142752a14: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142752a18: movabs rcx, 0x5d6f102f284d1768`
> LOAD 64-bit constant 0x5d6f102f284d1768 into rcx (K1 — VIP advancement constant)

`[  3] 0x142752a22: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142752a25: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142752a29: movabs rdx, 0xaf45d0074aea49`
> LOAD 64-bit constant 0xaf45d0074aea49 into rdx (K2 — operand mixing constant)

`[  6] 0x142752a33: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x142752a3b: movabs rdx, 0xa0a5b87f3fbd980c`
> LOAD 64-bit constant 0xa0a5b87f3fbd980c into rdx (K2 — operand mixing constant)

`[  8] 0x142752a45: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x142752a48: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x142752a50: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x142752a58: movabs rax, 0x492ea3b115ffb1cd`
> LOAD 64-bit constant 0x492ea3b115ffb1cd into rax (K3 — next-handler jump delta)

`[ 12] 0x142752a62: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x142752a65: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x492ea3b115ffb1cd (handler transition)

`[ 14] 0x14040cc09: jmp 0x1415a618a`
> JMP — 0x1415a618a

`[ 15] 0x1415a618a: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1415a618b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1415a618e: sub rsp, 0x98`
> SUBTRACT — rsp, 0x98

`[ 18] 0x1415a6195: mov rdi, r12`
> MOV — rdi, r12

`[ 19] 0x1415a6198: mov rbx, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rbx

`[ 20] 0x1415a61a0: mov rcx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rcx

`[ 21] 0x1415a61a8: mov qword ptr [rbp - 0x88], rcx`
> MOV — qword ptr [rbp - 0x88], rcx

`[ 22] 0x1415a61af: mov r11, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r11

`[ 23] 0x1415a61b7: movabs rax, 0xe5090500b8ae936d`
> LOAD 64-bit constant 0xe5090500b8ae936d into rax

`[ 24] 0x1415a61c1: xor r12d, r12d`
> XOR MIX — r12d, r12d (hash avalanche step)

`[ 25] 0x1415a61c4: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 26] 0x1415a61c7: seta r12b`
> SET FLAG BYTE — r12b

`[ 27] 0x1415a61cb: movzx eax, cl`
> MOVZX — eax, cl

`[ 28] 0x1415a61ce: movabs rdx, 0xd3a88caa734d9b5d`
> LOAD 64-bit constant 0xd3a88caa734d9b5d into rdx

`[ 29] 0x1415a61d8: mov r8, rax`
> MOV — r8, rax

`[ 30] 0x1415a61db: mov rsi, rax`
> MOV — rsi, rax

`[ 31] 0x1415a61de: xor r8, rdx`
> XOR MIX — r8, rdx (hash avalanche step)

`[ 32] 0x1415a61e1: imul r8, rdx`
> MULTIPLY — r8, rdx (hash mixing step; produces avalanche)

`[ 33] 0x1415a61e5: mov rcx, r8`
> MOV — rcx, r8

`[ 34] 0x1415a61e8: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 35] 0x1415a61ec: mov rax, r8`
> MOV — rax, r8

`[ 36] 0x1415a61ef: shr rax, 0x20`
> BIT SHIFT — rax, 0x20 (hash avalanche step)

`[ 37] 0x1415a61f3: shr rax, cl`
> BIT SHIFT — rax, cl (hash avalanche step)

`[ 38] 0x1415a61f6: movabs r9, 0x8d15a296ab546367`
> LOAD 64-bit constant 0x8d15a296ab546367 into r9

`[ 39] 0x1415a6200: mov r10, rsi`
> MOV — r10, rsi

`[ 40] 0x1415a6203: mov r15, rsi`
> MOV — r15, rsi

`[ 41] 0x1415a6206: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)

`[ 42] 0x1415a6209: imul r10, r9`
> MULTIPLY — r10, r9 (hash mixing step; produces avalanche)

`[ 43] 0x1415a620d: mov rcx, r10`
> MOV — rcx, r10

`[ 44] 0x1415a6210: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 45] 0x1415a6214: mov r14, r10`
> MOV — r14, r10

`[ 46] 0x1415a6217: shr r14, 0x20`
> BIT SHIFT — r14, 0x20 (hash avalanche step)

`[ 47] 0x1415a621b: lea rsi, [rbp - 0x98]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x98]

`[ 48] 0x1415a6222: shr r14, cl`
> BIT SHIFT — r14, cl (hash avalanche step)

`[ 49] 0x1415a6225: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 50] 0x1415a6228: imul rax, rdx`
> MULTIPLY — rax, rdx (hash mixing step; produces avalanche)


## Chain 99: `0x1403bb082` (seed=0x555de234b1d15a78)

`[  1] 0x1428a026e: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1428a0272: movabs rcx, 0xf2f43eb439608bd2`
> LOAD 64-bit constant 0xf2f43eb439608bd2 into rcx (K1 — VIP advancement constant)

`[  3] 0x1428a027c: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1428a027f: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1428a0283: movabs rdx, 0xb3075b261530a570`
> LOAD 64-bit constant 0xb3075b261530a570 into rdx (K2 — operand mixing constant)

`[  6] 0x1428a028d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1428a0295: movabs rdx, 0x7810180f53693c8f`
> LOAD 64-bit constant 0x7810180f53693c8f into rdx (K2 — operand mixing constant)

`[  8] 0x1428a029f: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1428a02a2: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1428a02aa: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1428a02b2: movabs rax, 0xb7addf17150fd7bf`
> LOAD 64-bit constant 0xb7addf17150fd7bf into rax (K3 — next-handler jump delta)

`[ 12] 0x1428a02bc: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1428a02bf: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xb7addf17150fd7bf (handler transition)

`[ 14] 0x14041fbcc: jmp 0x14188dc1a`
> JMP — 0x14188dc1a

`[ 15] 0x14188dc1a: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14188dc1b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14188dc1e: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 18] 0x14188dc25: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 19] 0x14188dc2d: mov r13, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r13

`[ 20] 0x14188dc35: movabs rax, 0xeb20f5b5ac097036`
> LOAD 64-bit constant 0xeb20f5b5ac097036 into rax

`[ 21] 0x14188dc3f: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 22] 0x14188dc42: movabs rcx, 0xd99152b228495763`
> LOAD 64-bit constant 0xd99152b228495763 into rcx

`[ 23] 0x14188dc4c: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 24] 0x14188dc4f: seta bl`
> SET FLAG BYTE — bl

`[ 25] 0x14188dc52: mov byte ptr [rbp - 0x18], bl`
> MOV — byte ptr [rbp - 0x18], bl

`[ 26] 0x14188dc55: movabs rcx, 0x94e096606f0559bf`
> LOAD 64-bit constant 0x94e096606f0559bf into rcx

`[ 27] 0x14188dc5f: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 28] 0x14188dc62: seta byte ptr [rbp - 0x10]`
> SET FLAG BYTE — byte ptr [rbp - 0x10]

`[ 29] 0x14188dc66: movabs rcx, 0x94e096606f0559c0`
> LOAD 64-bit constant 0x94e096606f0559c0 into rcx

`[ 30] 0x14188dc70: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 31] 0x14188dc73: setb cl`
> SET FLAG BYTE — cl

`[ 32] 0x14188dc76: mov byte ptr [rbp - 1], cl`
> MOV — byte ptr [rbp - 1], cl

`[ 33] 0x14188dc79: or cl, bl`
> BITWISE OR — cl, bl

`[ 34] 0x14188dc7b: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 35] 0x14188dc7e: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 36] 0x14188dc86: lea rdx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xc8]

`[ 37] 0x14188dc8d: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 38] 0x14188dc90: movabs rdi, 0x264d0ff1a933e729`
> LOAD 64-bit constant 0x264d0ff1a933e729 into rdi

`[ 39] 0x14188dc9a: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 40] 0x14188dc9d: imul rdi, rcx`
> MULTIPLY — rdi, rcx (hash mixing step; produces avalanche)

`[ 41] 0x14188dca1: add rdi, rax`
> ARITHMETIC ADD — rdi, rax (accumulator update)

`[ 42] 0x14188dca4: mov qword ptr [rbp - 0x20], rdi`
> MOV — qword ptr [rbp - 0x20], rdi

`[ 43] 0x14188dca8: mov eax, 0xffffff`
> MOV — eax, 0xffffff

`[ 44] 0x14188dcad: mov r10, rsi`
> MOV — r10, rsi

`[ 45] 0x14188dcb0: and r10, rax`
> BITWISE AND — r10, rax

`[ 46] 0x14188dcb3: imul rcx, r10, 0xdc18f3`
> MULTIPLY — rcx, r10, 0xdc18f3 (hash mixing step; produces avalanche)

`[ 47] 0x14188dcba: mov r11, rsi`
> MOV — r11, rsi

`[ 48] 0x14188dcbd: mov r14, rsi`
> MOV — r14, rsi

`[ 49] 0x14188dcc0: mov qword ptr [rbp - 0xa0], rsi`
> MOV — qword ptr [rbp - 0xa0], rsi

`[ 50] 0x14188dcc7: shr r11, 0x18`
> BIT SHIFT — r11, 0x18 (hash avalanche step)


## Chain 100: `0x1403a701f` (seed=0x1f83bad0ecfdcd9c)

`[  1] 0x1400d54b1: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400d54b5: movabs rcx, 0x8d037f7478bc5fae`
> LOAD 64-bit constant 0x8d037f7478bc5fae into rcx (K1 — VIP advancement constant)

`[  3] 0x1400d54bf: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400d54c2: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400d54c6: movabs rdx, 0xa96c5a448f2b678b`
> LOAD 64-bit constant 0xa96c5a448f2b678b into rdx (K2 — operand mixing constant)

`[  6] 0x1400d54d0: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1400d54d3: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1400d54db: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1400d54e3: movabs rax, 0x5378c5ba9a8405bd`
> LOAD 64-bit constant 0x5378c5ba9a8405bd into rax (K3 — next-handler jump delta)

`[ 10] 0x1400d54ed: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1400d54f0: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x5378c5ba9a8405bd (handler transition)

`[ 12] 0x1403e70ca: jmp 0x141082d80`
> JMP — 0x141082d80

`[ 13] 0x141082d80: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141082d81: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141082d84: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x141082d8b: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 17] 0x141082d93: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 18] 0x141082d9b: movabs rcx, 0x352f5740d0bf83ac`
> LOAD 64-bit constant 0x352f5740d0bf83ac into rcx

`[ 19] 0x141082da5: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 20] 0x141082da8: setb byte ptr [rbp - 0x20]`
> SET FLAG BYTE — byte ptr [rbp - 0x20]

`[ 21] 0x141082dac: movabs rcx, 0x352f5740d0bf83ab`
> LOAD 64-bit constant 0x352f5740d0bf83ab into rcx

`[ 22] 0x141082db6: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 23] 0x141082db8: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 24] 0x141082dbb: seta sil`
> SET FLAG BYTE — sil

`[ 25] 0x141082dbf: mov qword ptr [rbp - 0x28], rsi`
> MOV — qword ptr [rbp - 0x28], rsi

`[ 26] 0x141082dc3: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 27] 0x141082dcb: lea rdi, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rdi, [rbp - 0xc0]

`[ 28] 0x141082dd2: sub rax, rdi`
> SUBTRACT — rax, rdi

`[ 29] 0x141082dd5: movabs rcx, 0xa7e0a09f00fc1539`
> LOAD 64-bit constant 0xa7e0a09f00fc1539 into rcx

`[ 30] 0x141082ddf: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 31] 0x141082de2: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 32] 0x141082de5: movabs rdx, 0xcab1e0aa9855dad8`
> LOAD 64-bit constant 0xcab1e0aa9855dad8 into rdx

`[ 33] 0x141082def: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 34] 0x141082df2: imul rdx, rsi`
> MULTIPLY — rdx, rsi (hash mixing step; produces avalanche)

`[ 35] 0x141082df6: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 36] 0x141082df9: mov qword ptr [rbp - 0xb8], rdi`
> MOV — qword ptr [rbp - 0xb8], rdi

`[ 37] 0x141082e00: movabs rcx, 0xc540aa315c53c78b`
> LOAD 64-bit constant 0xc540aa315c53c78b into rcx

`[ 38] 0x141082e0a: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 39] 0x141082e0c: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 40] 0x141082e0f: seta dil`
> SET FLAG BYTE — dil

`[ 41] 0x141082e13: mov r8, rdi`
> MOV — r8, rdi

`[ 42] 0x141082e16: mov qword ptr [rbp - 0x10], rdi`
> MOV — qword ptr [rbp - 0x10], rdi

`[ 43] 0x141082e1a: movabs rcx, 0x5a77f9021b795c8b`
> LOAD 64-bit constant 0x5a77f9021b795c8b into rcx

`[ 44] 0x141082e24: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 45] 0x141082e27: mov r10, r9`
> MOV — r10, r9

`[ 46] 0x141082e2a: mov qword ptr [rbp - 0x38], r9`
> MOV — qword ptr [rbp - 0x38], r9

`[ 47] 0x141082e2e: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 48] 0x141082e31: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 49] 0x141082e34: movabs rax, 0x6d7813e898af965c`
> LOAD 64-bit constant 0x6d7813e898af965c into rax

`[ 50] 0x141082e3e: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)


## Chain 101: `0x1403afd48` (seed=0x9ee3490bc8e7e67e)

`[  1] 0x1417be85c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1417be860: movabs rcx, 0xb47947bf67ee75`
> LOAD 64-bit constant 0xb47947bf67ee75 into rcx (K1 — VIP advancement constant)

`[  3] 0x1417be86a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1417be86d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1417be871: movabs rdx, 0x7efbb50ebd64c7b9`
> LOAD 64-bit constant 0x7efbb50ebd64c7b9 into rdx (K2 — operand mixing constant)

`[  6] 0x1417be87b: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1417be87e: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1417be886: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1417be88e: movabs rax, 0x60683dac77e998cf`
> LOAD 64-bit constant 0x60683dac77e998cf into rax (K3 — next-handler jump delta)

`[ 10] 0x1417be898: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1417be89b: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x60683dac77e998cf (handler transition)

`[ 12] 0x14039ab85: jmp 0x1400a992c`
> JMP — 0x1400a992c

`[ 13] 0x1400a992c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400a992d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400a9930: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x1400a9937: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x1400a993f: mov qword ptr [rbp - 0x18], r8`
> MOV — qword ptr [rbp - 0x18], r8

`[ 18] 0x1400a9943: mov r10, r12`
> MOV — r10, r12

`[ 19] 0x1400a9946: mov r12, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r12

`[ 20] 0x1400a994e: mov r14, qword ptr [r10 + 0x198]`
> MOV — r14, qword ptr [r10 + 0x198]

`[ 21] 0x1400a9955: movabs rsi, 0x509cc512f1fe55f1`
> LOAD 64-bit constant 0x509cc512f1fe55f1 into rsi

`[ 22] 0x1400a995f: xor rsi, r14`
> XOR MIX — rsi, r14 (hash avalanche step)

`[ 23] 0x1400a9962: movabs rax, 0xbd549fa64db093ca`
> LOAD 64-bit constant 0xbd549fa64db093ca into rax

`[ 24] 0x1400a996c: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 25] 0x1400a996f: setb al`
> SET FLAG BYTE — al

`[ 26] 0x1400a9972: movabs rcx, 0xbd549fa64db093c9`
> LOAD 64-bit constant 0xbd549fa64db093c9 into rcx

`[ 27] 0x1400a997c: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 28] 0x1400a997e: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 29] 0x1400a9981: seta dl`
> SET FLAG BYTE — dl

`[ 30] 0x1400a9984: movabs rcx, 0x6cff4a0e21415095`
> LOAD 64-bit constant 0x6cff4a0e21415095 into rcx

`[ 31] 0x1400a998e: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 32] 0x1400a9990: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 33] 0x1400a9993: seta dil`
> SET FLAG BYTE — dil

`[ 34] 0x1400a9997: mov r13, rdi`
> MOV — r13, rdi

`[ 35] 0x1400a999a: mov qword ptr [rbp - 0x10], rdi`
> MOV — qword ptr [rbp - 0x10], rdi

`[ 36] 0x1400a999e: movabs rcx, 0x6cff4a0e21415096`
> LOAD 64-bit constant 0x6cff4a0e21415096 into rcx

`[ 37] 0x1400a99a8: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 38] 0x1400a99ab: setb cl`
> SET FLAG BYTE — cl

`[ 39] 0x1400a99ae: or cl, dl`
> BITWISE OR — cl, dl

`[ 40] 0x1400a99b0: mov r11, rdx`
> MOV — r11, rdx

`[ 41] 0x1400a99b3: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 42] 0x1400a99b6: add rsi, r8`
> ARITHMETIC ADD — rsi, r8 (accumulator update)

`[ 43] 0x1400a99b9: lea rdi, [rbp - 0x48]`
> COMPUTE EFFECTIVE ADDRESS — rdi, [rbp - 0x48]

`[ 44] 0x1400a99bd: sub rdi, rsi`
> SUBTRACT — rdi, rsi

`[ 45] 0x1400a99c0: movabs rdx, 0xf0e4e2c1469910f5`
> LOAD 64-bit constant 0xf0e4e2c1469910f5 into rdx

`[ 46] 0x1400a99ca: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 47] 0x1400a99cd: imul rdx, rcx`
> MULTIPLY — rdx, rcx (hash mixing step; produces avalanche)

`[ 48] 0x1400a99d1: movabs r8, 0x75b2b5d14b8c5a9d`
> LOAD 64-bit constant 0x75b2b5d14b8c5a9d into r8

`[ 49] 0x1400a99db: mov r9, r12`
> MOV — r9, r12

`[ 50] 0x1400a99de: xor r9, r8`
> XOR MIX — r9, r8 (hash avalanche step)


## Chain 102: `0x140462b59` (seed=0x40582431d21516ca)

`[  1] 0x1410fbec5: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1410fbec9: movabs rcx, 0x3ede71556d89a3ed`
> LOAD 64-bit constant 0x3ede71556d89a3ed into rcx (K1 — VIP advancement constant)

`[  3] 0x1410fbed3: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1410fbed6: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1410fbeda: movabs rdx, 0x72b4ec180537f6ed`
> LOAD 64-bit constant 0x72b4ec180537f6ed into rdx (K2 — operand mixing constant)

`[  6] 0x1410fbee4: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1410fbee7: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1410fbeef: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1410fbef7: movabs rax, 0x80c96a78c0a57032`
> LOAD 64-bit constant 0x80c96a78c0a57032 into rax (K3 — next-handler jump delta)

`[ 10] 0x1410fbf01: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1410fbf04: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x80c96a78c0a57032 (handler transition)

`[ 12] 0x1404468ac: jmp 0x141ecd9a8`
> JMP — 0x141ecd9a8

`[ 13] 0x141ecd9a8: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141ecd9a9: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141ecd9ac: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 16] 0x141ecd9b3: mov rcx, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rcx

`[ 17] 0x141ecd9bb: mov qword ptr [rbp - 0xe8], rcx`
> MOV — qword ptr [rbp - 0xe8], rcx

`[ 18] 0x141ecd9c2: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 19] 0x141ecd9ca: movabs rax, 0x96b43ca571ecca3e`
> LOAD 64-bit constant 0x96b43ca571ecca3e into rax

`[ 20] 0x141ecd9d4: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 21] 0x141ecd9d7: setb byte ptr [rbp - 2]`
> SET FLAG BYTE — byte ptr [rbp - 2]

`[ 22] 0x141ecd9db: movabs rax, 0x96b43ca571ecca3d`
> LOAD 64-bit constant 0x96b43ca571ecca3d into rax

`[ 23] 0x141ecd9e5: xor ebx, ebx`
> XOR MIX — ebx, ebx (hash avalanche step)

`[ 24] 0x141ecd9e7: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 25] 0x141ecd9ea: seta bl`
> SET FLAG BYTE — bl

`[ 26] 0x141ecd9ed: lea rdx, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xf0]

`[ 27] 0x141ecd9f4: mov rax, rcx`
> MOV — rax, rcx

`[ 28] 0x141ecd9f7: sub rax, rdx`
> SUBTRACT — rax, rdx

`[ 29] 0x141ecd9fa: movabs rcx, 0xeb1a3d40c9170f12`
> LOAD 64-bit constant 0xeb1a3d40c9170f12 into rcx

`[ 30] 0x141ecda04: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 31] 0x141ecda07: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 32] 0x141ecda0a: movabs rdx, 0xa7e8d2f6e1a5ff0b`
> LOAD 64-bit constant 0xa7e8d2f6e1a5ff0b into rdx

`[ 33] 0x141ecda14: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 34] 0x141ecda17: imul rdx, rbx`
> MULTIPLY — rdx, rbx (hash mixing step; produces avalanche)

`[ 35] 0x141ecda1b: mov rdi, rdx`
> MOV — rdi, rdx

`[ 36] 0x141ecda1e: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 37] 0x141ecda22: movabs rcx, 0xc43c0355336851a7`
> LOAD 64-bit constant 0xc43c0355336851a7 into rcx

`[ 38] 0x141ecda2c: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 39] 0x141ecda2e: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 40] 0x141ecda31: seta dl`
> SET FLAG BYTE — dl

`[ 41] 0x141ecda34: mov r11, rdx`
> MOV — r11, rdx

`[ 42] 0x141ecda37: mov qword ptr [rbp - 0x80], rdx`
> MOV — qword ptr [rbp - 0x80], rdx

`[ 43] 0x141ecda3b: mov rsi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rsi

`[ 44] 0x141ecda43: movabs rcx, 0x61e3b8efa606e740`
> LOAD 64-bit constant 0x61e3b8efa606e740 into rcx

`[ 45] 0x141ecda4d: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 46] 0x141ecda50: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 47] 0x141ecda53: sub rcx, rdi`
> SUBTRACT — rcx, rdi

`[ 48] 0x141ecda56: movabs rax, 0x59a30f7ecbe0d0c1`
> LOAD 64-bit constant 0x59a30f7ecbe0d0c1 into rax

`[ 49] 0x141ecda60: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 50] 0x141ecda63: mov r10, rax`
> MOV — r10, rax


## Chain 103: `0x140495bd2` (seed=0xb79e19bc3954b949)

`[  1] 0x14130e9a2: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14130e9a6: movabs rcx, 0xe7f9a8974efb1baa`
> LOAD 64-bit constant 0xe7f9a8974efb1baa into rcx (K1 — VIP advancement constant)

`[  3] 0x14130e9b0: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14130e9b3: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14130e9b7: movabs rdx, 0xe8da0e177de10bd2`
> LOAD 64-bit constant 0xe8da0e177de10bd2 into rdx (K2 — operand mixing constant)

`[  6] 0x14130e9c1: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14130e9c4: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14130e9cc: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14130e9d4: movabs rax, 0x60683dac77e998cf`
> LOAD 64-bit constant 0x60683dac77e998cf into rax (K3 — next-handler jump delta)

`[ 10] 0x14130e9de: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14130e9e1: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x60683dac77e998cf (handler transition)

`[ 12] 0x14039ab85: jmp 0x1400a992c`
> JMP — 0x1400a992c

`[ 13] 0x1400a992c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400a992d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400a9930: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x1400a9937: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 17] 0x1400a993f: mov qword ptr [rbp - 0x18], r8`
> MOV — qword ptr [rbp - 0x18], r8

`[ 18] 0x1400a9943: mov r10, r12`
> MOV — r10, r12

`[ 19] 0x1400a9946: mov r12, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r12

`[ 20] 0x1400a994e: mov r14, qword ptr [r10 + 0x198]`
> MOV — r14, qword ptr [r10 + 0x198]

`[ 21] 0x1400a9955: movabs rsi, 0x509cc512f1fe55f1`
> LOAD 64-bit constant 0x509cc512f1fe55f1 into rsi

`[ 22] 0x1400a995f: xor rsi, r14`
> XOR MIX — rsi, r14 (hash avalanche step)

`[ 23] 0x1400a9962: movabs rax, 0xbd549fa64db093ca`
> LOAD 64-bit constant 0xbd549fa64db093ca into rax

`[ 24] 0x1400a996c: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 25] 0x1400a996f: setb al`
> SET FLAG BYTE — al

`[ 26] 0x1400a9972: movabs rcx, 0xbd549fa64db093c9`
> LOAD 64-bit constant 0xbd549fa64db093c9 into rcx

`[ 27] 0x1400a997c: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 28] 0x1400a997e: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 29] 0x1400a9981: seta dl`
> SET FLAG BYTE — dl

`[ 30] 0x1400a9984: movabs rcx, 0x6cff4a0e21415095`
> LOAD 64-bit constant 0x6cff4a0e21415095 into rcx

`[ 31] 0x1400a998e: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 32] 0x1400a9990: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 33] 0x1400a9993: seta dil`
> SET FLAG BYTE — dil

`[ 34] 0x1400a9997: mov r13, rdi`
> MOV — r13, rdi

`[ 35] 0x1400a999a: mov qword ptr [rbp - 0x10], rdi`
> MOV — qword ptr [rbp - 0x10], rdi

`[ 36] 0x1400a999e: movabs rcx, 0x6cff4a0e21415096`
> LOAD 64-bit constant 0x6cff4a0e21415096 into rcx

`[ 37] 0x1400a99a8: cmp r14, rcx`
> COMPARE — r14, rcx (condition flag setup)

`[ 38] 0x1400a99ab: setb cl`
> SET FLAG BYTE — cl

`[ 39] 0x1400a99ae: or cl, dl`
> BITWISE OR — cl, dl

`[ 40] 0x1400a99b0: mov r11, rdx`
> MOV — r11, rdx

`[ 41] 0x1400a99b3: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 42] 0x1400a99b6: add rsi, r8`
> ARITHMETIC ADD — rsi, r8 (accumulator update)

`[ 43] 0x1400a99b9: lea rdi, [rbp - 0x48]`
> COMPUTE EFFECTIVE ADDRESS — rdi, [rbp - 0x48]

`[ 44] 0x1400a99bd: sub rdi, rsi`
> SUBTRACT — rdi, rsi

`[ 45] 0x1400a99c0: movabs rdx, 0xf0e4e2c1469910f5`
> LOAD 64-bit constant 0xf0e4e2c1469910f5 into rdx

`[ 46] 0x1400a99ca: add rdx, rdi`
> ARITHMETIC ADD — rdx, rdi (accumulator update)

`[ 47] 0x1400a99cd: imul rdx, rcx`
> MULTIPLY — rdx, rcx (hash mixing step; produces avalanche)

`[ 48] 0x1400a99d1: movabs r8, 0x75b2b5d14b8c5a9d`
> LOAD 64-bit constant 0x75b2b5d14b8c5a9d into r8

`[ 49] 0x1400a99db: mov r9, r12`
> MOV — r9, r12

`[ 50] 0x1400a99de: xor r9, r8`
> XOR MIX — r9, r8 (hash avalanche step)


## Chain 104: `0x1403aeaa4` (seed=0xb52e76c5f1c7f8e9)

`[  1] 0x14011a82c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14011a830: movabs rcx, 0xa017bd2e730f2ba0`
> LOAD 64-bit constant 0xa017bd2e730f2ba0 into rcx (K1 — VIP advancement constant)

`[  3] 0x14011a83a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14011a83d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14011a841: movabs rdx, 0x44b881f36004d5e7`
> LOAD 64-bit constant 0x44b881f36004d5e7 into rdx (K2 — operand mixing constant)

`[  6] 0x14011a84b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14011a853: movabs rdx, 0x78cab8b12c80bfb6`
> LOAD 64-bit constant 0x78cab8b12c80bfb6 into rdx (K2 — operand mixing constant)

`[  8] 0x14011a85d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14011a860: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14011a868: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14011a870: movabs rax, 0xaab9cc0b9b6fec8c`
> LOAD 64-bit constant 0xaab9cc0b9b6fec8c into rax (K3 — next-handler jump delta)

`[ 12] 0x14011a87a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x14011a87d: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xaab9cc0b9b6fec8c (handler transition)

`[ 14] 0x140474ed8: jmp 0x142618b80`
> JMP — 0x142618b80

`[ 15] 0x142618b80: push rbp`
> PUSH to stack — rbp

`[ 16] 0x142618b81: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x142618b84: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 18] 0x142618b8b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140474ed8)

`[ 19] 0x142618b8f: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 20] 0x142618b93: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 21] 0x142618b98: mov qword ptr [rbp - 0xa0], rax`
> MOV — qword ptr [rbp - 0xa0], rax

`[ 22] 0x142618b9f: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 23] 0x142618ba4: mov qword ptr [rbp - 0xb8], rax`
> MOV — qword ptr [rbp - 0xb8], rax

`[ 24] 0x142618bab: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 25] 0x142618bb3: movabs r10, 0xad264c5e6580f51b`
> LOAD 64-bit constant 0xad264c5e6580f51b into r10

`[ 26] 0x142618bbd: xor r10, r15`
> XOR MIX — r10, r15 (hash avalanche step)

`[ 27] 0x142618bc0: movabs rax, 0x896ed8511326c3e6`
> LOAD 64-bit constant 0x896ed8511326c3e6 into rax

`[ 28] 0x142618bca: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 29] 0x142618bcd: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 30] 0x142618bd1: movabs rcx, 0x896ed8511326c3e5`
> LOAD 64-bit constant 0x896ed8511326c3e5 into rcx

`[ 31] 0x142618bdb: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 32] 0x142618bdd: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 33] 0x142618be0: seta al`
> SET FLAG BYTE — al

`[ 34] 0x142618be3: mov r13, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r13

`[ 35] 0x142618beb: lea rdx, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xe0]

`[ 36] 0x142618bf2: mov rdi, rdx`
> MOV — rdi, rdx

`[ 37] 0x142618bf5: sub rdi, r13`
> SUBTRACT — rdi, r13

`[ 38] 0x142618bf8: mov rsi, rdi`
> MOV — rsi, rdi

`[ 39] 0x142618bfb: sub rsi, r10`
> SUBTRACT — rsi, r10

`[ 40] 0x142618bfe: movabs r8, 0x80df63297bc84d5c`
> LOAD 64-bit constant 0x80df63297bc84d5c into r8

`[ 41] 0x142618c08: add r8, rsi`
> ARITHMETIC ADD — r8, rsi (accumulator update)

`[ 42] 0x142618c0b: mov r9, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r9

`[ 43] 0x142618c10: imul r8, rax`
> MULTIPLY — r8, rax (hash mixing step; produces avalanche)

`[ 44] 0x142618c14: add r10, r13`
> ARITHMETIC ADD — r10, r13 (accumulator update)

`[ 45] 0x142618c17: add r10, r8`
> ARITHMETIC ADD — r10, r8 (accumulator update)

`[ 46] 0x142618c1a: mov rcx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rcx

`[ 47] 0x142618c1f: mov qword ptr [rbp - 0x40], rcx`
> MOV — qword ptr [rbp - 0x40], rcx

`[ 48] 0x142618c23: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 49] 0x142618c2b: mov qword ptr [rbp - 0xd8], rsi`
> MOV — qword ptr [rbp - 0xd8], rsi

`[ 50] 0x142618c32: mov rsi, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rsi


## Chain 105: `0x14040e76b` (seed=0xef522a522972dac9)

`[  1] 0x142410afc: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142410b00: movabs rcx, 0x65f409a23b6449c0`
> LOAD 64-bit constant 0x65f409a23b6449c0 into rcx (K1 — VIP advancement constant)

`[  3] 0x142410b0a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142410b0d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142410b11: movabs rdx, 0x29b8e5929219b862`
> LOAD 64-bit constant 0x29b8e5929219b862 into rdx (K2 — operand mixing constant)

`[  6] 0x142410b1b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x142410b23: movabs rdx, 0xefb50e8ac5848c64`
> LOAD 64-bit constant 0xefb50e8ac5848c64 into rdx (K2 — operand mixing constant)

`[  8] 0x142410b2d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x142410b30: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x142410b38: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x142410b40: movabs rax, 0xaab9cc0b9b6fec8c`
> LOAD 64-bit constant 0xaab9cc0b9b6fec8c into rax (K3 — next-handler jump delta)

`[ 12] 0x142410b4a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x142410b4d: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xaab9cc0b9b6fec8c (handler transition)

`[ 14] 0x140474ed8: jmp 0x142618b80`
> JMP — 0x142618b80

`[ 15] 0x142618b80: push rbp`
> PUSH to stack — rbp

`[ 16] 0x142618b81: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x142618b84: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 18] 0x142618b8b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140474ed8)

`[ 19] 0x142618b8f: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 20] 0x142618b93: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 21] 0x142618b98: mov qword ptr [rbp - 0xa0], rax`
> MOV — qword ptr [rbp - 0xa0], rax

`[ 22] 0x142618b9f: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 23] 0x142618ba4: mov qword ptr [rbp - 0xb8], rax`
> MOV — qword ptr [rbp - 0xb8], rax

`[ 24] 0x142618bab: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 25] 0x142618bb3: movabs r10, 0xad264c5e6580f51b`
> LOAD 64-bit constant 0xad264c5e6580f51b into r10

`[ 26] 0x142618bbd: xor r10, r15`
> XOR MIX — r10, r15 (hash avalanche step)

`[ 27] 0x142618bc0: movabs rax, 0x896ed8511326c3e6`
> LOAD 64-bit constant 0x896ed8511326c3e6 into rax

`[ 28] 0x142618bca: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 29] 0x142618bcd: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 30] 0x142618bd1: movabs rcx, 0x896ed8511326c3e5`
> LOAD 64-bit constant 0x896ed8511326c3e5 into rcx

`[ 31] 0x142618bdb: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 32] 0x142618bdd: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 33] 0x142618be0: seta al`
> SET FLAG BYTE — al

`[ 34] 0x142618be3: mov r13, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r13

`[ 35] 0x142618beb: lea rdx, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xe0]

`[ 36] 0x142618bf2: mov rdi, rdx`
> MOV — rdi, rdx

`[ 37] 0x142618bf5: sub rdi, r13`
> SUBTRACT — rdi, r13

`[ 38] 0x142618bf8: mov rsi, rdi`
> MOV — rsi, rdi

`[ 39] 0x142618bfb: sub rsi, r10`
> SUBTRACT — rsi, r10

`[ 40] 0x142618bfe: movabs r8, 0x80df63297bc84d5c`
> LOAD 64-bit constant 0x80df63297bc84d5c into r8

`[ 41] 0x142618c08: add r8, rsi`
> ARITHMETIC ADD — r8, rsi (accumulator update)

`[ 42] 0x142618c0b: mov r9, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r9

`[ 43] 0x142618c10: imul r8, rax`
> MULTIPLY — r8, rax (hash mixing step; produces avalanche)

`[ 44] 0x142618c14: add r10, r13`
> ARITHMETIC ADD — r10, r13 (accumulator update)

`[ 45] 0x142618c17: add r10, r8`
> ARITHMETIC ADD — r10, r8 (accumulator update)

`[ 46] 0x142618c1a: mov rcx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rcx

`[ 47] 0x142618c1f: mov qword ptr [rbp - 0x40], rcx`
> MOV — qword ptr [rbp - 0x40], rcx

`[ 48] 0x142618c23: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 49] 0x142618c2b: mov qword ptr [rbp - 0xd8], rsi`
> MOV — qword ptr [rbp - 0xd8], rsi

`[ 50] 0x142618c32: mov rsi, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rsi


## Chain 106: `0x1403cb172` (seed=0xb20a99934c959f5f)

`[  1] 0x141a6bd6f: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141a6bd73: movabs rcx, 0xb1f65a96f8a30f79`
> LOAD 64-bit constant 0xb1f65a96f8a30f79 into rcx (K1 — VIP advancement constant)

`[  3] 0x141a6bd7d: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141a6bd80: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141a6bd84: movabs rdx, 0x3e723853fb4a4637`
> LOAD 64-bit constant 0x3e723853fb4a4637 into rdx (K2 — operand mixing constant)

`[  6] 0x141a6bd8e: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141a6bd96: movabs rdx, 0x47d2d9b72abd588a`
> LOAD 64-bit constant 0x47d2d9b72abd588a into rdx (K2 — operand mixing constant)

`[  8] 0x141a6bda0: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141a6bda3: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x141a6bdab: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141a6bdb3: movabs rax, 0x9bff0bd5bb017a97`
> LOAD 64-bit constant 0x9bff0bd5bb017a97 into rax (K3 — next-handler jump delta)

`[ 12] 0x141a6bdbd: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141a6bdc0: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9bff0bd5bb017a97 (handler transition)

`[ 14] 0x1403a6732: jmp 0x14078c15f`
> JMP — 0x14078c15f

`[ 15] 0x14078c15f: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14078c160: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14078c163: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 18] 0x14078c16a: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 19] 0x14078c172: mov qword ptr [rbp - 0x40], rdx`
> MOV — qword ptr [rbp - 0x40], rdx

`[ 20] 0x14078c176: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 21] 0x14078c17e: mov qword ptr [rbp - 0xb0], r8`
> MOV — qword ptr [rbp - 0xb0], r8

`[ 22] 0x14078c185: mov rax, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rax

`[ 23] 0x14078c18d: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 24] 0x14078c195: movabs rcx, 0x9d8dcb50dd3cb8d0`
> LOAD 64-bit constant 0x9d8dcb50dd3cb8d0 into rcx

`[ 25] 0x14078c19f: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 26] 0x14078c1a2: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 27] 0x14078c1a6: movabs rcx, 0x9d8dcb50dd3cb8cf`
> LOAD 64-bit constant 0x9d8dcb50dd3cb8cf into rcx

`[ 28] 0x14078c1b0: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 29] 0x14078c1b2: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 30] 0x14078c1b5: seta sil`
> SET FLAG BYTE — sil

`[ 31] 0x14078c1b9: mov rdi, rsi`
> MOV — rdi, rsi

`[ 32] 0x14078c1bc: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 33] 0x14078c1c0: lea r11, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — r11, [rbp - 0xb8]

`[ 34] 0x14078c1c7: mov rcx, rdx`
> MOV — rcx, rdx

`[ 35] 0x14078c1ca: sub rcx, r11`
> SUBTRACT — rcx, r11

`[ 36] 0x14078c1cd: movabs rdx, 0xaa355d6f2298e10`
> LOAD 64-bit constant 0xaa355d6f2298e10 into rdx

`[ 37] 0x14078c1d7: xor rdx, r15`
> XOR MIX — rdx, r15 (hash avalanche step)

`[ 38] 0x14078c1da: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 39] 0x14078c1dd: movabs rsi, 0x2920a03adf3d8b15`
> LOAD 64-bit constant 0x2920a03adf3d8b15 into rsi

`[ 40] 0x14078c1e7: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 41] 0x14078c1ea: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)

`[ 42] 0x14078c1ee: add r11, rsi`
> ARITHMETIC ADD — r11, rsi (accumulator update)

`[ 43] 0x14078c1f1: movabs rdx, 0xe324eb7709b87a04`
> LOAD 64-bit constant 0xe324eb7709b87a04 into rdx

`[ 44] 0x14078c1fb: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 45] 0x14078c1fe: setb byte ptr [rbp - 4]`
> SET FLAG BYTE — byte ptr [rbp - 4]

`[ 46] 0x14078c202: movabs rdx, 0xe324eb7709b87a03`
> LOAD 64-bit constant 0xe324eb7709b87a03 into rdx

`[ 47] 0x14078c20c: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 48] 0x14078c20e: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 49] 0x14078c211: seta dil`
> SET FLAG BYTE — dil

`[ 50] 0x14078c215: mov r9, rdi`
> MOV — r9, rdi


## Chain 107: `0x1404326f4` (seed=0xe72abc472f757564)

`[  1] 0x14178a39a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14178a39e: movabs rcx, 0x7cd637e315c33974`
> LOAD 64-bit constant 0x7cd637e315c33974 into rcx (K1 — VIP advancement constant)

`[  3] 0x14178a3a8: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14178a3ab: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14178a3af: movabs rdx, 0xd38a0fe514ea65a4`
> LOAD 64-bit constant 0xd38a0fe514ea65a4 into rdx (K2 — operand mixing constant)

`[  6] 0x14178a3b9: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14178a3c1: movabs rdx, 0xf5514dcca376857f`
> LOAD 64-bit constant 0xf5514dcca376857f into rdx (K2 — operand mixing constant)

`[  8] 0x14178a3cb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14178a3ce: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14178a3d6: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14178a3de: movabs rax, 0x9bff0bd5bb017a97`
> LOAD 64-bit constant 0x9bff0bd5bb017a97 into rax (K3 — next-handler jump delta)

`[ 12] 0x14178a3e8: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x14178a3eb: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9bff0bd5bb017a97 (handler transition)

`[ 14] 0x1403a6732: jmp 0x14078c15f`
> JMP — 0x14078c15f

`[ 15] 0x14078c15f: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14078c160: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14078c163: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 18] 0x14078c16a: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 19] 0x14078c172: mov qword ptr [rbp - 0x40], rdx`
> MOV — qword ptr [rbp - 0x40], rdx

`[ 20] 0x14078c176: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 21] 0x14078c17e: mov qword ptr [rbp - 0xb0], r8`
> MOV — qword ptr [rbp - 0xb0], r8

`[ 22] 0x14078c185: mov rax, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rax

`[ 23] 0x14078c18d: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 24] 0x14078c195: movabs rcx, 0x9d8dcb50dd3cb8d0`
> LOAD 64-bit constant 0x9d8dcb50dd3cb8d0 into rcx

`[ 25] 0x14078c19f: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 26] 0x14078c1a2: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 27] 0x14078c1a6: movabs rcx, 0x9d8dcb50dd3cb8cf`
> LOAD 64-bit constant 0x9d8dcb50dd3cb8cf into rcx

`[ 28] 0x14078c1b0: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 29] 0x14078c1b2: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 30] 0x14078c1b5: seta sil`
> SET FLAG BYTE — sil

`[ 31] 0x14078c1b9: mov rdi, rsi`
> MOV — rdi, rsi

`[ 32] 0x14078c1bc: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 33] 0x14078c1c0: lea r11, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — r11, [rbp - 0xb8]

`[ 34] 0x14078c1c7: mov rcx, rdx`
> MOV — rcx, rdx

`[ 35] 0x14078c1ca: sub rcx, r11`
> SUBTRACT — rcx, r11

`[ 36] 0x14078c1cd: movabs rdx, 0xaa355d6f2298e10`
> LOAD 64-bit constant 0xaa355d6f2298e10 into rdx

`[ 37] 0x14078c1d7: xor rdx, r15`
> XOR MIX — rdx, r15 (hash avalanche step)

`[ 38] 0x14078c1da: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 39] 0x14078c1dd: movabs rsi, 0x2920a03adf3d8b15`
> LOAD 64-bit constant 0x2920a03adf3d8b15 into rsi

`[ 40] 0x14078c1e7: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 41] 0x14078c1ea: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)

`[ 42] 0x14078c1ee: add r11, rsi`
> ARITHMETIC ADD — r11, rsi (accumulator update)

`[ 43] 0x14078c1f1: movabs rdx, 0xe324eb7709b87a04`
> LOAD 64-bit constant 0xe324eb7709b87a04 into rdx

`[ 44] 0x14078c1fb: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 45] 0x14078c1fe: setb byte ptr [rbp - 4]`
> SET FLAG BYTE — byte ptr [rbp - 4]

`[ 46] 0x14078c202: movabs rdx, 0xe324eb7709b87a03`
> LOAD 64-bit constant 0xe324eb7709b87a03 into rdx

`[ 47] 0x14078c20c: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 48] 0x14078c20e: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 49] 0x14078c211: seta dil`
> SET FLAG BYTE — dil

`[ 50] 0x14078c215: mov r9, rdi`
> MOV — r9, rdi


## Chain 108: `0x1403f8f9d` (seed=0x68469972b3c8789d)

`[  1] 0x141512f3d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141512f41: movabs rcx, 0x94fb853336649be2`
> LOAD 64-bit constant 0x94fb853336649be2 into rcx (K1 — VIP advancement constant)

`[  3] 0x141512f4b: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141512f4e: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141512f52: movabs rdx, 0xdfb924fcdaf456a0`
> LOAD 64-bit constant 0xdfb924fcdaf456a0 into rdx (K2 — operand mixing constant)

`[  6] 0x141512f5c: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141512f5f: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141512f67: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141512f6f: movabs rax, 0x2bde15a1613908c`
> LOAD 64-bit constant 0x2bde15a1613908c into rax (K3 — next-handler jump delta)

`[ 10] 0x141512f79: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141512f7c: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x2bde15a1613908c (handler transition)

`[ 12] 0x14040e2ce: jmp 0x1415f04ad`
> JMP — 0x1415f04ad

`[ 13] 0x1415f04ad: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1415f04ae: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1415f04b1: sub rsp, 0x118`
> SUBTRACT — rsp, 0x118

`[ 16] 0x1415f04b8: mov r10, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r10

`[ 17] 0x1415f04c0: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 18] 0x1415f04c8: movabs rax, 0xfa85dc42ee51330`
> LOAD 64-bit constant 0xfa85dc42ee51330 into rax

`[ 19] 0x1415f04d2: xor rax, r9`
> XOR MIX — rax, r9 (hash avalanche step)

`[ 20] 0x1415f04d5: movabs rcx, 0x86b60054a6b40f2d`
> LOAD 64-bit constant 0x86b60054a6b40f2d into rcx

`[ 21] 0x1415f04df: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 22] 0x1415f04e2: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 23] 0x1415f04e5: seta r14b`
> SET FLAG BYTE — r14b

`[ 24] 0x1415f04e9: movabs rcx, 0x3cd9829bc787f1e1`
> LOAD 64-bit constant 0x3cd9829bc787f1e1 into rcx

`[ 25] 0x1415f04f3: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 26] 0x1415f04f5: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 27] 0x1415f04f8: seta dil`
> SET FLAG BYTE — dil

`[ 28] 0x1415f04fc: mov r11, rdi`
> MOV — r11, rdi

`[ 29] 0x1415f04ff: mov qword ptr [rbp - 0x10], rdi`
> MOV — qword ptr [rbp - 0x10], rdi

`[ 30] 0x1415f0503: movabs rcx, 0x3cd9829bc787f1e2`
> LOAD 64-bit constant 0x3cd9829bc787f1e2 into rcx

`[ 31] 0x1415f050d: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 32] 0x1415f0510: setb dl`
> SET FLAG BYTE — dl

`[ 33] 0x1415f0513: mov byte ptr [rbp - 0x20], dl`
> MOV — byte ptr [rbp - 0x20], dl

`[ 34] 0x1415f0516: or dl, r14b`
> BITWISE OR — dl, r14b

`[ 35] 0x1415f0519: lea rcx, [rbp - 0x118]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x118]

`[ 36] 0x1415f0520: mov rdi, rcx`
> MOV — rdi, rcx

`[ 37] 0x1415f0523: mov r8, rcx`
> MOV — r8, rcx

`[ 38] 0x1415f0526: sub rdi, r10`
> SUBTRACT — rdi, r10

`[ 39] 0x1415f0529: movabs rcx, 0x4857e3aba059dbad`
> LOAD 64-bit constant 0x4857e3aba059dbad into rcx

`[ 40] 0x1415f0533: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 41] 0x1415f0536: mov qword ptr [rbp - 0x38], rcx`
> MOV — qword ptr [rbp - 0x38], rcx

`[ 42] 0x1415f053a: add rcx, rdi`
> ARITHMETIC ADD — rcx, rdi (accumulator update)

`[ 43] 0x1415f053d: movabs rbx, 0xb7a81c545fa62453`
> LOAD 64-bit constant 0xb7a81c545fa62453 into rbx

`[ 44] 0x1415f0547: add rbx, r10`
> ARITHMETIC ADD — rbx, r10 (accumulator update)

`[ 45] 0x1415f054a: add rbx, rax`
> ARITHMETIC ADD — rbx, rax (accumulator update)

`[ 46] 0x1415f054d: mov qword ptr [rbp - 0xb0], rbx`
> MOV — qword ptr [rbp - 0xb0], rbx

`[ 47] 0x1415f0554: movabs r15, 0x615187ab5d88e392`
> LOAD 64-bit constant 0x615187ab5d88e392 into r15

`[ 48] 0x1415f055e: xor r15, r9`
> XOR MIX — r15, r9 (hash avalanche step)

`[ 49] 0x1415f0561: sub rdi, r15`
> SUBTRACT — rdi, r15

`[ 50] 0x1415f0564: movabs rax, 0x26ae39c4d3342c47`
> LOAD 64-bit constant 0x26ae39c4d3342c47 into rax


## Chain 109: `0x14041bc9f` (seed=0xa22ea695ce880070)

`[  1] 0x1415a25a9: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1415a25ad: movabs rcx, 0xbff0ff4088d87bb4`
> LOAD 64-bit constant 0xbff0ff4088d87bb4 into rcx (K1 — VIP advancement constant)

`[  3] 0x1415a25b7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1415a25ba: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1415a25be: movabs rdx, 0xe19f94c603f72875`
> LOAD 64-bit constant 0xe19f94c603f72875 into rdx (K2 — operand mixing constant)

`[  6] 0x1415a25c8: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1415a25cb: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1415a25d3: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1415a25db: movabs rax, 0x9de05a29a8dd6b30`
> LOAD 64-bit constant 0x9de05a29a8dd6b30 into rax (K3 — next-handler jump delta)

`[ 10] 0x1415a25e5: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1415a25e8: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9de05a29a8dd6b30 (handler transition)

`[ 12] 0x1403e2517: jmp 0x140fcca5f`
> JMP — 0x140fcca5f

`[ 13] 0x140fcca5f: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140fcca60: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140fcca63: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x140fcca6a: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 17] 0x140fcca72: movabs rcx, 0x4beaa4ca159b401d`
> LOAD 64-bit constant 0x4beaa4ca159b401d into rcx

`[ 18] 0x140fcca7c: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 19] 0x140fcca7f: movabs rax, 0xadbd1a0c0727932b`
> LOAD 64-bit constant 0xadbd1a0c0727932b into rax

`[ 20] 0x140fcca89: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 21] 0x140fcca8c: seta bl`
> SET FLAG BYTE — bl

`[ 22] 0x140fcca8f: mov byte ptr [rbp - 0x10], bl`
> MOV — byte ptr [rbp - 0x10], bl

`[ 23] 0x140fcca92: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 24] 0x140fcca9a: movabs rdx, 0x590d6c5f8d96cf01`
> LOAD 64-bit constant 0x590d6c5f8d96cf01 into rdx

`[ 25] 0x140fccaa4: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 26] 0x140fccaa6: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 27] 0x140fccaa9: seta al`
> SET FLAG BYTE — al

`[ 28] 0x140fccaac: movabs rdx, 0x590d6c5f8d96cf02`
> LOAD 64-bit constant 0x590d6c5f8d96cf02 into rdx

`[ 29] 0x140fccab6: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 30] 0x140fccab9: setb dl`
> SET FLAG BYTE — dl

`[ 31] 0x140fccabc: mov byte ptr [rbp - 2], dl`
> MOV — byte ptr [rbp - 2], dl

`[ 32] 0x140fccabf: or dl, bl`
> BITWISE OR — dl, bl

`[ 33] 0x140fccac1: movzx edx, dl`
> MOVZX — edx, dl

`[ 34] 0x140fccac4: add rcx, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xa8] (accumulator update)

`[ 35] 0x140fccacc: mov qword ptr [rbp - 0x28], r12`
> MOV — qword ptr [rbp - 0x28], r12

`[ 36] 0x140fccad0: lea rsi, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xd0]

`[ 37] 0x140fccad7: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 38] 0x140fccada: movabs r8, 0xc8249f91c7e468f0`
> LOAD 64-bit constant 0xc8249f91c7e468f0 into r8

`[ 39] 0x140fccae4: add r8, rsi`
> ARITHMETIC ADD — r8, rsi (accumulator update)

`[ 40] 0x140fccae7: imul r8, rdx`
> MULTIPLY — r8, rdx (hash mixing step; produces avalanche)

`[ 41] 0x140fccaeb: add r8, rcx`
> ARITHMETIC ADD — r8, rcx (accumulator update)

`[ 42] 0x140fccaee: mov qword ptr [rbp - 0x20], r8`
> MOV — qword ptr [rbp - 0x20], r8

`[ 43] 0x140fccaf2: mov ecx, 0xffffff`
> MOV — ecx, 0xffffff

`[ 44] 0x140fccaf7: mov r11, rdi`
> MOV — r11, rdi

`[ 45] 0x140fccafa: and r11, rcx`
> BITWISE AND — r11, rcx

`[ 46] 0x140fccafd: imul rdx, r11, 0x270ae9`
> MULTIPLY — rdx, r11, 0x270ae9 (hash mixing step; produces avalanche)

`[ 47] 0x140fccb04: mov rbx, rdi`
> MOV — rbx, rdi

`[ 48] 0x140fccb07: mov r15, rdi`
> MOV — r15, rdi

`[ 49] 0x140fccb0a: shr rbx, 0x18`
> BIT SHIFT — rbx, 0x18 (hash avalanche step)

`[ 50] 0x140fccb0e: and rbx, rcx`
> BITWISE AND — rbx, rcx


## Chain 110: `0x140476210` (seed=0xc293da99b88f9573)

`[  1] 0x141523704: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141523708: movabs rcx, 0x3aae440c319d7f0c`
> LOAD 64-bit constant 0x3aae440c319d7f0c into rcx (K1 — VIP advancement constant)

`[  3] 0x141523712: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141523715: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141523719: movabs rdx, 0xfb86b06191a13afe`
> LOAD 64-bit constant 0xfb86b06191a13afe into rdx (K2 — operand mixing constant)

`[  6] 0x141523723: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141523726: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14152372e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141523736: movabs rax, 0x2bde15a1613908c`
> LOAD 64-bit constant 0x2bde15a1613908c into rax (K3 — next-handler jump delta)

`[ 10] 0x141523740: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141523743: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x2bde15a1613908c (handler transition)

`[ 12] 0x14040e2ce: jmp 0x1415f04ad`
> JMP — 0x1415f04ad

`[ 13] 0x1415f04ad: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1415f04ae: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1415f04b1: sub rsp, 0x118`
> SUBTRACT — rsp, 0x118

`[ 16] 0x1415f04b8: mov r10, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r10

`[ 17] 0x1415f04c0: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 18] 0x1415f04c8: movabs rax, 0xfa85dc42ee51330`
> LOAD 64-bit constant 0xfa85dc42ee51330 into rax

`[ 19] 0x1415f04d2: xor rax, r9`
> XOR MIX — rax, r9 (hash avalanche step)

`[ 20] 0x1415f04d5: movabs rcx, 0x86b60054a6b40f2d`
> LOAD 64-bit constant 0x86b60054a6b40f2d into rcx

`[ 21] 0x1415f04df: xor r14d, r14d`
> XOR MIX — r14d, r14d (hash avalanche step)

`[ 22] 0x1415f04e2: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 23] 0x1415f04e5: seta r14b`
> SET FLAG BYTE — r14b

`[ 24] 0x1415f04e9: movabs rcx, 0x3cd9829bc787f1e1`
> LOAD 64-bit constant 0x3cd9829bc787f1e1 into rcx

`[ 25] 0x1415f04f3: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 26] 0x1415f04f5: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 27] 0x1415f04f8: seta dil`
> SET FLAG BYTE — dil

`[ 28] 0x1415f04fc: mov r11, rdi`
> MOV — r11, rdi

`[ 29] 0x1415f04ff: mov qword ptr [rbp - 0x10], rdi`
> MOV — qword ptr [rbp - 0x10], rdi

`[ 30] 0x1415f0503: movabs rcx, 0x3cd9829bc787f1e2`
> LOAD 64-bit constant 0x3cd9829bc787f1e2 into rcx

`[ 31] 0x1415f050d: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 32] 0x1415f0510: setb dl`
> SET FLAG BYTE — dl

`[ 33] 0x1415f0513: mov byte ptr [rbp - 0x20], dl`
> MOV — byte ptr [rbp - 0x20], dl

`[ 34] 0x1415f0516: or dl, r14b`
> BITWISE OR — dl, r14b

`[ 35] 0x1415f0519: lea rcx, [rbp - 0x118]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x118]

`[ 36] 0x1415f0520: mov rdi, rcx`
> MOV — rdi, rcx

`[ 37] 0x1415f0523: mov r8, rcx`
> MOV — r8, rcx

`[ 38] 0x1415f0526: sub rdi, r10`
> SUBTRACT — rdi, r10

`[ 39] 0x1415f0529: movabs rcx, 0x4857e3aba059dbad`
> LOAD 64-bit constant 0x4857e3aba059dbad into rcx

`[ 40] 0x1415f0533: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 41] 0x1415f0536: mov qword ptr [rbp - 0x38], rcx`
> MOV — qword ptr [rbp - 0x38], rcx

`[ 42] 0x1415f053a: add rcx, rdi`
> ARITHMETIC ADD — rcx, rdi (accumulator update)

`[ 43] 0x1415f053d: movabs rbx, 0xb7a81c545fa62453`
> LOAD 64-bit constant 0xb7a81c545fa62453 into rbx

`[ 44] 0x1415f0547: add rbx, r10`
> ARITHMETIC ADD — rbx, r10 (accumulator update)

`[ 45] 0x1415f054a: add rbx, rax`
> ARITHMETIC ADD — rbx, rax (accumulator update)

`[ 46] 0x1415f054d: mov qword ptr [rbp - 0xb0], rbx`
> MOV — qword ptr [rbp - 0xb0], rbx

`[ 47] 0x1415f0554: movabs r15, 0x615187ab5d88e392`
> LOAD 64-bit constant 0x615187ab5d88e392 into r15

`[ 48] 0x1415f055e: xor r15, r9`
> XOR MIX — r15, r9 (hash avalanche step)

`[ 49] 0x1415f0561: sub rdi, r15`
> SUBTRACT — rdi, r15

`[ 50] 0x1415f0564: movabs rax, 0x26ae39c4d3342c47`
> LOAD 64-bit constant 0x26ae39c4d3342c47 into rax


## Chain 111: `0x1403981be` (seed=0xcd58b9c56cd48778)

`[  1] 0x1412ddd5a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1412ddd5e: movabs rcx, 0x202bfacab7f308b5`
> LOAD 64-bit constant 0x202bfacab7f308b5 into rcx (K1 — VIP advancement constant)

`[  3] 0x1412ddd68: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1412ddd6b: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1412ddd6f: movabs rdx, 0x2d6b46063e7b3b5d`
> LOAD 64-bit constant 0x2d6b46063e7b3b5d into rdx (K2 — operand mixing constant)

`[  6] 0x1412ddd79: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1412ddd7c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1412ddd84: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1412ddd8c: movabs rax, 0x127b4b6fdb71dd90`
> LOAD 64-bit constant 0x127b4b6fdb71dd90 into rax (K3 — next-handler jump delta)

`[ 10] 0x1412ddd96: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1412ddd99: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x127b4b6fdb71dd90 (handler transition)

`[ 12] 0x14039ab80: jmp 0x1400e0640`
> JMP — 0x1400e0640

`[ 13] 0x1400e0640: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400e0641: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400e0644: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x1400e064b: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 17] 0x1400e0653: mov r11, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into r11

`[ 18] 0x1400e065b: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 19] 0x1400e0663: movabs rax, 0xc5b209fca9559f86`
> LOAD 64-bit constant 0xc5b209fca9559f86 into rax

`[ 20] 0x1400e066d: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 21] 0x1400e0670: movabs rcx, 0xd4a081f5f64475d8`
> LOAD 64-bit constant 0xd4a081f5f64475d8 into rcx

`[ 22] 0x1400e067a: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 23] 0x1400e067c: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 24] 0x1400e067f: setb sil`
> SET FLAG BYTE — sil

`[ 25] 0x1400e0683: mov r15, rsi`
> MOV — r15, rsi

`[ 26] 0x1400e0686: mov qword ptr [rbp - 0x70], rsi`
> MOV — qword ptr [rbp - 0x70], rsi

`[ 27] 0x1400e068a: movabs rcx, 0xd4a081f5f64475d7`
> LOAD 64-bit constant 0xd4a081f5f64475d7 into rcx

`[ 28] 0x1400e0694: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 29] 0x1400e0696: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 30] 0x1400e0699: seta sil`
> SET FLAG BYTE — sil

`[ 31] 0x1400e069d: mov qword ptr [rbp - 0x80], rsi`
> MOV — qword ptr [rbp - 0x80], rsi

`[ 32] 0x1400e06a1: movabs rcx, 0xadd0f3611c7c468b`
> LOAD 64-bit constant 0xadd0f3611c7c468b into rcx

`[ 33] 0x1400e06ab: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 34] 0x1400e06ad: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 35] 0x1400e06b0: seta dil`
> SET FLAG BYTE — dil

`[ 36] 0x1400e06b4: mov dword ptr [rbp - 8], edi`
> MOV — dword ptr [rbp - 8], edi

`[ 37] 0x1400e06b7: movabs rcx, 0xadd0f3611c7c468c`
> LOAD 64-bit constant 0xadd0f3611c7c468c into rcx

`[ 38] 0x1400e06c1: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 39] 0x1400e06c4: setb cl`
> SET FLAG BYTE — cl

`[ 40] 0x1400e06c7: or cl, sil`
> BITWISE OR — cl, sil

`[ 41] 0x1400e06ca: movzx r13d, cl`
> MOVZX — r13d, cl

`[ 42] 0x1400e06ce: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 43] 0x1400e06d5: sub rdx, r11`
> SUBTRACT — rdx, r11

`[ 44] 0x1400e06d8: mov rcx, rdx`
> MOV — rcx, rdx

`[ 45] 0x1400e06db: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 46] 0x1400e06de: movabs rsi, 0x72c68ca2da4f3732`
> LOAD 64-bit constant 0x72c68ca2da4f3732 into rsi

`[ 47] 0x1400e06e8: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 48] 0x1400e06eb: imul rsi, r13`
> MULTIPLY — rsi, r13 (hash mixing step; produces avalanche)

`[ 49] 0x1400e06ef: add rax, r11`
> ARITHMETIC ADD — rax, r11 (accumulator update)

`[ 50] 0x1400e06f2: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)


## Chain 112: `0x14039d6b8` (seed=0x7c114b4a9a2fb269)

`[  1] 0x141e51710: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141e51714: movabs rcx, 0x8be7a057b814a7b5`
> LOAD 64-bit constant 0x8be7a057b814a7b5 into rcx (K1 — VIP advancement constant)

`[  3] 0x141e5171e: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141e51721: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141e51725: movabs rdx, 0xc3cbf06426ce9f60`
> LOAD 64-bit constant 0xc3cbf06426ce9f60 into rdx (K2 — operand mixing constant)

`[  6] 0x141e5172f: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141e51737: movabs rdx, 0xa233eff2ecdaef31`
> LOAD 64-bit constant 0xa233eff2ecdaef31 into rdx (K2 — operand mixing constant)

`[  8] 0x141e51741: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x141e51749: movabs rdx, 0x444a85a88392a6e8`
> LOAD 64-bit constant 0x444a85a88392a6e8 into rdx (K2 — operand mixing constant)

`[ 10] 0x141e51753: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 11] 0x141e51756: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 12] 0x141e5175e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 13] 0x141e51766: movabs rax, 0xf807145dadf8382d`
> LOAD 64-bit constant 0xf807145dadf8382d into rax (K3 — next-handler jump delta)

`[ 14] 0x141e51770: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 15] 0x141e51773: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf807145dadf8382d (handler transition)

`[ 16] 0x1403cd00e: jmp 0x140d078e8`
> JMP — 0x140d078e8

`[ 17] 0x140d078e8: push rbp`
> PUSH to stack — rbp

`[ 18] 0x140d078e9: mov rbp, rsp`
> MOV — rbp, rsp

`[ 19] 0x140d078ec: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 20] 0x140d078f3: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 21] 0x140d078fb: mov r15, qword ptr [r12 + 0x1a8]`
> LOAD VM context[0x1a8] into r15

`[ 22] 0x140d07903: movabs r13, 0x676646c5c8b3b3ab`
> LOAD 64-bit constant 0x676646c5c8b3b3ab into r13

`[ 23] 0x140d0790d: xor r13, r15`
> XOR MIX — r13, r15 (hash avalanche step)

`[ 24] 0x140d07910: movabs rcx, 0xa9d8ab42b5e0d5a9`
> LOAD 64-bit constant 0xa9d8ab42b5e0d5a9 into rcx

`[ 25] 0x140d0791a: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 26] 0x140d0791d: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 27] 0x140d07920: seta r8b`
> SET FLAG BYTE — r8b

`[ 28] 0x140d07924: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 29] 0x140d0792c: lea rcx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc8]

`[ 30] 0x140d07933: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 31] 0x140d07936: sub rcx, r13`
> SUBTRACT — rcx, r13

`[ 32] 0x140d07939: movabs rdx, 0x1886cdea0e214550`
> LOAD 64-bit constant 0x1886cdea0e214550 into rdx

`[ 33] 0x140d07943: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 34] 0x140d07946: imul rdx, r8`
> MULTIPLY — rdx, r8 (hash mixing step; produces avalanche)

`[ 35] 0x140d0794a: movabs rcx, 0xbc0ce16344530383`
> LOAD 64-bit constant 0xbc0ce16344530383 into rcx

`[ 36] 0x140d07954: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 37] 0x140d07957: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 38] 0x140d0795a: seta r9b`
> SET FLAG BYTE — r9b

`[ 39] 0x140d0795e: movabs rcx, 0xe66332b6d14e8b82`
> LOAD 64-bit constant 0xe66332b6d14e8b82 into rcx

`[ 40] 0x140d07968: xor rcx, r15`
> XOR MIX — rcx, r15 (hash avalanche step)

`[ 41] 0x140d0796b: sub rcx, r13`
> SUBTRACT — rcx, r13

`[ 42] 0x140d0796e: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 43] 0x140d07971: movabs rsi, 0xf24deba441947285`
> LOAD 64-bit constant 0xf24deba441947285 into rsi

`[ 44] 0x140d0797b: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 45] 0x140d0797e: imul rsi, r9`
> MULTIPLY — rsi, r9 (hash mixing step; produces avalanche)

`[ 46] 0x140d07982: mov r14, r9`
> MOV — r14, r9

`[ 47] 0x140d07985: mov qword ptr [rbp - 8], r9`
> MOV — qword ptr [rbp - 8], r9

`[ 48] 0x140d07989: add r13, rax`
> ARITHMETIC ADD — r13, rax (accumulator update)

`[ 49] 0x140d0798c: add r13, rdx`
> ARITHMETIC ADD — r13, rdx (accumulator update)

`[ 50] 0x140d0798f: add r13, rsi`
> ARITHMETIC ADD — r13, rsi (accumulator update)


## Chain 113: `0x1403b6226` (seed=0xe1dc242994d2b367)

`[  1] 0x1427952bc: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1427952c0: movabs rcx, 0x261cc778bd71a6b7`
> LOAD 64-bit constant 0x261cc778bd71a6b7 into rcx (K1 — VIP advancement constant)

`[  3] 0x1427952ca: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1427952cd: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1427952d1: movabs rdx, 0x4216c04306436b3`
> LOAD 64-bit constant 0x4216c04306436b3 into rdx (K2 — operand mixing constant)

`[  6] 0x1427952db: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1427952e3: movabs rdx, 0x1dfd05653daff8d7`
> LOAD 64-bit constant 0x1dfd05653daff8d7 into rdx (K2 — operand mixing constant)

`[  8] 0x1427952ed: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x1427952f5: movabs rdx, 0x9e04670631c0438c`
> LOAD 64-bit constant 0x9e04670631c0438c into rdx (K2 — operand mixing constant)

`[ 10] 0x1427952ff: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 11] 0x142795302: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 12] 0x14279530a: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 13] 0x142795312: movabs rax, 0xf807145dadf8382d`
> LOAD 64-bit constant 0xf807145dadf8382d into rax (K3 — next-handler jump delta)

`[ 14] 0x14279531c: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 15] 0x14279531f: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf807145dadf8382d (handler transition)

`[ 16] 0x1403cd00e: jmp 0x140d078e8`
> JMP — 0x140d078e8

`[ 17] 0x140d078e8: push rbp`
> PUSH to stack — rbp

`[ 18] 0x140d078e9: mov rbp, rsp`
> MOV — rbp, rsp

`[ 19] 0x140d078ec: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 20] 0x140d078f3: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 21] 0x140d078fb: mov r15, qword ptr [r12 + 0x1a8]`
> LOAD VM context[0x1a8] into r15

`[ 22] 0x140d07903: movabs r13, 0x676646c5c8b3b3ab`
> LOAD 64-bit constant 0x676646c5c8b3b3ab into r13

`[ 23] 0x140d0790d: xor r13, r15`
> XOR MIX — r13, r15 (hash avalanche step)

`[ 24] 0x140d07910: movabs rcx, 0xa9d8ab42b5e0d5a9`
> LOAD 64-bit constant 0xa9d8ab42b5e0d5a9 into rcx

`[ 25] 0x140d0791a: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 26] 0x140d0791d: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 27] 0x140d07920: seta r8b`
> SET FLAG BYTE — r8b

`[ 28] 0x140d07924: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 29] 0x140d0792c: lea rcx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc8]

`[ 30] 0x140d07933: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 31] 0x140d07936: sub rcx, r13`
> SUBTRACT — rcx, r13

`[ 32] 0x140d07939: movabs rdx, 0x1886cdea0e214550`
> LOAD 64-bit constant 0x1886cdea0e214550 into rdx

`[ 33] 0x140d07943: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 34] 0x140d07946: imul rdx, r8`
> MULTIPLY — rdx, r8 (hash mixing step; produces avalanche)

`[ 35] 0x140d0794a: movabs rcx, 0xbc0ce16344530383`
> LOAD 64-bit constant 0xbc0ce16344530383 into rcx

`[ 36] 0x140d07954: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 37] 0x140d07957: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 38] 0x140d0795a: seta r9b`
> SET FLAG BYTE — r9b

`[ 39] 0x140d0795e: movabs rcx, 0xe66332b6d14e8b82`
> LOAD 64-bit constant 0xe66332b6d14e8b82 into rcx

`[ 40] 0x140d07968: xor rcx, r15`
> XOR MIX — rcx, r15 (hash avalanche step)

`[ 41] 0x140d0796b: sub rcx, r13`
> SUBTRACT — rcx, r13

`[ 42] 0x140d0796e: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 43] 0x140d07971: movabs rsi, 0xf24deba441947285`
> LOAD 64-bit constant 0xf24deba441947285 into rsi

`[ 44] 0x140d0797b: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 45] 0x140d0797e: imul rsi, r9`
> MULTIPLY — rsi, r9 (hash mixing step; produces avalanche)

`[ 46] 0x140d07982: mov r14, r9`
> MOV — r14, r9

`[ 47] 0x140d07985: mov qword ptr [rbp - 8], r9`
> MOV — qword ptr [rbp - 8], r9

`[ 48] 0x140d07989: add r13, rax`
> ARITHMETIC ADD — r13, rax (accumulator update)

`[ 49] 0x140d0798c: add r13, rdx`
> ARITHMETIC ADD — r13, rdx (accumulator update)

`[ 50] 0x140d0798f: add r13, rsi`
> ARITHMETIC ADD — r13, rsi (accumulator update)


## Chain 114: `0x140410c72` (seed=0x6b3482d7caa44d7d)

`[  1] 0x1400973b9: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400973bd: movabs rcx, 0x825031b85a2342b0`
> LOAD 64-bit constant 0x825031b85a2342b0 into rcx (K1 — VIP advancement constant)

`[  3] 0x1400973c7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400973ca: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400973ce: movabs rdx, 0x7494953429e23e0c`
> LOAD 64-bit constant 0x7494953429e23e0c into rdx (K2 — operand mixing constant)

`[  6] 0x1400973d8: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1400973db: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1400973e3: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1400973eb: movabs rax, 0x127b4b6fdb71dd90`
> LOAD 64-bit constant 0x127b4b6fdb71dd90 into rax (K3 — next-handler jump delta)

`[ 10] 0x1400973f5: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1400973f8: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x127b4b6fdb71dd90 (handler transition)

`[ 12] 0x14039ab80: jmp 0x1400e0640`
> JMP — 0x1400e0640

`[ 13] 0x1400e0640: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1400e0641: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1400e0644: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x1400e064b: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 17] 0x1400e0653: mov r11, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into r11

`[ 18] 0x1400e065b: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 19] 0x1400e0663: movabs rax, 0xc5b209fca9559f86`
> LOAD 64-bit constant 0xc5b209fca9559f86 into rax

`[ 20] 0x1400e066d: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 21] 0x1400e0670: movabs rcx, 0xd4a081f5f64475d8`
> LOAD 64-bit constant 0xd4a081f5f64475d8 into rcx

`[ 22] 0x1400e067a: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 23] 0x1400e067c: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 24] 0x1400e067f: setb sil`
> SET FLAG BYTE — sil

`[ 25] 0x1400e0683: mov r15, rsi`
> MOV — r15, rsi

`[ 26] 0x1400e0686: mov qword ptr [rbp - 0x70], rsi`
> MOV — qword ptr [rbp - 0x70], rsi

`[ 27] 0x1400e068a: movabs rcx, 0xd4a081f5f64475d7`
> LOAD 64-bit constant 0xd4a081f5f64475d7 into rcx

`[ 28] 0x1400e0694: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 29] 0x1400e0696: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 30] 0x1400e0699: seta sil`
> SET FLAG BYTE — sil

`[ 31] 0x1400e069d: mov qword ptr [rbp - 0x80], rsi`
> MOV — qword ptr [rbp - 0x80], rsi

`[ 32] 0x1400e06a1: movabs rcx, 0xadd0f3611c7c468b`
> LOAD 64-bit constant 0xadd0f3611c7c468b into rcx

`[ 33] 0x1400e06ab: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 34] 0x1400e06ad: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 35] 0x1400e06b0: seta dil`
> SET FLAG BYTE — dil

`[ 36] 0x1400e06b4: mov dword ptr [rbp - 8], edi`
> MOV — dword ptr [rbp - 8], edi

`[ 37] 0x1400e06b7: movabs rcx, 0xadd0f3611c7c468c`
> LOAD 64-bit constant 0xadd0f3611c7c468c into rcx

`[ 38] 0x1400e06c1: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 39] 0x1400e06c4: setb cl`
> SET FLAG BYTE — cl

`[ 40] 0x1400e06c7: or cl, sil`
> BITWISE OR — cl, sil

`[ 41] 0x1400e06ca: movzx r13d, cl`
> MOVZX — r13d, cl

`[ 42] 0x1400e06ce: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 43] 0x1400e06d5: sub rdx, r11`
> SUBTRACT — rdx, r11

`[ 44] 0x1400e06d8: mov rcx, rdx`
> MOV — rcx, rdx

`[ 45] 0x1400e06db: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 46] 0x1400e06de: movabs rsi, 0x72c68ca2da4f3732`
> LOAD 64-bit constant 0x72c68ca2da4f3732 into rsi

`[ 47] 0x1400e06e8: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 48] 0x1400e06eb: imul rsi, r13`
> MULTIPLY — rsi, r13 (hash mixing step; produces avalanche)

`[ 49] 0x1400e06ef: add rax, r11`
> ARITHMETIC ADD — rax, r11 (accumulator update)

`[ 50] 0x1400e06f2: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)


## Chain 115: `0x14049ed68` (seed=0x73eb20ae457d2d01)

`[  1] 0x14011a3b7: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14011a3bb: movabs rcx, 0x527490810e34cfe1`
> LOAD 64-bit constant 0x527490810e34cfe1 into rcx (K1 — VIP advancement constant)

`[  3] 0x14011a3c5: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14011a3c8: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14011a3cc: movabs rdx, 0x450122fbc843fd46`
> LOAD 64-bit constant 0x450122fbc843fd46 into rdx (K2 — operand mixing constant)

`[  6] 0x14011a3d6: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14011a3d9: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14011a3e1: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14011a3e9: movabs rax, 0x39a04ed0ac8fe558`
> LOAD 64-bit constant 0x39a04ed0ac8fe558 into rax (K3 — next-handler jump delta)

`[ 10] 0x14011a3f3: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14011a3f6: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x39a04ed0ac8fe558 (handler transition)

`[ 12] 0x140421ffd: jmp 0x1418ef5b7`
> JMP — 0x1418ef5b7

`[ 13] 0x1418ef5b7: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1418ef5b8: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1418ef5bb: sub rsp, 0xa8`
> SUBTRACT — rsp, 0xa8

`[ 16] 0x1418ef5c2: mov r11, qword ptr [r12 + 8]`
> MOV — r11, qword ptr [r12 + 8]

`[ 17] 0x1418ef5c7: mov qword ptr [rbp - 0x28], r11`
> MOV — qword ptr [rbp - 0x28], r11

`[ 18] 0x1418ef5cb: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 19] 0x1418ef5d3: mov rsi, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rsi

`[ 20] 0x1418ef5db: movabs rdi, 0xce7cabfe798739a8`
> LOAD 64-bit constant 0xce7cabfe798739a8 into rdi

`[ 21] 0x1418ef5e5: xor rdi, rsi`
> XOR MIX — rdi, rsi (hash avalanche step)

`[ 22] 0x1418ef5e8: movabs rax, 0x2031203df106e160`
> LOAD 64-bit constant 0x2031203df106e160 into rax

`[ 23] 0x1418ef5f2: cmp rsi, rax`
> COMPARE — rsi, rax (condition flag setup)

`[ 24] 0x1418ef5f5: setb r8b`
> SET FLAG BYTE — r8b

`[ 25] 0x1418ef5f9: movabs rax, 0x2031203df106e15f`
> LOAD 64-bit constant 0x2031203df106e15f into rax

`[ 26] 0x1418ef603: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 27] 0x1418ef605: cmp rsi, rax`
> COMPARE — rsi, rax (condition flag setup)

`[ 28] 0x1418ef608: seta dl`
> SET FLAG BYTE — dl

`[ 29] 0x1418ef60b: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 30] 0x1418ef60f: lea rax, [rbp - 0x58]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x58]

`[ 31] 0x1418ef613: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 32] 0x1418ef616: mov r9, rax`
> MOV — r9, rax

`[ 33] 0x1418ef619: sub r9, rdi`
> SUBTRACT — r9, rdi

`[ 34] 0x1418ef61c: movabs r10, 0xd0de913f19cc32ef`
> LOAD 64-bit constant 0xd0de913f19cc32ef into r10

`[ 35] 0x1418ef626: add r10, r9`
> ARITHMETIC ADD — r10, r9 (accumulator update)

`[ 36] 0x1418ef629: imul r10, rdx`
> MULTIPLY — r10, rdx (hash mixing step; produces avalanche)

`[ 37] 0x1418ef62d: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 38] 0x1418ef630: add rdi, r10`
> ARITHMETIC ADD — rdi, r10 (accumulator update)

`[ 39] 0x1418ef633: mov ebx, esi`
> MOV — ebx, esi

`[ 40] 0x1418ef635: xor bl, 0x3b`
> XOR MIX — bl, 0x3b (hash avalanche step)

`[ 41] 0x1418ef638: add bl, 0x61`
> ARITHMETIC ADD — bl, 0x61 (accumulator update)

`[ 42] 0x1418ef63b: mov r9d, r11d`
> MOV — r9d, r11d

`[ 43] 0x1418ef63e: and r9d, 0xffffff00`
> BITWISE AND — r9d, 0xffffff00

`[ 44] 0x1418ef645: movzx r10d, bl`
> MOVZX — r10d, bl

`[ 45] 0x1418ef649: or r10d, r9d`
> BITWISE OR — r10d, r9d

`[ 46] 0x1418ef64c: movabs rbx, 0x4fac79f8c5b2eaa0`
> LOAD 64-bit constant 0x4fac79f8c5b2eaa0 into rbx

`[ 47] 0x1418ef656: xor rbx, rsi`
> XOR MIX — rbx, rsi (hash avalanche step)

`[ 48] 0x1418ef659: sub rax, rbx`
> SUBTRACT — rax, rbx

`[ 49] 0x1418ef65c: movabs r9, 0x6e49a4028a52717d`
> LOAD 64-bit constant 0x6e49a4028a52717d into r9

`[ 50] 0x1418ef666: add r9, rax`
> ARITHMETIC ADD — r9, rax (accumulator update)


## Chain 116: `0x1403cd90a` (seed=0xec01b4f27537b970)

`[  1] 0x142ae6ad6: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142ae6ada: movabs rcx, 0x865f51eb0baa856`
> LOAD 64-bit constant 0x865f51eb0baa856 into rcx (K1 — VIP advancement constant)

`[  3] 0x142ae6ae4: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142ae6ae7: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142ae6aeb: movabs rdx, 0xc2cdbf8bdc6fb435`
> LOAD 64-bit constant 0xc2cdbf8bdc6fb435 into rdx (K2 — operand mixing constant)

`[  6] 0x142ae6af5: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x142ae6afd: movabs rdx, 0xb0822b14cb53a327`
> LOAD 64-bit constant 0xb0822b14cb53a327 into rdx (K2 — operand mixing constant)

`[  8] 0x142ae6b07: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x142ae6b0a: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x142ae6b12: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x142ae6b1a: movabs rax, 0xb9855eeda4e77d3`
> LOAD 64-bit constant 0xb9855eeda4e77d3 into rax (K3 — next-handler jump delta)

`[ 12] 0x142ae6b24: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x142ae6b27: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xb9855eeda4e77d3 (handler transition)

`[ 14] 0x14041175c: jmp 0x14169714a`
> JMP — 0x14169714a

`[ 15] 0x14169714a: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14169714b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14169714e: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 18] 0x141697155: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 19] 0x14169715d: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 20] 0x141697165: mov r10, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r10

`[ 21] 0x14169716d: movabs r9, 0xad4a32bc8411d896`
> LOAD 64-bit constant 0xad4a32bc8411d896 into r9

`[ 22] 0x141697177: xor r9, r10`
> XOR MIX — r9, r10 (hash avalanche step)

`[ 23] 0x14169717a: movabs rcx, 0xad784c147fb95884`
> LOAD 64-bit constant 0xad784c147fb95884 into rcx

`[ 24] 0x141697184: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 25] 0x141697187: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 26] 0x14169718b: movabs rcx, 0xad784c147fb95883`
> LOAD 64-bit constant 0xad784c147fb95883 into rcx

`[ 27] 0x141697195: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 28] 0x141697198: seta sil`
> SET FLAG BYTE — sil

`[ 29] 0x14169719c: mov byte ptr [rbp - 0x10], sil`
> MOV — byte ptr [rbp - 0x10], sil

`[ 30] 0x1416971a0: movabs rcx, 0x5f0a32d7fdfdd33b`
> LOAD 64-bit constant 0x5f0a32d7fdfdd33b into rcx

`[ 31] 0x1416971aa: xor ebx, ebx`
> XOR MIX — ebx, ebx (hash avalanche step)

`[ 32] 0x1416971ac: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 33] 0x1416971af: seta bl`
> SET FLAG BYTE — bl

`[ 34] 0x1416971b2: movabs rcx, 0x5f0a32d7fdfdd33c`
> LOAD 64-bit constant 0x5f0a32d7fdfdd33c into rcx

`[ 35] 0x1416971bc: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 36] 0x1416971bf: mov qword ptr [rbp - 0x40], r10`
> MOV — qword ptr [rbp - 0x40], r10

`[ 37] 0x1416971c3: mov ecx, 0`
> MOV — ecx, 0

`[ 38] 0x1416971c8: setb cl`
> SET FLAG BYTE — cl

`[ 39] 0x1416971cb: mov qword ptr [rbp - 0xc0], rcx`
> MOV — qword ptr [rbp - 0xc0], rcx

`[ 40] 0x1416971d2: or cl, sil`
> BITWISE OR — cl, sil

`[ 41] 0x1416971d5: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 42] 0x1416971d8: lea rdx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xc8]

`[ 43] 0x1416971df: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 44] 0x1416971e2: mov rsi, rdx`
> MOV — rsi, rdx

`[ 45] 0x1416971e5: sub rsi, r9`
> SUBTRACT — rsi, r9

`[ 46] 0x1416971e8: movabs rdi, 0x31c9d2bbc49a83b1`
> LOAD 64-bit constant 0x31c9d2bbc49a83b1 into rdi

`[ 47] 0x1416971f2: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 48] 0x1416971f5: imul rdi, rcx`
> MULTIPLY — rdi, rcx (hash mixing step; produces avalanche)

`[ 49] 0x1416971f9: add r9, rax`
> ARITHMETIC ADD — r9, rax (accumulator update)

`[ 50] 0x1416971fc: add r9, rdi`
> ARITHMETIC ADD — r9, rdi (accumulator update)


## Chain 117: `0x14039d1f4` (seed=0x5fae2ae5dee2534c)

`[  1] 0x14222798c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142227990: movabs rcx, 0x86eb2397fcc59fcb`
> LOAD 64-bit constant 0x86eb2397fcc59fcb into rcx (K1 — VIP advancement constant)

`[  3] 0x14222799a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14222799d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1422279a1: movabs rdx, 0xa70331a6507eb700`
> LOAD 64-bit constant 0xa70331a6507eb700 into rdx (K2 — operand mixing constant)

`[  6] 0x1422279ab: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1422279b3: movabs rdx, 0x927c7acbfa9e882f`
> LOAD 64-bit constant 0x927c7acbfa9e882f into rdx (K2 — operand mixing constant)

`[  8] 0x1422279bd: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1422279c0: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1422279c8: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1422279d0: movabs rax, 0x1966b182249a3e7a`
> LOAD 64-bit constant 0x1966b182249a3e7a into rax (K3 — next-handler jump delta)

`[ 12] 0x1422279da: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1422279dd: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x1966b182249a3e7a (handler transition)

`[ 14] 0x140426f54: jmp 0x14199c69d`
> JMP — 0x14199c69d

`[ 15] 0x14199c69d: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14199c69e: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14199c6a1: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 18] 0x14199c6a8: mov r15, r12`
> MOV — r15, r12

`[ 19] 0x14199c6ab: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140426f54)

`[ 20] 0x14199c6af: mov qword ptr [rbp - 0x38], rax`
> MOV — qword ptr [rbp - 0x38], rax

`[ 21] 0x14199c6b3: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 22] 0x14199c6b8: mov qword ptr [rbp - 0xa0], rax`
> MOV — qword ptr [rbp - 0xa0], rax

`[ 23] 0x14199c6bf: mov r10, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r10

`[ 24] 0x14199c6c7: mov qword ptr [rbp - 0x98], r10`
> MOV — qword ptr [rbp - 0x98], r10

`[ 25] 0x14199c6ce: mov r9, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r9

`[ 26] 0x14199c6d6: mov r11, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r11 (dispatcher base — adds base to compute next-handler address)

`[ 27] 0x14199c6de: mov r12, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r12

`[ 28] 0x14199c6e6: movabs rcx, 0xd8893a1345f37885`
> LOAD 64-bit constant 0xd8893a1345f37885 into rcx

`[ 29] 0x14199c6f0: xor rcx, r12`
> XOR MIX — rcx, r12 (hash avalanche step)

`[ 30] 0x14199c6f3: movabs rax, 0x3b4ad6f46d8e5c71`
> LOAD 64-bit constant 0x3b4ad6f46d8e5c71 into rax

`[ 31] 0x14199c6fd: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 32] 0x14199c6ff: cmp r12, rax`
> COMPARE — r12, rax (condition flag setup)

`[ 33] 0x14199c702: seta dl`
> SET FLAG BYTE — dl

`[ 34] 0x14199c705: mov rbx, rdx`
> MOV — rbx, rdx

`[ 35] 0x14199c708: lea rax, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xc0]

`[ 36] 0x14199c70f: mov rdx, rax`
> MOV — rdx, rax

`[ 37] 0x14199c712: sub rdx, r9`
> SUBTRACT — rdx, r9

`[ 38] 0x14199c715: mov rdi, rdx`
> MOV — rdi, rdx

`[ 39] 0x14199c718: sub rdi, rcx`
> SUBTRACT — rdi, rcx

`[ 40] 0x14199c71b: movabs r8, 0xe2a7b4ac3e0165ec`
> LOAD 64-bit constant 0xe2a7b4ac3e0165ec into r8

`[ 41] 0x14199c725: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)

`[ 42] 0x14199c728: mov rsi, qword ptr [r15 + 0xf0]`
> MOV — rsi, qword ptr [r15 + 0xf0]

`[ 43] 0x14199c72f: mov qword ptr [rbp - 0x30], rsi`
> MOV — qword ptr [rbp - 0x30], rsi

`[ 44] 0x14199c733: imul r8, rbx`
> MULTIPLY — r8, rbx (hash mixing step; produces avalanche)

`[ 45] 0x14199c737: mov r13, rbx`
> MOV — r13, rbx

`[ 46] 0x14199c73a: add rcx, r9`
> ARITHMETIC ADD — rcx, r9 (accumulator update)

`[ 47] 0x14199c73d: add rcx, r8`
> ARITHMETIC ADD — rcx, r8 (accumulator update)

`[ 48] 0x14199c740: mov rsi, qword ptr [r15 + 0x150]`
> MOV — rsi, qword ptr [r15 + 0x150]

`[ 49] 0x14199c747: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 50] 0x14199c74b: mov rdi, qword ptr [r15 + 0x158]`
> MOV — rdi, qword ptr [r15 + 0x158]


## Chain 118: `0x1403cc624` (seed=0xdfb68de2ad56eb15)

`[  1] 0x141cf2b78: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141cf2b7c: movabs rcx, 0x3028596a2d9b40dc`
> LOAD 64-bit constant 0x3028596a2d9b40dc into rcx (K1 — VIP advancement constant)

`[  3] 0x141cf2b86: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141cf2b89: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141cf2b8d: movabs rdx, 0xf348e4588835e266`
> LOAD 64-bit constant 0xf348e4588835e266 into rdx (K2 — operand mixing constant)

`[  6] 0x141cf2b97: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141cf2b9f: movabs rdx, 0xa04b865e06a98628`
> LOAD 64-bit constant 0xa04b865e06a98628 into rdx (K2 — operand mixing constant)

`[  8] 0x141cf2ba9: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141cf2bac: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x141cf2bb4: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141cf2bbc: movabs rax, 0xf02118b3254ea483`
> LOAD 64-bit constant 0xf02118b3254ea483 into rax (K3 — next-handler jump delta)

`[ 12] 0x141cf2bc6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141cf2bc9: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf02118b3254ea483 (handler transition)

`[ 14] 0x140410e37: jmp 0x14167ea88`
> JMP — 0x14167ea88

`[ 15] 0x14167ea88: push rbp`
> PUSH to stack — rbp

`[ 16] 0x14167ea89: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14167ea8c: sub rsp, 0xe8`
> SUBTRACT — rsp, 0xe8

`[ 18] 0x14167ea93: mov r11, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r11

`[ 19] 0x14167ea9b: movabs rax, 0xe1a251687af3dcfd`
> LOAD 64-bit constant 0xe1a251687af3dcfd into rax

`[ 20] 0x14167eaa5: xor rax, r11`
> XOR MIX — rax, r11 (hash avalanche step)

`[ 21] 0x14167eaa8: movabs rcx, 0xadd07e5253b11408`
> LOAD 64-bit constant 0xadd07e5253b11408 into rcx

`[ 22] 0x14167eab2: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 23] 0x14167eab5: setb byte ptr [rbp - 0x10]`
> SET FLAG BYTE — byte ptr [rbp - 0x10]

`[ 24] 0x14167eab9: movabs rcx, 0xadd07e5253b11407`
> LOAD 64-bit constant 0xadd07e5253b11407 into rcx

`[ 25] 0x14167eac3: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 26] 0x14167eac6: seta bl`
> SET FLAG BYTE — bl

`[ 27] 0x14167eac9: mov byte ptr [rbp - 4], bl`
> MOV — byte ptr [rbp - 4], bl

`[ 28] 0x14167eacc: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 29] 0x14167ead4: movabs rcx, 0x5242f70c243c6ccf`
> LOAD 64-bit constant 0x5242f70c243c6ccf into rcx

`[ 30] 0x14167eade: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 31] 0x14167eae0: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 32] 0x14167eae3: seta sil`
> SET FLAG BYTE — sil

`[ 33] 0x14167eae7: mov dword ptr [rbp - 0x2c], esi`
> MOV — dword ptr [rbp - 0x2c], esi

`[ 34] 0x14167eaea: movabs rcx, 0x5242f70c243c6cd0`
> LOAD 64-bit constant 0x5242f70c243c6cd0 into rcx

`[ 35] 0x14167eaf4: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 36] 0x14167eaf7: setb cl`
> SET FLAG BYTE — cl

`[ 37] 0x14167eafa: mov byte ptr [rbp - 2], cl`
> MOV — byte ptr [rbp - 2], cl

`[ 38] 0x14167eafd: or cl, bl`
> BITWISE OR — cl, bl

`[ 39] 0x14167eaff: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 40] 0x14167eb02: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 41] 0x14167eb0a: mov r13, r12`
> MOV — r13, r12

`[ 42] 0x14167eb0d: mov qword ptr [rbp - 0x50], r12`
> MOV — qword ptr [rbp - 0x50], r12

`[ 43] 0x14167eb11: lea rdx, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xe8]

`[ 44] 0x14167eb18: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 45] 0x14167eb1b: movabs rsi, 0x61a04528cef3adb8`
> LOAD 64-bit constant 0x61a04528cef3adb8 into rsi

`[ 46] 0x14167eb25: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 47] 0x14167eb28: imul rsi, rcx`
> MULTIPLY — rsi, rcx (hash mixing step; produces avalanche)

`[ 48] 0x14167eb2c: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 49] 0x14167eb2f: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 50] 0x14167eb33: movabs rsi, 0x7ffffffff`
> LOAD 64-bit constant 0x7ffffffff into rsi


## Chain 119: `0x14039cec0` (seed=0xff00a686d276f2d6)

`[  1] 0x140228713: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140228717: movabs rcx, 0x54baafb6d4599eef`
> LOAD 64-bit constant 0x54baafb6d4599eef into rcx (K1 — VIP advancement constant)

`[  3] 0x140228721: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140228724: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140228728: movabs rdx, 0x41f7b147d6de6995`
> LOAD 64-bit constant 0x41f7b147d6de6995 into rdx (K2 — operand mixing constant)

`[  6] 0x140228732: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140228735: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14022873d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140228745: movabs rax, 0xac44a9c2596c407c`
> LOAD 64-bit constant 0xac44a9c2596c407c into rax (K3 — next-handler jump delta)

`[ 10] 0x14022874f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140228752: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xac44a9c2596c407c (handler transition)

`[ 12] 0x1403d1004: jmp 0x140d78479`
> JMP — 0x140d78479

`[ 13] 0x140d78479: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140d7847a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140d7847d: sub rsp, 0xa0`
> SUBTRACT — rsp, 0xa0

`[ 16] 0x140d78484: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 17] 0x140d7848c: mov rdx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rdx

`[ 18] 0x140d78494: mov rdi, r12`
> MOV — rdi, r12

`[ 19] 0x140d78497: movabs rcx, 0xc37099479e9d6082`
> LOAD 64-bit constant 0xc37099479e9d6082 into rcx

`[ 20] 0x140d784a1: xor rcx, rdx`
> XOR MIX — rcx, rdx (hash avalanche step)

`[ 21] 0x140d784a4: movabs rax, 0x590c251ea6c33dc7`
> LOAD 64-bit constant 0x590c251ea6c33dc7 into rax

`[ 22] 0x140d784ae: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 23] 0x140d784b0: cmp rdx, rax`
> COMPARE — rdx, rax (condition flag setup)

`[ 24] 0x140d784b3: mov r12, rdx`
> MOV — r12, rdx

`[ 25] 0x140d784b6: seta sil`
> SET FLAG BYTE — sil

`[ 26] 0x140d784ba: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 27] 0x140d784be: add rcx, qword ptr [rdi + 0xa8]`
> ARITHMETIC ADD — rcx, qword ptr [rdi + 0xa8] (accumulator update)

`[ 28] 0x140d784c5: lea rdx, [rbp - 0xa0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xa0]

`[ 29] 0x140d784cc: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 30] 0x140d784cf: movabs rax, 0x8388ce8937c83ce1`
> LOAD 64-bit constant 0x8388ce8937c83ce1 into rax

`[ 31] 0x140d784d9: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 32] 0x140d784dc: imul rax, rsi`
> MULTIPLY — rax, rsi (hash mixing step; produces avalanche)

`[ 33] 0x140d784e0: movabs rsi, 0x98446211f6d858a5`
> LOAD 64-bit constant 0x98446211f6d858a5 into rsi

`[ 34] 0x140d784ea: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 35] 0x140d784ec: cmp r12, rsi`
> COMPARE — r12, rsi (condition flag setup)

`[ 36] 0x140d784ef: seta dl`
> SET FLAG BYTE — dl

`[ 37] 0x140d784f2: mov r9, rdi`
> MOV — r9, rdi

`[ 38] 0x140d784f5: mov qword ptr [rbp - 0x28], rdi`
> MOV — qword ptr [rbp - 0x28], rdi

`[ 39] 0x140d784f9: mov rsi, qword ptr [rdi + 0x100]`
> MOV — rsi, qword ptr [rdi + 0x100]

`[ 40] 0x140d78500: movabs rdi, 0x785d170cd318fa93`
> LOAD 64-bit constant 0x785d170cd318fa93 into rdi

`[ 41] 0x140d7850a: xor rdi, r12`
> XOR MIX — rdi, r12 (hash avalanche step)

`[ 42] 0x140d7850d: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 43] 0x140d78510: add rsi, qword ptr [r9 + 0x150]`
> ARITHMETIC ADD — rsi, qword ptr [r9 + 0x150] (accumulator update)

`[ 44] 0x140d78517: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 45] 0x140d7851a: sub rsi, rax`
> SUBTRACT — rsi, rax

`[ 46] 0x140d7851d: movabs rdi, 0xb8e9f12122af2a5f`
> LOAD 64-bit constant 0xb8e9f12122af2a5f into rdi

`[ 47] 0x140d78527: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 48] 0x140d7852a: imul rdi, rdx`
> MULTIPLY — rdi, rdx (hash mixing step; produces avalanche)

`[ 49] 0x140d7852e: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 50] 0x140d78531: add rax, rdi`
> ARITHMETIC ADD — rax, rdi (accumulator update)


## Chain 120: `0x140480fd8` (seed=0xec4b4f814fc79b94)

`[  1] 0x1427adcd4: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1427adcd8: movabs rcx, 0x70de0f6fff9ff4f3`
> LOAD 64-bit constant 0x70de0f6fff9ff4f3 into rcx (K1 — VIP advancement constant)

`[  3] 0x1427adce2: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1427adce5: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1427adce9: movabs rdx, 0x766701ca6f3cb18c`
> LOAD 64-bit constant 0x766701ca6f3cb18c into rdx (K2 — operand mixing constant)

`[  6] 0x1427adcf3: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1427adcfb: movabs rdx, 0x45749f09c032e11f`
> LOAD 64-bit constant 0x45749f09c032e11f into rdx (K2 — operand mixing constant)

`[  8] 0x1427add05: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1427add08: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1427add10: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1427add18: movabs rax, 0xa2d6a10eb0e2155b`
> LOAD 64-bit constant 0xa2d6a10eb0e2155b into rax (K3 — next-handler jump delta)

`[ 12] 0x1427add22: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1427add25: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa2d6a10eb0e2155b (handler transition)

`[ 14] 0x14049e3a5: jmp 0x142be4086`
> JMP — 0x142be4086

`[ 15] 0x142be4086: push rbp`
> PUSH to stack — rbp

`[ 16] 0x142be4087: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x142be408a: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 18] 0x142be4091: mov r10, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r10

`[ 19] 0x142be4099: mov rsi, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rsi

`[ 20] 0x142be40a1: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 21] 0x142be40a5: movabs rax, 0x462e392efb9dd082`
> LOAD 64-bit constant 0x462e392efb9dd082 into rax

`[ 22] 0x142be40af: xor rax, rsi`
> XOR MIX — rax, rsi (hash avalanche step)

`[ 23] 0x142be40b2: movabs rcx, 0x6586c91c2413f73a`
> LOAD 64-bit constant 0x6586c91c2413f73a into rcx

`[ 24] 0x142be40bc: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 25] 0x142be40bf: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 26] 0x142be40c3: movabs rcx, 0x6586c91c2413f739`
> LOAD 64-bit constant 0x6586c91c2413f739 into rcx

`[ 27] 0x142be40cd: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 28] 0x142be40cf: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 29] 0x142be40d2: seta dil`
> SET FLAG BYTE — dil

`[ 30] 0x142be40d6: mov qword ptr [rbp - 0x18], rdi`
> MOV — qword ptr [rbp - 0x18], rdi

`[ 31] 0x142be40da: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 32] 0x142be40e2: lea rcx, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xd0]

`[ 33] 0x142be40e9: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 34] 0x142be40ec: movabs rsi, 0x7791d7a5f467ac29`
> LOAD 64-bit constant 0x7791d7a5f467ac29 into rsi

`[ 35] 0x142be40f6: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 36] 0x142be40f9: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)

`[ 37] 0x142be40fd: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 38] 0x142be4100: mov qword ptr [rbp - 0xc8], rsi`
> MOV — qword ptr [rbp - 0xc8], rsi

`[ 39] 0x142be4107: mov eax, 0x7fffffff`
> MOV — eax, 0x7fffffff

`[ 40] 0x142be410c: mov rcx, r10`
> MOV — rcx, r10

`[ 41] 0x142be410f: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 42] 0x142be4112: imul rsi, rcx, 0x55a58561`
> MULTIPLY — rsi, rcx, 0x55a58561 (hash mixing step; produces avalanche)

`[ 43] 0x142be4119: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 44] 0x142be411d: mov r8, r10`
> MOV — r8, r10

`[ 45] 0x142be4120: mov qword ptr [rbp - 0xc0], r10`
> MOV — qword ptr [rbp - 0xc0], r10

`[ 46] 0x142be4127: shr r8, 0x1f`
> BIT SHIFT — r8, 0x1f (hash avalanche step)

`[ 47] 0x142be412b: and r8, rax`
> BITWISE AND — r8, rax

`[ 48] 0x142be412e: mov qword ptr [rbp - 0x80], r12`
> MOV — qword ptr [rbp - 0x80], r12

`[ 49] 0x142be4132: imul r12, r8, 0x55a58561`
> MULTIPLY — r12, r8, 0x55a58561 (hash mixing step; produces avalanche)

`[ 50] 0x142be4139: mov rdx, r12`
> MOV — rdx, r12


## Chain 121: `0x1403e3e7c` (seed=0x71e08617a1c6cf97)

`[  1] 0x1428f54c0: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1428f54c4: movabs rcx, 0x450e66cff688cd5e`
> LOAD 64-bit constant 0x450e66cff688cd5e into rcx (K1 — VIP advancement constant)

`[  3] 0x1428f54ce: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1428f54d1: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1428f54d5: movabs rdx, 0x3d7da59208193468`
> LOAD 64-bit constant 0x3d7da59208193468 into rdx (K2 — operand mixing constant)

`[  6] 0x1428f54df: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1428f54e2: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1428f54ea: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1428f54f2: movabs rax, 0x4911131867f01e20`
> LOAD 64-bit constant 0x4911131867f01e20 into rax (K3 — next-handler jump delta)

`[ 10] 0x1428f54fc: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1428f54ff: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x4911131867f01e20 (handler transition)

`[ 12] 0x1403ff8d8: jmp 0x1413d7d56`
> JMP — 0x1413d7d56

`[ 13] 0x1413d7d56: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1413d7d57: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1413d7d5a: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x1413d7d61: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 17] 0x1413d7d69: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 18] 0x1413d7d71: movabs rcx, 0x59f7f98153c75fdd`
> LOAD 64-bit constant 0x59f7f98153c75fdd into rcx

`[ 19] 0x1413d7d7b: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 20] 0x1413d7d7d: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 21] 0x1413d7d80: seta dl`
> SET FLAG BYTE — dl

`[ 22] 0x1413d7d83: mov rdi, rdx`
> MOV — rdi, rdx

`[ 23] 0x1413d7d86: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 24] 0x1413d7d8a: movabs rdx, 0x5276e00f45bca66a`
> LOAD 64-bit constant 0x5276e00f45bca66a into rdx

`[ 25] 0x1413d7d94: xor rdx, r13`
> XOR MIX — rdx, r13 (hash avalanche step)

`[ 26] 0x1413d7d97: lea rsi, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xd0]

`[ 27] 0x1413d7d9e: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 28] 0x1413d7da1: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 29] 0x1413d7da4: movabs rcx, 0xdd25fef8e7aa8e33`
> LOAD 64-bit constant 0xdd25fef8e7aa8e33 into rcx

`[ 30] 0x1413d7dae: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 31] 0x1413d7db1: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 32] 0x1413d7db5: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 33] 0x1413d7db8: mov rdi, rsi`
> MOV — rdi, rsi

`[ 34] 0x1413d7dbb: movabs rdx, 0x8378ec40d130b8f2`
> LOAD 64-bit constant 0x8378ec40d130b8f2 into rdx

`[ 35] 0x1413d7dc5: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 36] 0x1413d7dc8: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 37] 0x1413d7dcc: movabs rdx, 0x8378ec40d130b8f1`
> LOAD 64-bit constant 0x8378ec40d130b8f1 into rdx

`[ 38] 0x1413d7dd6: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 39] 0x1413d7dd8: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 40] 0x1413d7ddb: seta sil`
> SET FLAG BYTE — sil

`[ 41] 0x1413d7ddf: mov r8, rsi`
> MOV — r8, rsi

`[ 42] 0x1413d7de2: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 43] 0x1413d7de6: movabs rdx, 0xa9daf019e91e9628`
> LOAD 64-bit constant 0xa9daf019e91e9628 into rdx

`[ 44] 0x1413d7df0: xor rdx, r13`
> XOR MIX — rdx, r13 (hash avalanche step)

`[ 45] 0x1413d7df3: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 46] 0x1413d7df6: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 47] 0x1413d7df9: movabs rsi, 0xf97b244fbf016a31`
> LOAD 64-bit constant 0xf97b244fbf016a31 into rsi

`[ 48] 0x1413d7e03: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 49] 0x1413d7e06: imul rsi, r8`
> MULTIPLY — rsi, r8 (hash mixing step; produces avalanche)

`[ 50] 0x1413d7e0a: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)


## Chain 122: `0x1404463ae` (seed=0xa25de25e2146c363)

`[  1] 0x1411a89eb: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1411a89ef: movabs rcx, 0x14910a897708d992`
> LOAD 64-bit constant 0x14910a897708d992 into rcx (K1 — VIP advancement constant)

`[  3] 0x1411a89f9: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1411a89fc: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1411a8a00: movabs rdx, 0x4e1fdfee50179cba`
> LOAD 64-bit constant 0x4e1fdfee50179cba into rdx (K2 — operand mixing constant)

`[  6] 0x1411a8a0a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1411a8a0d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1411a8a15: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1411a8a1d: movabs rax, 0x4911131867f01e20`
> LOAD 64-bit constant 0x4911131867f01e20 into rax (K3 — next-handler jump delta)

`[ 10] 0x1411a8a27: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1411a8a2a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x4911131867f01e20 (handler transition)

`[ 12] 0x1403ff8d8: jmp 0x1413d7d56`
> JMP — 0x1413d7d56

`[ 13] 0x1413d7d56: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1413d7d57: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1413d7d5a: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x1413d7d61: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 17] 0x1413d7d69: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 18] 0x1413d7d71: movabs rcx, 0x59f7f98153c75fdd`
> LOAD 64-bit constant 0x59f7f98153c75fdd into rcx

`[ 19] 0x1413d7d7b: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 20] 0x1413d7d7d: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 21] 0x1413d7d80: seta dl`
> SET FLAG BYTE — dl

`[ 22] 0x1413d7d83: mov rdi, rdx`
> MOV — rdi, rdx

`[ 23] 0x1413d7d86: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 24] 0x1413d7d8a: movabs rdx, 0x5276e00f45bca66a`
> LOAD 64-bit constant 0x5276e00f45bca66a into rdx

`[ 25] 0x1413d7d94: xor rdx, r13`
> XOR MIX — rdx, r13 (hash avalanche step)

`[ 26] 0x1413d7d97: lea rsi, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xd0]

`[ 27] 0x1413d7d9e: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 28] 0x1413d7da1: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 29] 0x1413d7da4: movabs rcx, 0xdd25fef8e7aa8e33`
> LOAD 64-bit constant 0xdd25fef8e7aa8e33 into rcx

`[ 30] 0x1413d7dae: add rcx, rdx`
> ARITHMETIC ADD — rcx, rdx (accumulator update)

`[ 31] 0x1413d7db1: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 32] 0x1413d7db5: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 33] 0x1413d7db8: mov rdi, rsi`
> MOV — rdi, rsi

`[ 34] 0x1413d7dbb: movabs rdx, 0x8378ec40d130b8f2`
> LOAD 64-bit constant 0x8378ec40d130b8f2 into rdx

`[ 35] 0x1413d7dc5: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 36] 0x1413d7dc8: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 37] 0x1413d7dcc: movabs rdx, 0x8378ec40d130b8f1`
> LOAD 64-bit constant 0x8378ec40d130b8f1 into rdx

`[ 38] 0x1413d7dd6: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 39] 0x1413d7dd8: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 40] 0x1413d7ddb: seta sil`
> SET FLAG BYTE — sil

`[ 41] 0x1413d7ddf: mov r8, rsi`
> MOV — r8, rsi

`[ 42] 0x1413d7de2: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 43] 0x1413d7de6: movabs rdx, 0xa9daf019e91e9628`
> LOAD 64-bit constant 0xa9daf019e91e9628 into rdx

`[ 44] 0x1413d7df0: xor rdx, r13`
> XOR MIX — rdx, r13 (hash avalanche step)

`[ 45] 0x1413d7df3: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 46] 0x1413d7df6: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 47] 0x1413d7df9: movabs rsi, 0xf97b244fbf016a31`
> LOAD 64-bit constant 0xf97b244fbf016a31 into rsi

`[ 48] 0x1413d7e03: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 49] 0x1413d7e06: imul rsi, r8`
> MULTIPLY — rsi, r8 (hash mixing step; produces avalanche)

`[ 50] 0x1413d7e0a: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)


## Chain 123: `0x14039729a` (seed=0x751577258558a43b)

`[  1] 0x1422f47ad: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1422f47b1: movabs rcx, 0xdf3cd2627d7a1e77`
> LOAD 64-bit constant 0xdf3cd2627d7a1e77 into rcx (K1 — VIP advancement constant)

`[  3] 0x1422f47bb: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1422f47be: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1422f47c2: movabs rdx, 0xf859e1ed26389de6`
> LOAD 64-bit constant 0xf859e1ed26389de6 into rdx (K2 — operand mixing constant)

`[  6] 0x1422f47cc: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1422f47cf: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1422f47d7: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1422f47df: movabs rax, 0xabadb677fd69fc99`
> LOAD 64-bit constant 0xabadb677fd69fc99 into rax (K3 — next-handler jump delta)

`[ 10] 0x1422f47e9: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1422f47ec: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xabadb677fd69fc99 (handler transition)

`[ 12] 0x1403cfd0e: jmp 0x140d5039c`
> JMP — 0x140d5039c

`[ 13] 0x140d5039c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140d5039d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140d503a0: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x140d503a7: mov r13, r12`
> MOV — r13, r12

`[ 17] 0x140d503aa: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 18] 0x140d503b2: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x140d503ba: mov qword ptr [rbp - 0xa8], r8`
> MOV — qword ptr [rbp - 0xa8], r8

`[ 20] 0x140d503c1: mov rbx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rbx

`[ 21] 0x140d503c9: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 22] 0x140d503d1: movabs r9, 0xf6107c5a00e44b78`
> LOAD 64-bit constant 0xf6107c5a00e44b78 into r9

`[ 23] 0x140d503db: xor r9, r15`
> XOR MIX — r9, r15 (hash avalanche step)

`[ 24] 0x140d503de: movabs rax, 0x701e6114ab85b72b`
> LOAD 64-bit constant 0x701e6114ab85b72b into rax

`[ 25] 0x140d503e8: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 26] 0x140d503ea: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 27] 0x140d503ed: seta dl`
> SET FLAG BYTE — dl

`[ 28] 0x140d503f0: lea rcx, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb0]

`[ 29] 0x140d503f7: sub rcx, r11`
> SUBTRACT — rcx, r11

`[ 30] 0x140d503fa: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 31] 0x140d503fd: movabs rax, 0x9b7f2548ab750951`
> LOAD 64-bit constant 0x9b7f2548ab750951 into rax

`[ 32] 0x140d50407: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 33] 0x140d5040a: imul rax, rdx`
> MULTIPLY — rax, rdx (hash mixing step; produces avalanche)

`[ 34] 0x140d5040e: movabs rcx, 0xc3c14950941b5680`
> LOAD 64-bit constant 0xc3c14950941b5680 into rcx

`[ 35] 0x140d50418: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 36] 0x140d5041b: setb byte ptr [rbp - 0x10]`
> SET FLAG BYTE — byte ptr [rbp - 0x10]

`[ 37] 0x140d5041f: movabs rcx, 0xc3c14950941b567f`
> LOAD 64-bit constant 0xc3c14950941b567f into rcx

`[ 38] 0x140d50429: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 39] 0x140d5042b: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 40] 0x140d5042e: seta sil`
> SET FLAG BYTE — sil

`[ 41] 0x140d50432: movabs rcx, 0xc7d1f60a131a14e5`
> LOAD 64-bit constant 0xc7d1f60a131a14e5 into rcx

`[ 42] 0x140d5043c: xor rcx, r15`
> XOR MIX — rcx, r15 (hash avalanche step)

`[ 43] 0x140d5043f: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 44] 0x140d50442: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 45] 0x140d50445: movabs rdi, 0x61e42294ddf9e721`
> LOAD 64-bit constant 0x61e42294ddf9e721 into rdi

`[ 46] 0x140d5044f: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 47] 0x140d50452: imul rdi, rsi`
> MULTIPLY — rdi, rsi (hash mixing step; produces avalanche)

`[ 48] 0x140d50456: add r9, r11`
> ARITHMETIC ADD — r9, r11 (accumulator update)

`[ 49] 0x140d50459: mov r14, r11`
> MOV — r14, r11

`[ 50] 0x140d5045c: mov qword ptr [rbp - 8], r11`
> MOV — qword ptr [rbp - 8], r11


## Chain 124: `0x1404325df` (seed=0xfa772f53b987d17)

`[  1] 0x141fb0ce3: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141fb0ce7: movabs rcx, 0x44aad692c73a459b`
> LOAD 64-bit constant 0x44aad692c73a459b into rcx (K1 — VIP advancement constant)

`[  3] 0x141fb0cf1: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141fb0cf4: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141fb0cf8: movabs rdx, 0xeea381c4a2c8b9c6`
> LOAD 64-bit constant 0xeea381c4a2c8b9c6 into rdx (K2 — operand mixing constant)

`[  6] 0x141fb0d02: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141fb0d05: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141fb0d0d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141fb0d15: movabs rax, 0xabadb677fd69fc99`
> LOAD 64-bit constant 0xabadb677fd69fc99 into rax (K3 — next-handler jump delta)

`[ 10] 0x141fb0d1f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141fb0d22: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xabadb677fd69fc99 (handler transition)

`[ 12] 0x1403cfd0e: jmp 0x140d5039c`
> JMP — 0x140d5039c

`[ 13] 0x140d5039c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x140d5039d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x140d503a0: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x140d503a7: mov r13, r12`
> MOV — r13, r12

`[ 17] 0x140d503aa: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 18] 0x140d503b2: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x140d503ba: mov qword ptr [rbp - 0xa8], r8`
> MOV — qword ptr [rbp - 0xa8], r8

`[ 20] 0x140d503c1: mov rbx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rbx

`[ 21] 0x140d503c9: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 22] 0x140d503d1: movabs r9, 0xf6107c5a00e44b78`
> LOAD 64-bit constant 0xf6107c5a00e44b78 into r9

`[ 23] 0x140d503db: xor r9, r15`
> XOR MIX — r9, r15 (hash avalanche step)

`[ 24] 0x140d503de: movabs rax, 0x701e6114ab85b72b`
> LOAD 64-bit constant 0x701e6114ab85b72b into rax

`[ 25] 0x140d503e8: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 26] 0x140d503ea: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 27] 0x140d503ed: seta dl`
> SET FLAG BYTE — dl

`[ 28] 0x140d503f0: lea rcx, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb0]

`[ 29] 0x140d503f7: sub rcx, r11`
> SUBTRACT — rcx, r11

`[ 30] 0x140d503fa: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 31] 0x140d503fd: movabs rax, 0x9b7f2548ab750951`
> LOAD 64-bit constant 0x9b7f2548ab750951 into rax

`[ 32] 0x140d50407: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 33] 0x140d5040a: imul rax, rdx`
> MULTIPLY — rax, rdx (hash mixing step; produces avalanche)

`[ 34] 0x140d5040e: movabs rcx, 0xc3c14950941b5680`
> LOAD 64-bit constant 0xc3c14950941b5680 into rcx

`[ 35] 0x140d50418: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 36] 0x140d5041b: setb byte ptr [rbp - 0x10]`
> SET FLAG BYTE — byte ptr [rbp - 0x10]

`[ 37] 0x140d5041f: movabs rcx, 0xc3c14950941b567f`
> LOAD 64-bit constant 0xc3c14950941b567f into rcx

`[ 38] 0x140d50429: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 39] 0x140d5042b: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 40] 0x140d5042e: seta sil`
> SET FLAG BYTE — sil

`[ 41] 0x140d50432: movabs rcx, 0xc7d1f60a131a14e5`
> LOAD 64-bit constant 0xc7d1f60a131a14e5 into rcx

`[ 42] 0x140d5043c: xor rcx, r15`
> XOR MIX — rcx, r15 (hash avalanche step)

`[ 43] 0x140d5043f: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 44] 0x140d50442: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 45] 0x140d50445: movabs rdi, 0x61e42294ddf9e721`
> LOAD 64-bit constant 0x61e42294ddf9e721 into rdi

`[ 46] 0x140d5044f: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 47] 0x140d50452: imul rdi, rsi`
> MULTIPLY — rdi, rsi (hash mixing step; produces avalanche)

`[ 48] 0x140d50456: add r9, r11`
> ARITHMETIC ADD — r9, r11 (accumulator update)

`[ 49] 0x140d50459: mov r14, r11`
> MOV — r14, r11

`[ 50] 0x140d5045c: mov qword ptr [rbp - 8], r11`
> MOV — qword ptr [rbp - 8], r11


## Chain 125: `0x1403e61eb` (seed=0xd02d7386a4dc2988)

`[  1] 0x141dfac4b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141dfac4f: movabs rcx, 0x2ef12d37564cc9c6`
> LOAD 64-bit constant 0x2ef12d37564cc9c6 into rcx (K1 — VIP advancement constant)

`[  3] 0x141dfac59: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141dfac5c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141dfac60: movabs rdx, 0x87a11d5307fa042f`
> LOAD 64-bit constant 0x87a11d5307fa042f into rdx (K2 — operand mixing constant)

`[  6] 0x141dfac6a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141dfac6d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141dfac75: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141dfac7d: movabs rax, 0xe15f42051bc215`
> LOAD 64-bit constant 0xe15f42051bc215 into rax (K3 — next-handler jump delta)

`[ 10] 0x141dfac87: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141dfac8a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe15f42051bc215 (handler transition)

`[ 12] 0x14044f326: jmp 0x142054ea0`
> JMP — 0x142054ea0

`[ 13] 0x142054ea0: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142054ea1: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142054ea4: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 16] 0x142054eab: mov rcx, r12`
> MOV — rcx, r12

`[ 17] 0x142054eae: mov r12, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r12

`[ 18] 0x142054eb6: mov rax, qword ptr [rcx + 0x158]`
> MOV — rax, qword ptr [rcx + 0x158]

`[ 19] 0x142054ebd: mov r15, rcx`
> MOV — r15, rcx

`[ 20] 0x142054ec0: mov edx, 0x7ffffff`
> MOV — edx, 0x7ffffff

`[ 21] 0x142054ec5: mov ecx, eax`
> MOV — ecx, eax

`[ 22] 0x142054ec7: and ecx, edx`
> BITWISE AND — ecx, edx

`[ 23] 0x142054ec9: lea r11d, [rax + 8]`
> COMPUTE EFFECTIVE ADDRESS — r11d, [rax + 8]

`[ 24] 0x142054ecd: and r11d, edx`
> BITWISE AND — r11d, edx

`[ 25] 0x142054ed0: mov rsi, rax`
> MOV — rsi, rax

`[ 26] 0x142054ed3: mov qword ptr [rbp - 0xa8], rax`
> MOV — qword ptr [rbp - 0xa8], rax

`[ 27] 0x142054eda: shr rsi, 0x1b`
> BIT SHIFT — rsi, 0x1b (hash avalanche step)

`[ 28] 0x142054ede: mov edi, esi`
> MOV — edi, esi

`[ 29] 0x142054ee0: and edi, edx`
> BITWISE AND — edi, edx

`[ 30] 0x142054ee2: cmp r11d, ecx`
> COMPARE — r11d, ecx (condition flag setup)

`[ 31] 0x142054ee5: adc esi, 0`
> ADC — esi, 0

`[ 32] 0x142054ee8: mov ecx, esi`
> MOV — ecx, esi

`[ 33] 0x142054eea: and ecx, edx`
> BITWISE AND — ecx, edx

`[ 34] 0x142054eec: shl rsi, 0x1b`
> BIT SHIFT — rsi, 0x1b (hash avalanche step)

`[ 35] 0x142054ef0: or r11, rsi`
> BITWISE OR — r11, rsi

`[ 36] 0x142054ef3: mov rsi, rax`
> MOV — rsi, rax

`[ 37] 0x142054ef6: shr rsi, 0x36`
> BIT SHIFT — rsi, 0x36 (hash avalanche step)

`[ 38] 0x142054efa: cmp ecx, edi`
> COMPARE — ecx, edi (condition flag setup)

`[ 39] 0x142054efc: adc si, 0`
> ADC — si, 0

`[ 40] 0x142054f00: movzx esi, si`
> MOVZX — esi, si

`[ 41] 0x142054f03: shl rsi, 0x36`
> BIT SHIFT — rsi, 0x36 (hash avalanche step)

`[ 42] 0x142054f07: movabs rax, 0x3fffffffffffff`
> LOAD 64-bit constant 0x3fffffffffffff into rax

`[ 43] 0x142054f11: movzx r8d, r12b`
> MOVZX — r8d, r12b

`[ 44] 0x142054f15: movabs r9, 0xd5b8d3b24ae8b373`
> LOAD 64-bit constant 0xd5b8d3b24ae8b373 into r9

`[ 45] 0x142054f1f: mov r10, r8`
> MOV — r10, r8

`[ 46] 0x142054f22: xor r10, r9`
> XOR MIX — r10, r9 (hash avalanche step)

`[ 47] 0x142054f25: imul r10, r9`
> MULTIPLY — r10, r9 (hash mixing step; produces avalanche)

`[ 48] 0x142054f29: mov rcx, r10`
> MOV — rcx, r10

`[ 49] 0x142054f2c: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 50] 0x142054f30: mov rdi, r10`
> MOV — rdi, r10


## Chain 126: `0x1403d092e` (seed=0x7bf266f3619b4c3)

`[  1] 0x1412ba72b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1412ba72f: movabs rcx, 0xf73b43725fa0c822`
> LOAD 64-bit constant 0xf73b43725fa0c822 into rcx (K1 — VIP advancement constant)

`[  3] 0x1412ba739: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1412ba73c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1412ba740: movabs rdx, 0xa1130a228f801da8`
> LOAD 64-bit constant 0xa1130a228f801da8 into rdx (K2 — operand mixing constant)

`[  6] 0x1412ba74a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1412ba74d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1412ba755: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1412ba75d: movabs rax, 0x105961e6a8f1df9`
> LOAD 64-bit constant 0x105961e6a8f1df9 into rax (K3 — next-handler jump delta)

`[ 10] 0x1412ba767: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1412ba76a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x105961e6a8f1df9 (handler transition)

`[ 12] 0x14049d8a1: jmp 0x142bc045c`
> JMP — 0x142bc045c

`[ 13] 0x142bc045c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142bc045d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142bc0460: sub rsp, 0xf8`
> SUBTRACT — rsp, 0xf8

`[ 16] 0x142bc0467: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 17] 0x142bc046f: movabs rcx, 0xcc129b4210295b51`
> LOAD 64-bit constant 0xcc129b4210295b51 into rcx

`[ 18] 0x142bc0479: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 19] 0x142bc047c: movabs rax, 0x39a3470f6b70b996`
> LOAD 64-bit constant 0x39a3470f6b70b996 into rax

`[ 20] 0x142bc0486: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 21] 0x142bc0489: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 22] 0x142bc048d: movabs rax, 0x39a3470f6b70b995`
> LOAD 64-bit constant 0x39a3470f6b70b995 into rax

`[ 23] 0x142bc0497: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 24] 0x142bc0499: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 25] 0x142bc049c: seta dl`
> SET FLAG BYTE — dl

`[ 26] 0x142bc049f: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 27] 0x142bc04a7: movabs rsi, 0x6ae40a5be3325a9`
> LOAD 64-bit constant 0x6ae40a5be3325a9 into rsi

`[ 28] 0x142bc04b1: xor rsi, r9`
> XOR MIX — rsi, r9 (hash avalanche step)

`[ 29] 0x142bc04b4: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 30] 0x142bc04b7: movabs rax, 0xaadb109cf5fff21a`
> LOAD 64-bit constant 0xaadb109cf5fff21a into rax

`[ 31] 0x142bc04c1: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)

`[ 32] 0x142bc04c4: imul rax, rdx`
> MULTIPLY — rax, rdx (hash mixing step; produces avalanche)

`[ 33] 0x142bc04c8: movabs rdi, 0x4550be5959a13121`
> LOAD 64-bit constant 0x4550be5959a13121 into rdi

`[ 34] 0x142bc04d2: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 35] 0x142bc04d4: cmp r9, rdi`
> COMPARE — r9, rdi (condition flag setup)

`[ 36] 0x142bc04d7: seta sil`
> SET FLAG BYTE — sil

`[ 37] 0x142bc04db: movabs rdi, 0x6448348ba709a0cf`
> LOAD 64-bit constant 0x6448348ba709a0cf into rdi

`[ 38] 0x142bc04e5: xor rdi, r9`
> XOR MIX — rdi, r9 (hash avalanche step)

`[ 39] 0x142bc04e8: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 40] 0x142bc04eb: sub rdi, rax`
> SUBTRACT — rdi, rax

`[ 41] 0x142bc04ee: movabs rcx, 0x1bd6afa17c4207e2`
> LOAD 64-bit constant 0x1bd6afa17c4207e2 into rcx

`[ 42] 0x142bc04f8: add rcx, rdi`
> ARITHMETIC ADD — rcx, rdi (accumulator update)

`[ 43] 0x142bc04fb: imul rcx, rsi`
> MULTIPLY — rcx, rsi (hash mixing step; produces avalanche)

`[ 44] 0x142bc04ff: movabs rdi, 0xc2e139a8d3f65be5`
> LOAD 64-bit constant 0xc2e139a8d3f65be5 into rdi

`[ 45] 0x142bc0509: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 46] 0x142bc050c: cmp r9, rdi`
> COMPARE — r9, rdi (condition flag setup)

`[ 47] 0x142bc050f: seta r10b`
> SET FLAG BYTE — r10b

`[ 48] 0x142bc0513: mov rbx, r10`
> MOV — rbx, r10

`[ 49] 0x142bc0516: mov qword ptr [rbp - 0x20], r10`
> MOV — qword ptr [rbp - 0x20], r10

`[ 50] 0x142bc051a: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)


## Chain 127: `0x1404013cd` (seed=0x66a8aa6c39c481ac)

`[  1] 0x140076d2b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140076d2f: movabs rcx, 0x9851bf755bf5fb39`
> LOAD 64-bit constant 0x9851bf755bf5fb39 into rcx (K1 — VIP advancement constant)

`[  3] 0x140076d39: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140076d3c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140076d40: movabs rdx, 0xd493394f1d1d2c19`
> LOAD 64-bit constant 0xd493394f1d1d2c19 into rdx (K2 — operand mixing constant)

`[  6] 0x140076d4a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140076d4d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140076d55: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140076d5d: movabs rax, 0x105961e6a8f1df9`
> LOAD 64-bit constant 0x105961e6a8f1df9 into rax (K3 — next-handler jump delta)

`[ 10] 0x140076d67: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140076d6a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x105961e6a8f1df9 (handler transition)

`[ 12] 0x14049d8a1: jmp 0x142bc045c`
> JMP — 0x142bc045c

`[ 13] 0x142bc045c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142bc045d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142bc0460: sub rsp, 0xf8`
> SUBTRACT — rsp, 0xf8

`[ 16] 0x142bc0467: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 17] 0x142bc046f: movabs rcx, 0xcc129b4210295b51`
> LOAD 64-bit constant 0xcc129b4210295b51 into rcx

`[ 18] 0x142bc0479: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 19] 0x142bc047c: movabs rax, 0x39a3470f6b70b996`
> LOAD 64-bit constant 0x39a3470f6b70b996 into rax

`[ 20] 0x142bc0486: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 21] 0x142bc0489: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 22] 0x142bc048d: movabs rax, 0x39a3470f6b70b995`
> LOAD 64-bit constant 0x39a3470f6b70b995 into rax

`[ 23] 0x142bc0497: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 24] 0x142bc0499: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 25] 0x142bc049c: seta dl`
> SET FLAG BYTE — dl

`[ 26] 0x142bc049f: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 27] 0x142bc04a7: movabs rsi, 0x6ae40a5be3325a9`
> LOAD 64-bit constant 0x6ae40a5be3325a9 into rsi

`[ 28] 0x142bc04b1: xor rsi, r9`
> XOR MIX — rsi, r9 (hash avalanche step)

`[ 29] 0x142bc04b4: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 30] 0x142bc04b7: movabs rax, 0xaadb109cf5fff21a`
> LOAD 64-bit constant 0xaadb109cf5fff21a into rax

`[ 31] 0x142bc04c1: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)

`[ 32] 0x142bc04c4: imul rax, rdx`
> MULTIPLY — rax, rdx (hash mixing step; produces avalanche)

`[ 33] 0x142bc04c8: movabs rdi, 0x4550be5959a13121`
> LOAD 64-bit constant 0x4550be5959a13121 into rdi

`[ 34] 0x142bc04d2: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 35] 0x142bc04d4: cmp r9, rdi`
> COMPARE — r9, rdi (condition flag setup)

`[ 36] 0x142bc04d7: seta sil`
> SET FLAG BYTE — sil

`[ 37] 0x142bc04db: movabs rdi, 0x6448348ba709a0cf`
> LOAD 64-bit constant 0x6448348ba709a0cf into rdi

`[ 38] 0x142bc04e5: xor rdi, r9`
> XOR MIX — rdi, r9 (hash avalanche step)

`[ 39] 0x142bc04e8: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 40] 0x142bc04eb: sub rdi, rax`
> SUBTRACT — rdi, rax

`[ 41] 0x142bc04ee: movabs rcx, 0x1bd6afa17c4207e2`
> LOAD 64-bit constant 0x1bd6afa17c4207e2 into rcx

`[ 42] 0x142bc04f8: add rcx, rdi`
> ARITHMETIC ADD — rcx, rdi (accumulator update)

`[ 43] 0x142bc04fb: imul rcx, rsi`
> MULTIPLY — rcx, rsi (hash mixing step; produces avalanche)

`[ 44] 0x142bc04ff: movabs rdi, 0xc2e139a8d3f65be5`
> LOAD 64-bit constant 0xc2e139a8d3f65be5 into rdi

`[ 45] 0x142bc0509: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 46] 0x142bc050c: cmp r9, rdi`
> COMPARE — r9, rdi (condition flag setup)

`[ 47] 0x142bc050f: seta r10b`
> SET FLAG BYTE — r10b

`[ 48] 0x142bc0513: mov rbx, r10`
> MOV — rbx, r10

`[ 49] 0x142bc0516: mov qword ptr [rbp - 0x20], r10`
> MOV — qword ptr [rbp - 0x20], r10

`[ 50] 0x142bc051a: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)


## Chain 128: `0x14040fe1e` (seed=0xa2331ae2afe83320)

`[  1] 0x1428803d3: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1428803d7: movabs rcx, 0x34edd8cc3fbf0b7c`
> LOAD 64-bit constant 0x34edd8cc3fbf0b7c into rcx (K1 — VIP advancement constant)

`[  3] 0x1428803e1: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1428803e4: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1428803e8: movabs rdx, 0xbdbbe3768ce65730`
> LOAD 64-bit constant 0xbdbbe3768ce65730 into rdx (K2 — operand mixing constant)

`[  6] 0x1428803f2: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1428803fa: movabs rdx, 0x2cb8bd949fc94083`
> LOAD 64-bit constant 0x2cb8bd949fc94083 into rdx (K2 — operand mixing constant)

`[  8] 0x142880404: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x142880407: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14288040f: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x142880417: movabs rax, 0x28df0c511098791a`
> LOAD 64-bit constant 0x28df0c511098791a into rax (K3 — next-handler jump delta)

`[ 12] 0x142880421: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x142880424: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x28df0c511098791a (handler transition)

`[ 14] 0x1403ff579: jmp 0x1413be726`
> JMP — 0x1413be726

`[ 15] 0x1413be726: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1413be727: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1413be72a: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 18] 0x1413be731: mov r9, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r9

`[ 19] 0x1413be739: mov rbx, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rbx

`[ 20] 0x1413be741: movabs rcx, 0x8615b9b78148e178`
> LOAD 64-bit constant 0x8615b9b78148e178 into rcx

`[ 21] 0x1413be74b: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 22] 0x1413be74d: cmp rbx, rcx`
> COMPARE — rbx, rcx (condition flag setup)

`[ 23] 0x1413be750: setb sil`
> SET FLAG BYTE — sil

`[ 24] 0x1413be754: mov qword ptr [rbp - 0xe8], rsi`
> MOV — qword ptr [rbp - 0xe8], rsi

`[ 25] 0x1413be75b: movabs rcx, 0x8615b9b78148e177`
> LOAD 64-bit constant 0x8615b9b78148e177 into rcx

`[ 26] 0x1413be765: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 27] 0x1413be767: cmp rbx, rcx`
> COMPARE — rbx, rcx (condition flag setup)

`[ 28] 0x1413be76a: seta dil`
> SET FLAG BYTE — dil

`[ 29] 0x1413be76e: movabs rcx, 0x9c0d0765f2ba784f`
> LOAD 64-bit constant 0x9c0d0765f2ba784f into rcx

`[ 30] 0x1413be778: xor rcx, rbx`
> XOR MIX — rcx, rbx (hash avalanche step)

`[ 31] 0x1413be77b: lea rax, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xf0]

`[ 32] 0x1413be782: sub r9, rax`
> SUBTRACT — r9, rax

`[ 33] 0x1413be785: add rcx, r9`
> ARITHMETIC ADD — rcx, r9 (accumulator update)

`[ 34] 0x1413be788: mov qword ptr [rbp - 0x38], r9`
> MOV — qword ptr [rbp - 0x38], r9

`[ 35] 0x1413be78c: movabs rax, 0xfdee8a6c045055d6`
> LOAD 64-bit constant 0xfdee8a6c045055d6 into rax

`[ 36] 0x1413be796: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 37] 0x1413be799: imul rax, rdi`
> MULTIPLY — rax, rdi (hash mixing step; produces avalanche)

`[ 38] 0x1413be79d: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 39] 0x1413be7a1: movabs rcx, 0x9fbe8870873f18e7`
> LOAD 64-bit constant 0x9fbe8870873f18e7 into rcx

`[ 40] 0x1413be7ab: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 41] 0x1413be7ad: cmp rbx, rcx`
> COMPARE — rbx, rcx (condition flag setup)

`[ 42] 0x1413be7b0: seta dl`
> SET FLAG BYTE — dl

`[ 43] 0x1413be7b3: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 44] 0x1413be7b7: mov r11, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into r11

`[ 45] 0x1413be7bf: movabs rcx, 0xf0dd39f7bd96fea6`
> LOAD 64-bit constant 0xf0dd39f7bd96fea6 into rcx

`[ 46] 0x1413be7c9: xor rcx, rbx`
> XOR MIX — rcx, rbx (hash avalanche step)

`[ 47] 0x1413be7cc: add rcx, r9`
> ARITHMETIC ADD — rcx, r9 (accumulator update)

`[ 48] 0x1413be7cf: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 49] 0x1413be7d2: movabs rax, 0xc1c91e7f0dd8735b`
> LOAD 64-bit constant 0xc1c91e7f0dd8735b into rax

`[ 50] 0x1413be7dc: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)


## Chain 129: `0x140419366` (seed=0x1b701980bf5cd69f)

`[  1] 0x1400619fe: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140061a02: movabs rcx, 0xe38a5060d65da646`
> LOAD 64-bit constant 0xe38a5060d65da646 into rcx (K1 — VIP advancement constant)

`[  3] 0x140061a0c: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140061a0f: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140061a13: movabs rdx, 0x8f20f790f9e4b38`
> LOAD 64-bit constant 0x8f20f790f9e4b38 into rdx (K2 — operand mixing constant)

`[  6] 0x140061a1d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140061a20: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140061a28: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140061a30: movabs rax, 0x105961e6a8f1df9`
> LOAD 64-bit constant 0x105961e6a8f1df9 into rax (K3 — next-handler jump delta)

`[ 10] 0x140061a3a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140061a3d: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x105961e6a8f1df9 (handler transition)

`[ 12] 0x14049d8a1: jmp 0x142bc045c`
> JMP — 0x142bc045c

`[ 13] 0x142bc045c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142bc045d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142bc0460: sub rsp, 0xf8`
> SUBTRACT — rsp, 0xf8

`[ 16] 0x142bc0467: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 17] 0x142bc046f: movabs rcx, 0xcc129b4210295b51`
> LOAD 64-bit constant 0xcc129b4210295b51 into rcx

`[ 18] 0x142bc0479: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 19] 0x142bc047c: movabs rax, 0x39a3470f6b70b996`
> LOAD 64-bit constant 0x39a3470f6b70b996 into rax

`[ 20] 0x142bc0486: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 21] 0x142bc0489: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 22] 0x142bc048d: movabs rax, 0x39a3470f6b70b995`
> LOAD 64-bit constant 0x39a3470f6b70b995 into rax

`[ 23] 0x142bc0497: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 24] 0x142bc0499: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 25] 0x142bc049c: seta dl`
> SET FLAG BYTE — dl

`[ 26] 0x142bc049f: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 27] 0x142bc04a7: movabs rsi, 0x6ae40a5be3325a9`
> LOAD 64-bit constant 0x6ae40a5be3325a9 into rsi

`[ 28] 0x142bc04b1: xor rsi, r9`
> XOR MIX — rsi, r9 (hash avalanche step)

`[ 29] 0x142bc04b4: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 30] 0x142bc04b7: movabs rax, 0xaadb109cf5fff21a`
> LOAD 64-bit constant 0xaadb109cf5fff21a into rax

`[ 31] 0x142bc04c1: add rax, rsi`
> ARITHMETIC ADD — rax, rsi (accumulator update)

`[ 32] 0x142bc04c4: imul rax, rdx`
> MULTIPLY — rax, rdx (hash mixing step; produces avalanche)

`[ 33] 0x142bc04c8: movabs rdi, 0x4550be5959a13121`
> LOAD 64-bit constant 0x4550be5959a13121 into rdi

`[ 34] 0x142bc04d2: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 35] 0x142bc04d4: cmp r9, rdi`
> COMPARE — r9, rdi (condition flag setup)

`[ 36] 0x142bc04d7: seta sil`
> SET FLAG BYTE — sil

`[ 37] 0x142bc04db: movabs rdi, 0x6448348ba709a0cf`
> LOAD 64-bit constant 0x6448348ba709a0cf into rdi

`[ 38] 0x142bc04e5: xor rdi, r9`
> XOR MIX — rdi, r9 (hash avalanche step)

`[ 39] 0x142bc04e8: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 40] 0x142bc04eb: sub rdi, rax`
> SUBTRACT — rdi, rax

`[ 41] 0x142bc04ee: movabs rcx, 0x1bd6afa17c4207e2`
> LOAD 64-bit constant 0x1bd6afa17c4207e2 into rcx

`[ 42] 0x142bc04f8: add rcx, rdi`
> ARITHMETIC ADD — rcx, rdi (accumulator update)

`[ 43] 0x142bc04fb: imul rcx, rsi`
> MULTIPLY — rcx, rsi (hash mixing step; produces avalanche)

`[ 44] 0x142bc04ff: movabs rdi, 0xc2e139a8d3f65be5`
> LOAD 64-bit constant 0xc2e139a8d3f65be5 into rdi

`[ 45] 0x142bc0509: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 46] 0x142bc050c: cmp r9, rdi`
> COMPARE — r9, rdi (condition flag setup)

`[ 47] 0x142bc050f: seta r10b`
> SET FLAG BYTE — r10b

`[ 48] 0x142bc0513: mov rbx, r10`
> MOV — rbx, r10

`[ 49] 0x142bc0516: mov qword ptr [rbp - 0x20], r10`
> MOV — qword ptr [rbp - 0x20], r10

`[ 50] 0x142bc051a: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)


## Chain 130: `0x140439865` (seed=0x5ae24cab14d68840)

`[  1] 0x14119cbdc: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14119cbe0: movabs rcx, 0x16edc5b9b1d4912b`
> LOAD 64-bit constant 0x16edc5b9b1d4912b into rcx (K1 — VIP advancement constant)

`[  3] 0x14119cbea: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14119cbed: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14119cbf1: movabs rdx, 0x2da2f77ac7884a7d`
> LOAD 64-bit constant 0x2da2f77ac7884a7d into rdx (K2 — operand mixing constant)

`[  6] 0x14119cbfb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14119cbfe: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14119cc06: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14119cc0e: movabs rax, 0x8e2fed9b39973cda`
> LOAD 64-bit constant 0x8e2fed9b39973cda into rax (K3 — next-handler jump delta)

`[ 10] 0x14119cc18: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14119cc1b: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x8e2fed9b39973cda (handler transition)

`[ 12] 0x140429408: jmp 0x141a038c1`
> JMP — 0x141a038c1

`[ 13] 0x141a038c1: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141a038c2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141a038c5: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x141a038cc: mov rbx, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rbx

`[ 17] 0x141a038d1: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 18] 0x141a038d9: movabs rax, 0x3ddc8aace4416fbe`
> LOAD 64-bit constant 0x3ddc8aace4416fbe into rax

`[ 19] 0x141a038e3: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 20] 0x141a038e6: setb byte ptr [rbp - 0x40]`
> SET FLAG BYTE — byte ptr [rbp - 0x40]

`[ 21] 0x141a038ea: movabs rax, 0x3ddc8aace4416fbd`
> LOAD 64-bit constant 0x3ddc8aace4416fbd into rax

`[ 22] 0x141a038f4: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 23] 0x141a038f6: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 24] 0x141a038f9: seta dil`
> SET FLAG BYTE — dil

`[ 25] 0x141a038fd: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 26] 0x141a03905: mov qword ptr [rbp - 0x38], rdx`
> MOV — qword ptr [rbp - 0x38], rdx

`[ 27] 0x141a03909: movabs rax, 0x1f5cb52eb19b6ccf`
> LOAD 64-bit constant 0x1f5cb52eb19b6ccf into rax

`[ 28] 0x141a03913: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 29] 0x141a03916: lea rcx, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xd0]

`[ 30] 0x141a0391d: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 31] 0x141a03920: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 32] 0x141a03923: movabs rcx, 0xa4110543bf8b5f8e`
> LOAD 64-bit constant 0xa4110543bf8b5f8e into rcx

`[ 33] 0x141a0392d: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 34] 0x141a03930: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 35] 0x141a03934: movabs rax, 0x67a8bb33db4c2915`
> LOAD 64-bit constant 0x67a8bb33db4c2915 into rax

`[ 36] 0x141a0393e: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 37] 0x141a03940: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 38] 0x141a03943: seta sil`
> SET FLAG BYTE — sil

`[ 39] 0x141a03947: movabs r8, 0x85e4c080e5c84742`
> LOAD 64-bit constant 0x85e4c080e5c84742 into r8

`[ 40] 0x141a03951: xor r8, r13`
> XOR MIX — r8, r13 (hash avalanche step)

`[ 41] 0x141a03954: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 42] 0x141a03957: sub r8, rcx`
> SUBTRACT — r8, rcx

`[ 43] 0x141a0395a: movabs rax, 0xf29e7b5ac6696a09`
> LOAD 64-bit constant 0xf29e7b5ac6696a09 into rax

`[ 44] 0x141a03964: add rax, r8`
> ARITHMETIC ADD — rax, r8 (accumulator update)

`[ 45] 0x141a03967: imul rax, rsi`
> MULTIPLY — rax, rsi (hash mixing step; produces avalanche)

`[ 46] 0x141a0396b: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 47] 0x141a0396f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 48] 0x141a03972: movabs rcx, 0x91495651941697ff`
> LOAD 64-bit constant 0x91495651941697ff into rcx

`[ 49] 0x141a0397c: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 50] 0x141a0397e: mov qword ptr [rbp - 0x10], r13`
> MOV — qword ptr [rbp - 0x10], r13


## Chain 131: `0x14043d073` (seed=0xcaa0a9910cf1b948)

`[  1] 0x140231baa: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140231bae: movabs rcx, 0xa72f68d3b9b96023`
> LOAD 64-bit constant 0xa72f68d3b9b96023 into rcx (K1 — VIP advancement constant)

`[  3] 0x140231bb8: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140231bbb: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140231bbf: movabs rdx, 0x7a11a601e4fe136d`
> LOAD 64-bit constant 0x7a11a601e4fe136d into rdx (K2 — operand mixing constant)

`[  6] 0x140231bc9: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140231bcc: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140231bd4: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140231bdc: movabs rax, 0x8e2fed9b39973cda`
> LOAD 64-bit constant 0x8e2fed9b39973cda into rax (K3 — next-handler jump delta)

`[ 10] 0x140231be6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140231be9: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x8e2fed9b39973cda (handler transition)

`[ 12] 0x140429408: jmp 0x141a038c1`
> JMP — 0x141a038c1

`[ 13] 0x141a038c1: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141a038c2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141a038c5: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x141a038cc: mov rbx, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rbx

`[ 17] 0x141a038d1: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 18] 0x141a038d9: movabs rax, 0x3ddc8aace4416fbe`
> LOAD 64-bit constant 0x3ddc8aace4416fbe into rax

`[ 19] 0x141a038e3: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 20] 0x141a038e6: setb byte ptr [rbp - 0x40]`
> SET FLAG BYTE — byte ptr [rbp - 0x40]

`[ 21] 0x141a038ea: movabs rax, 0x3ddc8aace4416fbd`
> LOAD 64-bit constant 0x3ddc8aace4416fbd into rax

`[ 22] 0x141a038f4: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 23] 0x141a038f6: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 24] 0x141a038f9: seta dil`
> SET FLAG BYTE — dil

`[ 25] 0x141a038fd: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 26] 0x141a03905: mov qword ptr [rbp - 0x38], rdx`
> MOV — qword ptr [rbp - 0x38], rdx

`[ 27] 0x141a03909: movabs rax, 0x1f5cb52eb19b6ccf`
> LOAD 64-bit constant 0x1f5cb52eb19b6ccf into rax

`[ 28] 0x141a03913: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 29] 0x141a03916: lea rcx, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xd0]

`[ 30] 0x141a0391d: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 31] 0x141a03920: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 32] 0x141a03923: movabs rcx, 0xa4110543bf8b5f8e`
> LOAD 64-bit constant 0xa4110543bf8b5f8e into rcx

`[ 33] 0x141a0392d: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 34] 0x141a03930: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 35] 0x141a03934: movabs rax, 0x67a8bb33db4c2915`
> LOAD 64-bit constant 0x67a8bb33db4c2915 into rax

`[ 36] 0x141a0393e: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 37] 0x141a03940: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 38] 0x141a03943: seta sil`
> SET FLAG BYTE — sil

`[ 39] 0x141a03947: movabs r8, 0x85e4c080e5c84742`
> LOAD 64-bit constant 0x85e4c080e5c84742 into r8

`[ 40] 0x141a03951: xor r8, r13`
> XOR MIX — r8, r13 (hash avalanche step)

`[ 41] 0x141a03954: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 42] 0x141a03957: sub r8, rcx`
> SUBTRACT — r8, rcx

`[ 43] 0x141a0395a: movabs rax, 0xf29e7b5ac6696a09`
> LOAD 64-bit constant 0xf29e7b5ac6696a09 into rax

`[ 44] 0x141a03964: add rax, r8`
> ARITHMETIC ADD — rax, r8 (accumulator update)

`[ 45] 0x141a03967: imul rax, rsi`
> MULTIPLY — rax, rsi (hash mixing step; produces avalanche)

`[ 46] 0x141a0396b: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 47] 0x141a0396f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 48] 0x141a03972: movabs rcx, 0x91495651941697ff`
> LOAD 64-bit constant 0x91495651941697ff into rcx

`[ 49] 0x141a0397c: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 50] 0x141a0397e: mov qword ptr [rbp - 0x10], r13`
> MOV — qword ptr [rbp - 0x10], r13


## Chain 132: `0x1403cc3fc` (seed=0x1ddb89f930f304ad)

`[  1] 0x1415ecec8: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1415ececc: movabs rcx, 0xd8bc194fc9bb0446`
> LOAD 64-bit constant 0xd8bc194fc9bb0446 into rcx (K1 — VIP advancement constant)

`[  3] 0x1415eced6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1415eced9: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1415ecedd: movabs rdx, 0x9366378a2d44a56`
> LOAD 64-bit constant 0x9366378a2d44a56 into rdx (K2 — operand mixing constant)

`[  6] 0x1415ecee7: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1415eceea: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1415ecef2: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1415ecefa: movabs rax, 0x9685cb7059b0b56`
> LOAD 64-bit constant 0x9685cb7059b0b56 into rax (K3 — next-handler jump delta)

`[ 10] 0x1415ecf04: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1415ecf07: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9685cb7059b0b56 (handler transition)

`[ 12] 0x14049520c: jmp 0x142a6cabf`
> JMP — 0x142a6cabf

`[ 13] 0x142a6cabf: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142a6cac0: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142a6cac3: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x142a6caca: mov r13, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r13

`[ 17] 0x142a6cad2: movabs rax, 0xffffffffff`
> LOAD 64-bit constant 0xffffffffff into rax

`[ 18] 0x142a6cadc: mov rcx, r13`
> MOV — rcx, r13

`[ 19] 0x142a6cadf: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 20] 0x142a6cae2: lea rdx, [r13 + 0x14]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [r13 + 0x14]

`[ 21] 0x142a6cae6: and rdx, rax`
> BITWISE AND — rdx, rax

`[ 22] 0x142a6cae9: mov rax, r13`
> MOV — rax, r13

`[ 23] 0x142a6caec: shr rax, 0x28`
> BIT SHIFT — rax, 0x28 (hash avalanche step)

`[ 24] 0x142a6caf0: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 25] 0x142a6caf3: adc eax, 0`
> ADC — eax, 0

`[ 26] 0x142a6caf6: mov r14, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r14

`[ 27] 0x142a6cafe: shl rax, 0x28`
> BIT SHIFT — rax, 0x28 (hash avalanche step)

`[ 28] 0x142a6cb02: or rax, rdx`
> BITWISE OR — rax, rdx

`[ 29] 0x142a6cb05: mov rdx, rax`
> MOV — rdx, rax

`[ 30] 0x142a6cb08: movabs rax, 0x273e007714def8a2`
> LOAD 64-bit constant 0x273e007714def8a2 into rax

`[ 31] 0x142a6cb12: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 32] 0x142a6cb15: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 33] 0x142a6cb19: movabs rax, 0x273e007714def8a1`
> LOAD 64-bit constant 0x273e007714def8a1 into rax

`[ 34] 0x142a6cb23: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 35] 0x142a6cb25: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 36] 0x142a6cb28: seta cl`
> SET FLAG BYTE — cl

`[ 37] 0x142a6cb2b: mov rdi, rcx`
> MOV — rdi, rcx

`[ 38] 0x142a6cb2e: lea rax, [r13 + 0x10]`
> COMPUTE EFFECTIVE ADDRESS — rax, [r13 + 0x10]

`[ 39] 0x142a6cb32: mov rsi, r13`
> MOV — rsi, r13

`[ 40] 0x142a6cb35: shr rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 41] 0x142a6cb39: movabs rcx, 0x1fffffffff`
> LOAD 64-bit constant 0x1fffffffff into rcx

`[ 42] 0x142a6cb43: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 43] 0x142a6cb46: cmp rcx, 0x10`
> COMPARE — rcx, 0x10 (condition flag setup)

`[ 44] 0x142a6cb4a: adc esi, 0`
> ADC — esi, 0

`[ 45] 0x142a6cb4d: shl rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 46] 0x142a6cb51: or rsi, rcx`
> BITWISE OR — rsi, rcx

`[ 47] 0x142a6cb54: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 48] 0x142a6cb57: mov r8, rdx`
> MOV — r8, rdx

`[ 49] 0x142a6cb5a: mov qword ptr [rbp - 0x48], rdx`
> MOV — qword ptr [rbp - 0x48], rdx

`[ 50] 0x142a6cb5e: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)


## Chain 133: `0x140411861` (seed=0x95eb9d3a2a26cb27)

`[  1] 0x1401503ea: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401503ee: movabs rcx, 0x60ac060ed0873dcc`
> LOAD 64-bit constant 0x60ac060ed0873dcc into rcx (K1 — VIP advancement constant)

`[  3] 0x1401503f8: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401503fb: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401503ff: movabs rdx, 0xced15b04c623e116`
> LOAD 64-bit constant 0xced15b04c623e116 into rdx (K2 — operand mixing constant)

`[  6] 0x140150409: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14015040c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140150414: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14015041c: movabs rax, 0x9685cb7059b0b56`
> LOAD 64-bit constant 0x9685cb7059b0b56 into rax (K3 — next-handler jump delta)

`[ 10] 0x140150426: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140150429: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9685cb7059b0b56 (handler transition)

`[ 12] 0x14049520c: jmp 0x142a6cabf`
> JMP — 0x142a6cabf

`[ 13] 0x142a6cabf: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142a6cac0: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142a6cac3: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x142a6caca: mov r13, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r13

`[ 17] 0x142a6cad2: movabs rax, 0xffffffffff`
> LOAD 64-bit constant 0xffffffffff into rax

`[ 18] 0x142a6cadc: mov rcx, r13`
> MOV — rcx, r13

`[ 19] 0x142a6cadf: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 20] 0x142a6cae2: lea rdx, [r13 + 0x14]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [r13 + 0x14]

`[ 21] 0x142a6cae6: and rdx, rax`
> BITWISE AND — rdx, rax

`[ 22] 0x142a6cae9: mov rax, r13`
> MOV — rax, r13

`[ 23] 0x142a6caec: shr rax, 0x28`
> BIT SHIFT — rax, 0x28 (hash avalanche step)

`[ 24] 0x142a6caf0: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 25] 0x142a6caf3: adc eax, 0`
> ADC — eax, 0

`[ 26] 0x142a6caf6: mov r14, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r14

`[ 27] 0x142a6cafe: shl rax, 0x28`
> BIT SHIFT — rax, 0x28 (hash avalanche step)

`[ 28] 0x142a6cb02: or rax, rdx`
> BITWISE OR — rax, rdx

`[ 29] 0x142a6cb05: mov rdx, rax`
> MOV — rdx, rax

`[ 30] 0x142a6cb08: movabs rax, 0x273e007714def8a2`
> LOAD 64-bit constant 0x273e007714def8a2 into rax

`[ 31] 0x142a6cb12: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 32] 0x142a6cb15: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 33] 0x142a6cb19: movabs rax, 0x273e007714def8a1`
> LOAD 64-bit constant 0x273e007714def8a1 into rax

`[ 34] 0x142a6cb23: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 35] 0x142a6cb25: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 36] 0x142a6cb28: seta cl`
> SET FLAG BYTE — cl

`[ 37] 0x142a6cb2b: mov rdi, rcx`
> MOV — rdi, rcx

`[ 38] 0x142a6cb2e: lea rax, [r13 + 0x10]`
> COMPUTE EFFECTIVE ADDRESS — rax, [r13 + 0x10]

`[ 39] 0x142a6cb32: mov rsi, r13`
> MOV — rsi, r13

`[ 40] 0x142a6cb35: shr rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 41] 0x142a6cb39: movabs rcx, 0x1fffffffff`
> LOAD 64-bit constant 0x1fffffffff into rcx

`[ 42] 0x142a6cb43: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 43] 0x142a6cb46: cmp rcx, 0x10`
> COMPARE — rcx, 0x10 (condition flag setup)

`[ 44] 0x142a6cb4a: adc esi, 0`
> ADC — esi, 0

`[ 45] 0x142a6cb4d: shl rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 46] 0x142a6cb51: or rsi, rcx`
> BITWISE OR — rsi, rcx

`[ 47] 0x142a6cb54: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 48] 0x142a6cb57: mov r8, rdx`
> MOV — r8, rdx

`[ 49] 0x142a6cb5a: mov qword ptr [rbp - 0x48], rdx`
> MOV — qword ptr [rbp - 0x48], rdx

`[ 50] 0x142a6cb5e: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)


## Chain 134: `0x14042b80c` (seed=0xc90b0aa57443d542)

`[  1] 0x1429ee615: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1429ee619: movabs rcx, 0x2d8c98a3866a33b1`
> LOAD 64-bit constant 0x2d8c98a3866a33b1 into rcx (K1 — VIP advancement constant)

`[  3] 0x1429ee623: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1429ee626: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1429ee62a: movabs rdx, 0x8181d62ceb2cf455`
> LOAD 64-bit constant 0x8181d62ceb2cf455 into rdx (K2 — operand mixing constant)

`[  6] 0x1429ee634: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1429ee637: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1429ee63f: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1429ee647: movabs rax, 0x9685cb7059b0b56`
> LOAD 64-bit constant 0x9685cb7059b0b56 into rax (K3 — next-handler jump delta)

`[ 10] 0x1429ee651: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1429ee654: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9685cb7059b0b56 (handler transition)

`[ 12] 0x14049520c: jmp 0x142a6cabf`
> JMP — 0x142a6cabf

`[ 13] 0x142a6cabf: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142a6cac0: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142a6cac3: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x142a6caca: mov r13, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r13

`[ 17] 0x142a6cad2: movabs rax, 0xffffffffff`
> LOAD 64-bit constant 0xffffffffff into rax

`[ 18] 0x142a6cadc: mov rcx, r13`
> MOV — rcx, r13

`[ 19] 0x142a6cadf: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 20] 0x142a6cae2: lea rdx, [r13 + 0x14]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [r13 + 0x14]

`[ 21] 0x142a6cae6: and rdx, rax`
> BITWISE AND — rdx, rax

`[ 22] 0x142a6cae9: mov rax, r13`
> MOV — rax, r13

`[ 23] 0x142a6caec: shr rax, 0x28`
> BIT SHIFT — rax, 0x28 (hash avalanche step)

`[ 24] 0x142a6caf0: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 25] 0x142a6caf3: adc eax, 0`
> ADC — eax, 0

`[ 26] 0x142a6caf6: mov r14, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r14

`[ 27] 0x142a6cafe: shl rax, 0x28`
> BIT SHIFT — rax, 0x28 (hash avalanche step)

`[ 28] 0x142a6cb02: or rax, rdx`
> BITWISE OR — rax, rdx

`[ 29] 0x142a6cb05: mov rdx, rax`
> MOV — rdx, rax

`[ 30] 0x142a6cb08: movabs rax, 0x273e007714def8a2`
> LOAD 64-bit constant 0x273e007714def8a2 into rax

`[ 31] 0x142a6cb12: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 32] 0x142a6cb15: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 33] 0x142a6cb19: movabs rax, 0x273e007714def8a1`
> LOAD 64-bit constant 0x273e007714def8a1 into rax

`[ 34] 0x142a6cb23: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 35] 0x142a6cb25: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 36] 0x142a6cb28: seta cl`
> SET FLAG BYTE — cl

`[ 37] 0x142a6cb2b: mov rdi, rcx`
> MOV — rdi, rcx

`[ 38] 0x142a6cb2e: lea rax, [r13 + 0x10]`
> COMPUTE EFFECTIVE ADDRESS — rax, [r13 + 0x10]

`[ 39] 0x142a6cb32: mov rsi, r13`
> MOV — rsi, r13

`[ 40] 0x142a6cb35: shr rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 41] 0x142a6cb39: movabs rcx, 0x1fffffffff`
> LOAD 64-bit constant 0x1fffffffff into rcx

`[ 42] 0x142a6cb43: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 43] 0x142a6cb46: cmp rcx, 0x10`
> COMPARE — rcx, 0x10 (condition flag setup)

`[ 44] 0x142a6cb4a: adc esi, 0`
> ADC — esi, 0

`[ 45] 0x142a6cb4d: shl rsi, 0x25`
> BIT SHIFT — rsi, 0x25 (hash avalanche step)

`[ 46] 0x142a6cb51: or rsi, rcx`
> BITWISE OR — rsi, rcx

`[ 47] 0x142a6cb54: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 48] 0x142a6cb57: mov r8, rdx`
> MOV — r8, rdx

`[ 49] 0x142a6cb5a: mov qword ptr [rbp - 0x48], rdx`
> MOV — qword ptr [rbp - 0x48], rdx

`[ 50] 0x142a6cb5e: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)


## Chain 135: `0x14044c2b7` (seed=0xdfb7a496511a7aa8)

`[  1] 0x1400df811: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400df815: movabs rcx, 0xfe7395bc02c8ecf7`
> LOAD 64-bit constant 0xfe7395bc02c8ecf7 into rcx (K1 — VIP advancement constant)

`[  3] 0x1400df81f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400df822: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400df826: movabs rdx, 0x1cf4a67f5701f083`
> LOAD 64-bit constant 0x1cf4a67f5701f083 into rdx (K2 — operand mixing constant)

`[  6] 0x1400df830: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1400df838: movabs rdx, 0x64986fea3708505b`
> LOAD 64-bit constant 0x64986fea3708505b into rdx (K2 — operand mixing constant)

`[  8] 0x1400df842: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1400df845: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1400df84d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1400df855: movabs rax, 0x21d4c5adac5d97be`
> LOAD 64-bit constant 0x21d4c5adac5d97be into rax (K3 — next-handler jump delta)

`[ 12] 0x1400df85f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1400df862: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x21d4c5adac5d97be (handler transition)

`[ 14] 0x140413d20: jmp 0x1416dd43b`
> JMP — 0x1416dd43b

`[ 15] 0x1416dd43b: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1416dd43c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1416dd43f: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 18] 0x1416dd446: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 19] 0x1416dd44e: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 20] 0x1416dd456: mov qword ptr [rbp - 0xd8], r10`
> MOV — qword ptr [rbp - 0xd8], r10

`[ 21] 0x1416dd45d: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 22] 0x1416dd465: movabs rdx, 0x6a73620337a9708e`
> LOAD 64-bit constant 0x6a73620337a9708e into rdx

`[ 23] 0x1416dd46f: xor rdx, r15`
> XOR MIX — rdx, r15 (hash avalanche step)

`[ 24] 0x1416dd472: movabs rax, 0x593764c0323877d8`
> LOAD 64-bit constant 0x593764c0323877d8 into rax

`[ 25] 0x1416dd47c: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 26] 0x1416dd47f: setb bl`
> SET FLAG BYTE — bl

`[ 27] 0x1416dd482: mov byte ptr [rbp - 1], bl`
> MOV — byte ptr [rbp - 1], bl

`[ 28] 0x1416dd485: movabs rsi, 0x593764c0323877d7`
> LOAD 64-bit constant 0x593764c0323877d7 into rsi

`[ 29] 0x1416dd48f: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 30] 0x1416dd491: cmp r15, rsi`
> COMPARE — r15, rsi (condition flag setup)

`[ 31] 0x1416dd494: seta al`
> SET FLAG BYTE — al

`[ 32] 0x1416dd497: movabs rsi, 0xfbb73c348140410c`
> LOAD 64-bit constant 0xfbb73c348140410c into rsi

`[ 33] 0x1416dd4a1: xor rsi, r15`
> XOR MIX — rsi, r15 (hash avalanche step)

`[ 34] 0x1416dd4a4: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 35] 0x1416dd4a7: movabs rdi, 0x92e5861513940fd8`
> LOAD 64-bit constant 0x92e5861513940fd8 into rdi

`[ 36] 0x1416dd4b1: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 37] 0x1416dd4b4: imul rdi, rax`
> MULTIPLY — rdi, rax (hash mixing step; produces avalanche)

`[ 38] 0x1416dd4b8: movabs rsi, 0x9124dabe42f26a9f`
> LOAD 64-bit constant 0x9124dabe42f26a9f into rsi

`[ 39] 0x1416dd4c2: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 40] 0x1416dd4c5: cmp r15, rsi`
> COMPARE — r15, rsi (condition flag setup)

`[ 41] 0x1416dd4c8: seta r13b`
> SET FLAG BYTE — r13b

`[ 42] 0x1416dd4cc: lea rsi, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xe0]

`[ 43] 0x1416dd4d3: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 44] 0x1416dd4d6: mov r8, rsi`
> MOV — r8, rsi

`[ 45] 0x1416dd4d9: sub r8, rdx`
> SUBTRACT — r8, rdx

`[ 46] 0x1416dd4dc: sub r8, rdi`
> SUBTRACT — r8, rdi

`[ 47] 0x1416dd4df: movabs r9, 0x2e237683bf8bbb85`
> LOAD 64-bit constant 0x2e237683bf8bbb85 into r9

`[ 48] 0x1416dd4e9: add r9, r8`
> ARITHMETIC ADD — r9, r8 (accumulator update)

`[ 49] 0x1416dd4ec: imul r9, r13`
> MULTIPLY — r9, r13 (hash mixing step; produces avalanche)

`[ 50] 0x1416dd4f0: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)


## Chain 136: `0x1404836c9` (seed=0x35901a13a704015f)

`[  1] 0x141e647f0: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141e647f4: movabs rcx, 0xb5b9572f0701f274`
> LOAD 64-bit constant 0xb5b9572f0701f274 into rcx (K1 — VIP advancement constant)

`[  3] 0x141e647fe: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141e64801: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141e64805: movabs rdx, 0x7f6a8737f7c63361`
> LOAD 64-bit constant 0x7f6a8737f7c63361 into rdx (K2 — operand mixing constant)

`[  6] 0x141e6480f: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141e64817: movabs rdx, 0xc5e5087936d49b44`
> LOAD 64-bit constant 0xc5e5087936d49b44 into rdx (K2 — operand mixing constant)

`[  8] 0x141e64821: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141e64824: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x141e6482c: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141e64834: movabs rax, 0x14b68ebd523411a4`
> LOAD 64-bit constant 0x14b68ebd523411a4 into rax (K3 — next-handler jump delta)

`[ 12] 0x141e6483e: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141e64841: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x14b68ebd523411a4 (handler transition)

`[ 14] 0x1403a433a: jmp 0x140728b03`
> JMP — 0x140728b03

`[ 15] 0x140728b03: push rbp`
> PUSH to stack — rbp

`[ 16] 0x140728b04: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x140728b07: sub rsp, 0xe8`
> SUBTRACT — rsp, 0xe8

`[ 18] 0x140728b0e: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403a433a)

`[ 19] 0x140728b12: mov qword ptr [rbp - 0x60], rax`
> MOV — qword ptr [rbp - 0x60], rax

`[ 20] 0x140728b16: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 21] 0x140728b1b: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 22] 0x140728b1f: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 23] 0x140728b24: mov qword ptr [rbp - 0x38], rax`
> MOV — qword ptr [rbp - 0x38], rax

`[ 24] 0x140728b28: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 25] 0x140728b30: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[ 26] 0x140728b37: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 27] 0x140728b3f: mov rax, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rax (dispatcher base — adds base to compute next-handler address)

`[ 28] 0x140728b47: mov qword ptr [rbp - 0xe0], rax`
> MOV — qword ptr [rbp - 0xe0], rax

`[ 29] 0x140728b4e: mov r13, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r13

`[ 30] 0x140728b56: movabs rax, 0xe9eeda35b59dc82d`
> LOAD 64-bit constant 0xe9eeda35b59dc82d into rax

`[ 31] 0x140728b60: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 32] 0x140728b62: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 33] 0x140728b65: seta cl`
> SET FLAG BYTE — cl

`[ 34] 0x140728b68: mov rdi, rcx`
> MOV — rdi, rcx

`[ 35] 0x140728b6b: movabs rax, 0xc033ed258495ac79`
> LOAD 64-bit constant 0xc033ed258495ac79 into rax

`[ 36] 0x140728b75: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 37] 0x140728b78: lea r11, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — r11, [rbp - 0xe8]

`[ 38] 0x140728b7f: mov rcx, r8`
> MOV — rcx, r8

`[ 39] 0x140728b82: sub rcx, r11`
> SUBTRACT — rcx, r11

`[ 40] 0x140728b85: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 41] 0x140728b88: movabs rdx, 0xc4b93056a6b2cf4e`
> LOAD 64-bit constant 0xc4b93056a6b2cf4e into rdx

`[ 42] 0x140728b92: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 43] 0x140728b95: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 44] 0x140728b99: mov r10, rdi`
> MOV — r10, rdi

`[ 45] 0x140728b9c: mov eax, r13d`
> MOV — eax, r13d

`[ 46] 0x140728b9f: xor eax, 0xf7531c65`
> XOR MIX — eax, 0xf7531c65 (hash avalanche step)

`[ 47] 0x140728ba4: add eax, 0xd5747f3e`
> ARITHMETIC ADD — eax, 0xd5747f3e (accumulator update)

`[ 48] 0x140728ba9: mov rdi, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rdi

`[ 49] 0x140728bb1: mov qword ptr [rbp - 0xd0], rdi`
> MOV — qword ptr [rbp - 0xd0], rdi

`[ 50] 0x140728bb8: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9


## Chain 137: `0x14042d37b` (seed=0xb2f6e9725ae2f727)

`[  1] 0x14213a272: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14213a276: movabs rcx, 0x5ac5d165f042dd29`
> LOAD 64-bit constant 0x5ac5d165f042dd29 into rcx (K1 — VIP advancement constant)

`[  3] 0x14213a280: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14213a283: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14213a287: movabs rdx, 0xde1302d2e36945c9`
> LOAD 64-bit constant 0xde1302d2e36945c9 into rdx (K2 — operand mixing constant)

`[  6] 0x14213a291: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14213a299: movabs rdx, 0xda985d8c9112c6f6`
> LOAD 64-bit constant 0xda985d8c9112c6f6 into rdx (K2 — operand mixing constant)

`[  8] 0x14213a2a3: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14213a2a6: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14213a2ae: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14213a2b6: movabs rax, 0xf2434527b51c2f6a`
> LOAD 64-bit constant 0xf2434527b51c2f6a into rax (K3 — next-handler jump delta)

`[ 12] 0x14213a2c0: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x14213a2c3: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf2434527b51c2f6a (handler transition)

`[ 14] 0x14042417d: jmp 0x14194035f`
> JMP — 0x14194035f

`[ 15] 0x14194035f: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141940360: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141940363: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 18] 0x14194036a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14042417d)

`[ 19] 0x14194036e: mov qword ptr [rbp - 0x40], rax`
> MOV — qword ptr [rbp - 0x40], rax

`[ 20] 0x141940372: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 21] 0x141940377: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 22] 0x14194037e: mov r9, r12`
> MOV — r9, r12

`[ 23] 0x141940381: mov r12, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r12

`[ 24] 0x141940386: mov r10, qword ptr [r9 + 0xa8]`
> MOV — r10, qword ptr [r9 + 0xa8]

`[ 25] 0x14194038d: mov r11, qword ptr [r9 + 0x1a0]`
> MOV — r11, qword ptr [r9 + 0x1a0]

`[ 26] 0x141940394: movabs rcx, 0x93a3651613088fc`
> LOAD 64-bit constant 0x93a3651613088fc into rcx

`[ 27] 0x14194039e: xor rcx, r11`
> XOR MIX — rcx, r11 (hash avalanche step)

`[ 28] 0x1419403a1: lea rdi, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rdi, [rbp - 0xb8]

`[ 29] 0x1419403a8: sub rdi, r10`
> SUBTRACT — rdi, r10

`[ 30] 0x1419403ab: mov rax, rdi`
> MOV — rax, rdi

`[ 31] 0x1419403ae: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 32] 0x1419403b1: movabs rdx, 0x84b570af8ac53679`
> LOAD 64-bit constant 0x84b570af8ac53679 into rdx

`[ 33] 0x1419403bb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 34] 0x1419403be: movabs rax, 0xa7420eac0b7e373a`
> LOAD 64-bit constant 0xa7420eac0b7e373a into rax

`[ 35] 0x1419403c8: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 36] 0x1419403cb: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 37] 0x1419403cf: movabs rax, 0xa7420eac0b7e3739`
> LOAD 64-bit constant 0xa7420eac0b7e3739 into rax

`[ 38] 0x1419403d9: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 39] 0x1419403db: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 40] 0x1419403de: seta sil`
> SET FLAG BYTE — sil

`[ 41] 0x1419403e2: mov rbx, rsi`
> MOV — rbx, rsi

`[ 42] 0x1419403e5: movabs rax, 0x4773f0e3c1db08ff`
> LOAD 64-bit constant 0x4773f0e3c1db08ff into rax

`[ 43] 0x1419403ef: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 44] 0x1419403f1: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 45] 0x1419403f4: seta sil`
> SET FLAG BYTE — sil

`[ 46] 0x1419403f8: movabs rax, 0x4773f0e3c1db0900`
> LOAD 64-bit constant 0x4773f0e3c1db0900 into rax

`[ 47] 0x141940402: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 48] 0x141940405: setb al`
> SET FLAG BYTE — al

`[ 49] 0x141940408: or al, bl`
> BITWISE OR — al, bl

`[ 50] 0x14194040a: mov r13, rbx`
> MOV — r13, rbx


## Chain 138: `0x14049b132` (seed=0xd5bf0aeda36292e8)

`[  1] 0x1401feb7c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401feb80: movabs rcx, 0x37fdafeaa7c34168`
> LOAD 64-bit constant 0x37fdafeaa7c34168 into rcx (K1 — VIP advancement constant)

`[  3] 0x1401feb8a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401feb8d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401feb91: movabs rdx, 0x8c43423e46aac144`
> LOAD 64-bit constant 0x8c43423e46aac144 into rdx (K2 — operand mixing constant)

`[  6] 0x1401feb9b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1401feba3: movabs rdx, 0x5894978be34f091`
> LOAD 64-bit constant 0x5894978be34f091 into rdx (K2 — operand mixing constant)

`[  8] 0x1401febad: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1401febb0: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1401febb8: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1401febc0: movabs rax, 0xf2434527b51c2f6a`
> LOAD 64-bit constant 0xf2434527b51c2f6a into rax (K3 — next-handler jump delta)

`[ 12] 0x1401febca: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1401febcd: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf2434527b51c2f6a (handler transition)

`[ 14] 0x14042417d: jmp 0x14194035f`
> JMP — 0x14194035f

`[ 15] 0x14194035f: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141940360: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141940363: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 18] 0x14194036a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14042417d)

`[ 19] 0x14194036e: mov qword ptr [rbp - 0x40], rax`
> MOV — qword ptr [rbp - 0x40], rax

`[ 20] 0x141940372: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 21] 0x141940377: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 22] 0x14194037e: mov r9, r12`
> MOV — r9, r12

`[ 23] 0x141940381: mov r12, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r12

`[ 24] 0x141940386: mov r10, qword ptr [r9 + 0xa8]`
> MOV — r10, qword ptr [r9 + 0xa8]

`[ 25] 0x14194038d: mov r11, qword ptr [r9 + 0x1a0]`
> MOV — r11, qword ptr [r9 + 0x1a0]

`[ 26] 0x141940394: movabs rcx, 0x93a3651613088fc`
> LOAD 64-bit constant 0x93a3651613088fc into rcx

`[ 27] 0x14194039e: xor rcx, r11`
> XOR MIX — rcx, r11 (hash avalanche step)

`[ 28] 0x1419403a1: lea rdi, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rdi, [rbp - 0xb8]

`[ 29] 0x1419403a8: sub rdi, r10`
> SUBTRACT — rdi, r10

`[ 30] 0x1419403ab: mov rax, rdi`
> MOV — rax, rdi

`[ 31] 0x1419403ae: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 32] 0x1419403b1: movabs rdx, 0x84b570af8ac53679`
> LOAD 64-bit constant 0x84b570af8ac53679 into rdx

`[ 33] 0x1419403bb: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 34] 0x1419403be: movabs rax, 0xa7420eac0b7e373a`
> LOAD 64-bit constant 0xa7420eac0b7e373a into rax

`[ 35] 0x1419403c8: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 36] 0x1419403cb: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 37] 0x1419403cf: movabs rax, 0xa7420eac0b7e3739`
> LOAD 64-bit constant 0xa7420eac0b7e3739 into rax

`[ 38] 0x1419403d9: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 39] 0x1419403db: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 40] 0x1419403de: seta sil`
> SET FLAG BYTE — sil

`[ 41] 0x1419403e2: mov rbx, rsi`
> MOV — rbx, rsi

`[ 42] 0x1419403e5: movabs rax, 0x4773f0e3c1db08ff`
> LOAD 64-bit constant 0x4773f0e3c1db08ff into rax

`[ 43] 0x1419403ef: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 44] 0x1419403f1: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 45] 0x1419403f4: seta sil`
> SET FLAG BYTE — sil

`[ 46] 0x1419403f8: movabs rax, 0x4773f0e3c1db0900`
> LOAD 64-bit constant 0x4773f0e3c1db0900 into rax

`[ 47] 0x141940402: cmp r11, rax`
> COMPARE — r11, rax (condition flag setup)

`[ 48] 0x141940405: setb al`
> SET FLAG BYTE — al

`[ 49] 0x141940408: or al, bl`
> BITWISE OR — al, bl

`[ 50] 0x14194040a: mov r13, rbx`
> MOV — r13, rbx


## Chain 139: `0x1404047ad` (seed=0x9322806c2da05cb)

`[  1] 0x141761561: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141761565: movabs rcx, 0x6d8cc47301834439`
> LOAD 64-bit constant 0x6d8cc47301834439 into rcx (K1 — VIP advancement constant)

`[  3] 0x14176156f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141761572: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141761576: movabs rdx, 0x1d7a3118f13a46d7`
> LOAD 64-bit constant 0x1d7a3118f13a46d7 into rdx (K2 — operand mixing constant)

`[  6] 0x141761580: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141761588: movabs rdx, 0xf15d9543fa96fae4`
> LOAD 64-bit constant 0xf15d9543fa96fae4 into rdx (K2 — operand mixing constant)

`[  8] 0x141761592: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141761595: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14176159d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1417615a5: movabs rax, 0x894113863bde6367`
> LOAD 64-bit constant 0x894113863bde6367 into rax (K3 — next-handler jump delta)

`[ 12] 0x1417615af: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1417615b2: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x894113863bde6367 (handler transition)

`[ 14] 0x1403beb2e: jmp 0x140b05bcf`
> JMP — 0x140b05bcf

`[ 15] 0x140b05bcf: push rbp`
> PUSH to stack — rbp

`[ 16] 0x140b05bd0: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x140b05bd3: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 18] 0x140b05bda: mov qword ptr [rbp - 0x40], r12`
> MOV — qword ptr [rbp - 0x40], r12

`[ 19] 0x140b05bde: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 20] 0x140b05be6: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 21] 0x140b05bee: mov rsi, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rsi

`[ 22] 0x140b05bf6: movabs r8, 0xd7431bdfe88f8ef0`
> LOAD 64-bit constant 0xd7431bdfe88f8ef0 into r8

`[ 23] 0x140b05c00: xor r8, rsi`
> XOR MIX — r8, rsi (hash avalanche step)

`[ 24] 0x140b05c03: movabs rcx, 0x69dbbf3375e8de72`
> LOAD 64-bit constant 0x69dbbf3375e8de72 into rcx

`[ 25] 0x140b05c0d: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 26] 0x140b05c10: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 27] 0x140b05c14: movabs rcx, 0x69dbbf3375e8de71`
> LOAD 64-bit constant 0x69dbbf3375e8de71 into rcx

`[ 28] 0x140b05c1e: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 29] 0x140b05c20: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 30] 0x140b05c23: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 31] 0x140b05c27: seta dil`
> SET FLAG BYTE — dil

`[ 32] 0x140b05c2b: mov qword ptr [rbp - 0x10], rdi`
> MOV — qword ptr [rbp - 0x10], rdi

`[ 33] 0x140b05c2f: lea rcx, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc0]

`[ 34] 0x140b05c36: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 35] 0x140b05c39: sub rcx, r8`
> SUBTRACT — rcx, r8

`[ 36] 0x140b05c3c: movabs rdx, 0xf5e8d939c600f82b`
> LOAD 64-bit constant 0xf5e8d939c600f82b into rdx

`[ 37] 0x140b05c46: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 38] 0x140b05c49: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 39] 0x140b05c4d: movabs rcx, 0xd824caa874eb0239`
> LOAD 64-bit constant 0xd824caa874eb0239 into rcx

`[ 40] 0x140b05c57: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 41] 0x140b05c59: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 42] 0x140b05c5c: seta dil`
> SET FLAG BYTE — dil

`[ 43] 0x140b05c60: mov qword ptr [rbp - 0x68], rdi`
> MOV — qword ptr [rbp - 0x68], rdi

`[ 44] 0x140b05c64: movabs rcx, 0x553f7e2e08eb7540`
> LOAD 64-bit constant 0x553f7e2e08eb7540 into rcx

`[ 45] 0x140b05c6e: xor rcx, rsi`
> XOR MIX — rcx, rsi (hash avalanche step)

`[ 46] 0x140b05c71: sub rcx, r8`
> SUBTRACT — rcx, r8

`[ 47] 0x140b05c74: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 48] 0x140b05c77: movabs rsi, 0x463815d510668244`
> LOAD 64-bit constant 0x463815d510668244 into rsi

`[ 49] 0x140b05c81: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 50] 0x140b05c84: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)


## Chain 140: `0x14046f73c` (seed=0x8ea2345f65759de4)

`[  1] 0x1416d9281: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1416d9285: movabs rcx, 0xe81cb81a5ee7ac20`
> LOAD 64-bit constant 0xe81cb81a5ee7ac20 into rcx (K1 — VIP advancement constant)

`[  3] 0x1416d928f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1416d9292: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1416d9296: movabs rdx, 0x7e985fb74f1213d4`
> LOAD 64-bit constant 0x7e985fb74f1213d4 into rdx (K2 — operand mixing constant)

`[  6] 0x1416d92a0: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1416d92a8: movabs rdx, 0x94098e86c919d8df`
> LOAD 64-bit constant 0x94098e86c919d8df into rdx (K2 — operand mixing constant)

`[  8] 0x1416d92b2: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1416d92b5: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1416d92bd: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1416d92c5: movabs rax, 0x894113863bde6367`
> LOAD 64-bit constant 0x894113863bde6367 into rax (K3 — next-handler jump delta)

`[ 12] 0x1416d92cf: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1416d92d2: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x894113863bde6367 (handler transition)

`[ 14] 0x1403beb2e: jmp 0x140b05bcf`
> JMP — 0x140b05bcf

`[ 15] 0x140b05bcf: push rbp`
> PUSH to stack — rbp

`[ 16] 0x140b05bd0: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x140b05bd3: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 18] 0x140b05bda: mov qword ptr [rbp - 0x40], r12`
> MOV — qword ptr [rbp - 0x40], r12

`[ 19] 0x140b05bde: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 20] 0x140b05be6: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 21] 0x140b05bee: mov rsi, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rsi

`[ 22] 0x140b05bf6: movabs r8, 0xd7431bdfe88f8ef0`
> LOAD 64-bit constant 0xd7431bdfe88f8ef0 into r8

`[ 23] 0x140b05c00: xor r8, rsi`
> XOR MIX — r8, rsi (hash avalanche step)

`[ 24] 0x140b05c03: movabs rcx, 0x69dbbf3375e8de72`
> LOAD 64-bit constant 0x69dbbf3375e8de72 into rcx

`[ 25] 0x140b05c0d: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 26] 0x140b05c10: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 27] 0x140b05c14: movabs rcx, 0x69dbbf3375e8de71`
> LOAD 64-bit constant 0x69dbbf3375e8de71 into rcx

`[ 28] 0x140b05c1e: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 29] 0x140b05c20: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 30] 0x140b05c23: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 31] 0x140b05c27: seta dil`
> SET FLAG BYTE — dil

`[ 32] 0x140b05c2b: mov qword ptr [rbp - 0x10], rdi`
> MOV — qword ptr [rbp - 0x10], rdi

`[ 33] 0x140b05c2f: lea rcx, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xc0]

`[ 34] 0x140b05c36: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 35] 0x140b05c39: sub rcx, r8`
> SUBTRACT — rcx, r8

`[ 36] 0x140b05c3c: movabs rdx, 0xf5e8d939c600f82b`
> LOAD 64-bit constant 0xf5e8d939c600f82b into rdx

`[ 37] 0x140b05c46: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 38] 0x140b05c49: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 39] 0x140b05c4d: movabs rcx, 0xd824caa874eb0239`
> LOAD 64-bit constant 0xd824caa874eb0239 into rcx

`[ 40] 0x140b05c57: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 41] 0x140b05c59: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 42] 0x140b05c5c: seta dil`
> SET FLAG BYTE — dil

`[ 43] 0x140b05c60: mov qword ptr [rbp - 0x68], rdi`
> MOV — qword ptr [rbp - 0x68], rdi

`[ 44] 0x140b05c64: movabs rcx, 0x553f7e2e08eb7540`
> LOAD 64-bit constant 0x553f7e2e08eb7540 into rcx

`[ 45] 0x140b05c6e: xor rcx, rsi`
> XOR MIX — rcx, rsi (hash avalanche step)

`[ 46] 0x140b05c71: sub rcx, r8`
> SUBTRACT — rcx, r8

`[ 47] 0x140b05c74: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 48] 0x140b05c77: movabs rsi, 0x463815d510668244`
> LOAD 64-bit constant 0x463815d510668244 into rsi

`[ 49] 0x140b05c81: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 50] 0x140b05c84: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)


## Chain 141: `0x140395e75` (seed=0x551ec8fbb328248a)

`[  1] 0x141894e17: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141894e1b: movabs rcx, 0x703579e35c949ec1`
> LOAD 64-bit constant 0x703579e35c949ec1 into rcx (K1 — VIP advancement constant)

`[  3] 0x141894e25: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141894e28: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141894e2c: movabs rdx, 0x7539d640b5be106f`
> LOAD 64-bit constant 0x7539d640b5be106f into rdx (K2 — operand mixing constant)

`[  6] 0x141894e36: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141894e3e: movabs rdx, 0xa312b615b6364b0f`
> LOAD 64-bit constant 0xa312b615b6364b0f into rdx (K2 — operand mixing constant)

`[  8] 0x141894e48: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141894e4b: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x141894e53: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141894e5b: movabs rax, 0x3aabbd20f083be57`
> LOAD 64-bit constant 0x3aabbd20f083be57 into rax (K3 — next-handler jump delta)

`[ 12] 0x141894e65: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141894e68: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x3aabbd20f083be57 (handler transition)

`[ 14] 0x14040bf65: jmp 0x1415834ac`
> JMP — 0x1415834ac

`[ 15] 0x1415834ac: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1415834ad: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1415834b0: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 18] 0x1415834b7: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 19] 0x1415834bf: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 20] 0x1415834c7: mov qword ptr [rbp - 0xd8], r9`
> MOV — qword ptr [rbp - 0xd8], r9

`[ 21] 0x1415834ce: mov rax, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into rax

`[ 22] 0x1415834d6: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 23] 0x1415834de: movabs rsi, 0xc998bc477a1f6d2d`
> LOAD 64-bit constant 0xc998bc477a1f6d2d into rsi

`[ 24] 0x1415834e8: xor rsi, r15`
> XOR MIX — rsi, r15 (hash avalanche step)

`[ 25] 0x1415834eb: movabs rdx, 0x945d95c6be68eba2`
> LOAD 64-bit constant 0x945d95c6be68eba2 into rdx

`[ 26] 0x1415834f5: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 27] 0x1415834f8: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 28] 0x1415834fc: movabs rdx, 0x945d95c6be68eba1`
> LOAD 64-bit constant 0x945d95c6be68eba1 into rdx

`[ 29] 0x141583506: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 30] 0x141583509: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 31] 0x14158350c: seta r8b`
> SET FLAG BYTE — r8b

`[ 32] 0x141583510: movabs rdx, 0x578496c1812e4c01`
> LOAD 64-bit constant 0x578496c1812e4c01 into rdx

`[ 33] 0x14158351a: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 34] 0x14158351d: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 35] 0x141583520: seta r10b`
> SET FLAG BYTE — r10b

`[ 36] 0x141583524: mov rbx, r10`
> MOV — rbx, r10

`[ 37] 0x141583527: mov qword ptr [rbp - 0x10], r10`
> MOV — qword ptr [rbp - 0x10], r10

`[ 38] 0x14158352b: movabs rdx, 0x578496c1812e4c02`
> LOAD 64-bit constant 0x578496c1812e4c02 into rdx

`[ 39] 0x141583535: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 40] 0x141583538: setb dl`
> SET FLAG BYTE — dl

`[ 41] 0x14158353b: mov byte ptr [rbp - 2], dl`
> MOV — byte ptr [rbp - 2], dl

`[ 42] 0x14158353e: or dl, r8b`
> BITWISE OR — dl, r8b

`[ 43] 0x141583541: mov r11, r8`
> MOV — r11, r8

`[ 44] 0x141583544: movzx edi, dl`
> MOVZX — edi, dl

`[ 45] 0x141583547: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 46] 0x14158354a: lea rdx, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xe0]

`[ 47] 0x141583551: mov r8, rdx`
> MOV — r8, rdx

`[ 48] 0x141583554: mov r10, rdx`
> MOV — r10, rdx

`[ 49] 0x141583557: sub r8, rsi`
> SUBTRACT — r8, rsi

`[ 50] 0x14158355a: movabs rdx, 0xaaa7469039ed54ac`
> LOAD 64-bit constant 0xaaa7469039ed54ac into rdx


## Chain 142: `0x140409e44` (seed=0x6a91ca6cf57c26ab)

`[  1] 0x1427f1c54: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1427f1c58: movabs rcx, 0x5ac278721a409ca0`
> LOAD 64-bit constant 0x5ac278721a409ca0 into rcx (K1 — VIP advancement constant)

`[  3] 0x1427f1c62: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1427f1c65: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1427f1c69: movabs rdx, 0xcf8fe89f3dfda42c`
> LOAD 64-bit constant 0xcf8fe89f3dfda42c into rdx (K2 — operand mixing constant)

`[  6] 0x1427f1c73: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1427f1c7b: movabs rdx, 0xf8ae306a4e761186`
> LOAD 64-bit constant 0xf8ae306a4e761186 into rdx (K2 — operand mixing constant)

`[  8] 0x1427f1c85: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1427f1c88: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1427f1c90: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1427f1c98: movabs rax, 0x3aabbd20f083be57`
> LOAD 64-bit constant 0x3aabbd20f083be57 into rax (K3 — next-handler jump delta)

`[ 12] 0x1427f1ca2: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1427f1ca5: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x3aabbd20f083be57 (handler transition)

`[ 14] 0x14040bf65: jmp 0x1415834ac`
> JMP — 0x1415834ac

`[ 15] 0x1415834ac: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1415834ad: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1415834b0: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 18] 0x1415834b7: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 19] 0x1415834bf: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 20] 0x1415834c7: mov qword ptr [rbp - 0xd8], r9`
> MOV — qword ptr [rbp - 0xd8], r9

`[ 21] 0x1415834ce: mov rax, qword ptr [r12 + 0xf8]`
> LOAD VM context[0xf8] into rax

`[ 22] 0x1415834d6: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 23] 0x1415834de: movabs rsi, 0xc998bc477a1f6d2d`
> LOAD 64-bit constant 0xc998bc477a1f6d2d into rsi

`[ 24] 0x1415834e8: xor rsi, r15`
> XOR MIX — rsi, r15 (hash avalanche step)

`[ 25] 0x1415834eb: movabs rdx, 0x945d95c6be68eba2`
> LOAD 64-bit constant 0x945d95c6be68eba2 into rdx

`[ 26] 0x1415834f5: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 27] 0x1415834f8: setb byte ptr [rbp - 3]`
> SET FLAG BYTE — byte ptr [rbp - 3]

`[ 28] 0x1415834fc: movabs rdx, 0x945d95c6be68eba1`
> LOAD 64-bit constant 0x945d95c6be68eba1 into rdx

`[ 29] 0x141583506: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 30] 0x141583509: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 31] 0x14158350c: seta r8b`
> SET FLAG BYTE — r8b

`[ 32] 0x141583510: movabs rdx, 0x578496c1812e4c01`
> LOAD 64-bit constant 0x578496c1812e4c01 into rdx

`[ 33] 0x14158351a: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 34] 0x14158351d: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 35] 0x141583520: seta r10b`
> SET FLAG BYTE — r10b

`[ 36] 0x141583524: mov rbx, r10`
> MOV — rbx, r10

`[ 37] 0x141583527: mov qword ptr [rbp - 0x10], r10`
> MOV — qword ptr [rbp - 0x10], r10

`[ 38] 0x14158352b: movabs rdx, 0x578496c1812e4c02`
> LOAD 64-bit constant 0x578496c1812e4c02 into rdx

`[ 39] 0x141583535: cmp r15, rdx`
> COMPARE — r15, rdx (condition flag setup)

`[ 40] 0x141583538: setb dl`
> SET FLAG BYTE — dl

`[ 41] 0x14158353b: mov byte ptr [rbp - 2], dl`
> MOV — byte ptr [rbp - 2], dl

`[ 42] 0x14158353e: or dl, r8b`
> BITWISE OR — dl, r8b

`[ 43] 0x141583541: mov r11, r8`
> MOV — r11, r8

`[ 44] 0x141583544: movzx edi, dl`
> MOVZX — edi, dl

`[ 45] 0x141583547: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 46] 0x14158354a: lea rdx, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xe0]

`[ 47] 0x141583551: mov r8, rdx`
> MOV — r8, rdx

`[ 48] 0x141583554: mov r10, rdx`
> MOV — r10, rdx

`[ 49] 0x141583557: sub r8, rsi`
> SUBTRACT — r8, rsi

`[ 50] 0x14158355a: movabs rdx, 0xaaa7469039ed54ac`
> LOAD 64-bit constant 0xaaa7469039ed54ac into rdx


## Chain 143: `0x1404569f0` (seed=0x16cfea8f413f8ce8)

`[  1] 0x140084f3b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140084f3f: movabs rcx, 0x571371474970bbda`
> LOAD 64-bit constant 0x571371474970bbda into rcx (K1 — VIP advancement constant)

`[  3] 0x140084f49: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140084f4c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140084f50: movabs rdx, 0x71614df9668f23eb`
> LOAD 64-bit constant 0x71614df9668f23eb into rdx (K2 — operand mixing constant)

`[  6] 0x140084f5a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140084f5d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140084f65: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140084f6d: movabs rax, 0x921ca42975955237`
> LOAD 64-bit constant 0x921ca42975955237 into rax (K3 — next-handler jump delta)

`[ 10] 0x140084f77: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140084f7a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x921ca42975955237 (handler transition)

`[ 12] 0x14045d8bc: jmp 0x142285513`
> JMP — 0x142285513

`[ 13] 0x142285513: push rbp`
> PUSH to stack — rbp

`[ 14] 0x142285514: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x142285517: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x14228551e: mov r13, r12`
> MOV — r13, r12

`[ 17] 0x142285521: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 18] 0x142285529: mov r8, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r8 (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x142285531: mov qword ptr [rbp - 0x78], r8`
> MOV — qword ptr [rbp - 0x78], r8

`[ 20] 0x142285535: mov r10, qword ptr [r12 + 0x170]`
> LOAD VM context[0x170] into r10

`[ 21] 0x14228553d: mov r12, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r12

`[ 22] 0x142285545: movabs r11, 0x511d8d66d0433cf1`
> LOAD 64-bit constant 0x511d8d66d0433cf1 into r11

`[ 23] 0x14228554f: xor r11, r12`
> XOR MIX — r11, r12 (hash avalanche step)

`[ 24] 0x142285552: movabs rcx, 0xeb27c20692abf89f`
> LOAD 64-bit constant 0xeb27c20692abf89f into rcx

`[ 25] 0x14228555c: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 26] 0x14228555e: cmp r12, rcx`
> COMPARE — r12, rcx (condition flag setup)

`[ 27] 0x142285561: seta dl`
> SET FLAG BYTE — dl

`[ 28] 0x142285564: mov qword ptr [rbp - 0x60], rdx`
> MOV — qword ptr [rbp - 0x60], rdx

`[ 29] 0x142285568: movabs rcx, 0x80671fd9f1a5de2b`
> LOAD 64-bit constant 0x80671fd9f1a5de2b into rcx

`[ 30] 0x142285572: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 31] 0x142285574: cmp r12, rcx`
> COMPARE — r12, rcx (condition flag setup)

`[ 32] 0x142285577: seta sil`
> SET FLAG BYTE — sil

`[ 33] 0x14228557b: mov qword ptr [rbp - 0x48], rsi`
> MOV — qword ptr [rbp - 0x48], rsi

`[ 34] 0x14228557f: movabs rcx, 0x80671fd9f1a5de2c`
> LOAD 64-bit constant 0x80671fd9f1a5de2c into rcx

`[ 35] 0x142285589: cmp r12, rcx`
> COMPARE — r12, rcx (condition flag setup)

`[ 36] 0x14228558c: setb cl`
> SET FLAG BYTE — cl

`[ 37] 0x14228558f: mov byte ptr [rbp - 0x40], cl`
> MOV — byte ptr [rbp - 0x40], cl

`[ 38] 0x142285592: or cl, dl`
> BITWISE OR — cl, dl

`[ 39] 0x142285594: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 40] 0x142285597: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 41] 0x14228559e: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 42] 0x1422855a1: mov rsi, rdx`
> MOV — rsi, rdx

`[ 43] 0x1422855a4: sub rsi, r11`
> SUBTRACT — rsi, r11

`[ 44] 0x1422855a7: movabs rdi, 0xd92cb5ee778d8bea`
> LOAD 64-bit constant 0xd92cb5ee778d8bea into rdi

`[ 45] 0x1422855b1: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 46] 0x1422855b4: imul rdi, rcx`
> MULTIPLY — rdi, rcx (hash mixing step; produces avalanche)

`[ 47] 0x1422855b8: add r11, rax`
> ARITHMETIC ADD — r11, rax (accumulator update)

`[ 48] 0x1422855bb: add r11, rdi`
> ARITHMETIC ADD — r11, rdi (accumulator update)

`[ 49] 0x1422855be: mov qword ptr [rbp - 0x38], r11`
> MOV — qword ptr [rbp - 0x38], r11

`[ 50] 0x1422855c2: movabs rdi, 0x57e4b39e25c4514b`
> LOAD 64-bit constant 0x57e4b39e25c4514b into rdi


## Chain 144: `0x1403d0b2f` (seed=0x9705e1e9f92a4cb4)

`[  1] 0x1401bec61: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401bec65: movabs rcx, 0x3c2c73ab4ad423fd`
> LOAD 64-bit constant 0x3c2c73ab4ad423fd into rcx (K1 — VIP advancement constant)

`[  3] 0x1401bec6f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401bec72: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401bec76: movabs rdx, 0x9d85367ed8e1688d`
> LOAD 64-bit constant 0x9d85367ed8e1688d into rdx (K2 — operand mixing constant)

`[  6] 0x1401bec80: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1401bec83: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1401bec8b: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1401bec93: movabs rax, 0x2ccdaa6abc40d63e`
> LOAD 64-bit constant 0x2ccdaa6abc40d63e into rax (K3 — next-handler jump delta)

`[ 10] 0x1401bec9d: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1401beca0: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x2ccdaa6abc40d63e (handler transition)

`[ 12] 0x1403f84b2: jmp 0x1412e92b8`
> JMP — 0x1412e92b8

`[ 13] 0x1412e92b8: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1412e92b9: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1412e92bc: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x1412e92c3: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 17] 0x1412e92cb: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 18] 0x1412e92d3: movabs rdx, 0x405afc55673d6cbf`
> LOAD 64-bit constant 0x405afc55673d6cbf into rdx

`[ 19] 0x1412e92dd: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 20] 0x1412e92e0: movabs rax, 0xcdedaefdd5c86a27`
> LOAD 64-bit constant 0xcdedaefdd5c86a27 into rax

`[ 21] 0x1412e92ea: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 22] 0x1412e92ec: cmp rbx, rax`
> COMPARE — rbx, rax (condition flag setup)

`[ 23] 0x1412e92ef: seta dil`
> SET FLAG BYTE — dil

`[ 24] 0x1412e92f3: movabs rax, 0x5c9e2f600b74c6e1`
> LOAD 64-bit constant 0x5c9e2f600b74c6e1 into rax

`[ 25] 0x1412e92fd: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 26] 0x1412e9300: cmp rbx, rax`
> COMPARE — rbx, rax (condition flag setup)

`[ 27] 0x1412e9303: seta r8b`
> SET FLAG BYTE — r8b

`[ 28] 0x1412e9307: mov r13, r8`
> MOV — r13, r8

`[ 29] 0x1412e930a: movabs rax, 0x5c9e2f600b74c6e2`
> LOAD 64-bit constant 0x5c9e2f600b74c6e2 into rax

`[ 30] 0x1412e9314: cmp rbx, rax`
> COMPARE — rbx, rax (condition flag setup)

`[ 31] 0x1412e9317: setb al`
> SET FLAG BYTE — al

`[ 32] 0x1412e931a: mov byte ptr [rbp - 1], al`
> MOV — byte ptr [rbp - 1], al

`[ 33] 0x1412e931d: or al, dil`
> BITWISE OR — al, dil

`[ 34] 0x1412e9320: mov r15, rdi`
> MOV — r15, rdi

`[ 35] 0x1412e9323: movzx eax, al`
> MOVZX — eax, al

`[ 36] 0x1412e9326: lea rsi, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xe0]

`[ 37] 0x1412e932d: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 38] 0x1412e9330: mov rdi, rsi`
> MOV — rdi, rsi

`[ 39] 0x1412e9333: sub rdi, rdx`
> SUBTRACT — rdi, rdx

`[ 40] 0x1412e9336: movabs r8, 0x3db3cf5bd29f5736`
> LOAD 64-bit constant 0x3db3cf5bd29f5736 into r8

`[ 41] 0x1412e9340: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)

`[ 42] 0x1412e9343: imul r8, rax`
> MULTIPLY — r8, rax (hash mixing step; produces avalanche)

`[ 43] 0x1412e9347: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 44] 0x1412e934a: movabs rax, 0xe66029ee7fc11a09`
> LOAD 64-bit constant 0xe66029ee7fc11a09 into rax

`[ 45] 0x1412e9354: xor rax, rbx`
> XOR MIX — rax, rbx (hash avalanche step)

`[ 46] 0x1412e9357: movabs rdi, 0xef1781541c991f48`
> LOAD 64-bit constant 0xef1781541c991f48 into rdi

`[ 47] 0x1412e9361: add rdi, rax`
> ARITHMETIC ADD — rdi, rax (accumulator update)

`[ 48] 0x1412e9364: xor rdi, qword ptr [r12 + 0x158]`
> XOR MIX — rdi, qword ptr [r12 + 0x158] (hash avalanche step)

`[ 49] 0x1412e936c: mov qword ptr [rbp - 0x30], rdi`
> MOV — qword ptr [rbp - 0x30], rdi

`[ 50] 0x1412e9370: add rdx, r8`
> ARITHMETIC ADD — rdx, r8 (accumulator update)


## Chain 145: `0x140456ca2` (seed=0xf42d83dc8c35dcf0)

`[  1] 0x14268960d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142689611: movabs rcx, 0xdf04d1b8b7c893c1`
> LOAD 64-bit constant 0xdf04d1b8b7c893c1 into rcx (K1 — VIP advancement constant)

`[  3] 0x14268961b: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14268961e: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142689622: movabs rdx, 0x89bbaf32296c5711`
> LOAD 64-bit constant 0x89bbaf32296c5711 into rdx (K2 — operand mixing constant)

`[  6] 0x14268962c: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14268962f: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142689637: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14268963f: movabs rax, 0x2ccdaa6abc40d63e`
> LOAD 64-bit constant 0x2ccdaa6abc40d63e into rax (K3 — next-handler jump delta)

`[ 10] 0x142689649: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14268964c: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x2ccdaa6abc40d63e (handler transition)

`[ 12] 0x1403f84b2: jmp 0x1412e92b8`
> JMP — 0x1412e92b8

`[ 13] 0x1412e92b8: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1412e92b9: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1412e92bc: sub rsp, 0xe0`
> SUBTRACT — rsp, 0xe0

`[ 16] 0x1412e92c3: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 17] 0x1412e92cb: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 18] 0x1412e92d3: movabs rdx, 0x405afc55673d6cbf`
> LOAD 64-bit constant 0x405afc55673d6cbf into rdx

`[ 19] 0x1412e92dd: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 20] 0x1412e92e0: movabs rax, 0xcdedaefdd5c86a27`
> LOAD 64-bit constant 0xcdedaefdd5c86a27 into rax

`[ 21] 0x1412e92ea: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 22] 0x1412e92ec: cmp rbx, rax`
> COMPARE — rbx, rax (condition flag setup)

`[ 23] 0x1412e92ef: seta dil`
> SET FLAG BYTE — dil

`[ 24] 0x1412e92f3: movabs rax, 0x5c9e2f600b74c6e1`
> LOAD 64-bit constant 0x5c9e2f600b74c6e1 into rax

`[ 25] 0x1412e92fd: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 26] 0x1412e9300: cmp rbx, rax`
> COMPARE — rbx, rax (condition flag setup)

`[ 27] 0x1412e9303: seta r8b`
> SET FLAG BYTE — r8b

`[ 28] 0x1412e9307: mov r13, r8`
> MOV — r13, r8

`[ 29] 0x1412e930a: movabs rax, 0x5c9e2f600b74c6e2`
> LOAD 64-bit constant 0x5c9e2f600b74c6e2 into rax

`[ 30] 0x1412e9314: cmp rbx, rax`
> COMPARE — rbx, rax (condition flag setup)

`[ 31] 0x1412e9317: setb al`
> SET FLAG BYTE — al

`[ 32] 0x1412e931a: mov byte ptr [rbp - 1], al`
> MOV — byte ptr [rbp - 1], al

`[ 33] 0x1412e931d: or al, dil`
> BITWISE OR — al, dil

`[ 34] 0x1412e9320: mov r15, rdi`
> MOV — r15, rdi

`[ 35] 0x1412e9323: movzx eax, al`
> MOVZX — eax, al

`[ 36] 0x1412e9326: lea rsi, [rbp - 0xe0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xe0]

`[ 37] 0x1412e932d: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 38] 0x1412e9330: mov rdi, rsi`
> MOV — rdi, rsi

`[ 39] 0x1412e9333: sub rdi, rdx`
> SUBTRACT — rdi, rdx

`[ 40] 0x1412e9336: movabs r8, 0x3db3cf5bd29f5736`
> LOAD 64-bit constant 0x3db3cf5bd29f5736 into r8

`[ 41] 0x1412e9340: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)

`[ 42] 0x1412e9343: imul r8, rax`
> MULTIPLY — r8, rax (hash mixing step; produces avalanche)

`[ 43] 0x1412e9347: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 44] 0x1412e934a: movabs rax, 0xe66029ee7fc11a09`
> LOAD 64-bit constant 0xe66029ee7fc11a09 into rax

`[ 45] 0x1412e9354: xor rax, rbx`
> XOR MIX — rax, rbx (hash avalanche step)

`[ 46] 0x1412e9357: movabs rdi, 0xef1781541c991f48`
> LOAD 64-bit constant 0xef1781541c991f48 into rdi

`[ 47] 0x1412e9361: add rdi, rax`
> ARITHMETIC ADD — rdi, rax (accumulator update)

`[ 48] 0x1412e9364: xor rdi, qword ptr [r12 + 0x158]`
> XOR MIX — rdi, qword ptr [r12 + 0x158] (hash avalanche step)

`[ 49] 0x1412e936c: mov qword ptr [rbp - 0x30], rdi`
> MOV — qword ptr [rbp - 0x30], rdi

`[ 50] 0x1412e9370: add rdx, r8`
> ARITHMETIC ADD — rdx, r8 (accumulator update)


## Chain 146: `0x1403bbe41` (seed=0x973bab08eba5b4a2)

`[  1] 0x140fd122c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140fd1230: movabs rcx, 0xc8c438f4949da0b4`
> LOAD 64-bit constant 0xc8c438f4949da0b4 into rcx (K1 — VIP advancement constant)

`[  3] 0x140fd123a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140fd123d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140fd1241: movabs rdx, 0xe9cd42c338cbf9ed`
> LOAD 64-bit constant 0xe9cd42c338cbf9ed into rdx (K2 — operand mixing constant)

`[  6] 0x140fd124b: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140fd124e: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140fd1256: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140fd125e: movabs rax, 0xa0001c0280029368`
> LOAD 64-bit constant 0xa0001c0280029368 into rax (K3 — next-handler jump delta)

`[ 10] 0x140fd1268: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140fd126b: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa0001c0280029368 (handler transition)

`[ 12] 0x140462681: jmp 0x14232c2c2`
> JMP — 0x14232c2c2

`[ 13] 0x14232c2c2: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14232c2c3: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14232c2c6: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x14232c2cd: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 17] 0x14232c2d5: mov qword ptr [rbp - 0xc8], r8`
> MOV — qword ptr [rbp - 0xc8], r8

`[ 18] 0x14232c2dc: mov r10, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into r10

`[ 19] 0x14232c2e4: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 20] 0x14232c2ec: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 21] 0x14232c2f3: mov rcx, rdx`
> MOV — rcx, rdx

`[ 22] 0x14232c2f6: mov r11, rdx`
> MOV — r11, rdx

`[ 23] 0x14232c2f9: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 24] 0x14232c2fc: mov qword ptr [rbp - 0xb8], r10`
> MOV — qword ptr [rbp - 0xb8], r10

`[ 25] 0x14232c303: movabs rax, 0xce37389885ef6741`
> LOAD 64-bit constant 0xce37389885ef6741 into rax

`[ 26] 0x14232c30d: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 27] 0x14232c310: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 28] 0x14232c313: seta r13b`
> SET FLAG BYTE — r13b

`[ 29] 0x14232c317: movabs rax, 0x79e07bfd1654ac4b`
> LOAD 64-bit constant 0x79e07bfd1654ac4b into rax

`[ 30] 0x14232c321: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 31] 0x14232c324: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 32] 0x14232c327: seta r15b`
> SET FLAG BYTE — r15b

`[ 33] 0x14232c32b: movabs rax, 0x79e07bfd1654ac4c`
> LOAD 64-bit constant 0x79e07bfd1654ac4c into rax

`[ 34] 0x14232c335: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 35] 0x14232c338: setb al`
> SET FLAG BYTE — al

`[ 36] 0x14232c33b: or al, r13b`
> BITWISE OR — al, r13b

`[ 37] 0x14232c33e: movzx eax, al`
> MOVZX — eax, al

`[ 38] 0x14232c341: imul rax, rcx`
> MULTIPLY — rax, rcx (hash mixing step; produces avalanche)

`[ 39] 0x14232c345: movabs rcx, 0x1ceec603f952f878`
> LOAD 64-bit constant 0x1ceec603f952f878 into rcx

`[ 40] 0x14232c34f: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 41] 0x14232c352: movabs rsi, 0x385f7b25978cd7a8`
> LOAD 64-bit constant 0x385f7b25978cd7a8 into rsi

`[ 42] 0x14232c35c: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 43] 0x14232c35f: xor rsi, qword ptr [r12 + 0x150]`
> XOR MIX — rsi, qword ptr [r12 + 0x150] (hash avalanche step)

`[ 44] 0x14232c367: mov qword ptr [rbp - 0xa0], rsi`
> MOV — qword ptr [rbp - 0xa0], rsi

`[ 45] 0x14232c36e: movabs rdi, 0x63c79ba3f16aef5b`
> LOAD 64-bit constant 0x63c79ba3f16aef5b into rdi

`[ 46] 0x14232c378: xor rdi, r9`
> XOR MIX — rdi, r9 (hash avalanche step)

`[ 47] 0x14232c37b: mov rcx, r8`
> MOV — rcx, r8

`[ 48] 0x14232c37e: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 49] 0x14232c381: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 50] 0x14232c384: movabs rsi, 0x1d3089902ae4be34`
> LOAD 64-bit constant 0x1d3089902ae4be34 into rsi


## Chain 147: `0x140410587` (seed=0xb38af599fb33b3b3)

`[  1] 0x1429ac263: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1429ac267: movabs rcx, 0xac74ee63850fa1a3`
> LOAD 64-bit constant 0xac74ee63850fa1a3 into rcx (K1 — VIP advancement constant)

`[  3] 0x1429ac271: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1429ac274: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1429ac278: movabs rdx, 0x494355212a8d4536`
> LOAD 64-bit constant 0x494355212a8d4536 into rdx (K2 — operand mixing constant)

`[  6] 0x1429ac282: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1429ac285: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1429ac28d: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1429ac295: movabs rax, 0xa0001c0280029368`
> LOAD 64-bit constant 0xa0001c0280029368 into rax (K3 — next-handler jump delta)

`[ 10] 0x1429ac29f: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1429ac2a2: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa0001c0280029368 (handler transition)

`[ 12] 0x140462681: jmp 0x14232c2c2`
> JMP — 0x14232c2c2

`[ 13] 0x14232c2c2: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14232c2c3: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14232c2c6: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x14232c2cd: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 17] 0x14232c2d5: mov qword ptr [rbp - 0xc8], r8`
> MOV — qword ptr [rbp - 0xc8], r8

`[ 18] 0x14232c2dc: mov r10, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into r10

`[ 19] 0x14232c2e4: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 20] 0x14232c2ec: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 21] 0x14232c2f3: mov rcx, rdx`
> MOV — rcx, rdx

`[ 22] 0x14232c2f6: mov r11, rdx`
> MOV — r11, rdx

`[ 23] 0x14232c2f9: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 24] 0x14232c2fc: mov qword ptr [rbp - 0xb8], r10`
> MOV — qword ptr [rbp - 0xb8], r10

`[ 25] 0x14232c303: movabs rax, 0xce37389885ef6741`
> LOAD 64-bit constant 0xce37389885ef6741 into rax

`[ 26] 0x14232c30d: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 27] 0x14232c310: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 28] 0x14232c313: seta r13b`
> SET FLAG BYTE — r13b

`[ 29] 0x14232c317: movabs rax, 0x79e07bfd1654ac4b`
> LOAD 64-bit constant 0x79e07bfd1654ac4b into rax

`[ 30] 0x14232c321: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 31] 0x14232c324: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 32] 0x14232c327: seta r15b`
> SET FLAG BYTE — r15b

`[ 33] 0x14232c32b: movabs rax, 0x79e07bfd1654ac4c`
> LOAD 64-bit constant 0x79e07bfd1654ac4c into rax

`[ 34] 0x14232c335: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 35] 0x14232c338: setb al`
> SET FLAG BYTE — al

`[ 36] 0x14232c33b: or al, r13b`
> BITWISE OR — al, r13b

`[ 37] 0x14232c33e: movzx eax, al`
> MOVZX — eax, al

`[ 38] 0x14232c341: imul rax, rcx`
> MULTIPLY — rax, rcx (hash mixing step; produces avalanche)

`[ 39] 0x14232c345: movabs rcx, 0x1ceec603f952f878`
> LOAD 64-bit constant 0x1ceec603f952f878 into rcx

`[ 40] 0x14232c34f: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 41] 0x14232c352: movabs rsi, 0x385f7b25978cd7a8`
> LOAD 64-bit constant 0x385f7b25978cd7a8 into rsi

`[ 42] 0x14232c35c: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 43] 0x14232c35f: xor rsi, qword ptr [r12 + 0x150]`
> XOR MIX — rsi, qword ptr [r12 + 0x150] (hash avalanche step)

`[ 44] 0x14232c367: mov qword ptr [rbp - 0xa0], rsi`
> MOV — qword ptr [rbp - 0xa0], rsi

`[ 45] 0x14232c36e: movabs rdi, 0x63c79ba3f16aef5b`
> LOAD 64-bit constant 0x63c79ba3f16aef5b into rdi

`[ 46] 0x14232c378: xor rdi, r9`
> XOR MIX — rdi, r9 (hash avalanche step)

`[ 47] 0x14232c37b: mov rcx, r8`
> MOV — rcx, r8

`[ 48] 0x14232c37e: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 49] 0x14232c381: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 50] 0x14232c384: movabs rsi, 0x1d3089902ae4be34`
> LOAD 64-bit constant 0x1d3089902ae4be34 into rsi


## Chain 148: `0x140494c4e` (seed=0x8379b8a602ab3708)

`[  1] 0x1427569f7: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1427569fb: movabs rcx, 0xdc862b577d981e4e`
> LOAD 64-bit constant 0xdc862b577d981e4e into rcx (K1 — VIP advancement constant)

`[  3] 0x142756a05: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142756a08: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142756a0c: movabs rdx, 0x7c7d61f2f22ee687`
> LOAD 64-bit constant 0x7c7d61f2f22ee687 into rdx (K2 — operand mixing constant)

`[  6] 0x142756a16: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142756a19: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142756a21: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142756a29: movabs rax, 0xa0001c0280029368`
> LOAD 64-bit constant 0xa0001c0280029368 into rax (K3 — next-handler jump delta)

`[ 10] 0x142756a33: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142756a36: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa0001c0280029368 (handler transition)

`[ 12] 0x140462681: jmp 0x14232c2c2`
> JMP — 0x14232c2c2

`[ 13] 0x14232c2c2: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14232c2c3: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14232c2c6: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x14232c2cd: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 17] 0x14232c2d5: mov qword ptr [rbp - 0xc8], r8`
> MOV — qword ptr [rbp - 0xc8], r8

`[ 18] 0x14232c2dc: mov r10, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into r10

`[ 19] 0x14232c2e4: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 20] 0x14232c2ec: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 21] 0x14232c2f3: mov rcx, rdx`
> MOV — rcx, rdx

`[ 22] 0x14232c2f6: mov r11, rdx`
> MOV — r11, rdx

`[ 23] 0x14232c2f9: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 24] 0x14232c2fc: mov qword ptr [rbp - 0xb8], r10`
> MOV — qword ptr [rbp - 0xb8], r10

`[ 25] 0x14232c303: movabs rax, 0xce37389885ef6741`
> LOAD 64-bit constant 0xce37389885ef6741 into rax

`[ 26] 0x14232c30d: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 27] 0x14232c310: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 28] 0x14232c313: seta r13b`
> SET FLAG BYTE — r13b

`[ 29] 0x14232c317: movabs rax, 0x79e07bfd1654ac4b`
> LOAD 64-bit constant 0x79e07bfd1654ac4b into rax

`[ 30] 0x14232c321: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 31] 0x14232c324: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 32] 0x14232c327: seta r15b`
> SET FLAG BYTE — r15b

`[ 33] 0x14232c32b: movabs rax, 0x79e07bfd1654ac4c`
> LOAD 64-bit constant 0x79e07bfd1654ac4c into rax

`[ 34] 0x14232c335: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 35] 0x14232c338: setb al`
> SET FLAG BYTE — al

`[ 36] 0x14232c33b: or al, r13b`
> BITWISE OR — al, r13b

`[ 37] 0x14232c33e: movzx eax, al`
> MOVZX — eax, al

`[ 38] 0x14232c341: imul rax, rcx`
> MULTIPLY — rax, rcx (hash mixing step; produces avalanche)

`[ 39] 0x14232c345: movabs rcx, 0x1ceec603f952f878`
> LOAD 64-bit constant 0x1ceec603f952f878 into rcx

`[ 40] 0x14232c34f: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 41] 0x14232c352: movabs rsi, 0x385f7b25978cd7a8`
> LOAD 64-bit constant 0x385f7b25978cd7a8 into rsi

`[ 42] 0x14232c35c: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 43] 0x14232c35f: xor rsi, qword ptr [r12 + 0x150]`
> XOR MIX — rsi, qword ptr [r12 + 0x150] (hash avalanche step)

`[ 44] 0x14232c367: mov qword ptr [rbp - 0xa0], rsi`
> MOV — qword ptr [rbp - 0xa0], rsi

`[ 45] 0x14232c36e: movabs rdi, 0x63c79ba3f16aef5b`
> LOAD 64-bit constant 0x63c79ba3f16aef5b into rdi

`[ 46] 0x14232c378: xor rdi, r9`
> XOR MIX — rdi, r9 (hash avalanche step)

`[ 47] 0x14232c37b: mov rcx, r8`
> MOV — rcx, r8

`[ 48] 0x14232c37e: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 49] 0x14232c381: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 50] 0x14232c384: movabs rsi, 0x1d3089902ae4be34`
> LOAD 64-bit constant 0x1d3089902ae4be34 into rsi


## Chain 149: `0x14038e395` (seed=0x39443995c241e97e)

`[  1] 0x141bc4799: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141bc479d: movabs rcx, 0x7d7d5e7791346815`
> LOAD 64-bit constant 0x7d7d5e7791346815 into rcx (K1 — VIP advancement constant)

`[  3] 0x141bc47a7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141bc47aa: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141bc47ae: movabs rdx, 0x14a7c9d0b8f939ff`
> LOAD 64-bit constant 0x14a7c9d0b8f939ff into rdx (K2 — operand mixing constant)

`[  6] 0x141bc47b8: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141bc47bb: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141bc47c3: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141bc47cb: movabs rax, 0x493e67f2acc7db3a`
> LOAD 64-bit constant 0x493e67f2acc7db3a into rax (K3 — next-handler jump delta)

`[ 10] 0x141bc47d5: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141bc47d8: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x493e67f2acc7db3a (handler transition)

`[ 12] 0x1403e6a90: jmp 0x14107763a`
> JMP — 0x14107763a

`[ 13] 0x14107763a: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14107763b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14107763e: sub rsp, 0x118`
> SUBTRACT — rsp, 0x118

`[ 16] 0x141077645: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403e6a90)

`[ 17] 0x141077649: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 18] 0x141077650: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x141077655: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 20] 0x141077659: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x14107765e: mov qword ptr [rbp - 0xf8], rax`
> MOV — qword ptr [rbp - 0xf8], rax

`[ 22] 0x141077665: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 23] 0x14107766d: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 24] 0x141077675: mov rcx, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rcx

`[ 25] 0x14107767d: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx

`[ 26] 0x141077681: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 27] 0x141077689: lea rax, [rbp - 0x118]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x118]

`[ 28] 0x141077690: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 29] 0x141077693: movabs rdx, 0xd500eaf7de68d239`
> LOAD 64-bit constant 0xd500eaf7de68d239 into rdx

`[ 30] 0x14107769d: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 31] 0x14107769f: cmp rbx, rdx`
> COMPARE — rbx, rdx (condition flag setup)

`[ 32] 0x1410776a2: seta dil`
> SET FLAG BYTE — dil

`[ 33] 0x1410776a6: mov r8, rdi`
> MOV — r8, rdi

`[ 34] 0x1410776a9: movabs rdx, 0x60c0ab9b88f9a741`
> LOAD 64-bit constant 0x60c0ab9b88f9a741 into rdx

`[ 35] 0x1410776b3: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 36] 0x1410776b6: movabs rdi, 0x28f72e69477b405d`
> LOAD 64-bit constant 0x28f72e69477b405d into rdi

`[ 37] 0x1410776c0: add rdi, r10`
> ARITHMETIC ADD — rdi, r10 (accumulator update)

`[ 38] 0x1410776c3: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 39] 0x1410776c6: mov qword ptr [rbp - 0x48], rdi`
> MOV — qword ptr [rbp - 0x48], rdi

`[ 40] 0x1410776ca: mov rdx, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rdx

`[ 41] 0x1410776d2: mov qword ptr [rbp - 0x78], rdx`
> MOV — qword ptr [rbp - 0x78], rdx

`[ 42] 0x1410776d6: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash mixing step; produces avalanche)

`[ 43] 0x1410776da: mov r14, r8`
> MOV — r14, r8

`[ 44] 0x1410776dd: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 45] 0x1410776e5: mov rdx, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into rdx

`[ 46] 0x1410776ed: mov qword ptr [rbp - 0x100], rdx`
> MOV — qword ptr [rbp - 0x100], rdx

`[ 47] 0x1410776f4: mov rdx, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rdx

`[ 48] 0x1410776fc: mov qword ptr [rbp - 0x108], rdx`
> MOV — qword ptr [rbp - 0x108], rdx

`[ 49] 0x141077703: mov rdx, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rdx

`[ 50] 0x14107770b: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx


## Chain 150: `0x1403f141c` (seed=0x214c4939501f83a9)

`[  1] 0x1421ac65e: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1421ac662: movabs rcx, 0x95754ed40356cdea`
> LOAD 64-bit constant 0x95754ed40356cdea into rcx (K1 — VIP advancement constant)

`[  3] 0x1421ac66c: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1421ac66f: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1421ac673: movabs rdx, 0xbe280510762f1a2a`
> LOAD 64-bit constant 0xbe280510762f1a2a into rdx (K2 — operand mixing constant)

`[  6] 0x1421ac67d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1421ac680: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1421ac688: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1421ac690: movabs rax, 0x493e67f2acc7db3a`
> LOAD 64-bit constant 0x493e67f2acc7db3a into rax (K3 — next-handler jump delta)

`[ 10] 0x1421ac69a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1421ac69d: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x493e67f2acc7db3a (handler transition)

`[ 12] 0x1403e6a90: jmp 0x14107763a`
> JMP — 0x14107763a

`[ 13] 0x14107763a: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14107763b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14107763e: sub rsp, 0x118`
> SUBTRACT — rsp, 0x118

`[ 16] 0x141077645: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403e6a90)

`[ 17] 0x141077649: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 18] 0x141077650: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x141077655: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 20] 0x141077659: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x14107765e: mov qword ptr [rbp - 0xf8], rax`
> MOV — qword ptr [rbp - 0xf8], rax

`[ 22] 0x141077665: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 23] 0x14107766d: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 24] 0x141077675: mov rcx, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rcx

`[ 25] 0x14107767d: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx

`[ 26] 0x141077681: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 27] 0x141077689: lea rax, [rbp - 0x118]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x118]

`[ 28] 0x141077690: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 29] 0x141077693: movabs rdx, 0xd500eaf7de68d239`
> LOAD 64-bit constant 0xd500eaf7de68d239 into rdx

`[ 30] 0x14107769d: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 31] 0x14107769f: cmp rbx, rdx`
> COMPARE — rbx, rdx (condition flag setup)

`[ 32] 0x1410776a2: seta dil`
> SET FLAG BYTE — dil

`[ 33] 0x1410776a6: mov r8, rdi`
> MOV — r8, rdi

`[ 34] 0x1410776a9: movabs rdx, 0x60c0ab9b88f9a741`
> LOAD 64-bit constant 0x60c0ab9b88f9a741 into rdx

`[ 35] 0x1410776b3: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 36] 0x1410776b6: movabs rdi, 0x28f72e69477b405d`
> LOAD 64-bit constant 0x28f72e69477b405d into rdi

`[ 37] 0x1410776c0: add rdi, r10`
> ARITHMETIC ADD — rdi, r10 (accumulator update)

`[ 38] 0x1410776c3: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 39] 0x1410776c6: mov qword ptr [rbp - 0x48], rdi`
> MOV — qword ptr [rbp - 0x48], rdi

`[ 40] 0x1410776ca: mov rdx, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rdx

`[ 41] 0x1410776d2: mov qword ptr [rbp - 0x78], rdx`
> MOV — qword ptr [rbp - 0x78], rdx

`[ 42] 0x1410776d6: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash mixing step; produces avalanche)

`[ 43] 0x1410776da: mov r14, r8`
> MOV — r14, r8

`[ 44] 0x1410776dd: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 45] 0x1410776e5: mov rdx, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into rdx

`[ 46] 0x1410776ed: mov qword ptr [rbp - 0x100], rdx`
> MOV — qword ptr [rbp - 0x100], rdx

`[ 47] 0x1410776f4: mov rdx, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rdx

`[ 48] 0x1410776fc: mov qword ptr [rbp - 0x108], rdx`
> MOV — qword ptr [rbp - 0x108], rdx

`[ 49] 0x141077703: mov rdx, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rdx

`[ 50] 0x14107770b: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx


## Chain 151: `0x140417e13` (seed=0x16293596291e3da7)

`[  1] 0x140170148: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14017014c: movabs rcx, 0xa09862772a5813ec`
> LOAD 64-bit constant 0xa09862772a5813ec into rcx (K1 — VIP advancement constant)

`[  3] 0x140170156: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140170159: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14017015d: movabs rdx, 0xa19f44770730b2a2`
> LOAD 64-bit constant 0xa19f44770730b2a2 into rdx (K2 — operand mixing constant)

`[  6] 0x140170167: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14017016a: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140170172: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14017017a: movabs rax, 0x493e67f2acc7db3a`
> LOAD 64-bit constant 0x493e67f2acc7db3a into rax (K3 — next-handler jump delta)

`[ 10] 0x140170184: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140170187: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x493e67f2acc7db3a (handler transition)

`[ 12] 0x1403e6a90: jmp 0x14107763a`
> JMP — 0x14107763a

`[ 13] 0x14107763a: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14107763b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14107763e: sub rsp, 0x118`
> SUBTRACT — rsp, 0x118

`[ 16] 0x141077645: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403e6a90)

`[ 17] 0x141077649: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 18] 0x141077650: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x141077655: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 20] 0x141077659: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x14107765e: mov qword ptr [rbp - 0xf8], rax`
> MOV — qword ptr [rbp - 0xf8], rax

`[ 22] 0x141077665: mov r11, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r11

`[ 23] 0x14107766d: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 24] 0x141077675: mov rcx, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rcx

`[ 25] 0x14107767d: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx

`[ 26] 0x141077681: mov rbx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rbx

`[ 27] 0x141077689: lea rax, [rbp - 0x118]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x118]

`[ 28] 0x141077690: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 29] 0x141077693: movabs rdx, 0xd500eaf7de68d239`
> LOAD 64-bit constant 0xd500eaf7de68d239 into rdx

`[ 30] 0x14107769d: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 31] 0x14107769f: cmp rbx, rdx`
> COMPARE — rbx, rdx (condition flag setup)

`[ 32] 0x1410776a2: seta dil`
> SET FLAG BYTE — dil

`[ 33] 0x1410776a6: mov r8, rdi`
> MOV — r8, rdi

`[ 34] 0x1410776a9: movabs rdx, 0x60c0ab9b88f9a741`
> LOAD 64-bit constant 0x60c0ab9b88f9a741 into rdx

`[ 35] 0x1410776b3: xor rdx, rbx`
> XOR MIX — rdx, rbx (hash avalanche step)

`[ 36] 0x1410776b6: movabs rdi, 0x28f72e69477b405d`
> LOAD 64-bit constant 0x28f72e69477b405d into rdi

`[ 37] 0x1410776c0: add rdi, r10`
> ARITHMETIC ADD — rdi, r10 (accumulator update)

`[ 38] 0x1410776c3: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 39] 0x1410776c6: mov qword ptr [rbp - 0x48], rdi`
> MOV — qword ptr [rbp - 0x48], rdi

`[ 40] 0x1410776ca: mov rdx, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rdx

`[ 41] 0x1410776d2: mov qword ptr [rbp - 0x78], rdx`
> MOV — qword ptr [rbp - 0x78], rdx

`[ 42] 0x1410776d6: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash mixing step; produces avalanche)

`[ 43] 0x1410776da: mov r14, r8`
> MOV — r14, r8

`[ 44] 0x1410776dd: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 45] 0x1410776e5: mov rdx, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into rdx

`[ 46] 0x1410776ed: mov qword ptr [rbp - 0x100], rdx`
> MOV — qword ptr [rbp - 0x100], rdx

`[ 47] 0x1410776f4: mov rdx, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rdx

`[ 48] 0x1410776fc: mov qword ptr [rbp - 0x108], rdx`
> MOV — qword ptr [rbp - 0x108], rdx

`[ 49] 0x141077703: mov rdx, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rdx

`[ 50] 0x14107770b: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx


## Chain 152: `0x14047c8b1` (seed=0x134b0ef2ff92c069)

`[  1] 0x1400bf999: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400bf99d: movabs rcx, 0xf9cd50c01eb9886b`
> LOAD 64-bit constant 0xf9cd50c01eb9886b into rcx (K1 — VIP advancement constant)

`[  3] 0x1400bf9a7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400bf9aa: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400bf9ae: movabs rdx, 0xee3011638de13425`
> LOAD 64-bit constant 0xee3011638de13425 into rdx (K2 — operand mixing constant)

`[  6] 0x1400bf9b8: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1400bf9c0: movabs rdx, 0xd14012424c6ed608`
> LOAD 64-bit constant 0xd14012424c6ed608 into rdx (K2 — operand mixing constant)

`[  8] 0x1400bf9ca: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1400bf9cd: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1400bf9d5: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1400bf9dd: movabs rax, 0xf2e7a04ce1f3f87d`
> LOAD 64-bit constant 0xf2e7a04ce1f3f87d into rax (K3 — next-handler jump delta)

`[ 12] 0x1400bf9e7: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1400bf9ea: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf2e7a04ce1f3f87d (handler transition)

`[ 14] 0x140407f14: jmp 0x1414ee818`
> JMP — 0x1414ee818

`[ 15] 0x1414ee818: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1414ee819: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1414ee81c: sub rsp, 0xe8`
> SUBTRACT — rsp, 0xe8

`[ 18] 0x1414ee823: mov rax, r12`
> MOV — rax, r12

`[ 19] 0x1414ee826: mov r8, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r8

`[ 20] 0x1414ee82e: mov r10, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r10

`[ 21] 0x1414ee836: mov r9, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r9 (dispatcher base — adds base to compute next-handler address)

`[ 22] 0x1414ee83e: mov qword ptr [rbp - 0xe0], r9`
> MOV — qword ptr [rbp - 0xe0], r9

`[ 23] 0x1414ee845: mov r13, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r13

`[ 24] 0x1414ee84d: movabs r12, 0xe612f7a93a187f0`
> LOAD 64-bit constant 0xe612f7a93a187f0 into r12

`[ 25] 0x1414ee857: xor r12, r13`
> XOR MIX — r12, r13 (hash avalanche step)

`[ 26] 0x1414ee85a: movabs rcx, 0x6a9699aae43a09ad`
> LOAD 64-bit constant 0x6a9699aae43a09ad into rcx

`[ 27] 0x1414ee864: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 28] 0x1414ee866: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 29] 0x1414ee869: seta dl`
> SET FLAG BYTE — dl

`[ 30] 0x1414ee86c: mov qword ptr [rbp - 0x10], rdx`
> MOV — qword ptr [rbp - 0x10], rdx

`[ 31] 0x1414ee870: lea rcx, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xe8]

`[ 32] 0x1414ee877: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 33] 0x1414ee87a: sub rcx, r12`
> SUBTRACT — rcx, r12

`[ 34] 0x1414ee87d: movabs rsi, 0x5934a8befcaefed1`
> LOAD 64-bit constant 0x5934a8befcaefed1 into rsi

`[ 35] 0x1414ee887: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 36] 0x1414ee88a: imul rsi, rdx`
> MULTIPLY — rsi, rdx (hash mixing step; produces avalanche)

`[ 37] 0x1414ee88e: movabs rcx, 0xe15a581d7d674a59`
> LOAD 64-bit constant 0xe15a581d7d674a59 into rcx

`[ 38] 0x1414ee898: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 39] 0x1414ee89a: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 40] 0x1414ee89d: seta dil`
> SET FLAG BYTE — dil

`[ 41] 0x1414ee8a1: mov r11, rdi`
> MOV — r11, rdi

`[ 42] 0x1414ee8a4: movabs rcx, 0xd0822da82b6231f`
> LOAD 64-bit constant 0xd0822da82b6231f into rcx

`[ 43] 0x1414ee8ae: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 44] 0x1414ee8b1: sub rcx, r12`
> SUBTRACT — rcx, r12

`[ 45] 0x1414ee8b4: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 46] 0x1414ee8b7: movabs rdi, 0x6fb1a4cf2df7496b`
> LOAD 64-bit constant 0x6fb1a4cf2df7496b into rdi

`[ 47] 0x1414ee8c1: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 48] 0x1414ee8c4: imul rdi, r11`
> MULTIPLY — rdi, r11 (hash mixing step; produces avalanche)

`[ 49] 0x1414ee8c8: mov qword ptr [rbp - 0x18], r11`
> MOV — qword ptr [rbp - 0x18], r11

`[ 50] 0x1414ee8cc: add r12, r10`
> ARITHMETIC ADD — r12, r10 (accumulator update)


## Chain 153: `0x140420cf9` (seed=0xe6764f27258c338b)

`[  1] 0x141b4818b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141b4818f: movabs rcx, 0xeccdfffbf2c849f7`
> LOAD 64-bit constant 0xeccdfffbf2c849f7 into rcx (K1 — VIP advancement constant)

`[  3] 0x141b48199: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141b4819c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141b481a0: movabs rdx, 0x58561eaf38289c5c`
> LOAD 64-bit constant 0x58561eaf38289c5c into rdx (K2 — operand mixing constant)

`[  6] 0x141b481aa: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141b481b2: movabs rdx, 0x2a91b0ba79221a15`
> LOAD 64-bit constant 0x2a91b0ba79221a15 into rdx (K2 — operand mixing constant)

`[  8] 0x141b481bc: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x141b481c4: movabs rdx, 0x9b85d69871731a8c`
> LOAD 64-bit constant 0x9b85d69871731a8c into rdx (K2 — operand mixing constant)

`[ 10] 0x141b481ce: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 11] 0x141b481d6: movabs rdx, 0x9fc52931139851e`
> LOAD 64-bit constant 0x9fc52931139851e into rdx (K2 — operand mixing constant)

`[ 12] 0x141b481e0: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 13] 0x141b481e3: mov qword ptr [r12 + 0x1b0], rdx`
> STORE rdx to VM context[0x1b0] (alt operand slot)

`[ 14] 0x141b481eb: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 15] 0x141b481f3: movabs rax, 0x2cbbb0dce7e43036`
> LOAD 64-bit constant 0x2cbbb0dce7e43036 into rax (K3 — next-handler jump delta)

`[ 16] 0x141b481fd: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 17] 0x141b48200: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x2cbbb0dce7e43036 (handler transition)

`[ 18] 0x14038eb7b: jmp 0x140049b40`
> JMP — 0x140049b40

`[ 19] 0x140049b40: push rbp`
> PUSH to stack — rbp

`[ 20] 0x140049b41: mov rbp, rsp`
> MOV — rbp, rsp

`[ 21] 0x140049b44: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 22] 0x140049b4b: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 23] 0x140049b53: mov r11, qword ptr [r12 + 0x1b0]`
> LOAD VM context[0x1b0] into r11

`[ 24] 0x140049b5b: movabs rcx, 0xec391a76a9ae56d6`
> LOAD 64-bit constant 0xec391a76a9ae56d6 into rcx

`[ 25] 0x140049b65: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 26] 0x140049b67: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 27] 0x140049b6a: setb dl`
> SET FLAG BYTE — dl

`[ 28] 0x140049b6d: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[ 29] 0x140049b71: movabs rcx, 0xec391a76a9ae56d5`
> LOAD 64-bit constant 0xec391a76a9ae56d5 into rcx

`[ 30] 0x140049b7b: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 31] 0x140049b7e: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 32] 0x140049b81: seta r13b`
> SET FLAG BYTE — r13b

`[ 33] 0x140049b85: mov r14, r12`
> MOV — r14, r12

`[ 34] 0x140049b88: mov rcx, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rcx

`[ 35] 0x140049b90: movabs rsi, 0xc9c022c46bca98a5`
> LOAD 64-bit constant 0xc9c022c46bca98a5 into rsi

`[ 36] 0x140049b9a: xor rsi, r11`
> XOR MIX — rsi, r11 (hash avalanche step)

`[ 37] 0x140049b9d: lea rdx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xc8]

`[ 38] 0x140049ba4: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 39] 0x140049ba7: mov r9, rdx`
> MOV — r9, rdx

`[ 40] 0x140049baa: sub r9, rsi`
> SUBTRACT — r9, rsi

`[ 41] 0x140049bad: movabs r10, 0xb973b8927246e337`
> LOAD 64-bit constant 0xb973b8927246e337 into r10

`[ 42] 0x140049bb7: mov rbx, rcx`
> MOV — rbx, rcx

`[ 43] 0x140049bba: mov r15, rcx`
> MOV — r15, rcx

`[ 44] 0x140049bbd: xor rbx, r10`
> XOR MIX — rbx, r10 (hash avalanche step)

`[ 45] 0x140049bc0: imul rbx, r10`
> MULTIPLY — rbx, r10 (hash mixing step; produces avalanche)

`[ 46] 0x140049bc4: mov rcx, rbx`
> MOV — rcx, rbx

`[ 47] 0x140049bc7: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 48] 0x140049bcb: mov r8, rbx`
> MOV — r8, rbx

`[ 49] 0x140049bce: shr r8, 0x20`
> BIT SHIFT — r8, 0x20 (hash avalanche step)

`[ 50] 0x140049bd2: movabs rdi, 0x39b2837e5d0f1fd4`
> LOAD 64-bit constant 0x39b2837e5d0f1fd4 into rdi


## Chain 154: `0x14042b7b2` (seed=0xea1d9d2baaab7cb0)

`[  1] 0x14002193a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14002193e: movabs rcx, 0x5e27da93f27ab1f`
> LOAD 64-bit constant 0x5e27da93f27ab1f into rcx (K1 — VIP advancement constant)

`[  3] 0x140021948: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14002194b: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14002194f: movabs rdx, 0xbf2086a8a345399b`
> LOAD 64-bit constant 0xbf2086a8a345399b into rdx (K2 — operand mixing constant)

`[  6] 0x140021959: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x140021961: movabs rdx, 0x5a221e7536f9de86`
> LOAD 64-bit constant 0x5a221e7536f9de86 into rdx (K2 — operand mixing constant)

`[  8] 0x14002196b: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x140021973: movabs rdx, 0xae685c98791b47bf`
> LOAD 64-bit constant 0xae685c98791b47bf into rdx (K2 — operand mixing constant)

`[ 10] 0x14002197d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 11] 0x140021980: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 12] 0x140021988: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 13] 0x140021990: movabs rax, 0xfffe52b166f702d`
> LOAD 64-bit constant 0xfffe52b166f702d into rax (K3 — next-handler jump delta)

`[ 14] 0x14002199a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 15] 0x14002199d: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xfffe52b166f702d (handler transition)

`[ 16] 0x14042d5bf: jmp 0x141a9311b`
> JMP — 0x141a9311b

`[ 17] 0x141a9311b: push rbp`
> PUSH to stack — rbp

`[ 18] 0x141a9311c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 19] 0x141a9311f: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 20] 0x141a93126: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 21] 0x141a9312e: mov r10, qword ptr [r12 + 0x1a8]`
> LOAD VM context[0x1a8] into r10

`[ 22] 0x141a93136: movabs rsi, 0x620675cde5d9b40`
> LOAD 64-bit constant 0x620675cde5d9b40 into rsi

`[ 23] 0x141a93140: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 24] 0x141a93143: movabs rax, 0xc3b631e6e491fd65`
> LOAD 64-bit constant 0xc3b631e6e491fd65 into rax

`[ 25] 0x141a9314d: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 26] 0x141a9314f: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 27] 0x141a93152: seta cl`
> SET FLAG BYTE — cl

`[ 28] 0x141a93155: mov r8, rcx`
> MOV — r8, rcx

`[ 29] 0x141a93158: movabs rax, 0x48d18ea0e1486a59`
> LOAD 64-bit constant 0x48d18ea0e1486a59 into rax

`[ 30] 0x141a93162: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 31] 0x141a93164: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 32] 0x141a93167: seta cl`
> SET FLAG BYTE — cl

`[ 33] 0x141a9316a: mov rbx, rcx`
> MOV — rbx, rcx

`[ 34] 0x141a9316d: mov qword ptr [rbp - 0x38], rcx`
> MOV — qword ptr [rbp - 0x38], rcx

`[ 35] 0x141a93171: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 36] 0x141a93179: movabs rax, 0x48d18ea0e1486a5a`
> LOAD 64-bit constant 0x48d18ea0e1486a5a into rax

`[ 37] 0x141a93183: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 38] 0x141a93185: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 39] 0x141a93188: setb cl`
> SET FLAG BYTE — cl

`[ 40] 0x141a9318b: mov qword ptr [rbp - 0xa8], rcx`
> MOV — qword ptr [rbp - 0xa8], rcx

`[ 41] 0x141a93192: mov rax, rcx`
> MOV — rax, rcx

`[ 42] 0x141a93195: add rsi, qword ptr [r12 + 0x120]`
> ARITHMETIC ADD — rsi, qword ptr [r12 + 0x120] (accumulator update)

`[ 43] 0x141a9319d: or rax, r8`
> BITWISE OR — rax, r8

`[ 44] 0x141a931a0: mov r11, r8`
> MOV — r11, r8

`[ 45] 0x141a931a3: mov qword ptr [rbp - 0x20], r8`
> MOV — qword ptr [rbp - 0x20], r8

`[ 46] 0x141a931a7: lea rcx, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb8]

`[ 47] 0x141a931ae: movabs rdi, 0xc54ffa86d1869d6f`
> LOAD 64-bit constant 0xc54ffa86d1869d6f into rdi

`[ 48] 0x141a931b8: sub rdi, rdx`
> SUBTRACT — rdi, rdx

`[ 49] 0x141a931bb: lea r8, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rbp - 0xb0]

`[ 50] 0x141a931c2: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)


## Chain 155: `0x140450ef5` (seed=0x74f5939cf93d7049)

`[  1] 0x140061c6b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140061c6f: movabs rcx, 0x1d435ed548eb760a`
> LOAD 64-bit constant 0x1d435ed548eb760a into rcx (K1 — VIP advancement constant)

`[  3] 0x140061c79: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140061c7c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140061c80: movabs rdx, 0xf656fdacd3f9c59e`
> LOAD 64-bit constant 0xf656fdacd3f9c59e into rdx (K2 — operand mixing constant)

`[  6] 0x140061c8a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140061c8d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140061c95: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140061c9d: movabs rax, 0x6dc70d8dbe1604ac`
> LOAD 64-bit constant 0x6dc70d8dbe1604ac into rax (K3 — next-handler jump delta)

`[ 10] 0x140061ca7: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140061caa: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x6dc70d8dbe1604ac (handler transition)

`[ 12] 0x1403f28c2: jmp 0x1411f6f4c`
> JMP — 0x1411f6f4c

`[ 13] 0x1411f6f4c: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1411f6f4d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1411f6f50: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 16] 0x1411f6f57: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 17] 0x1411f6f5f: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 18] 0x1411f6f67: movabs rsi, 0x83146f49ab474bd3`
> LOAD 64-bit constant 0x83146f49ab474bd3 into rsi

`[ 19] 0x1411f6f71: xor rsi, r15`
> XOR MIX — rsi, r15 (hash avalanche step)

`[ 20] 0x1411f6f74: movabs rax, 0x9e79ae46a1782dba`
> LOAD 64-bit constant 0x9e79ae46a1782dba into rax

`[ 21] 0x1411f6f7e: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 22] 0x1411f6f80: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 23] 0x1411f6f83: setb dl`
> SET FLAG BYTE — dl

`[ 24] 0x1411f6f86: mov dword ptr [rbp - 0x28], edx`
> MOV — dword ptr [rbp - 0x28], edx

`[ 25] 0x1411f6f89: movabs rax, 0x9e79ae46a1782db9`
> LOAD 64-bit constant 0x9e79ae46a1782db9 into rax

`[ 26] 0x1411f6f93: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 27] 0x1411f6f95: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 28] 0x1411f6f98: seta dl`
> SET FLAG BYTE — dl

`[ 29] 0x1411f6f9b: mov rdi, rdx`
> MOV — rdi, rdx

`[ 30] 0x1411f6f9e: movabs rax, 0x65896ca03bca4aa7`
> LOAD 64-bit constant 0x65896ca03bca4aa7 into rax

`[ 31] 0x1411f6fa8: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 32] 0x1411f6faa: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 33] 0x1411f6fad: seta dl`
> SET FLAG BYTE — dl

`[ 34] 0x1411f6fb0: mov r11, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r11 (dispatcher base — adds base to compute next-handler address)

`[ 35] 0x1411f6fb8: mov qword ptr [rbp - 0xb8], r11`
> MOV — qword ptr [rbp - 0xb8], r11

`[ 36] 0x1411f6fbf: movabs rax, 0x65896ca03bca4aa8`
> LOAD 64-bit constant 0x65896ca03bca4aa8 into rax

`[ 37] 0x1411f6fc9: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 38] 0x1411f6fcc: setb al`
> SET FLAG BYTE — al

`[ 39] 0x1411f6fcf: mov byte ptr [rbp - 0x18], al`
> MOV — byte ptr [rbp - 0x18], al

`[ 40] 0x1411f6fd2: or al, dil`
> BITWISE OR — al, dil

`[ 41] 0x1411f6fd5: mov rbx, rdi`
> MOV — rbx, rdi

`[ 42] 0x1411f6fd8: movzx edi, al`
> MOVZX — edi, al

`[ 43] 0x1411f6fdb: lea r14, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — r14, [rbp - 0xc0]

`[ 44] 0x1411f6fe2: mov r8, r14`
> MOV — r8, r14

`[ 45] 0x1411f6fe5: sub r8, rcx`
> SUBTRACT — r8, rcx

`[ 46] 0x1411f6fe8: sub r8, rsi`
> SUBTRACT — r8, rsi

`[ 47] 0x1411f6feb: movabs r9, 0xe858fe0066707e2c`
> LOAD 64-bit constant 0xe858fe0066707e2c into r9

`[ 48] 0x1411f6ff5: add r9, r8`
> ARITHMETIC ADD — r9, r8 (accumulator update)

`[ 49] 0x1411f6ff8: imul r9, rdi`
> MULTIPLY — r9, rdi (hash mixing step; produces avalanche)

`[ 50] 0x1411f6ffc: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)


## Chain 156: `0x140474307` (seed=0xd14b0762ccab9dac)

`[  1] 0x1400f2e00: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1400f2e04: movabs rcx, 0x1eb513721d278a23`
> LOAD 64-bit constant 0x1eb513721d278a23 into rcx (K1 — VIP advancement constant)

`[  3] 0x1400f2e0e: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1400f2e11: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1400f2e15: movabs rdx, 0x6bcddee46901bc76`
> LOAD 64-bit constant 0x6bcddee46901bc76 into rdx (K2 — operand mixing constant)

`[  6] 0x1400f2e1f: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1400f2e27: movabs rdx, 0xe05fa24365d1ca7f`
> LOAD 64-bit constant 0xe05fa24365d1ca7f into rdx (K2 — operand mixing constant)

`[  8] 0x1400f2e31: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x1400f2e39: movabs rdx, 0x43e0e4d0e34ce109`
> LOAD 64-bit constant 0x43e0e4d0e34ce109 into rdx (K2 — operand mixing constant)

`[ 10] 0x1400f2e43: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 11] 0x1400f2e46: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 12] 0x1400f2e4e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 13] 0x1400f2e56: movabs rax, 0xfffe52b166f702d`
> LOAD 64-bit constant 0xfffe52b166f702d into rax (K3 — next-handler jump delta)

`[ 14] 0x1400f2e60: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 15] 0x1400f2e63: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xfffe52b166f702d (handler transition)

`[ 16] 0x14042d5bf: jmp 0x141a9311b`
> JMP — 0x141a9311b

`[ 17] 0x141a9311b: push rbp`
> PUSH to stack — rbp

`[ 18] 0x141a9311c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 19] 0x141a9311f: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 20] 0x141a93126: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 21] 0x141a9312e: mov r10, qword ptr [r12 + 0x1a8]`
> LOAD VM context[0x1a8] into r10

`[ 22] 0x141a93136: movabs rsi, 0x620675cde5d9b40`
> LOAD 64-bit constant 0x620675cde5d9b40 into rsi

`[ 23] 0x141a93140: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 24] 0x141a93143: movabs rax, 0xc3b631e6e491fd65`
> LOAD 64-bit constant 0xc3b631e6e491fd65 into rax

`[ 25] 0x141a9314d: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 26] 0x141a9314f: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 27] 0x141a93152: seta cl`
> SET FLAG BYTE — cl

`[ 28] 0x141a93155: mov r8, rcx`
> MOV — r8, rcx

`[ 29] 0x141a93158: movabs rax, 0x48d18ea0e1486a59`
> LOAD 64-bit constant 0x48d18ea0e1486a59 into rax

`[ 30] 0x141a93162: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 31] 0x141a93164: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 32] 0x141a93167: seta cl`
> SET FLAG BYTE — cl

`[ 33] 0x141a9316a: mov rbx, rcx`
> MOV — rbx, rcx

`[ 34] 0x141a9316d: mov qword ptr [rbp - 0x38], rcx`
> MOV — qword ptr [rbp - 0x38], rcx

`[ 35] 0x141a93171: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 36] 0x141a93179: movabs rax, 0x48d18ea0e1486a5a`
> LOAD 64-bit constant 0x48d18ea0e1486a5a into rax

`[ 37] 0x141a93183: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 38] 0x141a93185: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 39] 0x141a93188: setb cl`
> SET FLAG BYTE — cl

`[ 40] 0x141a9318b: mov qword ptr [rbp - 0xa8], rcx`
> MOV — qword ptr [rbp - 0xa8], rcx

`[ 41] 0x141a93192: mov rax, rcx`
> MOV — rax, rcx

`[ 42] 0x141a93195: add rsi, qword ptr [r12 + 0x120]`
> ARITHMETIC ADD — rsi, qword ptr [r12 + 0x120] (accumulator update)

`[ 43] 0x141a9319d: or rax, r8`
> BITWISE OR — rax, r8

`[ 44] 0x141a931a0: mov r11, r8`
> MOV — r11, r8

`[ 45] 0x141a931a3: mov qword ptr [rbp - 0x20], r8`
> MOV — qword ptr [rbp - 0x20], r8

`[ 46] 0x141a931a7: lea rcx, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb8]

`[ 47] 0x141a931ae: movabs rdi, 0xc54ffa86d1869d6f`
> LOAD 64-bit constant 0xc54ffa86d1869d6f into rdi

`[ 48] 0x141a931b8: sub rdi, rdx`
> SUBTRACT — rdi, rdx

`[ 49] 0x141a931bb: lea r8, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rbp - 0xb0]

`[ 50] 0x141a931c2: add r8, rdi`
> ARITHMETIC ADD — r8, rdi (accumulator update)


## Chain 157: `0x1403c5c50` (seed=0x8d6a73d0c1bb45f5)

`[  1] 0x141a0624b: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141a0624f: movabs rcx, 0x4aaa8a45b279a6`
> LOAD 64-bit constant 0x4aaa8a45b279a6 into rcx (K1 — VIP advancement constant)

`[  3] 0x141a06259: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141a0625c: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141a06260: movabs rdx, 0xf1eefb135806928e`
> LOAD 64-bit constant 0xf1eefb135806928e into rdx (K2 — operand mixing constant)

`[  6] 0x141a0626a: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141a0626d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141a06275: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141a0627d: movabs rax, 0x724ae1a4f8d86fb5`
> LOAD 64-bit constant 0x724ae1a4f8d86fb5 into rax (K3 — next-handler jump delta)

`[ 10] 0x141a06287: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141a0628a: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x724ae1a4f8d86fb5 (handler transition)

`[ 12] 0x140466d13: jmp 0x1423d3402`
> JMP — 0x1423d3402

`[ 13] 0x1423d3402: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1423d3403: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1423d3406: sub rsp, 0x100`
> SUBTRACT — rsp, 0x100

`[ 16] 0x1423d340d: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9

`[ 17] 0x1423d3415: mov rsi, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into rsi

`[ 18] 0x1423d341d: mov rcx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rcx

`[ 19] 0x1423d3425: mov qword ptr [rbp - 0x60], rcx`
> MOV — qword ptr [rbp - 0x60], rcx

`[ 20] 0x1423d3429: movabs r8, 0x9fb320724c727f6c`
> LOAD 64-bit constant 0x9fb320724c727f6c into r8

`[ 21] 0x1423d3433: xor r8, rcx`
> XOR MIX — r8, rcx (hash avalanche step)

`[ 22] 0x1423d3436: movabs rax, 0x996f0acd2e7d58e5`
> LOAD 64-bit constant 0x996f0acd2e7d58e5 into rax

`[ 23] 0x1423d3440: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 24] 0x1423d3442: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 25] 0x1423d3445: seta dl`
> SET FLAG BYTE — dl

`[ 26] 0x1423d3448: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 27] 0x1423d344c: movabs rax, 0x4d70bb7510b39fe9`
> LOAD 64-bit constant 0x4d70bb7510b39fe9 into rax

`[ 28] 0x1423d3456: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 29] 0x1423d3458: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 30] 0x1423d345b: seta dil`
> SET FLAG BYTE — dil

`[ 31] 0x1423d345f: mov dword ptr [rbp - 0x28], edi`
> MOV — dword ptr [rbp - 0x28], edi

`[ 32] 0x1423d3462: movabs rax, 0x4d70bb7510b39fea`
> LOAD 64-bit constant 0x4d70bb7510b39fea into rax

`[ 33] 0x1423d346c: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 34] 0x1423d346f: setb al`
> SET FLAG BYTE — al

`[ 35] 0x1423d3472: mov byte ptr [rbp - 2], al`
> MOV — byte ptr [rbp - 2], al

`[ 36] 0x1423d3475: or al, dl`
> BITWISE OR — al, dl

`[ 37] 0x1423d3477: movzx eax, al`
> MOVZX — eax, al

`[ 38] 0x1423d347a: add r8, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — r8, qword ptr [r12 + 0xa8] (accumulator update)

`[ 39] 0x1423d3482: lea rcx, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb8]

`[ 40] 0x1423d3489: sub rcx, r8`
> SUBTRACT — rcx, r8

`[ 41] 0x1423d348c: movabs rbx, 0xe0ea4e9655b3a7e7`
> LOAD 64-bit constant 0xe0ea4e9655b3a7e7 into rbx

`[ 42] 0x1423d3496: add rbx, rcx`
> ARITHMETIC ADD — rbx, rcx (accumulator update)

`[ 43] 0x1423d3499: imul rbx, rax`
> MULTIPLY — rbx, rax (hash mixing step; produces avalanche)

`[ 44] 0x1423d349d: movabs rax, 0xfffffffff`
> LOAD 64-bit constant 0xfffffffff into rax

`[ 45] 0x1423d34a7: mov rdi, r9`
> MOV — rdi, r9

`[ 46] 0x1423d34aa: mov rcx, r9`
> MOV — rcx, r9

`[ 47] 0x1423d34ad: and rcx, rax`
> BITWISE AND — rcx, rax

`[ 48] 0x1423d34b0: and rax, rsi`
> BITWISE AND — rax, rsi

`[ 49] 0x1423d34b3: mul rcx`
> MUL — rcx

`[ 50] 0x1423d34b6: mov r11, rax`
> MOV — r11, rax


## Chain 158: `0x1403ab448` (seed=0x280684f1a98e26ef)

`[  1] 0x1425fefbf: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1425fefc3: movabs rcx, 0xbe479b3d9e09f7d9`
> LOAD 64-bit constant 0xbe479b3d9e09f7d9 into rcx (K1 — VIP advancement constant)

`[  3] 0x1425fefcd: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1425fefd0: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1425fefd4: movabs rdx, 0xc7667e53ee5f524c`
> LOAD 64-bit constant 0xc7667e53ee5f524c into rdx (K2 — operand mixing constant)

`[  6] 0x1425fefde: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1425fefe1: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1425fefe9: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1425feff1: movabs rax, 0x19b1dfd0b8a7e1d3`
> LOAD 64-bit constant 0x19b1dfd0b8a7e1d3 into rax (K3 — next-handler jump delta)

`[ 10] 0x1425feffb: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1425feffe: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x19b1dfd0b8a7e1d3 (handler transition)

`[ 12] 0x140403e5e: jmp 0x141477f06`
> JMP — 0x141477f06

`[ 13] 0x141477f06: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141477f07: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141477f0a: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x141477f11: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140403e5e)

`[ 17] 0x141477f15: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 18] 0x141477f19: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x141477f1e: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 20] 0x141477f22: mov r11, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into r11

`[ 21] 0x141477f27: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 22] 0x141477f2f: mov qword ptr [rbp - 0xb8], rax`
> MOV — qword ptr [rbp - 0xb8], rax

`[ 23] 0x141477f36: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 24] 0x141477f3e: mov r9, r12`
> MOV — r9, r12

`[ 25] 0x141477f41: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 26] 0x141477f49: movabs rax, 0xdf0eb777122e7861`
> LOAD 64-bit constant 0xdf0eb777122e7861 into rax

`[ 27] 0x141477f53: xor r12d, r12d`
> XOR MIX — r12d, r12d (hash avalanche step)

`[ 28] 0x141477f56: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 29] 0x141477f59: seta r12b`
> SET FLAG BYTE — r12b

`[ 30] 0x141477f5d: movabs rsi, 0x9c0814629ee1264b`
> LOAD 64-bit constant 0x9c0814629ee1264b into rsi

`[ 31] 0x141477f67: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 32] 0x141477f6a: lea rdx, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xc0]

`[ 33] 0x141477f71: mov rax, rcx`
> MOV — rax, rcx

`[ 34] 0x141477f74: sub rax, rdx`
> SUBTRACT — rax, rdx

`[ 35] 0x141477f77: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 36] 0x141477f7a: movabs rdi, 0x8c9ae8d8f6f3a0c8`
> LOAD 64-bit constant 0x8c9ae8d8f6f3a0c8 into rdi

`[ 37] 0x141477f84: add rdi, rsi`
> ARITHMETIC ADD — rdi, rsi (accumulator update)

`[ 38] 0x141477f87: movabs rsi, 0x3a49259013e45c74`
> LOAD 64-bit constant 0x3a49259013e45c74 into rsi

`[ 39] 0x141477f91: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 40] 0x141477f94: movabs r8, 0x3718d0dbb292b232`
> LOAD 64-bit constant 0x3718d0dbb292b232 into r8

`[ 41] 0x141477f9e: add r8, rsi`
> ARITHMETIC ADD — r8, rsi (accumulator update)

`[ 42] 0x141477fa1: mov qword ptr [rbp - 0xa0], r9`
> MOV — qword ptr [rbp - 0xa0], r9

`[ 43] 0x141477fa8: mov rbx, qword ptr [r9 + 0xc0]`
> MOV — rbx, qword ptr [r9 + 0xc0]

`[ 44] 0x141477faf: mov qword ptr [rbp - 0x98], rbx`
> MOV — qword ptr [rbp - 0x98], rbx

`[ 45] 0x141477fb6: imul rdi, r12`
> MULTIPLY — rdi, r12 (hash mixing step; produces avalanche)

`[ 46] 0x141477fba: mov rsi, qword ptr [r9 + 0xe8]`
> MOV — rsi, qword ptr [r9 + 0xe8]

`[ 47] 0x141477fc1: mov qword ptr [rbp - 0xa8], rsi`
> MOV — qword ptr [rbp - 0xa8], rsi

`[ 48] 0x141477fc8: mov r15, qword ptr [r9 + 0xf0]`
> MOV — r15, qword ptr [r9 + 0xf0]

`[ 49] 0x141477fcf: mov rsi, qword ptr [r9 + 0x158]`
> MOV — rsi, qword ptr [r9 + 0x158]

`[ 50] 0x141477fd6: mov qword ptr [rbp - 0x38], rsi`
> MOV — qword ptr [rbp - 0x38], rsi


## Chain 159: `0x140405900` (seed=0x958818d1c7423a19)

`[  1] 0x14295965c: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142959660: movabs rcx, 0x51bfda699ddd43f6`
> LOAD 64-bit constant 0x51bfda699ddd43f6 into rcx (K1 — VIP advancement constant)

`[  3] 0x14295966a: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14295966d: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142959671: movabs rdx, 0xe92573a15e882d48`
> LOAD 64-bit constant 0xe92573a15e882d48 into rdx (K2 — operand mixing constant)

`[  6] 0x14295967b: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14295967e: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142959686: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14295968e: movabs rax, 0x18b80cc49b23f85e`
> LOAD 64-bit constant 0x18b80cc49b23f85e into rax (K3 — next-handler jump delta)

`[ 10] 0x142959698: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14295969b: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x18b80cc49b23f85e (handler transition)

`[ 12] 0x14043b430: jmp 0x141cccbdd`
> JMP — 0x141cccbdd

`[ 13] 0x141cccbdd: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141cccbde: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141cccbe1: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x141cccbe8: mov r11, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r11

`[ 17] 0x141cccbed: mov rbx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rbx

`[ 18] 0x141cccbf5: mov r14, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r14

`[ 19] 0x141cccbfd: movabs rax, 0x5dd5e3d7b9a5187e`
> LOAD 64-bit constant 0x5dd5e3d7b9a5187e into rax

`[ 20] 0x141cccc07: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 21] 0x141cccc09: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 22] 0x141cccc0c: setb cl`
> SET FLAG BYTE — cl

`[ 23] 0x141cccc0f: mov qword ptr [rbp - 0xc8], rcx`
> MOV — qword ptr [rbp - 0xc8], rcx

`[ 24] 0x141cccc16: movabs rax, 0x5dd5e3d7b9a5187d`
> LOAD 64-bit constant 0x5dd5e3d7b9a5187d into rax

`[ 25] 0x141cccc20: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 26] 0x141cccc23: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 27] 0x141cccc26: seta r8b`
> SET FLAG BYTE — r8b

`[ 28] 0x141cccc2a: lea rsi, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xd0]

`[ 29] 0x141cccc31: mov rcx, rsi`
> MOV — rcx, rsi

`[ 30] 0x141cccc34: sub rcx, r11`
> SUBTRACT — rcx, r11

`[ 31] 0x141cccc37: mov qword ptr [rbp - 0xb0], r11`
> MOV — qword ptr [rbp - 0xb0], r11

`[ 32] 0x141cccc3e: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash mixing step; produces avalanche)

`[ 33] 0x141cccc42: movabs rax, 0x9b530c30b29caaa5`
> LOAD 64-bit constant 0x9b530c30b29caaa5 into rax

`[ 34] 0x141cccc4c: xor rax, r14`
> XOR MIX — rax, r14 (hash avalanche step)

`[ 35] 0x141cccc4f: sub rsi, rbx`
> SUBTRACT — rsi, rbx

`[ 36] 0x141cccc52: mov qword ptr [rbp - 0xb8], rbx`
> MOV — qword ptr [rbp - 0xb8], rbx

`[ 37] 0x141cccc59: sub rsi, rax`
> SUBTRACT — rsi, rax

`[ 38] 0x141cccc5c: movabs rdx, 0xa7d2ea0ec7c87998`
> LOAD 64-bit constant 0xa7d2ea0ec7c87998 into rdx

`[ 39] 0x141cccc66: add rdx, rsi`
> ARITHMETIC ADD — rdx, rsi (accumulator update)

`[ 40] 0x141cccc69: mov rdi, rdx`
> MOV — rdi, rdx

`[ 41] 0x141cccc6c: imul rdi, r8`
> MULTIPLY — rdi, r8 (hash mixing step; produces avalanche)

`[ 42] 0x141cccc70: movabs rsi, 0x6626888eae82009a`
> LOAD 64-bit constant 0x6626888eae82009a into rsi

`[ 43] 0x141cccc7a: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 44] 0x141cccc7d: setb byte ptr [rbp - 2]`
> SET FLAG BYTE — byte ptr [rbp - 2]

`[ 45] 0x141cccc81: movabs r9, 0x6626888eae820099`
> LOAD 64-bit constant 0x6626888eae820099 into r9

`[ 46] 0x141cccc8b: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 47] 0x141cccc8d: cmp r14, r9`
> COMPARE — r14, r9 (condition flag setup)

`[ 48] 0x141cccc90: seta sil`
> SET FLAG BYTE — sil

`[ 49] 0x141cccc94: movabs r9, 0x915199f04cef7d2`
> LOAD 64-bit constant 0x915199f04cef7d2 into r9

`[ 50] 0x141cccc9e: xor r9, r14`
> XOR MIX — r9, r14 (hash avalanche step)


## Chain 160: `0x1404262f1` (seed=0xe5e08faeed795320)

`[  1] 0x1426caf04: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1426caf08: movabs rcx, 0x167638c77a62aef`
> LOAD 64-bit constant 0x167638c77a62aef into rcx (K1 — VIP advancement constant)

`[  3] 0x1426caf12: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1426caf15: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1426caf19: movabs rdx, 0x56a1568f87db7fe5`
> LOAD 64-bit constant 0x56a1568f87db7fe5 into rdx (K2 — operand mixing constant)

`[  6] 0x1426caf23: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1426caf26: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1426caf2e: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1426caf36: movabs rax, 0x18b80cc49b23f85e`
> LOAD 64-bit constant 0x18b80cc49b23f85e into rax (K3 — next-handler jump delta)

`[ 10] 0x1426caf40: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1426caf43: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x18b80cc49b23f85e (handler transition)

`[ 12] 0x14043b430: jmp 0x141cccbdd`
> JMP — 0x141cccbdd

`[ 13] 0x141cccbdd: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141cccbde: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141cccbe1: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x141cccbe8: mov r11, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r11

`[ 17] 0x141cccbed: mov rbx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rbx

`[ 18] 0x141cccbf5: mov r14, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r14

`[ 19] 0x141cccbfd: movabs rax, 0x5dd5e3d7b9a5187e`
> LOAD 64-bit constant 0x5dd5e3d7b9a5187e into rax

`[ 20] 0x141cccc07: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 21] 0x141cccc09: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 22] 0x141cccc0c: setb cl`
> SET FLAG BYTE — cl

`[ 23] 0x141cccc0f: mov qword ptr [rbp - 0xc8], rcx`
> MOV — qword ptr [rbp - 0xc8], rcx

`[ 24] 0x141cccc16: movabs rax, 0x5dd5e3d7b9a5187d`
> LOAD 64-bit constant 0x5dd5e3d7b9a5187d into rax

`[ 25] 0x141cccc20: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 26] 0x141cccc23: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 27] 0x141cccc26: seta r8b`
> SET FLAG BYTE — r8b

`[ 28] 0x141cccc2a: lea rsi, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xd0]

`[ 29] 0x141cccc31: mov rcx, rsi`
> MOV — rcx, rsi

`[ 30] 0x141cccc34: sub rcx, r11`
> SUBTRACT — rcx, r11

`[ 31] 0x141cccc37: mov qword ptr [rbp - 0xb0], r11`
> MOV — qword ptr [rbp - 0xb0], r11

`[ 32] 0x141cccc3e: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash mixing step; produces avalanche)

`[ 33] 0x141cccc42: movabs rax, 0x9b530c30b29caaa5`
> LOAD 64-bit constant 0x9b530c30b29caaa5 into rax

`[ 34] 0x141cccc4c: xor rax, r14`
> XOR MIX — rax, r14 (hash avalanche step)

`[ 35] 0x141cccc4f: sub rsi, rbx`
> SUBTRACT — rsi, rbx

`[ 36] 0x141cccc52: mov qword ptr [rbp - 0xb8], rbx`
> MOV — qword ptr [rbp - 0xb8], rbx

`[ 37] 0x141cccc59: sub rsi, rax`
> SUBTRACT — rsi, rax

`[ 38] 0x141cccc5c: movabs rdx, 0xa7d2ea0ec7c87998`
> LOAD 64-bit constant 0xa7d2ea0ec7c87998 into rdx

`[ 39] 0x141cccc66: add rdx, rsi`
> ARITHMETIC ADD — rdx, rsi (accumulator update)

`[ 40] 0x141cccc69: mov rdi, rdx`
> MOV — rdi, rdx

`[ 41] 0x141cccc6c: imul rdi, r8`
> MULTIPLY — rdi, r8 (hash mixing step; produces avalanche)

`[ 42] 0x141cccc70: movabs rsi, 0x6626888eae82009a`
> LOAD 64-bit constant 0x6626888eae82009a into rsi

`[ 43] 0x141cccc7a: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 44] 0x141cccc7d: setb byte ptr [rbp - 2]`
> SET FLAG BYTE — byte ptr [rbp - 2]

`[ 45] 0x141cccc81: movabs r9, 0x6626888eae820099`
> LOAD 64-bit constant 0x6626888eae820099 into r9

`[ 46] 0x141cccc8b: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 47] 0x141cccc8d: cmp r14, r9`
> COMPARE — r14, r9 (condition flag setup)

`[ 48] 0x141cccc90: seta sil`
> SET FLAG BYTE — sil

`[ 49] 0x141cccc94: movabs r9, 0x915199f04cef7d2`
> LOAD 64-bit constant 0x915199f04cef7d2 into r9

`[ 50] 0x141cccc9e: xor r9, r14`
> XOR MIX — r9, r14 (hash avalanche step)


## Chain 161: `0x1403beec1` (seed=0x171bfb9ec38365f6)

`[  1] 0x1421aeb6d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1421aeb71: movabs rcx, 0x189f7c27242d21e`
> LOAD 64-bit constant 0x189f7c27242d21e into rcx (K1 — VIP advancement constant)

`[  3] 0x1421aeb7b: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1421aeb7e: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1421aeb82: movabs rdx, 0xbe908dc1a1675f53`
> LOAD 64-bit constant 0xbe908dc1a1675f53 into rdx (K2 — operand mixing constant)

`[  6] 0x1421aeb8c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1421aeb94: movabs rdx, 0x60e25d1ed4f5484f`
> LOAD 64-bit constant 0x60e25d1ed4f5484f into rdx (K2 — operand mixing constant)

`[  8] 0x1421aeb9e: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1421aeba1: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1421aeba9: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1421aebb1: movabs rax, 0xe75a0c9eca784f23`
> LOAD 64-bit constant 0xe75a0c9eca784f23 into rax (K3 — next-handler jump delta)

`[ 12] 0x1421aebbb: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1421aebbe: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe75a0c9eca784f23 (handler transition)

`[ 14] 0x1403ec4fa: jmp 0x141127b3d`
> JMP — 0x141127b3d

`[ 15] 0x141127b3d: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141127b3e: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141127b41: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 18] 0x141127b48: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403ec4fa)

`[ 19] 0x141127b4c: mov qword ptr [rbp - 0x78], rax`
> MOV — qword ptr [rbp - 0x78], rax

`[ 20] 0x141127b50: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 21] 0x141127b55: mov qword ptr [rbp - 0x40], rax`
> MOV — qword ptr [rbp - 0x40], rax

`[ 22] 0x141127b59: mov rsi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rsi

`[ 23] 0x141127b61: mov qword ptr [rbp - 0x70], rsi`
> MOV — qword ptr [rbp - 0x70], rsi

`[ 24] 0x141127b65: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 25] 0x141127b6d: mov rdi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdi (dispatcher base — adds base to compute next-handler address)

`[ 26] 0x141127b75: mov qword ptr [rbp - 0x68], rdi`
> MOV — qword ptr [rbp - 0x68], rdi

`[ 27] 0x141127b79: mov rax, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rax

`[ 28] 0x141127b81: mov qword ptr [rbp - 0xc0], rax`
> MOV — qword ptr [rbp - 0xc0], rax

`[ 29] 0x141127b88: mov r13, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r13

`[ 30] 0x141127b90: movabs rax, 0x8924ece46e296be1`
> LOAD 64-bit constant 0x8924ece46e296be1 into rax

`[ 31] 0x141127b9a: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 32] 0x141127b9c: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 33] 0x141127b9f: seta dl`
> SET FLAG BYTE — dl

`[ 34] 0x141127ba2: mov r8, rdx`
> MOV — r8, rdx

`[ 35] 0x141127ba5: lea r10, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — r10, [rbp - 0xd0]

`[ 36] 0x141127bac: mov r11, rcx`
> MOV — r11, rcx

`[ 37] 0x141127baf: mov r9, rcx`
> MOV — r9, rcx

`[ 38] 0x141127bb2: mov qword ptr [rbp - 0x60], rcx`
> MOV — qword ptr [rbp - 0x60], rcx

`[ 39] 0x141127bb6: sub r11, r10`
> SUBTRACT — r11, r10

`[ 40] 0x141127bb9: movabs rcx, 0x12d65c91af81e2f1`
> LOAD 64-bit constant 0x12d65c91af81e2f1 into rcx

`[ 41] 0x141127bc3: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 42] 0x141127bc6: add rcx, r11`
> ARITHMETIC ADD — rcx, r11 (accumulator update)

`[ 43] 0x141127bc9: movabs rdx, 0x2c748b92558ab6`
> LOAD 64-bit constant 0x2c748b92558ab6 into rdx

`[ 44] 0x141127bd3: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 45] 0x141127bd6: mov rax, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rax

`[ 46] 0x141127bde: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 47] 0x141127be2: imul rdx, r8`
> MULTIPLY — rdx, r8 (hash mixing step; produces avalanche)

`[ 48] 0x141127be6: mov rbx, r8`
> MOV — rbx, r8

`[ 49] 0x141127be9: mov r14, qword ptr [r12 + 0x170]`
> LOAD VM context[0x170] into r14

`[ 50] 0x141127bf1: mov rcx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rcx


## Chain 162: `0x14041696c` (seed=0xd21d34d7184e2aa2)

`[  1] 0x140f73d45: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140f73d49: movabs rcx, 0xaa1373346060c72f`
> LOAD 64-bit constant 0xaa1373346060c72f into rcx (K1 — VIP advancement constant)

`[  3] 0x140f73d53: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140f73d56: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140f73d5a: movabs rdx, 0xc8bbb23810026213`
> LOAD 64-bit constant 0xc8bbb23810026213 into rdx (K2 — operand mixing constant)

`[  6] 0x140f73d64: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x140f73d6c: movabs rdx, 0x41054825e77f649b`
> LOAD 64-bit constant 0x41054825e77f649b into rdx (K2 — operand mixing constant)

`[  8] 0x140f73d76: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x140f73d79: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x140f73d81: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x140f73d89: movabs rax, 0x83cf57f4878f0005`
> LOAD 64-bit constant 0x83cf57f4878f0005 into rax (K3 — next-handler jump delta)

`[ 12] 0x140f73d93: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x140f73d96: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x83cf57f4878f0005 (handler transition)

`[ 14] 0x1403e2f99: jmp 0x140fde36c`
> JMP — 0x140fde36c

`[ 15] 0x140fde36c: push rbp`
> PUSH to stack — rbp

`[ 16] 0x140fde36d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x140fde370: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 18] 0x140fde377: mov r10, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into r10

`[ 19] 0x140fde37c: mov rsi, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rsi

`[ 20] 0x140fde384: movabs r9, 0xf1c6d4c6e5d41962`
> LOAD 64-bit constant 0xf1c6d4c6e5d41962 into r9

`[ 21] 0x140fde38e: xor r9, rsi`
> XOR MIX — r9, rsi (hash avalanche step)

`[ 22] 0x140fde391: movabs rax, 0x2998e04619164fb3`
> LOAD 64-bit constant 0x2998e04619164fb3 into rax

`[ 23] 0x140fde39b: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 24] 0x140fde39d: cmp rsi, rax`
> COMPARE — rsi, rax (condition flag setup)

`[ 25] 0x140fde3a0: mov qword ptr [rbp - 0x80], rsi`
> MOV — qword ptr [rbp - 0x80], rsi

`[ 26] 0x140fde3a4: seta dl`
> SET FLAG BYTE — dl

`[ 27] 0x140fde3a7: mov r8, rdx`
> MOV — r8, rdx

`[ 28] 0x140fde3aa: mov qword ptr [rbp - 0x58], rdx`
> MOV — qword ptr [rbp - 0x58], rdx

`[ 29] 0x140fde3ae: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 30] 0x140fde3b6: lea rcx, [rbp - 0x88]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x88]

`[ 31] 0x140fde3bd: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 32] 0x140fde3c0: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 33] 0x140fde3c3: movabs rdx, 0xe2e4a83a1a199657`
> LOAD 64-bit constant 0xe2e4a83a1a199657 into rdx

`[ 34] 0x140fde3cd: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 35] 0x140fde3d0: imul rdx, r8`
> MULTIPLY — rdx, r8 (hash mixing step; produces avalanche)

`[ 36] 0x140fde3d4: movabs rcx, 0x902061c7973f07fb`
> LOAD 64-bit constant 0x902061c7973f07fb into rcx

`[ 37] 0x140fde3de: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 38] 0x140fde3e1: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 39] 0x140fde3e4: seta r8b`
> SET FLAG BYTE — r8b

`[ 40] 0x140fde3e8: mov qword ptr [rbp - 0x28], r8`
> MOV — qword ptr [rbp - 0x28], r8

`[ 41] 0x140fde3ec: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 42] 0x140fde3f4: movabs rcx, 0x56eb7fe72b89c658`
> LOAD 64-bit constant 0x56eb7fe72b89c658 into rcx

`[ 43] 0x140fde3fe: xor rcx, rsi`
> XOR MIX — rcx, rsi (hash avalanche step)

`[ 44] 0x140fde401: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 45] 0x140fde404: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 46] 0x140fde407: movabs rsi, 0x3594bd85e20ef59a`
> LOAD 64-bit constant 0x3594bd85e20ef59a into rsi

`[ 47] 0x140fde411: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 48] 0x140fde414: imul rsi, r8`
> MULTIPLY — rsi, r8 (hash mixing step; produces avalanche)

`[ 49] 0x140fde418: add r9, rax`
> ARITHMETIC ADD — r9, rax (accumulator update)

`[ 50] 0x140fde41b: add r9, rdx`
> ARITHMETIC ADD — r9, rdx (accumulator update)


## Chain 163: `0x14043d14a` (seed=0x1504cc2c679c73c8)

`[  1] 0x14016a243: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14016a247: movabs rcx, 0x672bdbdf11127e09`
> LOAD 64-bit constant 0x672bdbdf11127e09 into rcx (K1 — VIP advancement constant)

`[  3] 0x14016a251: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14016a254: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14016a258: movabs rdx, 0xa4530822f1b65756`
> LOAD 64-bit constant 0xa4530822f1b65756 into rdx (K2 — operand mixing constant)

`[  6] 0x14016a262: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14016a26a: movabs rdx, 0xe69fc926abe6f2d5`
> LOAD 64-bit constant 0xe69fc926abe6f2d5 into rdx (K2 — operand mixing constant)

`[  8] 0x14016a274: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14016a277: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14016a27f: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14016a287: movabs rax, 0x83cf57f4878f0005`
> LOAD 64-bit constant 0x83cf57f4878f0005 into rax (K3 — next-handler jump delta)

`[ 12] 0x14016a291: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x14016a294: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x83cf57f4878f0005 (handler transition)

`[ 14] 0x1403e2f99: jmp 0x140fde36c`
> JMP — 0x140fde36c

`[ 15] 0x140fde36c: push rbp`
> PUSH to stack — rbp

`[ 16] 0x140fde36d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x140fde370: sub rsp, 0x88`
> SUBTRACT — rsp, 0x88

`[ 18] 0x140fde377: mov r10, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into r10

`[ 19] 0x140fde37c: mov rsi, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into rsi

`[ 20] 0x140fde384: movabs r9, 0xf1c6d4c6e5d41962`
> LOAD 64-bit constant 0xf1c6d4c6e5d41962 into r9

`[ 21] 0x140fde38e: xor r9, rsi`
> XOR MIX — r9, rsi (hash avalanche step)

`[ 22] 0x140fde391: movabs rax, 0x2998e04619164fb3`
> LOAD 64-bit constant 0x2998e04619164fb3 into rax

`[ 23] 0x140fde39b: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 24] 0x140fde39d: cmp rsi, rax`
> COMPARE — rsi, rax (condition flag setup)

`[ 25] 0x140fde3a0: mov qword ptr [rbp - 0x80], rsi`
> MOV — qword ptr [rbp - 0x80], rsi

`[ 26] 0x140fde3a4: seta dl`
> SET FLAG BYTE — dl

`[ 27] 0x140fde3a7: mov r8, rdx`
> MOV — r8, rdx

`[ 28] 0x140fde3aa: mov qword ptr [rbp - 0x58], rdx`
> MOV — qword ptr [rbp - 0x58], rdx

`[ 29] 0x140fde3ae: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 30] 0x140fde3b6: lea rcx, [rbp - 0x88]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x88]

`[ 31] 0x140fde3bd: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 32] 0x140fde3c0: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 33] 0x140fde3c3: movabs rdx, 0xe2e4a83a1a199657`
> LOAD 64-bit constant 0xe2e4a83a1a199657 into rdx

`[ 34] 0x140fde3cd: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 35] 0x140fde3d0: imul rdx, r8`
> MULTIPLY — rdx, r8 (hash mixing step; produces avalanche)

`[ 36] 0x140fde3d4: movabs rcx, 0x902061c7973f07fb`
> LOAD 64-bit constant 0x902061c7973f07fb into rcx

`[ 37] 0x140fde3de: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 38] 0x140fde3e1: cmp rsi, rcx`
> COMPARE — rsi, rcx (condition flag setup)

`[ 39] 0x140fde3e4: seta r8b`
> SET FLAG BYTE — r8b

`[ 40] 0x140fde3e8: mov qword ptr [rbp - 0x28], r8`
> MOV — qword ptr [rbp - 0x28], r8

`[ 41] 0x140fde3ec: mov r13, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r13

`[ 42] 0x140fde3f4: movabs rcx, 0x56eb7fe72b89c658`
> LOAD 64-bit constant 0x56eb7fe72b89c658 into rcx

`[ 43] 0x140fde3fe: xor rcx, rsi`
> XOR MIX — rcx, rsi (hash avalanche step)

`[ 44] 0x140fde401: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 45] 0x140fde404: sub rcx, rdx`
> SUBTRACT — rcx, rdx

`[ 46] 0x140fde407: movabs rsi, 0x3594bd85e20ef59a`
> LOAD 64-bit constant 0x3594bd85e20ef59a into rsi

`[ 47] 0x140fde411: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 48] 0x140fde414: imul rsi, r8`
> MULTIPLY — rsi, r8 (hash mixing step; produces avalanche)

`[ 49] 0x140fde418: add r9, rax`
> ARITHMETIC ADD — r9, rax (accumulator update)

`[ 50] 0x140fde41b: add r9, rdx`
> ARITHMETIC ADD — r9, rdx (accumulator update)


## Chain 164: `0x14048cafc` (seed=0xbf24a48f67cf92)

`[  1] 0x142a1d25e: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142a1d262: movabs rcx, 0x2cebf531bb7645d5`
> LOAD 64-bit constant 0x2cebf531bb7645d5 into rcx (K1 — VIP advancement constant)

`[  3] 0x142a1d26c: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142a1d26f: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142a1d273: movabs rdx, 0xba8a9c0bceb786c1`
> LOAD 64-bit constant 0xba8a9c0bceb786c1 into rdx (K2 — operand mixing constant)

`[  6] 0x142a1d27d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142a1d280: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142a1d288: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142a1d290: movabs rax, 0xd254e629b568eb4b`
> LOAD 64-bit constant 0xd254e629b568eb4b into rax (K3 — next-handler jump delta)

`[ 10] 0x142a1d29a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142a1d29d: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd254e629b568eb4b (handler transition)

`[ 12] 0x140473e75: jmp 0x1425f1e37`
> JMP — 0x1425f1e37

`[ 13] 0x1425f1e37: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1425f1e38: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1425f1e3b: sub rsp, 0xb8`
> SUBTRACT — rsp, 0xb8

`[ 16] 0x1425f1e42: mov r9, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r9

`[ 17] 0x1425f1e4a: mov rcx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rcx

`[ 18] 0x1425f1e52: movabs r13, 0x13ff951bba8d6b67`
> LOAD 64-bit constant 0x13ff951bba8d6b67 into r13

`[ 19] 0x1425f1e5c: xor r13, rcx`
> XOR MIX — r13, rcx (hash avalanche step)

`[ 20] 0x1425f1e5f: movabs rax, 0x2f7482f1807dbce9`
> LOAD 64-bit constant 0x2f7482f1807dbce9 into rax

`[ 21] 0x1425f1e69: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 22] 0x1425f1e6c: seta bl`
> SET FLAG BYTE — bl

`[ 23] 0x1425f1e6f: mov byte ptr [rbp - 0x40], bl`
> MOV — byte ptr [rbp - 0x40], bl

`[ 24] 0x1425f1e72: mov rsi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rsi

`[ 25] 0x1425f1e7a: movabs rax, 0x188dd1d6bed0c963`
> LOAD 64-bit constant 0x188dd1d6bed0c963 into rax

`[ 26] 0x1425f1e84: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 27] 0x1425f1e86: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 28] 0x1425f1e89: seta dl`
> SET FLAG BYTE — dl

`[ 29] 0x1425f1e8c: mov dword ptr [rbp - 0x10], edx`
> MOV — dword ptr [rbp - 0x10], edx

`[ 30] 0x1425f1e8f: movabs rax, 0x188dd1d6bed0c964`
> LOAD 64-bit constant 0x188dd1d6bed0c964 into rax

`[ 31] 0x1425f1e99: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 32] 0x1425f1e9c: mov rdx, rcx`
> MOV — rdx, rcx

`[ 33] 0x1425f1e9f: setb al`
> SET FLAG BYTE — al

`[ 34] 0x1425f1ea2: or al, bl`
> BITWISE OR — al, bl

`[ 35] 0x1425f1ea4: movzx edi, al`
> MOVZX — edi, al

`[ 36] 0x1425f1ea7: mov qword ptr [rbp - 0x20], rdi`
> MOV — qword ptr [rbp - 0x20], rdi

`[ 37] 0x1425f1eab: lea rcx, [rbp - 0xb8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xb8]

`[ 38] 0x1425f1eb2: mov qword ptr [rbp - 0x18], r9`
> MOV — qword ptr [rbp - 0x18], r9

`[ 39] 0x1425f1eb6: sub rcx, r9`
> SUBTRACT — rcx, r9

`[ 40] 0x1425f1eb9: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 41] 0x1425f1ebd: sub rcx, r13`
> SUBTRACT — rcx, r13

`[ 42] 0x1425f1ec0: movabs rax, 0x3eb5be0cdf98b08e`
> LOAD 64-bit constant 0x3eb5be0cdf98b08e into rax

`[ 43] 0x1425f1eca: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 44] 0x1425f1ecd: imul rax, rdi`
> MULTIPLY — rax, rdi (hash mixing step; produces avalanche)

`[ 45] 0x1425f1ed1: movabs rcx, 0x8e1f693a8e4f3256`
> LOAD 64-bit constant 0x8e1f693a8e4f3256 into rcx

`[ 46] 0x1425f1edb: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)

`[ 47] 0x1425f1ede: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 48] 0x1425f1ee2: movabs rcx, 0x8e1f693a8e4f3255`
> LOAD 64-bit constant 0x8e1f693a8e4f3255 into rcx

`[ 49] 0x1425f1eec: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 50] 0x1425f1eee: cmp rdx, rcx`
> COMPARE — rdx, rcx (condition flag setup)


## Chain 165: `0x14040a294` (seed=0x6887e3e3883a9c94)

`[  1] 0x14198d9aa: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14198d9ae: movabs rcx, 0xceede97563bc7252`
> LOAD 64-bit constant 0xceede97563bc7252 into rcx (K1 — VIP advancement constant)

`[  3] 0x14198d9b8: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14198d9bb: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14198d9bf: movabs rdx, 0x625978c8f53f5db1`
> LOAD 64-bit constant 0x625978c8f53f5db1 into rdx (K2 — operand mixing constant)

`[  6] 0x14198d9c9: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14198d9cc: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14198d9d4: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14198d9dc: movabs rax, 0xc88a32a7144ff0d4`
> LOAD 64-bit constant 0xc88a32a7144ff0d4 into rax (K3 — next-handler jump delta)

`[ 10] 0x14198d9e6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14198d9e9: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xc88a32a7144ff0d4 (handler transition)

`[ 12] 0x140473d7d: jmp 0x1425eb84b`
> JMP — 0x1425eb84b

`[ 13] 0x1425eb84b: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1425eb84c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1425eb84f: sub rsp, 0xe8`
> SUBTRACT — rsp, 0xe8

`[ 16] 0x1425eb856: mov r10, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into r10

`[ 17] 0x1425eb85e: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 18] 0x1425eb866: lea r8, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rbp - 0xe8]

`[ 19] 0x1425eb86d: mov rsi, r8`
> MOV — rsi, r8

`[ 20] 0x1425eb870: sub rsi, r10`
> SUBTRACT — rsi, r10

`[ 21] 0x1425eb873: movabs rax, 0x858de3b0e9540b79`
> LOAD 64-bit constant 0x858de3b0e9540b79 into rax

`[ 22] 0x1425eb87d: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 23] 0x1425eb880: seta al`
> SET FLAG BYTE — al

`[ 24] 0x1425eb883: mov byte ptr [rbp - 0x30], al`
> MOV — byte ptr [rbp - 0x30], al

`[ 25] 0x1425eb886: movabs rcx, 0x625302c4bfda3757`
> LOAD 64-bit constant 0x625302c4bfda3757 into rcx

`[ 26] 0x1425eb890: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 27] 0x1425eb892: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 28] 0x1425eb895: seta dil`
> SET FLAG BYTE — dil

`[ 29] 0x1425eb899: mov dword ptr [rbp - 0x18], edi`
> MOV — dword ptr [rbp - 0x18], edi

`[ 30] 0x1425eb89c: mov rdi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rdi

`[ 31] 0x1425eb8a4: movabs rcx, 0x625302c4bfda3758`
> LOAD 64-bit constant 0x625302c4bfda3758 into rcx

`[ 32] 0x1425eb8ae: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 33] 0x1425eb8b1: setb cl`
> SET FLAG BYTE — cl

`[ 34] 0x1425eb8b4: or cl, al`
> BITWISE OR — cl, al

`[ 35] 0x1425eb8b6: movzx eax, cl`
> MOVZX — eax, cl

`[ 36] 0x1425eb8b9: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 37] 0x1425eb8bd: imul rsi, rax`
> MULTIPLY — rsi, rax (hash mixing step; produces avalanche)

`[ 38] 0x1425eb8c1: movabs rcx, 0xc2d99ebeac9afa6d`
> LOAD 64-bit constant 0xc2d99ebeac9afa6d into rcx

`[ 39] 0x1425eb8cb: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 40] 0x1425eb8cd: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 41] 0x1425eb8d0: seta al`
> SET FLAG BYTE — al

`[ 42] 0x1425eb8d3: mov qword ptr [rbp - 8], rax`
> MOV — qword ptr [rbp - 8], rax

`[ 43] 0x1425eb8d7: movabs r9, 0xd467145b9728b4d7`
> LOAD 64-bit constant 0xd467145b9728b4d7 into r9

`[ 44] 0x1425eb8e1: mov r11, rdi`
> MOV — r11, rdi

`[ 45] 0x1425eb8e4: xor r11, r9`
> XOR MIX — r11, r9 (hash avalanche step)

`[ 46] 0x1425eb8e7: imul r11, r9`
> MULTIPLY — r11, r9 (hash mixing step; produces avalanche)

`[ 47] 0x1425eb8eb: mov rcx, r11`
> MOV — rcx, r11

`[ 48] 0x1425eb8ee: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 49] 0x1425eb8f2: mov rdx, r11`
> MOV — rdx, r11

`[ 50] 0x1425eb8f5: shr rdx, 0x20`
> BIT SHIFT — rdx, 0x20 (hash avalanche step)


## Chain 166: `0x14049a0c2` (seed=0x976951fe1f4d3d7f)

`[  1] 0x1422e1e56: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1422e1e5a: movabs rcx, 0xa00c7b5acca9d167`
> LOAD 64-bit constant 0xa00c7b5acca9d167 into rcx (K1 — VIP advancement constant)

`[  3] 0x1422e1e64: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1422e1e67: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1422e1e6b: movabs rdx, 0xd17cd2b8c427b7b4`
> LOAD 64-bit constant 0xd17cd2b8c427b7b4 into rdx (K2 — operand mixing constant)

`[  6] 0x1422e1e75: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1422e1e78: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1422e1e80: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1422e1e88: movabs rax, 0xc88a32a7144ff0d4`
> LOAD 64-bit constant 0xc88a32a7144ff0d4 into rax (K3 — next-handler jump delta)

`[ 10] 0x1422e1e92: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1422e1e95: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xc88a32a7144ff0d4 (handler transition)

`[ 12] 0x140473d7d: jmp 0x1425eb84b`
> JMP — 0x1425eb84b

`[ 13] 0x1425eb84b: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1425eb84c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1425eb84f: sub rsp, 0xe8`
> SUBTRACT — rsp, 0xe8

`[ 16] 0x1425eb856: mov r10, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into r10

`[ 17] 0x1425eb85e: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 18] 0x1425eb866: lea r8, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — r8, [rbp - 0xe8]

`[ 19] 0x1425eb86d: mov rsi, r8`
> MOV — rsi, r8

`[ 20] 0x1425eb870: sub rsi, r10`
> SUBTRACT — rsi, r10

`[ 21] 0x1425eb873: movabs rax, 0x858de3b0e9540b79`
> LOAD 64-bit constant 0x858de3b0e9540b79 into rax

`[ 22] 0x1425eb87d: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 23] 0x1425eb880: seta al`
> SET FLAG BYTE — al

`[ 24] 0x1425eb883: mov byte ptr [rbp - 0x30], al`
> MOV — byte ptr [rbp - 0x30], al

`[ 25] 0x1425eb886: movabs rcx, 0x625302c4bfda3757`
> LOAD 64-bit constant 0x625302c4bfda3757 into rcx

`[ 26] 0x1425eb890: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 27] 0x1425eb892: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 28] 0x1425eb895: seta dil`
> SET FLAG BYTE — dil

`[ 29] 0x1425eb899: mov dword ptr [rbp - 0x18], edi`
> MOV — dword ptr [rbp - 0x18], edi

`[ 30] 0x1425eb89c: mov rdi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rdi

`[ 31] 0x1425eb8a4: movabs rcx, 0x625302c4bfda3758`
> LOAD 64-bit constant 0x625302c4bfda3758 into rcx

`[ 32] 0x1425eb8ae: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 33] 0x1425eb8b1: setb cl`
> SET FLAG BYTE — cl

`[ 34] 0x1425eb8b4: or cl, al`
> BITWISE OR — cl, al

`[ 35] 0x1425eb8b6: movzx eax, cl`
> MOVZX — eax, cl

`[ 36] 0x1425eb8b9: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 37] 0x1425eb8bd: imul rsi, rax`
> MULTIPLY — rsi, rax (hash mixing step; produces avalanche)

`[ 38] 0x1425eb8c1: movabs rcx, 0xc2d99ebeac9afa6d`
> LOAD 64-bit constant 0xc2d99ebeac9afa6d into rcx

`[ 39] 0x1425eb8cb: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 40] 0x1425eb8cd: cmp r13, rcx`
> COMPARE — r13, rcx (condition flag setup)

`[ 41] 0x1425eb8d0: seta al`
> SET FLAG BYTE — al

`[ 42] 0x1425eb8d3: mov qword ptr [rbp - 8], rax`
> MOV — qword ptr [rbp - 8], rax

`[ 43] 0x1425eb8d7: movabs r9, 0xd467145b9728b4d7`
> LOAD 64-bit constant 0xd467145b9728b4d7 into r9

`[ 44] 0x1425eb8e1: mov r11, rdi`
> MOV — r11, rdi

`[ 45] 0x1425eb8e4: xor r11, r9`
> XOR MIX — r11, r9 (hash avalanche step)

`[ 46] 0x1425eb8e7: imul r11, r9`
> MULTIPLY — r11, r9 (hash mixing step; produces avalanche)

`[ 47] 0x1425eb8eb: mov rcx, r11`
> MOV — rcx, r11

`[ 48] 0x1425eb8ee: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 49] 0x1425eb8f2: mov rdx, r11`
> MOV — rdx, r11

`[ 50] 0x1425eb8f5: shr rdx, 0x20`
> BIT SHIFT — rdx, 0x20 (hash avalanche step)


## Chain 167: `0x1403beb88` (seed=0xb8fd162dc78944e9)

`[  1] 0x1426e4927: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1426e492b: movabs rcx, 0x8094b9b28e63eeae`
> LOAD 64-bit constant 0x8094b9b28e63eeae into rcx (K1 — VIP advancement constant)

`[  3] 0x1426e4935: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1426e4938: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1426e493c: movabs rdx, 0x5cf383d6c22fbf8f`
> LOAD 64-bit constant 0x5cf383d6c22fbf8f into rdx (K2 — operand mixing constant)

`[  6] 0x1426e4946: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1426e494e: movabs rdx, 0xca2ecb4b8b65e322`
> LOAD 64-bit constant 0xca2ecb4b8b65e322 into rdx (K2 — operand mixing constant)

`[  8] 0x1426e4958: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1426e495b: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1426e4963: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1426e496b: movabs rax, 0xc66e301faa58bc21`
> LOAD 64-bit constant 0xc66e301faa58bc21 into rax (K3 — next-handler jump delta)

`[ 12] 0x1426e4975: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1426e4978: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xc66e301faa58bc21 (handler transition)

`[ 14] 0x140462d7b: jmp 0x142347536`
> JMP — 0x142347536

`[ 15] 0x142347536: push rbp`
> PUSH to stack — rbp

`[ 16] 0x142347537: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x14234753a: sub rsp, 0xe8`
> SUBTRACT — rsp, 0xe8

`[ 18] 0x142347541: mov r11, r12`
> MOV — r11, r12

`[ 19] 0x142347544: mov r12, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r12

`[ 20] 0x142347549: mov r14, qword ptr [r11 + 0xa8]`
> MOV — r14, qword ptr [r11 + 0xa8]

`[ 21] 0x142347550: mov r13, qword ptr [r11 + 0x1a0]`
> MOV — r13, qword ptr [r11 + 0x1a0]

`[ 22] 0x142347557: movabs rax, 0xd4bc87f15725a3f6`
> LOAD 64-bit constant 0xd4bc87f15725a3f6 into rax

`[ 23] 0x142347561: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 24] 0x142347564: setb byte ptr [rbp - 5]`
> SET FLAG BYTE — byte ptr [rbp - 5]

`[ 25] 0x142347568: movabs rax, 0xd4bc87f15725a3f5`
> LOAD 64-bit constant 0xd4bc87f15725a3f5 into rax

`[ 26] 0x142347572: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 27] 0x142347575: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 28] 0x142347578: seta r15b`
> SET FLAG BYTE — r15b

`[ 29] 0x14234757c: movabs rcx, 0x76ab892a159bcd7a`
> LOAD 64-bit constant 0x76ab892a159bcd7a into rcx

`[ 30] 0x142347586: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 31] 0x142347589: lea rax, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xe8]

`[ 32] 0x142347590: mov rsi, r14`
> MOV — rsi, r14

`[ 33] 0x142347593: sub rsi, rax`
> SUBTRACT — rsi, rax

`[ 34] 0x142347596: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 35] 0x142347599: movabs rdx, 0x7dca273740fa75c3`
> LOAD 64-bit constant 0x7dca273740fa75c3 into rdx

`[ 36] 0x1423475a3: add rdx, rsi`
> ARITHMETIC ADD — rdx, rsi (accumulator update)

`[ 37] 0x1423475a6: movabs rsi, 0xd1c9276dad349357`
> LOAD 64-bit constant 0xd1c9276dad349357 into rsi

`[ 38] 0x1423475b0: mov rdi, r12`
> MOV — rdi, r12

`[ 39] 0x1423475b3: xor rdi, rsi`
> XOR MIX — rdi, rsi (hash avalanche step)

`[ 40] 0x1423475b6: imul rdi, rsi`
> MULTIPLY — rdi, rsi (hash mixing step; produces avalanche)

`[ 41] 0x1423475ba: mov rcx, rdi`
> MOV — rcx, rdi

`[ 42] 0x1423475bd: shr rcx, 0x3c`
> BIT SHIFT — rcx, 0x3c (hash avalanche step)

`[ 43] 0x1423475c1: mov r9, rdi`
> MOV — r9, rdi

`[ 44] 0x1423475c4: shr r9, 0x20`
> BIT SHIFT — r9, 0x20 (hash avalanche step)

`[ 45] 0x1423475c8: shr r9, cl`
> BIT SHIFT — r9, cl (hash avalanche step)

`[ 46] 0x1423475cb: imul rdx, r15`
> MULTIPLY — rdx, r15 (hash mixing step; produces avalanche)

`[ 47] 0x1423475cf: xor r9, rdi`
> XOR MIX — r9, rdi (hash avalanche step)

`[ 48] 0x1423475d2: imul r9, rsi`
> MULTIPLY — r9, rsi (hash mixing step; produces avalanche)

`[ 49] 0x1423475d6: movabs rsi, 0x675d1194b1a5a735`
> LOAD 64-bit constant 0x675d1194b1a5a735 into rsi

`[ 50] 0x1423475e0: mov rdi, r12`
> MOV — rdi, r12


## Chain 168: `0x140462722` (seed=0x19111430efa508bf)

`[  1] 0x142750db5: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142750db9: movabs rcx, 0xb63fe13c9ac58369`
> LOAD 64-bit constant 0xb63fe13c9ac58369 into rcx (K1 — VIP advancement constant)

`[  3] 0x142750dc3: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142750dc6: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142750dca: movabs rdx, 0x97cb03e7b85df1b4`
> LOAD 64-bit constant 0x97cb03e7b85df1b4 into rdx (K2 — operand mixing constant)

`[  6] 0x142750dd4: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142750dd7: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142750ddf: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142750de7: movabs rax, 0x30af0a9275d49931`
> LOAD 64-bit constant 0x30af0a9275d49931 into rax (K3 — next-handler jump delta)

`[ 10] 0x142750df1: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142750df4: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x30af0a9275d49931 (handler transition)

`[ 12] 0x1403f631c: jmp 0x141299a09`
> JMP — 0x141299a09

`[ 13] 0x141299a09: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141299a0a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141299a0d: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x141299a14: mov r8, qword ptr [r12 + 8]`
> MOV — r8, qword ptr [r12 + 8]

`[ 17] 0x141299a19: mov r9, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r9

`[ 18] 0x141299a21: mov qword ptr [rbp - 0x20], r9`
> MOV — qword ptr [rbp - 0x20], r9

`[ 19] 0x141299a25: mov rdi, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rdi

`[ 20] 0x141299a2d: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 21] 0x141299a35: movabs rcx, 0x64ed1e3b05be9011`
> LOAD 64-bit constant 0x64ed1e3b05be9011 into rcx

`[ 22] 0x141299a3f: xor rcx, r10`
> XOR MIX — rcx, r10 (hash avalanche step)

`[ 23] 0x141299a42: movabs rax, 0xd3885eba267b5989`
> LOAD 64-bit constant 0xd3885eba267b5989 into rax

`[ 24] 0x141299a4c: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 25] 0x141299a4f: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 26] 0x141299a52: seta r13b`
> SET FLAG BYTE — r13b

`[ 27] 0x141299a56: lea r15, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — r15, [rbp - 0xd0]

`[ 28] 0x141299a5d: mov rdx, r15`
> MOV — rdx, r15

`[ 29] 0x141299a60: sub rdx, r9`
> SUBTRACT — rdx, r9

`[ 30] 0x141299a63: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 31] 0x141299a66: movabs rsi, 0xd4310623adbc6a3a`
> LOAD 64-bit constant 0xd4310623adbc6a3a into rsi

`[ 32] 0x141299a70: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 33] 0x141299a73: imul rsi, r13`
> MULTIPLY — rsi, r13 (hash mixing step; produces avalanche)

`[ 34] 0x141299a77: add rcx, r9`
> ARITHMETIC ADD — rcx, r9 (accumulator update)

`[ 35] 0x141299a7a: add rcx, rsi`
> ARITHMETIC ADD — rcx, rsi (accumulator update)

`[ 36] 0x141299a7d: movabs rsi, 0x5c58e16bca13902a`
> LOAD 64-bit constant 0x5c58e16bca13902a into rsi

`[ 37] 0x141299a87: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 38] 0x141299a8a: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 39] 0x141299a8d: mov qword ptr [rbp - 0xc0], rsi`
> MOV — qword ptr [rbp - 0xc0], rsi

`[ 40] 0x141299a94: mov rax, rdi`
> MOV — rax, rdi

`[ 41] 0x141299a97: mov qword ptr [rbp - 0x98], rdi`
> MOV — qword ptr [rbp - 0x98], rdi

`[ 42] 0x141299a9e: movabs rdx, 0x137b068c9dee968f`
> LOAD 64-bit constant 0x137b068c9dee968f into rdx

`[ 43] 0x141299aa8: movabs rdi, 0xff2797a33d93cf1d`
> LOAD 64-bit constant 0xff2797a33d93cf1d into rdi

`[ 44] 0x141299ab2: imul rdi, qword ptr [r12 + 0x30]`
> MULTIPLY — rdi, qword ptr [r12 + 0x30] (hash mixing step; produces avalanche)

`[ 45] 0x141299ab8: mov qword ptr [rbp - 0x80], rdi`
> MOV — qword ptr [rbp - 0x80], rdi

`[ 46] 0x141299abc: add rdx, rsi`
> ARITHMETIC ADD — rdx, rsi (accumulator update)

`[ 47] 0x141299abf: mov r11, rdx`
> MOV — r11, rdx

`[ 48] 0x141299ac2: mov qword ptr [rbp - 0xb0], rdx`
> MOV — qword ptr [rbp - 0xb0], rdx

`[ 49] 0x141299ac9: movabs rdx, 0xf0eda2f86c2998ad`
> LOAD 64-bit constant 0xf0eda2f86c2998ad into rdx

`[ 50] 0x141299ad3: imul rdx, qword ptr [r12 + 0xe8]`
> MULTIPLY — rdx, qword ptr [r12 + 0xe8] (hash mixing step; produces avalanche)


## Chain 169: `0x14047815f` (seed=0x722c22265f8537db)

`[  1] 0x142b75a82: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142b75a86: movabs rcx, 0x8467d0a42fd0dd14`
> LOAD 64-bit constant 0x8467d0a42fd0dd14 into rcx (K1 — VIP advancement constant)

`[  3] 0x142b75a90: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142b75a93: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142b75a97: movabs rdx, 0xa6d8d3aaee24d00c`
> LOAD 64-bit constant 0xa6d8d3aaee24d00c into rdx (K2 — operand mixing constant)

`[  6] 0x142b75aa1: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142b75aa4: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142b75aac: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142b75ab4: movabs rax, 0x96c0d3570eb5fdd`
> LOAD 64-bit constant 0x96c0d3570eb5fdd into rax (K3 — next-handler jump delta)

`[ 10] 0x142b75abe: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142b75ac1: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x96c0d3570eb5fdd (handler transition)

`[ 12] 0x14041b28f: jmp 0x1417e3aa9`
> JMP — 0x1417e3aa9

`[ 13] 0x1417e3aa9: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1417e3aaa: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1417e3aad: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x1417e3ab4: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14041b28f)

`[ 17] 0x1417e3ab8: mov qword ptr [rbp - 0x78], rax`
> MOV — qword ptr [rbp - 0x78], rax

`[ 18] 0x1417e3abc: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1417e3ac1: mov qword ptr [rbp - 0xb8], rax`
> MOV — qword ptr [rbp - 0xb8], rax

`[ 20] 0x1417e3ac8: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1417e3acd: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[ 22] 0x1417e3ad4: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 23] 0x1417e3adc: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 24] 0x1417e3ae4: movabs rax, 0x1cf6327cd9c30ce5`
> LOAD 64-bit constant 0x1cf6327cd9c30ce5 into rax

`[ 25] 0x1417e3aee: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 26] 0x1417e3af1: movabs rcx, 0xb951f68f2f4fec49`
> LOAD 64-bit constant 0xb951f68f2f4fec49 into rcx

`[ 27] 0x1417e3afb: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 28] 0x1417e3afd: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 29] 0x1417e3b00: seta sil`
> SET FLAG BYTE — sil

`[ 30] 0x1417e3b04: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 31] 0x1417e3b08: movabs rcx, 0x369f859fd3b239b9`
> LOAD 64-bit constant 0x369f859fd3b239b9 into rcx

`[ 32] 0x1417e3b12: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 33] 0x1417e3b14: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 34] 0x1417e3b17: seta dil`
> SET FLAG BYTE — dil

`[ 35] 0x1417e3b1b: mov qword ptr [rbp - 8], rdi`
> MOV — qword ptr [rbp - 8], rdi

`[ 36] 0x1417e3b1f: movabs rcx, 0x369f859fd3b239ba`
> LOAD 64-bit constant 0x369f859fd3b239ba into rcx

`[ 37] 0x1417e3b29: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 38] 0x1417e3b2c: setb cl`
> SET FLAG BYTE — cl

`[ 39] 0x1417e3b2f: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 40] 0x1417e3b36: mov rdi, r8`
> MOV — rdi, r8

`[ 41] 0x1417e3b39: sub rdx, r8`
> SUBTRACT — rdx, r8

`[ 42] 0x1417e3b3c: mov qword ptr [rbp - 0x30], rdx`
> MOV — qword ptr [rbp - 0x30], rdx

`[ 43] 0x1417e3b40: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 44] 0x1417e3b43: movabs r8, 0x96f629bcdba5b69c`
> LOAD 64-bit constant 0x96f629bcdba5b69c into r8

`[ 45] 0x1417e3b4d: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 46] 0x1417e3b50: mov rdx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rdx

`[ 47] 0x1417e3b55: mov qword ptr [rbp - 0xc0], rdx`
> MOV — qword ptr [rbp - 0xc0], rdx

`[ 48] 0x1417e3b5c: or cl, sil`
> BITWISE OR — cl, sil

`[ 49] 0x1417e3b5f: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 50] 0x1417e3b62: imul r8, rcx`
> MULTIPLY — r8, rcx (hash mixing step; produces avalanche)


## Chain 170: `0x14049382e` (seed=0xd767943299dee2cb)

`[  1] 0x14003b4c9: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14003b4cd: movabs rcx, 0x1f2c5e97f5773224`
> LOAD 64-bit constant 0x1f2c5e97f5773224 into rcx (K1 — VIP advancement constant)

`[  3] 0x14003b4d7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14003b4da: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14003b4de: movabs rdx, 0xb298878d6887d746`
> LOAD 64-bit constant 0xb298878d6887d746 into rdx (K2 — operand mixing constant)

`[  6] 0x14003b4e8: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14003b4eb: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14003b4f3: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14003b4fb: movabs rax, 0x96c0d3570eb5fdd`
> LOAD 64-bit constant 0x96c0d3570eb5fdd into rax (K3 — next-handler jump delta)

`[ 10] 0x14003b505: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14003b508: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x96c0d3570eb5fdd (handler transition)

`[ 12] 0x14041b28f: jmp 0x1417e3aa9`
> JMP — 0x1417e3aa9

`[ 13] 0x1417e3aa9: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1417e3aaa: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1417e3aad: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 16] 0x1417e3ab4: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x14041b28f)

`[ 17] 0x1417e3ab8: mov qword ptr [rbp - 0x78], rax`
> MOV — qword ptr [rbp - 0x78], rax

`[ 18] 0x1417e3abc: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1417e3ac1: mov qword ptr [rbp - 0xb8], rax`
> MOV — qword ptr [rbp - 0xb8], rax

`[ 20] 0x1417e3ac8: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1417e3acd: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[ 22] 0x1417e3ad4: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 23] 0x1417e3adc: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 24] 0x1417e3ae4: movabs rax, 0x1cf6327cd9c30ce5`
> LOAD 64-bit constant 0x1cf6327cd9c30ce5 into rax

`[ 25] 0x1417e3aee: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 26] 0x1417e3af1: movabs rcx, 0xb951f68f2f4fec49`
> LOAD 64-bit constant 0xb951f68f2f4fec49 into rcx

`[ 27] 0x1417e3afb: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 28] 0x1417e3afd: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 29] 0x1417e3b00: seta sil`
> SET FLAG BYTE — sil

`[ 30] 0x1417e3b04: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[ 31] 0x1417e3b08: movabs rcx, 0x369f859fd3b239b9`
> LOAD 64-bit constant 0x369f859fd3b239b9 into rcx

`[ 32] 0x1417e3b12: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 33] 0x1417e3b14: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 34] 0x1417e3b17: seta dil`
> SET FLAG BYTE — dil

`[ 35] 0x1417e3b1b: mov qword ptr [rbp - 8], rdi`
> MOV — qword ptr [rbp - 8], rdi

`[ 36] 0x1417e3b1f: movabs rcx, 0x369f859fd3b239ba`
> LOAD 64-bit constant 0x369f859fd3b239ba into rcx

`[ 37] 0x1417e3b29: cmp r10, rcx`
> COMPARE — r10, rcx (condition flag setup)

`[ 38] 0x1417e3b2c: setb cl`
> SET FLAG BYTE — cl

`[ 39] 0x1417e3b2f: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 40] 0x1417e3b36: mov rdi, r8`
> MOV — rdi, r8

`[ 41] 0x1417e3b39: sub rdx, r8`
> SUBTRACT — rdx, r8

`[ 42] 0x1417e3b3c: mov qword ptr [rbp - 0x30], rdx`
> MOV — qword ptr [rbp - 0x30], rdx

`[ 43] 0x1417e3b40: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 44] 0x1417e3b43: movabs r8, 0x96f629bcdba5b69c`
> LOAD 64-bit constant 0x96f629bcdba5b69c into r8

`[ 45] 0x1417e3b4d: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 46] 0x1417e3b50: mov rdx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rdx

`[ 47] 0x1417e3b55: mov qword ptr [rbp - 0xc0], rdx`
> MOV — qword ptr [rbp - 0xc0], rdx

`[ 48] 0x1417e3b5c: or cl, sil`
> BITWISE OR — cl, sil

`[ 49] 0x1417e3b5f: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 50] 0x1417e3b62: imul r8, rcx`
> MULTIPLY — r8, rcx (hash mixing step; produces avalanche)


## Chain 171: `0x1403c6ad4` (seed=0x36cd612ae02ce77a)

`[  1] 0x141522631: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141522635: movabs rcx, 0x178146a024777610`
> LOAD 64-bit constant 0x178146a024777610 into rcx (K1 — VIP advancement constant)

`[  3] 0x14152263f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141522642: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141522646: movabs rdx, 0x255c500030b93e52`
> LOAD 64-bit constant 0x255c500030b93e52 into rdx (K2 — operand mixing constant)

`[  6] 0x141522650: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141522658: movabs rdx, 0x6ad87648c7ec7285`
> LOAD 64-bit constant 0x6ad87648c7ec7285 into rdx (K2 — operand mixing constant)

`[  8] 0x141522662: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x14152266a: movabs rdx, 0xabc7b2b65abf5ea8`
> LOAD 64-bit constant 0xabc7b2b65abf5ea8 into rdx (K2 — operand mixing constant)

`[ 10] 0x141522674: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 11] 0x14152267c: movabs rdx, 0x9402bdc44dc3a0f7`
> LOAD 64-bit constant 0x9402bdc44dc3a0f7 into rdx (K2 — operand mixing constant)

`[ 12] 0x141522686: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 13] 0x141522689: mov qword ptr [r12 + 0x1b0], rdx`
> STORE rdx to VM context[0x1b0] (alt operand slot)

`[ 14] 0x141522691: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 15] 0x141522699: movabs rax, 0xb1b15834fba47303`
> LOAD 64-bit constant 0xb1b15834fba47303 into rax (K3 — next-handler jump delta)

`[ 16] 0x1415226a3: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 17] 0x1415226a6: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xb1b15834fba47303 (handler transition)

`[ 18] 0x140490e50: jmp 0x1429ab59c`
> JMP — 0x1429ab59c

`[ 19] 0x1429ab59c: push rbp`
> PUSH to stack — rbp

`[ 20] 0x1429ab59d: mov rbp, rsp`
> MOV — rbp, rsp

`[ 21] 0x1429ab5a0: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 22] 0x1429ab5a7: mov r15, r12`
> MOV — r15, r12

`[ 23] 0x1429ab5aa: mov r11, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r11

`[ 24] 0x1429ab5b2: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 25] 0x1429ab5ba: mov qword ptr [rbp - 0xd0], rax`
> MOV — qword ptr [rbp - 0xd0], rax

`[ 26] 0x1429ab5c1: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 27] 0x1429ab5c9: mov r13, qword ptr [r12 + 0x1b0]`
> LOAD VM context[0x1b0] into r13

`[ 28] 0x1429ab5d1: movabs rcx, 0x4b1e2009cbd09ae`
> LOAD 64-bit constant 0x4b1e2009cbd09ae into rcx

`[ 29] 0x1429ab5db: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 30] 0x1429ab5de: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 31] 0x1429ab5e1: lea rax, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xf0]

`[ 32] 0x1429ab5e8: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 33] 0x1429ab5eb: movabs rdx, 0xce61fcefb14d81d7`
> LOAD 64-bit constant 0xce61fcefb14d81d7 into rdx

`[ 34] 0x1429ab5f5: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 35] 0x1429ab5f8: movabs rax, 0xccb411890ec8153b`
> LOAD 64-bit constant 0xccb411890ec8153b into rax

`[ 36] 0x1429ab602: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 37] 0x1429ab605: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 38] 0x1429ab608: seta r8b`
> SET FLAG BYTE — r8b

`[ 39] 0x1429ab60c: mov qword ptr [rbp - 0x18], r8`
> MOV — qword ptr [rbp - 0x18], r8

`[ 40] 0x1429ab610: movabs rsi, 0xa900fff3ee8e48f1`
> LOAD 64-bit constant 0xa900fff3ee8e48f1 into rsi

`[ 41] 0x1429ab61a: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 42] 0x1429ab61c: cmp r13, rsi`
> COMPARE — r13, rsi (condition flag setup)

`[ 43] 0x1429ab61f: seta al`
> SET FLAG BYTE — al

`[ 44] 0x1429ab622: movabs rsi, 0xa900fff3ee8e48f2`
> LOAD 64-bit constant 0xa900fff3ee8e48f2 into rsi

`[ 45] 0x1429ab62c: cmp r13, rsi`
> COMPARE — r13, rsi (condition flag setup)

`[ 46] 0x1429ab62f: setb bl`
> SET FLAG BYTE — bl

`[ 47] 0x1429ab632: mov byte ptr [rbp - 3], bl`
> MOV — byte ptr [rbp - 3], bl

`[ 48] 0x1429ab635: or bl, r8b`
> BITWISE OR — bl, r8b

`[ 49] 0x1429ab638: movzx esi, bl`
> MOVZX — esi, bl

`[ 50] 0x1429ab63b: imul rsi, rdx`
> MULTIPLY — rsi, rdx (hash mixing step; produces avalanche)


## Chain 172: `0x1403cbf2d` (seed=0xd10480e1defd6051)

`[  1] 0x141b7cb38: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141b7cb3c: movabs rcx, 0x2eaec1cb5af461ec`
> LOAD 64-bit constant 0x2eaec1cb5af461ec into rcx (K1 — VIP advancement constant)

`[  3] 0x141b7cb46: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141b7cb49: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141b7cb4d: movaps xmm0, xmmword ptr [rip - 0x1935414]`
> MOVAPS — xmm0, xmmword ptr [rip - 0x1935414]

`[  6] 0x141b7cb54: movups xmmword ptr [r12 + 0x198], xmm0`
> MOVUPS — xmmword ptr [r12 + 0x198], xmm0

`[  7] 0x141b7cb5d: movabs rdx, 0xba7227d61091e102`
> LOAD 64-bit constant 0xba7227d61091e102 into rdx (K2 — operand mixing constant)

`[  8] 0x141b7cb67: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141b7cb6a: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 10] 0x141b7cb72: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141b7cb7a: movabs rax, 0x4cbd52c64e5613`
> LOAD 64-bit constant 0x4cbd52c64e5613 into rax (K3 — next-handler jump delta)

`[ 12] 0x141b7cb84: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141b7cb87: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x4cbd52c64e5613 (handler transition)

`[ 14] 0x140405613: jmp 0x1414a86ae`
> JMP — 0x1414a86ae

`[ 15] 0x1414a86ae: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1414a86af: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1414a86b2: sub rsp, 0xd8`
> SUBTRACT — rsp, 0xd8

`[ 18] 0x1414a86b9: mov rcx, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rcx

`[ 19] 0x1414a86be: mov r11, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r11

`[ 20] 0x1414a86c6: mov r13, qword ptr [r12 + 0x1a8]`
> LOAD VM context[0x1a8] into r13

`[ 21] 0x1414a86ce: movabs rax, 0x73f6989a0842c892`
> LOAD 64-bit constant 0x73f6989a0842c892 into rax

`[ 22] 0x1414a86d8: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 23] 0x1414a86db: add rax, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rax, qword ptr [r12 + 0xa8] (accumulator update)

`[ 24] 0x1414a86e3: lea rdx, [rbp - 0xd8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xd8]

`[ 25] 0x1414a86ea: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 26] 0x1414a86ed: movabs rdi, 0xf880302de7cd89b9`
> LOAD 64-bit constant 0xf880302de7cd89b9 into rdi

`[ 27] 0x1414a86f7: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 28] 0x1414a86fa: movabs rdx, 0xa1379c7dd79a141d`
> LOAD 64-bit constant 0xa1379c7dd79a141d into rdx

`[ 29] 0x1414a8704: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 30] 0x1414a8707: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 31] 0x1414a870a: seta r9b`
> SET FLAG BYTE — r9b

`[ 32] 0x1414a870e: mov r10, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into r10

`[ 33] 0x1414a8716: movabs rdx, 0x81df813822f321e5`
> LOAD 64-bit constant 0x81df813822f321e5 into rdx

`[ 34] 0x1414a8720: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 35] 0x1414a8722: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 36] 0x1414a8725: seta sil`
> SET FLAG BYTE — sil

`[ 37] 0x1414a8729: movabs rdx, 0x81df813822f321e6`
> LOAD 64-bit constant 0x81df813822f321e6 into rdx

`[ 38] 0x1414a8733: cmp r13, rdx`
> COMPARE — r13, rdx (condition flag setup)

`[ 39] 0x1414a8736: setb dl`
> SET FLAG BYTE — dl

`[ 40] 0x1414a8739: mov byte ptr [rbp - 1], dl`
> MOV — byte ptr [rbp - 1], dl

`[ 41] 0x1414a873c: or dl, r9b`
> BITWISE OR — dl, r9b

`[ 42] 0x1414a873f: mov r14, r9`
> MOV — r14, r9

`[ 43] 0x1414a8742: movzx edx, dl`
> MOVZX — edx, dl

`[ 44] 0x1414a8745: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash mixing step; produces avalanche)

`[ 45] 0x1414a8749: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 46] 0x1414a874c: mov qword ptr [rbp - 0xc0], rdx`
> MOV — qword ptr [rbp - 0xc0], rdx

`[ 47] 0x1414a8753: movabs rdi, 0x1ffffffff`
> LOAD 64-bit constant 0x1ffffffff into rdi

`[ 48] 0x1414a875d: mov r8, rcx`
> MOV — r8, rcx

`[ 49] 0x1414a8760: and r8, rdi`
> BITWISE AND — r8, rdi

`[ 50] 0x1414a8763: mov rdx, r10`
> MOV — rdx, r10


## Chain 173: `0x140424bb5` (seed=0x6dabd74f59ea01fb)

`[  1] 0x14158164e: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141581652: movabs rcx, 0x1b83cb78e88a5860`
> LOAD 64-bit constant 0x1b83cb78e88a5860 into rcx (K1 — VIP advancement constant)

`[  3] 0x14158165c: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14158165f: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141581663: movabs rdx, 0x4623740dc979ca4e`
> LOAD 64-bit constant 0x4623740dc979ca4e into rdx (K2 — operand mixing constant)

`[  6] 0x14158166d: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141581670: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141581678: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141581680: movabs rax, 0x76d05d37bdd3810f`
> LOAD 64-bit constant 0x76d05d37bdd3810f into rax (K3 — next-handler jump delta)

`[ 10] 0x14158168a: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14158168d: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x76d05d37bdd3810f (handler transition)

`[ 12] 0x14048192d: jmp 0x14279639d`
> JMP — 0x14279639d

`[ 13] 0x14279639d: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14279639e: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1427963a1: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 16] 0x1427963a8: mov rcx, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rcx

`[ 17] 0x1427963b0: mov qword ptr [rbp - 0xc0], rcx`
> MOV — qword ptr [rbp - 0xc0], rcx

`[ 18] 0x1427963b7: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 19] 0x1427963bf: lea rdx, [rcx + 0x10]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rcx + 0x10]

`[ 20] 0x1427963c3: shr rcx, 0x29`
> BIT SHIFT — rcx, 0x29 (hash avalanche step)

`[ 21] 0x1427963c7: movabs rax, 0x1ffffffffff`
> LOAD 64-bit constant 0x1ffffffffff into rax

`[ 22] 0x1427963d1: and rdx, rax`
> BITWISE AND — rdx, rax

`[ 23] 0x1427963d4: cmp rdx, 0x10`
> COMPARE — rdx, 0x10 (condition flag setup)

`[ 24] 0x1427963d8: adc ecx, 0`
> ADC — ecx, 0

`[ 25] 0x1427963db: shl rcx, 0x29`
> BIT SHIFT — rcx, 0x29 (hash avalanche step)

`[ 26] 0x1427963df: or rcx, rdx`
> BITWISE OR — rcx, rdx

`[ 27] 0x1427963e2: movabs rdx, 0xa2278b3e9df1cad2`
> LOAD 64-bit constant 0xa2278b3e9df1cad2 into rdx

`[ 28] 0x1427963ec: cmp r9, rdx`
> COMPARE — r9, rdx (condition flag setup)

`[ 29] 0x1427963ef: setb r14b`
> SET FLAG BYTE — r14b

`[ 30] 0x1427963f3: mov byte ptr [rbp - 2], r14b`
> MOV — byte ptr [rbp - 2], r14b

`[ 31] 0x1427963f7: movabs rdx, 0xa2278b3e9df1cad1`
> LOAD 64-bit constant 0xa2278b3e9df1cad1 into rdx

`[ 32] 0x142796401: cmp r9, rdx`
> COMPARE — r9, rdx (condition flag setup)

`[ 33] 0x142796404: seta bl`
> SET FLAG BYTE — bl

`[ 34] 0x142796407: mov byte ptr [rbp - 0x28], bl`
> MOV — byte ptr [rbp - 0x28], bl

`[ 35] 0x14279640a: movabs rdx, 0x96fcf5402573dac5`
> LOAD 64-bit constant 0x96fcf5402573dac5 into rdx

`[ 36] 0x142796414: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 37] 0x142796416: cmp r9, rdx`
> COMPARE — r9, rdx (condition flag setup)

`[ 38] 0x142796419: seta sil`
> SET FLAG BYTE — sil

`[ 39] 0x14279641d: mov dword ptr [rbp - 0x20], esi`
> MOV — dword ptr [rbp - 0x20], esi

`[ 40] 0x142796420: movabs rdx, 0x96fcf5402573dac6`
> LOAD 64-bit constant 0x96fcf5402573dac6 into rdx

`[ 41] 0x14279642a: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 42] 0x14279642c: cmp r9, rdx`
> COMPARE — r9, rdx (condition flag setup)

`[ 43] 0x14279642f: setb sil`
> SET FLAG BYTE — sil

`[ 44] 0x142796433: mov qword ptr [rbp - 0xb0], rsi`
> MOV — qword ptr [rbp - 0xb0], rsi

`[ 45] 0x14279643a: mov edx, esi`
> MOV — edx, esi

`[ 46] 0x14279643c: or dl, bl`
> BITWISE OR — dl, bl

`[ 47] 0x14279643e: movzx edi, dl`
> MOVZX — edi, dl

`[ 48] 0x142796441: lea rdx, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xc8]

`[ 49] 0x142796448: mov r8, rdx`
> MOV — r8, rdx

`[ 50] 0x14279644b: sub r8, rcx`
> SUBTRACT — r8, rcx


## Chain 174: `0x1403be121` (seed=0xd6b35bce89ec9c50)

`[  1] 0x1417f1032: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1417f1036: movabs rcx, 0x29c706057ec234c3`
> LOAD 64-bit constant 0x29c706057ec234c3 into rcx (K1 — VIP advancement constant)

`[  3] 0x1417f1040: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1417f1043: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1417f1047: movabs rdx, 0x6ce96f8e723c8cb1`
> LOAD 64-bit constant 0x6ce96f8e723c8cb1 into rdx (K2 — operand mixing constant)

`[  6] 0x1417f1051: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1417f1054: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1417f105c: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1417f1064: movabs rax, 0xff859e2bf791f2fe`
> LOAD 64-bit constant 0xff859e2bf791f2fe into rax (K3 — next-handler jump delta)

`[ 10] 0x1417f106e: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1417f1071: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xff859e2bf791f2fe (handler transition)

`[ 12] 0x1404101d4: jmp 0x1416526ec`
> JMP — 0x1416526ec

`[ 13] 0x1416526ec: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1416526ed: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1416526f0: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x1416526f7: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 17] 0x1416526ff: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 18] 0x141652707: movabs rdx, 0xd2604561bfe395e4`
> LOAD 64-bit constant 0xd2604561bfe395e4 into rdx

`[ 19] 0x141652711: xor rdx, r9`
> XOR MIX — rdx, r9 (hash avalanche step)

`[ 20] 0x141652714: movabs rcx, 0x85291257e06127d0`
> LOAD 64-bit constant 0x85291257e06127d0 into rcx

`[ 21] 0x14165271e: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 22] 0x141652720: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 23] 0x141652723: setb sil`
> SET FLAG BYTE — sil

`[ 24] 0x141652727: mov r10, rsi`
> MOV — r10, rsi

`[ 25] 0x14165272a: mov qword ptr [rbp - 0x48], rsi`
> MOV — qword ptr [rbp - 0x48], rsi

`[ 26] 0x14165272e: movabs rcx, 0x85291257e06127cf`
> LOAD 64-bit constant 0x85291257e06127cf into rcx

`[ 27] 0x141652738: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 28] 0x14165273a: cmp r9, rcx`
> COMPARE — r9, rcx (condition flag setup)

`[ 29] 0x14165273d: seta sil`
> SET FLAG BYTE — sil

`[ 30] 0x141652741: mov rdi, rsi`
> MOV — rdi, rsi

`[ 31] 0x141652744: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 32] 0x141652748: lea rcx, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xd0]

`[ 33] 0x14165274f: mov rsi, rcx`
> MOV — rsi, rcx

`[ 34] 0x141652752: mov r11, rcx`
> MOV — r11, rcx

`[ 35] 0x141652755: sub rsi, rax`
> SUBTRACT — rsi, rax

`[ 36] 0x141652758: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 37] 0x14165275b: movabs rcx, 0x91fc8e3d43cabcdd`
> LOAD 64-bit constant 0x91fc8e3d43cabcdd into rcx

`[ 38] 0x141652765: add rcx, rsi`
> ARITHMETIC ADD — rcx, rsi (accumulator update)

`[ 39] 0x141652768: mov rsi, rcx`
> MOV — rsi, rcx

`[ 40] 0x14165276b: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)

`[ 41] 0x14165276f: movabs rdi, 0xa3a15d62b4297e4d`
> LOAD 64-bit constant 0xa3a15d62b4297e4d into rdi

`[ 42] 0x141652779: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 43] 0x14165277c: cmp r9, rdi`
> COMPARE — r9, rdi (condition flag setup)

`[ 44] 0x14165277f: seta r8b`
> SET FLAG BYTE — r8b

`[ 45] 0x141652783: mov rbx, r8`
> MOV — rbx, r8

`[ 46] 0x141652786: movabs r8, 0x435a647a56f250c0`
> LOAD 64-bit constant 0x435a647a56f250c0 into r8

`[ 47] 0x141652790: xor r8, r9`
> XOR MIX — r8, r9 (hash avalanche step)

`[ 48] 0x141652793: sub r8, rdx`
> SUBTRACT — r8, rdx

`[ 49] 0x141652796: sub r8, rsi`
> SUBTRACT — r8, rsi

`[ 50] 0x141652799: movabs rdi, 0x96f1dd28d2408632`
> LOAD 64-bit constant 0x96f1dd28d2408632 into rdi


## Chain 175: `0x1404508b4` (seed=0xc3274b8e7fda7323)

`[  1] 0x142ba48f6: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142ba48fa: movabs rcx, 0x3e682347c22523f4`
> LOAD 64-bit constant 0x3e682347c22523f4 into rcx (K1 — VIP advancement constant)

`[  3] 0x142ba4904: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142ba4907: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142ba490b: movabs rdx, 0x853b22bd344f21e2`
> LOAD 64-bit constant 0x853b22bd344f21e2 into rdx (K2 — operand mixing constant)

`[  6] 0x142ba4915: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x142ba491d: movabs rdx, 0xa9b7ba3cd500ca4c`
> LOAD 64-bit constant 0xa9b7ba3cd500ca4c into rdx (K2 — operand mixing constant)

`[  8] 0x142ba4927: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x142ba492a: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x142ba4932: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x142ba493a: movabs rax, 0xfe709129be4428fe`
> LOAD 64-bit constant 0xfe709129be4428fe into rax (K3 — next-handler jump delta)

`[ 12] 0x142ba4944: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x142ba4947: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xfe709129be4428fe (handler transition)

`[ 14] 0x14043fdd8: jmp 0x141d99444`
> JMP — 0x141d99444

`[ 15] 0x141d99444: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141d99445: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141d99448: sub rsp, 0x140`
> SUBTRACT — rsp, 0x140

`[ 18] 0x141d9944f: mov rdi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rdi

`[ 19] 0x141d99457: mov r8, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into r8

`[ 20] 0x141d9945f: mov r10, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r10

`[ 21] 0x141d99467: movabs r9, 0x55114fb6c07372b5`
> LOAD 64-bit constant 0x55114fb6c07372b5 into r9

`[ 22] 0x141d99471: xor r9, r10`
> XOR MIX — r9, r10 (hash avalanche step)

`[ 23] 0x141d99474: lea rcx, [rbp - 0x140]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x140]

`[ 24] 0x141d9947b: sub rcx, r8`
> SUBTRACT — rcx, r8

`[ 25] 0x141d9947e: mov qword ptr [rbp - 0xc8], rcx`
> MOV — qword ptr [rbp - 0xc8], rcx

`[ 26] 0x141d99485: mov qword ptr [rbp - 0xb8], r8`
> MOV — qword ptr [rbp - 0xb8], r8

`[ 27] 0x141d9948c: mov rax, rcx`
> MOV — rax, rcx

`[ 28] 0x141d9948f: sub rax, r9`
> SUBTRACT — rax, r9

`[ 29] 0x141d99492: movabs rcx, 0x39ce4a7d94a84fba`
> LOAD 64-bit constant 0x39ce4a7d94a84fba into rcx

`[ 30] 0x141d9949c: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 31] 0x141d9949f: movabs rax, 0x9d9ccd2e280337fc`
> LOAD 64-bit constant 0x9d9ccd2e280337fc into rax

`[ 32] 0x141d994a9: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 33] 0x141d994ac: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 34] 0x141d994b0: movabs rax, 0x9d9ccd2e280337fb`
> LOAD 64-bit constant 0x9d9ccd2e280337fb into rax

`[ 35] 0x141d994ba: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 36] 0x141d994bc: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 37] 0x141d994bf: seta dl`
> SET FLAG BYTE — dl

`[ 38] 0x141d994c2: mov rbx, rdx`
> MOV — rbx, rdx

`[ 39] 0x141d994c5: movabs rax, 0x648899c8dc3d5297`
> LOAD 64-bit constant 0x648899c8dc3d5297 into rax

`[ 40] 0x141d994cf: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 41] 0x141d994d1: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 42] 0x141d994d4: seta dl`
> SET FLAG BYTE — dl

`[ 43] 0x141d994d7: mov dword ptr [rbp - 0x20], edx`
> MOV — dword ptr [rbp - 0x20], edx

`[ 44] 0x141d994da: movabs rdx, 0x648899c8dc3d5298`
> LOAD 64-bit constant 0x648899c8dc3d5298 into rdx

`[ 45] 0x141d994e4: cmp r10, rdx`
> COMPARE — r10, rdx (condition flag setup)

`[ 46] 0x141d994e7: mov eax, 0`
> MOV — eax, 0

`[ 47] 0x141d994ec: setb al`
> SET FLAG BYTE — al

`[ 48] 0x141d994ef: mov qword ptr [rbp - 0x18], rax`
> MOV — qword ptr [rbp - 0x18], rax

`[ 49] 0x141d994f3: mov edx, eax`
> MOV — edx, eax

`[ 50] 0x141d994f5: or dl, bl`
> BITWISE OR — dl, bl


## Chain 176: `0x14042310f` (seed=0x8e1081520cdeded0)

`[  1] 0x14282b2af: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14282b2b3: movabs rcx, 0x919b5d907ec68a41`
> LOAD 64-bit constant 0x919b5d907ec68a41 into rcx (K1 — VIP advancement constant)

`[  3] 0x14282b2bd: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14282b2c0: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14282b2c4: movabs rdx, 0xafd4c822972fe192`
> LOAD 64-bit constant 0xafd4c822972fe192 into rdx (K2 — operand mixing constant)

`[  6] 0x14282b2ce: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14282b2d6: movabs rdx, 0xee466522bc1743e9`
> LOAD 64-bit constant 0xee466522bc1743e9 into rdx (K2 — operand mixing constant)

`[  8] 0x14282b2e0: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14282b2e3: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14282b2eb: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14282b2f3: movabs rax, 0xe054211d74997229`
> LOAD 64-bit constant 0xe054211d74997229 into rax (K3 — next-handler jump delta)

`[ 12] 0x14282b2fd: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x14282b300: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xe054211d74997229 (handler transition)

`[ 14] 0x1403f18fd: jmp 0x1411c8935`
> JMP — 0x1411c8935

`[ 15] 0x1411c8935: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1411c8936: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1411c8939: sub rsp, 0x90`
> SUBTRACT — rsp, 0x90

`[ 18] 0x1411c8940: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403f18fd)

`[ 19] 0x1411c8944: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 20] 0x1411c8948: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 21] 0x1411c894d: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 22] 0x1411c8951: mov r8, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into r8

`[ 23] 0x1411c8959: mov qword ptr [rbp - 0x30], r8`
> MOV — qword ptr [rbp - 0x30], r8

`[ 24] 0x1411c895d: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 25] 0x1411c8965: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 26] 0x1411c896d: mov qword ptr [rbp - 0x50], rsi`
> MOV — qword ptr [rbp - 0x50], rsi

`[ 27] 0x1411c8971: mov r13, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r13

`[ 28] 0x1411c8979: movabs rax, 0xcc9010aee09bf709`
> LOAD 64-bit constant 0xcc9010aee09bf709 into rax

`[ 29] 0x1411c8983: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 30] 0x1411c8986: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 31] 0x1411c8989: seta r11b`
> SET FLAG BYTE — r11b

`[ 32] 0x1411c898d: mov rax, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rax

`[ 33] 0x1411c8995: mov qword ptr [rbp - 0x80], rax`
> MOV — qword ptr [rbp - 0x80], rax

`[ 34] 0x1411c8999: movabs rax, 0xa31deda15b621c4b`
> LOAD 64-bit constant 0xa31deda15b621c4b into rax

`[ 35] 0x1411c89a3: xor rax, r13`
> XOR MIX — rax, r13 (hash avalanche step)

`[ 36] 0x1411c89a6: lea rdi, [rbp - 0x90]`
> COMPUTE EFFECTIVE ADDRESS — rdi, [rbp - 0x90]

`[ 37] 0x1411c89ad: mov r10, rcx`
> MOV — r10, rcx

`[ 38] 0x1411c89b0: mov rdx, rcx`
> MOV — rdx, rcx

`[ 39] 0x1411c89b3: mov qword ptr [rbp - 0x40], rcx`
> MOV — qword ptr [rbp - 0x40], rcx

`[ 40] 0x1411c89b7: sub r10, rdi`
> SUBTRACT — r10, rdi

`[ 41] 0x1411c89ba: add rax, r10`
> ARITHMETIC ADD — rax, r10 (accumulator update)

`[ 42] 0x1411c89bd: movabs rcx, 0xad91f0a20f49de8e`
> LOAD 64-bit constant 0xad91f0a20f49de8e into rcx

`[ 43] 0x1411c89c7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 44] 0x1411c89ca: mov rbx, qword ptr [r12 + 0x158]`
> LOAD VM context[0x158] into rbx

`[ 45] 0x1411c89d2: imul rcx, r11`
> MULTIPLY — rcx, r11 (hash mixing step; produces avalanche)

`[ 46] 0x1411c89d6: mov rax, qword ptr [r12 + 0x170]`
> LOAD VM context[0x170] into rax

`[ 47] 0x1411c89de: mov qword ptr [rbp - 0x38], rax`
> MOV — qword ptr [rbp - 0x38], rax

`[ 48] 0x1411c89e2: mov rax, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rax

`[ 49] 0x1411c89ea: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 50] 0x1411c89ee: mov qword ptr [rcx + rdi], r8`
> MOV — qword ptr [rcx + rdi], r8


## Chain 177: `0x140446330` (seed=0x6d05423c5173755e)

`[  1] 0x141f76f47: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141f76f4b: movabs rcx, 0xfb7f9574441a0e2e`
> LOAD 64-bit constant 0xfb7f9574441a0e2e into rcx (K1 — VIP advancement constant)

`[  3] 0x141f76f55: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141f76f58: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141f76f5c: movabs rdx, 0x3156fa0673ba80dd`
> LOAD 64-bit constant 0x3156fa0673ba80dd into rdx (K2 — operand mixing constant)

`[  6] 0x141f76f66: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141f76f69: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141f76f71: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141f76f79: movabs rax, 0x977b284f6ab58cee`
> LOAD 64-bit constant 0x977b284f6ab58cee into rax (K3 — next-handler jump delta)

`[ 10] 0x141f76f83: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141f76f86: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x977b284f6ab58cee (handler transition)

`[ 12] 0x140434e3d: jmp 0x141bc2ad4`
> JMP — 0x141bc2ad4

`[ 13] 0x141bc2ad4: push rbp`
> PUSH to stack — rbp

`[ 14] 0x141bc2ad5: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x141bc2ad8: sub rsp, 0xe8`
> SUBTRACT — rsp, 0xe8

`[ 16] 0x141bc2adf: mov rdi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdi

`[ 17] 0x141bc2ae7: mov rsi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rsi (dispatcher base — adds base to compute next-handler address)

`[ 18] 0x141bc2aef: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 19] 0x141bc2af7: movabs rax, 0x6797d3d463d9a57e`
> LOAD 64-bit constant 0x6797d3d463d9a57e into rax

`[ 20] 0x141bc2b01: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 21] 0x141bc2b04: setb byte ptr [rbp - 0x10]`
> SET FLAG BYTE — byte ptr [rbp - 0x10]

`[ 22] 0x141bc2b08: movabs rax, 0x6797d3d463d9a57d`
> LOAD 64-bit constant 0x6797d3d463d9a57d into rax

`[ 23] 0x141bc2b12: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 24] 0x141bc2b14: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 25] 0x141bc2b17: seta cl`
> SET FLAG BYTE — cl

`[ 26] 0x141bc2b1a: mov r8, rcx`
> MOV — r8, rcx

`[ 27] 0x141bc2b1d: mov qword ptr [rbp - 0x20], rcx`
> MOV — qword ptr [rbp - 0x20], rcx

`[ 28] 0x141bc2b21: movabs rax, 0x5e67ccd6e7888d8b`
> LOAD 64-bit constant 0x5e67ccd6e7888d8b into rax

`[ 29] 0x141bc2b2b: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 30] 0x141bc2b2e: lea rcx, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0xe8]

`[ 31] 0x141bc2b35: mov rdx, rsi`
> MOV — rdx, rsi

`[ 32] 0x141bc2b38: mov r13, rsi`
> MOV — r13, rsi

`[ 33] 0x141bc2b3b: mov qword ptr [rbp - 0xd0], rsi`
> MOV — qword ptr [rbp - 0xd0], rsi

`[ 34] 0x141bc2b42: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 35] 0x141bc2b45: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 36] 0x141bc2b48: movabs rax, 0xd48aab2eb8af69cb`
> LOAD 64-bit constant 0xd48aab2eb8af69cb into rax

`[ 37] 0x141bc2b52: add rax, rdx`
> ARITHMETIC ADD — rax, rdx (accumulator update)

`[ 38] 0x141bc2b55: imul rax, r8`
> MULTIPLY — rax, r8 (hash mixing step; produces avalanche)

`[ 39] 0x141bc2b59: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 40] 0x141bc2b5c: mov rdx, rax`
> MOV — rdx, rax

`[ 41] 0x141bc2b5f: movabs rax, 0x9d067b9472971fa8`
> LOAD 64-bit constant 0x9d067b9472971fa8 into rax

`[ 42] 0x141bc2b69: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 43] 0x141bc2b6b: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 44] 0x141bc2b6e: setb cl`
> SET FLAG BYTE — cl

`[ 45] 0x141bc2b71: mov qword ptr [rbp - 0xe0], rcx`
> MOV — qword ptr [rbp - 0xe0], rcx

`[ 46] 0x141bc2b78: movabs rax, 0x9d067b9472971fa7`
> LOAD 64-bit constant 0x9d067b9472971fa7 into rax

`[ 47] 0x141bc2b82: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 48] 0x141bc2b85: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 49] 0x141bc2b88: seta r15b`
> SET FLAG BYTE — r15b

`[ 50] 0x141bc2b8c: movabs rax, 0xadd20131c913fc68`
> LOAD 64-bit constant 0xadd20131c913fc68 into rax


## Chain 178: `0x140471dcb` (seed=0x5f5ba764ead662a7)

`[  1] 0x141012a51: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141012a55: movabs rcx, 0xcc7c8cb0d4592a3b`
> LOAD 64-bit constant 0xcc7c8cb0d4592a3b into rcx (K1 — VIP advancement constant)

`[  3] 0x141012a5f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141012a62: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141012a66: movabs rdx, 0x72195afc29eb100`
> LOAD 64-bit constant 0x72195afc29eb100 into rdx (K2 — operand mixing constant)

`[  6] 0x141012a70: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141012a73: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141012a7b: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141012a83: movabs rax, 0xd427cbea410ec7d8`
> LOAD 64-bit constant 0xd427cbea410ec7d8 into rax (K3 — next-handler jump delta)

`[ 10] 0x141012a8d: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141012a90: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd427cbea410ec7d8 (handler transition)

`[ 12] 0x1403e927d: jmp 0x1410bc956`
> JMP — 0x1410bc956

`[ 13] 0x1410bc956: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1410bc957: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1410bc95a: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x1410bc961: mov rcx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rcx

`[ 17] 0x1410bc969: movabs rsi, 0x51931344208f6f25`
> LOAD 64-bit constant 0x51931344208f6f25 into rsi

`[ 18] 0x1410bc973: xor rsi, rcx`
> XOR MIX — rsi, rcx (hash avalanche step)

`[ 19] 0x1410bc976: movabs rax, 0x58887002f93fc913`
> LOAD 64-bit constant 0x58887002f93fc913 into rax

`[ 20] 0x1410bc980: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 21] 0x1410bc982: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 22] 0x1410bc985: seta dl`
> SET FLAG BYTE — dl

`[ 23] 0x1410bc988: mov r8, rdx`
> MOV — r8, rdx

`[ 24] 0x1410bc98b: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[ 25] 0x1410bc98f: mov rdi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdi (dispatcher base — adds base to compute next-handler address)

`[ 26] 0x1410bc997: mov qword ptr [rbp - 0x50], rdi`
> MOV — qword ptr [rbp - 0x50], rdi

`[ 27] 0x1410bc99b: movabs rax, 0x4298474b22a8057f`
> LOAD 64-bit constant 0x4298474b22a8057f into rax

`[ 28] 0x1410bc9a5: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 29] 0x1410bc9a7: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 30] 0x1410bc9aa: seta dl`
> SET FLAG BYTE — dl

`[ 31] 0x1410bc9ad: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 32] 0x1410bc9b1: movabs rax, 0x4298474b22a80580`
> LOAD 64-bit constant 0x4298474b22a80580 into rax

`[ 33] 0x1410bc9bb: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 34] 0x1410bc9be: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 35] 0x1410bc9c1: mov rdx, rcx`
> MOV — rdx, rcx

`[ 36] 0x1410bc9c4: setb r13b`
> SET FLAG BYTE — r13b

`[ 37] 0x1410bc9c8: mov qword ptr [rbp - 0xb8], r13`
> MOV — qword ptr [rbp - 0xb8], r13

`[ 38] 0x1410bc9cf: or r13, r8`
> BITWISE OR — r13, r8

`[ 39] 0x1410bc9d2: mov r8, r13`
> MOV — r8, r13

`[ 40] 0x1410bc9d5: mov qword ptr [rbp - 0x20], r13`
> MOV — qword ptr [rbp - 0x20], r13

`[ 41] 0x1410bc9d9: lea r13, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — r13, [rbp - 0xc0]

`[ 42] 0x1410bc9e0: mov r10, r13`
> MOV — r10, r13

`[ 43] 0x1410bc9e3: sub r10, rdi`
> SUBTRACT — r10, rdi

`[ 44] 0x1410bc9e6: mov rax, r10`
> MOV — rax, r10

`[ 45] 0x1410bc9e9: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 46] 0x1410bc9ec: movabs rcx, 0x33a4743b8c7be71`
> LOAD 64-bit constant 0x33a4743b8c7be71 into rcx

`[ 47] 0x1410bc9f6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 48] 0x1410bc9f9: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash mixing step; produces avalanche)

`[ 49] 0x1410bc9fd: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 50] 0x1410bca00: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)


## Chain 179: `0x140499c65` (seed=0x6003cb443ecf0f79)

`[  1] 0x141442b81: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141442b85: movabs rcx, 0xcbd468d180607d69`
> LOAD 64-bit constant 0xcbd468d180607d69 into rcx (K1 — VIP advancement constant)

`[  3] 0x141442b8f: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141442b92: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141442b96: movabs rdx, 0xf2a588c359a6869a`
> LOAD 64-bit constant 0xf2a588c359a6869a into rdx (K2 — operand mixing constant)

`[  6] 0x141442ba0: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141442ba3: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141442bab: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141442bb3: movabs rax, 0xd427cbea410ec7d8`
> LOAD 64-bit constant 0xd427cbea410ec7d8 into rax (K3 — next-handler jump delta)

`[ 10] 0x141442bbd: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141442bc0: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xd427cbea410ec7d8 (handler transition)

`[ 12] 0x1403e927d: jmp 0x1410bc956`
> JMP — 0x1410bc956

`[ 13] 0x1410bc956: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1410bc957: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1410bc95a: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 16] 0x1410bc961: mov rcx, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into rcx

`[ 17] 0x1410bc969: movabs rsi, 0x51931344208f6f25`
> LOAD 64-bit constant 0x51931344208f6f25 into rsi

`[ 18] 0x1410bc973: xor rsi, rcx`
> XOR MIX — rsi, rcx (hash avalanche step)

`[ 19] 0x1410bc976: movabs rax, 0x58887002f93fc913`
> LOAD 64-bit constant 0x58887002f93fc913 into rax

`[ 20] 0x1410bc980: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 21] 0x1410bc982: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 22] 0x1410bc985: seta dl`
> SET FLAG BYTE — dl

`[ 23] 0x1410bc988: mov r8, rdx`
> MOV — r8, rdx

`[ 24] 0x1410bc98b: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[ 25] 0x1410bc98f: mov rdi, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rdi (dispatcher base — adds base to compute next-handler address)

`[ 26] 0x1410bc997: mov qword ptr [rbp - 0x50], rdi`
> MOV — qword ptr [rbp - 0x50], rdi

`[ 27] 0x1410bc99b: movabs rax, 0x4298474b22a8057f`
> LOAD 64-bit constant 0x4298474b22a8057f into rax

`[ 28] 0x1410bc9a5: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 29] 0x1410bc9a7: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 30] 0x1410bc9aa: seta dl`
> SET FLAG BYTE — dl

`[ 31] 0x1410bc9ad: mov qword ptr [rbp - 0x18], rdx`
> MOV — qword ptr [rbp - 0x18], rdx

`[ 32] 0x1410bc9b1: movabs rax, 0x4298474b22a80580`
> LOAD 64-bit constant 0x4298474b22a80580 into rax

`[ 33] 0x1410bc9bb: xor r13d, r13d`
> XOR MIX — r13d, r13d (hash avalanche step)

`[ 34] 0x1410bc9be: cmp rcx, rax`
> COMPARE — rcx, rax (condition flag setup)

`[ 35] 0x1410bc9c1: mov rdx, rcx`
> MOV — rdx, rcx

`[ 36] 0x1410bc9c4: setb r13b`
> SET FLAG BYTE — r13b

`[ 37] 0x1410bc9c8: mov qword ptr [rbp - 0xb8], r13`
> MOV — qword ptr [rbp - 0xb8], r13

`[ 38] 0x1410bc9cf: or r13, r8`
> BITWISE OR — r13, r8

`[ 39] 0x1410bc9d2: mov r8, r13`
> MOV — r8, r13

`[ 40] 0x1410bc9d5: mov qword ptr [rbp - 0x20], r13`
> MOV — qword ptr [rbp - 0x20], r13

`[ 41] 0x1410bc9d9: lea r13, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — r13, [rbp - 0xc0]

`[ 42] 0x1410bc9e0: mov r10, r13`
> MOV — r10, r13

`[ 43] 0x1410bc9e3: sub r10, rdi`
> SUBTRACT — r10, rdi

`[ 44] 0x1410bc9e6: mov rax, r10`
> MOV — rax, r10

`[ 45] 0x1410bc9e9: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 46] 0x1410bc9ec: movabs rcx, 0x33a4743b8c7be71`
> LOAD 64-bit constant 0x33a4743b8c7be71 into rcx

`[ 47] 0x1410bc9f6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 48] 0x1410bc9f9: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash mixing step; produces avalanche)

`[ 49] 0x1410bc9fd: add rsi, rdi`
> ARITHMETIC ADD — rsi, rdi (accumulator update)

`[ 50] 0x1410bca00: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)


## Chain 180: `0x1403c2a8e` (seed=0xdc2d2c4a760d706c)

`[  1] 0x14136ce03: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14136ce07: movabs rcx, 0xbf1edb3ad9408bcb`
> LOAD 64-bit constant 0xbf1edb3ad9408bcb into rcx (K1 — VIP advancement constant)

`[  3] 0x14136ce11: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14136ce14: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14136ce18: movabs rdx, 0xcaeaf4e3b76c29f5`
> LOAD 64-bit constant 0xcaeaf4e3b76c29f5 into rdx (K2 — operand mixing constant)

`[  6] 0x14136ce22: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14136ce2a: movabs rdx, 0xff08ab45bbd8e2ed`
> LOAD 64-bit constant 0xff08ab45bbd8e2ed into rdx (K2 — operand mixing constant)

`[  8] 0x14136ce34: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[  9] 0x14136ce3c: movabs rdx, 0xaccb65303e7fd01b`
> LOAD 64-bit constant 0xaccb65303e7fd01b into rdx (K2 — operand mixing constant)

`[ 10] 0x14136ce46: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 11] 0x14136ce49: mov qword ptr [r12 + 0x1a8], rdx`
> STORE rdx to VM context[0x1a8]

`[ 12] 0x14136ce51: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 13] 0x14136ce59: movabs rax, 0x64b3f87ab0fb54d6`
> LOAD 64-bit constant 0x64b3f87ab0fb54d6 into rax (K3 — next-handler jump delta)

`[ 14] 0x14136ce63: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 15] 0x14136ce66: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x64b3f87ab0fb54d6 (handler transition)

`[ 16] 0x140498ed0: jmp 0x142b18dd1`
> JMP — 0x142b18dd1

`[ 17] 0x142b18dd1: push rbp`
> PUSH to stack — rbp

`[ 18] 0x142b18dd2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 19] 0x142b18dd5: sub rsp, 0xc8`
> SUBTRACT — rsp, 0xc8

`[ 20] 0x142b18ddc: mov r9, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r9

`[ 21] 0x142b18de4: mov rdi, qword ptr [r12 + 0x120]`
> LOAD VM context[0x120] into rdi

`[ 22] 0x142b18dec: mov r11, qword ptr [r12 + 0x1a8]`
> LOAD VM context[0x1a8] into r11

`[ 23] 0x142b18df4: movabs r10, 0x90e4bbd46c4d671f`
> LOAD 64-bit constant 0x90e4bbd46c4d671f into r10

`[ 24] 0x142b18dfe: xor r10, r11`
> XOR MIX — r10, r11 (hash avalanche step)

`[ 25] 0x142b18e01: lea rax, [rbp - 0xc8]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0xc8]

`[ 26] 0x142b18e08: mov rcx, rax`
> MOV — rcx, rax

`[ 27] 0x142b18e0b: sub rcx, rdi`
> SUBTRACT — rcx, rdi

`[ 28] 0x142b18e0e: mov qword ptr [rbp - 0xc0], rdi`
> MOV — qword ptr [rbp - 0xc0], rdi

`[ 29] 0x142b18e15: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 30] 0x142b18e18: movabs rdx, 0x181c2aaed8c02600`
> LOAD 64-bit constant 0x181c2aaed8c02600 into rdx

`[ 31] 0x142b18e22: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 32] 0x142b18e25: movabs rcx, 0xd0b69c2b158226c5`
> LOAD 64-bit constant 0xd0b69c2b158226c5 into rcx

`[ 33] 0x142b18e2f: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 34] 0x142b18e31: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 35] 0x142b18e34: seta sil`
> SET FLAG BYTE — sil

`[ 36] 0x142b18e38: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 37] 0x142b18e3c: movabs rcx, 0x860ed38bb4826d4b`
> LOAD 64-bit constant 0x860ed38bb4826d4b into rcx

`[ 38] 0x142b18e46: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 39] 0x142b18e49: seta r14b`
> SET FLAG BYTE — r14b

`[ 40] 0x142b18e4d: movabs rcx, 0x860ed38bb4826d4c`
> LOAD 64-bit constant 0x860ed38bb4826d4c into rcx

`[ 41] 0x142b18e57: cmp r11, rcx`
> COMPARE — r11, rcx (condition flag setup)

`[ 42] 0x142b18e5a: setb cl`
> SET FLAG BYTE — cl

`[ 43] 0x142b18e5d: mov byte ptr [rbp - 1], cl`
> MOV — byte ptr [rbp - 1], cl

`[ 44] 0x142b18e60: or cl, sil`
> BITWISE OR — cl, sil

`[ 45] 0x142b18e63: movzx ecx, cl`
> MOVZX — ecx, cl

`[ 46] 0x142b18e66: imul rdx, rcx`
> MULTIPLY — rdx, rcx (hash mixing step; produces avalanche)

`[ 47] 0x142b18e6a: add r10, rdi`
> ARITHMETIC ADD — r10, rdi (accumulator update)

`[ 48] 0x142b18e6d: movabs rsi, 0x85b05e8912c15fd`
> LOAD 64-bit constant 0x85b05e8912c15fd into rsi

`[ 49] 0x142b18e77: xor rsi, r11`
> XOR MIX — rsi, r11 (hash avalanche step)

`[ 50] 0x142b18e7a: add rsi, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rsi, qword ptr [r12 + 0xa8] (accumulator update)


## Chain 181: `0x14045604b` (seed=0x135934db8d98b607)

`[  1] 0x141db5bd9: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141db5bdd: movabs rcx, 0x7f9974ecacd6b26d`
> LOAD 64-bit constant 0x7f9974ecacd6b26d into rcx (K1 — VIP advancement constant)

`[  3] 0x141db5be7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141db5bea: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141db5bee: movabs rdx, 0x1e38fb641ed661c2`
> LOAD 64-bit constant 0x1e38fb641ed661c2 into rdx (K2 — operand mixing constant)

`[  6] 0x141db5bf8: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141db5bfb: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141db5c03: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141db5c0b: movabs rax, 0x6d0d5637c5ceecbc`
> LOAD 64-bit constant 0x6d0d5637c5ceecbc into rax (K3 — next-handler jump delta)

`[ 10] 0x141db5c15: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141db5c18: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x6d0d5637c5ceecbc (handler transition)

`[ 12] 0x1403e92f3: jmp 0x1410c19c6`
> JMP — 0x1410c19c6

`[ 13] 0x1410c19c6: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1410c19c7: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1410c19ca: sub rsp, 0xb0`
> SUBTRACT — rsp, 0xb0

`[ 16] 0x1410c19d1: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403e92f3)

`[ 17] 0x1410c19d5: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 18] 0x1410c19d9: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1410c19de: mov qword ptr [rbp - 0x30], rax`
> MOV — qword ptr [rbp - 0x30], rax

`[ 20] 0x1410c19e2: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1410c19e7: mov qword ptr [rbp - 0x98], rax`
> MOV — qword ptr [rbp - 0x98], rax

`[ 22] 0x1410c19ee: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 23] 0x1410c19f6: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[ 24] 0x1410c19fa: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 25] 0x1410c1a02: mov r14, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r14 (dispatcher base — adds base to compute next-handler address)

`[ 26] 0x1410c1a0a: mov qword ptr [rbp - 0x80], r12`
> MOV — qword ptr [rbp - 0x80], r12

`[ 27] 0x1410c1a0e: mov r9, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r9

`[ 28] 0x1410c1a16: movabs rax, 0xec4979ac29b1ea19`
> LOAD 64-bit constant 0xec4979ac29b1ea19 into rax

`[ 29] 0x1410c1a20: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 30] 0x1410c1a22: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 31] 0x1410c1a25: seta dl`
> SET FLAG BYTE — dl

`[ 32] 0x1410c1a28: mov r10, rdx`
> MOV — r10, rdx

`[ 33] 0x1410c1a2b: lea rdx, [rbp - 0xb0]`
> COMPUTE EFFECTIVE ADDRESS — rdx, [rbp - 0xb0]

`[ 34] 0x1410c1a32: mov rax, rcx`
> MOV — rax, rcx

`[ 35] 0x1410c1a35: mov rbx, rcx`
> MOV — rbx, rcx

`[ 36] 0x1410c1a38: sub rax, rdx`
> SUBTRACT — rax, rdx

`[ 37] 0x1410c1a3b: movabs rcx, 0x3852d962fc596f28`
> LOAD 64-bit constant 0x3852d962fc596f28 into rcx

`[ 38] 0x1410c1a45: xor rcx, r9`
> XOR MIX — rcx, r9 (hash avalanche step)

`[ 39] 0x1410c1a48: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 40] 0x1410c1a4b: movabs rdi, 0x3feabbfdcd0e476f`
> LOAD 64-bit constant 0x3feabbfdcd0e476f into rdi

`[ 41] 0x1410c1a55: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 42] 0x1410c1a58: imul rdi, r10`
> MULTIPLY — rdi, r10 (hash mixing step; produces avalanche)

`[ 43] 0x1410c1a5c: mov ecx, r9d`
> MOV — ecx, r9d

`[ 44] 0x1410c1a5f: xor ecx, 0xb6cfd93f`
> XOR MIX — ecx, 0xb6cfd93f (hash avalanche step)

`[ 45] 0x1410c1a65: add ecx, 0x8798f156`
> ARITHMETIC ADD — ecx, 0x8798f156 (accumulator update)

`[ 46] 0x1410c1a6b: mov r15, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r15

`[ 47] 0x1410c1a73: mov rsi, qword ptr [r12 + 0x100]`
> LOAD VM context[0x100] into rsi

`[ 48] 0x1410c1a7b: mov r8, qword ptr [r12 + 0x108]`
> LOAD VM context[0x108] into r8

`[ 49] 0x1410c1a83: mov qword ptr [rbp - 0x88], r8`
> MOV — qword ptr [rbp - 0x88], r8

`[ 50] 0x1410c1a8a: mov r8, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into r8


## Chain 182: `0x1403b8dda` (seed=0xdcc557e1fc9e3b0a)

`[  1] 0x142a54376: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x142a5437a: movabs rcx, 0xac4291fdc4ae5a51`
> LOAD 64-bit constant 0xac4291fdc4ae5a51 into rcx (K1 — VIP advancement constant)

`[  3] 0x142a54384: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x142a54387: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x142a5438b: movabs rdx, 0x8e77cd9a89162b6b`
> LOAD 64-bit constant 0x8e77cd9a89162b6b into rdx (K2 — operand mixing constant)

`[  6] 0x142a54395: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x142a54398: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x142a543a0: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x142a543a8: movabs rax, 0x76f816203ef3f1eb`
> LOAD 64-bit constant 0x76f816203ef3f1eb into rax (K3 — next-handler jump delta)

`[ 10] 0x142a543b2: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x142a543b5: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x76f816203ef3f1eb (handler transition)

`[ 12] 0x14040c509: jmp 0x14158bac1`
> JMP — 0x14158bac1

`[ 13] 0x14158bac1: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14158bac2: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14158bac5: sub rsp, 0xd0`
> SUBTRACT — rsp, 0xd0

`[ 16] 0x14158bacc: mov rbx, r12`
> MOV — rbx, r12

`[ 17] 0x14158bacf: mov rdx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdx

`[ 18] 0x14158bad7: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 19] 0x14158badf: movabs rax, 0x6350851172c8a87c`
> LOAD 64-bit constant 0x6350851172c8a87c into rax

`[ 20] 0x14158bae9: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 21] 0x14158baeb: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 22] 0x14158baee: setb cl`
> SET FLAG BYTE — cl

`[ 23] 0x14158baf1: mov qword ptr [rbp - 0x18], rcx`
> MOV — qword ptr [rbp - 0x18], rcx

`[ 24] 0x14158baf5: movabs rax, 0x6350851172c8a87b`
> LOAD 64-bit constant 0x6350851172c8a87b into rax

`[ 25] 0x14158baff: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 26] 0x14158bb01: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 27] 0x14158bb04: seta cl`
> SET FLAG BYTE — cl

`[ 28] 0x14158bb07: mov rax, rcx`
> MOV — rax, rcx

`[ 29] 0x14158bb0a: mov qword ptr [rbp - 0x20], rcx`
> MOV — qword ptr [rbp - 0x20], rcx

`[ 30] 0x14158bb0e: movabs rcx, 0x7d8df21c776fb834`
> LOAD 64-bit constant 0x7d8df21c776fb834 into rcx

`[ 31] 0x14158bb18: xor rcx, r15`
> XOR MIX — rcx, r15 (hash avalanche step)

`[ 32] 0x14158bb1b: lea r11, [rbp - 0xd0]`
> COMPUTE EFFECTIVE ADDRESS — r11, [rbp - 0xd0]

`[ 33] 0x14158bb22: mov rsi, rdx`
> MOV — rsi, rdx

`[ 34] 0x14158bb25: mov rdi, rdx`
> MOV — rdi, rdx

`[ 35] 0x14158bb28: mov qword ptr [rbp - 0xc8], rdx`
> MOV — qword ptr [rbp - 0xc8], rdx

`[ 36] 0x14158bb2f: sub rsi, r11`
> SUBTRACT — rsi, r11

`[ 37] 0x14158bb32: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 38] 0x14158bb35: movabs rdx, 0xe94f289f0d2421c7`
> LOAD 64-bit constant 0xe94f289f0d2421c7 into rdx

`[ 39] 0x14158bb3f: add rdx, rsi`
> ARITHMETIC ADD — rdx, rsi (accumulator update)

`[ 40] 0x14158bb42: imul rdx, rax`
> MULTIPLY — rdx, rax (hash mixing step; produces avalanche)

`[ 41] 0x14158bb46: movabs rcx, 0x865c49dd04d87775`
> LOAD 64-bit constant 0x865c49dd04d87775 into rcx

`[ 42] 0x14158bb50: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 43] 0x14158bb52: cmp r15, rcx`
> COMPARE — r15, rcx (condition flag setup)

`[ 44] 0x14158bb55: seta al`
> SET FLAG BYTE — al

`[ 45] 0x14158bb58: mov qword ptr [rbp - 8], rax`
> MOV — qword ptr [rbp - 8], rax

`[ 46] 0x14158bb5c: movabs rcx, 0x7d425c07a98296fc`
> LOAD 64-bit constant 0x7d425c07a98296fc into rcx

`[ 47] 0x14158bb66: lea rax, [rcx + 1]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rcx + 1]

`[ 48] 0x14158bb6a: imul rax, rdi`
> MULTIPLY — rax, rdi (hash mixing step; produces avalanche)

`[ 49] 0x14158bb6e: mov esi, 0x3ffffff`
> MOV — esi, 0x3ffffff

`[ 50] 0x14158bb73: mov edi, eax`
> MOV — edi, eax


## Chain 183: `0x14049f8fc` (seed=0xc40ba1378afe0046)

`[  1] 0x1413e20d6: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1413e20da: movabs rcx, 0x992012b958be1e2f`
> LOAD 64-bit constant 0x992012b958be1e2f into rcx (K1 — VIP advancement constant)

`[  3] 0x1413e20e4: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1413e20e7: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1413e20eb: movabs rdx, 0x130c75d322a47541`
> LOAD 64-bit constant 0x130c75d322a47541 into rdx (K2 — operand mixing constant)

`[  6] 0x1413e20f5: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1413e20fd: movabs rdx, 0x525192ac789c8beb`
> LOAD 64-bit constant 0x525192ac789c8beb into rdx (K2 — operand mixing constant)

`[  8] 0x1413e2107: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1413e210a: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1413e2112: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1413e211a: movabs rax, 0xa2d44c0f1c837655`
> LOAD 64-bit constant 0xa2d44c0f1c837655 into rax (K3 — next-handler jump delta)

`[ 12] 0x1413e2124: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1413e2127: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa2d44c0f1c837655 (handler transition)

`[ 14] 0x1403fd28d: jmp 0x1413749e6`
> JMP — 0x1413749e6

`[ 15] 0x1413749e6: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1413749e7: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1413749ea: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 18] 0x1413749f1: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403fd28d)

`[ 19] 0x1413749f5: mov qword ptr [rbp - 0x48], rax`
> MOV — qword ptr [rbp - 0x48], rax

`[ 20] 0x1413749f9: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 21] 0x1413749fe: mov qword ptr [rbp - 0x30], rax`
> MOV — qword ptr [rbp - 0x30], rax

`[ 22] 0x141374a02: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 23] 0x141374a07: mov qword ptr [rbp - 0x88], rax`
> MOV — qword ptr [rbp - 0x88], rax

`[ 24] 0x141374a0e: mov rbx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rbx

`[ 25] 0x141374a16: mov r14, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r14

`[ 26] 0x141374a1e: movabs rcx, 0xde8414e18f7d64a0`
> LOAD 64-bit constant 0xde8414e18f7d64a0 into rcx

`[ 27] 0x141374a28: xor rcx, r14`
> XOR MIX — rcx, r14 (hash avalanche step)

`[ 28] 0x141374a2b: movabs rax, 0x3595fb82d9f92a6c`
> LOAD 64-bit constant 0x3595fb82d9f92a6c into rax

`[ 29] 0x141374a35: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 30] 0x141374a38: setb byte ptr [rbp - 4]`
> SET FLAG BYTE — byte ptr [rbp - 4]

`[ 31] 0x141374a3c: movabs rax, 0x3595fb82d9f92a6b`
> LOAD 64-bit constant 0x3595fb82d9f92a6b into rax

`[ 32] 0x141374a46: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 33] 0x141374a48: cmp r14, rax`
> COMPARE — r14, rax (condition flag setup)

`[ 34] 0x141374a4b: seta dil`
> SET FLAG BYTE — dil

`[ 35] 0x141374a4f: lea r9, [rbp - 0xc0]`
> COMPUTE EFFECTIVE ADDRESS — r9, [rbp - 0xc0]

`[ 36] 0x141374a56: mov rdx, r9`
> MOV — rdx, r9

`[ 37] 0x141374a59: sub rdx, rbx`
> SUBTRACT — rdx, rbx

`[ 38] 0x141374a5c: mov rax, rdx`
> MOV — rax, rdx

`[ 39] 0x141374a5f: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 40] 0x141374a62: movabs rsi, 0xc8d927058ce7e861`
> LOAD 64-bit constant 0xc8d927058ce7e861 into rsi

`[ 41] 0x141374a6c: add rsi, rax`
> ARITHMETIC ADD — rsi, rax (accumulator update)

`[ 42] 0x141374a6f: mov rax, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into rax

`[ 43] 0x141374a74: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash mixing step; produces avalanche)

`[ 44] 0x141374a78: add rcx, rbx`
> ARITHMETIC ADD — rcx, rbx (accumulator update)

`[ 45] 0x141374a7b: mov qword ptr [rbp - 0x70], rbx`
> MOV — qword ptr [rbp - 0x70], rbx

`[ 46] 0x141374a7f: add rcx, rsi`
> ARITHMETIC ADD — rcx, rsi (accumulator update)

`[ 47] 0x141374a82: mov rsi, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rsi

`[ 48] 0x141374a87: mov qword ptr [rbp - 0x40], rsi`
> MOV — qword ptr [rbp - 0x40], rsi

`[ 49] 0x141374a8b: mov rsi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rsi

`[ 50] 0x141374a93: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)


## Chain 184: `0x140399ce1` (seed=0x21502b53b42528f4)

`[  1] 0x1417f5ad7: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1417f5adb: movabs rcx, 0x384ac48cce4e1d87`
> LOAD 64-bit constant 0x384ac48cce4e1d87 into rcx (K1 — VIP advancement constant)

`[  3] 0x1417f5ae5: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1417f5ae8: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1417f5aec: movabs rdx, 0x9862802fc6624f5f`
> LOAD 64-bit constant 0x9862802fc6624f5f into rdx (K2 — operand mixing constant)

`[  6] 0x1417f5af6: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1417f5af9: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1417f5b01: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1417f5b09: movabs rax, 0xa665101f7dceaba2`
> LOAD 64-bit constant 0xa665101f7dceaba2 into rax (K3 — next-handler jump delta)

`[ 10] 0x1417f5b13: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1417f5b16: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa665101f7dceaba2 (handler transition)

`[ 12] 0x140422fe0: jmp 0x14190eb26`
> JMP — 0x14190eb26

`[ 13] 0x14190eb26: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14190eb27: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14190eb2a: sub rsp, 0x100`
> SUBTRACT — rsp, 0x100

`[ 16] 0x14190eb31: mov rbx, r12`
> MOV — rbx, r12

`[ 17] 0x14190eb34: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 18] 0x14190eb3c: mov r15, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r15

`[ 19] 0x14190eb44: movabs rdx, 0xeb119e69212acec4`
> LOAD 64-bit constant 0xeb119e69212acec4 into rdx

`[ 20] 0x14190eb4e: xor rdx, r15`
> XOR MIX — rdx, r15 (hash avalanche step)

`[ 21] 0x14190eb51: movabs rax, 0x6468d1a2ecc9107a`
> LOAD 64-bit constant 0x6468d1a2ecc9107a into rax

`[ 22] 0x14190eb5b: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 23] 0x14190eb5d: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 24] 0x14190eb60: setb sil`
> SET FLAG BYTE — sil

`[ 25] 0x14190eb64: mov qword ptr [rbp - 0xf8], rsi`
> MOV — qword ptr [rbp - 0xf8], rsi

`[ 26] 0x14190eb6b: movabs rsi, 0x6468d1a2ecc91079`
> LOAD 64-bit constant 0x6468d1a2ecc91079 into rsi

`[ 27] 0x14190eb75: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 28] 0x14190eb78: cmp r15, rsi`
> COMPARE — r15, rsi (condition flag setup)

`[ 29] 0x14190eb7b: seta r11b`
> SET FLAG BYTE — r11b

`[ 30] 0x14190eb7f: movabs rsi, 0xcf78768bc5ef0cb6`
> LOAD 64-bit constant 0xcf78768bc5ef0cb6 into rsi

`[ 31] 0x14190eb89: xor rsi, r15`
> XOR MIX — rsi, r15 (hash avalanche step)

`[ 32] 0x14190eb8c: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 33] 0x14190eb8f: movabs r13, 0xe39e0c97527c113c`
> LOAD 64-bit constant 0xe39e0c97527c113c into r13

`[ 34] 0x14190eb99: add r13, rsi`
> ARITHMETIC ADD — r13, rsi (accumulator update)

`[ 35] 0x14190eb9c: imul r13, r11`
> MULTIPLY — r13, r11 (hash mixing step; produces avalanche)

`[ 36] 0x14190eba0: movabs rsi, 0xb6d1f497e9f78cc4`
> LOAD 64-bit constant 0xb6d1f497e9f78cc4 into rsi

`[ 37] 0x14190ebaa: xor edi, edi`
> XOR MIX — edi, edi (hash avalanche step)

`[ 38] 0x14190ebac: cmp r15, rsi`
> COMPARE — r15, rsi (condition flag setup)

`[ 39] 0x14190ebaf: setb dil`
> SET FLAG BYTE — dil

`[ 40] 0x14190ebb3: mov r9, rdi`
> MOV — r9, rdi

`[ 41] 0x14190ebb6: mov qword ptr [rbp - 0xe8], rdi`
> MOV — qword ptr [rbp - 0xe8], rdi

`[ 42] 0x14190ebbd: movabs rsi, 0xb6d1f497e9f78cc3`
> LOAD 64-bit constant 0xb6d1f497e9f78cc3 into rsi

`[ 43] 0x14190ebc7: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 44] 0x14190ebc9: cmp r15, rsi`
> COMPARE — r15, rsi (condition flag setup)

`[ 45] 0x14190ebcc: seta al`
> SET FLAG BYTE — al

`[ 46] 0x14190ebcf: mov qword ptr [rbp - 8], rax`
> MOV — qword ptr [rbp - 8], rax

`[ 47] 0x14190ebd3: movabs rsi, 0x2b7afe1710006ad0`
> LOAD 64-bit constant 0x2b7afe1710006ad0 into rsi

`[ 48] 0x14190ebdd: xor rsi, r15`
> XOR MIX — rsi, r15 (hash avalanche step)

`[ 49] 0x14190ebe0: add r13, rdx`
> ARITHMETIC ADD — r13, rdx (accumulator update)

`[ 50] 0x14190ebe3: sub rsi, r13`
> SUBTRACT — rsi, r13


## Chain 185: `0x1403e1591` (seed=0x7b5348a45cbe1830)

`[  1] 0x1401abd8d: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401abd91: movabs rcx, 0x34302c5238202386`
> LOAD 64-bit constant 0x34302c5238202386 into rcx (K1 — VIP advancement constant)

`[  3] 0x1401abd9b: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401abd9e: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401abda2: movabs rdx, 0x4d8d6add26568e97`
> LOAD 64-bit constant 0x4d8d6add26568e97 into rdx (K2 — operand mixing constant)

`[  6] 0x1401abdac: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1401abdaf: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1401abdb7: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1401abdbf: movabs rax, 0x507c8b096b6700c7`
> LOAD 64-bit constant 0x507c8b096b6700c7 into rax (K3 — next-handler jump delta)

`[ 10] 0x1401abdc9: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1401abdcc: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x507c8b096b6700c7 (handler transition)

`[ 12] 0x140457a40: jmp 0x14219de69`
> JMP — 0x14219de69

`[ 13] 0x14219de69: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14219de6a: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14219de6d: sub rsp, 0x110`
> SUBTRACT — rsp, 0x110

`[ 16] 0x14219de74: mov rdi, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rdi

`[ 17] 0x14219de7c: mov qword ptr [rbp - 0xf0], rdi`
> MOV — qword ptr [rbp - 0xf0], rdi

`[ 18] 0x14219de83: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 19] 0x14219de8b: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 20] 0x14219de8f: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 21] 0x14219de97: movabs rdx, 0xa4c3c473f25fac05`
> LOAD 64-bit constant 0xa4c3c473f25fac05 into rdx

`[ 22] 0x14219dea1: xor rdx, r13`
> XOR MIX — rdx, r13 (hash avalanche step)

`[ 23] 0x14219dea4: movabs rcx, 0x8f6d57263a40a59b`
> LOAD 64-bit constant 0x8f6d57263a40a59b into rcx

`[ 24] 0x14219deae: xor rcx, r13`
> XOR MIX — rcx, r13 (hash avalanche step)

`[ 25] 0x14219deb1: movabs rsi, 0xf13fabab382f8416`
> LOAD 64-bit constant 0xf13fabab382f8416 into rsi

`[ 26] 0x14219debb: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 27] 0x14219debe: movabs rcx, 0x94e746aca9d80647`
> LOAD 64-bit constant 0x94e746aca9d80647 into rcx

`[ 28] 0x14219dec8: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 29] 0x14219decc: mov qword ptr [rbp - 0xf8], rcx`
> MOV — qword ptr [rbp - 0xf8], rcx

`[ 30] 0x14219ded3: movzx edi, cl`
> MOVZX — edi, cl

`[ 31] 0x14219ded6: mov qword ptr [rbp - 0x108], rdi`
> MOV — qword ptr [rbp - 0x108], rdi

`[ 32] 0x14219dedd: mov rcx, rsi`
> MOV — rcx, rsi

`[ 33] 0x14219dee0: imul rcx, rdi`
> MULTIPLY — rcx, rdi (hash mixing step; produces avalanche)

`[ 34] 0x14219dee4: movabs rdi, 0x88abb899630c4aff`
> LOAD 64-bit constant 0x88abb899630c4aff into rdi

`[ 35] 0x14219deee: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 36] 0x14219def1: cmp r13, rdi`
> COMPARE — r13, rdi (condition flag setup)

`[ 37] 0x14219def4: seta r9b`
> SET FLAG BYTE — r9b

`[ 38] 0x14219def8: mov r10, r9`
> MOV — r10, r9

`[ 39] 0x14219defb: mov qword ptr [rbp - 0x18], r9`
> MOV — qword ptr [rbp - 0x18], r9

`[ 40] 0x14219deff: movabs rdi, 0x3f8780810b0477b9`
> LOAD 64-bit constant 0x3f8780810b0477b9 into rdi

`[ 41] 0x14219df09: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 42] 0x14219df0c: cmp r13, rdi`
> COMPARE — r13, rdi (condition flag setup)

`[ 43] 0x14219df0f: seta r9b`
> SET FLAG BYTE — r9b

`[ 44] 0x14219df13: mov r14, r9`
> MOV — r14, r9

`[ 45] 0x14219df16: mov qword ptr [rbp - 0x20], r9`
> MOV — qword ptr [rbp - 0x20], r9

`[ 46] 0x14219df1a: movabs rdi, 0x3f8780810b0477ba`
> LOAD 64-bit constant 0x3f8780810b0477ba into rdi

`[ 47] 0x14219df24: cmp r13, rdi`
> COMPARE — r13, rdi (condition flag setup)

`[ 48] 0x14219df27: setb r8b`
> SET FLAG BYTE — r8b

`[ 49] 0x14219df2b: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 50] 0x14219df2e: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)


## Chain 186: `0x14046583a` (seed=0xe30d200ee895e356)

`[  1] 0x1428f564e: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1428f5652: movabs rcx, 0xcd2b1992f9f4dae3`
> LOAD 64-bit constant 0xcd2b1992f9f4dae3 into rcx (K1 — VIP advancement constant)

`[  3] 0x1428f565c: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1428f565f: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1428f5663: movabs rdx, 0x52dc8057cc0c8fa5`
> LOAD 64-bit constant 0x52dc8057cc0c8fa5 into rdx (K2 — operand mixing constant)

`[  6] 0x1428f566d: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1428f5675: movabs rdx, 0xbe9253a1411294c1`
> LOAD 64-bit constant 0xbe9253a1411294c1 into rdx (K2 — operand mixing constant)

`[  8] 0x1428f567f: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1428f5682: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1428f568a: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1428f5692: movabs rax, 0x4fc7c65e1db96dc8`
> LOAD 64-bit constant 0x4fc7c65e1db96dc8 into rax (K3 — next-handler jump delta)

`[ 12] 0x1428f569c: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1428f569f: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x4fc7c65e1db96dc8 (handler transition)

`[ 14] 0x1404469c4: jmp 0x141ed1c1b`
> JMP — 0x141ed1c1b

`[ 15] 0x141ed1c1b: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141ed1c1c: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141ed1c1f: sub rsp, 0xe8`
> SUBTRACT — rsp, 0xe8

`[ 18] 0x141ed1c26: mov rcx, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into rcx (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x141ed1c2e: mov r8, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into r8

`[ 20] 0x141ed1c36: mov r9, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r9

`[ 21] 0x141ed1c3e: movabs r15, 0xb9df7631ced2a22f`
> LOAD 64-bit constant 0xb9df7631ced2a22f into r15

`[ 22] 0x141ed1c48: xor r15, r9`
> XOR MIX — r15, r9 (hash avalanche step)

`[ 23] 0x141ed1c4b: movabs rax, 0xb2e5cb35bd00be23`
> LOAD 64-bit constant 0xb2e5cb35bd00be23 into rax

`[ 24] 0x141ed1c55: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 25] 0x141ed1c58: seta bl`
> SET FLAG BYTE — bl

`[ 26] 0x141ed1c5b: mov byte ptr [rbp - 0x10], bl`
> MOV — byte ptr [rbp - 0x10], bl

`[ 27] 0x141ed1c5e: movabs rax, 0x983468c5616725f5`
> LOAD 64-bit constant 0x983468c5616725f5 into rax

`[ 28] 0x141ed1c68: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 29] 0x141ed1c6a: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 30] 0x141ed1c6d: seta dl`
> SET FLAG BYTE — dl

`[ 31] 0x141ed1c70: mov qword ptr [rbp - 0x38], rdx`
> MOV — qword ptr [rbp - 0x38], rdx

`[ 32] 0x141ed1c74: movabs rax, 0x983468c5616725f6`
> LOAD 64-bit constant 0x983468c5616725f6 into rax

`[ 33] 0x141ed1c7e: xor edx, edx`
> XOR MIX — edx, edx (hash avalanche step)

`[ 34] 0x141ed1c80: cmp r9, rax`
> COMPARE — r9, rax (condition flag setup)

`[ 35] 0x141ed1c83: mov qword ptr [rbp - 8], r9`
> MOV — qword ptr [rbp - 8], r9

`[ 36] 0x141ed1c87: setb dl`
> SET FLAG BYTE — dl

`[ 37] 0x141ed1c8a: mov qword ptr [rbp - 0x50], rdx`
> MOV — qword ptr [rbp - 0x50], rdx

`[ 38] 0x141ed1c8e: mov eax, edx`
> MOV — eax, edx

`[ 39] 0x141ed1c90: or al, bl`
> BITWISE OR — al, bl

`[ 40] 0x141ed1c92: movzx eax, al`
> MOVZX — eax, al

`[ 41] 0x141ed1c95: lea rsi, [rbp - 0xe8]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0xe8]

`[ 42] 0x141ed1c9c: mov rdx, rsi`
> MOV — rdx, rsi

`[ 43] 0x141ed1c9f: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 44] 0x141ed1ca2: sub rdx, r15`
> SUBTRACT — rdx, r15

`[ 45] 0x141ed1ca5: movabs rdi, 0x18400581e7488667`
> LOAD 64-bit constant 0x18400581e7488667 into rdi

`[ 46] 0x141ed1caf: add rdi, rdx`
> ARITHMETIC ADD — rdi, rdx (accumulator update)

`[ 47] 0x141ed1cb2: imul rdi, rax`
> MULTIPLY — rdi, rax (hash mixing step; produces avalanche)

`[ 48] 0x141ed1cb6: add r15, rcx`
> ARITHMETIC ADD — r15, rcx (accumulator update)

`[ 49] 0x141ed1cb9: mov rdx, rcx`
> MOV — rdx, rcx

`[ 50] 0x141ed1cbc: mov qword ptr [rbp - 0x40], rcx`
> MOV — qword ptr [rbp - 0x40], rcx


## Chain 187: `0x1403d5c4c` (seed=0x2f073c1ed18fdc0c)

`[  1] 0x14221eca0: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14221eca4: movabs rcx, 0x32036d147eac3e07`
> LOAD 64-bit constant 0x32036d147eac3e07 into rcx (K1 — VIP advancement constant)

`[  3] 0x14221ecae: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14221ecb1: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14221ecb5: movabs rdx, 0xf75d580b8a9c2ab3`
> LOAD 64-bit constant 0xf75d580b8a9c2ab3 into rdx (K2 — operand mixing constant)

`[  6] 0x14221ecbf: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14221ecc2: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14221ecca: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14221ecd2: movabs rax, 0x9ef556ccb0029efe`
> LOAD 64-bit constant 0x9ef556ccb0029efe into rax (K3 — next-handler jump delta)

`[ 10] 0x14221ecdc: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14221ecdf: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9ef556ccb0029efe (handler transition)

`[ 12] 0x1403ef6d4: jmp 0x14118b1f2`
> JMP — 0x14118b1f2

`[ 13] 0x14118b1f2: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14118b1f3: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14118b1f6: sub rsp, 0xf8`
> SUBTRACT — rsp, 0xf8

`[ 16] 0x14118b1fd: mov r13, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r13

`[ 17] 0x14118b202: mov rdi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdi

`[ 18] 0x14118b20a: mov qword ptr [rbp - 0x18], rdi`
> MOV — qword ptr [rbp - 0x18], rdi

`[ 19] 0x14118b20e: mov rsi, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rsi

`[ 20] 0x14118b216: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 21] 0x14118b21e: movabs rax, 0x4e713dbc546d8134`
> LOAD 64-bit constant 0x4e713dbc546d8134 into rax

`[ 22] 0x14118b228: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 23] 0x14118b22a: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 24] 0x14118b22d: setb cl`
> SET FLAG BYTE — cl

`[ 25] 0x14118b230: mov qword ptr [rbp - 0xf0], rcx`
> MOV — qword ptr [rbp - 0xf0], rcx

`[ 26] 0x14118b237: movabs rax, 0x4e713dbc546d8133`
> LOAD 64-bit constant 0x4e713dbc546d8133 into rax

`[ 27] 0x14118b241: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 28] 0x14118b243: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 29] 0x14118b246: seta cl`
> SET FLAG BYTE — cl

`[ 30] 0x14118b249: mov r10, rcx`
> MOV — r10, rcx

`[ 31] 0x14118b24c: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 32] 0x14118b250: movabs rax, 0xf51023ee07085298`
> LOAD 64-bit constant 0xf51023ee07085298 into rax

`[ 33] 0x14118b25a: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 34] 0x14118b25d: mov rcx, rdi`
> MOV — rcx, rdi

`[ 35] 0x14118b260: sub rcx, r13`
> SUBTRACT — rcx, r13

`[ 36] 0x14118b263: mov qword ptr [rbp - 0x48], r13`
> MOV — qword ptr [rbp - 0x48], r13

`[ 37] 0x14118b267: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 38] 0x14118b26a: movabs r9, 0x770c4e046eb19727`
> LOAD 64-bit constant 0x770c4e046eb19727 into r9

`[ 39] 0x14118b274: add r9, rcx`
> ARITHMETIC ADD — r9, rcx (accumulator update)

`[ 40] 0x14118b277: imul r9, r10`
> MULTIPLY — r9, r10 (hash mixing step; produces avalanche)

`[ 41] 0x14118b27b: mov qword ptr [rbp - 0x20], r9`
> MOV — qword ptr [rbp - 0x20], r9

`[ 42] 0x14118b27f: movabs rcx, 0x9d6c615c3d6f6c0a`
> LOAD 64-bit constant 0x9d6c615c3d6f6c0a into rcx

`[ 43] 0x14118b289: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 44] 0x14118b28c: setb byte ptr [rbp - 0x30]`
> SET FLAG BYTE — byte ptr [rbp - 0x30]

`[ 45] 0x14118b290: movabs rcx, 0x9d6c615c3d6f6c09`
> LOAD 64-bit constant 0x9d6c615c3d6f6c09 into rcx

`[ 46] 0x14118b29a: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 47] 0x14118b29c: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 48] 0x14118b29f: seta al`
> SET FLAG BYTE — al

`[ 49] 0x14118b2a2: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 50] 0x14118b2a6: movabs rdx, 0x674d4d8cdae5d757`
> LOAD 64-bit constant 0x674d4d8cdae5d757 into rdx


## Chain 188: `0x14043fe99` (seed=0x72df9b7c1a0b0b49)

`[  1] 0x1401d8330: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401d8334: movabs rcx, 0xee2b0db736310eca`
> LOAD 64-bit constant 0xee2b0db736310eca into rcx (K1 — VIP advancement constant)

`[  3] 0x1401d833e: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401d8341: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401d8345: movabs rdx, 0xb03f6997c3b2e78`
> LOAD 64-bit constant 0xb03f6997c3b2e78 into rdx (K2 — operand mixing constant)

`[  6] 0x1401d834f: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1401d8352: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1401d835a: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1401d8362: movabs rax, 0x9ef556ccb0029efe`
> LOAD 64-bit constant 0x9ef556ccb0029efe into rax (K3 — next-handler jump delta)

`[ 10] 0x1401d836c: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1401d836f: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9ef556ccb0029efe (handler transition)

`[ 12] 0x1403ef6d4: jmp 0x14118b1f2`
> JMP — 0x14118b1f2

`[ 13] 0x14118b1f2: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14118b1f3: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14118b1f6: sub rsp, 0xf8`
> SUBTRACT — rsp, 0xf8

`[ 16] 0x14118b1fd: mov r13, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into r13

`[ 17] 0x14118b202: mov rdi, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rdi

`[ 18] 0x14118b20a: mov qword ptr [rbp - 0x18], rdi`
> MOV — qword ptr [rbp - 0x18], rdi

`[ 19] 0x14118b20e: mov rsi, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rsi

`[ 20] 0x14118b216: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 21] 0x14118b21e: movabs rax, 0x4e713dbc546d8134`
> LOAD 64-bit constant 0x4e713dbc546d8134 into rax

`[ 22] 0x14118b228: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 23] 0x14118b22a: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 24] 0x14118b22d: setb cl`
> SET FLAG BYTE — cl

`[ 25] 0x14118b230: mov qword ptr [rbp - 0xf0], rcx`
> MOV — qword ptr [rbp - 0xf0], rcx

`[ 26] 0x14118b237: movabs rax, 0x4e713dbc546d8133`
> LOAD 64-bit constant 0x4e713dbc546d8133 into rax

`[ 27] 0x14118b241: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 28] 0x14118b243: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 29] 0x14118b246: seta cl`
> SET FLAG BYTE — cl

`[ 30] 0x14118b249: mov r10, rcx`
> MOV — r10, rcx

`[ 31] 0x14118b24c: mov qword ptr [rbp - 0x28], rcx`
> MOV — qword ptr [rbp - 0x28], rcx

`[ 32] 0x14118b250: movabs rax, 0xf51023ee07085298`
> LOAD 64-bit constant 0xf51023ee07085298 into rax

`[ 33] 0x14118b25a: xor rax, r8`
> XOR MIX — rax, r8 (hash avalanche step)

`[ 34] 0x14118b25d: mov rcx, rdi`
> MOV — rcx, rdi

`[ 35] 0x14118b260: sub rcx, r13`
> SUBTRACT — rcx, r13

`[ 36] 0x14118b263: mov qword ptr [rbp - 0x48], r13`
> MOV — qword ptr [rbp - 0x48], r13

`[ 37] 0x14118b267: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 38] 0x14118b26a: movabs r9, 0x770c4e046eb19727`
> LOAD 64-bit constant 0x770c4e046eb19727 into r9

`[ 39] 0x14118b274: add r9, rcx`
> ARITHMETIC ADD — r9, rcx (accumulator update)

`[ 40] 0x14118b277: imul r9, r10`
> MULTIPLY — r9, r10 (hash mixing step; produces avalanche)

`[ 41] 0x14118b27b: mov qword ptr [rbp - 0x20], r9`
> MOV — qword ptr [rbp - 0x20], r9

`[ 42] 0x14118b27f: movabs rcx, 0x9d6c615c3d6f6c0a`
> LOAD 64-bit constant 0x9d6c615c3d6f6c0a into rcx

`[ 43] 0x14118b289: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 44] 0x14118b28c: setb byte ptr [rbp - 0x30]`
> SET FLAG BYTE — byte ptr [rbp - 0x30]

`[ 45] 0x14118b290: movabs rcx, 0x9d6c615c3d6f6c09`
> LOAD 64-bit constant 0x9d6c615c3d6f6c09 into rcx

`[ 46] 0x14118b29a: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 47] 0x14118b29c: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 48] 0x14118b29f: seta al`
> SET FLAG BYTE — al

`[ 49] 0x14118b2a2: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 50] 0x14118b2a6: movabs rdx, 0x674d4d8cdae5d757`
> LOAD 64-bit constant 0x674d4d8cdae5d757 into rdx


## Chain 189: `0x14040ca7c` (seed=0x73b7ce536f444539)

`[  1] 0x1412ab057: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1412ab05b: movabs rcx, 0xed8125100f9f5a69`
> LOAD 64-bit constant 0xed8125100f9f5a69 into rcx (K1 — VIP advancement constant)

`[  3] 0x1412ab065: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1412ab068: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1412ab06c: movabs rdx, 0xd1edc3a33ce3215a`
> LOAD 64-bit constant 0xd1edc3a33ce3215a into rdx (K2 — operand mixing constant)

`[  6] 0x1412ab076: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1412ab07e: movabs rdx, 0x3bd64156cb03c95e`
> LOAD 64-bit constant 0x3bd64156cb03c95e into rdx (K2 — operand mixing constant)

`[  8] 0x1412ab088: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1412ab08b: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1412ab093: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1412ab09b: movabs rax, 0x9ec70c9c8161bc6e`
> LOAD 64-bit constant 0x9ec70c9c8161bc6e into rax (K3 — next-handler jump delta)

`[ 12] 0x1412ab0a5: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1412ab0a8: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9ec70c9c8161bc6e (handler transition)

`[ 14] 0x1404599d3: jmp 0x1421f32dc`
> JMP — 0x1421f32dc

`[ 15] 0x1421f32dc: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1421f32dd: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1421f32e0: sub rsp, 0x110`
> SUBTRACT — rsp, 0x110

`[ 18] 0x1421f32e7: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x1421f32ef: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 20] 0x1421f32f7: movabs r9, 0xe61a9831c1fa6b84`
> LOAD 64-bit constant 0xe61a9831c1fa6b84 into r9

`[ 21] 0x1421f3301: xor r9, r15`
> XOR MIX — r9, r15 (hash avalanche step)

`[ 22] 0x1421f3304: movabs rax, 0x6d5b675f797f5cb5`
> LOAD 64-bit constant 0x6d5b675f797f5cb5 into rax

`[ 23] 0x1421f330e: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 24] 0x1421f3311: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 25] 0x1421f3314: seta r11b`
> SET FLAG BYTE — r11b

`[ 26] 0x1421f3318: lea rax, [rbp - 0x110]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x110]

`[ 27] 0x1421f331f: mov rcx, rax`
> MOV — rcx, rax

`[ 28] 0x1421f3322: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 29] 0x1421f3325: mov rdx, rcx`
> MOV — rdx, rcx

`[ 30] 0x1421f3328: sub rdx, r9`
> SUBTRACT — rdx, r9

`[ 31] 0x1421f332b: movabs rsi, 0xa059773c9f1b4ecc`
> LOAD 64-bit constant 0xa059773c9f1b4ecc into rsi

`[ 32] 0x1421f3335: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 33] 0x1421f3338: imul rsi, r11`
> MULTIPLY — rsi, r11 (hash mixing step; produces avalanche)

`[ 34] 0x1421f333c: add r9, r10`
> ARITHMETIC ADD — r9, r10 (accumulator update)

`[ 35] 0x1421f333f: add r9, rsi`
> ARITHMETIC ADD — r9, rsi (accumulator update)

`[ 36] 0x1421f3342: mov qword ptr [rbp - 0x80], r9`
> MOV — qword ptr [rbp - 0x80], r9

`[ 37] 0x1421f3346: movabs rsi, 0x89ba5c6c9025598b`
> LOAD 64-bit constant 0x89ba5c6c9025598b into rsi

`[ 38] 0x1421f3350: xor rsi, r15`
> XOR MIX — rsi, r15 (hash avalanche step)

`[ 39] 0x1421f3353: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 40] 0x1421f3356: movabs rdx, 0xcff9b361ce5e5cc1`
> LOAD 64-bit constant 0xcff9b361ce5e5cc1 into rdx

`[ 41] 0x1421f3360: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 42] 0x1421f3363: imul rdx, r11`
> MULTIPLY — rdx, r11 (hash mixing step; produces avalanche)

`[ 43] 0x1421f3367: add rsi, r10`
> ARITHMETIC ADD — rsi, r10 (accumulator update)

`[ 44] 0x1421f336a: mov qword ptr [rbp - 0x108], r10`
> MOV — qword ptr [rbp - 0x108], r10

`[ 45] 0x1421f3371: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 46] 0x1421f3374: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 47] 0x1421f3378: movabs r9, 0x5dbea606e04972a1`
> LOAD 64-bit constant 0x5dbea606e04972a1 into r9

`[ 48] 0x1421f3382: xor r9, r15`
> XOR MIX — r9, r15 (hash avalanche step)

`[ 49] 0x1421f3385: movabs rdx, 0xfa3e9650a080aeba`
> LOAD 64-bit constant 0xfa3e9650a080aeba into rdx

`[ 50] 0x1421f338f: xor rdx, r15`
> XOR MIX — rdx, r15 (hash avalanche step)


## Chain 190: `0x14040dbf6` (seed=0x154bb0728fcb7bcb)

`[  1] 0x14195b7e7: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14195b7eb: movabs rcx, 0x4bed42f0ef1823d7`
> LOAD 64-bit constant 0x4bed42f0ef1823d7 into rcx (K1 — VIP advancement constant)

`[  3] 0x14195b7f5: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14195b7f8: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14195b7fc: movabs rdx, 0x62d50d67c6f54cc2`
> LOAD 64-bit constant 0x62d50d67c6f54cc2 into rdx (K2 — operand mixing constant)

`[  6] 0x14195b806: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x14195b80e: movabs rdx, 0x30f83e9acee8c0d2`
> LOAD 64-bit constant 0x30f83e9acee8c0d2 into rdx (K2 — operand mixing constant)

`[  8] 0x14195b818: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x14195b81b: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x14195b823: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x14195b82b: movabs rax, 0x9ec70c9c8161bc6e`
> LOAD 64-bit constant 0x9ec70c9c8161bc6e into rax (K3 — next-handler jump delta)

`[ 12] 0x14195b835: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x14195b838: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x9ec70c9c8161bc6e (handler transition)

`[ 14] 0x1404599d3: jmp 0x1421f32dc`
> JMP — 0x1421f32dc

`[ 15] 0x1421f32dc: push rbp`
> PUSH to stack — rbp

`[ 16] 0x1421f32dd: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x1421f32e0: sub rsp, 0x110`
> SUBTRACT — rsp, 0x110

`[ 18] 0x1421f32e7: mov r10, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r10 (dispatcher base — adds base to compute next-handler address)

`[ 19] 0x1421f32ef: mov r15, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r15

`[ 20] 0x1421f32f7: movabs r9, 0xe61a9831c1fa6b84`
> LOAD 64-bit constant 0xe61a9831c1fa6b84 into r9

`[ 21] 0x1421f3301: xor r9, r15`
> XOR MIX — r9, r15 (hash avalanche step)

`[ 22] 0x1421f3304: movabs rax, 0x6d5b675f797f5cb5`
> LOAD 64-bit constant 0x6d5b675f797f5cb5 into rax

`[ 23] 0x1421f330e: xor r11d, r11d`
> XOR MIX — r11d, r11d (hash avalanche step)

`[ 24] 0x1421f3311: cmp r15, rax`
> COMPARE — r15, rax (condition flag setup)

`[ 25] 0x1421f3314: seta r11b`
> SET FLAG BYTE — r11b

`[ 26] 0x1421f3318: lea rax, [rbp - 0x110]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x110]

`[ 27] 0x1421f331f: mov rcx, rax`
> MOV — rcx, rax

`[ 28] 0x1421f3322: sub rcx, r10`
> SUBTRACT — rcx, r10

`[ 29] 0x1421f3325: mov rdx, rcx`
> MOV — rdx, rcx

`[ 30] 0x1421f3328: sub rdx, r9`
> SUBTRACT — rdx, r9

`[ 31] 0x1421f332b: movabs rsi, 0xa059773c9f1b4ecc`
> LOAD 64-bit constant 0xa059773c9f1b4ecc into rsi

`[ 32] 0x1421f3335: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 33] 0x1421f3338: imul rsi, r11`
> MULTIPLY — rsi, r11 (hash mixing step; produces avalanche)

`[ 34] 0x1421f333c: add r9, r10`
> ARITHMETIC ADD — r9, r10 (accumulator update)

`[ 35] 0x1421f333f: add r9, rsi`
> ARITHMETIC ADD — r9, rsi (accumulator update)

`[ 36] 0x1421f3342: mov qword ptr [rbp - 0x80], r9`
> MOV — qword ptr [rbp - 0x80], r9

`[ 37] 0x1421f3346: movabs rsi, 0x89ba5c6c9025598b`
> LOAD 64-bit constant 0x89ba5c6c9025598b into rsi

`[ 38] 0x1421f3350: xor rsi, r15`
> XOR MIX — rsi, r15 (hash avalanche step)

`[ 39] 0x1421f3353: sub rcx, rsi`
> SUBTRACT — rcx, rsi

`[ 40] 0x1421f3356: movabs rdx, 0xcff9b361ce5e5cc1`
> LOAD 64-bit constant 0xcff9b361ce5e5cc1 into rdx

`[ 41] 0x1421f3360: add rdx, rcx`
> ARITHMETIC ADD — rdx, rcx (accumulator update)

`[ 42] 0x1421f3363: imul rdx, r11`
> MULTIPLY — rdx, r11 (hash mixing step; produces avalanche)

`[ 43] 0x1421f3367: add rsi, r10`
> ARITHMETIC ADD — rsi, r10 (accumulator update)

`[ 44] 0x1421f336a: mov qword ptr [rbp - 0x108], r10`
> MOV — qword ptr [rbp - 0x108], r10

`[ 45] 0x1421f3371: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)

`[ 46] 0x1421f3374: mov qword ptr [rbp - 0x20], rsi`
> MOV — qword ptr [rbp - 0x20], rsi

`[ 47] 0x1421f3378: movabs r9, 0x5dbea606e04972a1`
> LOAD 64-bit constant 0x5dbea606e04972a1 into r9

`[ 48] 0x1421f3382: xor r9, r15`
> XOR MIX — r9, r15 (hash avalanche step)

`[ 49] 0x1421f3385: movabs rdx, 0xfa3e9650a080aeba`
> LOAD 64-bit constant 0xfa3e9650a080aeba into rdx

`[ 50] 0x1421f338f: xor rdx, r15`
> XOR MIX — rdx, r15 (hash avalanche step)


## Chain 191: `0x1403c369a` (seed=0x8c4f6d71165906ef)

`[  1] 0x14148ccbb: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14148ccbf: movabs rcx, 0x819abec6e38da998`
> LOAD 64-bit constant 0x819abec6e38da998 into rcx (K1 — VIP advancement constant)

`[  3] 0x14148ccc9: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14148cccc: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14148ccd0: movabs rdx, 0x4e2d624aa0e417a2`
> LOAD 64-bit constant 0x4e2d624aa0e417a2 into rdx (K2 — operand mixing constant)

`[  6] 0x14148ccda: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14148ccdd: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14148cce5: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14148cced: movabs rax, 0xf215d3c8065961a6`
> LOAD 64-bit constant 0xf215d3c8065961a6 into rax (K3 — next-handler jump delta)

`[ 10] 0x14148ccf7: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14148ccfa: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf215d3c8065961a6 (handler transition)

`[ 12] 0x140404ff0: jmp 0x1414a17bd`
> JMP — 0x1414a17bd

`[ 13] 0x1414a17bd: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1414a17be: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1414a17c1: sub rsp, 0x108`
> SUBTRACT — rsp, 0x108

`[ 16] 0x1414a17c8: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140404ff0)

`[ 17] 0x1414a17cc: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 18] 0x1414a17d0: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1414a17d5: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 20] 0x1414a17d9: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1414a17de: mov qword ptr [rbp - 0xc0], rax`
> MOV — qword ptr [rbp - 0xc0], rax

`[ 22] 0x1414a17e5: mov rax, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into rax

`[ 23] 0x1414a17ea: mov qword ptr [rbp - 0x68], rax`
> MOV — qword ptr [rbp - 0x68], rax

`[ 24] 0x1414a17ee: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 25] 0x1414a17f6: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 26] 0x1414a17fe: movabs rdi, 0x4888c0da65717dbd`
> LOAD 64-bit constant 0x4888c0da65717dbd into rdi

`[ 27] 0x1414a1808: xor rdi, r11`
> XOR MIX — rdi, r11 (hash avalanche step)

`[ 28] 0x1414a180b: movabs rdx, 0x6e78b645c7a51b29`
> LOAD 64-bit constant 0x6e78b645c7a51b29 into rdx

`[ 29] 0x1414a1815: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 30] 0x1414a1817: cmp r11, rdx`
> COMPARE — r11, rdx (condition flag setup)

`[ 31] 0x1414a181a: seta al`
> SET FLAG BYTE — al

`[ 32] 0x1414a181d: mov r9, rax`
> MOV — r9, rax

`[ 33] 0x1414a1820: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 34] 0x1414a1824: lea rsi, [rbp - 0x108]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x108]

`[ 35] 0x1414a182b: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 36] 0x1414a182e: mov rdx, rsi`
> MOV — rdx, rsi

`[ 37] 0x1414a1831: sub rdx, rdi`
> SUBTRACT — rdx, rdi

`[ 38] 0x1414a1834: movabs r8, 0xefa8d776a9e90b0`
> LOAD 64-bit constant 0xefa8d776a9e90b0 into r8

`[ 39] 0x1414a183e: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 40] 0x1414a1841: mov rax, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rax

`[ 41] 0x1414a1846: mov qword ptr [rbp - 0x50], rax`
> MOV — qword ptr [rbp - 0x50], rax

`[ 42] 0x1414a184a: imul r8, r9`
> MULTIPLY — r8, r9 (hash mixing step; produces avalanche)

`[ 43] 0x1414a184e: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 44] 0x1414a1851: add rdi, r8`
> ARITHMETIC ADD — rdi, r8 (accumulator update)

`[ 45] 0x1414a1854: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 46] 0x1414a185c: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[ 47] 0x1414a1863: mov r13, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r13 (dispatcher base — adds base to compute next-handler address)

`[ 48] 0x1414a186b: mov qword ptr [rbp - 0xe0], r13`
> MOV — qword ptr [rbp - 0xe0], r13

`[ 49] 0x1414a1872: mov rax, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rax

`[ 50] 0x1414a187a: mov qword ptr [rbp - 0xf0], rax`
> MOV — qword ptr [rbp - 0xf0], rax


## Chain 192: `0x1404747ac` (seed=0xeeddfb7c88484c39)

`[  1] 0x1425df6ba: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1425df6be: movabs rcx, 0x1f0c30bb719e644e`
> LOAD 64-bit constant 0x1f0c30bb719e644e into rcx (K1 — VIP advancement constant)

`[  3] 0x1425df6c8: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1425df6cb: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1425df6cf: movabs rdx, 0xb05cbcc36d6daa8`
> LOAD 64-bit constant 0xb05cbcc36d6daa8 into rdx (K2 — operand mixing constant)

`[  6] 0x1425df6d9: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1425df6dc: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1425df6e4: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1425df6ec: movabs rax, 0xf215d3c8065961a6`
> LOAD 64-bit constant 0xf215d3c8065961a6 into rax (K3 — next-handler jump delta)

`[ 10] 0x1425df6f6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1425df6f9: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xf215d3c8065961a6 (handler transition)

`[ 12] 0x140404ff0: jmp 0x1414a17bd`
> JMP — 0x1414a17bd

`[ 13] 0x1414a17bd: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1414a17be: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1414a17c1: sub rsp, 0x108`
> SUBTRACT — rsp, 0x108

`[ 16] 0x1414a17c8: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x140404ff0)

`[ 17] 0x1414a17cc: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 18] 0x1414a17d0: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1414a17d5: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[ 20] 0x1414a17d9: mov rax, qword ptr [r12 + 0x30]`
> LOAD VM context[0x30] into rax

`[ 21] 0x1414a17de: mov qword ptr [rbp - 0xc0], rax`
> MOV — qword ptr [rbp - 0xc0], rax

`[ 22] 0x1414a17e5: mov rax, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into rax

`[ 23] 0x1414a17ea: mov qword ptr [rbp - 0x68], rax`
> MOV — qword ptr [rbp - 0x68], rax

`[ 24] 0x1414a17ee: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 25] 0x1414a17f6: mov r11, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r11

`[ 26] 0x1414a17fe: movabs rdi, 0x4888c0da65717dbd`
> LOAD 64-bit constant 0x4888c0da65717dbd into rdi

`[ 27] 0x1414a1808: xor rdi, r11`
> XOR MIX — rdi, r11 (hash avalanche step)

`[ 28] 0x1414a180b: movabs rdx, 0x6e78b645c7a51b29`
> LOAD 64-bit constant 0x6e78b645c7a51b29 into rdx

`[ 29] 0x1414a1815: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 30] 0x1414a1817: cmp r11, rdx`
> COMPARE — r11, rdx (condition flag setup)

`[ 31] 0x1414a181a: seta al`
> SET FLAG BYTE — al

`[ 32] 0x1414a181d: mov r9, rax`
> MOV — r9, rax

`[ 33] 0x1414a1820: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 34] 0x1414a1824: lea rsi, [rbp - 0x108]`
> COMPUTE EFFECTIVE ADDRESS — rsi, [rbp - 0x108]

`[ 35] 0x1414a182b: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 36] 0x1414a182e: mov rdx, rsi`
> MOV — rdx, rsi

`[ 37] 0x1414a1831: sub rdx, rdi`
> SUBTRACT — rdx, rdi

`[ 38] 0x1414a1834: movabs r8, 0xefa8d776a9e90b0`
> LOAD 64-bit constant 0xefa8d776a9e90b0 into r8

`[ 39] 0x1414a183e: add r8, rdx`
> ARITHMETIC ADD — r8, rdx (accumulator update)

`[ 40] 0x1414a1841: mov rax, qword ptr [r12 + 0x50]`
> LOAD VM context[0x50] into rax

`[ 41] 0x1414a1846: mov qword ptr [rbp - 0x50], rax`
> MOV — qword ptr [rbp - 0x50], rax

`[ 42] 0x1414a184a: imul r8, r9`
> MULTIPLY — r8, r9 (hash mixing step; produces avalanche)

`[ 43] 0x1414a184e: add rdi, rcx`
> ARITHMETIC ADD — rdi, rcx (accumulator update)

`[ 44] 0x1414a1851: add rdi, r8`
> ARITHMETIC ADD — rdi, r8 (accumulator update)

`[ 45] 0x1414a1854: mov rax, qword ptr [r12 + 0x88]`
> LOAD VM context[0x88] into rax

`[ 46] 0x1414a185c: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[ 47] 0x1414a1863: mov r13, qword ptr [r12 + 0xc0]`
> LOAD VM context[0xc0] into r13 (dispatcher base — adds base to compute next-handler address)

`[ 48] 0x1414a186b: mov qword ptr [rbp - 0xe0], r13`
> MOV — qword ptr [rbp - 0xe0], r13

`[ 49] 0x1414a1872: mov rax, qword ptr [r12 + 0xe8]`
> LOAD VM context[0xe8] into rax

`[ 50] 0x1414a187a: mov qword ptr [rbp - 0xf0], rax`
> MOV — qword ptr [rbp - 0xf0], rax


## Chain 193: `0x1403d165f` (seed=0xce56ada7174a8943)

`[  1] 0x141d3eb6a: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141d3eb6e: movabs rcx, 0x737c0271ebc0039a`
> LOAD 64-bit constant 0x737c0271ebc0039a into rcx (K1 — VIP advancement constant)

`[  3] 0x141d3eb78: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141d3eb7b: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141d3eb7f: movabs rdx, 0x40564d889e30c48c`
> LOAD 64-bit constant 0x40564d889e30c48c into rdx (K2 — operand mixing constant)

`[  6] 0x141d3eb89: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141d3eb8c: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141d3eb94: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141d3eb9c: movabs rax, 0xbe2d4fe6fd3b96e4`
> LOAD 64-bit constant 0xbe2d4fe6fd3b96e4 into rax (K3 — next-handler jump delta)

`[ 10] 0x141d3eba6: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141d3eba9: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xbe2d4fe6fd3b96e4 (handler transition)

`[ 12] 0x140466184: jmp 0x1423b625b`
> JMP — 0x1423b625b

`[ 13] 0x1423b625b: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1423b625c: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 15] 0x1423b6263: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 16] 0x1423b626b: movabs rsi, 0x1a4c53ce719ff32e`
> LOAD 64-bit constant 0x1a4c53ce719ff32e into rsi

`[ 17] 0x1423b6275: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 18] 0x1423b6278: movabs rax, 0xe01ef47eb7408990`
> LOAD 64-bit constant 0xe01ef47eb7408990 into rax

`[ 19] 0x1423b6282: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 20] 0x1423b6285: setb byte ptr [rsp + 8]`
> SET FLAG BYTE — byte ptr [rsp + 8]

`[ 21] 0x1423b628a: movabs rax, 0xe01ef47eb740898f`
> LOAD 64-bit constant 0xe01ef47eb740898f into rax

`[ 22] 0x1423b6294: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 23] 0x1423b6296: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 24] 0x1423b6299: seta cl`
> SET FLAG BYTE — cl

`[ 25] 0x1423b629c: mov rdx, rcx`
> MOV — rdx, rcx

`[ 26] 0x1423b629f: mov qword ptr [rsp + 0x10], rcx`
> MOV — qword ptr [rsp + 0x10], rcx

`[ 27] 0x1423b62a4: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 28] 0x1423b62ac: movabs rax, 0xc23ed3d2ef28c55d`
> LOAD 64-bit constant 0xc23ed3d2ef28c55d into rax

`[ 29] 0x1423b62b6: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 30] 0x1423b62b9: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 31] 0x1423b62bc: movabs rcx, 0xee939cd56964ca01`
> LOAD 64-bit constant 0xee939cd56964ca01 into rcx

`[ 32] 0x1423b62c6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 33] 0x1423b62c9: imul rcx, rdx`
> MULTIPLY — rcx, rdx (hash mixing step; produces avalanche)

`[ 34] 0x1423b62cd: movabs rax, 0xe917188ec0f2d098`
> LOAD 64-bit constant 0xe917188ec0f2d098 into rax

`[ 35] 0x1423b62d7: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 36] 0x1423b62da: setb byte ptr [rsp + 0x30]`
> SET FLAG BYTE — byte ptr [rsp + 0x30]

`[ 37] 0x1423b62df: movabs rax, 0xe917188ec0f2d097`
> LOAD 64-bit constant 0xe917188ec0f2d097 into rax

`[ 38] 0x1423b62e9: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 39] 0x1423b62ec: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 40] 0x1423b62ef: seta r9b`
> SET FLAG BYTE — r9b

`[ 41] 0x1423b62f3: movabs rax, 0x4aa181959f8d4c2`
> LOAD 64-bit constant 0x4aa181959f8d4c2 into rax

`[ 42] 0x1423b62fd: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 43] 0x1423b6300: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 44] 0x1423b6303: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 45] 0x1423b6306: movabs rdx, 0x2aa320d26e921274`
> LOAD 64-bit constant 0x2aa320d26e921274 into rdx

`[ 46] 0x1423b6310: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 47] 0x1423b6313: imul rdx, r9`
> MULTIPLY — rdx, r9 (hash mixing step; produces avalanche)

`[ 48] 0x1423b6317: add rsi, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rsi, qword ptr [r12 + 0xa8] (accumulator update)

`[ 49] 0x1423b631f: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 50] 0x1423b6322: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)


## Chain 194: `0x14040ed43` (seed=0x73e2e8a01954d442)

`[  1] 0x141b52ca4: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141b52ca8: movabs rcx, 0x6fe749b005a6c7a6`
> LOAD 64-bit constant 0x6fe749b005a6c7a6 into rcx (K1 — VIP advancement constant)

`[  3] 0x141b52cb2: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141b52cb5: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141b52cb9: movabs rdx, 0xf7cfecdacc1fcd0b`
> LOAD 64-bit constant 0xf7cfecdacc1fcd0b into rdx (K2 — operand mixing constant)

`[  6] 0x141b52cc3: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x141b52cc6: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x141b52cce: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x141b52cd6: movabs rax, 0x1c35cdafe142e512`
> LOAD 64-bit constant 0x1c35cdafe142e512 into rax (K3 — next-handler jump delta)

`[ 10] 0x141b52ce0: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x141b52ce3: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x1c35cdafe142e512 (handler transition)

`[ 12] 0x1403ebebd: jmp 0x14111629a`
> JMP — 0x14111629a

`[ 13] 0x14111629a: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14111629b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14111629e: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 16] 0x1411162a5: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403ebebd)

`[ 17] 0x1411162a9: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 18] 0x1411162ad: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1411162b2: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[ 20] 0x1411162b9: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 21] 0x1411162c1: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 22] 0x1411162c9: movabs rsi, 0xb1c1114a9d5490f4`
> LOAD 64-bit constant 0xb1c1114a9d5490f4 into rsi

`[ 23] 0x1411162d3: xor rsi, r13`
> XOR MIX — rsi, r13 (hash avalanche step)

`[ 24] 0x1411162d6: movabs rax, 0xcdec24193e1b2c0d`
> LOAD 64-bit constant 0xcdec24193e1b2c0d into rax

`[ 25] 0x1411162e0: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 26] 0x1411162e3: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 27] 0x1411162e6: seta r15b`
> SET FLAG BYTE — r15b

`[ 28] 0x1411162ea: movabs rax, 0x86989169923e2b15`
> LOAD 64-bit constant 0x86989169923e2b15 into rax

`[ 29] 0x1411162f4: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 30] 0x1411162f7: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 31] 0x1411162fa: seta r8b`
> SET FLAG BYTE — r8b

`[ 32] 0x1411162fe: mov qword ptr [rbp - 0x18], r8`
> MOV — qword ptr [rbp - 0x18], r8

`[ 33] 0x141116302: movabs rax, 0x86989169923e2b16`
> LOAD 64-bit constant 0x86989169923e2b16 into rax

`[ 34] 0x14111630c: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 35] 0x14111630f: setb bl`
> SET FLAG BYTE — bl

`[ 36] 0x141116312: mov byte ptr [rbp - 1], bl`
> MOV — byte ptr [rbp - 1], bl

`[ 37] 0x141116315: or bl, r15b`
> BITWISE OR — bl, r15b

`[ 38] 0x141116318: lea r11, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — r11, [rbp - 0xf0]

`[ 39] 0x14111631f: mov rdx, r11`
> MOV — rdx, r11

`[ 40] 0x141116322: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 41] 0x141116325: mov rdi, rdx`
> MOV — rdi, rdx

`[ 42] 0x141116328: sub rdi, rsi`
> SUBTRACT — rdi, rsi

`[ 43] 0x14111632b: movabs r9, 0x22969887a656de99`
> LOAD 64-bit constant 0x22969887a656de99 into r9

`[ 44] 0x141116335: add r9, rdi`
> ARITHMETIC ADD — r9, rdi (accumulator update)

`[ 45] 0x141116338: movzx r8d, bl`
> MOVZX — r8d, bl

`[ 46] 0x14111633c: imul r9, r8`
> MULTIPLY — r9, r8 (hash mixing step; produces avalanche)

`[ 47] 0x141116340: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 48] 0x141116343: add rsi, r9`
> ARITHMETIC ADD — rsi, r9 (accumulator update)

`[ 49] 0x141116346: mov ebx, r13d`
> MOV — ebx, r13d

`[ 50] 0x141116349: xor ebx, 0xf7150335`
> XOR MIX — ebx, 0xf7150335 (hash avalanche step)


## Chain 195: `0x14040f383` (seed=0x9cdcbca29d608888)

`[  1] 0x141c7f9c5: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x141c7f9c9: movabs rcx, 0xf329b8c5bbf28d86`
> LOAD 64-bit constant 0xf329b8c5bbf28d86 into rcx (K1 — VIP advancement constant)

`[  3] 0x141c7f9d3: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x141c7f9d6: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x141c7f9da: movabs rdx, 0x358f9c591a3b067b`
> LOAD 64-bit constant 0x358f9c591a3b067b into rdx (K2 — operand mixing constant)

`[  6] 0x141c7f9e4: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x141c7f9ec: movabs rdx, 0xa4dd20a6763ff781`
> LOAD 64-bit constant 0xa4dd20a6763ff781 into rdx (K2 — operand mixing constant)

`[  8] 0x141c7f9f6: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x141c7f9f9: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x141c7fa01: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x141c7fa09: movabs rax, 0x6ff98a97a6eb8bea`
> LOAD 64-bit constant 0x6ff98a97a6eb8bea into rax (K3 — next-handler jump delta)

`[ 12] 0x141c7fa13: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x141c7fa16: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x6ff98a97a6eb8bea (handler transition)

`[ 14] 0x1403edfbb: jmp 0x141154f8d`
> JMP — 0x141154f8d

`[ 15] 0x141154f8d: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141154f8e: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141154f91: sub rsp, 0x108`
> SUBTRACT — rsp, 0x108

`[ 18] 0x141154f98: mov r8, r12`
> MOV — r8, r12

`[ 19] 0x141154f9b: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 20] 0x141154fa3: mov r14, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r14

`[ 21] 0x141154fab: movabs rdi, 0xd559405ecbd3cd8e`
> LOAD 64-bit constant 0xd559405ecbd3cd8e into rdi

`[ 22] 0x141154fb5: xor rdi, r14`
> XOR MIX — rdi, r14 (hash avalanche step)

`[ 23] 0x141154fb8: lea rcx, [rbp - 0x108]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x108]

`[ 24] 0x141154fbf: mov rdx, rcx`
> MOV — rdx, rcx

`[ 25] 0x141154fc2: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 26] 0x141154fc5: mov rsi, rdx`
> MOV — rsi, rdx

`[ 27] 0x141154fc8: sub rsi, rdi`
> SUBTRACT — rsi, rdi

`[ 28] 0x141154fcb: movabs r9, 0x94e09d17d8734d03`
> LOAD 64-bit constant 0x94e09d17d8734d03 into r9

`[ 29] 0x141154fd5: add r9, rsi`
> ARITHMETIC ADD — r9, rsi (accumulator update)

`[ 30] 0x141154fd8: movabs rsi, 0x61901705d47772f2`
> LOAD 64-bit constant 0x61901705d47772f2 into rsi

`[ 31] 0x141154fe2: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 32] 0x141154fe5: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 33] 0x141154fe9: movabs rsi, 0x61901705d47772f1`
> LOAD 64-bit constant 0x61901705d47772f1 into rsi

`[ 34] 0x141154ff3: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 35] 0x141154ff6: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 36] 0x141154ff9: seta r15b`
> SET FLAG BYTE — r15b

`[ 37] 0x141154ffd: movabs rsi, 0x3322edee738ba1b5`
> LOAD 64-bit constant 0x3322edee738ba1b5 into rsi

`[ 38] 0x141155007: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 39] 0x14115500a: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 40] 0x14115500d: seta r10b`
> SET FLAG BYTE — r10b

`[ 41] 0x141155011: mov r13, r10`
> MOV — r13, r10

`[ 42] 0x141155014: movabs rsi, 0x3322edee738ba1b6`
> LOAD 64-bit constant 0x3322edee738ba1b6 into rsi

`[ 43] 0x14115501e: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 44] 0x141155021: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 45] 0x141155024: setb r10b`
> SET FLAG BYTE — r10b

`[ 46] 0x141155028: mov qword ptr [rbp - 0xf8], r10`
> MOV — qword ptr [rbp - 0xf8], r10

`[ 47] 0x14115502f: mov rsi, r10`
> MOV — rsi, r10

`[ 48] 0x141155032: or rsi, r15`
> BITWISE OR — rsi, r15

`[ 49] 0x141155035: imul r9, rsi`
> MULTIPLY — r9, rsi (hash mixing step; produces avalanche)

`[ 50] 0x141155039: add rdi, rax`
> ARITHMETIC ADD — rdi, rax (accumulator update)


## Chain 196: `0x14041b951` (seed=0x27b9d18bb2f80628)

`[  1] 0x1419a7e10: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1419a7e14: movabs rcx, 0xbc1060c46c0395c0`
> LOAD 64-bit constant 0xbc1060c46c0395c0 into rcx (K1 — VIP advancement constant)

`[  3] 0x1419a7e1e: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1419a7e21: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1419a7e25: movabs rdx, 0xadbabc736969e03d`
> LOAD 64-bit constant 0xadbabc736969e03d into rdx (K2 — operand mixing constant)

`[  6] 0x1419a7e2f: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1419a7e32: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1419a7e3a: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1419a7e42: movabs rax, 0x1c35cdafe142e512`
> LOAD 64-bit constant 0x1c35cdafe142e512 into rax (K3 — next-handler jump delta)

`[ 10] 0x1419a7e4c: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1419a7e4f: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x1c35cdafe142e512 (handler transition)

`[ 12] 0x1403ebebd: jmp 0x14111629a`
> JMP — 0x14111629a

`[ 13] 0x14111629a: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14111629b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14111629e: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 16] 0x1411162a5: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403ebebd)

`[ 17] 0x1411162a9: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 18] 0x1411162ad: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1411162b2: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[ 20] 0x1411162b9: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 21] 0x1411162c1: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 22] 0x1411162c9: movabs rsi, 0xb1c1114a9d5490f4`
> LOAD 64-bit constant 0xb1c1114a9d5490f4 into rsi

`[ 23] 0x1411162d3: xor rsi, r13`
> XOR MIX — rsi, r13 (hash avalanche step)

`[ 24] 0x1411162d6: movabs rax, 0xcdec24193e1b2c0d`
> LOAD 64-bit constant 0xcdec24193e1b2c0d into rax

`[ 25] 0x1411162e0: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 26] 0x1411162e3: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 27] 0x1411162e6: seta r15b`
> SET FLAG BYTE — r15b

`[ 28] 0x1411162ea: movabs rax, 0x86989169923e2b15`
> LOAD 64-bit constant 0x86989169923e2b15 into rax

`[ 29] 0x1411162f4: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 30] 0x1411162f7: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 31] 0x1411162fa: seta r8b`
> SET FLAG BYTE — r8b

`[ 32] 0x1411162fe: mov qword ptr [rbp - 0x18], r8`
> MOV — qword ptr [rbp - 0x18], r8

`[ 33] 0x141116302: movabs rax, 0x86989169923e2b16`
> LOAD 64-bit constant 0x86989169923e2b16 into rax

`[ 34] 0x14111630c: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 35] 0x14111630f: setb bl`
> SET FLAG BYTE — bl

`[ 36] 0x141116312: mov byte ptr [rbp - 1], bl`
> MOV — byte ptr [rbp - 1], bl

`[ 37] 0x141116315: or bl, r15b`
> BITWISE OR — bl, r15b

`[ 38] 0x141116318: lea r11, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — r11, [rbp - 0xf0]

`[ 39] 0x14111631f: mov rdx, r11`
> MOV — rdx, r11

`[ 40] 0x141116322: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 41] 0x141116325: mov rdi, rdx`
> MOV — rdi, rdx

`[ 42] 0x141116328: sub rdi, rsi`
> SUBTRACT — rdi, rsi

`[ 43] 0x14111632b: movabs r9, 0x22969887a656de99`
> LOAD 64-bit constant 0x22969887a656de99 into r9

`[ 44] 0x141116335: add r9, rdi`
> ARITHMETIC ADD — r9, rdi (accumulator update)

`[ 45] 0x141116338: movzx r8d, bl`
> MOVZX — r8d, bl

`[ 46] 0x14111633c: imul r9, r8`
> MULTIPLY — r9, r8 (hash mixing step; produces avalanche)

`[ 47] 0x141116340: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 48] 0x141116343: add rsi, r9`
> ARITHMETIC ADD — rsi, r9 (accumulator update)

`[ 49] 0x141116346: mov ebx, r13d`
> MOV — ebx, r13d

`[ 50] 0x141116349: xor ebx, 0xf7150335`
> XOR MIX — ebx, 0xf7150335 (hash avalanche step)


## Chain 197: `0x140460df6` (seed=0xdf28262d9813f7e1)

`[  1] 0x14022a1f9: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x14022a1fd: movabs rcx, 0x62aa89eb6af694fc`
> LOAD 64-bit constant 0x62aa89eb6af694fc into rcx (K1 — VIP advancement constant)

`[  3] 0x14022a207: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x14022a20a: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x14022a20e: movabs rdx, 0xf6f69e8779680ce`
> LOAD 64-bit constant 0xf6f69e8779680ce into rdx (K2 — operand mixing constant)

`[  6] 0x14022a218: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x14022a21b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x14022a223: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x14022a22b: movabs rax, 0xbe2d4fe6fd3b96e4`
> LOAD 64-bit constant 0xbe2d4fe6fd3b96e4 into rax (K3 — next-handler jump delta)

`[ 10] 0x14022a235: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x14022a238: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xbe2d4fe6fd3b96e4 (handler transition)

`[ 12] 0x140466184: jmp 0x1423b625b`
> JMP — 0x1423b625b

`[ 13] 0x1423b625b: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1423b625c: sub rsp, 0xc0`
> SUBTRACT — rsp, 0xc0

`[ 15] 0x1423b6263: mov r10, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r10

`[ 16] 0x1423b626b: movabs rsi, 0x1a4c53ce719ff32e`
> LOAD 64-bit constant 0x1a4c53ce719ff32e into rsi

`[ 17] 0x1423b6275: xor rsi, r10`
> XOR MIX — rsi, r10 (hash avalanche step)

`[ 18] 0x1423b6278: movabs rax, 0xe01ef47eb7408990`
> LOAD 64-bit constant 0xe01ef47eb7408990 into rax

`[ 19] 0x1423b6282: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 20] 0x1423b6285: setb byte ptr [rsp + 8]`
> SET FLAG BYTE — byte ptr [rsp + 8]

`[ 21] 0x1423b628a: movabs rax, 0xe01ef47eb740898f`
> LOAD 64-bit constant 0xe01ef47eb740898f into rax

`[ 22] 0x1423b6294: xor ecx, ecx`
> XOR MIX — ecx, ecx (hash avalanche step)

`[ 23] 0x1423b6296: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 24] 0x1423b6299: seta cl`
> SET FLAG BYTE — cl

`[ 25] 0x1423b629c: mov rdx, rcx`
> MOV — rdx, rcx

`[ 26] 0x1423b629f: mov qword ptr [rsp + 0x10], rcx`
> MOV — qword ptr [rsp + 0x10], rcx

`[ 27] 0x1423b62a4: mov rdi, qword ptr [r12 + 0xf0]`
> LOAD VM context[0xf0] into rdi

`[ 28] 0x1423b62ac: movabs rax, 0xc23ed3d2ef28c55d`
> LOAD 64-bit constant 0xc23ed3d2ef28c55d into rax

`[ 29] 0x1423b62b6: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 30] 0x1423b62b9: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 31] 0x1423b62bc: movabs rcx, 0xee939cd56964ca01`
> LOAD 64-bit constant 0xee939cd56964ca01 into rcx

`[ 32] 0x1423b62c6: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[ 33] 0x1423b62c9: imul rcx, rdx`
> MULTIPLY — rcx, rdx (hash mixing step; produces avalanche)

`[ 34] 0x1423b62cd: movabs rax, 0xe917188ec0f2d098`
> LOAD 64-bit constant 0xe917188ec0f2d098 into rax

`[ 35] 0x1423b62d7: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 36] 0x1423b62da: setb byte ptr [rsp + 0x30]`
> SET FLAG BYTE — byte ptr [rsp + 0x30]

`[ 37] 0x1423b62df: movabs rax, 0xe917188ec0f2d097`
> LOAD 64-bit constant 0xe917188ec0f2d097 into rax

`[ 38] 0x1423b62e9: xor r9d, r9d`
> XOR MIX — r9d, r9d (hash avalanche step)

`[ 39] 0x1423b62ec: cmp r10, rax`
> COMPARE — r10, rax (condition flag setup)

`[ 40] 0x1423b62ef: seta r9b`
> SET FLAG BYTE — r9b

`[ 41] 0x1423b62f3: movabs rax, 0x4aa181959f8d4c2`
> LOAD 64-bit constant 0x4aa181959f8d4c2 into rax

`[ 42] 0x1423b62fd: xor rax, r10`
> XOR MIX — rax, r10 (hash avalanche step)

`[ 43] 0x1423b6300: sub rax, rsi`
> SUBTRACT — rax, rsi

`[ 44] 0x1423b6303: sub rax, rcx`
> SUBTRACT — rax, rcx

`[ 45] 0x1423b6306: movabs rdx, 0x2aa320d26e921274`
> LOAD 64-bit constant 0x2aa320d26e921274 into rdx

`[ 46] 0x1423b6310: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[ 47] 0x1423b6313: imul rdx, r9`
> MULTIPLY — rdx, r9 (hash mixing step; produces avalanche)

`[ 48] 0x1423b6317: add rsi, qword ptr [r12 + 0xa8]`
> ARITHMETIC ADD — rsi, qword ptr [r12 + 0xa8] (accumulator update)

`[ 49] 0x1423b631f: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 50] 0x1423b6322: add rsi, rdx`
> ARITHMETIC ADD — rsi, rdx (accumulator update)


## Chain 198: `0x1404706b6` (seed=0x5971bd276b2a95e4)

`[  1] 0x1402266a9: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1402266ad: movabs rcx, 0x3694b840ee28802a`
> LOAD 64-bit constant 0x3694b840ee28802a into rcx (K1 — VIP advancement constant)

`[  3] 0x1402266b7: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1402266ba: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1402266be: movabs rdx, 0x28ede92edfbbf0a4`
> LOAD 64-bit constant 0x28ede92edfbbf0a4 into rdx (K2 — operand mixing constant)

`[  6] 0x1402266c8: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  7] 0x1402266d0: movabs rdx, 0x61239bdf65505619`
> LOAD 64-bit constant 0x61239bdf65505619 into rdx (K2 — operand mixing constant)

`[  8] 0x1402266da: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  9] 0x1402266dd: mov qword ptr [r12 + 0x1a0], rdx`
> STORE rdx to VM context[0x1a0] (secondary operand slot)

`[ 10] 0x1402266e5: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[ 11] 0x1402266ed: movabs rax, 0x6ff98a97a6eb8bea`
> LOAD 64-bit constant 0x6ff98a97a6eb8bea into rax (K3 — next-handler jump delta)

`[ 12] 0x1402266f7: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 13] 0x1402266fa: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x6ff98a97a6eb8bea (handler transition)

`[ 14] 0x1403edfbb: jmp 0x141154f8d`
> JMP — 0x141154f8d

`[ 15] 0x141154f8d: push rbp`
> PUSH to stack — rbp

`[ 16] 0x141154f8e: mov rbp, rsp`
> MOV — rbp, rsp

`[ 17] 0x141154f91: sub rsp, 0x108`
> SUBTRACT — rsp, 0x108

`[ 18] 0x141154f98: mov r8, r12`
> MOV — r8, r12

`[ 19] 0x141154f9b: mov rax, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rax

`[ 20] 0x141154fa3: mov r14, qword ptr [r12 + 0x1a0]`
> LOAD VM context[0x1a0] into r14

`[ 21] 0x141154fab: movabs rdi, 0xd559405ecbd3cd8e`
> LOAD 64-bit constant 0xd559405ecbd3cd8e into rdi

`[ 22] 0x141154fb5: xor rdi, r14`
> XOR MIX — rdi, r14 (hash avalanche step)

`[ 23] 0x141154fb8: lea rcx, [rbp - 0x108]`
> COMPUTE EFFECTIVE ADDRESS — rcx, [rbp - 0x108]

`[ 24] 0x141154fbf: mov rdx, rcx`
> MOV — rdx, rcx

`[ 25] 0x141154fc2: sub rdx, rax`
> SUBTRACT — rdx, rax

`[ 26] 0x141154fc5: mov rsi, rdx`
> MOV — rsi, rdx

`[ 27] 0x141154fc8: sub rsi, rdi`
> SUBTRACT — rsi, rdi

`[ 28] 0x141154fcb: movabs r9, 0x94e09d17d8734d03`
> LOAD 64-bit constant 0x94e09d17d8734d03 into r9

`[ 29] 0x141154fd5: add r9, rsi`
> ARITHMETIC ADD — r9, rsi (accumulator update)

`[ 30] 0x141154fd8: movabs rsi, 0x61901705d47772f2`
> LOAD 64-bit constant 0x61901705d47772f2 into rsi

`[ 31] 0x141154fe2: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 32] 0x141154fe5: setb byte ptr [rbp - 1]`
> SET FLAG BYTE — byte ptr [rbp - 1]

`[ 33] 0x141154fe9: movabs rsi, 0x61901705d47772f1`
> LOAD 64-bit constant 0x61901705d47772f1 into rsi

`[ 34] 0x141154ff3: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 35] 0x141154ff6: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 36] 0x141154ff9: seta r15b`
> SET FLAG BYTE — r15b

`[ 37] 0x141154ffd: movabs rsi, 0x3322edee738ba1b5`
> LOAD 64-bit constant 0x3322edee738ba1b5 into rsi

`[ 38] 0x141155007: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 39] 0x14115500a: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 40] 0x14115500d: seta r10b`
> SET FLAG BYTE — r10b

`[ 41] 0x141155011: mov r13, r10`
> MOV — r13, r10

`[ 42] 0x141155014: movabs rsi, 0x3322edee738ba1b6`
> LOAD 64-bit constant 0x3322edee738ba1b6 into rsi

`[ 43] 0x14115501e: xor r10d, r10d`
> XOR MIX — r10d, r10d (hash avalanche step)

`[ 44] 0x141155021: cmp r14, rsi`
> COMPARE — r14, rsi (condition flag setup)

`[ 45] 0x141155024: setb r10b`
> SET FLAG BYTE — r10b

`[ 46] 0x141155028: mov qword ptr [rbp - 0xf8], r10`
> MOV — qword ptr [rbp - 0xf8], r10

`[ 47] 0x14115502f: mov rsi, r10`
> MOV — rsi, r10

`[ 48] 0x141155032: or rsi, r15`
> BITWISE OR — rsi, r15

`[ 49] 0x141155035: imul r9, rsi`
> MULTIPLY — r9, rsi (hash mixing step; produces avalanche)

`[ 50] 0x141155039: add rdi, rax`
> ARITHMETIC ADD — rdi, rax (accumulator update)


## Chain 199: `0x140470c5d` (seed=0xa3d5f1b958bc94d7)

`[  1] 0x140176aef: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x140176af3: movabs rcx, 0x3ff44096c63f0711`
> LOAD 64-bit constant 0x3ff44096c63f0711 into rcx (K1 — VIP advancement constant)

`[  3] 0x140176afd: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x140176b00: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x140176b04: movabs rdx, 0xef819813e245b95e`
> LOAD 64-bit constant 0xef819813e245b95e into rdx (K2 — operand mixing constant)

`[  6] 0x140176b0e: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x140176b11: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x140176b19: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x140176b21: movabs rax, 0x1c35cdafe142e512`
> LOAD 64-bit constant 0x1c35cdafe142e512 into rax (K3 — next-handler jump delta)

`[ 10] 0x140176b2b: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x140176b2e: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0x1c35cdafe142e512 (handler transition)

`[ 12] 0x1403ebebd: jmp 0x14111629a`
> JMP — 0x14111629a

`[ 13] 0x14111629a: push rbp`
> PUSH to stack — rbp

`[ 14] 0x14111629b: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x14111629e: sub rsp, 0xf0`
> SUBTRACT — rsp, 0xf0

`[ 16] 0x1411162a5: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x1403ebebd)

`[ 17] 0x1411162a9: mov qword ptr [rbp - 0x70], rax`
> MOV — qword ptr [rbp - 0x70], rax

`[ 18] 0x1411162ad: mov rax, qword ptr [r12 + 8]`
> MOV — rax, qword ptr [r12 + 8]

`[ 19] 0x1411162b2: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[ 20] 0x1411162b9: mov rcx, qword ptr [r12 + 0xa8]`
> LOAD VM context[0xa8] into rcx

`[ 21] 0x1411162c1: mov r13, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r13

`[ 22] 0x1411162c9: movabs rsi, 0xb1c1114a9d5490f4`
> LOAD 64-bit constant 0xb1c1114a9d5490f4 into rsi

`[ 23] 0x1411162d3: xor rsi, r13`
> XOR MIX — rsi, r13 (hash avalanche step)

`[ 24] 0x1411162d6: movabs rax, 0xcdec24193e1b2c0d`
> LOAD 64-bit constant 0xcdec24193e1b2c0d into rax

`[ 25] 0x1411162e0: xor r15d, r15d`
> XOR MIX — r15d, r15d (hash avalanche step)

`[ 26] 0x1411162e3: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 27] 0x1411162e6: seta r15b`
> SET FLAG BYTE — r15b

`[ 28] 0x1411162ea: movabs rax, 0x86989169923e2b15`
> LOAD 64-bit constant 0x86989169923e2b15 into rax

`[ 29] 0x1411162f4: xor r8d, r8d`
> XOR MIX — r8d, r8d (hash avalanche step)

`[ 30] 0x1411162f7: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 31] 0x1411162fa: seta r8b`
> SET FLAG BYTE — r8b

`[ 32] 0x1411162fe: mov qword ptr [rbp - 0x18], r8`
> MOV — qword ptr [rbp - 0x18], r8

`[ 33] 0x141116302: movabs rax, 0x86989169923e2b16`
> LOAD 64-bit constant 0x86989169923e2b16 into rax

`[ 34] 0x14111630c: cmp r13, rax`
> COMPARE — r13, rax (condition flag setup)

`[ 35] 0x14111630f: setb bl`
> SET FLAG BYTE — bl

`[ 36] 0x141116312: mov byte ptr [rbp - 1], bl`
> MOV — byte ptr [rbp - 1], bl

`[ 37] 0x141116315: or bl, r15b`
> BITWISE OR — bl, r15b

`[ 38] 0x141116318: lea r11, [rbp - 0xf0]`
> COMPUTE EFFECTIVE ADDRESS — r11, [rbp - 0xf0]

`[ 39] 0x14111631f: mov rdx, r11`
> MOV — rdx, r11

`[ 40] 0x141116322: sub rdx, rcx`
> SUBTRACT — rdx, rcx

`[ 41] 0x141116325: mov rdi, rdx`
> MOV — rdi, rdx

`[ 42] 0x141116328: sub rdi, rsi`
> SUBTRACT — rdi, rsi

`[ 43] 0x14111632b: movabs r9, 0x22969887a656de99`
> LOAD 64-bit constant 0x22969887a656de99 into r9

`[ 44] 0x141116335: add r9, rdi`
> ARITHMETIC ADD — r9, rdi (accumulator update)

`[ 45] 0x141116338: movzx r8d, bl`
> MOVZX — r8d, bl

`[ 46] 0x14111633c: imul r9, r8`
> MULTIPLY — r9, r8 (hash mixing step; produces avalanche)

`[ 47] 0x141116340: add rsi, rcx`
> ARITHMETIC ADD — rsi, rcx (accumulator update)

`[ 48] 0x141116343: add rsi, r9`
> ARITHMETIC ADD — rsi, r9 (accumulator update)

`[ 49] 0x141116346: mov ebx, r13d`
> MOV — ebx, r13d

`[ 50] 0x141116349: xor ebx, 0xf7150335`
> XOR MIX — ebx, 0xf7150335 (hash avalanche step)


## Chain 200: `0x1403a2c73` (seed=0x3939fb063c2686f)

`[  1] 0x1401fe419: mov rax, qword ptr [r12]`
> LOAD VIP from VM context[0x0] into rax (rax now = 0x0)

`[  2] 0x1401fe41d: movabs rcx, 0x5c3d66dd1981c8f7`
> LOAD 64-bit constant 0x5c3d66dd1981c8f7 into rcx (K1 — VIP advancement constant)

`[  3] 0x1401fe427: add rcx, rax`
> ARITHMETIC ADD — rcx, rax (accumulator update)

`[  4] 0x1401fe42a: mov qword ptr [r12], rcx`
> STORE VIP (new value = rcx)

`[  5] 0x1401fe42e: movabs rdx, 0xf4951557e5341e64`
> LOAD 64-bit constant 0xf4951557e5341e64 into rdx (K2 — operand mixing constant)

`[  6] 0x1401fe438: add rdx, rax`
> ARITHMETIC ADD — rdx, rax (accumulator update)

`[  7] 0x1401fe43b: mov qword ptr [r12 + 0x198], rdx`
> STORE rdx to VM context[0x198] (primary operand slot)

`[  8] 0x1401fe443: add rcx, qword ptr [r12 + 0xc0]`
> ARITHMETIC ADD — rcx, qword ptr [r12 + 0xc0] (accumulator update)

`[  9] 0x1401fe44b: movabs rax, 0xa02ef97282fd459f`
> LOAD 64-bit constant 0xa02ef97282fd459f into rax (K3 — next-handler jump delta)

`[ 10] 0x1401fe455: add rax, rcx`
> ARITHMETIC ADD — rax, rcx (accumulator update)

`[ 11] 0x1401fe458: jmp rax`
> JUMP TO COMPUTED ADDRESS — rax = 0xa02ef97282fd459f (handler transition)

`[ 12] 0x14041b4c8: jmp 0x1417ebd93`
> JMP — 0x1417ebd93

`[ 13] 0x1417ebd93: push rbp`
> PUSH to stack — rbp

`[ 14] 0x1417ebd94: mov rbp, rsp`
> MOV — rbp, rsp

`[ 15] 0x1417ebd97: sub rsp, 0x108`
> SUBTRACT — rsp, 0x108

`[ 16] 0x1417ebd9e: mov r13, r12`
> MOV — r13, r12

`[ 17] 0x1417ebda1: mov rdi, qword ptr [r12 + 0x48]`
> LOAD VM context[0x48] into rdi

`[ 18] 0x1417ebda6: mov qword ptr [rbp - 0xf8], rdi`
> MOV — qword ptr [rbp - 0xf8], rdi

`[ 19] 0x1417ebdad: mov rdx, qword ptr [r12 + 0x150]`
> LOAD VM context[0x150] into rdx

`[ 20] 0x1417ebdb5: mov qword ptr [rbp - 0x100], rdx`
> MOV — qword ptr [rbp - 0x100], rdx

`[ 21] 0x1417ebdbc: mov r8, qword ptr [r12 + 0x198]`
> LOAD VM context[0x198] into r8

`[ 22] 0x1417ebdc4: movabs rax, 0x97c39af3b5b0257e`
> LOAD 64-bit constant 0x97c39af3b5b0257e into rax

`[ 23] 0x1417ebdce: cmp r8, rax`
> COMPARE — r8, rax (condition flag setup)

`[ 24] 0x1417ebdd1: setb byte ptr [rbp - 0x48]`
> SET FLAG BYTE — byte ptr [rbp - 0x48]

`[ 25] 0x1417ebdd5: movabs rcx, 0x97c39af3b5b0257d`
> LOAD 64-bit constant 0x97c39af3b5b0257d into rcx

`[ 26] 0x1417ebddf: xor esi, esi`
> XOR MIX — esi, esi (hash avalanche step)

`[ 27] 0x1417ebde1: cmp r8, rcx`
> COMPARE — r8, rcx (condition flag setup)

`[ 28] 0x1417ebde4: seta sil`
> SET FLAG BYTE — sil

`[ 29] 0x1417ebde8: mov qword ptr [rbp - 0x18], rsi`
> MOV — qword ptr [rbp - 0x18], rsi

`[ 30] 0x1417ebdec: lea rax, [rbp - 0x108]`
> COMPUTE EFFECTIVE ADDRESS — rax, [rbp - 0x108]

`[ 31] 0x1417ebdf3: mov rcx, rdx`
> MOV — rcx, rdx

`[ 32] 0x1417ebdf6: sub rcx, rax`
> SUBTRACT — rcx, rax

`[ 33] 0x1417ebdf9: imul rcx, rsi`
> MULTIPLY — rcx, rsi (hash mixing step; produces avalanche)

`[ 34] 0x1417ebdfd: lea r10, [rcx + rax]`
> COMPUTE EFFECTIVE ADDRESS — r10, [rcx + rax]

`[ 35] 0x1417ebe01: mov rdx, rax`
> MOV — rdx, rax

`[ 36] 0x1417ebe04: movabs rsi, 0xae4522cc9264a790`
> LOAD 64-bit constant 0xae4522cc9264a790 into rsi

`[ 37] 0x1417ebe0e: cmp r8, rsi`
> COMPARE — r8, rsi (condition flag setup)

`[ 38] 0x1417ebe11: setb byte ptr [rbp - 2]`
> SET FLAG BYTE — byte ptr [rbp - 2]

`[ 39] 0x1417ebe15: movabs rsi, 0xae4522cc9264a78f`
> LOAD 64-bit constant 0xae4522cc9264a78f into rsi

`[ 40] 0x1417ebe1f: xor eax, eax`
> XOR MIX — eax, eax (hash avalanche step)

`[ 41] 0x1417ebe21: cmp r8, rsi`
> COMPARE — r8, rsi (condition flag setup)

`[ 42] 0x1417ebe24: seta al`
> SET FLAG BYTE — al

`[ 43] 0x1417ebe27: mov qword ptr [rbp - 0x10], rax`
> MOV — qword ptr [rbp - 0x10], rax

`[ 44] 0x1417ebe2b: mov rsi, rdi`
> MOV — rsi, rdi

`[ 45] 0x1417ebe2e: sub rsi, rdx`
> SUBTRACT — rsi, rdx

`[ 46] 0x1417ebe31: mov r9, rdx`
> MOV — r9, rdx

`[ 47] 0x1417ebe34: sub rsi, rcx`
> SUBTRACT — rsi, rcx

`[ 48] 0x1417ebe37: imul rsi, rax`
> MULTIPLY — rsi, rax (hash mixing step; produces avalanche)

`[ 49] 0x1417ebe3b: add r10, rsi`
> ARITHMETIC ADD — r10, rsi (accumulator update)

`[ 50] 0x1417ebe3e: movabs rdi, 0xe8ec38290012bc97`
> LOAD 64-bit constant 0xe8ec38290012bc97 into rdi

