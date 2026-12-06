# bdll Normal-Path Dispatcher Disassembly

The 2 bdll dispatchers called from NORMAL function paths (not trap-resume). Complements §5cl (trap dispatchers).

## vtable[3] call-shim dispatcher at `0x180229021`

- File offset: `0x228421`

```asm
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
0x1802290bb  498b8424b8000000          mov      rax, qword ptr [r12 + 0xb8]
0x1802290c3  498b8c24f0000000          mov      rcx, qword ptr [r12 + 0xf0]
0x1802290cb  498b942430010000          mov      rdx, qword ptr [r12 + 0x130]
0x1802290d3  bee1ea3d00                mov      esi, 0x3deae1
0x1802290d8  4903742448                add      rsi, qword ptr [r12 + 0x48]
0x1802290dd  48895030                  mov      qword ptr [rax + 0x30], rdx
0x1802290e1  4883c030                  add      rax, 0x30
0x1802290e5  49894c2470                mov      qword ptr [r12 + 0x70], rcx
0x1802290ea  4989442478                mov      qword ptr [r12 + 0x78], rax
0x1802290ef  ffe6                      jmp      rsi
0x1802290f1  0000                      add      byte ptr [rax], al
0x1802290f3  e917541700                jmp      0x18039e50f
0x1802290f8  0000                      add      byte ptr [rax], al
0x1802290fa  0000                      add      byte ptr [rax], al
0x1802290fc  0000                      add      byte ptr [rax], al
0x1802290fe  0000                      add      byte ptr [rax], al
0x180229100  0523c2fded                add      eax, 0xedfdc223
0x180229105  008efd469a05              add      byte ptr [rsi + 0x59a46fd], cl
0x18022910b  6667de39                  fidivr   word ptr [ecx]
```

## ord 2 full-context dispatcher at `0x180229050`

- File offset: `0x228450`

```asm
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
0x1802290bb  498b8424b8000000          mov      rax, qword ptr [r12 + 0xb8]
0x1802290c3  498b8c24f0000000          mov      rcx, qword ptr [r12 + 0xf0]
0x1802290cb  498b942430010000          mov      rdx, qword ptr [r12 + 0x130]
0x1802290d3  bee1ea3d00                mov      esi, 0x3deae1
0x1802290d8  4903742448                add      rsi, qword ptr [r12 + 0x48]
0x1802290dd  48895030                  mov      qword ptr [rax + 0x30], rdx
0x1802290e1  4883c030                  add      rax, 0x30
0x1802290e5  49894c2470                mov      qword ptr [r12 + 0x70], rcx
0x1802290ea  4989442478                mov      qword ptr [r12 + 0x78], rax
0x1802290ef  ffe6                      jmp      rsi
0x1802290f1  0000                      add      byte ptr [rax], al
0x1802290f3  e917541700                jmp      0x18039e50f
0x1802290f8  0000                      add      byte ptr [rax], al
0x1802290fa  0000                      add      byte ptr [rax], al
0x1802290fc  0000                      add      byte ptr [rax], al
0x1802290fe  0000                      add      byte ptr [rax], al
0x180229100  0523c2fded                add      eax, 0xedfdc223
0x180229105  008efd469a05              add      byte ptr [rsi + 0x59a46fd], cl
0x18022910b  6667de39                  fidivr   word ptr [ecx]
0x18022910f  46b8e0cf3c00              mov      eax, 0x3ccfe0
0x180229115  4903442448                add      rax, qword ptr [r12 + 0x48]
0x18022911a  ffe0                      jmp      rax
0x18022911c  0000                      add      byte ptr [rax], al
0x18022911e  00e9                      add      cl, ch
0x180229120  fd                        std      
0x180229121  141a                      adc      al, 0x1a
0x180229123  00b8df8a3f00              add      byte ptr [rax + 0x3f8adf], bh
```

