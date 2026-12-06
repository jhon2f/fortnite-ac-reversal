# Driver VMP Exec Section Entry Catalog

Enumeration of every callable entry into the VMP exec section
`0x14038d000` from native `.text` of `EasyAntiCheat_EOS.sys`.

## Section layout

| name | VA | size | chars |
|---|---|---:|---|
| `.text` | `0x140001000` | 2,602,496 | `0x68000020` |
| `.rdata` | `0x14027d000` | 694,784 | `0x48000040` |
| `.data` | `0x140327000` | 331,056 | `0xc8000040` |
| `(unnamed)` | `0x140378000` | 32,256 | `0x48000040` |
| `.rsrc` | `0x140380000` | 1,024 | `0x48000040` |
| `.reloc` | `0x140381000` | 13,312 | `0x42000040` |
| `(unnamed)` | `0x140385000` | 31,744 | `0x68000020` |
| `(unnamed)` | `0x14038d000` | 42,700,800 | `0x68000000` |
| `.pdata` | `0x142c46000` | 69,632 | `0x48000000` |

- `.text` range: `0x140001000` .. `0x14027c600`
- VMP exec range: `0x14038d000` .. `0x142c46000`  (chars=`0x68000000`, no CODE flag)

## Scan summary

| metric | count |
|---|---:|
| raw rel32 call candidates into VMP | 172 |
| raw rel32 jmp  candidates into VMP | 1392 |
| Capstone-verified call sites       | 172 |
| Capstone-verified jmp  sites       | 1392 |
| indirect rip-rel sites (jmp/call [rip+disp]) hitting VMP | 0 |
| 8-byte aligned data pointers into VMP (R-- sections)     | 4 |
| **unique entry points (direct)** | **1564** |
| vmenter entries        | 1132 |
| alt_dispatcher entries | 6 |
| handler entries        | 382 |
| invalid entries        | 44 |

## Known anchors (Stage 79)

- `0x14038d063` primary dispatcher: tag=`not-entry` fanout=0 kinds={} first=``
- `0x14038d2b0` alt dispatcher: tag=`not-entry` fanout=0 kinds={} first=``
- `0x142517718` jmp 0x142517718 (Stage 79 reference): tag=`not-entry` fanout=0 kinds={} first=``

## Top 40 hottest entries

| rank | entry VA | fanout | kinds | class | first insn |
|---:|---|---:|---|---|---|
| 1 | `0x140460537` | 1 | call=1 | invalid | `` |
| 2 | `0x141d02e5f` | 1 | call=1 | handler | `add eax, ebx` |
| 3 | `0x14149723d` | 1 | call=1 | handler | `xchg esp, eax` |
| 4 | `0x140468cde` | 1 | call=1 | handler | `or byte ptr [rax - 0x73], cl` |
| 5 | `0x1406e8ced` | 1 | call=1 | handler | `call 0x18d66be3b` |
| 6 | `0x14145bc14` | 1 | call=1 | handler | `leave ` |
| 7 | `0x1414e58dc` | 1 | call=1 | handler | `lea rcx, [rax + 0x47acd8]` |
| 8 | `0x140c82142` | 1 | call=1 | handler | `or eax, 0x11b33997` |
| 9 | `0x142001142` | 1 | call=1 | handler | `mov edx, edx` |
| 10 | `0x14149f342` | 1 | call=1 | handler | `xor esp, edx` |
| 11 | `0x1415a3bea` | 1 | call=1 | invalid | `` |
| 12 | `0x141f8043a` | 1 | call=1 | handler | `mov cl, 0xcb` |
| 13 | `0x1408ab496` | 1 | call=1 | invalid | `` |
| 14 | `0x1414aefc5` | 1 | call=1 | handler | `mov qword ptr [r12 + 0x198], rdx` |
| 15 | `0x1410261f5` | 1 | call=1 | handler | `scasd eax, dword ptr [rdi]` |
| 16 | `0x1429fc3c5` | 1 | call=1 | handler | `add ecx, eax` |
| 17 | `0x141032568` | 1 | call=1 | handler | `mov r8b, 0x48` |
| 18 | `0x1414ba235` | 1 | call=1 | handler | `sbb dl, byte ptr [rsi - 0x17]` |
| 19 | `0x1414c179d` | 1 | call=1 | handler | `mov ecx, ecx` |
| 20 | `0x140c2808a` | 1 | call=1 | handler | `leave ` |
| 21 | `0x141e49a35` | 1 | call=1 | handler | `add ecx, esi` |
| 22 | `0x141d462de` | 1 | call=1 | handler | `sub rdx, r8` |
| 23 | `0x141fc733c` | 1 | call=1 | handler | `call 0x13b85bb53` |
| 24 | `0x1414cea4e` | 1 | call=1 | invalid | `` |
| 25 | `0x1409421b2` | 1 | call=1 | handler | `xor edi, esi` |
| 26 | `0x1404abe99` | 1 | call=1 | invalid | `` |
| 27 | `0x1404b2089` | 1 | call=1 | handler | `add byte ptr [rax], al` |
| 28 | `0x141061e7d` | 1 | call=1 | handler | `leave ` |
| 29 | `0x14256342f` | 1 | call=1 | handler | `outsd dx, dword ptr [rsi]` |
| 30 | `0x141b6eb7e` | 1 | call=1 | handler | `cmp r14w, r9w` |
| 31 | `0x1408b72a3` | 1 | call=1 | handler | `ror byte ptr [rax - 0x46], 9` |
| 32 | `0x1414f8312` | 1 | call=1 | handler | `add byte ptr [rcx - 0x77], al` |
| 33 | `0x1414f9e0c` | 1 | call=1 | handler | `mov edi, r9d` |
| 34 | `0x141512027` | 1 | call=1 | handler | `sete r11b` |
| 35 | `0x141515d94` | 1 | call=1 | handler | `xchg ebp, eax` |
| 36 | `0x1415075d0` | 1 | call=1 | handler | `or ebx, edi` |
| 37 | `0x14163b07d` | 1 | call=1 | handler | `iretd ` |
| 38 | `0x140ff3882` | 1 | call=1 | invalid | `` |
| 39 | `0x1409b6253` | 1 | call=1 | handler | `ret 0x830c` |
| 40 | `0x14109dc80` | 1 | call=1 | handler | `scasd eax, dword ptr [rdi]` |

## Indirect-dispatch sites (jmp/call [rip+disp] into VMP)

_No direct rip-relative indirect dispatch into the VMP section was found._

## Table-driven pointer sightings (8-byte aligned in R-- sections)

Total: 4. First 50 shown.

| slot VA | section | pointed-to |
|---|---|---|
| `0x14028f878` | `.rdata` | `0x140810000` |
| `0x140292fc0` | `.rdata` | `0x1418b0000` |
| `0x140293a50` | `.rdata` | `0x1410f0000` |
| `0x140eb2760` | `(unnamed)` | `0x141a4c701` |

## Full unique entry list (sorted by fanout)

| entry VA | fanout | call | jmp | ind_call | ind_jmp | data_ptr | class | first insn | next 5 insns |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| `0x140460537` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141d02e5f` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add eax, ebx` | `add eax, ebx; mov qword ptr [rbp - 0x40], rax; mov rcx, qword ptr [rbp - 0x170]; mov rdx, qword ptr [rbp - 0xa0]; sub rcx, rdx; movabs rax, ` |
| `0x14149723d` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xchg esp, eax` | `xchg esp, eax; ret ; movabs r9, 0x6ba762e58b64a25b; mov r10, r14; xor r10, r9; imul r10, r9` |
| `0x140468cde` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `or byte ptr [rax - 0x73], cl` | `or byte ptr [rax - 0x73], cl; movsb byte ptr [rdi], byte ptr [rsi]; and al, 0x40` |
| `0x1406e8ced` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `call 0x18d66be3b` | `call 0x18d66be3b; imul eax, esi; mov ecx, r11d; and cl, r10b; xor r8, r14; movabs rsi, 0xf824ed4c70d6e751` |
| `0x14145bc14` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `leave ` | `leave ; cmp dword ptr [rbp - 0xd8], r14d; seta cl; add ecx, r13d; xor esi, esi; cmp r14d, eax` |
| `0x1414e58dc` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `lea rcx, [rax + 0x47acd8]` | `lea rcx, [rax + 0x47acd8]; mov qword ptr [r12 + 0x198], rcx; add rax, 0x38b1f3; jmp rax; mov rax, qword ptr [r12]; movabs rcx, 0x1f7738dd952` |
| `0x140c82142` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `or eax, 0x11b33997` | `or eax, 0x11b33997; mov rsi, rax; sub rsi, rdi; imul rsi, r10; add rsi, rdi; movabs rdx, 0x93061430bc4e4f35` |
| `0x142001142` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov edx, edx` | `mov edx, edx; shr edx, 0x18; sub al, dl; movzx ecx, al; mov eax, ecx; mov esi, ecx` |
| `0x14149f342` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor esp, edx` | `xor esp, edx; movabs rcx, 0x8787b54832d341da; xor rcx, r12; imul r10, r14; xor r9d, r9d; or rcx, rax` |
| `0x1415a3bea` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141f8043a` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov cl, 0xcb` | `mov cl, 0xcb; test al, 0xa2; pop rbp; jno 0x141f80427; mov r8, r10; mov qword ptr [rbp - 0xd0], r10` |
| `0x1408ab496` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1414aefc5` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov qword ptr [r12 + 0x198], rdx` | `mov qword ptr [r12 + 0x198], rdx; add rcx, qword ptr [r12 + 0xc0]; movabs rax, 0xb867cb05dcd50dac; add rax, rcx; jmp rax; mov rax, qword ptr` |
| `0x1410261f5` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `scasd eax, dword ptr [rdi]` | `scasd eax, dword ptr [rdi]; ror dword ptr [rax - 0x41], 0x86; add byte ptr [rax], ch; mov ecx, esp; push rax; mov ds, word ptr [rdx + 0x48c8` |
| `0x1429fc3c5` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add ecx, eax` | `add ecx, eax; lea rax, [rbp - 0x1f0]; add rsi, rax; mov qword ptr [rbp - 0x158], rsi; imul rdx, r9; mov qword ptr [rbp - 0xd0], rdx` |
| `0x141032568` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov r8b, 0x48` | `mov r8b, 0x48; mov ecx, 0x60addbac; jb 0x1410325d6` |
| `0x1414ba235` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sbb dl, byte ptr [rsi - 0x17]` | `sbb dl, byte ptr [rsi - 0x17]; scasb al, byte ptr [rdi]; xor edx, edx; cmp rdi, rcx; setne dl; mov r8d, edx` |
| `0x1414c179d` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov ecx, ecx` | `mov ecx, ecx; mov qword ptr [rbp - 0xc8], rcx; movabs rsi, 0xe4639655c5b5ccc5; mov rdi, r15; xor rdi, rsi; imul rdi, rsi` |
| `0x140c2808a` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `leave ` | `leave ; cmp edx, 0x18; setb cl; mov rax, qword ptr [rbp - 0xe8]; lea esi, [rcx + rax]; mov rax, rsi` |
| `0x141e49a35` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add ecx, esi` | `add ecx, esi; add r10d, ebx; sub ecx, r12d; add r10d, r12d; sub ecx, edi; add r10d, edi` |
| `0x141d462de` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sub rdx, r8` | `sub rdx, r8; sub rdx, r9; movabs rcx, 0xf1355bbb7c54516e; add rcx, rdx; sub rax, r8; add r8, rdi` |
| `0x141fc733c` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `call 0x13b85bb53` | `call 0x13b85bb53; shr rcx, 0x12; and ecx, eax; lea r15, [rbp - 0xf0]; sub r15, r11; imul r15, r8` |
| `0x1414cea4e` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1409421b2` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor edi, esi` | `xor edi, esi; imul rdi, rsi; mov rcx, rdi; shr rcx, 0x3c; mov rdx, rdi; shr rdx, 0x20` |
| `0x1404abe99` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1404b2089` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add byte ptr [rax], al` | `add byte ptr [rax], al; and ecx, ebx; mov dword ptr [rbp - 0x50], ecx; and r12d, ebx; mov dword ptr [rbp - 0x48], r12d; mov ecx, edx` |
| `0x141061e7d` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `leave ` | `leave ; mov eax, dword ptr [rbp - 0x3c]; shr eax, 0xb; mov dword ptr [rbp - 0x3c], eax; mov ecx, edx; imul ecx, eax` |
| `0x14256342f` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `outsd dx, dword ptr [rsi]` | `outsd dx, dword ptr [rsi]; iretd ; test eax, 0x48c0ff48; imul eax, dword ptr [rbp - 0xe8]; movabs rcx, 0x74cad1636d7136cf; mov rsi, rax` |
| `0x141b6eb7e` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `cmp r14w, r9w` | `cmp r14w, r9w; seta r15b; xor ebx, ebx; test eax, 0x3ff; sete bl; mov r9d, ebx` |
| `0x1408b72a3` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `ror byte ptr [rax - 0x46], 9` | `ror byte ptr [rax - 0x46], 9; mov byte ptr [rdx], bh; retf 0xcc54; xor al, 0x42; xor rdx, r8; mov qword ptr [rbp - 0xd8], rdx` |
| `0x1414f8312` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add byte ptr [rcx - 0x77], al` | `add byte ptr [rcx - 0x77], al; leave ; and r9d, 0xfffffff; mov r11, rcx; shr r11, 0x1c; movabs rbx, 0xc1bba8ab3a0eb1bc` |
| `0x1414f9e0c` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov edi, r9d` | `mov edi, r9d; mov qword ptr [rbp - 0x100], r9; shr edi, 3; lea ecx, [rdi + r11]; and r11b, 7; mov esi, r14d` |
| `0x141512027` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sete r11b` | `sete r11b; movabs rsi, 0x6ba762e58b64a25b; mov rdx, r12; xor rdx, rsi; imul rdx, rsi; mov r10, rdx` |
| `0x141515d94` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xchg ebp, eax` | `xchg ebp, eax` |
| `0x1415075d0` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `or ebx, edi` | `or ebx, edi; imul r11, rdi; movabs rsi, 0x19351f1f79fe5ea6; mov rax, r11; imul rax, rsi; add rax, rdx` |
| `0x14163b07d` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `iretd ` | `iretd ; imul r15, r8; sub r13, rcx; sub r13, r15; imul r13, rbx; mov rdx, rbx` |
| `0x140ff3882` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1409b6253` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `ret 0x830c` | `ret 0x830c; mov edi, 0x61feb75d; imul rax, r14; add rax, rdx; movabs rdx, 0x9e0148a2407cf33e; imul rdx, r14` |
| `0x14109dc80` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `scasd eax, dword ptr [rdi]` | `scasd eax, dword ptr [rdi]; fmul dword ptr [rcx + rcx*4 - 0x22]; shr rsi, 0x3c; mov rdi, r11; mov ecx, edx; shr rdi, cl` |
| `0x140679b54` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `vphaddw xmm8, xmm6, xmm12` | `vphaddw xmm8, xmm6, xmm12; movzx eax, dl; and eax, ebx; mov qword ptr [rsp + 0xa0], rax; imul r12, rax; movabs rax, 0x5d1c2e76abe0fde7` |
| `0x1404fb2d7` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov rsi, rcx` | `mov rsi, rcx; mov qword ptr [rbp - 0x48], rcx; shr rdx, 0x18; mov ecx, edx; and ecx, eax; mov dword ptr [rbp - 0xb0], ecx` |
| `0x14161e7ee` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `int1 ` | `int1 ; and r9b, 7; mov r8d, r10d; shr r8d, 0xb; mov ebx, r11d; and bl, 7` |
| `0x141562221` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add dword ptr [rax], eax` | `add dword ptr [rax], eax; add byte ptr [rdi], cl; xchg edi, eax; ret 0xc208; add r15b, r11b; bt rbx, 0x3d` |
| `0x141835d19` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `fbld tbyte ptr [r12 + rdi*2]` | `fbld tbyte ptr [r12 + rdi*2]; xchg r14d, eax; imul ecx, dword ptr [rcx + rsi - 0x26], 0x958fbe48; adc ebx, esp; sub ch, ch; scasb al, byte p` |
| `0x1410aa18a` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov al, 0x78` | `mov al, 0x78; add dword ptr [rax], eax; add byte ptr [rcx + rcx*4 - 0x4b], cl; sar dh, 1` |
| `0x1410ed0da` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov rdx, qword ptr [rbp - 0x30]` | `mov rdx, qword ptr [rbp - 0x30]; xor r9, rdx; movabs r8, 0x5192580d545bc531; xor r8, r9; movabs r9, 0x96c8914e5b595a29; mov rsi, r11` |
| `0x141e6babf` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sub bh, al` | `sub bh, al; xchg ebx, eax` |
| `0x141dec387` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `shr rcx, 0x3c` | `shr rcx, 0x3c; mov r8, r9; shr r8, 0x20; shr r8, cl; movzx ecx, sil; and edi, ecx` |
| `0x141577900` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `fisttp word ptr [rbp + 0xf]` | `fisttp word ptr [rbp + 0xf]; scasd eax, dword ptr [rdi]; cli ; xor r15, rsi; movabs r10, 0x2a8c214b02535a86; xor r10, r15` |
| `0x14157f948` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov rbp, rsp` | `mov rbp, rsp; push rax; mov rcx, qword ptr [r12 + 0xa0]; mov rax, qword ptr [r12 + 0xb8]; add rcx, 8; lea rdx, [rax + 0xbf0f]` |
| `0x1415786ed` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add byte ptr [rbp - 0x77], al` | `add byte ptr [rbp - 0x77], al` |
| `0x1410f31a8` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor r10, rsi` | `xor r10, rsi; imul r10, rsi; mov rax, r10; shr rax, 0x3c; mov r11, r10; mov ecx, ebx` |
| `0x1404c36db` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `jmp qword ptr [rbx]` | `jmp qword ptr [rbx]; test dword ptr [rax + 0x48fffffc], edi; imul ecx, edx; imul r15, rdx; mov r9, qword ptr [rbp - 0x138]; and r14d, r9d` |
| `0x140cd8936` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `leave ` | `leave ; add rcx, rdi; imul rdx, rsi; mov rsi, qword ptr [rbp - 0x108]; add rsi, rdx; imul rsi, r10` |
| `0x14158156b` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `fadd dword ptr [rcx + 1]` | `fadd dword ptr [rcx + 1]; enter -0x76bb, -0x7a; mov al, 1; add byte ptr [rax], al; shr rdx, 0x20; shr rsi, 0x20` |
| `0x141f06ae6` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `imul rax, rdi` | `imul rax, rdi; mov rdx, rax; shr rdx, 0x3c; mov r8, rax; mov ecx, r10d; shr r8, cl` |
| `0x14053d027` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `test eax, 0x5bc6cafd` | `test eax, 0x5bc6cafd; mov esp, 0x8b4c8ad6; lea edx, [rax - 1]` |
| `0x140c96afb` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `imul rdi, r13` | `imul rdi, r13; sub r8, rdi; imul rsi, r10; add rsi, r8; movabs r8, 0x3f7eddaf5c90c0c4; xor r8, r15` |
| `0x141ebdf15` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `movabs rdx, 0x712d48d408ef60e5` | `movabs rdx, 0x712d48d408ef60e5; mov rcx, qword ptr [rbp - 0x158]; imul rdx, rcx; add rdx, rsi; movabs rbx, 0x78ead795bb9b4da7; imul rbx, rcx` |
| `0x141f0e69d` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov rcx, rax` | `mov rcx, rax; shr rcx, 0x3c; mov rdx, rax; shr rdx, 0x20; shr rdx, cl; xor rdx, rax` |
| `0x1415952f3` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor edi, ecx` | `xor edi, ecx; setne al; mov qword ptr [rbp - 0xf8], rax; movabs rax, 0x963ba28b4b9714b1; mov r9, rdx; xor r9, rax` |
| `0x1411c5276` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141589b18` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov ecx, esp` | `mov ecx, esp; and ecx, r15d; add ecx, ecx; add r15d, r12d; and r15d, eax; neg ecx` |
| `0x141590d50` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `movabs rcx, 0xcc64870f2db7cecf` | `movabs rcx, 0xcc64870f2db7cecf; xor rcx, rax; xor r8, rsi; imul r8, rdx; xor r8, rbx; movabs rsi, 0x4df7d94c1b940410` |
| `0x14056d42c` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `movabs al, byte ptr [0xf9663b95eb5cb948]` | `movabs al, byte ptr [0xf9663b95eb5cb948]; mov edx, 0x4d3348f1; ror byte ptr [rbx + rcx*4 + 0x4d], 0xc8; sub r9, rcx; movabs rdx, 0x6913cade9` |
| `0x14115a9ff` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xchg ebx, eax` | `xchg ebx, eax; pop rcx; jne 0x14115aa6a; pop rcx; xor r9, rsi; imul r9, rsi` |
| `0x1410cc2ce` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add rax, r8` | `add rax, r8; movabs rcx, 0xe1f94d7628878f7d; add rcx, rax; add rcx, qword ptr [rbp - 0x20]; mov r12, rbx; add rsp, 0x128` |
| `0x14126bc3f` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov r10, r9` | `mov r10, r9; shr r10, 0x26; mov rax, r13; shr rax, 0x26; mov qword ptr [rbp - 0x50], rax; mov r14, rdi` |
| `0x1407e5129` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add ecx, esi` | `add ecx, esi; mov qword ptr [rbp - 0xf8], rcx; sub r12, r8; xor rsi, rdi; movabs r13, 0x89c2c9f1115f7aa6; xor eax, eax` |
| `0x14230348b` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov r10, rsi` | `mov r10, rsi; xor r10, r8; imul r10, r8; mov rdx, r10; shr rdx, 0x3c; mov rdi, r10` |
| `0x140d569a5` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x140cdf72e` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `call 0x129a14053` | `call 0x129a14053; xor r8, rdi; imul r8, rdx; xor r8, r11; movabs rcx, 0x484520816ea87ed5; xor rcx, r8` |
| `0x1410d1a6b` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `test byte ptr [rdi + 0x4c176f35], dh` | `test byte ptr [rdi + 0x4c176f35], dh; xor ecx, esp; imul rdi, qword ptr [rbp - 8]; mov qword ptr [rbp - 0x70], rdi; mov rax, qword ptr [rbp ` |
| `0x142151c67` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `clc ` | `clc ; imul rsi, rax, 0x9f336ff; mov r14, rax; mov qword ptr [rbp - 0x188], rax; mov rbx, rsi; shl rbx, 0x1e` |
| `0x142152cee` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141055796` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `shr ecx, 0x1e` | `shr ecx, 0x1e; mov edi, ebx; mov esi, 0x3fffffff; and edi, esi; mov rdx, qword ptr [rbp - 0x60]; lea eax, [rbx + rdx]` |
| `0x14051d25c` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov edx, esi` | `mov edx, esi; mov qword ptr [rbp - 0x78], r14; mov r11d, dword ptr [r9 + rsi]; movabs r9, 0xcc687e2886704c16; xor r9, r8; add r9, rax` |
| `0x140f08523` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov ecx, dword ptr [rdx + rbx]` | `mov ecx, dword ptr [rdx + rbx]; imul r10, r13; mov r11d, dword ptr [r10 + r11]; mov eax, edi; xor al, 1; movzx eax, al` |
| `0x140d91775` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor ebx, edx` | `xor ebx, edx; imul r11, r9; xor r11, r13; mov qword ptr [rbp - 0xd0], r13; movabs r8, 0x4ba6bee304f643b9; xor r8, r11` |
| `0x1415ea025` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `fisttp word ptr [rbp + 9]` | `fisttp word ptr [rbp + 9]; out 0x4c, eax; xor ebx, ecx; imul rbx, r10; xor rbx, r8; movabs r8, 0xa6e773a83c066a87` |
| `0x1415ef6af` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `loop 0x1415ef6b8` | `loop 0x1415ef6b8; mov r13d, r14d; shr r13b, 6; shr esi, 6; mov ebx, esi; or bl, r13b` |
| `0x141f6ef3b` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `cmp esp, dword ptr [rbp - 0x140]` | `cmp esp, dword ptr [rbp - 0x140]; seta dil; sub r14d, dword ptr [rbp - 0x100]; mov rdx, r11; mov r9, qword ptr [rbp - 0x198]; add r11d, r9d` |
| `0x1422303fd` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141f70da3` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov dword ptr [rbp - 0x130], edx` | `mov dword ptr [rbp - 0x130], edx; movabs rdx, 0x922b263b6e928e97; mov rsi, qword ptr [rbp - 0xf0]; xor rsi, rdx; imul rsi, rdx; mov rcx, rsi` |
| `0x1415eb6a0` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov dword ptr [rsp + 8], ebx` | `mov dword ptr [rsp + 8], ebx; mov rdi, qword ptr [rbp - 0x70]; mov qword ptr [r12 + 0x30], rdi; mov rdi, qword ptr [rbp - 0x38]; mov qword p` |
| `0x1415edd0c` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `imul esi, dword ptr [rsp + 0x80]` | `imul esi, dword ptr [rsp + 0x80]; sub rsi, r14; add rsi, r10; imul rsi, r13; add rdx, qword ptr [rsp + 8]; add rdx, rdi` |
| `0x1415f8cc9` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1415f74db` | 1 | 1 | 0 | 0 | 0 | 0 | alt_dispatcher | `push rdx` | `push rdx; xor ch, byte ptr [rsi + 0x4dc2894d]; xor edx, ecx; imul r10, r9; mov rcx, r10; shr rcx, 0x3c` |
| `0x141589da0` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `adc ch, byte ptr [rax]` | `adc ch, byte ptr [rax]; pop r11; cmc ; clc ; add rcx, r8; mov r11, qword ptr [rbp - 0x30]` |
| `0x1415f815a` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov byte ptr [rax - 0x75], cl` | `mov byte ptr [rax - 0x75], cl; push rbp; or byte ptr [rax + 0x29], 0xca; movabs rax, 0x6681c53789e8aa44; add rax, rdx; imul rax, qword ptr [` |
| `0x1415fb8f2` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `int3 ` | `int3 ` |
| `0x1415f2f9e` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov r13, r11` | `mov r13, r11; sub r13, r10; add r8, r13; add r13, rax; mov rsi, qword ptr [rbp - 0x18]; imul r8, rsi` |
| `0x14117195f` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `fisub dword ptr [rax + 0x3949c031]` | `fisub dword ptr [rax + 0x3949c031]` |
| `0x140e10c8b` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sub eax, eax` | `sub eax, eax; movabs rcx, 0x445393a64554cce6; add rcx, rax; mov qword ptr [rbp - 0xe0], r14; imul rcx, r14; add rcx, r9` |
| `0x1415fae55` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `dec dword ptr [rcx + rbp - 0x17]` | `dec dword ptr [rcx + rbp - 0x17]; sub rcx, r11; sub rcx, rdi; movabs r10, 0xbb219f422b5d546f; add r10, rcx; movabs r9, 0x763b22ee894b9a35` |
| `0x1415f59fa` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sub rax, r13` | `sub rax, r13; movabs rdx, 0x99467f80be37e5c2; add rdx, rax; imul rdx, r10; add rdx, r13; movabs rsi, 0x6c91acd1ca49d45b` |
| `0x141602449` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov dword ptr [rbp - 0x130], edi` | `mov dword ptr [rbp - 0x130], edi; xor r8, r11; imul r8, r10; movabs r10, 0x59ad346c4c538e2f; mov r11, rax; xor r11, r10` |
| `0x140fdd3dd` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x140443476` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `ret ` | `ret ; add dword ptr [rax], eax; add byte ptr [rax], al; jmp 0x140443462; jmp 0x141e426e0; jmp 0x141e42721` |
| `0x140fab4d6` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add rsi, 0x4470f5` | `add rsi, 0x4470f5; cmp qword ptr [r12 + 0x198], 1; cmove rax, rcx; mov rax, qword ptr [rax]; mov qword ptr [r12 + 0xe8], rax; mov qword ptr ` |
| `0x14197d677` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov rcx, qword ptr [rdx]` | `mov rcx, qword ptr [rdx]; mov qword ptr [r12 + 0xe8], rcx; mov qword ptr [r12 + 0x190], rsi; mov qword ptr [r12 + 0x198], r10; mov ecx, 0x3a` |
| `0x1416130ec` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `movabs r9, 0xcc34a59aeeabe00e` | `movabs r9, 0xcc34a59aeeabe00e; xor r9, r15; or r9, rsi; movabs rdx, 0xea8eeda8da5a5169; xor rax, rdx; imul rax, rdx` |
| `0x141613ad6` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov ecx, eax` | `mov ecx, eax; or cl, al; cmp r9b, bl; seta r9b; and sil, 7; cmp sil, bl` |
| `0x1405e13c6` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sti ` | `sti ; mov rax, qword ptr [rbp - 0x98]; mov edi, dword ptr [rax + rsi]; mov rax, r15; mov ecx, eax; shr ecx, 2` |
| `0x14160df0a` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xchg esp, eax` | `xchg esp, eax; ror byte ptr [rax - 0x46], 0xd5; xor al, 0x92; xchg ebp, eax; sbb edx, dword ptr [rcx + 0x67]; push rbp` |
| `0x141e67186` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `ror dword ptr [rax + 0x29], 0xc6` | `ror dword ptr [rax + 0x29], 0xc6; movabs rdi, 0xd51170567bb586ee; add rdi, rsi; movabs rsi, 0x6e446d9cf43aa667; xor rsi, r13; imul rdi, r15` |
| `0x1416155fd` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1421941cb` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor r12, rax` | `xor r12, rax; imul r12, r13; xor rdx, rdi; imul rdx, r8; mov rax, qword ptr [rbp - 0x198]; or al, byte ptr [rbp - 0xc0]` |
| `0x1416200d2` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `std ` | `std ` |
| `0x1415bea90` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `stc ` | `stc ; and rsi, rdi; and rdx, rdi; shr r10, 0x24; mov r11, r14; shr r11, 0x24` |
| `0x141620931` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sub rcx, r9` | `sub rcx, r9; sub r14, r9; mov r10, qword ptr [rbp - 0x58]; mov rsi, qword ptr [rbp - 0x80]; add rsi, r10; add rsi, r9` |
| `0x14162dcaa` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `imul rdx, rsi` | `imul rdx, rsi; imul rcx, rsi; add rcx, qword ptr [rbp - 0xd8]; mov rsi, qword ptr [rbp - 0x28]; add rdx, rsi; mov r14, qword ptr [rbp - 8]` |
| `0x140eae9af` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `cli ` | `cli ; imul r10, rdi; mov rsi, r10; shr rsi, 0x3c; mov r12, r10; mov ecx, edx` |
| `0x141647ea5` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add ecx, eax` | `add ecx, eax; add rcx, qword ptr [rbp - 0x120]; mov qword ptr [rbp - 0xa8], rcx; add rsi, rcx; imul rsi, qword ptr [rbp - 0x1b0]; mov qword ` |
| `0x1411ad564` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `loopne 0x1411ad5b1` | `loopne 0x1411ad5b1; lea ecx, [rcx + rdx + 8]; cmovne rcx, qword ptr [rbp - 0x30]; mov qword ptr [r12 + 0x168], rcx; cmove r11, rax; add rsp,` |
| `0x14211205f` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `adc esp, dword ptr [rax + 0x1483ab9]` | `adc esp, dword ptr [rax + 0x1483ab9]; ret 0x8949; xchg esp, eax; and al, 0xac; add dword ptr [rax], eax; add byte ptr [rcx + 3], cl` |
| `0x14162fe7f` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sub ebx, edx` | `sub ebx, edx; mov r12d, dword ptr [rbp - 0x19c]; add ebx, r12d; mov rsi, qword ptr [rbp - 0xb0]; sub ebx, esi; sub ebx, dword ptr [rbp - 0x6` |
| `0x1415fdc81` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov ecx, eax` | `mov ecx, eax; shr ecx, 1; and ecx, 0x7f; mov qword ptr [rbp - 0x150], rcx; xor r12d, r12d; mov r11, qword ptr [rbp - 0x20]` |
| `0x14130c370` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov edi, 0xa2d5daed` | `mov edi, 0xa2d5daed; pop rdx; xchg esi, eax; push -0x3e76b6a4; mov r15, rax; xor r9, rdi` |
| `0x14137ca1d` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x14163d4b1` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add r13d, ebx` | `add r13d, ebx; mov qword ptr [rbp - 0x60], r12; mov r12d, 0x2d27de8; lea ecx, [r12 + r13]; mov r9d, ecx; and r9d, r10d` |
| `0x142232e69` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor esi, eax` | `xor esi, eax; mov cl, 0xa5; imul rsi, r12; movabs rdx, 0x5a4e39ce22b9c687; mov r9, r12; imul r9, rdx` |
| `0x1421cabc7` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor edi, ecx` | `xor edi, ecx; sete cl; mov dword ptr [rbp - 0xa0], ecx; movabs r9, 0x726ea74d3634ecd1; mov rbx, r13; xor rbx, r9` |
| `0x1416586b4` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `and al, 0x28` | `and al, 0x28; fadd dword ptr [rdi + rbx*2]; mul r15b; mov edx, eax; add dl, bl; mov rax, qword ptr [rbp - 0x10]` |
| `0x141665dd8` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `call 0x139679eeb` | `call 0x139679eeb; mov eax, r9d; shr eax, 0xf; mov qword ptr [rbp - 0xf0], rax; xor r11d, r11d; cmp dword ptr [rbp - 0xd8], r10d` |
| `0x14165990a` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor byte ptr [rbp + 0x4cbc3027], bl` | `xor byte ptr [rbp + 0x4cbc3027], bl; xor eax, edi; movabs rdx, 0xf17d6a4308658591; xor rdx, r15; sub rdx, rax; movabs rcx, 0x1c6db9f3cae52a6` |
| `0x1416647ff` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `clc ` | `clc ; mov dword ptr [rbp - 0xb4], r8d; xor rsi, rdi; mov r9, rdi; movabs rcx, 0x41302cafd8078d3; xor eax, eax` |
| `0x141666705` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xchg ebp, eax` | `xchg ebp, eax; div cl; outsb dx, byte ptr [rsi]; xor rdi, rcx; movabs rsi, 0xa5652c5912b13639; mov r8, r13` |
| `0x14127a781` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `movabs dword ptr [0x314c077f6d5a508b], eax` | `movabs dword ptr [0x314c077f6d5a508b], eax; jmp 0x13818b0dc; ror dword ptr [rdi], cl; xchg ebp, eax; shl dword ptr [rax], 0xd9; mov ebx, edi` |
| `0x140bea7ea` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1411e66be` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `retf 0x8948` | `retf 0x8948` |
| `0x142067083` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `cmp edx, 1` | `cmp edx, 1; mov rdi, r10; adc edx, -1; shl rdx, 0x24; movabs rcx, 0xfffffffff; and rax, rcx` |
| `0x1416b711e` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `stc ` | `stc ; add ecx, edx; add r14d, r14d; mov edi, ecx; sub ecx, r14d; shr eax, 0xc` |
| `0x140cd71bc` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov ebp, 0x49f8314d` | `mov ebp, 0x49f8314d; mov ecx, 0xbb336e59; push rbx; mov dh, 0x75` |
| `0x140d7a07d` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141a8e2d7` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `add al, byte ptr [rsi + 0x31486b06]` | `add al, byte ptr [rsi + 0x31486b06]; clc ; movabs rdx, 0xcdc5976b8d192e2b; mov rsi, r9; setne byte ptr [rbp - 6]; xor rsi, rdx` |
| `0x14168d28e` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `jmp 0xd81c8cdc` | `jmp 0xd81c8cdc; pop rax; test eax, 0x735dd4a3; xor r9, r10; imul r9, r10; mov rcx, r9` |
| `0x141aa6f23` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sti ` | `sti ; jo 0x141aa6ee5; add byte ptr es:[rcx + 0xf], al; xchg esp, eax; rol byte ptr [rcx + 0x21], 0xd0; or r8d, eax` |
| `0x1416ee1c8` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `ret 0xbb49` | `ret 0xbb49; adc dword ptr [rbx - 0x690475a3], ecx; cmp byte ptr [rax], dl; add r11, r10; imul r11, rdx; add r9, r15` |
| `0x141d40240` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `or esi, edi` | `or esi, edi; imul rsi, rdx; movabs rdi, 0x483df9abbc64684e; mov rdx, rsi; imul rdx, rdi; add rdx, rcx` |
| `0x1416a4f01` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sbb al, 0xa7` | `sbb al, 0xa7; fisttp dword ptr [rcx - 0x77]; dec dword ptr [rcx - 0x77]; stc ; xor r15, r14; imul r15, r14` |
| `0x1416a2940` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `pop rdi` | `pop rdi; add rdx, rax; imul rdx, r10; add r9, rsi; add r9, rcx; add r9, rdx` |
| `0x1416b431f` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov esi, ebx` | `mov esi, ebx; mov rbx, rcx; sub rbx, r10; add r8, rbx; add rbx, rsi; movabs rsi, 0x4954a0bdc88d5086` |
| `0x1429adc17` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor rax, r15` | `xor rax, r15; movabs rdx, 0x5389939332a51a5b; mov rsi, r11; xor rsi, rdx; imul rsi, rdx; mov rcx, rsi` |
| `0x1429ade3c` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `call 0x18b730f8d` | `call 0x18b730f8d; imul eax, edi; xor rsi, rax; movabs rcx, 0x811651274c1fc641; xor rcx, rsi; mov rdx, rcx` |
| `0x1416b5609` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `scasd eax, dword ptr [rdi]` | `scasd eax, dword ptr [rdi]; ror byte ptr [rcx + rcx*4 - 0x2f], 1; shr rcx, 0x3c; mov r12, r10; shr r12, 0x20; shr r12, cl` |
| `0x1416aaf42` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `jmp 0x107f3f883` | `jmp 0x107f3f883; shr r14, 0x20; shr r14, cl; movabs rcx, 0x61caa4601be2c5f0; mov rsi, qword ptr [rbp - 0x358]; movups xmmword ptr [rcx + rsi` |
| `0x142182d38` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `shr edi, 0x20` | `shr edi, 0x20; shr rdi, cl; movabs rcx, 0x333310ce6ca56ba8; xor rcx, rax; or rcx, rdx; xor rdi, r12` |
| `0x141232e70` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `imul edx, dword ptr [rbx + 0x4c], -0x77` | `imul edx, dword ptr [rbx + 0x4c], -0x77; out 0x48, eax; xor edi, esi; imul rdi, rsi; mov rcx, rdi; shr rcx, 0x3c` |
| `0x14274b95a` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov qword ptr [rbp - 0x70], r15` | `mov qword ptr [rbp - 0x70], r15; movabs rax, 0xc6bd61310289fa1e; xor rax, r14; movabs rdi, 0x8c5e99dfea49a7a5; add rdi, qword ptr [rbp - 0xd` |
| `0x1419e2023` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov rdx, r8` | `mov rdx, r8; mov qword ptr [rbp - 0x40], r8; movzx ecx, byte ptr [rcx + r9]; movabs rsi, 0x576c73ba64c8936d; mov r8, rcx; mov r10, rcx` |
| `0x14134db12` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `loope 0x14134db5d` | `loope 0x14134db5d; shl esp, 0x1a; or r11, r12; and ecx, r8d; mov r12d, 0x3ffffff; cmp ecx, dword ptr [rbp - 0x48]` |
| `0x140a84b22` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `insd dword ptr [rdi], dx` | `insd dword ptr [rdi], dx; enter 0x2844, -0x12; add sil, r9b; and sil, 7; cmp sil, 1; sete r8b` |
| `0x141af22c9` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `ret 0xb848` | `ret 0xb848; xchg ebx, eax; push rdx; mov dh, 0xb9` |
| `0x141af238c` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `test al, 0xfe` | `test al, 0xfe` |
| `0x140de352c` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `cmp eax, r8d` | `cmp eax, r8d; adc r10d, 0x1ad2d0; movabs rax, 0x3ffffffffff; and r9, rax; mov edi, r10d; sub edi, esi` |
| `0x142069503` | 1 | 1 | 0 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1420695f6` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov esi, 0x31bad272` | `mov esi, 0x31bad272; rep movsb byte ptr [rdi], byte ptr [rsi]` |
| `0x142069608` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `stosd dword ptr [rdi], eax` | `stosd dword ptr [rdi], eax; movabs byte ptr [0xf83149f0894d5b9c], al; imul r8, rdi; mov rcx, r8; shr rcx, 0x3c; mov r10, r8` |
| `0x140b0ab9e` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `out dx, al` | `out dx, al; movabs rcx, 0x1440046b0811730b; xor rcx, rax; or rcx, r15; xor rsi, rdx; imul rsi, r8` |
| `0x141b03f60` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `sbb cl, byte ptr [rcx + rcx*4 - 0xa]` | `sbb cl, byte ptr [rcx + rcx*4 - 0xa]; xor rsi, rdx; imul rsi, rdx; mov rcx, rsi; shr rcx, 0x3c; mov r8, rsi` |
| `0x141b04105` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `imul r9, rdx` | `imul r9, rdx; xor r9, rax; mov qword ptr [rbp - 0x358], r9; mov rax, r9; sub rax, rdi; sub rax, r13` |
| `0x141b0423e` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov ebx, edx` | `mov ebx, edx; shr r11, 0x20; shr r11, cl; movzx ecx, dl; and r9d, ecx; mov qword ptr [rbp - 0xe0], r9` |
| `0x141b042a5` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `lea edx, [rax + rdi]` | `lea edx, [rax + rdi]; add rdx, rsi; movabs rbx, 0x1b671d29b3239897; mov rax, qword ptr [rbp - 0x270]; mov r14, rax; xor r14, rbx` |
| `0x141b04449` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `test dword ptr [rax + 0x48fffffd], ecx` | `test dword ptr [rax + 0x48fffffd], ecx; mov edx, 0xcb9f0e24; mov al, 0x27` |
| `0x1414f5fa2` | 1 | 1 | 0 | 0 | 0 | 0 | alt_dispatcher | `push -0x15` | `push -0x15; mov dh, 0xa8; mov r10, r15; xor r10, r8; imul r10, r8; mov rsi, r10` |
| `0x14285d826` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `xor rax, r8` | `xor rax, r8; lea r8, [rbp - 0x88]; sub r8, r11; sub r11, r15; or rax, rsi; setne al` |
| `0x14151d999` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `jge 0x14151d92b` | `jge 0x14151d92b; lea rsi, [rax + rdi]; mov r12, qword ptr [rbp - 0x110]; imul rsi, r12; add rcx, rsi; inc bl` |
| `0x14150d16a` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `pop rdx` | `pop rdx; add rcx, r9; add rcx, r8; add rax, rdi; mov r8, rbx; sub r8, rdi` |
| `0x14150d1be` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `adc rdi, rdx` | `adc rdi, rdx; mov qword ptr [r15 + 0x158], r8; or r14b, r11b; mov dl, byte ptr [rbp - 1]; and dl, byte ptr [rbp - 0xa0]; mov eax, dword ptr ` |
| `0x14138d1ea` | 1 | 1 | 0 | 0 | 0 | 0 | handler | `mov edx, 0x8473490c` | `mov edx, 0x8473490c; adc byte ptr cs:[rax], cl; fimul word ptr [rax + 1]; ret 0xb848; clc ; cdqe ` |
| `0x140c5d5d1` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add edx, edx` | `add edx, edx; shl edi, 0xb; lea ebx, [rdi + r10]; add ebx, 0xd8d7; add edi, r10d; mov r13d, r10d` |
| `0x140c5d606` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `shr ecx, 0x11` | `shr ecx, 0x11; xor eax, eax; cmp edx, r13d; seta al; cmp ecx, r13d; adc eax, r8d` |
| `0x140c5d63b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add byte ptr [rcx - 0x77], al` | `add byte ptr [rcx - 0x77], al; ret 0xe8c1; or eax, dword ptr [rcx - 0x3f]; in al, dx; adc byte ptr [rbx - 0x73], al; adc al, 0x4c` |
| `0x140c5d670` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `iretd ` | `iretd ; and edi, eax; cmp ebx, edi; adc dx, 0; cmp ebx, r12d; adc r10w, r9w` |
| `0x140c5d6a5` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jl 0x140c5d6a7` | `jl 0x140c5d6a7; add byte ptr [rcx], ah; shr byte ptr [rcx], 1; ret ; mov eax, ebx; add eax, r8d` |
| `0x1406e1f5d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror byte ptr [rcx + 0x31], 1` | `ror byte ptr [rcx + 0x31], 1; fimul dword ptr [rax - 0x77]; pop rbp; mov al, 0x48; mov ecx, 0xb28a094d; cmp dl, r10b` |
| `0x140421634` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf4648006a57cef8a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043d1b8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2a575ae9fc9fede9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403feec1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7cf2258acfa16e16; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f96c4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1ec2c1037b2a1f55; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040320f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2a2c8067903a2281; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fcbb7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe222c2d1a11f22b1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049e296` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfd9dff7d0748a9dd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c58b7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa57702f385d2cdd7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048d793` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7f60dac33e7ca092; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140420445` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14189ddb2; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x14049504d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142a63d3b; jmp 0x142a63d66` |
| `0x140499df5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142b4d814; jmp 0x142b4d83f` |
| `0x14044c66e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc4a7512d4fa568b9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041aa62` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3388452a19542fb2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042a8c4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x613dca1ec934e8e1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140468ee3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x41dfba31bb901fdc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048643f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8400c2105a0d468b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141497c87` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1403aecca` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400d9010; mov rsp, r12` |
| `0x140481536` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2d2ed0e5c0a43dc6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ea321` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbcd03df6f38361f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048532e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1a387065a0482b7b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140443f1c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc1f122b75fc9db8d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140464591` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcafbdf65af56c235; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043c0f7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4d006e306d1dd708; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140401ef3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x377083a74ae1c57f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cef18` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x73dc6f239afd8fa1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140443edb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xffabe3ca01c620fc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039e607` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x19120c24f941184f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140417ad8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x98078fe482a34932; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404221a2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x692848b4807f260b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f238c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xabf3d3fee1e02c2e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403eb864` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3d56cfc1132f77ef; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049ac22` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2fa159bd59d6d2a2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140431058` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x15716faf0c843f5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140458170` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc0313ebf8f8ac3e6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c8e5e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe45dd5560b84a217; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404857d6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x303d19c798545f15; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403acf5e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6c6fc085537170b2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140e2c5d9` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rdi, rsi` | `mov rdi, rsi; mov qword ptr [rbp - 0x100], rsi; mov esi, r9d; shr esi, 0xa; mov dword ptr [rbp - 0x16c], esi; mov r9d, r10d` |
| `0x14040c28e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x30ab01f987ab1016; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140453ac7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x57de3bbc8627076c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403afdd6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x68f4b51a64a2ac25; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140447348` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb2297fdabd9d99fa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b1043` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x47afa847761dba24; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140bfa4ec` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x14039a0d5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf46a3515eb5b77d0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b9313` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdb494462a7a3dac6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140407643` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414e87cf; jmp 0x1414e87fa` |
| `0x140456259` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x701acfa90ff8531f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048d59c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x58a4fdfb2a99d9a6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140479704` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4749fbbc1529d782; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404366a2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141bfb73e; mov rsp, r12` |
| `0x140441365` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141dde4b3; mov rsp, r12` |
| `0x14049ddf1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142bd110a; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x140399d91` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400611b7; jmp 0x140076fdd` |
| `0x1403e256c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401d8dee; jmp 0x140fcd613` |
| `0x14049a442` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142b5be1a; jmp 0x142b5be45` |
| `0x140478f95` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142690a7d; jmp 0x142690aa8` |
| `0x14046bba0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x935e2df17028b4fd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041af96` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc96fd1540d0e54ff; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fc201` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x186c7ecc59d9b132; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141d2e4cb` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor ch, bh` | `xor ch, bh` |
| `0x1414776ba` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror dword ptr [rdi + rcx - 0x51], cl` | `ror dword ptr [rdi + rcx - 0x51], cl; fadd dword ptr [rax + riz - 0xd]; xor r11, r9; movabs rax, 0xe7c8dd560dcc04c0; cmp r11, rax; mov ecx, ` |
| `0x1410775f6` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `or byte ptr [rbp - 1], bl` | `or byte ptr [rbp - 1], bl; loopne 0x141077644; lea eax, [rsp + 0xe8]; cmp qword ptr [r12 + 0x198], 1; lea rcx, [r12 + 0x190]; cmove rax, rcx` |
| `0x141d2e59b` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141477c62` | 1 | 0 | 1 | 0 | 0 | 0 | alt_dispatcher | `push rbp` | `push rbp; ror byte ptr [rcx + 0xf], 0xaf; xlatb ; mov qword ptr [rbp - 0x10], rdx; imul r14, r15; mov qword ptr [rbp - 0x20], r14` |
| `0x14147778c` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov eax, 0xcaedbab3` | `mov eax, 0xcaedbab3; pop rax; fisubr dword ptr [rdx - 0x2f]; mov r10, r14; xor r10, r8; imul r10, r8` |
| `0x1410776ca` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rdx, qword ptr [r12 + 0xe8]` | `mov rdx, qword ptr [r12 + 0xe8]; mov qword ptr [rbp - 0x78], rdx; imul rcx, r8; mov r14, r8; mov r8, qword ptr [r12 + 0xf0]; mov rdx, qword ` |
| `0x141d2e67d` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141437d43` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `pushfq ` | `pushfq ` |
| `0x141c8897c` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `dec dword ptr [rdi]` | `dec dword ptr [rdi]; xchg edi, eax; sal dword ptr [rcx], 0xf6; cmp r11d, edi; seta sil; mov edi, ecx` |
| `0x141437e97` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `clc ` | `clc ; and eax, ebx; xor r15d, r15d; cmp r11d, edx; seta r15b; mov r8, qword ptr [rbp - 0xe8]` |
| `0x141c88ab7` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sub ecx, eax` | `sub ecx, eax; sub rcx, rsi; movabs rdi, 0xc07526f854fa9196; add rdi, rcx; add rax, qword ptr [rbp - 0x98]; add rax, rsi` |
| `0x141437d80` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul r8, rax` | `imul r8, rax; xor r8, r11; mov qword ptr [rbp - 0xc8], r8; add rsi, r8; sub rsi, r12; sub rsi, r15` |
| `0x141437fb3` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `cmpsd dword ptr [rsi], dword ptr [rdi]` | `cmpsd dword ptr [rsi], dword ptr [rdi]` |
| `0x141c48b9d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor rsi, rdx` | `xor rsi, rdx; movabs rdi, 0x6c89292ac55ae495; mov r8, r15; xor r8, rdi; imul r8, rdi; mov rcx, r8` |
| `0x141c88bd7` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sal dword ptr [rcx], 1` | `sal dword ptr [rcx], 1; dec dword ptr [rcx + rcx - 0x3f]; sete dil; movabs r8, 0xb349d165d6e4cc51; mov r9, r11; xor r9, r8` |
| `0x141437e9d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `cmp r11d, edx` | `cmp r11d, edx; seta r15b; mov r8, qword ptr [rbp - 0xe8]; mov r9, qword ptr [rbp - 0x38]; mov r11, qword ptr [rbp - 0x50]; mov qword ptr [r1` |
| `0x141c48cbe` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor r8, rdi` | `xor r8, rdi; imul r8, rdi; mov rcx, r8; shr rcx, 0x3c; mov rsi, r8; shr rsi, 0x20` |
| `0x141438200` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x141c48dd9` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `fisttp word ptr [rax + 0x31]` | `fisttp word ptr [rax + 0x31]; mov qword ptr [rbp - 0x68], rbx; mov rcx, rbx; mov rdi, qword ptr [rbp - 0x138]; sub rcx, rdi; mov rsi, qword ` |
| `0x141077c94` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `test dword ptr [rcx + 0x29], 0xff2949df` | `test dword ptr [rcx + 0x29], 0xff2949df; sub r15, rdx; sub r15, r10; movabs rax, 0xc06fe7b7be6e5763; add rax, r15; add r9, qword ptr [rbp - ` |
| `0x1414780e7` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul ecx, esp` | `imul ecx, esp; add rsi, r9; movabs rdi, 0x1b9df8b05c030c25; xor rdi, r10; movabs r8, 0x40dc3998f0e9865a; xor r8, r10` |
| `0x141077dee` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov edx, ebp` | `mov edx, ebp; mov ecx, r10d; xor cl, 0xef; add cl, 0x98; mov r13, qword ptr [rbp - 0x48]; shr r13, cl` |
| `0x141077f37` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `nop dword ptr [rbp + 0x4d]` | `nop dword ptr [rbp + 0x4d]; xor ecx, ebp; not r13b; movzx r13d, r13b; and r13d, 1; mov r12, qword ptr [rbp - 0xe0]` |
| `0x141078089` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov dword ptr [rdi + 0x100], ecx` | `mov dword ptr [rdi + 0x100], ecx; mov rdx, qword ptr [rbp - 0x38]; or rdx, qword ptr [rbp - 0x20]; or rdx, qword ptr [rbp - 0xc0]; mov eax, ` |
| `0x1410781d2` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov dword ptr [rbp - 0x30], ecx` | `mov dword ptr [rbp - 0x30], ecx; mov qword ptr [rbp - 0x1b0], rsi; movabs rax, 0xe9302dfdcf95a989; xor rax, r15; movabs rcx, 0xf24da3221723e` |
| `0x141438886` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov ecx, 0x6306a449` | `mov ecx, 0x6306a449; and ebp, ebp` |
| `0x141c894a6` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `loop 0x141c894f0` | `loop 0x141c894f0; imul edx, ecx; movabs rcx, 0x31032018eeb9d725; add rcx, rax; add rcx, rdx; mov qword ptr [rbp - 0x40], rcx` |
| `0x14143876a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `int 0xf4` | `int 0xf4; movsd dword ptr [rdi], dword ptr [rsi]; insb byte ptr [rdi], dx; add r10, rcx; imul r10, rdx; add r10, r14` |
| `0x14147899d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sub rax, r13` | `sub rax, r13; sub rax, r10; mov rcx, rax; movabs rax, 0x6e332c2e02c5cd9e; add rax, rcx; add r13, qword ptr [rbp - 0x40]` |
| `0x141c49584` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add eax, eax` | `add eax, eax; add rax, r9; add rax, r10; add rax, qword ptr [rbp - 0x50]; movabs rcx, 0xd5893d26e0ed5b7a; add rcx, rax` |
| `0x141c895ba` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add byte ptr [rdi], cl` | `add byte ptr [rdi], cl; xchg esp, eax; ret 0xda21; or edx, eax; add edx, esi; add r9d, r11d` |
| `0x14143887f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jmp rax` | `jmp rax; mov rax, qword ptr [r12]; movabs rcx, 0x6382ed216306a449; add rcx, rax; mov qword ptr [r12], rcx; movabs rdx, 0xb86361316bad0785` |
| `0x141438545` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `pop rcx` | `pop rcx; ret ; test al, 0x49; add ebx, eax; mov r12, qword ptr [rbp - 0x88]; imul r11, r12` |
| `0x1414388fd` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov ebp, 0xffc80148` | `mov ebp, 0xffc80148; loopne 0x141438959; sub rsp, 0xa8; mov rax, qword ptr [r12 + 0x158]; movabs rdx, 0xc5b9988d5daa29a9; mov rdi, rax` |
| `0x1403a9c77` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc259937f00d1de16; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140499766` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142b446a1; mov rsp, r12` |
| `0x14046afa5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14246e3ad; mov rsp, r12` |
| `0x1403ad759` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400cfb50; mov rsp, r12` |
| `0x140426b63` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141990d21; mov rsp, r12` |
| `0x1403b328f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb5fbd24d0aed6769; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403eebf8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf8d3649e71d8c56b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140489a8d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf6271cfc0996b6b9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140403a0f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3942c1a397810e1a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048c9a2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x10af69827ceeb80d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1414ff1ed` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `cli ` | `cli ; sub rcx, rdi; movabs rsi, 0x4098a9346752e20e; sub rsi, rax; imul rsi, qword ptr [rbp - 0x10]; sub rdx, rsi` |
| `0x14044c8a1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x15de4031ac914d3e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044acdc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x56ddf4be84c2b16f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a5a00` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400af43d; jmp 0x1400cbfef` |
| `0x1404634e4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1423533a1; jmp 0x1423533cc` |
| `0x1403ab798` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400c72be; lea rsp, [rsp - 0x1c0]` |
| `0x1414c1a59` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov qword ptr [rbp - 0xd0], rsi` | `mov qword ptr [rbp - 0xd0], rsi; imul rdi, rax; sub r14, r9; add r14, rsi; sub r14, rdi; movabs rax, 0x17dcc470a4dd9d8a` |
| `0x1403c16be` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x223a5946a8aa3a4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140469a75` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa11e7824d7eeac9d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049302b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov qword ptr [r12 + 0x1a0], rbx` | `mov qword ptr [r12 + 0x1a0], rbx; mov qword ptr [r12 + 0x198], rax; jmp rbp; mov rbx, 1; jmp 0x14049302b; jmp 0x1429f947f` |
| `0x1403fa5a2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14024791b; jmp 0x141322d1a` |
| `0x1403bd581` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x490edd41e2d905a2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140438c34` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141c69913; jmp 0x141c6993e` |
| `0x14044e312` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1420283fb; jmp 0x142028426` |
| `0x1403e5a09` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfc897b33cf5259d3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044dd5d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14200e791; jmp 0x14200e7bc` |
| `0x140427feb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1419c6049; jmp 0x1419c6074` |
| `0x1403abe16` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeaa3617b66bc07b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046159a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14230d7a5; jmp 0x14230d7d0` |
| `0x1404615c3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xca4ea2464bbb92ed; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1414c32dc` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror dword ptr [rax - 0x2d], 1` | `ror dword ptr [rax - 0x2d], 1` |
| `0x1403ad612` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xef410a7a1a9b9c33; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1414c914f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rcx, rsi` | `mov rcx, rsi; shr rcx, 0x3c; mov rbx, rsi; shr rbx, 0x20; shr rbx, cl; movabs rcx, 0x5522d4a0909f3565` |
| `0x14049da37` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6580b4dd7850c44f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044e4c5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7c16212d215097b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140443d09` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6710b6bda84b2ba7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039ccfa` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xebeb4411a88d25ed; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040b6c8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2c9022bf31670eda; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045bf39` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4ae19a469ce1569b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040ad82` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7f13e47c16df557a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140c27f7b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul ebx, dword ptr [rbp - 0x10]` | `imul ebx, dword ptr [rbp - 0x10]; mov r11, qword ptr [rbp - 0x68]; mov edi, r11d; and dil, byte ptr [rbp - 0x30]; sub r9, rbx; movabs rax, 0` |
| `0x14040749a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9919244317a70e8e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b69c6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9e59176377a731c7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047644e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdee0ac63217de055; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140391be6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa1ece9d1e6fa0602; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a8668` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400b938c; jmp 0x1400deb68` |
| `0x14044067d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141db5c1a; mov rsp, r12` |
| `0x141493116` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov dword ptr [rbp - 0x168], edx` | `mov dword ptr [rbp - 0x168], edx; xor edx, edx; or rcx, rdi; sete dl; movabs rdi, 0xddbad746a72231d7; mov r9, rax` |
| `0x1414931a0` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jmp 0x10bd27de1` | `jmp 0x10bd27de1; shr rdx, 0x20; shr rdx, cl; movabs r10, 0x6c559b9c9132d5b1; mov r11, rax; xor r11, r10` |
| `0x14146322b` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x14146356b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror dword ptr [rcx - 0x47b70fb3], 0xa3` | `ror dword ptr [rcx - 0x47b70fb3], 0xa3; push 0x49; push rsi; sub eax, 0x4c1d5891; mov dword ptr [rbp - 0x130], ebx; mov rdx, r11` |
| `0x1403d443c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x983e562e27b78e4e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1420f5f0a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `and sil, 7` | `and sil, 7; mov edi, ecx; and dil, 7; shl cl, 3; cmp sil, 3; setb r8b` |
| `0x1414c8550` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `dec byte ptr [rax - 0x77]` | `dec byte ptr [rax - 0x77]; stc ; shr rcx, 0x3c; mov rax, rdi; shr rax, 0x20; shr rax, cl` |
| `0x1414d5ef4` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul r9d, r11d` | `imul r9d, r11d; add r9d, r8d; add r9d, esi; mov dword ptr [r12 + 0x1a8], r9d; movabs rcx, 0xeb628504df04ec8a; movabs rax, 0x149d7afb20fb1376` |
| `0x1403e52d7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401e325c; mov rsp, r12` |
| `0x1403bc5bf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140130b20; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x140407786` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414e9e77; mov rsp, r12` |
| `0x140429ad0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141a11254; jmp 0x141a1127f` |
| `0x14049a5c9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142b5e8b3; mov rsp, r12` |
| `0x14042114d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1418c6647; jmp 0x1418c6672` |
| `0x140488467` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbdb31ec31b93ca88; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14089150b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `shl byte ptr [rsi + 0x44], 0x39` | `shl byte ptr [rsi + 0x44], 0x39` |
| `0x140398ec7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14005c42d; jmp 0x140066494` |
| `0x1403d27f5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcce861d76d8e8132; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bac5d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140115f96; jmp 0x140173014` |
| `0x140400683` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x97d8d09ffe41ea33; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044fab9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6ce30a5171556626; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042ffd5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x99b15837f828986e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f347b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402472c2; jmp 0x14121d641` |
| `0x140524c57` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `inc dword ptr [rbx - 0x73]` | `inc dword ptr [rbx - 0x73]; add al, 0x74; add eax, 0x2092; mov dword ptr [rbp - 0x20], eax; and eax, 0x3f; shl eax, 5` |
| `0x140453041` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1420e8d05; mov rsp, r12` |
| `0x140459ab5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5608dfbb07d4b6db; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140427157` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add dword ptr cs:[rcx + rcx*4 - 0x1c], ecx` | `add dword ptr cs:[rcx + rcx*4 - 0x1c], ecx; call 0x14038d3d8; lea rsp, [rsp + 0x1c0]; call qword ptr [rsp + 8]; lea rsp, [rsp - 0x1c0]; call` |
| `0x1403e0bba` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x743c87fceb7a77f6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140496bbb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa9a3b37108b82a16; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1414de2ef` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `adc dword ptr [rbx], 0x49` | `adc dword ptr [rbx], 0x49; add edx, eax; xor r9, rbx; imul r9, r11; movabs r11, 0x91dd4ecc9663625d; mov rbx, rdx` |
| `0x140c3674f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add eax, dword ptr [rcx + 0x21]` | `add eax, dword ptr [rcx + 0x21]; rol dword ptr [rcx + 0x39], 0xf9; mov r10, r9; mov r9d, edx; adc r9d, 0; mov edi, r9d` |
| `0x14041929c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3f3f4a067d4bc384; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140396e73` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe9b836a48f9d3d8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140458f17` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x65cf9af7dbacc0d8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141780b48` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `shr edi, 9` | `shr edi, 9; lea eax, [rdi + rdi]; or r15b, al; add sil, 2; and r15b, sil; test dword ptr [rbp - 0x80], 0x3ff` |
| `0x1403d2229` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x34900bfa53086a05; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140426de7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xede414a491114da2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dfe30` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeea8917f931a07fe; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c0ce7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6a8590f1a3f55516; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404806f4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x62e7a394e4e0fdea; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1414e795e` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor esi, ecx` | `xor esi, ecx; sub r14, rsi; movabs rcx, 0x1d3625e5bf29aacb; add rcx, r14; imul rcx, r12; add rsi, qword ptr [rbp - 0xd0]` |
| `0x14046ed0a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1f0dfcdecd0da6b8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404381ba` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141c47fc7; jmp 0x141c47ff2` |
| `0x140399f20` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x92ddb41962c9b3e9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140441e97` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc24329875b94eb6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f558a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7b786d85d8b3d496; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140448a36` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5d85c245b6c0b222; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140449a6c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x95560fc342c75da8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040c911` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x96bb18206e2bdc9c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c2401` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd299b5eb7e9faa21; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ee4d6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9eb080db72667c1b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c0c7e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3c280685ef771f2e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404207a9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe8d6e8a71e38b427; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046a194` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x42482fdeea211d0f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404870fd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x622160f9869c83a4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140483e58` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x225352918eaa61f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c0140` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x21cd931a8cf76aea; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1414ef1c8` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov eax, dword ptr [rbp - 0xb0]` | `mov eax, dword ptr [rbp - 0xb0]; imul rax, r8; mov r9, qword ptr [rbp - 0x30]; mov rcx, r9; imul rcx, r8; movabs rdx, 0xc16fb8d67dbda6b8` |
| `0x1404341f5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141ba05fc; mov rsp, r12` |
| `0x14048c470` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142901dd5; jmp 0x142901e00` |
| `0x1404696fe` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14243701e; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x140492903` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9d1ac98e8f4f7b9e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140406756` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414cd8ff; jmp 0x1414cd92a` |
| `0x1403bf1b8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5dd4865c99b0e3e8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bfa3d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14014cff3; jmp 0x1401884e9` |
| `0x1404191b0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc3acea74ed0bc050; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048db8a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x895e831c37ae18e5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140493f1e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x22caa9aff6b827a4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b87d4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe003047ab52540b3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b31c2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x85b3b7e5d2b2f3c1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140488fa4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3b133b4539d2253c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c4e9f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc70c155660706604; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b1359` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2b5eca1c7f9a43be; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046d96b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd16f2b791c16500b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046d5f3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd7abbb08c4677a1f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140413dae` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbd501c2c110b51d7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404894c3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa9a6dcac3bf5c305; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14153186b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor eax, edi` | `xor eax, edi; imul r8, rdi; mov rcx, r8; shr rcx, 0x3c; mov rsi, r8; shr rsi, 0x20` |
| `0x1403b0b22` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x30ad80bf740aaca6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045902f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf3312b14a4995dfe; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141537e20` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `movabs r15, 0xb969eb6ee2d9aa7` | `movabs r15, 0xb969eb6ee2d9aa7; add r15, rax; imul r15, qword ptr [rbp - 0x90]; movabs rax, 0xf469614911d26559; add rax, r14; add rax, r15` |
| `0x1414f66e6` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xlatb ` | `xlatb ; mov qword ptr [rbp - 0x10], rdi; sub rcx, rdi; movabs r9, 0x59b23eb1b10f4d71; add r9, rcx; mov rax, qword ptr [rbp - 0x88]` |
| `0x14039a992` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7410b1e612ec2dbb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140440a02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2e8dbafe4fa6eda2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141502d79` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rcx, rax` | `mov rcx, rax; movabs rsi, 0xfffffffff; and rcx, rsi; mov rdx, qword ptr [rbp - 0x68]; add rdx, rax; and rdx, rsi` |
| `0x14049205f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x518adbc4e24e37c0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b4787` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa645a43d88fdd1ff; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043a274` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8193d633759d2a46; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140431373` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8da66f873811c374; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fdd65` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa48447013e7f1542; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040ed6b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfe1d565c25a35d5d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f8ddc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x82a9bdbd755d8f3d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046f6b5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa1ef99c0466fc8cf; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046f05e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf396ad5056986f57; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404756b3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf7d617af93947ea0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140465fd4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6762af55b421ecfa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140433525` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbfafad2c5aba73b8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b46d8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400f55cb; jmp 0x140972f4c` |
| `0x1403b5eb5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x12d11476f6cf8c39; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141550123` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov eax, 0x132030e0` | `mov eax, 0x132030e0; mov ecx, 0x4c951238; add eax, edx; imul rax, r13; sub r10, rax; lea rdx, [r10 + rcx]` |
| `0x141506aa8` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `test dword ptr [rax - 0x75], 0xf4cd875` | `test dword ptr [rax - 0x75], 0xf4cd875; scasd eax, dword ptr [rdi]; dec byte ptr [rax - 0x48]; xchg ebp, eax; xor eax, 0x8bb37810; inc al` |
| `0x140438d8e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4a1520abd9103909; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140411af6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14169e412; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x14043e869` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xed9325b81a26d87e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c0d91` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8ed82d134345c6c1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b5105` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8f60485ce2830caf; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c5e28` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xaf8861a196d66a69; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dc8fd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8c12ad8433dc13bd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403abdee` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xaa8a6fc8abd0bc9e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403de861` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401b711b; lea rsp, [rsp - 0x1c0]` |
| `0x14049a8cf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7f61105205b2ea45; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048c0dc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xaa5b130985a4d863; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043a11d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x530e14b19f62d883; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140445bc7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1d822f42cf8bcc96; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043500d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa55b6fd5c452b8fc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140392e65` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14001875b; jmp 0x1404f6887` |
| `0x140c67e8b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov eax, dword ptr [rbp - 0x70]` | `mov eax, dword ptr [rbp - 0x70]; sub rcx, rax; mov rdx, rbx; imul rcx, rbx; add rcx, rax; mov rax, qword ptr [rbp - 0x90]` |
| `0x140479fa9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1426b857d; jmp 0x1426b85a8` |
| `0x140487b0e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142852500; mov rbp, qword ptr [r12 + 0x198]` |
| `0x140462c5d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1423453e2; jmp 0x14234540d` |
| `0x140495995` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142a81dc6; mov rsp, r12` |
| `0x1403f02ff` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14023561f; jmp 0x1411aa997` |
| `0x14046ffb5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14254b0b9; mov rsp, r12` |
| `0x140422393` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1418f8973; jmp 0x1418f899e` |
| `0x140405caf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414b3e1b; jmp 0x1414b3e46` |
| `0x1403dfd3c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401c48ef; mov rsp, r12` |
| `0x1403f137f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14023be5b; jmp 0x1411bfaaa` |
| `0x1403d2d6e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140182859; jmp 0x140dd07b6` |
| `0x140459d42` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1421fcf2d; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x14049d74f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142bbd334; jmp 0x142bbd35f` |
| `0x1403ab77e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400c5f10; lea rsp, [rsp - 0x1c0]` |
| `0x1404378b6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbdcc45909535d94c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140394b7e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb65765dbc414062c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cc74c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140175573; mov rsp, r12` |
| `0x14056311d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov r15d, esi` | `mov r15d, esi; and r15d, r12d; sub esi, edx; sub esi, ecx; mov r13d, esi; and r13d, r12d` |
| `0x1403f64c6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14024766a; mov rsp, r12` |
| `0x140466ac5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1423d027f; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x140c18a92` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul rsi, rbp` | `imul rsi, rbp; add rcx, rsi; movabs rdx, 0x343d40719831ec50; mov qword ptr [rdx + rax], rcx; movabs rcx, 0xe962edbb0b7eacf5; xor rcx, r12` |
| `0x14039dc89` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe17c3cbdedd6d84; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14154d849` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul edi, ecx` | `imul edi, ecx; add rdi, rsi; xor rax, r9; imul rax, r8; movabs rsi, 0xb769d722b11aca77; mov r8, r13` |
| `0x1403c8b96` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x81ed70d0da685f67; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141515c9a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov ecx, esi` | `mov ecx, esi; mov rax, qword ptr [rbp - 0x1d0]; sub r9, rax; imul r9, qword ptr [rbp - 0x40]; movabs r15, 0xa85a73805d7c977e; mov rdx, r15` |
| `0x140431c8e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141b44da0; mov rsp, r12` |
| `0x1403a8073` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf78763ce13aafeba; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140450cbf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142084a27; jmp 0x142084a52` |
| `0x14046924e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14242b54c; jmp 0x14242b577` |
| `0x140418b5f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf67b63912806e485; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1414dc921` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add dl, r8b` | `add dl, r8b; sub r11b, dl; movabs rax, 0xfffffffffffffff; and rax, r13; movzx ecx, r11b; shl rcx, 0x3c` |
| `0x1414ecc78` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `fbstp tbyte ptr [rcx]` | `fbstp tbyte ptr [rcx]; test byte ptr [rcx - 0x46], 0xff` |
| `0x1414dcda7` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add byte ptr [rax], al` | `add byte ptr [rax], al; add byte ptr [rax - 0x48], cl; adc al, 0xef; hlt ; outsd dx, dword ptr [rsi]; jo 0x1414dce0e` |
| `0x1414ecd5c` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror dword ptr [rdi], 0xb6` | `ror dword ptr [rdi], 0xb6; ror dword ptr [rcx + rcx*4 - 0xe], 0x21; ror byte ptr [rax - 0x77], 1; test dword ptr [rax - 1], ebx` |
| `0x1414dcae2` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul rdx, rax` | `imul rdx, rax; imul rcx, rbx; sub rdx, rsi; add rsi, rcx; sub rdx, rcx; imul rdx, r14` |
| `0x1420209fd` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `seta cl` | `seta cl; test eax, 0x1fff; sete al; mov esi, r11d; and sil, al; or sil, cl` |
| `0x141cfdcf2` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rdi, r15` | `mov rdi, r15; xor rdi, rsi; imul rdi, rsi; mov rcx, rdi; shr rcx, 0x3c; mov rax, rdi` |
| `0x1414ad0c9` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `adc byte ptr [rcx - 0x77], al` | `adc byte ptr [rcx - 0x77], al; cmc ; sub r13d, r15d; mov rax, r13; shl rax, 0x18; or rdi, rax` |
| `0x141cfde29` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `scasd eax, dword ptr [rdi]` | `scasd eax, dword ptr [rdi]; clc ; movabs rax, 0x6c72bb76ccc74923; mov rsi, r9; mov rbx, r9; xor rsi, rax` |
| `0x1414ad1fb` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `test al, 0x48` | `test al, 0x48; mov eax, dword ptr [rbp - 0x50]; sub rsi, rax; imul rsi, qword ptr [rbp - 0x40]; add rsi, rax; movabs rax, 0xa766acd92a848b9f` |
| `0x141cfdf5d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov ebp, 0x36cea342` | `mov ebp, 0x36cea342` |
| `0x1414ad45b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sub eax, 0xf10148fb` | `sub eax, 0xf10148fb; mov rsi, rdi; or rsi, rbx; imul rcx, rsi; add rdx, r9; add rdx, r11` |
| `0x142020ef5` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov ebx, r9d` | `mov ebx, r9d; shr r9b, 1; and r9b, dil; mov edi, edx; mov r10d, 0x1fff; and edi, r10d` |
| `0x1414ad5c9` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1414ad6be` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov bl, 0x62` | `mov bl, 0x62; sbb edx, ebp; add rdi, rsi; mov qword ptr [rbp - 0x28], rdi; mov rdi, qword ptr [rbp - 0x38]; sub rdi, r10` |
| `0x1414dd74e` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov qword ptr [rsp + 0x98], rsi` | `mov qword ptr [rsp + 0x98], rsi; mov rax, rsi; sub rax, r12; sub rax, qword ptr [rsp + 0x20]; sub rax, qword ptr [rsp + 0x18]; sub rax, r10` |
| `0x1414dd7d4` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add byte ptr [rax + 0x29], cl` | `add byte ptr [rax + 0x29], cl; stc ; movzx eax, al; and eax, 1; mov r14, rdx; mov qword ptr [rsp + 8], rdx` |
| `0x141cce627` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1414adb66` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jae 0x1414adb7a` | `jae 0x1414adb7a; xor rax, r13; add rax, r9; mov r11, r9; movabs rcx, 0x109dad8e46d26e17; add rcx, rax` |
| `0x141cfe8c0` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `shld rcx, rax, 0x20` | `shld rcx, rax, 0x20; shl rax, 0x20; or rax, rdi; mov r12, rax; mov r8, qword ptr [rbp - 0x290]; sub r12, r8` |
| `0x1414adc8e` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `insb byte ptr [rdi], dx` | `insb byte ptr [rdi], dx; mov ecx, 0x49cf314c; imul edi, ecx; mov rcx, rdi; shr rcx, 0x3c; mov r8, rdi` |
| `0x141cfe9f4` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jle 0x141cfea3e` | `jle 0x141cfea3e; add esi, edx; mov rbx, qword ptr [rbp - 0x88]; imul rsi, rbx; add rax, rdi; mov r14, qword ptr [rbp - 0x200]` |
| `0x1403e9dcb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeb04f47b5b39662; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044fd93` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x66ed66c65251988e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039d332` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6fa79cd56e6cfc42; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403aee8a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcc0f9b46fb7b6559; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047fa57` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcad4d1ba8f5eb7b2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048d402` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x789197d9a9c47939; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040aa66` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1252f8d54a2b8698; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140401ec6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc4ca7cfd5675c09d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404008a7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc55999e9c586135d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404485be` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5dc4e92662cda45; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dea18` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd820b14ba7db1b3d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14156dc6e` | 1 | 0 | 1 | 0 | 0 | 0 | alt_dispatcher | `push rbx` | `push rbx; movsb byte ptr [rdi], byte ptr [rsi]; xor ecx, dword ptr [rcx + rcx*4 - 0x39]; xor rdi, rdx; imul rdi, rdx; mov rcx, rdi` |
| `0x1403b508d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc78bb6a5307716e5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140476cbf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142657149; jmp 0x142657174` |
| `0x140461412` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14230c187; jmp 0x14230c1b2` |
| `0x140915506` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor al, byte ptr [rbx + rax - 0x73]` | `xor al, byte ptr [rbx + rax - 0x73]; cwde ; cld ` |
| `0x14048d1c9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6d619c75eaf2578a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415226da` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `movabs rax, 0xd3e1e0b863c272b4` | `movabs rax, 0xd3e1e0b863c272b4; add rax, rcx; jmp rax; mov rax, qword ptr [r12]; movabs rcx, 0xa9920f1b432a1537; add rcx, rax` |
| `0x1403d3874` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401885e6; mov rsp, r12` |
| `0x14047275c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1425b5e71; mov rsp, r12` |
| `0x14040b9cc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8d160a989edd0096; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140474f64` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14261ac4a; jmp 0x14261ac75` |
| `0x1414f260f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add r10, rbx` | `add r10, rbx; add r11, r8; add r11, rsi; sub rdx, r9; add r11, r9; imul r10, rax` |
| `0x141572619` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `retf 0x348` | `retf 0x348; ror byte ptr [r9 + 0x29], 0xc2; add r8, rax; sub r10, r14; sub rcx, r14; add r8, r14` |
| `0x1403fd10c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x80ed2a32c17d05fa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c4694` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14016a296; mov rsp, r12` |
| `0x14043bca4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa23309e7ba558b99; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040449c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141487c14; jmp 0x141487c3f` |
| `0x1404797cb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe3b17ade18f5628; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b1876` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x68ca10b1995d6df1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042f2b1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdf49de2c6cc32925; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f9ec1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7814595c3748dff5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041cce4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xba9db5dcc5f38ab1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046f1f5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1e2c789e33f30851; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a2029` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb6edaa64f02e10eb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14152fc8b` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sbb ebx, ebx` | `sbb ebx, ebx` |
| `0x14042bd7a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5df0905f3ad66fcf; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415399a9` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `fsub qword ptr [rsi]` | `fsub qword ptr [rsi]; pop rbx; mov ah, 0x48; mov edi, dword ptr [rbp - 0xc8]; xor rdi, rdx; imul rdi, rdx` |
| `0x141539d9e` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x140448958` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x30ae399e4db1955d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140481d85` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1427a5bf1; mov rsp, r12` |
| `0x1404752b0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14261dc9a; jmp 0x14261dcc5` |
| `0x1403f4b06` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14024732d; mov rsp, r12` |
| `0x1403ed8a8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402239e7; jmp 0x14114cba6` |
| `0x140474b43` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdbb05b52cced4f7d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140438697` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x905c96d477e4c0ef; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140444d5e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9fecfcac4d0c11bc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046997f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14243dae0; mov rsp, r12` |
| `0x1404053f2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414a5add; jmp 0x1414a5b08` |
| `0x1403fb99e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402479c5; jmp 0x1413491a0` |
| `0x1403fd134` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd44d16476aeb8976; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404900a9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdc6c139e54f4d002; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140485241` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142808cf1; mov rsp, r12` |
| `0x1403d9289` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14019505d; jmp 0x140eb1981` |
| `0x14049b2ed` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142b7801a; jmp 0x142b78045` |
| `0x140464caa` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc935f3597b06c150; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140487dd7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1428642cb; jmp 0x1428642f6` |
| `0x1403dabb2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14019f315; jmp 0x140ee7261` |
| `0x1403bb0af` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf5a430f1630326d5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f42da` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xda0a95f0a67e8a45; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e91cb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8cfe9ceb8004339e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042b934` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4b27e86174230251; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039b721` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x910516bfc3519358; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a8d7f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe4af2b7b558baea6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403919c0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140014f90; jmp 0x14001e44f` |
| `0x140391a2f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400156ed; jmp 0x14001e9f0` |
| `0x1403d297f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140181fef; mov rsp, r12` |
| `0x140437897` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141c2640c; jmp 0x141c26437` |
| `0x1403985a4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400585ad; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x1403ef5a6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf5294dd3883d1b20; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039aaf7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140076b4b; jmp 0x140079881` |
| `0x14039c85e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd8d88c090c4490a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e5cc3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7f3cb3dafb372b58; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bb45d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x75633498afaa858f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ec3a9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xde198f993c718286; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043cdb1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbf95685e86d81351; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041e060` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141854ceb; jmp 0x141854d16` |
| `0x1403ea55a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x17f667a38aa1f74d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041ecad` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141861b52; jmp 0x141861b7d` |
| `0x14047c67e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1426f8f99; mov rsp, r12` |
| `0x14049e473` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142be6fd8; jmp 0x142be7003` |
| `0x1403dbb95` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401a58fa; mov rsp, r12` |
| `0x1403d983e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140197e19; lea rsp, [rsp - 0x1c0]` |
| `0x1403fd904` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3bec486f92d828fe; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140395ac1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa44ad80a37b07799; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403950d2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x396df34bd618c90b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042440c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x543a89baf25d6de6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d1bce` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa05a23424642c6a7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ff652` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x18c36afac1f65c9e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045b8ba` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x121322782d71b2af; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048e4ff` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe132b1b8e0c17e30; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bb55c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe0a0188d0ef3f8df; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d13b0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6354d544b325f43f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x142c459f7` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add dh, al` | `add dh, al; stc ; add byte ptr [rax], al; nop ; out dx, eax; xor dword ptr [rax], eax` |
| `0x1403b9a78` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x434fd870dd98157f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140427b44` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1419bff55; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x14047272a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd23480ad90e3f6d1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140494ed0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142a5cdaa; jmp 0x142a5cdd5` |
| `0x1403d32cc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140185c53; jmp 0x140222224` |
| `0x1403af361` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400da228; jmp 0x140110b4d` |
| `0x141cd000c` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `scasd eax, dword ptr [rdi]` | `scasd eax, dword ptr [rdi]; int 0x49; add ecx, edx; mov rcx, qword ptr [rbp - 0x1e8]; or rcx, qword ptr [rbp - 0x1f0]; movabs rdx, 0xc0a6e77` |
| `0x141d00051` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `or rax, rsi` | `or rax, rsi; sete dl; shl edx, 8; movabs rsi, 0x12766acbb5698911; mov rdi, r11; xor rdi, rsi` |
| `0x1414df41f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor edx, edx` | `xor edx, edx; cmp r10, rax; seta dl; mov r8, rdx; movabs rdx, 0x640498c70f52ffa6; xor rdx, r10` |
| `0x141cd0142` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rsi, qword ptr [rbp - 0x128]` | `mov rsi, qword ptr [rbp - 0x128]; imul rsi, r11; mov rbx, qword ptr [rbp - 0xb8]; sub rbx, r14; lea rdi, [rsi + r14]; sub r11, rsi` |
| `0x141d00182` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `shr ecx, 0x3c` | `shr ecx, 0x3c; mov rax, rdx; shr rax, 0x20; shr rax, cl; xor rax, rdx; movabs rdi, 0x5cb8bb8a444a4673` |
| `0x14151f28a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rbx, r10` | `mov rbx, r10; mov qword ptr [rbp - 0xd0], r10; xor r9, rdi; imul r9, rdi; mov rcx, r9; shr rcx, 0x3c` |
| `0x141cd0286` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xchg ecx, eax` | `xchg ecx, eax; cmc ; sbb byte ptr [rcx + rax - 0x39], cl; imul rdi, qword ptr [rbp - 0x108]; sub r8, rdi; add rdx, r8` |
| `0x14151f68e` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xchg ebx, eax` | `xchg ebx, eax; sbb eax, 0xc706430e; xor rax, r13; movabs r8, 0xaa19faba98b90dd8; add r8, qword ptr [rbp - 0x1e0]; add r8, rax` |
| `0x1414df3cf` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rsi, qword ptr [r12 + 0xa8]` | `mov rsi, qword ptr [r12 + 0xa8]; mov r10, qword ptr [r12 + 0x198]; movabs rcx, 0x909926be76a3fed9; imul rcx, rsi; mov rdi, rcx; mov qword pt` |
| `0x1414df7ce` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `enter -0x76b8, -0x32` | `enter -0x76b8, -0x32; mov r8, rcx; mov qword ptr [rbp - 0xd0], rcx; shr rsi, 0x1b; mov edi, esi; and edi, r9d` |
| `0x14150f511` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov edi, 0xc8014894` | `mov edi, 0xc8014894; mov r12, qword ptr [rbp - 0x58]; mov rcx, r12; movabs rsi, 0x1ffffffff; and rcx, rsi; mov r8, rcx` |
| `0x1414dfa43` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `enter 0xf49, -0x51` | `enter 0xf49, -0x51; ret ; add rdx, rax; sub rcx, rax; movabs rax, 0x6120cc937111f11f; add rax, rcx` |
| `0x14150fb6b` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x14150fbfe` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `rol byte ptr [r9 - 0x77], 0xc6` | `rol byte ptr [r9 - 0x77], 0xc6; xor r14b, cl; mov r13, rdx; shr r13, 0x2a; mov rcx, rsi; shr rcx, 0x2a` |
| `0x1414dfd07` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sete bh` | `sete bh; and r15b, r12b; or r15b, r13b; cmp dl, cl; seta cl; add bl, r10b` |
| `0x1414dff19` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1414e001f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov edx, 0xb28a5bb5` | `mov edx, 0xb28a5bb5; imul esp, dword ptr [rbx - 0x74b3a5de], -0x7b` |
| `0x141d00c51` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `fistp qword ptr [rax + 0xfffffff]` | `fistp qword ptr [rax + 0xfffffff]; and r10d, eax; and r15d, eax; xor ebx, ebx; cmp r15d, r10d; mov rax, r15` |
| `0x1414dfd57` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add rax, rsi` | `add rax, rsi; movabs rdx, 0xcb4ba9d256d869d2; add rdx, rax; mov qword ptr [rbp - 0x10], rdx; movabs rax, 0x8e44e8bd45a2cc3c; xor rax, rcx` |
| `0x141d10d4a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror dword ptr [rcx + 0x31], cl` | `ror dword ptr [rcx + 0x31], cl; ror dword ptr [rcx - 0x48], 1; push rsi; lodsb al, byte ptr [rsi]; pop rbx` |
| `0x1414e0428` | 1 | 0 | 1 | 0 | 0 | 0 | alt_dispatcher | `push rbp` | `push rbp; push rsi; stosb byte ptr [rdi], al; imul ebx, dword ptr [rdx + rbx*4 + 0x4d], 0x31; fmul dword ptr [rbp + 0xf]; scasd eax, dword p` |
| `0x1403a41bb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400a3cfc; mov rsp, r12` |
| `0x140460afb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1422f6a7d; lea rsp, [rsp - 0x1c0]` |
| `0x140474924` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfcaceed8cf6cbcdf; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ead62` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x823ca5b917b15afa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ba8a5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8ce3548da7cd3265; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140404be8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd036f485b20b7e5a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415467de` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor ecx, eax` | `xor ecx, eax; imul r9, r8; mov rcx, r9; shr rcx, 0x3c; mov r10, r9; shr r10, 0x20` |
| `0x1403d7a52` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140192f93; mov rbp, qword ptr [r12 + 0x198]` |
| `0x140390600` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xaf53bc96093238e6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047c715` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd1c86431a2740e5e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045a96c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x285c5c7f9ada2cb0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e64a7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401f60b3; jmp 0x14105ee87` |
| `0x1404880fc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x28c60f7e6961caf0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d9858` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6f393d450d5a1b88; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140418830` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4fcae068caa19a54; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140cb0ce0` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov dword ptr [rsi + 0xf0], ebp` | `mov dword ptr [rsi + 0xf0], ebp; mov qword ptr [rsi + 0x100], r9; mov qword ptr [rsi + 0x150], r15; mov qword ptr [rsi + 0x158], rcx; mov r1` |
| `0x14159d519` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov ecx, dword ptr [rbp - 0x30]` | `mov ecx, dword ptr [rbp - 0x30]; mov qword ptr [rdi + r12], rcx; shl r14, 0x25; lea rcx, [rbp - 0xc0]; sub rax, rcx; add rax, r14` |
| `0x14159d5ff` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `scasd eax, dword ptr [rdi]` | `scasd eax, dword ptr [rdi]; mov qword ptr [rbp - 0x10], r14; imul rbx, r10; mov qword ptr [rbp - 0x68], rbx; xor r9, rdi; movabs rax, 0x76bb` |
| `0x140415305` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141709623; jmp 0x14170964e` |
| `0x141555c82` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sub byte ptr [rax + 0x7ee75a25], ch` | `sub byte ptr [rax + 0x7ee75a25], ch` |
| `0x14043384a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141b823d1; mov rsp, r12` |
| `0x1403e46fc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401dfb08; jmp 0x14101abd7` |
| `0x14155f013` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `out dx, al` | `out dx, al; xor r14, rbx; imul r14, r11; xor r14, rdi; movabs rcx, 0x937a0f8fb02883d9; cmp r14, rcx` |
| `0x140428393` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7d804eb023057316; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140490405` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8acfac178093bd8b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b0507` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400df799; jmp 0x1408c8c02` |
| `0x14044903c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141f44a01; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x1403cee30` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xff18e2cf2cc39e57; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140398b6b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7bd2d7634ffbd690; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041fa59` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x85b3791fb6c75e24; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039a763` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14006c9d1; jmp 0x140078ec2` |
| `0x14048db70` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142935346; lea rsp, [rsp - 0x1c0]` |
| `0x14047801a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14267f63f; jmp 0x14267f66a` |
| `0x14042f62e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x12fde02ff756d078; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047bad3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1426ea4cf; mov rsp, r12` |
| `0x141594ac5` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xchg esp, eax` | `xchg esp, eax; and al, 0x28; add dword ptr [rax], eax; add byte ptr [rax - 0x77], cl; xchg ebp, eax; push 0x49fffffe` |
| `0x140407fe6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414ef38e; jmp 0x1414ef3b9` |
| `0x140429c65` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2b38d74ae9ffc9e9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dfcd3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x16325b3b4dce924; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f6c84` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfdff3016120cedb1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039dc16` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3d5f03576be20845; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047a739` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x49bdeb4ce48b71f1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141558ceb` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `pop rax` | `pop rax` |
| `0x1403c172c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7cae341c0b0436c7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cb771` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd2aec23f6c7b76; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045b39b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x65bf8f7f490f5b9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140cb9f1d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add ecx, 0x31c008` | `add ecx, 0x31c008; shl rcx, 0x2a; or rcx, rdx; movabs rdx, 0x103eaac2a; and rdx, r13; add rdx, rdx` |
| `0x140466079` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbebc5c4a15b066c1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14155f542` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jle 0x14155f50c` | `jle 0x14155f50c; movdqu xmm2, xmmword ptr [rcx]; mov edx, eax; shr edx, 8; movq r14, xmm2; mov ecx, r14d` |
| `0x140497715` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x65b52b2c484de03a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049e44b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3a2670a762636a37; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047a04f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7631c8132e9abe24; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f63d0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402475ec; mov rsp, r12` |
| `0x1403a5126` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x216c5631b8862452; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b0ea0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf3e7f5cac7c6e062; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041d01c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141833927; jmp 0x141833952` |
| `0x1403e1b6a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401d5c57; jmp 0x140fb8d3d` |
| `0x140486cca` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142834e47; jmp 0x142834e72` |
| `0x14042cb1d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141a7295e; jmp 0x141a72989` |
| `0x140497eb2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142ae1af1; jmp 0x142ae1b1c` |
| `0x140418722` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x208efac023a5cd6f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046d19a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x478bbe96931745ca; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140480255` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd3598fe8354d9223; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404122a7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x22ee867cdbdc9836; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ed691` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x115a00addcbceb5c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140498b70` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x75b7766087c73e2e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047d116` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3bd26fd3bf9ab7de; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e4647` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401de103; mov rsp, r12` |
| `0x140cc01a1` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov edi, 0x5aecd691` | `mov edi, 0x5aecd691; xchg ebp, eax` |
| `0x140441d2f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141e0450e; jmp 0x141e04539` |
| `0x1403f034c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140236c26; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x14044f32b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142055937; jmp 0x142055962` |
| `0x140464f1d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa8f7294f0a019239; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140df6943` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor r10, r9` | `xor r10, r9; imul r10, r8; xor r10, rdx; movabs rcx, 0x2a622a93bbd03a86; xor eax, eax; cmp r10, rcx` |
| `0x14046ed74` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x586418e4aa9d7dc2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048c190` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1428fd760; jmp 0x1428fd78b` |
| `0x14156dab6` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror dword ptr [rax - 0x3f], 0xe9` | `ror dword ptr [rax - 0x3f], 0xe9; cmp al, 0x49; mov ebx, eax; shr r11, 0x20; shr r11, cl; or r9, rdi` |
| `0x1403e5cf0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401f54ca; jmp 0x14104fccc` |
| `0x14156eac2` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rsi, qword ptr es:[rbp - 0x288]` | `mov rsi, qword ptr es:[rbp - 0x288]; mov r9, rsi; xor r9, rdx; imul r9, rdx; mov rcx, r9; shr rcx, 0x3c` |
| `0x14042cdca` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141a7c486; jmp 0x141a7c4b1` |
| `0x140448205` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141f0ce97; mov rsp, r12` |
| `0x1403f0cfe` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140238df1; jmp 0x1411b0779` |
| `0x14047a8fb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1426c9aa3; jmp 0x1426c9ace` |
| `0x1403d6a75` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x714098d6d5bb3813; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140472422` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2824d3446869bbbb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140473f87` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1425f8316; mov rsp, r12` |
| `0x1403994bf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9f8ee7e130e1b87e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140494960` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x33a6dd38c398d4c3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14038d582` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14000af30; jmp 0x14000af5b` |
| `0x140484cf4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x955a03bcd6083db7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140493641` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc142aa0ed6500534; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415043f3` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `or al, 0x24` | `or al, 0x24; movabs rdx, 0x4522bf5eefff8a5f; mov qword ptr [r12 + 0x198], rdx; movabs rdx, 0xc25d54a3396a6ee; add rdx, rax; mov qword ptr [r` |
| `0x1415044ab` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `nop ` | `nop ; add dword ptr [rax], eax; add byte ptr [rbp - 0x77], cl; mov word ptr [rax + rbx*4], fs; add dword ptr [rax], eax; add byte ptr [rcx +` |
| `0x1403dd979` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf2022670350b9d68; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047dc02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc7c7dda74c89f95b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047424d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3ae7821bc8f064ae; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d6bbf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb3e84315ea8b1374; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140483784` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4e2ea4cfd70e7636; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140c6f73e` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `js 0x140c6f73f` | `js 0x140c6f73f` |
| `0x14043f66a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141d775e0; jmp 0x141d7760b` |
| `0x1403f110f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x517178227674ac58; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049663b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6929b65d2207cf20; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dd115` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7e2c2b743a950d51; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d5553` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x57e9ada436fd02ea; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141578c50` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `or dword ptr [rbx + 0x4c8a3384], 0x8948f831` | `or dword ptr [rbx + 0x4c8a3384], 0x8948f831; test dword ptr [rax], eax` |
| `0x1404598fd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb7d94c870642ba3d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046a0f8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbe50e81eb4d4b7d6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cf25a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x73e485988287fce; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048b988` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdf8fecf46e9a67a9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042895e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf977414a208c9a60; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140429dbf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x50cce44ff572d88f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044e29a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6c55fb33b5be600a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140488178` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9a10431c738c520c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140443097` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcf42080dcd9d48e1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14157a42c` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jge 0x14157a40e` | `jge 0x14157a40e; or r8, rdi; mov qword ptr [rbp - 0x48], r8; imul rax, r8; mov r8, rbx; mov r9, rbx` |
| `0x1403ad0e6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400cf58d; jmp 0x140109371` |
| `0x14042702c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1419a3c1a; mov rsp, r12` |
| `0x140456a1d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2d605096cb92d254; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140c96263` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov edx, 0x31ffab35` | `mov edx, 0x31ffab35; out 0x2c, al` |
| `0x1403fcb00` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdf77a81980e5ff84; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045c312` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfd62ba5f5c302575; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141576c84` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `leave ` | `leave ; shr rcx, 0x3c; mov rsi, r9; shr rsi, 0x20; shr rsi, cl; add rax, rdx` |
| `0x140412084` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbb72bbd54cdf0dac; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140409191` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14150e19a; mov rsp, r12` |
| `0x140468afd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14241b852; jmp 0x14241b87d` |
| `0x1404890eb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14288ec5d; jmp 0x14288ec88` |
| `0x1403ee3cf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe9ecaa64500e01e0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140405397` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414a5a71; jmp 0x1414a5a9c` |
| `0x14038e7e9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14000ffe5; mov rsp, r12` |
| `0x1404345e0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd67b7a0308c4b679; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a2b06` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140093e0b; jmp 0x1400b06a4` |
| `0x1403fa50b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140247805; jmp 0x140247756` |
| `0x1403a3237` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x664385915ed52b05; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c0e28` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8d35bd60ced3d510; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140403a3c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x437cc1f36e73169a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e8787` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf4eb75cd6978e21f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cea80` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4ba04d512f0a5e48; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404025b9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x79d623586658b34d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fee6b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd797db0bf51f2602; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a4df1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7f9816002afc94b5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044ffae` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe6b58c4e728854cc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042f836` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6f141e5cdf468907; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141588a31` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x14041b662` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x614f9c6d21f8526a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c4f68` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5eaaacc5ae3cdb80; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14157f0b4` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `enter 0x948, -0x28` | `enter 0x948, -0x28; xor ecx, ecx; or rax, rdx; sete cl; mov r11, rcx; movabs rax, 0xd2b395399a4c6e23` |
| `0x141f160b5` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `cmc ` | `cmc ; add rdi, rsi; add rax, rdi; sub rdx, rdi; mov rdi, rcx; sub rcx, r8` |
| `0x141f16aad` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `or r8, qword ptr [rbp - 0x220]` | `or r8, qword ptr [rbp - 0x220]; mov r12, r8; xor r8d, r8d; or r12, qword ptr [rbp - 0x210]; mov r12, qword ptr [rbp - 0x198]; mov r10, qword` |
| `0x140400802` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6b4ecef1ab059647; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140481142` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8849bd99e6a9c3f8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ab7b2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400cc41d; jmp 0x1400f2ce0` |
| `0x140ced36a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jae 0x140ced302` | `jae 0x140ced302; cmp al, 0x6b; sub bh, ch; jrcxz 0x140ced3e1; add rdi, rbx; mov rcx, rsi` |
| `0x140450fce` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x47e3f80c34077452; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140461990` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x48fe87d795dab80f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cf109` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140179adc; jmp 0x1402003fa` |
| `0x1403bde0d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb96403ecb897aaf9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1406e222a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jmp 0x11ff76b6b` | `jmp 0x11ff76b6b; shr r15, 0x20; shr r15, cl; xor r15, rbx; imul r15, r8; mov qword ptr [rbp - 0x68], r11` |
| `0x14047aa9d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8880652451199848; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e69c2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x97020fe28d646c87; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403eeabf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x550aa16e6a04e301; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140439916` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xabdf47bc754ec4c5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045be24` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142240c54; mov rsp, r12` |
| `0x14158dc07` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `and r8d, 0xf8000` | `and r8d, 0xf8000; or r8d, r10d; mov ebx, r8d; and ebx, edx; add ebx, ebx; lea ecx, [rdx + r8]` |
| `0x14042945d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3a6a87c1db830797; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140444302` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x287cd17e4d5ffbac; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c994a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x93abcd45eb8b1a10; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044e025` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x14816ede49f7241e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c3c39` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14016752b; jmp 0x14019f06d` |
| `0x1403c2e91` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140165c30; mov rsp, r12` |
| `0x140402f17` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414593e1; jmp 0x14145940c` |
| `0x14043da0f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141d2a519; jmp 0x141d2a544` |
| `0x1403cae02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401718a7; jmp 0x1401d8434` |
| `0x140484809` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1427ed78b; jmp 0x1427ed7b6` |
| `0x14043554f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x72111799224ddec8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044b6c4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141f9d5bf; jmp 0x141f9d5ea` |
| `0x14042214c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x39e1a6ba82699e3c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14038e64b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14000f5a0; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x14048477a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1427ed650; mov rsp, r12` |
| `0x140474e4f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142617a8c; jmp 0x142617ab7` |
| `0x1403bec31` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140134519; jmp 0x140b07790` |
| `0x140cf4e98` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `and r10, rbx` | `and r10, rbx; cmp r10, r9; mov r11d, edi; adc r11d, 0; shl r11, 0x23; or r11, r10` |
| `0x14041cf6c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbf8fbb46aeba3de8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140474579` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x882671ed665fbe72; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140395197` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x97f1528b6d73ebfc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048d6cf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x98433a1977b48809; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e9919` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe95eddbd76508df3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14159bc37` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `clc ` | `clc ; cdq ; and eax, 0xfb014905; imul r11, r8; movdqu xmmword ptr [r11 + rsi], xmm0; movabs rdi, 0x85bf237335f8a17f` |
| `0x1403b2823` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x99b6a8ab469e7766; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140424696` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9a69c84c27a1a49; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141597b44` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1403cbaf4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140174f3f; jmp 0x1401dd765` |
| `0x140441c32` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141dfeaf8; jmp 0x141dfeb23` |
| `0x1403fcd15` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140247ca6; jmp 0x14136b30d` |
| `0x140403b77` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14146ec8e; jmp 0x14146ecb9` |
| `0x14045a7e3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142219867; mov rsp, r12` |
| `0x140474ad9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1426130c1; mov rsp, r12` |
| `0x140395751` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400263af; mov rsp, r12` |
| `0x1403c7345` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14016ef28; mov rsp, r12` |
| `0x140443ba3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x730a028464943265; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404065b9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5effd1c3ef5c7e65; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048209e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xaa85bd7662e954e2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140393d51` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8b3c031b4e3f3c1b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048bed9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdcfe140e158baa00; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049bbb7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xffaa11c079198c8d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044481e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141e741d2; jmp 0x141e741fd` |
| `0x1403cb513` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401721fd; jmp 0x1401dc7be` |
| `0x140484974` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1427f1ca7; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x141f9ec46` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `iretd ` | `iretd ; imul rdi, rdx; xor rsi, r11; imul rsi, r10; xor rdi, rsi; movabs rdx, 0x818ff0bc04a68422` |
| `0x141d8ec98` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add edi, ecx` | `add edi, ecx; mov qword ptr [rbp - 0xc8], rdi; mov rcx, qword ptr [rbp - 0xa8]; sub rcx, rdi; movabs r9, 0x9200d6dcb4867f34; add r9, rcx` |
| `0x1403954b1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x934a56d178e17ef5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046fe60` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3f3309cd57cd3bf; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140475d3d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdcad49e24a8adb47; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140453ca7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1421002df; mov rsp, r12` |
| `0x140397fa6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400576b4; mov rsp, r12` |
| `0x14043b70c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9bda9cd4abddcbf9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140427ee9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1419c5db9; mov rsp, r12` |
| `0x1404622b3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x542839663d88fcae; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1425e57ec` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x14041f084` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5f94dcfc69da8084; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140452732` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x28d3893d5b77a203; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d23f2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeca66a62b1f599ae; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x142125ab5` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ret ` | `ret ; xor rbx, rdi; imul rbx, rdi; mov rcx, rbx; shr rcx, 0x3c; mov rsi, rbx` |
| `0x1404666c0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb32caaa31b391115; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039bc94` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x89f48f7d81d1090b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403add70` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400d247a; jmp 0x140875a49` |
| `0x140428700` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x898e5fbc1fd65d9e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140414364` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x670df515c638734; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cbd3d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb4b82a810a129246; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fe73c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6d3d9c614221e84f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039ddcb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9dd234abacefdbe8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415bf5f4` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xchg edx, eax` | `xchg edx, eax; test eax, 0x529cdb64; and cl, byte ptr [rbp - 0x77]; sti ; xor r11, r10; imul r11, r10` |
| `0x1403c1dc1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x57a426a68ac20366; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cf443` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6b189574910e13cb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140478e28` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14268a628; jmp 0x14268a653` |
| `0x1403ba1f7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x93e93ec773f4ab32; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403945fb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x91d09c2d33422528; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140452187` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4b00c3bf3f402384; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14068dfb8` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1404671b0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xce5cd03ec7c6c0e4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039c097` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14007d8fe; mov rsp, r12` |
| `0x1403bfb68` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd423b7a2cd9455b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140491bca` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1429c9030; jmp 0x1429c905b` |
| `0x140444f37` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141e8bf4d; jmp 0x141e8bf78` |
| `0x1403fa0f5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402477d3; lea rsp, [rsp - 0x1c0]` |
| `0x141d77018` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1403eaa8a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x17566eecd59d0509; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403acb29` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x45739ae63522678c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415bc1ca` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov edx, dword ptr [rbp - 0x1f8]` | `mov edx, dword ptr [rbp - 0x1f8]; imul rsi, r10; movabs rdi, 0xd23aeec022bcc0fb; add rdi, rsi; imul rdi, r11; movabs r8, 0x9c84933acb54f180` |
| `0x1415c87bd` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `and r10b, cl` | `and r10b, cl; or dil, r10b; neg r11d; test r11d, 0x3ff; sete cl; and cl, dil` |
| `0x1415c88f5` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `test dword ptr [rax - 0x77], 0xc141d87d` | `test dword ptr [rax - 0x77], 0xc141d87d; out 5, al; and dword ptr [rbp - 0xe8], r14d; and eax, esi; mov edi, 0x3ff; xor r11d, r11d` |
| `0x1415c8d41` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor edx, eax` | `xor edx, eax; imul rdx, rax; mov rcx, rdx; shr rcx, 0x3c; mov rdi, rdx; shr rdi, 0x20` |
| `0x140449a03` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x958e78c630b1b888; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d2456` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd41830ac6862997; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043396d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5b89bc021ef2241; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046776d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb9970971765975b1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403eddeb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402275a0; mov rsp, r12` |
| `0x14041fa86` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14188b1d6; jmp 0x14188b201` |
| `0x14049f4d5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142c1ba40; jmp 0x142c1ba6b` |
| `0x140442d9d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x89402587da86c8d1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141f5bab0` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor ecx, eax` | `xor ecx, eax; imul r9, r8; mov rcx, r9; shr rcx, 0x3c; mov r10, r9; shr r10, 0x20` |
| `0x1403b4ece` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x76e5c21bc92887c2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045a3c1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3341910f34eea599; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042669d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x32e266b12e9aacb7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b43d4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdc25853e746e5ab1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bb88d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x49ca44bc3a1ff77; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042b512` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xff1a694b7eafa33b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a7679` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400b5ca3; jmp 0x1407ab6ef` |
| `0x1403c56e0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14016bda4; jmp 0x1401abc89` |
| `0x140472c05` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x36469da04f64a9f3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045b4a5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3c65e5e5d0cd3788; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b6fe0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7fa0ee8275964499; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a5fca` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400b0665; jmp 0x1400cfb0f` |
| `0x140428623` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x78e63401b0808409; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039f965` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4d55783d904ba856; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140396a17` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1a00e688ae80b21; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039768c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xae2d6f2afeeb4a74; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404398f7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141c81ff0; jmp 0x141c8201b` |
| `0x14041475a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4435a59aff007cc4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415d0281` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1403f1613` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2111ebf33876f5a7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140433557` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe13a4007a5cb808e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404845e2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1427e991d; jmp 0x1427e9948` |
| `0x14042f863` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb7a1c1e9d17ad59c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046bef5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1424a32c6; jmp 0x1424a32f1` |
| `0x1403b6c13` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8be4e82536da1baa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fd21f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x33cde989b312f684; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140461499` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x479ccb81902c8737; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415a37ab` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x14043808b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xca4e076b6dacc8b6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dd565` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xec7b3290e4268861; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415dc703` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add rdi, rax` | `add rdi, rax; mov qword ptr [r10 + 0x170], rdi; movabs rax, 0x85932e48f7f88cbc; sub rax, r9; imul rax, r11; add rax, r9` |
| `0x14038dc83` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14000e5b0; mov rbp, qword ptr [r12 + 0x19c]` |
| `0x14095abdb` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `cmp bh, bh` | `cmp bh, bh` |
| `0x140a73a91` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `or dword ptr [rsi - 0xf], esi` | `or dword ptr [rsi - 0xf], esi; shr byte ptr [rsi], 1; add r10, r15; imul r10, r9; add r10, rsi; mov r8, r10` |
| `0x14040ac15` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe1a2ee73cf26687f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140395fb9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xea4f4ffa27f03f24; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14162a59e` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sahf ` | `sahf ; jrcxz 0x14162a5d6; ror dword ptr [rcx + rsi - 0x1e], 0x48; sub edx, ecx; movabs rax, 0xd62ca77c326e3051; add rax, rdx` |
| `0x14162a73f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add edx, esi` | `add edx, esi; imul rdx, rbx; mov rsi, qword ptr [rsp + 0x68]; sub rsi, r14; sub rsi, rcx; sub rsi, rdx` |
| `0x14162aba8` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `je 0x14162ab64` | `je 0x14162ab64; add rdi, r8; imul rdi, r15; movabs r9, 0x1003354a5e2ea5ee; xor r9, r12; sub r9, rax` |
| `0x14162ad49` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `lea edx, [rbx]` | `lea edx, [rbx]; add r11, r10; add rsi, rcx; add rsi, rdx; add rsi, rdi; add rsi, r8` |
| `0x14162b046` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `movabs rdx, 0xcd87718d35434b2f` | `movabs rdx, 0xcd87718d35434b2f; mov qword ptr [rdx + rcx], rax; movabs rax, 0xea52a9626b0b3c03; mov rsi, qword ptr [rsp + 0x18]; imul rax, r` |
| `0x14162b2c3` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add esp, ebx` | `add esp, ebx; movabs r14, 0xed4b915a9f0303dc; add r11, r14; imul r11, rax; imul r14, rax; imul r12, rax` |
| `0x14163b47a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add edx, ecx` | `add edx, ecx; mov r8, qword ptr [rbp - 0xe0]; mov r11, qword ptr [rbp - 0x130]; sub r8, r11; mov r9, qword ptr [rbp - 0x48]; imul r9, r8` |
| `0x1415ebb14` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor rax, r14` | `xor rax, r14; sub rax, rdi; movabs rcx, 0x703c66536b5aed74; add rcx, rax; mov r12, rbx; imul rcx, rbx` |
| `0x1415ebcd2` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov ecx, 0x712a96a2` | `mov ecx, 0x712a96a2; jrcxz 0x1415ebc80; xchg ebp, eax; scasd eax, dword ptr [rdi]; xor rcx, rdi; xor r15, rbx` |
| `0x1415ebe4e` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor eax, 0xd2894996` | `xor eax, 0xd2894996; xor r10, rax; imul r10, rax; mov rcx, r10; shr rcx, 0x3c; mov r12, r10` |
| `0x1415ec31f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `outsd dx, dword ptr [rsi]` | `outsd dx, dword ptr [rsi]` |
| `0x1415ec3cd` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `cmp byte ptr [rax + 1], cl` | `cmp byte ptr [rax + 1], cl` |
| `0x1403fbb65` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140247acb; jmp 0x14134bf46` |
| `0x140440874` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141dba8ef; mov rsp, r12` |
| `0x1403da154` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x802c694894382c28; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140499725` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd09d904f18719d45; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048aeaa` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x71262ae3aabc8c8f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140451f22` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xebbed3ca2a14ad9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1411210f3` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor ecx, ebx` | `xor ecx, ebx; imul rsi, qword ptr [rbp - 0x28]; mov qword ptr [rbp - 0xc8], rsi; xor rbx, r8; mov qword ptr [rbp - 0xf0], rbx; movabs rdx, 0` |
| `0x1403f1ebd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140247031; jmp 0x1411d4b4b` |
| `0x140393ab9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140019396; jmp 0x14003cea8` |
| `0x1404905f5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xaf3486328fdf6667; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404244e0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1abd344fa7cc29cc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404913e4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5f2708ea8de01e69; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044459f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x79266b18c75c40fe; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c17b0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x629e3d7e6defd785; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a576d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x463ea37167f76186; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044fe15` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x32f98e0e5c5e12fb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044e88a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf6b6f1beaf6861cb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b6d7c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x241a95b1fc9c24d1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cd810` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8300988432f0e2fc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043fc29` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xed8a4ea16136728b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140452d89` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2b78c95ceaf5eb71; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404373ee` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141c1f444; jmp 0x141c1f46f` |
| `0x14046a296` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa6bf1246c7762eb1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403afb15` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4ddcb33ee7f2e7e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043563f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2bae8f232a66b485; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140411093` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfc66ff278c99ddfa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e5dd7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdeed4aeaf9cdc779; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b9ecf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3c8ad889509ee351; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404260cd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd49d755409961dd8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046c39e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7ffff2c2600e68e7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cb2ab` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa0a2b79b12d2660f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f7fe0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1d6148c7874d5222; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b5530` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7087eed2d6e740ee; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c3f49` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xed42e70985832db2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403aac8b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x832e9f7f256ab4c8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1415f7f1b` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1403a0aa4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbfd6a181031a11a8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e5f5c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdc33f35f9252a1c1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140442cfa` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa0f836bcc093d0b5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e0869` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x213d73c38030be62; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140401692` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x459e8bc04fd85a0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042d541` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x234143159f002a19; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140459455` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x78de2d85ec7515d5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140395f0b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8241cbd5a2a2a6e9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14038f422` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x485e54f0a0f42a53; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c5812` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x29785579705e18c3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ac997` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe4d13eb67fab2695; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049d927` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1e62087561ac0055; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048bf91` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbbece18b139ac50a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404566f6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x31bf06693629bde7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040c5f6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8cd3fc608ba11356; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045cf72` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6ebceee5f3be6e12; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140472db9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x76517b941ef4e276; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d5e4f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140191d84; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x140412da8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x55ebb5199998aa14; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140429d97` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4d87398e3c8b07bb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404105b4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2a6bf31d14392580; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041e81d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5eeb06a3b4876ac2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040cd18` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xee7e24bbcf0a0f0a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140f8687c` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov r8, rcx` | `mov r8, rcx; shr eax, 0x14; mov esi, eax; mov dword ptr [rbp - 0x44], eax; mov ecx, r13d; mov qword ptr [rbp - 0x18], r13` |
| `0x1403bdfbe` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd4ac80c141e9967b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f5289` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4ca83f1f01961142; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d1efb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x10d3aab9376ba40b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cd601` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc93659b351d77235; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042a2a4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xac04dbb7a357e27a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140459c7c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfd6167765f04d63c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f4bac` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdb9dc62edd7d073a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140460498` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbb26c9c9bea83366; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046fc2c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x70bdb80db11fe2f0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a38ed` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa54774a45609a8f3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140468ca3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf49434d01ac81a9e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b6b8e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9f7f7003d1fe4839; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045880f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf3655d9985c5accd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404663aa` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdbe9e7157fc6da8e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140480349` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbc61637acc77271b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140424dac` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf8e8d27ad91e0c09; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042c81d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x35729ba31ce673b4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140445d34` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcc946391da458ae6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140d55ce3` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ret 0x2948` | `ret 0x2948; retf 0xbe48; leave ` |
| `0x140475e3f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb04cb0e3ec26f3ba; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403aaae3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4f7dd0eb5291f58f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042e16d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc8a2b152a97d9c41; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049df83` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd0eee365ca12a9ad; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f72ba` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xff642dae70326cdf; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d37ac` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x43a449673091e9e2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404754a1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x299465f09d4da780; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048fc7f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7fe48c8e5b490dba; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404806c2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8c144acc3e17ec0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140408d74` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc947fe21e806d7db; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042c4a7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x282cea119ecc230e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b7049` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140110be3; mov rsp, r12` |
| `0x14046c3f4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbf82e4ce1091c18d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140456f1f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14217855d; jmp 0x142178588` |
| `0x1403ad3c1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x71471f18dde59a22; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a58b5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400aea34; jmp 0x140755dab` |
| `0x1415f2934` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1403c2ffa` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x24ec42176f1b8131; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e70b0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401ffbe7; jmp 0x141082d80` |
| `0x14047b749` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd98d2244b48ac813; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140395077` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9f6be5187119121c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404553db` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc391ad529c68c7b5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404299bb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe6948f46b048d09b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404611b4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142304d07; mov rsp, r12` |
| `0x1403a627c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcd29b34aa7d11aec; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045bd46` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3a8af32410f2b109; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048da39` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x765eed890e16f161; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140465250` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x70fb761fe61a1e58; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140420800` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe40584bb9a8ec268; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140403b4f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xed1adcd38c095f57; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404598a7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa475afb364fbf227; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d7dba` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc53e1b22b0dd1cd1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140412d6c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8064b646a99bf060; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e722d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9df607a83c23c3e8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404241b5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbb0e87d36ed1b457; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ace7c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9cff32ece3b14f13; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141601f88` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `movabs r10, 0xaecc309fef2c62d9` | `movabs r10, 0xaecc309fef2c62d9; mov qword ptr [r10 + r8], rsi; movabs rsi, 0x9edb018e1fc89bc7; xor rsi, r14; mov r8, rax; sub r8, rsi` |
| `0x1403d4a7d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeff25121ab7d64a8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403eaa0d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5e85ea39f8c98757; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ed5e8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf99ebb2840e32129; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a5eed` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xde494d814a350826; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140398a44` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14005bac8; jmp 0x1405a05bc` |
| `0x140399a40` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd7f696fcad35a673; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f5b5d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3fbe9ecc7c7776ba; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a607f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400b0767; mov rsp, r12` |
| `0x140453146` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1420e8de0; mov rsp, r12` |
| `0x1403f1b89` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd90c0eb77b258f30; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14161453a` | 1 | 0 | 1 | 0 | 0 | 0 | alt_dispatcher | `push rbx` | `push rbx; sbb ch, byte ptr [rdx]; fcmovb st(0), st(6)` |
| `0x1403ca437` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcf7c2a95486872a5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049990d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8942519dce5ee11f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043c74e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xccb6b0d8323edd27; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044abd5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6ef8bd913de5ddd0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048feb2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14297f899; jmp 0x14297f8c4` |
| `0x140490850` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14299b77c; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x1403ceecc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401795fb; jmp 0x140d3ac86` |
| `0x140492959` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1429ed462; mov rbp, qword ptr [r12 + 0x1a8]` |
| `0x140417685` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1417446f1; jmp 0x14174471c` |
| `0x1403ddd3b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401b5c00; mov rsp, r12` |
| `0x14045c49d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142249cf2; jmp 0x142249d1d` |
| `0x14039f813` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14008199d; jmp 0x1406918d0` |
| `0x1403983e7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140057b30; mov rsp, r12` |
| `0x140499e19` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142b4dfa4; mov rsp, r12` |
| `0x14043f281` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141d738a3; mov rsp, r12` |
| `0x140468f1a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142428726; mov rsp, r12` |
| `0x1403a831d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400b7734; jmp 0x1400dbacb` |
| `0x14046cc38` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1424b6427; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x1403e83ec` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402116df; mov rbp, qword ptr [r12 + 0x198]` |
| `0x140430669` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe884eb3384565bc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047cd4f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14270c463; mov rbp, qword ptr [r12 + 0x19c]` |
| `0x1403c4487` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xea3f55789b749e15; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046e812` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x43dfaad29144ae98; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046a1fe` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4f6420d1b9db5b89; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dd22f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9e278b33e327ee24; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e26b0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd2172d5f8274d36b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140d65991` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `and r8d, r13d` | `and r8d, r13d; and ebx, r13d; cmp r8w, bx; seta bl; or dl, bl; add dl, sil` |
| `0x1404861c1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x538f4575c26c3c3f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404737f7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa2261a30897ab915; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140464d88` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3894c127a3f71a07; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140414e02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141706689; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x140454dd9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x81a49ed2d57ed118; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140394278` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe4a43dd95bcd54ca; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140466e45` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2f88a9c22198953e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404583ca` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8e88504202301f09; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b3aad` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xef96e668a2cf41a7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141b7b7f9` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul rsi, rax` | `imul rsi, rax; xor edx, edx; or rcx, rdi; sete dl; movabs rdi, 0x77295272db562363; mov r8, r9` |
| `0x14042f495` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x75da48f7df5a16fb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141609489` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov r9, r11` | `mov r9, r11; xor r9, r8; imul r9, r8; mov rcx, r9; shr rcx, 0x3c; mov r10, r9` |
| `0x14039eb93` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf5f34b3ad6c9340a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044daa8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc0781c4d5a6fff92; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140491ee2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x884a9bef1d1964c3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044183f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2a2946815992c6e9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049925e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb921e9b34c58ebd3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a2187` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1dfc61098ab06a86; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403aa399` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400c1f08; mov rsp, r12` |
| `0x140416e5c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14173a6bd; jmp 0x14173a6e8` |
| `0x1403c4e07` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14016bbfd; mov rsp, r12` |
| `0x140453022` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1420e8c5e; jmp 0x1420e8c89` |
| `0x140467db8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf1a2dfe1075534cd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14161194f` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1403d0098` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9fff3ddc6c7d53ee; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404704b6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x47012d5c5321b58e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140489ac4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2910af397caebeb9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140461f66` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa1621c4f898535b3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404976b5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2191264eb5463969; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140416c55` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2f92377c651b558f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045d75e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x82a881b963409281; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140457eea` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1421a7d25; jmp 0x1421a7d50` |
| `0x1404973bb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x54375834f9d9940b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dfb06` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4102872e10deea54; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403de3a0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x34019761f4db2e3e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049596d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7b548683ebac97ed; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ff72f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd3583576ec351417; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ec0e1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7cb54264f6bd20e1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047ed52` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142751097; mov rbp, qword ptr [r12 + 0x1b8]` |
| `0x1411d337e` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `test dword ptr [rax + 0xf], 0x8948feaf` | `test dword ptr [rax + 0xf], 0x8948feaf; stc ; shr rcx, 0x3c; mov r9, rdi; shr r9, 0x20; shr r9, cl` |
| `0x1403a5528` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x37dc5a4763b07b3a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047a707` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x97db29ca2ee4f79b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042a78b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x620fd75bb597039c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f571b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402473c8; mov rsp, r12` |
| `0x140479f0c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1426b62ee; jmp 0x1426b6319` |
| `0x141d9c966` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov eax, dword ptr [rbp - 0x100]` | `mov eax, dword ptr [rbp - 0x100]; or rax, qword ptr [rbp - 0x108]; mov r8, qword ptr [rbp - 0xc0]; mov rax, qword ptr [rbp - 0x20]; mov qwor` |
| `0x140411d47` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7dde27dbdad3eeb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047c01c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdd737f11c2e1e89a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140460b15` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfa8fbd6343f3a78; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140400aab` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbbc515875617dd41; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c4545` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xde2f24cfcdc23845; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403973ce` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd0dc3efcfb42b244; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a1a8b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x998c10e6272c5442; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404348c8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8eaa5319793921e8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140449771` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141f59bf2; jmp 0x141f59c1d` |
| `0x1404818d2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142796331; mov rbp, qword ptr [r12 + 0x1a8]` |
| `0x140483a5b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4eae0f0a70321b25; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141619bdc` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `out dx, eax` | `out dx, eax; mov r11, r14; shr r11, 0x2a; mov qword ptr [rbp - 0x138], r11; mov ecx, r11d; and ecx, r13d` |
| `0x14047e6f6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7a41fc386d2dd8cb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404458b2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141eaaf0f; mov rsp, r12` |
| `0x1403b8e3e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140113544; jmp 0x1401138c7` |
| `0x140470c17` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x64a089078e4677ea; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044d84d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe02e48001e405b67; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141624c9a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `and byte ptr [rcx - 0x2d], cl` | `and byte ptr [rcx - 0x2d], cl; call 0x18e5a7deb; imul eax, eax; xor r8, rdx; movabs rcx, 0xf26ad7ea9ea6e472; xor rcx, r8` |
| `0x14044b613` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x62563b4c2ababd9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140459875` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8f797aba43f88fbf; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cd3c7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140176491; jmp 0x140d0fb6d` |
| `0x1403bb73c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xec87c7ff9a64f1a6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141617522` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul r10, rsi` | `imul r10, rsi; mov rcx, r10; shr rcx, 0x3c; mov r8, r10; shr r8, 0x20; shr r8, cl` |
| `0x1403a5c24` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400b04c1; mov rsp, r12` |
| `0x14043ea2c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd06b16280320ea4c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140428dc4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x514a9f8687b2b644; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140499fa3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142b504ae; mov rsp, r12` |
| `0x140458e42` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb6e30c0c06355f03; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403aacf9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbd8f096c117bf169; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045fbc9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x62f5b1512a871131; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a839d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4c1d5ef3f14af518; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140437a3c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xadf87f694ef52a2a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140413e67` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x98076f92e08cfb69; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1416232ba` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sbb rax, -1` | `sbb rax, -1; mov rax, qword ptr [rbp - 0x2b0]; mov rcx, qword ptr [rbp - 0x2a8]; lea rsi, [rbp - 0x350]; mov qword ptr [rcx + rsi], rax; mov` |
| `0x14045dc19` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb09f7b09e615ce44; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040a888` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd94ba7d89cd04bf9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404271f6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1419a67c4; jmp 0x1419a67ef` |
| `0x141639dab` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ret 0x920f` | `ret 0x920f; std ; movabs rax, 0xb1302d58b17ae1b3; xor edi, edi; cmp rdx, rax; seta dil` |
| `0x1404412b4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141dd6c9b; jmp 0x141dd6cc6` |
| `0x1403eff02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdc02e674af7ccc08; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141626919` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `pop qword ptr [rbx]` | `pop qword ptr [rbx]; add byte ptr [rax], al; add r8, 8; lea r9, [rax + 0x19119c]; movabs r11, 0x7849358c1a876022; xor r11, rdx` |
| `0x14048f61a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x73092089048f0bf0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c41a0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb6fc7be538a76e66; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047106d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc02690217256d011; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140488ec8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x48a8cb9da6b02266; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140403aa5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcc778e76ca050a3e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047361e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf1d75cf84021ef49; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042dfae` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141aa56ff; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x140446ddb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe6581549edd7d2da; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1406f97c6` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `shr esi, cl` | `shr esi, cl; xor rsi, rdx; imul rsi, rax; xor rsi, rdi; sub rsi, qword ptr [rbp - 0x90]; sub rsi, qword ptr [rbp - 0x20]` |
| `0x140426164` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4348e20d7c9e0c08; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1411de4ae` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1403c3191` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401674ae; jmp 0x14019a870` |
| `0x1403ec027` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8dfbb545790d3546; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140451ea4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2420e295aa0ef01; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047bbd4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9116182223437263; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140ebeb23` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `movabs r11, 0x8c9514e77f0f1837` | `movabs r11, 0x8c9514e77f0f1837; xor r11, rdx; xor rsi, r10; imul rsi, r8; xor rsi, rax; movabs rdx, 0x5529cea5db92d5c7` |
| `0x140ebec57` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add edi, edx` | `add edi, edx; mov qword ptr [rbp - 0x80], rdi; mov r10, qword ptr [rbp - 0xb8]; mov ecx, r10d; mov ebx, 0x1fffffff; and ecx, ebx` |
| `0x1404235e4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4ab86649fd88fac7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043d800` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x691e10852bfec6d6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d1e2e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc5e7d03c46465a8a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f6086` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1402474f5; jmp 0x1412915b0` |
| `0x1403fa10f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc1863f078c13e195; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045a470` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x39270dbf24c05742; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140471edd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x98cf554dbe26891b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c1219` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeef3964aeb9128e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fa0cd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9893c2bfe7dbfc3b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d2b02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x202a26b26e12966e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403960c3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14003b3bd; mov rbp, qword ptr [r12 + 0x198]` |
| `0x1403c56ff` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8bab84b540c2134b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c34da` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe1367eeca0d975d2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040d1b4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x55fa97cc8c8b702c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1416301bb` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add byte ptr [rcx + 0xf], al` | `add byte ptr [rcx + 0xf], al; xchg esp, eax; rol byte ptr [rbx + riz + 0x45], 0xa0; or r8d, eax; xor ecx, ecx; mov r12d, dword ptr [rbp - 0x` |
| `0x14040c220` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4ffb355a56051ff8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14038f8bb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf933fe9945fa99cd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14166e442` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror dword ptr [rax - 0x75], 0x95` | `ror dword ptr [rax - 0x75], 0x95; sbb bh, bh` |
| `0x14043052c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141b0702c; mov rbp, qword ptr [r12 + 0x190]` |
| `0x14048e13d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa201c164aa5f4af9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404601d1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf6a542670c4662cd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fb27b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x50a33ee336259573; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c9e8e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x57bb2acdd61def08; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1421e4fce` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov r14, r10` | `mov r14, r10; movabs r10, 0x6d48c38032bbc59d; sub r10, r9; mov rbx, qword ptr [rbp - 0x170]; lea r9, [r10 + rbx]; imul rbx, rdx` |
| `0x14046da91` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x132fe507d0d39f00; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140adac98` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul r9, rdi` | `imul r9, rdi; movabs r8, 0x733baed19175671b; mov r11, r10; xor r11, r8; imul r11, r8; mov rcx, r11` |
| `0x1403c3a4e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7642f62f35c06886; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141634c55` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `enter -0x76b4, 0x45` | `enter -0x76b4, 0x45; ror byte ptr [rcx - 0x77], 0xf0; shr r8, 0x20; mov rcx, rax; shr rcx, 0x20; sub r8b, cl` |
| `0x14046c9a6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1424aa26e; mov rsp, r12` |
| `0x1403eec61` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x52ea7ff91a1a2bfd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043ae6a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd7d0e6e4cc609b9d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140412e1d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x561caa09908f87aa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404956b0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142a7db48; jmp 0x142a7db73` |
| `0x1403cba87` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140174a64; mov rsp, r12` |
| `0x140476e1b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14265acf7; jmp 0x14265ad22` |
| `0x1403fe100` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140247e1f; jmp 0x14139212b` |
| `0x1403f2b2c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x36df8683c3d42d69; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403cfb9f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14017b895; jmp 0x14020c23e` |
| `0x1403c6e8f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1977005da664a3b2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d0b98` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140180d1c; mov rbp, qword ptr [r12 + 0x1a8]` |
| `0x1403b2503` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400e9ff8; jmp 0x140932306` |
| `0x140419912` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1417a2f6d; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x1403be72b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8cf5466c8c6bc699; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403becf5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x24c2126a3d4786c9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404169d5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9062786f90c9f5db; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041d6df` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141844ce0; jmp 0x141844d0b` |
| `0x14046dbfe` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1424e7454; jmp 0x1424e747f` |
| `0x140463a98` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142368f57; jmp 0x142368f82` |
| `0x1403de87b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401be830; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x1403be544` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x57e8fd9b4b7a80f7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d3e24` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x55ffc4388600e274; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048267e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3dad428a7ec24466; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140465f61` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x64163565857202e7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045651a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x53572f8e7a33e1f4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1416528df` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov rcx, r12` | `mov rcx, r12; shr rcx, 0x3c; mov rsi, r12; shr rsi, 0x20; shr rsi, cl; xor rdi, rbx` |
| `0x1403a31d3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x57e4c35ee014609; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140d67a14` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `call 0x17a1ae037` | `call 0x17a1ae037; xchg ebp, eax; enter -2, -1; seta r14b; add r9d, edi; test r9d, 0x7fff` |
| `0x14044b8b4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd5b18488577a9067; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048561e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6838e02a923b6dae; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c80e3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3bcedb249412dc7e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049eab5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6eca700b034c78e7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ac7a0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x17aeed66820831bb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042d96d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x394ff8718034eba3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404794a8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142695f91; jmp 0x142695fbc` |
| `0x140478039` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdca16216b349a79d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141625e23` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `movabs r8, 0x312d5513556b5c73` | `movabs r8, 0x312d5513556b5c73; mov r9, r14; xor r9, r8; imul r9, r8; mov rcx, r9; shr rcx, 0x3c` |
| `0x1415e63d8` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul edx, eax` | `imul edx, eax; mov rax, rcx; sub rax, rdx; mov r13, qword ptr [rbp - 0x40]; imul rax, r13; add rax, rdx` |
| `0x141e37160` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ret ` | `ret ; pushfq ; in al, 0x1f` |
| `0x1415e67b8` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `in al, 0x39` | `in al, 0x39; sahf ; fcom dword ptr [rsi + 0x48]; sub eax, ecx; imul rax, r11; add rax, rcx` |
| `0x141dd762a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `lea eax, [rsi + r10*2]` | `lea eax, [rsi + r10*2]; and eax, r12d; add eax, eax; lea ebx, [r12 + rdx]; mov r8d, ebx; sub ebx, eax` |
| `0x14047ec31` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6ccaef62e2400f4b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fee9d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140247ea8; jmp 0x1413b2ea9` |
| `0x140425628` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14196826f; jmp 0x14196829a` |
| `0x1403906a5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140012a0b; mov rsp, r12` |
| `0x1403979b1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140049b0b; jmp 0x14005f3f7` |
| `0x1403d7b2a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe1bc5a97e746b521; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140435e1d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141beb16a; mov rsp, r12` |
| `0x14042e67a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141ab3124; jmp 0x141ab314f` |
| `0x1403a3cd2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x753a28cacc6c67fc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042a1ac` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141a17331; jmp 0x141a1735c` |
| `0x14043adf3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5c5188eb6718cb23; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14165bd27` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `loop 0x14165bd50` | `loop 0x14165bd50; movabs rax, 0x7fffffffff; and rcx, rax; or rcx, rdx; movabs rax, 0x90a907d5a8a838e5; imul rax, rcx` |
| `0x14043a1cc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141c90eba; jmp 0x141c90ee5` |
| `0x1403e7677` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14020c683; jmp 0x14108c946` |
| `0x14045985b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1421f14c7; lea rsp, [rsp - 0x1c0]` |
| `0x140438380` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141c499af; jmp 0x141c499da` |
| `0x14049eefd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142c0ff7d; mov rsp, r12` |
| `0x1403e2313` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x83f50c15bd968ae3; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140433822` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8686ba577ae3b6a8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404914d4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x57f2fd923b30713a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a168f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x77f6d0615163f0a4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14038e5cc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x78ee61d061db8442; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043a94c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x935ac8bec4e362f1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140497b4a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x869c8940257fceb9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404395b6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x68f62d621ed647c2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d2331` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3e3fbb5ba5f0e77a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140439726` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc068dcc2725d7288; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e472f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd61933be3d04bc76; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b9d04` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2366f1d2200766a5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045dbc3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x28ff777655efd17d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404101d9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14165321c; jmp 0x141653247` |
| `0x1403f60dd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1c602f72905c1aea; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140dbd99a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ret 0xc821` | `ret 0xc821; imul r10, rax; mov rbx, rax; add r10, r8; movabs rax, 0x18a51bbb29b4e523; mov rdx, qword ptr [rbp - 0x48]` |
| `0x1404926e6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd62a2a429d1ee332; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403eeae7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4599208aa164c814; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1409e7cd1` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1404120f7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x383aff4935bbfd4a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f04ff` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x63b1476c581f51a9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049673d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9c99d171ba511c5a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044771e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeafcdc41355d34d9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b4e0b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400f8903; jmp 0x14014d0a4` |
| `0x14040731c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414e57a4; mov rsp, r12` |
| `0x14043e659` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141d4d70a; jmp 0x141d4d735` |
| `0x1416648b3` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `cmp rdi, rax` | `cmp rdi, rax; movabs rax, 0xc7388547f65bd39d; mov rax, qword ptr [rax + rbx]; mov qword ptr [rbp - 0x140], rax; sete cl; mov dword ptr [rbp ` |
| `0x14039c836` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x99692dd8b70a5b97; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404975ca` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9b653dde2a9d7a70; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f7ae6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa8eabcd7d1678e88; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048ad8b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf2d92f4bcca0fae; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bf3ee` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb8f189209b372a9c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048b780` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xad1773a04492b5a0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042b14e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x94e42e3d4a61dae2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046ce56` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x82ee47354eba5b8f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140482e29` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbb9eb9a225ff5fa0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ccd06` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdf71463608b57230; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047ad0e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xae1801cc5d85d956; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041a4f9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf2fc7407ebede9b4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140398fee` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14005d7a5; mov rsp, r12` |
| `0x140439b00` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x40317d4bd4f9e1c2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140395d94` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x66aa5d7694672de0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1409b9379` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `shr esi, 0x20` | `shr esi, 0x20; shr rsi, cl; xor rsi, r10; imul rsi, r9; xor r8, rsi; movabs r9, 0x55a2ce7696971ca3` |
| `0x1416a8559` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `enter 0x15ca, 0x48` | `enter 0x15ca, 0x48; add eax, ecx; jmp rax; mov rax, qword ptr [r12]; movabs rcx, 0x9c683e03bc7123b4; add rcx, rax` |
| `0x14043481b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x206c5df9e7812566; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040c6af` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141590521; jmp 0x14159054c` |
| `0x14166e432` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `cmpsb byte ptr [rsi], byte ptr [rdi]` | `cmpsb byte ptr [rsi], byte ptr [rdi]; xor rax, rcx; movabs rcx, 0x7c52d59ab573f162; add rcx, rax; mov rdx, qword ptr [rbp - 0xe8]; mov r8d, ` |
| `0x1403d35ee` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5a44f9a5ce13e37d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d66b1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x66120ca2be7dc5e4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d75f7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6bc108c94ca4b645; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140485c92` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xed2e849c56beae1e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141c209e2` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1404617de` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf7b6e77b16d5a03e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1406b7a18` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `movabs rax, 0x698ad226456db3a9` | `movabs rax, 0x698ad226456db3a9; mov rdx, r8; mov r9, r8; mov qword ptr [rbp - 0xc8], r8; xor rdx, rax; imul rdx, rax` |
| `0x1426b7aa5` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `and byte ptr [rax - 0x2d], cl` | `and byte ptr [rax - 0x2d], cl; out dx, eax; xor rdi, rax; imul rdi, rdx; xor rdi, r8; movabs rcx, 0xf2d580246f55082` |
| `0x140417004` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x56a78011d43e8692; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140463a57` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xad5db6147dec654e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042c447` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfdf0485a32a65c5a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bffd1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x99efe099cc17b0ff; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140dd9d4d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov qword ptr [rbp - 0x80], r15` | `mov qword ptr [rbp - 0x80], r15; mov ecx, r15d; xor cl, 8; add cl, 0xdb; mov r13, r9; mov r10d, ecx` |
| `0x14040255b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14143af0b; jmp 0x14143af36` |
| `0x14046067d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1422ef168; jmp 0x1422ef193` |
| `0x140476c03` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf7a9e2df6a59d8a9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140440251` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x12ebc4bc9da01e73; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048ca06` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe3293b74910274f1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404732fe` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xac56491e9c0ca3f7; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044b7be` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x87564383582c9c5b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b1643` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2db58da996783e75; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047d7fa` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6e293fa6634eddd0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140395900` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7df16dc31f82286; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404016bf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6c8c32c4d85195f8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049436e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xdd32e725d660c8a6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140498805` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142af8173; jmp 0x142af819e` |
| `0x141680b62` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul ebx, eax` | `imul ebx, eax; movabs rax, 0x255864f910b28c62; add rax, r10; add rax, r11; mov rdi, qword ptr [rbp - 0x140]; or rdi, qword ptr [rbp - 0x148]` |
| `0x14168769e` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x1404326b8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x805ec03866a94737; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140448780` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3bdae978660214a5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ff5b6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xafec67879e0da6d2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042ae80` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3a4777877d44a654; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045d3bf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x777eadc22d4aafbe; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140392a30` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `jmp 0x140037ba1` | `jmp 0x140037ba1; mov rsp, r12; call 0x14038d3d8; lea rsp, [rsp + 0x1c0]; call qword ptr [rsp + 8]; lea rsp, [rsp - 0x1c0]` |
| `0x1403f9a4f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3e219d252afea052; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x141693111` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sub ebx, ecx` | `sub ebx, ecx; sub ebx, edx; imul ebx, dword ptr [rsp + 4]; movabs r8, 0xee352e6be9d8048e; xor r8, qword ptr [rsp + 0x88]; movabs rdi, 0xd32b` |
| `0x140436198` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xea858ed29da81fb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404680e5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14240bd52; jmp 0x14240bd7d` |
| `0x14043d603` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x89a7fea01381f57f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047cbcf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe31a399da3648cb2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403af3e6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400dc0ec; jmp 0x140110f51` |
| `0x140df0a8a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov qword ptr [rbp - 8], rdx` | `mov qword ptr [rbp - 8], rdx; imul r9, rcx; mov qword ptr [rbp - 0x10], r9; mov r9, qword ptr [rbp - 0x80]; mov rsi, r9; lea rdx, [rbp - 0x9` |
| `0x14049e431` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142be6f6c; lea rsp, [rsp - 0x1c0]` |
| `0x14049ccd3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142ba962d; mov rsp, r12` |
| `0x1403e7696` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf7bc27ed1968c928; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140450169` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142076048; jmp 0x142076073` |
| `0x14044ec49` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd1442e5f1161242d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f3e7d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8bbb30f563b5530c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140458db4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8a2ed898876d54aa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140400040` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x350c34d9f8aea36f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ddbb0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9a9da3b891c1685a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e0605` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401cadef; jmp 0x140f94244` |
| `0x1404424b6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141e1817d; mov rsp, r12` |
| `0x1404525aa` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6473303d82ca4f2d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403b7a8b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa1d97268374ef6d1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140458878` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x730fc2ca4927133; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140391483` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1d753b5e422ac916; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dc4bb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401aaaa4; jmp 0x140f1161b` |
| `0x140415bbf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141712209; jmp 0x141712234` |
| `0x1403dad38` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14019fd22; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x14048c4c2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9bc5b725bbf23bd9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a5e1b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1400b059a; mov rsp, r12` |
| `0x1404465e6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x854743b1ed61f6d8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ed0ed` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa3dd02ff1dc3045c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c3fbc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5b18f98ff04b20fa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140426d16` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141993446; jmp 0x141993471` |
| `0x14045b301` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1422278d0; mov rsp, r12` |
| `0x14041af7c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1417dcf05; lea rsp, [rsp - 0x1c0]` |
| `0x1403e6ae5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401fed45; jmp 0x14107a71b` |
| `0x140399dec` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140068aa5; jmp 0x1405c9c08` |
| `0x140403ba0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14146eda7; jmp 0x14146edd2` |
| `0x14042ef84` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141abe6a1; jmp 0x141abe6cc` |
| `0x14040b3cb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf239a9d30988d88; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047f046` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb87b1d8561dea45; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046a312` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x838df72ef55dea06; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045de08` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe45a3096ffe24ebc; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404378f2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x28d63fe41fc33266; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e9042` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe262bb5c2d341166; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c73d8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x7f97f1164bfe7d93; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045f62d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xec2fe9d516c8fa20; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a2e61` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfc71d1584ea16580; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e624e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf9da489749c46684; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d470e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xebd5adec63104526; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140452662` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xceff0f69e77f1afe; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140411e7a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd34544de1296d287; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403edb4f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x25da337a733e34a1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044fc60` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x860c91e60848504; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c5f14` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf444f8fb265d96e2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c588f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeb05707bfffc3d62; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403de415` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401b6fe6; mov rsp, r12` |
| `0x14048dfe3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x320ac6c7209fe2a6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140461cc5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x40150c78faa31ab8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140832c65` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `int1 ` | `int1 ; mov rcx, qword ptr [rbp - 0x68]; xor rdi, rcx; mov rdx, qword ptr [rbp - 0x88]; sub rdx, rdi; movabs rsi, 0x5b63feaeb7ada0ce` |
| `0x14048d66a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9399359318cb415; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14169fb32` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `ror dword ptr [rcx + 0x29], cl` | `ror dword ptr [rcx + 0x29], cl; sti ; movabs rcx, 0xdd1bc6bfacbfc2f1; add rcx, r11; mov r9, qword ptr [rbp - 0x18]; add r8, r9` |
| `0x1403ec5eb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4f952e5fc80252ca; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041a858` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcd0d27d4c44878fb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403be28a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140133c72; mov rsp, r12` |
| `0x1404100f4` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141651961; jmp 0x14165198c` |
| `0x14042ba85` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141a4ceca; mov rsp, r12` |
| `0x140459124` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe502c974db8fc0aa; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048c8a7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4bf068080722e559; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045dda3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8648fc2342ed20d1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404802dc` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1ebae1410e99af02; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039730f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14004569c; jmp 0x140575d6c` |
| `0x1403c6bce` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14016cfa4; jmp 0x1401b5585` |
| `0x14045b48b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14222bffb; lea rsp, [rsp - 0x1c0]` |
| `0x140e082b1` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `fmul dword ptr [rax + 0xf]` | `fmul dword ptr [rax + 0xf]; scasd eax, dword ptr [rdi]; test dword ptr [rax - 1], edx` |
| `0x1404469d3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141ed2830; jmp 0x141ed285b` |
| `0x14043c780` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141d07e43; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x1403af51b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6b98d8393941624d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140472c32` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1425bf8cf; mov rsp, r12` |
| `0x1416ad75f` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add rdx, rcx` | `add rdx, rcx; imul rdx, rsi; add rax, r11; add rax, rdx; movabs rcx, 0xb7223eee6d1e743a; mov qword ptr [rcx + rax], rdi` |
| `0x1404739d3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1425e236c; mov rbp, qword ptr [r12 + 0x198]` |
| `0x1403ddaec` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x565ba8bc68357f3e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140496516` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4869ae5504de3614; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140467c4d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2d554faf6ba83bc2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a11cf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb960c234d60ed87a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140404a66` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3ec658563f58e35d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045a16b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf030b25fa7b2b06b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a4a1f` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x907b7652a64ef60e; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403be517` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa3abd58e054dd9bb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14048240c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1427add7a; mov rsp, r12` |
| `0x140395c48` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14003aa86; mov rsp, r12` |
| `0x140492713` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1429e88d8; jmp 0x1429e8903` |
| `0x1403e7550` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1401ffedd; mov rbp, qword ptr [r12 + 0x1a0]` |
| `0x14048b2bb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x78aabaed21869be5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140e0d3df` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x140442f21` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2d3ed8e22ef47f75; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f6d9a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x88c56c7d4ed24b8f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140e0dbd3` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add ch, byte ptr [rdi + 0x4d]` | `add ch, byte ptr [rdi + 0x4d]; add edi, eax; imul r15, qword ptr [rbp - 0x10]; mov rcx, qword ptr [rcx + 0x170]; mov qword ptr [rbp - 0x98],` |
| `0x1403eca14` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14021fee5; mov rsp, r12` |
| `0x140398d02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5df6b03915da5893; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d9b9b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x18d14fd7760b3950; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043f9c3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141d847f3; jmp 0x141d8481e` |
| `0x14039dd68` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd3a297bcf5929d7a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047cb5b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142702ae0; jmp 0x142702b0b` |
| `0x140460b8a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x63d32dced2d5bb4d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d6bf6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140192a2e; jmp 0x140231aa0` |
| `0x1416fd69a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul edi, esi` | `imul edi, esi; add rdi, rdx; movabs rdx, 0x89c600c99685663b; xor rdx, rax; sub rdx, rdi; movabs rsi, 0xee2cd7af17b4a4ba` |
| `0x1416fd67a` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sub ebx, esi` | `sub ebx, esi; movabs rdx, 0xc0dff3276c7d69bd; mov rax, rdi; xor rdx, rdi; movabs rdi, 0x3532fa234cf09c8f; sub rdi, rdx` |
| `0x14045f84a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xbab6d7a1839c3e1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1416b409d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor r12, r15` | `xor r12, r15; imul r12, r11; xor r12, rbx; movabs rax, 0x63a94125cbed0d6f; xor rax, r12; mov r8, qword ptr [rbp - 8]` |
| `0x1403f2e3a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6ad08615dea804b1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040ef49` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141623d6a; jmp 0x141623d95` |
| `0x14048f574` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x142967033; mov rsp, r12` |
| `0x1416bee3b` | 1 | 0 | 1 | 0 | 0 | 0 | invalid | `` | `` |
| `0x140465aaf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1423a9f95; jmp 0x1423a9fc0` |
| `0x14045a026` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xb5a91803303ba0bd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c1081` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14015dd15; jmp 0x1400dbb5f` |
| `0x140443d6d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141e5e6cd; jmp 0x141e5e6f8` |
| `0x1403c2044` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14015dd8b; mov rsp, r12` |
| `0x1403f66db` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xeffb5af53b34b8ff; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140456c66` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x34312fbd1b474133; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404073e8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1414e58c8; jmp 0x1414e58f3` |
| `0x1404494f7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141f4fa88; mov rsp, r12` |
| `0x1404141da` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1416e8f21; mov rsp, r12` |
| `0x1404290ea` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x1419fffcf; jmp 0x1419ffffa` |
| `0x1403c2e19` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2db0829bc29b5848; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140415398` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x36d89d1774a64ec6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404314d6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141b32119; mov rsp, r12` |
| `0x14048f2c1` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x9e8f01cc524e4c76; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042b134` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x141a37485; lea rsp, [rsp - 0x1c0]` |
| `0x1416cb18c` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add rax, r9` | `add rax, r9; mov r13, qword ptr [rbp - 0x18]; imul rax, r13; lea r10, [rbp - 0x28]; movzx ecx, byte ptr [rax + r10]; movabs rax, 0xda6ee329a` |
| `0x140459833` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xef9235ff8ca3b7fd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140407878` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xaa7b789d015bafc9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039cf33` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x14007eaf3; jmp 0x140633cfc` |
| `0x1403ef163` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d2b0; and rsp, 0xfffffffffffffff0; sub rsp, 8; jmp 0x140231593; jmp 0x141181cf1` |
| `0x140448cbe` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xff14fdf33a3c22d5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404106ac` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc18f74d895450a3f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1416d458d` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sete bl` | `sete bl; shl bl, 6; mov edi, esi; and dil, 0x3f; or dil, bl; movzx edi, dil` |
| `0x1416d46e9` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov r8, qword ptr [rax + 0x333d9d]` | `mov r8, qword ptr [rax + 0x333d9d]; mov r9, qword ptr [rax + 0x333da5]; lea r10, [rax + 0x14c1ac]; mov qword ptr [rdx + 8], r10; and rcx, r8` |
| `0x1416d48c4` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `add eax, ecx` | `add eax, ecx; jmp rax; mov rax, qword ptr [r12]; movabs rcx, 0x5bc5f95743665029; add rcx, rax; mov qword ptr [r12], rcx` |
| `0x1416d4ccb` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `xor ecx, ebx` | `xor ecx, ebx; movabs rdi, 0xf6a2b7887225e316; mov rsi, qword ptr [rbp - 0x50]; xor rdi, rsi; movabs r9, 0x7a562b3c2d9cc431; sub r9, rdi` |
| `0x1416d50a6` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `stc ` | `stc ; imul r9, rdi; mov rcx, r9; shr rcx, 0x3c; mov rsi, r9; shr rsi, 0x20` |
| `0x1416d5306` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov bh, 0x48` | `mov bh, 0x48; cmp esi, eax; mov ecx, 0; sete cl; mov dword ptr [rbp - 0xe4], ecx; mov eax, ebx` |
| `0x140413d6b` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4cda39f9b65b389b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040b046` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5a70b4aaa9c5547b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bbb2d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x75022808306583d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403d48ee` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf34e0a9380c76156; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140457a13` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6e457629aef8863; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14047007a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc94e652ec070fda0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140457df8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd4d435d2a0b95957; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043e316` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x36be23c965a9e759; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14038e82d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x1d759685b47935e6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045309c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4301498b8bc4d641; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a8366` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3f44697d3b99165a; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140472821` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xae201dbc3e053715; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140392b74` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x590915323c92405d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140488ef0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x615ca84822b85481; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140421a38` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa6b53315b1525f5f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a0e02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x50926fc92939a3eb; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042cd98` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x377d392173bda258; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14046b8c5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6d1944bc53db73cd; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140469a4d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xff25f9bd4bf519b0; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c211c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x30dee1a5ed551726; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140409be0` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x475aa75c1eeaec4d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403ab1e6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc8184467726943ec; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fac0c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x56b8f71d4b638852; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404764b2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x15879b7af55c57f1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039f2cf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x38a116dc08d10e3d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c7ada` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x5a3d6552f1a0f18f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049dcbd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x469174f6d28f8c8f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bf221` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf75d50516b07edc4; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140410118` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x81adbe1ec77baa1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140420107` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x503d4d7672efbfca; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404108b3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc820da1efe4eb60; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f5138` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc263a8c9d071b834; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140490ecd` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x3e3d7ba7725e4285; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14042b90c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xad4635f922f81b65; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140398454` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x53bdba98b91c02f2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14039ead2` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x73fc20d623a032d2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045463c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x780ae13862ca4d12; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a4372` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xe1d09c8f4c8b36d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403e1514` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xfb6aced655a097e5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404729cb` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x4b2ceecc67440345; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140487ecf` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xabdba7cb23426a75; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fe17e` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc5413e89a90320d6; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14040ed02` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x257fc496bcb0d802; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14043680d` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x831b08c10c49b4ca; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140418a78` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x47bce4a880b7f010; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140492358` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc60ef3377e518f76; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c8a10` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xd2cbe8b35c9a21e8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c1c68` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf9e493715f30d39d; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403a1eb8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x809fd495710d692b; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404874a5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xcecde93c08a55278; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403dde18` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x62718ffa07130727; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f5e57` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6ae5c9188bfe5ec; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c2d73` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x56753c69a0378220; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403bc68c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x17c29810540d4606; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140494e1c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x91daee03bace3a80; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140476426` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8000d34141af094f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140442de5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xa9aa6265a47df129; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14045a2f5` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x8acaeaf648b2d6d2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14041ae10` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x42d792ed61a3050c; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049bb8a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x340a36e5569161a8; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044bb2c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x15ca4610a9173f23; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404912f3` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x19e8c03b0900a4a9; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14044400c` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xf5ff1347cea5eeca; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140409a18` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x71594f9fe46c12fe; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14049ded8` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6c083c1b52e59aa2; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x140455816` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x6f88d5a4c51ae535; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403de7a9` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xefb05681ae9770c1; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1404995f6` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x2230a491be214484; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403f55b7` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0x374acc68cabbc9c5; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x14038d940` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc16b54338d570354; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403fca30` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xc7bc0019eb00c4f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x1403c394a` | 1 | 0 | 1 | 0 | 0 | 0 | vmenter | `lea rsp, [rsp - 0x1c0]` | `lea rsp, [rsp - 0x1c0]; call 0x14038d063; movabs rax, 0xde28792ffb083e3f; mov qword ptr [r12], rax; and rsp, 0xfffffffffffffff0; sub rsp, 8` |
| `0x142076576` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul r9, rcx` | `imul r9, rcx; mov r14, rcx; add rsi, rbx; add rsi, r9; sub rsi, r8; movabs rcx, 0x92c8f54b8f823e83` |
| `0x142078129` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `sete cl` | `sete cl; and ecx, esi; mov r8, rcx; mov qword ptr [rsp + 0x30], rcx; movabs rsi, 0xc974455ae6e52ea9; mov rdi, r10` |
| `0x140d8ad76` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `imul r12, r8` | `imul r12, r8; xor r9d, r9d; or r11, rdi; mov qword ptr [rbp - 0xe0], r11; sete r9b; movabs rdi, 0xc5931ddcd11da88d` |
| `0x140df6849` | 1 | 0 | 1 | 0 | 0 | 0 | handler | `mov esi, edx` | `mov esi, edx; mov rbx, r10; xor rsi, rax; imul rsi, rax; mov rcx, rsi; shr rcx, 0x3c` |

## Methodology

1. PE loaded (AMD64, ImageBase 0x140000000).
2. VMP exec section selected by `Characteristics == 0x68000000` (READ|EXECUTE, no CODE flag).
3. `.text` scanned byte-by-byte for `E8 rel32` (call) and `E9 rel32` (jmp) whose computed target lies in the VMP VA range.
4. Each candidate site is re-disassembled with Capstone to reject mid-instruction false positives.
5. Indirect dispatch scan: `FF 25 disp32` (jmp [rip+disp]) and `FF 15 disp32` (call [rip+disp]); pointer dereferenced and checked against VMP range.
6. Secondary scan of R-- sections for 8-byte aligned little-endian quads pointing into VMP (potential handler tables).
7. Each unique target disassembled for 0x40 bytes and classified:
   - **vmenter**: starts with `lea rsp, [rsp-imm]` (primary VMP entry shape).
   - **alt_dispatcher**: starts with `push` followed by `jmp`/`call` within the first 6 insns.
   - **handler**: any other valid disasm.
   - **invalid**: no valid Capstone decode.
