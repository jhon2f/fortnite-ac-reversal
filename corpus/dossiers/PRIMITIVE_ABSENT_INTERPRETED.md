# EAC PRIMITIVE_ABSENT findings — byte-level deep interpretation

Generated: 2026-11-23 12:56:44

For each VA that `rejection_audit.py` tagged PRIMITIVE_ABSENT (dossier context said primitive X but X wasn't in the 48-insn window at VA), this file OPENS THE PE at the VA, reads ±256 bytes, capstone-decodes 64 insns, and says what the code actually does.  Each row is a byte-sourced 'what it does entirely' receipt for one site.

| # | VA | binary | section | first 3 insns | byte-sourced behavior |
|---:|---|---|---|---|---|
| 1 | `0x1401a3461` | driver | ``..text`` | `0x1401a3461: imul r11, r10`<br>`0x1401a3465: add r11, r15`<br>`0x1401a3468: add r11, rsi` | first insn `imul r11, r10` |
| 2 | `0x1809d17a6` | bdll | ``.`` | `0x1809d17a6: xor edx, eax`<br>`0x1809d17a8: imul rdx, rax`<br>`0x1809d17ac: mov rcx, rdx` | first insn `xor edx, eax` |
| 3 | `0x14001abcc` | driver | ``..text`` | `0x14001abcc: jne 0x14001ab53`<br>`0x14001abcf: mov rax, qword ptr [rsp + 0x20]`<br>`0x14001abd4: add rsp, 0xa8` | first insn `jne 0x14001ab53` |
| 4 | `0x14038d000` | driver | ``.`` | `0x14038d000: jmp 0x14000ad87`<br>`0x14038d005: jmp 0x14000adc8`<br>`0x14038d00a: mov rbp, qword ptr [r12 + 0x1a0]` | first insn `jmp 0x14000ad87` |
| 5 | `0x180094000` | bdll | ``..text`` | `0x180094000: xchg dl, al`<br>`0x180094002: ficom word ptr [rdi]`<br>`0x180094004: jb 0x180094003` | 1 call sites |
| 6 | `0x180096400` | bdll | ``..text`` | `0x180096400: mov ecx, 0xee53b703` | first insn `mov ecx, 0xee53b703` |
| 7 | `0x140157415` | driver | ``..text`` | `0x140157415: movabs r8, 0xfffff78000000014`<br>`0x14015741f: movabs r9, 0xfffffffe9a5f4400`<br>`0x140157429: add r9, qword ptr [r8]` | **KUSER_SHARED_DATA read**: KUSER_SHARED_DATA.SystemTime @ 0x140157415; loads kernel-space addresses as immediates (3 movabs) |
| 8 | `0x140171b6a` | driver | ``..text`` | `0x140171b6a: movabs rax, 0xfffff78000000014`<br>`0x140171b74: mov rax, qword ptr [rax]`<br>`0x140171b77: movabs rcx, 0x5b6841e015c1630d` | **KUSER_SHARED_DATA read**: KUSER_SHARED_DATA.SystemTime @ 0x140171b6a; loads kernel-space addresses as immediates (7 movabs) |
| 9 | `0x1800ff393` | bdll | ``..text`` | `0x1800ff393: add byte ptr [r8 - 0x75], r9b`<br>`0x1800ff397: insb byte ptr [rdi], dx`<br>`0x1800ff398: and al, 0x38` | first insn `add byte ptr [r8 - 0x75], r9b` |
| 10 | `0x180057014` | bdll | ``..text`` | `0x180057014: mov qword ptr [rbp - 0x20], rcx`<br>`0x180057018: mov rcx, qword ptr [r12 + 0x50]`<br>`0x18005701d: mov qword ptr [rbp - 0x50], rcx` | first insn `mov qword ptr [rbp - 0x20], rcx` |
| 11 | `0x1800c88b8` | bdll | ``..text`` | `0x1800c88b8: cmp eax, 0xf9d82df5`<br>`0x1800c88bd: jae 0x1800c890c`<br>`0x1800c88bf: imul eax, ecx` | 1 call sites |
| 12 | `0x1800c88da` | bdll | ``..text`` | `0x1800c88da: add byte ptr [rax], al`<br>`0x1800c88dc: shr r9, 9`<br>`0x1800c88e0: movabs r10, 0xbe332905809d21f6` | 1 call sites |
| 13 | `0x1800deb09` | bdll | ``..text`` | `0x1800deb09: xor r11, rdi`<br>`0x1800deb0c: movabs rcx, 0xc25bb3cea8c12fd0`<br>`0x1800deb16: xor edi, edi` | first insn `xor r11, rdi` |
| 14 | `0x1800deb60` | bdll | ``..text`` | `0x1800deb60: popfq `<br>`0x1800deb61: jo 0x1800deb62` | first insn `popfq ` |
| 15 | `0x1800dec55` | bdll | ``..text`` | `0x1800dec55: mov cs, esi`<br>`0x1800dec57: mov r11, r10`<br>`0x1800dec5a: xor r11, rdi` | first insn `mov cs, esi` |
| 16 | `0x1400c5bdf` | driver | ``..text`` | `0x1400c5bdf: mov qword ptr [r12], r9`<br>`0x1400c5be3: or r11b, byte ptr [rbp - 2]`<br>`0x1400c5be7: or bl, r14b` | first insn `mov qword ptr [r12], r9` |
| 17 | `0x1400c5fd4` | driver | ``..text`` | `0x1400c5fd4: scasd eax, dword ptr [rdi]`<br>`0x1400c5fd5: cld `<br>`0x1400c5fd6: mov rax, qword ptr [rip + 0x254063]` | first insn `scasd eax, dword ptr [rdi]` |
| 18 | `0x1809d1896` | bdll | ``.`` | `0x1809d1896: cmp edi, ecx`<br>`0x1809d1898: mov ecx, 0`<br>`0x1809d189d: sete cl` | first insn `cmp edi, ecx` |
| 19 | `0x1809d17c6` | bdll | ``.`` | `0x1809d17c6: fisttp word ptr [rax - 0x48]`<br>`0x1809d17c9: pop rbx`<br>`0x1809d17cc: xlatb ` | first insn `fisttp word ptr [rax - 0x48]` |
| 20 | `0x1809d1801` | bdll | ``.`` | `0x1809d1801: push sp`<br>`0x1809d1803: mov rdx, r8`<br>`0x1809d1806: mov qword ptr [rbp - 0x150], r8` | first insn `push sp` |
| 21 | `0x1809d181b` | bdll | ``.`` | `0x1809d181b: mov r15, rdx`<br>`0x1809d181e: shr r15, 0x20`<br>`0x1809d1822: shr r15, cl` | first insn `mov r15, rdx` |
| 22 | `0x1809d1835` | bdll | ``.`` | `0x1809d1835: imul r15, rsi`<br>`0x1809d1839: xor r15, rax`<br>`0x1809d183c: mov rsi, rax` | first insn `imul r15, rsi` |
| 23 | `0x1809d1881` | bdll | ``.`` | `0x1809d1881: imul r15, rdx`<br>`0x1809d1885: and al, r9b`<br>`0x1809d1888: xor r15, rsi` | first insn `imul r15, rdx` |
| 24 | `0x180664149` | bdll | ``.`` | `0x180664149: xor r15, r13`<br>`0x18066414c: imul r15, r13`<br>`0x180664150: mov rcx, r15` | first insn `xor r15, r13` |
| 25 | `0x180664eb6` | bdll | ``.`` | `0x180664eb6: and cl, sil`<br>`0x180664eb9: xor r9b, cl`<br>`0x180664ebc: and r9b, bl` | loads kernel-space addresses as immediates (2 movabs) |
| 26 | `0x140045572` | driver | ``..text`` | `0x140045572: mov word ptr [rax + rax*8], fs`<br>`0x140045575: add byte ptr [rax], al`<br>`0x140045577: add byte ptr [rax - 0x48], cl` | first insn `mov word ptr [rax + rax*8], fs` |
| 27 | `0x180001000` | bdll | ``..text`` | `0x180001000: push r14`<br>`0x180001002: push rsi`<br>`0x180001003: push rdi` | first insn `push r14` |
| 28 | `0x180390000` | bdll | ``.`` | `0x180390000: jmp 0x18001ff59`<br>`0x180390005: mov rbp, qword ptr [r12 + 0x198]`<br>`0x18039000d: mov rax, qword ptr [r12 + 0x170]` | first insn `jmp 0x18001ff59` |
| 29 | `0x18178e000` | eossdk | ``..text`` | `0x18178e000: sbb cl, byte ptr [rax - 0x75]`<br>`0x18178e003: and dword ptr [rax], 0xc`<br>`0x18178e006: add byte ptr [rax], al` | 1 call sites |

---

## Detailed per-site decodes

### Site 1: `0x1401a3461` (driver, `..text`)

Behavior: **first insn `imul r11, r10`**

```asm
  0x1401a3461: 4d0fafda            imul r11, r10
  0x1401a3465: 4d01fb              add r11, r15
  0x1401a3468: 4901f3              add r11, rsi
  0x1401a346b: 4c89de              mov rsi, r11
  0x1401a346e: 48d3ee              shr rsi, cl
  0x1401a3471: 4521c3              and r11d, r8d
  0x1401a3474: 46891cb3            mov dword ptr [rbx + r14*4], r11d
  0x1401a3478: 4c8b9c24d8000000    mov r11, qword ptr [rsp + 0xd8]
  0x1401a3480: 478b1cb3            mov r11d, dword ptr [r11 + r14*4]
  0x1401a3484: 4c8bbc24e0000000    mov r15, qword ptr [rsp + 0xe0]
  0x1401a348c: 478b3cb7            mov r15d, dword ptr [r15 + r14*4]
  0x1401a3490: 4d0faff9            imul r15, r9
  0x1401a3494: 4d01df              add r15, r11
  0x1401a3497: 4c8b9c24e8000000    mov r11, qword ptr [rsp + 0xe8]
  0x1401a349f: 478b1cb3            mov r11d, dword ptr [r11 + r14*4]
  0x1401a34a3: 4d0fafda            imul r11, r10
  0x1401a34a7: 4d01fb              add r11, r15
  0x1401a34aa: 4c8b7c2458          mov r15, qword ptr [rsp + 0x58]
  0x1401a34af: 4901f3              add r11, rsi
  0x1401a34b2: 4d89dc              mov r12, r11
  0x1401a34b5: 49d3ec              shr r12, cl
  0x1401a34b8: 4521c3              and r11d, r8d
  0x1401a34bb: 47895cb500          mov dword ptr [r13 + r14*4], r11d
  0x1401a34c0: 4c8b9c24f0000000    mov r11, qword ptr [rsp + 0xf0]
  0x1401a34c8: 4d01f3              add r11, r14
  0x1401a34cb: 4d89de              mov r14, r11
  0x1401a34ce: 4c3b5c2460          cmp r11, qword ptr [rsp + 0x60]
  0x1401a34d3: 0f8207ffffff        jb 0x1401a33e0
  0x1401a34d9: eb06                jmp 0x1401a34e1
  0x1401a34db: 4531e4              xor r12d, r12d
  0x1401a34de: 4531db              xor r11d, r11d
  0x1401a34e1: 488b742428          mov rsi, qword ptr [rsp + 0x28]
```

### Site 2: `0x1809d17a6` (bdll, `.`)

Behavior: **first insn `xor edx, eax`**

```asm
  0x1809d17a6: 31c2                xor edx, eax
  0x1809d17a8: 480fafd0            imul rdx, rax
  0x1809d17ac: 4889d1              mov rcx, rdx
  0x1809d17af: 48c1e93c            shr rcx, 0x3c
  0x1809d17b3: 4989d3              mov r11, rdx
  0x1809d17b6: 49c1eb20            shr r11, 0x20
  0x1809d17ba: 49d3eb              shr r11, cl
  0x1809d17bd: 4931d3              xor r11, rdx
  0x1809d17c0: 4c0fafd8            imul r11, rax
  0x1809d17c4: 4d89df              mov r15, r11
  0x1809d17c7: 48b84f2e5bd7d2c8ed44  movabs rax, 0x44edc8d2d75b2e4f
  0x1809d17d1: 4c89c2              mov rdx, r8
  0x1809d17d4: 4831c2              xor rdx, rax
  0x1809d17d7: 480fafd0            imul rdx, rax
  0x1809d17db: 4889d1              mov rcx, rdx
  0x1809d17de: 48c1e93c            shr rcx, 0x3c
  0x1809d17e2: 4989d3              mov r11, rdx
  0x1809d17e5: 49c1eb20            shr r11, 0x20
  0x1809d17e9: 49d3eb              shr r11, cl
  0x1809d17ec: 4931d3              xor r11, rdx
  0x1809d17ef: 4c0fafd8            imul r11, rax
  0x1809d17f3: 4d31fb              xor r11, r15
  0x1809d17f6: 4c89f8              mov rax, r15
  0x1809d17f9: 48be1789cbc8c4cc6654  movabs rsi, 0x5466ccc4c8cb8917
  0x1809d1803: 4c89c2              mov rdx, r8
  0x1809d1806: 4c8985b0feffff      mov qword ptr [rbp - 0x150], r8
  0x1809d180d: 4831f2              xor rdx, rsi
  0x1809d1810: 480fafd6            imul rdx, rsi
  0x1809d1814: 4889d1              mov rcx, rdx
  0x1809d1817: 48c1e93c            shr rcx, 0x3c
  0x1809d181b: 4989d7              mov r15, rdx
  0x1809d181e: 49c1ef20            shr r15, 0x20
```

### Site 3: `0x14001abcc` (driver, `..text`)

Behavior: **first insn `jne 0x14001ab53`**

```asm
  0x14001abcc: 487584              jne 0x14001ab53
  0x14001abcf: 488b442420          mov rax, qword ptr [rsp + 0x20]
  0x14001abd4: 4881c4a8000000      add rsp, 0xa8
  0x14001abdb: 5b                  pop rbx
  0x14001abdc: 5d                  pop rbp
  0x14001abdd: 5f                  pop rdi
  0x14001abde: 5e                  pop rsi
  0x14001abdf: 415c                pop r12
  0x14001abe1: 415d                pop r13
  0x14001abe3: 415e                pop r14
  0x14001abe5: 415f                pop r15
  0x14001abe7: c3                  ret 
  0x14001abe8: 4157                push r15
  0x14001abea: 4156                push r14
  0x14001abec: 4155                push r13
  0x14001abee: 4154                push r12
  0x14001abf0: 56                  push rsi
  0x14001abf1: 57                  push rdi
  0x14001abf2: 53                  push rbx
  0x14001abf3: 4881ec20010000      sub rsp, 0x120
  0x14001abfa: 66440f7f942410010000  movdqa xmmword ptr [rsp + 0x110], xmm10
  0x14001ac04: 66440f7f8c2400010000  movdqa xmmword ptr [rsp + 0x100], xmm9
  0x14001ac0e: 66440f7f8424f0000000  movdqa xmmword ptr [rsp + 0xf0], xmm8
  0x14001ac18: 660f7fbc24e0000000  movdqa xmmword ptr [rsp + 0xe0], xmm7
  0x14001ac21: 660f7fb424d0000000  movdqa xmmword ptr [rsp + 0xd0], xmm6
  0x14001ac2a: 4c89c6              mov rsi, r8
  0x14001ac2d: 4889d3              mov rbx, rdx
  0x14001ac30: 4889cf              mov rdi, rcx
  0x14001ac33: 48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
  0x14001ac3d: 480fafd0            imul rdx, rax
  0x14001ac41: 4989d7              mov r15, rdx
  0x14001ac44: 49c1ef20            shr r15, 0x20
```

### Site 4: `0x14038d000` (driver, `.`)

Behavior: **first insn `jmp 0x14000ad87`**

```asm
  0x14038d000: e982ddc7ff          jmp 0x14000ad87
  0x14038d005: e9beddc7ff          jmp 0x14000adc8
  0x14038d00a: 498bac24a0010000    mov rbp, qword ptr [r12 + 0x1a0]
  0x14038d012: 498b842490010000    mov rax, qword ptr [r12 + 0x190]
  0x14038d01a: 498b9c2498010000    mov rbx, qword ptr [r12 + 0x198]
  0x14038d022: 488918              mov qword ptr [rax], rbx
  0x14038d025: 4831db              xor rbx, rbx
  0x14038d028: 49899c2498010000    mov qword ptr [r12 + 0x198], rbx
  0x14038d030: 4989842490010000    mov qword ptr [r12 + 0x190], rax
  0x14038d038: ffe5                jmp rbp
  0x14038d03a: 48c7c301000000      mov rbx, 1
  0x14038d041: e9e2ffffff          jmp 0x14038d028
  0x14038d046: 498bac2498010000    mov rbp, qword ptr [r12 + 0x198]
  0x14038d04e: f390                pause 
  0x14038d050: ffe5                jmp rbp
  0x14038d052: 498bac2498010000    mov rbp, qword ptr [r12 + 0x198]
  0x14038d05a: 498b442408          mov rax, qword ptr [r12 + 8]
  0x14038d05f: cd29                int 0x29
  0x14038d061: ffe5                jmp rbp
  0x14038d063: 48894c2410          mov qword ptr [rsp + 0x10], rcx
  0x14038d068: 0f11542418          movups xmmword ptr [rsp + 0x18], xmm2
  0x14038d06d: 440f11642428        movups xmmword ptr [rsp + 0x28], xmm12
  0x14038d073: 4c89442438          mov qword ptr [rsp + 0x38], r8
  0x14038d078: 440f114c2440        movups xmmword ptr [rsp + 0x40], xmm9
  0x14038d07e: 4c89642450          mov qword ptr [rsp + 0x50], r12
  0x14038d083: 4c89742458          mov qword ptr [rsp + 0x58], r14
  0x14038d088: 0f115c2460          movups xmmword ptr [rsp + 0x60], xmm3
  0x14038d08d: 440f11442470        movups xmmword ptr [rsp + 0x70], xmm8
  0x14038d093: 0f11ac2480000000    movups xmmword ptr [rsp + 0x80], xmm5
  0x14038d09b: 4889b42490000000    mov qword ptr [rsp + 0x90], rsi
  0x14038d0a3: 50                  push rax
  0x14038d0a4: 9c                  pushfq 
```

### Site 5: `0x180094000` (bdll, `..text`)

Behavior: **2 call sites**

```asm
  0x180094000: 86c2                xchg dl, al
  0x180094002: de17                ficom word ptr [rdi]
  0x180094004: 72fd                jb 0x180094003
  0x180094006: cb                  retf 
  0x180094007: 480fafc6            imul rax, rsi
  0x18009400b: 49bd120ff03253eebf1c  movabs r13, 0x1cbfee5332f00f12
  0x180094015: 4931c5              xor r13, rax
  0x180094018: 488b0559462600      mov rax, qword ptr [rip + 0x264659]
  0x18009401f: 48896c2470          mov qword ptr [rsp + 0x70], rbp
  0x180094024: 4829e8              sub rax, rbp
  0x180094027: 4c89f1              mov rcx, r14
  0x18009402a: 4c89ea              mov rdx, r13
  0x18009402d: ffd0                call rax
  0x18009402f: 4889c3              mov rbx, rax
  0x180094032: 48898424d0000000    mov qword ptr [rsp + 0xd0], rax
  0x18009403a: 488db8e7050000      lea rdi, [rax + 0x5e7]
  0x180094041: 4889bc24e0000000    mov qword ptr [rsp + 0xe0], rdi
  0x180094049: 4c0fafe6            imul r12, rsi
  0x18009404d: 488b15fcbe2600      mov rdx, qword ptr [rip + 0x26befc]
  0x180094054: 4c89642478          mov qword ptr [rsp + 0x78], r12
  0x180094059: 4c29e2              sub rdx, r12
  0x18009405c: 4889c1              mov rcx, rax
  0x18009405f: 4d89e8              mov r8, r13
  0x180094062: e8c9de1f00          call 0x180291f30
  0x180094067: 4889bc24d8000000    mov qword ptr [rsp + 0xd8], rdi
  0x18009406f: 488b4c2450          mov rcx, qword ptr [rsp + 0x50]
  0x180094074: 488d5128            lea rdx, [rcx + 0x28]
  0x180094078: 48b89c44757c8e279265  movabs rax, 0x6592278e7c75449c
  0x180094082: 480fafc6            imul rax, rsi
  0x180094086: 49bc3b4af2e5cf08e726  movabs r12, 0x26e708cfe5f24a3b
  0x180094090: 4931c4              xor r12, rax
  0x180094093: 4889542468          mov qword ptr [rsp + 0x68], rdx
```

### Site 6: `0x180096400` (bdll, `..text`)

Behavior: **first insn `mov ecx, 0xee53b703`**

```asm
  0x180096400: b903b753ee          mov ecx, 0xee53b703
```

### Site 7: `0x140157415` (driver, `..text`)

Behavior: ****KUSER_SHARED_DATA read**: KUSER_SHARED_DATA.SystemTime @ 0x140157415; loads kernel-space addresses as immediates (3 movabs)**

```asm
  0x140157415: 49b81400000080f7ffff  movabs r8, 0xfffff78000000014
  0x14015741f: 49b900445f9afeffffff  movabs r9, 0xfffffffe9a5f4400
  0x140157429: 4d0308              add r9, qword ptr [r8]
  0x14015742c: 4d898b78ffffff      mov qword ptr [r11 - 0x88], r9
  0x140157433: 4d8b4b30            mov r9, qword ptr [r11 + 0x30]
  0x140157437: 49899360ffffff      mov qword ptr [r11 - 0xa0], rdx
  0x14015743e: 4c8d9070b00a00      lea r10, [rax + 0xab070]
  0x140157445: 4d899330ffffff      mov qword ptr [r11 - 0xd0], r10
  0x14015744c: 49baa4e6d04a3dc17e86  movabs r10, 0x867ec13d4ad0e6a4
  0x140157456: 4d31ca              xor r10, r9
  0x140157459: 4d891424            mov qword ptr [r12], r10
  0x14015745d: 4989d2              mov r10, rdx
  0x140157460: 49c1ea1f            shr r10, 0x1f
  0x140157464: 4d89542428          mov qword ptr [r12 + 0x28], r10
  0x140157469: 4989742448          mov qword ptr [r12 + 0x48], rsi
  0x14015746e: 4d898c2480000000    mov qword ptr [r12 + 0x80], r9
  0x140157476: 4989bc24e0000000    mov qword ptr [r12 + 0xe0], rdi
  0x14015747e: 4d898424e8000000    mov qword ptr [r12 + 0xe8], r8
  0x140157486: 4989bc2420010000    mov qword ptr [r12 + 0x120], rdi
  0x14015748e: 49898c2448010000    mov qword ptr [r12 + 0x148], rcx
  0x140157496: 81e2ffffff7f        and edx, 0x7fffffff
  0x14015749c: 4989942468010000    mov qword ptr [r12 + 0x168], rdx
  0x1401574a4: 480508784600        add rax, 0x467808
  0x1401574aa: 5d                  pop rbp
  0x1401574ab: ffe0                jmp rax
  0x1401574ad: 55                  push rbp
  0x1401574ae: 4889e5              mov rbp, rsp
  0x1401574b1: 50                  push rax
  0x1401574b2: 498b4c2448          mov rcx, qword ptr [r12 + 0x48]
  0x1401574b7: 498b9424e8000000    mov rdx, qword ptr [r12 + 0xe8]
  0x1401574bf: 4883f923            cmp rcx, 0x23
  0x1401574c3: b8b6d926ac          mov eax, 0xac26d9b6
```

### Site 8: `0x140171b6a` (driver, `..text`)

Behavior: ****KUSER_SHARED_DATA read**: KUSER_SHARED_DATA.SystemTime @ 0x140171b6a; loads kernel-space addresses as immediates (11 movabs)**

```asm
  0x140171b6a: 48b81400000080f7ffff  movabs rax, 0xfffff78000000014
  0x140171b74: 488b00              mov rax, qword ptr [rax]
  0x140171b77: 48b90d63c115e041685b  movabs rcx, 0x5b6841e015c1630d
  0x140171b81: 480fafce            imul rcx, rsi
  0x140171b85: 49b933cd0a45e467a133  movabs r9, 0x33a167e4450acd33
  0x140171b8f: 4931c9              xor r9, rcx
  0x140171b92: 31d2                xor edx, edx
  0x140171b94: 49f7f1              div r9
  0x140171b97: 48bae8d8bb1869a03be0  movabs rdx, 0xe03ba06918bbd8e8
  0x140171ba1: 480fafd6            imul rdx, rsi
  0x140171ba5: 48b99810dc62293b85ac  movabs rcx, 0xac853b2962dc1098
  0x140171baf: 4831d1              xor rcx, rdx
  0x140171bb2: 4801c1              add rcx, rax
  0x140171bb5: 48b86b428654da47233b  movabs rax, 0x3b2347da5486426b
  0x140171bbf: 480fafc6            imul rax, rsi
  0x140171bc3: 488b1526921a00      mov rdx, qword ptr [rip + 0x1a9226]
  0x140171bca: 48f7d8              neg rax
  0x140171bcd: 482b0c02            sub rcx, qword ptr [rdx + rax]
  0x140171bd1: 48b8a23bd306a8937168  movabs rax, 0x687193a806d33ba2
  0x140171bdb: 480fafc6            imul rax, rsi
  0x140171bdf: 48bac1493143a2094c23  movabs rdx, 0x234c09a2433149c1
  0x140171be9: 4831c2              xor rdx, rax
  0x140171bec: 4839d1              cmp rcx, rdx
  0x140171bef: 7e42                jle 0x140171c33
  0x140171bf1: 48b8cf6b002773531b83  movabs rax, 0x831b537327006bcf
  0x140171bfb: 480fafc6            imul rax, rsi
  0x140171bff: 48b9662e3253f3916cb1  movabs rcx, 0xb16c91f353322e66
  0x140171c09: 4931c8              xor r8, rcx
  0x140171c0c: 4931c0              xor r8, rax
  0x140171c0f: 48b898c0ef7b11ccd26a  movabs rax, 0x6ad2cc117befc098
  0x140171c19: 480fafc6            imul rax, rsi
  0x140171c1d: 488b1574491a00      mov rdx, qword ptr [rip + 0x1a4974]
```

### Site 9: `0x1800ff393` (bdll, `..text`)

Behavior: **first insn `add byte ptr [r8 - 0x75], r9b`**

```asm
  0x1800ff393: 4500488b            add byte ptr [r8 - 0x75], r9b
  0x1800ff397: 6c                  insb byte ptr [rdi], dx
  0x1800ff398: 2438                and al, 0x38
  0x1800ff39a: 48be6bc7e8a350fdebee  movabs rsi, 0xeeebfd50a3e8c76b
  0x1800ff3a4: 448b6c2434          mov r13d, dword ptr [rsp + 0x34]
  0x1800ff3a9: e9f7fdffff          jmp 0x1800ff1a5
  0x1800ff3ae: 4157                push r15
  0x1800ff3b0: 4156                push r14
  0x1800ff3b2: 4154                push r12
  0x1800ff3b4: 56                  push rsi
  0x1800ff3b5: 57                  push rdi
  0x1800ff3b6: 55                  push rbp
  0x1800ff3b7: 53                  push rbx
  0x1800ff3b8: 4883ec30            sub rsp, 0x30
  0x1800ff3bc: 4c89cf              mov rdi, r9
  0x1800ff3bf: 4d89c6              mov r14, r8
  0x1800ff3c2: 4889ce              mov rsi, rcx
  0x1800ff3c5: 48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
  0x1800ff3cf: 4c0fafc0            imul r8, rax
  0x1800ff3d3: 4d89c7              mov r15, r8
  0x1800ff3d6: 49c1ef20            shr r15, 0x20
  0x1800ff3da: 4c89c1              mov rcx, r8
  0x1800ff3dd: 48c1e93c            shr rcx, 0x3c
  0x1800ff3e1: 49d3ef              shr r15, cl
  0x1800ff3e4: 4889d3              mov rbx, rdx
  0x1800ff3e7: 4d31c7              xor r15, r8
  0x1800ff3ea: 4c0faff8            imul r15, rax
  0x1800ff3ee: 4d31f7              xor r15, r14
  0x1800ff3f1: 8b2a                mov ebp, dword ptr [rdx]
  0x1800ff3f3: 418b01              mov eax, dword ptr [r9]
  0x1800ff3f6: 0fafc5              imul eax, ebp
  0x1800ff3f9: 85c0                test eax, eax
```

### Site 10: `0x180057014` (bdll, `..text`)

Behavior: **first insn `mov qword ptr [rbp - 0x20], rcx`**

```asm
  0x180057014: 48894de0            mov qword ptr [rbp - 0x20], rcx
  0x180057018: 498b4c2450          mov rcx, qword ptr [r12 + 0x50]
  0x18005701d: 48894db0            mov qword ptr [rbp - 0x50], rcx
  0x180057021: 498b4c2478          mov rcx, qword ptr [r12 + 0x78]
  0x180057026: 48894dd0            mov qword ptr [rbp - 0x30], rcx
  0x18005702a: 498b8c2470010000    mov rcx, qword ptr [r12 + 0x170]
  0x180057032: 48894db8            mov qword ptr [rbp - 0x48], rcx
  0x180057036: 48b9ffd87db674578e9c  movabs rcx, 0x9c8e5774b67dd8ff
  0x180057040: 4c8b65f0            mov r12, qword ptr [rbp - 0x10]
  0x180057044: 4c892431            mov qword ptr [rcx + rsi], r12
  0x180057048: 4931d7              xor r15, rdx
  0x18005704b: 4d0faffb            imul r15, r11
  0x18005704f: 4020df              and dil, bl
  0x180057052: 4d31cf              xor r15, r9
  0x180057055: 48b9ced51950876293df  movabs rcx, 0xdf9362875019d5ce
  0x18005705f: 4531e4              xor r12d, r12d
  0x180057062: 4c31f9              xor rcx, r15
  0x180057065: 48894dd8            mov qword ptr [rbp - 0x28], rcx
  0x180057069: 410f94c4            sete r12b
  0x18005706d: 48badd64475b9cb4bb1d  movabs rdx, 0x1dbbb49c5b4764dd
  0x180057077: 4931d2              xor r10, rdx
  0x18005707a: 4c0fafd2            imul r10, rdx
  0x18005707e: 4c89d1              mov rcx, r10
  0x180057081: 48c1e93c            shr rcx, 0x3c
  0x180057085: 4d89d7              mov r15, r10
  0x180057088: 49c1ef20            shr r15, 0x20
  0x18005708c: 49d3ef              shr r15, cl
  0x18005708f: 400fb6cf            movzx ecx, dil
  0x180057093: 4121cc              and r12d, ecx
  0x180057096: 4d31d7              xor r15, r10
  0x180057099: 4c0faffa            imul r15, rdx
  0x18005709d: 4d31cf              xor r15, r9
```

### Site 11: `0x1800c88b8` (bdll, `..text`)

Behavior: **1 call sites**

```asm
  0x1800c88b8: 3df52dd8f9          cmp eax, 0xf9d82df5
  0x1800c88bd: 734d                jae 0x1800c890c
  0x1800c88bf: 0fafc1              imul eax, ecx
  0x1800c88c2: 48ba708256730d58f667  movabs rdx, 0x67f6580d73568270
  0x1800c88cc: 4c31c2              xor rdx, r8
  0x1800c88cf: 4989f1              mov r9, rsi
  0x1800c88d2: 4589c8              mov r8d, r9d
  0x1800c88d5: 4181e0ff010000      and r8d, 0x1ff
  0x1800c88dc: 49c1e909            shr r9, 9
  0x1800c88e0: 49baf6219d80052933be  movabs r10, 0xbe332905809d21f6
  0x1800c88ea: 4c0fafd0            imul r10, rax
  0x1800c88ee: 488b051b042300      mov rax, qword ptr [rip + 0x23041b]
  0x1800c88f5: 4c29d0              sub rax, r10
  0x1800c88f8: ffd0                call rax
  0x1800c88fa: 4889f0              mov rax, rsi
  0x1800c88fd: 4883c420            add rsp, 0x20
  0x1800c8901: 5e                  pop rsi
  0x1800c8902: c3                  ret 
  0x1800c8903: cc                  int3 
  0x1800c8904: 4883ec28            sub rsp, 0x28
  0x1800c8908: 4889c8              mov rax, rcx
  0x1800c890b: 49b8eb113113bb49d094  movabs r8, 0x94d049bb133111eb
  0x1800c8915: 4989d1              mov r9, rdx
  0x1800c8918: 4d0fafc8            imul r9, r8
  0x1800c891c: 4d89ca              mov r10, r9
  0x1800c891f: 49c1ea20            shr r10, 0x20
  0x1800c8923: 4c89c9              mov rcx, r9
  0x1800c8926: 48c1e93c            shr rcx, 0x3c
  0x1800c892a: 49d3ea              shr r10, cl
  0x1800c892d: 4d31ca              xor r10, r9
  0x1800c8930: 4d0fafd0            imul r10, r8
  0x1800c8934: 4931d2              xor r10, rdx
```

### Site 12: `0x1800c88da` (bdll, `..text`)

Behavior: **1 call sites**

```asm
  0x1800c88da: 0000                add byte ptr [rax], al
  0x1800c88dc: 49c1e909            shr r9, 9
  0x1800c88e0: 49baf6219d80052933be  movabs r10, 0xbe332905809d21f6
  0x1800c88ea: 4c0fafd0            imul r10, rax
  0x1800c88ee: 488b051b042300      mov rax, qword ptr [rip + 0x23041b]
  0x1800c88f5: 4c29d0              sub rax, r10
  0x1800c88f8: ffd0                call rax
  0x1800c88fa: 4889f0              mov rax, rsi
  0x1800c88fd: 4883c420            add rsp, 0x20
  0x1800c8901: 5e                  pop rsi
  0x1800c8902: c3                  ret 
  0x1800c8903: cc                  int3 
  0x1800c8904: 4883ec28            sub rsp, 0x28
  0x1800c8908: 4889c8              mov rax, rcx
  0x1800c890b: 49b8eb113113bb49d094  movabs r8, 0x94d049bb133111eb
  0x1800c8915: 4989d1              mov r9, rdx
  0x1800c8918: 4d0fafc8            imul r9, r8
  0x1800c891c: 4d89ca              mov r10, r9
  0x1800c891f: 49c1ea20            shr r10, 0x20
  0x1800c8923: 4c89c9              mov rcx, r9
  0x1800c8926: 48c1e93c            shr rcx, 0x3c
  0x1800c892a: 49d3ea              shr r10, cl
  0x1800c892d: 4d31ca              xor r10, r9
  0x1800c8930: 4d0fafd0            imul r10, r8
  0x1800c8934: 4931d2              xor r10, rdx
  0x1800c8937: 49b8947d6e04785a16cc  movabs r8, 0xcc165a78046e7d94
  0x1800c8941: 4d0fafc2            imul r8, r10
  0x1800c8945: 48b95ed6cb5d5dae9067  movabs rcx, 0x6790ae5d5dcbd65e
  0x1800c894f: 4831d1              xor rcx, rdx
  0x1800c8952: 4c31c1              xor rcx, r8
  0x1800c8955: 48ba82166678e7a2c314  movabs rdx, 0x14c3a2e778661682
  0x1800c895f: 490fafd2            imul rdx, r10
```

### Site 13: `0x1800deb09` (bdll, `..text`)

Behavior: **first insn `xor r11, rdi`**

```asm
  0x1800deb09: 4931fb              xor r11, rdi
  0x1800deb0c: 48b9d02fc1a8ceb35bc2  movabs rcx, 0xc25bb3cea8c12fd0
  0x1800deb16: 31ff                xor edi, edi
  0x1800deb18: 4939cb              cmp r11, rcx
  0x1800deb1b: 48b95641ce1363d5ceb8  movabs rcx, 0xb8ced56313ce4156
  0x1800deb25: 4c8b2c11            mov r13, qword ptr [rcx + rdx]
  0x1800deb29: 400f94c7            sete dil
  0x1800deb2d: 4989fb              mov r11, rdi
  0x1800deb30: 48ba11718c4c74ed72da  movabs rdx, 0xda72ed744c8c7111
  0x1800deb3a: 4d89f2              mov r10, r14
  0x1800deb3d: 4d89f1              mov r9, r14
  0x1800deb40: 4931d1              xor r9, rdx
  0x1800deb43: 4c0fafca            imul r9, rdx
  0x1800deb47: 4c89c9              mov rcx, r9
  0x1800deb4a: 48c1e93c            shr rcx, 0x3c
  0x1800deb4e: 4c89cf              mov rdi, r9
  0x1800deb51: 48c1ef20            shr rdi, 0x20
  0x1800deb55: 48d3ef              shr rdi, cl
  0x1800deb58: 4521c3              and r11d, r8d
  0x1800deb5b: 4c89db              mov rbx, r11
  0x1800deb5e: 4c899d70ffffff      mov qword ptr [rbp - 0x90], r11
  0x1800deb65: 4c31cf              xor rdi, r9
  0x1800deb68: 480faffa            imul rdi, rdx
  0x1800deb6c: 49b8b1ab3b2a576a46e3  movabs r8, 0xe3466a572a3babb1
  0x1800deb76: 4d89f1              mov r9, r14
  0x1800deb79: 4d31c1              xor r9, r8
  0x1800deb7c: 4d0fafc8            imul r9, r8
  0x1800deb80: 4c89c9              mov rcx, r9
  0x1800deb83: 48c1e93c            shr rcx, 0x3c
  0x1800deb87: 4c89ca              mov rdx, r9
  0x1800deb8a: 48c1ea20            shr rdx, 0x20
  0x1800deb8e: 48d3ea              shr rdx, cl
```

### Site 14: `0x1800deb60` (bdll, `..text`)

Behavior: **first insn `popfq `**

```asm
  0x1800deb60: 9d                  popfq 
  0x1800deb61: 70ff                jo 0x1800deb62
```

### Site 15: `0x1800dec55` (bdll, `..text`)

Behavior: **first insn `mov cs, esi`**

```asm
  0x1800dec55: 8ece                mov cs, esi
  0x1800dec57: 4d89d3              mov r11, r10
  0x1800dec5a: 4931fb              xor r11, rdi
  0x1800dec5d: 4c0fafdf            imul r11, rdi
  0x1800dec61: 4c89d9              mov rcx, r11
  0x1800dec64: 48c1e93c            shr rcx, 0x3c
  0x1800dec68: 4d89d9              mov r9, r11
  0x1800dec6b: 49c1e920            shr r9, 0x20
  0x1800dec6f: 49d3e9              shr r9, cl
  0x1800dec72: 0fb6cb              movzx ecx, bl
  0x1800dec75: 4121ce              and r14d, ecx
  0x1800dec78: 4c897590            mov qword ptr [rbp - 0x70], r14
  0x1800dec7c: 4d31d9              xor r9, r11
  0x1800dec7f: 4c0fafcf            imul r9, rdi
  0x1800dec83: 4931d1              xor r9, rdx
  0x1800dec86: 4901f0              add r8, rsi
  0x1800dec89: 4d29c1              sub r9, r8
  0x1800dec8c: 48be8d45743773776dd5  movabs rsi, 0xd56d77733774458d
  0x1800dec96: 4d89eb              mov r11, r13
  0x1800dec99: 4931f3              xor r11, rsi
  0x1800dec9c: 4c0fafde            imul r11, rsi
  0x1800deca0: 4c89d9              mov rcx, r11
  0x1800deca3: 48c1e93c            shr rcx, 0x3c
  0x1800deca7: 4c89da              mov rdx, r11
  0x1800decaa: 48c1ea20            shr rdx, 0x20
  0x1800decae: 48d3ea              shr rdx, cl
  0x1800decb1: 49bc5f364b32378fcd18  movabs r12, 0x18cd8f37324b365f
  0x1800decbb: 4d01cc              add r12, r9
  0x1800decbe: 4c31da              xor rdx, r11
  0x1800decc1: 480fafd6            imul rdx, rsi
  0x1800decc5: 48bea9c4649d9d4862d9  movabs rsi, 0xd962489d9d64c4a9
  0x1800deccf: 4d89e9              mov r9, r13
```

### Site 16: `0x1400c5bdf` (driver, `..text`)

Behavior: **first insn `mov qword ptr [r12], r9`**

```asm
  0x1400c5bdf: 4d890c24            mov qword ptr [r12], r9
  0x1400c5be3: 440a5dfe            or r11b, byte ptr [rbp - 2]
  0x1400c5be7: 4408f3              or bl, r14b
  0x1400c5bea: 4408db              or bl, r11b
  0x1400c5bed: 488b55e8            mov rdx, qword ptr [rbp - 0x18]
  0x1400c5bf1: 4883c298            add rdx, -0x68
  0x1400c5bf5: 84db                test bl, bl
  0x1400c5bf7: 4c0f4545e0          cmovne r8, qword ptr [rbp - 0x20]
  0x1400c5bfc: 4d89442428          mov qword ptr [r12 + 0x28], r8
  0x1400c5c01: 4d89bc2480000000    mov qword ptr [r12 + 0x80], r15
  0x1400c5c09: 49899424a0000000    mov qword ptr [r12 + 0xa0], rdx
  0x1400c5c11: 49898424e8000000    mov qword ptr [r12 + 0xe8], rax
  0x1400c5c19: 488b45c8            mov rax, qword ptr [rbp - 0x38]
  0x1400c5c1d: 4989842448010000    mov qword ptr [r12 + 0x148], rax
  0x1400c5c25: 488b55d8            mov rdx, qword ptr [rbp - 0x28]
  0x1400c5c29: 488d4201            lea rax, [rdx + 1]
  0x1400c5c2d: 480f45c2            cmovne rax, rdx
  0x1400c5c31: 488b55f0            mov rdx, qword ptr [rbp - 0x10]
  0x1400c5c35: 4989942450010000    mov qword ptr [r12 + 0x150], rdx
  0x1400c5c3d: 4989842468010000    mov qword ptr [r12 + 0x168], rax
  0x1400c5c45: 48034db8            add rcx, qword ptr [rbp - 0x48]
  0x1400c5c49: 4883c450            add rsp, 0x50
  0x1400c5c4d: 5d                  pop rbp
  0x1400c5c4e: ffe1                jmp rcx
  0x1400c5c50: 55                  push rbp
  0x1400c5c51: 4889e5              mov rbp, rsp
  0x1400c5c54: 4883ec28            sub rsp, 0x28
  0x1400c5c58: 498b8c24a0000000    mov rcx, qword ptr [r12 + 0xa0]
  0x1400c5c60: 48894de0            mov qword ptr [rbp - 0x20], rcx
  0x1400c5c64: 4d8bac24b8000000    mov r13, qword ptr [r12 + 0xb8]
  0x1400c5c6c: 498b842468010000    mov rax, qword ptr [r12 + 0x168]
  0x1400c5c74: 488945e8            mov qword ptr [rbp - 0x18], rax
```

### Site 17: `0x1400c5fd4` (driver, `..text`)

Behavior: **first insn `scasd eax, dword ptr [rdi]`**

```asm
  0x1400c5fd4: af                  scasd eax, dword ptr [rdi]
  0x1400c5fd5: fc                  cld 
  0x1400c5fd6: 488b0563402500      mov rax, qword ptr [rip + 0x254063]
  0x1400c5fdd: 48897c2428          mov qword ptr [rsp + 0x28], rdi
  0x1400c5fe2: 4829f8              sub rax, rdi
  0x1400c5fe5: 4889442468          mov qword ptr [rsp + 0x68], rax
  0x1400c5fea: 4889742460          mov qword ptr [rsp + 0x60], rsi
  0x1400c5fef: 4569fcbf7f038d      imul r15d, r12d, 0x8d037fbf
  0x1400c5ff6: 4181f74a7dfd6f      xor r15d, 0x6ffd7d4a
  0x1400c5ffd: 4169d4c85ca970      imul edx, r12d, 0x70a95cc8
  0x1400c6004: 81f28749b213        xor edx, 0x13b24987
  0x1400c600a: 4569c47cce485e      imul r8d, r12d, 0x5e48ce7c
  0x1400c6011: 4181f049b562a8      xor r8d, 0xa862b549
  0x1400c6018: 4569cc5b8c63af      imul r9d, r12d, 0xaf638c5b
  0x1400c601f: 4181f19d6eae5f      xor r9d, 0x5fae6e9d
  0x1400c6026: 4169c4c095c940      imul eax, r12d, 0x40c995c0
  0x1400c602d: 3508f442c5          xor eax, 0xc542f408
  0x1400c6032: 4169dc658fccbe      imul ebx, r12d, 0xbecc8f65
  0x1400c6039: 81f3705af010        xor ebx, 0x10f05a70
  0x1400c603f: 4569d4fe0c8bfd      imul r10d, r12d, 0xfd8b0cfe
  0x1400c6046: 4181f2b84e6fd2      xor r10d, 0xd26f4eb8
  0x1400c604d: 4169fcaaebf25f      imul edi, r12d, 0x5ff2ebaa
  0x1400c6054: 81f7e0246ba6        xor edi, 0xa66b24e0
  0x1400c605a: 48b972b17e787846f57a  movabs rcx, 0x7af54678787eb172
  0x1400c6064: 490fafcc            imul rcx, r12
  0x1400c6068: 49bb619e3e573e5fe29f  movabs r11, 0x9fe25f3e573e9e61
  0x1400c6072: 4931cb              xor r11, rcx
  0x1400c6075: 48be5b31ad322583d5b7  movabs rsi, 0xb7d5832532ad315b
  0x1400c607f: 4c89642440          mov qword ptr [rsp + 0x40], r12
  0x1400c6084: 490faff4            imul rsi, r12
  0x1400c6088: 4589fc              mov r12d, r15d
  0x1400c608b: 89d1                mov ecx, edx
```

### Site 18: `0x1809d1896` (bdll, `.`)

Behavior: **first insn `cmp edi, ecx`**

```asm
  0x1809d1896: 39cf                cmp edi, ecx
  0x1809d1898: b900000000          mov ecx, 0
  0x1809d189d: 0f94c1              sete cl
  0x1809d18a0: 0fb6c0              movzx eax, al
  0x1809d18a3: 21c1                and ecx, eax
  0x1809d18a5: 4989c8              mov r8, rcx
  0x1809d18a8: 4d09ea              or r10, r13
  0x1809d18ab: 8a4de8              mov cl, byte ptr [rbp - 0x18]
  0x1809d18ae: 408ab5f8feffff      mov sil, byte ptr [rbp - 0x108]
  0x1809d18b5: 4008f1              or cl, sil
  0x1809d18b8: 888da0feffff        mov byte ptr [rbp - 0x160], cl
  0x1809d18be: 488b85f0feffff      mov rax, qword ptr [rbp - 0x110]
  0x1809d18c5: 4c89a528feffff      mov qword ptr [rbp - 0x1d8], r12
  0x1809d18cc: 4c09e0              or rax, r12
  0x1809d18cf: 4889c2              mov rdx, rax
  0x1809d18d2: 48898560feffff      mov qword ptr [rbp - 0x1a0], rax
  0x1809d18d9: 4909da              or r10, rbx
  0x1809d18dc: 0f95c0              setne al
  0x1809d18df: 4008f0              or al, sil
  0x1809d18e2: 20c8                and al, cl
  0x1809d18e4: 0fb6c8              movzx ecx, al
  0x1809d18e7: 4c09e1              or rcx, r12
  0x1809d18ea: 4c09c1              or rcx, r8
  0x1809d18ed: 4c898558feffff      mov qword ptr [rbp - 0x1a8], r8
  0x1809d18f4: 48b8e0ea7bfb5a235f01  movabs rax, 0x15f235afb7beae0
  0x1809d18fe: 480fafc1            imul rax, rcx
  0x1809d1902: 48898de0fdffff      mov qword ptr [rbp - 0x220], rcx
  0x1809d1909: 48be21158404a5dca0fe  movabs rsi, 0xfea0dca504841521
  0x1809d1913: 4801c6              add rsi, rax
  0x1809d1916: 4989f3              mov r11, rsi
  0x1809d1919: 48b8ee53716c43a40fd8  movabs rax, 0xd80fa4436c7153ee
  0x1809d1923: 480fafc1            imul rax, rcx
```

### Site 19: `0x1809d17c6` (bdll, `.`)

Behavior: **first insn `fisttp word ptr [rax - 0x48]`**

```asm
  0x1809d17c6: df48b8              fisttp word ptr [rax - 0x48]
  0x1809d17c9: 4f2e5b              pop rbx
  0x1809d17cc: d7                  xlatb 
  0x1809d17cd: d2c8                ror al, cl
  0x1809d17cf: ed                  in eax, dx
  0x1809d17d0: 444c89c2            mov rdx, r8
  0x1809d17d4: 4831c2              xor rdx, rax
  0x1809d17d7: 480fafd0            imul rdx, rax
  0x1809d17db: 4889d1              mov rcx, rdx
  0x1809d17de: 48c1e93c            shr rcx, 0x3c
  0x1809d17e2: 4989d3              mov r11, rdx
  0x1809d17e5: 49c1eb20            shr r11, 0x20
  0x1809d17e9: 49d3eb              shr r11, cl
  0x1809d17ec: 4931d3              xor r11, rdx
  0x1809d17ef: 4c0fafd8            imul r11, rax
  0x1809d17f3: 4d31fb              xor r11, r15
  0x1809d17f6: 4c89f8              mov rax, r15
  0x1809d17f9: 48be1789cbc8c4cc6654  movabs rsi, 0x5466ccc4c8cb8917
  0x1809d1803: 4c89c2              mov rdx, r8
  0x1809d1806: 4c8985b0feffff      mov qword ptr [rbp - 0x150], r8
  0x1809d180d: 4831f2              xor rdx, rsi
  0x1809d1810: 480fafd6            imul rdx, rsi
  0x1809d1814: 4889d1              mov rcx, rdx
  0x1809d1817: 48c1e93c            shr rcx, 0x3c
  0x1809d181b: 4989d7              mov r15, rdx
  0x1809d181e: 49c1ef20            shr r15, 0x20
  0x1809d1822: 49d3ef              shr r15, cl
  0x1809d1825: 48b994469aded147a57a  movabs rcx, 0x7aa547d1de9a4694
  0x1809d182f: 4c31d9              xor rcx, r11
  0x1809d1832: 4931d7              xor r15, rdx
  0x1809d1835: 4c0faffe            imul r15, rsi
  0x1809d1839: 4931c7              xor r15, rax
```

### Site 20: `0x1809d1801` (bdll, `.`)

Behavior: **first insn `push sp`**

```asm
  0x1809d1801: 6654                push sp
  0x1809d1803: 4c89c2              mov rdx, r8
  0x1809d1806: 4c8985b0feffff      mov qword ptr [rbp - 0x150], r8
  0x1809d180d: 4831f2              xor rdx, rsi
  0x1809d1810: 480fafd6            imul rdx, rsi
  0x1809d1814: 4889d1              mov rcx, rdx
  0x1809d1817: 48c1e93c            shr rcx, 0x3c
  0x1809d181b: 4989d7              mov r15, rdx
  0x1809d181e: 49c1ef20            shr r15, 0x20
  0x1809d1822: 49d3ef              shr r15, cl
  0x1809d1825: 48b994469aded147a57a  movabs rcx, 0x7aa547d1de9a4694
  0x1809d182f: 4c31d9              xor rcx, r11
  0x1809d1832: 4931d7              xor r15, rdx
  0x1809d1835: 4c0faffe            imul r15, rsi
  0x1809d1839: 4931c7              xor r15, rax
  0x1809d183c: 4889c6              mov rsi, rax
  0x1809d183f: 48898588feffff      mov qword ptr [rbp - 0x178], rax
  0x1809d1846: 48b85b1168b4c8341613  movabs rax, 0x131634c8b468115b
  0x1809d1850: 4c31f8              xor rax, r15
  0x1809d1853: 4809c8              or rax, rcx
  0x1809d1856: 0f94c0              sete al
  0x1809d1859: 48ba5d626396cc4edd91  movabs rdx, 0x91dd4ecc9663625d
  0x1809d1863: 4d89c3              mov r11, r8
  0x1809d1866: 4931d3              xor r11, rdx
  0x1809d1869: 4c0fafda            imul r11, rdx
  0x1809d186d: 4c89d9              mov rcx, r11
  0x1809d1870: 48c1e93c            shr rcx, 0x3c
  0x1809d1874: 4d89df              mov r15, r11
  0x1809d1877: 49c1ef20            shr r15, 0x20
  0x1809d187b: 49d3ef              shr r15, cl
  0x1809d187e: 4d31df              xor r15, r11
  0x1809d1881: 4c0faffa            imul r15, rdx
```

### Site 21: `0x1809d181b` (bdll, `.`)

Behavior: **first insn `mov r15, rdx`**

```asm
  0x1809d181b: 4989d7              mov r15, rdx
  0x1809d181e: 49c1ef20            shr r15, 0x20
  0x1809d1822: 49d3ef              shr r15, cl
  0x1809d1825: 48b994469aded147a57a  movabs rcx, 0x7aa547d1de9a4694
  0x1809d182f: 4c31d9              xor rcx, r11
  0x1809d1832: 4931d7              xor r15, rdx
  0x1809d1835: 4c0faffe            imul r15, rsi
  0x1809d1839: 4931c7              xor r15, rax
  0x1809d183c: 4889c6              mov rsi, rax
  0x1809d183f: 48898588feffff      mov qword ptr [rbp - 0x178], rax
  0x1809d1846: 48b85b1168b4c8341613  movabs rax, 0x131634c8b468115b
  0x1809d1850: 4c31f8              xor rax, r15
  0x1809d1853: 4809c8              or rax, rcx
  0x1809d1856: 0f94c0              sete al
  0x1809d1859: 48ba5d626396cc4edd91  movabs rdx, 0x91dd4ecc9663625d
  0x1809d1863: 4d89c3              mov r11, r8
  0x1809d1866: 4931d3              xor r11, rdx
  0x1809d1869: 4c0fafda            imul r11, rdx
  0x1809d186d: 4c89d9              mov rcx, r11
  0x1809d1870: 48c1e93c            shr rcx, 0x3c
  0x1809d1874: 4d89df              mov r15, r11
  0x1809d1877: 49c1ef20            shr r15, 0x20
  0x1809d187b: 49d3ef              shr r15, cl
  0x1809d187e: 4d31df              xor r15, r11
  0x1809d1881: 4c0faffa            imul r15, rdx
  0x1809d1885: 4420c8              and al, r9b
  0x1809d1888: 4931f7              xor r15, rsi
  0x1809d188b: 48b9622e4b768c957c15  movabs rcx, 0x157c958c764b2e62
  0x1809d1895: 4939cf              cmp r15, rcx
  0x1809d1898: b900000000          mov ecx, 0
  0x1809d189d: 0f94c1              sete cl
  0x1809d18a0: 0fb6c0              movzx eax, al
```

### Site 22: `0x1809d1835` (bdll, `.`)

Behavior: **first insn `imul r15, rsi`**

```asm
  0x1809d1835: 4c0faffe            imul r15, rsi
  0x1809d1839: 4931c7              xor r15, rax
  0x1809d183c: 4889c6              mov rsi, rax
  0x1809d183f: 48898588feffff      mov qword ptr [rbp - 0x178], rax
  0x1809d1846: 48b85b1168b4c8341613  movabs rax, 0x131634c8b468115b
  0x1809d1850: 4c31f8              xor rax, r15
  0x1809d1853: 4809c8              or rax, rcx
  0x1809d1856: 0f94c0              sete al
  0x1809d1859: 48ba5d626396cc4edd91  movabs rdx, 0x91dd4ecc9663625d
  0x1809d1863: 4d89c3              mov r11, r8
  0x1809d1866: 4931d3              xor r11, rdx
  0x1809d1869: 4c0fafda            imul r11, rdx
  0x1809d186d: 4c89d9              mov rcx, r11
  0x1809d1870: 48c1e93c            shr rcx, 0x3c
  0x1809d1874: 4d89df              mov r15, r11
  0x1809d1877: 49c1ef20            shr r15, 0x20
  0x1809d187b: 49d3ef              shr r15, cl
  0x1809d187e: 4d31df              xor r15, r11
  0x1809d1881: 4c0faffa            imul r15, rdx
  0x1809d1885: 4420c8              and al, r9b
  0x1809d1888: 4931f7              xor r15, rsi
  0x1809d188b: 48b9622e4b768c957c15  movabs rcx, 0x157c958c764b2e62
  0x1809d1895: 4939cf              cmp r15, rcx
  0x1809d1898: b900000000          mov ecx, 0
  0x1809d189d: 0f94c1              sete cl
  0x1809d18a0: 0fb6c0              movzx eax, al
  0x1809d18a3: 21c1                and ecx, eax
  0x1809d18a5: 4989c8              mov r8, rcx
  0x1809d18a8: 4d09ea              or r10, r13
  0x1809d18ab: 8a4de8              mov cl, byte ptr [rbp - 0x18]
  0x1809d18ae: 408ab5f8feffff      mov sil, byte ptr [rbp - 0x108]
  0x1809d18b5: 4008f1              or cl, sil
```

### Site 23: `0x1809d1881` (bdll, `.`)

Behavior: **first insn `imul r15, rdx`**

```asm
  0x1809d1881: 4c0faffa            imul r15, rdx
  0x1809d1885: 4420c8              and al, r9b
  0x1809d1888: 4931f7              xor r15, rsi
  0x1809d188b: 48b9622e4b768c957c15  movabs rcx, 0x157c958c764b2e62
  0x1809d1895: 4939cf              cmp r15, rcx
  0x1809d1898: b900000000          mov ecx, 0
  0x1809d189d: 0f94c1              sete cl
  0x1809d18a0: 0fb6c0              movzx eax, al
  0x1809d18a3: 21c1                and ecx, eax
  0x1809d18a5: 4989c8              mov r8, rcx
  0x1809d18a8: 4d09ea              or r10, r13
  0x1809d18ab: 8a4de8              mov cl, byte ptr [rbp - 0x18]
  0x1809d18ae: 408ab5f8feffff      mov sil, byte ptr [rbp - 0x108]
  0x1809d18b5: 4008f1              or cl, sil
  0x1809d18b8: 888da0feffff        mov byte ptr [rbp - 0x160], cl
  0x1809d18be: 488b85f0feffff      mov rax, qword ptr [rbp - 0x110]
  0x1809d18c5: 4c89a528feffff      mov qword ptr [rbp - 0x1d8], r12
  0x1809d18cc: 4c09e0              or rax, r12
  0x1809d18cf: 4889c2              mov rdx, rax
  0x1809d18d2: 48898560feffff      mov qword ptr [rbp - 0x1a0], rax
  0x1809d18d9: 4909da              or r10, rbx
  0x1809d18dc: 0f95c0              setne al
  0x1809d18df: 4008f0              or al, sil
  0x1809d18e2: 20c8                and al, cl
  0x1809d18e4: 0fb6c8              movzx ecx, al
  0x1809d18e7: 4c09e1              or rcx, r12
  0x1809d18ea: 4c09c1              or rcx, r8
  0x1809d18ed: 4c898558feffff      mov qword ptr [rbp - 0x1a8], r8
  0x1809d18f4: 48b8e0ea7bfb5a235f01  movabs rax, 0x15f235afb7beae0
  0x1809d18fe: 480fafc1            imul rax, rcx
  0x1809d1902: 48898de0fdffff      mov qword ptr [rbp - 0x220], rcx
  0x1809d1909: 48be21158404a5dca0fe  movabs rsi, 0xfea0dca504841521
```

### Site 24: `0x180664149` (bdll, `.`)

Behavior: **first insn `xor r15, r13`**

```asm
  0x180664149: 4d31ef              xor r15, r13
  0x18066414c: 4d0faffd            imul r15, r13
  0x180664150: 4c89f9              mov rcx, r15
  0x180664153: 48c1e93c            shr rcx, 0x3c
  0x180664157: 4c89fa              mov rdx, r15
  0x18066415a: 48c1ea20            shr rdx, 0x20
  0x18066415e: 48d3ea              shr rdx, cl
  0x180664161: 4c31e7              xor rdi, r12
  0x180664164: 480faffe            imul rdi, rsi
  0x180664168: 4c31fa              xor rdx, r15
  0x18066416b: 490fafd5            imul rdx, r13
  0x18066416f: 4831d7              xor rdi, rdx
  0x180664172: 48bec2741b2f8ff10aec  movabs rsi, 0xec0af18f2f1b74c2
  0x18066417c: 4831fe              xor rsi, rdi
  0x18066417f: 4c89f7              mov rdi, r14
  0x180664182: 49bf8f35468b96562417  movabs r15, 0x172456968b46358f
  0x18066418c: 4c31ff              xor rdi, r15
  0x18066418f: 490fafff            imul rdi, r15
  0x180664193: 4889f9              mov rcx, rdi
  0x180664196: 48c1e93c            shr rcx, 0x3c
  0x18066419a: 4989fc              mov r12, rdi
  0x18066419d: 49c1ec20            shr r12, 0x20
  0x1806641a1: 49d3ec              shr r12, cl
  0x1806641a4: 4931fc              xor r12, rdi
  0x1806641a7: 4d0fafe7            imul r12, r15
  0x1806641ab: 4931d4              xor r12, rdx
  0x1806641ae: 48bf766f9576b7ac8bb8  movabs rdi, 0xb88bacb776956f76
  0x1806641b8: 4c31e7              xor rdi, r12
  0x1806641bb: 4d89f7              mov r15, r14
  0x1806641be: 49bc594e144717273bd3  movabs r12, 0xd33b271747144e59
  0x1806641c8: 4d31e7              xor r15, r12
  0x1806641cb: 4d0faffc            imul r15, r12
```

### Site 25: `0x180664eb6` (bdll, `.`)

Behavior: **loads kernel-space addresses as immediates (2 movabs)**

```asm
  0x180664eb6: 4020f1              and cl, sil
  0x180664eb9: 4130c9              xor r9b, cl
  0x180664ebc: 4120d9              and r9b, bl
  0x180664ebf: 4130c9              xor r9b, cl
  0x180664ec2: 410fb6c9            movzx ecx, r9b
  0x180664ec6: 480fafd1            imul rdx, rcx
  0x180664eca: 4989ce              mov r14, rcx
  0x180664ecd: 48894da8            mov qword ptr [rbp - 0x58], rcx
  0x180664ed1: 4801c2              add rdx, rax
  0x180664ed4: 480faf55f0          imul rdx, qword ptr [rbp - 0x10]
  0x180664ed9: 488d5d80            lea rbx, [rbp - 0x80]
  0x180664edd: 4c8b1c1a            mov r11, qword ptr [rdx + rbx]
  0x180664ee1: 498d423a            lea rax, [r10 + 0x3a]
  0x180664ee5: 49bfffffffffff030000  movabs r15, 0x3ffffffffff
  0x180664eef: 4c21f8              and rax, r15
  0x180664ef2: 483b45d8            cmp rax, qword ptr [rbp - 0x28]
  0x180664ef6: 4c8b55c8            mov r10, qword ptr [rbp - 0x38]
  0x180664efa: 4183d200            adc r10d, 0
  0x180664efe: 49c1e22a            shl r10, 0x2a
  0x180664f02: 48be75541acd48572a57  movabs rsi, 0x572a5748cd1a5475
  0x180664f0c: 4c89df              mov rdi, r11
  0x180664f0f: 4831f7              xor rdi, rsi
  0x180664f12: 480faffe            imul rdi, rsi
  0x180664f16: 4889f9              mov rcx, rdi
  0x180664f19: 48c1e93c            shr rcx, 0x3c
  0x180664f1d: 4889fa              mov rdx, rdi
  0x180664f20: 48c1ea20            shr rdx, 0x20
  0x180664f24: 48d3ea              shr rdx, cl
  0x180664f27: 4909c2              or r10, rax
  0x180664f2a: 4831fa              xor rdx, rdi
  0x180664f2d: 480fafd6            imul rdx, rsi
  0x180664f31: 48b8758eb45ca79be68c  movabs rax, 0x8ce69ba75cb48e75
```

### Site 26: `0x140045572` (driver, `..text`)

Behavior: **first insn `mov word ptr [rax + rax*8], fs`**

```asm
  0x140045572: 8c24c0              mov word ptr [rax + rax*8], fs
  0x140045575: 0000                add byte ptr [rax], al
  0x140045577: 0048b8              add byte ptr [rax - 0x48], cl
  0x14004557a: 8913                mov dword ptr [rbx], edx
  0x14004557c: f39d                popfq 
```

### Site 27: `0x180001000` (bdll, `..text`)

Behavior: **1 call sites**

```asm
  0x180001000: 4156                push r14
  0x180001002: 56                  push rsi
  0x180001003: 57                  push rdi
  0x180001004: 53                  push rbx
  0x180001005: 4883ec28            sub rsp, 0x28
  0x180001009: 4c89c7              mov rdi, r8
  0x18000100c: 89d3                mov ebx, edx
  0x18000100e: 4889ce              mov rsi, rcx
  0x180001011: 48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
  0x18000101b: 4c89c2              mov rdx, r8
  0x18000101e: 480fafd0            imul rdx, rax
  0x180001022: 4989d6              mov r14, rdx
  0x180001025: 49c1ee20            shr r14, 0x20
  0x180001029: 4889d1              mov rcx, rdx
  0x18000102c: 48c1e93c            shr rcx, 0x3c
  0x180001030: 49d3ee              shr r14, cl
  0x180001033: 4931d6              xor r14, rdx
  0x180001036: 4c0faff0            imul r14, rax
  0x18000103a: 4d31c6              xor r14, r8
  0x18000103d: 48b85b3f75b9b31c77e4  movabs rax, 0xe4771cb3b9753f5b
  0x180001047: 490fafc6            imul rax, r14
  0x18000104b: 48b92a07b0cf0b078a54  movabs rcx, 0x548a070bcfb0072a
  0x180001055: 4c31c1              xor rcx, r8
  0x180001058: 4831c1              xor rcx, rax
  0x18000105b: 48b86e3478a3f217f582  movabs rax, 0x82f517f2a378346e
  0x180001065: 490fafc6            imul rax, r14
  0x180001069: 4c8b05a04c2f00      mov r8, qword ptr [rip + 0x2f4ca0]
  0x180001070: 4929c0              sub r8, rax
  0x180001073: 4889f2              mov rdx, rsi
  0x180001076: 41ffd0              call r8
  0x180001079: 85db                test ebx, ebx
  0x18000107b: 7468                je 0x1800010e5
```

### Site 28: `0x180390000` (bdll, `.`)

Behavior: **first insn `jmp 0x18001ff59`**

```asm
  0x180390000: e954ffc8ff          jmp 0x18001ff59
  0x180390005: 498bac2498010000    mov rbp, qword ptr [r12 + 0x198]
  0x18039000d: 498b842470010000    mov rax, qword ptr [r12 + 0x170]
  0x180390015: f3480f2ac0          cvtsi2ss xmm0, rax
  0x18039001a: 410f11842498010000  movups xmmword ptr [r12 + 0x198], xmm0
  0x180390023: ffe5                jmp rbp
  0x180390025: e9ea98c7ff          jmp 0x180009914
  0x18039002a: e92399c7ff          jmp 0x180009952
  0x18039002f: e9c299c7ff          jmp 0x1800099f6
  0x180390034: e9fb99c7ff          jmp 0x180009a34
  0x180390039: 488b7c2410          mov rdi, qword ptr [rsp + 0x10]
  0x18039003e: 0f10542420          movups xmm2, xmmword ptr [rsp + 0x20]
  0x180390043: 0f105c2430          movups xmm3, xmmword ptr [rsp + 0x30]
  0x180390048: 4c8b442440          mov r8, qword ptr [rsp + 0x40]
  0x18039004d: 440f105c2448        movups xmm11, xmmword ptr [rsp + 0x48]
  0x180390053: 440f10442460        movups xmm8, xmmword ptr [rsp + 0x60]
  0x180390059: 0f107c2470          movups xmm7, xmmword ptr [rsp + 0x70]
  0x18039005e: 488b8c2480000000    mov rcx, qword ptr [rsp + 0x80]
  0x180390066: 488b942488000000    mov rdx, qword ptr [rsp + 0x88]
  0x18039006e: 4c8b9c2490000000    mov r11, qword ptr [rsp + 0x90]
  0x180390076: 440f10942498000000  movups xmm10, xmmword ptr [rsp + 0x98]
  0x18039007f: 4c8bbc24a8000000    mov r15, qword ptr [rsp + 0xa8]
  0x180390087: 440f10ac24b0000000  movups xmm13, xmmword ptr [rsp + 0xb0]
  0x180390090: 4c8bb424c0000000    mov r14, qword ptr [rsp + 0xc0]
  0x180390098: 4c8b8c24d0000000    mov r9, qword ptr [rsp + 0xd0]
  0x1803900a0: 440f10b424d8000000  movups xmm14, xmmword ptr [rsp + 0xd8]
  0x1803900a9: 0f10a424e8000000    movups xmm4, xmmword ptr [rsp + 0xe8]
  0x1803900b1: 488b9c24f8000000    mov rbx, qword ptr [rsp + 0xf8]
  0x1803900b9: 4c8ba42400010000    mov r12, qword ptr [rsp + 0x100]
  0x1803900c1: 440f10bc2408010000  movups xmm15, xmmword ptr [rsp + 0x108]
  0x1803900ca: 0f10ac2418010000    movups xmm5, xmmword ptr [rsp + 0x118]
  0x1803900d2: 488bb42428010000    mov rsi, qword ptr [rsp + 0x128]
```

### Site 29: `0x18178e000` (eossdk, `..text`)

Behavior: **2 call sites**

```asm
  0x18178e000: 1a488b              sbb cl, byte ptr [rax - 0x75]
  0x18178e003: 83200c              and dword ptr [rax], 0xc
  0x18178e006: 0000                add byte ptr [rax], al
  0x18178e008: 488d8b300c0000      lea rcx, [rbx + 0xc30]
  0x18178e00f: 4885c0              test rax, rax
  0x18178e012: 480f45c8            cmovne rcx, rax
  0x18178e016: 488b01              mov rax, qword ptr [rcx]
  0x18178e019: ff10                call qword ptr [rax]
  0x18178e01b: 8b83500c0000        mov eax, dword ptr [rbx + 0xc50]
  0x18178e021: 488d97700c0000      lea rdx, [rdi + 0xc70]
  0x18178e028: 8987500c0000        mov dword ptr [rdi + 0xc50], eax
  0x18178e02e: 488b83600c0000      mov rax, qword ptr [rbx + 0xc60]
  0x18178e035: 488987600c0000      mov qword ptr [rdi + 0xc60], rax
  0x18178e03c: 488932              mov qword ptr [rdx], rsi
  0x18178e03f: 4885c0              test rax, rax
  0x18178e042: 741a                je 0x18178e05e
  0x18178e044: 488b83700c0000      mov rax, qword ptr [rbx + 0xc70]
  0x18178e04b: 488d8b800c0000      lea rcx, [rbx + 0xc80]
  0x18178e052: 4885c0              test rax, rax
  0x18178e055: 480f45c8            cmovne rcx, rax
  0x18178e059: 488b01              mov rax, qword ptr [rcx]
  0x18178e05c: ff10                call qword ptr [rax]
  0x18178e05e: 8b83a00c0000        mov eax, dword ptr [rbx + 0xca0]
  0x18178e064: 488d97c00c0000      lea rdx, [rdi + 0xcc0]
  0x18178e06b: 8987a00c0000        mov dword ptr [rdi + 0xca0], eax
  0x18178e071: 488b83b00c0000      mov rax, qword ptr [rbx + 0xcb0]
  0x18178e078: 488987b00c0000      mov qword ptr [rdi + 0xcb0], rax
  0x18178e07f: 488932              mov qword ptr [rdx], rsi
  0x18178e082: 4885c0              test rax, rax
  0x18178e085: 741a                je 0x18178e0a1
  0x18178e087: 488b83c00c0000      mov rax, qword ptr [rbx + 0xcc0]
  0x18178e08e: 488d8bd00c0000      lea rcx, [rbx + 0xcd0]
```

