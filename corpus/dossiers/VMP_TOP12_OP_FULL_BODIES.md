# EAC VMP — top 12 VM opcodes (K3 reuse=5), FULL bodies

Each K3 constant identifies one VM opcode. The 12 K3 values with max reuse (5 handlers each) implement the 12 most-reused VM operations. Showing FULL disasm of one representative per opcode.

---

## Opcode #1: K3 `0xd0e899d0ba13a537` — 5 handlers share it

### Representative `0x1414b00ef`

```asm
0x1414b00ef  498b0424          mov rax, qword ptr [r12]
0x1414b00f3  48b994655b9e85aa87e8  movabs rcx, 0xe887aa859e5b6594
0x1414b00fd  4801c1            add rcx, rax
0x1414b0100  49890c24          mov qword ptr [r12], rcx
0x1414b0104  48bac6ba2932f9c85afd  movabs rdx, 0xfd5ac8f93229bac6
0x1414b010e  4801c2            add rdx, rax
0x1414b0111  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1414b0119  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1414b0121  48b837a513bad099e8d0  movabs rax, 0xd0e899d0ba13a537
0x1414b012b  4801c8            add rax, rcx
0x1414b012e  ffe0              jmp rax
```

### All 5 handler VAs

- `0x1414b00ef`
- `0x141c52cfe`
- `0x1422ef127`
- `0x141faf5a5`
- `0x141faf5e6`

---

## Opcode #2: K3 `0xb43cb514f5fcba6a` — 5 handlers share it

### Representative `0x1419e0471`

```asm
0x1419e0471  498b0424          mov rax, qword ptr [r12]
0x1419e0475  48b917f1c959e916ddd2  movabs rcx, 0xd2dd16e959c9f117
0x1419e047f  4801c1            add rcx, rax
0x1419e0482  49890c24          mov qword ptr [r12], rcx
0x1419e0486  48ba100ef7591961b14d  movabs rdx, 0x4db1611959f70e10
0x1419e0490  4801c2            add rdx, rax
0x1419e0493  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1419e049b  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1419e04a3  48b86abafcf514b53cb4  movabs rax, 0xb43cb514f5fcba6a
0x1419e04ad  4801c8            add rax, rcx
0x1419e04b0  ffe0              jmp rax
```

### All 5 handler VAs

- `0x1419e0471`
- `0x14289198a`
- `0x142412db6`
- `0x140016936`
- `0x1426d6ca4`

---

## Opcode #3: K3 `0xae95c0d7e89bf103` — 5 handlers share it

### Representative `0x140130853`

```asm
0x140130853  498b0424          mov rax, qword ptr [r12]
0x140130857  48b963eb31817eb1b423  movabs rcx, 0x23b4b17e8131eb63
0x140130861  4801c1            add rcx, rax
0x140130864  49890c24          mov qword ptr [r12], rcx
0x140130868  48ba263fe5f86d5de572  movabs rdx, 0x72e55d6df8e53f26
0x140130872  4801c2            add rdx, rax
0x140130875  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14013087d  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x140130885  48b803f19be8d7c095ae  movabs rax, 0xae95c0d7e89bf103
0x14013088f  4801c8            add rax, rcx
0x140130892  ffe0              jmp rax
```

### All 5 handler VAs

- `0x140130853`
- `0x14257273e`
- `0x14257277f`
- `0x1416bafc8`
- `0x14020cc7b`

---

## Opcode #4: K3 `0x2c43ee2c2e73fb87` — 5 handlers share it

### Representative `0x1401a8cd8`

```asm
0x1401a8cd8  498b0424          mov rax, qword ptr [r12]
0x1401a8cdc  48b99ab6c81bda8bc55f  movabs rcx, 0x5fc58bda1bc8b69a
0x1401a8ce6  4801c1            add rcx, rax
0x1401a8ce9  49890c24          mov qword ptr [r12], rcx
0x1401a8ced  48ba9ba3176753bb6629  movabs rdx, 0x2966bb536717a39b
0x1401a8cf7  4801c2            add rdx, rax
0x1401a8cfa  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1401a8d02  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1401a8d0a  48b8a1be0a84cf5e2ed9  movabs rax, 0xd92e5ecf840abea1
0x1401a8d14  4801c8            add rax, rcx
0x1401a8d17  ffe0              jmp rax
```

### All 5 handler VAs

- `0x1401a8cd8`
- `0x1401a8d19`
- `0x141790e74`
- `0x140fd2366`
- `0x140012dfd`

---

## Opcode #5: K3 `0x969cd0b41daff9ab` — 5 handlers share it

### Representative `0x140109058`

```asm
0x140109058  498b0424          mov rax, qword ptr [r12]
0x14010905c  48b9b32a8e57a73cea50  movabs rcx, 0x50ea3ca7578e2ab3
0x140109066  4801c1            add rcx, rax
0x140109069  49890c24          mov qword ptr [r12], rcx
0x14010906d  48babac991c63466b9ad  movabs rdx, 0xadb96634c691c9ba
0x140109077  4801c2            add rdx, rax
0x14010907a  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x140109082  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14010908a  48b8abf9af1db4d09c96  movabs rax, 0x969cd0b41daff9ab
0x140109094  4801c8            add rax, rcx
0x140109097  ffe0              jmp rax
```

### All 5 handler VAs

- `0x140109058`
- `0x14158a3e5`
- `0x14158a426`
- `0x1401abead`
- `0x141d6bec0`

---

## Opcode #6: K3 `0xf5af27c3a8fceb0` — 5 handlers share it

### Representative `0x1421411fb`

```asm
0x1421411fb  498b0424          mov rax, qword ptr [r12]
0x1421411ff  48b9cdf58d0484011d56  movabs rcx, 0x561d0184048df5cd
0x142141209  4801c1            add rcx, rax
0x14214120c  49890c24          mov qword ptr [r12], rcx
0x142141210  48ba0f1892c30f5cb54b  movabs rdx, 0x4bb55c0fc392180f
0x14214121a  4801c2            add rdx, rax
0x14214121d  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x142141225  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14214122d  48b8b0ce8f3a7cf25a0f  movabs rax, 0xf5af27c3a8fceb0
0x142141237  4801c8            add rax, rcx
0x14214123a  ffe0              jmp rax
```

### All 5 handler VAs

- `0x1421411fb`
- `0x1411d30f8`
- `0x14238f3f3`
- `0x14238f453`
- `0x14131ffe8`

---

## Opcode #7: K3 `0xf0a64a792445cfce` — 5 handlers share it

### Representative `0x1400a1688`

```asm
0x1400a1688  498b0424          mov rax, qword ptr [r12]
0x1400a168c  48b9ee9e5a995e1201f9  movabs rcx, 0xf901125e995a9eee
0x1400a1696  4801c1            add rcx, rax
0x1400a1699  49890c24          mov qword ptr [r12], rcx
0x1400a169d  48bac87bb821087ed4e8  movabs rdx, 0xe8d47e0821b87bc8
0x1400a16a7  4801c2            add rdx, rax
0x1400a16aa  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1400a16b2  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1400a16ba  48b8cecf4524794aa6f0  movabs rax, 0xf0a64a792445cfce
0x1400a16c4  4801c8            add rax, rcx
0x1400a16c7  ffe0              jmp rax
```

### All 5 handler VAs

- `0x1400a1688`
- `0x14185d10f`
- `0x14185d162`
- `0x1410fd2eb`
- `0x14016fefa`

---

## Opcode #8: K3 `0x2684f61b9a44e403` — 5 handlers share it

### Representative `0x141169744`

```asm
0x141169744  498b0424          mov rax, qword ptr [r12]
0x141169748  48b9750c4cb58890d4d9  movabs rcx, 0xd9d49088b54c0c75
0x141169752  4801c1            add rcx, rax
0x141169755  49890c24          mov qword ptr [r12], rcx
0x141169759  48baa2f62f7a4d2d2b4c  movabs rdx, 0x4c2b2d4d7a2ff6a2
0x141169763  4801c2            add rdx, rax
0x141169766  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14116976e  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x141169776  48b803e4449a1bf68426  movabs rax, 0x2684f61b9a44e403
0x141169780  4801c8            add rax, rcx
0x141169783  ffe0              jmp rax
```

### All 5 handler VAs

- `0x141169744`
- `0x140039c19`
- `0x140f0d9ed`
- `0x1400dfee8`
- `0x1400dff29`

---

## Opcode #9: K3 `0x71de43c63624bf81` — 5 handlers share it

### Representative `0x1421c9b8b`

```asm
0x1421c9b8b  498b0424          mov rax, qword ptr [r12]
0x1421c9b8f  48b925796644cfaaa0b3  movabs rcx, 0xb3a0aacf44667925
0x1421c9b99  4801c1            add rcx, rax
0x1421c9b9c  49890c24          mov qword ptr [r12], rcx
0x1421c9ba0  48ba0ebbb70510488508  movabs rdx, 0x885481005b7bb0e
0x1421c9baa  4801c2            add rdx, rax
0x1421c9bad  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1421c9bb5  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1421c9bbd  48b881bf2436c643de71  movabs rax, 0x71de43c63624bf81
0x1421c9bc7  4801c8            add rax, rcx
0x1421c9bca  ffe0              jmp rax
```

### All 5 handler VAs

- `0x1421c9b8b`
- `0x14230c1b2`
- `0x14292ce45`
- `0x14292ce86`
- `0x141da4fe3`

---

## Opcode #10: K3 `0xd7a74b5ae744c229` — 5 handlers share it

### Representative `0x140ed1dae`

```asm
0x140ed1dae  498b0424          mov rax, qword ptr [r12]
0x140ed1db2  48b9da79b144e7b7fc43  movabs rcx, 0x43fcb7e744b179da
0x140ed1dbc  4801c1            add rcx, rax
0x140ed1dbf  49890c24          mov qword ptr [r12], rcx
0x140ed1dc3  48bad40c1cb64d549011  movabs rdx, 0x1190544db61c0cd4
0x140ed1dcd  4801c2            add rdx, rax
0x140ed1dd0  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x140ed1dd8  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x140ed1de0  48b829c244e75a4ba7d7  movabs rax, 0xd7a74b5ae744c229
0x140ed1dea  4801c8            add rax, rcx
0x140ed1ded  ffe0              jmp rax
```

### All 5 handler VAs

- `0x140ed1dae`
- `0x1401d43ce`
- `0x1401d443f`
- `0x14168ec2f`
- `0x14247fcfb`

---

## Opcode #11: K3 `0x1c62d451754dfa1c` — 5 handlers share it

### Representative `0x142b82d4b`

```asm
0x142b82d4b  498b0424          mov rax, qword ptr [r12]
0x142b82d4f  48b98fae4bfbcd298d31  movabs rcx, 0x318d29cdfb4bae8f
0x142b82d59  4801c1            add rcx, rax
0x142b82d5c  49890c24          mov qword ptr [r12], rcx
0x142b82d60  48bac4c2992af60e7510  movabs rdx, 0x10750ef62a99c2c4
0x142b82d6a  4801c2            add rdx, rax
0x142b82d6d  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x142b82d75  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x142b82d7d  48b81cfa4d7551d4621c  movabs rax, 0x1c62d451754dfa1c
0x142b82d87  4801c8            add rax, rcx
0x142b82d8a  ffe0              jmp rax
```

### All 5 handler VAs

- `0x142b82d4b`
- `0x1418338e6`
- `0x141833952`
- `0x14007c133`
- `0x1420edd6d`

---

## Opcode #12: K3 `0xf05faa344b36d6a0` — 5 handlers share it

### Representative `0x141ed3c4e`

```asm
0x141ed3c4e  498b0424          mov rax, qword ptr [r12]
0x141ed3c52  48b988ce58d8011bab5c  movabs rcx, 0x5cab1b01d858ce88
0x141ed3c5c  4801c1            add rcx, rax
0x141ed3c5f  49890c24          mov qword ptr [r12], rcx
0x141ed3c63  48ba61bb751a32bd7887  movabs rdx, 0x8778bd321a75bb61
0x141ed3c6d  4801c2            add rdx, rax
0x141ed3c70  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x141ed3c78  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x141ed3c80  48b8a0d6364b34aa5ff0  movabs rax, 0xf05faa344b36d6a0
0x141ed3c8a  4801c8            add rax, rcx
0x141ed3c8d  ffe0              jmp rax
```

### All 5 handler VAs

- `0x141ed3c4e`
- `0x14258bfe6`
- `0x14155e3c1`
- `0x1401dfc5e`
- `0x1401dfca5`

---

