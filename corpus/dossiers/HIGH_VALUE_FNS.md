# High-value function deep disasm

IOCTL handlers + hot helpers + top orchestrators — everything that answers "what happens when this is called".

---

## driver `0x57826` — SESSION_AUTH IOCTL handler

(VA not in sections)

---

## driver `0xca5e3` — READ_MEM IOCTL handler

(VA not in sections)

---

## driver `0xc7b00` — IOCTL 0x22E007 handler

(VA not in sections)

---

## driver `0xcb002` — IOCTL 0x22E017 handler

(VA not in sections)

---

## driver `0xcb4d1` — IOCTL 0x22E01B handler

(VA not in sections)

---

## driver `0xcb777` — IOCTL 0x22E01F handler

(VA not in sections)

---

## driver `0xcc46f` — IOCTL 0x22E023 handler

(VA not in sections)

---

## driver `0xcc869` — IOCTL 0x22E047 handler

(VA not in sections)

---

## driver `0xcd3ac` — IOCTL 0x22E04F handler

(VA not in sections)

---

## driver `0xcd63a` — IOCTL 0x22E053 handler

(VA not in sections)

---

## driver `0xcd9de` — IOCTL 0x22E05B handler

(VA not in sections)

---

## driver `0xcde6e` — IOCTL 0x22E063 handler

(VA not in sections)

---

## driver `0xce26d` — IOCTL 0x22E067 handler (SELF_CHECK)

(VA not in sections)

---

## driver `0xce545` — IOCTL 0x22E06B handler

(VA not in sections)

---

## adll `0x1800c8129` — Hot helper #1 — called 116x from 0x18008f1b6

```asm
0x1800c8129  e928a11502          jmp 0x182222256
0x1800c812e  0000                add byte ptr [rax], al
0x1800c8130  0000                add byte ptr [rax], al
0x1800c8132  0000                add byte ptr [rax], al
0x1800c8134  0000                add byte ptr [rax], al
0x1800c8136  0000                add byte ptr [rax], al
0x1800c8138  0000                add byte ptr [rax], al
0x1800c813a  0000                add byte ptr [rax], al
0x1800c813c  0000                add byte ptr [rax], al
0x1800c813e  0000                add byte ptr [rax], al
0x1800c8140  0000                add byte ptr [rax], al
0x1800c8142  0000                add byte ptr [rax], al
0x1800c8144  0000                add byte ptr [rax], al
0x1800c8146  0000                add byte ptr [rax], al
0x1800c8148  0000                add byte ptr [rax], al
0x1800c814a  0000                add byte ptr [rax], al
0x1800c814c  0000                add byte ptr [rax], al
0x1800c814e  0000                add byte ptr [rax], al
0x1800c8150  0000                add byte ptr [rax], al
0x1800c8152  0000                add byte ptr [rax], al
0x1800c8154  00e9                add cl, ch
0x1800c8156  5b                  pop rbx
0x1800c8157  91                  xchg ecx, eax
0x1800c8158  1502000000          adc eax, 2
0x1800c815d  0000                add byte ptr [rax], al
0x1800c815f  0000                add byte ptr [rax], al
0x1800c8161  0000                add byte ptr [rax], al
0x1800c8163  0000                add byte ptr [rax], al
0x1800c8165  0000                add byte ptr [rax], al
0x1800c8167  0000                add byte ptr [rax], al
0x1800c8169  0000                add byte ptr [rax], al
0x1800c816b  0000                add byte ptr [rax], al
0x1800c816d  0000                add byte ptr [rax], al
0x1800c816f  0000                add byte ptr [rax], al
0x1800c8171  0000                add byte ptr [rax], al
0x1800c8173  0000                add byte ptr [rax], al
0x1800c8175  0000                add byte ptr [rax], al
0x1800c8177  0000                add byte ptr [rax], al
0x1800c8179  0000                add byte ptr [rax], al
0x1800c817b  0000                add byte ptr [rax], al
0x1800c817d  0000                add byte ptr [rax], al
0x1800c817f  0000                add byte ptr [rax], al
0x1800c8181  e9b8461502          jmp 0x18221c83e
0x1800c8186  0000                add byte ptr [rax], al
0x1800c8188  0000                add byte ptr [rax], al
0x1800c818a  0000                add byte ptr [rax], al
0x1800c818c  0000                add byte ptr [rax], al
0x1800c818e  0000                add byte ptr [rax], al
0x1800c8190  0000                add byte ptr [rax], al
0x1800c8192  0000                add byte ptr [rax], al
0x1800c8194  0000                add byte ptr [rax], al
0x1800c8196  0000                add byte ptr [rax], al
0x1800c8198  0000                add byte ptr [rax], al
0x1800c819a  0000                add byte ptr [rax], al
0x1800c819c  0000                add byte ptr [rax], al
0x1800c819e  0000                add byte ptr [rax], al
0x1800c81a0  0000                add byte ptr [rax], al
0x1800c81a2  0000                add byte ptr [rax], al
0x1800c81a4  0000                add byte ptr [rax], al
0x1800c81a6  0000                add byte ptr [rax], al
0x1800c81a8  0000                add byte ptr [rax], al
0x1800c81aa  0000                add byte ptr [rax], al
0x1800c81ac  00e9                add cl, ch
0x1800c81ae  8a29                mov ch, byte ptr [rcx]
0x1800c81b0  1502498b04          adc eax, 0x48b4902
0x1800c81b5  2448                and al, 0x48
0x1800c81b7  b936134568          mov ecx, 0x68451336
0x1800c81bc  ba2a496c48          mov edx, 0x486c492a
0x1800c81c1  01c1                add ecx, eax
0x1800c81c3  49890c24            mov qword ptr [r12], rcx
0x1800c81c7  48ba661aa57689a3f14c  movabs rdx, 0x4cf1a38976a51a66
0x1800c81d1  4801c2              add rdx, rax
0x1800c81d4  4989942498010000    mov qword ptr [r12 + 0x198], rdx
0x1800c81dc  49038c2490010000    add rcx, qword ptr [r12 + 0x190]
0x1800c81e4  48b8e17a845aa378f081  movabs rax, 0x81f078a35a847ae1
0x1800c81ee  4801c8              add rax, rcx
0x1800c81f1  ffe0                jmp rax
0x1800c81f3  0000                add byte ptr [rax], al
0x1800c81f5  0000                add byte ptr [rax], al
0x1800c81f7  00e9                add cl, ch
0x1800c81f9  fa                  cli 
0x1800c81fa  331502498b44        xor edx, dword ptr [rip + 0x448b4902]
0x1800c8200  2428                and al, 0x28
0x1800c8202  498b4c2430          mov rcx, qword ptr [r12 + 0x30]
0x1800c8207  498b942440010000    mov rdx, qword ptr [r12 + 0x140]
0x1800c820f  498bb42458010000    mov rsi, qword ptr [r12 + 0x158]
0x1800c8217  bf34192202          mov edi, 0x2221934
0x1800c821c  4903bc2488010000    add rdi, qword ptr [r12 + 0x188]
0x1800c8224  488906              mov qword ptr [rsi], rax
0x1800c8227  48898a98000000      mov qword ptr [rdx + 0x98], rcx
0x1800c822e  0f57c0              xorps xmm0, xmm0
0x1800c8231  410f11442438        movups xmmword ptr [r12 + 0x38], xmm0
0x1800c8237  b80597ebfd          mov eax, 0xfdeb9705
0x1800c823c  4989842458010000    mov qword ptr [r12 + 0x158], rax
0x1800c8244  49c784248001000000000000  mov qword ptr [r12 + 0x180], 0
0x1800c8250  ffe7                jmp rdi
0x1800c8252  0000                add byte ptr [rax], al
```

---

## adll `0x18000ff68` — Hot helper #2 — called 42x

```asm
0x18000ff68  4156                push r14
0x18000ff6a  56                  push rsi
0x18000ff6b  57                  push rdi
0x18000ff6c  53                  push rbx
0x18000ff6d  4883ec28            sub rsp, 0x28
0x18000ff71  4c89cf              mov rdi, r9
0x18000ff74  4889ce              mov rsi, rcx
0x18000ff77  49c1e008            shl r8, 8
0x18000ff7b  4c09c7              or rdi, r8
0x18000ff7e  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000ff88  4989f8              mov r8, rdi
0x18000ff8b  4c0fafc0            imul r8, rax
0x18000ff8f  4d89c6              mov r14, r8
0x18000ff92  49c1ee20            shr r14, 0x20
0x18000ff96  4c89c1              mov rcx, r8
0x18000ff99  48c1e93c            shr rcx, 0x3c
0x18000ff9d  49d3ee              shr r14, cl
0x18000ffa0  4889d3              mov rbx, rdx
0x18000ffa3  4d31c6              xor r14, r8
0x18000ffa6  4c0faff0            imul r14, rax
0x18000ffaa  4931fe              xor r14, rdi
0x18000ffad  48b8b0a3637438397e69  movabs rax, 0x697e39387463a3b0
0x18000ffb7  490fafc6            imul rax, r14
0x18000ffbb  49b8206626bcfb18c866  movabs r8, 0x66c818fbbc266620
0x18000ffc5  4931c0              xor r8, rax
0x18000ffc8  4889f1              mov rcx, rsi
0x18000ffcb  31d2                xor edx, edx
0x18000ffcd  e8ce880d00          call 0x1800e88a0
0x18000ffd2  4889d9              mov rcx, rbx
0x18000ffd5  e8e6870d00          call 0x1800e87c0
0x18000ffda  48b969cce25907600577  movabs rcx, 0x7705600759e2cc69
0x18000ffe4  490fafce            imul rcx, r14
0x18000ffe8  49b9df32a29442c228a8  movabs r9, 0xa828c24294a232df
0x18000fff2  4931f9              xor r9, rdi
0x18000fff5  4931c9              xor r9, rcx
0x18000fff8  48b94bf84befa4c3ed3d  movabs rcx, 0x3dedc3a4ef4bf84b
0x180010002  490fafce            imul rcx, r14
0x180010006  4c8b15eb9c0e00      mov r10, qword ptr [rip + 0xe9ceb]
0x18001000d  4929ca              sub r10, rcx
0x180010010  4889f1              mov rcx, rsi
0x180010013  4889da              mov rdx, rbx
0x180010016  4989c0              mov r8, rax
0x180010019  41ffd2              call r10
0x18001001c  4889f0              mov rax, rsi
0x18001001f  4883c428            add rsp, 0x28
0x180010023  5b                  pop rbx
0x180010024  5f                  pop rdi
0x180010025  5e                  pop rsi
0x180010026  415e                pop r14
0x180010028  c3                  ret 
```

---

## adll `0x18000b510` — Hot helper #3 — called 37x

```asm
0x18000b510  4157                push r15
0x18000b512  4156                push r14
0x18000b514  4154                push r12
0x18000b516  56                  push rsi
0x18000b517  57                  push rdi
0x18000b518  53                  push rbx
0x18000b519  4883ec28            sub rsp, 0x28
0x18000b51d  4889d3              mov rbx, rdx
0x18000b520  4889ce              mov rsi, rcx
0x18000b523  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000b52d  4989d6              mov r14, rdx
0x18000b530  4c0faff0            imul r14, rax
0x18000b534  4c89f2              mov rdx, r14
0x18000b537  48c1ea20            shr rdx, 0x20
0x18000b53b  4c89f1              mov rcx, r14
0x18000b53e  48c1e93c            shr rcx, 0x3c
0x18000b542  48d3ea              shr rdx, cl
0x18000b545  488b3e              mov rdi, qword ptr [rsi]
0x18000b548  4885ff              test rdi, rdi
0x18000b54b  0f84f7000000        je 0x18000b648
0x18000b551  4931d6              xor r14, rdx
0x18000b554  4c0faff0            imul r14, rax
0x18000b558  4931de              xor r14, rbx
0x18000b55b  4c8b7e08            mov r15, qword ptr [rsi + 8]
0x18000b55f  4c39ff              cmp rdi, r15
0x18000b562  744b                je 0x18000b5af
0x18000b564  48b83c419ac23bc56f89  movabs rax, 0x896fc53bc29a413c
0x18000b56e  490fafc6            imul rax, r14
0x18000b572  48b941d06fa9e7a468e2  movabs rcx, 0xe268a4e7a96fd041
0x18000b57c  4831cb              xor rbx, rcx
0x18000b57f  4831c3              xor rbx, rax
0x18000b582  48b89bc862728b107343  movabs rax, 0x4373108b7262c89b
0x18000b58c  490fafc6            imul rax, r14
0x18000b590  4c8b2589e50e00      mov r12, qword ptr [rip + 0xee589]
0x18000b597  4929c4              sub r12, rax
0x18000b59a  4889f9              mov rcx, rdi
0x18000b59d  4889da              mov rdx, rbx
0x18000b5a0  41ffd4              call r12
0x18000b5a3  4883c720            add rdi, 0x20
0x18000b5a7  4c39ff              cmp rdi, r15
0x18000b5aa  75ee                jne 0x18000b59a
0x18000b5ac  488b3e              mov rdi, qword ptr [rsi]
0x18000b5af  488b5610            mov rdx, qword ptr [rsi + 0x10]
0x18000b5b3  4829fa              sub rdx, rdi
0x18000b5b6  48b84f4aaddea6c4f816  movabs rax, 0x16f8c4a6dead4a4f
0x18000b5c0  490fafc6            imul rax, r14
0x18000b5c4  48b95f2553bd68aec625  movabs rcx, 0x25c6ae68bd53255f
0x18000b5ce  4831c1              xor rcx, rax
0x18000b5d1  4839ca              cmp rdx, rcx
0x18000b5d4  7622                jbe 0x18000b5f8
0x18000b5d6  48b84f3fedaa9118afff  movabs rax, 0xffaf1891aaed3f4f
0x18000b5e0  490fafc6            imul rax, r14
0x18000b5e4  48b9870a4e6bf3af27a6  movabs rcx, 0xa627aff36b4e0a87
0x18000b5ee  4831c1              xor rcx, rax
0x18000b5f1  4801ca              add rdx, rcx
0x18000b5f4  488b7ff8            mov rdi, qword ptr [rdi - 8]
0x18000b5f8  48b828de856aa8df17a6  movabs rax, 0xa617dfa86a85de28
0x18000b602  490fafc6            imul rax, r14
0x18000b606  4c8b051be50e00      mov r8, qword ptr [rip + 0xee51b]
0x18000b60d  4929c0              sub r8, rax
0x18000b610  4889f9              mov rcx, rdi
0x18000b613  41ffd0              call r8
0x18000b616  48b80f419f7fb50c31f6  movabs rax, 0xf6310cb57f9f410f
0x18000b620  490fafc6            imul rax, r14
0x18000b624  49b8b8f2eb64b38ac1c0  movabs r8, 0xc0c18ab364ebf2b8
0x18000b62e  4931c0              xor r8, rax
0x18000b631  4889f1              mov rcx, rsi
0x18000b634  31d2                xor edx, edx
0x18000b636  4883c428            add rsp, 0x28
0x18000b63a  5b                  pop rbx
0x18000b63b  5f                  pop rdi
```

---

## adll `0x18001a8b6` — Hot helper #4 — called 31x

```asm
0x18001a8b6  4157                push r15
0x18001a8b8  4156                push r14
0x18001a8ba  4155                push r13
0x18001a8bc  4154                push r12
0x18001a8be  56                  push rsi
0x18001a8bf  57                  push rdi
0x18001a8c0  55                  push rbp
0x18001a8c1  53                  push rbx
0x18001a8c2  4883ec78            sub rsp, 0x78
0x18001a8c6  4c89c6              mov rsi, r8
0x18001a8c9  4889d0              mov rax, rdx
0x18001a8cc  4989c8              mov r8, rcx
0x18001a8cf  488bbc24f0000000    mov rdi, qword ptr [rsp + 0xf0]
0x18001a8d7  4c8bac2400010000    mov r13, qword ptr [rsp + 0x100]
0x18001a8df  4c8bb424e0000000    mov r14, qword ptr [rsp + 0xe0]
0x18001a8e7  488b9424e8000000    mov rdx, qword ptr [rsp + 0xe8]
0x18001a8ef  48c1e606            shl rsi, 6
0x18001a8f3  4c09ce              or rsi, r9
0x18001a8f6  49b9eb113113bb49d094  movabs r9, 0x94d049bb133111eb
0x18001a900  4989f2              mov r10, rsi
0x18001a903  4d0fafd1            imul r10, r9
0x18001a907  4c89d5              mov rbp, r10
0x18001a90a  48c1ed20            shr rbp, 0x20
0x18001a90e  4c89d1              mov rcx, r10
0x18001a911  48c1e93c            shr rcx, 0x3c
0x18001a915  48d3ed              shr rbp, cl
0x18001a918  4c31d5              xor rbp, r10
0x18001a91b  490fafe9            imul rbp, r9
0x18001a91f  48c1e238            shl rdx, 0x38
0x18001a923  480b9424f8000000    or rdx, qword ptr [rsp + 0xf8]
0x18001a92b  4831f5              xor rbp, rsi
0x18001a92e  49c1e63a            shl r14, 0x3a
0x18001a932  4d09c6              or r14, r8
0x18001a935  48b930f1d9e68e125a45  movabs rcx, 0x455a128ee6d9f130
0x18001a93f  480fafcd            imul rcx, rbp
0x18001a943  49b96201dd6165d8775f  movabs r9, 0x5f77d86561dd0162
0x18001a94d  4931f1              xor r9, rsi
0x18001a950  4931c9              xor r9, rcx
0x18001a953  48b9f3704dcaa9a4760d  movabs rcx, 0xd76a4a9ca4d70f3
0x18001a95d  480fafcd            imul rcx, rbp
0x18001a961  4c8b15c8f60d00      mov r10, qword ptr [rip + 0xdf6c8]
0x18001a968  4929ca              sub r10, rcx
0x18001a96b  4c896c2428          mov qword ptr [rsp + 0x28], r13
0x18001a970  4c89742420          mov qword ptr [rsp + 0x20], r14
0x18001a975  4c8d7c2458          lea r15, [rsp + 0x58]
0x18001a97a  4889c1              mov rcx, rax
0x18001a97d  4d89f8              mov r8, r15
0x18001a980  41ffd2              call r10
0x18001a983  48b8e78a56c10669b86a  movabs rax, 0x6ab86906c1568ae7
0x18001a98d  480fafc5            imul rax, rbp
0x18001a991  49bce84d30a7110edef5  movabs r12, 0xf5de0e11a7304de8
0x18001a99b  4931c4              xor r12, rax
0x18001a99e  488d5c2438          lea rbx, [rsp + 0x38]
0x18001a9a3  4889d9              mov rcx, rbx
0x18001a9a6  31d2                xor edx, edx
0x18001a9a8  4d89e0              mov r8, r12
0x18001a9ab  e8f0de0c00          call 0x1800e88a0
0x18001a9b0  4c89e9              mov rcx, r13
0x18001a9b3  e808de0c00          call 0x1800e87c0
0x18001a9b8  48b95e1880c2ac3ff855  movabs rcx, 0x55f83facc280185e
0x18001a9c2  480fafcd            imul rcx, rbp
0x18001a9c6  49b936b90337265ee245  movabs r9, 0x45e25e263703b936
0x18001a9d0  4931f1              xor r9, rsi
0x18001a9d3  4931c9              xor r9, rcx
0x18001a9d6  48b96ae3cd5182dd4892  movabs rcx, 0x9248dd8251cde36a
```

---

## adll `0x18007e72c` — Hot helper #5 — called 24x

```asm
0x18007e72c  4157                push r15
0x18007e72e  4156                push r14
0x18007e730  4155                push r13
0x18007e732  4154                push r12
0x18007e734  56                  push rsi
0x18007e735  57                  push rdi
0x18007e736  55                  push rbp
0x18007e737  53                  push rbx
0x18007e738  4883ec28            sub rsp, 0x28
0x18007e73c  4889d6              mov rsi, rdx
0x18007e73f  4889cf              mov rdi, rcx
0x18007e742  48baeb113113bb49d094  movabs rdx, 0x94d049bb133111eb
0x18007e74c  4d89c1              mov r9, r8
0x18007e74f  4c0fafca            imul r9, rdx
0x18007e753  4d89cf              mov r15, r9
0x18007e756  49c1ef20            shr r15, 0x20
0x18007e75a  4c89c9              mov rcx, r9
0x18007e75d  48c1e93c            shr rcx, 0x3c
0x18007e761  4c89f8              mov rax, r15
0x18007e764  48d3e8              shr rax, cl
0x18007e767  4839fe              cmp rsi, rdi
0x18007e76a  0f84dc000000        je 0x18007e84c
0x18007e770  4c31c8              xor rax, r9
0x18007e773  480fafc2            imul rax, rdx
0x18007e777  4c31c0              xor rax, r8
0x18007e77a  49d3ef              shr r15, cl
0x18007e77d  4d31cf              xor r15, r9
0x18007e780  4c0faffa            imul r15, rdx
0x18007e784  4d31c7              xor r15, r8
0x18007e787  48b9cc07978b8cd1edc2  movabs rcx, 0xc2edd18c8b9707cc
0x18007e791  490fafcf            imul rcx, r15
0x18007e795  48bb36b709208d5206c6  movabs rbx, 0xc606528d2009b736
0x18007e79f  4c31c3              xor rbx, r8
0x18007e7a2  4831cb              xor rbx, rcx
0x18007e7a5  49bdd99c7a0f60ca4ece  movabs r13, 0xce4eca600f7a9cd9
0x18007e7af  4c0fafe8            imul r13, rax
0x18007e7b3  488b05c6d00700      mov rax, qword ptr [rip + 0x7d0c6]
0x18007e7ba  4c29e8              sub rax, r13
0x18007e7bd  4889f1              mov rcx, rsi
0x18007e7c0  4889da              mov rdx, rbx
0x18007e7c3  ffd0                call rax
0x18007e7c5  48b80990ffd46a266d4b  movabs rax, 0x4b6d266ad4ff9009
0x18007e7cf  490fafc7            imul rax, r15
0x18007e7d3  49beb80c96cd3154d92c  movabs r14, 0x2cd95431cd960cb8
0x18007e7dd  4931c6              xor r14, rax
0x18007e7e0  4889f1              mov rcx, rsi
0x18007e7e3  4889fa              mov rdx, rdi
0x18007e7e6  4d89f0              mov r8, r14
0x18007e7e9  e872a40600          call 0x1800e8c60
0x18007e7ee  31c0                xor eax, eax
0x18007e7f0  48894710            mov qword ptr [rdi + 0x10], rax
0x18007e7f4  31c9                xor ecx, ecx
0x18007e7f6  48b80afedfb90626fa52  movabs rax, 0x52fa2606b9dffe0a
0x18007e800  490fafc7            imul rax, r15
0x18007e804  48bd7f7ad0bfa9baa1aa  movabs rbp, 0xaaa1baa9bfd07a7f
0x18007e80e  4831c5              xor rbp, rax
0x18007e811  48896f18            mov qword ptr [rdi + 0x18], rbp
0x18007e815  880f                mov byte ptr [rdi], cl
0x18007e817  4c8d7f20            lea r15, [rdi + 0x20]
0x18007e81b  4c8d6620            lea r12, [rsi + 0x20]
0x18007e81f  488b055ad00700      mov rax, qword ptr [rip + 0x7d05a]
0x18007e826  4c29e8              sub rax, r13
0x18007e829  4c89e1              mov rcx, r12
0x18007e82c  4889da              mov rdx, rbx
0x18007e82f  ffd0                call rax
0x18007e831  4c89e1              mov rcx, r12
0x18007e834  4c89fa              mov rdx, r15
0x18007e837  4d89f0              mov r8, r14
0x18007e83a  e821a40600          call 0x1800e8c60
0x18007e83f  31c0                xor eax, eax
0x18007e841  48894730            mov qword ptr [rdi + 0x30], rax
0x18007e845  48896f38            mov qword ptr [rdi + 0x38], rbp
0x18007e849  884720              mov byte ptr [rdi + 0x20], al
0x18007e84c  4889f0              mov rax, rsi
0x18007e84f  4883c428            add rsp, 0x28
0x18007e853  5b                  pop rbx
0x18007e854  5d                  pop rbp
0x18007e855  5f                  pop rdi
0x18007e856  5e                  pop rsi
```

---

## bdll `0x1802925d0` — Hottest b.dll helper (1674x)

```asm
0x1802925d0  488bc1              mov rax, rcx
0x1802925d3  4c8bc9              mov r9, rcx
0x1802925d6  4c8d1523dad6ff      lea r10, [rip - 0x2925dd]
0x1802925dd  0fb6d2              movzx edx, dl
0x1802925e0  49bb0101010101010101  movabs r11, 0x101010101010101
0x1802925ea  4c0fafda            imul r11, rdx
0x1802925ee  66490f6ec3          movq xmm0, r11
0x1802925f3  4983f80f            cmp r8, 0xf
0x1802925f7  0f8783000000        ja 0x180292680
0x1802925fd  0f1f00              nop dword ptr [rax]
0x180292600  4903c8              add rcx, r8
0x180292603  478b8c82d0343000    mov r9d, dword ptr [r10 + r8*4 + 0x3034d0]
0x18029260b  4d03ca              add r9, r10
0x18029260e  41ffe1              jmp r9
0x180292611  4c8959f1            mov qword ptr [rcx - 0xf], r11
0x180292615  448959f9            mov dword ptr [rcx - 7], r11d
0x180292619  66448959fd          mov word ptr [rcx - 3], r11w
0x18029261e  448859ff            mov byte ptr [rcx - 1], r11b
0x180292622  c3                  ret 
```

---

## bdll `0x180291e30` — Common MSVC helper (48x + triple-binary)

```asm
0x180291e30  482bd1              sub rdx, rcx
0x180291e33  4983f808            cmp r8, 8
0x180291e37  7222                jb 0x180291e5b
0x180291e39  f6c107              test cl, 7
0x180291e3c  7414                je 0x180291e52
0x180291e3e  6690                nop 
0x180291e40  8a01                mov al, byte ptr [rcx]
0x180291e42  3a0411              cmp al, byte ptr [rcx + rdx]
0x180291e45  752c                jne 0x180291e73
0x180291e47  48ffc1              inc rcx
0x180291e4a  49ffc8              dec r8
0x180291e4d  f6c107              test cl, 7
0x180291e50  75ee                jne 0x180291e40
0x180291e52  4d8bc8              mov r9, r8
0x180291e55  49c1e903            shr r9, 3
0x180291e59  751f                jne 0x180291e7a
0x180291e5b  4d85c0              test r8, r8
0x180291e5e  740f                je 0x180291e6f
0x180291e60  8a01                mov al, byte ptr [rcx]
0x180291e62  3a0411              cmp al, byte ptr [rcx + rdx]
0x180291e65  750c                jne 0x180291e73
0x180291e67  48ffc1              inc rcx
0x180291e6a  49ffc8              dec r8
0x180291e6d  75f1                jne 0x180291e60
0x180291e6f  4833c0              xor rax, rax
0x180291e72  c3                  ret 
```

---

## bdll `0x180239c90` — b.dll helper 0x180239c90 (15x)

```asm
0x180239c90  48895c2408          mov qword ptr [rsp + 8], rbx
0x180239c95  4889742410          mov qword ptr [rsp + 0x10], rsi
0x180239c9a  57                  push rdi
0x180239c9b  4883ec30            sub rsp, 0x30
0x180239c9f  4d8bd9              mov r11, r9
0x180239ca2  410fb6d8            movzx ebx, r8b
0x180239ca6  488bfa              mov rdi, rdx
0x180239ca9  488bf1              mov rsi, rcx
0x180239cac  e80f040000          call 0x18023a0c0
0x180239cb1  4d8bcb              mov r9, r11
0x180239cb4  440fb6c3            movzx r8d, bl
0x180239cb8  488bd7              mov rdx, rdi
0x180239cbb  488bce              mov rcx, rsi
0x180239cbe  a840                test al, 0x40
0x180239cc0  741d                je 0x180239cdf
0x180239cc2  0fb6442460          movzx eax, byte ptr [rsp + 0x60]
0x180239cc7  88442460            mov byte ptr [rsp + 0x60], al
0x180239ccb  488b5c2440          mov rbx, qword ptr [rsp + 0x40]
0x180239cd0  488b742448          mov rsi, qword ptr [rsp + 0x48]
0x180239cd5  4883c430            add rsp, 0x30
0x180239cd9  5f                  pop rdi
0x180239cda  e9216e0500          jmp 0x180290b00
0x180239cdf  a804                test al, 4
0x180239ce1  741d                je 0x180239d00
0x180239ce3  0fb6442460          movzx eax, byte ptr [rsp + 0x60]
0x180239ce8  88442460            mov byte ptr [rsp + 0x60], al
0x180239cec  488b5c2440          mov rbx, qword ptr [rsp + 0x40]
0x180239cf1  488b742448          mov rsi, qword ptr [rsp + 0x48]
0x180239cf6  4883c430            add rsp, 0x30
0x180239cfa  5f                  pop rdi
0x180239cfb  e9520b0500          jmp 0x18028a852
0x180239d00  a801                test al, 1
0x180239d02  0fb6442460          movzx eax, byte ptr [rsp + 0x60]
0x180239d07  88442420            mov byte ptr [rsp + 0x20], al
0x180239d0b  7415                je 0x180239d22
0x180239d0d  e8b6df0400          call 0x180287cc8
0x180239d12  488b5c2440          mov rbx, qword ptr [rsp + 0x40]
0x180239d17  488b742448          mov rsi, qword ptr [rsp + 0x48]
0x180239d1c  4883c430            add rsp, 0x30
0x180239d20  5f                  pop rdi
0x180239d21  c3                  ret 
```

---

## driver `0x14027c200` — driver hot helper 0x14027c200 (875x)

```asm
0x14027c200  488bc1              mov rax, rcx
0x14027c203  0fb6d2              movzx edx, dl
0x14027c206  49b90101010101010101  movabs r9, 0x101010101010101
0x14027c210  490fafd1            imul rdx, r9
0x14027c214  66480f6ec2          movq xmm0, rdx
0x14027c219  0f16c0              movlhps xmm0, xmm0
0x14027c21c  4983f840            cmp r8, 0x40
0x14027c220  726e                jb 0x14027c290
0x14027c222  f60517b00a0002      test byte ptr [rip + 0xab017], 2
0x14027c229  740d                je 0x14027c238
0x14027c22b  4981f820030000      cmp r8, 0x320
0x14027c232  0f8308010000        jae 0x14027c340
0x14027c238  0f1101              movups xmmword ptr [rcx], xmm0
0x14027c23b  4c03c1              add r8, rcx
0x14027c23e  4883c110            add rcx, 0x10
0x14027c242  4883e1f0            and rcx, 0xfffffffffffffff0
0x14027c246  4c2bc1              sub r8, rcx
0x14027c249  4983f840            cmp r8, 0x40
0x14027c24d  7247                jb 0x14027c296
0x14027c24f  4a8d5401f0          lea rdx, [rcx + r8 - 0x10]
0x14027c254  4e8d4c01d0          lea r9, [rcx + r8 - 0x30]
0x14027c259  4983e1f0            and r9, 0xfffffffffffffff0
0x14027c25d  49c1e806            shr r8, 6
0x14027c261  0f2901              movaps xmmword ptr [rcx], xmm0
0x14027c264  0f294110            movaps xmmword ptr [rcx + 0x10], xmm0
0x14027c268  4883c140            add rcx, 0x40
0x14027c26c  49ffc8              dec r8
0x14027c26f  0f2941e0            movaps xmmword ptr [rcx - 0x20], xmm0
0x14027c273  0f2941f0            movaps xmmword ptr [rcx - 0x10], xmm0
0x14027c277  75e8                jne 0x14027c261
0x14027c279  410f2901            movaps xmmword ptr [r9], xmm0
0x14027c27d  410f294110          movaps xmmword ptr [r9 + 0x10], xmm0
0x14027c282  410f294120          movaps xmmword ptr [r9 + 0x20], xmm0
0x14027c287  0f1102              movups xmmword ptr [rdx], xmm0
0x14027c28a  c3                  ret 
```

---

## driver `0x14027be40` — driver hot helper 0x14027be40 (171x, triple-binary)

```asm
0x14027be40  482bd1              sub rdx, rcx
0x14027be43  4983f808            cmp r8, 8
0x14027be47  7222                jb 0x14027be6b
0x14027be49  f6c107              test cl, 7
0x14027be4c  7414                je 0x14027be62
0x14027be4e  6690                nop 
0x14027be50  8a01                mov al, byte ptr [rcx]
0x14027be52  3a0411              cmp al, byte ptr [rcx + rdx]
0x14027be55  752c                jne 0x14027be83
0x14027be57  48ffc1              inc rcx
0x14027be5a  49ffc8              dec r8
0x14027be5d  f6c107              test cl, 7
0x14027be60  75ee                jne 0x14027be50
0x14027be62  4d8bc8              mov r9, r8
0x14027be65  49c1e903            shr r9, 3
0x14027be69  751f                jne 0x14027be8a
0x14027be6b  4d85c0              test r8, r8
0x14027be6e  740f                je 0x14027be7f
0x14027be70  8a01                mov al, byte ptr [rcx]
0x14027be72  3a0411              cmp al, byte ptr [rcx + rdx]
0x14027be75  750c                jne 0x14027be83
0x14027be77  48ffc1              inc rcx
0x14027be7a  49ffc8              dec r8
0x14027be7d  75f1                jne 0x14027be70
0x14027be7f  4833c0              xor rax, rax
0x14027be82  c3                  ret 
```

---

## bdll `0x1800508bf` — b.dll top orchestrator (13808B, 88 calls)

```asm
0x1800508bf  4157                push r15
0x1800508c1  4156                push r14
0x1800508c3  4155                push r13
0x1800508c5  4154                push r12
0x1800508c7  56                  push rsi
0x1800508c8  57                  push rdi
0x1800508c9  55                  push rbp
0x1800508ca  53                  push rbx
0x1800508cb  4881ec98020000      sub rsp, 0x298
0x1800508d2  440f298c2480020000  movaps xmmword ptr [rsp + 0x280], xmm9
0x1800508db  440f29842470020000  movaps xmmword ptr [rsp + 0x270], xmm8
0x1800508e4  0f29bc2460020000    movaps xmmword ptr [rsp + 0x260], xmm7
0x1800508ec  0f29b42450020000    movaps xmmword ptr [rsp + 0x250], xmm6
0x1800508f4  4989c9              mov r9, rcx
0x1800508f7  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180050901  4989cb              mov r11, rcx
0x180050904  4c0fafd8            imul r11, rax
0x180050908  4d89da              mov r10, r11
0x18005090b  49c1ea20            shr r10, 0x20
0x18005090f  4c89d9              mov rcx, r11
0x180050912  48c1e93c            shr rcx, 0x3c
0x180050916  49d3ea              shr r10, cl
0x180050919  4d31da              xor r10, r11
0x18005091c  4c0fafd0            imul r10, rax
0x180050920  4d31ca              xor r10, r9
0x180050923  48c1e21a            shl rdx, 0x1a
0x180050927  4c09c2              or rdx, r8
0x18005092a  48b863326a28981717eb  movabs rax, 0xeb171798286a3263
0x180050934  490fafc2            imul rax, r10
0x180050938  48be647f2a54f92c731e  movabs rsi, 0x1e732cf9542a7f64
0x180050942  4831c6              xor rsi, rax
0x180050945  48b8aaeb1aa6064b9ce7  movabs rax, 0xe79c4b06a61aebaa
0x18005094f  490fafc2            imul rax, r10
0x180050953  48b96c8c40f5ac17bf61  movabs rcx, 0x61bf17acf5408c6c
0x18005095d  4831c1              xor rcx, rax
0x180050960  48894c2440          mov qword ptr [rsp + 0x40], rcx
0x180050965  48b8a4888ad625d973a0  movabs rax, 0xa073d925d68a88a4
0x18005096f  490fafc2            imul rax, r10
0x180050973  48b9d4ae4b29e509e740  movabs rcx, 0x40e709e5294baed4
0x18005097d  4c31c9              xor rcx, r9
0x180050980  4831c1              xor rcx, rax
0x180050983  89c8                mov eax, ecx
0x180050985  25ffff0700          and eax, 0x7ffff
0x18005098a  4889442470          mov qword ptr [rsp + 0x70], rax
0x18005098f  48c1e913            shr rcx, 0x13
0x180050993  48894c2448          mov qword ptr [rsp + 0x48], rcx
0x180050998  48b82ff370cf9f9ac314  movabs rax, 0x14c39a9fcf70f32f
0x1800509a2  490fafc2            imul rax, r10
0x1800509a6  48b952eb2d6d2c9eb083  movabs rcx, 0x83b09e2c6d2deb52
0x1800509b0  4c894c2438          mov qword ptr [rsp + 0x38], r9
0x1800509b5  4c31c9              xor rcx, r9
0x1800509b8  4831c1              xor rcx, rax
0x1800509bb  48894c2468          mov qword ptr [rsp + 0x68], rcx
0x1800509c0  48b82036252c6bfcde18  movabs rax, 0x18defc6b2c253620
0x1800509ca  490fafc2            imul rax, r10
0x1800509ce  48b9019a46ead595f9b4  movabs rcx, 0xb4f995d5ea469a01
0x1800509d8  4831c1              xor rcx, rax
0x1800509db  48b8c5f27169c0091852  movabs rax, 0x521809c06971f2c5
0x1800509e5  490fafc2            imul rax, r10
0x1800509e9  4889442458          mov qword ptr [rsp + 0x58], rax
0x1800509ee  48b8b8245f4e2a536119  movabs rax, 0x1961532a4e5f24b8
0x1800509f8  490fafc2            imul rax, r10
0x1800509fc  4c8b0505692a00      mov r8, qword ptr [rip + 0x2a6905]
0x180050a03  4929c0              sub r8, rax
0x180050a06  4c89442460          mov qword ptr [rsp + 0x60], r8
0x180050a0b  48b8f5692f1a187c53ef  movabs rax, 0xef537c181a2f69f5
0x180050a15  490fafc2            imul rax, r10
0x180050a19  4c8b35f0682a00      mov r14, qword ptr [rip + 0x2a68f0]
0x180050a20  4929c6              sub r14, rax
0x180050a23  48b8898078124f1c4874  movabs rax, 0x74481c4f12788089
0x180050a2d  490fafc2            imul rax, r10
0x180050a31  4c8b2d48ec2a00      mov r13, qword ptr [rip + 0x2aec48]
0x180050a38  4929c5              sub r13, rax
0x180050a3b  48b84e22a9f279704ef9  movabs rax, 0xf94e7079f2a9224e
0x180050a45  4c89542450          mov qword ptr [rsp + 0x50], r10
0x180050a4a  490fafc2            imul rax, r10
0x180050a4e  488b2d33ec2a00      mov rbp, qword ptr [rip + 0x2aec33]
0x180050a55  4829c5              sub rbp, rax
0x180050a58  488d04cd00000000    lea rax, [rcx*8]
0x180050a60  4c8d2440            lea r12, [rax + rax*2]
0x180050a64  4889942410010000    mov qword ptr [rsp + 0x110], rdx
0x180050a6c  488d421c            lea rax, [rdx + 0x1c]
0x180050a70  48898424a8000000    mov qword ptr [rsp + 0xa8], rax
0x180050a78  488dbc2460010000    lea rdi, [rsp + 0x160]
0x180050a80  4889cb              mov rbx, rcx
0x180050a83  48894c2478          mov qword ptr [rsp + 0x78], rcx
0x180050a88  4889f9              mov rcx, rdi
0x180050a8b  4889ea              mov rdx, rbp
0x180050a8e  4989f0              mov r8, rsi
0x180050a91  e89a142400          call 0x180291f30
0x180050a96  488d8c2478010000    lea rcx, [rsp + 0x178]
0x180050a9e  31d2                xor edx, edx
0x180050aa0  4c8b442440          mov r8, qword ptr [rsp + 0x40]
0x180050aa5  e8261b2400          call 0x1802925d0
0x180050aaa  4c8bbc24a8000000    mov r15, qword ptr [rsp + 0xa8]
```

---

## bdll `0x18006093e` — b.dll 2nd orchestrator (17264B, 77 calls)

```asm
0x18006093e  4157                push r15
0x180060940  4156                push r14
0x180060942  4155                push r13
0x180060944  4154                push r12
0x180060946  56                  push rsi
0x180060947  57                  push rdi
0x180060948  55                  push rbp
0x180060949  53                  push rbx
0x18006094a  4881ec18080000      sub rsp, 0x818
0x180060951  4d89c7              mov r15, r8
0x180060954  4189c9              mov r9d, ecx
0x180060957  48bf40035317bb3a19e1  movabs rdi, 0xe1193abb17530340
0x180060961  49bd01fa4f50b8829b72  movabs r13, 0x729b82b8504ffa01
0x18006096b  49be80312bf2dbd39270  movabs r14, 0x7092d3dbf22b3180
0x180060975  48bb4ffe426676635f68  movabs rbx, 0x685f63766642fe4f
0x18006097f  48bd70aeb9519c43f464  movabs rbp, 0x64f4439c51b9ae70
0x180060989  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180060993  4c0fafc0            imul r8, rax
0x180060997  4d89c4              mov r12, r8
0x18006099a  49c1ec20            shr r12, 0x20
0x18006099e  4c89c1              mov rcx, r8
0x1800609a1  48c1e93c            shr rcx, 0x3c
0x1800609a5  49d3ec              shr r12, cl
0x1800609a8  4d31c4              xor r12, r8
0x1800609ab  4c0fafe0            imul r12, rax
0x1800609af  49b828b4a7323e709802  movabs r8, 0x298703e32a7b428
0x1800609b9  4d31fc              xor r12, r15
0x1800609bc  488b02              mov rax, qword ptr [rdx]
0x1800609bf  48899424c8040000    mov qword ptr [rsp + 0x4c8], rdx
0x1800609c7  483b4208            cmp rax, qword ptr [rdx + 8]
0x1800609cb  0f8497390000        je 0x180064368
0x1800609d1  44898c2440010000    mov dword ptr [rsp + 0x140], r9d
0x1800609d9  48bd83a883f5d047ecce  movabs rbp, 0xceec47d0f583a883
0x1800609e3  48b852f6d23c55713cb6  movabs rax, 0xb63c71553cd2f652
0x1800609ed  490fafc4            imul rax, r12
0x1800609f1  48b9e2a661556f8a1feb  movabs rcx, 0xeb1f8a6f5561a6e2
0x1800609fb  4c89bc2430010000    mov qword ptr [rsp + 0x130], r15
0x180060a03  4c31f9              xor rcx, r15
0x180060a06  4831c1              xor rcx, rax
0x180060a09  4569c40a4ae409      imul r8d, r12d, 0x9e44a0a
0x180060a10  4181f010fb5159      xor r8d, 0x5951fb10
0x180060a17  48b88badd774d57fbdcc  movabs rax, 0xccbd7fd574d7ad8b
0x180060a21  490fafc4            imul rax, r12
0x180060a25  4c8b0dec6c2900      mov r9, qword ptr [rip + 0x296cec]
0x180060a2c  4929c1              sub r9, rax
0x180060a2f  488d9424f8070000    lea rdx, [rsp + 0x7f8]
0x180060a37  41ffd1              call r9
0x180060a3a  48b85d505700ac9214f4  movabs rax, 0xf41492ac0057505d
0x180060a44  490fafc4            imul rax, r12
0x180060a48  49b8002546fe34f180f7  movabs r8, 0xf780f134fe462500
0x180060a52  4931c0              xor r8, rax
0x180060a55  31db                xor ebx, ebx
0x180060a57  488db42458010000    lea rsi, [rsp + 0x158]
0x180060a5f  4889f1              mov rcx, rsi
0x180060a62  31d2                xor edx, edx
0x180060a64  4c898424d8010000    mov qword ptr [rsp + 0x1d8], r8
0x180060a6c  e85f1b2300          call 0x1802925d0
0x180060a71  48b8a7b7eef872ea1332  movabs rax, 0x3213ea72f8eeb7a7
0x180060a7b  490fafc4            imul rax, r12
0x180060a7f  488b0dc2ec2900      mov rcx, qword ptr [rip + 0x29ecc2]
0x180060a86  4829c1              sub rcx, rax
0x180060a89  48898c24f0000000    mov qword ptr [rsp + 0xf0], rcx
0x180060a91  4889b42428020000    mov qword ptr [rsp + 0x228], rsi
0x180060a99  4989ea              mov r10, rbp
0x180060a9c  4169d4f1e83d40      imul edx, r12d, 0x403de8f1
0x180060aa3  81f28997646a        xor edx, 0x6a649789
0x180060aa9  4169f4780d0e19      imul esi, r12d, 0x190e0d78
0x180060ab0  81f627c62d40        xor esi, 0x402dc627
0x180060ab6  4169ece12e7d19      imul ebp, r12d, 0x197d2ee1
0x180060abd  81f5f54c0c6f        xor ebp, 0x6f0c4cf5
0x180060ac3  4169cc8446b9c5      imul ecx, r12d, 0xc5b94684
0x180060aca  81f1fd87ecad        xor ecx, 0xadec87fd
0x180060ad0  438d04a4            lea eax, [r12 + r12*4]
0x180060ad4  418d0444            lea eax, [r12 + rax*2]
0x180060ad8  83f008              xor eax, 8
0x180060adb  4d89e7              mov r15, r12
0x180060ade  4d0faffe            imul r15, r14
0x180060ae2  4189ce              mov r14d, ecx
0x180060ae5  4d31ef              xor r15, r13
0x180060ae8  49bbe091b8d00a3bf484  movabs r11, 0x84f43b0ad0b891e0
0x180060af2  4d0fafdc            imul r11, r12
0x180060af6  4189d0              mov r8d, edx
0x180060af9  89f1                mov ecx, esi
0x180060afb  41d3e8              shr r8d, cl
0x180060afe  4131d0              xor r8d, edx
0x180060b01  4589c1              mov r9d, r8d
0x180060b04  89e9                mov ecx, ebp
0x180060b06  41d3e1              shl r9d, cl
0x180060b09  4531c1              xor r9d, r8d
0x180060b0c  4489ca              mov edx, r9d
0x180060b0f  4489f1              mov ecx, r14d
0x180060b12  d3ea                shr edx, cl
0x180060b14  4431ca              xor edx, r9d
0x180060b17  89c1                mov ecx, eax
0x180060b19  d3c2                rol edx, cl
0x180060b1b  488b8c24f0000000    mov rcx, qword ptr [rsp + 0xf0]
0x180060b23  8b0c99              mov ecx, dword ptr [rcx + rbx*4]
0x180060b26  31d1                xor ecx, edx
0x180060b28  4c8b842428020000    mov r8, qword ptr [rsp + 0x228]
```

---

## bdll `0x1800f4d14` — b.dll largest (21850B, 47 calls)

```asm
0x1800f4d14  4157                push r15
0x1800f4d16  4156                push r14
0x1800f4d18  4155                push r13
0x1800f4d1a  4154                push r12
0x1800f4d1c  56                  push rsi
0x1800f4d1d  57                  push rdi
0x1800f4d1e  55                  push rbp
0x1800f4d1f  53                  push rbx
0x1800f4d20  4881ecc8050000      sub rsp, 0x5c8
0x1800f4d27  4c898c24a8000000    mov qword ptr [rsp + 0xa8], r9
0x1800f4d2f  4c89c7              mov rdi, r8
0x1800f4d32  4989d4              mov r12, rdx
0x1800f4d35  49c1e411            shl r12, 0x11
0x1800f4d39  4909cc              or r12, rcx
0x1800f4d3c  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800f4d46  4c89e2              mov rdx, r12
0x1800f4d49  480fafd0            imul rdx, rax
0x1800f4d4d  4989d5              mov r13, rdx
0x1800f4d50  49c1ed20            shr r13, 0x20
0x1800f4d54  4889d1              mov rcx, rdx
0x1800f4d57  48c1e93c            shr rcx, 0x3c
0x1800f4d5b  49d3ed              shr r13, cl
0x1800f4d5e  4931d5              xor r13, rdx
0x1800f4d61  4c0fafe8            imul r13, rax
0x1800f4d65  4d31e5              xor r13, r12
0x1800f4d68  48b83775fd990501fc9c  movabs rax, 0x9cfc010599fd7537
0x1800f4d72  490fafc5            imul rax, r13
0x1800f4d76  48bbecdbfb5c81d5860d  movabs rbx, 0xd86d5815cfbdbec
0x1800f4d80  4831c3              xor rbx, rax
0x1800f4d83  49bfbcd6a79eeebd5151  movabs r15, 0x5151bdee9ea7d6bc
0x1800f4d8d  48bd6daede6b97869108  movabs rbp, 0x89186976bdeae6d
0x1800f4d97  488db424a8010000    lea rsi, [rsp + 0x1a8]
0x1800f4d9f  4889f1              mov rcx, rsi
0x1800f4da2  31d2                xor edx, edx
0x1800f4da4  4989d8              mov r8, rbx
0x1800f4da7  e824d81900          call 0x1802925d0
0x1800f4dac  48b81982ebb4a4c01028  movabs rax, 0x2810c0a4b4eb8219
0x1800f4db6  490fafc5            imul rax, r13
0x1800f4dba  48b9cb5d080057ca8d15  movabs rcx, 0x158dca5700085dcb
0x1800f4dc4  4831c1              xor rcx, rax
0x1800f4dc7  48894c2450          mov qword ptr [rsp + 0x50], rcx
0x1800f4dcc  48894e18            mov qword ptr [rsi + 0x18], rcx
0x1800f4dd0  4c8db42448020000    lea r14, [rsp + 0x248]
0x1800f4dd8  4c89f1              mov rcx, r14
0x1800f4ddb  31d2                xor edx, edx
0x1800f4ddd  4989d8              mov r8, rbx
0x1800f4de0  e8ebd71900          call 0x1802925d0
0x1800f4de5  48b8323c0482cd9cf9fc  movabs rax, 0xfcf99ccd82043c32
0x1800f4def  490fafc5            imul rax, r13
0x1800f4df3  48be975bca9c283ef49f  movabs rsi, 0x9ff43e289cca5b97
0x1800f4dfd  4831c6              xor rsi, rax
0x1800f4e00  4c89b424c0000000    mov qword ptr [rsp + 0xc0], r14
0x1800f4e08  49897618            mov qword ptr [r14 + 0x18], rsi
0x1800f4e0c  4c8db42428020000    lea r14, [rsp + 0x228]
0x1800f4e14  4c89f1              mov rcx, r14
0x1800f4e17  31d2                xor edx, edx
0x1800f4e19  4989d8              mov r8, rbx
0x1800f4e1c  e8afd71900          call 0x1802925d0
0x1800f4e21  49897618            mov qword ptr [r14 + 0x18], rsi
0x1800f4e25  4c8db42480020000    lea r14, [rsp + 0x280]
0x1800f4e2d  4c89f1              mov rcx, r14
0x1800f4e30  31d2                xor edx, edx
0x1800f4e32  48899c24a0000000    mov qword ptr [rsp + 0xa0], rbx
0x1800f4e3a  4989d8              mov r8, rbx
0x1800f4e3d  e88ed71900          call 0x1802925d0
0x1800f4e42  4889742460          mov qword ptr [rsp + 0x60], rsi
0x1800f4e47  49897618            mov qword ptr [r14 + 0x18], rsi
0x1800f4e4b  4885ff              test rdi, rdi
0x1800f4e4e  4c89642468          mov qword ptr [rsp + 0x68], r12
0x1800f4e53  4c896c2470          mov qword ptr [rsp + 0x70], r13
0x1800f4e58  0f843d010000        je 0x1800f4f9b
0x1800f4e5e  488b9c2430060000    mov rbx, qword ptr [rsp + 0x630]
0x1800f4e66  4889f9              mov rcx, rdi
0x1800f4e69  e802db1900          call 0x180292970
0x1800f4e6e  4c89e9              mov rcx, r13
0x1800f4e71  48baaf8686cf55793886  movabs rdx, 0x86387955cf8686af
0x1800f4e7b  480fafca            imul rcx, rdx
0x1800f4e7f  4d89e6              mov r14, r12
0x1800f4e82  4931ee              xor r14, rbp
0x1800f4e85  4931ce              xor r14, rcx
0x1800f4e88  4c89ee              mov rsi, r13
0x1800f4e8b  490faff7            imul rsi, r15
0x1800f4e8f  4c8b15ca492000      mov r10, qword ptr [rip + 0x2049ca]
0x1800f4e96  4929f2              sub r10, rsi
0x1800f4e99  4c8d8c2448020000    lea r9, [rsp + 0x248]
0x1800f4ea1  4c89f1              mov rcx, r14
0x1800f4ea4  4889fa              mov rdx, rdi
0x1800f4ea7  4989c0              mov r8, rax
0x1800f4eaa  41ffd2              call r10
0x1800f4ead  4885db              test rbx, rbx
0x1800f4eb0  7426                je 0x1800f4ed8
0x1800f4eb2  4889d9              mov rcx, rbx
0x1800f4eb5  e8b6da1900          call 0x180292970
0x1800f4eba  4c8b159f492000      mov r10, qword ptr [rip + 0x20499f]
0x1800f4ec1  4929f2              sub r10, rsi
0x1800f4ec4  4c8d8c2428020000    lea r9, [rsp + 0x228]
0x1800f4ecc  4c89f1              mov rcx, r14
0x1800f4ecf  4889da              mov rdx, rbx
0x1800f4ed2  4989c0              mov r8, rax
0x1800f4ed5  41ffd2              call r10
0x1800f4ed8  48bbfe5bea63992727d7  movabs rbx, 0xd727279963ea5bfe
0x1800f4ee2  48bddbae3dedbd4d3827  movabs rbp, 0x27384dbded3daedb
0x1800f4eec  49bfbc981a279b325b03  movabs r15, 0x35b329b271a98bc
0x1800f4ef6  488bb424a8000000    mov rsi, qword ptr [rsp + 0xa8]
0x1800f4efe  488b06              mov rax, qword ptr [rsi]
```

---

