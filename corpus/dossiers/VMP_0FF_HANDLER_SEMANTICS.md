# EAC VMP Handler Semantics — IOCTL Dispatcher Path

Handlers traced: 13

## `0x14038D940`

- Instructions decoded: 7
- Opcode histogram: lea=1, call=1, movabs=1, mov=1, and=1, sub=1, jmp=1

First instructions:
```asm
0x14038D940: lea rsp, [rsp - 0x1c0]
0x14038D948: call 0x14038d063
0x14038D94D: movabs rax, 0xc16b54338d570354
0x14038D957: mov qword ptr [r12], rax
0x14038D95B: and rsp, 0xfffffffffffffff0
0x14038D95F: sub rsp, 8
0x14038D963: jmp 0x14000b51a
```

Calls:
```asm
0x14038D948: call 0x14038d063
```

## `0x14000B51A`

- Instructions decoded: 11
- Opcode histogram: add=4, mov=3, movabs=3, jmp=1

First instructions:
```asm
0x14000B51A: mov rax, qword ptr [r12]
0x14000B51E: movabs rcx, 0x58423556622e06e6
0x14000B528: add rcx, rax
0x14000B52B: mov qword ptr [r12], rcx
0x14000B52F: movabs rdx, 0x4ff8a7233e5eeebb
0x14000B539: add rdx, rax
0x14000B53C: mov qword ptr [r12 + 0x198], rdx
0x14000B544: add rcx, qword ptr [r12 + 0xc0]
```

## `0x1403CAD20`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x1403CAD20: jmp 0x140212761
```

## `0x140212761`

- Instructions decoded: 111
- Opcode histogram: mov=27, xor=20, movabs=18, shr=12, imul=11, add=10, sub=4, cmp=3, seta=2, push=1, setb=1, lea=1, or=1

First instructions:
```asm
0x140212761: push rbp
0x140212762: mov rbp, rsp
0x140212765: sub rsp, 0x88
0x14021276C: mov rcx, qword ptr [r12 + 0xa8]
0x140212774: mov qword ptr [rbp - 0x78], rcx
0x140212778: mov rsi, qword ptr [r12 + 0xc0]
0x140212780: mov qword ptr [rbp - 0x80], rsi
0x140212784: mov rdi, qword ptr [r12 + 0x198]
```

## `0x14038D51D`

- Instructions decoded: 13
- Opcode histogram: mov=4, movups=2, lea=1, test=1, js=1, sub=1, jne=1, add=1, jmp=1

First instructions:
```asm
0x14038D51D: mov rax, qword ptr [r12 + 0x198]
0x14038D525: mov rbx, qword ptr [r12 + 0x1a0]
0x14038D52D: mov rcx, 0x1a0
0x14038D534: mov rsp, r12
0x14038D537: lea rdx, [r12 + rax]
0x14038D53B: test rax, rax
0x14038D53E: js 0x14038d554
0x14038D540: sub rcx, 0x10
```

## `0x1403BEEEE`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x1403BEEEE: jmp 0x1401837a4
```

## `0x1401837A4`

- Instructions decoded: 11
- Opcode histogram: add=4, mov=3, movabs=3, jmp=1

First instructions:
```asm
0x1401837A4: mov rax, qword ptr [r12]
0x1401837A8: movabs rcx, 0xa0f4c3aa144d2278
0x1401837B2: add rcx, rax
0x1401837B5: mov qword ptr [r12], rcx
0x1401837B9: movabs rdx, 0x3c13baa9160831
0x1401837C3: add rdx, rax
0x1401837C6: mov qword ptr [r12 + 0x198], rdx
0x1401837CE: add rcx, qword ptr [r12 + 0xc0]
```

## `0x14038D56B`

- Instructions decoded: 4
- Opcode histogram: mov=1, and=1, sub=1, jmp=1

First instructions:
```asm
0x14038D56B: mov r12, rsp
0x14038D56E: and rsp, 0xfffffffffffffff0
0x14038D572: sub rsp, 8
0x14038D576: jmp rbx
```

## `0x1403C80AB`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x1403C80AB: jmp 0x1401be276
```

## `0x1401BE276`

- Instructions decoded: 11
- Opcode histogram: add=4, mov=3, movabs=3, jmp=1

First instructions:
```asm
0x1401BE276: mov rax, qword ptr [r12]
0x1401BE27A: movabs rcx, 0xbe367e7510a721a1
0x1401BE284: add rcx, rax
0x1401BE287: mov qword ptr [r12], rcx
0x1401BE28B: movabs rdx, 0x6c63a7c4b866f638
0x1401BE295: add rdx, rax
0x1401BE298: mov qword ptr [r12 + 0x198], rdx
0x1401BE2A0: add rcx, qword ptr [r12 + 0xc0]
```

## `0x140440C86`

- Instructions decoded: 4
- Opcode histogram: mov=1, call=1, lea=1, jmp=1

First instructions:
```asm
0x140440C86: mov rsp, r12
0x140440C89: call 0x14038d18e
0x140440C8E: lea rsp, [rsp + 0x1c0]
0x140440C96: jmp qword ptr [rsp + 8]
```

Calls:
```asm
0x140440C89: call 0x14038d18e
```

## `0x140220A91`

- Instructions decoded: 106
- Opcode histogram: mov=24, movabs=18, imul=15, xor=12, push=8, shr=5, call=4, neg=4, sub=3, test=3, jne=3, sete=2, and=2, lea=1, or=1, cmp=1

First instructions:
```asm
0x140220A91: push r15
0x140220A93: push r14
0x140220A95: push r13
0x140220A97: push r12
0x140220A99: push rsi
0x140220A9A: push rdi
0x140220A9B: push rbp
0x140220A9C: push rbx
```

Calls:
```asm
0x140220AFB: call 0x14027c200
0x140220BE4: call rax
0x140220C26: call r8
0x140220C87: call rax
```

## `0x140001000`

- Instructions decoded: 8
- Opcode histogram: mov=2, cmp=1, cmovae=1, add=1, test=1, cmovne=1, ret=1

First instructions:
```asm
0x140001000: cmp rcx, 0xb
0x140001004: mov edx, 0xa
0x140001009: cmovae rdx, rcx
0x14000100D: add rdx, 0x50
0x140001011: test rcx, rcx
0x140001014: mov eax, 0x1050
0x140001019: cmovne rax, rdx
0x14000101D: ret 
```
