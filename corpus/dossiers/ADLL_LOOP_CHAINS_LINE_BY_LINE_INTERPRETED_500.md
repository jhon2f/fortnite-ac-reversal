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

`[ 51] 0x182251c55: imul r9, rdi`
> MULTIPLY — r9, rdi (hash step)

`[ 52] 0x182251c59: mov rcx, r9`
> MOV — rcx, r9

`[ 53] 0x182251c5c: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[ 54] 0x182251c60: mov r10, r9`
> MOV — r10, r9

`[ 55] 0x182251c63: shr r10, 0x20`
> SHIFT — r10, 0x20

`[ 56] 0x182251c67: shr r10, cl`
> SHIFT — r10, cl

`[ 57] 0x182251c6a: imul rdx, r14`
> MULTIPLY — rdx, r14 (hash step)

`[ 58] 0x182251c6e: imul r11, rsi`
> MULTIPLY — r11, rsi (hash step)

`[ 59] 0x182251c72: xor r10, r9`
> XOR mix — r10, r9 (hash avalanche)

`[ 60] 0x182251c75: imul r10, rdi`
> MULTIPLY — r10, rdi (hash step)

`[ 61] 0x182251c79: xor r10, r11`
> XOR mix — r10, r11 (hash avalanche)

`[ 62] 0x182251c7c: movabs rdi, 0x7c6825b670c08e23`
> LOAD 0x7c6825b670c08e23 into rdi

`[ 63] 0x182251c86: xor rdi, r10`
> XOR mix — rdi, r10 (hash avalanche)

`[ 64] 0x182251c89: movabs rsi, 0x55c5cd8893738da7`
> LOAD 0x55c5cd8893738da7 into rsi

`[ 65] 0x182251c93: mov qword ptr [rbp - 0x90], rax`
> MOV — qword ptr [rbp - 0x90], rax

`[ 66] 0x182251c9a: mov r9, rax`
> MOV — r9, rax

`[ 67] 0x182251c9d: xor r9, rsi`
> XOR mix — r9, rsi (hash avalanche)

`[ 68] 0x182251ca0: imul r9, rsi`
> MULTIPLY — r9, rsi (hash step)

`[ 69] 0x182251ca4: mov rcx, r9`
> MOV — rcx, r9

`[ 70] 0x182251ca7: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[ 71] 0x182251cab: mov r10, r9`
> MOV — r10, r9

`[ 72] 0x182251cae: shr r10, 0x20`
> SHIFT — r10, 0x20

`[ 73] 0x182251cb2: shr r10, cl`
> SHIFT — r10, cl

`[ 74] 0x182251cb5: xor r10, r9`
> XOR mix — r10, r9 (hash avalanche)

`[ 75] 0x182251cb8: imul r10, rsi`
> MULTIPLY — r10, rsi (hash step)

`[ 76] 0x182251cbc: xor r10, r11`
> XOR mix — r10, r11 (hash avalanche)

`[ 77] 0x182251cbf: mov qword ptr [rbp - 0x40], r11`
> MOV — qword ptr [rbp - 0x40], r11

`[ 78] 0x182251cc3: movabs rcx, 0xf95dda5f82df2c84`
> LOAD 0xf95dda5f82df2c84 into rcx

`[ 79] 0x182251ccd: xor rcx, r10`
> XOR mix — rcx, r10 (hash avalanche)

`[ 80] 0x182251cd0: xor esi, esi`
> XOR mix — esi, esi (hash avalanche)

`[ 81] 0x182251cd2: or rcx, rdi`
> OR — rcx, rdi

`[ 82] 0x182251cd5: sete sil`
> SETE — sil

`[ 83] 0x182251cd9: movabs rdi, 0x3399d14d38b23acd`
> LOAD 0x3399d14d38b23acd into rdi

`[ 84] 0x182251ce3: mov r9, rax`
> MOV — r9, rax

`[ 85] 0x182251ce6: xor r9, rdi`
> XOR mix — r9, rdi (hash avalanche)

`[ 86] 0x182251ce9: imul r9, rdi`
> MULTIPLY — r9, rdi (hash step)

`[ 87] 0x182251ced: mov rcx, r9`
> MOV — rcx, r9

`[ 88] 0x182251cf0: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[ 89] 0x182251cf4: mov r10, r9`
> MOV — r10, r9

`[ 90] 0x182251cf7: shr r10, 0x20`
> SHIFT — r10, 0x20

`[ 91] 0x182251cfb: shr r10, cl`
> SHIFT — r10, cl

`[ 92] 0x182251cfe: xor r10, r9`
> XOR mix — r10, r9 (hash avalanche)

`[ 93] 0x182251d01: imul r10, rdi`
> MULTIPLY — r10, rdi (hash step)

`[ 94] 0x182251d05: xor r10, r11`
> XOR mix — r10, r11 (hash avalanche)

`[ 95] 0x182251d08: movabs rcx, 0xd622a1be71333080`
> LOAD 0xd622a1be71333080 into rcx

`[ 96] 0x182251d12: cmp r10, rcx`
> CMP — r10, rcx

`[ 97] 0x182251d15: mov eax, 0`
> MOV — eax, 0

`[ 98] 0x182251d1a: sete al`
> SETE — al

`[ 99] 0x182251d1d: and eax, esi`
> AND — eax, esi

`[100] 0x182251d1f: mov qword ptr [rbp - 0x58], rax`
> MOV — qword ptr [rbp - 0x58], rax

`[101] 0x182251d23: movabs rcx, 0xa5595ce8837daabe`
> LOAD 0xa5595ce8837daabe into rcx

`[102] 0x182251d2d: imul rax, rcx`
> MULTIPLY — rax, rcx (hash step)

`[103] 0x182251d31: add rax, qword ptr [r12 + 0x190]`
> ADD — rax, qword ptr [r12 + 0x190]

`[104] 0x182251d39: mov qword ptr [rbp - 0x178], rax`
> MOV — qword ptr [rbp - 0x178], rax

`[105] 0x182251d40: mov rax, qword ptr [r12]`
> LOAD VIP into rax (rax = 0x17fffbd3d)

`[106] 0x182251d44: mov qword ptr [rbp - 0xc8], rax`
> MOV — qword ptr [rbp - 0xc8], rax

`[107] 0x182251d4b: mov rax, qword ptr [r12 + 0x10]`
> MOV — rax, qword ptr [r12 + 0x10]

`[108] 0x182251d50: mov qword ptr [rbp - 0xf8], rax`
> MOV — qword ptr [rbp - 0xf8], rax

`[109] 0x182251d57: mov rax, qword ptr [r12 + 0x28]`
> MOV — rax, qword ptr [r12 + 0x28]

`[110] 0x182251d5c: mov qword ptr [rbp - 0x98], rax`
> MOV — qword ptr [rbp - 0x98], rax

`[111] 0x182251d63: mov rax, qword ptr [r12 + 0x30]`
> MOV — rax, qword ptr [r12 + 0x30]

`[112] 0x182251d68: mov qword ptr [rbp - 0x130], rax`
> MOV — qword ptr [rbp - 0x130], rax

`[113] 0x182251d6f: mov rax, qword ptr [r12 + 0x38]`
> MOV — rax, qword ptr [r12 + 0x38]

`[114] 0x182251d74: mov qword ptr [rbp - 0x138], rax`
> MOV — qword ptr [rbp - 0x138], rax

`[115] 0x182251d7b: mov rax, qword ptr [r12 + 0x50]`
> MOV — rax, qword ptr [r12 + 0x50]

`[116] 0x182251d80: mov qword ptr [rbp - 0x140], rax`
> MOV — qword ptr [rbp - 0x140], rax

`[117] 0x182251d87: mov rax, qword ptr [r12 + 0x68]`
> MOV — rax, qword ptr [r12 + 0x68]

`[118] 0x182251d8c: mov qword ptr [rbp - 0x148], rax`
> MOV — qword ptr [rbp - 0x148], rax

`[119] 0x182251d93: mov rax, qword ptr [r12 + 0x110]`
> MOV — rax, qword ptr [r12 + 0x110]

`[120] 0x182251d9b: mov qword ptr [rbp - 0x158], rax`
> MOV — qword ptr [rbp - 0x158], rax

`[121] 0x182251da2: mov rdi, qword ptr [r12 + 0x118]`
> MOV — rdi, qword ptr [r12 + 0x118]

`[122] 0x182251daa: mov qword ptr [rbp - 0x150], rdi`
> MOV — qword ptr [rbp - 0x150], rdi

`[123] 0x182251db1: mov rax, qword ptr [r12 + 0x130]`
> MOV — rax, qword ptr [r12 + 0x130]

`[124] 0x182251db9: mov qword ptr [rbp - 0xa8], rax`
> MOV — qword ptr [rbp - 0xa8], rax

`[125] 0x182251dc0: mov rsi, qword ptr [r12 + 0x148]`
> MOV — rsi, qword ptr [r12 + 0x148]

`[126] 0x182251dc8: mov qword ptr [rbp - 0xb8], rsi`
> MOV — qword ptr [rbp - 0xb8], rsi

`[127] 0x182251dcf: mov rax, qword ptr [r12 + 0x160]`
> MOV — rax, qword ptr [r12 + 0x160]

`[128] 0x182251dd7: mov qword ptr [rbp - 0xc0], rax`
> MOV — qword ptr [rbp - 0xc0], rax

`[129] 0x182251dde: mov rax, qword ptr [r12 + 0x168]`
> MOV — rax, qword ptr [r12 + 0x168]

`[130] 0x182251de6: mov qword ptr [rbp - 0x160], rax`
> MOV — qword ptr [rbp - 0x160], rax

`[131] 0x182251ded: mov rax, qword ptr [r12 + 0x188]`
> MOV — rax, qword ptr [r12 + 0x188]

`[132] 0x182251df5: mov qword ptr [rbp - 0x168], rax`
> MOV — qword ptr [rbp - 0x168], rax

`[133] 0x182251dfc: mov rax, qword ptr [r12 + 0x198]`
> MOV — rax, qword ptr [r12 + 0x198]

`[134] 0x182251e04: mov qword ptr [rbp - 0x170], rax`
> MOV — qword ptr [rbp - 0x170], rax

`[135] 0x182251e0b: mov rax, qword ptr [r12 + 0x1a0]`
> MOV — rax, qword ptr [r12 + 0x1a0]

`[136] 0x182251e13: mov qword ptr [rbp - 0xa0], rax`
> MOV — qword ptr [rbp - 0xa0], rax

`[137] 0x182251e1a: mov rcx, qword ptr [rdx + r8]`
> MOV — rcx, qword ptr [rdx + r8]

`[138] 0x182251e1e: lea rdx, [rcx + 0x18]`
> LEA — rdx, [rcx + 0x18]

`[139] 0x182251e22: shr rcx, 0x22`
> SHIFT — rcx, 0x22

`[140] 0x182251e26: movabs r13, 0x3ffffffff`
> LOAD 0x3ffffffff into r13

`[141] 0x182251e30: and rdx, r13`
> AND — rdx, r13

`[142] 0x182251e33: cmp rdx, 0x18`
> CMP — rdx, 0x18

`[143] 0x182251e37: adc ecx, 0`
> ADC — ecx, 0

`[144] 0x182251e3a: shl rcx, 0x22`
> SHIFT — rcx, 0x22

`[145] 0x182251e3e: sub rdx, r8`
> SUB — rdx, r8

`[146] 0x182251e41: add rdx, rcx`
> ADD — rdx, rcx

`[147] 0x182251e44: imul rdx, r14`
> MULTIPLY — rdx, r14 (hash step)

`[148] 0x182251e48: mov qword ptr [rdx + r8], rdi`
> MOV — qword ptr [rdx + r8], rdi

`[149] 0x182251e4c: mov qword ptr [rbp - 0x70], r12`
> MOV — qword ptr [rbp - 0x70], r12

`[150] 0x182251e50: sub rsi, r8`
> SUB — rsi, r8

`[151] 0x182251e53: mov r12, r8`
> MOV — r12, r8

`[152] 0x182251e56: mov qword ptr [rbp - 0x10], rsi`
> MOV — qword ptr [rbp - 0x10], rsi

`[153] 0x182251e5a: movabs rcx, 0xcce362803e3c3b67`
> LOAD 0xcce362803e3c3b67 into rcx

`[154] 0x182251e64: xor rcx, rbx`
> XOR mix — rcx, rbx (hash avalanche)

`[155] 0x182251e67: add rcx, rsi`
> ADD — rcx, rsi

`[156] 0x182251e6a: movabs rdx, 0xd4f6f87e630dfb72`
> LOAD 0xd4f6f87e630dfb72 into rdx

`[157] 0x182251e74: add rdx, rcx`
> ADD — rdx, rcx

`[158] 0x182251e77: imul rdx, r14`
> MULTIPLY — rdx, r14 (hash step)

`[159] 0x182251e7b: mov rax, qword ptr [rdx + r8]`
> MOV — rax, qword ptr [rdx + r8]

`[160] 0x182251e7f: mov rcx, rax`
> MOV — rcx, rax

`[161] 0x182251e82: and rcx, r13`
> AND — rcx, r13

`[162] 0x182251e85: mov r8, rax`
> MOV — r8, rax

`[163] 0x182251e88: shr r8, 0x22`
> SHIFT — r8, 0x22

`[164] 0x182251e8c: lea rdx, [rax + 0x3c]`
> LEA — rdx, [rax + 0x3c]

`[165] 0x182251e90: mov rsi, rax`
> MOV — rsi, rax

`[166] 0x182251e93: and rdx, r13`
> AND — rdx, r13

`[167] 0x182251e96: cmp rdx, 0x3c`
> CMP — rdx, 0x3c

`[168] 0x182251e9a: mov r9d, r8d`
> MOV — r9d, r8d

`[169] 0x182251e9d: adc r9d, 0`
> ADC — r9d, 0

`[170] 0x182251ea1: shl r9, 0x22`
> SHIFT — r9, 0x22

`[171] 0x182251ea5: sub rdx, r12`
> SUB — rdx, r12

`[172] 0x182251ea8: add rdx, r9`
> ADD — rdx, r9

`[173] 0x182251eab: imul rdx, r14`
> MULTIPLY — rdx, r14 (hash step)

`[174] 0x182251eaf: movsxd r9, dword ptr [rdx + r12]`
> MOVSXD — r9, dword ptr [rdx + r12]

`[175] 0x182251eb3: mov r10, r9`
> MOV — r10, r9

`[176] 0x182251eb6: and r10, r13`
> AND — r10, r13

`[177] 0x182251eb9: mov rdx, r9`
> MOV — rdx, r9

`[178] 0x182251ebc: add rdx, rax`
> ADD — rdx, rax

`[179] 0x182251ebf: mov r11, rdx`
> MOV — r11, rdx

`[180] 0x182251ec2: and r11, r13`
> AND — r11, r13

`[181] 0x182251ec5: mov ebx, 0x88`
> MOV — ebx, 0x88

`[182] 0x182251eca: add rdx, rbx`
> ADD — rdx, rbx

`[183] 0x182251ecd: sar r9d, 0x1f`
> SHIFT — r9d, 0x1f

`[184] 0x182251ed1: add r9d, r8d`
> ADD — r9d, r8d

`[185] 0x182251ed4: xor r15d, r15d`
> XOR mix — r15d, r15d (hash avalanche)

`[186] 0x182251ed7: cmp r10, r11`
> CMP — r10, r11

`[187] 0x182251eda: seta r15b`
> SETA — r15b

`[188] 0x182251ede: and rdx, r13`
> AND — rdx, r13

`[189] 0x182251ee1: cmp rdx, rbx`
> CMP — rdx, rbx

`[190] 0x182251ee4: adc r15d, r9d`
> ADC — r15d, r9d

`[191] 0x182251ee7: shl r15, 0x22`
> SHIFT — r15, 0x22

`[192] 0x182251eeb: sub rdx, r12`
> SUB — rdx, r12

`[193] 0x182251eee: add rdx, r15`
> ADD — rdx, r15

`[194] 0x182251ef1: imul rdx, r14`
> MULTIPLY — rdx, r14 (hash step)

`[195] 0x182251ef5: mov eax, dword ptr [rdx + r12]`
> MOV — eax, dword ptr [rdx + r12]

`[196] 0x182251ef9: mov rdx, rsi`
> MOV — rdx, rsi

`[197] 0x182251efc: add rsi, rax`
> ADD — rsi, rax

`[198] 0x182251eff: and rsi, r13`
> AND — rsi, r13

`[199] 0x182251f02: xor r9d, r9d`
> XOR mix — r9d, r9d (hash avalanche)

`[200] 0x182251f05: cmp rcx, rsi`
> CMP — rcx, rsi

`[201] 0x182251f08: seta r9b`
> SETA — r9b

`[202] 0x182251f0c: lea rcx, [rax + rdx + 0x18]`
> LEA — rcx, [rax + rdx + 0x18]

`[203] 0x182251f11: mov rdi, rdx`
> MOV — rdi, rdx

`[204] 0x182251f14: mov qword ptr [rbp - 0x28], rdx`
> MOV — qword ptr [rbp - 0x28], rdx

`[205] 0x182251f18: mov rdx, rax`
> MOV — rdx, rax

`[206] 0x182251f1b: mov qword ptr [rbp - 0x78], rax`
> MOV — qword ptr [rbp - 0x78], rax

`[207] 0x182251f1f: and rcx, r13`
> AND — rcx, r13

`[208] 0x182251f22: cmp rcx, 0x18`
> CMP — rcx, 0x18

`[209] 0x182251f26: mov r10d, r9d`
> MOV — r10d, r9d

`[210] 0x182251f29: adc r10d, r8d`
> ADC — r10d, r8d

`[211] 0x182251f2c: shl r10, 0x22`
> SHIFT — r10, 0x22

`[212] 0x182251f30: sub rcx, r12`
> SUB — rcx, r12

`[213] 0x182251f33: add rcx, r10`
> ADD — rcx, r10

`[214] 0x182251f36: imul rcx, r14`
> MULTIPLY — rcx, r14 (hash step)

`[215] 0x182251f3a: mov eax, dword ptr [rcx + r12]`
> MOV — eax, dword ptr [rcx + r12]

`[216] 0x182251f3e: lea r11, [rdx + rdi]`
> LEA — r11, [rdx + rdi]

`[217] 0x182251f42: add r11, 0x20`
> ADD — r11, 0x20

`[218] 0x182251f46: and r11, r13`
> AND — r11, r13

`[219] 0x182251f49: cmp r11, 0x20`
> CMP — r11, 0x20

`[220] 0x182251f4d: mov r10d, r9d`
> MOV — r10d, r9d

`[221] 0x182251f50: adc r10d, r8d`
> ADC — r10d, r8d

`[222] 0x182251f53: shl r10, 0x22`
> SHIFT — r10, 0x22

`[223] 0x182251f57: movabs r15, 0xe4d246b4ab9cda33`
> LOAD 0xe4d246b4ab9cda33 into r15

`[224] 0x182251f61: mov r13, rax`
> MOV — r13, rax

`[225] 0x182251f64: xor r13, r15`
> XOR mix — r13, r15 (hash avalanche)

`[226] 0x182251f67: imul r13, r15`
> MULTIPLY — r13, r15 (hash step)

`[227] 0x182251f6b: mov rcx, r13`
> MOV — rcx, r13

`[228] 0x182251f6e: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[229] 0x182251f72: mov rbx, r13`
> MOV — rbx, r13

`[230] 0x182251f75: shr rbx, 0x20`
> SHIFT — rbx, 0x20

`[231] 0x182251f79: shr rbx, cl`
> SHIFT — rbx, cl

`[232] 0x182251f7c: or r10, r11`
> OR — r10, r11

`[233] 0x182251f7f: xor rbx, r13`
> XOR mix — rbx, r13 (hash avalanche)

`[234] 0x182251f82: imul rbx, r15`
> MULTIPLY — rbx, r15 (hash step)

`[235] 0x182251f86: movabs r11, 0x6d6caa8eced375d9`
> LOAD 0x6d6caa8eced375d9 into r11

`[236] 0x182251f90: mov r15, rax`
> MOV — r15, rax

`[237] 0x182251f93: xor r15, r11`
> XOR mix — r15, r11 (hash avalanche)

`[238] 0x182251f96: imul r15, r11`
> MULTIPLY — r15, r11 (hash step)

`[239] 0x182251f9a: mov rcx, r15`
> MOV — rcx, r15

`[240] 0x182251f9d: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[241] 0x182251fa1: mov rdx, r15`
> MOV — rdx, r15

`[242] 0x182251fa4: shr rdx, 0x20`
> SHIFT — rdx, 0x20

`[243] 0x182251fa8: shr rdx, cl`
> SHIFT — rdx, cl

`[244] 0x182251fab: xor rdx, r15`
> XOR mix — rdx, r15 (hash avalanche)

`[245] 0x182251fae: imul rdx, r11`
> MULTIPLY — rdx, r11 (hash step)

`[246] 0x182251fb2: xor rbx, rdx`
> XOR mix — rbx, rdx (hash avalanche)

`[247] 0x182251fb5: mov rdi, rdx`
> MOV — rdi, rdx

`[248] 0x182251fb8: movabs r11, 0xfacd77fe5e2cb1`
> LOAD 0xfacd77fe5e2cb1 into r11

`[249] 0x182251fc2: xor r11, rbx`
> XOR mix — r11, rbx (hash avalanche)

`[250] 0x182251fc5: movabs rbx, 0x1b339195cabb31ab`
> LOAD 0x1b339195cabb31ab into rbx

`[251] 0x182251fcf: mov r15, rax`
> MOV — r15, rax

`[252] 0x182251fd2: mov rdx, rax`
> MOV — rdx, rax

`[253] 0x182251fd5: mov qword ptr [rbp - 0xb0], rax`
> MOV — qword ptr [rbp - 0xb0], rax

`[254] 0x182251fdc: xor r15, rbx`
> XOR mix — r15, rbx (hash avalanche)

`[255] 0x182251fdf: imul r15, rbx`
> MULTIPLY — r15, rbx (hash step)

`[256] 0x182251fe3: mov rcx, r15`
> MOV — rcx, r15

`[257] 0x182251fe6: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[258] 0x182251fea: mov r13, r15`
> MOV — r13, r15

`[259] 0x182251fed: shr r13, 0x20`
> SHIFT — r13, 0x20

`[260] 0x182251ff1: shr r13, cl`
> SHIFT — r13, cl

`[261] 0x182251ff4: xor r13, r15`
> XOR mix — r13, r15 (hash avalanche)

`[262] 0x182251ff7: imul r13, rbx`
> MULTIPLY — r13, rbx (hash step)

`[263] 0x182251ffb: xor r13, rdi`
> XOR mix — r13, rdi (hash avalanche)

`[264] 0x182251ffe: mov qword ptr [rbp - 0x60], rdi`
> MOV — qword ptr [rbp - 0x60], rdi

`[265] 0x182252002: movabs rcx, 0x778a54bf97f38dac`
> LOAD 0x778a54bf97f38dac into rcx

`[266] 0x18225200c: xor rcx, r13`
> XOR mix — rcx, r13 (hash avalanche)

`[267] 0x18225200f: lea r13, [rbp - 0x180]`
> LEA — r13, [rbp - 0x180]

`[268] 0x182252016: mov r15, r13`
> MOV — r15, r13

`[269] 0x182252019: sub r15, r10`
> SUB — r15, r10

`[270] 0x18225201c: sub r10, r12`
> SUB — r10, r12

`[271] 0x18225201f: xor ebx, ebx`
> XOR mix — ebx, ebx (hash avalanche)

`[272] 0x182252021: or rcx, r11`
> OR — rcx, r11

`[273] 0x182252024: sete bl`
> SETE — bl

`[274] 0x182252027: movabs r11, 0xb9d6324bb65253a9`
> LOAD 0xb9d6324bb65253a9 into r11

`[275] 0x182252031: xor rdx, r11`
> XOR mix — rdx, r11 (hash avalanche)

`[276] 0x182252034: imul rdx, r11`
> MULTIPLY — rdx, r11 (hash step)

`[277] 0x182252038: mov rcx, rdx`
> MOV — rcx, rdx

`[278] 0x18225203b: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[279] 0x18225203f: mov rax, rdx`
> MOV — rax, rdx

`[280] 0x182252042: shr rax, 0x20`
> SHIFT — rax, 0x20

`[281] 0x182252046: shr rax, cl`
> SHIFT — rax, cl

`[282] 0x182252049: xor rax, rdx`
> XOR mix — rax, rdx (hash avalanche)

`[283] 0x18225204c: imul rax, r11`
> MULTIPLY — rax, r11 (hash step)

`[284] 0x182252050: xor rax, rdi`
> XOR mix — rax, rdi (hash avalanche)

`[285] 0x182252053: movabs rcx, 0xdae23b77641991a5`
> LOAD 0xdae23b77641991a5 into rcx

`[286] 0x18225205d: cmp rax, rcx`
> CMP — rax, rcx

`[287] 0x182252060: mov edi, 0`
> MOV — edi, 0

`[288] 0x182252065: sete dil`
> SETE — dil

`[289] 0x182252069: and edi, ebx`
> AND — edi, ebx

`[290] 0x18225206b: imul r15, rdi`
> MULTIPLY — r15, rdi (hash step)

`[291] 0x18225206f: add r15, r10`
> ADD — r15, r10

`[292] 0x182252072: imul r15, r14`
> MULTIPLY — r15, r14 (hash step)

`[293] 0x182252076: mov r12, qword ptr [rbp - 0x28]`
> MOV — r12, qword ptr [rbp - 0x28]

`[294] 0x18225207a: mov rax, qword ptr [rbp - 0x78]`
> MOV — rax, qword ptr [rbp - 0x78]

`[295] 0x18225207e: add rax, r12`
> ADD — rax, r12

`[296] 0x182252081: add rax, 0x1c`
> ADD — rax, 0x1c

`[297] 0x182252085: movabs rcx, 0x3ffffffff`
> LOAD 0x3ffffffff into rcx

`[298] 0x18225208f: and rax, rcx`
> AND — rax, rcx

`[299] 0x182252092: cmp rax, rsi`
> CMP — rax, rsi

`[300] 0x182252095: mov ecx, r9d`
> MOV — ecx, r9d

`[301] 0x182252098: adc ecx, r8d`
> ADC — ecx, r8d

`[302] 0x18225209b: shl rcx, 0x22`
> SHIFT — rcx, 0x22

`[303] 0x18225209f: or rcx, rax`
> OR — rcx, rax

`[304] 0x1822520a2: mov rdx, r13`
> MOV — rdx, r13

`[305] 0x1822520a5: sub rdx, rcx`
> SUB — rdx, rcx

`[306] 0x1822520a8: lea rax, [rbp - 0xd0]`
> LEA — rax, [rbp - 0xd0]

`[307] 0x1822520af: sub rcx, rax`
> SUB — rcx, rax

`[308] 0x1822520b2: imul rdx, rdi`
> MULTIPLY — rdx, rdi (hash step)

`[309] 0x1822520b6: mov qword ptr [rbp - 0x48], rdi`
> MOV — qword ptr [rbp - 0x48], rdi

`[310] 0x1822520ba: add rdx, rcx`
> ADD — rdx, rcx

`[311] 0x1822520bd: movabs rax, 0xc58c9f769948d3f4`
> LOAD 0xc58c9f769948d3f4 into rax

`[312] 0x1822520c7: mov rbx, qword ptr [rbp - 0x68]`
> MOV — rbx, qword ptr [rbp - 0x68]

`[313] 0x1822520cb: xor rax, rbx`
> XOR mix — rax, rbx (hash avalanche)

`[314] 0x1822520ce: mov rsi, r13`
> MOV — rsi, r13

`[315] 0x1822520d1: sub rsi, qword ptr [rbp - 0xb8]`
> SUB — rsi, qword ptr [rbp - 0xb8]

`[316] 0x1822520d8: mov qword ptr [rbp - 0x50], rsi`
> MOV — qword ptr [rbp - 0x50], rsi

`[317] 0x1822520dc: sub rsi, rax`
> SUB — rsi, rax

`[318] 0x1822520df: movabs r10, 0x2266fa773b86eba5`
> LOAD 0x2266fa773b86eba5 into r10

`[319] 0x1822520e9: add r10, rsi`
> ADD — r10, rsi

`[320] 0x1822520ec: add rax, qword ptr [rbp - 0x10]`
> ADD — rax, qword ptr [rbp - 0x10]

`[321] 0x1822520f0: movabs r11, 0xdd990588c479145b`
> LOAD 0xdd990588c479145b into r11

`[322] 0x1822520fa: add r11, rax`
> ADD — r11, rax

`[323] 0x1822520fd: imul r10, rdi`
> MULTIPLY — r10, rdi (hash step)

`[324] 0x182252101: add r11, r10`
> ADD — r11, r10

`[325] 0x182252104: lea r10, [rbp - 0xd0]`
> LEA — r10, [rbp - 0xd0]

`[326] 0x18225210b: mov eax, dword ptr [r15 + r10]`
> MOV — eax, dword ptr [r15 + r10]

`[327] 0x18225210f: mov qword ptr [rbp - 0x38], rax`
> MOV — qword ptr [rbp - 0x38], rax

`[328] 0x182252113: mov qword ptr [rbp - 0x20], r14`
> MOV — qword ptr [rbp - 0x20], r14

`[329] 0x182252117: imul rdx, r14`
> MULTIPLY — rdx, r14 (hash step)

`[330] 0x18225211b: mov eax, dword ptr [rdx + r10]`
> MOV — eax, dword ptr [rdx + r10]

`[331] 0x18225211f: imul r11, r14`
> MULTIPLY — r11, r14 (hash step)

`[332] 0x182252123: mov rdi, r12`
> MOV — rdi, r12

`[333] 0x182252126: lea rdx, [rax + r12]`
> LEA — rdx, [rax + r12]

`[334] 0x18225212a: movabs r12, 0x3ffffffff`
> LOAD 0x3ffffffff into r12

`[335] 0x182252134: and rdx, r12`
> AND — rdx, r12

`[336] 0x182252137: cmp rdx, rax`
> CMP — rdx, rax

`[337] 0x18225213a: mov eax, r8d`
> MOV — eax, r8d

`[338] 0x18225213d: mov r14, r8`
> MOV — r14, r8

`[339] 0x182252140: adc eax, 0`
> ADC — eax, 0

`[340] 0x182252143: shl rax, 0x22`
> SHIFT — rax, 0x22

`[341] 0x182252147: or rax, rdx`
> OR — rax, rdx

`[342] 0x18225214a: movabs rdx, 0x60dca6c20fb9e398`
> LOAD 0x60dca6c20fb9e398 into rdx

`[343] 0x182252154: xor esi, esi`
> XOR mix — esi, esi (hash avalanche)

`[344] 0x182252156: mov r15, rbx`
> MOV — r15, rbx

`[345] 0x182252159: cmp rbx, rdx`
> CMP — rbx, rdx

`[346] 0x18225215c: setb sil`
> SETB — sil

`[347] 0x182252160: mov qword ptr [rbp - 0x88], rsi`
> MOV — qword ptr [rbp - 0x88], rsi

`[348] 0x182252167: movabs rdx, 0x60dca6c20fb9e397`
> LOAD 0x60dca6c20fb9e397 into rdx

`[349] 0x182252171: xor ecx, ecx`
> XOR mix — ecx, ecx (hash avalanche)

`[350] 0x182252173: cmp rbx, rdx`
> CMP — rbx, rdx

`[351] 0x182252176: seta cl`
> SETA — cl

`[352] 0x182252179: mov qword ptr [rbp - 0x18], rcx`
> MOV — qword ptr [rbp - 0x18], rcx

`[353] 0x18225217d: mov qword ptr [r11 + r10], rax`
> MOV — qword ptr [r11 + r10], rax

`[354] 0x182252181: movabs rax, 0x5487888e55bd49f2`
> LOAD 0x5487888e55bd49f2 into rax

`[355] 0x18225218b: inc rax`
> INC — rax

`[356] 0x18225218e: imul rax, qword ptr [rbp - 0x30]`
> MULTIPLY — rax, qword ptr [rbp - 0x30] (hash step)

`[357] 0x182252193: movabs rdx, 0x7ffffffff`
> LOAD 0x7ffffffff into rdx

`[358] 0x18225219d: mov rsi, rax`
> MOV — rsi, rax

`[359] 0x1822521a0: and rsi, rdx`
> AND — rsi, rdx

`[360] 0x1822521a3: movabs r11, 0x1817a68807ec1c4c`
> LOAD 0x1817a68807ec1c4c into r11

`[361] 0x1822521ad: imul r11, qword ptr [rbp - 0x98]`
> MULTIPLY — r11, qword ptr [rbp - 0x98] (hash step)

`[362] 0x1822521b5: lea rbx, [r11 + rax]`
> LEA — rbx, [r11 + rax]

`[363] 0x1822521b9: and rbx, rdx`
> AND — rbx, rdx

`[364] 0x1822521bc: shr r11, 0x23`
> SHIFT — r11, 0x23

`[365] 0x1822521c0: shr rax, 0x23`
> SHIFT — rax, 0x23

`[366] 0x1822521c4: cmp rbx, rsi`
> CMP — rbx, rsi

`[367] 0x1822521c7: adc eax, r11d`
> ADC — eax, r11d

`[368] 0x1822521ca: shl rax, 0x23`
> SHIFT — rax, 0x23

`[369] 0x1822521ce: sub rbx, r10`
> SUB — rbx, r10

`[370] 0x1822521d1: add rbx, rax`
> ADD — rbx, rax

`[371] 0x1822521d4: imul rbx, rcx`
> MULTIPLY — rbx, rcx (hash step)

`[372] 0x1822521d8: add rbx, r10`
> ADD — rbx, r10

`[373] 0x1822521db: mov r8, r10`
> MOV — r8, r10

`[374] 0x1822521de: mov rax, qword ptr [rbp - 0x78]`
> MOV — rax, qword ptr [rbp - 0x78]

`[375] 0x1822521e2: add rax, rdi`
> ADD — rax, rdi

`[376] 0x1822521e5: add rax, 0x24`
> ADD — rax, 0x24

`[377] 0x1822521e9: mov rdx, rdi`
> MOV — rdx, rdi

`[378] 0x1822521ec: and rax, r12`
> AND — rax, r12

`[379] 0x1822521ef: cmp rax, 0x24`
> CMP — rax, 0x24

`[380] 0x1822521f3: mov rcx, r14`
> MOV — rcx, r14

`[381] 0x1822521f6: adc r9d, ecx`
> ADC — r9d, ecx

`[382] 0x1822521f9: shl r9, 0x22`
> SHIFT — r9, 0x22

`[383] 0x1822521fd: or r9, rax`
> OR — r9, rax

`[384] 0x182252200: sub r13, r9`
> SUB — r13, r9

`[385] 0x182252203: mov r11, qword ptr [rbp - 0x48]`
> MOV — r11, qword ptr [rbp - 0x48]

`[386] 0x182252207: imul r13, r11`
> MULTIPLY — r13, r11 (hash step)

`[387] 0x18225220b: sub r9, rbx`
> SUB — r9, rbx

`[388] 0x18225220e: add r9, r13`
> ADD — r9, r13

`[389] 0x182252211: mov r14, qword ptr [rbp - 0x20]`
> MOV — r14, qword ptr [rbp - 0x20]

`[390] 0x182252215: imul r9, r14`
> MULTIPLY — r9, r14 (hash step)

`[391] 0x182252219: mov edi, dword ptr [r9 + rbx]`
> MOV — edi, dword ptr [r9 + rbx]

`[392] 0x18225221d: movabs rax, 0x3ad20d85983547ad`
> LOAD 0x3ad20d85983547ad into rax

`[393] 0x182252227: xor rax, r15`
> XOR mix — rax, r15 (hash avalanche)

`[394] 0x18225222a: mov r10, qword ptr [rbp - 0x50]`
> MOV — r10, qword ptr [rbp - 0x50]

`[395] 0x18225222e: mov rsi, r10`
> MOV — rsi, r10

`[396] 0x182252231: sub rsi, rax`
> SUB — rsi, rax

`[397] 0x182252234: movabs r9, 0xdd3868843afb7764`
> LOAD 0xdd3868843afb7764 into r9

`[398] 0x18225223e: add r9, rsi`
> ADD — r9, rsi

`[399] 0x182252241: mov r13, qword ptr [rbp - 0x10]`
> MOV — r13, qword ptr [rbp - 0x10]

`[400] 0x182252245: add rax, r13`
> ADD — rax, r13

`[401] 0x182252248: movabs rsi, 0x22c7977bc504889c`
> LOAD 0x22c7977bc504889c into rsi

`[402] 0x182252252: add rsi, rax`
> ADD — rsi, rax

`[403] 0x182252255: imul r9, r11`
> MULTIPLY — r9, r11 (hash step)

`[404] 0x182252259: mov rbx, r11`
> MOV — rbx, r11

`[405] 0x18225225c: add rsi, r9`
> ADD — rsi, r9

`[406] 0x18225225f: imul rsi, r14`
> MULTIPLY — rsi, r14 (hash step)

`[407] 0x182252263: mov r11, rdx`
> MOV — r11, rdx

`[408] 0x182252266: lea rax, [rdi + rdx]`
> LEA — rax, [rdi + rdx]

`[409] 0x18225226a: and rax, r12`
> AND — rax, r12

`[410] 0x18225226d: mov rdx, r12`
> MOV — rdx, r12

`[411] 0x182252270: cmp rax, rdi`
> CMP — rax, rdi

`[412] 0x182252273: mov r9d, ecx`
> MOV — r9d, ecx

`[413] 0x182252276: mov r12, rcx`
> MOV — r12, rcx

`[414] 0x182252279: adc r9d, 0`
> ADC — r9d, 0

`[415] 0x18225227d: shl r9, 0x22`
> SHIFT — r9, 0x22

`[416] 0x182252281: or r9, rax`
> OR — r9, rax

`[417] 0x182252284: mov qword ptr [rsi + r8], r9`
> MOV — qword ptr [rsi + r8], r9

`[418] 0x182252288: movabs rax, 0x72cd83f7607e76a4`
> LOAD 0x72cd83f7607e76a4 into rax

`[419] 0x182252292: xor rax, r15`
> XOR mix — rax, r15 (hash avalanche)

`[420] 0x182252295: mov rsi, r10`
> MOV — rsi, r10

`[421] 0x182252298: mov rcx, r10`
> MOV — rcx, r10

`[422] 0x18225229b: sub rsi, rax`
> SUB — rsi, rax

`[423] 0x18225229e: movabs r9, 0x9527e6f6c2b04865`
> LOAD 0x9527e6f6c2b04865 into r9

`[424] 0x1822522a8: add r9, rsi`
> ADD — r9, rsi

`[425] 0x1822522ab: add rax, r13`
> ADD — rax, r13

`[426] 0x1822522ae: movabs rsi, 0x6ad819093d4fb79b`
> LOAD 0x6ad819093d4fb79b into rsi

`[427] 0x1822522b8: add rsi, rax`
> ADD — rsi, rax

`[428] 0x1822522bb: imul r9, rbx`
> MULTIPLY — r9, rbx (hash step)

`[429] 0x1822522bf: add rsi, r9`
> ADD — rsi, r9

`[430] 0x1822522c2: mov r9, qword ptr [rbp - 0x38]`
> MOV — r9, qword ptr [rbp - 0x38]

`[431] 0x1822522c6: lea rax, [r9 + r11]`
> LEA — rax, [r9 + r11]

`[432] 0x1822522ca: and rax, rdx`
> AND — rax, rdx

`[433] 0x1822522cd: imul rsi, r14`
> MULTIPLY — rsi, r14 (hash step)

`[434] 0x1822522d1: cmp rax, r9`
> CMP — rax, r9

`[435] 0x1822522d4: adc r12d, 0`
> ADC — r12d, 0

`[436] 0x1822522d8: shl r12, 0x22`
> SHIFT — r12, 0x22

`[437] 0x1822522dc: or r12, rax`
> OR — r12, rax

`[438] 0x1822522df: mov qword ptr [rbp - 0xe0], r12`
> MOV — qword ptr [rbp - 0xe0], r12

`[439] 0x1822522e6: mov qword ptr [rsi + r8], r12`
> MOV — qword ptr [rsi + r8], r12

`[440] 0x1822522ea: movabs rax, 0xb60bb2b3578a2a0a`
> LOAD 0xb60bb2b3578a2a0a into rax

`[441] 0x1822522f4: xor rax, r15`
> XOR mix — rax, r15 (hash avalanche)

`[442] 0x1822522f7: add rax, r13`
> ADD — rax, r13

`[443] 0x1822522fa: movabs r9, 0xfaeff1f46b356119`
> LOAD 0xfaeff1f46b356119 into r9

`[444] 0x182252304: add r9, rax`
> ADD — r9, rax

`[445] 0x182252307: movabs rax, 0xff94c522fd5a0895`
> LOAD 0xff94c522fd5a0895 into rax

`[446] 0x182252311: xor rax, r15`
> XOR mix — rax, r15 (hash avalanche)

`[447] 0x182252314: sub rcx, rax`
> SUB — rcx, rax

`[448] 0x182252317: movabs rsi, 0x187ea0235f94367c`
> LOAD 0x187ea0235f94367c into rsi

`[449] 0x182252321: add rsi, rcx`
> ADD — rsi, rcx

`[450] 0x182252324: add rax, r13`
> ADD — rax, r13

`[451] 0x182252327: mov r12, qword ptr [rbp - 0x18]`
> MOV — r12, qword ptr [rbp - 0x18]

`[452] 0x18225232b: imul r9, r12`
> MULTIPLY — r9, r12 (hash step)

`[453] 0x18225232f: sub rax, r9`
> SUB — rax, r9

`[454] 0x182252332: movabs rcx, 0xe7815fdca06bc984`
> LOAD 0xe7815fdca06bc984 into rcx

`[455] 0x18225233c: add rcx, rax`
> ADD — rcx, rax

`[456] 0x18225233f: imul rsi, rbx`
> MULTIPLY — rsi, rbx (hash step)

`[457] 0x182252343: add rcx, rsi`
> ADD — rcx, rsi

`[458] 0x182252346: add r9, r8`
> ADD — r9, r8

`[459] 0x182252349: imul rcx, r14`
> MULTIPLY — rcx, r14 (hash step)

`[460] 0x18225234d: mov rcx, qword ptr [rcx + r9]`
> MOV — rcx, qword ptr [rcx + r9]

`[461] 0x182252351: mov qword ptr [rbp - 0x50], rcx`
> MOV — qword ptr [rbp - 0x50], rcx

`[462] 0x182252355: mov qword ptr [rbp - 0x110], rdi`
> MOV — qword ptr [rbp - 0x110], rdi

`[463] 0x18225235c: lea rax, [rcx + rdi]`
> LEA — rax, [rcx + rdi]

`[464] 0x182252360: movabs rdx, 0x7ffffffff`
> LOAD 0x7ffffffff into rdx

`[465] 0x18225236a: and rax, rdx`
> AND — rax, rdx

`[466] 0x18225236d: shr rcx, 0x23`
> SHIFT — rcx, 0x23

`[467] 0x182252371: mov qword ptr [rbp - 0x120], rcx`
> MOV — qword ptr [rbp - 0x120], rcx

`[468] 0x182252378: cmp rdi, rax`
> CMP — rdi, rax

`[469] 0x18225237b: mov rdx, rax`
> MOV — rdx, rax

`[470] 0x18225237e: mov qword ptr [rbp - 0x108], rax`
> MOV — qword ptr [rbp - 0x108], rax

`[471] 0x182252385: mov eax, 0`
> MOV — eax, 0

`[472] 0x18225238a: seta al`
> SETA — al

`[473] 0x18225238d: mov qword ptr [rbp - 0x118], rax`
> MOV — qword ptr [rbp - 0x118], rax

`[474] 0x182252394: add eax, ecx`
> ADD — eax, ecx

`[475] 0x182252396: shl rax, 0x23`
> SHIFT — rax, 0x23

`[476] 0x18225239a: or rax, rdx`
> OR — rax, rdx

`[477] 0x18225239d: mov rcx, qword ptr [rbp - 0x88]`
> MOV — rcx, qword ptr [rbp - 0x88]

`[478] 0x1822523a4: or rcx, r14`
> OR — rcx, r14

`[479] 0x1822523a7: mov rdx, r8`
> MOV — rdx, r8

`[480] 0x1822523aa: sub rdx, rax`
> SUB — rdx, rax

`[481] 0x1822523ad: imul rdx, rcx`
> MULTIPLY — rdx, rcx (hash step)

`[482] 0x1822523b1: movzx r8d, byte ptr [rdx + rax]`
> MOVZX — r8d, byte ptr [rdx + rax]

`[483] 0x1822523b6: movabs rax, 0xb9d89bb6e2a57497`
> LOAD 0xb9d89bb6e2a57497 into rax

`[484] 0x1822523c0: mov rdi, qword ptr [rbp - 0x90]`
> MOV — rdi, qword ptr [rbp - 0x90]

`[485] 0x1822523c7: mov rsi, rdi`
> MOV — rsi, rdi

`[486] 0x1822523ca: xor rsi, rax`
> XOR mix — rsi, rax (hash avalanche)

`[487] 0x1822523cd: imul rsi, rax`
> MULTIPLY — rsi, rax (hash step)

`[488] 0x1822523d1: mov rcx, rsi`
> MOV — rcx, rsi

`[489] 0x1822523d4: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[490] 0x1822523d8: mov rdx, rsi`
> MOV — rdx, rsi

`[491] 0x1822523db: shr rdx, 0x20`
> SHIFT — rdx, 0x20

`[492] 0x1822523df: shr rdx, cl`
> SHIFT — rdx, cl

`[493] 0x1822523e2: xor rdx, rsi`
> XOR mix — rdx, rsi (hash avalanche)

`[494] 0x1822523e5: imul rdx, rax`
> MULTIPLY — rdx, rax (hash step)

`[495] 0x1822523e9: xor rdx, qword ptr [rbp - 0x40]`
> XOR mix — rdx, qword ptr [rbp - 0x40] (hash avalanche)

`[496] 0x1822523ed: mov qword ptr [rbp - 0x128], rdx`
> MOV — qword ptr [rbp - 0x128], rdx

`[497] 0x1822523f4: movabs rax, 0xaaa6efd77fdf9bd2`
> LOAD 0xaaa6efd77fdf9bd2 into rax

`[498] 0x1822523fe: add rax, rdx`
> ADD — rax, rdx

`[499] 0x182252401: imul rax, qword ptr [rbp - 0x58]`
> MULTIPLY — rax, qword ptr [rbp - 0x58] (hash step)

`[500] 0x182252406: mov ecx, edi`
> MOV — ecx, edi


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

`[ 51] 0x1822f64e9: and rax, rcx`
> AND — rax, rcx

`[ 52] 0x1822f64ec: lea rbx, [rbp - 0x250]`
> LEA — rbx, [rbp - 0x250]

`[ 53] 0x1822f64f3: sub rax, rbx`
> SUB — rax, rbx

`[ 54] 0x1822f64f6: add rax, rsi`
> ADD — rax, rsi

`[ 55] 0x1822f64f9: mov ecx, edi`
> MOV — ecx, edi

`[ 56] 0x1822f64fb: movabs rdx, 0x9d2e524ae525c6b3`
> LOAD 0x9d2e524ae525c6b3 into rdx

`[ 57] 0x1822f6505: mov rsi, rcx`
> MOV — rsi, rcx

`[ 58] 0x1822f6508: mov r11, rcx`
> MOV — r11, rcx

`[ 59] 0x1822f650b: xor rsi, rdx`
> XOR mix — rsi, rdx (hash avalanche)

`[ 60] 0x1822f650e: imul rsi, rdx`
> MULTIPLY — rsi, rdx (hash step)

`[ 61] 0x1822f6512: mov rcx, rsi`
> MOV — rcx, rsi

`[ 62] 0x1822f6515: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[ 63] 0x1822f6519: mov r10, rsi`
> MOV — r10, rsi

`[ 64] 0x1822f651c: shr r10, 0x20`
> SHIFT — r10, 0x20

`[ 65] 0x1822f6520: shr r10, cl`
> SHIFT — r10, cl

`[ 66] 0x1822f6523: movabs rdi, 0xebb6ae65b9936563`
> LOAD 0xebb6ae65b9936563 into rdi

`[ 67] 0x1822f652d: mov r8, r11`
> MOV — r8, r11

`[ 68] 0x1822f6530: xor r8, rdi`
> XOR mix — r8, rdi (hash avalanche)

`[ 69] 0x1822f6533: imul r8, rdi`
> MULTIPLY — r8, rdi (hash step)

`[ 70] 0x1822f6537: mov rcx, r8`
> MOV — rcx, r8

`[ 71] 0x1822f653a: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[ 72] 0x1822f653e: mov r9, r8`
> MOV — r9, r8

`[ 73] 0x1822f6541: shr r9, 0x20`
> SHIFT — r9, 0x20

`[ 74] 0x1822f6545: shr r9, cl`
> SHIFT — r9, cl

`[ 75] 0x1822f6548: xor r10, rsi`
> XOR mix — r10, rsi (hash avalanche)

`[ 76] 0x1822f654b: imul r10, rdx`
> MULTIPLY — r10, rdx (hash step)

`[ 77] 0x1822f654f: xor r9, r8`
> XOR mix — r9, r8 (hash avalanche)

`[ 78] 0x1822f6552: imul r9, rdi`
> MULTIPLY — r9, rdi (hash step)

`[ 79] 0x1822f6556: xor r9, r10`
> XOR mix — r9, r10 (hash avalanche)

`[ 80] 0x1822f6559: movabs rdx, 0xed89c08734632527`
> LOAD 0xed89c08734632527 into rdx

`[ 81] 0x1822f6563: xor rdx, r9`
> XOR mix — rdx, r9 (hash avalanche)

`[ 82] 0x1822f6566: movabs rsi, 0x5b9d8dd353b16c9d`
> LOAD 0x5b9d8dd353b16c9d into rsi

`[ 83] 0x1822f6570: mov qword ptr [rbp - 0x140], r11`
> MOV — qword ptr [rbp - 0x140], r11

`[ 84] 0x1822f6577: mov rdi, r11`
> MOV — rdi, r11

`[ 85] 0x1822f657a: xor rdi, rsi`
> XOR mix — rdi, rsi (hash avalanche)

`[ 86] 0x1822f657d: imul rdi, rsi`
> MULTIPLY — rdi, rsi (hash step)

`[ 87] 0x1822f6581: mov rcx, rdi`
> MOV — rcx, rdi

`[ 88] 0x1822f6584: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[ 89] 0x1822f6588: mov r8, rdi`
> MOV — r8, rdi

`[ 90] 0x1822f658b: shr r8, 0x20`
> SHIFT — r8, 0x20

`[ 91] 0x1822f658f: shr r8, cl`
> SHIFT — r8, cl

`[ 92] 0x1822f6592: xor r8, rdi`
> XOR mix — r8, rdi (hash avalanche)

`[ 93] 0x1822f6595: imul r8, rsi`
> MULTIPLY — r8, rsi (hash step)

`[ 94] 0x1822f6599: xor r8, r10`
> XOR mix — r8, r10 (hash avalanche)

`[ 95] 0x1822f659c: mov qword ptr [rbp - 0x58], r10`
> MOV — qword ptr [rbp - 0x58], r10

`[ 96] 0x1822f65a0: movabs rsi, 0x82b3f6018b2cb724`
> LOAD 0x82b3f6018b2cb724 into rsi

`[ 97] 0x1822f65aa: xor rsi, r8`
> XOR mix — rsi, r8 (hash avalanche)

`[ 98] 0x1822f65ad: xor edi, edi`
> XOR mix — edi, edi (hash avalanche)

`[ 99] 0x1822f65af: or rsi, rdx`
> OR — rsi, rdx

`[100] 0x1822f65b2: sete dil`
> SETE — dil

`[101] 0x1822f65b6: movabs rdx, 0xe3a89d1cd8b74b13`
> LOAD 0xe3a89d1cd8b74b13 into rdx

`[102] 0x1822f65c0: mov r8, r11`
> MOV — r8, r11

`[103] 0x1822f65c3: xor r8, rdx`
> XOR mix — r8, rdx (hash avalanche)

`[104] 0x1822f65c6: imul r8, rdx`
> MULTIPLY — r8, rdx (hash step)

`[105] 0x1822f65ca: mov rcx, r8`
> MOV — rcx, r8

`[106] 0x1822f65cd: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[107] 0x1822f65d1: mov r9, r8`
> MOV — r9, r8

`[108] 0x1822f65d4: shr r9, 0x20`
> SHIFT — r9, 0x20

`[109] 0x1822f65d8: shr r9, cl`
> SHIFT — r9, cl

`[110] 0x1822f65db: xor r9, r8`
> XOR mix — r9, r8 (hash avalanche)

`[111] 0x1822f65de: imul r9, rdx`
> MULTIPLY — r9, rdx (hash step)

`[112] 0x1822f65e2: xor r9, r10`
> XOR mix — r9, r10 (hash avalanche)

`[113] 0x1822f65e5: movabs r13, 0xad6b21a24dee30e8`
> LOAD 0xad6b21a24dee30e8 into r13

`[114] 0x1822f65ef: xor r13, r9`
> XOR mix — r13, r9 (hash avalanche)

`[115] 0x1822f65f2: mov ecx, 0`
> MOV — ecx, 0

`[116] 0x1822f65f7: sete cl`
> SETE — cl

`[117] 0x1822f65fa: and ecx, edi`
> AND — ecx, edi

`[118] 0x1822f65fc: imul rax, rcx`
> MULTIPLY — rax, rcx (hash step)

`[119] 0x1822f6600: mov r9, rcx`
> MOV — r9, rcx

`[120] 0x1822f6603: mov qword ptr [rbp - 0xb8], rcx`
> MOV — qword ptr [rbp - 0xb8], rcx

`[121] 0x1822f660a: mov r10, qword ptr [r12 + 0x198]`
> MOV — r10, qword ptr [r12 + 0x198]

`[122] 0x1822f6612: movabs rcx, 0x195d58e443475348`
> LOAD 0x195d58e443475348 into rcx

`[123] 0x1822f661c: xor edx, edx`
> XOR mix — edx, edx (hash avalanche)

`[124] 0x1822f661e: cmp r10, rcx`
> CMP — r10, rcx

`[125] 0x1822f6621: setb dl`
> SETB — dl

`[126] 0x1822f6624: mov qword ptr [rbp - 0x80], rdx`
> MOV — qword ptr [rbp - 0x80], rdx

`[127] 0x1822f6628: movabs rcx, 0x195d58e443475347`
> LOAD 0x195d58e443475347 into rcx

`[128] 0x1822f6632: xor edx, edx`
> XOR mix — edx, edx (hash avalanche)

`[129] 0x1822f6634: cmp r10, rcx`
> CMP — r10, rcx

`[130] 0x1822f6637: seta dl`
> SETA — dl

`[131] 0x1822f663a: lea rcx, [rbp - 0x260]`
> LEA — rcx, [rbp - 0x260]

`[132] 0x1822f6641: sub rcx, rbx`
> SUB — rcx, rbx

`[133] 0x1822f6644: mov rdi, rcx`
> MOV — rdi, rcx

`[134] 0x1822f6647: sub rdi, rax`
> SUB — rdi, rax

`[135] 0x1822f664a: add rax, rbx`
> ADD — rax, rbx

`[136] 0x1822f664d: imul rdi, rdx`
> MULTIPLY — rdi, rdx (hash step)

`[137] 0x1822f6651: mov r8, rdx`
> MOV — r8, rdx

`[138] 0x1822f6654: mov qword ptr [rbp - 0x20], rdx`
> MOV — qword ptr [rbp - 0x20], rdx

`[139] 0x1822f6658: mov rdx, qword ptr [r12]`
> MOV — rdx, qword ptr [r12]

`[140] 0x1822f665c: mov qword ptr [rbp - 0x1b8], rdx`
> MOV — qword ptr [rbp - 0x1b8], rdx

`[141] 0x1822f6663: mov rdx, qword ptr [r12 + 0x10]`
> MOV — rdx, qword ptr [r12 + 0x10]

`[142] 0x1822f6668: mov qword ptr [rbp - 0x38], rdx`
> MOV — qword ptr [rbp - 0x38], rdx

`[143] 0x1822f666c: mov rdx, qword ptr [r12 + 0x28]`
> MOV — rdx, qword ptr [r12 + 0x28]

`[144] 0x1822f6671: mov qword ptr [rbp - 0x158], rdx`
> MOV — qword ptr [rbp - 0x158], rdx

`[145] 0x1822f6678: mov rdx, qword ptr [r12 + 0x30]`
> MOV — rdx, qword ptr [r12 + 0x30]

`[146] 0x1822f667d: mov qword ptr [rbp - 0xc0], rdx`
> MOV — qword ptr [rbp - 0xc0], rdx

`[147] 0x1822f6684: mov r15, qword ptr [r12 + 0x38]`
> MOV — r15, qword ptr [r12 + 0x38]

`[148] 0x1822f6689: mov qword ptr [rbp - 0x60], r15`
> MOV — qword ptr [rbp - 0x60], r15

`[149] 0x1822f668d: mov rdx, qword ptr [r12 + 0x48]`
> MOV — rdx, qword ptr [r12 + 0x48]

`[150] 0x1822f6692: mov qword ptr [rbp - 0x1f8], rdx`
> MOV — qword ptr [rbp - 0x1f8], rdx

`[151] 0x1822f6699: mov rdx, qword ptr [r12 + 0x40]`
> MOV — rdx, qword ptr [r12 + 0x40]

`[152] 0x1822f669e: mov qword ptr [rbp - 0x1f0], rdx`
> MOV — qword ptr [rbp - 0x1f0], rdx

`[153] 0x1822f66a5: mov rdx, qword ptr [r12 + 0x50]`
> MOV — rdx, qword ptr [r12 + 0x50]

`[154] 0x1822f66aa: mov qword ptr [rbp - 0x1a8], rdx`
> MOV — qword ptr [rbp - 0x1a8], rdx

`[155] 0x1822f66b1: mov rdx, qword ptr [r12 + 0x68]`
> MOV — rdx, qword ptr [r12 + 0x68]

`[156] 0x1822f66b6: mov qword ptr [rbp - 0x208], rdx`
> MOV — qword ptr [rbp - 0x208], rdx

`[157] 0x1822f66bd: mov rdx, qword ptr [r12 + 0xd8]`
> MOV — rdx, qword ptr [r12 + 0xd8]

`[158] 0x1822f66c5: mov qword ptr [rbp - 0x150], rdx`
> MOV — qword ptr [rbp - 0x150], rdx

`[159] 0x1822f66cc: mov rdx, qword ptr [r12 + 0x130]`
> MOV — rdx, qword ptr [r12 + 0x130]

`[160] 0x1822f66d4: mov qword ptr [rbp - 0x210], rdx`
> MOV — qword ptr [rbp - 0x210], rdx

`[161] 0x1822f66db: mov r14, qword ptr [r12 + 0x148]`
> MOV — r14, qword ptr [r12 + 0x148]

`[162] 0x1822f66e3: mov rdx, qword ptr [r12 + 0x160]`
> MOV — rdx, qword ptr [r12 + 0x160]

`[163] 0x1822f66eb: mov qword ptr [rbp - 0x218], rdx`
> MOV — qword ptr [rbp - 0x218], rdx

`[164] 0x1822f66f2: mov rdx, qword ptr [r12 + 0x168]`
> MOV — rdx, qword ptr [r12 + 0x168]

`[165] 0x1822f66fa: mov qword ptr [rbp - 0x228], rdx`
> MOV — qword ptr [rbp - 0x228], rdx

`[166] 0x1822f6701: mov rdx, qword ptr [r12 + 0x190]`
> MOV — rdx, qword ptr [r12 + 0x190]

`[167] 0x1822f6709: mov qword ptr [rbp - 0x230], rdx`
> MOV — qword ptr [rbp - 0x230], rdx

`[168] 0x1822f6710: mov r11, qword ptr [rdi + rax]`
> MOV — r11, qword ptr [rdi + rax]

`[169] 0x1822f6714: mov rdi, r14`
> MOV — rdi, r14

`[170] 0x1822f6717: mov rdx, r14`
> MOV — rdx, r14

`[171] 0x1822f671a: mov qword ptr [rbp - 0xb0], r14`
> MOV — qword ptr [rbp - 0xb0], r14

`[172] 0x1822f6721: mov r14, rbx`
> MOV — r14, rbx

`[173] 0x1822f6724: sub rdi, rbx`
> SUB — rdi, rbx

`[174] 0x1822f6727: mov qword ptr [rbp - 0xe8], rdi`
> MOV — qword ptr [rbp - 0xe8], rdi

`[175] 0x1822f672e: movabs rax, 0xf2002c03fd0cb306`
> LOAD 0xf2002c03fd0cb306 into rax

`[176] 0x1822f6738: mov rbx, r10`
> MOV — rbx, r10

`[177] 0x1822f673b: xor rax, r10`
> XOR mix — rax, r10 (hash avalanche)

`[178] 0x1822f673e: add rax, rdi`
> ADD — rax, rdi

`[179] 0x1822f6741: movabs rdi, 0x1540e4b341323f7d`
> LOAD 0x1540e4b341323f7d into rdi

`[180] 0x1822f674b: add rdi, rax`
> ADD — rdi, rax

`[181] 0x1822f674e: imul rdi, r9`
> MULTIPLY — rdi, r9 (hash step)

`[182] 0x1822f6752: mov rax, r15`
> MOV — rax, r15

`[183] 0x1822f6755: sub rax, r14`
> SUB — rax, r14

`[184] 0x1822f6758: sub rax, rdi`
> SUB — rax, rdi

`[185] 0x1822f675b: imul rax, r8`
> MULTIPLY — rax, r8 (hash step)

`[186] 0x1822f675f: lea r8, [rdi + r14]`
> LEA — r8, [rdi + r14]

`[187] 0x1822f6763: add r8, rax`
> ADD — r8, rax

`[188] 0x1822f6766: movabs r9, 0x6b434c20f89d84cf`
> LOAD 0x6b434c20f89d84cf into r9

`[189] 0x1822f6770: xor r10d, r10d`
> XOR mix — r10d, r10d (hash avalanche)

`[190] 0x1822f6773: cmp rbx, r9`
> CMP — rbx, r9

`[191] 0x1822f6776: mov qword ptr [rbp - 0x40], rbx`
> MOV — qword ptr [rbp - 0x40], rbx

`[192] 0x1822f677a: seta r10b`
> SETA — r10b

`[193] 0x1822f677e: mov qword ptr [rbp - 0xa0], r10`
> MOV — qword ptr [rbp - 0xa0], r10

`[194] 0x1822f6785: sub rcx, rdi`
> SUB — rcx, rdi

`[195] 0x1822f6788: sub rcx, rax`
> SUB — rcx, rax

`[196] 0x1822f678b: imul rcx, r10`
> MULTIPLY — rcx, r10 (hash step)

`[197] 0x1822f678f: mov r9, qword ptr [rcx + r8]`
> MOV — r9, qword ptr [rcx + r8]

`[198] 0x1822f6793: or r13, rsi`
> OR — r13, rsi

`[199] 0x1822f6796: movabs rcx, 0xafad8793b7a8a1bc`
> LOAD 0xafad8793b7a8a1bc into rcx

`[200] 0x1822f67a0: xor rcx, rbx`
> XOR mix — rcx, rbx (hash avalanche)

`[201] 0x1822f67a3: mov qword ptr [rbp - 8], rcx`
> MOV — qword ptr [rbp - 8], rcx

`[202] 0x1822f67a7: mov rax, r14`
> MOV — rax, r14

`[203] 0x1822f67aa: sub rax, rdx`
> SUB — rax, rdx

`[204] 0x1822f67ad: mov qword ptr [rbp - 0x28], rax`
> MOV — qword ptr [rbp - 0x28], rax

`[205] 0x1822f67b1: movabs r14, 0xb712b0dcf469d301`
> LOAD 0xb712b0dcf469d301 into r14

`[206] 0x1822f67bb: sub r14, rcx`
> SUB — r14, rcx

`[207] 0x1822f67be: mov eax, r11d`
> MOV — eax, r11d

`[208] 0x1822f67c1: mov ebx, 0xffffff`
> MOV — ebx, 0xffffff

`[209] 0x1822f67c6: and eax, ebx`
> AND — eax, ebx

`[210] 0x1822f67c8: mov edx, r9d`
> MOV — edx, r9d

`[211] 0x1822f67cb: neg edx`
> NEG — edx

`[212] 0x1822f67cd: mov edi, edx`
> MOV — edi, edx

`[213] 0x1822f67cf: mov dword ptr [rbp - 0x194], edx`
> MOV — dword ptr [rbp - 0x194], edx

`[214] 0x1822f67d5: mov esi, r11d`
> MOV — esi, r11d

`[215] 0x1822f67d8: mov rdx, r9`
> MOV — rdx, r9

`[216] 0x1822f67db: sub esi, edx`
> SUB — esi, edx

`[217] 0x1822f67dd: and esi, ebx`
> AND — esi, ebx

`[218] 0x1822f67df: mov r10, r11`
> MOV — r10, r11

`[219] 0x1822f67e2: mov r15, r11`
> MOV — r15, r11

`[220] 0x1822f67e5: mov qword ptr [rbp - 0x200], r11`
> MOV — qword ptr [rbp - 0x200], r11

`[221] 0x1822f67ec: shr r10, 0x18`
> SHIFT — r10, 0x18

`[222] 0x1822f67f0: mov r8d, r10d`
> MOV — r8d, r10d

`[223] 0x1822f67f3: and r8d, ebx`
> AND — r8d, ebx

`[224] 0x1822f67f6: mov r11, r9`
> MOV — r11, r9

`[225] 0x1822f67f9: shr r9, 0x18`
> SHIFT — r9, 0x18

`[226] 0x1822f67fd: xor edx, edx`
> XOR mix — edx, edx (hash avalanche)

`[227] 0x1822f67ff: cmp eax, esi`
> CMP — eax, esi

`[228] 0x1822f6801: seta dl`
> SETA — dl

`[229] 0x1822f6804: xor ebx, ebx`
> XOR mix — ebx, ebx (hash avalanche)

`[230] 0x1822f6806: test edi, 0xffffff`
> TEST — edi, 0xffffff

`[231] 0x1822f680c: setne bl`
> SETNE — bl

`[232] 0x1822f680f: add r9d, ebx`
> ADD — r9d, ebx

`[233] 0x1822f6812: mov edi, edx`
> MOV — edi, edx

`[234] 0x1822f6814: sub edi, r9d`
> SUB — edi, r9d

`[235] 0x1822f6817: add r10d, edi`
> ADD — r10d, edi

`[236] 0x1822f681a: mov ecx, r10d`
> MOV — ecx, r10d

`[237] 0x1822f681d: shl r10, 0x18`
> SHIFT — r10, 0x18

`[238] 0x1822f6821: or rsi, r10`
> OR — rsi, r10

`[239] 0x1822f6824: neg r9d`
> NEG — r9d

`[240] 0x1822f6827: mov eax, 0xffffff`
> MOV — eax, 0xffffff

`[241] 0x1822f682c: and ecx, eax`
> AND — ecx, eax

`[242] 0x1822f682e: mov r10, r15`
> MOV — r10, r15

`[243] 0x1822f6831: shr r10, 0x30`
> SHIFT — r10, 0x30

`[244] 0x1822f6835: mov r15, r11`
> MOV — r15, r11

`[245] 0x1822f6838: shr r15, 0x30`
> SHIFT — r15, 0x30

`[246] 0x1822f683c: xor eax, eax`
> XOR mix — eax, eax (hash avalanche)

`[247] 0x1822f683e: mov qword ptr [rbp - 0x220], r12`
> MOV — qword ptr [rbp - 0x220], r12

`[248] 0x1822f6845: xor r12d, r12d`
> XOR mix — r12d, r12d (hash avalanche)

`[249] 0x1822f6848: test r9d, 0xffffff`
> TEST — r9d, 0xffffff

`[250] 0x1822f684f: setne al`
> SETNE — al

`[251] 0x1822f6852: sete r12b`
> SETE — r12b

`[252] 0x1822f6856: and r12d, ebx`
> AND — r12d, ebx

`[253] 0x1822f6859: or r12d, eax`
> OR — r12d, eax

`[254] 0x1822f685c: xor eax, eax`
> XOR mix — eax, eax (hash avalanche)

`[255] 0x1822f685e: cmp r8d, ecx`
> CMP — r8d, ecx

`[256] 0x1822f6861: seta al`
> SETA — al

`[257] 0x1822f6864: xor ecx, ecx`
> XOR mix — ecx, ecx (hash avalanche)

`[258] 0x1822f6866: test edi, 0xffffff`
> TEST — edi, 0xffffff

`[259] 0x1822f686c: sete cl`
> SETE — cl

`[260] 0x1822f686f: and ecx, edx`
> AND — ecx, edx

`[261] 0x1822f6871: or ecx, eax`
> OR — ecx, eax

`[262] 0x1822f6873: add r12d, r15d`
> ADD — r12d, r15d

`[263] 0x1822f6876: add ecx, r10d`
> ADD — ecx, r10d

`[264] 0x1822f6879: sub ecx, r12d`
> SUB — ecx, r12d

`[265] 0x1822f687c: shl rcx, 0x30`
> SHIFT — rcx, 0x30

`[266] 0x1822f6880: mov rdx, rsi`
> MOV — rdx, rsi

`[267] 0x1822f6883: movabs rax, 0xffffffffffff`
> LOAD 0xffffffffffff into rax

`[268] 0x1822f688d: and rdx, rax`
> AND — rdx, rax

`[269] 0x1822f6890: or rdx, rcx`
> OR — rdx, rcx

`[270] 0x1822f6893: movabs rsi, 0x8c5cc6ca71356a2d`
> LOAD 0x8c5cc6ca71356a2d into rsi

`[271] 0x1822f689d: mov rax, rdx`
> MOV — rax, rdx

`[272] 0x1822f68a0: mov r9, rdx`
> MOV — r9, rdx

`[273] 0x1822f68a3: xor rax, rsi`
> XOR mix — rax, rsi (hash avalanche)

`[274] 0x1822f68a6: imul rax, rsi`
> MULTIPLY — rax, rsi (hash step)

`[275] 0x1822f68aa: mov rcx, rax`
> MOV — rcx, rax

`[276] 0x1822f68ad: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[277] 0x1822f68b1: mov rdx, rax`
> MOV — rdx, rax

`[278] 0x1822f68b4: shr rdx, 0x20`
> SHIFT — rdx, 0x20

`[279] 0x1822f68b8: shr rdx, cl`
> SHIFT — rdx, cl

`[280] 0x1822f68bb: xor rdx, rax`
> XOR mix — rdx, rax (hash avalanche)

`[281] 0x1822f68be: mov r8, rdx`
> MOV — r8, rdx

`[282] 0x1822f68c1: movabs rax, 0xdc58b4575ada929b`
> LOAD 0xdc58b4575ada929b into rax

`[283] 0x1822f68cb: mov rdx, r9`
> MOV — rdx, r9

`[284] 0x1822f68ce: xor rdx, rax`
> XOR mix — rdx, rax (hash avalanche)

`[285] 0x1822f68d1: imul rdx, rax`
> MULTIPLY — rdx, rax (hash step)

`[286] 0x1822f68d5: mov rcx, rdx`
> MOV — rcx, rdx

`[287] 0x1822f68d8: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[288] 0x1822f68dc: mov rdi, rdx`
> MOV — rdi, rdx

`[289] 0x1822f68df: shr rdi, 0x20`
> SHIFT — rdi, 0x20

`[290] 0x1822f68e3: shr rdi, cl`
> SHIFT — rdi, cl

`[291] 0x1822f68e6: imul r8, rsi`
> MULTIPLY — r8, rsi (hash step)

`[292] 0x1822f68ea: xor rdi, rdx`
> XOR mix — rdi, rdx (hash avalanche)

`[293] 0x1822f68ed: imul rdi, rax`
> MULTIPLY — rdi, rax (hash step)

`[294] 0x1822f68f1: xor rdi, r8`
> XOR mix — rdi, r8 (hash avalanche)

`[295] 0x1822f68f4: movabs rsi, 0x1d41a5b21cb3e164`
> LOAD 0x1d41a5b21cb3e164 into rsi

`[296] 0x1822f68fe: xor eax, eax`
> XOR mix — eax, eax (hash avalanche)

`[297] 0x1822f6900: xor rsi, rdi`
> XOR mix — rsi, rdi (hash avalanche)

`[298] 0x1822f6903: sete al`
> SETE — al

`[299] 0x1822f6906: mov dword ptr [rbp - 0x30], eax`
> MOV — dword ptr [rbp - 0x30], eax

`[300] 0x1822f6909: movabs rax, 0xc63265a895363b29`
> LOAD 0xc63265a895363b29 into rax

`[301] 0x1822f6913: mov qword ptr [rbp - 0x148], r9`
> MOV — qword ptr [rbp - 0x148], r9

`[302] 0x1822f691a: mov rdx, r9`
> MOV — rdx, r9

`[303] 0x1822f691d: xor rdx, rax`
> XOR mix — rdx, rax (hash avalanche)

`[304] 0x1822f6920: imul rdx, rax`
> MULTIPLY — rdx, rax (hash step)

`[305] 0x1822f6924: mov rcx, rdx`
> MOV — rcx, rdx

`[306] 0x1822f6927: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[307] 0x1822f692b: mov rdi, rdx`
> MOV — rdi, rdx

`[308] 0x1822f692e: shr rdi, 0x20`
> SHIFT — rdi, 0x20

`[309] 0x1822f6932: shr rdi, cl`
> SHIFT — rdi, cl

`[310] 0x1822f6935: or rsi, r13`
> OR — rsi, r13

`[311] 0x1822f6938: xor rdi, rdx`
> XOR mix — rdi, rdx (hash avalanche)

`[312] 0x1822f693b: imul rdi, rax`
> MULTIPLY — rdi, rax (hash step)

`[313] 0x1822f693f: xor rdi, r8`
> XOR mix — rdi, r8 (hash avalanche)

`[314] 0x1822f6942: mov qword ptr [rbp - 0x138], r8`
> MOV — qword ptr [rbp - 0x138], r8

`[315] 0x1822f6949: movabs rdx, 0xc2d0b9d679b5430c`
> LOAD 0xc2d0b9d679b5430c into rdx

`[316] 0x1822f6953: xor eax, eax`
> XOR mix — eax, eax (hash avalanche)

`[317] 0x1822f6955: xor rdx, rdi`
> XOR mix — rdx, rdi (hash avalanche)

`[318] 0x1822f6958: sete al`
> SETE — al

`[319] 0x1822f695b: mov dword ptr [rbp - 0x90], eax`
> MOV — dword ptr [rbp - 0x90], eax

`[320] 0x1822f6961: movabs rax, 0x632a358cb71545db`
> LOAD 0x632a358cb71545db into rax

`[321] 0x1822f696b: mov rdi, r9`
> MOV — rdi, r9

`[322] 0x1822f696e: xor rdi, rax`
> XOR mix — rdi, rax (hash avalanche)

`[323] 0x1822f6971: imul rdi, rax`
> MULTIPLY — rdi, rax (hash step)

`[324] 0x1822f6975: mov rcx, rdi`
> MOV — rcx, rdi

`[325] 0x1822f6978: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[326] 0x1822f697c: mov r9, rdi`
> MOV — r9, rdi

`[327] 0x1822f697f: shr r9, 0x20`
> SHIFT — r9, 0x20

`[328] 0x1822f6983: shr r9, cl`
> SHIFT — r9, cl

`[329] 0x1822f6986: or rdx, rsi`
> OR — rdx, rsi

`[330] 0x1822f6989: xor r9, rdi`
> XOR mix — r9, rdi (hash avalanche)

`[331] 0x1822f698c: imul r9, rax`
> MULTIPLY — r9, rax (hash step)

`[332] 0x1822f6990: xor r9, r8`
> XOR mix — r9, r8 (hash avalanche)

`[333] 0x1822f6993: movabs rax, 0x36eb29e3d5f0dee6`
> LOAD 0x36eb29e3d5f0dee6 into rax

`[334] 0x1822f699d: xor ecx, ecx`
> XOR mix — ecx, ecx (hash avalanche)

`[335] 0x1822f699f: xor rax, r9`
> XOR mix — rax, r9 (hash avalanche)

`[336] 0x1822f69a2: sete cl`
> SETE — cl

`[337] 0x1822f69a5: mov qword ptr [rbp - 0x48], rcx`
> MOV — qword ptr [rbp - 0x48], rcx

`[338] 0x1822f69a9: xor ecx, ecx`
> XOR mix — ecx, ecx (hash avalanche)

`[339] 0x1822f69ab: or rax, rdx`
> OR — rax, rdx

`[340] 0x1822f69ae: setne cl`
> SETNE — cl

`[341] 0x1822f69b1: mov r13, rcx`
> MOV — r13, rcx

`[342] 0x1822f69b4: mov qword ptr [rbp - 0x10], rcx`
> MOV — qword ptr [rbp - 0x10], rcx

`[343] 0x1822f69b8: movabs rdx, 0x4cec417033e5db4f`
> LOAD 0x4cec417033e5db4f into rdx

`[344] 0x1822f69c2: xor rdx, qword ptr [rbp - 0x40]`
> XOR mix — rdx, qword ptr [rbp - 0x40] (hash avalanche)

`[345] 0x1822f69c6: mov rbx, qword ptr [rbp - 0x28]`
> MOV — rbx, qword ptr [rbp - 0x28]

`[346] 0x1822f69ca: mov rax, rbx`
> MOV — rax, rbx

`[347] 0x1822f69cd: sub rax, rdx`
> SUB — rax, rdx

`[348] 0x1822f69d0: movabs rdi, 0x15b13a6cc8b9c723`
> LOAD 0x15b13a6cc8b9c723 into rdi

`[349] 0x1822f69da: mov r9, r11`
> MOV — r9, r11

`[350] 0x1822f69dd: xor r9, rdi`
> XOR mix — r9, rdi (hash avalanche)

`[351] 0x1822f69e0: imul r9, rdi`
> MULTIPLY — r9, rdi (hash step)

`[352] 0x1822f69e4: mov rcx, r9`
> MOV — rcx, r9

`[353] 0x1822f69e7: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[354] 0x1822f69eb: mov rsi, r9`
> MOV — rsi, r9

`[355] 0x1822f69ee: shr rsi, 0x20`
> SHIFT — rsi, 0x20

`[356] 0x1822f69f2: shr rsi, cl`
> SHIFT — rsi, cl

`[357] 0x1822f69f5: movabs r10, 0x75f202796cef961c`
> LOAD 0x75f202796cef961c into r10

`[358] 0x1822f69ff: add r10, rax`
> ADD — r10, rax

`[359] 0x1822f6a02: xor rsi, r9`
> XOR mix — rsi, r9 (hash avalanche)

`[360] 0x1822f6a05: imul rsi, rdi`
> MULTIPLY — rsi, rdi (hash step)

`[361] 0x1822f6a09: movabs rax, 0x91674e774ec9cdd3`
> LOAD 0x91674e774ec9cdd3 into rax

`[362] 0x1822f6a13: mov rdi, r11`
> MOV — rdi, r11

`[363] 0x1822f6a16: xor rdi, rax`
> XOR mix — rdi, rax (hash avalanche)

`[364] 0x1822f6a19: imul rdi, rax`
> MULTIPLY — rdi, rax (hash step)

`[365] 0x1822f6a1d: mov rcx, rdi`
> MOV — rcx, rdi

`[366] 0x1822f6a20: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[367] 0x1822f6a24: mov r8, rdi`
> MOV — r8, rdi

`[368] 0x1822f6a27: shr r8, 0x20`
> SHIFT — r8, 0x20

`[369] 0x1822f6a2b: shr r8, cl`
> SHIFT — r8, cl

`[370] 0x1822f6a2e: xor r8, rdi`
> XOR mix — r8, rdi (hash avalanche)

`[371] 0x1822f6a31: imul r8, rax`
> MULTIPLY — r8, rax (hash step)

`[372] 0x1822f6a35: lea r15, [r14 + rbx]`
> LEA — r15, [r14 + rbx]

`[373] 0x1822f6a39: imul r15, r13`
> MULTIPLY — r15, r13 (hash step)

`[374] 0x1822f6a3d: xor rsi, r8`
> XOR mix — rsi, r8 (hash avalanche)

`[375] 0x1822f6a40: movabs rax, 0xd7eeb76460a60779`
> LOAD 0xd7eeb76460a60779 into rax

`[376] 0x1822f6a4a: xor ecx, ecx`
> XOR mix — ecx, ecx (hash avalanche)

`[377] 0x1822f6a4c: xor edi, edi`
> XOR mix — edi, edi (hash avalanche)

`[378] 0x1822f6a4e: cmp rsi, rax`
> CMP — rsi, rax

`[379] 0x1822f6a51: setne cl`
> SETNE — cl

`[380] 0x1822f6a54: mov qword ptr [rbp - 0xd0], rcx`
> MOV — qword ptr [rbp - 0xd0], rcx

`[381] 0x1822f6a5b: sete dil`
> SETE — dil

`[382] 0x1822f6a5f: mov r9d, edi`
> MOV — r9d, edi

`[383] 0x1822f6a62: mov dword ptr [rbp - 0x190], edi`
> MOV — dword ptr [rbp - 0x190], edi

`[384] 0x1822f6a68: movabs rax, 0x94e6ae92ad6ae367`
> LOAD 0x94e6ae92ad6ae367 into rax

`[385] 0x1822f6a72: mov rsi, r11`
> MOV — rsi, r11

`[386] 0x1822f6a75: mov r12, r11`
> MOV — r12, r11

`[387] 0x1822f6a78: mov qword ptr [rbp - 0x70], r11`
> MOV — qword ptr [rbp - 0x70], r11

`[388] 0x1822f6a7c: xor rsi, rax`
> XOR mix — rsi, rax (hash avalanche)

`[389] 0x1822f6a7f: imul rsi, rax`
> MULTIPLY — rsi, rax (hash step)

`[390] 0x1822f6a83: mov rcx, rsi`
> MOV — rcx, rsi

`[391] 0x1822f6a86: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[392] 0x1822f6a8a: mov rdi, rsi`
> MOV — rdi, rsi

`[393] 0x1822f6a8d: shr rdi, 0x20`
> SHIFT — rdi, 0x20

`[394] 0x1822f6a91: shr rdi, cl`
> SHIFT — rdi, cl

`[395] 0x1822f6a94: xor rdi, rsi`
> XOR mix — rdi, rsi (hash avalanche)

`[396] 0x1822f6a97: imul rdi, rax`
> MULTIPLY — rdi, rax (hash step)

`[397] 0x1822f6a9b: xor rdi, r8`
> XOR mix — rdi, r8 (hash avalanche)

`[398] 0x1822f6a9e: mov qword ptr [rbp - 0x50], r8`
> MOV — qword ptr [rbp - 0x50], r8

`[399] 0x1822f6aa2: movabs rax, 0x275209f5712f4d40`
> LOAD 0x275209f5712f4d40 into rax

`[400] 0x1822f6aac: xor ecx, ecx`
> XOR mix — ecx, ecx (hash avalanche)

`[401] 0x1822f6aae: xor esi, esi`
> XOR mix — esi, esi (hash avalanche)

`[402] 0x1822f6ab0: cmp rdi, rax`
> CMP — rdi, rax

`[403] 0x1822f6ab3: setne cl`
> SETNE — cl

`[404] 0x1822f6ab6: mov qword ptr [rbp - 0xc8], rcx`
> MOV — qword ptr [rbp - 0xc8], rcx

`[405] 0x1822f6abd: sete sil`
> SETE — sil

`[406] 0x1822f6ac1: mov r11d, esi`
> MOV — r11d, esi

`[407] 0x1822f6ac4: mov dword ptr [rbp - 0x18c], esi`
> MOV — dword ptr [rbp - 0x18c], esi

`[408] 0x1822f6aca: movabs rax, 0xcc588a24d9322ecb`
> LOAD 0xcc588a24d9322ecb into rax

`[409] 0x1822f6ad4: mov rsi, r12`
> MOV — rsi, r12

`[410] 0x1822f6ad7: xor rsi, rax`
> XOR mix — rsi, rax (hash avalanche)

`[411] 0x1822f6ada: imul rsi, rax`
> MULTIPLY — rsi, rax (hash step)

`[412] 0x1822f6ade: mov rcx, rsi`
> MOV — rcx, rsi

`[413] 0x1822f6ae1: shr rcx, 0x3c`
> SHIFT — rcx, 0x3c

`[414] 0x1822f6ae5: mov rdi, rsi`
> MOV — rdi, rsi

`[415] 0x1822f6ae8: shr rdi, 0x20`
> SHIFT — rdi, 0x20

`[416] 0x1822f6aec: shr rdi, cl`
> SHIFT — rdi, cl

`[417] 0x1822f6aef: xor rdi, rsi`
> XOR mix — rdi, rsi (hash avalanche)

`[418] 0x1822f6af2: imul rdi, rax`
> MULTIPLY — rdi, rax (hash step)

`[419] 0x1822f6af6: and r11d, r9d`
> AND — r11d, r9d

`[420] 0x1822f6af9: mov dword ptr [rbp - 0xe0], r11d`
> MOV — dword ptr [rbp - 0xe0], r11d

`[421] 0x1822f6b00: xor rdi, r8`
> XOR mix — rdi, r8 (hash avalanche)

`[422] 0x1822f6b03: movabs rax, 0x1d9e1e3a7458da32`
> LOAD 0x1d9e1e3a7458da32 into rax

`[423] 0x1822f6b0d: xor ecx, ecx`
> XOR mix — ecx, ecx (hash avalanche)

`[424] 0x1822f6b0f: xor esi, esi`
> XOR mix — esi, esi (hash avalanche)

`[425] 0x1822f6b11: cmp rdi, rax`
> CMP — rdi, rax

`[426] 0x1822f6b14: setne cl`
> SETNE — cl

`[427] 0x1822f6b17: mov qword ptr [rbp - 0x78], rcx`
> MOV — qword ptr [rbp - 0x78], rcx

`[428] 0x1822f6b1b: sete sil`
> SETE — sil

`[429] 0x1822f6b1f: mov qword ptr [rbp - 0xf0], rsi`
> MOV — qword ptr [rbp - 0xf0], rsi

`[430] 0x1822f6b26: mov r13, qword ptr [rbp - 8]`
> MOV — r13, qword ptr [rbp - 8]

`[431] 0x1822f6b2a: sub rdx, r13`
> SUB — rdx, r13

`[432] 0x1822f6b2d: sub rdx, r15`
> SUB — rdx, r15

`[433] 0x1822f6b30: mov eax, r11d`
> MOV — eax, r11d

`[434] 0x1822f6b33: and eax, esi`
> AND — eax, esi

`[435] 0x1822f6b35: imul r10, rax`
> MULTIPLY — r10, rax (hash step)

`[436] 0x1822f6b39: mov r8, rax`
> MOV — r8, rax

`[437] 0x1822f6b3c: movabs rax, 0x4120ae63877a3ce5`
> LOAD 0x4120ae63877a3ce5 into rax

`[438] 0x1822f6b46: add rax, r10`
> ADD — rax, r10

`[439] 0x1822f6b49: add rax, rdx`
> ADD — rax, rdx

`[440] 0x1822f6b4c: mov rsi, qword ptr [rbp - 0x20]`
> MOV — rsi, qword ptr [rbp - 0x20]

`[441] 0x1822f6b50: imul rax, rsi`
> MULTIPLY — rax, rsi (hash step)

`[442] 0x1822f6b54: mov r10, qword ptr [rbp - 0xb0]`
> MOV — r10, qword ptr [rbp - 0xb0]

`[443] 0x1822f6b5b: lea rdx, [rbp - 0x260]`
> LEA — rdx, [rbp - 0x260]

`[444] 0x1822f6b62: sub rdx, r10`
> SUB — rdx, r10

`[445] 0x1822f6b65: add r14, rdx`
> ADD — r14, rdx

`[446] 0x1822f6b68: mov r9, rdx`
> MOV — r9, rdx

`[447] 0x1822f6b6b: mov qword ptr [rbp - 0x128], rdx`
> MOV — qword ptr [rbp - 0x128], rdx

`[448] 0x1822f6b72: sub r14, rax`
> SUB — r14, rax

`[449] 0x1822f6b75: sub r14, r15`
> SUB — r14, r15

`[450] 0x1822f6b78: add r13, r10`
> ADD — r13, r10

`[451] 0x1822f6b7b: add r13, r15`
> ADD — r13, r15

`[452] 0x1822f6b7e: add r13, rax`
> ADD — r13, rax

`[453] 0x1822f6b81: mov rdx, qword ptr [rbp - 0xa0]`
> MOV — rdx, qword ptr [rbp - 0xa0]

`[454] 0x1822f6b88: imul r14, rdx`
> MULTIPLY — r14, rdx (hash step)

`[455] 0x1822f6b8c: add r13, r14`
> ADD — r13, r14

`[456] 0x1822f6b8f: mov qword ptr [rbp - 8], r13`
> MOV — qword ptr [rbp - 8], r13

`[457] 0x1822f6b93: movabs rdi, 0xdbc5d265fc44f79c`
> LOAD 0xdbc5d265fc44f79c into rdi

`[458] 0x1822f6b9d: mov r12, qword ptr [rbp - 0x40]`
> MOV — r12, qword ptr [rbp - 0x40]

`[459] 0x1822f6ba1: xor rdi, r12`
> XOR mix — rdi, r12 (hash avalanche)

`[460] 0x1822f6ba4: movabs rax, 0xe2db916ca34eb73f`
> LOAD 0xe2db916ca34eb73f into rax

`[461] 0x1822f6bae: sub rax, rdi`
> SUB — rax, rdi

`[462] 0x1822f6bb1: lea rcx, [rax + rbx]`
> LEA — rcx, [rax + rbx]

`[463] 0x1822f6bb5: imul rcx, r8`
> MULTIPLY — rcx, r8 (hash step)

`[464] 0x1822f6bb9: mov r11, r8`
> MOV — r11, r8

`[465] 0x1822f6bbc: mov qword ptr [rbp - 0x88], r8`
> MOV — qword ptr [rbp - 0x88], r8

`[466] 0x1822f6bc3: add rax, r9`
> ADD — rax, r9

`[467] 0x1822f6bc6: sub rax, rcx`
> SUB — rax, rcx

`[468] 0x1822f6bc9: add rdi, r10`
> ADD — rdi, r10

`[469] 0x1822f6bcc: add rdi, rcx`
> ADD — rdi, rcx

`[470] 0x1822f6bcf: mov rcx, qword ptr [rbp - 0x80]`
> MOV — rcx, qword ptr [rbp - 0x80]

`[471] 0x1822f6bd3: or rcx, rdx`
> OR — rcx, rdx

`[472] 0x1822f6bd6: mov qword ptr [rbp - 0x120], rcx`
> MOV — qword ptr [rbp - 0x120], rcx

`[473] 0x1822f6bdd: mov r9, rdx`
> MOV — r9, rdx

`[474] 0x1822f6be0: imul rax, rcx`
> MULTIPLY — rax, rcx (hash step)

`[475] 0x1822f6be4: add rdi, rax`
> ADD — rdi, rax

`[476] 0x1822f6be7: mov qword ptr [rbp - 0x98], rdi`
> MOV — qword ptr [rbp - 0x98], rdi

`[477] 0x1822f6bee: mov r8, qword ptr [rbp - 0x68]`
> MOV — r8, qword ptr [rbp - 0x68]

`[478] 0x1822f6bf2: lea edi, [r8 + 0x48]`
> LEA — edi, [r8 + 0x48]

`[479] 0x1822f6bf6: mov eax, 0xffffff`
> MOV — eax, 0xffffff

`[480] 0x1822f6bfb: and edi, eax`
> AND — edi, eax

`[481] 0x1822f6bfd: xor eax, eax`
> XOR mix — eax, eax (hash avalanche)

`[482] 0x1822f6bff: cmp edi, 0x48`
> CMP — edi, 0x48

`[483] 0x1822f6c02: setb al`
> SETB — al

`[484] 0x1822f6c05: mov rcx, qword ptr [rbp - 0x160]`
> MOV — rcx, qword ptr [rbp - 0x160]

`[485] 0x1822f6c0c: add ecx, eax`
> ADD — ecx, eax

`[486] 0x1822f6c0e: mov rdx, rcx`
> MOV — rdx, rcx

`[487] 0x1822f6c11: shl rdx, 0x18`
> SHIFT — rdx, 0x18

`[488] 0x1822f6c15: or rdi, rdx`
> OR — rdi, rdx

`[489] 0x1822f6c18: xor edx, edx`
> XOR mix — edx, edx (hash avalanche)

`[490] 0x1822f6c1a: test ecx, 0xffffff`
> TEST — ecx, 0xffffff

`[491] 0x1822f6c20: sete dl`
> SETE — dl

`[492] 0x1822f6c23: and edx, eax`
> AND — edx, eax

`[493] 0x1822f6c25: add edx, dword ptr [rbp - 0x1b0]`
> ADD — edx, dword ptr [rbp - 0x1b0]

`[494] 0x1822f6c2b: shl rdx, 0x30`
> SHIFT — rdx, 0x30

`[495] 0x1822f6c2f: movabs rax, 0xffffffffffff`
> LOAD 0xffffffffffff into rax

`[496] 0x1822f6c39: and rdi, rax`
> AND — rdi, rax

`[497] 0x1822f6c3c: or rdi, rdx`
> OR — rdi, rdx

`[498] 0x1822f6c3f: lea r14, [rbp - 0x250]`
> LEA — r14, [rbp - 0x250]

`[499] 0x1822f6c46: mov rax, r14`
> MOV — rax, r14

`[500] 0x1822f6c49: sub rax, rdi`
> SUB — rax, rdi

