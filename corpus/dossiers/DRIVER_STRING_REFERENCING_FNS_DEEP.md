# Driver — functions that reference plaintext strings (rare)

Only 6 out of 5,602 driver fns reference plaintext strings. Rest are VMP-protected with no plaintext data. These 6 are HIGH-VALUE anchors.

---

## `0x140019d68` (1551B)

Strings referenced:

- `A:gameid=` (at site `0x14001a22b` → `0x1402db6c8`)

```asm
0x140019d68  4157                push r15
0x140019d6a  4156                push r14
0x140019d6c  4155                push r13
0x140019d6e  4154                push r12
0x140019d70  56                  push rsi
0x140019d71  57                  push rdi
0x140019d72  55                  push rbp
0x140019d73  53                  push rbx
0x140019d74  4881eca8000000      sub rsp, 0xa8
0x140019d7b  4c89c6              mov rsi, r8
0x140019d7e  4889cf              mov rdi, rcx
0x140019d81  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x140019d8b  4d89c4              mov r12, r8
0x140019d8e  4c0fafe0            imul r12, rax
0x140019d92  4d89e0              mov r8, r12
0x140019d95  49c1e820            shr r8, 0x20
0x140019d99  4c89e1              mov rcx, r12
0x140019d9c  48c1e93c            shr rcx, 0x3c
0x140019da0  49d3e8              shr r8, cl
0x140019da3  48837a0800          cmp qword ptr [rdx + 8], 0
0x140019da8  0f84bf000000        je 0x140019e6d
0x140019dae  4889d3              mov rbx, rdx
0x140019db1  66833a00            cmp word ptr [rdx], 0
0x140019db5  0f84b2000000        je 0x140019e6d
0x140019dbb  66837b0200          cmp word ptr [rbx + 2], 0
0x140019dc0  0f84a7000000        je 0x140019e6d
0x140019dc6  4d31c4              xor r12, r8
0x140019dc9  4c0fafe0            imul r12, rax
0x140019dcd  4931f4              xor r12, rsi
0x140019dd0  c70700000000        mov dword ptr [rdi], 0
0x140019dd6  48b8628ae2ca54e2e7d2  movabs rax, 0xd2e7e254cae28a62
0x140019de0  490fafc4            imul rax, r12
0x140019de4  48b9d796139f86a681b3  movabs rcx, 0xb381a6869f1396d7
0x140019dee  4831f1              xor rcx, rsi
0x140019df1  4831c1              xor rcx, rax
0x140019df4  48b848334bf7969ca8eb  movabs rax, 0xeba89c96f74b3348
0x140019dfe  490fafc4            imul rax, r12
0x140019e02  48ba50aaec8aa3899187  movabs rdx, 0x879189a38aecaa50
0x140019e0c  4831c2              xor rdx, rax
0x140019e0f  48b8c92740c4f8f70697  movabs rax, 0x9706f7f8c44027c9
0x140019e19  490fafc4            imul rax, r12
0x140019e1d  4c8b050c9b2f00      mov r8, qword ptr [rip + 0x2f9b0c]
0x140019e24  4929c0              sub r8, rax
0x140019e27  41ffd0              call r8
0x140019e2a  4889442438          mov qword ptr [rsp + 0x38], rax
0x140019e2f  4885c0              test rax, rax
0x140019e32  7439                je 0x140019e6d
0x140019e34  66c74424300000      mov word ptr [rsp + 0x30], 0
0x140019e3b  4169ecae240000      imul ebp, r12d, 0x24ae
0x140019e42  81f5ec6e0000        xor ebp, 0x6eec
0x140019e48  66896c2432          mov word ptr [rsp + 0x32], bp
0x140019e4d  440fb73b            movzx r15d, word ptr [rbx]
0x140019e51  4d85ff              test r15, r15
0x140019e54  742f                je 0x140019e85
0x140019e56  664139ef            cmp r15w, bp
0x140019e5a  762d                jbe 0x140019e89
0x140019e5c  4169c4cf8addb7      imul eax, r12d, 0xb7dd8acf
0x140019e63  3585a7cedf          xor eax, 0xdfcea785
0x140019e68  e980000000          jmp 0x140019eed
0x140019e6d  31db                xor ebx, ebx
```

---

## `0x14016a2c3` (4893B)

Strings referenced:

- `W:\EasyAntiCheat_EOS\` (at site `0x14016a743` → `0x14031d47e`)

```asm
0x14016a2c3  4157                push r15
0x14016a2c5  4156                push r14
0x14016a2c7  4155                push r13
0x14016a2c9  4154                push r12
0x14016a2cb  56                  push rsi
0x14016a2cc  57                  push rdi
0x14016a2cd  55                  push rbp
0x14016a2ce  53                  push rbx
0x14016a2cf  4881ece8020000      sub rsp, 0x2e8
0x14016a2d6  4889cd              mov rbp, rcx
0x14016a2d9  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14016a2e3  4889ca              mov rdx, rcx
0x14016a2e6  480fafd0            imul rdx, rax
0x14016a2ea  4889d6              mov rsi, rdx
0x14016a2ed  48c1ee20            shr rsi, 0x20
0x14016a2f1  4889d1              mov rcx, rdx
0x14016a2f4  48c1e93c            shr rcx, 0x3c
0x14016a2f8  48d3ee              shr rsi, cl
0x14016a2fb  4831d6              xor rsi, rdx
0x14016a2fe  480faff0            imul rsi, rax
0x14016a302  4831ee              xor rsi, rbp
0x14016a305  48b8173755984389eead  movabs rax, 0xadee894398553717
0x14016a30f  480fafc6            imul rax, rsi
0x14016a313  49b8f71de7231ddf278d  movabs r8, 0x8d27df1d23e71df7
0x14016a31d  4931c0              xor r8, rax
0x14016a320  31ff                xor edi, edi
0x14016a322  488d8c24f0000000    lea rcx, [rsp + 0xf0]
0x14016a32a  31d2                xor edx, edx
0x14016a32c  4c89442470          mov qword ptr [rsp + 0x70], r8
0x14016a331  e8ca1e1100          call 0x14027c200
0x14016a336  48b87911339af4278d73  movabs rax, 0x738d27f49a331179
0x14016a340  480fafc6            imul rax, rsi
0x14016a344  49b8859dec604f0909be  movabs r8, 0xbe09094f60ec9d85
0x14016a34e  4931c0              xor r8, rax
0x14016a351  488d9c2400010000    lea rbx, [rsp + 0x100]
0x14016a359  4889d9              mov rcx, rbx
0x14016a35c  31d2                xor edx, edx
0x14016a35e  4c89442460          mov qword ptr [rsp + 0x60], r8
0x14016a363  e8981e1100          call 0x14027c200
0x14016a368  48b8044cdeb8e49085d8  movabs rax, 0xd88590e4b8de4c04
0x14016a372  480fafc6            imul rax, rsi
0x14016a376  488b0df3091b00      mov rcx, qword ptr [rip + 0x1b09f3]
0x14016a37d  4829c1              sub rcx, rax
0x14016a380  48898c2470020000    mov qword ptr [rsp + 0x270], rcx
0x14016a388  48899c24b8000000    mov qword ptr [rsp + 0xb8], rbx
0x14016a390  4469c6b70ff64b      imul r8d, esi, 0x4bf60fb7
0x14016a397  4181f0d91a0456      xor r8d, 0x56041ad9
0x14016a39e  69defe6e5f88        imul ebx, esi, 0x885f6efe
0x14016a3a4  81f3999be9b2        xor ebx, 0xb2e99b99
0x14016a3aa  69c6e8cad86f        imul eax, esi, 0x6fd8cae8
0x14016a3b0  3561b2912c          xor eax, 0x2c91b261
0x14016a3b5  69d652acea01        imul edx, esi, 0x1eaac52
0x14016a3bb  81f2bf964b91        xor edx, 0x914b96bf
0x14016a3c1  4469f608fa02ee      imul r14d, esi, 0xee02fa08
0x14016a3c8  48b9e8713af90ce0e5b8  movabs rcx, 0xb8e5e00cf93a71e8
0x14016a3d2  480fafce            imul rcx, rsi
0x14016a3d6  49bf6929adc0836e8272  movabs r15, 0x72826e83c0ad2969
0x14016a3e0  4931cf              xor r15, rcx
0x14016a3e3  49b9c2ca1e17d37d6feb  movabs r9, 0xeb6f7dd3171ecac2
0x14016a3ed  4c0fafce            imul r9, rsi
```

---

## `0x1401d9c7d` (6394B)

Strings referenced:

- `W:CD:%u` (at site `0x1401da35e` → `0x14031d234`)
- `W:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x` (at site `0x1401da57e` → `0x14031d158`)
- `W:%u.%u.%u.%u` (at site `0x1401dac40` → `0x14031d240`)
- `W:%02x:%02x:%02x:%02x:%02x:%02x` (at site `0x1401dade9` → `0x14031d1e8`)
- `W:%016llx-%016llx` (at site `0x1401daf61` → `0x14031d112`)
- `W::lun=%llx` (at site `0x1401db047` → `0x14031d132`)
- `W:MBR:%08x` (at site `0x1401db3b3` → `0x14031d146`)
- `W:Part:%u` (at site `0x1401db412` → `0x14031d224`)

```asm
0x1401d9c7d  4157                push r15
0x1401d9c7f  4156                push r14
0x1401d9c81  4155                push r13
0x1401d9c83  4154                push r12
0x1401d9c85  56                  push rsi
0x1401d9c86  57                  push rdi
0x1401d9c87  55                  push rbp
0x1401d9c88  53                  push rbx
0x1401d9c89  4881ec88030000      sub rsp, 0x388
0x1401d9c90  4889ce              mov rsi, rcx
0x1401d9c93  8bbc24f8030000      mov edi, dword ptr [rsp + 0x3f8]
0x1401d9c9a  4c8b9c24f0030000    mov r11, qword ptr [rsp + 0x3f0]
0x1401d9ca2  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1401d9cac  4989d2              mov r10, rdx
0x1401d9caf  4c0fafd0            imul r10, rax
0x1401d9cb3  4c89d5              mov rbp, r10
0x1401d9cb6  48c1ed20            shr rbp, 0x20
0x1401d9cba  4c89d1              mov rcx, r10
0x1401d9cbd  48c1e93c            shr rcx, 0x3c
0x1401d9cc1  48d3ed              shr rbp, cl
0x1401d9cc4  4c31d5              xor rbp, r10
0x1401d9cc7  480fafe8            imul rbp, rax
0x1401d9ccb  4831d5              xor rbp, rdx
0x1401d9cce  31c0                xor eax, eax
0x1401d9cd0  418803              mov byte ptr [r11], al
0x1401d9cd3  c70600000000        mov dword ptr [rsi], 0
0x1401d9cd9  48c7460800000000    mov qword ptr [rsi + 8], 0
0x1401d9ce1  418801              mov byte ptr [r9], al
0x1401d9ce4  85ff                test edi, edi
0x1401d9ce6  0f84b9040000        je 0x1401da1a5
0x1401d9cec  48c78424b000000000000000  mov qword ptr [rsp + 0xb0], 0
0x1401d9cf8  48899424b8000000    mov qword ptr [rsp + 0xb8], rdx
0x1401d9d00  4889b424a0000000    mov qword ptr [rsp + 0xa0], rsi
0x1401d9d08  4c898c24f0000000    mov qword ptr [rsp + 0xf0], r9
0x1401d9d10  48b82616120f3e0535a9  movabs rax, 0xa935053e0f121626
0x1401d9d1a  480fafc5            imul rax, rbp
0x1401d9d1e  48ba20ef07907423c77c  movabs rdx, 0x7cc723749007ef20
0x1401d9d28  4831c2              xor rdx, rax
0x1401d9d2b  69c549eeffff        imul eax, ebp, 0xffffee49
0x1401d9d31  35123b0000          xor eax, 0x3b12
0x1401d9d36  898424c8000000      mov dword ptr [rsp + 0xc8], eax
0x1401d9d3d  446bcdf2            imul r9d, ebp, -0xe
0x1401d9d41  6bc5a9              imul eax, ebp, -0x57
0x1401d9d44  345b                xor al, 0x5b
0x1401d9d46  898424c4000000      mov dword ptr [rsp + 0xc4], eax
0x1401d9d4d  6bc598              imul eax, ebp, -0x68
0x1401d9d50  3491                xor al, 0x91
0x1401d9d52  898424a8000000      mov dword ptr [rsp + 0xa8], eax
0x1401d9d59  6bc5da              imul eax, ebp, -0x26
0x1401d9d5c  34db                xor al, 0xdb
0x1401d9d5e  898424e0000000      mov dword ptr [rsp + 0xe0], eax
0x1401d9d65  6bc578              imul eax, ebp, 0x78
0x1401d9d68  34dc                xor al, 0xdc
0x1401d9d6a  89842420010000      mov dword ptr [rsp + 0x120], eax
0x1401d9d71  6bc564              imul eax, ebp, 0x64
0x1401d9d74  34da                xor al, 0xda
0x1401d9d76  898424cc000000      mov dword ptr [rsp + 0xcc], eax
0x1401d9d7d  8d4cad00            lea ecx, [rbp + rbp*4]
0x1401d9d81  8d0449              lea eax, [rcx + rcx*2]
0x1401d9d84  34f1                xor al, 0xf1
```

---

## `0x1401f99d3` (657B)

Strings referenced:

- `W:AuthRoot` (at site `0x1401f9a4d` → `0x14031d2e0`)
- `W:FlightRoot` (at site `0x1401f9a56` → `0x14031d2ac`)
- `W:ROOT` (at site `0x1401f9a5f` → `0x14031d4ac`)
- `W:TrustedAppRoot` (at site `0x1401f9a68` → `0x14031d2c2`)

```asm
0x1401f99d3  4157                push r15
0x1401f99d5  4156                push r14
0x1401f99d7  4155                push r13
0x1401f99d9  4154                push r12
0x1401f99db  56                  push rsi
0x1401f99dc  57                  push rdi
0x1401f99dd  53                  push rbx
0x1401f99de  4883ec30            sub rsp, 0x30
0x1401f99e2  4c89ce              mov rsi, r9
0x1401f99e5  4c89c7              mov rdi, r8
0x1401f99e8  89d3                mov ebx, edx
0x1401f99ea  4989ce              mov r14, rcx
0x1401f99ed  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1401f99f7  4d89cc              mov r12, r9
0x1401f99fa  4c0fafe0            imul r12, rax
0x1401f99fe  4c89e2              mov rdx, r12
0x1401f9a01  48c1ea20            shr rdx, 0x20
0x1401f9a05  4c89e1              mov rcx, r12
0x1401f9a08  48c1e93c            shr rcx, 0x3c
0x1401f9a0c  48d3ea              shr rdx, cl
0x1401f9a0f  49c1e60c            shl r14, 0xc
0x1401f9a13  4c0bb42490000000    or r14, qword ptr [rsp + 0x90]
0x1401f9a1b  0fb6cb              movzx ecx, bl
0x1401f9a1e  83f902              cmp ecx, 2
0x1401f9a21  7e1c                jle 0x1401f9a3f
0x1401f9a23  83f905              cmp ecx, 5
0x1401f9a26  742e                je 0x1401f9a56
0x1401f9a28  83f904              cmp ecx, 4
0x1401f9a2b  7432                je 0x1401f9a5f
0x1401f9a2d  83f903              cmp ecx, 3
0x1401f9a30  0f851d020000        jne 0x1401f9c53
0x1401f9a36  4c8d2df93c1200      lea r13, [rip + 0x123cf9]
0x1401f9a3d  eb30                jmp 0x1401f9a6f
0x1401f9a3f  83f901              cmp ecx, 1
0x1401f9a42  7424                je 0x1401f9a68
0x1401f9a44  83f902              cmp ecx, 2
0x1401f9a47  0f8506020000        jne 0x1401f9c53
0x1401f9a4d  4c8d2d8c381200      lea r13, [rip + 0x12388c]
0x1401f9a54  eb19                jmp 0x1401f9a6f
0x1401f9a56  4c8d2d4f381200      lea r13, [rip + 0x12384f]
0x1401f9a5d  eb10                jmp 0x1401f9a6f
0x1401f9a5f  4c8d2d463a1200      lea r13, [rip + 0x123a46]
0x1401f9a66  eb07                jmp 0x1401f9a6f
0x1401f9a68  4c8d2d53381200      lea r13, [rip + 0x123853]
0x1401f9a6f  4931d4              xor r12, rdx
0x1401f9a72  4c0fafe0            imul r12, rax
0x1401f9a76  4931f4              xor r12, rsi
0x1401f9a79  48b8eb24db87781b24ae  movabs rax, 0xae241b7887db24eb
0x1401f9a83  490fafc4            imul rax, r12
0x1401f9a87  48b9b1d7656779a1e3f0  movabs rcx, 0xf0e3a1796765d7b1
0x1401f9a91  4831f1              xor rcx, rsi
0x1401f9a94  4831c1              xor rcx, rax
0x1401f9a97  48b8b1ec53284abcaca9  movabs rax, 0xa9acbc4a2853ecb1
0x1401f9aa1  490fafc4            imul rax, r12
0x1401f9aa5  48ba36be615abf3c792e  movabs rdx, 0x2e793cbf5a61be36
0x1401f9aaf  4831c2              xor rdx, rax
0x1401f9ab2  48b88eadcb782f559672  movabs rax, 0x7296552f78cbad8e
0x1401f9abc  490fafc4            imul rax, r12
0x1401f9ac0  4c8b0569e21100      mov r8, qword ptr [rip + 0x11e269]
0x1401f9ac7  4929c0              sub r8, rax
```

---

## `0x1401f9f9e` (123B)

Strings referenced:

- `W:%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\` (at site `0x1401f9ffd` → `0x14031d40a`)

```asm
0x1401f9f9e  56                  push rsi
0x1401f9f9f  57                  push rdi
0x1401f9fa0  4883ec28            sub rsp, 0x28
0x1401f9fa4  4889cf              mov rdi, rcx
0x1401f9fa7  488d742458          lea rsi, [rsp + 0x58]
0x1401f9fac  4c890e              mov qword ptr [rsi], r9
0x1401f9faf  4889742420          mov qword ptr [rsp + 0x20], rsi
0x1401f9fb4  488b0d15d21300      mov rcx, qword ptr [rip + 0x13d215]
0x1401f9fbb  488b1516d21300      mov rdx, qword ptr [rip + 0x13d216]
0x1401f9fc2  49b9ffffffffffff0000  movabs r9, 0xffffffffffff
0x1401f9fcc  4921c9              and r9, rcx
0x1401f9fcf  48c1e930            shr rcx, 0x30
0x1401f9fd3  49b8d010705c51f60e6e  movabs r8, 0x6e0ef6515c7010d0
0x1401f9fdd  e88d5ff5ff          call 0x14014ff6f
0x1401f9fe2  48b95dcad3fad796e1e9  movabs rcx, 0xe9e196d7fad3ca5d
0x1401f9fec  480fafc8            imul rcx, rax
0x1401f9ff0  48b88bdda5629ea2551a  movabs rax, 0x1a55a29e62a5dd8b
0x1401f9ffa  4831c8              xor rax, rcx
0x1401f9ffd  4c8d0506341200      lea r8, [rip + 0x123406]
0x1401fa004  bae0070000          mov edx, 0x7e0
0x1401fa009  4889f9              mov rcx, rdi
0x1401fa00c  4989f1              mov r9, rsi
0x1401fa00f  ffd0                call rax
0x1401fa011  90                  nop 
0x1401fa012  4883c428            add rsp, 0x28
0x1401fa016  5f                  pop rdi
0x1401fa017  5e                  pop rsi
0x1401fa018  c3                  ret 
```

---

## `0x140275900` (4567B)

Strings referenced:

- `A: identity` (at site `0x1402759d3` → `0x14031dbc8`)

```asm
0x140275900  363636363636363636364c894c2420  mov qword ptr ss:[rsp + 0x20], r9
0x14027590f  4c89442418          mov qword ptr [rsp + 0x18], r8
0x140275914  48894c2408          mov qword ptr [rsp + 8], rcx
0x140275919  55                  push rbp
0x14027591a  53                  push rbx
0x14027591b  56                  push rsi
0x14027591c  57                  push rdi
0x14027591d  4154                push r12
0x14027591f  4155                push r13
0x140275921  4156                push r14
0x140275923  4157                push r15
0x140275925  488dac24a8fbffff    lea rbp, [rsp - 0x458]
0x14027592d  4881ec58050000      sub rsp, 0x558
0x140275934  488bc2              mov rax, rdx
0x140275937  4d8bf8              mov r15, r8
0x14027593a  482bc1              sub rax, rcx
0x14027593d  488bf2              mov rsi, rdx
0x140275940  4883f803            cmp rax, 3
0x140275944  0f8c72110000        jl 0x140276abc
0x14027594a  0fb619              movzx ebx, byte ptr [rcx]
0x14027594d  488d7901            lea rdi, [rcx + 1]
0x140275951  81fb80000000        cmp ebx, 0x80
0x140275957  0f825f110000        jb 0x140276abc
0x14027595d  4c8b85d0040000      mov r8, qword ptr [rbp + 0x4d0]
0x140275964  83e33f              and ebx, 0x3f
0x140275967  4c8bb5e8040000      mov r14, qword ptr [rbp + 0x4e8]
0x14027596e  418bc0              mov eax, r8d
0x140275971  4c8b9df0040000      mov r11, qword ptr [rbp + 0x4f0]
0x140275978  0f45c3              cmovne eax, ebx
0x14027597b  89442478            mov dword ptr [rsp + 0x78], eax
0x14027597f  895c2448            mov dword ptr [rsp + 0x48], ebx
0x140275983  4d3bfe              cmp r15, r14
0x140275986  7525                jne 0x1402759ad
0x140275988  498bc3              mov rax, r11
0x14027598b  492bc6              sub rax, r14
0x14027598e  482d00e80000        sub rax, 0xe800
0x140275994  4899                cqo 
0x140275996  482bc2              sub rax, rdx
0x140275999  48d1f8              sar rax, 1
0x14027599c  4c03f0              add r14, rax
0x14027599f  8b442478            mov eax, dword ptr [rsp + 0x78]
0x1402759a3  4d8bce              mov r9, r14
0x1402759a6  4c89b5b8040000      mov qword ptr [rbp + 0x4b8], r14
0x1402759ad  85db                test ebx, ebx
0x1402759af  7511                jne 0x1402759c2
0x1402759b1  3e3e4d8be7          mov r12, r15
0x1402759b6  4c894da0            mov qword ptr [rbp - 0x60], r9
0x1402759ba  889da8040000        mov byte ptr [rbp + 0x4a8], bl
0x1402759c0  eb0e                jmp 0x1402759d0
0x1402759c2  4d8be6              mov r12, r14
0x1402759c5  4c895da0            mov qword ptr [rbp - 0x60], r11
0x1402759c9  c685a804000001      mov byte ptr [rbp + 0x4a8], 1
0x1402759d0  4533ed              xor r13d, r13d
0x1402759d3  488d0dee810a00      lea rcx, [rip + 0xa81ee]
0x1402759da  85db                test ebx, ebx
0x1402759dc  4c896c2468          mov qword ptr [rsp + 0x68], r13
0x1402759e1  488d15ae760a00      lea rdx, [rip + 0xa76ae]
0x1402759e8  448bc8              mov r9d, eax
0x1402759eb  480f44d1            cmove rdx, rcx
0x1402759ef  488d0df2820a00      lea rcx, [rip + 0xa82f2]
```

---

