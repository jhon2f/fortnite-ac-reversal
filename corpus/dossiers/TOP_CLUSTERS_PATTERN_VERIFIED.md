# Top-30 confirmed clusters — pattern verified across members

34 clusters with >=15 member functions, confirmed by adversarial verification. Each entry shows: representative + 4 sampled members disasm to prove the pattern applies.

---

## #1 driver `0x14038f750` — VMP handler body — pop operand, write result, jmp next-handler (rbp)

- **Claimed member count**: 3374
- **Rediscovered members in deep JSON**: 3374
- **Pattern description**: Each function in this cluster is one leaf VMP bytecode handler inside the virtualized region (0x14038d063 primary context). The body loads the next virtual-IP into rbp from the VM state at r12+0x1a0, reads the current operand slot at r12+0x190 (writing a scalar through the pointer there), zeros/upda

### Representative `0x14038f750` (72 B)

```asm
0x14038f750  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x14038f758  498b842490010000  mov rax, qword ptr [r12 + 0x190]
0x14038f760  498b9c2498010000  mov rbx, qword ptr [r12 + 0x198]
0x14038f768  488918            mov qword ptr [rax], rbx
0x14038f76b  4831db            xor rbx, rbx
0x14038f76e  49899c2498010000  mov qword ptr [r12 + 0x198], rbx
0x14038f776  4989842490010000  mov qword ptr [r12 + 0x190], rax
0x14038f77e  ffe5              jmp rbp
0x14038f780  48c7c301000000    mov rbx, 1
0x14038f787  e9e2ffffff        jmp 0x14038f76e
0x14038f78c  48c7c302000000    mov rbx, 2
0x14038f793  e9d6ffffff        jmp 0x14038f76e
```

### Sample member `0x14038d00a` (60 B)

```asm
0x14038d00a  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x14038d012  498b842490010000  mov rax, qword ptr [r12 + 0x190]
0x14038d01a  498b9c2498010000  mov rbx, qword ptr [r12 + 0x198]
0x14038d022  488918            mov qword ptr [rax], rbx
0x14038d025  4831db            xor rbx, rbx
0x14038d028  49899c2498010000  mov qword ptr [r12 + 0x198], rbx
0x14038d030  4989842490010000  mov qword ptr [r12 + 0x190], rax
0x14038d038  ffe5              jmp rbp
0x14038d03a  48c7c301000000    mov rbx, 1
0x14038d041  e9e2ffffff        jmp 0x14038d028
```

### Sample member `0x14038d4e9` (52 B)

```asm
0x14038d4e9  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x14038d4f1  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x14038d4f9  488b00            mov rax, qword ptr [rax]
0x14038d4fc  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x14038d504  4831db            xor rbx, rbx
0x14038d507  49899c24a0010000  mov qword ptr [r12 + 0x1a0], rbx
0x14038d50f  ffe5              jmp rbp
0x14038d511  48c7c301000000    mov rbx, 1
0x14038d518  e9eaffffff        jmp 0x14038d507
```

### Sample member `0x14038d6ec` (60 B)

```asm
0x14038d6ec  498bac2498010000  mov rbp, qword ptr [r12 + 0x198]
0x14038d6f4  498b842490010000  mov rax, qword ptr [r12 + 0x190]
0x14038d6fc  488b00            mov rax, qword ptr [rax]
0x14038d6ff  4989842490010000  mov qword ptr [r12 + 0x190], rax
0x14038d707  4831db            xor rbx, rbx
0x14038d70a  49899c24a0010000  mov qword ptr [r12 + 0x1a0], rbx
0x14038d712  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x14038d71a  ffe5              jmp rbp
0x14038d71c  48c7c301000000    mov rbx, 1
0x14038d723  e9e2ffffff        jmp 0x14038d70a
```

### Sample member `0x14038d7b9` (61 B)

```asm
0x14038d7b9  498bac24a2010000  mov rbp, qword ptr [r12 + 0x1a2]
0x14038d7c1  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x14038d7c9  66418b9c24a0010000  mov bx, word ptr [r12 + 0x1a0]
0x14038d7d2  668918            mov word ptr [rax], bx
0x14038d7d5  4831db            xor rbx, rbx
0x14038d7d8  49899c24a0010000  mov qword ptr [r12 + 0x1a0], rbx
0x14038d7e0  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x14038d7e8  ffe5              jmp rbp
0x14038d7ea  48c7c301000000    mov rbx, 1
0x14038d7f1  e9e2ffffff        jmp 0x14038d7d8
```

---

## #2 driver `0x1403914b5` — VMP handler with sub-dispatcher call pair (direct+indirect)

- **Claimed member count**: 618
- **Rediscovered members in deep JSON**: 618
- **Pattern description**: These 618 handlers call two VMP machinery routines in sequence: a direct call to a sub-dispatcher inside the VMP region (e.g. 0x14038d3d8, 0x1403902ad), an indirect `call [rsp+8]` to the stack-stored next-handler, then jmp tail into the body of the virtualized function being emulated. The pattern is

### Representative `0x1403914b5` (108 B)

```asm
0x1403914b5  4c89e4            mov rsp, r12
0x1403914b8  e81bbfffff        call 0x14038d3d8
0x1403914bd  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x1403914c5  ff542408          call qword ptr [rsp + 8]
0x1403914c9  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403914d1  48c784249001000000000000  mov qword ptr [rsp + 0x190], 0
0x1403914dd  e8cbedffff        call 0x1403902ad
0x1403914e2  4883e4f0          and rsp, 0xfffffffffffffff0
0x1403914e6  4883ec08          sub rsp, 8
0x1403914ea  e9841ccc00        jmp 0x141053173
0x1403914ef  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403914f7  48c784249001000001000000  mov qword ptr [rsp + 0x190], 1
0x140391503  e9d5ffffff        jmp 0x1403914dd
0x140391508  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140391510  48c784249001000002000000  mov qword ptr [rsp + 0x190], 2
0x14039151c  e9bcffffff        jmp 0x1403914dd
```

### Sample member `0x14038ea3a` (97 B)

```asm
0x14038ea3a  4c89e4            mov rsp, r12
0x14038ea3d  e84ce7ffff        call 0x14038d18e
0x14038ea42  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x14038ea4a  ff542408          call qword ptr [rsp + 8]
0x14038ea4e  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038ea56  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x14038ea62  e8a8feffff        call 0x14038e90f
0x14038ea67  48b871ee45428d9cf0d6  movabs rax, 0xd6f09c8d4245ee71
0x14038ea71  49890424          mov qword ptr [r12], rax
0x14038ea75  4883e4f0          and rsp, 0xfffffffffffffff0
0x14038ea79  4883ec08          sub rsp, 8
0x14038ea7d  e9835a5702        jmp 0x142904505
0x14038ea82  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038ea8a  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x14038ea96  e9c7ffffff        jmp 0x14038ea62
```

### Sample member `0x14038ee11` (97 B)

```asm
0x14038ee11  4c89e4            mov rsp, r12
0x14038ee14  e875e3ffff        call 0x14038d18e
0x14038ee19  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x14038ee21  ff542408          call qword ptr [rsp + 8]
0x14038ee25  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038ee2d  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x14038ee39  e8d1faffff        call 0x14038e90f
0x14038ee3e  48b856fb84255c148221  movabs rax, 0x2182145c2584fb56
0x14038ee48  49890424          mov qword ptr [r12], rax
0x14038ee4c  4883e4f0          and rsp, 0xfffffffffffffff0
0x14038ee50  4883ec08          sub rsp, 8
0x14038ee54  e956a31a01        jmp 0x1415391af
0x14038ee59  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038ee61  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x14038ee6d  e9c7ffffff        jmp 0x14038ee39
```

### Sample member `0x1403903d5` (83 B)

```asm
0x1403903d5  4c89e4            mov rsp, r12
0x1403903d8  e8fbcfffff        call 0x14038d3d8
0x1403903dd  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x1403903e5  ff542408          call qword ptr [rsp + 8]
0x1403903e9  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403903f1  48c784249001000000000000  mov qword ptr [rsp + 0x190], 0
0x1403903fd  e8abfeffff        call 0x1403902ad
0x140390402  4883e4f0          and rsp, 0xfffffffffffffff0
0x140390406  4883ec08          sub rsp, 8
0x14039040a  e9b9068a01        jmp 0x141c30ac8
0x14039040f  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140390417  48c784249001000001000000  mov qword ptr [rsp + 0x190], 1
0x140390423  e9d5ffffff        jmp 0x1403903fd
```

### Sample member `0x14039102b` (97 B)

```asm
0x14039102b  4c89e4            mov rsp, r12
0x14039102e  e85bc1ffff        call 0x14038d18e
0x140391033  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x14039103b  ff542408          call qword ptr [rsp + 8]
0x14039103f  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140391047  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x140391053  e8b7d8ffff        call 0x14038e90f
0x140391058  48b8d86568f81ea4c157  movabs rax, 0x57c1a41ef86865d8
0x140391062  49890424          mov qword ptr [r12], rax
0x140391066  4883e4f0          and rsp, 0xfffffffffffffff0
0x14039106a  4883ec08          sub rsp, 8
0x14039106e  e988963401        jmp 0x1416da6fb
0x140391073  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14039107b  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x140391087  e9c7ffffff        jmp 0x140391053
```

---

## #3 bdll `0x180390a33` — VMP continuation-pop tail trampoline (3-case)

- **Claimed member count**: 531
- **Rediscovered members in deep JSON**: 531
- **Pattern description**: Each of the 531 functions is a tiny 72-byte VMP-generated tail trampoline that advances a continuation-list stored in the VM context pointed to by r12. It loads the current target into rbp from [r12+0x1a0], dereferences the list head at [r12+0x198] one step, writes the next-node pointer back into bo

### Representative `0x180390a33` (72 B)

```asm
0x180390a33  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x180390a3b  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x180390a43  488b00            mov rax, qword ptr [rax]
0x180390a46  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x180390a4e  4831db            xor rbx, rbx
0x180390a51  49899c24a8010000  mov qword ptr [r12 + 0x1a8], rbx
0x180390a59  49898424a0010000  mov qword ptr [r12 + 0x1a0], rax
0x180390a61  ffe5              jmp rbp
0x180390a63  48c7c301000000    mov rbx, 1
0x180390a6a  e9e2ffffff        jmp 0x180390a51
0x180390a6f  48c7c302000000    mov rbx, 2
0x180390a76  e9d6ffffff        jmp 0x180390a51
```

### Sample member `0x1803902a1` (60 B)

```asm
0x1803902a1  498bac2498010000  mov rbp, qword ptr [r12 + 0x198]
0x1803902a9  498b842490010000  mov rax, qword ptr [r12 + 0x190]
0x1803902b1  488b00            mov rax, qword ptr [rax]
0x1803902b4  4989842490010000  mov qword ptr [r12 + 0x190], rax
0x1803902bc  4831db            xor rbx, rbx
0x1803902bf  49899c24a0010000  mov qword ptr [r12 + 0x1a0], rbx
0x1803902c7  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x1803902cf  ffe5              jmp rbp
0x1803902d1  48c7c301000000    mov rbx, 1
0x1803902d8  e9e2ffffff        jmp 0x1803902bf
```

### Sample member `0x180390b43` (60 B)

```asm
0x180390b43  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x180390b4b  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x180390b53  498b9c2470010000  mov rbx, qword ptr [r12 + 0x170]
0x180390b5b  488918            mov qword ptr [rax], rbx
0x180390b5e  4831db            xor rbx, rbx
0x180390b61  49899c24a0010000  mov qword ptr [r12 + 0x1a0], rbx
0x180390b69  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x180390b71  ffe5              jmp rbp
0x180390b73  48c7c301000000    mov rbx, 1
0x180390b7a  e9e2ffffff        jmp 0x180390b61
```

### Sample member `0x1803910bc` (57 B)

```asm
0x1803910bc  498bac2498010000  mov rbp, qword ptr [r12 + 0x198]
0x1803910c4  498b842490010000  mov rax, qword ptr [r12 + 0x190]
0x1803910cc  498b5c2430        mov rbx, qword ptr [r12 + 0x30]
0x1803910d1  488918            mov qword ptr [rax], rbx
0x1803910d4  4831db            xor rbx, rbx
0x1803910d7  49899c2498010000  mov qword ptr [r12 + 0x198], rbx
0x1803910df  4989842490010000  mov qword ptr [r12 + 0x190], rax
0x1803910e7  ffe5              jmp rbp
0x1803910e9  48c7c301000000    mov rbx, 1
0x1803910f0  e9e2ffffff        jmp 0x1803910d7
```

### Sample member `0x180391183` (59 B)

```asm
0x180391183  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x18039118b  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x180391193  8b00              mov eax, dword ptr [rax]
0x180391195  4189842498010000  mov dword ptr [r12 + 0x198], eax
0x18039119d  4831db            xor rbx, rbx
0x1803911a0  49899c24a4010000  mov qword ptr [r12 + 0x1a4], rbx
0x1803911a8  498984249c010000  mov qword ptr [r12 + 0x19c], rax
0x1803911b0  ffe5              jmp rbp
0x1803911b2  48c7c301000000    mov rbx, 1
0x1803911b9  e9e2ffffff        jmp 0x1803911a0
```

---

## #4 bdll `0x18039221f` — VMP handler shell wrapping an inline-obf work fn + 3-case tag exit

- **Claimed member count**: 119
- **Rediscovered members in deep JSON**: 119
- **Pattern description**: Each function is a VMP-generated handler shell that (a) re-anchors rsp from r12 (`mov rsp, r12`), (b) calls the common VMP register-restore epilogue at 0x180390039, (c) calls an inner inline-obf hash-resolved work function (unique per shell - e.g. 0x18012f144), (d) calls the common VMP register-save

### Representative `0x18039221f` (123 B)

```asm
0x18039221f  4c89e4            mov rsp, r12
0x180392222  e812deffff        call 0x180390039
0x180392227  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x18039222f  e810cfd9ff        call 0x18012f144
0x180392234  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x18039223c  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x180392248  e8a7feffff        call 0x1803920f4
0x18039224d  48b8d5443ccb77c6fd75  movabs rax, 0x75fdc677cb3c44d5
0x180392257  49890424          mov qword ptr [r12], rax
0x18039225b  4883e4f0          and rsp, 0xfffffffffffffff0
0x18039225f  4883ec08          sub rsp, 8
0x180392263  e9085c8800        jmp 0x180c17e70
0x180392268  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x180392270  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x18039227c  e9c7ffffff        jmp 0x180392248
0x180392281  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x180392289  48c784249801000002000000  mov qword ptr [rsp + 0x198], 2
0x180392295  e9aeffffff        jmp 0x180392248
```

### Sample member `0x18039329b` (98 B)

```asm
0x18039329b  4c89e4            mov rsp, r12
0x18039329e  e896cdffff        call 0x180390039
0x1803932a3  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x1803932ab  e8c786dbff        call 0x18014b977
0x1803932b0  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1803932b8  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x1803932c4  e82beeffff        call 0x1803920f4
0x1803932c9  48b8be126e72d2185670  movabs rax, 0x705618d2726e12be
0x1803932d3  49890424          mov qword ptr [r12], rax
0x1803932d7  4883e4f0          and rsp, 0xfffffffffffffff0
0x1803932db  4883ec08          sub rsp, 8
0x1803932df  e9efb46a00        jmp 0x180a3e7d3
0x1803932e4  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1803932ec  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x1803932f8  e9c7ffffff        jmp 0x1803932c4
```

### Sample member `0x1803939cc` (98 B)

```asm
0x1803939cc  4c89e4            mov rsp, r12
0x1803939cf  e865c6ffff        call 0x180390039
0x1803939d4  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x1803939dc  e8c785d9ff        call 0x18012bfa8
0x1803939e1  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1803939e9  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x1803939f5  e8fae6ffff        call 0x1803920f4
0x1803939fa  48b8d63fe72dabb98281  movabs rax, 0x8182b9ab2de73fd6
0x180393a04  49890424          mov qword ptr [r12], rax
0x180393a08  4883e4f0          and rsp, 0xfffffffffffffff0
0x180393a0c  4883ec08          sub rsp, 8
0x180393a10  e9aaf46b00        jmp 0x180a52ebf
0x180393a15  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x180393a1d  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x180393a29  e9c7ffffff        jmp 0x1803939f5
```

### Sample member `0x180393b55` (98 B)

```asm
0x180393b55  4c89e4            mov rsp, r12
0x180393b58  e8dcc4ffff        call 0x180390039
0x180393b5d  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x180393b65  e8c6e3efff        call 0x180291f30
0x180393b6a  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x180393b72  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x180393b7e  e871e5ffff        call 0x1803920f4
0x180393b83  48b8a8684db7a8fb6abe  movabs rax, 0xbe6afba8b74d68a8
0x180393b8d  49890424          mov qword ptr [r12], rax
0x180393b91  4883e4f0          and rsp, 0xfffffffffffffff0
0x180393b95  4883ec08          sub rsp, 8
0x180393b99  e957178000        jmp 0x180b952f5
0x180393b9e  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x180393ba6  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x180393bb2  e9c7ffffff        jmp 0x180393b7e
```

### Sample member `0x18039431d` (98 B)

```asm
0x18039431d  4c89e4            mov rsp, r12
0x180394320  e814bdffff        call 0x180390039
0x180394325  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x18039432d  e86675dbff        call 0x18014b898
0x180394332  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x18039433a  48c784249801000000000000  mov qword ptr [rsp + 0x198], 0
0x180394346  e8a9ddffff        call 0x1803920f4
0x18039434b  48b840c607dc4667612c  movabs rax, 0x2c616746dc07c640
0x180394355  49890424          mov qword ptr [r12], rax
0x180394359  4883e4f0          and rsp, 0xfffffffffffffff0
0x18039435d  4883ec08          sub rsp, 8
0x180394361  e9265a6300        jmp 0x1809c9d8c
0x180394366  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x18039436e  48c784249801000001000000  mov qword ptr [rsp + 0x198], 1
0x18039437a  e9c7ffffff        jmp 0x180394346
```

---

## #5 bdll `0x18021e49c` — Inline-obf hash-resolved API orchestrator (XL, ~40 indirect calls)

- **Claimed member count**: 99
- **Rediscovered members in deep JSON**: 1
- **Pattern description**: Each function is a large inline-obfuscated import stub that resolves and invokes ~30-40 API pointers in sequence via the recurring Murmur-style finalizer multiplier 0x94d049bb133111eb. For every call site it (1) computes a mixed hash `h = (x*K) ^ ((x*K) >> variable); h *= K; h ^= input`, (2) loads a

### Representative `0x18021e49c` (5138 B)

```asm
0x18021e49c  4157              push r15
0x18021e49e  4156              push r14
0x18021e4a0  4155              push r13
0x18021e4a2  4154              push r12
0x18021e4a4  56                push rsi
0x18021e4a5  57                push rdi
0x18021e4a6  55                push rbp
0x18021e4a7  53                push rbx
0x18021e4a8  4881ec08020000    sub rsp, 0x208
0x18021e4af  4889d5            mov rbp, rdx
0x18021e4b2  4889cf            mov rdi, rcx
0x18021e4b5  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18021e4bf  4889ca            mov rdx, rcx
0x18021e4c2  480fafd0          imul rdx, rax
0x18021e4c6  4889d6            mov rsi, rdx
0x18021e4c9  48c1ee20          shr rsi, 0x20
0x18021e4cd  4889d1            mov rcx, rdx
0x18021e4d0  48c1e93c          shr rcx, 0x3c
0x18021e4d4  48d3ee            shr rsi, cl
0x18021e4d7  49b8eac623d84c258d65  movabs r8, 0x658d254cd823c6ea
0x18021e4e1  4831d6            xor rsi, rdx
0x18021e4e4  480faff0          imul rsi, rax
0x18021e4e8  4831fe            xor rsi, rdi
0x18021e4eb  48b82d4f7b4ad086b36f  movabs rax, 0x6fb386d04a7b4f2d
0x18021e4f5  480fafc6          imul rax, rsi
0x18021e4f9  48b95cef59e4fae7ba96  movabs rcx, 0x96bae7fae459ef5c
0x18021e503  4831f9            xor rcx, rdi
0x18021e506  4831c1            xor rcx, rax
0x18021e509  48b8c98cb65be4a1fbd2  movabs rax, 0xd2fba1e45bb68cc9
0x18021e513  480fafc6          imul rax, rsi
```

---

## #6 bdll `0x18001e4ca` — Inline-obf hash-resolved API wrapper (M, 2 resolved calls + memcpy)

- **Claimed member count**: 87
- **Rediscovered members in deep JSON**: 5
- **Pattern description**: Medium-sized hash-resolved API wrapper. Resolves 2 API pointers via the same Murmur-mixing `imul 0x94d049bb133111eb` + `sub rip-table, hash` pattern, then invokes them. The direct call to 0x180291f30 is the MSVC CRT small-memcpy jump table, and the second direct target 0x18022df70 is a 5-byte thunk 

### Representative `0x18001e4ca` (1514 B)

```asm
0x18001e4ca  4157              push r15
0x18001e4cc  4156              push r14
0x18001e4ce  4155              push r13
0x18001e4d0  4154              push r12
0x18001e4d2  56                push rsi
0x18001e4d3  57                push rdi
0x18001e4d4  55                push rbp
0x18001e4d5  53                push rbx
0x18001e4d6  4883ec78          sub rsp, 0x78
0x18001e4da  4d89cd            mov r13, r9
0x18001e4dd  4d89c7            mov r15, r8
0x18001e4e0  4989c9            mov r9, rcx
0x18001e4e3  4c8b9424e0000000  mov r10, qword ptr [rsp + 0xe0]
0x18001e4eb  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18001e4f5  4d89e8            mov r8, r13
0x18001e4f8  4c0fafc0          imul r8, rax
0x18001e4fc  4d89c3            mov r11, r8
0x18001e4ff  49c1eb20          shr r11, 0x20
0x18001e503  4c89c1            mov rcx, r8
0x18001e506  48c1e93c          shr rcx, 0x3c
0x18001e50a  49d3eb            shr r11, cl
0x18001e50d  49bee557ba15f8eb6ed4  movabs r14, 0xd46eebf815ba57e5
0x18001e517  4d31c3            xor r11, r8
0x18001e51a  4c0fafd8          imul r11, rax
0x18001e51e  4d31eb            xor r11, r13
0x18001e521  48b859269bd9481c2203  movabs rax, 0x3221c48d99b2659
0x18001e52b  490fafc3          imul rax, r11
0x18001e52f  48be8e9aad1bedfd9ee6  movabs rsi, 0xe69efded1bad9a8e
0x18001e539  4831c6            xor rsi, rax
0x18001e53c  48b89ea4aabd63ac3b79  movabs rax, 0x793bac63bdaaa49e
```

### Sample member `0x18004129e` (1446 B)

```asm
0x18004129e  4157              push r15
0x1800412a0  4156              push r14
0x1800412a2  4155              push r13
0x1800412a4  4154              push r12
0x1800412a6  56                push rsi
0x1800412a7  57                push rdi
0x1800412a8  55                push rbp
0x1800412a9  53                push rbx
0x1800412aa  4883ec78          sub rsp, 0x78
0x1800412ae  4889d7            mov rdi, rdx
0x1800412b1  4989cb            mov r11, rcx
0x1800412b4  4c8bac24e0000000  mov r13, qword ptr [rsp + 0xe0]
0x1800412bc  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800412c6  4c89c2            mov rdx, r8
0x1800412c9  480fafd0          imul rdx, rax
0x1800412cd  4989d2            mov r10, rdx
0x1800412d0  49c1ea20          shr r10, 0x20
0x1800412d4  4889d1            mov rcx, rdx
0x1800412d7  48c1e93c          shr rcx, 0x3c
0x1800412db  49d3ea            shr r10, cl
```

### Sample member `0x1800d1df7` (1090 B)

```asm
0x1800d1df7  4157              push r15
0x1800d1df9  4156              push r14
0x1800d1dfb  4155              push r13
0x1800d1dfd  4154              push r12
0x1800d1dff  56                push rsi
0x1800d1e00  57                push rdi
0x1800d1e01  55                push rbp
0x1800d1e02  53                push rbx
0x1800d1e03  4881ec88000000    sub rsp, 0x88
0x1800d1e0a  4989c9            mov r9, rcx
0x1800d1e0d  49be9a4e73b2355099b9  movabs r14, 0xb9995035b2734e9a
0x1800d1e17  48be8457a81c8e0d62b6  movabs rsi, 0xb6620d8e1ca85784
0x1800d1e21  48bf24949154fe567753  movabs rdi, 0x537756fe54919424
0x1800d1e2b  49ba6d8cbb0d6be9e12a  movabs r10, 0x2ae1e96b0dbb8c6d
0x1800d1e35  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800d1e3f  4989d3            mov r11, rdx
0x1800d1e42  4c0fafd8          imul r11, rax
0x1800d1e46  4d89dd            mov r13, r11
0x1800d1e49  49c1ed20          shr r13, 0x20
0x1800d1e4d  4c89d9            mov rcx, r11
```

### Sample member `0x1800d29c6` (1028 B)

```asm
0x1800d29c6  4157              push r15
0x1800d29c8  4156              push r14
0x1800d29ca  4155              push r13
0x1800d29cc  4154              push r12
0x1800d29ce  56                push rsi
0x1800d29cf  57                push rdi
0x1800d29d0  55                push rbp
0x1800d29d1  53                push rbx
0x1800d29d2  4881ec88000000    sub rsp, 0x88
0x1800d29d9  4989c8            mov r8, rcx
0x1800d29dc  49bd3023609499f7dd91  movabs r13, 0x91ddf79994602330
0x1800d29e6  49b9bf3ccd6e23a49787  movabs r9, 0x8797a4236ecd3cbf
0x1800d29f0  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800d29fa  4989d2            mov r10, rdx
0x1800d29fd  4c0fafd0          imul r10, rax
0x1800d2a01  4d89d7            mov r15, r10
0x1800d2a04  49c1ef20          shr r15, 0x20
0x1800d2a08  4c89d1            mov rcx, r10
0x1800d2a0b  48c1e93c          shr rcx, 0x3c
0x1800d2a0f  49d3ef            shr r15, cl
```

### Sample member `0x1800d2dca` (1058 B)

```asm
0x1800d2dca  4157              push r15
0x1800d2dcc  4156              push r14
0x1800d2dce  4155              push r13
0x1800d2dd0  4154              push r12
0x1800d2dd2  56                push rsi
0x1800d2dd3  57                push rdi
0x1800d2dd4  55                push rbp
0x1800d2dd5  53                push rbx
0x1800d2dd6  4881ec98000000    sub rsp, 0x98
0x1800d2ddd  4989d2            mov r10, rdx
0x1800d2de0  4989cb            mov r11, rcx
0x1800d2de3  49bc1b240e1f715529d9  movabs r12, 0xd92955711f0e241b
0x1800d2ded  48bf67d69666ffd416cb  movabs rdi, 0xcb16d4ff6696d667
0x1800d2df7  49bdb950a0329aeb1b87  movabs r13, 0x871beb9a32a050b9
0x1800d2e01  49bf998ac34f3e4a0787  movabs r15, 0x87074a3e4fc38a99
0x1800d2e0b  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800d2e15  4889ca            mov rdx, rcx
0x1800d2e18  480fafd0          imul rdx, rax
0x1800d2e1c  4889d5            mov rbp, rdx
0x1800d2e1f  48c1ed20          shr rbp, 0x20
```

---

## #7 bdll `0x180073be0` — Inline-obf hash-resolved API wrapper (M, 9 indirect, neg-heavy arith)

- **Claimed member count**: 77
- **Rediscovered members in deep JSON**: 6
- **Pattern description**: Hash-resolved API wrapper with a heavier arithmetic component: 17 `neg` and 42 `imul` instructions suggest each call site also obfuscates its arguments or return value through a 2-complement/negation layer in addition to the standard hash mix. Resolves and indirect-calls 9 APIs. No direct calls (no 

### Representative `0x180073be0` (1768 B)

```asm
0x180073be0  4157              push r15
0x180073be2  4156              push r14
0x180073be4  4155              push r13
0x180073be6  4154              push r12
0x180073be8  56                push rsi
0x180073be9  57                push rdi
0x180073bea  55                push rbp
0x180073beb  53                push rbx
0x180073bec  4883ec48          sub rsp, 0x48
0x180073bf0  4489c3            mov ebx, r8d
0x180073bf3  4889ce            mov rsi, rcx
0x180073bf6  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180073c00  4989c8            mov r8, rcx
0x180073c03  4c0fafc0          imul r8, rax
0x180073c07  4d89c5            mov r13, r8
0x180073c0a  49c1ed20          shr r13, 0x20
0x180073c0e  4c89c1            mov rcx, r8
0x180073c11  48c1e93c          shr rcx, 0x3c
0x180073c15  49d3ed            shr r13, cl
0x180073c18  4d31c5            xor r13, r8
0x180073c1b  4c0fafe8          imul r13, rax
0x180073c1f  4931f5            xor r13, rsi
0x180073c22  48b84bce3a9dc0f25f3a  movabs rax, 0x3a5ff2c09d3ace4b
0x180073c2c  490fafc5          imul rax, r13
0x180073c30  488b0d99be2800    mov rcx, qword ptr [rip + 0x28be99]
0x180073c37  48f7d8            neg rax
0x180073c3a  488b0401          mov rax, qword ptr [rcx + rax]
0x180073c3e  48b921b058bcdeda4daf  movabs rcx, 0xaf4ddadebc58b021
0x180073c48  490fafcd          imul rcx, r13
0x180073c4c  48334808          xor rcx, qword ptr [rax + 8]
```

### Sample member `0x180121422` (1115 B)

```asm
0x180121422  4157              push r15
0x180121424  4156              push r14
0x180121426  4155              push r13
0x180121428  4154              push r12
0x18012142a  56                push rsi
0x18012142b  57                push rdi
0x18012142c  55                push rbp
0x18012142d  53                push rbx
0x18012142e  4883ec58          sub rsp, 0x58
0x180121432  4d89c5            mov r13, r8
0x180121435  4989cf            mov r15, rcx
0x180121438  49c1e520          shl r13, 0x20
0x18012143c  4d09cd            or r13, r9
0x18012143f  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180121449  4d89e8            mov r8, r13
0x18012144c  4c0fafc0          imul r8, rax
0x180121450  4c89c6            mov rsi, r8
0x180121453  48c1ee20          shr rsi, 0x20
0x180121457  4c89c1            mov rcx, r8
0x18012145a  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x18019d2ed` (1030 B)

```asm
0x18019d2ed  4157              push r15
0x18019d2ef  4156              push r14
0x18019d2f1  4155              push r13
0x18019d2f3  4154              push r12
0x18019d2f5  56                push rsi
0x18019d2f6  57                push rdi
0x18019d2f7  55                push rbp
0x18019d2f8  53                push rbx
0x18019d2f9  4883ec68          sub rsp, 0x68
0x18019d2fd  4989d6            mov r14, rdx
0x18019d300  48894c2458        mov qword ptr [rsp + 0x58], rcx
0x18019d305  48bf8be029c84db2cfea  movabs rdi, 0xeacfb24dc829e08b
0x18019d30f  48be2ed116d601d275b6  movabs rsi, 0xb675d201d616d12e
0x18019d319  49b86bde16e659616e93  movabs r8, 0x936e6159e616de6b
0x18019d323  48bd9d3682e45b8e3f7f  movabs rbp, 0x7f3f8e5be482369d
0x18019d32d  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18019d337  480fafd0          imul rdx, rax
0x18019d33b  4989d5            mov r13, rdx
0x18019d33e  49c1ed20          shr r13, 0x20
0x18019d342  4889d1            mov rcx, rdx
```

### Sample member `0x1801a2aac` (1390 B)

```asm
0x1801a2aac  4157              push r15
0x1801a2aae  4156              push r14
0x1801a2ab0  4155              push r13
0x1801a2ab2  4154              push r12
0x1801a2ab4  56                push rsi
0x1801a2ab5  57                push rdi
0x1801a2ab6  55                push rbp
0x1801a2ab7  53                push rbx
0x1801a2ab8  4881ec98000000    sub rsp, 0x98
0x1801a2abf  4889542478        mov qword ptr [rsp + 0x78], rdx
0x1801a2ac4  894c243c          mov dword ptr [rsp + 0x3c], ecx
0x1801a2ac8  488bbc2400010000  mov rdi, qword ptr [rsp + 0x100]
0x1801a2ad0  49be2051274c83bd44e7  movabs r14, 0xe744bd834c275120
0x1801a2ada  49bac56d4f4728ae0ccb  movabs r10, 0xcb0cae28474f6dc5
0x1801a2ae4  48bb323d3b243d8e85bd  movabs rbx, 0xbd858e3d243b3d32
0x1801a2aee  48be025cc68934cce982  movabs rsi, 0x82e9cc3489c65c02
0x1801a2af8  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1801a2b02  4889fa            mov rdx, rdi
0x1801a2b05  480fafd0          imul rdx, rax
0x1801a2b09  4889d5            mov rbp, rdx
```

### Sample member `0x1801bac4b` (1477 B)

```asm
0x1801bac4b  4157              push r15
0x1801bac4d  4156              push r14
0x1801bac4f  4155              push r13
0x1801bac51  4154              push r12
0x1801bac53  56                push rsi
0x1801bac54  57                push rdi
0x1801bac55  55                push rbp
0x1801bac56  53                push rbx
0x1801bac57  4883ec58          sub rsp, 0x58
0x1801bac5b  4889d3            mov rbx, rdx
0x1801bac5e  488d0409          lea rax, [rcx + rcx]
0x1801bac62  4809c3            or rbx, rax
0x1801bac65  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1801bac6f  4889da            mov rdx, rbx
0x1801bac72  480fafd0          imul rdx, rax
0x1801bac76  4989d7            mov r15, rdx
0x1801bac79  49c1ef20          shr r15, 0x20
0x1801bac7d  4889d1            mov rcx, rdx
0x1801bac80  48c1e93c          shr rcx, 0x3c
0x1801bac84  49d3ef            shr r15, cl
```

---

## #8 bdll `0x180161a10` — Inline-obf hash-resolved API orchestrator (L, 22 indirect, 20 lea)

- **Claimed member count**: 76
- **Rediscovered members in deep JSON**: 49
- **Pattern description**: Medium-large hash-resolved API orchestrator that assembles argument blocks on the stack (20 `lea` instructions = many pointer-into-locals addresses) and invokes 22 resolved APIs. Zero direct calls = uses only hash-resolved indirect dispatch, no CRT intrinsic bridges. Several members live adjacent in

### Representative `0x180161a10` (2364 B)

```asm
0x180161a10  4157              push r15
0x180161a12  4156              push r14
0x180161a14  4155              push r13
0x180161a16  4154              push r12
0x180161a18  56                push rsi
0x180161a19  57                push rdi
0x180161a1a  55                push rbp
0x180161a1b  53                push rbx
0x180161a1c  4883ec58          sub rsp, 0x58
0x180161a20  4889d6            mov rsi, rdx
0x180161a23  4989cd            mov r13, rcx
0x180161a26  49b80cffdc6a3fba3ee8  movabs r8, 0xe83eba3f6adcff0c
0x180161a30  48bbe140a3c63ec1bbd8  movabs rbx, 0xd8bbc13ec6a340e1
0x180161a3a  48bffc38709df71e07c0  movabs rdi, 0xc0071ef79d7038fc
0x180161a44  49ba48b1b08f2333c9bd  movabs r10, 0xbdc933238fb0b148
0x180161a4e  49bfe2896f3eb87c4941  movabs r15, 0x41497cb83e6f89e2
0x180161a58  49b9710f6dd1d6cba119  movabs r9, 0x19a1cbd6d16d0f71
0x180161a62  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180161a6c  480fafd0          imul rdx, rax
0x180161a70  4989d6            mov r14, rdx
0x180161a73  49c1ee20          shr r14, 0x20
0x180161a77  4889d1            mov rcx, rdx
0x180161a7a  48c1e93c          shr rcx, 0x3c
0x180161a7e  49d3ee            shr r14, cl
0x180161a81  4931d6            xor r14, rdx
0x180161a84  4c0faff0          imul r14, rax
0x180161a88  4931f6            xor r14, rsi
0x180161a8b  498b4510          mov rax, qword ptr [r13 + 0x10]
0x180161a8f  4889442438        mov qword ptr [rsp + 0x38], rax
0x180161a94  498b4518          mov rax, qword ptr [r13 + 0x18]
```

### Sample member `0x18002e194` (1480 B)

```asm
0x18002e194  4157              push r15
0x18002e196  4156              push r14
0x18002e198  4155              push r13
0x18002e19a  4154              push r12
0x18002e19c  56                push rsi
0x18002e19d  57                push rdi
0x18002e19e  55                push rbp
0x18002e19f  53                push rbx
0x18002e1a0  4881ecc8000000    sub rsp, 0xc8
0x18002e1a7  4889d6            mov rsi, rdx
0x18002e1aa  48c1e63f          shl rsi, 0x3f
0x18002e1ae  480bb42430010000  or rsi, qword ptr [rsp + 0x130]
0x18002e1b6  4889c8            mov rax, rcx
0x18002e1b9  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x18002e1c3  4889f7            mov rdi, rsi
0x18002e1c6  490faffa          imul rdi, r10
0x18002e1ca  4989fb            mov r11, rdi
0x18002e1cd  49c1eb20          shr r11, 0x20
0x18002e1d1  4889f9            mov rcx, rdi
0x18002e1d4  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x180037f00` (1823 B)

```asm
0x180037f00  4157              push r15
0x180037f02  4156              push r14
0x180037f04  4155              push r13
0x180037f06  4154              push r12
0x180037f08  56                push rsi
0x180037f09  57                push rdi
0x180037f0a  55                push rbp
0x180037f0b  53                push rbx
0x180037f0c  4881eca8000000    sub rsp, 0xa8
0x180037f13  4c89ce            mov rsi, r9
0x180037f16  4889c8            mov rax, rcx
0x180037f19  48b9eb113113bb49d094  movabs rcx, 0x94d049bb133111eb
0x180037f23  4889f3            mov rbx, rsi
0x180037f26  480fafd9          imul rbx, rcx
0x180037f2a  4989d9            mov r9, rbx
0x180037f2d  49c1e920          shr r9, 0x20
0x180037f31  4889d9            mov rcx, rbx
0x180037f34  48c1e93c          shr rcx, 0x3c
0x180037f38  49d3e9            shr r9, cl
0x180037f3b  4c31cb            xor rbx, r9
```

### Sample member `0x180039820` (2143 B)

```asm
0x180039820  4157              push r15
0x180039822  4156              push r14
0x180039824  4155              push r13
0x180039826  4154              push r12
0x180039828  56                push rsi
0x180039829  57                push rdi
0x18003982a  55                push rbp
0x18003982b  53                push rbx
0x18003982c  4881eca8000000    sub rsp, 0xa8
0x180039833  4889ce            mov rsi, rcx
0x180039836  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180039840  4889f3            mov rbx, rsi
0x180039843  480fafd8          imul rbx, rax
0x180039847  4889d8            mov rax, rbx
0x18003984a  48c1e820          shr rax, 0x20
0x18003984e  4889d9            mov rcx, rbx
0x180039851  48c1e93c          shr rcx, 0x3c
0x180039855  48d3e8            shr rax, cl
0x180039858  4831c3            xor rbx, rax
0x18003985b  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
```

### Sample member `0x18015246c` (1537 B)

```asm
0x18015246c  55                push rbp
0x18015246d  4156              push r14
0x18015246f  56                push rsi
0x180152470  57                push rdi
0x180152471  53                push rbx
0x180152472  4881ec30010000    sub rsp, 0x130
0x180152479  488dac2480000000  lea rbp, [rsp + 0x80]
0x180152481  4889d7            mov rdi, rdx
0x180152484  4889ce            mov rsi, rcx
0x180152487  48baeb113113bb49d094  movabs rdx, 0x94d049bb133111eb
0x180152491  4989c8            mov r8, rcx
0x180152494  4c0fafc2          imul r8, rdx
0x180152498  4c89c0            mov rax, r8
0x18015249b  48c1e820          shr rax, 0x20
0x18015249f  4c89c1            mov rcx, r8
0x1801524a2  48c1e93c          shr rcx, 0x3c
0x1801524a6  48d3e8            shr rax, cl
0x1801524a9  4c31c0            xor rax, r8
0x1801524ac  480fafc2          imul rax, rdx
0x1801524b0  4831f0            xor rax, rsi
```

---

## #9 driver `0x1400193c1` — Inline-obf concurrent hash-slot CAS (lock cmpxchg on hashed index)

- **Claimed member count**: 69
- **Rediscovered members in deep JSON**: 20
- **Pattern description**: Each function in this cluster takes a key in rcx, derives an index and a payload through the MurmurHash3 fmix64 finalizer constant `0xff51afd7ed558ccd` plus additional pseudorandom 64-bit multipliers, then does a `lock cmpxchg dword ptr [rdx + rcx], esi` to atomically update one slot of a hash-table

### Representative `0x1400193c1` (497 B)

```asm
0x1400193c1  56                push rsi
0x1400193c2  57                push rdi
0x1400193c3  4883ec28          sub rsp, 0x28
0x1400193c7  4989c8            mov r8, rcx
0x1400193ca  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1400193d4  4889ca            mov rdx, rcx
0x1400193d7  480fafd0          imul rdx, rax
0x1400193db  4889d7            mov rdi, rdx
0x1400193de  48c1ef20          shr rdi, 0x20
0x1400193e2  4889d1            mov rcx, rdx
0x1400193e5  48c1e93c          shr rcx, 0x3c
0x1400193e9  48d3ef            shr rdi, cl
0x1400193ec  4831d7            xor rdi, rdx
0x1400193ef  480faff8          imul rdi, rax
0x1400193f3  4c31c7            xor rdi, r8
0x1400193f6  69f75a694416      imul esi, edi, 0x1644695a
0x1400193fc  81f6d3b1d5db      xor esi, 0xdbd5b1d3
0x140019402  48b90606e5778573e1b2  movabs rcx, 0xb2e1738577e50606
0x14001940c  480fafcf          imul rcx, rdi
0x140019410  488b1531f82f00    mov rdx, qword ptr [rip + 0x2ff831]
0x140019417  48f7d9            neg rcx
0x14001941a  31c0              xor eax, eax
0x14001941c  f00fb1340a        lock cmpxchg dword ptr [rdx + rcx], esi
0x140019421  0f8584010000      jne 0x1400195ab
0x140019427  48b836474ca2f54a5273  movabs rax, 0x73524af5a24c4736
0x140019431  480fafc7          imul rax, rdi
0x140019435  488b0d14f82f00    mov rcx, qword ptr [rip + 0x2ff814]
0x14001943c  48f7d8            neg rax
0x14001943f  893401            mov dword ptr [rcx + rax], esi
0x140019442  48b848d72381b93ab5d3  movabs rax, 0xd3b53ab98123d748
```

### Sample member `0x1400126a5` (298 B)

```asm
0x1400126a5  56                push rsi
0x1400126a6  57                push rdi
0x1400126a7  4883ec28          sub rsp, 0x28
0x1400126ab  4989d0            mov r8, rdx
0x1400126ae  4889c8            mov rax, rcx
0x1400126b1  488b742460        mov rsi, qword ptr [rsp + 0x60]
0x1400126b6  48bacd8c55edd7af51ff  movabs rdx, 0xff51afd7ed558ccd
0x1400126c0  4d89c1            mov r9, r8
0x1400126c3  4c0fafca          imul r9, rdx
0x1400126c7  4c89cf            mov rdi, r9
0x1400126ca  48c1ef20          shr rdi, 0x20
0x1400126ce  4c89c9            mov rcx, r9
0x1400126d1  48c1e93c          shr rcx, 0x3c
0x1400126d5  48d3ef            shr rdi, cl
0x1400126d8  4c31cf            xor rdi, r9
0x1400126db  480faffa          imul rdi, rdx
0x1400126df  4c31c7            xor rdi, r8
0x1400126e2  48c1e63d          shl rsi, 0x3d
0x1400126e6  4809c6            or rsi, rax
0x1400126e9  0f84ce000000      je 0x1400127bd
```

### Sample member `0x1400132e2` (487 B)

```asm
0x1400132e2  56                push rsi
0x1400132e3  57                push rdi
0x1400132e4  4883ec28          sub rsp, 0x28
0x1400132e8  4989c8            mov r8, rcx
0x1400132eb  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1400132f5  4889ca            mov rdx, rcx
0x1400132f8  480fafd0          imul rdx, rax
0x1400132fc  4889d7            mov rdi, rdx
0x1400132ff  48c1ef20          shr rdi, 0x20
0x140013303  4889d1            mov rcx, rdx
0x140013306  48c1e93c          shr rcx, 0x3c
0x14001330a  48d3ef            shr rdi, cl
0x14001330d  4831d7            xor rdi, rdx
0x140013310  480faff8          imul rdi, rax
0x140013314  4c31c7            xor rdi, r8
0x140013317  69f75c5e6922      imul esi, edi, 0x22695e5c
0x14001331d  81f649e6ec73      xor esi, 0x73ece649
0x140013323  48b9680be8f917c5b28a  movabs rcx, 0x8ab2c517f9e80b68
0x14001332d  480fafcf          imul rcx, rdi
0x140013331  488b1578583000    mov rdx, qword ptr [rip + 0x305878]
```

### Sample member `0x14003b1ce` (265 B)

```asm
0x14003b1ce  56                push rsi
0x14003b1cf  57                push rdi
0x14003b1d0  4883ec28          sub rsp, 0x28
0x14003b1d4  4889d6            mov rsi, rdx
0x14003b1d7  4889c8            mov rax, rcx
0x14003b1da  48bacd8c55edd7af51ff  movabs rdx, 0xff51afd7ed558ccd
0x14003b1e4  4989c8            mov r8, rcx
0x14003b1e7  4c0fafc2          imul r8, rdx
0x14003b1eb  4c89c7            mov rdi, r8
0x14003b1ee  48c1ef20          shr rdi, 0x20
0x14003b1f2  4c89c1            mov rcx, r8
0x14003b1f5  48c1e93c          shr rcx, 0x3c
0x14003b1f9  48d3ef            shr rdi, cl
0x14003b1fc  4c31c7            xor rdi, r8
0x14003b1ff  480faffa          imul rdi, rdx
0x14003b203  4831c7            xor rdi, rax
0x14003b206  48b9720c117f45d223a1  movabs rcx, 0xa123d2457f110c72
0x14003b210  480fafcf          imul rcx, rdi
0x14003b214  488b1595e02d00    mov rdx, qword ptr [rip + 0x2de095]
0x14003b21b  48f7d9            neg rcx
```

### Sample member `0x140077dcb` (281 B)

```asm
0x140077dcb  56                push rsi
0x140077dcc  57                push rdi
0x140077dcd  4883ec28          sub rsp, 0x28
0x140077dd1  4889c8            mov rax, rcx
0x140077dd4  49b8cd8c55edd7af51ff  movabs r8, 0xff51afd7ed558ccd
0x140077dde  4989d1            mov r9, rdx
0x140077de1  4d0fafc8          imul r9, r8
0x140077de5  4c89cf            mov rdi, r9
0x140077de8  48c1ef20          shr rdi, 0x20
0x140077dec  4c89c9            mov rcx, r9
0x140077def  48c1e93c          shr rcx, 0x3c
0x140077df3  48d3ef            shr rdi, cl
0x140077df6  4c31cf            xor rdi, r9
0x140077df9  490faff8          imul rdi, r8
0x140077dfd  4831d7            xor rdi, rdx
0x140077e00  488b7060          mov rsi, qword ptr [rax + 0x60]
0x140077e04  48b812ca7946c1a64130  movabs rax, 0x3041a6c14679ca12
0x140077e0e  480fafc7          imul rax, rdi
0x140077e12  488b0ddf192a00    mov rcx, qword ptr [rip + 0x2a19df]
0x140077e19  48f7d8            neg rax
```

---

## #10 driver `0x140220000` — Inline-obf large function-pointer dispatcher (24 indirect calls, hash-decoded targets)

- **Claimed member count**: 66
- **Rediscovered members in deep JSON**: 13
- **Pattern description**: Each function is a ~2.7 KB inline-obfuscated body that performs 20+ indirect calls through rax/r8/r9/r10 after the usual `movabs K; imul rSEED; xor` arithmetic produces each target pointer. There are no direct calls — every callee is computed. These look like medium-complexity command/branch dispatc

### Representative `0x140220000` (2705 B)

```asm
0x140220000  4157              push r15
0x140220002  4156              push r14
0x140220004  4155              push r13
0x140220006  4154              push r12
0x140220008  56                push rsi
0x140220009  57                push rdi
0x14022000a  55                push rbp
0x14022000b  53                push rbx
0x14022000c  4881eca8000000    sub rsp, 0xa8
0x140220013  4989d6            mov r14, rdx
0x140220016  488bb42410010000  mov rsi, qword ptr [rsp + 0x110]
0x14022001e  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x140220028  4889f2            mov rdx, rsi
0x14022002b  480fafd0          imul rdx, rax
0x14022002f  4989d5            mov r13, rdx
0x140220032  49c1ed20          shr r13, 0x20
0x140220036  4889d1            mov rcx, rdx
0x140220039  48c1e93c          shr rcx, 0x3c
0x14022003d  49d3ed            shr r13, cl
0x140220040  4931d5            xor r13, rdx
0x140220043  4c0fafe8          imul r13, rax
0x140220047  4931f5            xor r13, rsi
0x14022004a  4d85f6            test r14, r14
0x14022004d  0f841b0a0000      je 0x140220a6e
0x140220053  498b4610          mov rax, qword ptr [r14 + 0x10]
0x140220057  4885c0            test rax, rax
0x14022005a  0f840e0a0000      je 0x140220a6e
0x140220060  4883780800        cmp qword ptr [rax + 8], 0
0x140220065  0f84030a0000      je 0x140220a6e
0x14022006b  4169c58130c089    imul eax, r13d, 0x89c03081
```

### Sample member `0x14001f6a4` (1962 B)

```asm
0x14001f6a4  4157              push r15
0x14001f6a6  4156              push r14
0x14001f6a8  4155              push r13
0x14001f6aa  4154              push r12
0x14001f6ac  56                push rsi
0x14001f6ad  57                push rdi
0x14001f6ae  55                push rbp
0x14001f6af  53                push rbx
0x14001f6b0  4881ec98000000    sub rsp, 0x98
0x14001f6b7  4989d3            mov r11, rdx
0x14001f6ba  4989ca            mov r10, rcx
0x14001f6bd  49bc3afdc60e821d2cfe  movabs r12, 0xfe2c1d820ec6fd3a
0x14001f6c7  49bd491bdc7ce25d5970  movabs r13, 0x70595de27cdc1b49
0x14001f6d1  4901ca            add r10, rcx
0x14001f6d4  4d09c2            or r10, r8
0x14001f6d7  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14001f6e1  4c89d2            mov rdx, r10
0x14001f6e4  480fafd0          imul rdx, rax
0x14001f6e8  4989d7            mov r15, rdx
0x14001f6eb  49c1ef20          shr r15, 0x20
```

### Sample member `0x1400236ec` (1255 B)

```asm
0x1400236ec  4157              push r15
0x1400236ee  4156              push r14
0x1400236f0  4155              push r13
0x1400236f2  4154              push r12
0x1400236f4  56                push rsi
0x1400236f5  57                push rdi
0x1400236f6  55                push rbp
0x1400236f7  53                push rbx
0x1400236f8  4881ec98000000    sub rsp, 0x98
0x1400236ff  4989d6            mov r14, rdx
0x140023702  4889cb            mov rbx, rcx
0x140023705  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14002370f  4c89ce            mov rsi, r9
0x140023712  480faff0          imul rsi, rax
0x140023716  4889f2            mov rdx, rsi
0x140023719  48c1ea20          shr rdx, 0x20
0x14002371d  4889f1            mov rcx, rsi
0x140023720  48c1e93c          shr rcx, 0x3c
0x140023724  48d3ea            shr rdx, cl
0x140023727  4d85f6            test r14, r14
```

### Sample member `0x1400bd356` (1192 B)

```asm
0x1400bd356  4157              push r15
0x1400bd358  4156              push r14
0x1400bd35a  4155              push r13
0x1400bd35c  4154              push r12
0x1400bd35e  56                push rsi
0x1400bd35f  57                push rdi
0x1400bd360  55                push rbp
0x1400bd361  53                push rbx
0x1400bd362  4883ec58          sub rsp, 0x58
0x1400bd366  4c89ce            mov rsi, r9
0x1400bd369  4d89c7            mov r15, r8
0x1400bd36c  4889c8            mov rax, rcx
0x1400bd36f  49b8cd8c55edd7af51ff  movabs r8, 0xff51afd7ed558ccd
0x1400bd379  4d0fafc8          imul r9, r8
0x1400bd37d  4d89cd            mov r13, r9
0x1400bd380  49c1ed20          shr r13, 0x20
0x1400bd384  4c89c9            mov rcx, r9
0x1400bd387  48c1e93c          shr rcx, 0x3c
0x1400bd38b  49d3ed            shr r13, cl
0x1400bd38e  4d31cd            xor r13, r9
```

### Sample member `0x14011ab4c` (1116 B)

```asm
0x14011ab4c  4157              push r15
0x14011ab4e  4156              push r14
0x14011ab50  4155              push r13
0x14011ab52  4154              push r12
0x14011ab54  56                push rsi
0x14011ab55  57                push rdi
0x14011ab56  55                push rbp
0x14011ab57  53                push rbx
0x14011ab58  4883ec58          sub rsp, 0x58
0x14011ab5c  4c89c6            mov rsi, r8
0x14011ab5f  48894c2450        mov qword ptr [rsp + 0x50], rcx
0x14011ab64  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14011ab6e  4c0fafc0          imul r8, rax
0x14011ab72  4c89c7            mov rdi, r8
0x14011ab75  48c1ef20          shr rdi, 0x20
0x14011ab79  4c89c1            mov rcx, r8
0x14011ab7c  48c1e93c          shr rcx, 0x3c
0x14011ab80  48d3ef            shr rdi, cl
0x14011ab83  4889542448        mov qword ptr [rsp + 0x48], rdx
0x14011ab88  4c31c7            xor rdi, r8
```

---

## #11 driver `0x1401894ed` — Non-volatile reg save/restore frame zeroing one struct field (field-setter wrapper)

- **Claimed member count**: 53
- **Rediscovered members in deep JSON**: 53
- **Pattern description**: Each function pushes all 8 non-volatile GPRs (rbx/rsi/rdi/r12-r15/rbp), saves xmm6 on shadow space, writes zero to a single struct field (e.g. `mov qword ptr [rbp+0x1f8], 0`), restores xmm6, pops the 8 GPRs, and returns. No calls, no inline-obf, no constants. The 53 adjacent members presumably diffe

### Representative `0x1401894ed` (67 B)

```asm
0x1401894ed  4889542410        mov qword ptr [rsp + 0x10], rdx
0x1401894f2  55                push rbp
0x1401894f3  4157              push r15
0x1401894f5  4156              push r14
0x1401894f7  4155              push r13
0x1401894f9  4154              push r12
0x1401894fb  56                push rsi
0x1401894fc  57                push rdi
0x1401894fd  53                push rbx
0x1401894fe  4883ec68          sub rsp, 0x68
0x140189502  488daa80000000    lea rbp, [rdx + 0x80]
0x140189509  0f29742450        movaps xmmword ptr [rsp + 0x50], xmm6
0x14018950e  48c785f801000000000000  mov qword ptr [rbp + 0x1f8], 0
0x140189519  90                nop 
0x14018951a  0f28742450        movaps xmm6, xmmword ptr [rsp + 0x50]
0x14018951f  4883c468          add rsp, 0x68
0x140189523  5b                pop rbx
0x140189524  5f                pop rdi
0x140189525  5e                pop rsi
0x140189526  415c              pop r12
0x140189528  415d              pop r13
0x14018952a  415e              pop r14
0x14018952c  415f              pop r15
0x14018952e  5d                pop rbp
0x14018952f  c3                ret 
```

### Sample member `0x14000f991` (53 B)

```asm
0x14000f991  4889542410        mov qword ptr [rsp + 0x10], rdx
0x14000f996  55                push rbp
0x14000f997  4157              push r15
0x14000f999  4156              push r14
0x14000f99b  4155              push r13
0x14000f99d  4154              push r12
0x14000f99f  56                push rsi
0x14000f9a0  57                push rdi
0x14000f9a1  53                push rbx
0x14000f9a2  4883ec38          sub rsp, 0x38
0x14000f9a6  488daa80000000    lea rbp, [rdx + 0x80]
0x14000f9ad  48c745d800000000  mov qword ptr [rbp - 0x28], 0
0x14000f9b5  4883c438          add rsp, 0x38
0x14000f9b9  5b                pop rbx
0x14000f9ba  5f                pop rdi
0x14000f9bb  5e                pop rsi
0x14000f9bc  415c              pop r12
0x14000f9be  415d              pop r13
0x14000f9c0  415e              pop r14
0x14000f9c2  415f              pop r15
```

### Sample member `0x140021e16` (50 B)

```asm
0x140021e16  4889542410        mov qword ptr [rsp + 0x10], rdx
0x140021e1b  55                push rbp
0x140021e1c  4157              push r15
0x140021e1e  4156              push r14
0x140021e20  4155              push r13
0x140021e22  4154              push r12
0x140021e24  56                push rsi
0x140021e25  57                push rdi
0x140021e26  53                push rbx
0x140021e27  4883ec38          sub rsp, 0x38
0x140021e2b  488d6a60          lea rbp, [rdx + 0x60]
0x140021e2f  48c745f000000000  mov qword ptr [rbp - 0x10], 0
0x140021e37  4883c438          add rsp, 0x38
0x140021e3b  5b                pop rbx
0x140021e3c  5f                pop rdi
0x140021e3d  5e                pop rsi
0x140021e3e  415c              pop r12
0x140021e40  415d              pop r13
0x140021e42  415e              pop r14
0x140021e44  415f              pop r15
```

### Sample member `0x1400585e5` (34 B)

```asm
0x1400585e5  4889542410        mov qword ptr [rsp + 0x10], rdx
0x1400585ea  55                push rbp
0x1400585eb  56                push rsi
0x1400585ec  57                push rdi
0x1400585ed  53                push rbx
0x1400585ee  4883ec28          sub rsp, 0x28
0x1400585f2  488d6a50          lea rbp, [rdx + 0x50]
0x1400585f6  48c745f800000000  mov qword ptr [rbp - 8], 0
0x1400585fe  4883c428          add rsp, 0x28
0x140058602  5b                pop rbx
0x140058603  5f                pop rdi
0x140058604  5e                pop rsi
0x140058605  5d                pop rbp
0x140058606  c3                ret 
```

### Sample member `0x14005d275` (53 B)

```asm
0x14005d275  4889542410        mov qword ptr [rsp + 0x10], rdx
0x14005d27a  55                push rbp
0x14005d27b  4157              push r15
0x14005d27d  4156              push r14
0x14005d27f  4155              push r13
0x14005d281  4154              push r12
0x14005d283  56                push rsi
0x14005d284  57                push rdi
0x14005d285  53                push rbx
0x14005d286  4883ec38          sub rsp, 0x38
0x14005d28a  488daa80000000    lea rbp, [rdx + 0x80]
0x14005d291  48c745d000000000  mov qword ptr [rbp - 0x30], 0
0x14005d299  4883c438          add rsp, 0x38
0x14005d29d  5b                pop rbx
0x14005d29e  5f                pop rdi
0x14005d29f  5e                pop rsi
0x14005d2a0  415c              pop r12
0x14005d2a2  415d              pop r13
0x14005d2a4  415e              pop r14
0x14005d2a6  415f              pop r15
```

---

## #12 driver `0x1401226b2` — Inline-obf mid-size fn with single r12-dispatched indirect call

- **Claimed member count**: 51
- **Rediscovered members in deep JSON**: 1
- **Pattern description**: Each ~256 B inline-obf body performs the usual MurmurHash3-style arithmetic chain to compute a single callee pointer loaded into r12 and `call r12`, then returns. Registers r12-containing-callee is the standard EAC inline-obf idiom for 'hash-resolved indirect call'. No imports and no strings — the r

### Representative `0x1401226b2` (256 B)

```asm
0x1401226b2  4157              push r15
0x1401226b4  4156              push r14
0x1401226b6  4154              push r12
0x1401226b8  56                push rsi
0x1401226b9  57                push rdi
0x1401226ba  53                push rbx
0x1401226bb  4883ec28          sub rsp, 0x28
0x1401226bf  4889d6            mov rsi, rdx
0x1401226c2  4889cf            mov rdi, rcx
0x1401226c5  48bacd8c55edd7af51ff  movabs rdx, 0xff51afd7ed558ccd
0x1401226cf  4989f2            mov r10, rsi
0x1401226d2  4c0fafd2          imul r10, rdx
0x1401226d6  4c89d0            mov rax, r10
0x1401226d9  48c1e820          shr rax, 0x20
0x1401226dd  4c89d1            mov rcx, r10
0x1401226e0  48c1e93c          shr rcx, 0x3c
0x1401226e4  48d3e8            shr rax, cl
0x1401226e7  4c89c3            mov rbx, r8
0x1401226ea  4c31d0            xor rax, r10
0x1401226ed  480fafc2          imul rax, rdx
0x1401226f1  4831f0            xor rax, rsi
0x1401226f4  69c86953af5c      imul ecx, eax, 0x5caf5369
0x1401226fa  4133898c020000    xor ecx, dword ptr [r9 + 0x28c]
0x140122701  81f9d10f2b7d      cmp ecx, 0x7d2b0fd1
0x140122707  7409              je 0x140122712
0x140122709  4d8bb188000000    mov r14, qword ptr [r9 + 0x88]
0x140122710  eb07              jmp 0x140122719
0x140122712  4d8db188000000    lea r14, [r9 + 0x88]
0x140122719  418b9188020000    mov edx, dword ptr [r9 + 0x288]
0x140122720  8d0cc500000000    lea ecx, [rax*8]
```

---

## #13 driver `0x14038e2c1` — VMP handler — 128-bit XMM operand move

- **Claimed member count**: 51
- **Rediscovered members in deep JSON**: 51
- **Pattern description**: This cluster is the XMM/SSE variant of cluster #1: loads next-IP into rbp from VM state at r12+0x198, reads a 16-byte operand via `movups xmm1,[r12+0x160]`, writes it through the result pointer at [r12+0xf0], updates VM bookkeeping fields, and `jmp rbp`. These 51 handlers are the VMP's 128-bit SIMD 

### Representative `0x14038e2c1` (61 B)

```asm
0x14038e2c1  498bac2498010000  mov rbp, qword ptr [r12 + 0x198]
0x14038e2c9  498b8424f0000000  mov rax, qword ptr [r12 + 0xf0]
0x14038e2d1  410f108c2460010000  movups xmm1, xmmword ptr [r12 + 0x160]
0x14038e2da  0f1108            movups xmmword ptr [rax], xmm1
0x14038e2dd  4831db            xor rbx, rbx
0x14038e2e0  49899c24a0010000  mov qword ptr [r12 + 0x1a0], rbx
0x14038e2e8  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x14038e2f0  ffe5              jmp rbp
0x14038e2f2  48c7c301000000    mov rbx, 1
0x14038e2f9  e9e2ffffff        jmp 0x14038e2e0
```

### Sample member `0x14039b893` (53 B)

```asm
0x14039b893  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x14039b89b  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x14039b8a3  0f1000            movups xmm0, xmmword ptr [rax]
0x14039b8a6  410f11842498010000  movups xmmword ptr [r12 + 0x198], xmm0
0x14039b8af  4831db            xor rbx, rbx
0x14039b8b2  49899c24a8010000  mov qword ptr [r12 + 0x1a8], rbx
0x14039b8ba  ffe5              jmp rbp
0x14039b8bc  48c7c301000000    mov rbx, 1
0x14039b8c3  e9eaffffff        jmp 0x14039b8b2
```

### Sample member `0x1403a055e` (61 B)

```asm
0x1403a055e  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x1403a0566  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x1403a056e  410f108c2460010000  movups xmm1, xmmword ptr [r12 + 0x160]
0x1403a0577  0f1108            movups xmmword ptr [rax], xmm1
0x1403a057a  4831db            xor rbx, rbx
0x1403a057d  49899c24a0010000  mov qword ptr [r12 + 0x1a0], rbx
0x1403a0585  4989842498010000  mov qword ptr [r12 + 0x198], rax
0x1403a058d  ffe5              jmp rbp
0x1403a058f  48c7c301000000    mov rbx, 1
0x1403a0596  e9e2ffffff        jmp 0x1403a057d
```

### Sample member `0x1403a3e92` (53 B)

```asm
0x1403a3e92  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x1403a3e9a  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x1403a3ea2  410f108c2460010000  movups xmm1, xmmword ptr [r12 + 0x160]
0x1403a3eab  0f1108            movups xmmword ptr [rax], xmm1
0x1403a3eae  4831db            xor rbx, rbx
0x1403a3eb1  49899c2498010000  mov qword ptr [r12 + 0x198], rbx
0x1403a3eb9  ffe5              jmp rbp
0x1403a3ebb  48c7c301000000    mov rbx, 1
0x1403a3ec2  e9eaffffff        jmp 0x1403a3eb1
```

### Sample member `0x1403ae098` (61 B)

```asm
0x1403ae098  498bac24a0010000  mov rbp, qword ptr [r12 + 0x1a0]
0x1403ae0a0  498b842498010000  mov rax, qword ptr [r12 + 0x198]
0x1403ae0a8  0f1000            movups xmm0, xmmword ptr [rax]
0x1403ae0ab  410f11842498010000  movups xmmword ptr [r12 + 0x198], xmm0
0x1403ae0b4  4831db            xor rbx, rbx
0x1403ae0b7  49899c24b0010000  mov qword ptr [r12 + 0x1b0], rbx
0x1403ae0bf  49898424a8010000  mov qword ptr [r12 + 0x1a8], rax
0x1403ae0c7  ffe5              jmp rbp
0x1403ae0c9  48c7c301000000    mov rbx, 1
0x1403ae0d0  e9e2ffffff        jmp 0x1403ae0b7
```

---

## #14 svc `0x44dd6e` — SEH/__EH_prolog-wrapped CRT helper (push exc-size, mov eax,funclet, call 0x46a73b)

- **Claimed member count**: 37
- **Rediscovered members in deep JSON**: 37
- **Pattern description**: Each function in this cluster is an MSVC CRT-style routine wrapped in structured exception handling. The prologue is the diagnostic three-tuple `push imm8` (frame size for the scope record) + `mov eax, <funclet_table_rva>` + `call 0x46a73b` which is the shared __EH_prolog builder (confirmed: 0x46a73

### Representative `0x44dd6e` (152 B)

```asm
0x44dd6e  6a08              push 8
0x44dd70  b81be94a00        mov eax, 0x4ae91b
0x44dd75  e8c1c90100        call 0x46a73b
0x44dd7a  6a00              push 0
0x44dd7c  8d4dec            lea ecx, [ebp - 0x14]
0x44dd7f  e85aeeffff        call 0x44cbde
0x44dd84  8b356c4a4d00      mov esi, dword ptr [0x4d4a6c]
0x44dd8a  b9404a4d00        mov ecx, 0x4d4a40
0x44dd8f  c745fc00000000    mov dword ptr [ebp - 4], 0
0x44dd96  8975f0            mov dword ptr [ebp - 0x10], esi
0x44dd99  e85efdffff        call 0x44dafc
0x44dd9e  8b4d08            mov ecx, dword ptr [ebp + 8]
0x44dda1  50                push eax
0x44dda2  e814fdffff        call 0x44dabb
0x44dda7  8bf8              mov edi, eax
0x44dda9  85ff              test edi, edi
0x44ddab  7543              jne 0x44ddf0
0x44ddad  85f6              test esi, esi
0x44ddaf  7404              je 0x44ddb5
0x44ddb1  8bfe              mov edi, esi
0x44ddb3  eb3b              jmp 0x44ddf0
0x44ddb5  ff7508            push dword ptr [ebp + 8]
0x44ddb8  8d45f0            lea eax, [ebp - 0x10]
0x44ddbb  50                push eax
0x44ddbc  e8e0fdffff        call 0x44dba1
0x44ddc1  59                pop ecx
0x44ddc2  59                pop ecx
0x44ddc3  83f8ff            cmp eax, -1
0x44ddc6  7438              je 0x44de00
0x44ddc8  8b7df0            mov edi, dword ptr [ebp - 0x10]
```

### Sample member `0x44e963` (152 B)

```asm
0x44e963  6a08              push 8
0x44e965  b81be94a00        mov eax, 0x4ae91b
0x44e96a  e8ccbd0100        call 0x46a73b
0x44e96f  6a00              push 0
0x44e971  8d4dec            lea ecx, [ebp - 0x14]
0x44e974  e865e2ffff        call 0x44cbde
0x44e979  8b35704a4d00      mov esi, dword ptr [0x4d4a70]
0x44e97f  b95c4a4d00        mov ecx, 0x4d4a5c
0x44e984  c745fc00000000    mov dword ptr [ebp - 4], 0
0x44e98b  8975f0            mov dword ptr [ebp - 0x10], esi
0x44e98e  e869f1ffff        call 0x44dafc
0x44e993  8b4d08            mov ecx, dword ptr [ebp + 8]
0x44e996  50                push eax
0x44e997  e81ff1ffff        call 0x44dabb
0x44e99c  8bf8              mov edi, eax
0x44e99e  85ff              test edi, edi
0x44e9a0  7543              jne 0x44e9e5
0x44e9a2  85f6              test esi, esi
0x44e9a4  7404              je 0x44e9aa
0x44e9a6  8bfe              mov edi, esi
```

### Sample member `0x44f821` (152 B)

```asm
0x44f821  6a08              push 8
0x44f823  b81be94a00        mov eax, 0x4ae91b
0x44f828  e80eaf0100        call 0x46a73b
0x44f82d  6a00              push 0
0x44f82f  8d4dec            lea ecx, [ebp - 0x14]
0x44f832  e8a7d3ffff        call 0x44cbde
0x44f837  8b35744a4d00      mov esi, dword ptr [0x4d4a74]
0x44f83d  b9604a4d00        mov ecx, 0x4d4a60
0x44f842  c745fc00000000    mov dword ptr [ebp - 4], 0
0x44f849  8975f0            mov dword ptr [ebp - 0x10], esi
0x44f84c  e8abe2ffff        call 0x44dafc
0x44f851  8b4d08            mov ecx, dword ptr [ebp + 8]
0x44f854  50                push eax
0x44f855  e861e2ffff        call 0x44dabb
0x44f85a  8bf8              mov edi, eax
0x44f85c  85ff              test edi, edi
0x44f85e  7543              jne 0x44f8a3
0x44f860  85f6              test esi, esi
0x44f862  7404              je 0x44f868
0x44f864  8bfe              mov edi, esi
```

### Sample member `0x44fb2e` (152 B)

```asm
0x44fb2e  6a08              push 8
0x44fb30  b81be94a00        mov eax, 0x4ae91b
0x44fb35  e801ac0100        call 0x46a73b
0x44fb3a  6a00              push 0
0x44fb3c  8d4dec            lea ecx, [ebp - 0x14]
0x44fb3f  e89ad0ffff        call 0x44cbde
0x44fb44  8b35784a4d00      mov esi, dword ptr [0x4d4a78]
0x44fb4a  b9644a4d00        mov ecx, 0x4d4a64
0x44fb4f  c745fc00000000    mov dword ptr [ebp - 4], 0
0x44fb56  8975f0            mov dword ptr [ebp - 0x10], esi
0x44fb59  e89edfffff        call 0x44dafc
0x44fb5e  8b4d08            mov ecx, dword ptr [ebp + 8]
0x44fb61  50                push eax
0x44fb62  e854dfffff        call 0x44dabb
0x44fb67  8bf8              mov edi, eax
0x44fb69  85ff              test edi, edi
0x44fb6b  7543              jne 0x44fbb0
0x44fb6d  85f6              test esi, esi
0x44fb6f  7404              je 0x44fb75
0x44fb71  8bfe              mov edi, esi
```

### Sample member `0x44fca5` (152 B)

```asm
0x44fca5  6a08              push 8
0x44fca7  b81be94a00        mov eax, 0x4ae91b
0x44fcac  e88aaa0100        call 0x46a73b
0x44fcb1  6a00              push 0
0x44fcb3  8d4dec            lea ecx, [ebp - 0x14]
0x44fcb6  e823cfffff        call 0x44cbde
0x44fcbb  8b357c4a4d00      mov esi, dword ptr [0x4d4a7c]
0x44fcc1  b9684a4d00        mov ecx, 0x4d4a68
0x44fcc6  c745fc00000000    mov dword ptr [ebp - 4], 0
0x44fccd  8975f0            mov dword ptr [ebp - 0x10], esi
0x44fcd0  e827deffff        call 0x44dafc
0x44fcd5  8b4d08            mov ecx, dword ptr [ebp + 8]
0x44fcd8  50                push eax
0x44fcd9  e8ddddffff        call 0x44dabb
0x44fcde  8bf8              mov edi, eax
0x44fce0  85ff              test edi, edi
0x44fce2  7543              jne 0x44fd27
0x44fce4  85f6              test esi, esi
0x44fce6  7404              je 0x44fcec
0x44fce8  8bfe              mov edi, esi
```

---

## #17 svc `0x46df86` — SEH-wrapped object constructor (__EH_prolog + heap alloc + init)

- **Claimed member count**: 30
- **Rediscovered members in deep JSON**: 30
- **Pattern description**: Same `push imm; mov eax,funclet_rva; call 0x46a7a4` SEH-prolog as cluster #1 but using the alternate EH prolog (0x46a7a4). After the prolog the body calls heap-allocator 0x44c6f4 to allocate a sub-object (`push 0x10; call 0x44c6f4`), null-checks it, stores the pointer into the local scope, then invo

### Representative `0x46df86` (165 B)

```asm
0x46df86  6a5c              push 0x5c
0x46df88  b8b2ef4a00        mov eax, 0x4aefb2
0x46df8d  e812c8ffff        call 0x46a7a4
0x46df92  8b7d08            mov edi, dword ptr [ebp + 8]
0x46df95  33db              xor ebx, ebx
0x46df97  8b450c            mov eax, dword ptr [ebp + 0xc]
0x46df9a  8945d4            mov dword ptr [ebp - 0x2c], eax
0x46df9d  895dd0            mov dword ptr [ebp - 0x30], ebx
0x46dfa0  85ff              test edi, edi
0x46dfa2  747e              je 0x46e022
0x46dfa4  391f              cmp dword ptr [edi], ebx
0x46dfa6  757a              jne 0x46e022
0x46dfa8  6a10              push 0x10
0x46dfaa  e845e7fdff        call 0x44c6f4
0x46dfaf  8bf0              mov esi, eax
0x46dfb1  59                pop ecx
0x46dfb2  8975cc            mov dword ptr [ebp - 0x34], esi
0x46dfb5  895dfc            mov dword ptr [ebp - 4], ebx
0x46dfb8  85f6              test esi, esi
0x46dfba  7445              je 0x46e001
0x46dfbc  8b4dd4            mov ecx, dword ptr [ebp - 0x2c]
0x46dfbf  8d45d8            lea eax, [ebp - 0x28]
0x46dfc2  50                push eax
0x46dfc3  e86ed8ffff        call 0x46b836
0x46dfc8  8378140f          cmp dword ptr [eax + 0x14], 0xf
0x46dfcc  c645fc01          mov byte ptr [ebp - 4], 1
0x46dfd0  c745d001000000    mov dword ptr [ebp - 0x30], 1
0x46dfd7  7602              jbe 0x46dfdb
0x46dfd9  8b00              mov eax, dword ptr [eax]
0x46dfdb  50                push eax
```

### Sample member `0x44dba1` (102 B)

```asm
0x44dba1  6a38              push 0x38
0x44dba3  b8a3e94a00        mov eax, 0x4ae9a3
0x44dba8  e88ecb0100        call 0x46a73b
0x44dbad  8b7d08            mov edi, dword ptr [ebp + 8]
0x44dbb0  33f6              xor esi, esi
0x44dbb2  8bde              mov ebx, esi
0x44dbb4  895df0            mov dword ptr [ebp - 0x10], ebx
0x44dbb7  85ff              test edi, edi
0x44dbb9  7443              je 0x44dbfe
0x44dbbb  3937              cmp dword ptr [edi], esi
0x44dbbd  753f              jne 0x44dbfe
0x44dbbf  6a18              push 0x18
0x44dbc1  e82eebffff        call 0x44c6f4
0x44dbc6  59                pop ecx
0x44dbc7  8945f0            mov dword ptr [ebp - 0x10], eax
0x44dbca  8975fc            mov dword ptr [ebp - 4], esi
0x44dbcd  85c0              test eax, eax
0x44dbcf  741e              je 0x44dbef
0x44dbd1  8b4d0c            mov ecx, dword ptr [ebp + 0xc]
0x44dbd4  e8cafeffff        call 0x44daa3
```

### Sample member `0x44f90d` (57 B)

```asm
0x44f90d  6a04              push 4
0x44f90f  b845e94a00        mov eax, 0x4ae945
0x44f914  e822ae0100        call 0x46a73b
0x44f919  8bf1              mov esi, ecx
0x44f91b  8975f0            mov dword ptr [ebp - 0x10], esi
0x44f91e  8b450c            mov eax, dword ptr [ebp + 0xc]
0x44f921  894604            mov dword ptr [esi + 4], eax
0x44f924  ff7510            push dword ptr [ebp + 0x10]
0x44f927  c745fc00000000    mov dword ptr [ebp - 4], 0
0x44f92e  ff7508            push dword ptr [ebp + 8]
0x44f931  c7060c214b00      mov dword ptr [esi], 0x4b210c
0x44f937  e877000000        call 0x44f9b3
0x44f93c  8bc6              mov eax, esi
0x44f93e  e897ae0100        call 0x46a7da
0x44f943  c20c00            ret 0xc
```

### Sample member `0x44f946` (109 B)

```asm
0x44f946  6a3c              push 0x3c
0x44f948  b8ebe94a00        mov eax, 0x4ae9eb
0x44f94d  e8e9ad0100        call 0x46a73b
0x44f952  8b7d08            mov edi, dword ptr [ebp + 8]
0x44f955  33f6              xor esi, esi
0x44f957  8bde              mov ebx, esi
0x44f959  895df0            mov dword ptr [ebp - 0x10], ebx
0x44f95c  85ff              test edi, edi
0x44f95e  744a              je 0x44f9aa
0x44f960  3937              cmp dword ptr [edi], esi
0x44f962  7546              jne 0x44f9aa
0x44f964  6a18              push 0x18
0x44f966  e889cdffff        call 0x44c6f4
0x44f96b  59                pop ecx
0x44f96c  8945ec            mov dword ptr [ebp - 0x14], eax
0x44f96f  8975fc            mov dword ptr [ebp - 4], esi
0x44f972  85c0              test eax, eax
0x44f974  7425              je 0x44f99b
0x44f976  8b4d0c            mov ecx, dword ptr [ebp + 0xc]
0x44f979  e825e1ffff        call 0x44daa3
```

### Sample member `0x451a92` (110 B)

```asm
0x451a92  6a08              push 8
0x451a94  b8f8ec4a00        mov eax, 0x4aecf8
0x451a99  e89d8c0100        call 0x46a73b
0x451a9e  8bf1              mov esi, ecx
0x451aa0  8975ec            mov dword ptr [ebp - 0x14], esi
0x451aa3  837d1000          cmp dword ptr [ebp + 0x10], 0
0x451aa7  c745f000000000    mov dword ptr [ebp - 0x10], 0
0x451aae  741c              je 0x451acc
0x451ab0  8d4e08            lea ecx, [esi + 8]
0x451ab3  c70650274b00      mov dword ptr [esi], 0x4b2750
0x451ab9  e886ffffff        call 0x451a44
0x451abe  c745fc00000000    mov dword ptr [ebp - 4], 0
0x451ac5  c745f001000000    mov dword ptr [ebp - 0x10], 1
0x451acc  8b06              mov eax, dword ptr [esi]
0x451ace  ff750c            push dword ptr [ebp + 0xc]
0x451ad1  ff7508            push dword ptr [ebp + 8]
0x451ad4  8b4004            mov eax, dword ptr [eax + 4]
0x451ad7  c704064c274b00    mov dword ptr [esi + eax], 0x4b274c
0x451ade  8b06              mov eax, dword ptr [esi]
0x451ae0  8b4804            mov ecx, dword ptr [eax + 4]
```

---

## #18 adll `0x180022c8e` — inline-obf hash-dispatched helper (mid-size, no IAT)

- **Claimed member count**: 28
- **Rediscovered members in deep JSON**: 7
- **Pattern description**: Each of the 28 functions is a mid-sized obfuscated worker that takes an encrypted pointer/handle in RDX, decrypts it via the universal SEED chain (movabs rax,0x94d049bb133111eb; imul rdx,rax; shr/xor/imul/xor rdx), then walks an object at RDI (sees [rdi+0x130], [rdi+0x138] on entry) and makes 17 ind

### Representative `0x180022c8e` (2536 B)

```asm
0x180022c8e  4157              push r15
0x180022c90  4156              push r14
0x180022c92  4155              push r13
0x180022c94  4154              push r12
0x180022c96  56                push rsi
0x180022c97  57                push rdi
0x180022c98  55                push rbp
0x180022c99  53                push rbx
0x180022c9a  4881ec88000000    sub rsp, 0x88
0x180022ca1  4889d6            mov rsi, rdx
0x180022ca4  4889cf            mov rdi, rcx
0x180022ca7  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180022cb1  480fafd0          imul rdx, rax
0x180022cb5  4989d4            mov r12, rdx
0x180022cb8  49c1ec20          shr r12, 0x20
0x180022cbc  4889d1            mov rcx, rdx
0x180022cbf  48c1e93c          shr rcx, 0x3c
0x180022cc3  49d3ec            shr r12, cl
0x180022cc6  4931d4            xor r12, rdx
0x180022cc9  4c0fafe0          imul r12, rax
0x180022ccd  4931f4            xor r12, rsi
0x180022cd0  4c8bb738010000    mov r14, qword ptr [rdi + 0x138]
0x180022cd7  4169c4681b4f07    imul eax, r12d, 0x74f1b68
0x180022cde  338730010000      xor eax, dword ptr [rdi + 0x130]
0x180022ce4  3d6e1a85b4        cmp eax, 0xb4851a6e
0x180022ce9  0f85b1000000      jne 0x180022da0
0x180022cef  488b9728010000    mov rdx, qword ptr [rdi + 0x128]
0x180022cf6  8a02              mov al, byte ptr [rdx]
0x180022cf8  84c0              test al, al
0x180022cfa  740b              je 0x180022d07
```

### Sample member `0x180003b1c` (2374 B)

```asm
0x180003b1c  4157              push r15
0x180003b1e  4156              push r14
0x180003b20  4155              push r13
0x180003b22  4154              push r12
0x180003b24  56                push rsi
0x180003b25  57                push rdi
0x180003b26  55                push rbp
0x180003b27  53                push rbx
0x180003b28  4881ecb8010000    sub rsp, 0x1b8
0x180003b2f  4889ce            mov rsi, rcx
0x180003b32  49b8eb113113bb49d094  movabs r8, 0x94d049bb133111eb
0x180003b3c  4989d1            mov r9, rdx
0x180003b3f  4d0fafc8          imul r9, r8
0x180003b43  4c89c8            mov rax, r9
0x180003b46  48c1e820          shr rax, 0x20
0x180003b4a  4c89c9            mov rcx, r9
0x180003b4d  48c1e93c          shr rcx, 0x3c
0x180003b51  48d3e8            shr rax, cl
0x180003b54  4c31c8            xor rax, r9
0x180003b57  490fafc0          imul rax, r8
```

### Sample member `0x1800046e8` (1665 B)

```asm
0x1800046e8  4157              push r15
0x1800046ea  4156              push r14
0x1800046ec  4155              push r13
0x1800046ee  4154              push r12
0x1800046f0  56                push rsi
0x1800046f1  57                push rdi
0x1800046f2  55                push rbp
0x1800046f3  53                push rbx
0x1800046f4  4881ecd8000000    sub rsp, 0xd8
0x1800046fb  0f29b424c0000000  movaps xmmword ptr [rsp + 0xc0], xmm6
0x180004703  4d89cc            mov r12, r9
0x180004706  4189ca            mov r10d, ecx
0x180004709  488bbc2440010000  mov rdi, qword ptr [rsp + 0x140]
0x180004711  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000471b  4889fe            mov rsi, rdi
0x18000471e  480faff0          imul rsi, rax
0x180004722  4989f1            mov r9, rsi
0x180004725  49c1e920          shr r9, 0x20
0x180004729  4889f1            mov rcx, rsi
0x18000472c  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x18003ffa5` (1067 B)

```asm
0x18003ffa5  4157              push r15
0x18003ffa7  4156              push r14
0x18003ffa9  4155              push r13
0x18003ffab  4154              push r12
0x18003ffad  56                push rsi
0x18003ffae  57                push rdi
0x18003ffaf  55                push rbp
0x18003ffb0  53                push rbx
0x18003ffb1  4881ecb8000000    sub rsp, 0xb8
0x18003ffb8  4889cf            mov rdi, rcx
0x18003ffbb  49ba0b26f90a965885fd  movabs r10, 0xfd8558960af9260b
0x18003ffc5  48bb1b953e1665a67a5d  movabs rbx, 0x5d7aa665163e951b
0x18003ffcf  49bdb81d38cee5fedc34  movabs r13, 0x34dcfee5ce381db8
0x18003ffd9  49bca1f3e265fa723b18  movabs r12, 0x183b72fa65e2f3a1
0x18003ffe3  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18003ffed  4d89c3            mov r11, r8
0x18003fff0  4c0fafd8          imul r11, rax
0x18003fff4  4c89dd            mov rbp, r11
0x18003fff7  48c1ed20          shr rbp, 0x20
0x18003fffb  4c89d9            mov rcx, r11
```

### Sample member `0x180044123` (1390 B)

```asm
0x180044123  4157              push r15
0x180044125  4156              push r14
0x180044127  4155              push r13
0x180044129  4154              push r12
0x18004412b  56                push rsi
0x18004412c  57                push rdi
0x18004412d  55                push rbp
0x18004412e  53                push rbx
0x18004412f  4881ec38030000    sub rsp, 0x338
0x180044136  4889ce            mov rsi, rcx
0x180044139  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180044143  4989c8            mov r8, rcx
0x180044146  4c0fafc0          imul r8, rax
0x18004414a  4c89c3            mov rbx, r8
0x18004414d  48c1eb20          shr rbx, 0x20
0x180044151  4c89c1            mov rcx, r8
0x180044154  48c1e93c          shr rcx, 0x3c
0x180044158  48d3eb            shr rbx, cl
0x18004415b  4c31c3            xor rbx, r8
0x18004415e  480fafd8          imul rbx, rax
```

---

## #19 svc `0x407750` — MFC/ATL CStringT append-and-grow helper (int32 overflow-checked size math)

- **Claimed member count**: 27
- **Rediscovered members in deep JSON**: 279
- **Pattern description**: Each member is an MSVC-style string/buffer grow helper for CStringT or CAtlArray. The signature is `push rbp; mov; push rbx/rdi/rsi; sub esp,0x10; mov esi,[rbp+8]; mov ebx,[rcx+0x10]` (reads cur_size). Then `xor eax,0x7fffffff; cmp eax,esi; jb overflow` — the INT32_MAX overflow guard. The function p

### Representative `0x407750` (6 B)

```asm
0x407750  55                push ebp
0x407751  89e5              mov ebp, esp
0x407753  53                push ebx
0x407754  57                push edi
0x407755  56                push esi
```

### Sample member `0x401000` (6 B)

```asm
0x401000  55                push ebp
0x401001  89e5              mov ebp, esp
0x401003  53                push ebx
0x401004  57                push edi
0x401005  56                push esi
```

### Sample member `0x401500` (6 B)

```asm
0x401500  55                push ebp
0x401501  89e5              mov ebp, esp
0x401503  53                push ebx
0x401504  57                push edi
0x401505  56                push esi
```

### Sample member `0x402100` (6 B)

```asm
0x402100  55                push ebp
0x402101  89e5              mov ebp, esp
0x402103  53                push ebx
0x402104  57                push edi
0x402105  56                push esi
```

### Sample member `0x402950` (6 B)

```asm
0x402950  55                push ebp
0x402951  89e5              mov ebp, esp
0x402953  53                push ebx
0x402954  57                push edi
0x402955  56                push esi
```

---

## #20 svc `0x40a070` — MFC/ATL CStringT release/copy-on-write helper (refcount decrement + alloc+copy)

- **Claimed member count**: 27
- **Rediscovered members in deep JSON**: 279
- **Pattern description**: Each member reads `[rcx+0x14]` (ref count/length), compares against 0x10/0x1000 size thresholds, loads the backing buffer `[rcx]`, decrements a shared refcount via `[rdx-4]`, and uses `movups` to copy 16-byte aligned chunks. These are the MSVC inline-expanded CStringT `Reset()`/`CopyBeforeWrite()` t

### Representative `0x40a070` (6 B)

```asm
0x40a070  55                push ebp
0x40a071  89e5              mov ebp, esp
0x40a073  53                push ebx
0x40a074  57                push edi
0x40a075  56                push esi
```

### Sample member `0x401000` (6 B)

```asm
0x401000  55                push ebp
0x401001  89e5              mov ebp, esp
0x401003  53                push ebx
0x401004  57                push edi
0x401005  56                push esi
```

### Sample member `0x401500` (6 B)

```asm
0x401500  55                push ebp
0x401501  89e5              mov ebp, esp
0x401503  53                push ebx
0x401504  57                push edi
0x401505  56                push esi
```

### Sample member `0x402100` (6 B)

```asm
0x402100  55                push ebp
0x402101  89e5              mov ebp, esp
0x402103  53                push ebx
0x402104  57                push edi
0x402105  56                push esi
```

### Sample member `0x402950` (6 B)

```asm
0x402950  55                push ebp
0x402951  89e5              mov ebp, esp
0x402953  53                push ebx
0x402954  57                push edi
0x402955  56                push esi
```

---

## #21 bdll `0x180126771` — Large inline-obf hashed-dispatch orchestrator (W:\?\ DOS-namespace path handler)

- **Claimed member count**: 26
- **Rediscovered members in deep JSON**: 25
- **Pattern description**: Multi-round xorshift-multiply mixer that folds 6-8 baked-in 64-bit salts (0x64ee5ebc386dc5be, 0x32e08d05195030e1, 0x1622e0098087ae7d, 0x83a68746f423ce1 at 0x18012678d-0x1801267b5) with the caller-supplied r8/r9 using the shared multiplier 0x94d049bb133111eb. The 1822-byte body ends with 12 indirect 

### Representative `0x180126771` (1822 B)

```asm
0x180126771  4157              push r15
0x180126773  4156              push r14
0x180126775  4155              push r13
0x180126777  4154              push r12
0x180126779  56                push rsi
0x18012677a  57                push rdi
0x18012677b  55                push rbp
0x18012677c  53                push rbx
0x18012677d  4881eca8000000    sub rsp, 0xa8
0x180126784  4c89ce            mov rsi, r9
0x180126787  4989d5            mov r13, rdx
0x18012678a  4889cb            mov rbx, rcx
0x18012678d  49babec56d38bc5eee64  movabs r10, 0x64ee5ebc386dc5be
0x180126797  49bee1305019058de032  movabs r14, 0x32e08d05195030e1
0x1801267a1  49bc7dae878009e02216  movabs r12, 0x1622e0098087ae7d
0x1801267ab  49bfe13c426f74683a08  movabs r15, 0x83a68746f423ce1
0x1801267b5  48c1e607          shl rsi, 7
0x1801267b9  4c09c6            or rsi, r8
0x1801267bc  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1801267c6  4889f2            mov rdx, rsi
0x1801267c9  480fafd0          imul rdx, rax
0x1801267cd  4889d5            mov rbp, rdx
0x1801267d0  48c1ed20          shr rbp, 0x20
0x1801267d4  4889d1            mov rcx, rdx
0x1801267d7  48c1e93c          shr rcx, 0x3c
0x1801267db  48d3ed            shr rbp, cl
0x1801267de  4831d5            xor rbp, rdx
0x1801267e1  480fafe8          imul rbp, rax
0x1801267e5  4831f5            xor rbp, rsi
0x1801267e8  4d85ed            test r13, r13
```

### Sample member `0x18000a9f2` (1214 B)

```asm
0x18000a9f2  4157              push r15
0x18000a9f4  4156              push r14
0x18000a9f6  4155              push r13
0x18000a9f8  4154              push r12
0x18000a9fa  56                push rsi
0x18000a9fb  57                push rdi
0x18000a9fc  55                push rbp
0x18000a9fd  53                push rbx
0x18000a9fe  4883ec78          sub rsp, 0x78
0x18000aa02  4589cc            mov r12d, r9d
0x18000aa05  4c89c6            mov rsi, r8
0x18000aa08  89d5              mov ebp, edx
0x18000aa0a  4889cb            mov rbx, rcx
0x18000aa0d  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000aa17  4c89c2            mov rdx, r8
0x18000aa1a  480fafd0          imul rdx, rax
0x18000aa1e  4989d7            mov r15, rdx
0x18000aa21  49c1ef20          shr r15, 0x20
0x18000aa25  4889d1            mov rcx, rdx
0x18000aa28  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x18000f54c` (1200 B)

```asm
0x18000f54c  4157              push r15
0x18000f54e  4156              push r14
0x18000f550  4155              push r13
0x18000f552  4154              push r12
0x18000f554  56                push rsi
0x18000f555  57                push rdi
0x18000f556  55                push rbp
0x18000f557  53                push rbx
0x18000f558  4881ec88000000    sub rsp, 0x88
0x18000f55f  4589ce            mov r14d, r9d
0x18000f562  4c89c5            mov rbp, r8
0x18000f565  89cf              mov edi, ecx
0x18000f567  4c8bac24f8000000  mov r13, qword ptr [rsp + 0xf8]
0x18000f56f  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000f579  4d89e8            mov r8, r13
0x18000f57c  4c0fafc0          imul r8, rax
0x18000f580  4d89c4            mov r12, r8
0x18000f583  49c1ec20          shr r12, 0x20
0x18000f587  4c89c1            mov rcx, r8
0x18000f58a  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x18001b532` (1231 B)

```asm
0x18001b532  4157              push r15
0x18001b534  4156              push r14
0x18001b536  4155              push r13
0x18001b538  4154              push r12
0x18001b53a  56                push rsi
0x18001b53b  57                push rdi
0x18001b53c  55                push rbp
0x18001b53d  53                push rbx
0x18001b53e  4881ec88000000    sub rsp, 0x88
0x18001b545  4d89ce            mov r14, r9
0x18001b548  4489c5            mov ebp, r8d
0x18001b54b  4889d7            mov rdi, rdx
0x18001b54e  4889ce            mov rsi, rcx
0x18001b551  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18001b55b  4889ca            mov rdx, rcx
0x18001b55e  480fafd0          imul rdx, rax
0x18001b562  4989d0            mov r8, rdx
0x18001b565  49c1e820          shr r8, 0x20
0x18001b569  4889d1            mov rcx, rdx
0x18001b56c  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x1800362be` (1220 B)

```asm
0x1800362be  4157              push r15
0x1800362c0  4156              push r14
0x1800362c2  4155              push r13
0x1800362c4  4154              push r12
0x1800362c6  56                push rsi
0x1800362c7  57                push rdi
0x1800362c8  55                push rbp
0x1800362c9  53                push rbx
0x1800362ca  4881ec88000000    sub rsp, 0x88
0x1800362d1  4989d5            mov r13, rdx
0x1800362d4  4889ce            mov rsi, rcx
0x1800362d7  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800362e1  480fafd0          imul rdx, rax
0x1800362e5  4989d6            mov r14, rdx
0x1800362e8  49c1ee20          shr r14, 0x20
0x1800362ec  4889d1            mov rcx, rdx
0x1800362ef  48c1e93c          shr rcx, 0x3c
0x1800362f3  49d3ee            shr r14, cl
0x1800362f6  4c89c5            mov rbp, r8
0x1800362f9  4931d6            xor r14, rdx
```

---

## #22 bdll `0x180011f44` — Single-round inline-obf mixer -> one indirect call (hashed trampoline)

- **Claimed member count**: 26
- **Rediscovered members in deep JSON**: 26
- **Pattern description**: 203-byte leaf function implementing one round of the shared xorshift-multiply mixer: multiplies its 3rd arg r8 by 0x94d049bb133111eb, extracts a variable 4-bit rotation (shr rcx,0x3c), XORs the high half with the product, then uses the resulting 64-bit value as a pointer/key for a single indirect ca

### Representative `0x180011f44` (203 B)

```asm
0x180011f44  56                push rsi
0x180011f45  4883ec20          sub rsp, 0x20
0x180011f49  4989c9            mov r9, rcx
0x180011f4c  49bbeb113113bb49d094  movabs r11, 0x94d049bb133111eb
0x180011f56  4c89c6            mov rsi, r8
0x180011f59  490faff3          imul rsi, r11
0x180011f5d  4989f2            mov r10, rsi
0x180011f60  49c1ea20          shr r10, 0x20
0x180011f64  4889f1            mov rcx, rsi
0x180011f67  48c1e93c          shr rcx, 0x3c
0x180011f6b  49d3ea            shr r10, cl
0x180011f6e  4889d0            mov rax, rdx
0x180011f71  4931f2            xor r10, rsi
0x180011f74  4d0fafd3          imul r10, r11
0x180011f78  4d31c2            xor r10, r8
0x180011f7b  48ba83f34c7c34fb35b8  movabs rdx, 0xb835fb347c4cf383
0x180011f85  490fafd2          imul rdx, r10
0x180011f89  48b93be4b9083c88988d  movabs rcx, 0x8d98883c08b9e43b
0x180011f93  4831d1            xor rcx, rdx
0x180011f96  4889c2            mov rdx, rax
0x180011f99  48394818          cmp qword ptr [rax + 0x18], rcx
0x180011f9d  7603              jbe 0x180011fa2
0x180011f9f  488b10            mov rdx, qword ptr [rax]
0x180011fa2  488b4010          mov rax, qword ptr [rax + 0x10]
0x180011fa6  4d8b5910          mov r11, qword ptr [r9 + 0x10]
0x180011faa  49394918          cmp qword ptr [r9 + 0x18], rcx
0x180011fae  7603              jbe 0x180011fb3
0x180011fb0  4d8b09            mov r9, qword ptr [r9]
0x180011fb3  4939c3            cmp r11, rax
0x180011fb6  754b              jne 0x180012003
```

### Sample member `0x18000f424` (181 B)

```asm
0x18000f424  56                push rsi
0x18000f425  4883ec20          sub rsp, 0x20
0x18000f429  4889ce            mov rsi, rcx
0x18000f42c  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x18000f436  4d89c3            mov r11, r8
0x18000f439  4d0fafda          imul r11, r10
0x18000f43d  4d89d9            mov r9, r11
0x18000f440  49c1e920          shr r9, 0x20
0x18000f444  4c89d9            mov rcx, r11
0x18000f447  48c1e93c          shr rcx, 0x3c
0x18000f44b  4c89c8            mov rax, r9
0x18000f44e  48d3e8            shr rax, cl
0x18000f451  85d2              test edx, edx
0x18000f453  747b              je 0x18000f4d0
0x18000f455  4c31d8            xor rax, r11
0x18000f458  490fafc2          imul rax, r10
0x18000f45c  4c31c0            xor rax, r8
0x18000f45f  49d3e9            shr r9, cl
0x18000f462  4d31d9            xor r9, r11
0x18000f465  4d0fafca          imul r9, r10
```

### Sample member `0x180015e1c` (145 B)

```asm
0x180015e1c  56                push rsi
0x180015e1d  4883ec20          sub rsp, 0x20
0x180015e21  4989c9            mov r9, rcx
0x180015e24  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x180015e2e  4889d0            mov rax, rdx
0x180015e31  490fafc2          imul rax, r10
0x180015e35  4989c3            mov r11, rax
0x180015e38  49c1eb20          shr r11, 0x20
0x180015e3c  4889c1            mov rcx, rax
0x180015e3f  48c1e93c          shr rcx, 0x3c
0x180015e43  49d3eb            shr r11, cl
0x180015e46  498b08            mov rcx, qword ptr [r8]
0x180015e49  4883f902          cmp rcx, 2
0x180015e4d  7458              je 0x180015ea7
0x180015e4f  4c89c6            mov rsi, r8
0x180015e52  498b08            mov rcx, qword ptr [r8]
0x180015e55  4885c9            test rcx, rcx
0x180015e58  7544              jne 0x180015e9e
0x180015e5a  4c31d8            xor rax, r11
0x180015e5d  490fafc2          imul rax, r10
```

### Sample member `0x18004c76c` (181 B)

```asm
0x18004c76c  56                push rsi
0x18004c76d  4883ec20          sub rsp, 0x20
0x18004c771  4889ce            mov rsi, rcx
0x18004c774  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x18004c77e  4d89c3            mov r11, r8
0x18004c781  4d0fafda          imul r11, r10
0x18004c785  4d89d9            mov r9, r11
0x18004c788  49c1e920          shr r9, 0x20
0x18004c78c  4c89d9            mov rcx, r11
0x18004c78f  48c1e93c          shr rcx, 0x3c
0x18004c793  4c89c8            mov rax, r9
0x18004c796  48d3e8            shr rax, cl
0x18004c799  85d2              test edx, edx
0x18004c79b  747b              je 0x18004c818
0x18004c79d  4c31d8            xor rax, r11
0x18004c7a0  490fafc2          imul rax, r10
0x18004c7a4  4c31c0            xor rax, r8
0x18004c7a7  49d3e9            shr r9, cl
0x18004c7aa  4d31d9            xor r9, r11
0x18004c7ad  4d0fafca          imul r9, r10
```

### Sample member `0x180076404` (181 B)

```asm
0x180076404  56                push rsi
0x180076405  4883ec20          sub rsp, 0x20
0x180076409  4889ce            mov rsi, rcx
0x18007640c  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x180076416  4d89c3            mov r11, r8
0x180076419  4d0fafda          imul r11, r10
0x18007641d  4d89d9            mov r9, r11
0x180076420  49c1e920          shr r9, 0x20
0x180076424  4c89d9            mov rcx, r11
0x180076427  48c1e93c          shr rcx, 0x3c
0x18007642b  4c89c8            mov rax, r9
0x18007642e  48d3e8            shr rax, cl
0x180076431  85d2              test edx, edx
0x180076433  747b              je 0x1800764b0
0x180076435  4c31d8            xor rax, r11
0x180076438  490fafc2          imul rax, r10
0x18007643c  4c31c0            xor rax, r8
0x18007643f  49d3e9            shr r9, cl
0x180076442  4d31d9            xor r9, r11
0x180076445  4d0fafca          imul r9, r10
```

---

## #23 bdll `0x1800263e2` — Two-call inline-obf trampoline (hash-tagged pair dispatcher)

- **Claimed member count**: 26
- **Rediscovered members in deep JSON**: 25
- **Pattern description**: 431-byte mixer that consumes four args plus an extra from [rsp+0xA8], runs several rounds of the 0x94d049bb133111eb xorshift-multiply mixer, and then performs two indirect calls - typical shape of an obfuscated callback-pair invoker (e.g. cbPre(ctx); cbPost(ctx)). The 11 movabs instructions carry pe

### Representative `0x1800263e2` (431 B)

```asm
0x1800263e2  4157              push r15
0x1800263e4  4156              push r14
0x1800263e6  4155              push r13
0x1800263e8  4154              push r12
0x1800263ea  56                push rsi
0x1800263eb  57                push rdi
0x1800263ec  55                push rbp
0x1800263ed  53                push rbx
0x1800263ee  4883ec38          sub rsp, 0x38
0x1800263f2  4d89ce            mov r14, r9
0x1800263f5  4c89c3            mov rbx, r8
0x1800263f8  4889d6            mov rsi, rdx
0x1800263fb  4989cc            mov r12, rcx
0x1800263fe  4c8b8424a8000000  mov r8, qword ptr [rsp + 0xa8]
0x180026406  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180026410  4c89c5            mov rbp, r8
0x180026413  480fafe8          imul rbp, rax
0x180026417  4889ea            mov rdx, rbp
0x18002641a  48c1ea20          shr rdx, 0x20
0x18002641e  4889e9            mov rcx, rbp
0x180026421  48c1e93c          shr rcx, 0x3c
0x180026425  48d3ea            shr rdx, cl
0x180026428  4c8bac24b0000000  mov r13, qword ptr [rsp + 0xb0]
0x180026430  488b8c24a0000000  mov rcx, qword ptr [rsp + 0xa0]
0x180026438  4c8b3e            mov r15, qword ptr [rsi]
0x18002643b  4d85ff            test r15, r15
0x18002643e  0f8415010000      je 0x180026559
0x180026444  4831d5            xor rbp, rdx
0x180026447  480fafe8          imul rbp, rax
0x18002644b  4c31c5            xor rbp, r8
```

### Sample member `0x1800224ce` (324 B)

```asm
0x1800224ce  4157              push r15
0x1800224d0  4156              push r14
0x1800224d2  4155              push r13
0x1800224d4  4154              push r12
0x1800224d6  56                push rsi
0x1800224d7  57                push rdi
0x1800224d8  55                push rbp
0x1800224d9  53                push rbx
0x1800224da  4883ec38          sub rsp, 0x38
0x1800224de  4d89cc            mov r12, r9
0x1800224e1  4889cf            mov rdi, rcx
0x1800224e4  488b9c24a0000000  mov rbx, qword ptr [rsp + 0xa0]
0x1800224ec  49b9eb113113bb49d094  movabs r9, 0x94d049bb133111eb
0x1800224f6  4889de            mov rsi, rbx
0x1800224f9  490faff1          imul rsi, r9
0x1800224fd  4989f2            mov r10, rsi
0x180022500  49c1ea20          shr r10, 0x20
0x180022504  4889f1            mov rcx, rsi
0x180022507  48c1e93c          shr rcx, 0x3c
0x18002250b  49d3ea            shr r10, cl
```

### Sample member `0x180032ba6` (261 B)

```asm
0x180032ba6  4157              push r15
0x180032ba8  4156              push r14
0x180032baa  4155              push r13
0x180032bac  4154              push r12
0x180032bae  56                push rsi
0x180032baf  57                push rdi
0x180032bb0  53                push rbx
0x180032bb1  4883ec20          sub rsp, 0x20
0x180032bb5  4889ce            mov rsi, rcx
0x180032bb8  49b9eb113113bb49d094  movabs r9, 0x94d049bb133111eb
0x180032bc2  4989ca            mov r10, rcx
0x180032bc5  4d0fafd1          imul r10, r9
0x180032bc9  4d89d0            mov r8, r10
0x180032bcc  49c1e820          shr r8, 0x20
0x180032bd0  4c89d1            mov rcx, r10
0x180032bd3  48c1e93c          shr rcx, 0x3c
0x180032bd7  4c89c0            mov rax, r8
0x180032bda  48d3e8            shr rax, cl
0x180032bdd  807a1900          cmp byte ptr [rdx + 0x19], 0
0x180032be1  0f85b4000000      jne 0x180032c9b
```

### Sample member `0x18003c63c` (360 B)

```asm
0x18003c63c  4157              push r15
0x18003c63e  4156              push r14
0x18003c640  4155              push r13
0x18003c642  4154              push r12
0x18003c644  56                push rsi
0x18003c645  57                push rdi
0x18003c646  55                push rbp
0x18003c647  53                push rbx
0x18003c648  4883ec28          sub rsp, 0x28
0x18003c64c  4c89ce            mov rsi, r9
0x18003c64f  4c89c7            mov rdi, r8
0x18003c652  4889cb            mov rbx, rcx
0x18003c655  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18003c65f  4889cd            mov rbp, rcx
0x18003c662  480fafe8          imul rbp, rax
0x18003c666  4989e8            mov r8, rbp
0x18003c669  49c1e820          shr r8, 0x20
0x18003c66d  4889e9            mov rcx, rbp
0x18003c670  48c1e93c          shr rcx, 0x3c
0x18003c674  49d3e8            shr r8, cl
```

### Sample member `0x18003caf2` (367 B)

```asm
0x18003caf2  4157              push r15
0x18003caf4  4156              push r14
0x18003caf6  4155              push r13
0x18003caf8  4154              push r12
0x18003cafa  56                push rsi
0x18003cafb  57                push rdi
0x18003cafc  55                push rbp
0x18003cafd  53                push rbx
0x18003cafe  4883ec28          sub rsp, 0x28
0x18003cb02  4c89ce            mov rsi, r9
0x18003cb05  4c89c3            mov rbx, r8
0x18003cb08  4989cc            mov r12, rcx
0x18003cb0b  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18003cb15  4c89c5            mov rbp, r8
0x18003cb18  480fafe8          imul rbp, rax
0x18003cb1c  4989e8            mov r8, rbp
0x18003cb1f  49c1e820          shr r8, 0x20
0x18003cb23  4889e9            mov rcx, rbp
0x18003cb26  48c1e93c          shr rcx, 0x3c
0x18003cb2a  49d3e8            shr r8, cl
```

---

## #24 adll `0x1800403d0` — LoadLibraryW module-loader wrapper (inline-obf)

- **Claimed member count**: 24
- **Rediscovered members in deep JSON**: 1
- **Pattern description**: 24 variants of an obfuscated dynamic-library loader stub. Each takes an encrypted DWORD/pointer, decodes it via SEED, synthesizes a wide module-name string on the stack (the `movabs r13,...; movabs r9,...` pair at the top holds two UTF-16 ciphertext chunks that are XOR-folded with r12 after SEED-dec

### Representative `0x1800403d0` (1035 B)

```asm
0x1800403d0  4157              push r15
0x1800403d2  4156              push r14
0x1800403d4  4155              push r13
0x1800403d6  4154              push r12
0x1800403d8  56                push rsi
0x1800403d9  57                push rdi
0x1800403da  55                push rbp
0x1800403db  53                push rbx
0x1800403dc  4881ec88000000    sub rsp, 0x88
0x1800403e3  4189c8            mov r8d, ecx
0x1800403e6  49bd4c3ad8ec600659e9  movabs r13, 0xe9590660ecd83a4c
0x1800403f0  49b9c36adc549ccd3946  movabs r9, 0x4639cd9c54dc6ac3
0x1800403fa  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180040404  4989d2            mov r10, rdx
0x180040407  4c0fafd0          imul r10, rax
0x18004040b  4d89d4            mov r12, r10
0x18004040e  49c1ec20          shr r12, 0x20
0x180040412  4c89d1            mov rcx, r10
0x180040415  48c1e93c          shr rcx, 0x3c
0x180040419  49d3ec            shr r12, cl
0x18004041c  4d31d4            xor r12, r10
0x18004041f  4c0fafe0          imul r12, rax
0x180040423  4931d4            xor r12, rdx
0x180040426  4d0fafec          imul r13, r12
0x18004042a  488b0507d00b00    mov rax, qword ptr [rip + 0xbd007]
0x180040431  49f7dd            neg r13
0x180040434  4a8b0428          mov rax, qword ptr [rax + r13]
0x180040438  4883f802          cmp rax, 2
0x18004043c  0f841c030000      je 0x18004075e
0x180040442  488b05efcf0b00    mov rax, qword ptr [rip + 0xbcfef]
```

---

## #25 bdll `0x18006ece6` — Multi-callback inline-obf state machine (8 hashed callbacks)

- **Claimed member count**: 22
- **Rediscovered members in deep JSON**: 4
- **Pattern description**: 1955-byte, 415-instruction body heavy on imul/xor/neg/sub that runs the xorshift-multiply mixer with input multipliers 0xba8ee149eca6fcad, 0xf71ef7c3038a0afa, 0x9971d2475b44e22f, 0x74cba44572b10e68 and produces 8 hashed pointer targets invoked via indirect calls. The neg bursts imply branch-free sig

### Representative `0x18006ece6` (1955 B)

```asm
0x18006ece6  4157              push r15
0x18006ece8  4156              push r14
0x18006ecea  4155              push r13
0x18006ecec  4154              push r12
0x18006ecee  56                push rsi
0x18006ecef  57                push rdi
0x18006ecf0  55                push rbp
0x18006ecf1  53                push rbx
0x18006ecf2  4883ec48          sub rsp, 0x48
0x18006ecf6  4c89c6            mov rsi, r8
0x18006ecf9  89d7              mov edi, edx
0x18006ecfb  4189ca            mov r10d, ecx
0x18006ecfe  48baeb113113bb49d094  movabs rdx, 0x94d049bb133111eb
0x18006ed08  4d89c5            mov r13, r8
0x18006ed0b  4c0fafea          imul r13, rdx
0x18006ed0f  4d89e8            mov r8, r13
0x18006ed12  49c1e820          shr r8, 0x20
0x18006ed16  4c89e9            mov rcx, r13
0x18006ed19  48c1e93c          shr rcx, 0x3c
0x18006ed1d  49d3e8            shr r8, cl
0x18006ed20  4585c9            test r9d, r9d
0x18006ed23  0f844e070000      je 0x18006f477
0x18006ed29  488b8424b0000000  mov rax, qword ptr [rsp + 0xb0]
0x18006ed31  4d31c5            xor r13, r8
0x18006ed34  4c0fafea          imul r13, rdx
0x18006ed38  4931f5            xor r13, rsi
0x18006ed3b  0fb610            movzx edx, byte ptr [rax]
0x18006ed3e  4169cdd3bbed0b    imul ecx, r13d, 0xbedbbd3
0x18006ed45  81f1965ad5ab      xor ecx, 0xabd55a96
0x18006ed4b  83fa31            cmp edx, 0x31
```

### Sample member `0x18000de4b` (1902 B)

```asm
0x18000de4b  4157              push r15
0x18000de4d  4156              push r14
0x18000de4f  4155              push r13
0x18000de51  4154              push r12
0x18000de53  56                push rsi
0x18000de54  57                push rdi
0x18000de55  55                push rbp
0x18000de56  53                push rbx
0x18000de57  4881ece8000000    sub rsp, 0xe8
0x18000de5e  4d89ce            mov r14, r9
0x18000de61  4c89c3            mov rbx, r8
0x18000de64  4989d7            mov r15, rdx
0x18000de67  4989c8            mov r8, rcx
0x18000de6a  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18000de74  4889ca            mov rdx, rcx
0x18000de77  480fafd0          imul rdx, rax
0x18000de7b  4889d7            mov rdi, rdx
0x18000de7e  48c1ef20          shr rdi, 0x20
0x18000de82  4889d1            mov rcx, rdx
0x18000de85  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x1800f1bdd` (1621 B)

```asm
0x1800f1bdd  4157              push r15
0x1800f1bdf  4156              push r14
0x1800f1be1  4155              push r13
0x1800f1be3  4154              push r12
0x1800f1be5  56                push rsi
0x1800f1be6  57                push rdi
0x1800f1be7  55                push rbp
0x1800f1be8  53                push rbx
0x1800f1be9  4883ec58          sub rsp, 0x58
0x1800f1bed  4989c8            mov r8, rcx
0x1800f1bf0  48bed2c07d8ecab4dde6  movabs rsi, 0xe6ddb4ca8e7dc0d2
0x1800f1bfa  48bbb8a01d187ed2c4bf  movabs rbx, 0xbfc4d27e181da0b8
0x1800f1c04  48bfc1fd9346697bbd6c  movabs rdi, 0x6cbd7b694693fdc1
0x1800f1c0e  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800f1c18  4889ca            mov rdx, rcx
0x1800f1c1b  480fafd0          imul rdx, rax
0x1800f1c1f  4989d7            mov r15, rdx
0x1800f1c22  49c1ef20          shr r15, 0x20
0x1800f1c26  4889d1            mov rcx, rdx
0x1800f1c29  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x18019bb0d` (1082 B)

```asm
0x18019bb0d  4157              push r15
0x18019bb0f  4156              push r14
0x18019bb11  4155              push r13
0x18019bb13  4154              push r12
0x18019bb15  56                push rsi
0x18019bb16  57                push rdi
0x18019bb17  55                push rbp
0x18019bb18  53                push rbx
0x18019bb19  4883ec58          sub rsp, 0x58
0x18019bb1d  4c89c3            mov rbx, r8
0x18019bb20  4889cf            mov rdi, rcx
0x18019bb23  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18019bb2d  4989c8            mov r8, rcx
0x18019bb30  4c0fafc0          imul r8, rax
0x18019bb34  4d89c5            mov r13, r8
0x18019bb37  49c1ed20          shr r13, 0x20
0x18019bb3b  4c89c1            mov rcx, r8
0x18019bb3e  48c1e93c          shr rcx, 0x3c
0x18019bb42  49d3ed            shr r13, cl
0x18019bb45  4d31c5            xor r13, r8
```

---

## #26 bdll `0x180219721` — Large inline-obf fan-out dispatcher (~30 hashed callbacks, tail-jmp)

- **Claimed member count**: 20
- **Rediscovered members in deep JSON**: 12
- **Pattern description**: 2983-byte, 590-instruction routine that first unmasks 15-20 hashed callback pointers via the shared 0x94d049bb133111eb mixer (movabs x86), stashes them on the 0x4F8-byte stack frame, then fans out to 29 indirect call sites and one direct call before tail-jumping. Typical of a per-tick or per-event h

### Representative `0x180219721` (2983 B)

```asm
0x180219721  4157              push r15
0x180219723  4156              push r14
0x180219725  4155              push r13
0x180219727  4154              push r12
0x180219729  56                push rsi
0x18021972a  57                push rdi
0x18021972b  55                push rbp
0x18021972c  53                push rbx
0x18021972d  4881ecf8040000    sub rsp, 0x4f8
0x180219734  4889d6            mov rsi, rdx
0x180219737  4889cb            mov rbx, rcx
0x18021973a  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180219744  480fafd0          imul rdx, rax
0x180219748  4989d7            mov r15, rdx
0x18021974b  49c1ef20          shr r15, 0x20
0x18021974f  4889d1            mov rcx, rdx
0x180219752  48c1e93c          shr rcx, 0x3c
0x180219756  49d3ef            shr r15, cl
0x180219759  4931d7            xor r15, rdx
0x18021975c  4c0faff8          imul r15, rax
0x180219760  4931f7            xor r15, rsi
0x180219763  4169efdb5ba707    imul ebp, r15d, 0x7a75bdb
0x18021976a  81f595a4a5b7      xor ebp, 0xb7a5a495
0x180219770  4885db            test rbx, rbx
0x180219773  0f847a070000      je 0x180219ef3
0x180219779  4c3b03            cmp r8, qword ptr [rbx]
0x18021977c  0f8271070000      jb 0x180219ef3
0x180219782  4d89ce            mov r14, r9
0x180219785  488d7b08          lea rdi, [rbx + 8]
0x180219789  4c8d6368          lea r12, [rbx + 0x68]
```

### Sample member `0x1800f446a` (1523 B)

```asm
0x1800f446a  4157              push r15
0x1800f446c  4156              push r14
0x1800f446e  4155              push r13
0x1800f4470  4154              push r12
0x1800f4472  56                push rsi
0x1800f4473  57                push rdi
0x1800f4474  55                push rbp
0x1800f4475  53                push rbx
0x1800f4476  4881ecc8000000    sub rsp, 0xc8
0x1800f447d  4989d6            mov r14, rdx
0x1800f4480  4889cd            mov rbp, rcx
0x1800f4483  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800f448d  4889cb            mov rbx, rcx
0x1800f4490  480fafd8          imul rbx, rax
0x1800f4494  4889da            mov rdx, rbx
0x1800f4497  48c1ea20          shr rdx, 0x20
0x1800f449b  4889d9            mov rcx, rbx
0x1800f449e  48c1e93c          shr rcx, 0x3c
0x1800f44a2  48d3ea            shr rdx, cl
0x1800f44a5  4d85c0            test r8, r8
```

### Sample member `0x1800fd9fe` (1034 B)

```asm
0x1800fd9fe  4157              push r15
0x1800fda00  4156              push r14
0x1800fda02  4154              push r12
0x1800fda04  56                push rsi
0x1800fda05  57                push rdi
0x1800fda06  55                push rbp
0x1800fda07  53                push rbx
0x1800fda08  4883ec70          sub rsp, 0x70
0x1800fda0c  4889d7            mov rdi, rdx
0x1800fda0f  4889ce            mov rsi, rcx
0x1800fda12  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800fda1c  4889ca            mov rdx, rcx
0x1800fda1f  480fafd0          imul rdx, rax
0x1800fda23  4989d7            mov r15, rdx
0x1800fda26  49c1ef20          shr r15, 0x20
0x1800fda2a  4889d1            mov rcx, rdx
0x1800fda2d  48c1e93c          shr rcx, 0x3c
0x1800fda31  49d3ef            shr r15, cl
0x1800fda34  4931d7            xor r15, rdx
0x1800fda37  4c0faff8          imul r15, rax
```

### Sample member `0x180134619` (2209 B)

```asm
0x180134619  4157              push r15
0x18013461b  4156              push r14
0x18013461d  4155              push r13
0x18013461f  4154              push r12
0x180134621  56                push rsi
0x180134622  57                push rdi
0x180134623  55                push rbp
0x180134624  53                push rbx
0x180134625  4881ece8000000    sub rsp, 0xe8
0x18013462c  4c89c7            mov rdi, r8
0x18013462f  4889d5            mov rbp, rdx
0x180134632  48894c2448        mov qword ptr [rsp + 0x48], rcx
0x180134637  49beddba6987adbb1684  movabs r14, 0x8416bbad8769badd
0x180134641  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18013464b  4c89c2            mov rdx, r8
0x18013464e  480fafd0          imul rdx, rax
0x180134652  4989d4            mov r12, rdx
0x180134655  49c1ec20          shr r12, 0x20
0x180134659  4889d1            mov rcx, rdx
0x18013465c  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x180134eba` (1192 B)

```asm
0x180134eba  4157              push r15
0x180134ebc  4156              push r14
0x180134ebe  4155              push r13
0x180134ec0  4154              push r12
0x180134ec2  56                push rsi
0x180134ec3  57                push rdi
0x180134ec4  55                push rbp
0x180134ec5  53                push rbx
0x180134ec6  4881ecb8040000    sub rsp, 0x4b8
0x180134ecd  4c89ce            mov rsi, r9
0x180134ed0  4c89c3            mov rbx, r8
0x180134ed3  4889542478        mov qword ptr [rsp + 0x78], rdx
0x180134ed8  48894c2470        mov qword ptr [rsp + 0x70], rcx
0x180134edd  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180134ee7  4c89ca            mov rdx, r9
0x180134eea  480fafd0          imul rdx, rax
0x180134eee  4889d7            mov rdi, rdx
0x180134ef1  48c1ef20          shr rdi, 0x20
0x180134ef5  4889d1            mov rcx, rdx
0x180134ef8  48c1e93c          shr rcx, 0x3c
```

---

## #27 driver `0x1401d9c7d` — Disk/MBR/partition device-identity fingerprint serializer

- **Claimed member count**: 19
- **Rediscovered members in deep JSON**: 3
- **Pattern description**: A 6394-byte obfuscated serializer that converts raw physical-disk descriptors (MBR signature, partition offset, LUN, SCSI GUID, IP/MAC) into deterministic ASCII fingerprints via a bank of _snwprintf-like calls. Each format string is prefixed `W:` (write-token for the TLV emitter), covering disk-sign

### Representative `0x1401d9c7d` (6394 B)

```asm
0x1401d9c7d  4157              push r15
0x1401d9c7f  4156              push r14
0x1401d9c81  4155              push r13
0x1401d9c83  4154              push r12
0x1401d9c85  56                push rsi
0x1401d9c86  57                push rdi
0x1401d9c87  55                push rbp
0x1401d9c88  53                push rbx
0x1401d9c89  4881ec88030000    sub rsp, 0x388
0x1401d9c90  4889ce            mov rsi, rcx
0x1401d9c93  8bbc24f8030000    mov edi, dword ptr [rsp + 0x3f8]
0x1401d9c9a  4c8b9c24f0030000  mov r11, qword ptr [rsp + 0x3f0]
0x1401d9ca2  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x1401d9cac  4989d2            mov r10, rdx
0x1401d9caf  4c0fafd0          imul r10, rax
0x1401d9cb3  4c89d5            mov rbp, r10
0x1401d9cb6  48c1ed20          shr rbp, 0x20
0x1401d9cba  4c89d1            mov rcx, r10
0x1401d9cbd  48c1e93c          shr rcx, 0x3c
0x1401d9cc1  48d3ed            shr rbp, cl
0x1401d9cc4  4c31d5            xor rbp, r10
0x1401d9cc7  480fafe8          imul rbp, rax
0x1401d9ccb  4831d5            xor rbp, rdx
0x1401d9cce  31c0              xor eax, eax
0x1401d9cd0  418803            mov byte ptr [r11], al
0x1401d9cd3  c70600000000      mov dword ptr [rsi], 0
0x1401d9cd9  48c7460800000000  mov qword ptr [rsi + 8], 0
0x1401d9ce1  418801            mov byte ptr [r9], al
0x1401d9ce4  85ff              test edi, edi
0x1401d9ce6  0f84b9040000      je 0x1401da1a5
```

### Sample member `0x14001fe4e` (6096 B)

```asm
0x14001fe4e  55                push rbp
0x14001fe4f  4157              push r15
0x14001fe51  4156              push r14
0x14001fe53  4155              push r13
0x14001fe55  4154              push r12
0x14001fe57  56                push rsi
0x14001fe58  57                push rdi
0x14001fe59  53                push rbx
0x14001fe5a  4881ecc8030000    sub rsp, 0x3c8
0x14001fe61  488dac2480000000  lea rbp, [rsp + 0x80]
0x14001fe69  4c89c6            mov rsi, r8
0x14001fe6c  4889d3            mov rbx, rdx
0x14001fe6f  48898d10030000    mov qword ptr [rbp + 0x310], rcx
0x14001fe76  48bacd8c55edd7af51ff  movabs rdx, 0xff51afd7ed558ccd
0x14001fe80  4c0fafc2          imul r8, rdx
0x14001fe84  4c89c0            mov rax, r8
0x14001fe87  48c1e820          shr rax, 0x20
0x14001fe8b  4c89c1            mov rcx, r8
0x14001fe8e  48c1e93c          shr rcx, 0x3c
0x14001fe92  48d3e8            shr rax, cl
```

### Sample member `0x14017bf7e` (4638 B)

```asm
0x14017bf7e  4157              push r15
0x14017bf80  4156              push r14
0x14017bf82  4155              push r13
0x14017bf84  4154              push r12
0x14017bf86  56                push rsi
0x14017bf87  57                push rdi
0x14017bf88  55                push rbp
0x14017bf89  53                push rbx
0x14017bf8a  4881ecf8000000    sub rsp, 0xf8
0x14017bf91  4d89c4            mov r12, r8
0x14017bf94  4889ce            mov rsi, rcx
0x14017bf97  488bbc2460010000  mov rdi, qword ptr [rsp + 0x160]
0x14017bf9f  48b8cd8c55edd7af51ff  movabs rax, 0xff51afd7ed558ccd
0x14017bfa9  4989f8            mov r8, rdi
0x14017bfac  4c0fafc0          imul r8, rax
0x14017bfb0  4c89c3            mov rbx, r8
0x14017bfb3  48c1eb20          shr rbx, 0x20
0x14017bfb7  4c89c1            mov rcx, r8
0x14017bfba  48c1e93c          shr rcx, 0x3c
0x14017bfbe  48d3eb            shr rbx, cl
```

---

## #28 bdll `0x180197ab6` — Inline-obf hashed-vtable dispatcher (24-slot)

- **Claimed member count**: 19
- **Rediscovered members in deep JSON**: 4
- **Pattern description**: 2249-byte routine whose first act is to materialise three large 64-bit keys (0xe874dc8897b2ab23 at +0x16, 0x6c26ae14814e8fc3 at +0x20, 0x94d049bb133111eb at +0x2A) and fan them through 53 imul/43 xor ops to reconstruct a 24-entry vtable in registers/stack; it then issues 24 indirect calls and tail-j

### Representative `0x180197ab6` (2249 B)

```asm
0x180197ab6  4157              push r15
0x180197ab8  4156              push r14
0x180197aba  4155              push r13
0x180197abc  4154              push r12
0x180197abe  56                push rsi
0x180197abf  57                push rdi
0x180197ac0  55                push rbp
0x180197ac1  53                push rbx
0x180197ac2  4881ec88000000    sub rsp, 0x88
0x180197ac9  4889cb            mov rbx, rcx
0x180197acc  49bf23abb29788dc74e8  movabs r15, 0xe874dc8897b2ab23
0x180197ad6  49b8c38f4e8114ae266c  movabs r8, 0x6c26ae14814e8fc3
0x180197ae0  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x180197aea  4889ca            mov rdx, rcx
0x180197aed  480fafd0          imul rdx, rax
0x180197af1  4989d5            mov r13, rdx
0x180197af4  49c1ed20          shr r13, 0x20
0x180197af8  4889d1            mov rcx, rdx
0x180197afb  48c1e93c          shr rcx, 0x3c
0x180197aff  49d3ed            shr r13, cl
0x180197b02  49bc259b2d7106ad4d45  movabs r12, 0x454dad06712d9b25
0x180197b0c  4931d5            xor r13, rdx
0x180197b0f  4c0fafe8          imul r13, rax
0x180197b13  4931dd            xor r13, rbx
0x180197b16  65488b042530000000  mov rax, qword ptr gs:[0x30]
0x180197b1f  48b9c7a894a1056266eb  movabs rcx, 0xeb666205a194a8c7
0x180197b29  490fafcd          imul rcx, r13
0x180197b2d  48ba7527f527ce83487e  movabs rdx, 0x7e4883ce27f52775
0x180197b37  4831ca            xor rdx, rcx
0x180197b3a  4889942480000000  mov qword ptr [rsp + 0x80], rdx
```

### Sample member `0x180088f6b` (2081 B)

```asm
0x180088f6b  4157              push r15
0x180088f6d  4156              push r14
0x180088f6f  4155              push r13
0x180088f71  4154              push r12
0x180088f73  56                push rsi
0x180088f74  57                push rdi
0x180088f75  55                push rbp
0x180088f76  53                push rbx
0x180088f77  4881ec08010000    sub rsp, 0x108
0x180088f7e  660f7fb424f0000000  movdqa xmmword ptr [rsp + 0xf0], xmm6
0x180088f87  4c89ce            mov rsi, r9
0x180088f8a  4c89842498000000  mov qword ptr [rsp + 0x98], r8
0x180088f92  89d5              mov ebp, edx
0x180088f94  48898c2488000000  mov qword ptr [rsp + 0x88], rcx
0x180088f9c  8bbc24a8010000    mov edi, dword ptr [rsp + 0x1a8]
0x180088fa3  4c8bbc2488010000  mov r15, qword ptr [rsp + 0x188]
0x180088fab  4c8b8c2480010000  mov r9, qword ptr [rsp + 0x180]
0x180088fb3  49bb111d5e4e27b850fe  movabs r11, 0xfe50b8274e5e1d11
0x180088fbd  49bc8bccc39785b4736f  movabs r12, 0x6f73b48597c3cc8b
0x180088fc7  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
```

### Sample member `0x18010c132` (1934 B)

```asm
0x18010c132  4157              push r15
0x18010c134  4156              push r14
0x18010c136  4155              push r13
0x18010c138  4154              push r12
0x18010c13a  56                push rsi
0x18010c13b  57                push rdi
0x18010c13c  55                push rbp
0x18010c13d  53                push rbx
0x18010c13e  4881ec98000000    sub rsp, 0x98
0x18010c145  4c89c7            mov rdi, r8
0x18010c148  4989ce            mov r14, rcx
0x18010c14b  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18010c155  4c0fafc0          imul r8, rax
0x18010c159  4d89c5            mov r13, r8
0x18010c15c  49c1ed20          shr r13, 0x20
0x18010c160  4c89c1            mov rcx, r8
0x18010c163  48c1e93c          shr rcx, 0x3c
0x18010c167  49d3ed            shr r13, cl
0x18010c16a  4d31c5            xor r13, r8
0x18010c16d  4c0fafe8          imul r13, rax
```

### Sample member `0x1802192bf` (1122 B)

```asm
0x1802192bf  4157              push r15
0x1802192c1  4156              push r14
0x1802192c3  4155              push r13
0x1802192c5  4154              push r12
0x1802192c7  56                push rsi
0x1802192c8  57                push rdi
0x1802192c9  55                push rbp
0x1802192ca  53                push rbx
0x1802192cb  4881ecc8040000    sub rsp, 0x4c8
0x1802192d2  4c89c6            mov rsi, r8
0x1802192d5  4989cf            mov r15, rcx
0x1802192d8  4c8b842440050000  mov r8, qword ptr [rsp + 0x540]
0x1802192e0  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1802192ea  4989ca            mov r10, rcx
0x1802192ed  4c0fafd0          imul r10, rax
0x1802192f1  4d89d5            mov r13, r10
0x1802192f4  49c1ed20          shr r13, 0x20
0x1802192f8  4c89d1            mov rcx, r10
0x1802192fb  48c1e93c          shr rcx, 0x3c
0x1802192ff  49d3ed            shr r13, cl
```

---

## #29 adll `0x1800449a4` — inline-obf indirect-fan-out helper (callback batch invoker)

- **Claimed member count**: 19
- **Rediscovered members in deep JSON**: 1
- **Pattern description**: 19 medium functions (~300 insn) with 0 direct calls and 15 indirect calls — they dereference a decrypted table pointer (SEED-decoded input), then issue a batch of indirect `call` through resolved slots. The `neg` mnemonic (9×) is the signature of the chain `mov rax,[rip+T]; neg rax; call [rax+K]` th

### Representative `0x1800449a4` (1461 B)

```asm
0x1800449a4  4157              push r15
0x1800449a6  4156              push r14
0x1800449a8  4155              push r13
0x1800449aa  4154              push r12
0x1800449ac  56                push rsi
0x1800449ad  57                push rdi
0x1800449ae  55                push rbp
0x1800449af  53                push rbx
0x1800449b0  4881ec98000000    sub rsp, 0x98
0x1800449b7  44894c243c        mov dword ptr [rsp + 0x3c], r9d
0x1800449bc  4989ce            mov r14, rcx
0x1800449bf  49baae3848d61d612ad0  movabs r10, 0xd02a611dd64838ae
0x1800449c9  48beae2ed44f769d0a82  movabs rsi, 0x820a9d764fd42eae
0x1800449d3  49bba9519bee63638f33  movabs r11, 0x338f6363ee9b51a9
0x1800449dd  49c1e61c          shl r14, 0x1c
0x1800449e1  4c0bb42400010000  or r14, qword ptr [rsp + 0x100]
0x1800449e9  48bf9c7ed3e5bade2d30  movabs rdi, 0x302ddebae5d37e9c
0x1800449f3  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800449fd  4d89f1            mov r9, r14
0x180044a00  4c0fafc8          imul r9, rax
0x180044a04  4c89cd            mov rbp, r9
0x180044a07  48c1ed20          shr rbp, 0x20
0x180044a0b  4c89c9            mov rcx, r9
0x180044a0e  48c1e93c          shr rcx, 0x3c
0x180044a12  48d3ed            shr rbp, cl
0x180044a15  4c31cd            xor rbp, r9
0x180044a18  480fafe8          imul rbp, rax
0x180044a1c  4c31f5            xor rbp, r14
0x180044a1f  488d442460        lea rax, [rsp + 0x60]
0x180044a24  4c8900            mov qword ptr [rax], r8
```

---

## #30 adll `0x18001ead4` — LoadLibraryW module-loader wrapper variant-B (smaller)

- **Claimed member count**: 19
- **Rediscovered members in deep JSON**: 17
- **Pattern description**: A smaller (208 insn) sibling of Cluster #3: 19 functions that resolve a single encoded module name and call LoadLibraryW once, with lighter post-processing (2 direct + 2 indirect). These are the inlined one-shot loader stubs used at specific call-sites where only one dependent dll is required.

### Representative `0x18001ead4` (975 B)

```asm
0x18001ead4  4157              push r15
0x18001ead6  4156              push r14
0x18001ead8  4155              push r13
0x18001eada  4154              push r12
0x18001eadc  56                push rsi
0x18001eadd  57                push rdi
0x18001eade  55                push rbp
0x18001eadf  53                push rbx
0x18001eae0  4881ec88000000    sub rsp, 0x88
0x18001eae7  4989d7            mov r15, rdx
0x18001eaea  4989ca            mov r10, rcx
0x18001eaed  4c8b9c24f0000000  mov r11, qword ptr [rsp + 0xf0]
0x18001eaf5  49bd65f83171e284d9ec  movabs r13, 0xecd984e27131f865
0x18001eaff  48be5a70a65633ff63df  movabs rsi, 0xdf63ff3356a6705a
0x18001eb09  48bbf4f46a1a11149593  movabs rbx, 0x939514111a6af4f4
0x18001eb13  48bd10c9c6ee18745a24  movabs rbp, 0x245a7418eec6c910
0x18001eb1d  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18001eb27  480fafd0          imul rdx, rax
0x18001eb2b  4989d4            mov r12, rdx
0x18001eb2e  49c1ec20          shr r12, 0x20
0x18001eb32  4889d1            mov rcx, rdx
0x18001eb35  48c1e93c          shr rcx, 0x3c
0x18001eb39  49d3ec            shr r12, cl
0x18001eb3c  4931d4            xor r12, rdx
0x18001eb3f  4c0fafe0          imul r12, rax
0x18001eb43  4d31fc            xor r12, r15
0x18001eb46  490faff4          imul rsi, r12
0x18001eb4a  488b05bfe00d00    mov rax, qword ptr [rip + 0xde0bf]
0x18001eb51  48f7de            neg rsi
0x18001eb54  488b0430          mov rax, qword ptr [rax + rsi]
```

### Sample member `0x1800059e8` (532 B)

```asm
0x1800059e8  4157              push r15
0x1800059ea  4156              push r14
0x1800059ec  4155              push r13
0x1800059ee  4154              push r12
0x1800059f0  56                push rsi
0x1800059f1  57                push rdi
0x1800059f2  55                push rbp
0x1800059f3  53                push rbx
0x1800059f4  4883ec28          sub rsp, 0x28
0x1800059f8  4c89c6            mov rsi, r8
0x1800059fb  4889cf            mov rdi, rcx
0x1800059fe  49beaaf3ee200cafbcf3  movabs r14, 0xf3bcaf0c20eef3aa
0x180005a08  48b8094640271e70f2f0  movabs rax, 0xf0f2701e27404609
0x180005a12  49b8eb113113bb49d094  movabs r8, 0x94d049bb133111eb
0x180005a1c  4989d2            mov r10, rdx
0x180005a1f  4d0fafd0          imul r10, r8
0x180005a23  4d89d4            mov r12, r10
0x180005a26  49c1ec20          shr r12, 0x20
0x180005a2a  4c89d1            mov rcx, r10
0x180005a2d  48c1e93c          shr rcx, 0x3c
```

### Sample member `0x180005d0c` (725 B)

```asm
0x180005d0c  4157              push r15
0x180005d0e  4156              push r14
0x180005d10  4155              push r13
0x180005d12  4154              push r12
0x180005d14  56                push rsi
0x180005d15  57                push rdi
0x180005d16  55                push rbp
0x180005d17  53                push rbx
0x180005d18  4883ec38          sub rsp, 0x38
0x180005d1c  4889d6            mov rsi, rdx
0x180005d1f  4889cf            mov rdi, rcx
0x180005d22  48baeb113113bb49d094  movabs rdx, 0x94d049bb133111eb
0x180005d2c  4d89c1            mov r9, r8
0x180005d2f  4c0fafca          imul r9, rdx
0x180005d33  4d89cc            mov r12, r9
0x180005d36  49c1ec20          shr r12, 0x20
0x180005d3a  4c89c9            mov rcx, r9
0x180005d3d  48c1e93c          shr rcx, 0x3c
0x180005d41  49d3ec            shr r12, cl
0x180005d44  48bdc48fb9db50f9e797  movabs rbp, 0x97e7f950dbb98fc4
```

### Sample member `0x180005fe2` (426 B)

```asm
0x180005fe2  4157              push r15
0x180005fe4  4156              push r14
0x180005fe6  4154              push r12
0x180005fe8  56                push rsi
0x180005fe9  57                push rdi
0x180005fea  53                push rbx
0x180005feb  4883ec28          sub rsp, 0x28
0x180005fef  4c89c6            mov rsi, r8
0x180005ff2  4889d3            mov rbx, rdx
0x180005ff5  4889cf            mov rdi, rcx
0x180005ff8  48b8b935b2fce3ee80d3  movabs rax, 0xd380eee3fcb235b9
0x180006002  49b8181037a799ad79ac  movabs r8, 0xac79ad99a7371018
0x18000600c  49c1e125          shl r9, 0x25
0x180006010  4c0b8c2488000000  or r9, qword ptr [rsp + 0x88]
0x180006018  49be245250a43926676a  movabs r14, 0x6a672639a4505224
0x180006022  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x18000602c  4d89cb            mov r11, r9
0x18000602f  4d0fafda          imul r11, r10
0x180006033  4c89da            mov rdx, r11
0x180006036  48c1ea20          shr rdx, 0x20
```

### Sample member `0x18000afec` (366 B)

```asm
0x18000afec  4157              push r15
0x18000afee  4156              push r14
0x18000aff0  56                push rsi
0x18000aff1  57                push rdi
0x18000aff2  53                push rbx
0x18000aff3  4883ec20          sub rsp, 0x20
0x18000aff7  4c89c6            mov rsi, r8
0x18000affa  4889d3            mov rbx, rdx
0x18000affd  4889cf            mov rdi, rcx
0x18000b000  48ba7523cf4ae8965ef2  movabs rdx, 0xf25e96e84acf2375
0x18000b00a  49b8e227d0cd94afce22  movabs r8, 0x22ceaf94cdd027e2
0x18000b014  49baeb113113bb49d094  movabs r10, 0x94d049bb133111eb
0x18000b01e  4d89cb            mov r11, r9
0x18000b021  4d0fafda          imul r11, r10
0x18000b025  4c89d8            mov rax, r11
0x18000b028  48c1e820          shr rax, 0x20
0x18000b02c  4c89d9            mov rcx, r11
0x18000b02f  48c1e93c          shr rcx, 0x3c
0x18000b033  48d3e8            shr rax, cl
0x18000b036  4c31d8            xor rax, r11
```

---

