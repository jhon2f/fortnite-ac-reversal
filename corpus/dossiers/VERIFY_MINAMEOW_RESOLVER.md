# Byte-Verify MinaMeow Nov-2026 EAC Resolver Claims
Driver: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
Image base: `0x140000000`
Driver SHA matches MinaMeow's (0bbe6d48...) per §5bz overlay findings

## 1. Multiplier-constant byte-presence

| multiplier | hits in driver bytes | file offsets (first 3) |
|---|---:|---|
| `0x40aa7c5b80c670f3` | 0 | (none) |
| `0x6bda2de65e67ac64` | 0 | (none) |
| `0x3b93f13d663608e5` | 0 | (none) |
| `0xe32ab254512044e6` | 0 | (none) |
| `0xce85b092c28dc0c2` | 0 | (none) |
| `0x4184ee92079b85d5` | 0 | (none) |
| `0xc351225f85eec1cb` | 0 | (none) |
| `0x7544dbe290f73374` | 0 | (none) |
| `0x0f429bced6e7fbf5` | 0 | (none) |
| `0x2702763407b864f8` | 0 | (none) |
| `0x8c4a27e4bc905bc9` | 0 | (none) |
| `0x16a493048208c5ac` | 0 | (none) |

## 2. Resolver at RVA `0x21495` — first 32 insns

- File offset: `0x20895`, VA `0x140021495`

```asm
0x140021495  004c8bad                  add      byte ptr [rbx + rcx*4 - 0x53], cl
0x140021499  50                        push     rax
0x14002149a  0200                      add      al, byte ptr [rax]
0x14002149c  00746b31                  add      byte ptr [rbx + rbp*2 + 0x31], dh
0x1400214a0  ff498b                    dec      dword ptr [rcx - 0x75]
0x1400214a3  47684801f848              push     0x48f80148
0x1400214a9  c1e004                    shl      eax, 4
0x1400214ac  4d8b640500                mov      r12, qword ptr [r13 + rax]
0x1400214b1  4c33a508020000            xor      r12, qword ptr [rbp + 0x208]
0x1400214b8  4c03a500010000            add      r12, qword ptr [rbp + 0x100]
0x1400214bf  488b4530                  mov      rax, qword ptr [rbp + 0x30]
0x1400214c3  488b08                    mov      rcx, qword ptr [rax]
0x1400214c6  488b4528                  mov      rax, qword ptr [rbp + 0x28]
0x1400214ca  488b10                    mov      rdx, qword ptr [rax]
0x1400214cd  4c8b8538030000            mov      r8, qword ptr [rbp + 0x338]
0x1400214d4  4931f0                    xor      r8, rsi
0x1400214d7  4989c9                    mov      r9, rcx
0x1400214da  4d21f1                    and      r9, r14
0x1400214dd  48c1e930                  shr      rcx, 0x30
0x1400214e1  488b8530030000            mov      rax, qword ptr [rbp + 0x330]
0x1400214e8  ffd0                      call     rax
0x1400214ea  480faf85f8000000          imul     rax, qword ptr [rbp + 0xf8]
0x1400214f2  483385f0000000            xor      rax, qword ptr [rbp + 0xf0]
0x1400214f9  4c89e1                    mov      rcx, r12
0x1400214fc  ffd0                      call     rax
0x1400214fe  4803bdb8020000            add      rdi, qword ptr [rbp + 0x2b8]
0x140021505  4839df                    cmp      rdi, rbx
0x140021508  7597                      jne      0x1400214a1
0x14002150a  488b95c8020000            mov      rdx, qword ptr [rbp + 0x2c8]
0x140021511  4885d2                    test     rdx, rdx
0x140021514  7414                      je       0x14002152a
0x140021516  90                        nop      
```

## 3. Neg-form idiom at RVA `0x8b253` — first 10 insns

- File offset: `0x8a653`, VA `0x14008b253`

```asm
0x14008b253  498b94249c010000          mov      rdx, qword ptr [r12 + 0x19c]
0x14008b25b  498bb424a4010000          mov      rsi, qword ptr [r12 + 0x1a4]
0x14008b263  48bfbbd9e3d735b217d8      movabs   rdi, 0xd817b235d7e3d9bb
0x14008b26d  4801c7                    add      rdi, rax
0x14008b270  49893c24                  mov      qword ptr [r12], rdi
0x14008b274  4989f0                    mov      r8, rsi
0x14008b277  490fa4d020                shld     r8, rdx, 0x20
0x14008b27c  48c1e220                  shl      rdx, 0x20
0x14008b280  4809ca                    or       rdx, rcx
0x14008b283  4989942498010000          mov      qword ptr [r12 + 0x198], rdx
```

## 4. Sub-form idiom at RVA `0x122b7f` — first 10 insns

- File offset: `0x121f7f`, VA `0x140122b7f`

```asm
0x140122b7f  4c8b0d3a7d1f00            mov      r9, qword ptr [rip + 0x1f7d3a]
0x140122b86  4929d1                    sub      r9, rdx
0x140122b89  4c898c24c8000000          mov      qword ptr [rsp + 0xc8], r9
0x140122b91  4889b424a0000000          mov      qword ptr [rsp + 0xa0], rsi
0x140122b99  488d2c0e                  lea      rbp, [rsi + rcx]
0x140122b9d  4883c508                  add      rbp, 8
0x140122ba1  4169dec906c4f5            imul     ebx, r14d, 0xf5c406c9
0x140122ba8  81f335a46d4e              xor      ebx, 0x4e6da435
0x140122bae  4569ce9f064bd2            imul     r9d, r14d, 0xd24b069f
0x140122bb5  4181f1acdb5a36            xor      r9d, 0x365adbac
```

## 5. 32-bit variant at RVA `0x122bb7` — first 10 insns

- File offset: `0x121fb7`, VA `0x140122bb7`

```asm
0x140122bb7  f1                        int1     
0x140122bb8  ac                        lodsb    al, byte ptr [rsi]
0x140122bb9  db5a36                    fistp    dword ptr [rdx + 0x36]
0x140122bbc  4169d68b7677ee            imul     edx, r14d, 0xee77768b
0x140122bc3  81f2dc304c14              xor      edx, 0x144c30dc
0x140122bc9  416bcee3                  imul     ecx, r14d, -0x1d
0x140122bcd  898c2484000000            mov      dword ptr [rsp + 0x84], ecx
0x140122bd4  496bcf58                  imul     rcx, r15, 0x58
0x140122bd8  48898c24b8000000          mov      qword ptr [rsp + 0xb8], rcx
0x140122be0  8d0c1b                    lea      ecx, [rbx + rbx]
```

### 32-bit variant immediate byte-grep (`0x19F83942` and `0x2F34FC7B`)
- `0x19F83942` occurrences: 0
- `0x2F34FC7B` occurrences: 0

## 6. Backing pool `0x302640..0x30b5a8` sample

- File range `0x301040..0x309fa8` = 36712 bytes = 4589 qwords
- Host section: `.rdata`

First 10 qwords:
```
[+0x000]  0x409e77f0a7ebcf35
[+0x008]  0xb476f90a1380d073
[+0x010]  0x97148a2b41a3d5d3
[+0x018]  0x4ab0a25a927a0837
[+0x020]  0x0490796d5eeecf93
[+0x028]  0x1b6aa86e663c5bb9
[+0x030]  0xe03962fdb133f97a
[+0x038]  0xf156794e63acc6f3
[+0x040]  0xcf8065fae086c121
[+0x048]  0xc80ab74963ae2548
```

- Distinct nonzero qwords in pool: 4390
- Of the 12 MinaMeow multipliers, present in pool: 0/12 — 

## 7. Top-reader call sites

### RVA `0x122b6c` (VA `0x140122b6c`)

```asm
0x140122b6c  004c8b0d                  add      byte ptr [rbx + rcx*4 + 0xd], cl
0x140122b70  4c7d1f                    jge      0x140122b92
0x140122b73  004929                    add      byte ptr [rcx + 0x29], cl
0x140122b76  d14c898c                  ror      dword ptr [rcx + rcx*4 - 0x74], 1
0x140122b7a  24e0                      and      al, 0xe0
0x140122b7c  0000                      add      byte ptr [rax], al
0x140122b7e  004c8b0d                  add      byte ptr [rbx + rcx*4 + 0xd], cl
0x140122b82  3a7d1f                    cmp      bh, byte ptr [rbp + 0x1f]
0x140122b85  004929                    add      byte ptr [rcx + 0x29], cl
0x140122b88  d14c898c                  ror      dword ptr [rcx + rcx*4 - 0x74], 1
```

### RVA `0x84122` (VA `0x140084122`)

```asm
0x140084122  81c1d17c1900              add      ecx, 0x197cd1
0x140084128  48894c2410                mov      qword ptr [rsp + 0x10], rcx
0x14008412d  59                        pop      rcx
0x14008412e  ebff                      jmp      0x14008412f
0x140084130  642408                    and      al, 8
0x140084133  364159                    pop      r9
0x140084136  48bbffffffffffff0000      movabs   rbx, 0xffffffffffff
0x140084140  0f57c0                    xorps    xmm0, xmm0
0x140084143  0f29442450                movaps   xmmword ptr [rsp + 0x50], xmm0
0x140084148  4151                      push     r9
```

### RVA `0x7eded` (VA `0x14007eded`)

```asm
0x14007eded  4d0fafd0                  imul     r10, r8
0x14007edf1  4931d2                    xor      r10, rdx
0x14007edf4  4c89942408010000          mov      qword ptr [rsp + 0x108], r10
0x14007edfc  4c89d0                    mov      rax, r10
0x14007edff  4829f0                    sub      rax, rsi
0x14007ee02  48ba8056577e99266600      movabs   rdx, 0x6626997e575680
0x14007ee0c  4801c2                    add      rdx, rax
0x14007ee0f  4d8b9424b0010000          mov      r10, qword ptr [r12 + 0x1b0]
0x14007ee17  490fafd1                  imul     rdx, r9
0x14007ee1b  48b84f3f558b6d972e87      movabs   rax, 0x872e976d8b553f4f
```

## 8. Head cells (RUNTIME-populated per MinaMeow)

### RVA `0x308b80` (VA `0x140308b80`)

Static bytes: `c47105e0eb23e16fe6744e224a235a51`

### RVA `0x3057f8` (VA `0x1403057f8`)

Static bytes: `0000000000000000af474885ec230975`

### RVA `0x30cc78` (VA `0x14030cc78`)

Static bytes: `d9841b8ff248aebf130255d1da31bde7`

### RVA `0x30ccd8` (VA `0x14030ccd8`) — FltRegisterFilter IAT slot

Static bytes: `b021c487d93fc3d62ff917d6f59eed06`

## 9. splitmix64 constant byte-grep (`0x9E3779B185EBCA87`)

Occurrences in driver: 0

