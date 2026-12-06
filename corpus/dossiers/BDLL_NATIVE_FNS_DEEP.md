# b.dll — native (non-VMP, non-obf) functions, top 50 by size

226 candidate native functions. Top 50 with full disasm.

---

## `0x18023d2dd` (5830B, 1615 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=350, movzx=307, shr=217, add=180, or=144`

```asm
0x18023d2dd  48895c2440      mov qword ptr [rsp + 0x40], rbx
0x18023d2e2  8bc1            mov eax, ecx
0x18023d2e4  480fafc7        imul rax, rdi
0x18023d2e8  48896c2438      mov qword ptr [rsp + 0x38], rbp
0x18023d2ed  48c1e803        shr rax, 3
0x18023d2f1  4883c008        add rax, 8
0x18023d2f5  4889742430      mov qword ptr [rsp + 0x30], rsi
0x18023d2fa  4c896c2420      mov qword ptr [rsp + 0x20], r13
0x18023d2ff  483bd0          cmp rdx, rax
0x18023d302  0f82d4130000    jb 0x18023e6dc
0x18023d308  83f90b          cmp ecx, 0xb
0x18023d30b  0f87cb130000    ja 0x18023e6dc
0x18023d311  83c1fa          add ecx, -6
0x18023d314  83f905          cmp ecx, 5
0x18023d317  0f87b10f0000    ja 0x18023e2ce
0x18023d31d  488d15dc2cdcff  lea rdx, [rip - 0x23d324]
0x18023d324  8b8c8ad4e92300  mov ecx, dword ptr [rdx + rcx*4 + 0x23e9d4]
0x18023d32b  4803ca          add rcx, rdx
0x18023d32e  ffe1            jmp rcx
0x18023d330  b867666666      mov eax, 0x66666667
0x18023d335  448bd7          mov r10d, edi
0x18023d338  f7ef            imul edi
0x18023d33a  4d8beb          mov r13, r11
0x18023d33d  d1fa            sar edx, 1
0x18023d33f  8bc2            mov eax, edx
0x18023d341  c1e81f          shr eax, 0x1f
0x18023d344  03d0            add edx, eax
0x18023d346  8d0c92          lea ecx, [rdx + rdx*4]
0x18023d349  442bd1          sub r10d, ecx
0x18023d34c  4585d2          test r10d, r10d
0x18023d34f  7e58            jle 0x18023d3a9
0x18023d351  4863df          movsxd rbx, edi
0x18023d354  8bf9            mov edi, ecx
0x18023d356  4903d9          add rbx, r9
0x18023d359  0f1f8000000000  nop dword ptr [rax]
0x18023d360  0fb643ff        movzx eax, byte ptr [rbx - 1]
0x18023d364  488d5bff        lea rbx, [rbx - 1]
0x18023d368  41ffca          dec r10d
0x18023d36b  498b14c7        mov rdx, qword ptr [r15 + rax*8]
0x18023d36f  0fb6ca          movzx ecx, dl
0x18023d372  488bc2          mov rax, rdx
0x18023d375  49d3e8          shr r8, cl
0x18023d378  482500ffffff    and rax, 0xffffffffffffff00
0x18023d37e  4c0bc0          or r8, rax
0x18023d381  4c03e2          add r12, rdx
0x18023d384  4585d2          test r10d, r10d
0x18023d387  7fd7            jg 0x18023d360
0x18023d389  450fb6ec        movzx r13d, r12b
0x18023d38d  b940000000      mov ecx, 0x40
0x18023d392  412acd          sub cl, r13b
```

---

## `0x18000bcfa` (5672B, 1771 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=701, xor=329, add=323, rol=224, and=62`

```asm
0x18000bcfa  4157            push r15
0x18000bcfc  4156            push r14
0x18000bcfe  4155            push r13
0x18000bd00  4154            push r12
0x18000bd02  56              push rsi
0x18000bd03  57              push rdi
0x18000bd04  55              push rbp
0x18000bd05  53              push rbx
0x18000bd06  4881ece8000000  sub rsp, 0xe8
0x18000bd0d  4989d7          mov r15, rdx
0x18000bd10  4989cb          mov r11, rcx
0x18000bd13  49b947f1181a9479daed  movabs r9, 0xedda79941a18f147
0x18000bd1d  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000bd27  4c89c2          mov rdx, r8
0x18000bd2a  480fafd0        imul rdx, rax
0x18000bd2e  4989d6          mov r14, rdx
0x18000bd31  49c1ee20        shr r14, 0x20
0x18000bd35  4889d1          mov rcx, rdx
0x18000bd38  48c1e93c        shr rcx, 0x3c
0x18000bd3c  49d3ee          shr r14, cl
0x18000bd3f  4931d6          xor r14, rdx
0x18000bd42  4c0faff0        imul r14, rax
0x18000bd46  4d31c6          xor r14, r8
0x18000bd49  4d0fafce        imul r9, r14
0x18000bd4d  488b0504352f00  mov rax, qword ptr [rip + 0x2f3504]
0x18000bd54  49f7d9          neg r9
0x18000bd57  428b0408        mov eax, dword ptr [rax + r9]
0x18000bd5b  85c0            test eax, eax
0x18000bd5d  754d            jne 0x18000bdac
0x18000bd5f  4169c62e1fed96  imul eax, r14d, 0x96ed1f2e
0x18000bd66  353d9d6444      xor eax, 0x44649d3d
0x18000bd6b  31c9            xor ecx, ecx
0x18000bd6d  4c87d3          xchg rbx, r10
0x18000bd70  0fa2            cpuid 
0x18000bd72  4c87d3          xchg rbx, r10
0x18000bd75  4169cee778b78f  imul ecx, r14d, 0x8fb778e7
0x18000bd7c  81f10d4b15ab    xor ecx, 0xab154b0d
0x18000bd82  4169d65acceae4  imul edx, r14d, 0xe4eacc5a
0x18000bd89  81f2611f1502    xor edx, 0x2151f61
0x18000bd8f  4169c6b79f135d  imul eax, r14d, 0x5d139fb7
0x18000bd96  35fc3bdbfe      xor eax, 0xfedb3bfc
0x18000bd9b  4185ca          test r10d, ecx
0x18000bd9e  0f44c2          cmove eax, edx
0x18000bda1  488b0db0342f00  mov rcx, qword ptr [rip + 0x2f34b0]
0x18000bda8  42890409        mov dword ptr [rcx + r9], eax
0x18000bdac  85c0            test eax, eax
0x18000bdae  7e55            jle 0x18000be05
0x18000bdb0  48b81497d90f37850254  movabs rax, 0x540285370fd99714
0x18000bdba  490fafc6        imul rax, r14
0x18000bdbe  48b94e333c5e992560ed  movabs rcx, 0xed6025995e3c334e
```

---

## `0x180077131` (5669B, 1803 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=632, add=326, xor=323, rol=224, or=89`

```asm
0x180077131  4157            push r15
0x180077133  4156            push r14
0x180077135  4155            push r13
0x180077137  4154            push r12
0x180077139  56              push rsi
0x18007713a  57              push rdi
0x18007713b  55              push rbp
0x18007713c  53              push rbx
0x18007713d  4881ecb8000000  sub rsp, 0xb8
0x180077144  4989cd          mov r13, rcx
0x180077147  49c1e134        shl r9, 0x34
0x18007714b  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180077155  480fafc1        imul rax, rcx
0x180077159  4989c2          mov r10, rax
0x18007715c  49c1ea20        shr r10, 0x20
0x180077160  4889c1          mov rcx, rax
0x180077163  48c1e93c        shr rcx, 0x3c
0x180077167  49d3ea          shr r10, cl
0x18007716a  4909d1          or r9, rdx
0x18007716d  4431d0          xor eax, r10d
0x180077170  69c0eb113113    imul eax, eax, 0x133111eb
0x180077176  4131c5          xor r13d, eax
0x180077179  450fb611        movzx r10d, byte ptr [r9]
0x18007717d  4489e8          mov eax, r13d
0x180077180  c0e006          shl al, 6
0x180077183  3458            xor al, 0x58
0x180077185  89c1            mov ecx, eax
0x180077187  41d3e2          shl r10d, cl
0x18007718a  416bd582        imul edx, r13d, -0x7e
0x18007718e  410fb67101      movzx esi, byte ptr [r9 + 1]
0x180077193  80f29a          xor dl, 0x9a
0x180077196  89d1            mov ecx, edx
0x180077198  d3e6            shl esi, cl
0x18007719a  456bdd4f        imul r11d, r13d, 0x4f
0x18007719e  410fb67902      movzx edi, byte ptr [r9 + 2]
0x1800771a3  4180f303        xor r11b, 3
0x1800771a7  4489d9          mov ecx, r11d
0x1800771aa  d3e7            shl edi, cl
0x1800771ac  4d89c6          mov r14, r8
0x1800771af  4409d6          or esi, r10d
0x1800771b2  450fb64103      movzx r8d, byte ptr [r9 + 3]
0x1800771b7  450fb65104      movzx r10d, byte ptr [r9 + 4]
0x1800771bc  89c1            mov ecx, eax
0x1800771be  41d3e2          shl r10d, cl
0x1800771c1  4109f8          or r8d, edi
0x1800771c4  4109f0          or r8d, esi
0x1800771c7  44890424        mov dword ptr [rsp], r8d
0x1800771cb  410fb67105      movzx esi, byte ptr [r9 + 5]
0x1800771d0  89d1            mov ecx, edx
0x1800771d2  d3e6            shl esi, cl
```

---

## `0x18005b28a` (5616B, 1777 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=708, xor=328, add=323, rol=224, and=63`

```asm
0x18005b28a  4157            push r15
0x18005b28c  4156            push r14
0x18005b28e  4155            push r13
0x18005b290  4154            push r12
0x18005b292  56              push rsi
0x18005b293  57              push rdi
0x18005b294  55              push rbp
0x18005b295  53              push rbx
0x18005b296  4881ece8000000  sub rsp, 0xe8
0x18005b29d  4989d3          mov r11, rdx
0x18005b2a0  4989ce          mov r14, rcx
0x18005b2a3  49b93dd1ca000b336e48  movabs r9, 0x486e330b00cad13d
0x18005b2ad  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18005b2b7  4c89c2          mov rdx, r8
0x18005b2ba  480fafd0        imul rdx, rax
0x18005b2be  4889d3          mov rbx, rdx
0x18005b2c1  48c1eb20        shr rbx, 0x20
0x18005b2c5  4889d1          mov rcx, rdx
0x18005b2c8  48c1e93c        shr rcx, 0x3c
0x18005b2cc  48d3eb          shr rbx, cl
0x18005b2cf  4831d3          xor rbx, rdx
0x18005b2d2  480fafd8        imul rbx, rax
0x18005b2d6  4c31c3          xor rbx, r8
0x18005b2d9  4c0fafcb        imul r9, rbx
0x18005b2dd  488b055c442a00  mov rax, qword ptr [rip + 0x2a445c]
0x18005b2e4  49f7d9          neg r9
0x18005b2e7  428b0408        mov eax, dword ptr [rax + r9]
0x18005b2eb  85c0            test eax, eax
0x18005b2ed  7549            jne 0x18005b338
0x18005b2ef  69c37926be4b    imul eax, ebx, 0x4bbe2679
0x18005b2f5  35ce67bc65      xor eax, 0x65bc67ce
0x18005b2fa  31c9            xor ecx, ecx
0x18005b2fc  4c87d3          xchg rbx, r10
0x18005b2ff  0fa2            cpuid 
0x18005b301  4c87d3          xchg rbx, r10
0x18005b304  69cb12fee81f    imul ecx, ebx, 0x1fe8fe12
0x18005b30a  81f1b24aa353    xor ecx, 0x53a34ab2
0x18005b310  69d3c2b212b2    imul edx, ebx, 0xb212b2c2
0x18005b316  81f29d616e6d    xor edx, 0x6d6e619d
0x18005b31c  69c3120a0338    imul eax, ebx, 0x38030a12
0x18005b322  35b3167b9d      xor eax, 0x9d7b16b3
0x18005b327  4185ca          test r10d, ecx
0x18005b32a  0f44c2          cmove eax, edx
0x18005b32d  488b0d0c442a00  mov rcx, qword ptr [rip + 0x2a440c]
0x18005b334  42890409        mov dword ptr [rcx + r9], eax
0x18005b338  85c0            test eax, eax
0x18005b33a  7e55            jle 0x18005b391
0x18005b33c  48b895bba1ced1e0d072  movabs rax, 0x72d0e0d1cea1bb95
0x18005b346  480fafc3        imul rax, rbx
0x18005b34a  48b9f8f16e8fb045c3ac  movabs rcx, 0xacc345b08f6ef1f8
```

---

## `0x180283a80` (5341B, 1571 insns)
- Direct calls: 0  Indirect: 0  Callers: 2
- Top mnems: `mov=517, xor=240, add=225, ror=224, lea=112`

```asm
0x180283a80  48895c2408      mov qword ptr [rsp + 8], rbx
0x180283a85  48896c2410      mov qword ptr [rsp + 0x10], rbp
0x180283a8a  4889742418      mov qword ptr [rsp + 0x18], rsi
0x180283a8f  57              push rdi
0x180283a90  4154            push r12
0x180283a92  4155            push r13
0x180283a94  4156            push r14
0x180283a96  4157            push r15
0x180283a98  4881ec80000000  sub rsp, 0x80
0x180283a9f  488b8424d8000000  mov rax, qword ptr [rsp + 0xd8]
0x180283aa7  4d8bd1          mov r10, r9
0x180283aaa  0fb67a07        movzx edi, byte ptr [rdx + 7]
0x180283aae  4c8bc9          mov r9, rcx
0x180283ab1  0fb6720b        movzx esi, byte ptr [rdx + 0xb]
0x180283ab5  440fb67a0f      movzx r15d, byte ptr [rdx + 0xf]
0x180283aba  440fb66213      movzx r12d, byte ptr [rdx + 0x13]
0x180283abf  0fb65a17        movzx ebx, byte ptr [rdx + 0x17]
0x180283ac3  0fb66a1b        movzx ebp, byte ptr [rdx + 0x1b]
0x180283ac7  4889442470      mov qword ptr [rsp + 0x70], rax
0x180283acc  0fb64202        movzx eax, byte ptr [rdx + 2]
0x180283ad0  450fb6d8        movzx r11d, r8b
0x180283ad4  440fb64203      movzx r8d, byte ptr [rdx + 3]
0x180283ad9  41c1e008        shl r8d, 8
0x180283add  440bc0          or r8d, eax
0x180283ae0  c1e708          shl edi, 8
0x180283ae3  0fb64201        movzx eax, byte ptr [rdx + 1]
0x180283ae7  c1e608          shl esi, 8
0x180283aea  41c1e708        shl r15d, 8
0x180283aee  41c1e408        shl r12d, 8
0x180283af2  c1e308          shl ebx, 8
0x180283af5  41c1e008        shl r8d, 8
0x180283af9  440bc0          or r8d, eax
0x180283afc  c1e508          shl ebp, 8
0x180283aff  0fb602          movzx eax, byte ptr [rdx]
0x180283b02  41c1e008        shl r8d, 8
0x180283b06  440bc0          or r8d, eax
0x180283b09  48894c2478      mov qword ptr [rsp + 0x78], rcx
0x180283b0e  0fb64206        movzx eax, byte ptr [rdx + 6]
0x180283b12  0bf8            or edi, eax
0x180283b14  4489442450      mov dword ptr [rsp + 0x50], r8d
0x180283b19  0fb64205        movzx eax, byte ptr [rdx + 5]
0x180283b1d  c1e708          shl edi, 8
0x180283b20  0bf8            or edi, eax
0x180283b22  0fb64204        movzx eax, byte ptr [rdx + 4]
0x180283b26  c1e708          shl edi, 8
0x180283b29  0bf8            or edi, eax
0x180283b2b  0fb6420a        movzx eax, byte ptr [rdx + 0xa]
0x180283b2f  0bf0            or esi, eax
0x180283b31  897c2454        mov dword ptr [rsp + 0x54], edi
0x180283b35  0fb64209        movzx eax, byte ptr [rdx + 9]
```

---

## `0x18004d8f2` (5097B, 1151 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=464, add=264, xor=202, imul=68, rol=64`

```asm
0x18004d8f2  4157            push r15
0x18004d8f4  4156            push r14
0x18004d8f6  4155            push r13
0x18004d8f8  4154            push r12
0x18004d8fa  56              push rsi
0x18004d8fb  57              push rdi
0x18004d8fc  55              push rbp
0x18004d8fd  53              push rbx
0x18004d8fe  4881eca8020000  sub rsp, 0x2a8
0x18004d905  4c89842450020000  mov qword ptr [rsp + 0x250], r8
0x18004d90d  4989d2          mov r10, rdx
0x18004d910  4189cf          mov r15d, ecx
0x18004d913  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18004d91d  490fafc1        imul rax, r9
0x18004d921  4889c2          mov rdx, rax
0x18004d924  48c1ea20        shr rdx, 0x20
0x18004d928  4889c1          mov rcx, rax
0x18004d92b  48c1e93c        shr rcx, 0x3c
0x18004d92f  48d3ea          shr rdx, cl
0x18004d932  31d0            xor eax, edx
0x18004d934  69c0eb113113    imul eax, eax, 0x133111eb
0x18004d93a  4131c1          xor r9d, eax
0x18004d93d  4169c1b71b219c  imul eax, r9d, 0x9c211bb7
0x18004d944  35972229eb      xor eax, 0xeb292297
0x18004d949  4889842488020000  mov qword ptr [rsp + 0x288], rax
0x18004d951  428d048d03000000  lea eax, [r9*4 + 3]
0x18004d959  89842448020000  mov dword ptr [rsp + 0x248], eax
0x18004d960  4169c1aa929277  imul eax, r9d, 0x779292aa
0x18004d967  35ac5f5637      xor eax, 0x37565fac
0x18004d96c  4889842480020000  mov qword ptr [rsp + 0x280], rax
0x18004d974  478d2c09        lea r13d, [r9 + r9]
0x18004d978  4169c169716e4b  imul eax, r9d, 0x4b6e7169
0x18004d97f  48898424b0010000  mov qword ptr [rsp + 0x1b0], rax
0x18004d987  438d0489        lea eax, [r9 + r9*4]
0x18004d98b  418d0c81        lea ecx, [r9 + rax*4]
0x18004d98f  4401c9          add ecx, r9d
0x18004d992  4569c19a02603c  imul r8d, r9d, 0x3c60029a
0x18004d999  4c898424a8010000  mov qword ptr [rsp + 0x1a8], r8
0x18004d9a1  438d1449        lea edx, [r9 + r9*2]
0x18004d9a5  c1e203          shl edx, 3
0x18004d9a8  4429ca          sub edx, r9d
0x18004d9ab  89542444        mov dword ptr [rsp + 0x44], edx
0x18004d9af  4569c1440316e8  imul r8d, r9d, 0xe8160344
0x18004d9b6  4c898424a0010000  mov qword ptr [rsp + 0x1a0], r8
0x18004d9be  448d0480        lea r8d, [rax + rax*4]
0x18004d9c2  4889442408      mov qword ptr [rsp + 8], rax
0x18004d9c7  4501c8          add r8d, r9d
0x18004d9ca  4489442440      mov dword ptr [rsp + 0x40], r8d
0x18004d9cf  4569c13498dfda  imul r8d, r9d, 0xdadf9834
0x18004d9d6  4c89842498010000  mov qword ptr [rsp + 0x198], r8
```

---

## `0x180231a60` (5041B, 1314 insns)
- Direct calls: 21  Indirect: 0  Callers: 0
- Top mnems: `mov=548, shr=174, movups=163, movaps=57, movzx=47`

```asm
0x180231a60  4d8963d8        mov qword ptr [r11 - 0x28], r12
0x180231a64  4d8be8          mov r13, r8
0x180231a67  4d897bc8        mov qword ptr [r11 - 0x38], r15
0x180231a6b  488bfa          mov rdi, rdx
0x180231a6e  4c8d7920        lea r15, [rcx + 0x20]
0x180231a72  4889542470      mov qword ptr [rsp + 0x70], rdx
0x180231a77  450fb64769      movzx r8d, byte ptr [r15 + 0x69]
0x180231a7c  4533e4          xor r12d, r12d
0x180231a7f  410fb65768      movzx edx, byte ptr [r15 + 0x68]
0x180231a84  488bf1          mov rsi, rcx
0x180231a87  49c1e006        shl r8, 6
0x180231a8b  49895b20        mov qword ptr [r11 + 0x20], rbx
0x180231a8f  4d8973d0        mov qword ptr [r11 - 0x30], r14
0x180231a93  4c03c2          add r8, rdx
0x180231a96  0f844f050000    je 0x180231feb
0x180231a9c  b900040000      mov ecx, 0x400
0x180231aa1  4c8bf7          mov r14, rdi
0x180231aa4  492bc8          sub rcx, r8
0x180231aa7  493bcd          cmp rcx, r13
0x180231aaa  490f47cd        cmova rcx, r13
0x180231aae  48894c2470      mov qword ptr [rsp + 0x70], rcx
0x180231ab3  4c8be1          mov r12, rcx
0x180231ab6  84d2            test dl, dl
0x180231ab8  7474            je 0x180231b2e
0x180231aba  488bd9          mov rbx, rcx
0x180231abd  b840000000      mov eax, 0x40
0x180231ac2  482bc2          sub rax, rdx
0x180231ac5  483bc1          cmp rax, rcx
0x180231ac8  488d4a28        lea rcx, [rdx + 0x28]
0x180231acc  488bd7          mov rdx, rdi
0x180231acf  480f46d8        cmovbe rbx, rax
0x180231ad3  4903cf          add rcx, r15
0x180231ad6  4c8bc3          mov r8, rbx
0x180231ad9  e852040600      call 0x180291f30
0x180231ade  41005f68        add byte ptr [r15 + 0x68], bl
0x180231ae2  4c8d343b        lea r14, [rbx + rdi]
0x180231ae6  4c2be3          sub r12, rbx
0x180231ae9  7443            je 0x180231b2e
0x180231aeb  41807f6900      cmp byte ptr [r15 + 0x69], 0
0x180231af0  498d5728        lea rdx, [r15 + 0x28]
0x180231af4  4d8b4f20        mov r9, qword ptr [r15 + 0x20]
0x180231af8  41b040          mov r8b, 0x40
0x180231afb  0f94c0          sete al
0x180231afe  498bcf          mov rcx, r15
0x180231b01  410a476a        or al, byte ptr [r15 + 0x6a]
0x180231b05  88442420        mov byte ptr [rsp + 0x20], al
0x180231b09  e882810000      call 0x180239c90
0x180231b0e  41fe4769        inc byte ptr [r15 + 0x69]
0x180231b12  0f57c0          xorps xmm0, xmm0
0x180231b15  41c6476800      mov byte ptr [r15 + 0x68], 0
```

---

## `0x1801231ef` (5019B, 1222 insns)
- Direct calls: 24  Indirect: 0  Callers: 0
- Top mnems: `mov=375, cmp=125, add=96, movzx=71, je=48`

```asm
0x1801231ef  4157            push r15
0x1801231f1  4156            push r14
0x1801231f3  4155            push r13
0x1801231f5  4154            push r12
0x1801231f7  56              push rsi
0x1801231f8  57              push rdi
0x1801231f9  55              push rbp
0x1801231fa  53              push rbx
0x1801231fb  4881ecf8000000  sub rsp, 0xf8
0x180123202  66440f299424e0000000  movapd xmmword ptr [rsp + 0xe0], xmm10
0x18012320c  66440f298c24d0000000  movapd xmmword ptr [rsp + 0xd0], xmm9
0x180123216  66440f298424c0000000  movapd xmmword ptr [rsp + 0xc0], xmm8
0x180123220  660f29bc24b0000000  movapd xmmword ptr [rsp + 0xb0], xmm7
0x180123229  660f29b424a0000000  movapd xmmword ptr [rsp + 0xa0], xmm6
0x180123232  488d842458010000  lea rax, [rsp + 0x158]
0x18012323a  4c8908          mov qword ptr [rax], r9
0x18012323d  4889442470      mov qword ptr [rsp + 0x70], rax
0x180123242  4889842498000000  mov qword ptr [rsp + 0x98], rax
0x18012324a  4d85c0          test r8, r8
0x18012324d  0f84a8120000    je 0x1801244fb
0x180123253  4c89c3          mov rbx, r8
0x180123256  48894c2460      mov qword ptr [rsp + 0x60], rcx
0x18012325b  66c7010000      mov word ptr [rcx], 0
0x180123260  4889542468      mov qword ptr [rsp + 0x68], rdx
0x180123265  4801d2          add rdx, rdx
0x180123268  48b907135ccf93d0805f  movabs rcx, 0x5f80d093cf5c1307
0x180123272  e819280600      call 0x180185a90
0x180123277  4885c0          test rax, rax
0x18012327a  0f8483120000    je 0x180124503
0x180123280  4889c7          mov rdi, rax
0x180123283  0fb703          movzx eax, word ptr [rbx]
0x180123286  6685c0          test ax, ax
0x180123289  0f847c120000    je 0x18012450b
0x18012328f  660f283559511c00  movapd xmm6, xmmword ptr [rip + 0x1c5159]
0x180123297  f20f103d61511c00  movsd xmm7, qword ptr [rip + 0x1c5161]
0x18012329f  f2440f100560511c00  movsd xmm8, qword ptr [rip + 0x1c5160]
0x1801232a8  66450f57c9      xorpd xmm9, xmm9
0x1801232ad  4c8b442460      mov r8, qword ptr [rsp + 0x60]
0x1801232b2  4c89c6          mov rsi, r8
0x1801232b5  4c8b5c2468      mov r11, qword ptr [rsp + 0x68]
0x1801232ba  4989f5          mov r13, rsi
0x1801232bd  4d29c5          sub r13, r8
0x1801232c0  4d89ec          mov r12, r13
0x1801232c3  49d1ec          shr r12, 1
0x1801232c6  418d6c2401      lea ebp, [r12 + 1]
0x1801232cb  4439dd          cmp ebp, r11d
0x1801232ce  0f835c120000    jae 0x180124530
0x1801232d4  6683f825        cmp ax, 0x25
0x1801232d8  7515            jne 0x1801232ef
0x1801232da  0fb75302        movzx edx, word ptr [rbx + 2]
```

---

## `0x1802827b0` (4810B, 1414 insns)
- Direct calls: 0  Indirect: 0  Callers: 2
- Top mnems: `mov=436, xor=232, add=229, ror=224, lea=108`

```asm
0x1802827b0  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x1802827b5  48896c2418      mov qword ptr [rsp + 0x18], rbp
0x1802827ba  4889742420      mov qword ptr [rsp + 0x20], rsi
0x1802827bf  57              push rdi
0x1802827c0  4154            push r12
0x1802827c2  4155            push r13
0x1802827c4  4156            push r14
0x1802827c6  4157            push r15
0x1802827c8  4881ec80000000  sub rsp, 0x80
0x1802827cf  0fb64202        movzx eax, byte ptr [rdx + 2]
0x1802827d3  4c8bf9          mov r15, rcx
0x1802827d6  0fb67a07        movzx edi, byte ptr [rdx + 7]
0x1802827da  498bd9          mov rbx, r9
0x1802827dd  0fb66a0b        movzx ebp, byte ptr [rdx + 0xb]
0x1802827e1  440fb67217      movzx r14d, byte ptr [rdx + 0x17]
0x1802827e6  48894c2470      mov qword ptr [rsp + 0x70], rcx
0x1802827eb  0fb64a0f        movzx ecx, byte ptr [rdx + 0xf]
0x1802827ef  c1e108          shl ecx, 8
0x1802827f2  410fb6f0        movzx esi, r8b
0x1802827f6  440fb64203      movzx r8d, byte ptr [rdx + 3]
0x1802827fb  41c1e008        shl r8d, 8
0x1802827ff  440bc0          or r8d, eax
0x180282802  c1e708          shl edi, 8
0x180282805  0fb64201        movzx eax, byte ptr [rdx + 1]
0x180282809  c1e508          shl ebp, 8
0x18028280c  41c1e608        shl r14d, 8
0x180282810  41c1e008        shl r8d, 8
0x180282814  440bc0          or r8d, eax
0x180282817  0fb602          movzx eax, byte ptr [rdx]
0x18028281a  41c1e008        shl r8d, 8
0x18028281e  440bc0          or r8d, eax
0x180282821  0fb64206        movzx eax, byte ptr [rdx + 6]
0x180282825  0bf8            or edi, eax
0x180282827  448944245c      mov dword ptr [rsp + 0x5c], r8d
0x18028282c  0fb64205        movzx eax, byte ptr [rdx + 5]
0x180282830  c1e708          shl edi, 8
0x180282833  0bf8            or edi, eax
0x180282835  0fb64204        movzx eax, byte ptr [rdx + 4]
0x180282839  c1e708          shl edi, 8
0x18028283c  0bf8            or edi, eax
0x18028283e  0fb6420a        movzx eax, byte ptr [rdx + 0xa]
0x180282842  0be8            or ebp, eax
0x180282844  897c2460        mov dword ptr [rsp + 0x60], edi
0x180282848  0fb64209        movzx eax, byte ptr [rdx + 9]
0x18028284c  c1e508          shl ebp, 8
0x18028284f  0be8            or ebp, eax
0x180282851  0fb64208        movzx eax, byte ptr [rdx + 8]
0x180282855  c1e508          shl ebp, 8
0x180282858  0be8            or ebp, eax
0x18028285a  0fb6420e        movzx eax, byte ptr [rdx + 0xe]
```

---

## `0x180121dd1` (4739B, 1220 insns)
- Direct calls: 26  Indirect: 0  Callers: 0
- Top mnems: `mov=433, cmp=124, add=62, je=49, jmp=48`

```asm
0x180121dd1  4157            push r15
0x180121dd3  4156            push r14
0x180121dd5  4155            push r13
0x180121dd7  4154            push r12
0x180121dd9  56              push rsi
0x180121dda  57              push rdi
0x180121ddb  55              push rbp
0x180121ddc  53              push rbx
0x180121ddd  4881ec08010000  sub rsp, 0x108
0x180121de4  66440f299424f0000000  movapd xmmword ptr [rsp + 0xf0], xmm10
0x180121dee  66440f298c24e0000000  movapd xmmword ptr [rsp + 0xe0], xmm9
0x180121df8  66440f298424d0000000  movapd xmmword ptr [rsp + 0xd0], xmm8
0x180121e02  660f29bc24c0000000  movapd xmmword ptr [rsp + 0xc0], xmm7
0x180121e0b  660f29b424b0000000  movapd xmmword ptr [rsp + 0xb0], xmm6
0x180121e14  488d842468010000  lea rax, [rsp + 0x168]
0x180121e1c  4c8908          mov qword ptr [rax], r9
0x180121e1f  4889442468      mov qword ptr [rsp + 0x68], rax
0x180121e24  48898424a8000000  mov qword ptr [rsp + 0xa8], rax
0x180121e2c  4d85c0          test r8, r8
0x180121e2f  0f847b110000    je 0x180122fb0
0x180121e35  4c89c3          mov rbx, r8
0x180121e38  4989cf          mov r15, rcx
0x180121e3b  c60100          mov byte ptr [rcx], 0
0x180121e3e  48b907135ccf93d0805f  movabs rcx, 0x5f80d093cf5c1307
0x180121e48  4889542460      mov qword ptr [rsp + 0x60], rdx
0x180121e4d  e83e3c0600      call 0x180185a90
0x180121e52  4885c0          test rax, rax
0x180121e55  0f845c110000    je 0x180122fb7
0x180121e5b  4889c7          mov rdi, rax
0x180121e5e  8a03            mov al, byte ptr [rbx]
0x180121e60  84c0            test al, al
0x180121e62  0f8456110000    je 0x180122fbe
0x180121e68  488b542460      mov rdx, qword ptr [rsp + 0x60]
0x180121e6d  89d1            mov ecx, edx
0x180121e6f  f7d9            neg ecx
0x180121e71  48898c2490000000  mov qword ptr [rsp + 0x90], rcx
0x180121e79  4889f9          mov rcx, rdi
0x180121e7c  48f7d1          not rcx
0x180121e7f  48898c2488000000  mov qword ptr [rsp + 0x88], rcx
0x180121e87  660f283561651c00  movapd xmm6, xmmword ptr [rip + 0x1c6561]
0x180121e8f  f20f103d69651c00  movsd xmm7, qword ptr [rip + 0x1c6569]
0x180121e97  f2440f100568651c00  movsd xmm8, qword ptr [rip + 0x1c6568]
0x180121ea0  66450f57c9      xorpd xmm9, xmm9
0x180121ea5  4d89fd          mov r13, r15
0x180121ea8  4c897c2470      mov qword ptr [rsp + 0x70], r15
0x180121ead  4489ee          mov esi, r13d
0x180121eb0  4429fe          sub esi, r15d
0x180121eb3  8d6e01          lea ebp, [rsi + 1]
0x180121eb6  39d5            cmp ebp, edx
0x180121eb8  0f8305110000    jae 0x180122fc3
```

---

## `0x18027efd5` (4526B, 1214 insns)
- Direct calls: 11  Indirect: 2  Callers: 0
- Top mnems: `mov=415, cmp=91, lea=90, add=74, shl=58`

```asm
0x18027efd5  0f29b42490010000  movaps xmmword ptr [rsp + 0x190], xmm6
0x18027efdd  f20f107538      movsd xmm6, qword ptr [rbp + 0x38]
0x18027efe2  8b8d10010000    mov ecx, dword ptr [rbp + 0x110]
0x18027efe8  4c8d45a8        lea r8, [rbp - 0x58]
0x18027efec  488b95f0000000  mov rdx, qword ptr [rbp + 0xf0]
0x18027eff3  b800000000      mov eax, 0
0x18027eff8  894c2438        mov dword ptr [rsp + 0x38], ecx
0x18027effc  418bdf          mov ebx, r15d
0x18027efff  412bdc          sub ebx, r12d
0x18027f002  4d8bcf          mov r9, r15
0x18027f005  498bcd          mov rcx, r13
0x18027f008  0f94c0          sete al
0x18027f00b  89442430        mov dword ptr [rsp + 0x30], eax
0x18027f00f  488b8500010000  mov rax, qword ptr [rbp + 0x100]
0x18027f016  4889442428      mov qword ptr [rsp + 0x28], rax
0x18027f01b  488b442468      mov rax, qword ptr [rsp + 0x68]
0x18027f020  4889442420      mov qword ptr [rsp + 0x20], rax
0x18027f025  ff9580000000    call qword ptr [rbp + 0x80]
0x18027f02b  448be8          mov r13d, eax
0x18027f02e  418bff          mov edi, r15d
0x18027f031  488b4560        mov rax, qword ptr [rbp + 0x60]
0x18027f035  2b7dac          sub edi, dword ptr [rbp - 0x54]
0x18027f038  44896c244c      mov dword ptr [rsp + 0x4c], r13d
0x18027f03d  4885c0          test rax, rax
0x18027f040  747d            je 0x18027f0bf
0x18027f042  48394550        cmp qword ptr [rbp + 0x50], rax
0x18027f046  7377            jae 0x18027f0bf
0x18027f048  8b4d74          mov ecx, dword ptr [rbp + 0x74]
0x18027f04b  3bf9            cmp edi, ecx
0x18027f04d  7225            jb 0x18027f074
0x18027f04f  760d            jbe 0x18027f05e
0x18027f051  8bd7            mov edx, edi
0x18027f053  2bd1            sub edx, ecx
0x18027f055  488d4d48        lea rcx, [rbp + 0x48]
0x18027f059  e8f2eeffff      call 0x18027df50
0x18027f05e  448b442468      mov r8d, dword ptr [rsp + 0x68]
0x18027f063  488d4d48        lea rcx, [rbp + 0x48]
0x18027f067  452bc7          sub r8d, r15d
0x18027f06a  8bd7            mov edx, edi
0x18027f06c  e85fefffff      call 0x18027dfd0
0x18027f071  8b4d74          mov ecx, dword ptr [rbp + 0x74]
0x18027f074  8bd1            mov edx, ecx
0x18027f076  2bd7            sub edx, edi
0x18027f078  3b7d70          cmp edi, dword ptr [rbp + 0x70]
0x18027f07b  7242            jb 0x18027f0bf
0x18027f07d  3bf9            cmp edi, ecx
0x18027f07f  733e            jae 0x18027f0bf
0x18027f081  3b9510010000    cmp edx, dword ptr [rbp + 0x110]
0x18027f087  7236            jb 0x18027f0bf
0x18027f089  488b7c2440      mov rdi, qword ptr [rsp + 0x40]
```

---

## `0x18024cda0` (3725B, 967 insns)
- Direct calls: 13  Indirect: 0  Callers: 0
- Top mnems: `mov=320, cmp=111, add=86, lea=69, sub=47`

```asm
0x18024cda0  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x18024cda5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18024cdaa  55              push rbp
0x18024cdab  56              push rsi
0x18024cdac  57              push rdi
0x18024cdad  4154            push r12
0x18024cdaf  4155            push r13
0x18024cdb1  4156            push r14
0x18024cdb3  4157            push r15
0x18024cdb5  4881ecb0000000  sub rsp, 0xb0
0x18024cdbc  488b4170        mov rax, qword ptr [rcx + 0x70]
0x18024cdc0  4d8bd8          mov r11, r8
0x18024cdc3  4c8b7908        mov r15, qword ptr [rcx + 8]
0x18024cdc7  488bf2          mov rsi, rdx
0x18024cdca  4c8b842410010000  mov r8, qword ptr [rsp + 0x110]
0x18024cdd2  4d8bf1          mov r14, r9
0x18024cdd5  4c8bc9          mov r9, rcx
0x18024cdd8  4889442468      mov qword ptr [rsp + 0x68], rax
0x18024cddd  488b8180000000  mov rax, qword ptr [rcx + 0x80]
0x18024cde4  ba01000000      mov edx, 1
0x18024cde9  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x18024cdef  458bd6          mov r10d, r14d
0x18024cdf2  418b7b04        mov edi, dword ptr [r11 + 4]
0x18024cdf6  4f8d2406        lea r12, [r14 + r8]
0x18024cdfa  452bd7          sub r10d, r15d
0x18024cdfd  d3e2            shl edx, cl
0x18024cdff  418b4918        mov ecx, dword ptr [r9 + 0x18]
0x18024ce03  4d8d6c24f8      lea r13, [r12 - 8]
0x18024ce08  4503d0          add r10d, r8d
0x18024ce0b  4889842488000000  mov qword ptr [rsp + 0x88], rax
0x18024ce13  418bc2          mov eax, r10d
0x18024ce16  4c897c2458      mov qword ptr [rsp + 0x58], r15
0x18024ce1b  442bd2          sub r10d, edx
0x18024ce1e  89bc24f0000000  mov dword ptr [rsp + 0xf0], edi
0x18024ce25  2bc1            sub eax, ecx
0x18024ce27  3bc2            cmp eax, edx
0x18024ce29  418b03          mov eax, dword ptr [r11]
0x18024ce2c  89842408010000  mov dword ptr [rsp + 0x108], eax
0x18024ce33  498b81f8000000  mov rax, qword ptr [r9 + 0xf8]
0x18024ce3a  440f46d1        cmovbe r10d, ecx
0x18024ce3e  4183792800      cmp dword ptr [r9 + 0x28], 0
0x18024ce43  440f45d1        cmovne r10d, ecx
0x18024ce47  4c8b5808        mov r11, qword ptr [rax + 8]
0x18024ce4b  4c8b00          mov r8, qword ptr [rax]
0x18024ce4e  488b9080000000  mov rdx, qword ptr [rax + 0x80]
0x18024ce55  488b5870        mov rbx, qword ptr [rax + 0x70]
0x18024ce59  8ba804010000    mov ebp, dword ptr [rax + 0x104]
0x18024ce5f  418bca          mov ecx, r10d
0x18024ce62  4489542424      mov dword ptr [rsp + 0x24], r10d
0x18024ce67  4903cf          add rcx, r15
```

---

## `0x18024dc30` (3725B, 967 insns)
- Direct calls: 13  Indirect: 0  Callers: 0
- Top mnems: `mov=320, cmp=111, add=86, lea=69, sub=47`

```asm
0x18024dc30  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x18024dc35  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18024dc3a  55              push rbp
0x18024dc3b  56              push rsi
0x18024dc3c  57              push rdi
0x18024dc3d  4154            push r12
0x18024dc3f  4155            push r13
0x18024dc41  4156            push r14
0x18024dc43  4157            push r15
0x18024dc45  4881ecb0000000  sub rsp, 0xb0
0x18024dc4c  488b4170        mov rax, qword ptr [rcx + 0x70]
0x18024dc50  4d8bd8          mov r11, r8
0x18024dc53  4c8b7908        mov r15, qword ptr [rcx + 8]
0x18024dc57  488bf2          mov rsi, rdx
0x18024dc5a  4c8b842410010000  mov r8, qword ptr [rsp + 0x110]
0x18024dc62  4d8bf1          mov r14, r9
0x18024dc65  4c8bc9          mov r9, rcx
0x18024dc68  4889442468      mov qword ptr [rsp + 0x68], rax
0x18024dc6d  488b8180000000  mov rax, qword ptr [rcx + 0x80]
0x18024dc74  ba01000000      mov edx, 1
0x18024dc79  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x18024dc7f  458bd6          mov r10d, r14d
0x18024dc82  418b7b04        mov edi, dword ptr [r11 + 4]
0x18024dc86  4f8d2406        lea r12, [r14 + r8]
0x18024dc8a  452bd7          sub r10d, r15d
0x18024dc8d  d3e2            shl edx, cl
0x18024dc8f  418b4918        mov ecx, dword ptr [r9 + 0x18]
0x18024dc93  4d8d6c24f8      lea r13, [r12 - 8]
0x18024dc98  4503d0          add r10d, r8d
0x18024dc9b  4889842488000000  mov qword ptr [rsp + 0x88], rax
0x18024dca3  418bc2          mov eax, r10d
0x18024dca6  4c897c2458      mov qword ptr [rsp + 0x58], r15
0x18024dcab  442bd2          sub r10d, edx
0x18024dcae  89bc24f0000000  mov dword ptr [rsp + 0xf0], edi
0x18024dcb5  2bc1            sub eax, ecx
0x18024dcb7  3bc2            cmp eax, edx
0x18024dcb9  418b03          mov eax, dword ptr [r11]
0x18024dcbc  89842408010000  mov dword ptr [rsp + 0x108], eax
0x18024dcc3  498b81f8000000  mov rax, qword ptr [r9 + 0xf8]
0x18024dcca  440f46d1        cmovbe r10d, ecx
0x18024dcce  4183792800      cmp dword ptr [r9 + 0x28], 0
0x18024dcd3  440f45d1        cmovne r10d, ecx
0x18024dcd7  4c8b5808        mov r11, qword ptr [rax + 8]
0x18024dcdb  4c8b00          mov r8, qword ptr [rax]
0x18024dcde  488b9080000000  mov rdx, qword ptr [rax + 0x80]
0x18024dce5  488b5870        mov rbx, qword ptr [rax + 0x70]
0x18024dce9  8ba804010000    mov ebp, dword ptr [rax + 0x104]
0x18024dcef  418bca          mov ecx, r10d
0x18024dcf2  4489542424      mov dword ptr [rsp + 0x24], r10d
0x18024dcf7  4903cf          add rcx, r15
```

---

## `0x18024eac0` (3725B, 967 insns)
- Direct calls: 13  Indirect: 0  Callers: 0
- Top mnems: `mov=320, cmp=111, add=86, lea=69, sub=47`

```asm
0x18024eac0  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x18024eac5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18024eaca  55              push rbp
0x18024eacb  56              push rsi
0x18024eacc  57              push rdi
0x18024eacd  4154            push r12
0x18024eacf  4155            push r13
0x18024ead1  4156            push r14
0x18024ead3  4157            push r15
0x18024ead5  4881ecb0000000  sub rsp, 0xb0
0x18024eadc  488b4170        mov rax, qword ptr [rcx + 0x70]
0x18024eae0  4d8bd8          mov r11, r8
0x18024eae3  4c8b7908        mov r15, qword ptr [rcx + 8]
0x18024eae7  488bf2          mov rsi, rdx
0x18024eaea  4c8b842410010000  mov r8, qword ptr [rsp + 0x110]
0x18024eaf2  4d8bf1          mov r14, r9
0x18024eaf5  4c8bc9          mov r9, rcx
0x18024eaf8  4889442468      mov qword ptr [rsp + 0x68], rax
0x18024eafd  488b8180000000  mov rax, qword ptr [rcx + 0x80]
0x18024eb04  ba01000000      mov edx, 1
0x18024eb09  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x18024eb0f  458bd6          mov r10d, r14d
0x18024eb12  418b7b04        mov edi, dword ptr [r11 + 4]
0x18024eb16  4f8d2406        lea r12, [r14 + r8]
0x18024eb1a  452bd7          sub r10d, r15d
0x18024eb1d  d3e2            shl edx, cl
0x18024eb1f  418b4918        mov ecx, dword ptr [r9 + 0x18]
0x18024eb23  4d8d6c24f8      lea r13, [r12 - 8]
0x18024eb28  4503d0          add r10d, r8d
0x18024eb2b  4889842488000000  mov qword ptr [rsp + 0x88], rax
0x18024eb33  418bc2          mov eax, r10d
0x18024eb36  4c897c2458      mov qword ptr [rsp + 0x58], r15
0x18024eb3b  442bd2          sub r10d, edx
0x18024eb3e  89bc24f0000000  mov dword ptr [rsp + 0xf0], edi
0x18024eb45  2bc1            sub eax, ecx
0x18024eb47  3bc2            cmp eax, edx
0x18024eb49  418b03          mov eax, dword ptr [r11]
0x18024eb4c  89842408010000  mov dword ptr [rsp + 0x108], eax
0x18024eb53  498b81f8000000  mov rax, qword ptr [r9 + 0xf8]
0x18024eb5a  440f46d1        cmovbe r10d, ecx
0x18024eb5e  4183792800      cmp dword ptr [r9 + 0x28], 0
0x18024eb63  440f45d1        cmovne r10d, ecx
0x18024eb67  4c8b5808        mov r11, qword ptr [rax + 8]
0x18024eb6b  4c8b00          mov r8, qword ptr [rax]
0x18024eb6e  488b9080000000  mov rdx, qword ptr [rax + 0x80]
0x18024eb75  488b5870        mov rbx, qword ptr [rax + 0x70]
0x18024eb79  8ba804010000    mov ebp, dword ptr [rax + 0x104]
0x18024eb7f  418bca          mov ecx, r10d
0x18024eb82  4489542424      mov dword ptr [rsp + 0x24], r10d
0x18024eb87  4903cf          add rcx, r15
```

---

## `0x18025ea60` (3715B, 1055 insns)
- Direct calls: 37  Indirect: 0  Callers: 0
- Top mnems: `mov=409, cmp=98, sub=80, lea=67, jmp=51`

```asm
0x18025ea60  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18025ea65  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18025ea6a  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18025ea6f  55              push rbp
0x18025ea70  53              push rbx
0x18025ea71  56              push rsi
0x18025ea72  57              push rdi
0x18025ea73  4154            push r12
0x18025ea75  4155            push r13
0x18025ea77  4156            push r14
0x18025ea79  4157            push r15
0x18025ea7b  488d6c24e9      lea rbp, [rsp - 0x17]
0x18025ea80  4881ec98000000  sub rsp, 0x98
0x18025ea87  448b5118        mov r10d, dword ptr [rcx + 0x18]
0x18025ea8b  4c8bf1          mov r14, rcx
0x18025ea8e  488b757f        mov rsi, qword ptr [rbp + 0x7f]
0x18025ea92  4d8be9          mov r13, r9
0x18025ea95  4903f5          add rsi, r13
0x18025ea98  448955a7        mov dword ptr [rbp - 0x59], r10d
0x18025ea9c  4d8bc8          mov r9, r8
0x18025ea9f  488975f7        mov qword ptr [rbp - 9], rsi
0x18025eaa3  498b5610        mov rdx, qword ptr [r14 + 0x10]
0x18025eaa7  4c8b4108        mov r8, qword ptr [rcx + 8]
0x18025eaab  488955df        mov qword ptr [rbp - 0x21], rdx
0x18025eaaf  4c8d5ef0        lea r11, [rsi - 0x10]
0x18025eab3  4c8945b7        mov qword ptr [rbp - 0x49], r8
0x18025eab7  4a8d0412        lea rax, [rdx + r10]
0x18025eabb  488945ef        mov qword ptr [rbp - 0x11], rax
0x18025eabf  4b8d0c02        lea rcx, [r10 + r8]
0x18025eac3  418b461c        mov eax, dword ptr [r14 + 0x1c]
0x18025eac7  4803c2          add rax, rdx
0x18025eaca  48894de7        mov qword ptr [rbp - 0x19], rcx
0x18025eace  488945ff        mov qword ptr [rbp - 1], rax
0x18025ead2  ba04000000      mov edx, 4
0x18025ead7  418b8600010000  mov eax, dword ptr [r14 + 0x100]
0x18025eade  8945db          mov dword ptr [rbp - 0x25], eax
0x18025eae1  418b8610010000  mov eax, dword ptr [r14 + 0x110]
0x18025eae8  83f806          cmp eax, 6
0x18025eaeb  730a            jae 0x18025eaf7
0x18025eaed  3bc2            cmp eax, edx
0x18025eaef  0f42c2          cmovb eax, edx
0x18025eaf2  8945ab          mov dword ptr [rbp - 0x55], eax
0x18025eaf5  eb07            jmp 0x18025eafe
0x18025eaf7  c745ab06000000  mov dword ptr [rbp - 0x55], 6
0x18025eafe  458ba60c010000  mov r12d, dword ptr [r14 + 0x10c]
0x18025eb05  4183fc06        cmp r12d, 6
0x18025eb09  7309            jae 0x18025eb14
0x18025eb0b  443be2          cmp r12d, edx
0x18025eb0e  440f42e2        cmovb r12d, edx
0x18025eb12  eb06            jmp 0x18025eb1a
```

---

## `0x18025a590` (3713B, 1065 insns)
- Direct calls: 29  Indirect: 0  Callers: 0
- Top mnems: `mov=343, cmp=105, lea=80, sub=67, jmp=51`

```asm
0x18025a590  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18025a595  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18025a59a  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18025a59f  48894c2408      mov qword ptr [rsp + 8], rcx
0x18025a5a4  55              push rbp
0x18025a5a5  53              push rbx
0x18025a5a6  56              push rsi
0x18025a5a7  57              push rdi
0x18025a5a8  4154            push r12
0x18025a5aa  4155            push r13
0x18025a5ac  4156            push r14
0x18025a5ae  4157            push r15
0x18025a5b0  488d6c24e9      lea rbp, [rsp - 0x17]
0x18025a5b5  4881ec88000000  sub rsp, 0x88
0x18025a5bc  488b5108        mov rdx, qword ptr [rcx + 8]
0x18025a5c0  4c8be9          mov r13, rcx
0x18025a5c3  448b5118        mov r10d, dword ptr [rcx + 0x18]
0x18025a5c7  4d8be1          mov r12, r9
0x18025a5ca  4c8b757f        mov r14, qword ptr [rbp + 0x7f]
0x18025a5ce  4d03f1          add r14, r9
0x18025a5d1  488955ef        mov qword ptr [rbp - 0x11], rdx
0x18025a5d5  418b8510010000  mov eax, dword ptr [r13 + 0x110]
0x18025a5dc  41b904000000    mov r9d, 4
0x18025a5e2  4c8975ff        mov qword ptr [rbp - 1], r14
0x18025a5e6  4a8d0c12        lea rcx, [rdx + r10]
0x18025a5ea  48894df7        mov qword ptr [rbp - 9], rcx
0x18025a5ee  83f806          cmp eax, 6
0x18025a5f1  730c            jae 0x18025a5ff
0x18025a5f3  413bc1          cmp eax, r9d
0x18025a5f6  410f42c1        cmovb eax, r9d
0x18025a5fa  89457f          mov dword ptr [rbp + 0x7f], eax
0x18025a5fd  eb07            jmp 0x18025a606
0x18025a5ff  c7457f06000000  mov dword ptr [rbp + 0x7f], 6
0x18025a606  458bbd0c010000  mov r15d, dword ptr [r13 + 0x10c]
0x18025a60d  4183ff06        cmp r15d, 6
0x18025a611  7309            jae 0x18025a61c
0x18025a613  453bf9          cmp r15d, r9d
0x18025a616  450f42f9        cmovb r15d, r9d
0x18025a61a  eb06            jmp 0x18025a622
0x18025a61c  41bf06000000    mov r15d, 6
0x18025a622  458b5804        mov r11d, dword ptr [r8 + 4]
0x18025a626  33f6            xor esi, esi
0x18025a628  418b38          mov edi, dword ptr [r8]
0x18025a62b  443be1          cmp r12d, ecx
0x18025a62e  418b8d00010000  mov ecx, dword ptr [r13 + 0x100]
0x18025a635  8bc6            mov eax, esi
0x18025a637  0f94c0          sete al
0x18025a63a  44897dbf        mov dword ptr [rbp - 0x41], r15d
0x18025a63e  41b801000000    mov r8d, 1
0x18025a644  897dcf          mov dword ptr [rbp - 0x31], edi
```

---

## `0x180175e39` (3711B, 1078 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=274, add=263, xor=209, imul=69, rol=64`

```asm
0x180175e39  4157            push r15
0x180175e3b  4156            push r14
0x180175e3d  4155            push r13
0x180175e3f  4154            push r12
0x180175e41  56              push rsi
0x180175e42  57              push rdi
0x180175e43  55              push rbp
0x180175e44  53              push rbx
0x180175e45  4881ecb8000000  sub rsp, 0xb8
0x180175e4c  4989cf          mov r15, rcx
0x180175e4f  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180175e59  490fafc1        imul rax, r9
0x180175e5d  4989c2          mov r10, rax
0x180175e60  49c1ea20        shr r10, 0x20
0x180175e64  4889c1          mov rcx, rax
0x180175e67  48c1e93c        shr rcx, 0x3c
0x180175e6b  49d3ea          shr r10, cl
0x180175e6e  4431d0          xor eax, r10d
0x180175e71  69c0eb113113    imul eax, eax, 0x133111eb
0x180175e77  4131c1          xor r9d, eax
0x180175e7a  410fb67802      movzx edi, byte ptr [r8 + 2]
0x180175e7f  456bd178        imul r10d, r9d, 0x78
0x180175e83  4c898c2490000000  mov qword ptr [rsp + 0x90], r9
0x180175e8b  4489d1          mov ecx, r10d
0x180175e8e  d3e7            shl edi, cl
0x180175e90  450fb65803      movzx r11d, byte ptr [r8 + 3]
0x180175e95  416bc1ab        imul eax, r9d, -0x55
0x180175e99  34ea            xor al, 0xea
0x180175e9b  89c1            mov ecx, eax
0x180175e9d  41d3e3          shl r11d, cl
0x180175ea0  44895c2434      mov dword ptr [rsp + 0x34], r11d
0x180175ea5  410fb65806      movzx ebx, byte ptr [r8 + 6]
0x180175eaa  4489d1          mov ecx, r10d
0x180175ead  d3e3            shl ebx, cl
0x180175eaf  450fb64807      movzx r9d, byte ptr [r8 + 7]
0x180175eb4  89c1            mov ecx, eax
0x180175eb6  41d3e1          shl r9d, cl
0x180175eb9  44890c24        mov dword ptr [rsp], r9d
0x180175ebd  410fb6700a      movzx esi, byte ptr [r8 + 0xa]
0x180175ec2  4489d1          mov ecx, r10d
0x180175ec5  d3e6            shl esi, cl
0x180175ec7  450fb6480b      movzx r9d, byte ptr [r8 + 0xb]
0x180175ecc  89c1            mov ecx, eax
0x180175ece  41d3e1          shl r9d, cl
0x180175ed1  44894c2418      mov dword ptr [rsp + 0x18], r9d
0x180175ed6  450fb6600e      movzx r12d, byte ptr [r8 + 0xe]
0x180175edb  4489d1          mov ecx, r10d
0x180175ede  41d3e4          shl r12d, cl
0x180175ee1  450fb6480f      movzx r9d, byte ptr [r8 + 0xf]
0x180175ee6  89c1            mov ecx, eax
```

---

## `0x18024bf40` (3667B, 960 insns)
- Direct calls: 13  Indirect: 0  Callers: 0
- Top mnems: `mov=318, cmp=111, add=86, lea=68, sub=47`

```asm
0x18024bf40  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x18024bf45  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18024bf4a  55              push rbp
0x18024bf4b  56              push rsi
0x18024bf4c  57              push rdi
0x18024bf4d  4154            push r12
0x18024bf4f  4155            push r13
0x18024bf51  4156            push r14
0x18024bf53  4157            push r15
0x18024bf55  4881ecb0000000  sub rsp, 0xb0
0x18024bf5c  488b4170        mov rax, qword ptr [rcx + 0x70]
0x18024bf60  4d8bd8          mov r11, r8
0x18024bf63  4c8b7908        mov r15, qword ptr [rcx + 8]
0x18024bf67  488bf2          mov rsi, rdx
0x18024bf6a  4c8b842410010000  mov r8, qword ptr [rsp + 0x110]
0x18024bf72  4d8bf1          mov r14, r9
0x18024bf75  4c8bc9          mov r9, rcx
0x18024bf78  4889442460      mov qword ptr [rsp + 0x60], rax
0x18024bf7d  488b8180000000  mov rax, qword ptr [rcx + 0x80]
0x18024bf84  ba01000000      mov edx, 1
0x18024bf89  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x18024bf8f  458bd6          mov r10d, r14d
0x18024bf92  418b7b04        mov edi, dword ptr [r11 + 4]
0x18024bf96  4f8d2406        lea r12, [r14 + r8]
0x18024bf9a  452bd7          sub r10d, r15d
0x18024bf9d  d3e2            shl edx, cl
0x18024bf9f  418b4918        mov ecx, dword ptr [r9 + 0x18]
0x18024bfa3  4d8d6c24f8      lea r13, [r12 - 8]
0x18024bfa8  4503d0          add r10d, r8d
0x18024bfab  4889842480000000  mov qword ptr [rsp + 0x80], rax
0x18024bfb3  418bc2          mov eax, r10d
0x18024bfb6  4c897c2450      mov qword ptr [rsp + 0x50], r15
0x18024bfbb  442bd2          sub r10d, edx
0x18024bfbe  89bc24f0000000  mov dword ptr [rsp + 0xf0], edi
0x18024bfc5  2bc1            sub eax, ecx
0x18024bfc7  3bc2            cmp eax, edx
0x18024bfc9  418b03          mov eax, dword ptr [r11]
0x18024bfcc  89842408010000  mov dword ptr [rsp + 0x108], eax
0x18024bfd3  498b81f8000000  mov rax, qword ptr [r9 + 0xf8]
0x18024bfda  440f46d1        cmovbe r10d, ecx
0x18024bfde  4183792800      cmp dword ptr [r9 + 0x28], 0
0x18024bfe3  440f45d1        cmovne r10d, ecx
0x18024bfe7  4c8b5808        mov r11, qword ptr [rax + 8]
0x18024bfeb  4c8b00          mov r8, qword ptr [rax]
0x18024bfee  488b9080000000  mov rdx, qword ptr [rax + 0x80]
0x18024bff5  488b5870        mov rbx, qword ptr [rax + 0x70]
0x18024bff9  8ba804010000    mov ebp, dword ptr [rax + 0x104]
0x18024bfff  418bca          mov ecx, r10d
0x18024c002  4489542424      mov dword ptr [rsp + 0x24], r10d
0x18024c007  4903cf          add rcx, r15
```

---

## `0x18024f950` (3654B, 896 insns)
- Direct calls: 18  Indirect: 0  Callers: 4
- Top mnems: `mov=350, cmp=80, lea=61, sub=54, add=51`

```asm
0x18024f950  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x18024f955  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18024f95a  55              push rbp
0x18024f95b  56              push rsi
0x18024f95c  57              push rdi
0x18024f95d  4154            push r12
0x18024f95f  4155            push r13
0x18024f961  4156            push r14
0x18024f963  4157            push r15
0x18024f965  4881ecb0000000  sub rsp, 0xb0
0x18024f96c  4c8b6908        mov r13, qword ptr [rcx + 8]
0x18024f970  4c8bd1          mov r10, rcx
0x18024f973  488b4170        mov rax, qword ptr [rcx + 0x70]
0x18024f977  488bf2          mov rsi, rdx
0x18024f97a  4c8bb980000000  mov r15, qword ptr [rcx + 0x80]
0x18024f981  498bf9          mov rdi, r9
0x18024f984  448b9908010000  mov r11d, dword ptr [rcx + 0x108]
0x18024f98b  8bdf            mov ebx, edi
0x18024f98d  448b8904010000  mov r9d, dword ptr [rcx + 0x104]
0x18024f994  412bdd          sub ebx, r13d
0x18024f997  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x18024f99d  ba01000000      mov edx, 1
0x18024f9a2  4c8b842410010000  mov r8, qword ptr [rsp + 0x110]
0x18024f9aa  488bef          mov rbp, rdi
0x18024f9ad  d3e2            shl edx, cl
0x18024f9af  4103d8          add ebx, r8d
0x18024f9b2  418b4a1c        mov ecx, dword ptr [r10 + 0x1c]
0x18024f9b6  4889842488000000  mov qword ptr [rsp + 0x88], rax
0x18024f9be  4e8d3407        lea r14, [rdi + r8]
0x18024f9c2  4c896c2458      mov qword ptr [rsp + 0x58], r13
0x18024f9c7  498d46f8        lea rax, [r14 - 8]
0x18024f9cb  4c897c2440      mov qword ptr [rsp + 0x40], r15
0x18024f9d0  4889842498000000  mov qword ptr [rsp + 0x98], rax
0x18024f9d8  8bc3            mov eax, ebx
0x18024f9da  2bda            sub ebx, edx
0x18024f9dc  4c89742438      mov qword ptr [rsp + 0x38], r14
0x18024f9e1  2bc1            sub eax, ecx
0x18024f9e3  3bc2            cmp eax, edx
0x18024f9e5  8bd3            mov edx, ebx
0x18024f9e7  0f46d1          cmovbe edx, ecx
0x18024f9ea  41837a2800      cmp dword ptr [r10 + 0x28], 0
0x18024f9ef  0f45d1          cmovne edx, ecx
0x18024f9f2  41395218        cmp dword ptr [r10 + 0x18], edx
0x18024f9f6  448be2          mov r12d, edx
0x18024f9f9  8bda            mov ebx, edx
0x18024f9fb  450f476218      cmova r12d, dword ptr [r10 + 0x18]
0x18024fa00  418bc4          mov eax, r12d
0x18024fa03  89542448        mov dword ptr [rsp + 0x48], edx
0x18024fa07  4489642430      mov dword ptr [rsp + 0x30], r12d
0x18024fa0c  4b8d0c2c        lea rcx, [r12 + r13]
```

---

## `0x18025bd00` (3435B, 979 insns)
- Direct calls: 37  Indirect: 0  Callers: 0
- Top mnems: `mov=378, cmp=85, sub=78, lea=66, jmp=53`

```asm
0x18025bd00  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18025bd05  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18025bd0a  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18025bd0f  48894c2408      mov qword ptr [rsp + 8], rcx
0x18025bd14  55              push rbp
0x18025bd15  53              push rbx
0x18025bd16  56              push rsi
0x18025bd17  57              push rdi
0x18025bd18  4154            push r12
0x18025bd1a  4155            push r13
0x18025bd1c  4156            push r14
0x18025bd1e  4157            push r15
0x18025bd20  488d6c24e9      lea rbp, [rsp - 0x17]
0x18025bd25  4881ec98000000  sub rsp, 0x98
0x18025bd2c  4c8b7d7f        mov r15, qword ptr [rbp + 0x7f]
0x18025bd30  4c8be9          mov r13, rcx
0x18025bd33  4d03f9          add r15, r9
0x18025bd36  4d8bd9          mov r11, r9
0x18025bd39  4c897df7        mov qword ptr [rbp - 9], r15
0x18025bd3d  41ba04000000    mov r10d, 4
0x18025bd43  4d8b7508        mov r14, qword ptr [r13 + 8]
0x18025bd47  418b5518        mov edx, dword ptr [r13 + 0x18]
0x18025bd4b  498d4ff0        lea rcx, [r15 - 0x10]
0x18025bd4f  418b8510010000  mov eax, dword ptr [r13 + 0x110]
0x18025bd56  4c8975cf        mov qword ptr [rbp - 0x31], r14
0x18025bd5a  8955af          mov dword ptr [rbp - 0x51], edx
0x18025bd5d  4d8d0c16        lea r9, [r14 + rdx]
0x18025bd61  4c894de7        mov qword ptr [rbp - 0x19], r9
0x18025bd65  83f806          cmp eax, 6
0x18025bd68  730c            jae 0x18025bd76
0x18025bd6a  413bc2          cmp eax, r10d
0x18025bd6d  410f42c2        cmovb eax, r10d
0x18025bd71  8945b3          mov dword ptr [rbp - 0x4d], eax
0x18025bd74  eb07            jmp 0x18025bd7d
0x18025bd76  c745b306000000  mov dword ptr [rbp - 0x4d], 6
0x18025bd7d  458ba50c010000  mov r12d, dword ptr [r13 + 0x10c]
0x18025bd84  4183fc06        cmp r12d, 6
0x18025bd88  7309            jae 0x18025bd93
0x18025bd8a  453be2          cmp r12d, r10d
0x18025bd8d  450f42e2        cmovb r12d, r10d
0x18025bd91  eb06            jmp 0x18025bd99
0x18025bd93  41bc06000000    mov r12d, 6
0x18025bd99  418b00          mov eax, dword ptr [r8]
0x18025bd9c  458b4004        mov r8d, dword ptr [r8 + 4]
0x18025bda0  498b7d70        mov rdi, qword ptr [r13 + 0x70]
0x18025bda4  498b7538        mov rsi, qword ptr [r13 + 0x38]
0x18025bda8  8945a7          mov dword ptr [rbp - 0x59], eax
0x18025bdab  498b85f8000000  mov rax, qword ptr [r13 + 0xf8]
0x18025bdb2  448945c3        mov dword ptr [rbp - 0x3d], r8d
0x18025bdb6  4489657f        mov dword ptr [rbp + 0x7f], r12d
```

---

## `0x18025d350` (3435B, 979 insns)
- Direct calls: 37  Indirect: 0  Callers: 0
- Top mnems: `mov=378, cmp=85, sub=78, lea=66, jmp=53`

```asm
0x18025d350  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18025d355  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18025d35a  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18025d35f  48894c2408      mov qword ptr [rsp + 8], rcx
0x18025d364  55              push rbp
0x18025d365  53              push rbx
0x18025d366  56              push rsi
0x18025d367  57              push rdi
0x18025d368  4154            push r12
0x18025d36a  4155            push r13
0x18025d36c  4156            push r14
0x18025d36e  4157            push r15
0x18025d370  488d6c24e9      lea rbp, [rsp - 0x17]
0x18025d375  4881ec98000000  sub rsp, 0x98
0x18025d37c  4c8b7d7f        mov r15, qword ptr [rbp + 0x7f]
0x18025d380  4c8be9          mov r13, rcx
0x18025d383  4d03f9          add r15, r9
0x18025d386  4d8bd9          mov r11, r9
0x18025d389  4c897df7        mov qword ptr [rbp - 9], r15
0x18025d38d  41ba04000000    mov r10d, 4
0x18025d393  4d8b7508        mov r14, qword ptr [r13 + 8]
0x18025d397  418b5518        mov edx, dword ptr [r13 + 0x18]
0x18025d39b  498d4ff0        lea rcx, [r15 - 0x10]
0x18025d39f  418b8510010000  mov eax, dword ptr [r13 + 0x110]
0x18025d3a6  4c8975cf        mov qword ptr [rbp - 0x31], r14
0x18025d3aa  8955af          mov dword ptr [rbp - 0x51], edx
0x18025d3ad  4d8d0c16        lea r9, [r14 + rdx]
0x18025d3b1  4c894de7        mov qword ptr [rbp - 0x19], r9
0x18025d3b5  83f806          cmp eax, 6
0x18025d3b8  730c            jae 0x18025d3c6
0x18025d3ba  413bc2          cmp eax, r10d
0x18025d3bd  410f42c2        cmovb eax, r10d
0x18025d3c1  8945b3          mov dword ptr [rbp - 0x4d], eax
0x18025d3c4  eb07            jmp 0x18025d3cd
0x18025d3c6  c745b306000000  mov dword ptr [rbp - 0x4d], 6
0x18025d3cd  458ba50c010000  mov r12d, dword ptr [r13 + 0x10c]
0x18025d3d4  4183fc06        cmp r12d, 6
0x18025d3d8  7309            jae 0x18025d3e3
0x18025d3da  453be2          cmp r12d, r10d
0x18025d3dd  450f42e2        cmovb r12d, r10d
0x18025d3e1  eb06            jmp 0x18025d3e9
0x18025d3e3  41bc06000000    mov r12d, 6
0x18025d3e9  418b00          mov eax, dword ptr [r8]
0x18025d3ec  458b4004        mov r8d, dword ptr [r8 + 4]
0x18025d3f0  498b7d70        mov rdi, qword ptr [r13 + 0x70]
0x18025d3f4  498b7538        mov rsi, qword ptr [r13 + 0x38]
0x18025d3f8  8945a7          mov dword ptr [rbp - 0x59], eax
0x18025d3fb  498b85f8000000  mov rax, qword ptr [r13 + 0xf8]
0x18025d402  448945c3        mov dword ptr [rbp - 0x3d], r8d
0x18025d406  4489657f        mov dword ptr [rbp + 0x7f], r12d
```

---

## `0x180258ea0` (3314B, 876 insns)
- Direct calls: 26  Indirect: 0  Callers: 0
- Top mnems: `mov=343, cmp=79, sub=64, lea=57, jmp=40`

```asm
0x180258ea0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x180258ea5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x180258eaa  4889542410      mov qword ptr [rsp + 0x10], rdx
0x180258eaf  53              push rbx
0x180258eb0  55              push rbp
0x180258eb1  56              push rsi
0x180258eb2  57              push rdi
0x180258eb3  4154            push r12
0x180258eb5  4155            push r13
0x180258eb7  4156            push r14
0x180258eb9  4157            push r15
0x180258ebb  4881ec88000000  sub rsp, 0x88
0x180258ec2  8b5118          mov edx, dword ptr [rcx + 0x18]
0x180258ec5  488be9          mov rbp, rcx
0x180258ec8  488b4108        mov rax, qword ptr [rcx + 8]
0x180258ecc  4d8be1          mov r12, r9
0x180258ecf  488bb424f0000000  mov rsi, qword ptr [rsp + 0xf0]
0x180258ed7  4d8bc8          mov r9, r8
0x180258eda  4889442440      mov qword ptr [rsp + 0x40], rax
0x180258edf  4903f4          add rsi, r12
0x180258ee2  4c8b4510        mov r8, qword ptr [rbp + 0x10]
0x180258ee6  8bc2            mov eax, edx
0x180258ee8  89542434        mov dword ptr [rsp + 0x34], edx
0x180258eec  488b542440      mov rdx, qword ptr [rsp + 0x40]
0x180258ef1  4c89442458      mov qword ptr [rsp + 0x58], r8
0x180258ef6  4c8d6ef0        lea r13, [rsi - 0x10]
0x180258efa  4889742470      mov qword ptr [rsp + 0x70], rsi
0x180258eff  488d0c10        lea rcx, [rax + rdx]
0x180258f03  4903c0          add rax, r8
0x180258f06  4889442468      mov qword ptr [rsp + 0x68], rax
0x180258f0b  8b451c          mov eax, dword ptr [rbp + 0x1c]
0x180258f0e  4903c0          add rax, r8
0x180258f11  48894c2460      mov qword ptr [rsp + 0x60], rcx
0x180258f16  4889442478      mov qword ptr [rsp + 0x78], rax
0x180258f1b  41b804000000    mov r8d, 4
0x180258f21  8b8500010000    mov eax, dword ptr [rbp + 0x100]
0x180258f27  89442450        mov dword ptr [rsp + 0x50], eax
0x180258f2b  8b8510010000    mov eax, dword ptr [rbp + 0x110]
0x180258f31  83f806          cmp eax, 6
0x180258f34  730d            jae 0x180258f43
0x180258f36  413bc0          cmp eax, r8d
0x180258f39  410f42c0        cmovb eax, r8d
0x180258f3d  89442430        mov dword ptr [rsp + 0x30], eax
0x180258f41  eb08            jmp 0x180258f4b
0x180258f43  c744243006000000  mov dword ptr [rsp + 0x30], 6
0x180258f4b  448bbd0c010000  mov r15d, dword ptr [rbp + 0x10c]
0x180258f52  4183ff06        cmp r15d, 6
0x180258f56  7309            jae 0x180258f61
0x180258f58  453bf8          cmp r15d, r8d
0x180258f5b  450f42f8        cmovb r15d, r8d
```

---

## `0x18027e1d7` (3238B, 854 insns)
- Direct calls: 9  Indirect: 2  Callers: 0
- Top mnems: `mov=298, lea=73, cmp=72, add=46, jmp=35`

```asm
0x18027e1d7  0f29b42420010000  movaps xmmword ptr [rsp + 0x120], xmm6
0x18027e1df  f20f1075d0      movsd xmm6, qword ptr [rbp - 0x30]
0x18027e1e4  0f1f4000        nop dword ptr [rax]
0x18027e1e8  0f1f840000000000  nop dword ptr [rax + rax]
0x18027e1f0  488b9580000000  mov rdx, qword ptr [rbp + 0x80]
0x18027e1f7  4c8d4580        lea r8, [rbp - 0x80]
0x18027e1fb  b800000000      mov eax, 0
0x18027e200  44897c2438      mov dword ptr [rsp + 0x38], r15d
0x18027e205  418bfd          mov edi, r13d
0x18027e208  4d8bcd          mov r9, r13
0x18027e20b  412bfe          sub edi, r14d
0x18027e20e  4c8b7598        mov r14, qword ptr [rbp - 0x68]
0x18027e212  498bce          mov rcx, r14
0x18027e215  0f94c0          sete al
0x18027e218  89442430        mov dword ptr [rsp + 0x30], eax
0x18027e21c  488b8590000000  mov rax, qword ptr [rbp + 0x90]
0x18027e223  4889442428      mov qword ptr [rsp + 0x28], rax
0x18027e228  488b442458      mov rax, qword ptr [rsp + 0x58]
0x18027e22d  4889442420      mov qword ptr [rsp + 0x20], rax
0x18027e232  ff5518          call qword ptr [rbp + 0x18]
0x18027e235  448bf8          mov r15d, eax
0x18027e238  418bdd          mov ebx, r13d
0x18027e23b  488b45f8        mov rax, qword ptr [rbp - 8]
0x18027e23f  2b5d84          sub ebx, dword ptr [rbp - 0x7c]
0x18027e242  44897c2444      mov dword ptr [rsp + 0x44], r15d
0x18027e247  4885c0          test rax, rax
0x18027e24a  747b            je 0x18027e2c7
0x18027e24c  483945e8        cmp qword ptr [rbp - 0x18], rax
0x18027e250  7375            jae 0x18027e2c7
0x18027e252  8b4d0c          mov ecx, dword ptr [rbp + 0xc]
0x18027e255  3bd9            cmp ebx, ecx
0x18027e257  7225            jb 0x18027e27e
0x18027e259  760d            jbe 0x18027e268
0x18027e25b  8bd3            mov edx, ebx
0x18027e25d  2bd1            sub edx, ecx
0x18027e25f  488d4de0        lea rcx, [rbp - 0x20]
0x18027e263  e8e8fcffff      call 0x18027df50
0x18027e268  448b442458      mov r8d, dword ptr [rsp + 0x58]
0x18027e26d  488d4de0        lea rcx, [rbp - 0x20]
0x18027e271  452bc5          sub r8d, r13d
0x18027e274  8bd3            mov edx, ebx
0x18027e276  e855fdffff      call 0x18027dfd0
0x18027e27b  8b4d0c          mov ecx, dword ptr [rbp + 0xc]
0x18027e27e  8bd1            mov edx, ecx
0x18027e280  2bd3            sub edx, ebx
0x18027e282  3b5d08          cmp ebx, dword ptr [rbp + 8]
0x18027e285  7240            jb 0x18027e2c7
0x18027e287  3bd9            cmp ebx, ecx
0x18027e289  8b9da0000000    mov ebx, dword ptr [rbp + 0xa0]
0x18027e28f  733c            jae 0x18027e2cd
```

---

## `0x180255460` (3157B, 863 insns)
- Direct calls: 20  Indirect: 0  Callers: 0
- Top mnems: `mov=276, cmp=86, lea=61, sub=55, add=42`

```asm
0x180255460  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x180255465  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18025546a  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18025546f  53              push rbx
0x180255470  55              push rbp
0x180255471  56              push rsi
0x180255472  57              push rdi
0x180255473  4154            push r12
0x180255475  4155            push r13
0x180255477  4156            push r14
0x180255479  4157            push r15
0x18025547b  4883ec68        sub rsp, 0x68
0x18025547f  488b5108        mov rdx, qword ptr [rcx + 8]
0x180255483  4c8bf1          mov r14, rcx
0x180255486  448b5118        mov r10d, dword ptr [rcx + 0x18]
0x18025548a  4d8bd9          mov r11, r9
0x18025548d  488bac24d0000000  mov rbp, qword ptr [rsp + 0xd0]
0x180255495  b804000000      mov eax, 4
0x18025549a  4903e9          add rbp, r9
0x18025549d  4889542440      mov qword ptr [rsp + 0x40], rdx
0x1802554a2  458bae10010000  mov r13d, dword ptr [r14 + 0x110]
0x1802554a9  48896c2448      mov qword ptr [rsp + 0x48], rbp
0x1802554ae  4a8d0c12        lea rcx, [rdx + r10]
0x1802554b2  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x1802554b7  4183fd06        cmp r13d, 6
0x1802554bb  7309            jae 0x1802554c6
0x1802554bd  443be8          cmp r13d, eax
0x1802554c0  440f42e8        cmovb r13d, eax
0x1802554c4  eb06            jmp 0x1802554cc
0x1802554c6  41bd06000000    mov r13d, 6
0x1802554cc  458ba60c010000  mov r12d, dword ptr [r14 + 0x10c]
0x1802554d3  4489ac24d0000000  mov dword ptr [rsp + 0xd0], r13d
0x1802554db  4183fc06        cmp r12d, 6
0x1802554df  7309            jae 0x1802554ea
0x1802554e1  443be0          cmp r12d, eax
0x1802554e4  440f42e0        cmovb r12d, eax
0x1802554e8  eb06            jmp 0x1802554f0
0x1802554ea  41bc06000000    mov r12d, 6
0x1802554f0  458b7804        mov r15d, dword ptr [r8 + 4]
0x1802554f4  33f6            xor esi, esi
0x1802554f6  418b38          mov edi, dword ptr [r8]
0x1802554f9  443bc9          cmp r9d, ecx
0x1802554fc  418b8e00010000  mov ecx, dword ptr [r14 + 0x100]
0x180255503  8bc6            mov eax, esi
0x180255505  0f94c0          sete al
0x180255508  4489642430      mov dword ptr [rsp + 0x30], r12d
0x18025550d  41b801000000    mov r8d, 1
0x180255513  89bc24b0000000  mov dword ptr [rsp + 0xb0], edi
0x18025551a  41d3e0          shl r8d, cl
0x18025551d  44897c2434      mov dword ptr [rsp + 0x34], r15d
```

---

## `0x18011db78` (3122B, 829 insns)
- Direct calls: 1  Indirect: 0  Callers: 0
- Top mnems: `mov=221, xor=104, imul=71, cmp=60, je=47`

```asm
0x18011db78  4157            push r15
0x18011db7a  4156            push r14
0x18011db7c  4155            push r13
0x18011db7e  4154            push r12
0x18011db80  56              push rsi
0x18011db81  57              push rdi
0x18011db82  55              push rbp
0x18011db83  53              push rbx
0x18011db84  4883ec78        sub rsp, 0x78
0x18011db88  4889ce          mov rsi, rcx
0x18011db8b  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18011db95  4d89c1          mov r9, r8
0x18011db98  4c0fafc8        imul r9, rax
0x18011db9c  4c89cf          mov rdi, r9
0x18011db9f  48c1ef20        shr rdi, 0x20
0x18011dba3  4c89c9          mov rcx, r9
0x18011dba6  48c1e93c        shr rcx, 0x3c
0x18011dbaa  48d3ef          shr rdi, cl
0x18011dbad  4889d3          mov rbx, rdx
0x18011dbb0  4c31cf          xor rdi, r9
0x18011dbb3  480faff8        imul rdi, rax
0x18011dbb7  4c31c7          xor rdi, r8
0x18011dbba  48b8dcc85dbfc58dc90e  movabs rax, 0xec98dc5bf5dc8dc
0x18011dbc4  480fafc7        imul rax, rdi
0x18011dbc8  49b8b9587bae717e4b20  movabs r8, 0x204b7e71ae7b58b9
0x18011dbd2  4931c0          xor r8, rax
0x18011dbd5  4531ff          xor r15d, r15d
0x18011dbd8  4889f1          mov rcx, rsi
0x18011dbdb  31d2            xor edx, edx
0x18011dbdd  e8ee491700      call 0x1802925d0
0x18011dbe2  8d04bd00000000  lea eax, [rdi*4]
0x18011dbe9  448d0c80        lea r9d, [rax + rax*4]
0x18011dbed  4180f144        xor r9b, 0x44
0x18011dbf1  89f9            mov ecx, edi
0x18011dbf3  c1e106          shl ecx, 6
0x18011dbf6  29f9            sub ecx, edi
0x18011dbf8  80f1c8          xor cl, 0xc8
0x18011dbfb  6bc7b5          imul eax, edi, -0x4b
0x18011dbfe  8944243c        mov dword ptr [rsp + 0x3c], eax
0x18011dc02  89c2            mov edx, eax
0x18011dc04  80f2e3          xor dl, 0xe3
0x18011dc07  89f8            mov eax, edi
0x18011dc09  c0e006          shl al, 6
0x18011dc0c  446bc7d1        imul r8d, edi, -0x2f
0x18011dc10  448944242c      mov dword ptr [rsp + 0x2c], r8d
0x18011dc15  4489c5          mov ebp, r8d
0x18011dc18  4080f521        xor bpl, 0x21
0x18011dc1c  41b330          mov r11b, 0x30
0x18011dc1f  4128c3          sub r11b, al
0x18011dc22  3448            xor al, 0x48
```

---

## `0x180257ad0` (3012B, 800 insns)
- Direct calls: 26  Indirect: 0  Callers: 0
- Top mnems: `mov=310, cmp=70, sub=62, lea=55, jmp=39`

```asm
0x180257ad0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x180257ad5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x180257ada  4889542410      mov qword ptr [rsp + 0x10], rdx
0x180257adf  48894c2408      mov qword ptr [rsp + 8], rcx
0x180257ae4  53              push rbx
0x180257ae5  55              push rbp
0x180257ae6  56              push rsi
0x180257ae7  57              push rdi
0x180257ae8  4154            push r12
0x180257aea  4155            push r13
0x180257aec  4156            push r14
0x180257aee  4157            push r15
0x180257af0  4881ec88000000  sub rsp, 0x88
0x180257af7  4c8b6108        mov r12, qword ptr [rcx + 8]
0x180257afb  4c8be9          mov r13, rcx
0x180257afe  8b5118          mov edx, dword ptr [rcx + 0x18]
0x180257b01  4d8bd9          mov r11, r9
0x180257b04  4c8bbc24f0000000  mov r15, qword ptr [rsp + 0xf0]
0x180257b0c  4d03f9          add r15, r9
0x180257b0f  4c89642448      mov qword ptr [rsp + 0x48], r12
0x180257b14  418b8510010000  mov eax, dword ptr [r13 + 0x110]
0x180257b1b  41b904000000    mov r9d, 4
0x180257b21  4c897c2470      mov qword ptr [rsp + 0x70], r15
0x180257b26  498d0c14        lea rcx, [r12 + rdx]
0x180257b2a  48894c2460      mov qword ptr [rsp + 0x60], rcx
0x180257b2f  89542428        mov dword ptr [rsp + 0x28], edx
0x180257b33  83f806          cmp eax, 6
0x180257b36  730d            jae 0x180257b45
0x180257b38  413bc1          cmp eax, r9d
0x180257b3b  410f42c1        cmovb eax, r9d
0x180257b3f  89442434        mov dword ptr [rsp + 0x34], eax
0x180257b43  eb08            jmp 0x180257b4d
0x180257b45  c744243406000000  mov dword ptr [rsp + 0x34], 6
0x180257b4d  458bb50c010000  mov r14d, dword ptr [r13 + 0x10c]
0x180257b54  4183fe06        cmp r14d, 6
0x180257b58  7309            jae 0x180257b63
0x180257b5a  453bf1          cmp r14d, r9d
0x180257b5d  450f42f1        cmovb r14d, r9d
0x180257b61  eb06            jmp 0x180257b69
0x180257b63  41be06000000    mov r14d, 6
0x180257b69  418b00          mov eax, dword ptr [r8]
0x180257b6c  498b5d70        mov rbx, qword ptr [r13 + 0x70]
0x180257b70  498b7538        mov rsi, qword ptr [r13 + 0x38]
0x180257b74  89442430        mov dword ptr [rsp + 0x30], eax
0x180257b78  418b4004        mov eax, dword ptr [r8 + 4]
0x180257b7c  89442438        mov dword ptr [rsp + 0x38], eax
0x180257b80  498b85f8000000  mov rax, qword ptr [r13 + 0xf8]
0x180257b87  4489b424f0000000  mov dword ptr [rsp + 0xf0], r14d
0x180257b8f  4c8b4008        mov r8, qword ptr [rax + 8]
0x180257b93  4c8b08          mov r9, qword ptr [rax]
```

---

## `0x1802567f0` (2983B, 795 insns)
- Direct calls: 26  Indirect: 0  Callers: 0
- Top mnems: `mov=304, cmp=70, sub=62, lea=54, jmp=39`

```asm
0x1802567f0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1802567f5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1802567fa  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1802567ff  48894c2408      mov qword ptr [rsp + 8], rcx
0x180256804  53              push rbx
0x180256805  55              push rbp
0x180256806  56              push rsi
0x180256807  57              push rdi
0x180256808  4154            push r12
0x18025680a  4155            push r13
0x18025680c  4156            push r14
0x18025680e  4157            push r15
0x180256810  4881ec88000000  sub rsp, 0x88
0x180256817  4c8b6108        mov r12, qword ptr [rcx + 8]
0x18025681b  4c8be9          mov r13, rcx
0x18025681e  8b5118          mov edx, dword ptr [rcx + 0x18]
0x180256821  4d8bd9          mov r11, r9
0x180256824  4c8bbc24f0000000  mov r15, qword ptr [rsp + 0xf0]
0x18025682c  4d03f9          add r15, r9
0x18025682f  4c89642448      mov qword ptr [rsp + 0x48], r12
0x180256834  418b8510010000  mov eax, dword ptr [r13 + 0x110]
0x18025683b  41b904000000    mov r9d, 4
0x180256841  4c897c2470      mov qword ptr [rsp + 0x70], r15
0x180256846  498d0c14        lea rcx, [r12 + rdx]
0x18025684a  48894c2460      mov qword ptr [rsp + 0x60], rcx
0x18025684f  89542428        mov dword ptr [rsp + 0x28], edx
0x180256853  83f806          cmp eax, 6
0x180256856  730d            jae 0x180256865
0x180256858  413bc1          cmp eax, r9d
0x18025685b  410f42c1        cmovb eax, r9d
0x18025685f  89442434        mov dword ptr [rsp + 0x34], eax
0x180256863  eb08            jmp 0x18025686d
0x180256865  c744243406000000  mov dword ptr [rsp + 0x34], 6
0x18025686d  418bad0c010000  mov ebp, dword ptr [r13 + 0x10c]
0x180256874  83fd06          cmp ebp, 6
0x180256877  7309            jae 0x180256882
0x180256879  413be9          cmp ebp, r9d
0x18025687c  410f42e9        cmovb ebp, r9d
0x180256880  eb05            jmp 0x180256887
0x180256882  bd06000000      mov ebp, 6
0x180256887  418b00          mov eax, dword ptr [r8]
0x18025688a  498b5d70        mov rbx, qword ptr [r13 + 0x70]
0x18025688e  498b7538        mov rsi, qword ptr [r13 + 0x38]
0x180256892  8944242c        mov dword ptr [rsp + 0x2c], eax
0x180256896  418b4004        mov eax, dword ptr [r8 + 4]
0x18025689a  89442438        mov dword ptr [rsp + 0x38], eax
0x18025689e  498b85f8000000  mov rax, qword ptr [r13 + 0xf8]
0x1802568a5  89ac24f0000000  mov dword ptr [rsp + 0xf0], ebp
0x1802568ac  4c8b4008        mov r8, qword ptr [rax + 8]
0x1802568b0  4c8b08          mov r9, qword ptr [rax]
```

---

## `0x1800ffd11` (2879B, 845 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=191, add=161, imul=114, shr=81, xor=66`

```asm
0x1800ffd11  4157            push r15
0x1800ffd13  4156            push r14
0x1800ffd15  4155            push r13
0x1800ffd17  4154            push r12
0x1800ffd19  56              push rsi
0x1800ffd1a  57              push rdi
0x1800ffd1b  55              push rbp
0x1800ffd1c  53              push rbx
0x1800ffd1d  4883ec18        sub rsp, 0x18
0x1800ffd21  4889c8          mov rax, rcx
0x1800ffd24  4c8b9c2480000000  mov r11, qword ptr [rsp + 0x80]
0x1800ffd2c  49bddbdf7d1c92e36eb7  movabs r13, 0xb76ee3921c7ddfdb
0x1800ffd36  49bc302f3516c9a64b74  movabs r12, 0x744ba6c916352f30
0x1800ffd40  48bd811ab69a5b769953  movabs rbp, 0x5399765b9ab61a81
0x1800ffd4a  49bebd6ff095e772243a  movabs r14, 0x3a2472e795f06fbd
0x1800ffd54  48beeb113113bb49d094  movabs rsi, 0x94d049bb133111eb
0x1800ffd5e  4c89df          mov rdi, r11
0x1800ffd61  480faffe        imul rdi, rsi
0x1800ffd65  4989ff          mov r15, rdi
0x1800ffd68  49c1ef20        shr r15, 0x20
0x1800ffd6c  4889f9          mov rcx, rdi
0x1800ffd6f  48c1e93c        shr rcx, 0x3c
0x1800ffd73  49d3ef          shr r15, cl
0x1800ffd76  4931ff          xor r15, rdi
0x1800ffd79  4c0faffe        imul r15, rsi
0x1800ffd7d  4d31df          xor r15, r11
0x1800ffd80  48b9cbbada8018b86d41  movabs rcx, 0x416db81880dabacb
0x1800ffd8a  490fafcf        imul rcx, r15
0x1800ffd8e  49baf0ada5e2c9ff54ca  movabs r10, 0xca54ffc9e2a5adf0
0x1800ffd98  4931ca          xor r10, rcx
0x1800ffd9b  4c39d2          cmp rdx, r10
0x1800ffd9e  4c893c24        mov qword ptr [rsp], r15
0x1800ffda2  4889442408      mov qword ptr [rsp + 8], rax
0x1800ffda7  0f8649060000    jbe 0x1801003f6
0x1800ffdad  4889d6          mov rsi, rdx
0x1800ffdb0  4c89fa          mov rdx, r15
0x1800ffdb3  490fafd5        imul rdx, r13
0x1800ffdb7  4c31e2          xor rdx, r12
0x1800ffdba  4c89f9          mov rcx, r15
0x1800ffdbd  480fafcd        imul rcx, rbp
0x1800ffdc1  4c31f1          xor rcx, r14
0x1800ffdc4  4989c4          mov r12, rax
0x1800ffdc7  49d3ec          shr r12, cl
0x1800ffdca  4989c5          mov r13, rax
0x1800ffdcd  4921d5          and r13, rdx
0x1800ffdd0  49bb6a6bd0e5cbeab7f6  movabs r11, 0xf6b7eacbe5d06b6a
0x1800ffdda  4d0fafdf        imul r11, r15
0x1800ffdde  48b8f2de119dd9eb20a9  movabs rax, 0xa920ebd99d11def2
0x1800ffde8  4c31d8          xor rax, r11
0x1800ffdeb  4889442410      mov qword ptr [rsp + 0x10], rax
```

---

## `0x180249db0` (2853B, 762 insns)
- Direct calls: 4  Indirect: 0  Callers: 1
- Top mnems: `mov=250, cmp=85, add=61, lea=56, sub=38`

```asm
0x180249db0  4053            push rbx
0x180249db2  55              push rbp
0x180249db3  56              push rsi
0x180249db4  57              push rdi
0x180249db5  4154            push r12
0x180249db7  4155            push r13
0x180249db9  4156            push r14
0x180249dbb  4157            push r15
0x180249dbd  4881ecb8000000  sub rsp, 0xb8
0x180249dc4  488b5908        mov rbx, qword ptr [rcx + 8]
0x180249dc8  4d8bf1          mov r14, r9
0x180249dcb  488b4170        mov rax, qword ptr [rcx + 0x70]
0x180249dcf  488bfa          mov rdi, rdx
0x180249dd2  8bb108010000    mov esi, dword ptr [rcx + 0x108]
0x180249dd8  4c8bc9          mov r9, rcx
0x180249ddb  8ba904010000    mov ebp, dword ptr [rcx + 0x104]
0x180249de1  4d8be8          mov r13, r8
0x180249de4  4889442450      mov qword ptr [rsp + 0x50], rax
0x180249de9  ba01000000      mov edx, 1
0x180249dee  488b8180000000  mov rax, qword ptr [rcx + 0x80]
0x180249df5  458b5918        mov r11d, dword ptr [r9 + 0x18]
0x180249df9  458b5128        mov r10d, dword ptr [r9 + 0x28]
0x180249dfd  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x180249e03  458b6d00        mov r13d, dword ptr [r13]
0x180249e07  d3e2            shl edx, cl
0x180249e09  4889442458      mov qword ptr [rsp + 0x58], rax
0x180249e0e  4c89842488000000  mov qword ptr [rsp + 0x88], r8
0x180249e16  4c8b842420010000  mov r8, qword ptr [rsp + 0x120]
0x180249e1e  458bf8          mov r15d, r8d
0x180249e21  48895c2460      mov qword ptr [rsp + 0x60], rbx
0x180249e26  442bfb          sub r15d, ebx
0x180249e29  44896c2420      mov dword ptr [rsp + 0x20], r13d
0x180249e2e  4503fe          add r15d, r14d
0x180249e31  c744243812345678  mov dword ptr [rsp + 0x38], 0x78563412
0x180249e39  418bc7          mov eax, r15d
0x180249e3c  c744243c9abcdef0  mov dword ptr [rsp + 0x3c], 0xf0debc9a
0x180249e44  442bfa          sub r15d, edx
0x180249e47  66c7442440e2b4  mov word ptr [rsp + 0x40], 0xb4e2
0x180249e4e  412bc3          sub eax, r11d
0x180249e51  4f8d2406        lea r12, [r14 + r8]
0x180249e55  3bc2            cmp eax, edx
0x180249e57  4c89642468      mov qword ptr [rsp + 0x68], r12
0x180249e5c  498d4424f8      lea rax, [r12 - 8]
0x180249e61  41b801000000    mov r8d, 1
0x180249e67  450f46fb        cmovbe r15d, r11d
0x180249e6b  4889842498000000  mov qword ptr [rsp + 0x98], rax
0x180249e73  4585d2          test r10d, r10d
0x180249e76  450f45fb        cmovne r15d, r11d
0x180249e7a  33c0            xor eax, eax
0x180249e7c  418bd7          mov edx, r15d
```

---

## `0x18024a8e0` (2853B, 762 insns)
- Direct calls: 4  Indirect: 0  Callers: 1
- Top mnems: `mov=250, cmp=85, add=61, lea=56, sub=38`

```asm
0x18024a8e0  4053            push rbx
0x18024a8e2  55              push rbp
0x18024a8e3  56              push rsi
0x18024a8e4  57              push rdi
0x18024a8e5  4154            push r12
0x18024a8e7  4155            push r13
0x18024a8e9  4156            push r14
0x18024a8eb  4157            push r15
0x18024a8ed  4881ecb8000000  sub rsp, 0xb8
0x18024a8f4  488b5908        mov rbx, qword ptr [rcx + 8]
0x18024a8f8  4d8bf1          mov r14, r9
0x18024a8fb  488b4170        mov rax, qword ptr [rcx + 0x70]
0x18024a8ff  488bfa          mov rdi, rdx
0x18024a902  8bb108010000    mov esi, dword ptr [rcx + 0x108]
0x18024a908  4c8bc9          mov r9, rcx
0x18024a90b  8ba904010000    mov ebp, dword ptr [rcx + 0x104]
0x18024a911  4d8be8          mov r13, r8
0x18024a914  4889442450      mov qword ptr [rsp + 0x50], rax
0x18024a919  ba01000000      mov edx, 1
0x18024a91e  488b8180000000  mov rax, qword ptr [rcx + 0x80]
0x18024a925  458b5918        mov r11d, dword ptr [r9 + 0x18]
0x18024a929  458b5128        mov r10d, dword ptr [r9 + 0x28]
0x18024a92d  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x18024a933  458b6d00        mov r13d, dword ptr [r13]
0x18024a937  d3e2            shl edx, cl
0x18024a939  4889442458      mov qword ptr [rsp + 0x58], rax
0x18024a93e  4c89842488000000  mov qword ptr [rsp + 0x88], r8
0x18024a946  4c8b842420010000  mov r8, qword ptr [rsp + 0x120]
0x18024a94e  458bf8          mov r15d, r8d
0x18024a951  48895c2460      mov qword ptr [rsp + 0x60], rbx
0x18024a956  442bfb          sub r15d, ebx
0x18024a959  44896c2420      mov dword ptr [rsp + 0x20], r13d
0x18024a95e  4503fe          add r15d, r14d
0x18024a961  c744243812345678  mov dword ptr [rsp + 0x38], 0x78563412
0x18024a969  418bc7          mov eax, r15d
0x18024a96c  c744243c9abcdef0  mov dword ptr [rsp + 0x3c], 0xf0debc9a
0x18024a974  442bfa          sub r15d, edx
0x18024a977  66c7442440e2b4  mov word ptr [rsp + 0x40], 0xb4e2
0x18024a97e  412bc3          sub eax, r11d
0x18024a981  4f8d2406        lea r12, [r14 + r8]
0x18024a985  3bc2            cmp eax, edx
0x18024a987  4c89642468      mov qword ptr [rsp + 0x68], r12
0x18024a98c  498d4424f8      lea rax, [r12 - 8]
0x18024a991  41b801000000    mov r8d, 1
0x18024a997  450f46fb        cmovbe r15d, r11d
0x18024a99b  4889842498000000  mov qword ptr [rsp + 0x98], rax
0x18024a9a3  4585d2          test r10d, r10d
0x18024a9a6  450f45fb        cmovne r15d, r11d
0x18024a9aa  33c0            xor eax, eax
0x18024a9ac  418bd7          mov edx, r15d
```

---

## `0x18024b410` (2853B, 762 insns)
- Direct calls: 4  Indirect: 0  Callers: 1
- Top mnems: `mov=250, cmp=85, add=61, lea=56, sub=38`

```asm
0x18024b410  4053            push rbx
0x18024b412  55              push rbp
0x18024b413  56              push rsi
0x18024b414  57              push rdi
0x18024b415  4154            push r12
0x18024b417  4155            push r13
0x18024b419  4156            push r14
0x18024b41b  4157            push r15
0x18024b41d  4881ecb8000000  sub rsp, 0xb8
0x18024b424  488b5908        mov rbx, qword ptr [rcx + 8]
0x18024b428  4d8bf1          mov r14, r9
0x18024b42b  488b4170        mov rax, qword ptr [rcx + 0x70]
0x18024b42f  488bfa          mov rdi, rdx
0x18024b432  8bb108010000    mov esi, dword ptr [rcx + 0x108]
0x18024b438  4c8bc9          mov r9, rcx
0x18024b43b  8ba904010000    mov ebp, dword ptr [rcx + 0x104]
0x18024b441  4d8be8          mov r13, r8
0x18024b444  4889442450      mov qword ptr [rsp + 0x50], rax
0x18024b449  ba01000000      mov edx, 1
0x18024b44e  488b8180000000  mov rax, qword ptr [rcx + 0x80]
0x18024b455  458b5918        mov r11d, dword ptr [r9 + 0x18]
0x18024b459  458b5128        mov r10d, dword ptr [r9 + 0x28]
0x18024b45d  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x18024b463  458b6d00        mov r13d, dword ptr [r13]
0x18024b467  d3e2            shl edx, cl
0x18024b469  4889442458      mov qword ptr [rsp + 0x58], rax
0x18024b46e  4c89842488000000  mov qword ptr [rsp + 0x88], r8
0x18024b476  4c8b842420010000  mov r8, qword ptr [rsp + 0x120]
0x18024b47e  458bf8          mov r15d, r8d
0x18024b481  48895c2460      mov qword ptr [rsp + 0x60], rbx
0x18024b486  442bfb          sub r15d, ebx
0x18024b489  44896c2420      mov dword ptr [rsp + 0x20], r13d
0x18024b48e  4503fe          add r15d, r14d
0x18024b491  c744243812345678  mov dword ptr [rsp + 0x38], 0x78563412
0x18024b499  418bc7          mov eax, r15d
0x18024b49c  c744243c9abcdef0  mov dword ptr [rsp + 0x3c], 0xf0debc9a
0x18024b4a4  442bfa          sub r15d, edx
0x18024b4a7  66c7442440e2b4  mov word ptr [rsp + 0x40], 0xb4e2
0x18024b4ae  412bc3          sub eax, r11d
0x18024b4b1  4f8d2406        lea r12, [r14 + r8]
0x18024b4b5  3bc2            cmp eax, edx
0x18024b4b7  4c89642468      mov qword ptr [rsp + 0x68], r12
0x18024b4bc  498d4424f8      lea rax, [r12 - 8]
0x18024b4c1  41b801000000    mov r8d, 1
0x18024b4c7  450f46fb        cmovbe r15d, r11d
0x18024b4cb  4889842498000000  mov qword ptr [rsp + 0x98], rax
0x18024b4d3  4585d2          test r10d, r10d
0x18024b4d6  450f45fb        cmovne r15d, r11d
0x18024b4da  33c0            xor eax, eax
0x18024b4dc  418bd7          mov edx, r15d
```

---

## `0x18027b800` (2831B, 722 insns)
- Direct calls: 5  Indirect: 0  Callers: 0
- Top mnems: `mov=296, cmp=75, add=55, lea=50, sub=37`

```asm
0x18027b800  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18027b805  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18027b80a  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18027b80f  48894c2408      mov qword ptr [rsp + 8], rcx
0x18027b814  53              push rbx
0x18027b815  56              push rsi
0x18027b816  4157            push r15
0x18027b818  4881ec10010000  sub rsp, 0x110
0x18027b81f  8b5a2c          mov ebx, dword ptr [rdx + 0x2c]
0x18027b822  4c8bda          mov r11, rdx
0x18027b825  488b5208        mov rdx, qword ptr [rdx + 8]
0x18027b829  33f6            xor esi, esi
0x18027b82b  4d8bf9          mov r15, r9
0x18027b82e  4889542458      mov qword ptr [rsp + 0x58], rdx
0x18027b833  488d041a        lea rax, [rdx + rbx]
0x18027b837  4c3bc8          cmp r9, rax
0x18027b83a  730e            jae 0x18027b84a
0x18027b83c  8bc6            mov eax, esi
0x18027b83e  4881c410010000  add rsp, 0x110
0x18027b845  415f            pop r15
0x18027b847  5e              pop rsi
0x18027b848  5b              pop rbx
0x18027b849  c3              ret 
0x18027b84a  4889ac2408010000  mov qword ptr [rsp + 0x108], rbp
0x18027b852  418be9          mov ebp, r9d
0x18027b855  4889bc2400010000  mov qword ptr [rsp + 0x100], rdi
0x18027b85d  2bea            sub ebp, edx
0x18027b85f  488bbc2450010000  mov rdi, qword ptr [rsp + 0x150]
0x18027b867  4c89a424f8000000  mov qword ptr [rsp + 0xf8], r12
0x18027b86f  4c89ac24f0000000  mov qword ptr [rsp + 0xf0], r13
0x18027b877  4c89b424e8000000  mov qword ptr [rsp + 0xe8], r14
0x18027b87f  3bdd            cmp ebx, ebp
0x18027b881  734b            jae 0x18027b8ce
0x18027b883  4c8b7c2458      mov r15, qword ptr [rsp + 0x58]
0x18027b888  0f1f840000000000  nop dword ptr [rax + rax]
0x18027b890  8bd3            mov edx, ebx
0x18027b892  448bcd          mov r9d, ebp
0x18027b895  4903d7          add rdx, r15
0x18027b898  89742428        mov dword ptr [rsp + 0x28], esi
0x18027b89c  4c8bc7          mov r8, rdi
0x18027b89f  c744242003000000  mov dword ptr [rsp + 0x20], 3
0x18027b8a7  498bcb          mov rcx, r11
0x18027b8aa  e8b1c2ffff      call 0x180277b60
0x18027b8af  4c8b9c2438010000  mov r11, qword ptr [rsp + 0x138]
0x18027b8b7  03d8            add ebx, eax
0x18027b8b9  3bdd            cmp ebx, ebp
0x18027b8bb  72d3            jb 0x18027b890
0x18027b8bd  498b5308        mov rdx, qword ptr [r11 + 8]
0x18027b8c1  4c8bbc2448010000  mov r15, qword ptr [rsp + 0x148]
0x18027b8c9  4889542458      mov qword ptr [rsp + 0x58], rdx
```

---

## `0x1801f8f8b` (2824B, 685 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=338, xor=74, sub=66, shr=63, and=48`

```asm
0x1801f8f8b  4157            push r15
0x1801f8f8d  4156            push r14
0x1801f8f8f  4155            push r13
0x1801f8f91  4154            push r12
0x1801f8f93  56              push rsi
0x1801f8f94  57              push rdi
0x1801f8f95  55              push rbp
0x1801f8f96  53              push rbx
0x1801f8f97  4881ec20010000  sub rsp, 0x120
0x1801f8f9e  4c898c2498000000  mov qword ptr [rsp + 0x98], r9
0x1801f8fa6  4189d5          mov r13d, edx
0x1801f8fa9  4889c8          mov rax, rcx
0x1801f8fac  488bb42488010000  mov rsi, qword ptr [rsp + 0x188]
0x1801f8fb4  49bfaf76e101eea0402c  movabs r15, 0x2c40a0ee01e176af
0x1801f8fbe  49bbeb113113bb49d094  movabs r11, 0x94d049bb133111eb
0x1801f8fc8  4989f1          mov r9, rsi
0x1801f8fcb  4d0fafcb        imul r9, r11
0x1801f8fcf  4d89ca          mov r10, r9
0x1801f8fd2  49c1ea20        shr r10, 0x20
0x1801f8fd6  4c89c9          mov rcx, r9
0x1801f8fd9  48c1e93c        shr rcx, 0x3c
0x1801f8fdd  49d3ea          shr r10, cl
0x1801f8fe0  4d31ca          xor r10, r9
0x1801f8fe3  4d89d9          mov r9, r11
0x1801f8fe6  4d0fafca        imul r9, r10
0x1801f8fea  4931f1          xor r9, rsi
0x1801f8fed  448b18          mov r11d, dword ptr [rax]
0x1801f8ff0  8b6804          mov ebp, dword ptr [rax + 4]
0x1801f8ff3  453318          xor r11d, dword ptr [r8]
0x1801f8ff6  41336804        xor ebp, dword ptr [r8 + 4]
0x1801f8ffa  4169caeb113113  imul ecx, r10d, 0x133111eb
0x1801f9001  8b7808          mov edi, dword ptr [rax + 8]
0x1801f9004  41337808        xor edi, dword ptr [r8 + 8]
0x1801f9008  31ce            xor esi, ecx
0x1801f900a  448b600c        mov r12d, dword ptr [rax + 0xc]
0x1801f900e  4533600c        xor r12d, dword ptr [r8 + 0xc]
0x1801f9012  4883c010        add rax, 0x10
0x1801f9016  69ce0fd1bdc7    imul ecx, esi, 0xc7bdd10f
0x1801f901c  81f1330c40b4    xor ecx, 0xb4400c33
0x1801f9022  41d3fd          sar r13d, cl
0x1801f9025  4139cd          cmp r13d, ecx
0x1801f9028  4c894c2440      mov qword ptr [rsp + 0x40], r9
0x1801f902d  0f8e94050000    jle 0x1801f95c7
0x1801f9033  4c89c9          mov rcx, r9
0x1801f9036  490fafcf        imul rcx, r15
0x1801f903a  4c8b0597961000  mov r8, qword ptr [rip + 0x109697]
0x1801f9041  4929c8          sub r8, rcx
0x1801f9044  4c89842418010000  mov qword ptr [rsp + 0x118], r8
0x1801f904c  488b158d961000  mov rdx, qword ptr [rip + 0x10968d]
0x1801f9053  4889542408      mov qword ptr [rsp + 8], rdx
```

---

## `0x1802492a0` (2822B, 753 insns)
- Direct calls: 4  Indirect: 0  Callers: 1
- Top mnems: `mov=245, cmp=85, add=62, lea=54, sub=38`

```asm
0x1802492a0  4053            push rbx
0x1802492a2  55              push rbp
0x1802492a3  56              push rsi
0x1802492a4  57              push rdi
0x1802492a5  4154            push r12
0x1802492a7  4155            push r13
0x1802492a9  4156            push r14
0x1802492ab  4157            push r15
0x1802492ad  4881ecb8000000  sub rsp, 0xb8
0x1802492b4  488b5908        mov rbx, qword ptr [rcx + 8]
0x1802492b8  4d8bf1          mov r14, r9
0x1802492bb  488b4170        mov rax, qword ptr [rcx + 0x70]
0x1802492bf  488bfa          mov rdi, rdx
0x1802492c2  8bb108010000    mov esi, dword ptr [rcx + 0x108]
0x1802492c8  4c8bc9          mov r9, rcx
0x1802492cb  8ba904010000    mov ebp, dword ptr [rcx + 0x104]
0x1802492d1  4d8be8          mov r13, r8
0x1802492d4  4889442460      mov qword ptr [rsp + 0x60], rax
0x1802492d9  ba01000000      mov edx, 1
0x1802492de  488b8180000000  mov rax, qword ptr [rcx + 0x80]
0x1802492e5  458b5918        mov r11d, dword ptr [r9 + 0x18]
0x1802492e9  458b5128        mov r10d, dword ptr [r9 + 0x28]
0x1802492ed  8b8900010000    mov ecx, dword ptr [rcx + 0x100]
0x1802492f3  458b6d00        mov r13d, dword ptr [r13]
0x1802492f7  d3e2            shl edx, cl
0x1802492f9  4889442458      mov qword ptr [rsp + 0x58], rax
0x1802492fe  4c89842490000000  mov qword ptr [rsp + 0x90], r8
0x180249306  4c8b842420010000  mov r8, qword ptr [rsp + 0x120]
0x18024930e  458bf8          mov r15d, r8d
0x180249311  48895c2448      mov qword ptr [rsp + 0x48], rbx
0x180249316  442bfb          sub r15d, ebx
0x180249319  44896c2420      mov dword ptr [rsp + 0x20], r13d
0x18024931e  4503fe          add r15d, r14d
0x180249321  c744243812345678  mov dword ptr [rsp + 0x38], 0x78563412
0x180249329  418bc7          mov eax, r15d
0x18024932c  c744243c9abcdef0  mov dword ptr [rsp + 0x3c], 0xf0debc9a
0x180249334  442bfa          sub r15d, edx
0x180249337  66c7442440e2b4  mov word ptr [rsp + 0x40], 0xb4e2
0x18024933e  412bc3          sub eax, r11d
0x180249341  4f8d2406        lea r12, [r14 + r8]
0x180249345  3bc2            cmp eax, edx
0x180249347  4c89642470      mov qword ptr [rsp + 0x70], r12
0x18024934c  498d4424f8      lea rax, [r12 - 8]
0x180249351  41b801000000    mov r8d, 1
0x180249357  450f46fb        cmovbe r15d, r11d
0x18024935b  48898424a0000000  mov qword ptr [rsp + 0xa0], rax
0x180249363  4585d2          test r10d, r10d
0x180249366  450f45fb        cmovne r15d, r11d
0x18024936a  33c0            xor eax, eax
0x18024936c  418bd7          mov edx, r15d
```

---

## `0x18029127f` (2613B, 768 insns)
- Direct calls: 0  Indirect: 0  Callers: 0
- Top mnems: `mov=203, cmp=68, sub=68, shr=64, lea=50`

```asm
0x18029127f  4c89ac24a8000000  mov qword ptr [rsp + 0xa8], r13
0x180291287  0f840a050000    je 0x180291797
0x18029128d  4883fb01        cmp rbx, 1
0x180291291  0f8209050000    jb 0x1802917a0
0x180291297  4d8d5608        lea r10, [r14 + 8]
0x18029129b  4883fb08        cmp rbx, 8
0x18029129f  7225            jb 0x1802912c6
0x1802912a1  410fb6441eff    movzx eax, byte ptr [r14 + rbx - 1]
0x1802912a7  488d73f8        lea rsi, [rbx - 8]
0x1802912ab  4903f6          add rsi, r14
0x1802912ae  4c8b3e          mov r15, qword ptr [rsi]
0x1802912b1  84c0            test al, al
0x1802912b3  0f841e050000    je 0x1802917d7
0x1802912b9  0fbdc8          bsr ecx, eax
0x1802912bc  b808000000      mov eax, 8
0x1802912c1  e98a000000      jmp 0x180291350
0x1802912c6  450fb63e        movzx r15d, byte ptr [r14]
0x1802912ca  488d43fe        lea rax, [rbx - 2]
0x1802912ce  498bf6          mov rsi, r14
0x1802912d1  418bd7          mov edx, r15d
0x1802912d4  4883f805        cmp rax, 5
0x1802912d8  775b            ja 0x180291335
0x1802912da  488d0d1fedd6ff  lea rcx, [rip - 0x2912e1]
0x1802912e1  8b8481c41c2900  mov eax, dword ptr [rcx + rax*4 + 0x291cc4]
0x1802912e8  4803c1          add rax, rcx
0x1802912eb  ffe0            jmp rax
0x1802912ed  450fb67e06      movzx r15d, byte ptr [r14 + 6]
0x1802912f2  49c1e730        shl r15, 0x30
0x1802912f6  4c03fa          add r15, rdx
0x1802912f9  410fb64605      movzx eax, byte ptr [r14 + 5]
0x1802912fe  48c1e028        shl rax, 0x28
0x180291302  4c03f8          add r15, rax
0x180291305  410fb64604      movzx eax, byte ptr [r14 + 4]
0x18029130a  48c1e020        shl rax, 0x20
0x18029130e  4c03f8          add r15, rax
0x180291311  410fb64603      movzx eax, byte ptr [r14 + 3]
0x180291316  48c1e018        shl rax, 0x18
0x18029131a  4c03f8          add r15, rax
0x18029131d  410fb64602      movzx eax, byte ptr [r14 + 2]
0x180291322  48c1e010        shl rax, 0x10
0x180291326  4c03f8          add r15, rax
0x180291329  410fb64601      movzx eax, byte ptr [r14 + 1]
0x18029132e  48c1e008        shl rax, 8
0x180291332  4c03f8          add r15, rax
0x180291335  410fb6441eff    movzx eax, byte ptr [r14 + rbx - 1]
0x18029133b  84c0            test al, al
0x18029133d  0f845f090000    je 0x180291ca2
0x180291343  0fbdc8          bsr ecx, eax
0x180291346  b809000000      mov eax, 9
0x18029134b  2bc3            sub eax, ebx
```

---

## `0x180246200` (2589B, 670 insns)
- Direct calls: 10  Indirect: 0  Callers: 0
- Top mnems: `mov=247, cmp=65, add=60, lea=51, sub=33`

```asm
0x180246200  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x180246205  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18024620a  55              push rbp
0x18024620b  56              push rsi
0x18024620c  57              push rdi
0x18024620d  4154            push r12
0x18024620f  4155            push r13
0x180246211  4156            push r14
0x180246213  4157            push r15
0x180246215  4881ecb0000000  sub rsp, 0xb0
0x18024621c  448b7918        mov r15d, dword ptr [rcx + 0x18]
0x180246220  4d8be1          mov r12, r9
0x180246223  448b8914010000  mov r9d, dword ptr [rcx + 0x114]
0x18024622a  33c0            xor eax, eax
0x18024622c  488bbc2410010000  mov rdi, qword ptr [rsp + 0x110]
0x180246234  4585c9          test r9d, r9d
0x180246237  4c8b7170        mov r14, qword ptr [rcx + 0x70]
0x18024623b  498bd8          mov rbx, r8
0x18024623e  448b9908010000  mov r11d, dword ptr [rcx + 0x108]
0x180246245  0f94c0          sete al
0x180246248  4103c1          add eax, r9d
0x18024624b  4c89742450      mov qword ptr [rsp + 0x50], r14
0x180246250  4889842488000000  mov qword ptr [rsp + 0x88], rax
0x180246258  4903fc          add rdi, r12
0x18024625b  488bf2          mov rsi, rdx
0x18024625e  44897c2420      mov dword ptr [rsp + 0x20], r15d
0x180246263  488b5108        mov rdx, qword ptr [rcx + 8]
0x180246267  4e8d0420        lea r8, [rax + r12]
0x18024626b  4889542448      mov qword ptr [rsp + 0x48], rdx
0x180246270  8b03            mov eax, dword ptr [rbx]
0x180246272  488d6ff8        lea rbp, [rdi - 8]
0x180246276  89842410010000  mov dword ptr [rsp + 0x110], eax
0x18024627d  8b4304          mov eax, dword ptr [rbx + 4]
0x180246280  4e8d143a        lea r10, [rdx + r15]
0x180246284  898424f0000000  mov dword ptr [rsp + 0xf0], eax
0x18024628b  488b81f8000000  mov rax, qword ptr [rcx + 0xf8]
0x180246292  4c89542460      mov qword ptr [rsp + 0x60], r10
0x180246297  48897c2428      mov qword ptr [rsp + 0x28], rdi
0x18024629c  48896c2478      mov qword ptr [rsp + 0x78], rbp
0x1802462a1  448b4818        mov r9d, dword ptr [rax + 0x18]
0x1802462a5  488b5008        mov rdx, qword ptr [rax + 8]
0x1802462a9  4c8b6870        mov r13, qword ptr [rax + 0x70]
0x1802462ad  44894c2468      mov dword ptr [rsp + 0x68], r9d
0x1802462b2  4c89ac2490000000  mov qword ptr [rsp + 0x90], r13
0x1802462ba  4a8d1c0a        lea rbx, [rdx + r9]
0x1802462be  4889542458      mov qword ptr [rsp + 0x58], rdx
0x1802462c3  4c8b08          mov r9, qword ptr [rax]
0x1802462c6  4c894c2438      mov qword ptr [rsp + 0x38], r9
0x1802462cb  458bcf          mov r9d, r15d
0x1802462ce  442b4c2438      sub r9d, dword ptr [rsp + 0x38]
```

---

## `0x180246c20` (2589B, 670 insns)
- Direct calls: 10  Indirect: 0  Callers: 0
- Top mnems: `mov=247, cmp=65, add=60, lea=51, sub=33`

```asm
0x180246c20  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x180246c25  4c89442418      mov qword ptr [rsp + 0x18], r8
0x180246c2a  55              push rbp
0x180246c2b  56              push rsi
0x180246c2c  57              push rdi
0x180246c2d  4154            push r12
0x180246c2f  4155            push r13
0x180246c31  4156            push r14
0x180246c33  4157            push r15
0x180246c35  4881ecb0000000  sub rsp, 0xb0
0x180246c3c  448b7918        mov r15d, dword ptr [rcx + 0x18]
0x180246c40  4d8be1          mov r12, r9
0x180246c43  448b8914010000  mov r9d, dword ptr [rcx + 0x114]
0x180246c4a  33c0            xor eax, eax
0x180246c4c  488bbc2410010000  mov rdi, qword ptr [rsp + 0x110]
0x180246c54  4585c9          test r9d, r9d
0x180246c57  4c8b7170        mov r14, qword ptr [rcx + 0x70]
0x180246c5b  498bd8          mov rbx, r8
0x180246c5e  448b9908010000  mov r11d, dword ptr [rcx + 0x108]
0x180246c65  0f94c0          sete al
0x180246c68  4103c1          add eax, r9d
0x180246c6b  4c89742450      mov qword ptr [rsp + 0x50], r14
0x180246c70  4889842488000000  mov qword ptr [rsp + 0x88], rax
0x180246c78  4903fc          add rdi, r12
0x180246c7b  488bf2          mov rsi, rdx
0x180246c7e  44897c2420      mov dword ptr [rsp + 0x20], r15d
0x180246c83  488b5108        mov rdx, qword ptr [rcx + 8]
0x180246c87  4e8d0420        lea r8, [rax + r12]
0x180246c8b  4889542448      mov qword ptr [rsp + 0x48], rdx
0x180246c90  8b03            mov eax, dword ptr [rbx]
0x180246c92  488d6ff8        lea rbp, [rdi - 8]
0x180246c96  89842410010000  mov dword ptr [rsp + 0x110], eax
0x180246c9d  8b4304          mov eax, dword ptr [rbx + 4]
0x180246ca0  4e8d143a        lea r10, [rdx + r15]
0x180246ca4  898424f0000000  mov dword ptr [rsp + 0xf0], eax
0x180246cab  488b81f8000000  mov rax, qword ptr [rcx + 0xf8]
0x180246cb2  4c89542460      mov qword ptr [rsp + 0x60], r10
0x180246cb7  48897c2428      mov qword ptr [rsp + 0x28], rdi
0x180246cbc  48896c2478      mov qword ptr [rsp + 0x78], rbp
0x180246cc1  448b4818        mov r9d, dword ptr [rax + 0x18]
0x180246cc5  488b5008        mov rdx, qword ptr [rax + 8]
0x180246cc9  4c8b6870        mov r13, qword ptr [rax + 0x70]
0x180246ccd  44894c2468      mov dword ptr [rsp + 0x68], r9d
0x180246cd2  4c89ac2490000000  mov qword ptr [rsp + 0x90], r13
0x180246cda  4a8d1c0a        lea rbx, [rdx + r9]
0x180246cde  4889542458      mov qword ptr [rsp + 0x58], rdx
0x180246ce3  4c8b08          mov r9, qword ptr [rax]
0x180246ce6  4c894c2438      mov qword ptr [rsp + 0x38], r9
0x180246ceb  458bcf          mov r9d, r15d
0x180246cee  442b4c2438      sub r9d, dword ptr [rsp + 0x38]
```

---

## `0x180247640` (2589B, 670 insns)
- Direct calls: 10  Indirect: 0  Callers: 0
- Top mnems: `mov=247, cmp=65, add=60, lea=51, sub=33`

```asm
0x180247640  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x180247645  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18024764a  55              push rbp
0x18024764b  56              push rsi
0x18024764c  57              push rdi
0x18024764d  4154            push r12
0x18024764f  4155            push r13
0x180247651  4156            push r14
0x180247653  4157            push r15
0x180247655  4881ecb0000000  sub rsp, 0xb0
0x18024765c  448b7918        mov r15d, dword ptr [rcx + 0x18]
0x180247660  4d8be1          mov r12, r9
0x180247663  448b8914010000  mov r9d, dword ptr [rcx + 0x114]
0x18024766a  33c0            xor eax, eax
0x18024766c  488bbc2410010000  mov rdi, qword ptr [rsp + 0x110]
0x180247674  4585c9          test r9d, r9d
0x180247677  4c8b7170        mov r14, qword ptr [rcx + 0x70]
0x18024767b  498bd8          mov rbx, r8
0x18024767e  448b9908010000  mov r11d, dword ptr [rcx + 0x108]
0x180247685  0f94c0          sete al
0x180247688  4103c1          add eax, r9d
0x18024768b  4c89742450      mov qword ptr [rsp + 0x50], r14
0x180247690  4889842488000000  mov qword ptr [rsp + 0x88], rax
0x180247698  4903fc          add rdi, r12
0x18024769b  488bf2          mov rsi, rdx
0x18024769e  44897c2420      mov dword ptr [rsp + 0x20], r15d
0x1802476a3  488b5108        mov rdx, qword ptr [rcx + 8]
0x1802476a7  4e8d0420        lea r8, [rax + r12]
0x1802476ab  4889542448      mov qword ptr [rsp + 0x48], rdx
0x1802476b0  8b03            mov eax, dword ptr [rbx]
0x1802476b2  488d6ff8        lea rbp, [rdi - 8]
0x1802476b6  89842410010000  mov dword ptr [rsp + 0x110], eax
0x1802476bd  8b4304          mov eax, dword ptr [rbx + 4]
0x1802476c0  4e8d143a        lea r10, [rdx + r15]
0x1802476c4  898424f0000000  mov dword ptr [rsp + 0xf0], eax
0x1802476cb  488b81f8000000  mov rax, qword ptr [rcx + 0xf8]
0x1802476d2  4c89542460      mov qword ptr [rsp + 0x60], r10
0x1802476d7  48897c2428      mov qword ptr [rsp + 0x28], rdi
0x1802476dc  48896c2478      mov qword ptr [rsp + 0x78], rbp
0x1802476e1  448b4818        mov r9d, dword ptr [rax + 0x18]
0x1802476e5  488b5008        mov rdx, qword ptr [rax + 8]
0x1802476e9  4c8b6870        mov r13, qword ptr [rax + 0x70]
0x1802476ed  44894c2468      mov dword ptr [rsp + 0x68], r9d
0x1802476f2  4c89ac2490000000  mov qword ptr [rsp + 0x90], r13
0x1802476fa  4a8d1c0a        lea rbx, [rdx + r9]
0x1802476fe  4889542458      mov qword ptr [rsp + 0x58], rdx
0x180247703  4c8b08          mov r9, qword ptr [rax]
0x180247706  4c894c2438      mov qword ptr [rsp + 0x38], r9
0x18024770b  458bcf          mov r9d, r15d
0x18024770e  442b4c2438      sub r9d, dword ptr [rsp + 0x38]
```

---

## `0x1802457e0` (2577B, 665 insns)
- Direct calls: 10  Indirect: 0  Callers: 0
- Top mnems: `mov=244, cmp=65, add=60, lea=51, sub=34`

```asm
0x1802457e0  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x1802457e5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1802457ea  55              push rbp
0x1802457eb  56              push rsi
0x1802457ec  57              push rdi
0x1802457ed  4154            push r12
0x1802457ef  4155            push r13
0x1802457f1  4156            push r14
0x1802457f3  4157            push r15
0x1802457f5  4881ecb0000000  sub rsp, 0xb0
0x1802457fc  8b6918          mov ebp, dword ptr [rcx + 0x18]
0x1802457ff  4d8be1          mov r12, r9
0x180245802  448b8914010000  mov r9d, dword ptr [rcx + 0x114]
0x180245809  33c0            xor eax, eax
0x18024580b  488bbc2410010000  mov rdi, qword ptr [rsp + 0x110]
0x180245813  4585c9          test r9d, r9d
0x180245816  4c8b7908        mov r15, qword ptr [rcx + 8]
0x18024581a  4d8bd0          mov r10, r8
0x18024581d  4c8b7170        mov r14, qword ptr [rcx + 0x70]
0x180245821  0f94c0          sete al
0x180245824  448b9908010000  mov r11d, dword ptr [rcx + 0x108]
0x18024582b  4103c1          add eax, r9d
0x18024582e  4889842488000000  mov qword ptr [rsp + 0x88], rax
0x180245836  4903fc          add rdi, r12
0x180245839  488bf2          mov rsi, rdx
0x18024583c  4c89742440      mov qword ptr [rsp + 0x40], r14
0x180245841  498d142f        lea rdx, [r15 + rbp]
0x180245845  4c897c2438      mov qword ptr [rsp + 0x38], r15
0x18024584a  4e8d0420        lea r8, [rax + r12]
0x18024584e  89ac2408010000  mov dword ptr [rsp + 0x108], ebp
0x180245855  418b02          mov eax, dword ptr [r10]
0x180245858  4c8d6ff8        lea r13, [rdi - 8]
0x18024585c  89842410010000  mov dword ptr [rsp + 0x110], eax
0x180245863  418b4204        mov eax, dword ptr [r10 + 4]
0x180245867  898424f0000000  mov dword ptr [rsp + 0xf0], eax
0x18024586e  488b81f8000000  mov rax, qword ptr [rcx + 0xf8]
0x180245875  4889542450      mov qword ptr [rsp + 0x50], rdx
0x18024587a  48897c2420      mov qword ptr [rsp + 0x20], rdi
0x18024587f  4c896c2470      mov qword ptr [rsp + 0x70], r13
0x180245884  448b5018        mov r10d, dword ptr [rax + 0x18]
0x180245888  4c8b4870        mov r9, qword ptr [rax + 0x70]
0x18024588c  4c894c2460      mov qword ptr [rsp + 0x60], r9
0x180245891  4c8b4808        mov r9, qword ptr [rax + 8]
0x180245895  4489542458      mov dword ptr [rsp + 0x58], r10d
0x18024589a  4c894c2448      mov qword ptr [rsp + 0x48], r9
0x18024589f  4b8d1c11        lea rbx, [r9 + r10]
0x1802458a3  4c8b10          mov r10, qword ptr [rax]
0x1802458a6  4c89542430      mov qword ptr [rsp + 0x30], r10
0x1802458ab  448bd5          mov r10d, ebp
0x1802458ae  442b542430      sub r10d, dword ptr [rsp + 0x30]
```

---

## `0x180259ba0` (2537B, 705 insns)
- Direct calls: 11  Indirect: 0  Callers: 0
- Top mnems: `mov=204, cmp=81, lea=54, add=49, sub=34`

```asm
0x180259ba0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x180259ba5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x180259baa  4889542410      mov qword ptr [rsp + 0x10], rdx
0x180259baf  48894c2408      mov qword ptr [rsp + 8], rcx
0x180259bb4  53              push rbx
0x180259bb5  55              push rbp
0x180259bb6  56              push rsi
0x180259bb7  57              push rdi
0x180259bb8  4154            push r12
0x180259bba  4155            push r13
0x180259bbc  4156            push r14
0x180259bbe  4157            push r15
0x180259bc0  4883ec68        sub rsp, 0x68
0x180259bc4  488bac24d0000000  mov rbp, qword ptr [rsp + 0xd0]
0x180259bcc  4c8bf9          mov r15, rcx
0x180259bcf  4c8b5908        mov r11, qword ptr [rcx + 8]
0x180259bd3  4903e9          add rbp, r9
0x180259bd6  448b5118        mov r10d, dword ptr [rcx + 0x18]
0x180259bda  498bf9          mov rdi, r9
0x180259bdd  418b8710010000  mov eax, dword ptr [r15 + 0x110]
0x180259be4  4c8d6df8        lea r13, [rbp - 8]
0x180259be8  4b8d0c13        lea rcx, [r11 + r10]
0x180259bec  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x180259bf1  83f806          cmp eax, 6
0x180259bf4  7310            jae 0x180259c06
0x180259bf6  ba04000000      mov edx, 4
0x180259bfb  3bc2            cmp eax, edx
0x180259bfd  0f42c2          cmovb eax, edx
0x180259c00  89442420        mov dword ptr [rsp + 0x20], eax
0x180259c04  eb08            jmp 0x180259c0e
0x180259c06  c744242006000000  mov dword ptr [rsp + 0x20], 6
0x180259c0e  458b20          mov r12d, dword ptr [r8]
0x180259c11  33c0            xor eax, eax
0x180259c13  8944243c        mov dword ptr [rsp + 0x3c], eax
0x180259c17  418bd2          mov edx, r10d
0x180259c1a  4489a424d0000000  mov dword ptr [rsp + 0xd0], r12d
0x180259c22  458b6004        mov r12d, dword ptr [r8 + 4]
0x180259c26  4533c0          xor r8d, r8d
0x180259c29  443bc9          cmp r9d, ecx
0x180259c2c  4489442444      mov dword ptr [rsp + 0x44], r8d
0x180259c31  418b8f00010000  mov ecx, dword ptr [r15 + 0x100]
0x180259c38  41b801000000    mov r8d, 1
0x180259c3e  0f94c0          sete al
0x180259c41  4489642438      mov dword ptr [rsp + 0x38], r12d
0x180259c46  41d3e0          shl r8d, cl
0x180259c49  4a8d1c08        lea rbx, [rax + r9]
0x180259c4d  448bcb          mov r9d, ebx
0x180259c50  452bcb          sub r9d, r11d
0x180259c53  418bc9          mov ecx, r9d
0x180259c56  418bc1          mov eax, r9d
```

---

## `0x18025f8f0` (2537B, 705 insns)
- Direct calls: 11  Indirect: 0  Callers: 0
- Top mnems: `mov=204, cmp=81, lea=54, add=49, sub=34`

```asm
0x18025f8f0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18025f8f5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18025f8fa  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18025f8ff  48894c2408      mov qword ptr [rsp + 8], rcx
0x18025f904  53              push rbx
0x18025f905  55              push rbp
0x18025f906  56              push rsi
0x18025f907  57              push rdi
0x18025f908  4154            push r12
0x18025f90a  4155            push r13
0x18025f90c  4156            push r14
0x18025f90e  4157            push r15
0x18025f910  4883ec68        sub rsp, 0x68
0x18025f914  488bac24d0000000  mov rbp, qword ptr [rsp + 0xd0]
0x18025f91c  4c8bf9          mov r15, rcx
0x18025f91f  4c8b5908        mov r11, qword ptr [rcx + 8]
0x18025f923  4903e9          add rbp, r9
0x18025f926  448b5118        mov r10d, dword ptr [rcx + 0x18]
0x18025f92a  498bf9          mov rdi, r9
0x18025f92d  418b8710010000  mov eax, dword ptr [r15 + 0x110]
0x18025f934  4c8d6df8        lea r13, [rbp - 8]
0x18025f938  4b8d0c13        lea rcx, [r11 + r10]
0x18025f93c  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x18025f941  83f806          cmp eax, 6
0x18025f944  7310            jae 0x18025f956
0x18025f946  ba04000000      mov edx, 4
0x18025f94b  3bc2            cmp eax, edx
0x18025f94d  0f42c2          cmovb eax, edx
0x18025f950  89442420        mov dword ptr [rsp + 0x20], eax
0x18025f954  eb08            jmp 0x18025f95e
0x18025f956  c744242006000000  mov dword ptr [rsp + 0x20], 6
0x18025f95e  458b20          mov r12d, dword ptr [r8]
0x18025f961  33c0            xor eax, eax
0x18025f963  8944243c        mov dword ptr [rsp + 0x3c], eax
0x18025f967  418bd2          mov edx, r10d
0x18025f96a  4489a424d0000000  mov dword ptr [rsp + 0xd0], r12d
0x18025f972  458b6004        mov r12d, dword ptr [r8 + 4]
0x18025f976  4533c0          xor r8d, r8d
0x18025f979  443bc9          cmp r9d, ecx
0x18025f97c  4489442444      mov dword ptr [rsp + 0x44], r8d
0x18025f981  418b8f00010000  mov ecx, dword ptr [r15 + 0x100]
0x18025f988  41b801000000    mov r8d, 1
0x18025f98e  0f94c0          sete al
0x18025f991  4489642438      mov dword ptr [rsp + 0x38], r12d
0x18025f996  41d3e0          shl r8d, cl
0x18025f999  4a8d1c08        lea rbx, [rax + r9]
0x18025f99d  448bcb          mov r9d, ebx
0x18025f9a0  452bcb          sub r9d, r11d
0x18025f9a3  418bc9          mov ecx, r9d
0x18025f9a6  418bc1          mov eax, r9d
```

---

## `0x1802514e0` (2481B, 669 insns)
- Direct calls: 11  Indirect: 0  Callers: 0
- Top mnems: `mov=220, cmp=65, sub=42, lea=39, add=32`

```asm
0x1802514e0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1802514e5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1802514ea  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1802514ef  53              push rbx
0x1802514f0  55              push rbp
0x1802514f1  56              push rsi
0x1802514f2  57              push rdi
0x1802514f3  4154            push r12
0x1802514f5  4155            push r13
0x1802514f7  4156            push r14
0x1802514f9  4157            push r15
0x1802514fb  4883ec58        sub rsp, 0x58
0x1802514ff  448b5118        mov r10d, dword ptr [rcx + 0x18]
0x180251503  4c8bf9          mov r15, rcx
0x180251506  4c8bb424c0000000  mov r14, qword ptr [rsp + 0xc0]
0x18025150e  4c8bea          mov r13, rdx
0x180251511  488b5108        mov rdx, qword ptr [rcx + 8]
0x180251515  4d03f1          add r14, r9
0x180251518  4d8be1          mov r12, r9
0x18025151b  4c89742440      mov qword ptr [rsp + 0x40], r14
0x180251520  418b8710010000  mov eax, dword ptr [r15 + 0x110]
0x180251527  41b904000000    mov r9d, 4
0x18025152d  4889542438      mov qword ptr [rsp + 0x38], rdx
0x180251532  4a8d0c12        lea rcx, [rdx + r10]
0x180251536  48894c2448      mov qword ptr [rsp + 0x48], rcx
0x18025153b  83f806          cmp eax, 6
0x18025153e  730d            jae 0x18025154d
0x180251540  413bc1          cmp eax, r9d
0x180251543  410f42c1        cmovb eax, r9d
0x180251547  89442424        mov dword ptr [rsp + 0x24], eax
0x18025154b  eb08            jmp 0x180251555
0x18025154d  c744242406000000  mov dword ptr [rsp + 0x24], 6
0x180251555  418baf0c010000  mov ebp, dword ptr [r15 + 0x10c]
0x18025155c  83fd06          cmp ebp, 6
0x18025155f  7309            jae 0x18025156a
0x180251561  413be9          cmp ebp, r9d
0x180251564  410f42e9        cmovb ebp, r9d
0x180251568  eb05            jmp 0x18025156f
0x18025156a  bd06000000      mov ebp, 6
0x18025156f  458b5804        mov r11d, dword ptr [r8 + 4]
0x180251573  33f6            xor esi, esi
0x180251575  418b38          mov edi, dword ptr [r8]
0x180251578  443be1          cmp r12d, ecx
0x18025157b  418b8f00010000  mov ecx, dword ptr [r15 + 0x100]
0x180251582  8bc6            mov eax, esi
0x180251584  0f94c0          sete al
0x180251587  896c2420        mov dword ptr [rsp + 0x20], ebp
0x18025158b  41b801000000    mov r8d, 1
0x180251591  89bc24c0000000  mov dword ptr [rsp + 0xc0], edi
0x180251598  41d3e0          shl r8d, cl
```

---

## `0x1802542b0` (2456B, 650 insns)
- Direct calls: 15  Indirect: 0  Callers: 0
- Top mnems: `mov=245, cmp=60, sub=48, lea=43, add=28`

```asm
0x1802542b0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1802542b5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1802542ba  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1802542bf  53              push rbx
0x1802542c0  55              push rbp
0x1802542c1  56              push rsi
0x1802542c2  57              push rdi
0x1802542c3  4154            push r12
0x1802542c5  4155            push r13
0x1802542c7  4156            push r14
0x1802542c9  4157            push r15
0x1802542cb  4883ec78        sub rsp, 0x78
0x1802542cf  8b4118          mov eax, dword ptr [rcx + 0x18]
0x1802542d2  488be9          mov rbp, rcx
0x1802542d5  488b7108        mov rsi, qword ptr [rcx + 8]
0x1802542d9  4d8bd9          mov r11, r9
0x1802542dc  4c8bac24e0000000  mov r13, qword ptr [rsp + 0xe0]
0x1802542e4  4d8bc8          mov r9, r8
0x1802542e7  89442428        mov dword ptr [rsp + 0x28], eax
0x1802542eb  4d03eb          add r13, r11
0x1802542ee  4c8b4510        mov r8, qword ptr [rbp + 0x10]
0x1802542f2  4c8bfa          mov r15, rdx
0x1802542f5  488d0c30        lea rcx, [rax + rsi]
0x1802542f9  4c89442448      mov qword ptr [rsp + 0x48], r8
0x1802542fe  4903c0          add rax, r8
0x180254301  4c896c2468      mov qword ptr [rsp + 0x68], r13
0x180254306  4889442458      mov qword ptr [rsp + 0x58], rax
0x18025430b  498d55f0        lea rdx, [r13 - 0x10]
0x18025430f  8b451c          mov eax, dword ptr [rbp + 0x1c]
0x180254312  4903c0          add rax, r8
0x180254315  4889742438      mov qword ptr [rsp + 0x38], rsi
0x18025431a  4889442460      mov qword ptr [rsp + 0x60], rax
0x18025431f  41b804000000    mov r8d, 4
0x180254325  8b8500010000    mov eax, dword ptr [rbp + 0x100]
0x18025432b  89442440        mov dword ptr [rsp + 0x40], eax
0x18025432f  8b8510010000    mov eax, dword ptr [rbp + 0x110]
0x180254335  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x18025433a  83f806          cmp eax, 6
0x18025433d  730d            jae 0x18025434c
0x18025433f  413bc0          cmp eax, r8d
0x180254342  410f42c0        cmovb eax, r8d
0x180254346  8944242c        mov dword ptr [rsp + 0x2c], eax
0x18025434a  eb08            jmp 0x180254354
0x18025434c  c744242c06000000  mov dword ptr [rsp + 0x2c], 6
0x180254354  448ba50c010000  mov r12d, dword ptr [rbp + 0x10c]
0x18025435b  4183fc06        cmp r12d, 6
0x18025435f  7309            jae 0x18025436a
0x180254361  453be0          cmp r12d, r8d
0x180254364  450f42e0        cmovb r12d, r8d
0x180254368  eb06            jmp 0x180254370
```

---

## `0x18025e0c0` (2453B, 657 insns)
- Direct calls: 19  Indirect: 0  Callers: 0
- Top mnems: `mov=245, cmp=74, lea=48, sub=47, add=43`

```asm
0x18025e0c0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18025e0c5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x18025e0ca  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18025e0cf  48894c2408      mov qword ptr [rsp + 8], rcx
0x18025e0d4  53              push rbx
0x18025e0d5  55              push rbp
0x18025e0d6  56              push rsi
0x18025e0d7  57              push rdi
0x18025e0d8  4154            push r12
0x18025e0da  4155            push r13
0x18025e0dc  4156            push r14
0x18025e0de  4157            push r15
0x18025e0e0  4881ec88000000  sub rsp, 0x88
0x18025e0e7  488bb424f0000000  mov rsi, qword ptr [rsp + 0xf0]
0x18025e0ef  4c8bf9          mov r15, rcx
0x18025e0f2  4903f1          add rsi, r9
0x18025e0f5  498bf8          mov rdi, r8
0x18025e0f8  458b5718        mov r10d, dword ptr [r15 + 0x18]
0x18025e0fc  4d8b4710        mov r8, qword ptr [r15 + 0x10]
0x18025e100  488d4ef8        lea rcx, [rsi - 8]
0x18025e104  4d8b5f08        mov r11, qword ptr [r15 + 8]
0x18025e108  4c895c2450      mov qword ptr [rsp + 0x50], r11
0x18025e10d  44899424f0000000  mov dword ptr [rsp + 0xf0], r10d
0x18025e115  4b8d0410        lea rax, [r8 + r10]
0x18025e119  4c89442460      mov qword ptr [rsp + 0x60], r8
0x18025e11e  4889442470      mov qword ptr [rsp + 0x70], rax
0x18025e123  4b8d141a        lea rdx, [r10 + r11]
0x18025e127  418b471c        mov eax, dword ptr [r15 + 0x1c]
0x18025e12b  4903c0          add rax, r8
0x18025e12e  4889542468      mov qword ptr [rsp + 0x68], rdx
0x18025e133  4889442478      mov qword ptr [rsp + 0x78], rax
0x18025e138  418b8700010000  mov eax, dword ptr [r15 + 0x100]
0x18025e13f  89442458        mov dword ptr [rsp + 0x58], eax
0x18025e143  418b8710010000  mov eax, dword ptr [r15 + 0x110]
0x18025e14a  83f806          cmp eax, 6
0x18025e14d  7313            jae 0x18025e162
0x18025e14f  41b804000000    mov r8d, 4
0x18025e155  413bc0          cmp eax, r8d
0x18025e158  410f42c0        cmovb eax, r8d
0x18025e15c  89442440        mov dword ptr [rsp + 0x40], eax
0x18025e160  eb08            jmp 0x18025e16a
0x18025e162  c744244006000000  mov dword ptr [rsp + 0x40], 6
0x18025e16a  448b07          mov r8d, dword ptr [rdi]
0x18025e16d  4533e4          xor r12d, r12d
0x18025e170  8b4704          mov eax, dword ptr [rdi + 4]
0x18025e173  4c3bca          cmp r9, rdx
0x18025e176  418bdc          mov ebx, r12d
0x18025e179  4489442420      mov dword ptr [rsp + 0x20], r8d
0x18025e17e  0f94c3          sete bl
0x18025e181  89442444        mov dword ptr [rsp + 0x44], eax
```

---

## `0x180260bc0` (2453B, 657 insns)
- Direct calls: 19  Indirect: 0  Callers: 0
- Top mnems: `mov=245, cmp=74, lea=48, sub=47, add=43`

```asm
0x180260bc0  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x180260bc5  4c89442418      mov qword ptr [rsp + 0x18], r8
0x180260bca  4889542410      mov qword ptr [rsp + 0x10], rdx
0x180260bcf  48894c2408      mov qword ptr [rsp + 8], rcx
0x180260bd4  53              push rbx
0x180260bd5  55              push rbp
0x180260bd6  56              push rsi
0x180260bd7  57              push rdi
0x180260bd8  4154            push r12
0x180260bda  4155            push r13
0x180260bdc  4156            push r14
0x180260bde  4157            push r15
0x180260be0  4881ec88000000  sub rsp, 0x88
0x180260be7  488bb424f0000000  mov rsi, qword ptr [rsp + 0xf0]
0x180260bef  4c8bf9          mov r15, rcx
0x180260bf2  4903f1          add rsi, r9
0x180260bf5  498bf8          mov rdi, r8
0x180260bf8  458b5718        mov r10d, dword ptr [r15 + 0x18]
0x180260bfc  4d8b4710        mov r8, qword ptr [r15 + 0x10]
0x180260c00  488d4ef8        lea rcx, [rsi - 8]
0x180260c04  4d8b5f08        mov r11, qword ptr [r15 + 8]
0x180260c08  4c895c2450      mov qword ptr [rsp + 0x50], r11
0x180260c0d  44899424f0000000  mov dword ptr [rsp + 0xf0], r10d
0x180260c15  4b8d0410        lea rax, [r8 + r10]
0x180260c19  4c89442460      mov qword ptr [rsp + 0x60], r8
0x180260c1e  4889442470      mov qword ptr [rsp + 0x70], rax
0x180260c23  4b8d141a        lea rdx, [r10 + r11]
0x180260c27  418b471c        mov eax, dword ptr [r15 + 0x1c]
0x180260c2b  4903c0          add rax, r8
0x180260c2e  4889542468      mov qword ptr [rsp + 0x68], rdx
0x180260c33  4889442478      mov qword ptr [rsp + 0x78], rax
0x180260c38  418b8700010000  mov eax, dword ptr [r15 + 0x100]
0x180260c3f  89442458        mov dword ptr [rsp + 0x58], eax
0x180260c43  418b8710010000  mov eax, dword ptr [r15 + 0x110]
0x180260c4a  83f806          cmp eax, 6
0x180260c4d  7313            jae 0x180260c62
0x180260c4f  41b804000000    mov r8d, 4
0x180260c55  413bc0          cmp eax, r8d
0x180260c58  410f42c0        cmovb eax, r8d
0x180260c5c  89442440        mov dword ptr [rsp + 0x40], eax
0x180260c60  eb08            jmp 0x180260c6a
0x180260c62  c744244006000000  mov dword ptr [rsp + 0x40], 6
0x180260c6a  448b07          mov r8d, dword ptr [rdi]
0x180260c6d  4533e4          xor r12d, r12d
0x180260c70  8b4704          mov eax, dword ptr [rdi + 4]
0x180260c73  4c3bca          cmp r9, rdx
0x180260c76  418bdc          mov ebx, r12d
0x180260c79  4489442420      mov dword ptr [rsp + 0x20], r8d
0x180260c7e  0f94c3          sete bl
0x180260c81  89442444        mov dword ptr [rsp + 0x44], eax
```

---

## `0x1802797e0` (2429B, 628 insns)
- Direct calls: 6  Indirect: 0  Callers: 0
- Top mnems: `mov=226, cmp=69, add=54, lea=45, sub=28`

```asm
0x1802797e0  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1802797e5  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1802797ea  48894c2408      mov qword ptr [rsp + 8], rcx
0x1802797ef  53              push rbx
0x1802797f0  55              push rbp
0x1802797f1  4154            push r12
0x1802797f3  4156            push r14
0x1802797f5  4157            push r15
0x1802797f7  4881ecf0000000  sub rsp, 0xf0
0x1802797fe  488b6a08        mov rbp, qword ptr [rdx + 8]
0x180279802  4d8bf9          mov r15, r9
0x180279805  8b5a2c          mov ebx, dword ptr [rdx + 0x2c]
0x180279808  4c8bf2          mov r14, rdx
0x18027980b  4c8ba42448010000  mov r12, qword ptr [rsp + 0x148]
0x180279813  4889ac2480000000  mov qword ptr [rsp + 0x80], rbp
0x18027981b  488d042b        lea rax, [rbx + rbp]
0x18027981f  4c3bc8          cmp r9, rax
0x180279822  7312            jae 0x180279836
0x180279824  33c0            xor eax, eax
0x180279826  4881c4f0000000  add rsp, 0xf0
0x18027982d  415f            pop r15
0x18027982f  415e            pop r14
0x180279831  415c            pop r12
0x180279833  5d              pop rbp
0x180279834  5b              pop rbx
0x180279835  c3              ret 
0x180279836  4889b424e8000000  mov qword ptr [rsp + 0xe8], rsi
0x18027983e  418bf7          mov esi, r15d
0x180279841  4889bc24e0000000  mov qword ptr [rsp + 0xe0], rdi
0x180279849  2bf5            sub esi, ebp
0x18027984b  488bbc2440010000  mov rdi, qword ptr [rsp + 0x140]
0x180279853  4c89ac24d8000000  mov qword ptr [rsp + 0xd8], r13
0x18027985b  3bde            cmp ebx, esi
0x18027985d  7336            jae 0x180279895
0x18027985f  90              nop 
0x180279860  8bd3            mov edx, ebx
0x180279862  448bce          mov r9d, esi
0x180279865  4803d5          add rdx, rbp
0x180279868  c744242801000000  mov dword ptr [rsp + 0x28], 1
0x180279870  4c8bc7          mov r8, rdi
0x180279873  c744242003000000  mov dword ptr [rsp + 0x20], 3
0x18027987b  498bce          mov rcx, r14
0x18027987e  e8dde2ffff      call 0x180277b60
0x180279883  03d8            add ebx, eax
0x180279885  3bde            cmp ebx, esi
0x180279887  72d7            jb 0x180279860
0x180279889  498b6e08        mov rbp, qword ptr [r14 + 8]
0x18027988d  4889ac2480000000  mov qword ptr [rsp + 0x80], rbp
0x180279895  498b5670        mov rdx, qword ptr [r14 + 0x70]
0x180279899  b9ff0f0000      mov ecx, 0xfff
```

---

## `0x180270a80` (2365B, 604 insns)
- Direct calls: 5  Indirect: 0  Callers: 6
- Top mnems: `mov=227, cmp=42, add=40, lea=33, sub=26`

```asm
0x180270a80  4053            push rbx
0x180270a82  55              push rbp
0x180270a83  56              push rsi
0x180270a84  57              push rdi
0x180270a85  4154            push r12
0x180270a87  4155            push r13
0x180270a89  4156            push r14
0x180270a8b  4157            push r15
0x180270a8d  4881ecc8010000  sub rsp, 0x1c8
0x180270a94  488b0565950900  mov rax, qword ptr [rip + 0x99565]
0x180270a9b  4833c4          xor rax, rsp
0x180270a9e  48898424b0010000  mov qword ptr [rsp + 0x1b0], rax
0x180270aa6  488b4108        mov rax, qword ptr [rcx + 8]
0x180270aaa  4c8bd9          mov r11, rcx
0x180270aad  8b6934          mov ebp, dword ptr [rcx + 0x34]
0x180270ab0  448bea          mov r13d, edx
0x180270ab3  442be8          sub r13d, eax
0x180270ab6  4889442428      mov qword ptr [rsp + 0x28], rax
0x180270abb  488bfa          mov rdi, rdx
0x180270abe  4889942488000000  mov qword ptr [rsp + 0x88], rdx
0x180270ac6  4d8b7360        mov r14, qword ptr [r11 + 0x60]
0x180270aca  be01000000      mov esi, 1
0x180270acf  8bd6            mov edx, esi
0x180270ad1  4c894c2470      mov qword ptr [rsp + 0x70], r9
0x180270ad6  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x180270ada  498bd8          mov rbx, r8
0x180270add  4c8b4170        mov r8, qword ptr [rcx + 0x70]
0x180270ae1  458bd5          mov r10d, r13d
0x180270ae4  8b4918          mov ecx, dword ptr [rcx + 0x18]
0x180270ae7  4c8b27          mov r12, qword ptr [rdi]
0x180270aea  48898c24a8000000  mov qword ptr [rsp + 0xa8], rcx
0x180270af2  4803c8          add rcx, rax
0x180270af5  48898c2498000000  mov qword ptr [rsp + 0x98], rcx
0x180270afd  418bc5          mov eax, r13d
0x180270b00  418b8b00010000  mov ecx, dword ptr [r11 + 0x100]
0x180270b07  d3e2            shl edx, cl
0x180270b09  418b4b1c        mov ecx, dword ptr [r11 + 0x1c]
0x180270b0d  442bd2          sub r10d, edx
0x180270b10  2bc1            sub eax, ecx
0x180270b12  48895c2458      mov qword ptr [rsp + 0x58], rbx
0x180270b17  3bc2            cmp eax, edx
0x180270b19  4c89442460      mov qword ptr [rsp + 0x60], r8
0x180270b1e  498b93f8000000  mov rdx, qword ptr [r11 + 0xf8]
0x180270b25  8bc6            mov eax, esi
0x180270b27  440f46d1        cmovbe r10d, ecx
0x180270b2b  4c894c2450      mov qword ptr [rsp + 0x50], r9
0x180270b30  41837b2800      cmp dword ptr [r11 + 0x28], 0
0x180270b35  be03000000      mov esi, 3
0x180270b3a  896c2434        mov dword ptr [rsp + 0x34], ebp
0x180270b3e  440f45d1        cmovne r10d, ecx
```

---

## `0x1802725e0` (2365B, 604 insns)
- Direct calls: 5  Indirect: 0  Callers: 6
- Top mnems: `mov=227, cmp=42, add=40, lea=33, sub=26`

```asm
0x1802725e0  4053            push rbx
0x1802725e2  55              push rbp
0x1802725e3  56              push rsi
0x1802725e4  57              push rdi
0x1802725e5  4154            push r12
0x1802725e7  4155            push r13
0x1802725e9  4156            push r14
0x1802725eb  4157            push r15
0x1802725ed  4881ecc8010000  sub rsp, 0x1c8
0x1802725f4  488b05057a0900  mov rax, qword ptr [rip + 0x97a05]
0x1802725fb  4833c4          xor rax, rsp
0x1802725fe  48898424b0010000  mov qword ptr [rsp + 0x1b0], rax
0x180272606  488b4108        mov rax, qword ptr [rcx + 8]
0x18027260a  4c8bd9          mov r11, rcx
0x18027260d  8b6934          mov ebp, dword ptr [rcx + 0x34]
0x180272610  448bea          mov r13d, edx
0x180272613  442be8          sub r13d, eax
0x180272616  4889442428      mov qword ptr [rsp + 0x28], rax
0x18027261b  488bfa          mov rdi, rdx
0x18027261e  4889942488000000  mov qword ptr [rsp + 0x88], rdx
0x180272626  4d8b7360        mov r14, qword ptr [r11 + 0x60]
0x18027262a  be01000000      mov esi, 1
0x18027262f  8bd6            mov edx, esi
0x180272631  4c894c2470      mov qword ptr [rsp + 0x70], r9
0x180272636  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x18027263a  498bd8          mov rbx, r8
0x18027263d  4c8b4170        mov r8, qword ptr [rcx + 0x70]
0x180272641  458bd5          mov r10d, r13d
0x180272644  8b4918          mov ecx, dword ptr [rcx + 0x18]
0x180272647  4c8b27          mov r12, qword ptr [rdi]
0x18027264a  48898c24a8000000  mov qword ptr [rsp + 0xa8], rcx
0x180272652  4803c8          add rcx, rax
0x180272655  48898c2498000000  mov qword ptr [rsp + 0x98], rcx
0x18027265d  418bc5          mov eax, r13d
0x180272660  418b8b00010000  mov ecx, dword ptr [r11 + 0x100]
0x180272667  d3e2            shl edx, cl
0x180272669  418b4b1c        mov ecx, dword ptr [r11 + 0x1c]
0x18027266d  442bd2          sub r10d, edx
0x180272670  2bc1            sub eax, ecx
0x180272672  48895c2458      mov qword ptr [rsp + 0x58], rbx
0x180272677  3bc2            cmp eax, edx
0x180272679  4c89442460      mov qword ptr [rsp + 0x60], r8
0x18027267e  498b93f8000000  mov rdx, qword ptr [r11 + 0xf8]
0x180272685  8bc6            mov eax, esi
0x180272687  440f46d1        cmovbe r10d, ecx
0x18027268b  4c894c2450      mov qword ptr [rsp + 0x50], r9
0x180272690  41837b2800      cmp dword ptr [r11 + 0x28], 0
0x180272695  be03000000      mov esi, 3
0x18027269a  896c2434        mov dword ptr [rsp + 0x34], ebp
0x18027269e  440f45d1        cmovne r10d, ecx
```

---

## `0x18027cc30` (2345B, 589 insns)
- Direct calls: 5  Indirect: 0  Callers: 0
- Top mnems: `mov=247, cmp=60, lea=44, add=44, sub=31`

```asm
0x18027cc30  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18027cc35  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18027cc3a  48894c2408      mov qword ptr [rsp + 8], rcx
0x18027cc3f  53              push rbx
0x18027cc40  55              push rbp
0x18027cc41  56              push rsi
0x18027cc42  4154            push r12
0x18027cc44  4881ecf8000000  sub rsp, 0xf8
0x18027cc4b  8b5a2c          mov ebx, dword ptr [rdx + 0x2c]
0x18027cc4e  498be9          mov rbp, r9
0x18027cc51  4c8b4a08        mov r9, qword ptr [rdx + 8]
0x18027cc55  33f6            xor esi, esi
0x18027cc57  4c8be2          mov r12, rdx
0x18027cc5a  4c894c2470      mov qword ptr [rsp + 0x70], r9
0x18027cc5f  498d0419        lea rax, [r9 + rbx]
0x18027cc63  483be8          cmp rbp, rax
0x18027cc66  730f            jae 0x18027cc77
0x18027cc68  8bc6            mov eax, esi
0x18027cc6a  4881c4f8000000  add rsp, 0xf8
0x18027cc71  415c            pop r12
0x18027cc73  5e              pop rsi
0x18027cc74  5d              pop rbp
0x18027cc75  5b              pop rbx
0x18027cc76  c3              ret 
0x18027cc77  4889bc2430010000  mov qword ptr [rsp + 0x130], rdi
0x18027cc7f  488bbc2440010000  mov rdi, qword ptr [rsp + 0x140]
0x18027cc87  4c89ac24f0000000  mov qword ptr [rsp + 0xf0], r13
0x18027cc8f  4c89b424e8000000  mov qword ptr [rsp + 0xe8], r14
0x18027cc97  448bf5          mov r14d, ebp
0x18027cc9a  452bf1          sub r14d, r9d
0x18027cc9d  4c89bc24e0000000  mov qword ptr [rsp + 0xe0], r15
0x18027cca5  413bde          cmp ebx, r14d
0x18027cca8  733e            jae 0x18027cce8
0x18027ccaa  488b6c2470      mov rbp, qword ptr [rsp + 0x70]
0x18027ccaf  90              nop 
0x18027ccb0  8bd3            mov edx, ebx
0x18027ccb2  458bce          mov r9d, r14d
0x18027ccb5  4803d5          add rdx, rbp
0x18027ccb8  89742428        mov dword ptr [rsp + 0x28], esi
0x18027ccbc  4c8bc7          mov r8, rdi
0x18027ccbf  c744242005000000  mov dword ptr [rsp + 0x20], 5
0x18027ccc7  498bcc          mov rcx, r12
0x18027ccca  e891aeffff      call 0x180277b60
0x18027cccf  03d8            add ebx, eax
0x18027ccd1  413bde          cmp ebx, r14d
0x18027ccd4  72da            jb 0x18027ccb0
0x18027ccd6  4d8b4c2408      mov r9, qword ptr [r12 + 8]
0x18027ccdb  488bac2438010000  mov rbp, qword ptr [rsp + 0x138]
0x18027cce3  4c894c2470      mov qword ptr [rsp + 0x70], r9
0x18027cce8  458b44241c      mov r8d, dword ptr [r12 + 0x1c]
```

---

## `0x18027d560` (2345B, 589 insns)
- Direct calls: 5  Indirect: 0  Callers: 0
- Top mnems: `mov=247, cmp=60, lea=44, add=44, sub=31`

```asm
0x18027d560  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x18027d565  4889542410      mov qword ptr [rsp + 0x10], rdx
0x18027d56a  48894c2408      mov qword ptr [rsp + 8], rcx
0x18027d56f  53              push rbx
0x18027d570  55              push rbp
0x18027d571  56              push rsi
0x18027d572  4154            push r12
0x18027d574  4881ecf8000000  sub rsp, 0xf8
0x18027d57b  8b5a2c          mov ebx, dword ptr [rdx + 0x2c]
0x18027d57e  498be9          mov rbp, r9
0x18027d581  4c8b4a08        mov r9, qword ptr [rdx + 8]
0x18027d585  33f6            xor esi, esi
0x18027d587  4c8be2          mov r12, rdx
0x18027d58a  4c894c2470      mov qword ptr [rsp + 0x70], r9
0x18027d58f  498d0419        lea rax, [r9 + rbx]
0x18027d593  483be8          cmp rbp, rax
0x18027d596  730f            jae 0x18027d5a7
0x18027d598  8bc6            mov eax, esi
0x18027d59a  4881c4f8000000  add rsp, 0xf8
0x18027d5a1  415c            pop r12
0x18027d5a3  5e              pop rsi
0x18027d5a4  5d              pop rbp
0x18027d5a5  5b              pop rbx
0x18027d5a6  c3              ret 
0x18027d5a7  4889bc2430010000  mov qword ptr [rsp + 0x130], rdi
0x18027d5af  488bbc2440010000  mov rdi, qword ptr [rsp + 0x140]
0x18027d5b7  4c89ac24f0000000  mov qword ptr [rsp + 0xf0], r13
0x18027d5bf  4c89b424e8000000  mov qword ptr [rsp + 0xe8], r14
0x18027d5c7  448bf5          mov r14d, ebp
0x18027d5ca  452bf1          sub r14d, r9d
0x18027d5cd  4c89bc24e0000000  mov qword ptr [rsp + 0xe0], r15
0x18027d5d5  413bde          cmp ebx, r14d
0x18027d5d8  733e            jae 0x18027d618
0x18027d5da  488b6c2470      mov rbp, qword ptr [rsp + 0x70]
0x18027d5df  90              nop 
0x18027d5e0  8bd3            mov edx, ebx
0x18027d5e2  458bce          mov r9d, r14d
0x18027d5e5  4803d5          add rdx, rbp
0x18027d5e8  89742428        mov dword ptr [rsp + 0x28], esi
0x18027d5ec  4c8bc7          mov r8, rdi
0x18027d5ef  c744242006000000  mov dword ptr [rsp + 0x20], 6
0x18027d5f7  498bcc          mov rcx, r12
0x18027d5fa  e861a5ffff      call 0x180277b60
0x18027d5ff  03d8            add ebx, eax
0x18027d601  413bde          cmp ebx, r14d
0x18027d604  72da            jb 0x18027d5e0
0x18027d606  4d8b4c2408      mov r9, qword ptr [r12 + 8]
0x18027d60b  488bac2438010000  mov rbp, qword ptr [rsp + 0x138]
0x18027d613  4c894c2470      mov qword ptr [rsp + 0x70], r9
0x18027d618  458b44241c      mov r8d, dword ptr [r12 + 0x1c]
```

---

