# EAC Semantic-Cluster Canonical Pseudocodes

Generated: 2026-12-04 20:36:57

For every semantic cluster identified by `semantic_cluster.py`, this file dumps the CSE sub-expression table + first 60 live statements of the cluster's representative chain.  Because cluster members are structurally identical, these snippets represent the behavior of **every member chain**.

## Cluster size distribution

| rank | cluster | size | binary | halt | insns |
|---:|---|---:|---|---|---:|
| 1 | `aa8ed82f81dd606a` | 5024 | driver | `step_limit` | 4000 |
| 2 | `9adf96ad907f7420` | 2210 | bdll | `step_limit` | 4000 |
| 3 | `984622c1a03e9f4b` | 1420 | driver | `wall_timeout_60s` | 4186 |
| 4 | `9007ca770726b929` | 1093 | driver | `top_level_ret` | 1745 |
| 5 | `080dd472ce147d54` | 566 | bdll | `step_limit` | 10000 |
| 6 | `605fac52bdb8f5ae` | 507 | bdll | `wall_timeout_60s` | 3322 |
| 7 | `0c011ee2a111750f` | 467 | bdll | `top_level_ret` | 2559 |
| 8 | `6e916f09595a7360` | 285 | adll | `` | 0 |
| 9 | `0d29548dda8b0a7d` | 236 | bdll | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` | 913 |
| 10 | `fcacd973392b111c` | 217 | bdll | `wall_timeout_60s` | 8281 |
| 11 | `054e83d84d212275` | 215 | bdll | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` | 1769 |
| 12 | `b5527f55bedd3f82` | 197 | driver | `step_limit` | 10000 |
| 13 | `1d38c3b2544f248e` | 178 | adll | `step_limit` | 10000 |
| 14 | `481b5198692912d8` | 134 | driver | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` | 1623 |
| 15 | `d4732a74a586eecc` | 122 | bdll | `top_level_ret` | 5504 |
| 16 | `57a917687693f75f` | 104 | driver | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` | 2718 |
| 17 | `68b68d788cee783b` | 87 | driver | `wall_timeout_60s` | 7422 |
| 18 | `ff1675f52f97eeb8` | 85 | driver | `top_level_ret` | 6005 |
| 19 | `41ee3b28d8f3cbac` | 84 | adll | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` | 1046 |
| 20 | `23db8f44198225ce` | 66 | driver | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` | 1090 |
| 21 | `dbf8df4cd10f5dd1` | 56 | driver | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` | 1275 |
| 22 | `df354d3964fadc23` | 56 | bdll | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` | 1423 |
| 23 | `dd572fd6453180e3` | 45 | driver | `top_level_ret` | 1447 |
| 24 | `2b42f78a2e80b8d4` | 36 | adll | `top_level_ret` | 1597 |
| 25 | `8e62ad3698639502` | 26 | bdll | `top_level_ret` | 1234 |
| 26 | `cf2048ae4a617146` | 23 | bdll | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` | 6890 |
| 27 | `7c896e0c6b37d67b` | 14 | adll | `cpu_fault=1 (disasm='div r11' va=0x180006220)` | 1653 |
| 28 | `cae23879ea988d72` | 10 | adll | `top_level_ret` | 8981 |
| 29 | `1e8fbe4e9ac65197` | 8 | driver | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` | 6432 |
| 30 | `2aadfc6e3ea9b33f` | 7 | adll | `wall_timeout_60s` | 4018 |
| 31 | `50504bbc27340aea` | 6 | driver | `cpu_fault=3 (disasm='int 0x29' va=0x1400f8723)` | 1767 |
| 32 | `d49763969b62aa13` | 6 | driver | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` | 7539 |
| 33 | `1304097ce62004b5` | 6 | driver | `cpu_fault=3 (disasm='int 0x29' va=0x1401a900f)` | 3062 |
| 34 | `015c640c0b3c6e83` | 6 | adll | `top_level_ret` | 1255 |
| 35 | `2a83bfdc77314379` | 5 | driver | `cpu_fault=3 (disasm='int 0x29' va=0x14004eb97)` | 3051 |
| 36 | `8b7b95aaa57f78fa` | 5 | adll | `wall_timeout_60s` | 9713 |
| 37 | `cd8702d1e6ee0496` | 4 | driver | `cpu_fault=2 (disasm='int3' va=0x1404035fb)` | 4005 |
| 38 | `a83413a440a4403b` | 4 | driver | `cpu_fault=3 (disasm='shufps xmm9, xmm5, 0xcc' va=0x14001aeb1)` | 2887 |
| 39 | `2e725b5651275eb8` | 4 | bdll | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803cf515)` | 4370 |
| 40 | `e915ddd7cc6de6c1` | 3 | driver | `cpu_fault=3 (disasm='shufps xmm9, xmm5, 0xcc' va=0x140043df9)` | 4005 |

---

## Cluster `aa8ed82f81dd606a` — size 5024  (driver)

Representative VA: `0x1403a86a5`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_1403a86a5.md)

- Halt: `step_limit`
- Insns emulated: 4000
- Live reg stmts: 1414
- Live mem stmts: 1504
- Rare mnemonics in body: `(none)`
- Member chains (5024):
  - `0x1403a86a5`
  - `0x1403a871d`
  - `0x1403a87f3`
  - `0x1403a88df`
  - `0x1403a8d7f`
  - `0x1403a8df7`
  - `0x1403a8f00`
  - `0x1403a8f46`
  - `0x1403a9305`
  - `0x1403a93d2`
  - _(+5014 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v5698 - v5700)
    t2 = (v5720 & v5716)
    t3 = (v5731 & v5716)
    t4 = (v5718 >> 0x24)
    t5 = zext<?>(v5761)
    t6 = (v5762 << 0x24)
    t7 = (v5739 - v5777)
    t8 = (v5779 + v5770)
    t9 = (v5702 - v5799)
   t10 = (v5843 * v5696)
   t11 = -(v5777)
   t12 = (v5845 - v5777)
   t13 = (v5777 + v5795)
   t14 = (v5849 - v5795)
   t15 = (v5857 - v5795)
   t16 = (v5980 & v5978)
   t17 = (v5982 + v5982)
   t18 = (v5700 + v5978)
   t19 = (v5997 - v5989)
   t20 = (v5999 & v5716)
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x141434aa9: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x141cc5ad0: mov rbp, rsp
    rbp = v2770;
    // 0x141cc5ade: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;
    // 0x141cc5ae6: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;
    // 0x141cc5aee: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;
    // 0x141cc5b0a: mov rax, rcx
    rax = v2818;
    // 0x141cc5b10: mov rdx, rax
    rdx = v2822;
    // 0x141cc5b64: imul rsi, rdx
    rsi = v2842;
    // 0x141cc5b7e: mov r8, rdi
    r8 = v2805;
    // 0x141cc5b81: mov rdi, rcx
    rdi = v2818;
    // 0x141cc5b94: imul r15, rdx
    r15 = v2964;
    // 0x141cc5bcd: mov rsi, rbx
    rsi = v2803;
    // 0x141cc5bea: mov rdi, r8
    rdi = v2950;
    // 0x141cc5bed: mov r13, r8
    r13 = v2950;
    // 0x141cc5c0a: imul rdx, r11
    rdx = v3057;
    // 0x141cc5c22: add rsi, rdx
    rsi = v3105;
    // 0x141cc5c4f: imul rdi, r11
    rdi = v3167;
    // 0x141cc5c7e: sub rax, rdx
    rax = v3229;
    // 0x141cc5c91: add rdi, rdx
    rdi = v3255;
    // 0x141cc5c9c: add rdi, rcx
    rdi = v3263;
    // 0x141cc5cbb: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;
    // 0x141cc5cbf: mov rax, qword ptr [rax + 0xf0]
    rax = v2406;
    // 0x141cc5cd4: mov rcx, rax
    rcx = v3340;
    // 0x141cc5ceb: mov rdi, rax
    rdi = v3373;
    // 0x141cc5cee: mov r8, rdx
    r8 = v3374;
    // 0x141cc5cfb: mov rax, rcx
    rax = v3357;
    // 0x141cc5d01: add rax, rdi
    rax = v3378;
```

## Cluster `9adf96ad907f7420` — size 2210  (bdll)

Representative VA: `0x1803bac00`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_1803bac00.md)

- Halt: `step_limit`
- Insns emulated: 4000
- Live reg stmts: 1818
- Live mem stmts: 1738
- Rare mnemonics in body: `(none)`
- Member chains (2210):
  - `0x1803bac00`
  - `0x1803bac3a`
  - `0x1803bad3e`
  - `0x1803bad80`
  - `0x1803badea`
  - `0x1803bae27`
  - `0x1803baecf`
  - `0x1803bafbb`
  - `0x1803baffd`
  - `0x1803bb044`
  - _(+2200 more)_

### CSE common sub-expressions (first 20)

```
    t1 = zext<?>(v3443)
    t2 = (v5509 ^ v5505)
    t3 = (v5511 * v5505)
    t4 = (v5522 >> 0x3c)
    t5 = (v5531 >> 0x20)
    t6 = (v5533 >> (zext<64>(extract<7:0>(v5524)) & 0x3f))
    t7 = (v5331 ^ v5547)
    t8 = (v5549 * v5547)
    t9 = (v5560 >> 0x3c)
   t10 = (v5569 >> 0x20)
   t11 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
   t12 = (v5540 ^ v5518)
   t13 = (v5585 * v5505)
   t14 = (v5578 ^ v5556)
   t15 = (v5596 * v5547)
   t16 = (v5592 ^ v5603)
   t17 = (v5614 ^ v5607)
   t18 = (v5625 ^ v5623)
   t19 = (v5627 * v5623)
   t20 = (v5638 >> 0x3c)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x1813e023c: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x180c8d09f: mov rbp, rsp
    rbp = v2770;
    // 0x180c8d0a9: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;
    // 0x180c8d0b1: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;
    // 0x180c8d0c0: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;
    // 0x180c8d0e2: mov rsi, rax
    rsi = v2818;
    // 0x180c8d0e5: mov r9, rax
    r9 = v2818;
    // 0x180c8d0e8: xor rsi, rdx
    rsi = v2820;
    // 0x180c8d0ef: mov rcx, rsi
    rcx = v2833;
    // 0x180c8d0f6: mov rax, rsi
    rax = v2833;
    // 0x180c8d10d: mov rsi, r9
    rsi = v2824;
    // 0x180c8d110: mov rbx, r9
    rbx = v2824;
    // 0x180c8d113: xor rsi, r10
    rsi = v2869;
    // 0x180c8d11a: mov rcx, rsi
    rcx = v2882;
    // 0x180c8d121: mov r9, rsi
    r9 = v2882;
    // 0x180c8d139: mov r10, r9
    r10 = v2922;
    // 0x180c8d153: mov rsi, rbx
    rsi = v2873;
    // 0x180c8d156: mov r13, rbx
    r13 = v2873;
    // 0x180c8d15d: xor rsi, rax
    rsi = v2944;
    // 0x180c8d164: mov rcx, rsi
    rcx = v2968;
    // 0x180c8d16b: mov r9, rsi
    r9 = v2968;
    // 0x180c8d17f: mov rcx, rbx
    rcx = v2990;
    // 0x180c8d182: mov r15, rbx
    r15 = v2990;
    // 0x180c8d188: mov r14, rcx
    r14 = v3010;
    // 0x180c8d1b2: or rcx, rdx
    rcx = v2937;
    // 0x180c8d1c2: mov rsi, r13
    rsi = v2948;
    // 0x180c8d1c5: xor rsi, rdx
    rsi = v3077;
```

## Cluster `984622c1a03e9f4b` — size 1420  (driver)

Representative VA: `0x14038d5d0`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14038d5d0.md)

- Halt: `wall_timeout_60s`
- Insns emulated: 4186
- Live reg stmts: 472
- Live mem stmts: 909
- Rare mnemonics in body: `(none)`
- Member chains (1420):
  - `0x14038d5d0`
  - `0x14038d787`
  - `0x14038da9e`
  - `0x14038db57`
  - `0x14038dbf6`
  - `0x14038dcec`
  - `0x14038ddb8`
  - `0x14038e03e`
  - `0x14038e153`
  - `0x14038e220`
  - _(+1410 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2870 & v2857)
    t2 = (v2879 & v2844)
    t3 = (v2844 >> 0x25)
    t4 = (v2970 & v2857)
    t5 = (v3027 >> 0x21)
    t6 = (v3050 >> 0x22)
    t7 = zext<?>(v3069)
    t8 = (v2996 & v2857)
    t9 = (v3093 << 0x22)
   t10 = (v3078 - v3108)
   t11 = (v3110 + v3101)
   t12 = (v4470 ^ v4468)
   t13 = (v4472 * v4468)
   t14 = (v4483 >> 0x3c)
   t15 = (v4509 >> 0x2)
   t16 = zext<?>(v4520)
   t17 = (v4513 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t18 = (v4523 ^ v4479)
   t19 = (v4539 ^ v4537)
   t20 = (v4541 * v4537)
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x1425c7841: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x14265f4b5: mov rbp, rsp
    rbp = v2770;
    // 0x14265f4bf: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;
    // 0x14265f4c4: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;
    // 0x14265f4cc: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;
    // 0x14265f4f7: mov r14, rcx
    r14 = v2829;
    // 0x14265f4fe: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;
    // 0x14265f51b: mov rcx, r8
    rcx = v2792;
    // 0x14265f51e: and rcx, r9
    rcx = t1;
    // 0x14265f52b: mov rdx, r11
    rdx = v2794;
    // 0x14265f531: and rax, rdi
    rax = t2;
    // 0x14265f537: mov rsi, r11
    rsi = v2794;
    // 0x14265f542: shr rdi, 0x25
    rdi = t3;
    // 0x14265f54a: mov rbx, r11
    rbx = v2794;
    // 0x14265f54d: add rsi, rdi
    rsi = v2922;
    // 0x14265f550: mov rdi, rsi
    rdi = v2928;
    // 0x14265f55b: add rsi, rax
    rsi = v2897;
    // 0x14265f55e: lea r13, [rsi + r8]
    r13 = v2792;
    // 0x14265f564: mov rax, r13
    rax = v2960;
    // 0x14265f567: and rax, r9
    rax = t4;
    // 0x14265f56a: mov rdx, rsi
    rdx = v2952;
    // 0x14265f570: add rdx, rdx
    rdx = v2981;
    // 0x14265f573: sub r13, rdx
    r13 = v2960;
    // 0x14265f579: mov rdx, rsi
    rdx = v2952;
    // 0x14265f582: mov rdi, r8
    rdi = v2792;
    // 0x14265f585: shr rdi, 0x21
    rdi = t5;
    // 0x14265f58f: mov rdi, r8
    rdi = v2792;
```

## Cluster `9007ca770726b929` — size 1093  (driver)

Representative VA: `0x14038d940`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14038d940.md)

- Halt: `top_level_ret`
- Insns emulated: 1745
- Live reg stmts: 1073
- Live mem stmts: 1324
- Rare mnemonics in body: `(none)`
- Member chains (1093):
  - `0x14038d940`
  - `0x14038dada`
  - `0x14038de9a`
  - `0x14038ebd0`
  - `0x14038f1e6`
  - `0x14038f422`
  - `0x14038f65b`
  - `0x14038fa96`
  - `0x14038fad2`
  - `0x14038fcf8`
  - _(+1083 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v3042 ^ v3040)
    t2 = (v3044 * v3040)
    t3 = (v3055 >> 0x3c)
    t4 = (v3064 >> 0x20)
    t5 = (v3066 >> (zext<64>(extract<7:0>(v3057)) & 0x3f))
    t6 = (v3073 ^ v3051)
    t7 = (v3103 * v3040)
    t8 = (v3116 ^ v3114)
    t9 = (v3118 * v3114)
   t10 = (v3129 >> 0x3c)
   t11 = (v3138 >> 0x20)
   t12 = (v3140 >> (zext<64>(extract<7:0>(v3131)) & 0x3f))
   t13 = (v3147 ^ v3125)
   t14 = (v3154 * v3114)
   t15 = (v3110 ^ v3161)
   t16 = (v2866 ^ v3172)
   t17 = (v3176 * v3172)
   t18 = (v3187 >> 0x3c)
   t19 = (v3196 >> 0x20)
   t20 = (v3198 >> (zext<64>(extract<7:0>(v3189)) & 0x3f))
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x14000b51a: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x140212762: mov rbp, rsp
    rbp = v2770;
    // 0x14021276c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;
    // 0x140212778: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;
    // 0x140212784: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;
    // 0x1402127af: mov r8, rdx
    r8 = v2851;
    // 0x1402127b6: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;
    // 0x1402127c5: mov rax, rcx
    rax = v2792;
    // 0x1402127ec: add r13, rdx
    r13 = v2868;
    // 0x140212803: mov rbx, r9
    rbx = v2936;
    // 0x140212816: sub rcx, rdx
    rcx = v2949;
    // 0x14021286e: mov rdi, r10
    rdi = v2866;
    // 0x140212871: xor rdi, rax
    rdi = t1;
    // 0x140212874: imul rdi, rax
    rdi = t2;
    // 0x140212878: mov rcx, rdi
    rcx = v3051;
    // 0x14021287b: shr rcx, 0x3c
    rcx = t3;
    // 0x14021287f: mov rdx, rdi
    rdx = v3051;
    // 0x140212882: shr rdx, 0x20
    rdx = t4;
    // 0x140212886: shr rdx, cl
    rdx = t5;
    // 0x140212891: add r11, rsi
    r11 = v3032;
    // 0x140212894: xor rdx, rdi
    rdx = t6;
    // 0x140212897: imul rdx, rax
    rdx = t7;
    // 0x1402128a5: mov rsi, r10
    rsi = v2866;
    // 0x1402128a8: xor rsi, rax
    rsi = t8;
    // 0x1402128ab: imul rsi, rax
    rsi = t9;
    // 0x1402128af: mov rcx, rsi
    rcx = v3125;
    // 0x1402128b2: shr rcx, 0x3c
    rcx = t10;
```

## Cluster `080dd472ce147d54` — size 566  (bdll)

Representative VA: `0x1803906db`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_1803906db.md)

- Halt: `step_limit`
- Insns emulated: 10000
- Live reg stmts: 1883
- Live mem stmts: 50602
- Rare mnemonics in body: `(none)`
- Member chains (566):
  - `0x1803906db`
  - `0x180390755`
  - `0x18039080d`
  - `0x180390a95`
  - `0x180390d86`
  - `0x180390e0c`
  - `0x180390f28`
  - `0x180390fed`
  - `0x18039108f`
  - `0x1803912ba`
  - _(+556 more)_

### CSE common sub-expressions (first 20)

```
    t1 = zext<?>(v2822)
    t2 = zext<?>(v2825)
    t3 = zext<?>(v2833)
    t4 = zext<?>(v2836)
    t5 = (v2844 >> 0x1c)
    t6 = zext<?>(v2853)
    t7 = zext<?>(v2856)
    t8 = zext<?>(v2872)
    t9 = zext<?>(v2875)
   t10 = zext<?>(v2888)
   t11 = (v2876 << 0x1c)
   t12 = (v2837 | v2896)
   t13 = (v2910 >> 0x38)
   t14 = zext<?>(v2927)
   t15 = concat(extract<63:8>(v2928), (extract<7:0>(v2912) + zext<?>(v2921)))
   t16 = zext<?>(v2939)
   t17 = (v2940 << 0x38)
   t18 = (v2903 & v2949)
   t19 = (v2951 | v2942)
   t20 = (v2988 - v2958)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x180af1c10: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x18105024f: mov rbp, rsp
    rbp = v2770;
    // 0x181050259: mov rax, qword ptr [r12]
    rax = v2710;
    // 0x181050264: mov rax, qword ptr [r12 + 8]
    rax = v2059;
    // 0x181050270: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;
    // 0x18105027e: mov eax, edi
    rax = t1;
    // 0x181050280: and eax, r8d
    rax = t2;
    // 0x181050283: lea edx, [rdi + 0x20]
    rdx = t3;
    // 0x181050286: and edx, r8d
    rdx = t4;
    // 0x181050289: mov rsi, rdi
    rsi = v2818;
    // 0x18105028c: shr rsi, 0x1c
    rsi = t5;
    // 0x181050290: mov ecx, esi
    rcx = t6;
    // 0x181050292: and ecx, r8d
    rcx = t7;
    // 0x181050297: mov eax, esi
    rax = t8;
    // 0x181050299: adc eax, 0
    rax = t9;
    // 0x1810502a5: mov ebx, eax
    rbx = t9;
    // 0x1810502a7: and ebx, r8d
    rbx = t10;
    // 0x1810502aa: shl rax, 0x1c
    rax = t11;
    // 0x1810502ae: or rdx, rax
    rdx = t12;
    // 0x1810502b1: mov r8, rdi
    r8 = v2818;
    // 0x1810502b4: shr r8, 0x38
    r8 = t13;
    // 0x1810502ba: mov eax, r8d
    rax = t14;
    // 0x1810502bd: adc al, 0
    rax = t15;
    // 0x1810502bf: movzx eax, al
    rax = t16;
    // 0x1810502c2: shl rax, 0x38
    rax = t17;
    // 0x1810502d0: and rdx, rcx
    rdx = t18;
    // 0x1810502d3: or rdx, rax
    rdx = t19;
```

## Cluster `605fac52bdb8f5ae` — size 507  (bdll)

Representative VA: `0x180390792`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_180390792.md)

- Halt: `wall_timeout_60s`
- Insns emulated: 3322
- Live reg stmts: 618
- Live mem stmts: 1069
- Rare mnemonics in body: `(none)`
- Member chains (507):
  - `0x180390792`
  - `0x1803908db`
  - `0x18039092d`
  - `0x180390b16`
  - `0x180390d35`
  - `0x180391151`
  - `0x1803913cf`
  - `0x18039151c`
  - `0x18039165e`
  - `0x180391797`
  - _(+497 more)_

### CSE common sub-expressions (first 20)

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2909 ^ v2907)
    t3 = (v2911 * v2907)
    t4 = (v2922 >> 0x3c)
    t5 = (v2931 >> 0x20)
    t6 = (v2933 >> (zext<64>(extract<7:0>(v2924)) & 0x3f))
    t7 = (v2940 ^ v2918)
    t8 = (v2947 * v2907)
    t9 = (v2960 ^ v2958)
   t10 = (v2962 * v2958)
   t11 = (v2973 >> 0x3c)
   t12 = (v2982 >> 0x20)
   t13 = (v2984 >> (zext<64>(extract<7:0>(v2975)) & 0x3f))
   t14 = (v2991 ^ v2969)
   t15 = (v2998 * v2958)
   t16 = (v3005 ^ v2954)
   t17 = (v3016 ^ v3009)
   t18 = (v3027 ^ v3025)
   t19 = (v3029 * v3025)
   t20 = (v3040 >> 0x3c)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x18006b4e9: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x180d9d952: mov rbp, rsp
    rbp = v2770;
    // 0x180d9d964: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;
    // 0x180d9d973: mov rsi, rdx
    rsi = v2796;
    // 0x180d9d9a1: mov r13, rcx
    r13 = v2855;
    // 0x180d9d9ba: mov r14, qword ptr [r12 + 8]
    r14 = v2059;
    // 0x180d9d9cc: setb bl
    rbx = t1;
    // 0x180d9d9dc: mov r8, r14
    r8 = v2889;
    // 0x180d9d9df: xor r8, rdi
    r8 = t2;
    // 0x180d9d9e2: imul r8, rdi
    r8 = t3;
    // 0x180d9d9e6: mov rcx, r8
    rcx = v2918;
    // 0x180d9d9e9: shr rcx, 0x3c
    rcx = t4;
    // 0x180d9d9ed: mov rax, r8
    rax = v2918;
    // 0x180d9d9f0: shr rax, 0x20
    rax = t5;
    // 0x180d9d9f4: shr rax, cl
    rax = t6;
    // 0x180d9d9f7: xor rax, r8
    rax = t7;
    // 0x180d9d9fa: imul rax, rdi
    rax = t8;
    // 0x180d9da08: mov r8, r14
    r8 = v2889;
    // 0x180d9da0b: xor r8, rdi
    r8 = t9;
    // 0x180d9da0e: imul r8, rdi
    r8 = t10;
    // 0x180d9da12: mov rcx, r8
    rcx = v2969;
    // 0x180d9da15: shr rcx, 0x3c
    rcx = t11;
    // 0x180d9da19: mov r9, r8
    r9 = v2969;
    // 0x180d9da1c: shr r9, 0x20
    r9 = t12;
    // 0x180d9da20: shr r9, cl
    r9 = t13;
    // 0x180d9da23: xor r9, r8
    r9 = t14;
    // 0x180d9da26: imul r9, rdi
    r9 = t15;
```

## Cluster `0c011ee2a111750f` — size 467  (bdll)

Representative VA: `0x180390274`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_180390274.md)

- Halt: `top_level_ret`
- Insns emulated: 2559
- Live reg stmts: 1318
- Live mem stmts: 1784
- Rare mnemonics in body: `(none)`
- Member chains (467):
  - `0x180390274`
  - `0x1803905ff`
  - `0x180390643`
  - `0x1803909bf`
  - `0x180391224`
  - `0x180391720`
  - `0x1803918ec`
  - `0x180391a42`
  - `0x180392461`
  - `0x1803928e9`
  - _(+457 more)_

### CSE common sub-expressions (first 20)

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3867 ^ v3865)
    t3 = (v3871 * v3865)
    t4 = (v3882 >> 0x3c)
    t5 = (v3891 >> 0x20)
    t6 = (v3893 >> (zext<64>(extract<7:0>(v3884)) & 0x3f))
    t7 = (v3900 ^ v3878)
    t8 = (v3916 ^ v3914)
    t9 = (v3918 * v3914)
   t10 = (v3929 >> 0x3c)
   t11 = (v3938 >> 0x20)
   t12 = (v3940 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
   t13 = (v3907 * v3865)
   t14 = (v3947 ^ v3925)
   t15 = (v3958 * v3914)
   t16 = (v3965 ^ v3954)
   t17 = (v3978 ^ v3976)
   t18 = (v3980 * v3976)
   t19 = (v3991 >> 0x3c)
   t20 = (v4000 >> 0x20)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x181724c19: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x180d278f9: mov rbp, rsp
    rbp = v2783;
    // 0x180d27903: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;
    // 0x180d2790b: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;
    // 0x180d27942: seta bl
    rbx = t1;
    // 0x180d2795a: mov r14, rdx
    r14 = v2868;
    // 0x180d2798d: mov rsi, rdx
    rsi = v2905;
    // 0x180d279a0: imul rdi, rcx
    rdi = v2925;
    // 0x180d279d9: mov rsi, rdx
    rsi = v2905;
    // 0x180d279ec: imul rdi, rcx
    rdi = v3015;
    // 0x180d27a07: mov rsi, rdx
    rsi = v2905;
    // 0x180d27a1a: imul rdi, rcx
    rdi = v3075;
    // 0x180d27a35: mov rsi, rdx
    rsi = v2905;
    // 0x180d27a48: imul rdi, rcx
    rdi = v3135;
    // 0x180d27a63: mov rsi, rdx
    rsi = v2905;
    // 0x180d27a76: imul rdi, rcx
    rdi = v3195;
    // 0x180d27a94: mov rsi, rdx
    rsi = v2905;
    // 0x180d27aa7: imul rdi, rcx
    rdi = v3255;
    // 0x180d27ac5: mov rsi, rdx
    rsi = v2905;
    // 0x180d27ad8: imul rdi, rcx
    rdi = v3315;
    // 0x180d27af6: mov rsi, rdx
    rsi = v2905;
    // 0x180d27b09: imul rdi, rcx
    rdi = v3375;
    // 0x180d27b37: imul rsi, rcx
    rsi = v3433;
    // 0x180d27b48: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;
    // 0x180d27b5a: mov rsi, rax
    rsi = v3472;
    // 0x180d27b5d: mov r13, rax
    r13 = v3472;
    // 0x180d27b60: xor rsi, rdx
    rsi = v3474;
```

## Cluster `0d29548dda8b0a7d` — size 236  (bdll)

Representative VA: `0x180390532`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_180390532.md)

- Halt: `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)`
- Insns emulated: 913
- Live reg stmts: 388
- Live mem stmts: 833
- Rare mnemonics in body: `(none)`
- Member chains (236):
  - `0x180390532`
  - `0x180390718`
  - `0x1803907cf`
  - `0x180390cbb`
  - `0x180390cf8`
  - `0x1803925b0`
  - `0x180392c60`
  - `0x1803936f1`
  - `0x180394f17`
  - `0x180394fef`
  - _(+226 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2824 - v2818)
    t2 = (v3308 - v2979)
    t3 = (v2822 - v3883)
    t4 = (v3885 - v3912)
    t5 = (v3927 + v3919)
    t6 = (v3912 + v3883)
    t7 = (v3941 + v3937)
    t8 = (v4828 ^ v4824)
    t9 = (v4830 * v4824)
   t10 = (v4841 >> 0x3c)
   t11 = (v4850 >> 0x20)
   t12 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t13 = (v4859 ^ v4837)
   t14 = (v4875 ^ v4873)
   t15 = (v4877 * v4873)
   t16 = (v4888 >> 0x3c)
   t17 = (v4897 >> 0x20)
   t18 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t19 = (v4866 * v4824)
   t20 = (v4906 ^ v4884)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x1801899f1: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x1801a9308: mov rbp, rsp
    rbp = v2770;
    // 0x1801a9312: mov rax, qword ptr [r12]
    rax = v2710;
    // 0x1801a931a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;
    // 0x1801a9326: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;
    // 0x1801a932e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;
    // 0x1801a933d: mov rdi, r14
    rdi = v2822;
    // 0x1801a9340: sub rdi, rdx
    rdi = t1;
    // 0x1801a9367: mov r8, rsi
    r8 = v2865;
    // 0x1801a936e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;
    // 0x1801a939f: or r10, r8
    r10 = v2918;
    // 0x1801a93a2: imul rdi, r10
    rdi = v2826;
    // 0x1801a93ad: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;
    // 0x1801a93b9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;
    // 0x1801a93c8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;
    // 0x1801a93d0: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;
    // 0x1801a93dc: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;
    // 0x1801a93fa: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;
    // 0x1801a9409: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;
    // 0x1801a9418: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;
    // 0x1801a9424: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;
    // 0x1801a9440: mov r8, r12
    r8 = v3072;
    // 0x1801a9453: mov r9, r8
    r9 = v3109;
    // 0x1801a945a: or r11, r9
    r11 = v3076;
    // 0x1801a945d: mov r9, r12
    r9 = v3072;
    // 0x1801a9489: or r9, rbx
    r9 = v3175;
    // 0x1801a948c: mov r11, r12
    r11 = v3072;
```

## Cluster `fcacd973392b111c` — size 217  (bdll)

Representative VA: `0x180390997`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_180390997.md)

- Halt: `wall_timeout_60s`
- Insns emulated: 8281
- Live reg stmts: 3483
- Live mem stmts: 2863
- Rare mnemonics in body: `(none)`
- Member chains (217):
  - `0x180390997`
  - `0x180390dcf`
  - `0x18039175a`
  - `0x180391855`
  - `0x180391faa`
  - `0x1803924e0`
  - `0x180392680`
  - `0x1803927ad`
  - `0x1803929c3`
  - `0x1803929eb`
  - _(+207 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2803 - v2872)
    t2 = (v2865 + v2874)
    t3 = (v2901 + v2893)
    t4 = (v2922 ^ v2055)
    t5 = (v3895 * v3590)
    t6 = (v3908 + v3462)
    t7 = (v3912 - v3920)
    t8 = (v3930 - v3888)
    t9 = (v3940 + v3932)
   t10 = (v3952 * v3590)
   t11 = (v3959 + v3920)
   t12 = (v3888 + v3987)
   t13 = (v3995 + v3983)
   t14 = (v3922 - v4024)
   t15 = (v4039 + v4031)
   t16 = (v4024 + v3987)
   t17 = (v4053 + v4049)
   t18 = -(v4095)
   t19 = (v4105 + v4095)
   t20 = (v4128 * v3618)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x1801ab0e0: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x18153a54e: mov rbp, rsp
    rbp = v2770;
    // 0x18153a55f: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;
    // 0x18153a56e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;
    // 0x18153a57a: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;
    // 0x18153a582: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;
    // 0x18153a5b7: sub rcx, rdx
    rcx = t1;
    // 0x18153a5be: add rax, rcx
    rax = t2;
    // 0x18153a5cb: add r8, rax
    r8 = t3;
    // 0x18153a610: mov r10, r13
    r10 = v2829;
    // 0x18153a613: xor r10, r12
    r10 = v2968;
    // 0x18153a61a: mov rdx, r10
    rdx = v2979;
    // 0x18153a62c: mov rax, r10
    rax = v2979;
    // 0x18153a651: mov rbx, r13
    rbx = v2829;
    // 0x18153a654: xor rbx, r11
    rbx = v3039;
    // 0x18153a65b: mov rdx, rbx
    rdx = v3050;
    // 0x18153a662: mov r14, rbx
    r14 = v3050;
    // 0x18153a670: xor rax, r10
    rax = v2979;
    // 0x18153a677: xor r14, rbx
    r14 = v3050;
    // 0x18153a67e: imul r8, qword ptr [rbp - 0x120]
    r8 = v2903;
    // 0x18153a68d: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2673;
    // 0x18153a694: xor rdi, qword ptr [rcx + 0xa0]
    rdi = t4;
    // 0x18153a6c9: mov r11, r13
    r11 = v2829;
    // 0x18153a6cc: xor r11, rdi
    r11 = v3176;
    // 0x18153a6d3: mov rdx, r11
    rdx = v3198;
    // 0x18153a6da: mov rbx, r11
    rbx = v3198;
    // 0x18153a6ef: xor rbx, r11
    rbx = v3198;
```

## Cluster `054e83d84d212275` — size 215  (bdll)

Representative VA: `0x18039095a`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_18039095a.md)

- Halt: `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)`
- Insns emulated: 1769
- Live reg stmts: 1094
- Live mem stmts: 1333
- Rare mnemonics in body: `(none)`
- Member chains (215):
  - `0x18039095a`
  - `0x180391887`
  - `0x180391f1a`
  - `0x180393bf4`
  - `0x1803946a7`
  - `0x180394c7a`
  - `0x180395b7d`
  - `0x18039636a`
  - `0x180396a37`
  - `0x18039767d`
  - _(+205 more)_

### CSE common sub-expressions (first 20)

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2941 ^ v2939)
    t3 = (v2943 * v2939)
    t4 = (v2954 >> 0x3c)
    t5 = (v2963 >> 0x20)
    t6 = (v2965 >> (zext<64>(extract<7:0>(v2956)) & 0x3f))
    t7 = (v2981 ^ v2979)
    t8 = (v2983 * v2979)
    t9 = (v2994 >> 0x3c)
   t10 = (v3003 >> 0x20)
   t11 = (v3005 >> (zext<64>(extract<7:0>(v2996)) & 0x3f))
   t12 = (v2972 ^ v2950)
   t13 = (v3019 * v2939)
   t14 = (v3012 ^ v2990)
   t15 = (v3030 * v2979)
   t16 = (v3037 ^ v3026)
   t17 = (v3048 + v3041)
   t18 = (v3060 ^ v3058)
   t19 = (v3062 * v3058)
   t20 = (v3073 >> 0x3c)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x18000a173: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x180919ec9: mov rbp, rsp
    rbp = v2770;
    // 0x180919ed0: mov r8, r12
    r8 = v2673;
    // 0x180919ed3: mov r11, qword ptr [r12 + 0xc8]
    r11 = v2051;
    // 0x180919edb: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;
    // 0x180919f19: seta bl
    rbx = t1;
    // 0x180919f4c: imul r14, rdx
    r14 = v2827;
    // 0x180919f60: mov rbx, rsi
    rbx = v2796;
    // 0x180919f7e: mov rsi, r11
    rsi = v2794;
    // 0x180919f81: xor rsi, rax
    rsi = t2;
    // 0x180919f84: imul rsi, rax
    rsi = t3;
    // 0x180919f88: mov rcx, rsi
    rcx = v2950;
    // 0x180919f8b: shr rcx, 0x3c
    rcx = t4;
    // 0x180919f8f: mov rdx, rsi
    rdx = v2950;
    // 0x180919f92: shr rdx, 0x20
    rdx = t5;
    // 0x180919f96: shr rdx, cl
    rdx = t6;
    // 0x180919fa3: mov r9, r11
    r9 = v2794;
    // 0x180919fa6: xor r9, rdi
    r9 = t7;
    // 0x180919fa9: imul r9, rdi
    r9 = t8;
    // 0x180919fad: mov rcx, r9
    rcx = v2990;
    // 0x180919fb0: shr rcx, 0x3c
    rcx = t9;
    // 0x180919fb4: mov r10, r9
    r10 = v2990;
    // 0x180919fb7: shr r10, 0x20
    r10 = t10;
    // 0x180919fbb: shr r10, cl
    r10 = t11;
    // 0x180919fbe: xor rdx, rsi
    rdx = t12;
    // 0x180919fc1: imul rdx, rax
    rdx = t13;
    // 0x180919fc5: xor r10, r9
    r10 = t14;
```

## Cluster `b5527f55bedd3f82` — size 197  (driver)

Representative VA: `0x14038d288`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14038d288.md)

- Halt: `step_limit`
- Insns emulated: 10000
- Live reg stmts: 511
- Live mem stmts: 855
- Rare mnemonics in body: `(none)`
- Member chains (197):
  - `0x14038d288`
  - `0x14038d616`
  - `0x14038d80a`
  - `0x14038dd37`
  - `0x14038de5e`
  - `0x14038e5a4`
  - `0x14038e869`
  - `0x14038eaaf`
  - `0x14038eaf5`
  - `0x14038f025`
  - _(+187 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v3668 ^ v3666)
    t2 = (v3672 * v3666)
    t3 = (v3683 >> 0x3c)
    t4 = (v3692 >> 0x20)
    t5 = (v3694 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
    t6 = (v3710 ^ v3708)
    t7 = (v3712 * v3708)
    t8 = (v3723 >> 0x3c)
    t9 = (v3732 >> 0x20)
   t10 = (v3734 >> (zext<64>(extract<7:0>(v3725)) & 0x3f))
   t11 = (v3701 ^ v3679)
   t12 = (v3748 * v3666)
   t13 = (v3741 ^ v3719)
   t14 = (v3759 * v3708)
   t15 = (v3772 ^ v3770)
   t16 = (v3774 * v3770)
   t17 = (v3785 >> 0x3c)
   t18 = (v3794 >> 0x20)
   t19 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
   t20 = (v3803 ^ v3781)
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x141390df0: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x141433ba7: mov rbp, rsp
    rbp = v2770;
    // 0x141433bb1: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;
    // 0x141433bb9: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;
    // 0x141433bd5: mov rcx, rdx
    rcx = v2805;
    // 0x141433bdb: mov rsi, rcx
    rsi = v2809;
    // 0x141433c15: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;
    // 0x141433c35: mov rsi, r9
    rsi = v2894;
    // 0x141433c38: or rsi, r10
    rsi = v2907;
    // 0x141433c3b: imul r8, rsi
    r8 = v2829;
    // 0x141433c59: mov r8, rdx
    r8 = v2956;
    // 0x141433c6c: imul r9, rsi
    r9 = v2976;
    // 0x141433c97: imul r8, rsi
    r8 = v3034;
    // 0x141433cda: add r8, rdx
    r8 = v3086;
    // 0x141433ced: mov r9, r8
    r9 = v3124;
    // 0x141433d34: sub rcx, rsi
    rcx = v3225;
    // 0x141433d47: add r9, rsi
    r9 = v3251;
    // 0x141433d4e: add r9, rdx
    r9 = v3259;
    // 0x141433d55: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;
    // 0x141433d5d: mov rsi, r8
    rsi = v3290;
    // 0x141433d6e: mov rax, rsi
    rax = v3294;
    // 0x141433d74: mov rcx, rax
    rcx = v3305;
    // 0x141433da5: add rax, rcx
    rax = v3310;
    // 0x141433db4: mov r8, rax
    r8 = v3376;
    // 0x141433dba: add r8, r8
    r8 = v3396;
    // 0x141433dbd: lea rcx, [rax + rsi]
    rcx = v3392;
    // 0x141433dc1: mov r9, rcx
    r9 = v3411;
```

## Cluster `1d38c3b2544f248e` — size 178  (adll)

Representative VA: `0x18221a125`  —  [chain MD](devirt_chains/adll/DEVIRT_CHAIN_18221a125.md)

- Halt: `step_limit`
- Insns emulated: 10000
- Live reg stmts: 6807
- Live mem stmts: 2865
- Rare mnemonics in body: `(none)`
- Member chains (178):
  - `0x18221a125`
  - `0x18221a355`
  - `0x18221a3f7`
  - `0x18221a439`
  - `0x18221a466`
  - `0x18221a4ff`
  - `0x18221a561`
  - `0x18221a5e1`
  - `0x18221a906`
  - `0x18221a9ec`
  - _(+168 more)_

### CSE common sub-expressions (first 20)

```
    t1 = concat(extract<63:8>(v2665), 0x0)
    t2 = (v3091 ^ v3089)
    t3 = (v3093 * v3089)
    t4 = (v3104 >> 0x3c)
    t5 = (v3113 >> 0x20)
    t6 = (v3115 >> (zext<64>(extract<7:0>(v3106)) & 0x3f))
    t7 = (v3122 ^ v3100)
    t8 = (v3138 ^ v3136)
    t9 = (v3140 * v3136)
   t10 = (v3151 >> 0x3c)
   t11 = (v3160 >> 0x20)
   t12 = (v3162 >> (zext<64>(extract<7:0>(v3153)) & 0x3f))
   t13 = (v3129 * v3089)
   t14 = (v3169 ^ v3147)
   t15 = (v3180 * v3136)
   t16 = (v3176 ^ v3187)
   t17 = (v3200 ^ v3198)
   t18 = (v3204 * v3198)
   t19 = (v3215 >> 0x3c)
   t20 = (v3224 >> 0x20)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18221a0f4: pop rax
    rax = v2497;
    // 0x18221a122: pop rbx
    rbx = v2056;
    // 0x18221a123: pop rax
    rax = v2598;
    // 0x18000b80a: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x1822a9342: mov rbp, rsp
    rbp = v2770;
    // 0x1822a934c: mov r9, qword ptr [r12 + 0x148]
    r9 = v2484;
    // 0x1822a9354: mov r11, qword ptr [r12 + 0x160]
    r11 = v2048;
    // 0x1822a935c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;
    // 0x1822a937e: seta bl
    rbx = t1;
    // 0x1822a93b8: mov rdi, rcx
    rdi = v2869;
    // 0x1822a93bb: mov rbx, r8
    rbx = v2800;
    // 0x1822a93ce: imul r8, rax
    r8 = v2891;
    // 0x1822a9407: mov rdi, rcx
    rdi = v2869;
    // 0x1822a941a: imul r8, rax
    r8 = v2981;
    // 0x1822a944c: imul rdi, rax
    rdi = v3050;
    // 0x1822a9467: mov rdi, r11
    rdi = v2794;
    // 0x1822a946a: xor rdi, rax
    rdi = t2;
    // 0x1822a946d: imul rdi, rax
    rdi = t3;
    // 0x1822a9471: mov rcx, rdi
    rcx = v3100;
    // 0x1822a9474: shr rcx, 0x3c
    rcx = t4;
    // 0x1822a9478: mov r8, rdi
    r8 = v3100;
    // 0x1822a947b: shr r8, 0x20
    r8 = t5;
    // 0x1822a947f: shr r8, cl
    r8 = t6;
    // 0x1822a9482: xor r8, rdi
    r8 = t7;
    // 0x1822a948f: mov r10, r11
    r10 = v2794;
    // 0x1822a9492: xor r10, r9
    r10 = t8;
    // 0x1822a9495: imul r10, r9
    r10 = t9;
    // 0x1822a9499: mov rcx, r10
    rcx = v3147;
    // 0x1822a949c: shr rcx, 0x3c
    rcx = t10;
    // 0x1822a94a0: mov rdi, r10
    rdi = v3147;
```

## Cluster `481b5198692912d8` — size 134  (driver)

Representative VA: `0x14038e4a4`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14038e4a4.md)

- Halt: `cpu_fault=1 (disasm='div r8' va=0x140097e22)`
- Insns emulated: 1623
- Live reg stmts: 790
- Live mem stmts: 953
- Rare mnemonics in body: `(none)`
- Member chains (134):
  - `0x14038e4a4`
  - `0x14038e82d`
  - `0x140391d8d`
  - `0x1403997ac`
  - `0x14039ec15`
  - `0x1403a05b9`
  - `0x1403a066d`
  - `0x1403a0e02`
  - `0x1403a1eb8`
  - `0x1403a5722`
  - _(+124 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v4123 ^ v4121)
    t2 = (v4125 * v4121)
    t3 = (v4136 >> 0x3c)
    t4 = (v4145 >> 0x20)
    t5 = (v4147 >> (zext<64>(extract<7:0>(v4138)) & 0x3f))
    t6 = (v4154 ^ v4132)
    t7 = (v4170 ^ v4168)
    t8 = (v4172 * v4168)
    t9 = (v4183 >> 0x3c)
   t10 = (v4192 >> 0x20)
   t11 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t12 = (v4161 * v4121)
   t13 = (v4201 ^ v4179)
   t14 = (v4212 * v4168)
   t15 = (v4219 ^ v4208)
   t16 = (v4232 ^ v4230)
   t17 = (v4234 * v4230)
   t18 = (v4245 >> 0x3c)
   t19 = (v4254 >> 0x20)
   t20 = (v4256 >> (zext<64>(extract<7:0>(v4247)) & 0x3f))
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x1416eefe3: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x140c9687d: mov rbp, rsp
    rbp = v2770;
    // 0x140c96887: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;
    // 0x140c96898: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;
    // 0x140c968e3: mov rsi, rax
    rsi = v2870;
    // 0x140c968fa: add rdx, rcx
    rdx = v2851;
    // 0x140c96945: mov r10, r13
    r10 = v2794;
    // 0x140c96948: xor r10, r9
    r10 = v2971;
    // 0x140c9694f: mov rcx, r10
    rcx = v2982;
    // 0x140c96956: mov r8, r10
    r8 = v2982;
    // 0x140c9696d: mov r11, r13
    r11 = v2794;
    // 0x140c96970: xor r11, r10
    r11 = v3018;
    // 0x140c96977: mov rcx, r11
    rcx = v3029;
    // 0x140c9697e: mov rbx, r11
    rbx = v3029;
    // 0x140c969a0: mov r10, r13
    r10 = v2794;
    // 0x140c969aa: xor r10, r9
    r10 = v3080;
    // 0x140c969b1: mov rcx, r10
    rcx = v3102;
    // 0x140c969b8: mov r11, r10
    r11 = v3102;
    // 0x140c969d6: mov r14, rbx
    r14 = v3069;
    // 0x140c969f0: mov r8, rsi
    r8 = v2934;
    // 0x140c969f8: or r9, rcx
    r9 = v3133;
    // 0x140c96a08: xor r13, r9
    r13 = v3206;
    // 0x140c96a0f: mov rcx, r13
    rcx = v3215;
    // 0x140c96a16: mov r11, r13
    r11 = v3215;
    // 0x140c96a3e: mov rcx, qword ptr [r12]
    rcx = v2710;
    // 0x140c96a49: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;
    // 0x140c96a55: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;
```

## Cluster `d4732a74a586eecc` — size 122  (bdll)

Representative VA: `0x1803909fc`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_1803909fc.md)

- Halt: `top_level_ret`
- Insns emulated: 5504
- Live reg stmts: 3684
- Live mem stmts: 2950
- Rare mnemonics in body: `(none)`
- Member chains (122):
  - `0x1803909fc`
  - `0x180390ad9`
  - `0x180390e53`
  - `0x18039110f`
  - `0x18039161c`
  - `0x180391933`
  - `0x1803919cb`
  - `0x1803925ed`
  - `0x180392a28`
  - `0x180392af7`
  - _(+112 more)_

### CSE common sub-expressions (first 20)

```
    t1 = concat(extract<63:8>(v2053), 0x1)
    t2 = zext<?>(v4095)
    t3 = zext<?>(v4103)
    t4 = zext<?>(v4127)
    t5 = (v4144 >> 0x17)
    t6 = zext<?>(v4186)
    t7 = zext<?>(v4189)
    t8 = concat(0x0, (((~(v4206) & ~(v4210)) == 1) ? 0x1 : 0x0))
    t9 = concat(0x0, (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v4231)
   t11 = zext<?>(v4242)
   t12 = zext<?>(v4250)
   t13 = zext<?>(v4259)
   t14 = zext<?>(v4268)
   t15 = (v4260 << 0x17)
   t16 = (v4310 >> 0x2e)
   t17 = zext<?>(v4321)
   t18 = concat(0x0, (((~(v4338) & ~(v4342)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4361)
   t20 = concat(0x0, ((v4382 == 1) ? 0x1 : 0x0))
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x180fcc218: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x180b19ef3: mov rbp, rsp
    rbp = v2783;
    // 0x180b19efd: mov rax, qword ptr [r12]
    rax = v2710;
    // 0x180b19f08: mov rax, qword ptr [r12 + 8]
    rax = v2059;
    // 0x180b19f14: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;
    // 0x180b19f20: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;
    // 0x180b19f28: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;
    // 0x180b19f6b: mov rcx, rdx
    rcx = v2892;
    // 0x180b19f6e: mov r9, rdx
    r9 = v2892;
    // 0x180b19f85: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;
    // 0x180b19f91: imul rdx, rsi
    rdx = v2925;
    // 0x180b19fa2: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;
    // 0x180b19fb7: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;
    // 0x180b19fc6: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;
    // 0x180b19fd5: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;
    // 0x180b19fe1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;
    // 0x180b19ff0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;
    // 0x180b1a014: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;
    // 0x180b1a041: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;
    // 0x180b1a072: mov r11, r8
    r11 = v2846;
    // 0x180b1a079: mov rcx, r9
    rcx = v2902;
    // 0x180b1a08c: imul rdx, rsi
    rdx = v3184;
    // 0x180b1a0ae: mov rsi, r8
    rsi = v3214;
    // 0x180b1a0b1: xor rsi, rax
    rsi = v3216;
    // 0x180b1a0b8: mov rcx, rsi
    rcx = v3227;
    // 0x180b1a0bf: mov rdx, rsi
    rdx = v3227;
    // 0x180b1a0d3: mov r10, r8
    r10 = v3214;
```

## Cluster `57a917687693f75f` — size 104  (driver)

Representative VA: `0x14038e089`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14038e089.md)

- Halt: `cpu_fault=3 (disasm='xgetbv' va=0x140272053)`
- Insns emulated: 2718
- Live reg stmts: 1521
- Live mem stmts: 1482
- Rare mnemonics in body: `cpuid`
- Member chains (104):
  - `0x14038e089`
  - `0x14038fdf1`
  - `0x140390195`
  - `0x140390de0`
  - `0x140392b74`
  - `0x140394f40`
  - `0x140396bef`
  - `0x14039768c`
  - `0x140399e61`
  - `0x14039bdfd`
  - _(+94 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2913 * v2805)
    t2 = (v2931 - v2919)
    t3 = (v2923 + v2933)
    t4 = (v3665 + v3526)
    t5 = (v3756 & v3732)
    t6 = zext<?>(v3765)
    t7 = zext<?>(v3768)
    t8 = zext<?>(v3777)
    t9 = (v3786 * v2805)
   t10 = (v3800 >> 0x23)
   t11 = (v3792 - v3665)
   t12 = (v3831 & v3732)
   t13 = zext<?>(v3848)
   t14 = zext<?>(v3865)
   t15 = (v3816 + v3882)
   t16 = (v3884 & v3732)
   t17 = zext<?>(v3909)
   t18 = zext<?>(v3918)
   t19 = zext<?>(v3926)
   t20 = (v3526 >> 0x23)
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x140236fc9: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x141813f99: mov rbp, rsp
    rbp = v2770;
    // 0x141813fa3: mov rax, qword ptr [r12]
    rax = v2710;
    // 0x141813fae: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;
    // 0x141813fba: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;
    // 0x141813fc6: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;
    // 0x141813fcf: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;
    // 0x14181401f: imul r9, rdx
    r9 = t1;
    // 0x141814037: mov rax, r9
    rax = v2915;
    // 0x14181403a: sub rax, r10
    rax = t2;
    // 0x14181403d: add rcx, rax
    rcx = t3;
    // 0x141814040: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;
    // 0x141814053: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;
    // 0x141814062: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;
    // 0x14181408f: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;
    // 0x14181409e: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;
    // 0x1418140c1: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;
    // 0x1418140ec: mov rdi, r11
    rdi = v3072;
    // 0x1418140ef: xor rdi, rsi
    rdi = v3083;
    // 0x1418140f6: mov rcx, rdi
    rcx = v3094;
    // 0x1418140fd: mov r8, rdi
    r8 = v3094;
    // 0x14181411f: mov rdi, r8
    rdi = v3151;
    // 0x14181412c: mov rsi, r11
    rsi = v3072;
    // 0x14181412f: xor rsi, rax
    rsi = v3157;
    // 0x141814136: mov rcx, rsi
    rcx = v3168;
    // 0x14181413d: mov r8, rsi
    r8 = v3168;
    // 0x141814155: mov rax, rcx
    rax = v3208;
```

## Cluster `68b68d788cee783b` — size 87  (driver)

Representative VA: `0x14038dc32`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14038dc32.md)

- Halt: `wall_timeout_60s`
- Insns emulated: 7422
- Live reg stmts: 3054
- Live mem stmts: 2282
- Rare mnemonics in body: `(none)`
- Member chains (87):
  - `0x14038dc32`
  - `0x14038de22`
  - `0x14038e1e4`
  - `0x14038e5cc`
  - `0x14038f332`
  - `0x14038f7ac`
  - `0x14038f8fc`
  - `0x14038ff04`
  - `0x140390076`
  - `0x140390641`
  - _(+77 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v3216 ^ v3214)
    t2 = (v3220 * v3214)
    t3 = (v3231 >> 0x3c)
    t4 = (v3240 >> 0x20)
    t5 = (v3242 >> (zext<64>(extract<7:0>(v3233)) & 0x3f))
    t6 = (v3249 ^ v3227)
    t7 = (v3264 * v3214)
    t8 = (v3277 ^ v3275)
    t9 = (v3279 * v3275)
   t10 = (v3290 >> 0x3c)
   t11 = (v3299 >> 0x20)
   t12 = (v3301 >> (zext<64>(extract<7:0>(v3292)) & 0x3f))
   t13 = (v3308 ^ v3286)
   t14 = (v3315 * v3275)
   t15 = (v3271 ^ v3322)
   t16 = (v3333 ^ v3326)
   t17 = (v3344 ^ v3342)
   t18 = (v3346 * v3342)
   t19 = (v3357 >> 0x3c)
   t20 = (v3377 >> 0x20)
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x1429f0b1c: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x14018eb81: mov rbp, rsp
    rbp = v2770;
    // 0x14018eb8b: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;
    // 0x14018eb93: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;
    // 0x14018eba2: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;
    // 0x14018ebcd: mov rdx, rcx
    rdx = v2840;
    // 0x14018ebe8: mov rcx, r11
    rcx = v2792;
    // 0x14018ebfe: imul rax, rdx
    rax = v2886;
    // 0x14018ec2d: mov rsi, rdx
    rsi = v2945;
    // 0x14018ec3d: mov rcx, rdi
    rcx = v2794;
    // 0x14018ec5a: imul r8, rsi
    r8 = v2986;
    // 0x14018ec5e: mov r14, rsi
    r14 = v2947;
    // 0x14018ecdf: imul r8, r14
    r8 = v3141;
    // 0x14018ecf0: mov r14, r10
    r14 = v2807;
    // 0x14018ed1a: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;
    // 0x14018ed2c: mov r15, rcx
    r15 = v3212;
    // 0x14018ed2f: mov r13, rcx
    r13 = v3212;
    // 0x14018ed32: xor r15, r8
    r15 = t1;
    // 0x14018ed35: imul r15, r8
    r15 = t2;
    // 0x14018ed39: mov rcx, r15
    rcx = v3227;
    // 0x14018ed3c: shr rcx, 0x3c
    rcx = t3;
    // 0x14018ed40: mov r10, r15
    r10 = v3227;
    // 0x14018ed43: shr r10, 0x20
    r10 = t4;
    // 0x14018ed47: shr r10, cl
    r10 = t5;
    // 0x14018ed4a: add rdx, rbx
    rdx = v3200;
    // 0x14018ed4d: xor r10, r15
    r10 = t6;
    // 0x14018ed50: imul r10, r8
    r10 = t7;
```

## Cluster `ff1675f52f97eeb8` — size 85  (driver)

Representative VA: `0x14038d918`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14038d918.md)

- Halt: `top_level_ret`
- Insns emulated: 6005
- Live reg stmts: 3157
- Live mem stmts: 3213
- Rare mnemonics in body: `(none)`
- Member chains (85):
  - `0x14038d918`
  - `0x14038dfca`
  - `0x14038e0ca`
  - `0x14038e299`
  - `0x14038e704`
  - `0x14038eb94`
  - `0x14038f45e`
  - `0x14038f50e`
  - `0x1403907e8`
  - `0x140390d63`
  - _(+75 more)_

### CSE common sub-expressions (first 20)

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v4221 * v4206)
    t4 = (v4229 ^ v4227)
    t5 = (v4233 * v4227)
    t6 = (v4244 >> 0x3c)
    t7 = (v4253 >> 0x20)
    t8 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
    t9 = (v4271 ^ v4269)
   t10 = (v4275 * v4269)
   t11 = (v4286 >> 0x3c)
   t12 = (v4295 >> 0x20)
   t13 = (v4297 >> (zext<64>(extract<7:0>(v4288)) & 0x3f))
   t14 = (v4262 ^ v4240)
   t15 = (v4311 * v4227)
   t16 = (v4304 ^ v4282)
   t17 = (v4322 * v4269)
   t18 = (v4329 ^ v4318)
   t19 = (v4340 ^ v4333)
   t20 = (v4351 ^ v4349)
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x14238f4d5: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x142616a40: mov rbp, rsp
    rbp = v2783;
    // 0x142616a4a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;
    // 0x142616a52: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;
    // 0x142616a5a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;
    // 0x142616a62: mov rdi, r12
    rdi = v2673;
    // 0x142616a79: mov r8, rcx
    r8 = v2822;
    // 0x142616a7f: mov rax, r8
    rax = v2826;
    // 0x142616ad4: setb bl
    rbx = t1;
    // 0x142616ada: or bl, sil
    rbx = t2;
    // 0x142616ae1: imul r9, r10
    r9 = v2846;
    // 0x142616b0c: imul r9, r10
    r9 = v2979;
    // 0x142616b13: mov rbx, r11
    rbx = v2807;
    // 0x142616b3b: mov r9, rcx
    r9 = v2822;
    // 0x142616b7d: imul rdx, r10
    rdx = v3071;
    // 0x142616b8b: mov rdx, r14
    rdx = v2805;
    // 0x142616bbe: imul r8, rax
    r8 = v3184;
    // 0x142616bd2: imul r13, rsi
    r13 = v3223;
    // 0x142616c13: mov rbx, rdx
    rbx = v3289;
    // 0x142616c16: imul r8, rsi
    r8 = v3271;
    // 0x142616c28: mov r11, rcx
    r11 = v3303;
    // 0x142616c2b: mov r14, rcx
    r14 = v3303;
    // 0x142616c35: mov rcx, r11
    rcx = v3318;
    // 0x142616c3c: mov rdx, r11
    rdx = v3318;
    // 0x142616c43: shr rdx, cl
    rdx = v3333;
    // 0x142616c61: mov r10, r14
    r10 = v3309;
    // 0x142616c6b: mov rcx, r10
    rcx = v3388;
```

## Cluster `41ee3b28d8f3cbac` — size 84  (adll)

Representative VA: `0x18221a313`  —  [chain MD](devirt_chains/adll/DEVIRT_CHAIN_18221a313.md)

- Halt: `cpu_fault=1 (disasm='div r8' va=0x18005c69d)`
- Insns emulated: 1046
- Live reg stmts: 377
- Live mem stmts: 932
- Rare mnemonics in body: `(none)`
- Member chains (84):
  - `0x18221a313`
  - `0x18221a392`
  - `0x18221a4bd`
  - `0x18221a876`
  - `0x18221a8b3`
  - `0x18221a97a`
  - `0x18221acf0`
  - `0x18221aff9`
  - `0x18221b2ae`
  - `0x18221b318`
  - _(+74 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2911 - v2848)
    t2 = (v3487 - v2805)
    t3 = (v2909 - v2846)
    t4 = (v4118 - v4084)
    t5 = (v4163 + v4155)
    t6 = (v4084 + v2846)
    t7 = (v6191 - v6189)
    t8 = (v6193 - v6182)
    t9 = (v6209 + v6201)
   t10 = concat(extract<63:8>(v6201), 0x1)
   t11 = concat(extract<63:8>(v6201), 0x51)
   t12 = (v6286 + v6280)
   t13 = (v6315 - v6313)
   t14 = concat(extract<63:8>(v6294), 0x1)
   t15 = (v6444 - v6442)
   t16 = (v6532 - v6189)
   t17 = (v6534 - v6525)
   t18 = (v6552 + v6550)
   t19 = (v6562 + v6576)
   t20 = -(v6716)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18221a0f4: pop rax
    rax = v2497;
    // 0x18221a122: pop rbx
    rbx = v2056;
    // 0x18221a123: pop rax
    rax = v2598;
    // 0x18226ebb8: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x1822c0f9c: mov rbp, rsp
    rbp = v2770;
    // 0x1822c0fa6: mov rax, qword ptr [r12]
    rax = v2710;
    // 0x1822c0fae: mov r13, qword ptr [r12 + 8]
    r13 = v2056;
    // 0x1822c0fbc: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;
    // 0x1822c0fc8: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;
    // 0x1822c0fd4: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;
    // 0x1822c0fd9: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;
    // 0x1822c0fe2: mov rdx, r12
    rdx = v2673;
    // 0x1822c0fec: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;
    // 0x1822c101f: mov rax, rsi
    rax = v2909;
    // 0x1822c1022: sub rax, r9
    rax = t1;
    // 0x1822c1029: mov r8, rdi
    r8 = v2907;
    // 0x1822c102c: mov rdi, qword ptr [rdx + 0x68]
    rdi = v2050;
    // 0x1822c1037: mov rdi, qword ptr [rdx + 0xd8]
    rdi = v2059;
    // 0x1822c1045: mov rdi, qword ptr [rdx + 0x118]
    rdi = v2058;
    // 0x1822c1053: mov rdi, qword ptr [rdx + 0x130]
    rdi = v2057;
    // 0x1822c1061: mov rdi, qword ptr [rdx + 0x148]
    rdi = v2484;
    // 0x1822c106f: mov rdi, qword ptr [rdx + 0x160]
    rdi = v2048;
    // 0x1822c107d: mov rdi, qword ptr [rdx + 0x168]
    rdi = v2051;
    // 0x1822c108b: mov rdi, qword ptr [rdx + 0x188]
    rdi = v2598;
    // 0x1822c1096: mov r11, qword ptr [rdx + 0x190]
    r11 = v2652;
    // 0x1822c10ad: mov rdi, r9
    rdi = v3033;
    // 0x1822c10be: mov r10, rdi
    r10 = v3072;
    // 0x1822c10c5: or rdx, r10
    rdx = v3039;
    // 0x1822c10c8: mov r10, r9
    r10 = v3033;
    // 0x1822c10f3: or rdi, r14
    rdi = v3138;
```

## Cluster `23db8f44198225ce` — size 66  (driver)

Representative VA: `0x14038d741`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14038d741.md)

- Halt: `cpu_fault=3 (disasm='xgetbv' va=0x140272053)`
- Insns emulated: 1090
- Live reg stmts: 520
- Live mem stmts: 993
- Rare mnemonics in body: `cpuid`
- Member chains (66):
  - `0x14038d741`
  - `0x14038f0a7`
  - `0x1403991aa`
  - `0x14039b4a9`
  - `0x1403a588d`
  - `0x1403abec5`
  - `0x1403abf06`
  - `0x1403add3e`
  - `0x1403aecf8`
  - `0x1403b0e37`
  - _(+56 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v4179 ^ v4177)
    t2 = (v4183 * v4177)
    t3 = (v4194 >> 0x3c)
    t4 = (v4203 >> 0x20)
    t5 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
    t6 = (v4212 ^ v4190)
    t7 = (v4228 ^ v4226)
    t8 = (v4230 * v4226)
    t9 = (v4241 >> 0x3c)
   t10 = (v4250 >> 0x20)
   t11 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t12 = (v4219 * v4177)
   t13 = (v4259 ^ v4237)
   t14 = (v4270 * v4226)
   t15 = (v4277 ^ v4266)
   t16 = (v4290 ^ v4288)
   t17 = (v4292 * v4288)
   t18 = (v4303 >> 0x3c)
   t19 = (v4312 >> 0x20)
   t20 = (v4314 >> (zext<64>(extract<7:0>(v4305)) & 0x3f))
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x141e7b05e: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x142a20675: mov rbp, rsp
    rbp = v2783;
    // 0x142a20686: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;
    // 0x142a2068e: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;
    // 0x142a206d3: imul rax, rsi
    rax = v2867;
    // 0x142a20700: mov r13, r8
    r13 = v2921;
    // 0x142a2071b: mov rdi, r8
    rdi = v2927;
    // 0x142a20725: mov r15, r8
    r15 = v2927;
    // 0x142a20728: mov r14, r8
    r14 = v2927;
    // 0x142a20765: mov rcx, r13
    rcx = v2923;
    // 0x142a20796: sub r8, rdx
    r8 = v3094;
    // 0x142a20799: add rbx, rdx
    rbx = v3110;
    // 0x142a207a4: add rbx, r8
    rbx = v3126;
    // 0x142a207d5: imul r8, rsi
    r8 = v3196;
    // 0x142a207e9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2673;
    // 0x142a207f0: mov r10, qword ptr [rsi + 0xc0]
    r10 = v2390;
    // 0x142a20828: add rdx, r9
    rdx = v3284;
    // 0x142a2085a: mov rdx, r12
    rdx = v3076;
    // 0x142a20863: imul rdx, rax
    rdx = v3380;
    // 0x142a2088a: mov rdx, r12
    rdx = v3076;
    // 0x142a20890: imul rdx, rax
    rdx = v3459;
    // 0x142a208b1: mov rcx, r12
    rcx = v3076;
    // 0x142a208b7: imul rcx, rax
    rcx = v3525;
    // 0x142a208db: mov r8, r12
    r8 = v3076;
    // 0x142a208e1: imul r8, rax
    r8 = v3602;
    // 0x142a20916: mov r10, r12
    r10 = v3076;
    // 0x142a2091c: imul r10, rax
    r10 = v3699;
```

## Cluster `dbf8df4cd10f5dd1` — size 56  (driver)

Representative VA: `0x140393403`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_140393403.md)

- Halt: `cpu_fault=1 (disasm='div r8' va=0x140097e22)`
- Insns emulated: 1275
- Live reg stmts: 739
- Live mem stmts: 971
- Rare mnemonics in body: `(none)`
- Member chains (56):
  - `0x140393403`
  - `0x14039486e`
  - `0x1403987f1`
  - `0x1403a5cd9`
  - `0x1403ab448`
  - `0x1403adef3`
  - `0x1403b253b`
  - `0x1403b89eb`
  - `0x1403c0655`
  - `0x1403c4a5a`
  - _(+46 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2899 - v2835)
    t2 = (v2911 + v2901)
    t3 = (v2959 - v2841)
    t4 = (v2975 + v2967)
    t5 = (v3057 - v2835)
    t6 = (v3067 - v2841)
    t7 = (v3069 - v3032)
    t8 = (v3085 + v3077)
    t9 = (v2841 + v2835)
   t10 = (v3095 + v3032)
   t11 = (v3304 * v3185)
   t12 = (v3310 & v3306)
   t13 = (v3319 & v3321)
   t14 = (v3337 >> 0x21)
   t15 = zext<?>(v3354)
   t16 = (v3355 << 0x21)
   t17 = (v3363 | v3323)
   t18 = (v3377 - v3370)
   t19 = (v3408 + v2901)
   t20 = (v3444 - v3454)
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x14008b3f0: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x140fe5e78: mov rbp, rsp
    rbp = v2800;
    // 0x140fe5e82: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;
    // 0x140fe5e91: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;
    // 0x140fe5e99: mov r14, qword ptr [r12 + 0x1a9]
    r14 = v2761;
    // 0x140fe5edb: mov r13, rsi
    r13 = v2895;
    // 0x140fe5ede: mov rsi, rcx
    rsi = v2822;
    // 0x140fe5ee1: sub rsi, r11
    rsi = t1;
    // 0x140fe5eff: mov rdx, r9
    rdx = v2931;
    // 0x140fe5f12: add rax, rsi
    rax = t2;
    // 0x140fe5f15: sub rax, rdi
    rax = t3;
    // 0x140fe5f22: add r8, rax
    r8 = t4;
    // 0x140fe5f25: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;
    // 0x140fe5f2f: mov rbx, rcx
    rbx = v2985;
    // 0x140fe5f44: add r8, r10
    r8 = v2977;
    // 0x140fe5f47: imul r8, r13
    r8 = v3024;
    // 0x140fe5f5d: mov r14, rcx
    r14 = v3053;
    // 0x140fe5f67: sub rdx, r11
    rdx = t5;
    // 0x140fe5f6a: mov rax, rdx
    rax = v3059;
    // 0x140fe5f6d: sub rax, rdi
    rax = t6;
    // 0x140fe5f70: sub rax, r8
    rax = t7;
    // 0x140fe5f7d: add r10, rax
    r10 = t8;
    // 0x140fe5f80: add rdi, r11
    rdi = t9;
    // 0x140fe5f8a: add rdi, r8
    rdi = t10;
    // 0x140fe5f91: add rdi, r10
    rdi = v3114;
    // 0x140fe5fab: add rax, qword ptr [r12 + 0x150]
    rax = v2403;
    // 0x140fe5fba: mov rax, qword ptr [r12]
    rax = v2710;
```

## Cluster `df354d3964fadc23` — size 56  (bdll)

Representative VA: `0x180391e59`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_180391e59.md)

- Halt: `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)`
- Insns emulated: 1423
- Live reg stmts: 815
- Live mem stmts: 920
- Rare mnemonics in body: `(none)`
- Member chains (56):
  - `0x180391e59`
  - `0x180393219`
  - `0x18039de78`
  - `0x1803a38fd`
  - `0x1803a5464`
  - `0x1803a65f4`
  - `0x1803a6d3f`
  - `0x1803b025d`
  - `0x1803b1917`
  - `0x1803b253b`
  - _(+46 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v3166 * v3021)
    t2 = zext<?>(v3172)
    t3 = zext<?>(v3175)
    t4 = zext<?>(v3183)
    t5 = zext<?>(v3186)
    t6 = (v3225 >> 0x1e)
    t7 = zext<?>(v3234)
    t8 = zext<?>(v3237)
    t9 = concat(0x0, (((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3262)
   t11 = (v3265 << 0x1e)
   t12 = (v3187 | v3275)
   t13 = zext<?>(v3289)
   t14 = (v3306 >> 0x3c)
   t15 = concat(0x0, extract<7:0>(v3308))
   t16 = concat(0x0, (((~(v3325) & ~(v3329)) == 1) ? 0x1 : 0x0))
   t17 = concat(extract<63:8>(v3263), ((v3338 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0) & ((v3338 == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, (((((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0) & ((v3338 == 1) ? 0x1 : 0x0)) | (((~(v3325) & ~(v3329)) == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, ((((((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0) & ((v3338 == 1) ? 0x1 : 0x0)) | (((~(v3325) & ~(v3329)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3308)))
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x1801bc111: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x180ba8f39: mov rbp, rsp
    rbp = v2770;
    // 0x180ba8f43: mov rax, qword ptr [r12]
    rax = v2710;
    // 0x180ba8f4e: mov rax, qword ptr [r12 + 8]
    rax = v2059;
    // 0x180ba8f5a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;
    // 0x180ba8f63: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;
    // 0x180ba8f6f: mov rdi, r12
    rdi = v2673;
    // 0x180ba8f72: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;
    // 0x180ba8f9e: mov r9, rsi
    r9 = v2885;
    // 0x180ba8fd6: mov rdx, rsi
    rdx = v2950;
    // 0x180ba8fd9: mov r12, rsi
    r12 = v2950;
    // 0x180ba8fec: mov rdx, rdi
    rdx = v2844;
    // 0x180ba8ff6: mov rdi, qword ptr [rdi + 0x50]
    rdi = v2234;
    // 0x180ba9004: imul rsi, rdi
    rsi = v2966;
    // 0x180ba900b: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;
    // 0x180ba9016: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;
    // 0x180ba9024: mov rax, qword ptr [rdx + 0xb8]
    rax = v2054;
    // 0x180ba9032: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;
    // 0x180ba9040: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;
    // 0x180ba904e: mov rax, qword ptr [rdx + 0x120]
    rax = v2058;
    // 0x180ba905c: mov rax, qword ptr [rdx + 0x170]
    rax = v2411;
    // 0x180ba90b5: imul r9, rcx
    r9 = t1;
    // 0x180ba90b9: mov r15d, r9d
    r15 = t2;
    // 0x180ba90bc: and r15d, 0x3ffffffc
    r15 = t3;
    // 0x180ba90c3: lea ecx, [rax + r9]
    rcx = t4;
    // 0x180ba90c7: and ecx, ebx
    rcx = t5;
    // 0x180ba90c9: mov r8, rax
    r8 = v3153;
```

## Cluster `dd572fd6453180e3` — size 45  (driver)

Representative VA: `0x14039180a`  —  [chain MD](devirt_chains/driver/DEVIRT_CHAIN_14039180a.md)

- Halt: `top_level_ret`
- Insns emulated: 1447
- Live reg stmts: 801
- Live mem stmts: 1121
- Rare mnemonics in body: `(none)`
- Member chains (45):
  - `0x14039180a`
  - `0x140392c92`
  - `0x140399baf`
  - `0x1403aafce`
  - `0x1403acdcd`
  - `0x1403ace0e`
  - `0x1403b009f`
  - `0x1403b404f`
  - `0x1403b9e6b`
  - `0x1403c2b1a`
  - _(+35 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v3983 ^ v3981)
    t2 = (v3985 * v3981)
    t3 = (v3996 >> 0x3c)
    t4 = (v4005 >> 0x20)
    t5 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
    t6 = (v4014 ^ v3992)
    t7 = (v4030 ^ v4028)
    t8 = (v4032 * v4028)
    t9 = (v4043 >> 0x3c)
   t10 = (v4052 >> 0x20)
   t11 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t12 = (v4021 * v3981)
   t13 = (v4061 ^ v4039)
   t14 = (v4072 * v4028)
   t15 = (v4079 ^ v4068)
   t16 = (v4092 ^ v4090)
   t17 = (v4096 * v4090)
   t18 = (v4107 >> 0x3c)
   t19 = (v4116 >> 0x20)
   t20 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
```

### Live pseudocode (first 60 statements)

```c
    // 0x14038d0c9: pop rax
    rax = v2281;
    // 0x14038d18b: pop rbx
    rbx = v2056;
    // 0x14038d18c: pop rax
    rax = v2328;
    // 0x142b77fb8: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x1420d2956: mov rbp, rsp
    rbp = v2783;
    // 0x1420d2960: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;
    // 0x1420d2968: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;
    // 0x1420d29c3: imul rcx, rdx
    rcx = v2904;
    // 0x1420d29d9: mov rdi, rdx
    rdi = v2933;
    // 0x1420d29e0: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;
    // 0x1420d2a08: imul rdx, rdi
    rdx = v2977;
    // 0x1420d2a22: mov rcx, r15
    rcx = v2948;
    // 0x1420d2a36: mov r14, r8
    r14 = v3060;
    // 0x1420d2a48: add r14, rax
    r14 = v3073;
    // 0x1420d2a52: mov rsi, rdi
    rsi = v3096;
    // 0x1420d2a59: add rsi, r14
    rsi = v3088;
    // 0x1420d2a60: mov r12, r14
    r12 = v3088;
    // 0x1420d2aa0: mov rbx, rsi
    rbx = v3109;
    // 0x1420d2afa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2948;
    // 0x1420d2b2d: mov rax, rdx
    rax = v3139;
    // 0x1420d2b84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;
    // 0x1420d2b88: mov rcx, qword ptr [rsi]
    rcx = v2710;
    // 0x1420d2bb7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2807;
    // 0x1420d2bc1: mov rdx, rcx
    rdx = v3653;
    // 0x1420d2bd8: mov rax, rsi
    rax = v3596;
    // 0x1420d2bdb: mov rsi, qword ptr [rsi + 8]
    rsi = v2048;
    // 0x1420d2be6: mov r15, qword ptr [rbp - 0x60]
    r15 = v2933;
    // 0x1420d2bea: imul rcx, r15
    rcx = v3694;
    // 0x1420d2bf1: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;
    // 0x1420d2bf9: mov r11, qword ptr [rax + 0x88]
    r11 = v2058;
```

## Cluster `2b42f78a2e80b8d4` — size 36  (adll)

Representative VA: `0x18221a3ba`  —  [chain MD](devirt_chains/adll/DEVIRT_CHAIN_18221a3ba.md)

- Halt: `top_level_ret`
- Insns emulated: 1597
- Live reg stmts: 1021
- Live mem stmts: 1211
- Rare mnemonics in body: `(none)`
- Member chains (36):
  - `0x18221a3ba`
  - `0x18221a589`
  - `0x18221a93d`
  - `0x18221ab3c`
  - `0x18221ab69`
  - `0x18221b16f`
  - `0x18221ce13`
  - `0x18221dcd2`
  - `0x18221dd56`
  - `0x18221e083`
  - _(+26 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2885 ^ v2883)
    t2 = (v2887 * v2883)
    t3 = (v2898 >> 0x3c)
    t4 = (v2907 >> 0x20)
    t5 = (v2909 >> (zext<64>(extract<7:0>(v2900)) & 0x3f))
    t6 = (v2925 ^ v2923)
    t7 = (v2927 * v2923)
    t8 = (v2938 >> 0x3c)
    t9 = (v2947 >> 0x20)
   t10 = (v2949 >> (zext<64>(extract<7:0>(v2940)) & 0x3f))
   t11 = (v2916 ^ v2894)
   t12 = (v2963 * v2883)
   t13 = (v2956 ^ v2934)
   t14 = (v2974 * v2923)
   t15 = (v2981 ^ v2970)
   t16 = (v2992 + v2985)
   t17 = (v3004 ^ v3002)
   t18 = (v3006 * v3002)
   t19 = (v3017 >> 0x3c)
   t20 = (v3026 >> 0x20)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18221a0f4: pop rax
    rax = v2497;
    // 0x18221a122: pop rbx
    rbx = v2056;
    // 0x18221a123: pop rax
    rax = v2598;
    // 0x18000b985: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x1822e9f70: mov rbp, rsp
    rbp = v2770;
    // 0x1822e9f77: mov r14, qword ptr [r12 + 0x30]
    r14 = v2049;
    // 0x1822e9f7c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;
    // 0x1822e9fbf: imul rax, rbx
    rax = v2844;
    // 0x1822e9fea: mov r8, r14
    r8 = v2792;
    // 0x1822e9fed: xor r8, rdi
    r8 = t1;
    // 0x1822e9ff0: imul r8, rdi
    r8 = t2;
    // 0x1822e9ff4: mov rcx, r8
    rcx = v2894;
    // 0x1822e9ff7: shr rcx, 0x3c
    rcx = t3;
    // 0x1822e9ffb: mov rsi, r8
    rsi = v2894;
    // 0x1822e9ffe: shr rsi, 0x20
    rsi = t4;
    // 0x1822ea002: shr rsi, cl
    rsi = t5;
    // 0x1822ea00f: mov r10, r14
    r10 = v2792;
    // 0x1822ea012: xor r10, r9
    r10 = t6;
    // 0x1822ea015: imul r10, r9
    r10 = t7;
    // 0x1822ea019: mov rcx, r10
    rcx = v2934;
    // 0x1822ea01c: shr rcx, 0x3c
    rcx = t8;
    // 0x1822ea020: mov r11, r10
    r11 = v2934;
    // 0x1822ea023: shr r11, 0x20
    r11 = t9;
    // 0x1822ea027: shr r11, cl
    r11 = t10;
    // 0x1822ea02a: xor rsi, r8
    rsi = t11;
    // 0x1822ea02d: imul rsi, rdi
    rsi = t12;
    // 0x1822ea031: xor r11, r10
    r11 = t13;
    // 0x1822ea034: imul r11, r9
    r11 = t14;
    // 0x1822ea038: xor r11, rsi
    r11 = t15;
    // 0x1822ea045: add rdi, r11
    rdi = t16;
```

## Cluster `8e62ad3698639502` — size 26  (bdll)

Representative VA: `0x18039648a`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_18039648a.md)

- Halt: `top_level_ret`
- Insns emulated: 1234
- Live reg stmts: 537
- Live mem stmts: 996
- Rare mnemonics in body: `(none)`
- Member chains (26):
  - `0x18039648a`
  - `0x180398546`
  - `0x1803a7042`
  - `0x1803a730c`
  - `0x1803a7e80`
  - `0x1803b1b15`
  - `0x1803b23ab`
  - `0x1803b9279`
  - `0x1803bc38f`
  - `0x1803beb61`
  - _(+16 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2801 ^ v2799)
    t2 = (v2803 * v2799)
    t3 = (v2814 >> 0x3c)
    t4 = (v2823 >> 0x20)
    t5 = (v2825 >> (zext<64>(extract<7:0>(v2816)) & 0x3f))
    t6 = (v2832 ^ v2810)
    t7 = (v2841 * v2799)
    t8 = (v2854 ^ v2852)
    t9 = (v2856 * v2852)
   t10 = (v2867 >> 0x3c)
   t11 = (v2876 >> 0x20)
   t12 = (v2878 >> (zext<64>(extract<7:0>(v2869)) & 0x3f))
   t13 = (v2885 ^ v2863)
   t14 = (v2892 * v2852)
   t15 = (v2899 ^ v2848)
   t16 = (v2910 + v2903)
   t17 = (v2922 ^ v2920)
   t18 = (v2924 * v2920)
   t19 = (v2935 >> 0x3c)
   t20 = (v2944 >> 0x20)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x180dcf420: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x180d81612: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;
    // 0x180d8161a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;
    // 0x180d8162c: mov r9, rsi
    r9 = v2795;
    // 0x180d8162f: xor r9, r8
    r9 = t1;
    // 0x180d81632: imul r9, r8
    r9 = t2;
    // 0x180d81636: mov rcx, r9
    rcx = v2810;
    // 0x180d81639: shr rcx, 0x3c
    rcx = t3;
    // 0x180d8163d: mov rdi, r9
    rdi = v2810;
    // 0x180d81640: shr rdi, 0x20
    rdi = t4;
    // 0x180d81644: shr rdi, cl
    rdi = t5;
    // 0x180d81647: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;
    // 0x180d8164f: xor rdi, r9
    rdi = t6;
    // 0x180d81652: imul rdi, r8
    rdi = t7;
    // 0x180d81660: mov r9, rsi
    r9 = v2795;
    // 0x180d81663: xor r9, r8
    r9 = t8;
    // 0x180d81666: imul r9, r8
    r9 = t9;
    // 0x180d8166a: mov rcx, r9
    rcx = v2863;
    // 0x180d8166d: shr rcx, 0x3c
    rcx = t10;
    // 0x180d81671: mov r10, r9
    r10 = v2863;
    // 0x180d81674: shr r10, 0x20
    r10 = t11;
    // 0x180d81678: shr r10, cl
    r10 = t12;
    // 0x180d8167b: xor r10, r9
    r10 = t13;
    // 0x180d8167e: imul r10, r8
    r10 = t14;
    // 0x180d81682: xor r10, rdi
    r10 = t15;
    // 0x180d8168f: add r8, r10
    r8 = t16;
    // 0x180d8169c: mov r10, rsi
    r10 = v2795;
```

## Cluster `cf2048ae4a617146` — size 23  (bdll)

Representative VA: `0x180391cd0`  —  [chain MD](devirt_chains/bdll/DEVIRT_CHAIN_180391cd0.md)

- Halt: `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)`
- Insns emulated: 6890
- Live reg stmts: 2564
- Live mem stmts: 3037
- Rare mnemonics in body: `(none)`
- Member chains (23):
  - `0x180391cd0`
  - `0x18039237e`
  - `0x18039263e`
  - `0x180392b92`
  - `0x1803963ac`
  - `0x180397b40`
  - `0x180398694`
  - `0x18039a438`
  - `0x18039b619`
  - `0x18039c671`
  - _(+13 more)_

### CSE common sub-expressions (first 20)

```
    t1 = (v2922 * v2048)
    t2 = (v2956 * v2049)
    t3 = (v4515 ^ v4511)
    t4 = (v4517 * v4511)
    t5 = (v4528 >> 0x3c)
    t6 = (v4537 >> 0x20)
    t7 = (v4539 >> (zext<64>(extract<7:0>(v4530)) & 0x3f))
    t8 = (v4555 ^ v4553)
    t9 = (v4559 * v4553)
   t10 = (v4570 >> 0x3c)
   t11 = (v4579 >> 0x20)
   t12 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t13 = (v4546 ^ v4524)
   t14 = (v4595 * v4511)
   t15 = (v4588 ^ v4566)
   t16 = (v4606 * v4553)
   t17 = (v4602 ^ v4613)
   t18 = (v4624 ^ v4617)
   t19 = (v4635 ^ v4633)
   t20 = (v4637 * v4633)
```

### Live pseudocode (first 60 statements)

```c
    // 0x18039025e: pop rbx
    rbx = v2056;
    // 0x18039025f: pop rax
    rax = v2123;
    // 0x1803901b4: pop rax
    rax = v2250;
    // 0x1811ddb3b: mov rax, qword ptr [r12]
    rax = v2677;
    // 0x180d88fc4: mov rbp, rsp
    rbp = v2770;
    // 0x180d88fce: mov rax, qword ptr [r12]
    rax = v2710;
    // 0x180d88fd9: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;
    // 0x180d88fe2: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;
    // 0x180d88fee: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;
    // 0x180d8901a: mov r9, rsi
    r9 = v2864;
    // 0x180d8901d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;
    // 0x180d8902c: mov rax, rcx
    rax = v2868;
    // 0x180d8903f: mov r8, rdx
    r8 = v2831;
    // 0x180d89060: imul rdx, qword ptr [r12 + 0x78]
    rdx = t1;
    // 0x180d8906e: mov r14, r9
    r14 = v2866;
    // 0x180d8907f: imul rdx, qword ptr [r12 + 0x80]
    rdx = t2;
    // 0x180d8908c: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;
    // 0x180d89098: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;
    // 0x180d890a7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;
    // 0x180d890b6: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;
    // 0x180d890c5: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;
    // 0x180d89100: mov r11, rdx
    r11 = v3038;
    // 0x180d89103: xor r11, r10
    r11 = v3075;
    // 0x180d8910a: mov rcx, r11
    rcx = v3086;
    // 0x180d89111: mov r9, r11
    r9 = v3086;
    // 0x180d89139: mov r11, rdx
    r11 = v3038;
    // 0x180d8913c: xor r11, r10
    r11 = v3136;
    // 0x180d89143: mov rcx, r11
    rcx = v3147;
    // 0x180d8914a: mov rdi, r11
    rdi = v3147;
    // 0x180d89175: mov r11, rdx
    r11 = v3038;
```


_(…+129 smaller clusters, read their representative chain MDs directly)_
