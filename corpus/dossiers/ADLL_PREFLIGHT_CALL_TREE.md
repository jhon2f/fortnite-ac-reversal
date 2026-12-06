# a.dll pre-flight orchestrator `0x18008f1b6` — complete call tree

BFS from pre-flight orchestrator reaches **37 functions** via direct-call edges.

Each entry shows size + IAT refs + first 20 insns.

---

## `0x180004462` (level 1, 645B)

- Parent: `0x18008f1b6`

```asm
0x180004462  4157            push r15
0x180004464  4156            push r14
0x180004466  4154            push r12
0x180004468  56              push rsi
0x180004469  57              push rdi
0x18000446a  53              push rbx
0x18000446b  4883ec28        sub rsp, 0x28
0x18000446f  4889d6          mov rsi, rdx
0x180004472  4889cf          mov rdi, rcx
0x180004475  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000447f  4889ca          mov rdx, rcx
0x180004482  480fafd0        imul rdx, rax
0x180004486  4989d7          mov r15, rdx
0x180004489  49c1ef20        shr r15, 0x20
0x18000448d  4889d1          mov rcx, rdx
0x180004490  48c1e93c        shr rcx, 0x3c
0x180004494  49d3ef          shr r15, cl
0x180004497  4931d7          xor r15, rdx
0x18000449a  4c0faff8        imul r15, rax
0x18000449e  4931ff          xor r15, rdi
```

---

## `0x180007744` (level 1, 244B)

- Parent: `0x18008f1b6`

```asm
0x180007744  56              push rsi
0x180007745  57              push rdi
0x180007746  4883ec28        sub rsp, 0x28
0x18000774a  4889ce          mov rsi, rcx
0x18000774d  49b8eb113113bb49d094  movabs r8, 0x94d049bb133111eb
0x180007757  4989d1          mov r9, rdx
0x18000775a  4d0fafc8        imul r9, r8
0x18000775e  4c89c8          mov rax, r9
0x180007761  48c1e820        shr rax, 0x20
0x180007765  4c89c9          mov rcx, r9
0x180007768  48c1e93c        shr rcx, 0x3c
0x18000776c  48d3e8          shr rax, cl
0x18000776f  4c31c8          xor rax, r9
0x180007772  490fafc0        imul rax, r8
0x180007776  4831d0          xor rax, rdx
0x180007779  4c8b4618        mov r8, qword ptr [rsi + 0x18]
0x18000777d  48b9c234f28b39e480ae  movabs rcx, 0xae80e4398bf234c2
0x180007787  480fafc8        imul rcx, rax
0x18000778b  48bf872e717eb7e09052  movabs rdi, 0x5290e0b77e712e87
0x180007795  4831cf          xor rdi, rcx
```

---

## `0x180007838` (level 1, 488B)

- Parent: `0x18008f1b6`

```asm
0x180007838  4157            push r15
0x18000783a  4156            push r14
0x18000783c  4155            push r13
0x18000783e  4154            push r12
0x180007840  56              push rsi
0x180007841  57              push rdi
0x180007842  55              push rbp
0x180007843  53              push rbx
0x180007844  4883ec28        sub rsp, 0x28
0x180007848  4c89ce          mov rsi, r9
0x18000784b  4c89c7          mov rdi, r8
0x18000784e  4989c8          mov r8, rcx
0x180007851  488b842490000000  mov rax, qword ptr [rsp + 0x90]
0x180007859  49b9eb113113bb49d094  movabs r9, 0x94d049bb133111eb
0x180007863  4989c2          mov r10, rax
0x180007866  4d0fafd1        imul r10, r9
0x18000786a  4d89d4          mov r12, r10
0x18000786d  49c1ec20        shr r12, 0x20
0x180007871  4c89d1          mov rcx, r10
0x180007874  48c1e93c        shr rcx, 0x3c
```

---

## `0x18000afec` (level 1, 366B)

- Parent: `0x18008f1b6`

```asm
0x18000afec  4157            push r15
0x18000afee  4156            push r14
0x18000aff0  56              push rsi
0x18000aff1  57              push rdi
0x18000aff2  53              push rbx
0x18000aff3  4883ec20        sub rsp, 0x20
0x18000aff7  4c89c6          mov rsi, r8
0x18000affa  4889d3          mov rbx, rdx
0x18000affd  4889cf          mov rdi, rcx
0x18000b000  48ba7523cf4ae8965ef2  movabs rdx, 0xf25e96e84acf2375
0x18000b00a  49b8e227d0cd94afce22  movabs r8, 0x22ceaf94cdd027e2
0x18000b014  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x18000b01e  4d89cb          mov r11, r9
0x18000b021  4d0fafda        imul r11, r10
0x18000b025  4c89d8          mov rax, r11
0x18000b028  48c1e820        shr rax, 0x20
0x18000b02c  4c89d9          mov rcx, r11
0x18000b02f  48c1e93c        shr rcx, 0x3c
0x18000b033  48d3e8          shr rax, cl
0x18000b036  4c31d8          xor rax, r11
```

---

## `0x18000b510` (level 1, 327B)

- Parent: `0x18008f1b6`

```asm
0x18000b510  4157            push r15
0x18000b512  4156            push r14
0x18000b514  4154            push r12
0x18000b516  56              push rsi
0x18000b517  57              push rdi
0x18000b518  53              push rbx
0x18000b519  4883ec28        sub rsp, 0x28
0x18000b51d  4889d3          mov rbx, rdx
0x18000b520  4889ce          mov rsi, rcx
0x18000b523  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000b52d  4989d6          mov r14, rdx
0x18000b530  4c0faff0        imul r14, rax
0x18000b534  4c89f2          mov rdx, r14
0x18000b537  48c1ea20        shr rdx, 0x20
0x18000b53b  4c89f1          mov rcx, r14
0x18000b53e  48c1e93c        shr rcx, 0x3c
0x18000b542  48d3ea          shr rdx, cl
0x18000b545  488b3e          mov rdi, qword ptr [rsi]
0x18000b548  4885ff          test rdi, rdi
0x18000b54b  0f84f7000000    je 0x18000b648
```

---

## `0x18001205c` (level 1, 1673B)

- IAT: `KERNEL32.dll!GetLocaleInfoW`
- Parent: `0x18008f1b6`

```asm
0x18001205c  4157            push r15
0x18001205e  4156            push r14
0x180012060  4155            push r13
0x180012062  4154            push r12
0x180012064  56              push rsi
0x180012065  57              push rdi
0x180012066  55              push rbp
0x180012067  53              push rbx
0x180012068  4881ecd8000000  sub rsp, 0xd8
0x18001206f  4d89cd          mov r13, r9
0x180012072  4889cf          mov rdi, rcx
0x180012075  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18001207f  4c0fafc8        imul r9, rax
0x180012083  4c89ce          mov rsi, r9
0x180012086  48c1ee20        shr rsi, 0x20
0x18001208a  4c89c9          mov rcx, r9
0x18001208d  48c1e93c        shr rcx, 0x3c
0x180012091  48d3ee          shr rsi, cl
0x180012094  4c89c3          mov rbx, r8
0x180012097  4c31ce          xor rsi, r9
```

---

## `0x18001a8b6` (level 1, 903B)

- Parent: `0x18008f1b6`

```asm
0x18001a8b6  4157            push r15
0x18001a8b8  4156            push r14
0x18001a8ba  4155            push r13
0x18001a8bc  4154            push r12
0x18001a8be  56              push rsi
0x18001a8bf  57              push rdi
0x18001a8c0  55              push rbp
0x18001a8c1  53              push rbx
0x18001a8c2  4883ec78        sub rsp, 0x78
0x18001a8c6  4c89c6          mov rsi, r8
0x18001a8c9  4889d0          mov rax, rdx
0x18001a8cc  4989c8          mov r8, rcx
0x18001a8cf  488bbc24f0000000  mov rdi, qword ptr [rsp + 0xf0]
0x18001a8d7  4c8bac2400010000  mov r13, qword ptr [rsp + 0x100]
0x18001a8df  4c8bb424e0000000  mov r14, qword ptr [rsp + 0xe0]
0x18001a8e7  488b9424e8000000  mov rdx, qword ptr [rsp + 0xe8]
0x18001a8ef  48c1e606        shl rsi, 6
0x18001a8f3  4c09ce          or rsi, r9
0x18001a8f6  49b9eb113113bb49d094  movabs r9, 0x94d049bb133111eb
0x18001a900  4989f2          mov r10, rsi
```

---

## `0x18001e3ba` (level 1, 828B)

- IAT: `KERNEL32.dll!LoadLibraryW`
- Parent: `0x18008f1b6`

```asm
0x18001e3ba  4157            push r15
0x18001e3bc  4156            push r14
0x18001e3be  4155            push r13
0x18001e3c0  4154            push r12
0x18001e3c2  56              push rsi
0x18001e3c3  57              push rdi
0x18001e3c4  55              push rbp
0x18001e3c5  53              push rbx
0x18001e3c6  4883ec68        sub rsp, 0x68
0x18001e3ca  4889d7          mov rdi, rdx
0x18001e3cd  4989c8          mov r8, rcx
0x18001e3d0  49bd7761bffc3990cddf  movabs r13, 0xdfcd9039fcbf6177
0x18001e3da  48beaa9a50566ba206dc  movabs rsi, 0xdc06a26b56509aaa
0x18001e3e4  48bba3169ce6132efe52  movabs rbx, 0x52fe2e13e69c16a3
0x18001e3ee  49bfa28b1a6dfd279b14  movabs r15, 0x149b27fd6d1a8ba2
0x18001e3f8  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18001e402  480fafd0        imul rdx, rax
0x18001e406  4889d5          mov rbp, rdx
0x18001e409  48c1ed20        shr rbp, 0x20
0x18001e40d  4889d1          mov rcx, rdx
```

---

## `0x18001e6f6` (level 1, 990B)

- IAT: `KERNEL32.dll!LoadLibraryW`
- Parent: `0x18008f1b6`

```asm
0x18001e6f6  4157            push r15
0x18001e6f8  4156            push r14
0x18001e6fa  4155            push r13
0x18001e6fc  4154            push r12
0x18001e6fe  56              push rsi
0x18001e6ff  57              push rdi
0x18001e700  55              push rbp
0x18001e701  53              push rbx
0x18001e702  4883ec78        sub rsp, 0x78
0x18001e706  4889d3          mov rbx, rdx
0x18001e709  49ba339a910329706ef7  movabs r10, 0xf76e702903919a33
0x18001e713  49be0d886dac2815dfe1  movabs r14, 0xe1df1528ac6d880d
0x18001e71d  48bdfac8fc8cb0497ec1  movabs rbp, 0xc17e49b08cfcc8fa
0x18001e727  49bf4803a96dc520779d  movabs r15, 0x9d7720c56da90348
0x18001e731  48c1e330        shl rbx, 0x30
0x18001e735  4809cb          or rbx, rcx
0x18001e738  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18001e742  4889da          mov rdx, rbx
0x18001e745  480fafd0        imul rdx, rax
0x18001e749  4989d5          mov r13, rdx
```

---

## `0x18002b300` (level 1, 650B)

- Parent: `0x18008f1b6`

```asm
0x18002b300  4157            push r15
0x18002b302  4156            push r14
0x18002b304  4155            push r13
0x18002b306  4154            push r12
0x18002b308  56              push rsi
0x18002b309  57              push rdi
0x18002b30a  55              push rbp
0x18002b30b  53              push rbx
0x18002b30c  4881eca8000000  sub rsp, 0xa8
0x18002b313  4889542460      mov qword ptr [rsp + 0x60], rdx
0x18002b318  4889c8          mov rax, rcx
0x18002b31b  49bdca91b44240c00f21  movabs r13, 0x210fc04042b491ca
0x18002b325  48baeb113113bb49d094  movabs rdx, 0x94d049bb133111eb
0x18002b32f  4989c8          mov r8, rcx
0x18002b332  4c0fafc2        imul r8, rdx
0x18002b336  4c89c7          mov rdi, r8
0x18002b339  48c1ef20        shr rdi, 0x20
0x18002b33d  4c89c1          mov rcx, r8
0x18002b340  48c1e93c        shr rcx, 0x3c
0x18002b344  48d3ef          shr rdi, cl
```

---

## `0x18002e4e2` (level 1, 353B)

- Parent: `0x18008f1b6`

```asm
0x18002e4e2  4157            push r15
0x18002e4e4  4156            push r14
0x18002e4e6  4155            push r13
0x18002e4e8  4154            push r12
0x18002e4ea  56              push rsi
0x18002e4eb  57              push rdi
0x18002e4ec  53              push rbx
0x18002e4ed  4883ec20        sub rsp, 0x20
0x18002e4f1  4889cb          mov rbx, rcx
0x18002e4f4  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18002e4fe  4989ce          mov r14, rcx
0x18002e501  4c0faff0        imul r14, rax
0x18002e505  4d89f0          mov r8, r14
0x18002e508  49c1e820        shr r8, 0x20
0x18002e50c  4c89f1          mov rcx, r14
0x18002e50f  48c1e93c        shr rcx, 0x3c
0x18002e513  49d3e8          shr r8, cl
0x18002e516  488b3a          mov rdi, qword ptr [rdx]
0x18002e519  4885ff          test rdi, rdi
0x18002e51c  0f8410010000    je 0x18002e632
```

---

## `0x18003b35c` (level 1, 454B)

- Parent: `0x18008f1b6`

```asm
0x18003b35c  4157            push r15
0x18003b35e  4156            push r14
0x18003b360  4154            push r12
0x18003b362  56              push rsi
0x18003b363  57              push rdi
0x18003b364  55              push rbp
0x18003b365  53              push rbx
0x18003b366  4883ec50        sub rsp, 0x50
0x18003b36a  4c89ce          mov rsi, r9
0x18003b36d  4889d7          mov rdi, rdx
0x18003b370  4989ce          mov r14, rcx
0x18003b373  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18003b37d  480fafd0        imul rdx, rax
0x18003b381  4989d4          mov r12, rdx
0x18003b384  49c1ec20        shr r12, 0x20
0x18003b388  4889d1          mov rcx, rdx
0x18003b38b  48c1e93c        shr rcx, 0x3c
0x18003b38f  49d3ec          shr r12, cl
0x18003b392  4489c5          mov ebp, r8d
0x18003b395  4931d4          xor r12, rdx
```

---

## `0x18003b706` (level 1, 341B)

- Parent: `0x18008f1b6`

```asm
0x18003b706  4157            push r15
0x18003b708  4156            push r14
0x18003b70a  4155            push r13
0x18003b70c  4154            push r12
0x18003b70e  56              push rsi
0x18003b70f  57              push rdi
0x18003b710  55              push rbp
0x18003b711  53              push rbx
0x18003b712  4883ec38        sub rsp, 0x38
0x18003b716  4c89ce          mov rsi, r9
0x18003b719  4d89c6          mov r14, r8
0x18003b71c  4889cf          mov rdi, rcx
0x18003b71f  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18003b729  4989c8          mov r8, rcx
0x18003b72c  4c0fafc0        imul r8, rax
0x18003b730  4d89c5          mov r13, r8
0x18003b733  49c1ed20        shr r13, 0x20
0x18003b737  4c89c1          mov rcx, r8
0x18003b73a  48c1e93c        shr rcx, 0x3c
0x18003b73e  49d3ed          shr r13, cl
```

---

## `0x18003b9b6` (level 1, 543B)

- Parent: `0x18008f1b6`

```asm
0x18003b9b6  4157            push r15
0x18003b9b8  4156            push r14
0x18003b9ba  4155            push r13
0x18003b9bc  4154            push r12
0x18003b9be  56              push rsi
0x18003b9bf  57              push rdi
0x18003b9c0  55              push rbp
0x18003b9c1  53              push rbx
0x18003b9c2  4883ec38        sub rsp, 0x38
0x18003b9c6  4c89ce          mov rsi, r9
0x18003b9c9  4d89c4          mov r12, r8
0x18003b9cc  4989d5          mov r13, rdx
0x18003b9cf  4989ce          mov r14, rcx
0x18003b9d2  488b9c24a0000000  mov rbx, qword ptr [rsp + 0xa0]
0x18003b9da  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18003b9e4  4889da          mov rdx, rbx
0x18003b9e7  480fafd0        imul rdx, rax
0x18003b9eb  4889d7          mov rdi, rdx
0x18003b9ee  48c1ef20        shr rdi, 0x20
0x18003b9f2  4889d1          mov rcx, rdx
```

---

## `0x18003bbd6` (level 1, 555B)

- Parent: `0x18008f1b6`

```asm
0x18003bbd6  4157            push r15
0x18003bbd8  4156            push r14
0x18003bbda  4155            push r13
0x18003bbdc  4154            push r12
0x18003bbde  56              push rsi
0x18003bbdf  57              push rdi
0x18003bbe0  55              push rbp
0x18003bbe1  53              push rbx
0x18003bbe2  4883ec38        sub rsp, 0x38
0x18003bbe6  4889d6          mov rsi, rdx
0x18003bbe9  4989cf          mov r15, rcx
0x18003bbec  488bbc24a0000000  mov rdi, qword ptr [rsp + 0xa0]
0x18003bbf4  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18003bbfe  4889fd          mov rbp, rdi
0x18003bc01  480fafe8        imul rbp, rax
0x18003bc05  4889ea          mov rdx, rbp
0x18003bc08  48c1ea20        shr rdx, 0x20
0x18003bc0c  4889e9          mov rcx, rbp
0x18003bc0f  48c1e93c        shr rcx, 0x3c
0x18003bc13  48d3ea          shr rdx, cl
```

---

## `0x180043eee` (level 1, 565B)

- Parent: `0x18008f1b6`

```asm
0x180043eee  4157            push r15
0x180043ef0  4156            push r14
0x180043ef2  4155            push r13
0x180043ef4  4154            push r12
0x180043ef6  56              push rsi
0x180043ef7  57              push rdi
0x180043ef8  55              push rbp
0x180043ef9  53              push rbx
0x180043efa  4883ec58        sub rsp, 0x58
0x180043efe  4889d3          mov rbx, rdx
0x180043f01  4889ce          mov rsi, rcx
0x180043f04  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180043f0e  4989cc          mov r12, rcx
0x180043f11  4c0fafe0        imul r12, rax
0x180043f15  4c89e2          mov rdx, r12
0x180043f18  48c1ea20        shr rdx, 0x20
0x180043f1c  4c89e1          mov rcx, r12
0x180043f1f  48c1e93c        shr rcx, 0x3c
0x180043f23  48d3ea          shr rdx, cl
0x180043f26  4885db          test rbx, rbx
```

---

## `0x1800472bc` (level 1, 320B)

- IAT: `KERNEL32.dll!CreateThread`
- Parent: `0x18008f1b6`

```asm
0x1800472bc  56              push rsi
0x1800472bd  57              push rdi
0x1800472be  53              push rbx
0x1800472bf  4883ec40        sub rsp, 0x40
0x1800472c3  4889d6          mov rsi, rdx
0x1800472c6  4889cf          mov rdi, rcx
0x1800472c9  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800472d3  480fafd0        imul rdx, rax
0x1800472d7  4889d3          mov rbx, rdx
0x1800472da  48c1eb20        shr rbx, 0x20
0x1800472de  4889d1          mov rcx, rdx
0x1800472e1  48c1e93c        shr rcx, 0x3c
0x1800472e5  48d3eb          shr rbx, cl
0x1800472e8  4831d3          xor rbx, rdx
0x1800472eb  480fafd8        imul rbx, rax
0x1800472ef  4831f3          xor rbx, rsi
0x1800472f2  4c8d4728        lea r8, [rdi + 0x28]
0x1800472f6  48b8369e7c3dcf998c7c  movabs rax, 0x7c8c99cf3d7c9e36
0x180047300  480fafc3        imul rax, rbx
0x180047304  48b96d2923d61ad693cf  movabs rcx, 0xcf93d61ad623296d
```

---

## `0x180048d03` (level 1, 4580B)

- Parent: `0x18008f1b6`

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
```

---

## `0x180065ee4` (level 1, 946B)

- Parent: `0x18008f1b6`

```asm
0x180065ee4  4157            push r15
0x180065ee6  4156            push r14
0x180065ee8  4155            push r13
0x180065eea  4154            push r12
0x180065eec  56              push rsi
0x180065eed  57              push rdi
0x180065eee  55              push rbp
0x180065eef  53              push rbx
0x180065ef0  4883ec48        sub rsp, 0x48
0x180065ef4  4989ce          mov r14, rcx
0x180065ef7  48bdb39c32b3ae817924  movabs rbp, 0x247981aeb3329cb3
0x180065f01  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180065f0b  4889ca          mov rdx, rcx
0x180065f0e  480fafd0        imul rdx, rax
0x180065f12  4989d5          mov r13, rdx
0x180065f15  49c1ed20        shr r13, 0x20
0x180065f19  4889d1          mov rcx, rdx
0x180065f1c  48c1e93c        shr rcx, 0x3c
0x180065f20  49d3ed          shr r13, cl
0x180065f23  4931d5          xor r13, rdx
```

---

## `0x18006664a` (level 1, 1044B)

- Parent: `0x18008f1b6`

```asm
0x18006664a  4157            push r15
0x18006664c  4156            push r14
0x18006664e  4155            push r13
0x180066650  4154            push r12
0x180066652  56              push rsi
0x180066653  57              push rdi
0x180066654  55              push rbp
0x180066655  53              push rbx
0x180066656  4881ec88000000  sub rsp, 0x88
0x18006665d  4489c7          mov edi, r8d
0x180066660  4889ce          mov rsi, rcx
0x180066663  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18006666d  4989c8          mov r8, rcx
0x180066670  4c0fafc0        imul r8, rax
0x180066674  4c89c5          mov rbp, r8
0x180066677  48c1ed20        shr rbp, 0x20
0x18006667b  4c89c1          mov rcx, r8
0x18006667e  48c1e93c        shr rcx, 0x3c
0x180066682  48d3ed          shr rbp, cl
0x180066685  4989d4          mov r12, rdx
```

---

## `0x18006cbf8` (level 1, 7785B)

- Parent: `0x18008f1b6`

```asm
0x18006cbf8  4157            push r15
0x18006cbfa  4156            push r14
0x18006cbfc  4155            push r13
0x18006cbfe  4154            push r12
0x18006cc00  56              push rsi
0x18006cc01  57              push rdi
0x18006cc02  55              push rbp
0x18006cc03  53              push rbx
0x18006cc04  4881ec98000000  sub rsp, 0x98
0x18006cc0b  4d89c5          mov r13, r8
0x18006cc0e  4989d7          mov r15, rdx
0x18006cc11  89c8            mov eax, ecx
0x18006cc13  48baeb113113bb49d094  movabs rdx, 0x94d049bb133111eb
0x18006cc1d  4d89f8          mov r8, r15
0x18006cc20  4c0fafc2        imul r8, rdx
0x18006cc24  4c89c5          mov rbp, r8
0x18006cc27  48c1ed20        shr rbp, 0x20
0x18006cc2b  4c89c1          mov rcx, r8
0x18006cc2e  48c1e93c        shr rcx, 0x3c
0x18006cc32  48d3ed          shr rbp, cl
```

---

## `0x18007e860` (level 1, 63331B)

- IAT: `KERNEL32.dll!GetSystemTimeAsFileTime`
- Strings: `W:Software\Wow6432Node\EasyAnt` `W:ErrRpt_ServiceState` `W:ErrRpt_LastInitTime` 
- Parent: `0x18008f1b6`

```asm
0x18007e860  4157            push r15
0x18007e862  4156            push r14
0x18007e864  4155            push r13
0x18007e866  4154            push r12
0x18007e868  56              push rsi
0x18007e869  57              push rdi
0x18007e86a  55              push rbp
0x18007e86b  53              push rbx
0x18007e86c  4881ec680e0000  sub rsp, 0xe68
0x18007e873  0f29b424500e0000  movaps xmmword ptr [rsp + 0xe50], xmm6
0x18007e87b  48898c2460040000  mov qword ptr [rsp + 0x460], rcx
0x18007e883  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18007e88d  4989d0          mov r8, rdx
0x18007e890  4c0fafc0        imul r8, rax
0x18007e894  4d89c4          mov r12, r8
0x18007e897  49c1ec20        shr r12, 0x20
0x18007e89b  4c89c1          mov rcx, r8
0x18007e89e  48c1e93c        shr rcx, 0x3c
0x18007e8a2  49d3ec          shr r12, cl
0x18007e8a5  4d31c4          xor r12, r8
```

---

## `0x18008f1b6` (level 0, 30718B)

- IAT: `KERNEL32.dll!CreateEventW, KERNEL32.dll!GetLastError, KERNEL32.dll!GetModuleHandleW, KERNEL32.dll!GetTempPathW`
- Strings: `W:gdi32.dll` `A:launcher_error.error_unsuppo` `A:ARM64 CPU is not supported.` 
- Parent: `None`

```asm
0x18008f1b6  4157            push r15
0x18008f1b8  4156            push r14
0x18008f1ba  4155            push r13
0x18008f1bc  4154            push r12
0x18008f1be  56              push rsi
0x18008f1bf  57              push rdi
0x18008f1c0  55              push rbp
0x18008f1c1  53              push rbx
0x18008f1c2  4881ece8040000  sub rsp, 0x4e8
0x18008f1c9  0f29b424d0040000  movaps xmmword ptr [rsp + 0x4d0], xmm6
0x18008f1d1  4889d7          mov rdi, rdx
0x18008f1d4  4989cd          mov r13, rcx
0x18008f1d7  48bee718ddb197ba9fa9  movabs rsi, 0xa99fba97b1dd18e7
0x18008f1e1  48b9e723f76f1346f19e  movabs rcx, 0x9ef146136ff723e7
0x18008f1eb  488d9424b0040000  lea rdx, [rsp + 0x4b0]
0x18008f1f3  e86a52f7ff      call 0x180004462
0x18008f1f8  31c0            xor eax, eax
0x18008f1fa  4889842410010000  mov qword ptr [rsp + 0x110], rax
0x18008f202  660fefc0        pxor xmm0, xmm0
0x18008f206  660f7f842400010000  movdqa xmmword ptr [rsp + 0x100], xmm0
```

---

## `0x1800970ba` (level 1, 1669B)

- Strings: `A:Insufficient disk space.` `A:launcher_error.error_disk_sp` `A:Bad EXE file.` 
- Parent: `0x18008f1b6`

```asm
0x1800970ba  4157            push r15
0x1800970bc  4156            push r14
0x1800970be  4155            push r13
0x1800970c0  4154            push r12
0x1800970c2  56              push rsi
0x1800970c3  57              push rdi
0x1800970c4  55              push rbp
0x1800970c5  53              push rbx
0x1800970c6  4881ecd8000000  sub rsp, 0xd8
0x1800970cd  4489ce          mov esi, r9d
0x1800970d0  4d89c7          mov r15, r8
0x1800970d3  4989ce          mov r14, rcx
0x1800970d6  488bbc2450010000  mov rdi, qword ptr [rsp + 0x150]
0x1800970de  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800970e8  4989f8          mov r8, rdi
0x1800970eb  4c0fafc0        imul r8, rax
0x1800970ef  4c89c5          mov rbp, r8
0x1800970f2  48c1ed20        shr rbp, 0x20
0x1800970f6  4c89c1          mov rcx, r8
0x1800970f9  48c1e93c        shr rcx, 0x3c
```

---

## `0x1800a77f0` (level 2, 722B)

- Parent: `0x180048d03`

```asm
0x1800a77f0  4157            push r15
0x1800a77f2  4156            push r14
0x1800a77f4  4155            push r13
0x1800a77f6  4154            push r12
0x1800a77f8  56              push rsi
0x1800a77f9  57              push rdi
0x1800a77fa  55              push rbp
0x1800a77fb  53              push rbx
0x1800a77fc  4883ec48        sub rsp, 0x48
0x1800a7800  89d0            mov eax, edx
0x1800a7802  4989cb          mov r11, rcx
0x1800a7805  488b9424b0000000  mov rdx, qword ptr [rsp + 0xb0]
0x1800a780d  48beeb113113bb49d094  movabs rsi, 0x94d049bb133111eb
0x1800a7817  4989d2          mov r10, rdx
0x1800a781a  4c0fafd6        imul r10, rsi
0x1800a781e  4c89d7          mov rdi, r10
0x1800a7821  48c1ef20        shr rdi, 0x20
0x1800a7825  4c89d1          mov rcx, r10
0x1800a7828  48c1e93c        shr rcx, 0x3c
0x1800a782c  48d3ef          shr rdi, cl
```

---

## `0x1800a7ac2` (level 2, 752B)

- Parent: `0x180048d03`

```asm
0x1800a7ac2  4157            push r15
0x1800a7ac4  4156            push r14
0x1800a7ac6  4155            push r13
0x1800a7ac8  4154            push r12
0x1800a7aca  56              push rsi
0x1800a7acb  57              push rdi
0x1800a7acc  55              push rbp
0x1800a7acd  53              push rbx
0x1800a7ace  4883ec48        sub rsp, 0x48
0x1800a7ad2  89cb            mov ebx, ecx
0x1800a7ad4  488b8424c0000000  mov rax, qword ptr [rsp + 0xc0]
0x1800a7adc  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x1800a7ae6  4989c3          mov r11, rax
0x1800a7ae9  4d0fafda        imul r11, r10
0x1800a7aed  4c89de          mov rsi, r11
0x1800a7af0  48c1ee20        shr rsi, 0x20
0x1800a7af4  4c89d9          mov rcx, r11
0x1800a7af7  48c1e93c        shr rcx, 0x3c
0x1800a7afb  48d3ee          shr rsi, cl
0x1800a7afe  4c31de          xor rsi, r11
```

---

## `0x1800a7db2` (level 2, 760B)

- Parent: `0x180048d03`

```asm
0x1800a7db2  4157            push r15
0x1800a7db4  4156            push r14
0x1800a7db6  4155            push r13
0x1800a7db8  4154            push r12
0x1800a7dba  56              push rsi
0x1800a7dbb  57              push rdi
0x1800a7dbc  55              push rbp
0x1800a7dbd  53              push rbx
0x1800a7dbe  4883ec58        sub rsp, 0x58
0x1800a7dc2  89cb            mov ebx, ecx
0x1800a7dc4  488b8424c0000000  mov rax, qword ptr [rsp + 0xc0]
0x1800a7dcc  49bbeb113113bb49d094  movabs r11, 0x94d049bb133111eb
0x1800a7dd6  4989c2          mov r10, rax
0x1800a7dd9  4d0fafd3        imul r10, r11
0x1800a7ddd  4c89d7          mov rdi, r10
0x1800a7de0  48c1ef20        shr rdi, 0x20
0x1800a7de4  4c89d1          mov rcx, r10
0x1800a7de7  48c1e93c        shr rcx, 0x3c
0x1800a7deb  48d3ef          shr rdi, cl
0x1800a7dee  4c31d7          xor rdi, r10
```

---

## `0x1800a80aa` (level 2, 728B)

- Parent: `0x180048d03`

```asm
0x1800a80aa  4157            push r15
0x1800a80ac  4156            push r14
0x1800a80ae  4155            push r13
0x1800a80b0  4154            push r12
0x1800a80b2  56              push rsi
0x1800a80b3  57              push rdi
0x1800a80b4  55              push rbp
0x1800a80b5  53              push rbx
0x1800a80b6  4883ec48        sub rsp, 0x48
0x1800a80ba  89cb            mov ebx, ecx
0x1800a80bc  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800a80c6  4d89c2          mov r10, r8
0x1800a80c9  4c0fafd0        imul r10, rax
0x1800a80cd  4c89d7          mov rdi, r10
0x1800a80d0  48c1ef20        shr rdi, 0x20
0x1800a80d4  4c89d1          mov rcx, r10
0x1800a80d7  48c1e93c        shr rcx, 0x3c
0x1800a80db  48d3ef          shr rdi, cl
0x1800a80de  4c31d7          xor rdi, r10
0x1800a80e1  480faff8        imul rdi, rax
```

---

## `0x1800a8382` (level 2, 682B)

- Parent: `0x180048d03`

```asm
0x1800a8382  4157            push r15
0x1800a8384  4156            push r14
0x1800a8386  4155            push r13
0x1800a8388  4154            push r12
0x1800a838a  56              push rsi
0x1800a838b  57              push rdi
0x1800a838c  55              push rbp
0x1800a838d  53              push rbx
0x1800a838e  4883ec38        sub rsp, 0x38
0x1800a8392  4889ce          mov rsi, rcx
0x1800a8395  488b8424a8000000  mov rax, qword ptr [rsp + 0xa8]
0x1800a839d  49bbeb113113bb49d094  movabs r11, 0x94d049bb133111eb
0x1800a83a7  4989c2          mov r10, rax
0x1800a83aa  4d0fafd3        imul r10, r11
0x1800a83ae  4d89d6          mov r14, r10
0x1800a83b1  49c1ee20        shr r14, 0x20
0x1800a83b5  4c89d1          mov rcx, r10
0x1800a83b8  48c1e93c        shr rcx, 0x3c
0x1800a83bc  49d3ee          shr r14, cl
0x1800a83bf  4d31d6          xor r14, r10
```

---

## `0x1800a862c` (level 2, 732B)

- Parent: `0x180048d03`

```asm
0x1800a862c  4157            push r15
0x1800a862e  4156            push r14
0x1800a8630  4155            push r13
0x1800a8632  4154            push r12
0x1800a8634  56              push rsi
0x1800a8635  57              push rdi
0x1800a8636  55              push rbp
0x1800a8637  53              push rbx
0x1800a8638  4883ec48        sub rsp, 0x48
0x1800a863c  4989ca          mov r10, rcx
0x1800a863f  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800a8649  4989d3          mov r11, rdx
0x1800a864c  4c0fafd8        imul r11, rax
0x1800a8650  4c89df          mov rdi, r11
0x1800a8653  48c1ef20        shr rdi, 0x20
0x1800a8657  4c89d9          mov rcx, r11
0x1800a865a  48c1e93c        shr rcx, 0x3c
0x1800a865e  48d3ef          shr rdi, cl
0x1800a8661  4c31df          xor rdi, r11
0x1800a8664  480faff8        imul rdi, rax
```

---

## `0x1800a8908` (level 2, 680B)

- Parent: `0x180048d03`

```asm
0x1800a8908  4157            push r15
0x1800a890a  4156            push r14
0x1800a890c  4155            push r13
0x1800a890e  4154            push r12
0x1800a8910  56              push rsi
0x1800a8911  57              push rdi
0x1800a8912  55              push rbp
0x1800a8913  53              push rbx
0x1800a8914  4883ec38        sub rsp, 0x38
0x1800a8918  89cb            mov ebx, ecx
0x1800a891a  488b8424a8000000  mov rax, qword ptr [rsp + 0xa8]
0x1800a8922  49bbeb113113bb49d094  movabs r11, 0x94d049bb133111eb
0x1800a892c  4989c2          mov r10, rax
0x1800a892f  4d0fafd3        imul r10, r11
0x1800a8933  4c89d6          mov rsi, r10
0x1800a8936  48c1ee20        shr rsi, 0x20
0x1800a893a  4c89d1          mov rcx, r10
0x1800a893d  48c1e93c        shr rcx, 0x3c
0x1800a8941  48d3ee          shr rsi, cl
0x1800a8944  4c31d6          xor rsi, r10
```

---

## `0x1800a8bb0` (level 2, 741B)

- Parent: `0x180048d03`

```asm
0x1800a8bb0  4157            push r15
0x1800a8bb2  4156            push r14
0x1800a8bb4  4155            push r13
0x1800a8bb6  4154            push r12
0x1800a8bb8  56              push rsi
0x1800a8bb9  57              push rdi
0x1800a8bba  55              push rbp
0x1800a8bbb  53              push rbx
0x1800a8bbc  4883ec58        sub rsp, 0x58
0x1800a8bc0  4589ca          mov r10d, r9d
0x1800a8bc3  4889cb          mov rbx, rcx
0x1800a8bc6  488b8424d8000000  mov rax, qword ptr [rsp + 0xd8]
0x1800a8bce  49bbeb113113bb49d094  movabs r11, 0x94d049bb133111eb
0x1800a8bd8  4989c1          mov r9, rax
0x1800a8bdb  4d0fafcb        imul r9, r11
0x1800a8bdf  4c89ce          mov rsi, r9
0x1800a8be2  48c1ee20        shr rsi, 0x20
0x1800a8be6  4c89c9          mov rcx, r9
0x1800a8be9  48c1e93c        shr rcx, 0x3c
0x1800a8bed  48d3ee          shr rsi, cl
```

---

## `0x1800acc9d` (level 2, 407B)

- Parent: `0x180048d03`

```asm
0x1800acc9d  4157            push r15
0x1800acc9f  4156            push r14
0x1800acca1  4154            push r12
0x1800acca3  56              push rsi
0x1800acca4  57              push rdi
0x1800acca5  53              push rbx
0x1800acca6  4883ec28        sub rsp, 0x28
0x1800accaa  4889d3          mov rbx, rdx
0x1800accad  4889ce          mov rsi, rcx
0x1800accb0  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800accba  480fafd0        imul rdx, rax
0x1800accbe  4989d7          mov r15, rdx
0x1800accc1  49c1ef20        shr r15, 0x20
0x1800accc5  4889d1          mov rcx, rdx
0x1800accc8  48c1e93c        shr rcx, 0x3c
0x1800acccc  49d3ef          shr r15, cl
0x1800acccf  4931d7          xor r15, rdx
0x1800accd2  4c0faff8        imul r15, rax
0x1800accd6  4931df          xor r15, rbx
0x1800accd9  48b8808db6de0f530611  movabs rax, 0x1106530fdeb68d80
```

---

## `0x1800ace9f` (level 2, 839B)

- Parent: `0x180048d03`

```asm
0x1800ace9f  4157            push r15
0x1800acea1  4156            push r14
0x1800acea3  4155            push r13
0x1800acea5  4154            push r12
0x1800acea7  56              push rsi
0x1800acea8  57              push rdi
0x1800acea9  55              push rbp
0x1800aceaa  53              push rbx
0x1800aceab  4883ec48        sub rsp, 0x48
0x1800aceaf  4889d5          mov rbp, rdx
0x1800aceb2  4989cc          mov r12, rcx
0x1800aceb5  48bbb017de94ad00b3eb  movabs rbx, 0xebb300ad94de17b0
0x1800acebf  49b88487357120a00cd7  movabs r8, 0xd70ca02071358784
0x1800acec9  49bfa0c3593196458179  movabs r15, 0x798145963159c3a0
0x1800aced3  48bf193369bf4e644154  movabs rdi, 0x5441644ebf693319
0x1800acedd  49bbccaa3f4d4ade3c4e  movabs r11, 0x4e3cde4a4d3faacc
0x1800acee7  48b83e8c8de489c7e33f  movabs rax, 0x3fe3c789e48d8c3e
0x1800acef1  48baeb113113bb49d094  movabs rdx, 0x94d049bb133111eb
0x1800acefb  4989c9          mov r9, rcx
0x1800acefe  4c0fafca        imul r9, rdx
```

---

## `0x1800e87c0` (level 1, 168B)

- Parent: `0x18008f1b6`

```asm
0x1800e87c0  488bc1          mov rax, rcx
0x1800e87c3  48f7d9          neg rcx
0x1800e87c6  48a907000000    test rax, 7
0x1800e87cc  740f            je 0x1800e87dd
0x1800e87ce  6690            nop 
0x1800e87d0  8a10            mov dl, byte ptr [rax]
0x1800e87d2  48ffc0          inc rax
0x1800e87d5  84d2            test dl, dl
0x1800e87d7  745f            je 0x1800e8838
0x1800e87d9  a807            test al, 7
0x1800e87db  75f3            jne 0x1800e87d0
0x1800e87dd  49b8fffefefefefefe7e  movabs r8, 0x7efefefefefefeff
0x1800e87e7  49bb0001010101010181  movabs r11, 0x8101010101010100
0x1800e87f1  488b10          mov rdx, qword ptr [rax]
0x1800e87f4  4d8bc8          mov r9, r8
0x1800e87f7  4883c008        add rax, 8
0x1800e87fb  4c03ca          add r9, rdx
0x1800e87fe  48f7d2          not rdx
0x1800e8801  4933d1          xor rdx, r9
0x1800e8804  4923d3          and rdx, r11
```

---

## `0x1800e88a0` (level 2, 904B)

- Parent: `0x18003b706`

```asm
0x1800e88a0  488bc1          mov rax, rcx
0x1800e88a3  4c8bc9          mov r9, rcx
0x1800e88a6  4c8d155377f1ff  lea r10, [rip - 0xe88ad]
0x1800e88ad  0fb6d2          movzx edx, dl
0x1800e88b0  49bb0101010101010101  movabs r11, 0x101010101010101
0x1800e88ba  4c0fafda        imul r11, rdx
0x1800e88be  66490f6ec3      movq xmm0, r11
0x1800e88c3  4983f80f        cmp r8, 0xf
0x1800e88c7  0f8783000000    ja 0x1800e8950
0x1800e88cd  0f1f00          nop dword ptr [rax]
0x1800e88d0  4903c8          add rcx, r8
0x1800e88d3  478b8c8230e30f00  mov r9d, dword ptr [r10 + r8*4 + 0xfe330]
0x1800e88db  4d03ca          add r9, r10
0x1800e88de  41ffe1          jmp r9
0x1800e88e1  4c8959f1        mov qword ptr [rcx - 0xf], r11
0x1800e88e5  448959f9        mov dword ptr [rcx - 7], r11d
0x1800e88e9  66448959fd      mov word ptr [rcx - 3], r11w
0x1800e88ee  448859ff        mov byte ptr [rcx - 1], r11b
0x1800e88f2  c3              ret 
0x1800e88f3  4c8959f2        mov qword ptr [rcx - 0xe], r11
```

---

## `0x1800e8c60` (level 2, 1645B)

- Parent: `0x1800970ba`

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
```

---

