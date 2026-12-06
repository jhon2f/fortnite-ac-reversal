# EAC VMP primary-handler entry template — 9,191/9,191 handlers follow it

Every one of the 9,191 primary VMP handler entries starts with the identical first-3-mnemonic signature: **`mov -> movabs -> add`**.

This is the VMP 3.x handler-body prologue — load next VIP from state, decrypt with per-handler key constant, add to some running state.

---

## Sample handler `0x141c48001` — first 20 insns

```asm
0x141c48001  498b0424            mov rax, qword ptr [r12]
0x141c48005  48b90e998e0b2227588d  movabs rcx, 0x8d5827220b8e990e
0x141c4800f  4801c1              add rcx, rax
0x141c48012  49890c24            mov qword ptr [r12], rcx
0x141c48016  48bab95e8287fb49ee46  movabs rdx, 0x46ee49fb87825eb9
0x141c48020  4801c2              add rdx, rax
0x141c48023  4989942498010000    mov qword ptr [r12 + 0x198], rdx
0x141c4802b  49038c24c0000000    add rcx, qword ptr [r12 + 0xc0]
0x141c48033  48b8249904cf222732c3  movabs rax, 0xc3322722cf049924
0x141c4803d  4801c8              add rax, rcx
0x141c48040  ffe0                jmp rax
0x141c48042  55                  push rbp
0x141c48043  4889e5              mov rbp, rsp
0x141c48046  4881ec98010000      sub rsp, 0x198
0x141c4804d  498b0424            mov rax, qword ptr [r12]
0x141c48051  48898500ffffff      mov qword ptr [rbp - 0x100], rax
0x141c48058  498b442408          mov rax, qword ptr [r12 + 8]
0x141c4805d  48894588            mov qword ptr [rbp - 0x78], rax
0x141c48061  498b442430          mov rax, qword ptr [r12 + 0x30]
0x141c48066  48894580            mov qword ptr [rbp - 0x80], rax
```

---

## Sample handler `0x141390df0` — first 20 insns

```asm
0x141390df0  498b0424            mov rax, qword ptr [r12]
0x141390df4  48b9955e3b3a70fa2e79  movabs rcx, 0x792efa703a3b5e95
0x141390dfe  4801c1              add rcx, rax
0x141390e01  49890c24            mov qword ptr [r12], rcx
0x141390e05  48ba0aaa01f7b0d086ff  movabs rdx, 0xff86d0b0f701aa0a
0x141390e0f  4801c2              add rdx, rax
0x141390e12  4989942498010000    mov qword ptr [r12 + 0x198], rdx
0x141390e1a  49038c24c0000000    add rcx, qword ptr [r12 + 0xc0]
0x141390e22  48b845883cfd917c1b7a  movabs rax, 0x7a1b7c91fd3c8845
0x141390e2c  4801c8              add rax, rcx
0x141390e2f  ffe0                jmp rax
0x141390e31  498b0424            mov rax, qword ptr [r12]
0x141390e35  48b959917786fbd87325  movabs rcx, 0x2573d8fb86779159
0x141390e3f  4801c1              add rcx, rax
0x141390e42  49890c24            mov qword ptr [r12], rcx
0x141390e46  48ba50024c7a219c0a76  movabs rdx, 0x760a9c217a4c0250
0x141390e50  4989942498010000    mov qword ptr [r12 + 0x198], rdx
0x141390e58  48bac6b515f34fc1936f  movabs rdx, 0x6f93c14ff315b5c6
0x141390e62  4801c2              add rdx, rax
0x141390e65  49899424a0010000    mov qword ptr [r12 + 0x1a0], rdx
```

---

## Sample handler `0x14000b51a` — first 20 insns

```asm
0x14000b51a  498b0424            mov rax, qword ptr [r12]
0x14000b51e  48b9e6062e6256354258  movabs rcx, 0x58423556622e06e6
0x14000b528  4801c1              add rcx, rax
0x14000b52b  49890c24            mov qword ptr [r12], rcx
0x14000b52f  48babbee5e3e23a7f84f  movabs rdx, 0x4ff8a7233e5eeebb
0x14000b539  4801c2              add rdx, rax
0x14000b53c  4989942498010000    mov qword ptr [r12 + 0x198], rdx
0x14000b544  49038c24c0000000    add rcx, qword ptr [r12 + 0xc0]
0x14000b54c  48b82365b710767652e6  movabs rax, 0xe652767610b76523
0x14000b556  4801c8              add rax, rcx
0x14000b559  ffe0                jmp rax
0x14000b55b  498b0424            mov rax, qword ptr [r12]
0x14000b55f  48b9825c1e7645fb3f34  movabs rcx, 0x343ffb45761e5c82
0x14000b569  4801c1              add rcx, rax
0x14000b56c  49890c24            mov qword ptr [r12], rcx
0x14000b570  48ba9fd1749169c57755  movabs rdx, 0x5577c5699174d19f
0x14000b57a  4801c2              add rdx, rax
0x14000b57d  4989942498010000    mov qword ptr [r12 + 0x198], rdx
0x14000b585  49038c24c0000000    add rcx, qword ptr [r12 + 0xc0]
0x14000b58d  48b8ca61e9e37bfa443e  movabs rax, 0x3e44fa7be3e961ca
```

---

## Sample handler `0x1400d15ea` — first 20 insns

```asm
0x1400d15ea  498b0424            mov rax, qword ptr [r12]
0x1400d15ee  48b9d3f7e4a921ae3a08  movabs rcx, 0x83aae21a9e4f7d3
0x1400d15f8  4801c1              add rcx, rax
0x1400d15fb  49890c24            mov qword ptr [r12], rcx
0x1400d15ff  48bae2398356104464a3  movabs rdx, 0xa3644410568339e2
0x1400d1609  4801c2              add rdx, rax
0x1400d160c  4989942498010000    mov qword ptr [r12 + 0x198], rdx
0x1400d1614  49038c24c0000000    add rcx, qword ptr [r12 + 0xc0]
0x1400d161c  48b899a0b952a051acbf  movabs rax, 0xbfac51a052b9a099
0x1400d1626  4801c8              add rax, rcx
0x1400d1629  ffe0                jmp rax
0x1400d162b  55                  push rbp
0x1400d162c  4889e5              mov rbp, rsp
0x1400d162f  50                  push rax
0x1400d1630  498b842480000000    mov rax, qword ptr [r12 + 0x80]
0x1400d1638  498b8c24b8000000    mov rcx, qword ptr [r12 + 0xb8]
0x1400d1640  498b942468010000    mov rdx, qword ptr [r12 + 0x168]
0x1400d1648  488b7068            mov rsi, qword ptr [rax + 0x68]
0x1400d164c  4883c060            add rax, 0x60
0x1400d1650  493b742440          cmp rsi, qword ptr [r12 + 0x40]
```

---

## Sample handler `0x14015aa52` — first 20 insns

```asm
0x14015aa52  498b0424            mov rax, qword ptr [r12]
0x14015aa56  48b99f9d950ea9a4be7f  movabs rcx, 0x7fbea4a90e959d9f
0x14015aa60  4801c1              add rcx, rax
0x14015aa63  49890c24            mov qword ptr [r12], rcx
0x14015aa67  48ba36d352d9260c5c54  movabs rdx, 0x545c0c26d952d336
0x14015aa71  4801c2              add rdx, rax
0x14015aa74  4989942498010000    mov qword ptr [r12 + 0x198], rdx
0x14015aa7c  49038c24c0000000    add rcx, qword ptr [r12 + 0xc0]
0x14015aa84  48b84f105234e49671fd  movabs rax, 0xfd7196e43452104f
0x14015aa8e  4801c8              add rax, rcx
0x14015aa91  ffe0                jmp rax
0x14015aa93  498b8424f8000000    mov rax, qword ptr [r12 + 0xf8]
0x14015aa9b  418a8c2418010000    mov cl, byte ptr [r12 + 0x118]
0x14015aaa3  bac6f23e00          mov edx, 0x3ef2c6
0x14015aaa8  49039424b8000000    add rdx, qword ptr [r12 + 0xb8]
0x14015aab0  8808                mov byte ptr [rax], cl
0x14015aab2  ffe2                jmp rdx
0x14015aab4  0000                add byte ptr [rax], al
0x14015aab6  0000                add byte ptr [rax], al
0x14015aab8  e9c6312300          jmp 0x14038dc83
```

---

## Template interpretation

1. `mov` — load the virtual-IP delta or operand from VM state (`[r12 + 0x???]`)
2. `movabs` — load the per-handler 64-bit XOR/add key constant
3. `add` — mix the constant into the running VIP value

Then handler body (varies by op), then one of 73 exit signatures.

Combined analysis: **9,191 handlers = ONE template entry + variable body + 73 exit classes** = VMP's complete semantic alphabet for the primary dispatcher pool.
