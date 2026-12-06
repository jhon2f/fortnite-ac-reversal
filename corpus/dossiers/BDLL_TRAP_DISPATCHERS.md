# bdll Trap-Resume Dispatcher Disassembly

Byte-decode of the 3 VMP dispatchers that bdll's MACHFRAME trampolines tail-call (§5ck follow-up).

## Dispatcher at `0x180228f6e` (file offset `0x22836e`)

```asm
0x180228f6e  e941cd1a00                jmp      0x1803d5cb4
0x180228f73  b80c553d00                mov      eax, 0x3d550c
0x180228f78  4903442448                add      rax, qword ptr [r12 + 0x48]
0x180228f7d  ffe0                      jmp      rax
0x180228f7f  0093a36315b6              add      byte ptr [rbx - 0x49ea9c5d], dl
0x180228f85  ad                        lodsd    eax, dword ptr [rsi]
0x180228f86  0333                      add      esi, dword ptr [rbx]
0x180228f88  5a                        pop      rdx
```

## Dispatcher at `0x180228f9a` (file offset `0x22839a`)

```asm
0x180228f9a  e933511700                jmp      0x18039e0d2
0x180228f9f  498b8424b8000000          mov      rax, qword ptr [r12 + 0xb8]
0x180228fa7  b914c43900                mov      ecx, 0x39c414
0x180228fac  49034c2448                add      rcx, qword ptr [r12 + 0x48]
0x180228fb1  488b4048                  mov      rax, qword ptr [rax + 0x48]
0x180228fb5  4989442470                mov      qword ptr [r12 + 0x70], rax
0x180228fba  49c744247827100000        mov      qword ptr [r12 + 0x78], 0x1027
0x180228fc3  ffe1                      jmp      rcx
0x180228fc5  00e9                      add      cl, ch
0x180228fc7  84741700                  test     byte ptr [rdi + rdx], dh
0x180228fcb  498b442448                mov      rax, qword ptr [r12 + 0x48]
0x180228fd0  49c784249001000038ffffff  mov      qword ptr [r12 + 0x190], 0xffffffffffffff38
0x180228fdc  488d88cce73d00            lea      rcx, [rax + 0x3de7cc]
0x180228fe3  49898c2498010000          mov      qword ptr [r12 + 0x198], rcx
0x180228feb  4805d9823900              add      rax, 0x3982d9
0x180228ff1  ffe0                      jmp      rax
0x180228ff3  0000                      add      byte ptr [rax], al
0x180228ff5  e996761700                jmp      0x1803a0690
0x180228ffa  b854d33900                mov      eax, 0x39d354
0x180228fff  4903442448                add      rax, qword ptr [r12 + 0x48]
0x180229004  498b8c24b8000000          mov      rcx, qword ptr [r12 + 0xb8]
0x18022900c  488b8988000000            mov      rcx, qword ptr [rcx + 0x88]
0x180229013  49898c24c0000000          mov      qword ptr [r12 + 0xc0], rcx
0x18022901b  ffe0                      jmp      rax
0x18022901d  0000                      add      byte ptr [rax], al
0x18022901f  0000                      add      byte ptr [rax], al
0x180229021  e94c341a00                jmp      0x1803cc472
0x180229026  498b442448                mov      rax, qword ptr [r12 + 0x48]
0x18022902b  49c784249001000030000000  mov      qword ptr [r12 + 0x190], 0x30
0x180229037  488d8887aa3d00            lea      rcx, [rax + 0x3daa87]
0x18022903e  49898c2498010000          mov      qword ptr [r12 + 0x198], rcx
0x180229046  480504153a00              add      rax, 0x3a1504
0x18022904c  ffe0                      jmp      rax
0x18022904e  0000                      add      byte ptr [rax], al
0x180229050  e990e01b00                jmp      0x1803e70e5
0x180229055  498b0424                  mov      rax, qword ptr [r12]
0x180229059  488d8838030000            lea      rcx, [rax + 0x338]
0x180229060  49894c2470                mov      qword ptr [r12 + 0x70], rcx
0x180229065  4805f8020000              add      rax, 0x2f8
0x18022906b  4989842468010000          mov      qword ptr [r12 + 0x168], rax
```

## Dispatcher at `0x180228ff5` (file offset `0x2283f5`)

```asm
0x180228ff5  e996761700                jmp      0x1803a0690
0x180228ffa  b854d33900                mov      eax, 0x39d354
0x180228fff  4903442448                add      rax, qword ptr [r12 + 0x48]
0x180229004  498b8c24b8000000          mov      rcx, qword ptr [r12 + 0xb8]
0x18022900c  488b8988000000            mov      rcx, qword ptr [rcx + 0x88]
0x180229013  49898c24c0000000          mov      qword ptr [r12 + 0xc0], rcx
0x18022901b  ffe0                      jmp      rax
0x18022901d  0000                      add      byte ptr [rax], al
0x18022901f  0000                      add      byte ptr [rax], al
0x180229021  e94c341a00                jmp      0x1803cc472
0x180229026  498b442448                mov      rax, qword ptr [r12 + 0x48]
0x18022902b  49c784249001000030000000  mov      qword ptr [r12 + 0x190], 0x30
0x180229037  488d8887aa3d00            lea      rcx, [rax + 0x3daa87]
0x18022903e  49898c2498010000          mov      qword ptr [r12 + 0x198], rcx
0x180229046  480504153a00              add      rax, 0x3a1504
0x18022904c  ffe0                      jmp      rax
0x18022904e  0000                      add      byte ptr [rax], al
0x180229050  e990e01b00                jmp      0x1803e70e5
0x180229055  498b0424                  mov      rax, qword ptr [r12]
0x180229059  488d8838030000            lea      rcx, [rax + 0x338]
0x180229060  49894c2470                mov      qword ptr [r12 + 0x70], rcx
0x180229065  4805f8020000              add      rax, 0x2f8
0x18022906b  4989842468010000          mov      qword ptr [r12 + 0x168], rax
0x180229073  b8549a3b00                mov      eax, 0x3b9a54
0x180229078  4903442448                add      rax, qword ptr [r12 + 0x48]
0x18022907d  ffe0                      jmp      rax
0x18022907f  cc                        int3     
0x180229080  e9d5781600                jmp      0x18039095a
0x180229085  498b442448                mov      rax, qword ptr [r12 + 0x48]
0x18022908a  49c784249001000078ffffff  mov      qword ptr [r12 + 0x190], 0xffffffffffffff78
0x180229096  488d882a443a00            lea      rcx, [rax + 0x3a442a]
0x18022909d  49898c2498010000          mov      qword ptr [r12 + 0x198], rcx
0x1802290a5  4805d9823900              add      rax, 0x3982d9
0x1802290ab  ffe0                      jmp      rax
0x1802290ad  0000                      add      byte ptr [rax], al
0x1802290af  0000                      add      byte ptr [rax], al
0x1802290b1  0000                      add      byte ptr [rax], al
0x1802290b3  0000                      add      byte ptr [rax], al
0x1802290b5  cc                        int3     
0x1802290b6  e908d01700                jmp      0x1803a60c3
```

