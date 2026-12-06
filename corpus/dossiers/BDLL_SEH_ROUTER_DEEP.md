# BDLL VMP-SEH Router 0x18008ccd2 - Deep Carve (Stage 64)

Image: `EasyAntiCheat_EOS.dll` AMD64, VMP, ImageBase `0x180000000`.

- fn_va: **`0x18008ccd2`**
- `.pdata` RUNTIME_FUNCTION: `(576722, 588354)`
- fn_size_bytes (from .pdata end-start): **`0x2d70`** = `11632` bytes
- bytes disassembled this stage: `0x2d70`
- total insns decoded: `2253`
- internal syscall sites: **`15`**
- functional syscalls (Stage 53 tagged): **`7`**

## 1. Prolog / Frame layout

- callee-saved push chain (first 8 pushes): `[('0x18008ccd2', 'r15'), ('0x18008ccd4', 'r14'), ('0x18008ccd6', 'r13'), ('0x18008ccd8', 'r12'), ('0x18008ccda', 'rsi'), ('0x18008ccdb', 'rdi'), ('0x18008ccdc', 'rbp'), ('0x18008ccdd', 'rbx')]`
- no classic `sub rsp, imm` prolog seen in first 60 insns (VMP may hide it behind a lea)
- first `ret` seen at: `0x18008d024`

## 2. Disasm head (first 60 insns)

```asm
0x18008ccd2  4157                  push     r15
0x18008ccd4  4156                  push     r14
0x18008ccd6  4155                  push     r13
0x18008ccd8  4154                  push     r12
0x18008ccda  56                    push     rsi
0x18008ccdb  57                    push     rdi
0x18008ccdc  55                    push     rbp
0x18008ccdd  53                    push     rbx
0x18008ccde  b898110000            mov      eax, 0x1198
0x18008cce3  e818e81900            call     0x18022b500
0x18008cce8  4829c4                sub      rsp, rax
0x18008cceb  4d89cd                mov      r13, r9
0x18008ccee  4d89c4                mov      r12, r8
0x18008ccf1  4889d3                mov      rbx, rdx
0x18008ccf4  4889c8                mov      rax, rcx
0x18008ccf7  48baeb113113bb49d094  movabs   rdx, 0x94d049bb133111eb
0x18008cd01  4d89c8                mov      r8, r9
0x18008cd04  4c0fafc2              imul     r8, rdx
0x18008cd08  4d89c6                mov      r14, r8
0x18008cd0b  49c1ee20              shr      r14, 0x20
0x18008cd0f  4c89c1                mov      rcx, r8
0x18008cd12  48c1e93c              shr      rcx, 0x3c
0x18008cd16  49d3ee                shr      r14, cl
0x18008cd19  49ba62cac3aea4fb98e9  movabs   r10, 0xe998fba4aec3ca62
0x18008cd23  4d31c6                xor      r14, r8
0x18008cd26  4c0faff2              imul     r14, rdx
0x18008cd2a  4d31ce                xor      r14, r9
0x18008cd2d  4d8b8c24f8000000      mov      r9, qword ptr [r12 + 0xf8]
0x18008cd35  49b8e0218c71f708b5a1  movabs   r8, 0xa1b508f7718c21e0
0x18008cd3f  4d0fafc6              imul     r8, r14
0x18008cd43  488b8bd8000000        mov      rcx, qword ptr [rbx + 0xd8]
0x18008cd4a  4c31c1                xor      rcx, r8
0x18008cd4d  4c31d1                xor      rcx, r10
0x18008cd50  48baeb5694d7bc30dd71  movabs   rdx, 0x71dd30bcd79456eb
0x18008cd5a  490fafd6              imul     rdx, r14
0x18008cd5e  48bf3fd2084433dc6fb0  movabs   rdi, 0xb06fdc334408d23f
0x18008cd68  4831d7                xor      rdi, rdx
0x18008cd6b  4801f9                add      rcx, rdi
0x18008cd6e  4939c9                cmp      r9, rcx
0x18008cd71  752a                  jne      0x18008cd9d
0x18008cd73  4c3383e8000000        xor      r8, qword ptr [rbx + 0xe8]
0x18008cd7a  4d31d0                xor      r8, r10
0x18008cd7d  498d0438              lea      rax, [r8 + rdi]
0x18008cd81  49634c383c            movsxd   rcx, dword ptr [r8 + rdi + 0x3c]
0x18008cd86  8b440128              mov      eax, dword ptr [rcx + rax + 0x28]
0x18008cd8a  4901c1                add      r9, rax
0x18008cd8d  4d898c24f8000000      mov      qword ptr [r12 + 0xf8], r9
0x18008cd95  41b701                mov      r15b, 1
0x18008cd98  e971020000            jmp      0x18008d00e
0x18008cd9d  4c898424a8000000      mov      qword ptr [rsp + 0xa8], r8
0x18008cda5  4c8b4028              mov      r8, qword ptr [rax + 0x28]
0x18008cda9  48b877831b305eff141d  movabs   rax, 0x1d14ff5e301b8377
0x18008cdb3  490fafc6              imul     rax, r14
0x18008cdb7  49bf714d2cfbbbd96dd7  movabs   r15, 0xd76dd9bbfb2c4d71
0x18008cdc1  4931c7                xor      r15, rax
0x18008cdc4  4d89c2                mov      r10, r8
0x18008cdc7  4d21fa                and      r10, r15
0x18008cdca  4d89d3                mov      r11, r10
0x18008cdcd  4929cb                sub      r11, rcx
0x18008cdd0  48b83002e56579dc6a19  movabs   rax, 0x196adc7965e50230
```

## 3. Internal syscall sites (15 total)

| idx | va | functional | api_guess | key reg setup | exit |
|---:|---|---|---|---|---|
| 0 | `0x18008db82` | scaffold | VMP-obfuscated | `r8=qword ptr [rsp + 0x50]; rcx=qword ptr [rsp + 0xe0]; rdx=qword ptr [rsp + 0x38]; eax=r14` | `jle 0x18008f807 @ 0x18008dba6` |
| 1 | `0x18008dc36` | scaffold | VMP-obfuscated | `rcx=qword ptr [rsp + 0xe0]; rdx=qword ptr [rsp + 0x38]; eax=esi; r10=lea [rsp + 0xc0]` | `jle 0x18008f6ea @ 0x18008dc5e` |
| 2 | `0x18008dd0b` | scaffold | VMP-obfuscated | `rdx=qword ptr [rsp + 0x38]; r8=qword ptr [rsp + 0x50]; rcx=r14; eax=ebx; r10=qword ptr [rs` | `je 0x18008dac3 @ 0x18008dd27` |
| 3 | `0x18008dde6` | scaffold | VMP-obfuscated | `rax=qword ptr [rip + 0x26a6c2]; rcx=rdi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x150c62b5; r` | `jmp 0x18008cd95 @ 0x18008dde8` |
| 4 | `0x18008de9d` | scaffold | VMP-obfuscated | `rax=qword ptr [rip + 0x26a612]; rcx=rsi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x150c62b5; r` | `(no near branch)` |
| 5 | `0x18008e649` | scaffold | VMP-obfuscated | `rcx=rdi; rdx=qword ptr [rsp + 0x38]; r8=qword ptr [rsp + 0x50]; eax=ebx; r10=rsi` | `jg 0x18008e5ff @ 0x18008e655` |
| 6 | `0x18008e768` | FUNC | VMP-obfuscated | `rax=qword ptr [rip + 0x269d46]; rcx=rsi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x2bc54cb8; r` | `(no near branch)` |
| 7 | `0x18008f219` | scaffold | VMP-obfuscated | `r8=qword ptr [rip + 0x26928f]; rcx=rbx; eax=xor 0x2bc54cb8; r10=0xffffffffffffffff` | `(no near branch)` |
| 8 | `0x18008f334` | FUNC | VMP-obfuscated | `rax=qword ptr [rip + 0x26917a]; rcx=rsi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x2bc54cb8; r` | `(no near branch)` |
| 9 | `0x18008f44f` | FUNC | VMP-obfuscated | `rax=qword ptr [rip + 0x26905d]; rcx=rsi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x2bc54cb8; r` | `(no near branch)` |
| 10 | `0x18008f56c` | FUNC | VMP-obfuscated | `rax=qword ptr [rip + 0x268f42]; rcx=rsi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x2bc54cb8; r` | `(no near branch)` |
| 11 | `0x18008f6d9` | scaffold | VMP-obfuscated | `r8=qword ptr [rip + 0x268dcf]; rcx=rbx; eax=xor 0x2bc54cb8; r10=0xffffffffffffffff` | `(no near branch)` |
| 12 | `0x18008f7f6` | FUNC | VMP-obfuscated | `rax=qword ptr [rip + 0x268cb8]; rcx=rsi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x2bc54cb8; r` | `(no near branch)` |
| 13 | `0x18008f913` | FUNC | VMP-obfuscated | `rax=qword ptr [rip + 0x268b9b]; rcx=rsi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x2bc54cb8; r` | `(no near branch)` |
| 14 | `0x18008fa31` | FUNC | VMP-obfuscated | `rax=qword ptr [rip + 0x268a7b]; rcx=rsi; rdx=qword ptr [rsp + 0x38]; eax=xor 0x2bc54cb8; r` | `(no near branch)` |

### Per-site context windows (32 insns around each syscall)

#### Site 0: `0x18008db82` (VMP-SEH scaffold)

```asm
0x18008db36  4c8b442450            mov      r8, qword ptr [rsp + 0x50]
0x18008db3b  4889b424a0000000      mov      qword ptr [rsp + 0xa0], rsi
0x18008db43  4c89d6                mov      rsi, r10
0x18008db46  ff942430010000        call     qword ptr [rsp + 0x130]
0x18008db4d  4189c6                mov      r14d, eax
0x18008db50  488b8c24e0000000      mov      rcx, qword ptr [rsp + 0xe0]
0x18008db58  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008db5d  ff942428010000        call     qword ptr [rsp + 0x128]
0x18008db64  440fafb424f0000000    imul     r14d, dword ptr [rsp + 0xf0]
0x18008db6d  4433b424ec000000      xor      r14d, dword ptr [rsp + 0xec]
0x18008db75  4489f0                mov      eax, r14d
0x18008db78  4c8b742440            mov      r14, qword ptr [rsp + 0x40]
0x18008db7d  4989ea                mov      r10, rbp
0x18008db80  31d2                  xor      edx, edx
0x18008db82  0f05                  syscall    <-- syscall
0x18008db84  4989f2                mov      r10, rsi
0x18008db87  4c8d842490010000      lea      r8, [rsp + 0x190]
0x18008db8f  488b9424d0000000      mov      rdx, qword ptr [rsp + 0xd0]
0x18008db97  488bb424a0000000      mov      rsi, qword ptr [rsp + 0xa0]
0x18008db9f  3b842488000000        cmp      eax, dword ptr [rsp + 0x88]
0x18008dba6  0f8e5b1c0000          jle      0x18008f807
0x18008dbac  e9b3000000            jmp      0x18008dc64
0x18008dbb1  488b842448010000      mov      rax, qword ptr [rsp + 0x148]
```

#### Site 1: `0x18008dc36` (VMP-SEH scaffold)

```asm
0x18008dbea  41ffd1                call     r9
0x18008dbed  89c6                  mov      esi, eax
0x18008dbef  488b8c24e0000000      mov      rcx, qword ptr [rsp + 0xe0]
0x18008dbf7  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008dbfc  ff942450010000        call     qword ptr [rsp + 0x150]
0x18008dc03  0fafb424fc000000      imul     esi, dword ptr [rsp + 0xfc]
0x18008dc0b  33b424f4000000        xor      esi, dword ptr [rsp + 0xf4]
0x18008dc12  89f0                  mov      eax, esi
0x18008dc14  4c8d9424c0000000      lea      r10, [rsp + 0xc0]
0x18008dc1c  8b9424f8000000        mov      edx, dword ptr [rsp + 0xf8]
0x18008dc23  4531c0                xor      r8d, r8d
0x18008dc26  4531c9                xor      r9d, r9d
0x18008dc29  4883ec30              sub      rsp, 0x30
0x18008dc2d  48c744242800000000    mov      qword ptr [rsp + 0x28], 0
0x18008dc36  0f05                  syscall    <-- syscall
0x18008dc38  4883c430              add      rsp, 0x30
0x18008dc3c  4989ea                mov      r10, rbp
0x18008dc3f  4c8d842490010000      lea      r8, [rsp + 0x190]
0x18008dc47  488b9424d0000000      mov      rdx, qword ptr [rsp + 0xd0]
0x18008dc4f  488bb424a0000000      mov      rsi, qword ptr [rsp + 0xa0]
0x18008dc57  3b842488000000        cmp      eax, dword ptr [rsp + 0x88]
0x18008dc5e  0f8e861a0000          jle      0x18008f6ea
0x18008dc64  4889d8                mov      rax, rbx
```

#### Site 2: `0x18008dd0b` (VMP-SEH scaffold)

```asm
0x18008dccd  488b10                mov      rdx, qword ptr [rax]
0x18008dcd0  4c8b442450            mov      r8, qword ptr [rsp + 0x50]
0x18008dcd5  ffd6                  call     rsi
0x18008dcd7  89c3                  mov      ebx, eax
0x18008dcd9  4c89f1                mov      rcx, r14
0x18008dcdc  4c8b742440            mov      r14, qword ptr [rsp + 0x40]
0x18008dce1  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008dce6  ff942468010000        call     qword ptr [rsp + 0x168]
0x18008dced  0faf9c2404010000      imul     ebx, dword ptr [rsp + 0x104]
0x18008dcf5  339c2400010000        xor      ebx, dword ptr [rsp + 0x100]
0x18008dcfc  89d8                  mov      eax, ebx
0x18008dcfe  4c8b9424a0000000      mov      r10, qword ptr [rsp + 0xa0]
0x18008dd06  31d2                  xor      edx, edx
0x18008dd08  4531c0                xor      r8d, r8d
0x18008dd0b  0f05                  syscall    <-- syscall
0x18008dd0d  4c8d842490010000      lea      r8, [rsp + 0x190]
0x18008dd15  488b9424d0000000      mov      rdx, qword ptr [rsp + 0xd0]
0x18008dd1d  41b201                mov      r10b, 1
0x18008dd20  85c0                  test     eax, eax
0x18008dd22  4c8b4c2470            mov      r9, qword ptr [rsp + 0x70]
0x18008dd27  0f8496fdffff          je       0x18008dac3
0x18008dd2d  e92e170000            jmp      0x18008f460
0x18008dd32  f390                  pause    
```

#### Site 3: `0x18008dde6` (VMP-SEH scaffold)

```asm
0x18008ddab  ffd0                  call     rax
0x18008ddad  89c3                  mov      ebx, eax
0x18008ddaf  488b05c2a62600        mov      rax, qword ptr [rip + 0x26a6c2]
0x18008ddb6  482b442468            sub      rax, qword ptr [rsp + 0x68]
0x18008ddbb  4889f9                mov      rcx, rdi
0x18008ddbe  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008ddc3  ffd0                  call     rax
0x18008ddc5  4169ce63bf54e4        imul     ecx, r14d, 0xe454bf63
0x18008ddcc  81f144592d43          xor      ecx, 0x432d5944
0x18008ddd2  0fafcb                imul     ecx, ebx
0x18008ddd5  4169c6face92a4        imul     eax, r14d, 0xa492cefa
0x18008dddc  31c8                  xor      eax, ecx
0x18008ddde  35b5620c15            xor      eax, 0x150c62b5
0x18008dde3  4989f2                mov      r10, rsi
0x18008dde6  0f05                  syscall    <-- syscall
0x18008dde8  e9a8efffff            jmp      0x18008cd95
0x18008dded  488b9c24c0000000      mov      rbx, qword ptr [rsp + 0xc0]
0x18008ddf5  4885db                test     rbx, rbx
0x18008ddf8  0f84a1000000          je       0x18008de9f
0x18008ddfe  48b82992d043b26c37f7  movabs   rax, 0xf7376cb243d09229
0x18008de08  490fafc6              imul     rax, r14
0x18008de0c  488b0d35202700        mov      rcx, qword ptr [rip + 0x272035]
0x18008de13  48f7d8                neg      rax
```

#### Site 4: `0x18008de9d` (VMP-SEH scaffold)

```asm
0x18008de5c  4189c6                mov      r14d, eax
0x18008de5f  488b0512a62600        mov      rax, qword ptr [rip + 0x26a612]
0x18008de66  482b442468            sub      rax, qword ptr [rsp + 0x68]
0x18008de6b  4889f1                mov      rcx, rsi
0x18008de6e  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008de73  ffd0                  call     rax
0x18008de75  694c244063bf54e4      imul     ecx, dword ptr [rsp + 0x40], 0xe454bf63
0x18008de7d  81f144592d43          xor      ecx, 0x432d5944
0x18008de83  410fafce              imul     ecx, r14d
0x18008de87  4c8b742440            mov      r14, qword ptr [rsp + 0x40]
0x18008de8c  4169c6face92a4        imul     eax, r14d, 0xa492cefa
0x18008de93  31c8                  xor      eax, ecx
0x18008de95  35b5620c15            xor      eax, 0x150c62b5
0x18008de9a  4989da                mov      r10, rbx
0x18008de9d  0f05                  syscall    <-- syscall
0x18008de9f  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008dea8  49874710              xchg     qword ptr [r15 + 0x10], rax
0x18008deac  488b742460            mov      rsi, qword ptr [rsp + 0x60]
0x18008deb1  488b8600010000        mov      rax, qword ptr [rsi + 0x100]
0x18008deb8  488bac24a8000000      mov      rbp, qword ptr [rsp + 0xa8]
0x18008dec0  4831e8                xor      rax, rbp
0x18008dec3  49b862cac3aea4fb98e9  movabs   r8, 0xe998fba4aec3ca62
0x18008decd  4c31c0                xor      rax, r8
```

#### Site 5: `0x18008e649` (VMP-SEH scaffold)

```asm
0x18008e60f  498b0f                mov      rcx, qword ptr [r15]
0x18008e612  488b7d00              mov      rdi, qword ptr [rbp]
0x18008e616  498b1424              mov      rdx, qword ptr [r12]
0x18008e61a  4c8b442450            mov      r8, qword ptr [rsp + 0x50]
0x18008e61f  ff942490000000        call     qword ptr [rsp + 0x90]
0x18008e626  89c3                  mov      ebx, eax
0x18008e628  4889f9                mov      rcx, rdi
0x18008e62b  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008e630  41ffd6                call     r14
0x18008e633  0faf9c24a8000000      imul     ebx, dword ptr [rsp + 0xa8]
0x18008e63b  339c2498000000        xor      ebx, dword ptr [rsp + 0x98]
0x18008e642  89d8                  mov      eax, ebx
0x18008e644  4989f2                mov      r10, rsi
0x18008e647  31d2                  xor      edx, edx
0x18008e649  0f05                  syscall    <-- syscall
0x18008e64b  4c89ef                mov      rdi, r13
0x18008e64e  3b842488000000        cmp      eax, dword ptr [rsp + 0x88]
0x18008e655  7fa8                  jg       0x18008e5ff
0x18008e657  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008e660  4c8b4008              mov      r8, qword ptr [rax + 8]
0x18008e664  488d8c24d8110000      lea      rcx, [rsp + 0x11d8]
0x18008e66c  4929c8                sub      r8, rcx
0x18008e66f  31d2                  xor      edx, edx
```

#### Site 6: `0x18008e768` (FUNCTIONAL)

```asm
0x18008e729  89c3                  mov      ebx, eax
0x18008e72b  488b05469d2600        mov      rax, qword ptr [rip + 0x269d46]
0x18008e732  482b442468            sub      rax, qword ptr [rsp + 0x68]
0x18008e737  4889f1                mov      rcx, rsi
0x18008e73a  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008e73f  ffd0                  call     rax
0x18008e741  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008e748  81f19825fa00          xor      ecx, 0xfa2598
0x18008e74e  0fafcb                imul     ecx, ebx
0x18008e751  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008e758  31c8                  xor      eax, ecx
0x18008e75a  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008e75f  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008e766  89fa                  mov      edx, edi
0x18008e768  0f05                  syscall    <-- syscall
0x18008e76a  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008e771  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008e777  cd29                  int      0x29
0x18008e779  4c89e0                mov      rax, r12
0x18008e77c  49bc4bd5afd2d0b86b84  movabs   r12, 0x846bb8d0d2afd54b
0x18008e786  49b81e2706b7bb6c593c  movabs   r8, 0x3c596cbbb706271e
0x18008e790  48beffffffffffff0f00  movabs   rsi, 0xfffffffffffff
0x18008e79a  488ba8f8000000        mov      rbp, qword ptr [rax + 0xf8]
```

#### Site 7: `0x18008f219` (VMP-SEH scaffold)

```asm
0x18008f1d4  48b86e1bfc4ea4fd5929  movabs   rax, 0x2959fda44efc1b6e
0x18008f1de  490fafc6              imul     rax, r14
0x18008f1e2  4c8b058f922600        mov      r8, qword ptr [rip + 0x26928f]
0x18008f1e9  4929c0                sub      r8, rax
0x18008f1ec  4889d9                mov      rcx, rbx
0x18008f1ef  41ffd0                call     r8
0x18008f1f2  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008f1f9  81f19825fa00          xor      ecx, 0xfa2598
0x18008f1ff  0fafce                imul     ecx, esi
0x18008f202  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008f209  31c8                  xor      eax, ecx
0x18008f20b  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008f210  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008f217  89fa                  mov      edx, edi
0x18008f219  0f05                  syscall    <-- syscall
0x18008f21b  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008f222  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008f228  cd29                  int      0x29
0x18008f22a  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008f233  4c8b4008              mov      r8, qword ptr [rax + 8]
0x18008f237  488d8c24d8110000      lea      rcx, [rsp + 0x11d8]
0x18008f23f  4929c8                sub      r8, rcx
0x18008f242  31d2                  xor      edx, edx
```

#### Site 8: `0x18008f334` (FUNCTIONAL)

```asm
0x18008f2f5  89c3                  mov      ebx, eax
0x18008f2f7  488b057a912600        mov      rax, qword ptr [rip + 0x26917a]
0x18008f2fe  482b442468            sub      rax, qword ptr [rsp + 0x68]
0x18008f303  4889f1                mov      rcx, rsi
0x18008f306  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008f30b  ffd0                  call     rax
0x18008f30d  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008f314  81f19825fa00          xor      ecx, 0xfa2598
0x18008f31a  0fafcb                imul     ecx, ebx
0x18008f31d  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008f324  31c8                  xor      eax, ecx
0x18008f326  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008f32b  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008f332  89fa                  mov      edx, edi
0x18008f334  0f05                  syscall    <-- syscall
0x18008f336  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008f33d  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008f343  cd29                  int      0x29
0x18008f345  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008f34e  4c8b4008              mov      r8, qword ptr [rax + 8]
0x18008f352  488d8c24d8110000      lea      rcx, [rsp + 0x11d8]
0x18008f35a  4929c8                sub      r8, rcx
0x18008f35d  31d2                  xor      edx, edx
```

#### Site 9: `0x18008f44f` (FUNCTIONAL)

```asm
0x18008f412  89c3                  mov      ebx, eax
0x18008f414  488b055d902600        mov      rax, qword ptr [rip + 0x26905d]
0x18008f41b  4c29e0                sub      rax, r12
0x18008f41e  4889f1                mov      rcx, rsi
0x18008f421  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008f426  ffd0                  call     rax
0x18008f428  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008f42f  81f19825fa00          xor      ecx, 0xfa2598
0x18008f435  0fafcb                imul     ecx, ebx
0x18008f438  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008f43f  31c8                  xor      eax, ecx
0x18008f441  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008f446  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008f44d  89fa                  mov      edx, edi
0x18008f44f  0f05                  syscall    <-- syscall
0x18008f451  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008f458  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008f45e  cd29                  int      0x29
0x18008f460  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008f469  4c8b4008              mov      r8, qword ptr [rax + 8]
0x18008f46d  488d8c24d8110000      lea      rcx, [rsp + 0x11d8]
0x18008f475  4929c8                sub      r8, rcx
0x18008f478  31d2                  xor      edx, edx
```

#### Site 10: `0x18008f56c` (FUNCTIONAL)

```asm
0x18008f52d  89c3                  mov      ebx, eax
0x18008f52f  488b05428f2600        mov      rax, qword ptr [rip + 0x268f42]
0x18008f536  482b442468            sub      rax, qword ptr [rsp + 0x68]
0x18008f53b  4889f1                mov      rcx, rsi
0x18008f53e  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008f543  ffd0                  call     rax
0x18008f545  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008f54c  81f19825fa00          xor      ecx, 0xfa2598
0x18008f552  0fafcb                imul     ecx, ebx
0x18008f555  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008f55c  31c8                  xor      eax, ecx
0x18008f55e  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008f563  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008f56a  89fa                  mov      edx, edi
0x18008f56c  0f05                  syscall    <-- syscall
0x18008f56e  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008f575  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008f57b  cd29                  int      0x29
0x18008f57d  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008f586  4c8b4008              mov      r8, qword ptr [rax + 8]
0x18008f58a  488d8c24d8110000      lea      rcx, [rsp + 0x11d8]
0x18008f592  4929c8                sub      r8, rcx
0x18008f595  31d2                  xor      edx, edx
```

#### Site 11: `0x18008f6d9` (VMP-SEH scaffold)

```asm
0x18008f694  48b86e1bfc4ea4fd5929  movabs   rax, 0x2959fda44efc1b6e
0x18008f69e  490fafc6              imul     rax, r14
0x18008f6a2  4c8b05cf8d2600        mov      r8, qword ptr [rip + 0x268dcf]
0x18008f6a9  4929c0                sub      r8, rax
0x18008f6ac  4889d9                mov      rcx, rbx
0x18008f6af  41ffd0                call     r8
0x18008f6b2  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008f6b9  81f19825fa00          xor      ecx, 0xfa2598
0x18008f6bf  0fafce                imul     ecx, esi
0x18008f6c2  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008f6c9  31c8                  xor      eax, ecx
0x18008f6cb  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008f6d0  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008f6d7  89fa                  mov      edx, edi
0x18008f6d9  0f05                  syscall    <-- syscall
0x18008f6db  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008f6e2  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008f6e8  cd29                  int      0x29
0x18008f6ea  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008f6f3  4c8b4008              mov      r8, qword ptr [rax + 8]
0x18008f6f7  488d8c24d8110000      lea      rcx, [rsp + 0x11d8]
0x18008f6ff  4929c8                sub      r8, rcx
0x18008f702  31d2                  xor      edx, edx
```

#### Site 12: `0x18008f7f6` (FUNCTIONAL)

```asm
0x18008f7b7  89c3                  mov      ebx, eax
0x18008f7b9  488b05b88c2600        mov      rax, qword ptr [rip + 0x268cb8]
0x18008f7c0  482b442468            sub      rax, qword ptr [rsp + 0x68]
0x18008f7c5  4889f1                mov      rcx, rsi
0x18008f7c8  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008f7cd  ffd0                  call     rax
0x18008f7cf  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008f7d6  81f19825fa00          xor      ecx, 0xfa2598
0x18008f7dc  0fafcb                imul     ecx, ebx
0x18008f7df  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008f7e6  31c8                  xor      eax, ecx
0x18008f7e8  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008f7ed  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008f7f4  89fa                  mov      edx, edi
0x18008f7f6  0f05                  syscall    <-- syscall
0x18008f7f8  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008f7ff  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008f805  cd29                  int      0x29
0x18008f807  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008f810  4c8b4008              mov      r8, qword ptr [rax + 8]
0x18008f814  488d8c24d8110000      lea      rcx, [rsp + 0x11d8]
0x18008f81c  4929c8                sub      r8, rcx
0x18008f81f  31d2                  xor      edx, edx
```

#### Site 13: `0x18008f913` (FUNCTIONAL)

```asm
0x18008f8d4  89c3                  mov      ebx, eax
0x18008f8d6  488b059b8b2600        mov      rax, qword ptr [rip + 0x268b9b]
0x18008f8dd  482b442468            sub      rax, qword ptr [rsp + 0x68]
0x18008f8e2  4889f1                mov      rcx, rsi
0x18008f8e5  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008f8ea  ffd0                  call     rax
0x18008f8ec  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008f8f3  81f19825fa00          xor      ecx, 0xfa2598
0x18008f8f9  0fafcb                imul     ecx, ebx
0x18008f8fc  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008f903  31c8                  xor      eax, ecx
0x18008f905  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008f90a  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008f911  89fa                  mov      edx, edi
0x18008f913  0f05                  syscall    <-- syscall
0x18008f915  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008f91c  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008f922  cd29                  int      0x29
0x18008f924  65488b042530000000    mov      rax, qword ptr gs:[0x30]
0x18008f92d  4c8b4008              mov      r8, qword ptr [rax + 8]
0x18008f931  488d8c24d8110000      lea      rcx, [rsp + 0x11d8]
0x18008f939  4929c8                sub      r8, rcx
0x18008f93c  31d2                  xor      edx, edx
```

#### Site 14: `0x18008fa31` (FUNCTIONAL)

```asm
0x18008f9f4  89c3                  mov      ebx, eax
0x18008f9f6  488b057b8a2600        mov      rax, qword ptr [rip + 0x268a7b]
0x18008f9fd  4c29e0                sub      rax, r12
0x18008fa00  4889f1                mov      rcx, rsi
0x18008fa03  488b542438            mov      rdx, qword ptr [rsp + 0x38]
0x18008fa08  ffd0                  call     rax
0x18008fa0a  4169ce49c674cc        imul     ecx, r14d, 0xcc74c649
0x18008fa11  81f19825fa00          xor      ecx, 0xfa2598
0x18008fa17  0fafcb                imul     ecx, ebx
0x18008fa1a  4169c60bffb6a1        imul     eax, r14d, 0xa1b6ff0b
0x18008fa21  31c8                  xor      eax, ecx
0x18008fa23  35b84cc52b            xor      eax, 0x2bc54cb8
0x18008fa28  49c7c2ffffffff        mov      r10, 0xffffffffffffffff
0x18008fa2f  89fa                  mov      edx, edi
0x18008fa31  0f05                  syscall    <-- syscall
0x18008fa33  4169ce17ebbfcc        imul     ecx, r14d, 0xccbfeb17
0x18008fa3a  81f17dfa4808          xor      ecx, 0x848fa7d
0x18008fa40  cd29                  int      0x29
```

## 4. Raise/Continue pairing (functional NtContinue -> preceding synth-raise)

Each functional `NtContinue` is paired with the nearest *preceding* syscall site inside the fn body (<0x200 bytes). Under VMP a typical SEH gadget is `NtRaiseException` -> OS unwinds via vectored/__try -> the fn re-enters and the handler fires `NtContinue(CONTEXT,FALSE)`.

| continue_site | nearest preceding syscall | distance |
|---|---|---:|
| `0x18008e768` | `0x18008e649` | `0x11f` |
| `0x18008f334` | `0x18008f219` | `0x11b` |
| `0x18008f44f` | `0x18008f334` | `0x11b` |
| `0x18008f56c` | `0x18008f44f` | `0x11d` |
| `0x18008f7f6` | `0x18008f6d9` | `0x11d` |
| `0x18008f913` | `0x18008f7f6` | `0x11d` |
| `0x18008fa31` | `0x18008f913` | `0x11e` |

## 5. Callers of 0x18008ccd2

- **Direct `E8` (near-call) callers of entry `0x18008ccd2`: `0`**
- `E9` (tail-call jmp) callers of entry: `0`
- qword-pointer references (`.rdata/.data/.pdata`) to entry: `0`
- `movabs r64, imm64` referencing fn body: `0`
- `E8` landing anywhere inside fn body (`0x18008ccd2..0x18008fa42`): `0` (external: `0`)
- `E9` landing anywhere inside fn body: `15` (external: `0`, **internal flattening jumps**: `15`)

### Internal control-flow-flattening E9 jumps (within fn body)

| from_va | to_va | +offset |
|---|---|---:|
| `0x18008cd98` | `0x18008d00e` | `+0x33c` |
| `0x18008d392` | `0x18008d4cf` | `+0x7fd` |
| `0x18008d4ac` | `0x18008cd95` | `+0xc3` |
| `0x18008d4c3` | `0x18008d777` | `+0xaa5` |
| `0x18008d645` | `0x18008d772` | `+0xaa0` |
| `0x18008dae0` | `0x18008dded` | `+0x111b` |
| `0x18008dbac` | `0x18008dc64` | `+0xf92` |
| `0x18008dd2d` | `0x18008f460` | `+0x278e` |
| `0x18008dd39` | `0x18008dac3` | `+0xdf1` |
| `0x18008dde8` | `0x18008cd95` | `+0xc3` |
| `0x18008e91c` | `0x18008ed5d` | `+0x208b` |
| `0x18008ea6a` | `0x18008ed1e` | `+0x204c` |
| `0x18008ee08` | `0x18008efac` | `+0x22da` |
| `0x18008eff1` | `0x18008d4b6` | `+0x7e4` |
| `0x18008f0b3` | `0x18008d00e` | `+0x33c` |

## 6. Semantic role

Internal syscall count: **15**, functional `NtContinue`-class: **7**. The functional sites all share XOR mask `0x2bc54cb8` in the Stage 21 SSN const-fold, meaning the same obfuscated SSN is written to `eax` just before every `syscall` - consistent with repeated invocation of the **same Nt* number** inside this fn.  Under the EAC VMP scheme, that number is almost always `NtContinue` (SSN 0x43 on Win10/11), because it is the canonical VMP-exit primitive: raise an exception via `NtRaiseException` (or `int 2eh`), let the OS dispatch into an SEH handler installed earlier by `RtlInstallFunctionTableCallback`, then have the handler call `NtContinue(CONTEXT,FALSE)` to resume at an obfuscation-chosen target.

**Verdict:** `VMP VM-bytecode executor / self-dispatched SEH router - fn has zero direct E8/E9/qword/movabs references anywhere in the image; it is reached ONLY through indirect VMP-VM dispatch (or via a .pdata-registered SEH frame unwind), and is entirely driven by its own 11.6KB of internal control-flow-flattened basic blocks (15 internal E9 jumps) plus the 7 raise/continue syscall gadgets`.

The 7 raise/continue pairs inside this fn form a *chained* exception dispatcher: each pair consists of a preceding SSN-rewrite + `syscall` (effectively `NtRaiseException`) that deliberately throws a controlled exception, which is caught by the fn's own `.pdata` RUNTIME_FUNCTION-registered handler (installed indirectly via VMP's static unwind tables).  The handler then falls through into the next block's `NtContinue` which restores a doctored CONTEXT - this is the classic **VMP SEH-based control-flow flattening gadget**, repeated 7x so that each basic block of the obfuscated original code is stitched together only by going through the kernel.

Caller profile above tells us *scope*: a central router with many callers is bdll's universal exception-escape; a router with ~0 direct callers is instead an internal VMP VM bytecode sub-handler reached only by the VMP interpreter's indirect dispatch.
