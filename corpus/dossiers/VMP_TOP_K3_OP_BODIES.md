# EAC VMP — top 12 reused K3-opcode body disasms

K3 reuse=5 handlers. Each group implements the same VM operation. Showing representative + 2 members disasm per group.

---

## K3 `0xd0e899d0ba13a537` — 5 handlers

### Member `0x1414b00ef`

```asm
0x1414b00ef  498b0424        mov rax, qword ptr [r12]
0x1414b00f3  48b994655b9e85aa87e8  movabs rcx, 0xe887aa859e5b6594
0x1414b00fd  4801c1          add rcx, rax
0x1414b0100  49890c24        mov qword ptr [r12], rcx
0x1414b0104  48bac6ba2932f9c85afd  movabs rdx, 0xfd5ac8f93229bac6
0x1414b010e  4801c2          add rdx, rax
0x1414b0111  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1414b0119  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1414b0121  48b837a513bad099e8d0  movabs rax, 0xd0e899d0ba13a537
0x1414b012b  4801c8          add rax, rcx
0x1414b012e  ffe0            jmp rax
```

### Member `0x141c52cfe`

```asm
0x141c52cfe  498b0424        mov rax, qword ptr [r12]
0x141c52d02  48b9f945987a0314e53a  movabs rcx, 0x3ae514037a9845f9
0x141c52d0c  4801c1          add rcx, rax
0x141c52d0f  49890c24        mov qword ptr [r12], rcx
0x141c52d13  48ba29e2c087fe332271  movabs rdx, 0x712233fe87c0e229
0x141c52d1d  4801c2          add rdx, rax
0x141c52d20  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x141c52d28  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x141c52d30  48b837a513bad099e8d0  movabs rax, 0xd0e899d0ba13a537
0x141c52d3a  4801c8          add rax, rcx
0x141c52d3d  ffe0            jmp rax
```

### Member `0x1422ef127`

```asm
0x1422ef127  498b0424        mov rax, qword ptr [r12]
0x1422ef12b  48b983dd1803dc3005b7  movabs rcx, 0xb70530dc0318dd83
0x1422ef135  4801c1          add rcx, rax
0x1422ef138  49890c24        mov qword ptr [r12], rcx
0x1422ef13c  48ba012938600213e168  movabs rdx, 0x68e1130260382901
0x1422ef146  4801c2          add rdx, rax
0x1422ef149  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1422ef151  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1422ef159  48b837a513bad099e8d0  movabs rax, 0xd0e899d0ba13a537
0x1422ef163  4801c8          add rax, rcx
0x1422ef166  ffe0            jmp rax
```

---

## K3 `0xb43cb514f5fcba6a` — 5 handlers

### Member `0x1419e0471`

```asm
0x1419e0471  498b0424        mov rax, qword ptr [r12]
0x1419e0475  48b917f1c959e916ddd2  movabs rcx, 0xd2dd16e959c9f117
0x1419e047f  4801c1          add rcx, rax
0x1419e0482  49890c24        mov qword ptr [r12], rcx
0x1419e0486  48ba100ef7591961b14d  movabs rdx, 0x4db1611959f70e10
0x1419e0490  4801c2          add rdx, rax
0x1419e0493  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1419e049b  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1419e04a3  48b86abafcf514b53cb4  movabs rax, 0xb43cb514f5fcba6a
0x1419e04ad  4801c8          add rax, rcx
0x1419e04b0  ffe0            jmp rax
```

### Member `0x14289198a`

```asm
0x14289198a  498b0424        mov rax, qword ptr [r12]
0x14289198e  48b9574e56c4aaa3b5bc  movabs rcx, 0xbcb5a3aac4564e57
0x142891998  4801c1          add rcx, rax
0x14289199b  49890c24        mov qword ptr [r12], rcx
0x14289199f  48ba20d1fe5210adb6c9  movabs rdx, 0xc9b6ad1052fed120
0x1428919a9  4801c2          add rdx, rax
0x1428919ac  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1428919b4  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1428919bc  48b86abafcf514b53cb4  movabs rax, 0xb43cb514f5fcba6a
0x1428919c6  4801c8          add rax, rcx
0x1428919c9  ffe0            jmp rax
```

### Member `0x142412db6`

```asm
0x142412db6  498b0424        mov rax, qword ptr [r12]
0x142412dba  48b925302f9ea6b59805  movabs rcx, 0x598b5a69e2f3025
0x142412dc4  4801c1          add rcx, rax
0x142412dc7  49890c24        mov qword ptr [r12], rcx
0x142412dcb  48ba4e665b1e3917daa7  movabs rdx, 0xa7da17391e5b664e
0x142412dd5  4801c2          add rdx, rax
0x142412dd8  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x142412de0  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x142412de8  48b86abafcf514b53cb4  movabs rax, 0xb43cb514f5fcba6a
0x142412df2  4801c8          add rax, rcx
0x142412df5  ffe0            jmp rax
```

---

## K3 `0xae95c0d7e89bf103` — 5 handlers

### Member `0x140130853`

```asm
0x140130853  498b0424        mov rax, qword ptr [r12]
0x140130857  48b963eb31817eb1b423  movabs rcx, 0x23b4b17e8131eb63
0x140130861  4801c1          add rcx, rax
0x140130864  49890c24        mov qword ptr [r12], rcx
0x140130868  48ba263fe5f86d5de572  movabs rdx, 0x72e55d6df8e53f26
0x140130872  4801c2          add rdx, rax
0x140130875  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14013087d  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x140130885  48b803f19be8d7c095ae  movabs rax, 0xae95c0d7e89bf103
0x14013088f  4801c8          add rax, rcx
0x140130892  ffe0            jmp rax
```

### Member `0x14257273e`

```asm
0x14257273e  498b0424        mov rax, qword ptr [r12]
0x142572742  48b904bb045ea876531f  movabs rcx, 0x1f5376a85e04bb04
0x14257274c  4801c1          add rcx, rax
0x14257274f  49890c24        mov qword ptr [r12], rcx
0x142572753  48ba44a493bc06c25713  movabs rdx, 0x1357c206bc93a444
0x14257275d  4801c2          add rdx, rax
0x142572760  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x142572768  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x142572770  48b86055785c0f0ade7c  movabs rax, 0x7cde0a0f5c785560
0x14257277a  4801c8          add rax, rcx
0x14257277d  ffe0            jmp rax
```

### Member `0x14257277f`

```asm
0x14257277f  498b0424        mov rax, qword ptr [r12]
0x142572783  48b9070e51a9aa9e1a97  movabs rcx, 0x971a9eaaa9510e07
0x14257278d  4801c1          add rcx, rax
0x142572790  49890c24        mov qword ptr [r12], rcx
0x142572794  48ba50395eaf15c3c867  movabs rdx, 0x67c8c315af5e3950
0x14257279e  4801c2          add rdx, rax
0x1425727a1  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1425727a9  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1425727b1  48b803f19be8d7c095ae  movabs rax, 0xae95c0d7e89bf103
0x1425727bb  4801c8          add rax, rcx
0x1425727be  ffe0            jmp rax
```

---

## K3 `0x2c43ee2c2e73fb87` — 5 handlers

### Member `0x1401a8cd8`

```asm
0x1401a8cd8  498b0424        mov rax, qword ptr [r12]
0x1401a8cdc  48b99ab6c81bda8bc55f  movabs rcx, 0x5fc58bda1bc8b69a
0x1401a8ce6  4801c1          add rcx, rax
0x1401a8ce9  49890c24        mov qword ptr [r12], rcx
0x1401a8ced  48ba9ba3176753bb6629  movabs rdx, 0x2966bb536717a39b
0x1401a8cf7  4801c2          add rdx, rax
0x1401a8cfa  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1401a8d02  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1401a8d0a  48b8a1be0a84cf5e2ed9  movabs rax, 0xd92e5ecf840abea1
0x1401a8d14  4801c8          add rax, rcx
0x1401a8d17  ffe0            jmp rax
```

### Member `0x1401a8d19`

```asm
0x1401a8d19  498b0424        mov rax, qword ptr [r12]
0x1401a8d1d  48b99acd67fadf0b26dd  movabs rcx, 0xdd260bdffa67cd9a
0x1401a8d27  4801c1          add rcx, rax
0x1401a8d2a  49890c24        mov qword ptr [r12], rcx
0x1401a8d2e  48ba4c32d356f52b588c  movabs rdx, 0x8c582bf556d3324c
0x1401a8d38  4801c2          add rdx, rax
0x1401a8d3b  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1401a8d43  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1401a8d4b  48b887fb732e2cee432c  movabs rax, 0x2c43ee2c2e73fb87
0x1401a8d55  4801c8          add rax, rcx
0x1401a8d58  ffe0            jmp rax
```

### Member `0x141790e74`

```asm
0x141790e74  498b0424        mov rax, qword ptr [r12]
0x141790e78  48b9619c7d54cdc77c94  movabs rcx, 0x947cc7cd547d9c61
0x141790e82  4801c1          add rcx, rax
0x141790e85  49890c24        mov qword ptr [r12], rcx
0x141790e89  48bae110dbb9d5d0a86e  movabs rdx, 0x6ea8d0d5b9db10e1
0x141790e93  4801c2          add rdx, rax
0x141790e96  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x141790e9e  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x141790ea6  48b887fb732e2cee432c  movabs rax, 0x2c43ee2c2e73fb87
0x141790eb0  4801c8          add rax, rcx
0x141790eb3  ffe0            jmp rax
```

---

## K3 `0x969cd0b41daff9ab` — 5 handlers

### Member `0x140109058`

```asm
0x140109058  498b0424        mov rax, qword ptr [r12]
0x14010905c  48b9b32a8e57a73cea50  movabs rcx, 0x50ea3ca7578e2ab3
0x140109066  4801c1          add rcx, rax
0x140109069  49890c24        mov qword ptr [r12], rcx
0x14010906d  48babac991c63466b9ad  movabs rdx, 0xadb96634c691c9ba
0x140109077  4801c2          add rdx, rax
0x14010907a  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x140109082  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14010908a  48b8abf9af1db4d09c96  movabs rax, 0x969cd0b41daff9ab
0x140109094  4801c8          add rax, rcx
0x140109097  ffe0            jmp rax
```

### Member `0x14158a3e5`

```asm
0x14158a3e5  498b0424        mov rax, qword ptr [r12]
0x14158a3e9  48b92a6806a1be5bfc36  movabs rcx, 0x36fc5bbea106682a
0x14158a3f3  4801c1          add rcx, rax
0x14158a3f6  49890c24        mov qword ptr [r12], rcx
0x14158a3fa  48bab804ecbfee9a9b14  movabs rdx, 0x149b9aeebfec04b8
0x14158a404  4801c2          add rdx, rax
0x14158a407  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14158a40f  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14158a417  48b816a15f0d801b070a  movabs rax, 0xa071b800d5fa116
0x14158a421  4801c8          add rax, rcx
0x14158a424  ffe0            jmp rax
```

### Member `0x14158a426`

```asm
0x14158a426  498b0424        mov rax, qword ptr [r12]
0x14158a42a  48b9ccc7fce8b255ed2d  movabs rcx, 0x2ded55b2e8fcc7cc
0x14158a434  4801c1          add rcx, rax
0x14158a437  49890c24        mov qword ptr [r12], rcx
0x14158a43b  48ba9b978b0f27a0c004  movabs rdx, 0x4c0a0270f8b979b
0x14158a445  4801c2          add rdx, rax
0x14158a448  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14158a450  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14158a458  48b8abf9af1db4d09c96  movabs rax, 0x969cd0b41daff9ab
0x14158a462  4801c8          add rax, rcx
0x14158a465  ffe0            jmp rax
```

---

## K3 `0xf5af27c3a8fceb0` — 5 handlers

### Member `0x1421411fb`

```asm
0x1421411fb  498b0424        mov rax, qword ptr [r12]
0x1421411ff  48b9cdf58d0484011d56  movabs rcx, 0x561d0184048df5cd
0x142141209  4801c1          add rcx, rax
0x14214120c  49890c24        mov qword ptr [r12], rcx
0x142141210  48ba0f1892c30f5cb54b  movabs rdx, 0x4bb55c0fc392180f
0x14214121a  4801c2          add rdx, rax
0x14214121d  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x142141225  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14214122d  48b8b0ce8f3a7cf25a0f  movabs rax, 0xf5af27c3a8fceb0
0x142141237  4801c8          add rax, rcx
0x14214123a  ffe0            jmp rax
```

### Member `0x1411d30f8`

```asm
0x1411d30f8  498b0424        mov rax, qword ptr [r12]
0x1411d30fc  48b912989e07a4c59c4c  movabs rcx, 0x4c9cc5a4079e9812
0x1411d3106  4801c1          add rcx, rax
0x1411d3109  49890c24        mov qword ptr [r12], rcx
0x1411d310d  48ba564d24bad7d07592  movabs rdx, 0x9275d0d7ba244d56
0x1411d3117  4801c2          add rdx, rax
0x1411d311a  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1411d3122  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1411d312a  48b8b0ce8f3a7cf25a0f  movabs rax, 0xf5af27c3a8fceb0
0x1411d3134  4801c8          add rax, rcx
0x1411d3137  ffe0            jmp rax
```

### Member `0x14238f3f3`

```asm
0x14238f3f3  498b0424        mov rax, qword ptr [r12]
0x14238f3f7  48b90bd297f71218adad  movabs rcx, 0xadad1812f797d20b
0x14238f401  4801c1          add rcx, rax
0x14238f404  49890c24        mov qword ptr [r12], rcx
0x14238f408  48bad925b2695214d618  movabs rdx, 0x18d6145269b225d9
0x14238f412  4801c2          add rdx, rax
0x14238f415  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14238f41d  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14238f425  48b8d5abec524b5bec0a  movabs rax, 0xaec5b4b52ecabd5
0x14238f42f  4801c8          add rax, rcx
0x14238f432  ffe0            jmp rax
```

---

## K3 `0xf0a64a792445cfce` — 5 handlers

### Member `0x1400a1688`

```asm
0x1400a1688  498b0424        mov rax, qword ptr [r12]
0x1400a168c  48b9ee9e5a995e1201f9  movabs rcx, 0xf901125e995a9eee
0x1400a1696  4801c1          add rcx, rax
0x1400a1699  49890c24        mov qword ptr [r12], rcx
0x1400a169d  48bac87bb821087ed4e8  movabs rdx, 0xe8d47e0821b87bc8
0x1400a16a7  4801c2          add rdx, rax
0x1400a16aa  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1400a16b2  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1400a16ba  48b8cecf4524794aa6f0  movabs rax, 0xf0a64a792445cfce
0x1400a16c4  4801c8          add rax, rcx
0x1400a16c7  ffe0            jmp rax
```

### Member `0x14185d10f`

```asm
0x14185d10f  498b0424        mov rax, qword ptr [r12]
0x14185d113  48b94fd94531638c1fa1  movabs rcx, 0xa11f8c633145d94f
0x14185d11d  4801c1          add rcx, rax
0x14185d120  49890c24        mov qword ptr [r12], rcx
0x14185d124  48ba3dfe73ed418deb05  movabs rdx, 0x5eb8d41ed73fe3d
0x14185d12e  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14185d136  48bafd6987d501632ba0  movabs rdx, 0xa02b6301d58769fd
0x14185d140  4801c2          add rdx, rax
0x14185d143  49899424a0010000  mov qword ptr [r12 + 0x1a0], rdx
0x14185d14b  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14185d153  48b8866de9e858270a9a  movabs rax, 0x9a0a2758e8e96d86
0x14185d15d  4801c8          add rax, rcx
0x14185d160  ffe0            jmp rax
```

### Member `0x14185d162`

```asm
0x14185d162  498b0424        mov rax, qword ptr [r12]
0x14185d166  48b9af4c3b5bd3f67391  movabs rcx, 0x9173f6d35b3b4caf
0x14185d170  4801c1          add rcx, rax
0x14185d173  49890c24        mov qword ptr [r12], rcx
0x14185d177  48ba1bfa17ea3209fdfc  movabs rdx, 0xfcfd0932ea17fa1b
0x14185d181  4801c2          add rdx, rax
0x14185d184  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14185d18c  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14185d194  48b8cecf4524794aa6f0  movabs rax, 0xf0a64a792445cfce
0x14185d19e  4801c8          add rax, rcx
0x14185d1a1  ffe0            jmp rax
```

---

## K3 `0x2684f61b9a44e403` — 5 handlers

### Member `0x141169744`

```asm
0x141169744  498b0424        mov rax, qword ptr [r12]
0x141169748  48b9750c4cb58890d4d9  movabs rcx, 0xd9d49088b54c0c75
0x141169752  4801c1          add rcx, rax
0x141169755  49890c24        mov qword ptr [r12], rcx
0x141169759  48baa2f62f7a4d2d2b4c  movabs rdx, 0x4c2b2d4d7a2ff6a2
0x141169763  4801c2          add rdx, rax
0x141169766  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14116976e  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x141169776  48b803e4449a1bf68426  movabs rax, 0x2684f61b9a44e403
0x141169780  4801c8          add rax, rcx
0x141169783  ffe0            jmp rax
```

### Member `0x140039c19`

```asm
0x140039c19  498b0424        mov rax, qword ptr [r12]
0x140039c1d  48b9d558c7333ccc9f02  movabs rcx, 0x29fcc3c33c758d5
0x140039c27  4801c1          add rcx, rax
0x140039c2a  49890c24        mov qword ptr [r12], rcx
0x140039c2e  48ba4c5b998e214f3435  movabs rdx, 0x35344f218e995b4c
0x140039c38  4801c2          add rdx, rax
0x140039c3b  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x140039c43  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x140039c4b  48b803e4449a1bf68426  movabs rax, 0x2684f61b9a44e403
0x140039c55  4801c8          add rax, rcx
0x140039c58  ffe0            jmp rax
```

### Member `0x140f0d9ed`

```asm
0x140f0d9ed  498b0424        mov rax, qword ptr [r12]
0x140f0d9f1  48b948db8c020955992b  movabs rcx, 0x2b995509028cdb48
0x140f0d9fb  4801c1          add rcx, rax
0x140f0d9fe  49890c24        mov qword ptr [r12], rcx
0x140f0da02  48ba592cf2a62292e3c5  movabs rdx, 0xc5e39222a6f22c59
0x140f0da0c  4801c2          add rdx, rax
0x140f0da0f  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x140f0da17  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x140f0da1f  48b803e4449a1bf68426  movabs rax, 0x2684f61b9a44e403
0x140f0da29  4801c8          add rax, rcx
0x140f0da2c  ffe0            jmp rax
```

---

## K3 `0x71de43c63624bf81` — 5 handlers

### Member `0x1421c9b8b`

```asm
0x1421c9b8b  498b0424        mov rax, qword ptr [r12]
0x1421c9b8f  48b925796644cfaaa0b3  movabs rcx, 0xb3a0aacf44667925
0x1421c9b99  4801c1          add rcx, rax
0x1421c9b9c  49890c24        mov qword ptr [r12], rcx
0x1421c9ba0  48ba0ebbb70510488508  movabs rdx, 0x885481005b7bb0e
0x1421c9baa  4801c2          add rdx, rax
0x1421c9bad  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1421c9bb5  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1421c9bbd  48b881bf2436c643de71  movabs rax, 0x71de43c63624bf81
0x1421c9bc7  4801c8          add rax, rcx
0x1421c9bca  ffe0            jmp rax
```

### Member `0x14230c1b2`

```asm
0x14230c1b2  498b0424        mov rax, qword ptr [r12]
0x14230c1b6  48b9d714f53dac8109f3  movabs rcx, 0xf30981ac3df514d7
0x14230c1c0  4801c1          add rcx, rax
0x14230c1c3  49890c24        mov qword ptr [r12], rcx
0x14230c1c7  48badab9d62a70f4c5d4  movabs rdx, 0xd4c5f4702ad6b9da
0x14230c1d1  4801c2          add rdx, rax
0x14230c1d4  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14230c1dc  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14230c1e4  48b881bf2436c643de71  movabs rax, 0x71de43c63624bf81
0x14230c1ee  4801c8          add rax, rcx
0x14230c1f1  ffe0            jmp rax
```

### Member `0x14292ce45`

```asm
0x14292ce45  498b0424        mov rax, qword ptr [r12]
0x14292ce49  48b9519241ffadee5d72  movabs rcx, 0x725deeadff419251
0x14292ce53  4801c1          add rcx, rax
0x14292ce56  49890c24        mov qword ptr [r12], rcx
0x14292ce5a  48bac5ebf675960f29c3  movabs rdx, 0xc3290f9675f6ebc5
0x14292ce64  4801c2          add rdx, rax
0x14292ce67  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14292ce6f  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14292ce77  48b82e08aa650a56c9b9  movabs rax, 0xb9c9560a65aa082e
0x14292ce81  4801c8          add rax, rcx
0x14292ce84  ffe0            jmp rax
```

---

## K3 `0xd7a74b5ae744c229` — 5 handlers

### Member `0x140ed1dae`

```asm
0x140ed1dae  498b0424        mov rax, qword ptr [r12]
0x140ed1db2  48b9da79b144e7b7fc43  movabs rcx, 0x43fcb7e744b179da
0x140ed1dbc  4801c1          add rcx, rax
0x140ed1dbf  49890c24        mov qword ptr [r12], rcx
0x140ed1dc3  48bad40c1cb64d549011  movabs rdx, 0x1190544db61c0cd4
0x140ed1dcd  4801c2          add rdx, rax
0x140ed1dd0  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x140ed1dd8  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x140ed1de0  48b829c244e75a4ba7d7  movabs rax, 0xd7a74b5ae744c229
0x140ed1dea  4801c8          add rax, rcx
0x140ed1ded  ffe0            jmp rax
```

### Member `0x1401d43ce`

```asm
0x1401d43ce  498b0424        mov rax, qword ptr [r12]
0x1401d43d2  48b98c0b238e667db79d  movabs rcx, 0x9db77d668e230b8c
0x1401d43dc  4801c1          add rcx, rax
0x1401d43df  49890c24        mov qword ptr [r12], rcx
0x1401d43e3  41c7842498010000a0f16ac3  mov dword ptr [r12 + 0x198], 0xc36af1a0
0x1401d43ef  48baca2c708969a20b4b  movabs rdx, 0x4b0ba26989702cca
0x1401d43f9  498994249c010000  mov qword ptr [r12 + 0x19c], rdx
0x1401d4401  48bae274ad07776ba866  movabs rdx, 0x66a86b7707ad74e2
0x1401d440b  49899424a4010000  mov qword ptr [r12 + 0x1a4], rdx
0x1401d4413  48ba41ffb68e52a69ee2  movabs rdx, 0xe29ea6528eb6ff41
0x1401d441d  4801c2          add rdx, rax
0x1401d4420  49899424ac010000  mov qword ptr [r12 + 0x1ac], rdx
0x1401d4428  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1401d4430  48b864bb25f1180af1d7  movabs rax, 0xd7f10a18f125bb64
0x1401d443a  4801c8          add rax, rcx
0x1401d443d  ffe0            jmp rax
```

### Member `0x1401d443f`

```asm
0x1401d443f  498b0424        mov rax, qword ptr [r12]
0x1401d4443  48b9564239587292cce5  movabs rcx, 0xe5cc927258394256
0x1401d444d  4801c1          add rcx, rax
0x1401d4450  49890c24        mov qword ptr [r12], rcx
0x1401d4454  48ba406903374a13829a  movabs rdx, 0x9a82134a37036940
0x1401d445e  4801c2          add rdx, rax
0x1401d4461  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x1401d4469  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x1401d4471  48b829c244e75a4ba7d7  movabs rax, 0xd7a74b5ae744c229
0x1401d447b  4801c8          add rax, rcx
0x1401d447e  ffe0            jmp rax
```

---

## K3 `0x1c62d451754dfa1c` — 5 handlers

### Member `0x142b82d4b`

```asm
0x142b82d4b  498b0424        mov rax, qword ptr [r12]
0x142b82d4f  48b98fae4bfbcd298d31  movabs rcx, 0x318d29cdfb4bae8f
0x142b82d59  4801c1          add rcx, rax
0x142b82d5c  49890c24        mov qword ptr [r12], rcx
0x142b82d60  48bac4c2992af60e7510  movabs rdx, 0x10750ef62a99c2c4
0x142b82d6a  4801c2          add rdx, rax
0x142b82d6d  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x142b82d75  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x142b82d7d  48b81cfa4d7551d4621c  movabs rax, 0x1c62d451754dfa1c
0x142b82d87  4801c8          add rax, rcx
0x142b82d8a  ffe0            jmp rax
```

### Member `0x1418338e6`

```asm
0x1418338e6  498b0424        mov rax, qword ptr [r12]
0x1418338ea  48b9cefa80b282e24deb  movabs rcx, 0xeb4de282b280face
0x1418338f4  4801c1          add rcx, rax
0x1418338f7  49890c24        mov qword ptr [r12], rcx
0x1418338fb  48bac20c6154b5ee092e  movabs rdx, 0x2e09eeb554610cc2
0x141833905  4801c2          add rdx, rax
0x141833908  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x141833910  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x141833918  48b8d9b1b7cc0af19f58  movabs rax, 0x589ff10accb7b1d9
0x141833922  4801c8          add rax, rcx
0x141833925  ffe0            jmp rax
```

### Member `0x141833952`

```asm
0x141833952  498b0424        mov rax, qword ptr [r12]
0x141833956  48b9d7b7a2b7cbd23afc  movabs rcx, 0xfc3ad2cbb7a2b7d7
0x141833960  4801c1          add rcx, rax
0x141833963  49890c24        mov qword ptr [r12], rcx
0x141833967  48ba962968362c6a5587  movabs rdx, 0x87556a2c36682996
0x141833971  4801c2          add rdx, rax
0x141833974  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14183397c  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x141833984  48b81cfa4d7551d4621c  movabs rax, 0x1c62d451754dfa1c
0x14183398e  4801c8          add rax, rcx
0x141833991  ffe0            jmp rax
```

---

## K3 `0xf05faa344b36d6a0` — 5 handlers

### Member `0x141ed3c4e`

```asm
0x141ed3c4e  498b0424        mov rax, qword ptr [r12]
0x141ed3c52  48b988ce58d8011bab5c  movabs rcx, 0x5cab1b01d858ce88
0x141ed3c5c  4801c1          add rcx, rax
0x141ed3c5f  49890c24        mov qword ptr [r12], rcx
0x141ed3c63  48ba61bb751a32bd7887  movabs rdx, 0x8778bd321a75bb61
0x141ed3c6d  4801c2          add rdx, rax
0x141ed3c70  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x141ed3c78  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x141ed3c80  48b8a0d6364b34aa5ff0  movabs rax, 0xf05faa344b36d6a0
0x141ed3c8a  4801c8          add rax, rcx
0x141ed3c8d  ffe0            jmp rax
```

### Member `0x14258bfe6`

```asm
0x14258bfe6  498b0424        mov rax, qword ptr [r12]
0x14258bfea  48b93bc4f81b80f05779  movabs rcx, 0x7957f0801bf8c43b
0x14258bff4  4801c1          add rcx, rax
0x14258bff7  49890c24        mov qword ptr [r12], rcx
0x14258bffb  48ba36bb5693b0c990e4  movabs rdx, 0xe490c9b09356bb36
0x14258c005  4801c2          add rdx, rax
0x14258c008  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14258c010  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14258c018  48b8a0d6364b34aa5ff0  movabs rax, 0xf05faa344b36d6a0
0x14258c022  4801c8          add rax, rcx
0x14258c025  ffe0            jmp rax
```

### Member `0x14155e3c1`

```asm
0x14155e3c1  498b0424        mov rax, qword ptr [r12]
0x14155e3c5  48b9e1137c1ed4f87367  movabs rcx, 0x6773f8d41e7c13e1
0x14155e3cf  4801c1          add rcx, rax
0x14155e3d2  49890c24        mov qword ptr [r12], rcx
0x14155e3d6  48ba94fe7b06fbb4b10f  movabs rdx, 0xfb1b4fb067bfe94
0x14155e3e0  4801c2          add rdx, rax
0x14155e3e3  4989942498010000  mov qword ptr [r12 + 0x198], rdx
0x14155e3eb  49038c24c0000000  add rcx, qword ptr [r12 + 0xc0]
0x14155e3f3  48b8a0d6364b34aa5ff0  movabs rax, 0xf05faa344b36d6a0
0x14155e3fd  4801c8          add rax, rcx
0x14155e400  ffe0            jmp rax
```

---

