# EAC VMP Handler Semantics — IOCTL Dispatcher Path

Handlers traced: 14

## `0x1403F55B7`

- Instructions decoded: 7
- Opcode histogram: lea=1, call=1, movabs=1, mov=1, and=1, sub=1, jmp=1

First instructions:
```asm
0x1403F55B7: lea rsp, [rsp - 0x1c0]
0x1403F55BF: call 0x14038d063
0x1403F55C4: movabs rax, 0x374acc68cabbc9c5
0x1403F55CE: mov qword ptr [r12], rax
0x1403F55D2: and rsp, 0xfffffffffffffff0
0x1403F55D6: sub rsp, 8
0x1403F55DA: jmp 0x1412724ad
```

Calls:
```asm
0x1403F55BF: call 0x14038d063
```

## `0x1412724AD`

- Instructions decoded: 11
- Opcode histogram: add=4, mov=3, movabs=3, jmp=1

First instructions:
```asm
0x1412724AD: mov rax, qword ptr [r12]
0x1412724B1: movabs rcx, 0xb95312a1723dd695
0x1412724BB: add rcx, rax
0x1412724BE: mov qword ptr [r12], rcx
0x1412724C2: movabs rdx, 0xc698ecfeb989bfae
0x1412724CC: add rdx, rax
0x1412724CF: mov qword ptr [r12 + 0x198], rdx
0x1412724D7: add rcx, qword ptr [r12 + 0xc0]
```

## `0x14046CB11`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x14046CB11: jmp 0x1424adfaa
```

## `0x1424ADFAA`

- Instructions decoded: 101
- Opcode histogram: mov=31, movabs=18, add=13, xor=11, imul=7, shr=6, sub=5, cmp=3, seta=2, push=1, setb=1, or=1, movzx=1, lea=1

First instructions:
```asm
0x1424ADFAA: push rbp
0x1424ADFAB: mov rbp, rsp
0x1424ADFAE: sub rsp, 0xc0
0x1424ADFB5: mov rax, qword ptr [r12]
0x1424ADFB9: mov qword ptr [rbp - 0x30], rax
0x1424ADFBD: mov rax, qword ptr [r12 + 8]
0x1424ADFC2: mov qword ptr [rbp - 0xb8], rax
0x1424ADFC9: mov rcx, qword ptr [r12 + 0xa8]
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

## `0x14043D84B`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x14043D84B: jmp 0x141d27858
```

## `0x141D27858`

- Instructions decoded: 11
- Opcode histogram: add=4, mov=3, movabs=3, jmp=1

First instructions:
```asm
0x141D27858: mov rax, qword ptr [r12]
0x141D2785C: movabs rcx, 0x6d3fd33a392400e1
0x141D27866: add rcx, rax
0x141D27869: mov qword ptr [r12], rcx
0x141D2786D: movabs rdx, 0x190030a4441c0ac2
0x141D27877: add rdx, rax
0x141D2787A: mov qword ptr [r12 + 0x198], rdx
0x141D27882: add rcx, qword ptr [r12 + 0xc0]
```

## `0x14043FA3D`

- Instructions decoded: 11
- Opcode histogram: call=3, mov=2, lea=2, movabs=1, and=1, sub=1, jmp=1

First instructions:
```asm
0x14043FA3D: mov rsp, r12
0x14043FA40: call 0x14038d18e
0x14043FA45: lea rsp, [rsp + 0x1c0]
0x14043FA4D: call qword ptr [rsp + 8]
0x14043FA51: lea rsp, [rsp - 0x1c0]
0x14043FA59: call 0x14038d063
0x14043FA5E: movabs rax, 0x6e60c8ee2cc4edb7
0x14043FA68: mov qword ptr [r12], rax
```

Calls:
```asm
0x14043FA40: call 0x14038d18e
0x14043FA4D: call qword ptr [rsp + 8]
0x14043FA59: call 0x14038d063
```

## `0x141998833`

- Instructions decoded: 11
- Opcode histogram: add=4, mov=3, movabs=3, jmp=1

First instructions:
```asm
0x141998833: mov rax, qword ptr [r12]
0x141998837: movabs rcx, 0x823d161c1034b2a3
0x141998841: add rcx, rax
0x141998844: mov qword ptr [r12], rcx
0x141998848: movabs rdx, 0xdf07b85becd5c18a
0x141998852: add rdx, rax
0x141998855: mov qword ptr [r12 + 0x198], rdx
0x14199885D: add rcx, qword ptr [r12 + 0xc0]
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

## `0x1403B2D4C`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x1403B2D4C: jmp 0x14013395e
```

## `0x14013395E`

- Instructions decoded: 11
- Opcode histogram: add=4, mov=3, movabs=3, jmp=1

First instructions:
```asm
0x14013395E: mov rax, qword ptr [r12]
0x140133962: movabs rcx, 0xef438d6f18ff424b
0x14013396C: add rcx, rax
0x14013396F: mov qword ptr [r12], rcx
0x140133973: movabs rdx, 0xcd9bf890f424203e
0x14013397D: add rdx, rax
0x140133980: mov qword ptr [r12 + 0x198], rdx
0x140133988: add rcx, qword ptr [r12 + 0xc0]
```

## `0x1403A9A40`

- Instructions decoded: 4
- Opcode histogram: mov=1, call=1, lea=1, ret=1

First instructions:
```asm
0x1403A9A40: mov rsp, r12
0x1403A9A43: call 0x14038d18e
0x1403A9A48: lea rsp, [rsp + 0x1c0]
0x1403A9A50: ret 
```

Calls:
```asm
0x1403A9A43: call 0x14038d18e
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
