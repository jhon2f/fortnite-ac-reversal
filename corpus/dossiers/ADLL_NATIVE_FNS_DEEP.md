# adll — native (non-VMP, non-obf) functions, top 50 by size

99 candidate native functions. Top 50 with full disasm (up to 50 insns each).

---

## `0x1800dc060` (7460B, 1959 insns)
- Direct calls: 13  Indirect: 10  Callers: 2
- Strings: `A:null` `A:0123456789ABCDEFXP` `A:0123456789abcdefxp` `A:0123456789ABCDEFXP` 

```asm
0x1800dc060  488bc4          mov rax, rsp
0x1800dc063  4c894018        mov qword ptr [rax + 0x18], r8
0x1800dc067  48895010        mov qword ptr [rax + 0x10], rdx
0x1800dc06b  48894808        mov qword ptr [rax + 8], rcx
0x1800dc06f  55              push rbp
0x1800dc070  53              push rbx
0x1800dc071  56              push rsi
0x1800dc072  57              push rdi
0x1800dc073  4154            push r12
0x1800dc075  4155            push r13
0x1800dc077  4156            push r14
0x1800dc079  4157            push r15
0x1800dc07b  488da8f8fdffff  lea rbp, [rax - 0x208]
0x1800dc082  4881ecc8020000  sub rsp, 0x2c8
0x1800dc089  0f2970a8        movaps xmmword ptr [rax - 0x58], xmm6
0x1800dc08d  4533f6          xor r14d, r14d
0x1800dc090  f20f1035b8e50000  movsd xmm6, qword ptr [rip + 0xe5b8]
0x1800dc098  498bd9          mov rbx, r9
0x1800dc09b  0f297898        movaps xmmword ptr [rax - 0x68], xmm7
0x1800dc09f  4d8bd8          mov r11, r8
0x1800dc0a2  f20f103d96e50000  movsd xmm7, qword ptr [rip + 0xe596]
0x1800dc0aa  4c8bca          mov r9, rdx
0x1800dc0ad  440f294088      movaps xmmword ptr [rax - 0x78], xmm8
0x1800dc0b2  4c8be9          mov r13, rcx
0x1800dc0b5  f2440f10058ae50000  movsd xmm8, qword ptr [rip + 0xe58a]
0x1800dc0be  458bfe          mov r15d, r14d
0x1800dc0c1  4489742440      mov dword ptr [rsp + 0x40], r14d
0x1800dc0c6  498bf0          mov rsi, r8
0x1800dc0c9  0f1f8000000000  nop dword ptr [rax]
0x1800dc0d0  f6c303          test bl, 3
0x1800dc0d3  7565            jne 0x1800dc13a
0x1800dc0d5  8b13            mov edx, dword ptr [rbx]
0x1800dc0d7  8bca            mov ecx, edx
0x1800dc0d9  8bc2            mov eax, edx
0x1800dc0db  f7d1            not ecx
0x1800dc0dd  3525252525      xor eax, 0x25252525
0x1800dc0e2  81e180808080    and ecx, 0x80808080
0x1800dc0e8  2d01010101      sub eax, 0x1010101
0x1800dc0ed  85c1            test ecx, eax
0x1800dc0ef  7549            jne 0x1800dc13a
0x1800dc0f1  8d82fffefefe    lea eax, [rdx - 0x1010101]
0x1800dc0f7  85c1            test ecx, eax
0x1800dc0f9  0f85a6000000    jne 0x1800dc1a5
0x1800dc0ff  90              nop 
0x1800dc100  4d85ed          test r13, r13
0x1800dc103  740f            je 0x1800dc114
0x1800dc105  418bc3          mov eax, r11d
0x1800dc108  2bc6            sub eax, esi
0x1800dc10a  0500020000      add eax, 0x200
0x1800dc10f  83f804          cmp eax, 4
```

---

## `0x1800a22aa` (6175B, 1913 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x1800a22aa  4157            push r15
0x1800a22ac  4156            push r14
0x1800a22ae  4155            push r13
0x1800a22b0  4154            push r12
0x1800a22b2  56              push rsi
0x1800a22b3  57              push rdi
0x1800a22b4  55              push rbp
0x1800a22b5  53              push rbx
0x1800a22b6  4881ec48010000  sub rsp, 0x148
0x1800a22bd  440f298c2430010000  movaps xmmword ptr [rsp + 0x130], xmm9
0x1800a22c6  440f29842420010000  movaps xmmword ptr [rsp + 0x120], xmm8
0x1800a22cf  0f29bc2410010000  movaps xmmword ptr [rsp + 0x110], xmm7
0x1800a22d7  0f29b42400010000  movaps xmmword ptr [rsp + 0x100], xmm6
0x1800a22df  4989d2          mov r10, rdx
0x1800a22e2  4889cf          mov rdi, rcx
0x1800a22e5  49b9a2f5d76f2dde8376  movabs r9, 0x7683de2d6fd7f5a2
0x1800a22ef  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800a22f9  4c89c2          mov rdx, r8
0x1800a22fc  480fafd0        imul rdx, rax
0x1800a2300  4989d3          mov r11, rdx
0x1800a2303  49c1eb20        shr r11, 0x20
0x1800a2307  4889d1          mov rcx, rdx
0x1800a230a  48c1e93c        shr rcx, 0x3c
0x1800a230e  49d3eb          shr r11, cl
0x1800a2311  4931d3          xor r11, rdx
0x1800a2314  4c0fafd8        imul r11, rax
0x1800a2318  4d31c3          xor r11, r8
0x1800a231b  4d0fafcb        imul r9, r11
0x1800a231f  488b0542bc0500  mov rax, qword ptr [rip + 0x5bc42]
0x1800a2326  49f7d9          neg r9
0x1800a2329  428b0408        mov eax, dword ptr [rax + r9]
0x1800a232d  85c0            test eax, eax
0x1800a232f  754d            jne 0x1800a237e
0x1800a2331  4169c3684843fb  imul eax, r11d, 0xfb434868
0x1800a2338  35d7f8fa97      xor eax, 0x97faf8d7
0x1800a233d  31c9            xor ecx, ecx
0x1800a233f  4c87c3          xchg rbx, r8
0x1800a2342  0fa2            cpuid 
0x1800a2344  4c87c3          xchg rbx, r8
0x1800a2347  4169cb30cb0b16  imul ecx, r11d, 0x160bcb30
0x1800a234e  81f160c68afd    xor ecx, 0xfd8ac660
0x1800a2354  4169d306eda0bc  imul edx, r11d, 0xbca0ed06
0x1800a235b  81f2f31f6cc9    xor edx, 0xc96c1ff3
0x1800a2361  4169c3930f307f  imul eax, r11d, 0x7f300f93
0x1800a2368  352732da73      xor eax, 0x73da3227
0x1800a236d  4185c8          test r8d, ecx
0x1800a2370  0f44c2          cmove eax, edx
0x1800a2373  488b0deebb0500  mov rcx, qword ptr [rip + 0x5bbee]
0x1800a237a  42890409        mov dword ptr [rcx + r9], eax
0x1800a237e  48bac323ca06d88422e5  movabs rdx, 0xe52284d806ca23c3
```

---

## `0x18006ea61` (5964B, 1898 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x18006ea61  4157            push r15
0x18006ea63  4156            push r14
0x18006ea65  4155            push r13
0x18006ea67  4154            push r12
0x18006ea69  56              push rsi
0x18006ea6a  57              push rdi
0x18006ea6b  55              push rbp
0x18006ea6c  53              push rbx
0x18006ea6d  4881ecb8000000  sub rsp, 0xb8
0x18006ea74  4989ca          mov r10, rcx
0x18006ea77  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18006ea81  480fafc1        imul rax, rcx
0x18006ea85  4989c1          mov r9, rax
0x18006ea88  49c1e920        shr r9, 0x20
0x18006ea8c  4889c1          mov rcx, rax
0x18006ea8f  48c1e93c        shr rcx, 0x3c
0x18006ea93  49d3e9          shr r9, cl
0x18006ea96  4431c8          xor eax, r9d
0x18006ea99  69c0eb113113    imul eax, eax, 0x133111eb
0x18006ea9f  4131c2          xor r10d, eax
0x18006eaa2  410fb630        movzx esi, byte ptr [r8]
0x18006eaa6  416bc26c        imul eax, r10d, 0x6c
0x18006eaaa  4d89d4          mov r12, r10
0x18006eaad  34f8            xor al, 0xf8
0x18006eaaf  89c1            mov ecx, eax
0x18006eab1  d3e6            shl esi, cl
0x18006eab3  450fb64801      movzx r9d, byte ptr [r8 + 1]
0x18006eab8  456bd4d3        imul r10d, r12d, -0x2d
0x18006eabc  4180f2e8        xor r10b, 0xe8
0x18006eac0  4489d1          mov ecx, r10d
0x18006eac3  41d3e1          shl r9d, cl
0x18006eac6  410fb67802      movzx edi, byte ptr [r8 + 2]
0x18006eacb  456bdce9        imul r11d, r12d, -0x17
0x18006eacf  4489d9          mov ecx, r11d
0x18006ead2  d3e7            shl edi, cl
0x18006ead4  4109f1          or r9d, esi
0x18006ead7  410fb66803      movzx ebp, byte ptr [r8 + 3]
0x18006eadc  410fb67004      movzx esi, byte ptr [r8 + 4]
0x18006eae1  89c1            mov ecx, eax
0x18006eae3  d3e6            shl esi, cl
0x18006eae5  410fb65805      movzx ebx, byte ptr [r8 + 5]
0x18006eaea  4489d1          mov ecx, r10d
0x18006eaed  d3e3            shl ebx, cl
0x18006eaef  09fd            or ebp, edi
0x18006eaf1  4409cd          or ebp, r9d
0x18006eaf4  896c2418        mov dword ptr [rsp + 0x18], ebp
0x18006eaf8  09f3            or ebx, esi
0x18006eafa  450fb64806      movzx r9d, byte ptr [r8 + 6]
0x18006eaff  4489d9          mov ecx, r11d
0x18006eb02  41d3e1          shl r9d, cl
```

---

## `0x1800d5580` (5337B, 1395 insns)
- Direct calls: 4  Indirect: 0  Callers: 1

```asm
0x1800d5580  488bc4          mov rax, rsp
0x1800d5583  48895820        mov qword ptr [rax + 0x20], rbx
0x1800d5587  4c894018        mov qword ptr [rax + 0x18], r8
0x1800d558b  48894808        mov qword ptr [rax + 8], rcx
0x1800d558f  55              push rbp
0x1800d5590  56              push rsi
0x1800d5591  57              push rdi
0x1800d5592  4154            push r12
0x1800d5594  4155            push r13
0x1800d5596  4156            push r14
0x1800d5598  4157            push r15
0x1800d559a  488da8e8feffff  lea rbp, [rax - 0x118]
0x1800d55a1  4881ece0010000  sub rsp, 0x1e0
0x1800d55a8  4c8b8548010000  mov r8, qword ptr [rbp + 0x148]
0x1800d55af  488bd9          mov rbx, rcx
0x1800d55b2  488bbd50010000  mov rdi, qword ptr [rbp + 0x150]
0x1800d55b9  4803ca          add rcx, rdx
0x1800d55bc  48894c2460      mov qword ptr [rsp + 0x60], rcx
0x1800d55c1  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x1800d55c5  498b4850        mov rcx, qword ptr [r8 + 0x50]
0x1800d55c9  498b4040        mov rax, qword ptr [r8 + 0x40]
0x1800d55cd  4d8b8888000000  mov r9, qword ptr [r8 + 0x88]
0x1800d55d4  498b7010        mov rsi, qword ptr [r8 + 0x10]
0x1800d55d8  4d8b7878        mov r15, qword ptr [r8 + 0x78]
0x1800d55dc  4d8b6038        mov r12, qword ptr [r8 + 0x38]
0x1800d55e0  4d8b7020        mov r14, qword ptr [r8 + 0x20]
0x1800d55e4  4d8b6848        mov r13, qword ptr [r8 + 0x48]
0x1800d55e8  8b3f            mov edi, dword ptr [rdi]
0x1800d55ea  660f6f35be4b0100  movdqa xmm6, xmmword ptr [rip + 0x14bbe]
0x1800d55f2  48894c2430      mov qword ptr [rsp + 0x30], rcx
0x1800d55f7  48894d88        mov qword ptr [rbp - 0x78], rcx
0x1800d55fb  498b4818        mov rcx, qword ptr [r8 + 0x18]
0x1800d55ff  48894c2448      mov qword ptr [rsp + 0x48], rcx
0x1800d5604  498b8880000000  mov rcx, qword ptr [r8 + 0x80]
0x1800d560b  4c8bc0          mov r8, rax
0x1800d560e  48894c2470      mov qword ptr [rsp + 0x70], rcx
0x1800d5613  4d2bc4          sub r8, r12
0x1800d5616  b971000000      mov ecx, 0x71
0x1800d561b  4889442458      mov qword ptr [rsp + 0x58], rax
0x1800d5620  4c3bc1          cmp r8, rcx
0x1800d5623  48894580        mov qword ptr [rbp - 0x80], rax
0x1800d5627  4c894c2478      mov qword ptr [rsp + 0x78], r9
0x1800d562c  4c0f4fc1        cmovg r8, rcx
0x1800d5630  4889742420      mov qword ptr [rsp + 0x20], rsi
0x1800d5635  492bc0          sub rax, r8
0x1800d5638  4c897c2428      mov qword ptr [rsp + 0x28], r15
0x1800d563d  488d4d51        lea rcx, [rbp + 0x51]
0x1800d5641  4889442440      mov qword ptr [rsp + 0x40], rax
0x1800d5646  488bd0          mov rdx, rax
0x1800d5649  492bc8          sub rcx, r8
```

---

## `0x1800d6a60` (4995B, 1320 insns)
- Direct calls: 5  Indirect: 0  Callers: 1

```asm
0x1800d6a60  488bc4          mov rax, rsp
0x1800d6a63  48895820        mov qword ptr [rax + 0x20], rbx
0x1800d6a67  4c894018        mov qword ptr [rax + 0x18], r8
0x1800d6a6b  48894808        mov qword ptr [rax + 8], rcx
0x1800d6a6f  55              push rbp
0x1800d6a70  56              push rsi
0x1800d6a71  57              push rdi
0x1800d6a72  4154            push r12
0x1800d6a74  4155            push r13
0x1800d6a76  4156            push r14
0x1800d6a78  4157            push r15
0x1800d6a7a  488da8e8feffff  lea rbp, [rax - 0x118]
0x1800d6a81  4881ece0010000  sub rsp, 0x1e0
0x1800d6a88  4c8b8548010000  mov r8, qword ptr [rbp + 0x148]
0x1800d6a8f  488bd9          mov rbx, rcx
0x1800d6a92  488bbd50010000  mov rdi, qword ptr [rbp + 0x150]
0x1800d6a99  4803ca          add rcx, rdx
0x1800d6a9c  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x1800d6aa1  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x1800d6aa5  498b4850        mov rcx, qword ptr [r8 + 0x50]
0x1800d6aa9  498b4040        mov rax, qword ptr [r8 + 0x40]
0x1800d6aad  4d8b8888000000  mov r9, qword ptr [r8 + 0x88]
0x1800d6ab4  498b7010        mov rsi, qword ptr [r8 + 0x10]
0x1800d6ab8  4d8b7878        mov r15, qword ptr [r8 + 0x78]
0x1800d6abc  4d8b6038        mov r12, qword ptr [r8 + 0x38]
0x1800d6ac0  4d8b7020        mov r14, qword ptr [r8 + 0x20]
0x1800d6ac4  4d8b6848        mov r13, qword ptr [r8 + 0x48]
0x1800d6ac8  8b3f            mov edi, dword ptr [rdi]
0x1800d6aca  660f6f35de360100  movdqa xmm6, xmmword ptr [rip + 0x136de]
0x1800d6ad2  48894c2428      mov qword ptr [rsp + 0x28], rcx
0x1800d6ad7  48894d88        mov qword ptr [rbp - 0x78], rcx
0x1800d6adb  498b4818        mov rcx, qword ptr [r8 + 0x18]
0x1800d6adf  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x1800d6ae4  498b8880000000  mov rcx, qword ptr [r8 + 0x80]
0x1800d6aeb  4c8bc0          mov r8, rax
0x1800d6aee  48894c2470      mov qword ptr [rsp + 0x70], rcx
0x1800d6af3  4d2bc4          sub r8, r12
0x1800d6af6  b971000000      mov ecx, 0x71
0x1800d6afb  4889442438      mov qword ptr [rsp + 0x38], rax
0x1800d6b00  4c3bc1          cmp r8, rcx
0x1800d6b03  48894580        mov qword ptr [rbp - 0x80], rax
0x1800d6b07  4c894c2478      mov qword ptr [rsp + 0x78], r9
0x1800d6b0c  4c0f4fc1        cmovg r8, rcx
0x1800d6b10  4889742430      mov qword ptr [rsp + 0x30], rsi
0x1800d6b15  492bc0          sub rax, r8
0x1800d6b18  4c897c2460      mov qword ptr [rsp + 0x60], r15
0x1800d6b1d  488d4d51        lea rcx, [rbp + 0x51]
0x1800d6b21  4889442448      mov qword ptr [rsp + 0x48], rax
0x1800d6b26  488bd0          mov rdx, rax
0x1800d6b29  492bc8          sub rcx, r8
```

---

## `0x18004a0d7` (4944B, 1204 insns)
- Direct calls: 24  Indirect: 0  Callers: 0

```asm
0x18004a0d7  4157            push r15
0x18004a0d9  4156            push r14
0x18004a0db  4155            push r13
0x18004a0dd  4154            push r12
0x18004a0df  56              push rsi
0x18004a0e0  57              push rdi
0x18004a0e1  55              push rbp
0x18004a0e2  53              push rbx
0x18004a0e3  4881ece8000000  sub rsp, 0xe8
0x18004a0ea  66440f299424d0000000  movapd xmmword ptr [rsp + 0xd0], xmm10
0x18004a0f4  66440f298c24c0000000  movapd xmmword ptr [rsp + 0xc0], xmm9
0x18004a0fe  66440f298424b0000000  movapd xmmword ptr [rsp + 0xb0], xmm8
0x18004a108  660f29bc24a0000000  movapd xmmword ptr [rsp + 0xa0], xmm7
0x18004a111  660f29b42490000000  movapd xmmword ptr [rsp + 0x90], xmm6
0x18004a11a  4c89c3          mov rbx, r8
0x18004a11d  488db42448010000  lea rsi, [rsp + 0x148]
0x18004a125  4c890e          mov qword ptr [rsi], r9
0x18004a128  4889b42488000000  mov qword ptr [rsp + 0x88], rsi
0x18004a130  4885c9          test rcx, rcx
0x18004a133  0f94c0          sete al
0x18004a136  4d85c0          test r8, r8
0x18004a139  410f94c0        sete r8b
0x18004a13d  bdfeffffff      mov ebp, 0xfffffffe
0x18004a142  4108c0          or r8b, al
0x18004a145  0f859b120000    jne 0x18004b3e6
0x18004a14b  48894c2460      mov qword ptr [rsp + 0x60], rcx
0x18004a150  66c7010000      mov word ptr [rcx], 0
0x18004a155  4889542458      mov qword ptr [rsp + 0x58], rdx
0x18004a15a  488d0c12        lea rcx, [rdx + rdx]
0x18004a15e  48ba19eb67c925d0ce12  movabs rdx, 0x12ced025c967eb19
0x18004a168  e8302b0600      call 0x1800acc9d
0x18004a16d  4885c0          test rax, rax
0x18004a170  0f840e120000    je 0x18004b384
0x18004a176  4889c7          mov rdi, rax
0x18004a179  0fb703          movzx eax, word ptr [rbx]
0x18004a17c  6685c0          test ax, ax
0x18004a17f  0f8406120000    je 0x18004b38b
0x18004a185  4889742450      mov qword ptr [rsp + 0x50], rsi
0x18004a18a  660f2835ce040a00  movapd xmm6, xmmword ptr [rip + 0xa04ce]
0x18004a192  f20f103d169f0a00  movsd xmm7, qword ptr [rip + 0xa9f16]
0x18004a19a  f2440f10057d170a00  movsd xmm8, qword ptr [rip + 0xa177d]
0x18004a1a3  66450f57c9      xorpd xmm9, xmm9
0x18004a1a8  4c8b542460      mov r10, qword ptr [rsp + 0x60]
0x18004a1ad  4d89d5          mov r13, r10
0x18004a1b0  488b542458      mov rdx, qword ptr [rsp + 0x58]
0x18004a1b5  4c89ee          mov rsi, r13
0x18004a1b8  4c29d6          sub rsi, r10
0x18004a1bb  4889f5          mov rbp, rsi
0x18004a1be  48d1ed          shr rbp, 1
0x18004a1c1  448d6501        lea r12d, [rbp + 1]
```

---

## `0x1800d7e00` (4751B, 1264 insns)
- Direct calls: 4  Indirect: 0  Callers: 1

```asm
0x1800d7e00  488bc4          mov rax, rsp
0x1800d7e03  4c894820        mov qword ptr [rax + 0x20], r9
0x1800d7e07  4c894018        mov qword ptr [rax + 0x18], r8
0x1800d7e0b  55              push rbp
0x1800d7e0c  53              push rbx
0x1800d7e0d  56              push rsi
0x1800d7e0e  57              push rdi
0x1800d7e0f  4154            push r12
0x1800d7e11  4155            push r13
0x1800d7e13  4156            push r14
0x1800d7e15  4157            push r15
0x1800d7e17  488da818ffffff  lea rbp, [rax - 0xe8]
0x1800d7e1e  4881eca8010000  sub rsp, 0x1a8
0x1800d7e25  488bb520010000  mov rsi, qword ptr [rbp + 0x120]
0x1800d7e2c  488d5908        lea rbx, [rcx + 8]
0x1800d7e30  4803ca          add rcx, rdx
0x1800d7e33  0f2970a8        movaps xmmword ptr [rax - 0x58], xmm6
0x1800d7e37  660f6f3571230100  movdqa xmm6, xmmword ptr [rip + 0x12371]
0x1800d7e3f  4d8be9          mov r13, r9
0x1800d7e42  4c8b8d18010000  mov r9, qword ptr [rbp + 0x118]
0x1800d7e49  8b36            mov esi, dword ptr [rsi]
0x1800d7e4b  48894c2448      mov qword ptr [rsp + 0x48], rcx
0x1800d7e50  498b4140        mov rax, qword ptr [r9 + 0x40]
0x1800d7e54  498b4950        mov rcx, qword ptr [r9 + 0x50]
0x1800d7e58  4d8b8188000000  mov r8, qword ptr [r9 + 0x88]
0x1800d7e5f  498b7938        mov rdi, qword ptr [r9 + 0x38]
0x1800d7e63  4d8b6120        mov r12, qword ptr [r9 + 0x20]
0x1800d7e67  4d8b7148        mov r14, qword ptr [r9 + 0x48]
0x1800d7e6b  4d8b7910        mov r15, qword ptr [r9 + 0x10]
0x1800d7e6f  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x1800d7e74  48894c2458      mov qword ptr [rsp + 0x58], rcx
0x1800d7e79  498b4918        mov rcx, qword ptr [r9 + 0x18]
0x1800d7e7d  4c89442440      mov qword ptr [rsp + 0x40], r8
0x1800d7e82  4c8bc0          mov r8, rax
0x1800d7e85  48894c2438      mov qword ptr [rsp + 0x38], rcx
0x1800d7e8a  4c2bc7          sub r8, rdi
0x1800d7e8d  b971000000      mov ecx, 0x71
0x1800d7e92  488985f8000000  mov qword ptr [rbp + 0xf8], rax
0x1800d7e99  4c3bc1          cmp r8, rcx
0x1800d7e9c  4889442450      mov qword ptr [rsp + 0x50], rax
0x1800d7ea1  4c0f4fc1        cmovg r8, rcx
0x1800d7ea5  488d4d11        lea rcx, [rbp + 0x11]
0x1800d7ea9  492bc0          sub rax, r8
0x1800d7eac  492bc8          sub rcx, r8
0x1800d7eaf  488bd0          mov rdx, rax
0x1800d7eb2  4889442430      mov qword ptr [rsp + 0x30], rax
0x1800d7eb7  e8a40d0100      call 0x1800e8c60
0x1800d7ebc  0f57c0          xorps xmm0, xmm0
0x1800d7ebf  33c0            xor eax, eax
0x1800d7ec1  888581000000    mov byte ptr [rbp + 0x81], al
```

---

## `0x180048d03` (4580B, 1189 insns)
- Direct calls: 26  Indirect: 0  Callers: 1

```asm
0x180048d03  4157            push r15
0x180048d05  4156            push r14
0x180048d07  4155            push r13
0x180048d09  4154            push r12
0x180048d0b  56              push rsi
0x180048d0c  57              push rdi
0x180048d0d  55              push rbp
0x180048d0e  53              push rbx
0x180048d0f  4881ecf8000000  sub rsp, 0xf8
0x180048d16  66440f299424e0000000  movapd xmmword ptr [rsp + 0xe0], xmm10
0x180048d20  66440f298c24d0000000  movapd xmmword ptr [rsp + 0xd0], xmm9
0x180048d2a  66440f298424c0000000  movapd xmmword ptr [rsp + 0xc0], xmm8
0x180048d34  660f29bc24b0000000  movapd xmmword ptr [rsp + 0xb0], xmm7
0x180048d3d  660f29b424a0000000  movapd xmmword ptr [rsp + 0xa0], xmm6
0x180048d46  4889d3          mov rbx, rdx
0x180048d49  4989cf          mov r15, rcx
0x180048d4c  4c8da42458010000  lea r12, [rsp + 0x158]
0x180048d54  4d890c24        mov qword ptr [r12], r9
0x180048d58  4c89a42498000000  mov qword ptr [rsp + 0x98], r12
0x180048d60  4885c9          test rcx, rcx
0x180048d63  0f94c0          sete al
0x180048d66  85db            test ebx, ebx
0x180048d68  0f94c1          sete cl
0x180048d6b  08c1            or cl, al
0x180048d6d  4d85c0          test r8, r8
0x180048d70  0f94c0          sete al
0x180048d73  befeffffff      mov esi, 0xfffffffe
0x180048d78  08c8            or al, cl
0x180048d7a  0f8512110000    jne 0x180049e92
0x180048d80  4c89c7          mov rdi, r8
0x180048d83  41c60700        mov byte ptr [r15], 0
0x180048d87  89d9            mov ecx, ebx
0x180048d89  48ba19eb67c925d0ce12  movabs rdx, 0x12ced025c967eb19
0x180048d93  48894c2470      mov qword ptr [rsp + 0x70], rcx
0x180048d98  e8003f0600      call 0x1800acc9d
0x180048d9d  4885c0          test rax, rax
0x180048da0  0f84a9100000    je 0x180049e4f
0x180048da6  4989c6          mov r14, rax
0x180048da9  8a07            mov al, byte ptr [rdi]
0x180048dab  84c0            test al, al
0x180048dad  0f84a3100000    je 0x180049e56
0x180048db3  4c89642460      mov qword ptr [rsp + 0x60], r12
0x180048db8  4c89f1          mov rcx, r14
0x180048dbb  48f7d1          not rcx
0x180048dbe  48898c2480000000  mov qword ptr [rsp + 0x80], rcx
0x180048dc6  660f283592180a00  movapd xmm6, xmmword ptr [rip + 0xa1892]
0x180048dce  f20f103ddab20a00  movsd xmm7, qword ptr [rip + 0xab2da]
0x180048dd6  f2440f1005412b0a00  movsd xmm8, qword ptr [rip + 0xa2b41]
0x180048ddf  66450f57c9      xorpd xmm9, xmm9
0x180048de4  4d89fc          mov r12, r15
```

---

## `0x1800e2300` (4567B, 1101 insns)
- Direct calls: 16  Indirect: 0  Callers: 3
- Strings: `A: identity` 

```asm
0x1800e2300  363636363636363636364c894c2420  mov qword ptr ss:[rsp + 0x20], r9
0x1800e230f  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800e2314  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800e2319  55              push rbp
0x1800e231a  53              push rbx
0x1800e231b  56              push rsi
0x1800e231c  57              push rdi
0x1800e231d  4154            push r12
0x1800e231f  4155            push r13
0x1800e2321  4156            push r14
0x1800e2323  4157            push r15
0x1800e2325  488dac24a8fbffff  lea rbp, [rsp - 0x458]
0x1800e232d  4881ec58050000  sub rsp, 0x558
0x1800e2334  488bc2          mov rax, rdx
0x1800e2337  4d8bf8          mov r15, r8
0x1800e233a  482bc1          sub rax, rcx
0x1800e233d  488bf2          mov rsi, rdx
0x1800e2340  4883f803        cmp rax, 3
0x1800e2344  0f8c72110000    jl 0x1800e34bc
0x1800e234a  0fb619          movzx ebx, byte ptr [rcx]
0x1800e234d  488d7901        lea rdi, [rcx + 1]
0x1800e2351  81fb80000000    cmp ebx, 0x80
0x1800e2357  0f825f110000    jb 0x1800e34bc
0x1800e235d  4c8b85d0040000  mov r8, qword ptr [rbp + 0x4d0]
0x1800e2364  83e33f          and ebx, 0x3f
0x1800e2367  4c8bb5e8040000  mov r14, qword ptr [rbp + 0x4e8]
0x1800e236e  418bc0          mov eax, r8d
0x1800e2371  4c8b9df0040000  mov r11, qword ptr [rbp + 0x4f0]
0x1800e2378  0f45c3          cmovne eax, ebx
0x1800e237b  89442478        mov dword ptr [rsp + 0x78], eax
0x1800e237f  895c2448        mov dword ptr [rsp + 0x48], ebx
0x1800e2383  4d3bfe          cmp r15, r14
0x1800e2386  7525            jne 0x1800e23ad
0x1800e2388  498bc3          mov rax, r11
0x1800e238b  492bc6          sub rax, r14
0x1800e238e  482d00e80000    sub rax, 0xe800
0x1800e2394  4899            cqo 
0x1800e2396  482bc2          sub rax, rdx
0x1800e2399  48d1f8          sar rax, 1
0x1800e239c  4c03f0          add r14, rax
0x1800e239f  8b442478        mov eax, dword ptr [rsp + 0x78]
0x1800e23a3  4d8bce          mov r9, r14
0x1800e23a6  4c89b5b8040000  mov qword ptr [rbp + 0x4b8], r14
0x1800e23ad  85db            test ebx, ebx
0x1800e23af  7511            jne 0x1800e23c2
0x1800e23b1  3e3e4d8be7      mov r12, r15
0x1800e23b6  4c894da0        mov qword ptr [rbp - 0x60], r9
0x1800e23ba  889da8040000    mov byte ptr [rbp + 0x4a8], bl
0x1800e23c0  eb0e            jmp 0x1800e23d0
0x1800e23c2  4d8be6          mov r12, r14
```

---

## `0x1800d90a0` (4369B, 1186 insns)
- Direct calls: 5  Indirect: 0  Callers: 1

```asm
0x1800d90a0  488bc4          mov rax, rsp
0x1800d90a3  4c894820        mov qword ptr [rax + 0x20], r9
0x1800d90a7  4c894018        mov qword ptr [rax + 0x18], r8
0x1800d90ab  55              push rbp
0x1800d90ac  53              push rbx
0x1800d90ad  56              push rsi
0x1800d90ae  57              push rdi
0x1800d90af  4154            push r12
0x1800d90b1  4155            push r13
0x1800d90b3  4156            push r14
0x1800d90b5  4157            push r15
0x1800d90b7  488da818ffffff  lea rbp, [rax - 0xe8]
0x1800d90be  4881eca8010000  sub rsp, 0x1a8
0x1800d90c5  488bb520010000  mov rsi, qword ptr [rbp + 0x120]
0x1800d90cc  488d5908        lea rbx, [rcx + 8]
0x1800d90d0  4803ca          add rcx, rdx
0x1800d90d3  0f2970a8        movaps xmmword ptr [rax - 0x58], xmm6
0x1800d90d7  660f6f35d1100100  movdqa xmm6, xmmword ptr [rip + 0x110d1]
0x1800d90df  4d8be9          mov r13, r9
0x1800d90e2  4c8b8d18010000  mov r9, qword ptr [rbp + 0x118]
0x1800d90e9  8b36            mov esi, dword ptr [rsi]
0x1800d90eb  48894c2438      mov qword ptr [rsp + 0x38], rcx
0x1800d90f0  498b4140        mov rax, qword ptr [r9 + 0x40]
0x1800d90f4  498b4950        mov rcx, qword ptr [r9 + 0x50]
0x1800d90f8  4d8b8188000000  mov r8, qword ptr [r9 + 0x88]
0x1800d90ff  498b7938        mov rdi, qword ptr [r9 + 0x38]
0x1800d9103  4d8b6120        mov r12, qword ptr [r9 + 0x20]
0x1800d9107  4d8b7148        mov r14, qword ptr [r9 + 0x48]
0x1800d910b  4d8b7910        mov r15, qword ptr [r9 + 0x10]
0x1800d910f  48894c2420      mov qword ptr [rsp + 0x20], rcx
0x1800d9114  48894c2458      mov qword ptr [rsp + 0x58], rcx
0x1800d9119  498b4918        mov rcx, qword ptr [r9 + 0x18]
0x1800d911d  4c89442448      mov qword ptr [rsp + 0x48], r8
0x1800d9122  4c8bc0          mov r8, rax
0x1800d9125  48894c2440      mov qword ptr [rsp + 0x40], rcx
0x1800d912a  4c2bc7          sub r8, rdi
0x1800d912d  b971000000      mov ecx, 0x71
0x1800d9132  488985f8000000  mov qword ptr [rbp + 0xf8], rax
0x1800d9139  4c3bc1          cmp r8, rcx
0x1800d913c  4889442450      mov qword ptr [rsp + 0x50], rax
0x1800d9141  4c0f4fc1        cmovg r8, rcx
0x1800d9145  488d4d11        lea rcx, [rbp + 0x11]
0x1800d9149  492bc0          sub rax, r8
0x1800d914c  492bc8          sub rcx, r8
0x1800d914f  488bd0          mov rdx, rax
0x1800d9152  4889442430      mov qword ptr [rsp + 0x30], rax
0x1800d9157  e804fb0000      call 0x1800e8c60
0x1800d915c  0f57c0          xorps xmm0, xmm0
0x1800d915f  33c0            xor eax, eax
0x1800d9161  888581000000    mov byte ptr [rbp + 0x81], al
```

---

## `0x1800dab20` (4264B, 1114 insns)
- Direct calls: 21  Indirect: 0  Callers: 0

```asm
0x1800dab20  48895c2418      mov qword ptr [rsp + 0x18], rbx
0x1800dab25  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800dab2a  55              push rbp
0x1800dab2b  56              push rsi
0x1800dab2c  57              push rdi
0x1800dab2d  4154            push r12
0x1800dab2f  4155            push r13
0x1800dab31  4156            push r14
0x1800dab33  4157            push r15
0x1800dab35  488d6c24e1      lea rbp, [rsp - 0x1f]
0x1800dab3a  4881eca0000000  sub rsp, 0xa0
0x1800dab41  4c8b557f        mov r10, qword ptr [rbp + 0x7f]
0x1800dab45  4f8d2c08        lea r13, [r8 + r9]
0x1800dab49  b814000000      mov eax, 0x14
0x1800dab4e  4c8d5ac2        lea r11, [rdx - 0x3e]
0x1800dab52  4c3bc8          cmp r9, rax
0x1800dab55  4c895d67        mov qword ptr [rbp + 0x67], r11
0x1800dab59  4d8be5          mov r12, r13
0x1800dab5c  498bf8          mov rdi, r8
0x1800dab5f  4c0f4fc8        cmovg r9, rax
0x1800dab63  4c8bfa          mov r15, rdx
0x1800dab66  4d2be1          sub r12, r9
0x1800dab69  488bf1          mov rsi, rcx
0x1800dab6c  488bd9          mov rbx, rcx
0x1800dab6f  4d3bc4          cmp r8, r12
0x1800dab72  0f83df080000    jae 0x1800db457
0x1800dab78  4c8d358154f2ff  lea r14, [rip - 0xdab7f]
0x1800dab7f  90              nop 
0x1800dab80  493bdb          cmp rbx, r11
0x1800dab83  724a            jb 0x1800dabcf
0x1800dab85  493bdf          cmp rbx, r15
0x1800dab88  0f8305100000    jae 0x1800dbb93
0x1800dab8e  488d451f        lea rax, [rbp + 0x1f]
0x1800dab92  4c3bf8          cmp r15, rax
0x1800dab95  0f84f80f0000    je 0x1800dbb93
0x1800dab9b  4c2bfb          sub r15, rbx
0x1800dab9e  488d4d9f        lea rcx, [rbp - 0x61]
0x1800daba2  4d8bc7          mov r8, r15
0x1800daba5  488bd3          mov rdx, rbx
0x1800daba8  e8b3e00000      call 0x1800e8c60
0x1800dabad  4c8b557f        mov r10, qword ptr [rbp + 0x7f]
0x1800dabb1  488d459f        lea rax, [rbp - 0x61]
0x1800dabb5  482bc3          sub rax, rbx
0x1800dabb8  4c8d5dd1        lea r11, [rbp - 0x2f]
0x1800dabbc  4803f0          add rsi, rax
0x1800dabbf  4c895d67        mov qword ptr [rbp + 0x67], r11
0x1800dabc3  4889755f        mov qword ptr [rbp + 0x5f], rsi
0x1800dabc7  4c8d7d0f        lea r15, [rbp + 0xf]
0x1800dabcb  488d5d9f        lea rbx, [rbp - 0x61]
0x1800dabcf  3e3e3e0fb633    movzx esi, byte ptr ds:[rbx]
```

---

## `0x1800c2dbe` (3818B, 1067 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x1800c2dbe  4157            push r15
0x1800c2dc0  4156            push r14
0x1800c2dc2  4155            push r13
0x1800c2dc4  4154            push r12
0x1800c2dc6  56              push rsi
0x1800c2dc7  57              push rdi
0x1800c2dc8  55              push rbp
0x1800c2dc9  53              push rbx
0x1800c2dca  4881ecb0000000  sub rsp, 0xb0
0x1800c2dd1  4989c9          mov r9, rcx
0x1800c2dd4  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800c2dde  480fafc2        imul rax, rdx
0x1800c2de2  4989c2          mov r10, rax
0x1800c2de5  49c1ea20        shr r10, 0x20
0x1800c2de9  4889c1          mov rcx, rax
0x1800c2dec  48c1e93c        shr rcx, 0x3c
0x1800c2df0  49d3ea          shr r10, cl
0x1800c2df3  4431d0          xor eax, r10d
0x1800c2df6  69c0eb113113    imul eax, eax, 0x133111eb
0x1800c2dfc  31c2            xor edx, eax
0x1800c2dfe  410fb67902      movzx edi, byte ptr [r9 + 2]
0x1800c2e03  6bc29a          imul eax, edx, -0x66
0x1800c2e06  345a            xor al, 0x5a
0x1800c2e08  89c1            mov ecx, eax
0x1800c2e0a  d3e7            shl edi, cl
0x1800c2e0c  410fb66903      movzx ebp, byte ptr [r9 + 3]
0x1800c2e11  8d0c92          lea ecx, [rdx + rdx*4]
0x1800c2e14  48894c2440      mov qword ptr [rsp + 0x40], rcx
0x1800c2e19  448d148a        lea r10d, [rdx + rcx*4]
0x1800c2e1d  4101d2          add r10d, edx
0x1800c2e20  4180f2fe        xor r10b, 0xfe
0x1800c2e24  4489d1          mov ecx, r10d
0x1800c2e27  d3e5            shl ebp, cl
0x1800c2e29  450fb67906      movzx r15d, byte ptr [r9 + 6]
0x1800c2e2e  89c1            mov ecx, eax
0x1800c2e30  41d3e7          shl r15d, cl
0x1800c2e33  450fb65907      movzx r11d, byte ptr [r9 + 7]
0x1800c2e38  4489d1          mov ecx, r10d
0x1800c2e3b  41d3e3          shl r11d, cl
0x1800c2e3e  44895c2428      mov dword ptr [rsp + 0x28], r11d
0x1800c2e43  450fb6710a      movzx r14d, byte ptr [r9 + 0xa]
0x1800c2e48  89c1            mov ecx, eax
0x1800c2e4a  41d3e6          shl r14d, cl
0x1800c2e4d  450fb6590b      movzx r11d, byte ptr [r9 + 0xb]
0x1800c2e52  4489d1          mov ecx, r10d
0x1800c2e55  41d3e3          shl r11d, cl
0x1800c2e58  44895c2408      mov dword ptr [rsp + 8], r11d
0x1800c2e5d  450fb6590e      movzx r11d, byte ptr [r9 + 0xe]
0x1800c2e62  89c1            mov ecx, eax
0x1800c2e64  41d3e3          shl r11d, cl
```

---

## `0x1800d2c20` (3490B, 786 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800d2c20  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800d2c25  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800d2c2a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800d2c2f  55              push rbp
0x1800d2c30  56              push rsi
0x1800d2c31  57              push rdi
0x1800d2c32  4154            push r12
0x1800d2c34  4155            push r13
0x1800d2c36  4156            push r14
0x1800d2c38  4157            push r15
0x1800d2c3a  4881ec30020000  sub rsp, 0x230
0x1800d2c41  488d6c2460      lea rbp, [rsp + 0x60]
0x1800d2c46  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800d2c4a  4c8bf1          mov r14, rcx
0x1800d2c4d  498bf0          mov rsi, r8
0x1800d2c50  488b4918        mov rcx, qword ptr [rcx + 0x18]
0x1800d2c54  48f7de          neg rsi
0x1800d2c57  4d8be0          mov r12, r8
0x1800d2c5a  48894d78        mov qword ptr [rbp + 0x78], rcx
0x1800d2c5e  bf01000000      mov edi, 1
0x1800d2c63  bb02000000      mov ebx, 2
0x1800d2c68  498b4620        mov rax, qword ptr [r14 + 0x20]
0x1800d2c6c  492bf8          sub rdi, r8
0x1800d2c6f  4d8b7e28        mov r15, qword ptr [r14 + 0x28]
0x1800d2c73  492bd8          sub rbx, r8
0x1800d2c76  41bb03000000    mov r11d, 3
0x1800d2c7c  4c897d00        mov qword ptr [rbp], r15
0x1800d2c80  4d2bd8          sub r11, r8
0x1800d2c83  41ba04000000    mov r10d, 4
0x1800d2c89  488d0481        lea rax, [rcx + rax*4]
0x1800d2c8d  4d2bd0          sub r10, r8
0x1800d2c90  48898588010000  mov qword ptr [rbp + 0x188], rax
0x1800d2c97  41b905000000    mov r9d, 5
0x1800d2c9d  498b86c8010000  mov rax, qword ptr [r14 + 0x1c8]
0x1800d2ca4  4d2bc8          sub r9, r8
0x1800d2ca7  48894550        mov qword ptr [rbp + 0x50], rax
0x1800d2cab  41b806000000    mov r8d, 6
0x1800d2cb1  488bc6          mov rax, rsi
0x1800d2cb4  4d2bc4          sub r8, r12
0x1800d2cb7  83e007          and eax, 7
0x1800d2cba  83e60f          and esi, 0xf
0x1800d2cbd  b907000000      mov ecx, 7
0x1800d2cc2  492bcc          sub rcx, r12
0x1800d2cc5  498b84c640010000  mov rax, qword ptr [r14 + rax*8 + 0x140]
0x1800d2ccd  48898590010000  mov qword ptr [rbp + 0x190], rax
0x1800d2cd4  488bc7          mov rax, rdi
0x1800d2cd7  83e007          and eax, 7
0x1800d2cda  83e70f          and edi, 0xf
0x1800d2cdd  498b84c640010000  mov rax, qword ptr [r14 + rax*8 + 0x140]
0x1800d2ce5  4d8b64fe38      mov r12, qword ptr [r14 + rdi*8 + 0x38]
```

---

## `0x1800e7740` (3316B, 910 insns)
- Direct calls: 13  Indirect: 0  Callers: 1

```asm
0x1800e7740  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x1800e7745  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800e774a  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800e774f  55              push rbp
0x1800e7750  56              push rsi
0x1800e7751  57              push rdi
0x1800e7752  4154            push r12
0x1800e7754  4155            push r13
0x1800e7756  4156            push r14
0x1800e7758  4157            push r15
0x1800e775a  488dac2410fcffff  lea rbp, [rsp - 0x3f0]
0x1800e7762  4881ecf0040000  sub rsp, 0x4f0
0x1800e7769  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1800e776d  33ff            xor edi, edi
0x1800e776f  4c8b7908        mov r15, qword ptr [rcx + 8]
0x1800e7773  4d8bf5          mov r14, r13
0x1800e7776  488b7110        mov rsi, qword ptr [rcx + 0x10]
0x1800e777a  448be2          mov r12d, edx
0x1800e777d  488b19          mov rbx, qword ptr [rcx]
0x1800e7780  498bcf          mov rcx, r15
0x1800e7783  49c1fe03        sar r14, 3
0x1800e7787  482bcb          sub rcx, rbx
0x1800e778a  4c897c2448      mov qword ptr [rsp + 0x48], r15
0x1800e778f  4883f908        cmp rcx, 8
0x1800e7793  7c10            jl 0x1800e77a5
0x1800e7795  3e3e3e3e3e488b13  mov rdx, qword ptr ds:[rbx]
0x1800e779d  480fca          bswap rdx
0x1800e77a0  e9cc000000      jmp 0x1800e7871
0x1800e77a5  4885c9          test rcx, rcx
0x1800e77a8  7e05            jle 0x1800e77af
0x1800e77aa  0fb613          movzx edx, byte ptr [rbx]
0x1800e77ad  eb03            jmp 0x1800e77b2
0x1800e77af  488bd7          mov rdx, rdi
0x1800e77b2  488d41ff        lea rax, [rcx - 1]
0x1800e77b6  4885c0          test rax, rax
0x1800e77b9  7e07            jle 0x1800e77c2
0x1800e77bb  440fb64b01      movzx r9d, byte ptr [rbx + 1]
0x1800e77c0  eb03            jmp 0x1800e77c5
0x1800e77c2  4c8bcf          mov r9, rdi
0x1800e77c5  488d41fe        lea rax, [rcx - 2]
0x1800e77c9  4885c0          test rax, rax
0x1800e77cc  7e07            jle 0x1800e77d5
0x1800e77ce  440fb64302      movzx r8d, byte ptr [rbx + 2]
0x1800e77d3  eb03            jmp 0x1800e77d8
0x1800e77d5  4c8bc7          mov r8, rdi
0x1800e77d8  3e3e3e3e488d41fd  lea rax, ds:[rcx - 3]
0x1800e77e0  4885c0          test rax, rax
0x1800e77e3  7e06            jle 0x1800e77eb
0x1800e77e5  0fb64303        movzx eax, byte ptr [rbx + 3]
0x1800e77e9  eb03            jmp 0x1800e77ee
```

---

## `0x1800cf640` (3266B, 729 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800cf640  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800cf645  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800cf64a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800cf64f  55              push rbp
0x1800cf650  56              push rsi
0x1800cf651  57              push rdi
0x1800cf652  4154            push r12
0x1800cf654  4155            push r13
0x1800cf656  4156            push r14
0x1800cf658  4157            push r15
0x1800cf65a  4881ec10020000  sub rsp, 0x210
0x1800cf661  488d6c2460      lea rbp, [rsp + 0x60]
0x1800cf666  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800cf66a  488b5918        mov rbx, qword ptr [rcx + 0x18]
0x1800cf66e  498bf0          mov rsi, r8
0x1800cf671  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800cf675  4d8bd1          mov r10, r9
0x1800cf678  4c8b89c8010000  mov r9, qword ptr [rcx + 0x1c8]
0x1800cf67f  49c7c3f8ffffff  mov r11, 0xfffffffffffffff8
0x1800cf686  4c8bb9c0010000  mov r15, qword ptr [rcx + 0x1c0]
0x1800cf68d  4c8b6128        mov r12, qword ptr [rcx + 0x28]
0x1800cf691  488d0483        lea rax, [rbx + rax*4]
0x1800cf695  4c898d10010000  mov qword ptr [rbp + 0x110], r9
0x1800cf69c  488985a8010000  mov qword ptr [rbp + 0x1a8], rax
0x1800cf6a3  4b8d0439        lea rax, [r9 + r15]
0x1800cf6a7  48899d80000000  mov qword ptr [rbp + 0x80], rbx
0x1800cf6ae  48898518010000  mov qword ptr [rbp + 0x118], rax
0x1800cf6b5  488b4130        mov rax, qword ptr [rcx + 0x30]
0x1800cf6b9  4d8d2c84        lea r13, [r12 + rax*4]
0x1800cf6bd  498bc0          mov rax, r8
0x1800cf6c0  48f7d8          neg rax
0x1800cf6c3  4c89ad20010000  mov qword ptr [rbp + 0x120], r13
0x1800cf6ca  83e00f          and eax, 0xf
0x1800cf6cd  4c8b74c138      mov r14, qword ptr [rcx + rax*8 + 0x38]
0x1800cf6d2  b801000000      mov eax, 1
0x1800cf6d7  492bc0          sub rax, r8
0x1800cf6da  4c89b590000000  mov qword ptr [rbp + 0x90], r14
0x1800cf6e1  83e00f          and eax, 0xf
0x1800cf6e4  488b7cc138      mov rdi, qword ptr [rcx + rax*8 + 0x38]
0x1800cf6e9  b802000000      mov eax, 2
0x1800cf6ee  492bc0          sub rax, r8
0x1800cf6f1  48897d70        mov qword ptr [rbp + 0x70], rdi
0x1800cf6f5  83e00f          and eax, 0xf
0x1800cf6f8  4889bd98000000  mov qword ptr [rbp + 0x98], rdi
0x1800cf6ff  4c8b44c138      mov r8, qword ptr [rcx + rax*8 + 0x38]
0x1800cf704  b803000000      mov eax, 3
0x1800cf709  482bc6          sub rax, rsi
0x1800cf70c  4c894568        mov qword ptr [rbp + 0x68], r8
0x1800cf710  83e00f          and eax, 0xf
0x1800cf713  4c8985a0000000  mov qword ptr [rbp + 0xa0], r8
```

---

## `0x1800520fc` (2967B, 716 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x1800520fc  4157            push r15
0x1800520fe  4156            push r14
0x180052100  4155            push r13
0x180052102  4154            push r12
0x180052104  56              push rsi
0x180052105  57              push rdi
0x180052106  55              push rbp
0x180052107  53              push rbx
0x180052108  4881ec20010000  sub rsp, 0x120
0x18005210f  4989cb          mov r11, rcx
0x180052112  48bf08b1eb11aa54e6f6  movabs rdi, 0xf6e654aa11ebb108
0x18005211c  48bb513274e36f77c648  movabs rbx, 0x48c6776fe3743251
0x180052126  49bdeb113113bb49d094  movabs r13, 0x94d049bb133111eb
0x180052130  4c89c0          mov rax, r8
0x180052133  490fafc5        imul rax, r13
0x180052137  4989c2          mov r10, rax
0x18005213a  49c1ea20        shr r10, 0x20
0x18005213e  4889c1          mov rcx, rax
0x180052141  48c1e93c        shr rcx, 0x3c
0x180052145  49d3ea          shr r10, cl
0x180052148  4931c2          xor r10, rax
0x18005214b  4d0fafea        imul r13, r10
0x18005214f  4d31c5          xor r13, r8
0x180052152  49c1e30b        shl r11, 0xb
0x180052156  4c0b9c2490010000  or r11, qword ptr [rsp + 0x190]
0x18005215e  8b02            mov eax, dword ptr [rdx]
0x180052160  448b7204        mov r14d, dword ptr [rdx + 4]
0x180052164  413303          xor eax, dword ptr [r11]
0x180052167  45337304        xor r14d, dword ptr [r11 + 4]
0x18005216b  4169caeb113113  imul ecx, r10d, 0x133111eb
0x180052172  448b7a08        mov r15d, dword ptr [rdx + 8]
0x180052176  45337b08        xor r15d, dword ptr [r11 + 8]
0x18005217a  4131c8          xor r8d, ecx
0x18005217d  8b720c          mov esi, dword ptr [rdx + 0xc]
0x180052180  4133730c        xor esi, dword ptr [r11 + 0xc]
0x180052184  4883c210        add rdx, 0x10
0x180052188  4989d3          mov r11, rdx
0x18005218b  4169c8096093df  imul ecx, r8d, 0xdf936009
0x180052192  81f12fd2271b    xor ecx, 0x1b27d22f
0x180052198  41d3f9          sar r9d, cl
0x18005219b  4139c9          cmp r9d, ecx
0x18005219e  4c896c2460      mov qword ptr [rsp + 0x60], r13
0x1800521a3  0f8eb8050000    jle 0x180052761
0x1800521a9  4c89e9          mov rcx, r13
0x1800521ac  480fafcb        imul rcx, rbx
0x1800521b0  488b1571b60a00  mov rdx, qword ptr [rip + 0xab671]
0x1800521b7  4829ca          sub rdx, rcx
0x1800521ba  4889942418010000  mov qword ptr [rsp + 0x118], rdx
0x1800521c2  488b1567b60a00  mov rdx, qword ptr [rip + 0xab667]
0x1800521c9  4889542430      mov qword ptr [rsp + 0x30], rdx
```

---

## `0x18007203d` (2862B, 839 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x18007203d  4157            push r15
0x18007203f  4156            push r14
0x180072041  4155            push r13
0x180072043  4154            push r12
0x180072045  56              push rsi
0x180072046  57              push rdi
0x180072047  55              push rbp
0x180072048  53              push rbx
0x180072049  4883ec18        sub rsp, 0x18
0x18007204d  4889c8          mov rax, rcx
0x180072050  4c8b9c2480000000  mov r11, qword ptr [rsp + 0x80]
0x180072058  49be445cac7998886fd7  movabs r14, 0xd76f889879ac5c44
0x180072062  49ba925edc1b8fab33ad  movabs r10, 0xad33ab8f1bdc5e92
0x18007206c  49bc39b4da6fff4f4083  movabs r12, 0x83404fff6fdab439
0x180072076  49bdf33e39b6a465e041  movabs r13, 0x41e065a4b6393ef3
0x180072080  48beeb113113bb49d094  movabs rsi, 0x94d049bb133111eb
0x18007208a  4c89df          mov rdi, r11
0x18007208d  480faffe        imul rdi, rsi
0x180072091  4889fd          mov rbp, rdi
0x180072094  48c1ed20        shr rbp, 0x20
0x180072098  4889f9          mov rcx, rdi
0x18007209b  48c1e93c        shr rcx, 0x3c
0x18007209f  48d3ed          shr rbp, cl
0x1800720a2  4831fd          xor rbp, rdi
0x1800720a5  480fafee        imul rbp, rsi
0x1800720a9  4c31dd          xor rbp, r11
0x1800720ac  48b9cc93ed287d3267d1  movabs rcx, 0xd167327d28ed93cc
0x1800720b6  480fafcd        imul rcx, rbp
0x1800720ba  49bb175fb59353a44ae3  movabs r11, 0xe34aa45393b55f17
0x1800720c4  4931cb          xor r11, rcx
0x1800720c7  4d39d9          cmp r9, r11
0x1800720ca  48892c24        mov qword ptr [rsp], rbp
0x1800720ce  4c89442408      mov qword ptr [rsp + 8], r8
0x1800720d3  0f8643060000    jbe 0x18007271c
0x1800720d9  4c89de          mov rsi, r11
0x1800720dc  4989ef          mov r15, rbp
0x1800720df  4d0faffd        imul r15, r13
0x1800720e3  4d31e7          xor r15, r12
0x1800720e6  4889e9          mov rcx, rbp
0x1800720e9  490fafca        imul rcx, r10
0x1800720ed  4c31f1          xor rcx, r14
0x1800720f0  4d89c5          mov r13, r8
0x1800720f3  4d89c4          mov r12, r8
0x1800720f6  49d3ec          shr r12, cl
0x1800720f9  4d21fd          and r13, r15
0x1800720fc  49bb1b08d37b1ac3d37f  movabs r11, 0x7fd3c31a7bd3081b
0x180072106  4c0fafdd        imul r11, rbp
0x18007210a  49b8e6983f0046a642ff  movabs r8, 0xff42a646003f98e6
0x180072114  4d31d8          xor r8, r11
0x180072117  4c89442410      mov qword ptr [rsp + 0x10], r8
```

---

## `0x1800d1820` (2823B, 679 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800d1820  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800d1825  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800d182a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800d182f  55              push rbp
0x1800d1830  56              push rsi
0x1800d1831  57              push rdi
0x1800d1832  4154            push r12
0x1800d1834  4155            push r13
0x1800d1836  4156            push r14
0x1800d1838  4157            push r15
0x1800d183a  4881ec30010000  sub rsp, 0x130
0x1800d1841  488d6c2460      lea rbp, [rsp + 0x60]
0x1800d1846  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800d184a  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1800d184e  498bd8          mov rbx, r8
0x1800d1851  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800d1855  4c8bd9          mov r11, rcx
0x1800d1858  4c8b6128        mov r12, qword ptr [rcx + 0x28]
0x1800d185c  4d8bd0          mov r10, r8
0x1800d185f  4c8bb1c8010000  mov r14, qword ptr [rcx + 0x1c8]
0x1800d1866  49f7da          neg r10
0x1800d1869  41b801000000    mov r8d, 1
0x1800d186f  4c896d30        mov qword ptr [rbp + 0x30], r13
0x1800d1873  488d048500000000  lea rax, [rax*4]
0x1800d187b  4c896508        mov qword ptr [rbp + 8], r12
0x1800d187f  4903c5          add rax, r13
0x1800d1882  4c2bc3          sub r8, rbx
0x1800d1885  48898580000000  mov qword ptr [rbp + 0x80], rax
0x1800d188c  498bf9          mov rdi, r9
0x1800d188f  4d8b4b38        mov r9, qword ptr [r11 + 0x38]
0x1800d1893  498bc2          mov rax, r10
0x1800d1896  83e007          and eax, 7
0x1800d1899  4c894d00        mov qword ptr [rbp], r9
0x1800d189d  4183e203        and r10d, 3
0x1800d18a1  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d18a9  48898590000000  mov qword ptr [rbp + 0x90], rax
0x1800d18b0  498bc0          mov rax, r8
0x1800d18b3  83e007          and eax, 7
0x1800d18b6  4183e003        and r8d, 3
0x1800d18ba  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d18c2  48898598000000  mov qword ptr [rbp + 0x98], rax
0x1800d18c9  b802000000      mov eax, 2
0x1800d18ce  482bc3          sub rax, rbx
0x1800d18d1  83e007          and eax, 7
0x1800d18d4  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d18dc  488985a0000000  mov qword ptr [rbp + 0xa0], rax
0x1800d18e3  b803000000      mov eax, 3
0x1800d18e8  482bc3          sub rax, rbx
0x1800d18eb  83e007          and eax, 7
0x1800d18ee  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
```

---

## `0x1800d3fc0` (2610B, 619 insns)
- Direct calls: 15  Indirect: 0  Callers: 1

```asm
0x1800d3fc0  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x1800d3fc5  4889742418      mov qword ptr [rsp + 0x18], rsi
0x1800d3fca  48897c2420      mov qword ptr [rsp + 0x20], rdi
0x1800d3fcf  894c2408        mov dword ptr [rsp + 8], ecx
0x1800d3fd3  55              push rbp
0x1800d3fd4  4154            push r12
0x1800d3fd6  4155            push r13
0x1800d3fd8  4156            push r14
0x1800d3fda  4157            push r15
0x1800d3fdc  488d6c24d0      lea rbp, [rsp - 0x30]
0x1800d3fe1  4881ec30010000  sub rsp, 0x130
0x1800d3fe8  4d8bd1          mov r10, r9
0x1800d3feb  498bf8          mov rdi, r8
0x1800d3fee  488bda          mov rbx, rdx
0x1800d3ff1  83f905          cmp ecx, 5
0x1800d3ff4  0f8fd0090000    jg 0x1800d49ca
0x1800d3ffa  4c8ba580000000  mov r12, qword ptr [rbp + 0x80]
0x1800d4001  488d1590c60f02  lea rdx, [rip + 0x20fc690]
0x1800d4008  4c63c1          movsxd r8, ecx
0x1800d400b  8bc7            mov eax, edi
0x1800d400d  2bc3            sub eax, ebx
0x1800d400f  4d8bcc          mov r9, r12
0x1800d4012  89442420        mov dword ptr [rsp + 0x20], eax
0x1800d4016  4e8b04c2        mov r8, qword ptr [rdx + r8*8]
0x1800d401a  8bd1            mov edx, ecx
0x1800d401c  488d0dfdc70200  lea rcx, [rip + 0x2c7fd]
0x1800d4023  e8d882ffff      call 0x1800cc300
0x1800d4028  4c8bbda0000000  mov r15, qword ptr [rbp + 0xa0]
0x1800d402f  488b8590000000  mov rax, qword ptr [rbp + 0x90]
0x1800d4036  4c8bb598000000  mov r14, qword ptr [rbp + 0x98]
0x1800d403d  49894708        mov qword ptr [r15 + 8], rax
0x1800d4041  488bc7          mov rax, rdi
0x1800d4044  482bc3          sub rax, rbx
0x1800d4047  4d8917          mov qword ptr [r15], r10
0x1800d404a  4d897710        mov qword ptr [r15 + 0x10], r14
0x1800d404e  4883f80d        cmp rax, 0xd
0x1800d4052  0f8c72090000    jl 0x1800d49ca
0x1800d4058  4883bd8800000000  cmp qword ptr [rbp + 0x88], 0
0x1800d4060  750a            jne 0x1800d406c
0x1800d4062  488b03          mov rax, qword ptr [rbx]
0x1800d4065  4883c308        add rbx, 8
0x1800d4069  498902          mov qword ptr [r10], rax
0x1800d406c  48b85655555555555555  movabs rax, 0x5555555555555556
0x1800d4076  49f7ec          imul r12
0x1800d4079  48b86766666666666666  movabs rax, 0x6666666666666667
0x1800d4083  4c8bca          mov r9, rdx
0x1800d4086  49c1e93f        shr r9, 0x3f
0x1800d408a  4c03ca          add r9, rdx
0x1800d408d  49f7ec          imul r12
0x1800d4090  4c8bea          mov r13, rdx
```

---

## `0x1800ce480` (2567B, 605 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800ce480  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800ce485  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800ce48a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800ce48f  55              push rbp
0x1800ce490  56              push rsi
0x1800ce491  57              push rdi
0x1800ce492  4154            push r12
0x1800ce494  4155            push r13
0x1800ce496  4156            push r14
0x1800ce498  4157            push r15
0x1800ce49a  4881ec30010000  sub rsp, 0x130
0x1800ce4a1  488d6c2460      lea rbp, [rsp + 0x60]
0x1800ce4a6  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800ce4aa  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1800ce4ae  4d8bf0          mov r14, r8
0x1800ce4b1  4c8b6128        mov r12, qword ptr [rcx + 0x28]
0x1800ce4b5  4d8bd9          mov r11, r9
0x1800ce4b8  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x1800ce4bc  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x1800ce4c3  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800ce4c7  488bb9c0010000  mov rdi, qword ptr [rcx + 0x1c0]
0x1800ce4ce  4c8b81c8010000  mov r8, qword ptr [rcx + 0x1c8]
0x1800ce4d5  660f6f05c3bc0100  movdqa xmm0, xmmword ptr [rip + 0x1bcc3]
0x1800ce4dd  488d048500000000  lea rax, [rax*4]
0x1800ce4e5  4c896d30        mov qword ptr [rbp + 0x30], r13
0x1800ce4e9  4903c5          add rax, r13
0x1800ce4ec  4c896508        mov qword ptr [rbp + 8], r12
0x1800ce4f0  488985c0000000  mov qword ptr [rbp + 0xc0], rax
0x1800ce4f7  498d0438        lea rax, [r8 + rdi]
0x1800ce4fb  48894540        mov qword ptr [rbp + 0x40], rax
0x1800ce4ff  488b4130        mov rax, qword ptr [rcx + 0x30]
0x1800ce503  4c894d00        mov qword ptr [rbp], r9
0x1800ce507  660f7f85a0000000  movdqa xmmword ptr [rbp + 0xa0], xmm0
0x1800ce50f  448995b0000000  mov dword ptr [rbp + 0xb0], r10d
0x1800ce516  4d8d3c84        lea r15, [r12 + rax*4]
0x1800ce51a  448995b4000000  mov dword ptr [rbp + 0xb4], r10d
0x1800ce521  498bc6          mov rax, r14
0x1800ce524  448995b8000000  mov dword ptr [rbp + 0xb8], r10d
0x1800ce52b  48f7d8          neg rax
0x1800ce52e  83e003          and eax, 3
0x1800ce531  8b44c138        mov eax, dword ptr [rcx + rax*8 + 0x38]
0x1800ce535  412bc1          sub eax, r9d
0x1800ce538  894510          mov dword ptr [rbp + 0x10], eax
0x1800ce53b  b801000000      mov eax, 1
0x1800ce540  492bc6          sub rax, r14
0x1800ce543  83e003          and eax, 3
0x1800ce546  8b44c138        mov eax, dword ptr [rcx + rax*8 + 0x38]
0x1800ce54a  412bc1          sub eax, r9d
0x1800ce54d  894514          mov dword ptr [rbp + 0x14], eax
0x1800ce550  48c7c0feffffff  mov rax, 0xfffffffffffffffe
```

---

## `0x1800d2340` (2257B, 548 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800d2340  488bc4          mov rax, rsp
0x1800d2343  48895808        mov qword ptr [rax + 8], rbx
0x1800d2347  4c894820        mov qword ptr [rax + 0x20], r9
0x1800d234b  4c894018        mov qword ptr [rax + 0x18], r8
0x1800d234f  55              push rbp
0x1800d2350  56              push rsi
0x1800d2351  57              push rdi
0x1800d2352  4154            push r12
0x1800d2354  4155            push r13
0x1800d2356  4156            push r14
0x1800d2358  4157            push r15
0x1800d235a  4881ecd0010000  sub rsp, 0x1d0
0x1800d2361  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x1800d2365  0f2978a8        movaps xmmword ptr [rax - 0x58], xmm7
0x1800d2369  488d6c2460      lea rbp, [rsp + 0x60]
0x1800d236e  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800d2372  4c8b5918        mov r11, qword ptr [rcx + 0x18]
0x1800d2376  498bd8          mov rbx, r8
0x1800d2379  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800d237d  0f104138        movups xmm0, xmmword ptr [rcx + 0x38]
0x1800d2381  4c8b6128        mov r12, qword ptr [rcx + 0x28]
0x1800d2385  0f104948        movups xmm1, xmmword ptr [rcx + 0x48]
0x1800d2389  498d0483        lea rax, [r11 + rax*4]
0x1800d238d  4c8bb1c8010000  mov r14, qword ptr [rcx + 0x1c8]
0x1800d2394  48898508010000  mov qword ptr [rbp + 0x108], rax
0x1800d239b  498bc0          mov rax, r8
0x1800d239e  0f105158        movups xmm2, xmmword ptr [rcx + 0x58]
0x1800d23a2  48f7d8          neg rax
0x1800d23a5  4c895d10        mov qword ptr [rbp + 0x10], r11
0x1800d23a9  0f105968        movups xmm3, xmmword ptr [rcx + 0x68]
0x1800d23ad  83e007          and eax, 7
0x1800d23b0  0f106178        movups xmm4, xmmword ptr [rcx + 0x78]
0x1800d23b4  0f10a988000000  movups xmm5, xmmword ptr [rcx + 0x88]
0x1800d23bb  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d23c3  0f10b198000000  movups xmm6, xmmword ptr [rcx + 0x98]
0x1800d23ca  48898510010000  mov qword ptr [rbp + 0x110], rax
0x1800d23d1  b801000000      mov eax, 1
0x1800d23d6  0f10b9a8000000  movups xmm7, xmmword ptr [rcx + 0xa8]
0x1800d23dd  492bc0          sub rax, r8
0x1800d23e0  83e007          and eax, 7
0x1800d23e3  0f114520        movups xmmword ptr [rbp + 0x20], xmm0
0x1800d23e7  0f114d30        movups xmmword ptr [rbp + 0x30], xmm1
0x1800d23eb  0f115540        movups xmmword ptr [rbp + 0x40], xmm2
0x1800d23ef  0f115d50        movups xmmword ptr [rbp + 0x50], xmm3
0x1800d23f3  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d23fb  48898518010000  mov qword ptr [rbp + 0x118], rax
0x1800d2402  b802000000      mov eax, 2
0x1800d2407  492bc0          sub rax, r8
0x1800d240a  0f116560        movups xmmword ptr [rbp + 0x60], xmm4
0x1800d240e  83e007          and eax, 7
```

---

## `0x1800e49e0` (2242B, 633 insns)
- Direct calls: 0  Indirect: 0  Callers: 1

```asm
0x1800e49e0  363636364c89442418  mov qword ptr ss:[rsp + 0x18], r8
0x1800e49e9  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1800e49ee  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800e49f3  53              push rbx
0x1800e49f4  55              push rbp
0x1800e49f5  56              push rsi
0x1800e49f6  57              push rdi
0x1800e49f7  4154            push r12
0x1800e49f9  4155            push r13
0x1800e49fb  4156            push r14
0x1800e49fd  4157            push r15
0x1800e49ff  4883ec38        sub rsp, 0x38
0x1800e4a03  4c8b5908        mov r11, qword ptr [rcx + 8]
0x1800e4a07  4c8be2          mov r12, rdx
0x1800e4a0a  488b5110        mov rdx, qword ptr [rcx + 0x10]
0x1800e4a0e  4d8be8          mov r13, r8
0x1800e4a11  4c8b09          mov r9, qword ptr [rcx]
0x1800e4a14  4c8bc1          mov r8, rcx
0x1800e4a17  488b4918        mov rcx, qword ptr [rcx + 0x18]
0x1800e4a1b  4c895c2408      mov qword ptr [rsp + 8], r11
0x1800e4a20  4885d2          test rdx, rdx
0x1800e4a23  0f896c060000    jns 0x1800e5095
0x1800e4a29  3e3e3e3e3e488d6903  lea rbp, ds:[rcx + 3]
0x1800e4a32  b814000000      mov eax, 0x14
0x1800e4a37  488d34d500000000  lea rsi, [rdx*8]
0x1800e4a3f  41be01000000    mov r14d, 1
0x1800e4a45  48c1ea3d        shr rdx, 0x3d
0x1800e4a49  488bfd          mov rdi, rbp
0x1800e4a4c  83e203          and edx, 3
0x1800e4a4f  48c1ff03        sar rdi, 3
0x1800e4a53  8bca            mov ecx, edx
0x1800e4a55  4889542418      mov qword ptr [rsp + 0x18], rdx
0x1800e4a5a  d3e8            shr eax, cl
0x1800e4a5c  4533ff          xor r15d, r15d
0x1800e4a5f  b93f000000      mov ecx, 0x3f
0x1800e4a64  41bd20000000    mov r13d, 0x20
0x1800e4a6a  2bc8            sub ecx, eax
0x1800e4a6c  8d4201          lea eax, [rdx + 1]
0x1800e4a6f  49d3e6          shl r14, cl
0x1800e4a72  498bcb          mov rcx, r11
0x1800e4a75  492bc9          sub rcx, r9
0x1800e4a78  4c89742410      mov qword ptr [rsp + 0x10], r14
0x1800e4a7d  890424          mov dword ptr [rsp], eax
0x1800e4a80  4883f908        cmp rcx, 8
0x1800e4a84  7c0b            jl 0x1800e4a91
0x1800e4a86  498b11          mov rdx, qword ptr [r9]
0x1800e4a89  480fca          bswap rdx
0x1800e4a8c  e9d1000000      jmp 0x1800e4b62
0x1800e4a91  4885c9          test rcx, rcx
0x1800e4a94  7e06            jle 0x1800e4a9c
```

---

## `0x1800e5fe0` (2213B, 552 insns)
- Direct calls: 9  Indirect: 0  Callers: 1

```asm
0x1800e5fe0  3e3e3e3e488bc4  mov rax, rsp
0x1800e5fe7  48895808        mov qword ptr [rax + 8], rbx
0x1800e5feb  4c894820        mov qword ptr [rax + 0x20], r9
0x1800e5fef  4c894018        mov qword ptr [rax + 0x18], r8
0x1800e5ff3  48895010        mov qword ptr [rax + 0x10], rdx
0x1800e5ff7  55              push rbp
0x1800e5ff8  56              push rsi
0x1800e5ff9  57              push rdi
0x1800e5ffa  4154            push r12
0x1800e5ffc  4155            push r13
0x1800e5ffe  4156            push r14
0x1800e6000  4157            push r15
0x1800e6002  488da828feffff  lea rbp, [rax - 0x1d8]
0x1800e6009  4881eca0020000  sub rsp, 0x2a0
0x1800e6010  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x1800e6014  4d8bd1          mov r10, r9
0x1800e6017  4d8be0          mov r12, r8
0x1800e601a  4c8bf2          mov r14, rdx
0x1800e601d  488bf1          mov rsi, rcx
0x1800e6020  4883fa01        cmp rdx, 1
0x1800e6024  0f8e3b080000    jle 0x1800e6865
0x1800e602a  4d85c9          test r9, r9
0x1800e602d  0f8eb7000000    jle 0x1800e60ea
0x1800e6033  4c8d0c11        lea r9, [rcx + rdx]
0x1800e6037  4533ed          xor r13d, r13d
0x1800e603a  0fb611          movzx edx, byte ptr [rcx]
0x1800e603d  488d7901        lea rdi, [rcx + 1]
0x1800e6041  84d2            test dl, dl
0x1800e6043  0f8487010000    je 0x1800e61d0
0x1800e6049  4c8b9500020000  mov r10, qword ptr [rbp + 0x200]
0x1800e6050  8bc2            mov eax, edx
0x1800e6052  4c8b8508020000  mov r8, qword ptr [rbp + 0x208]
0x1800e6059  418bdd          mov ebx, r13d
0x1800e605c  4d8bf8          mov r15, r8
0x1800e605f  c1e804          shr eax, 4
0x1800e6062  4d2bfa          sub r15, r10
0x1800e6065  4c89542448      mov qword ptr [rsp + 0x48], r10
0x1800e606a  48895c2440      mov qword ptr [rsp + 0x40], rbx
0x1800e606f  8bca            mov ecx, edx
0x1800e6071  80fa80          cmp dl, 0x80
0x1800e6074  7249            jb 0x1800e60bf
0x1800e6076  83e007          and eax, 7
0x1800e6079  0f85da000000    jne 0x1800e6159
0x1800e607f  0fb71e          movzx ebx, word ptr [rsi]
0x1800e6082  488d7e02        lea rdi, [rsi + 2]
0x1800e6086  66c1cb08        ror bx, 8
0x1800e608a  81e3ff0f0000    and ebx, 0xfff
0x1800e6090  493bdf          cmp rbx, r15
0x1800e6093  7f55            jg 0x1800e60ea
0x1800e6095  488d043b        lea rax, [rbx + rdi]
```

---

## `0x1800c9ce0` (2108B, 504 insns)
- Direct calls: 20  Indirect: 6  Callers: 1

```asm
0x1800c9ce0  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800c9ce5  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800c9cea  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800c9cef  55              push rbp
0x1800c9cf0  56              push rsi
0x1800c9cf1  57              push rdi
0x1800c9cf2  4154            push r12
0x1800c9cf4  4155            push r13
0x1800c9cf6  4156            push r14
0x1800c9cf8  4157            push r15
0x1800c9cfa  4881eca0000000  sub rsp, 0xa0
0x1800c9d01  498bf1          mov rsi, r9
0x1800c9d04  4d8be0          mov r12, r8
0x1800c9d07  4c8bf2          mov r14, rdx
0x1800c9d0a  488bf9          mov rdi, rcx
0x1800c9d0d  4885d2          test rdx, rdx
0x1800c9d10  0f846f010000    je 0x1800c9e85
0x1800c9d16  3e3eba10000000  mov edx, 0x10
0x1800c9d1d  498bce          mov rcx, r14
0x1800c9d20  e84b100000      call 0x1800cad70
0x1800c9d25  ff4728          inc dword ptr [rdi + 0x28]
0x1800c9d28  817f28e8030000  cmp dword ptr [rdi + 0x28], 0x3e8
0x1800c9d2f  0f8d41010000    jge 0x1800c9e76
0x1800c9d35  3e3e3e3e3e3e3e488b6f08  mov rbp, qword ptr ds:[rdi + 8]
0x1800c9d40  4885ed          test rbp, rbp
0x1800c9d43  0f8e2d010000    jle 0x1800c9e76
0x1800c9d49  488b9c2400010000  mov rbx, qword ptr [rsp + 0x100]
0x1800c9d51  483bdd          cmp rbx, rbp
0x1800c9d54  7d13            jge 0x1800c9d69
0x1800c9d56  e8a50f0000      call 0x1800cad00
0x1800c9d5b  0f1f440000      nop dword ptr [rax + rax]
0x1800c9d60  e8bb0f0000      call 0x1800cad20
0x1800c9d65  488b6f08        mov rbp, qword ptr [rdi + 8]
0x1800c9d69  4c8b842408010000  mov r8, qword ptr [rsp + 0x108]
0x1800c9d71  ba00000400      mov edx, 0x40000
0x1800c9d76  4c8b0f          mov r9, qword ptr [rdi]
0x1800c9d79  488bcb          mov rcx, rbx
0x1800c9d7c  482bce          sub rcx, rsi
0x1800c9d7f  483bca          cmp rcx, rdx
0x1800c9d82  488bc1          mov rax, rcx
0x1800c9d85  480f4fc2        cmovg rax, rdx
0x1800c9d89  493bc0          cmp rax, r8
0x1800c9d8c  7d08            jge 0x1800c9d96
0x1800c9d8e  483bca          cmp rcx, rdx
0x1800c9d91  0f4fca          cmovg ecx, edx
0x1800c9d94  eb03            jmp 0x1800c9d99
0x1800c9d96  418bc8          mov ecx, r8d
0x1800c9d99  3e3e3e3e3e492be9  sub rbp, r9
0x1800c9da1  4863c1          movsxd rax, ecx
0x1800c9da4  4d8bd1          mov r10, r9
```

---

## `0x1800cca80` (1991B, 507 insns)
- Direct calls: 12  Indirect: 0  Callers: 1

```asm
0x1800cca80  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x1800cca85  4889742418      mov qword ptr [rsp + 0x18], rsi
0x1800cca8a  48897c2420      mov qword ptr [rsp + 0x20], rdi
0x1800cca8f  55              push rbp
0x1800cca90  4154            push r12
0x1800cca92  4155            push r13
0x1800cca94  4156            push r14
0x1800cca96  4157            push r15
0x1800cca98  488d6c24f1      lea rbp, [rsp - 0xf]
0x1800cca9d  4881ecd0000000  sub rsp, 0xd0
0x1800ccaa4  4d8bd1          mov r10, r9
0x1800ccaa7  498bf0          mov rsi, r8
0x1800ccaaa  488bda          mov rbx, rdx
0x1800ccaad  83f901          cmp ecx, 1
0x1800ccab0  0f8f69070000    jg 0x1800cd21f
0x1800ccab6  4c8b4d5f        mov r9, qword ptr [rbp + 0x5f]
0x1800ccaba  488d15d73b1002  lea rdx, [rip + 0x2103bd7]
0x1800ccac1  4c63c1          movsxd r8, ecx
0x1800ccac4  8bc6            mov eax, esi
0x1800ccac6  2bc3            sub eax, ebx
0x1800ccac8  89442420        mov dword ptr [rsp + 0x20], eax
0x1800ccacc  4e8b04c2        mov r8, qword ptr [rdx + r8*8]
0x1800ccad0  8bd1            mov edx, ecx
0x1800ccad2  488d0df73c0300  lea rcx, [rip + 0x33cf7]
0x1800ccad9  e822f8ffff      call 0x1800cc300
0x1800ccade  4b8d040a        lea rax, [r10 + r9]
0x1800ccae2  483bd8          cmp rbx, rax
0x1800ccae5  770a            ja 0x1800ccaf1
0x1800ccae7  4c3bd6          cmp r10, rsi
0x1800ccaea  7705            ja 0x1800ccaf1
0x1800ccaec  41b701          mov r15b, 1
0x1800ccaef  eb03            jmp 0x1800ccaf4
0x1800ccaf1  4532ff          xor r15b, r15b
0x1800ccaf4  4c8b657f        mov r12, qword ptr [rbp + 0x7f]
0x1800ccaf8  488bc6          mov rax, rsi
0x1800ccafb  4c8b756f        mov r14, qword ptr [rbp + 0x6f]
0x1800ccaff  482bc3          sub rax, rbx
0x1800ccb02  4d891424        mov qword ptr [r12], r10
0x1800ccb06  4d89742408      mov qword ptr [r12 + 8], r14
0x1800ccb0b  4883f80d        cmp rax, 0xd
0x1800ccb0f  0f8c0a070000    jl 0x1800cd21f
0x1800ccb15  48837d6700      cmp qword ptr [rbp + 0x67], 0
0x1800ccb1a  750a            jne 0x1800ccb26
0x1800ccb1c  488b03          mov rax, qword ptr [rbx]
0x1800ccb1f  4883c308        add rbx, 8
0x1800ccb23  498902          mov qword ptr [r10], rax
0x1800ccb26  33ff            xor edi, edi
0x1800ccb28  c6453f00        mov byte ptr [rbp + 0x3f], 0
0x1800ccb2c  448bef          mov r13d, edi
0x1800ccb2f  483bde          cmp rbx, rsi
```

---

## `0x1800d1040` (1991B, 478 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800d1040  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800d1045  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800d104a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800d104f  55              push rbp
0x1800d1050  56              push rsi
0x1800d1051  57              push rdi
0x1800d1052  4154            push r12
0x1800d1054  4155            push r13
0x1800d1056  4156            push r14
0x1800d1058  4157            push r15
0x1800d105a  4881ec40010000  sub rsp, 0x140
0x1800d1061  488d6c2460      lea rbp, [rsp + 0x60]
0x1800d1066  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800d106a  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800d106e  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x1800d1075  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1800d1079  4d8bd9          mov r11, r9
0x1800d107c  488b7928        mov rdi, qword ptr [rcx + 0x28]
0x1800d1080  4c8bb9c8010000  mov r15, qword ptr [rcx + 0x1c8]
0x1800d1087  488d048500000000  lea rax, [rax*4]
0x1800d108f  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x1800d1093  4903c5          add rax, r13
0x1800d1096  660f6f0502910100  movdqa xmm0, xmmword ptr [rip + 0x19102]
0x1800d109e  48898580000000  mov qword ptr [rbp + 0x80], rax
0x1800d10a5  498bc0          mov rax, r8
0x1800d10a8  48f7d8          neg rax
0x1800d10ab  660f7f4560      movdqa xmmword ptr [rbp + 0x60], xmm0
0x1800d10b0  83e007          and eax, 7
0x1800d10b3  44895570        mov dword ptr [rbp + 0x70], r10d
0x1800d10b7  44895574        mov dword ptr [rbp + 0x74], r10d
0x1800d10bb  44895578        mov dword ptr [rbp + 0x78], r10d
0x1800d10bf  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d10c7  48898590000000  mov qword ptr [rbp + 0x90], rax
0x1800d10ce  b801000000      mov eax, 1
0x1800d10d3  492bc0          sub rax, r8
0x1800d10d6  83e007          and eax, 7
0x1800d10d9  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d10e1  48898598000000  mov qword ptr [rbp + 0x98], rax
0x1800d10e8  b802000000      mov eax, 2
0x1800d10ed  492bc0          sub rax, r8
0x1800d10f0  83e007          and eax, 7
0x1800d10f3  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d10fb  488985a0000000  mov qword ptr [rbp + 0xa0], rax
0x1800d1102  b803000000      mov eax, 3
0x1800d1107  492bc0          sub rax, r8
0x1800d110a  83e007          and eax, 7
0x1800d110d  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d1115  488985a8000000  mov qword ptr [rbp + 0xa8], rax
0x1800d111c  48c7c0fcffffff  mov rax, 0xfffffffffffffffc
0x1800d1123  492bc0          sub rax, r8
```

---

## `0x1800ceea0` (1937B, 482 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800ceea0  488bc4          mov rax, rsp
0x1800ceea3  48895808        mov qword ptr [rax + 8], rbx
0x1800ceea7  4c894820        mov qword ptr [rax + 0x20], r9
0x1800ceeab  4c894018        mov qword ptr [rax + 0x18], r8
0x1800ceeaf  55              push rbp
0x1800ceeb0  56              push rsi
0x1800ceeb1  57              push rdi
0x1800ceeb2  4154            push r12
0x1800ceeb4  4155            push r13
0x1800ceeb6  4156            push r14
0x1800ceeb8  4157            push r15
0x1800ceeba  4881eca0010000  sub rsp, 0x1a0
0x1800ceec1  0f2970b8        movaps xmmword ptr [rax - 0x48], xmm6
0x1800ceec5  0f2978a8        movaps xmmword ptr [rax - 0x58], xmm7
0x1800ceec9  488d6c2460      lea rbp, [rsp + 0x60]
0x1800ceece  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800ceed2  4c8b5918        mov r11, qword ptr [rcx + 0x18]
0x1800ceed6  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800ceeda  0f104138        movups xmm0, xmmword ptr [rcx + 0x38]
0x1800ceede  4c8b7928        mov r15, qword ptr [rcx + 0x28]
0x1800ceee2  488b99c0010000  mov rbx, qword ptr [rcx + 0x1c0]
0x1800ceee9  488bb9c8010000  mov rdi, qword ptr [rcx + 0x1c8]
0x1800ceef0  498d0483        lea rax, [r11 + rax*4]
0x1800ceef4  0f104948        movups xmm1, xmmword ptr [rcx + 0x48]
0x1800ceef8  48898510010000  mov qword ptr [rbp + 0x110], rax
0x1800ceeff  488b4130        mov rax, qword ptr [rcx + 0x30]
0x1800cef03  0f105158        movups xmm2, xmmword ptr [rcx + 0x58]
0x1800cef07  4c8d341f        lea r14, [rdi + rbx]
0x1800cef0b  4c895d18        mov qword ptr [rbp + 0x18], r11
0x1800cef0f  0f105968        movups xmm3, xmmword ptr [rcx + 0x68]
0x1800cef13  4d8d2487        lea r12, [r15 + rax*4]
0x1800cef17  4c897510        mov qword ptr [rbp + 0x10], r14
0x1800cef1b  0f106178        movups xmm4, xmmword ptr [rcx + 0x78]
0x1800cef1f  0f10a988000000  movups xmm5, xmmword ptr [rcx + 0x88]
0x1800cef26  0f10b198000000  movups xmm6, xmmword ptr [rcx + 0x98]
0x1800cef2d  0f10b9a8000000  movups xmm7, xmmword ptr [rcx + 0xa8]
0x1800cef34  0f114530        movups xmmword ptr [rbp + 0x30], xmm0
0x1800cef38  66480f7ec1      movq rcx, xmm0
0x1800cef3d  0f114d40        movups xmmword ptr [rbp + 0x40], xmm1
0x1800cef41  0f115550        movups xmmword ptr [rbp + 0x50], xmm2
0x1800cef45  0f115d60        movups xmmword ptr [rbp + 0x60], xmm3
0x1800cef49  0fb601          movzx eax, byte ptr [rcx]
0x1800cef4c  48ffc1          inc rcx
0x1800cef4f  48894d30        mov qword ptr [rbp + 0x30], rcx
0x1800cef53  488b4d38        mov rcx, qword ptr [rbp + 0x38]
0x1800cef57  884500          mov byte ptr [rbp], al
0x1800cef5a  0f116570        movups xmmword ptr [rbp + 0x70], xmm4
0x1800cef5e  0f11ad80000000  movups xmmword ptr [rbp + 0x80], xmm5
0x1800cef65  0fb601          movzx eax, byte ptr [rcx]
0x1800cef68  48ffc1          inc rcx
```

---

## `0x1800cbba0` (1880B, 450 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800cbba0  3636363636363636363648895c2408  mov qword ptr ss:[rsp + 8], rbx
0x1800cbbaf  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800cbbb4  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800cbbb9  55              push rbp
0x1800cbbba  56              push rsi
0x1800cbbbb  57              push rdi
0x1800cbbbc  4154            push r12
0x1800cbbbe  4155            push r13
0x1800cbbc0  4156            push r14
0x1800cbbc2  4157            push r15
0x1800cbbc4  4881ec30020000  sub rsp, 0x230
0x1800cbbcb  488d6c2440      lea rbp, [rsp + 0x40]
0x1800cbbd0  4883e5e0        and rbp, 0xffffffffffffffe0
0x1800cbbd4  488bda          mov rbx, rdx
0x1800cbbd7  4d8bd1          mov r10, r9
0x1800cbbda  498bd1          mov rdx, r9
0x1800cbbdd  492bd0          sub rdx, r8
0x1800cbbe0  4883fa10        cmp rdx, 0x10
0x1800cbbe4  0f8cf1060000    jl 0x1800cc2db
0x1800cbbea  488b4110        mov rax, qword ptr [rcx + 0x10]
0x1800cbbee  48c7c6f8ffffff  mov rsi, 0xfffffffffffffff8
0x1800cbbf5  4c8b4118        mov r8, qword ptr [rcx + 0x18]
0x1800cbbf9  4c8be8          mov r13, rax
0x1800cbbfc  4c8b7930        mov r15, qword ptr [rcx + 0x30]
0x1800cbc00  4c8b7120        mov r14, qword ptr [rcx + 0x20]
0x1800cbc04  4c8b4928        mov r9, qword ptr [rcx + 0x28]
0x1800cbc08  488b7940        mov rdi, qword ptr [rcx + 0x40]
0x1800cbc0c  48894550        mov qword ptr [rbp + 0x50], rax
0x1800cbc10  48894548        mov qword ptr [rbp + 0x48], rax
0x1800cbc14  488b4138        mov rax, qword ptr [rcx + 0x38]
0x1800cbc18  4903c7          add rax, r15
0x1800cbc1b  4c894558        mov qword ptr [rbp + 0x58], r8
0x1800cbc1f  4c8b4148        mov r8, qword ptr [rcx + 0x48]
0x1800cbc23  897530          mov dword ptr [rbp + 0x30], esi
0x1800cbc26  897534          mov dword ptr [rbp + 0x34], esi
0x1800cbc29  897538          mov dword ptr [rbp + 0x38], esi
0x1800cbc2c  48894540        mov qword ptr [rbp + 0x40], rax
0x1800cbc30  4881fa50010000  cmp rdx, 0x150
0x1800cbc37  7c0f            jl 0x1800cbc48
0x1800cbc39  498d82b0feffff  lea rax, [r10 - 0x150]
0x1800cbc40  4889842480020000  mov qword ptr [rsp + 0x280], rax
0x1800cbc48  4b8d048e        lea rax, [r14 + r9*4]
0x1800cbc4c  4d8d2438        lea r12, [r8 + rdi]
0x1800cbc50  c70003000000    mov dword ptr [rax], 3
0x1800cbc56  48894508        mov qword ptr [rbp + 8], rax
0x1800cbc5a  488d8d28010000  lea rcx, [rbp + 0x128]
0x1800cbc61  c7400403000000  mov dword ptr [rax + 4], 3
0x1800cbc68  498bd4          mov rdx, r12
0x1800cbc6b  c7400803000000  mov dword ptr [rax + 8], 3
0x1800cbc72  c7400c03000000  mov dword ptr [rax + 0xc], 3
```

---

## `0x1800d0940` (1762B, 439 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800d0940  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800d0945  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800d094a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800d094f  55              push rbp
0x1800d0950  56              push rsi
0x1800d0951  57              push rdi
0x1800d0952  4154            push r12
0x1800d0954  4155            push r13
0x1800d0956  4156            push r14
0x1800d0958  4157            push r15
0x1800d095a  4881ecf0000000  sub rsp, 0xf0
0x1800d0961  488d6c2460      lea rbp, [rsp + 0x60]
0x1800d0966  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800d096a  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800d096e  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x1800d0975  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1800d0979  4d8bd9          mov r11, r9
0x1800d097c  4c8b7128        mov r14, qword ptr [rcx + 0x28]
0x1800d0980  4d8bc8          mov r9, r8
0x1800d0983  660f6f0515980100  movdqa xmm0, xmmword ptr [rip + 0x19815]
0x1800d098b  488d048500000000  lea rax, [rax*4]
0x1800d0993  4c8ba1c8010000  mov r12, qword ptr [rcx + 0x1c8]
0x1800d099a  4903c5          add rax, r13
0x1800d099d  660f7f4520      movdqa xmmword ptr [rbp + 0x20], xmm0
0x1800d09a2  48894540        mov qword ptr [rbp + 0x40], rax
0x1800d09a6  498bc0          mov rax, r8
0x1800d09a9  48f7d8          neg rax
0x1800d09ac  44895530        mov dword ptr [rbp + 0x30], r10d
0x1800d09b0  83e007          and eax, 7
0x1800d09b3  44895534        mov dword ptr [rbp + 0x34], r10d
0x1800d09b7  44895538        mov dword ptr [rbp + 0x38], r10d
0x1800d09bb  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d09c3  48894550        mov qword ptr [rbp + 0x50], rax
0x1800d09c7  b801000000      mov eax, 1
0x1800d09cc  492bc0          sub rax, r8
0x1800d09cf  83e007          and eax, 7
0x1800d09d2  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d09da  48894558        mov qword ptr [rbp + 0x58], rax
0x1800d09de  b802000000      mov eax, 2
0x1800d09e3  492bc0          sub rax, r8
0x1800d09e6  83e007          and eax, 7
0x1800d09e9  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d09f1  48894560        mov qword ptr [rbp + 0x60], rax
0x1800d09f5  b803000000      mov eax, 3
0x1800d09fa  492bc0          sub rax, r8
0x1800d09fd  83e007          and eax, 7
0x1800d0a00  488b84c140010000  mov rax, qword ptr [rcx + rax*8 + 0x140]
0x1800d0a08  48894568        mov qword ptr [rbp + 0x68], rax
0x1800d0a0c  48c7c0fcffffff  mov rax, 0xfffffffffffffffc
0x1800d0a13  492bc0          sub rax, r8
```

---

## `0x1800da1c0` (1746B, 454 insns)
- Direct calls: 12  Indirect: 0  Callers: 1

```asm
0x1800da1c0  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x1800da1c5  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800da1ca  55              push rbp
0x1800da1cb  56              push rsi
0x1800da1cc  57              push rdi
0x1800da1cd  4154            push r12
0x1800da1cf  4155            push r13
0x1800da1d1  4156            push r14
0x1800da1d3  4157            push r15
0x1800da1d5  488d6c24f9      lea rbp, [rsp - 7]
0x1800da1da  4881ec90000000  sub rsp, 0x90
0x1800da1e1  4d8bd1          mov r10, r9
0x1800da1e4  498bf8          mov rdi, r8
0x1800da1e7  488bda          mov rbx, rdx
0x1800da1ea  83f901          cmp ecx, 1
0x1800da1ed  0f8f7d060000    jg 0x1800da870
0x1800da1f3  4c8b6567        mov r12, qword ptr [rbp + 0x67]
0x1800da1f7  488d159a640f02  lea rdx, [rip + 0x20f649a]
0x1800da1fe  4c63c1          movsxd r8, ecx
0x1800da201  8bc7            mov eax, edi
0x1800da203  2bc3            sub eax, ebx
0x1800da205  4d8bcc          mov r9, r12
0x1800da208  89442420        mov dword ptr [rsp + 0x20], eax
0x1800da20c  4e8b04c2        mov r8, qword ptr [rdx + r8*8]
0x1800da210  8bd1            mov edx, ecx
0x1800da212  488d0ddf650200  lea rcx, [rip + 0x265df]
0x1800da219  e8e220ffff      call 0x1800cc300
0x1800da21e  4b8d0422        lea rax, [r10 + r12]
0x1800da222  483bd8          cmp rbx, rax
0x1800da225  770a            ja 0x1800da231
0x1800da227  4c3bd7          cmp r10, rdi
0x1800da22a  7705            ja 0x1800da231
0x1800da22c  40b601          mov sil, 1
0x1800da22f  eb03            jmp 0x1800da234
0x1800da231  4032f6          xor sil, sil
0x1800da234  3e3e488bc7      mov rax, rdi
0x1800da239  40887547        mov byte ptr [rbp + 0x47], sil
0x1800da23d  482bc3          sub rax, rbx
0x1800da240  4883f80a        cmp rax, 0xa
0x1800da244  0f8c1c060000    jl 0x1800da866
0x1800da24a  48837d6f00      cmp qword ptr [rbp + 0x6f], 0
0x1800da24f  750a            jne 0x1800da25b
0x1800da251  488b03          mov rax, qword ptr [rbx]
0x1800da254  4883c308        add rbx, 8
0x1800da258  498902          mov qword ptr [r10], rax
0x1800da25b  4c8b7577        mov r14, qword ptr [rbp + 0x77]
0x1800da25f  4c8d4dff        lea r9, [rbp - 1]
0x1800da263  4c8b6d7f        mov r13, qword ptr [rbp + 0x7f]
0x1800da267  488d4df7        lea rcx, [rbp - 9]
0x1800da26b  4c896c2438      mov qword ptr [rsp + 0x38], r13
```

---

## `0x1800e1740` (1731B, 431 insns)
- Direct calls: 10  Indirect: 0  Callers: 2

```asm
0x1800e1740  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800e1745  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800e174a  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1800e174f  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800e1754  55              push rbp
0x1800e1755  53              push rbx
0x1800e1756  56              push rsi
0x1800e1757  57              push rdi
0x1800e1758  4154            push r12
0x1800e175a  4155            push r13
0x1800e175c  4156            push r14
0x1800e175e  4157            push r15
0x1800e1760  488dac2488f7ffff  lea rbp, [rsp - 0x878]
0x1800e1768  4881ec78090000  sub rsp, 0x978
0x1800e176f  4c8bf9          mov r15, rcx
0x1800e1772  483bca          cmp rcx, rdx
0x1800e1775  720f            jb 0x1800e1786
0x1800e1777  3e3e80bd1809000000  cmp byte ptr ds:[rbp + 0x918], 0
0x1800e1780  0f8464060000    je 0x1800e1dea
0x1800e1786  48638d20090000  movsxd rcx, dword ptr [rbp + 0x920]
0x1800e178d  488bc2          mov rax, rdx
0x1800e1790  492bc7          sub rax, r15
0x1800e1793  483bc8          cmp rcx, rax
0x1800e1796  0f8f40060000    jg 0x1800e1ddc
0x1800e179c  3e3e3e3e4533d2  xor r10d, r10d
0x1800e17a3  498d4740        lea rax, [r15 + 0x40]
0x1800e17a7  4c8be2          mov r12, rdx
0x1800e17aa  4c89542438      mov qword ptr [rsp + 0x38], r10
0x1800e17af  4c2be1          sub r12, rcx
0x1800e17b2  4488542430      mov byte ptr [rsp + 0x30], r10b
0x1800e17b7  458bda          mov r11d, r10d
0x1800e17ba  498bf7          mov rsi, r15
0x1800e17bd  4d8bf4          mov r14, r12
0x1800e17c0  4c3be0          cmp r12, rax
0x1800e17c3  7752            ja 0x1800e1817
0x1800e17c5  c644243001      mov byte ptr [rsp + 0x30], 1
0x1800e17ca  4d3be7          cmp r12, r15
0x1800e17cd  0f8209060000    jb 0x1800e1ddc
0x1800e17d3  bb30000000      mov ebx, 0x30
0x1800e17d8  498bfc          mov rdi, r12
0x1800e17db  492bff          sub rdi, r15
0x1800e17de  41b8a0000000    mov r8d, 0xa0
0x1800e17e4  483bcb          cmp rcx, rbx
0x1800e17e7  480f4cd9        cmovl rbx, rcx
0x1800e17eb  33d2            xor edx, edx
0x1800e17ed  488d4db0        lea rcx, [rbp - 0x50]
0x1800e17f1  e8aa700000      call 0x1800e88a0
0x1800e17f6  4c8d043b        lea r8, [rbx + rdi]
0x1800e17fa  498bd7          mov rdx, r15
0x1800e17fd  488d4de0        lea rcx, [rbp - 0x20]
```

---

## `0x1800cb500` (1665B, 410 insns)
- Direct calls: 3  Indirect: 0  Callers: 1

```asm
0x1800cb500  3636363648895c2408  mov qword ptr ss:[rsp + 8], rbx
0x1800cb509  4889742410      mov qword ptr [rsp + 0x10], rsi
0x1800cb50e  48897c2418      mov qword ptr [rsp + 0x18], rdi
0x1800cb513  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800cb518  55              push rbp
0x1800cb519  4154            push r12
0x1800cb51b  4155            push r13
0x1800cb51d  4156            push r14
0x1800cb51f  4157            push r15
0x1800cb521  4881ec30020000  sub rsp, 0x230
0x1800cb528  488d6c2440      lea rbp, [rsp + 0x40]
0x1800cb52d  4883e5e0        and rbp, 0xffffffffffffffe0
0x1800cb531  488bda          mov rbx, rdx
0x1800cb534  4d8bd1          mov r10, r9
0x1800cb537  498bd1          mov rdx, r9
0x1800cb53a  4d8be0          mov r12, r8
0x1800cb53d  492bd0          sub rdx, r8
0x1800cb540  4883fa10        cmp rdx, 0x10
0x1800cb544  0f8c13060000    jl 0x1800cbb5d
0x1800cb54a  488b4110        mov rax, qword ptr [rcx + 0x10]
0x1800cb54e  4c8b4118        mov r8, qword ptr [rcx + 0x18]
0x1800cb552  4c8b7130        mov r14, qword ptr [rcx + 0x30]
0x1800cb556  488b7120        mov rsi, qword ptr [rcx + 0x20]
0x1800cb55a  4c8b4928        mov r9, qword ptr [rcx + 0x28]
0x1800cb55e  488b7940        mov rdi, qword ptr [rcx + 0x40]
0x1800cb562  48894550        mov qword ptr [rbp + 0x50], rax
0x1800cb566  48894500        mov qword ptr [rbp], rax
0x1800cb56a  488b4138        mov rax, qword ptr [rcx + 0x38]
0x1800cb56e  4903c6          add rax, r14
0x1800cb571  4c894558        mov qword ptr [rbp + 0x58], r8
0x1800cb575  4c8b4148        mov r8, qword ptr [rcx + 0x48]
0x1800cb579  c74530f8ffffff  mov dword ptr [rbp + 0x30], 0xfffffff8
0x1800cb580  c74534f8ffffff  mov dword ptr [rbp + 0x34], 0xfffffff8
0x1800cb587  c74538f8ffffff  mov dword ptr [rbp + 0x38], 0xfffffff8
0x1800cb58e  48894548        mov qword ptr [rbp + 0x48], rax
0x1800cb592  4881fa50010000  cmp rdx, 0x150
0x1800cb599  7c07            jl 0x1800cb5a2
0x1800cb59b  4d8da2b0feffff  lea r12, [r10 - 0x150]
0x1800cb5a2  4a8d048e        lea rax, [rsi + r9*4]
0x1800cb5a6  4d8d2c38        lea r13, [r8 + rdi]
0x1800cb5aa  c70003000000    mov dword ptr [rax], 3
0x1800cb5b0  48894508        mov qword ptr [rbp + 8], rax
0x1800cb5b4  488d8d28010000  lea rcx, [rbp + 0x128]
0x1800cb5bb  c7400403000000  mov dword ptr [rax + 4], 3
0x1800cb5c2  4d8bfd          mov r15, r13
0x1800cb5c5  c7400803000000  mov dword ptr [rax + 8], 3
0x1800cb5cc  c7400c03000000  mov dword ptr [rax + 0xc], 3
0x1800cb5d3  c7401003000000  mov dword ptr [rax + 0x10], 3
0x1800cb5da  c7401403000000  mov dword ptr [rax + 0x14], 3
0x1800cb5e1  c7401803000000  mov dword ptr [rax + 0x18], 3
```

---

## `0x1800cde00` (1648B, 403 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800cde00  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800cde05  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800cde0a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800cde0f  55              push rbp
0x1800cde10  56              push rsi
0x1800cde11  57              push rdi
0x1800cde12  4154            push r12
0x1800cde14  4155            push r13
0x1800cde16  4156            push r14
0x1800cde18  4157            push r15
0x1800cde1a  4881ece0000000  sub rsp, 0xe0
0x1800cde21  488d6c2460      lea rbp, [rsp + 0x60]
0x1800cde26  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800cde2a  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800cde2e  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x1800cde35  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1800cde39  498bd9          mov rbx, r9
0x1800cde3c  488bb1c0010000  mov rsi, qword ptr [rcx + 0x1c0]
0x1800cde43  4c8bb1c8010000  mov r14, qword ptr [rcx + 0x1c8]
0x1800cde4a  4c8b7928        mov r15, qword ptr [rcx + 0x28]
0x1800cde4e  488d048500000000  lea rax, [rax*4]
0x1800cde56  4c8b5940        mov r11, qword ptr [rcx + 0x40]
0x1800cde5a  4903c5          add rax, r13
0x1800cde5d  660f6f053bc30100  movdqa xmm0, xmmword ptr [rip + 0x1c33b]
0x1800cde65  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x1800cde69  48894510        mov qword ptr [rbp + 0x10], rax
0x1800cde6d  498d0436        lea rax, [r14 + rsi]
0x1800cde71  48894508        mov qword ptr [rbp + 8], rax
0x1800cde75  488b4130        mov rax, qword ptr [rcx + 0x30]
0x1800cde79  4c895d00        mov qword ptr [rbp], r11
0x1800cde7d  660f7f4560      movdqa xmmword ptr [rbp + 0x60], xmm0
0x1800cde82  44895570        mov dword ptr [rbp + 0x70], r10d
0x1800cde86  4d8d2487        lea r12, [r15 + rax*4]
0x1800cde8a  44895574        mov dword ptr [rbp + 0x74], r10d
0x1800cde8e  488bc3          mov rax, rbx
0x1800cde91  44895578        mov dword ptr [rbp + 0x78], r10d
0x1800cde95  492bc0          sub rax, r8
0x1800cde98  4883f810        cmp rax, 0x10
0x1800cde9c  7c0c            jl 0x1800cdeaa
0x1800cde9e  4c8d43f0        lea r8, [rbx - 0x10]
0x1800cdea2  4c89842430010000  mov qword ptr [rsp + 0x130], r8
0x1800cdeaa  498bc8          mov rcx, r8
0x1800cdead  498bde          mov rbx, r14
0x1800cdeb0  482bca          sub rcx, rdx
0x1800cdeb3  48c1f906        sar rcx, 6
0x1800cdeb7  493bce          cmp rcx, r14
0x1800cdeba  480f4ed9        cmovle rbx, rcx
0x1800cdebe  4803de          add rbx, rsi
0x1800cdec1  483bf3          cmp rsi, rbx
0x1800cdec4  0f8392020000    jae 0x1800ce15c
```

---

## `0x1800e8c60` (1645B, 342 insns)
- Direct calls: 0  Indirect: 0  Callers: 503

```asm
0x1800e8c60  488bc1          mov rax, rcx
0x1800e8c63  4c8d159673f1ff  lea r10, [rip - 0xe8c6a]
0x1800e8c6a  4983f80f        cmp r8, 0xf
0x1800e8c6e  0f870c010000    ja 0x1800e8d80
0x1800e8c74  666666660f1f840000000000  nop word ptr [rax + rax]
0x1800e8c80  478b8c82e0e30f00  mov r9d, dword ptr [r10 + r8*4 + 0xfe3e0]
0x1800e8c88  4d03ca          add r9, r10
0x1800e8c8b  41ffe1          jmp r9
0x1800e8c8e  c3              ret 
0x1800e8c8f  90              nop 
0x1800e8c90  4c8b02          mov r8, qword ptr [rdx]
0x1800e8c93  8b4a08          mov ecx, dword ptr [rdx + 8]
0x1800e8c96  440fb74a0c      movzx r9d, word ptr [rdx + 0xc]
0x1800e8c9b  440fb6520e      movzx r10d, byte ptr [rdx + 0xe]
0x1800e8ca0  4c8900          mov qword ptr [rax], r8
0x1800e8ca3  894808          mov dword ptr [rax + 8], ecx
0x1800e8ca6  664489480c      mov word ptr [rax + 0xc], r9w
0x1800e8cab  4488500e        mov byte ptr [rax + 0xe], r10b
0x1800e8caf  c3              ret 
0x1800e8cb0  4c8b02          mov r8, qword ptr [rdx]
0x1800e8cb3  0fb74a08        movzx ecx, word ptr [rdx + 8]
0x1800e8cb7  440fb64a0a      movzx r9d, byte ptr [rdx + 0xa]
0x1800e8cbc  4c8900          mov qword ptr [rax], r8
0x1800e8cbf  66894808        mov word ptr [rax + 8], cx
0x1800e8cc3  4488480a        mov byte ptr [rax + 0xa], r9b
0x1800e8cc7  c3              ret 
0x1800e8cc8  0fb70a          movzx ecx, word ptr [rdx]
0x1800e8ccb  668908          mov word ptr [rax], cx
0x1800e8cce  c3              ret 
0x1800e8ccf  90              nop 
0x1800e8cd0  8b0a            mov ecx, dword ptr [rdx]
0x1800e8cd2  440fb74204      movzx r8d, word ptr [rdx + 4]
0x1800e8cd7  440fb64a06      movzx r9d, byte ptr [rdx + 6]
0x1800e8cdc  8908            mov dword ptr [rax], ecx
0x1800e8cde  6644894004      mov word ptr [rax + 4], r8w
0x1800e8ce3  44884806        mov byte ptr [rax + 6], r9b
0x1800e8ce7  c3              ret 
0x1800e8ce8  4c8b02          mov r8, qword ptr [rdx]
0x1800e8ceb  8b4a08          mov ecx, dword ptr [rdx + 8]
0x1800e8cee  440fb74a0c      movzx r9d, word ptr [rdx + 0xc]
0x1800e8cf3  4c8900          mov qword ptr [rax], r8
0x1800e8cf6  894808          mov dword ptr [rax + 8], ecx
0x1800e8cf9  664489480c      mov word ptr [rax + 0xc], r9w
0x1800e8cfe  c3              ret 
0x1800e8cff  0fb70a          movzx ecx, word ptr [rdx]
0x1800e8d02  440fb64202      movzx r8d, byte ptr [rdx + 2]
0x1800e8d07  668908          mov word ptr [rax], cx
0x1800e8d0a  44884002        mov byte ptr [rax + 2], r8b
0x1800e8d0e  c3              ret 
0x1800e8d0f  90              nop 
```

---

## `0x1800dee8b` (1598B, 349 insns)
- Direct calls: 0  Indirect: 0  Callers: 0

```asm
0x1800dee8b  0f2970e8        movaps xmmword ptr [rax - 0x18], xmm6
0x1800dee8f  488bc1          mov rax, rcx
0x1800dee92  660f6ec3        movd xmm0, ebx
0x1800dee96  4883e0f0        and rax, 0xfffffffffffffff0
0x1800dee9a  660f70c000      pshufd xmm0, xmm0, 0
0x1800dee9f  66440ffec0      paddd xmm8, xmm0
0x1800deea4  66440ffac8      psubd xmm9, xmm0
0x1800deea9  483bc1          cmp rax, rcx
0x1800deeac  0f85ea020000    jne 0x1800df19c
0x1800deeb2  4881fa80010000  cmp rdx, 0x180
0x1800deeb9  0f8275010000    jb 0x1800df034
0x1800deebf  498bc0          mov rax, r8
0x1800deec2  48f7e3          mul rbx
0x1800deec5  48c1ea08        shr rdx, 8
0x1800deec9  4869c280feffff  imul rax, rdx, -0x180
0x1800deed0  4803d8          add rbx, rax
0x1800deed3  b908000000      mov ecx, 8
0x1800deed8  0f1f840000000000  nop dword ptr [rax + rax]
0x1800deee0  3e3e3ef20f7007b1  pshuflw xmm0, xmmword ptr ds:[rdi], 0xb1
0x1800deee8  f30f70f0b1      pshufhw xmm6, xmm0, 0xb1
0x1800deeed  f20f704710b1    pshuflw xmm0, xmmword ptr [rdi + 0x10], 0xb1
0x1800deef3  660f6fee        movdqa xmm5, xmm6
0x1800deef7  f30f70e0b1      pshufhw xmm4, xmm0, 0xb1
0x1800deefc  f20f704720b1    pshuflw xmm0, xmmword ptr [rdi + 0x20], 0xb1
0x1800def02  660f6fd4        movdqa xmm2, xmm4
0x1800def06  f30f70d8b1      pshufhw xmm3, xmm0, 0xb1
0x1800def0b  4883c730        add rdi, 0x30
0x1800def0f  660f71d508      psrlw xmm5, 8
0x1800def14  660f6fcb        movdqa xmm1, xmm3
0x1800def18  660f71d108      psrlw xmm1, 8
0x1800def1d  660f71f308      psllw xmm3, 8
0x1800def22  660f71f608      psllw xmm6, 8
0x1800def27  0f56d9          orps xmm3, xmm1
0x1800def2a  660f71d208      psrlw xmm2, 8
0x1800def2f  66440ffecb      paddd xmm9, xmm3
0x1800def34  660f71f408      psllw xmm4, 8
0x1800def39  66410f6fc1      movdqa xmm0, xmm9
0x1800def3e  660f72d01c      psrld xmm0, 0x1c
0x1800def43  66410f6fc9      movdqa xmm1, xmm9
0x1800def48  660f72f104      pslld xmm1, 4
0x1800def4d  0f56f5          orps xmm6, xmm5
0x1800def50  0f56c8          orps xmm1, xmm0
0x1800def53  66440ffec6      paddd xmm8, xmm6
0x1800def58  66450ffac1      psubd xmm8, xmm9
0x1800def5d  0f56e2          orps xmm4, xmm2
0x1800def60  440f57c1        xorps xmm8, xmm1
0x1800def64  660ffefc        paddd xmm7, xmm4
0x1800def68  66440ffecf      paddd xmm9, xmm7
0x1800def6d  66410ffaf8      psubd xmm7, xmm8
0x1800def72  66410f6fc0      movdqa xmm0, xmm8
```

---

## `0x1800d0320` (1549B, 396 insns)
- Direct calls: 3  Indirect: 0  Callers: 1

```asm
0x1800d0320  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800d0325  4889742410      mov qword ptr [rsp + 0x10], rsi
0x1800d032a  48897c2418      mov qword ptr [rsp + 0x18], rdi
0x1800d032f  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800d0334  55              push rbp
0x1800d0335  4154            push r12
0x1800d0337  4155            push r13
0x1800d0339  4156            push r14
0x1800d033b  4157            push r15
0x1800d033d  4881ecf0000000  sub rsp, 0xf0
0x1800d0344  488d6c2460      lea rbp, [rsp + 0x60]
0x1800d0349  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800d034d  4c8b6118        mov r12, qword ptr [rcx + 0x18]
0x1800d0351  4c8bd1          mov r10, rcx
0x1800d0354  660f6f05449e0100  movdqa xmm0, xmmword ptr [rip + 0x19e44]
0x1800d035c  488bc2          mov rax, rdx
0x1800d035f  488b5120        mov rdx, qword ptr [rcx + 0x20]
0x1800d0363  4d8bd9          mov r11, r9
0x1800d0366  4d8be8          mov r13, r8
0x1800d0369  660f7f4520      movdqa xmmword ptr [rbp + 0x20], xmm0
0x1800d036e  498b7a28        mov rdi, qword ptr [r10 + 0x28]
0x1800d0372  4d8bbac8010000  mov r15, qword ptr [r10 + 0x1c8]
0x1800d0379  4d8b4a38        mov r9, qword ptr [r10 + 0x38]
0x1800d037d  498d0c94        lea rcx, [r12 + rdx*4]
0x1800d0381  48894d40        mov qword ptr [rbp + 0x40], rcx
0x1800d0385  498bd0          mov rdx, r8
0x1800d0388  b901000000      mov ecx, 1
0x1800d038d  c74530f8ffffff  mov dword ptr [rbp + 0x30], 0xfffffff8
0x1800d0394  492bc8          sub rcx, r8
0x1800d0397  c74534f8ffffff  mov dword ptr [rbp + 0x34], 0xfffffff8
0x1800d039e  83e107          and ecx, 7
0x1800d03a1  c74538f8ffffff  mov dword ptr [rbp + 0x38], 0xfffffff8
0x1800d03a8  48f7da          neg rdx
0x1800d03ab  83e207          and edx, 7
0x1800d03ae  498b8cca40010000  mov rcx, qword ptr [r10 + rcx*8 + 0x140]
0x1800d03b6  48894d58        mov qword ptr [rbp + 0x58], rcx
0x1800d03ba  b902000000      mov ecx, 2
0x1800d03bf  498b94d240010000  mov rdx, qword ptr [r10 + rdx*8 + 0x140]
0x1800d03c7  492bc8          sub rcx, r8
0x1800d03ca  83e107          and ecx, 7
0x1800d03cd  48895550        mov qword ptr [rbp + 0x50], rdx
0x1800d03d1  498b8cca40010000  mov rcx, qword ptr [r10 + rcx*8 + 0x140]
0x1800d03d9  48894d60        mov qword ptr [rbp + 0x60], rcx
0x1800d03dd  b903000000      mov ecx, 3
0x1800d03e2  492bc8          sub rcx, r8
0x1800d03e5  83e107          and ecx, 7
0x1800d03e8  498b8cca40010000  mov rcx, qword ptr [r10 + rcx*8 + 0x140]
0x1800d03f0  48894d68        mov qword ptr [rbp + 0x68], rcx
0x1800d03f4  48c7c1fcffffff  mov rcx, 0xfffffffffffffffc
0x1800d03fb  492bc8          sub rcx, r8
```

---

## `0x1800cd800` (1520B, 371 insns)
- Direct calls: 2  Indirect: 0  Callers: 1

```asm
0x1800cd800  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800cd805  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800cd80a  4c89442418      mov qword ptr [rsp + 0x18], r8
0x1800cd80f  55              push rbp
0x1800cd810  56              push rsi
0x1800cd811  57              push rdi
0x1800cd812  4154            push r12
0x1800cd814  4155            push r13
0x1800cd816  4156            push r14
0x1800cd818  4157            push r15
0x1800cd81a  4881ece0000000  sub rsp, 0xe0
0x1800cd821  488d6c2460      lea rbp, [rsp + 0x60]
0x1800cd826  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800cd82a  488b4120        mov rax, qword ptr [rcx + 0x20]
0x1800cd82e  49c7c2f8ffffff  mov r10, 0xfffffffffffffff8
0x1800cd835  4c8b6918        mov r13, qword ptr [rcx + 0x18]
0x1800cd839  4d8bf8          mov r15, r8
0x1800cd83c  488bb9c0010000  mov rdi, qword ptr [rcx + 0x1c0]
0x1800cd843  4c8ba1c8010000  mov r12, qword ptr [rcx + 0x1c8]
0x1800cd84a  4c8b7128        mov r14, qword ptr [rcx + 0x28]
0x1800cd84e  488d048500000000  lea rax, [rax*4]
0x1800cd856  660f6f0542c90100  movdqa xmm0, xmmword ptr [rip + 0x1c942]
0x1800cd85e  4903c5          add rax, r13
0x1800cd861  4c8b4138        mov r8, qword ptr [rcx + 0x38]
0x1800cd865  48894508        mov qword ptr [rbp + 8], rax
0x1800cd869  498d043c        lea rax, [r12 + rdi]
0x1800cd86d  48894500        mov qword ptr [rbp], rax
0x1800cd871  488b4130        mov rax, qword ptr [rcx + 0x30]
0x1800cd875  660f7f4560      movdqa xmmword ptr [rbp + 0x60], xmm0
0x1800cd87a  44895570        mov dword ptr [rbp + 0x70], r10d
0x1800cd87e  44895574        mov dword ptr [rbp + 0x74], r10d
0x1800cd882  498d3486        lea rsi, [r14 + rax*4]
0x1800cd886  44895578        mov dword ptr [rbp + 0x78], r10d
0x1800cd88a  498bc1          mov rax, r9
0x1800cd88d  492bc7          sub rax, r15
0x1800cd890  4883f810        cmp rax, 0x10
0x1800cd894  7c0c            jl 0x1800cd8a2
0x1800cd896  4d8d79f0        lea r15, [r9 - 0x10]
0x1800cd89a  4c89bc2430010000  mov qword ptr [rsp + 0x130], r15
0x1800cd8a2  3e3e3e3e3e3e3e498bcf  mov rcx, r15
0x1800cd8ac  4d8bdc          mov r11, r12
0x1800cd8af  482bca          sub rcx, rdx
0x1800cd8b2  48c1f906        sar rcx, 6
0x1800cd8b6  493bcc          cmp rcx, r12
0x1800cd8b9  4c0f4ed9        cmovle r11, rcx
0x1800cd8bd  4c03df          add r11, rdi
0x1800cd8c0  493bfb          cmp rdi, r11
0x1800cd8c3  0f8368020000    jae 0x1800cdb31
0x1800cd8c9  0f1f8000000000  nop dword ptr [rax]
0x1800cd8d0  440fb60f        movzx r9d, byte ptr [rdi]
```

---

## `0x1800cc320` (1490B, 351 insns)
- Direct calls: 16  Indirect: 0  Callers: 1

```asm
0x1800cc320  363636364c89442418  mov qword ptr ss:[rsp + 0x18], r8
0x1800cc329  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1800cc32e  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800cc333  53              push rbx
0x1800cc334  55              push rbp
0x1800cc335  56              push rsi
0x1800cc336  57              push rdi
0x1800cc337  4154            push r12
0x1800cc339  4155            push r13
0x1800cc33b  4156            push r14
0x1800cc33d  4157            push r15
0x1800cc33f  4881ec88000000  sub rsp, 0x88
0x1800cc346  4d8bd8          mov r11, r8
0x1800cc349  488bea          mov rbp, rdx
0x1800cc34c  4c8b842408010000  mov r8, qword ptr [rsp + 0x108]
0x1800cc354  4c8bd1          mov r10, rcx
0x1800cc357  488b8c2400010000  mov rcx, qword ptr [rsp + 0x100]
0x1800cc35f  4d8bf2          mov r14, r10
0x1800cc362  4c03c1          add r8, rcx
0x1800cc365  4963d1          movsxd rdx, r9d
0x1800cc368  4903d3          add rdx, r11
0x1800cc36b  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x1800cc370  4c89442468      mov qword ptr [rsp + 0x68], r8
0x1800cc375  4c8be1          mov r12, rcx
0x1800cc378  4889542470      mov qword ptr [rsp + 0x70], rdx
0x1800cc37d  498bfb          mov rdi, r11
0x1800cc380  4c3bd5          cmp r10, rbp
0x1800cc383  0f8350050000    jae 0x1800cc8d9
0x1800cc389  3e3e3e3e3e3e3e3e8b8c2410010000  mov ecx, dword ptr ds:[rsp + 0x110]
0x1800cc398  3e3eb800000200  mov eax, 0x20000
0x1800cc39f  488bf5          mov rsi, rbp
0x1800cc3a2  4d8bfe          mov r15, r14
0x1800cc3a5  492bf6          sub rsi, r14
0x1800cc3a8  483bf0          cmp rsi, rax
0x1800cc3ab  480f4ff0        cmovg rsi, rax
0x1800cc3af  4d2bfa          sub r15, r10
0x1800cc3b2  4c03bc24f8000000  add r15, qword ptr [rsp + 0xf8]
0x1800cc3ba  488bc2          mov rax, rdx
0x1800cc3bd  482bc7          sub rax, rdi
0x1800cc3c0  4883f804        cmp rax, 4
0x1800cc3c4  0f8c00050000    jl 0x1800cc8ca
0x1800cc3ca  3e3e3e3e3e3e3e3e3e3e3e3e8b1f  mov ebx, dword ptr ds:[rdi]
0x1800cc3d8  0fcb            bswap ebx
0x1800cc3da  8bdb            mov ebx, ebx
0x1800cc3dc  48c1eb08        shr rbx, 8
0x1800cc3e0  4881fb00008000  cmp rbx, 0x800000
0x1800cc3e7  0f8267010000    jb 0x1800cc554
0x1800cc3ed  4c8be3          mov r12, rbx
0x1800cc3f0  4883c703        add rdi, 3
0x1800cc3f4  49c1fc13        sar r12, 0x13
```

---

## `0x1800d39e0` (1490B, 351 insns)
- Direct calls: 16  Indirect: 0  Callers: 1

```asm
0x1800d39e0  363636364c89442418  mov qword ptr ss:[rsp + 0x18], r8
0x1800d39e9  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1800d39ee  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800d39f3  53              push rbx
0x1800d39f4  55              push rbp
0x1800d39f5  56              push rsi
0x1800d39f6  57              push rdi
0x1800d39f7  4154            push r12
0x1800d39f9  4155            push r13
0x1800d39fb  4156            push r14
0x1800d39fd  4157            push r15
0x1800d39ff  4881ec88000000  sub rsp, 0x88
0x1800d3a06  4d8bd8          mov r11, r8
0x1800d3a09  488bea          mov rbp, rdx
0x1800d3a0c  4c8b842408010000  mov r8, qword ptr [rsp + 0x108]
0x1800d3a14  4c8bd1          mov r10, rcx
0x1800d3a17  488b8c2400010000  mov rcx, qword ptr [rsp + 0x100]
0x1800d3a1f  4d8bf2          mov r14, r10
0x1800d3a22  4c03c1          add r8, rcx
0x1800d3a25  4963d1          movsxd rdx, r9d
0x1800d3a28  4903d3          add rdx, r11
0x1800d3a2b  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x1800d3a30  4c89442468      mov qword ptr [rsp + 0x68], r8
0x1800d3a35  4c8be1          mov r12, rcx
0x1800d3a38  4889542470      mov qword ptr [rsp + 0x70], rdx
0x1800d3a3d  498bfb          mov rdi, r11
0x1800d3a40  4c3bd5          cmp r10, rbp
0x1800d3a43  0f8350050000    jae 0x1800d3f99
0x1800d3a49  3e3e3e3e3e3e3e3e8b8c2410010000  mov ecx, dword ptr ds:[rsp + 0x110]
0x1800d3a58  3e3eb800000200  mov eax, 0x20000
0x1800d3a5f  488bf5          mov rsi, rbp
0x1800d3a62  4d8bfe          mov r15, r14
0x1800d3a65  492bf6          sub rsi, r14
0x1800d3a68  483bf0          cmp rsi, rax
0x1800d3a6b  480f4ff0        cmovg rsi, rax
0x1800d3a6f  4d2bfa          sub r15, r10
0x1800d3a72  4c03bc24f8000000  add r15, qword ptr [rsp + 0xf8]
0x1800d3a7a  488bc2          mov rax, rdx
0x1800d3a7d  482bc7          sub rax, rdi
0x1800d3a80  4883f804        cmp rax, 4
0x1800d3a84  0f8c00050000    jl 0x1800d3f8a
0x1800d3a8a  3e3e3e3e3e3e3e3e3e3e3e3e8b1f  mov ebx, dword ptr ds:[rdi]
0x1800d3a98  0fcb            bswap ebx
0x1800d3a9a  8bdb            mov ebx, ebx
0x1800d3a9c  48c1eb08        shr rbx, 8
0x1800d3aa0  4881fb00008000  cmp rbx, 0x800000
0x1800d3aa7  0f8267010000    jb 0x1800d3c14
0x1800d3aad  4c8be3          mov r12, rbx
0x1800d3ab0  4883c703        add rdi, 3
0x1800d3ab4  49c1fc13        sar r12, 0x13
```

---

## `0x1800e6ce0` (1451B, 414 insns)
- Direct calls: 1  Indirect: 0  Callers: 2

```asm
0x1800e6ce0  48895c2420      mov qword ptr [rsp + 0x20], rbx
0x1800e6ce5  89542410        mov dword ptr [rsp + 0x10], edx
0x1800e6ce9  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800e6cee  55              push rbp
0x1800e6cef  56              push rsi
0x1800e6cf0  57              push rdi
0x1800e6cf1  4154            push r12
0x1800e6cf3  4155            push r13
0x1800e6cf5  4156            push r14
0x1800e6cf7  4157            push r15
0x1800e6cf9  4883ec50        sub rsp, 0x50
0x1800e6cfd  4c8bbc24b0000000  mov r15, qword ptr [rsp + 0xb0]
0x1800e6d05  33db            xor ebx, ebx
0x1800e6d07  458bf0          mov r14d, r8d
0x1800e6d0a  4d8be9          mov r13, r9
0x1800e6d0d  41d1ee          shr r14d, 1
0x1800e6d10  448be3          mov r12d, ebx
0x1800e6d13  4489b424a0000000  mov dword ptr [rsp + 0xa0], r14d
0x1800e6d1b  41bb3f000000    mov r11d, 0x3f
0x1800e6d21  498b7708        mov rsi, qword ptr [r15 + 8]
0x1800e6d25  4d8b5710        mov r10, qword ptr [r15 + 0x10]
0x1800e6d29  498b7f18        mov rdi, qword ptr [r15 + 0x18]
0x1800e6d2d  4d8b0f          mov r9, qword ptr [r15]
0x1800e6d30  4889742420      mov qword ptr [rsp + 0x20], rsi
0x1800e6d35  41f6c001        test r8b, 1
0x1800e6d39  0f845e010000    je 0x1800e6e9d
0x1800e6d3f  4c8bf7          mov r14, rdi
0x1800e6d42  488bce          mov rcx, rsi
0x1800e6d45  49c1fe03        sar r14, 3
0x1800e6d49  492bc9          sub rcx, r9
0x1800e6d4c  4883f908        cmp rcx, 8
0x1800e6d50  7c0b            jl 0x1800e6d5d
0x1800e6d52  498b11          mov rdx, qword ptr [r9]
0x1800e6d55  480fca          bswap rdx
0x1800e6d58  e9d8000000      jmp 0x1800e6e35
0x1800e6d5d  0f1f00          nop dword ptr [rax]
0x1800e6d60  4885c9          test rcx, rcx
0x1800e6d63  7e06            jle 0x1800e6d6b
0x1800e6d65  410fb611        movzx edx, byte ptr [r9]
0x1800e6d69  eb03            jmp 0x1800e6d6e
0x1800e6d6b  488bd3          mov rdx, rbx
0x1800e6d6e  488d41ff        lea rax, [rcx - 1]
0x1800e6d72  4885c0          test rax, rax
0x1800e6d75  7e07            jle 0x1800e6d7e
0x1800e6d77  450fb65901      movzx r11d, byte ptr [r9 + 1]
0x1800e6d7c  eb03            jmp 0x1800e6d81
0x1800e6d7e  4c8bdb          mov r11, rbx
0x1800e6d81  488d41fe        lea rax, [rcx - 2]
0x1800e6d85  4885c0          test rax, rax
0x1800e6d88  7e07            jle 0x1800e6d91
```

---

## `0x1800e3c00` (1435B, 361 insns)
- Direct calls: 15  Indirect: 0  Callers: 1

```asm
0x1800e3c00  363648895c2408  mov qword ptr ss:[rsp + 8], rbx
0x1800e3c07  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800e3c0c  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1800e3c11  55              push rbp
0x1800e3c12  56              push rsi
0x1800e3c13  57              push rdi
0x1800e3c14  4154            push r12
0x1800e3c16  4155            push r13
0x1800e3c18  4156            push r14
0x1800e3c1a  4157            push r15
0x1800e3c1c  488d6c24f1      lea rbp, [rsp - 0xf]
0x1800e3c21  4881eca0000000  sub rsp, 0xa0
0x1800e3c28  4c8b7d7f        mov r15, qword ptr [rbp + 0x7f]
0x1800e3c2c  488d3c11        lea rdi, [rcx + rdx]
0x1800e3c30  4c8b5577        mov r10, qword ptr [rbp + 0x77]
0x1800e3c34  498bc7          mov rax, r15
0x1800e3c37  492bc2          sub rax, r10
0x1800e3c3a  4d8be0          mov r12, r8
0x1800e3c3d  4c8bf1          mov r14, rcx
0x1800e3c40  483d30100000    cmp rax, 0x1030
0x1800e3c46  0f82de020000    jb 0x1800e3f2a
0x1800e3c4c  4d8d6a0f        lea r13, [r10 + 0xf]
0x1800e3c50  48894d8f        mov qword ptr [rbp - 0x71], rcx
0x1800e3c54  4983e5f0        and r13, 0xfffffffffffffff0
0x1800e3c58  48897d97        mov qword ptr [rbp - 0x69], rdi
0x1800e3c5c  4533d2          xor r10d, r10d
0x1800e3c5f  4c89559f        mov qword ptr [rbp - 0x61], r10
0x1800e3c63  498db520100000  lea rsi, [r13 + 0x1020]
0x1800e3c6a  4885d2          test rdx, rdx
0x1800e3c6d  7e06            jle 0x1800e3c75
0x1800e3c6f  440fb609        movzx r9d, byte ptr [rcx]
0x1800e3c73  eb03            jmp 0x1800e3c78
0x1800e3c75  4d8bca          mov r9, r10
0x1800e3c78  488d5101        lea rdx, [rcx + 1]
0x1800e3c7c  49c1e138        shl r9, 0x38
0x1800e3c80  4c8bc7          mov r8, rdi
0x1800e3c83  4889558f        mov qword ptr [rbp - 0x71], rdx
0x1800e3c87  4c2bc2          sub r8, rdx
0x1800e3c8a  4c894d9f        mov qword ptr [rbp - 0x61], r9
0x1800e3c8e  48c745a737000000  mov qword ptr [rbp - 0x59], 0x37
0x1800e3c96  4983f808        cmp r8, 8
0x1800e3c9a  7c0b            jl 0x1800e3ca7
0x1800e3c9c  488b0a          mov rcx, qword ptr [rdx]
0x1800e3c9f  480fc9          bswap rcx
0x1800e3ca2  e9ad000000      jmp 0x1800e3d54
0x1800e3ca7  4d85c0          test r8, r8
0x1800e3caa  7e05            jle 0x1800e3cb1
0x1800e3cac  0fb60a          movzx ecx, byte ptr [rdx]
0x1800e3caf  eb03            jmp 0x1800e3cb4
0x1800e3cb1  498bca          mov rcx, r10
```

---

## `0x180002500` (1401B, 396 insns)
- Direct calls: 0  Indirect: 0  Callers: 1

```asm
0x180002500  53              push rbx
0x180002501  55              push rbp
0x180002502  56              push rsi
0x180002503  57              push rdi
0x180002504  4154            push r12
0x180002506  4155            push r13
0x180002508  4156            push r14
0x18000250a  4157            push r15
0x18000250c  4889ce          mov rsi, rcx
0x18000250f  4881c690000000  add rsi, 0x90
0x180002516  488b4688        mov rax, qword ptr [rsi - 0x78]
0x18000251a  482b8678ffffff  sub rax, qword ptr [rsi - 0x88]
0x180002521  4883f80f        cmp rax, 0xf
0x180002525  0f8238050000    jb 0x180002a63
0x18000252b  488b46a0        mov rax, qword ptr [rsi - 0x60]
0x18000252f  488b5ea8        mov rbx, qword ptr [rsi - 0x58]
0x180002533  488b56b0        mov rdx, qword ptr [rsi - 0x50]
0x180002537  4889d9          mov rcx, rbx
0x18000253a  4829d1          sub rcx, rdx
0x18000253d  4883f908        cmp rcx, 8
0x180002541  0f821c050000    jb 0x180002a63
0x180002547  4883eb08        sub rbx, 8
0x18000254b  488b6eb8        mov rbp, qword ptr [rsi - 0x48]
0x18000254f  4c8b46c0        mov r8, qword ptr [rsi - 0x40]
0x180002553  4c8b4ec8        mov r9, qword ptr [rsi - 0x38]
0x180002557  4c89c1          mov rcx, r8
0x18000255a  4c29c9          sub rcx, r9
0x18000255d  4883f908        cmp rcx, 8
0x180002561  0f82fc040000    jb 0x180002a63
0x180002567  4983e808        sub r8, 8
0x18000256b  48836e880e      sub qword ptr [rsi - 0x78], 0xe
0x180002570  4d31d2          xor r10, r10
0x180002573  4d31db          xor r11, r11
0x180002576  4d31e4          xor r12, r12
0x180002579  4d31ed          xor r13, r13
0x18000257c  4d31f6          xor r14, r14
0x18000257f  4d31ff          xor r15, r15
0x180002582  f30f7e8670ffffff  movq xmm0, qword ptr [rsi - 0x90]
0x18000258a  f30f7e8e78ffffff  movq xmm1, qword ptr [rsi - 0x88]
0x180002592  b90f000000      mov ecx, 0xf
0x180002597  66480f6ed1      movq xmm2, rcx
0x18000259c  f30f7e5ea0      movq xmm3, qword ptr [rsi - 0x60]
0x1800025a1  eb1d            jmp 0x1800025c0
0x1800025a3  90              nop 
0x1800025a4  90              nop 
0x1800025a5  90              nop 
0x1800025a6  90              nop 
0x1800025a7  90              nop 
0x1800025a8  90              nop 
0x1800025a9  90              nop 
```

---

## `0x180002a80` (1399B, 328 insns)
- Direct calls: 0  Indirect: 0  Callers: 1

```asm
0x180002a80  53              push rbx
0x180002a81  55              push rbp
0x180002a82  56              push rsi
0x180002a83  57              push rdi
0x180002a84  4154            push r12
0x180002a86  4155            push r13
0x180002a88  4156            push r14
0x180002a8a  4157            push r15
0x180002a8c  4889ce          mov rsi, rcx
0x180002a8f  4883c670        add rsi, 0x70
0x180002a93  488b46a8        mov rax, qword ptr [rsi - 0x58]
0x180002a97  482b4698        sub rax, qword ptr [rsi - 0x68]
0x180002a9b  4883f810        cmp rax, 0x10
0x180002a9f  0f823c050000    jb 0x180002fe1
0x180002aa5  488b46c0        mov rax, qword ptr [rsi - 0x40]
0x180002aa9  488b5ec8        mov rbx, qword ptr [rsi - 0x38]
0x180002aad  488b56d0        mov rdx, qword ptr [rsi - 0x30]
0x180002ab1  4889d9          mov rcx, rbx
0x180002ab4  4829d1          sub rcx, rdx
0x180002ab7  4883f908        cmp rcx, 8
0x180002abb  0f8220050000    jb 0x180002fe1
0x180002ac1  4883eb08        sub rbx, 8
0x180002ac5  488b6ed8        mov rbp, qword ptr [rsi - 0x28]
0x180002ac9  4c8b46e0        mov r8, qword ptr [rsi - 0x20]
0x180002acd  4c8b4ee8        mov r9, qword ptr [rsi - 0x18]
0x180002ad1  4c89c1          mov rcx, r8
0x180002ad4  4c29c9          sub rcx, r9
0x180002ad7  4883f908        cmp rcx, 8
0x180002adb  0f8200050000    jb 0x180002fe1
0x180002ae1  4983e808        sub r8, 8
0x180002ae5  48836ea80f      sub qword ptr [rsi - 0x58], 0xf
0x180002aea  4d31d2          xor r10, r10
0x180002aed  4d31db          xor r11, r11
0x180002af0  4d31e4          xor r12, r12
0x180002af3  4d31ed          xor r13, r13
0x180002af6  4d31f6          xor r14, r14
0x180002af9  4d31ff          xor r15, r15
0x180002afc  c5fa7e4690      vmovq xmm0, qword ptr [rsi - 0x70]
0x180002b01  c5fa7e4e98      vmovq xmm1, qword ptr [rsi - 0x68]
0x180002b06  b90f000000      mov ecx, 0xf
0x180002b0b  c4e1f96ed1      vmovq xmm2, rcx
0x180002b10  c5e1efdb        vpxor xmm3, xmm3, xmm3
0x180002b14  c5d9efe4        vpxor xmm4, xmm4, xmm4
0x180002b18  90              nop 
0x180002b19  90              nop 
0x180002b1a  90              nop 
0x180002b1b  90              nop 
0x180002b1c  90              nop 
0x180002b1d  90              nop 
0x180002b1e  90              nop 
```

---

## `0x1800d4ce0` (1364B, 324 insns)
- Direct calls: 16  Indirect: 0  Callers: 1

```asm
0x1800d4ce0  363636363636364c89442418  mov qword ptr ss:[rsp + 0x18], r8
0x1800d4cec  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1800d4cf1  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800d4cf6  53              push rbx
0x1800d4cf7  55              push rbp
0x1800d4cf8  56              push rsi
0x1800d4cf9  57              push rdi
0x1800d4cfa  4154            push r12
0x1800d4cfc  4155            push r13
0x1800d4cfe  4156            push r14
0x1800d4d00  4157            push r15
0x1800d4d02  4881ec88000000  sub rsp, 0x88
0x1800d4d09  4c8bb42408010000  mov r14, qword ptr [rsp + 0x108]
0x1800d4d11  488bda          mov rbx, rdx
0x1800d4d14  4c8bd1          mov r10, rcx
0x1800d4d17  4963d1          movsxd rdx, r9d
0x1800d4d1a  488b8c2400010000  mov rcx, qword ptr [rsp + 0x100]
0x1800d4d22  4903d0          add rdx, r8
0x1800d4d25  4c03f1          add r14, rcx
0x1800d4d28  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x1800d4d2d  4c89742470      mov qword ptr [rsp + 0x70], r14
0x1800d4d32  488be9          mov rbp, rcx
0x1800d4d35  4889542468      mov qword ptr [rsp + 0x68], rdx
0x1800d4d3a  4d8bfa          mov r15, r10
0x1800d4d3d  498bf8          mov rdi, r8
0x1800d4d40  4c3bd3          cmp r10, rbx
0x1800d4d43  0f83f4000000    jae 0x1800d4e3d
0x1800d4d49  8b8c2410010000  mov ecx, dword ptr [rsp + 0x110]
0x1800d4d50  3e3e3e3e3e3e3e3e3e3eb800000200  mov eax, 0x20000
0x1800d4d5f  488bf3          mov rsi, rbx
0x1800d4d62  492bf7          sub rsi, r15
0x1800d4d65  4d8bef          mov r13, r15
0x1800d4d68  483bf0          cmp rsi, rax
0x1800d4d6b  480f4ff0        cmovg rsi, rax
0x1800d4d6f  4d2bea          sub r13, r10
0x1800d4d72  4c03ac24f8000000  add r13, qword ptr [rsp + 0xf8]
0x1800d4d7a  488bc2          mov rax, rdx
0x1800d4d7d  482bc7          sub rax, rdi
0x1800d4d80  4883f804        cmp rax, 4
0x1800d4d84  0f8ca0040000    jl 0x1800d522a
0x1800d4d8a  3e3e3e3e3e3e3e3e3e3e3e3e8b1f  mov ebx, dword ptr ds:[rdi]
0x1800d4d98  0fcb            bswap ebx
0x1800d4d9a  8bdb            mov ebx, ebx
0x1800d4d9c  48c1eb08        shr rbx, 8
0x1800d4da0  4881fb00008000  cmp rbx, 0x800000
0x1800d4da7  0f82a6010000    jb 0x1800d4f53
0x1800d4dad  488beb          mov rbp, rbx
0x1800d4db0  4883c703        add rdi, 3
0x1800d4db4  48c1fd13        sar rbp, 0x13
0x1800d4db8  488bc2          mov rax, rdx
```

---

## `0x180001fa0` (1357B, 377 insns)
- Direct calls: 0  Indirect: 0  Callers: 1

```asm
0x180001fa0  53              push rbx
0x180001fa1  55              push rbp
0x180001fa2  56              push rsi
0x180001fa3  57              push rdi
0x180001fa4  4154            push r12
0x180001fa6  4155            push r13
0x180001fa8  4156            push r14
0x180001faa  4157            push r15
0x180001fac  4889ce          mov rsi, rcx
0x180001faf  4883c670        add rsi, 0x70
0x180001fb3  488b46a8        mov rax, qword ptr [rsi - 0x58]
0x180001fb7  482b4698        sub rax, qword ptr [rsi - 0x68]
0x180001fbb  4883f80f        cmp rax, 0xf
0x180001fbf  0f8212050000    jb 0x1800024d7
0x180001fc5  488b46c0        mov rax, qword ptr [rsi - 0x40]
0x180001fc9  488b5ec8        mov rbx, qword ptr [rsi - 0x38]
0x180001fcd  488b56d0        mov rdx, qword ptr [rsi - 0x30]
0x180001fd1  4889d9          mov rcx, rbx
0x180001fd4  4829d1          sub rcx, rdx
0x180001fd7  4883f908        cmp rcx, 8
0x180001fdb  0f82f6040000    jb 0x1800024d7
0x180001fe1  4883eb08        sub rbx, 8
0x180001fe5  488b6ed8        mov rbp, qword ptr [rsi - 0x28]
0x180001fe9  4c8b46e0        mov r8, qword ptr [rsi - 0x20]
0x180001fed  4c8b4ee8        mov r9, qword ptr [rsi - 0x18]
0x180001ff1  4c89c1          mov rcx, r8
0x180001ff4  4c29c9          sub rcx, r9
0x180001ff7  4883f908        cmp rcx, 8
0x180001ffb  0f82d6040000    jb 0x1800024d7
0x180002001  4983e808        sub r8, 8
0x180002005  48836ea80e      sub qword ptr [rsi - 0x58], 0xe
0x18000200a  4d31d2          xor r10, r10
0x18000200d  4d31db          xor r11, r11
0x180002010  4d31e4          xor r12, r12
0x180002013  4d31ed          xor r13, r13
0x180002016  4d31f6          xor r14, r14
0x180002019  4d31ff          xor r15, r15
0x18000201c  f30f7e4690      movq xmm0, qword ptr [rsi - 0x70]
0x180002021  f30f7e4e98      movq xmm1, qword ptr [rsi - 0x68]
0x180002026  b90f000000      mov ecx, 0xf
0x18000202b  66480f6ed1      movq xmm2, rcx
0x180002030  f30f7e5ec0      movq xmm3, qword ptr [rsi - 0x40]
0x180002035  0f1f840000000000  nop dword ptr [rax + rax]
0x18000203d  0f1f00          nop dword ptr [rax]
0x180002040  4839d0          cmp rax, rdx
0x180002043  0f8779030000    ja 0x1800023c2
0x180002049  4839da          cmp rdx, rbx
0x18000204c  0f8770030000    ja 0x1800023c2
0x180002052  48bf0000000000000080  movabs rdi, 0x8000000000000000
0x18000205c  660fd4c2        paddq xmm0, xmm2
```

---

## `0x1800e5b00` (1240B, 326 insns)
- Direct calls: 4  Indirect: 0  Callers: 1

```asm
0x1800e5b00  3e3e3e3e3e4053  push rbx
0x1800e5b07  55              push rbp
0x1800e5b08  56              push rsi
0x1800e5b09  57              push rdi
0x1800e5b0a  4154            push r12
0x1800e5b0c  4155            push r13
0x1800e5b0e  4156            push r14
0x1800e5b10  4157            push r15
0x1800e5b12  4883ec68        sub rsp, 0x68
0x1800e5b16  8b4128          mov eax, dword ptr [rcx + 0x28]
0x1800e5b19  4533db          xor r11d, r11d
0x1800e5b1c  4c8b7918        mov r15, qword ptr [rcx + 0x18]
0x1800e5b20  4c8b4120        mov r8, qword ptr [rcx + 0x20]
0x1800e5b24  8b7930          mov edi, dword ptr [rcx + 0x30]
0x1800e5b27  8b7134          mov esi, dword ptr [rcx + 0x34]
0x1800e5b2a  898424c0000000  mov dword ptr [rsp + 0xc0], eax
0x1800e5b31  8b412c          mov eax, dword ptr [rcx + 0x2c]
0x1800e5b34  898424c8000000  mov dword ptr [rsp + 0xc8], eax
0x1800e5b3b  4c895c2428      mov qword ptr [rsp + 0x28], r11
0x1800e5b40  4d3bc7          cmp r8, r15
0x1800e5b43  0f826e040000    jb 0x1800e5fb7
0x1800e5b49  3e488b5908      mov rbx, qword ptr ds:[rcx + 8]
0x1800e5b4e  4c8b6110        mov r12, qword ptr [rcx + 0x10]
0x1800e5b52  4c8b09          mov r9, qword ptr [rcx]
0x1800e5b55  448b6938        mov r13d, dword ptr [rcx + 0x38]
0x1800e5b59  8b5140          mov edx, dword ptr [rcx + 0x40]
0x1800e5b5c  448b5148        mov r10d, dword ptr [rcx + 0x48]
0x1800e5b60  8b693c          mov ebp, dword ptr [rcx + 0x3c]
0x1800e5b63  448b7144        mov r14d, dword ptr [rcx + 0x44]
0x1800e5b67  44896c2420      mov dword ptr [rsp + 0x20], r13d
0x1800e5b6c  899424b0000000  mov dword ptr [rsp + 0xb0], edx
0x1800e5b73  44899424b8000000  mov dword ptr [rsp + 0xb8], r10d
0x1800e5b7b  4c894c2430      mov qword ptr [rsp + 0x30], r9
0x1800e5b80  493bdc          cmp rbx, r12
0x1800e5b83  0f83db030000    jae 0x1800e5f64
0x1800e5b89  0f1f8000000000  nop dword ptr [rax]
0x1800e5b90  498bc0          mov rax, r8
0x1800e5b93  492bc7          sub rax, r15
0x1800e5b96  4883f80a        cmp rax, 0xa
0x1800e5b9a  7d74            jge 0x1800e5c10
0x1800e5b9c  0f1f4000        nop dword ptr [rax]
0x1800e5ba0  4d85db          test r11, r11
0x1800e5ba3  0f850e040000    jne 0x1800e5fb7
0x1800e5ba9  8bc7            mov eax, edi
0x1800e5bab  83e707          and edi, 7
0x1800e5bae  448bee          mov r13d, esi
0x1800e5bb1  83e607          and esi, 7
0x1800e5bb4  48c1e803        shr rax, 3
0x1800e5bb8  49c1ed03        shr r13, 3
0x1800e5bbc  4c2bf8          sub r15, rax
```

---

## `0x1800cd320` (1229B, 323 insns)
- Direct calls: 3  Indirect: 0  Callers: 1

```asm
0x1800cd320  48895c2408      mov qword ptr [rsp + 8], rbx
0x1800cd325  4889742410      mov qword ptr [rsp + 0x10], rsi
0x1800cd32a  48897c2418      mov qword ptr [rsp + 0x18], rdi
0x1800cd32f  4c894c2420      mov qword ptr [rsp + 0x20], r9
0x1800cd334  55              push rbp
0x1800cd335  4154            push r12
0x1800cd337  4155            push r13
0x1800cd339  4156            push r14
0x1800cd33b  4157            push r15
0x1800cd33d  4881ece0000000  sub rsp, 0xe0
0x1800cd344  488d6c2460      lea rbp, [rsp + 0x60]
0x1800cd349  4883e5c0        and rbp, 0xffffffffffffffc0
0x1800cd34d  4c8b6118        mov r12, qword ptr [rcx + 0x18]
0x1800cd351  488bc2          mov rax, rdx
0x1800cd354  488b5120        mov rdx, qword ptr [rcx + 0x20]
0x1800cd358  4d8bd1          mov r10, r9
0x1800cd35b  488b99c0010000  mov rbx, qword ptr [rcx + 0x1c0]
0x1800cd362  4d8be8          mov r13, r8
0x1800cd365  4c8bb9c8010000  mov r15, qword ptr [rcx + 0x1c8]
0x1800cd36c  4c8b7128        mov r14, qword ptr [rcx + 0x28]
0x1800cd370  4c8b4938        mov r9, qword ptr [rcx + 0x38]
0x1800cd374  498d1494        lea rdx, [r12 + rdx*4]
0x1800cd378  660f6f0520ce0100  movdqa xmm0, xmmword ptr [rip + 0x1ce20]
0x1800cd380  48895510        mov qword ptr [rbp + 0x10], rdx
0x1800cd384  498d341f        lea rsi, [r15 + rbx]
0x1800cd388  488b5130        mov rdx, qword ptr [rcx + 0x30]
0x1800cd38c  498bca          mov rcx, r10
0x1800cd38f  492bc8          sub rcx, r8
0x1800cd392  48897500        mov qword ptr [rbp], rsi
0x1800cd396  660f7f4560      movdqa xmmword ptr [rbp + 0x60], xmm0
0x1800cd39b  c74570f8ffffff  mov dword ptr [rbp + 0x70], 0xfffffff8
0x1800cd3a2  c74574f8ffffff  mov dword ptr [rbp + 0x74], 0xfffffff8
0x1800cd3a9  498d3c96        lea rdi, [r14 + rdx*4]
0x1800cd3ad  c74578f8ffffff  mov dword ptr [rbp + 0x78], 0xfffffff8
0x1800cd3b4  4883f910        cmp rcx, 0x10
0x1800cd3b8  7c04            jl 0x1800cd3be
0x1800cd3ba  4d8d6af0        lea r13, [r10 - 0x10]
0x1800cd3be  3e3e3e498d4af8  lea rcx, ds:[r10 - 8]
0x1800cd3c5  498bd5          mov rdx, r13
0x1800cd3c8  482bd0          sub rdx, rax
0x1800cd3cb  48894d08        mov qword ptr [rbp + 8], rcx
0x1800cd3cf  48c1fa06        sar rdx, 6
0x1800cd3d3  4d8bd7          mov r10, r15
0x1800cd3d6  493bd7          cmp rdx, r15
0x1800cd3d9  4c0f4ed2        cmovle r10, rdx
0x1800cd3dd  4c03d3          add r10, rbx
0x1800cd3e0  493bda          cmp rbx, r10
0x1800cd3e3  0f83ef010000    jae 0x1800cd5d8
0x1800cd3e9  0f1f8000000000  nop dword ptr [rax]
0x1800cd3f0  440fb603        movzx r8d, byte ptr [rbx]
```

---

## `0x1800e0c00` (1141B, 280 insns)
- Direct calls: 1  Indirect: 0  Callers: 1

```asm
0x1800e0c00  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x1800e0c05  48896c2418      mov qword ptr [rsp + 0x18], rbp
0x1800e0c0a  4889742420      mov qword ptr [rsp + 0x20], rsi
0x1800e0c0f  57              push rdi
0x1800e0c10  4154            push r12
0x1800e0c12  4155            push r13
0x1800e0c14  4156            push r14
0x1800e0c16  4157            push r15
0x1800e0c18  4883ec20        sub rsp, 0x20
0x1800e0c1c  4c8b5108        mov r10, qword ptr [rcx + 8]
0x1800e0c20  4c8be9          mov r13, rcx
0x1800e0c23  488b19          mov rbx, qword ptr [rcx]
0x1800e0c26  498bc2          mov rax, r10
0x1800e0c29  482bc3          sub rax, rbx
0x1800e0c2c  4883f808        cmp rax, 8
0x1800e0c30  0f8c16040000    jl 0x1800e104c
0x1800e0c36  4c8b7920        mov r15, qword ptr [rcx + 0x20]
0x1800e0c3a  4c8b6118        mov r12, qword ptr [rcx + 0x18]
0x1800e0c3e  498bc7          mov rax, r15
0x1800e0c41  492bc4          sub rax, r12
0x1800e0c44  4883f808        cmp rax, 8
0x1800e0c48  0f8cfe030000    jl 0x1800e104c
0x1800e0c4e  488b7110        mov rsi, qword ptr [rcx + 0x10]
0x1800e0c52  4983ea07        sub r10, 7
0x1800e0c56  448b5928        mov r11d, dword ptr [rcx + 0x28]
0x1800e0c5a  4983c7f8        add r15, -8
0x1800e0c5e  8b412c          mov eax, dword ptr [rcx + 0x2c]
0x1800e0c61  4c89542450      mov qword ptr [rsp + 0x50], r10
0x1800e0c66  493bda          cmp rbx, r10
0x1800e0c69  0f83a7030000    jae 0x1800e1016
0x1800e0c6f  49b88080808080800000  movabs r8, 0x808080808080
0x1800e0c79  488d1580f3f1ff  lea rdx, [rip - 0xe0c80]
0x1800e0c80  49b9fdfdfdfdfdfdffff  movabs r9, 0xfffffdfdfdfdfdfd
0x1800e0c8a  660f1f440000    nop word ptr [rax + rax]
0x1800e0c90  418bcb          mov ecx, r11d
0x1800e0c93  4183e307        and r11d, 7
0x1800e0c97  48c1e903        shr rcx, 3
0x1800e0c9b  4c03e1          add r12, rcx
0x1800e0c9e  8bc8            mov ecx, eax
0x1800e0ca0  48c1e903        shr rcx, 3
0x1800e0ca4  83e007          and eax, 7
0x1800e0ca7  4c2bf9          sub r15, rcx
0x1800e0caa  4d3be7          cmp r12, r15
0x1800e0cad  0f8763030000    ja 0x1800e1016
0x1800e0cb3  4c8b33          mov r14, qword ptr [rbx]
0x1800e0cb6  48b9efefefefefefffff  movabs rcx, 0xffffefefefefefef
0x1800e0cc0  498b3c24        mov rdi, qword ptr [r12]
0x1800e0cc4  492bce          sub rcx, r14
0x1800e0cc7  498b2f          mov rbp, qword ptr [r15]
0x1800e0cca  4923ce          and rcx, r14
```

---

## `0x1800e12c0` (1135B, 285 insns)
- Direct calls: 1  Indirect: 0  Callers: 1

```asm
0x1800e12c0  48895c2410      mov qword ptr [rsp + 0x10], rbx
0x1800e12c5  48896c2418      mov qword ptr [rsp + 0x18], rbp
0x1800e12ca  4889742420      mov qword ptr [rsp + 0x20], rsi
0x1800e12cf  57              push rdi
0x1800e12d0  4154            push r12
0x1800e12d2  4155            push r13
0x1800e12d4  4156            push r14
0x1800e12d6  4157            push r15
0x1800e12d8  4883ec20        sub rsp, 0x20
0x1800e12dc  4c8b31          mov r14, qword ptr [rcx]
0x1800e12df  4c8be1          mov r12, rcx
0x1800e12e2  488b4908        mov rcx, qword ptr [rcx + 8]
0x1800e12e6  488bc1          mov rax, rcx
0x1800e12e9  492bc6          sub rax, r14
0x1800e12ec  4883f808        cmp rax, 8
0x1800e12f0  0f8c10040000    jl 0x1800e1706
0x1800e12f6  498b742420      mov rsi, qword ptr [r12 + 0x20]
0x1800e12fb  4d8b7c2418      mov r15, qword ptr [r12 + 0x18]
0x1800e1300  488bc6          mov rax, rsi
0x1800e1303  492bc7          sub rax, r15
0x1800e1306  4883f808        cmp rax, 8
0x1800e130a  0f8cf6030000    jl 0x1800e1706
0x1800e1310  498b5c2410      mov rbx, qword ptr [r12 + 0x10]
0x1800e1315  4883e907        sub rcx, 7
0x1800e1319  458b542428      mov r10d, dword ptr [r12 + 0x28]
0x1800e131e  4883c6f8        add rsi, -8
0x1800e1322  418b44242c      mov eax, dword ptr [r12 + 0x2c]
0x1800e1327  48894c2450      mov qword ptr [rsp + 0x50], rcx
0x1800e132c  4c3bf1          cmp r14, rcx
0x1800e132f  0f8396030000    jae 0x1800e16cb
0x1800e1335  48ba8080808080800000  movabs rdx, 0x808080808080
0x1800e133f  4c8d2dbaecf1ff  lea r13, [rip - 0xe1346]
0x1800e1346  49b9979797979797ffff  movabs r9, 0xffff979797979797
0x1800e1350  49b8d7d7d7d7d7d7ffff  movabs r8, 0xffffd7d7d7d7d7d7
0x1800e135a  660f1f440000    nop word ptr [rax + rax]
0x1800e1360  3e3e3e3e3e3e418bca  mov ecx, r10d
0x1800e1369  4183e207        and r10d, 7
0x1800e136d  48c1e903        shr rcx, 3
0x1800e1371  4c03f9          add r15, rcx
0x1800e1374  8bc8            mov ecx, eax
0x1800e1376  48c1e903        shr rcx, 3
0x1800e137a  83e007          and eax, 7
0x1800e137d  482bf1          sub rsi, rcx
0x1800e1380  4c3bfe          cmp r15, rsi
0x1800e1383  0f8742030000    ja 0x1800e16cb
0x1800e1389  3e3e4d8b1e      mov r11, qword ptr ds:[r14]
0x1800e138e  498bc9          mov rcx, r9
0x1800e1391  498b3f          mov rdi, qword ptr [r15]
0x1800e1394  492bcb          sub rcx, r11
0x1800e1397  488b2e          mov rbp, qword ptr [rsi]
```

---

## `0x1800e43c0` (1116B, 300 insns)
- Direct calls: 3  Indirect: 0  Callers: 1

```asm
0x1800e43c0  4488442418      mov byte ptr [rsp + 0x18], r8b
0x1800e43c5  4889542410      mov qword ptr [rsp + 0x10], rdx
0x1800e43ca  48894c2408      mov qword ptr [rsp + 8], rcx
0x1800e43cf  53              push rbx
0x1800e43d0  55              push rbp
0x1800e43d1  56              push rsi
0x1800e43d2  57              push rdi
0x1800e43d3  4154            push r12
0x1800e43d5  4155            push r13
0x1800e43d7  4156            push r14
0x1800e43d9  4157            push r15
0x1800e43db  4883ec38        sub rsp, 0x38
0x1800e43df  4c8b7130        mov r14, qword ptr [rcx + 0x30]
0x1800e43e3  488d4178        lea rax, [rcx + 0x78]
0x1800e43e7  4c8b5940        mov r11, qword ptr [rcx + 0x40]
0x1800e43eb  4c8bc2          mov r8, rdx
0x1800e43ee  4c8b7938        mov r15, qword ptr [rcx + 0x38]
0x1800e43f2  4c8bc9          mov r9, rcx
0x1800e43f5  8b6960          mov ebp, dword ptr [rcx + 0x60]
0x1800e43f8  8b7178          mov esi, dword ptr [rcx + 0x78]
0x1800e43fb  448b6964        mov r13d, dword ptr [rcx + 0x64]
0x1800e43ff  8b797c          mov edi, dword ptr [rcx + 0x7c]
0x1800e4402  448b6168        mov r12d, dword ptr [rcx + 0x68]
0x1800e4406  8b9980000000    mov ebx, dword ptr [rcx + 0x80]
0x1800e440c  4889442428      mov qword ptr [rsp + 0x28], rax
0x1800e4411  4d3bf3          cmp r14, r11
0x1800e4414  0f87ef030000    ja 0x1800e4809
0x1800e441a  660f1f440000    nop word ptr [rax + rax]
0x1800e4420  498b5110        mov rdx, qword ptr [r9 + 0x10]
0x1800e4424  498bcf          mov rcx, r15
0x1800e4427  498b01          mov rax, qword ptr [r9]
0x1800e442a  492bcb          sub rcx, r11
0x1800e442d  4889542420      mov qword ptr [rsp + 0x20], rdx
0x1800e4432  4c8bd2          mov r10, rdx
0x1800e4435  4883f904        cmp rcx, 4
0x1800e4439  0f8cb0010000    jl 0x1800e45ef
0x1800e443f  488bca          mov rcx, rdx
0x1800e4442  482bc8          sub rcx, rax
0x1800e4445  4883f906        cmp rcx, 6
0x1800e4449  0f8ca0010000    jl 0x1800e45ef
0x1800e444f  3e4883ea05      sub rdx, 5
0x1800e4454  4983ef04        sub r15, 4
0x1800e4458  4889942498000000  mov qword ptr [rsp + 0x98], rdx
0x1800e4460  483bc2          cmp rax, rdx
0x1800e4463  0f835e010000    jae 0x1800e45c7
0x1800e4469  0f1f8000000000  nop dword ptr [rax]
0x1800e4470  4d3bf3          cmp r14, r11
0x1800e4473  0f8741010000    ja 0x1800e45ba
0x1800e4479  0f1f8000000000  nop dword ptr [rax]
0x1800e4480  4d3bdf          cmp r11, r15
```

---

