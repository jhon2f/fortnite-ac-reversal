# adll Stub Decoding — API Resolution from Minidump

Dump: adll_loaded.dmp (78,524,557 bytes)
adll runtime base: `0x7ffd94a80000` (size 36,687,872)
Memory segments: 285
Pool pointers: 1626
Unique stub targets: **320**
Stubs with decodable API pointer: **1**
API-name resolved: **1**

## Stub type distribution

| stub type | count |
|---|---:|
| unknown | 319 |
| rel32 jmp | 1 |

## Raw stub byte-dumps (first 20 unique)

### Stub #1 @ `0x7ffd94b80718` (type=unknown)

Raw: `487970657246617374340000000000004f7074696d616c340000000000000000`

```asm
0x7ffd94b80718  487970                    jns      0x7ffd94b8078b
0x7ffd94b8071b  657246                    jb       0x7ffd94b80764
```

### Stub #2 @ `0x7ffd94b80738` (type=unknown)

Raw: `487970657246617374330000000000004f7074696d616c330000000000000000`

```asm
0x7ffd94b80738  487970                    jns      0x7ffd94b807ab
0x7ffd94b8073b  657246                    jb       0x7ffd94b80784
```

### Stub #3 @ `0x7ffd94b80760` (type=unknown)

Raw: `487970657246617374320000000000004f7074696d616c320000000000000000`

```asm
0x7ffd94b80760  487970                    jns      0x7ffd94b807d3
0x7ffd94b80763  657246                    jb       0x7ffd94b807ac
```

### Stub #4 @ `0x7ffd94b80780` (type=unknown)

Raw: `487970657246617374310000000000004f7074696d616c310000000000000000`

```asm
0x7ffd94b80780  487970                    jns      0x7ffd94b807f3
0x7ffd94b80783  657246                    jb       0x7ffd94b807cc
```

### Stub #5 @ `0x7ffd94b80624` (type=unknown)

Raw: `4e6f6e650000000053656c6b696500006c616d73756200007375620048796472`

```asm
0x7ffd94b80624  4e6f                      outsd    dx, dword ptr [rsi]
0x7ffd94b80626  6e                        outsb    dx, byte ptr [rsi]
0x7ffd94b80627  650000                    add      byte ptr gs:[rax], al
0x7ffd94b8062a  0000                      add      byte ptr [rax], al
0x7ffd94b8062c  53                        push     rbx
0x7ffd94b8062d  656c                      insb     byte ptr [rdi], dx
0x7ffd94b8062f  6b696500                  imul     ebp, dword ptr [rcx + 0x65], 0
0x7ffd94b80633  006c616d                  add      byte ptr [rcx + riz*2 + 0x6d], ch
0x7ffd94b80637  7375                      jae      0x7ffd94b806ae
```

### Stub #6 @ `0x7ffd94b806a0` (type=unknown)

Raw: `5375706572466173740000000000000064656661756c74004269744b6e697400`

```asm
0x7ffd94b806a0  53                        push     rbx
0x7ffd94b806a1  7570                      jne      0x7ffd94b80713
0x7ffd94b806a3  657246                    jb       0x7ffd94b806ec
```

### Stub #7 @ `0x7ffd94b80690` (type=unknown)

Raw: `5665727946617374000000000000000053757065724661737400000000000000`

```asm
0x7ffd94b80690  56                        push     rsi
0x7ffd94b80691  657279                    jb       0x7ffd94b8070d
```

### Stub #8 @ `0x7ffd94b805f0` (type=unknown)

Raw: `46617374000000005f6b6d67740000004b72616b656e00006e756c6c00000000`

```asm
```

### Stub #9 @ `0x7ffd94b80618` (type=unknown)

Raw: `4e6f726d616c0000496e66004e6f6e650000000053656c6b696500006c616d73`

```asm
0x7ffd94b80618  4e6f                      outsd    dx, dword ptr [rsi]
0x7ffd94b8061a  726d                      jb       0x7ffd94b80689
```

### Stub #10 @ `0x7ffd94b80790` (type=unknown)

Raw: `4f7074696d616c3100000000000000006d756c7469617272617925732025642d`

```asm
0x7ffd94b80790  4f7074                    jo       0x7ffd94b80807
0x7ffd94b80793  696d616c310000            imul     ebp, dword ptr [rbp + 0x61], 0x316c
0x7ffd94b8079a  0000                      add      byte ptr [rax], al
0x7ffd94b8079c  0000                      add      byte ptr [rax], al
0x7ffd94b8079e  0000                      add      byte ptr [rax], al
0x7ffd94b807a0  6d                        insd     dword ptr [rdi], dx
0x7ffd94b807a1  756c                      jne      0x7ffd94b8080f
0x7ffd94b807a3  7469                      je       0x7ffd94b8080e
```

### Stub #11 @ `0x7ffd94b80770` (type=unknown)

Raw: `4f7074696d616c32000000000000000048797065724661737431000000000000`

```asm
0x7ffd94b80770  4f7074                    jo       0x7ffd94b807e7
0x7ffd94b80773  696d616c320000            imul     ebp, dword ptr [rbp + 0x61], 0x326c
0x7ffd94b8077a  0000                      add      byte ptr [rax], al
0x7ffd94b8077c  0000                      add      byte ptr [rax], al
0x7ffd94b8077e  0000                      add      byte ptr [rax], al
0x7ffd94b80780  487970                    jns      0x7ffd94b807f3
0x7ffd94b80783  657246                    jb       0x7ffd94b807cc
```

### Stub #12 @ `0x7ffd94b80748` (type=unknown)

Raw: `4f7074696d616c330000000000000000737562616e6433004879706572466173`

```asm
0x7ffd94b80748  4f7074                    jo       0x7ffd94b807bf
0x7ffd94b8074b  696d616c330000            imul     ebp, dword ptr [rbp + 0x61], 0x336c
0x7ffd94b80752  0000                      add      byte ptr [rax], al
0x7ffd94b80754  0000                      add      byte ptr [rax], al
0x7ffd94b80756  0000                      add      byte ptr [rax], al
0x7ffd94b80758  7375                      jae      0x7ffd94b807cf
```

### Stub #13 @ `0x7ffd94b80728` (type=unknown)

Raw: `4f7074696d616c34000000000000000048797065724661737433000000000000`

```asm
0x7ffd94b80728  4f7074                    jo       0x7ffd94b8079f
0x7ffd94b8072b  696d616c340000            imul     ebp, dword ptr [rbp + 0x61], 0x346c
0x7ffd94b80732  0000                      add      byte ptr [rax], al
0x7ffd94b80734  0000                      add      byte ptr [rax], al
0x7ffd94b80736  0000                      add      byte ptr [rax], al
0x7ffd94b80738  487970                    jns      0x7ffd94b807ab
0x7ffd94b8073b  657246                    jb       0x7ffd94b80784
```

### Stub #14 @ `0x7ffd94b80708` (type=unknown)

Raw: `4f7074696d616c35000000000000000048797065724661737434000000000000`

```asm
0x7ffd94b80708  4f7074                    jo       0x7ffd94b8077f
0x7ffd94b8070b  696d616c350000            imul     ebp, dword ptr [rbp + 0x61], 0x356c
0x7ffd94b80712  0000                      add      byte ptr [rax], al
0x7ffd94b80714  0000                      add      byte ptr [rax], al
0x7ffd94b80716  0000                      add      byte ptr [rax], al
0x7ffd94b80718  487970                    jns      0x7ffd94b8078b
0x7ffd94b8071b  657246                    jb       0x7ffd94b80764
```

### Stub #15 @ `0x7ffd94b806d0` (type=unknown)

Raw: `546f6f20486967680000000000000000737562616e6466006167677265737369`

```asm
0x7ffd94b806d0  54                        push     rsp
0x7ffd94b806d1  6f                        outsd    dx, dword ptr [rsi]
0x7ffd94b806d2  6f                        outsd    dx, dword ptr [rsi]
0x7ffd94b806d3  204869                    and      byte ptr [rax + 0x69], cl
0x7ffd94b806d6  676800000000              push     0
0x7ffd94b806dc  0000                      add      byte ptr [rax], al
0x7ffd94b806de  0000                      add      byte ptr [rax], al
0x7ffd94b806e0  7375                      jae      0x7ffd94b80757
```

### Stub #16 @ `0x7ffd94b8065c` (type=unknown)

Raw: `4c5a48004c5a4e49420000004c5a41004c5a4e41000000004c5a423136000000`

```asm
0x7ffd94b8065c  4c5a                      pop      rdx
0x7ffd94b8065e  48004c5a4e                add      byte ptr [rdx + rbx*2 + 0x4e], cl
0x7ffd94b80663  49420000                  add      byte ptr [rax], al
0x7ffd94b80667  004c5a41                  add      byte ptr [rdx + rbx*2 + 0x41], cl
0x7ffd94b8066b  004c5a4e                  add      byte ptr [rdx + rbx*2 + 0x4e], cl
0x7ffd94b8066f  410000                    add      byte ptr [r8], al
0x7ffd94b80672  0000                      add      byte ptr [rax], al
0x7ffd94b80674  4c5a                      pop      rdx
0x7ffd94b80676  423136                    xor      dword ptr [rsi], esi
0x7ffd94b80679  0000                      add      byte ptr [rax], al
```

### Stub #17 @ `0x7ffd94b80648` (type=unknown)

Raw: `4c5a484c570000004c5a424c570000004e614e004c5a48004c5a4e4942000000`

```asm
0x7ffd94b80648  4c5a                      pop      rdx
0x7ffd94b8064a  484c57                    push     rdi
0x7ffd94b8064d  0000                      add      byte ptr [rax], al
0x7ffd94b8064f  004c5a42                  add      byte ptr [rdx + rbx*2 + 0x42], cl
0x7ffd94b80653  4c57                      push     rdi
0x7ffd94b80655  0000                      add      byte ptr [rax], al
0x7ffd94b80657  004e61                    add      byte ptr [rsi + 0x61], cl
0x7ffd94b8065a  4e004c5a48                add      byte ptr [rdx + r11*2 + 0x48], r9b
0x7ffd94b8065f  004c5a4e                  add      byte ptr [rdx + rbx*2 + 0x4e], cl
0x7ffd94b80663  49420000                  add      byte ptr [rax], al
```

### Stub #18 @ `0x7ffd94b80660` (type=unknown)

Raw: `4c5a4e49420000004c5a41004c5a4e41000000004c5a4231360000006f310000`

```asm
0x7ffd94b80660  4c5a                      pop      rdx
0x7ffd94b80662  4e49420000                add      byte ptr [rax], al
0x7ffd94b80667  004c5a41                  add      byte ptr [rdx + rbx*2 + 0x41], cl
0x7ffd94b8066b  004c5a4e                  add      byte ptr [rdx + rbx*2 + 0x4e], cl
0x7ffd94b8066f  410000                    add      byte ptr [r8], al
0x7ffd94b80672  0000                      add      byte ptr [rax], al
0x7ffd94b80674  4c5a                      pop      rdx
0x7ffd94b80676  423136                    xor      dword ptr [rsi], esi
0x7ffd94b80679  0000                      add      byte ptr [rax], al
0x7ffd94b8067b  006f31                    add      byte ptr [rdi + 0x31], ch
```

### Stub #19 @ `0x7ffd94b80674` (type=unknown)

Raw: `4c5a4231360000006f310000206964656e746974790000000000000056657279`

```asm
0x7ffd94b80674  4c5a                      pop      rdx
0x7ffd94b80676  423136                    xor      dword ptr [rsi], esi
0x7ffd94b80679  0000                      add      byte ptr [rax], al
0x7ffd94b8067b  006f31                    add      byte ptr [rdi + 0x31], ch
0x7ffd94b8067e  0000                      add      byte ptr [rax], al
0x7ffd94b80680  206964                    and      byte ptr [rcx + 0x64], ch
0x7ffd94b80683  656e                      outsb    dx, byte ptr gs:[rsi]
0x7ffd94b80685  7469                      je       0x7ffd94b806f0
0x7ffd94b80687  7479                      je       0x7ffd94b80702
0x7ffd94b80689  0000                      add      byte ptr [rax], al
```

### Stub #20 @ `0x7ffd94b80650` (type=unknown)

Raw: `4c5a424c570000004e614e004c5a48004c5a4e49420000004c5a41004c5a4e41`

```asm
0x7ffd94b80650  4c5a                      pop      rdx
0x7ffd94b80652  424c57                    push     rdi
0x7ffd94b80655  0000                      add      byte ptr [rax], al
0x7ffd94b80657  004e61                    add      byte ptr [rsi + 0x61], cl
0x7ffd94b8065a  4e004c5a48                add      byte ptr [rdx + r11*2 + 0x48], r9b
0x7ffd94b8065f  004c5a4e                  add      byte ptr [rdx + rbx*2 + 0x4e], cl
0x7ffd94b80663  49420000                  add      byte ptr [rax], al
0x7ffd94b80667  004c5a41                  add      byte ptr [rdx + rbx*2 + 0x41], cl
0x7ffd94b8066b  004c5a4e                  add      byte ptr [rdx + rbx*2 + 0x4e], cl
```

## Resolved APIs (first 300)

| stub VA | API target VA | module | RVA | name | stub type |
|---|---|---|---|---|---|
| `0x7ffd96c53c00` | `0x7ffd96c53b90` | `EasyAntiCheat.packed (1).dll` | `0x21d3b90` | `[no-PE-header]` | rel32 jmp |
