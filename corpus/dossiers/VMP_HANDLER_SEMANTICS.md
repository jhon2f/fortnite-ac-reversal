# EAC VMP Handler Semantics — IOCTL Dispatcher Path

Handlers traced: 27

## `0x140433822`

- Instructions decoded: 7
- Opcode histogram: lea=1, call=1, movabs=1, mov=1, and=1, sub=1, jmp=1

First instructions:
```asm
0x140433822: lea rsp, [rsp - 0x1c0]
0x14043382A: call 0x14038d063
0x14043382F: movabs rax, 0x8686ba577ae3b6a8
0x140433839: mov qword ptr [r12], rax
0x14043383D: and rsp, 0xfffffffffffffff0
0x140433841: sub rsp, 8
0x140433845: jmp 0x141b8236c
```

Calls:
```asm
0x14043382A: call 0x14038d063
```

## `0x141B8236C`

- Instructions decoded: 15
- Opcode histogram: mov=5, movabs=5, add=4, jmp=1

First instructions:
```asm
0x141B8236C: mov rax, qword ptr [r12]
0x141B82370: movabs rcx, 0x911cd5279f4ac836
0x141B8237A: add rcx, rax
0x141B8237D: mov qword ptr [r12], rcx
0x141B82381: movabs rdx, 0x7de0e9c0c5acf81c
0x141B8238B: mov qword ptr [r12 + 0x198], rdx
0x141B82393: movabs rdx, 0xd389249cd5736cd9
0x141B8239D: mov qword ptr [r12 + 0x1a0], rdx
```

## `0x14044A070`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x14044A070: jmp 0x141f675f3
```

## `0x141F675F3`

- Instructions decoded: 129
- Opcode histogram: mov=45, xor=22, shr=18, movabs=13, imul=13, add=4, cmp=3, sub=2, sete=2, and=2, push=1, or=1, setb=1, seta=1, neg=1

First instructions:
```asm
0x141F675F3: push rbp
0x141F675F4: sub rsp, 0x98
0x141F675FB: mov rsi, qword ptr [r12 + 0x30]
0x141F67600: mov r14, qword ptr [r12 + 0x1a8]
0x141F67608: movabs r8, 0x191534e6ed9c6235
0x141F67612: mov r9, rsi
0x141F67615: xor r9, r8
0x141F67618: imul r9, r8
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

## `0x14043E891`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x14043E891: jmp 0x141d53128
```

## `0x141D53128`

- Instructions decoded: 16
- Opcode histogram: mov=6, movabs=5, add=4, jmp=1

First instructions:
```asm
0x141D53128: mov rax, qword ptr [r12]
0x141D5312C: movabs rcx, 0x3f3a5d49e372c971
0x141D53136: add rcx, rax
0x141D53139: mov qword ptr [r12], rcx
0x141D5313D: mov dword ptr [r12 + 0x198], 0x5c660d38
0x141D53149: movabs rdx, 0x379fe70771f62b05
0x141D53153: mov qword ptr [r12 + 0x19c], rdx
0x141D5315B: movabs rdx, 0x5a8d5eb1b497771b
```

## `0x14040772C`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x14040772C: jmp 0x1414e8928
```

## `0x1414E8928`

- Instructions decoded: 95
- Opcode histogram: mov=39, movabs=17, add=16, sub=7, xor=7, imul=5, push=1, cmp=1, seta=1, lea=1

First instructions:
```asm
0x1414E8928: push rbp
0x1414E8929: mov rbp, rsp
0x1414E892C: sub rsp, 0x120
0x1414E8933: mov rax, qword ptr [r12]
0x1414E8937: mov qword ptr [rbp - 0xb0], rax
0x1414E893E: mov rax, qword ptr [r12 + 8]
0x1414E8943: mov qword ptr [rbp - 0x58], rax
0x1414E8947: mov r14, qword ptr [r12 + 0x88]
```

## `0x14042058D`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x14042058D: jmp 0x1418a2371
```

## `0x1418A2371`

- Instructions decoded: 109
- Opcode histogram: mov=32, movabs=12, add=9, sub=8, imul=8, cmp=7, and=5, or=5, adc=4, shl=4, xor=4, lea=3, shr=3, seta=2, push=1, setb=1, movzx=1

First instructions:
```asm
0x1418A2371: push rbp
0x1418A2372: mov rbp, rsp
0x1418A2375: sub rsp, 0x158
0x1418A237C: mov rcx, qword ptr [r12 + 0x88]
0x1418A2384: mov rdi, qword ptr [r12 + 0x120]
0x1418A238C: mov qword ptr [rbp - 0x150], rdi
0x1418A2393: mov r15, qword ptr [r12 + 0x1b0]
0x1418A239B: movabs r10, 0x1fffffffff
```

## `0x1403A06C4`

- Instructions decoded: 11
- Opcode histogram: call=3, mov=2, lea=2, movabs=1, and=1, sub=1, jmp=1

First instructions:
```asm
0x1403A06C4: mov rsp, r12
0x1403A06C7: call 0x14038d18e
0x1403A06CC: lea rsp, [rsp + 0x1c0]
0x1403A06D4: call qword ptr [rsp + 8]
0x1403A06D8: lea rsp, [rsp - 0x1c0]
0x1403A06E0: call 0x14038d063
0x1403A06E5: movabs rax, 0xb1dc6536fabe2faf
0x1403A06EF: mov qword ptr [r12], rax
```

Calls:
```asm
0x1403A06C7: call 0x14038d18e
0x1403A06D4: call qword ptr [rsp + 8]
0x1403A06E0: call 0x14038d063
```

## `0x141D0E795`

- Instructions decoded: 15
- Opcode histogram: mov=5, movabs=5, add=4, jmp=1

First instructions:
```asm
0x141D0E795: mov rax, qword ptr [r12]
0x141D0E799: movabs rcx, 0xa3806f0ad5b0cae4
0x141D0E7A3: add rcx, rax
0x141D0E7A6: mov qword ptr [r12], rcx
0x141D0E7AA: movabs rdx, 0x1b056dd013cbdbf4
0x141D0E7B4: mov qword ptr [r12 + 0x198], rdx
0x141D0E7BC: movabs rdx, 0xe276f2ad1cd6229
0x141D0E7C6: mov qword ptr [r12 + 0x1a0], rdx
```

## `0x1403D8A26`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x1403D8A26: jmp 0x140ea3788
```

## `0x140EA3788`

- Instructions decoded: 121
- Opcode histogram: mov=38, movabs=15, shr=12, xor=10, add=8, imul=8, cmp=5, and=5, sub=3, or=3, lea=2, seta=2, mul=2, adc=2, shl=2, push=1, setb=1, movzx=1, sbb=1

First instructions:
```asm
0x140EA3788: push rbp
0x140EA3789: mov rbp, rsp
0x140EA378C: sub rsp, 0xe0
0x140EA3793: mov r15, qword ptr [r12 + 0x1a8]
0x140EA379B: movabs rax, 0xc16dbb667fe09f0b
0x140EA37A5: xor rax, r15
0x140EA37A8: add rax, qword ptr [r12 + 0xa8]
0x140EA37B0: mov r8, r12
```

## `0x14039FFCB`

- Instructions decoded: 11
- Opcode histogram: call=3, mov=2, lea=2, movabs=1, and=1, sub=1, jmp=1

First instructions:
```asm
0x14039FFCB: mov rsp, r12
0x14039FFCE: call 0x14038d18e
0x14039FFD3: lea rsp, [rsp + 0x1c0]
0x14039FFDB: call qword ptr [rsp + 8]
0x14039FFDF: lea rsp, [rsp - 0x1c0]
0x14039FFE7: call 0x14038d063
0x14039FFEC: movabs rax, 0x52242340cde7502a
0x14039FFF6: mov qword ptr [r12], rax
```

Calls:
```asm
0x14039FFCE: call 0x14038d18e
0x14039FFDB: call qword ptr [rsp + 8]
0x14039FFE7: call 0x14038d063
```

## `0x1429DE376`

- Instructions decoded: 11
- Opcode histogram: add=4, mov=3, movabs=3, jmp=1

First instructions:
```asm
0x1429DE376: mov rax, qword ptr [r12]
0x1429DE37A: movabs rcx, 0xb24ef5b62f0ec924
0x1429DE384: add rcx, rax
0x1429DE387: mov qword ptr [r12], rcx
0x1429DE38B: movabs rdx, 0xe98bc26627751009
0x1429DE395: add rdx, rax
0x1429DE398: mov qword ptr [r12 + 0x198], rdx
0x1429DE3A0: add rcx, qword ptr [r12 + 0xc0]
```

## `0x1403BB9AF`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x1403BB9AF: jmp 0x140a984f5
```

## `0x140A984F5`

- Instructions decoded: 122
- Opcode histogram: mov=46, xor=21, shr=15, movabs=13, imul=10, sub=3, cmp=3, add=2, sete=2, setne=2, push=1, setb=1, seta=1, lea=1, or=1

First instructions:
```asm
0x140A984F5: push rbp
0x140A984F6: mov rbp, rsp
0x140A984F9: sub rsp, 0x198
0x140A98500: mov r8, qword ptr [r12 + 8]
0x140A98505: mov qword ptr [rbp - 0x48], r8
0x140A98509: mov rdx, qword ptr [r12 + 0x120]
0x140A98511: mov qword ptr [rbp - 0xc8], rdx
0x140A98518: mov r10, qword ptr [r12 + 0x198]
```

## `0x14038D643`

- Instructions decoded: 13
- Opcode histogram: mov=4, movups=2, lea=1, test=1, js=1, sub=1, jne=1, add=1, jmp=1

First instructions:
```asm
0x14038D643: mov rax, qword ptr [r12 + 0x1a0]
0x14038D64B: mov rbx, qword ptr [r12 + 0x1a8]
0x14038D653: mov rcx, 0x1a0
0x14038D65A: mov rsp, r12
0x14038D65D: lea rdx, [r12 + rax]
0x14038D661: test rax, rax
0x14038D664: js 0x14038d67a
0x14038D666: sub rcx, 0x10
```

## `0x14038D691`

- Instructions decoded: 4
- Opcode histogram: mov=1, and=1, sub=1, jmp=1

First instructions:
```asm
0x14038D691: mov r12, rsp
0x14038D694: and rsp, 0xfffffffffffffff0
0x14038D698: sub rsp, 8
0x14038D69C: jmp rbx
```

## `0x1403D18DA`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x1403D18DA: jmp 0x14021629d
```

## `0x14021629D`

- Instructions decoded: 15
- Opcode histogram: mov=5, movabs=5, add=4, jmp=1

First instructions:
```asm
0x14021629D: mov rax, qword ptr [r12]
0x1402162A1: movabs rcx, 0x745a857eee8ddc3
0x1402162AB: add rcx, rax
0x1402162AE: mov qword ptr [r12], rcx
0x1402162B2: movabs rdx, 0x6e96ad0088812687
0x1402162BC: mov qword ptr [r12 + 0x1a0], rdx
0x1402162C4: movabs rdx, 0x616e3f8b310c27ef
0x1402162CE: mov qword ptr [r12 + 0x1a8], rdx
```

## `0x14040CC9A`

- Instructions decoded: 1
- Opcode histogram: jmp=1

First instructions:
```asm
0x14040CC9A: jmp 0x1415a8eec
```

## `0x1415A8EEC`

- Instructions decoded: 129
- Opcode histogram: mov=46, xor=24, shr=18, imul=14, movabs=13, add=3, cmp=3, sete=2, push=1, sub=1, or=1, and=1, setb=1, seta=1

First instructions:
```asm
0x1415A8EEC: push rbp
0x1415A8EED: sub rsp, 0xa8
0x1415A8EF4: mov qword ptr [rsp + 0x30], r12
0x1415A8EF9: mov rax, qword ptr [r12 + 0xf0]
0x1415A8F01: mov r9, qword ptr [r12 + 0x1a8]
0x1415A8F09: mov r15, qword ptr [r12 + 0x1b0]
0x1415A8F11: movabs rdi, 0xeda5cbb8e9197129
0x1415A8F1B: mov rsi, rax
```

## `0x14047FC5B`

- Instructions decoded: 4
- Opcode histogram: mov=1, call=1, lea=1, ret=1

First instructions:
```asm
0x14047FC5B: mov rsp, r12
0x14047FC5E: call 0x14038d18e
0x14047FC63: lea rsp, [rsp + 0x1c0]
0x14047FC6B: ret 
```

Calls:
```asm
0x14047FC5E: call 0x14038d18e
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
