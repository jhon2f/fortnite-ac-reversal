# EAC driver — 161 LONG VMP handlers fingerprinted (static pre-symex)

Stage 5 — cheap static clustering. Disassembles up to 2048 B of each 
handler and extracts an x86-level fingerprint (r12 slots, extern memory, 
special insns, imul 64-bit constants, exit style). Groups handlers into 
computation families prior to Stage 7 Triton naming.

- handlers processed: 161
- unique family labels: 3
- exact fingerprint clusters: 157
- hash-family handlers: 0
- hw-fingerprint handlers: 0
- section distribution: =125, .text=36

## Family summary

| family | count | representative_va | signature |
|---|---:|---|---|
| `extern_mem_probe` | 158 | `0x1421500eb` | `R12,W0,EXT16,jmp_rax` |
| `arith_combine` | 2 | `0x1400eca61` | `R7,W4,jmp_rdx` |
| `arith_mul_const` | 1 | `0x1427daeb1` | `R8,W6,EXT10,IMUL1,jmp_rax` |

## Exact fingerprint clusters (handlers sharing identical fingerprint)

| cluster# | size | family | signature | example_vas |
|---:|---:|---|---|---|
| 0 | 2 | `extern_mem_probe` | `R9,W0,EXT11,jmp_rcx` | `0x142539b90`, `0x1420618b2` |
| 1 | 2 | `extern_mem_probe` | `R1,W0,EXT1,CALL3,jmp_imm` | `0x14009ac20`, `0x140156e12` |
| 2 | 2 | `arith_combine` | `R7,W4,jmp_rdx` | `0x1400eca61`, `0x1427fa7be` |
| 3 | 2 | `extern_mem_probe` | `R4,W5,EXT2,jmp_rdx` | `0x14022aa6a`, `0x1421a416b` |
| 4 | 1 | `extern_mem_probe` | `R12,W0,EXT16,jmp_rax` | `0x1421500eb` |
| 5 | 1 | `extern_mem_probe` | `R3,W0,EXT15,jmp_rcx` | `0x141e4ec27` |
| 6 | 1 | `extern_mem_probe` | `R6,W0,EXT21,jmp_rcx` | `0x14159ee68` |
| 7 | 1 | `extern_mem_probe` | `R12,W15,EXT5,jmp_rax` | `0x141aa4e9a` |
| 8 | 1 | `extern_mem_probe` | `R9,W11,EXT8,jmp_rax` | `0x1412b0595` |
| 9 | 1 | `extern_mem_probe` | `R8,W12,EXT7,jmp_rax` | `0x140983959` |
| 10 | 1 | `extern_mem_probe` | `R1,W2,EXT25,jmp_rax` | `0x1417943cd` |
| 11 | 1 | `extern_mem_probe` | `R2,W0,EXT15,jmp_rdx` | `0x141c8e966` |
| 12 | 1 | `extern_mem_probe` | `R8,W10,EXT12,jmp_rax` | `0x140a30fff` |
| 13 | 1 | `extern_mem_probe` | `R2,W9,EXT11,jmp_rax` | `0x14284b09f` |
| 14 | 1 | `extern_mem_probe` | `R10,W15,EXT2,jmp_rdx` | `0x141aace03` |
| 15 | 1 | `extern_mem_probe` | `R14,W13,EXT6,jmp_rdx` | `0x141f4b09e` |
| 16 | 1 | `extern_mem_probe` | `R21,W0,EXT7,fallthrough` | `0x14283799b` |
| 17 | 1 | `extern_mem_probe` | `R10,W4,EXT14,jmp_rax` | `0x1406c9d15` |
| 18 | 1 | `extern_mem_probe` | `R11,W0,EXT12,jmp_rcx` | `0x1422a0e95` |
| 19 | 1 | `extern_mem_probe` | `R10,W0,EXT14,jmp_rcx` | `0x141d99953` |
| 20 | 1 | `extern_mem_probe` | `R14,W7,EXT3,jmp_rax` | `0x1413b0334` |
| 21 | 1 | `extern_mem_probe` | `R11,W6,EXT8,jmp_r11` | `0x1417df69b` |
| 22 | 1 | `extern_mem_probe` | `R7,W0,EXT11,jmp_rax` | `0x142192062` |
| 23 | 1 | `extern_mem_probe` | `R8,W7,EXT5,jmp_rcx` | `0x140097e66` |
| 24 | 1 | `extern_mem_probe` | `R3,W11,EXT5,jmp_rax` | `0x14289a6d0` |
| 25 | 1 | `extern_mem_probe` | `R6,W11,EXT5,jmp_rax` | `0x141968b63` |
| 26 | 1 | `extern_mem_probe` | `R2,W0,EXT11,jmp_rax` | `0x140a935b8` |
| 27 | 1 | `extern_mem_probe` | `R8,W0,EXT9,jmp_rax` | `0x14242ca66` |
| 28 | 1 | `extern_mem_probe` | `R3,W3,EXT14,jmp_rcx` | `0x14172a8f2` |
| 29 | 1 | `extern_mem_probe` | `R9,W11,EXT5,jmp_rcx` | `0x14020f74d` |
| 30 | 1 | `extern_mem_probe` | `R6,W0,EXT16,jmp_rax` | `0x140114864` |
| 31 | 1 | `extern_mem_probe` | `R13,W0,EXT5,fallthrough` | `0x142558663` |
| 32 | 1 | `extern_mem_probe` | `R6,W10,EXT6,jmp_rax` | `0x141d9285d` |
| 33 | 1 | `extern_mem_probe` | `R9,W14,EXT4,jmp_rcx` | `0x1423a7490` |
| 34 | 1 | `extern_mem_probe` | `R12,W7,EXT3,jmp_rax` | `0x142b91e77` |
| 35 | 1 | `extern_mem_probe` | `R11,W0,EXT14,fallthrough` | `0x1429a6432` |
| 36 | 1 | `extern_mem_probe` | `R10,W6,EXT5,jmp_rdx` | `0x142af599d` |
| 37 | 1 | `extern_mem_probe` | `R9,W6,EXT2,jmp_rdx` | `0x1400cefeb` |
| 38 | 1 | `extern_mem_probe` | `R12,W7,EXT4,jmp_rdx` | `0x14104f6f0` |
| 39 | 1 | `extern_mem_probe` | `R19,W0,EXT7,fallthrough` | `0x14274b0ea` |
| 40 | 1 | `extern_mem_probe` | `R2,W0,EXT4,CALL3,jmp_imm` | `0x14009abea` |
| 41 | 1 | `extern_mem_probe` | `R10,W11,EXT12,jmp_r9` | `0x1423f1442` |
| 42 | 1 | `extern_mem_probe` | `R7,W3,EXT10,jmp_rdx` | `0x14119b8b1` |
| 43 | 1 | `extern_mem_probe` | `R11,W12,EXT2,jmp_rax` | `0x140d9bf74` |
| 44 | 1 | `extern_mem_probe` | `R14,W9,EXT15,jmp_r11` | `0x1401d85ed` |
| 45 | 1 | `extern_mem_probe` | `R6,W11,EXT3,jmp_rdx` | `0x1417c38b6` |
| 46 | 1 | `extern_mem_probe` | `R6,W8,EXT2,jmp_rdx` | `0x1429dc45a` |
| 47 | 1 | `extern_mem_probe` | `R8,W11,EXT5,jmp_rcx` | `0x14119aa6a` |
| 48 | 1 | `extern_mem_probe` | `R2,W0,EXT2,CALL3,jmp_imm` | `0x140156dd4` |
| 49 | 1 | `extern_mem_probe` | `R5,W10,EXT5,jmp_rax` | `0x1427a3224` |
| 50 | 1 | `arith_mul_const` | `R8,W6,EXT10,IMUL1,jmp_rax` | `0x1427daeb1` |
| 51 | 1 | `extern_mem_probe` | `R2,W10,EXT4,jmp_rax` | `0x14071e7a2` |
| 52 | 1 | `extern_mem_probe` | `R6,W0,EXT13,jmp_rcx` | `0x14142f6d6` |
| 53 | 1 | `extern_mem_probe` | `R7,W6,EXT2,jmp_rdx` | `0x1400cf5d5` |
| 54 | 1 | `extern_mem_probe` | `R3,W1,EXT12,jmp_rax` | `0x1406ab287` |
| 55 | 1 | `extern_mem_probe` | `R4,W8,EXT3,jmp_rcx` | `0x141246798` |
| 56 | 1 | `extern_mem_probe` | `R7,W9,EXT3,jmp_rdx` | `0x1424134e6` |
| 57 | 1 | `extern_mem_probe` | `R3,W0,EXT22,jmp_rax` | `0x142b60693` |
| 58 | 1 | `extern_mem_probe` | `R5,W10,EXT3,jmp_rcx` | `0x1423a7cb2` |
| 59 | 1 | `extern_mem_probe` | `R3,W8,EXT2,jmp_rdx` | `0x142542a09` |
| 60 | 1 | `extern_mem_probe` | `R4,W7,EXT2,jmp_rdx` | `0x142441c11` |
| 61 | 1 | `extern_mem_probe` | `R5,W2,EXT7,jmp_rax` | `0x14212cb8d` |
| 62 | 1 | `extern_mem_probe` | `R6,W14,EXT4,jmp_rcx` | `0x142bd0c31` |
| 63 | 1 | `extern_mem_probe` | `R4,W3,EXT9,jmp_rax` | `0x141258f8c` |
| 64 | 1 | `extern_mem_probe` | `R1,W0,EXT8,jmp_rdx` | `0x142ba4f1f` |
| 65 | 1 | `extern_mem_probe` | `R4,W10,EXT3,jmp_rcx` | `0x1410947c1` |
| 66 | 1 | `extern_mem_probe` | `R7,W7,EXT4,jmp_rax` | `0x141cf7f48` |
| 67 | 1 | `extern_mem_probe` | `R5,W8,EXT4,jmp_rcx` | `0x14276d990` |
| 68 | 1 | `extern_mem_probe` | `R9,W9,EXT1,jmp_rcx` | `0x1414a8da9` |
| 69 | 1 | `extern_mem_probe` | `R12,W8,EXT19,jmp_rax` | `0x1424cfa52` |
| 70 | 1 | `extern_mem_probe` | `R6,W8,EXT1,jmp_rax` | `0x142af5514` |
| 71 | 1 | `extern_mem_probe` | `R3,W0,EXT9,jmp_rax` | `0x1426458d1` |
| 72 | 1 | `extern_mem_probe` | `R1,W0,EXT1,jmp_imm` | `0x1401e80c9` |
| 73 | 1 | `extern_mem_probe` | `R8,W8,EXT3,jmp_rax` | `0x140042432` |
| 74 | 1 | `extern_mem_probe` | `R20,W0,EXT8,fallthrough` | `0x141e6bb79` |
| 75 | 1 | `extern_mem_probe` | `R11,W7,EXT14,jmp_rsi` | `0x141775d64` |
| 76 | 1 | `extern_mem_probe` | `R4,W5,EXT7,jmp_rax` | `0x142441527` |
| 77 | 1 | `extern_mem_probe` | `R11,W14,EXT3,jmp_rcx` | `0x14269d51b` |
| 78 | 1 | `extern_mem_probe` | `R8,W3,EXT2,jmp_rax` | `0x1416d8e29` |
| 79 | 1 | `extern_mem_probe` | `R3,W0,EXT10,jmp_rax` | `0x140b3051a` |
| 80 | 1 | `extern_mem_probe` | `R12,W8,EXT20,jmp_r9` | `0x14141e2e4` |
| 81 | 1 | `extern_mem_probe` | `R3,W10,EXT9,jmp_rcx` | `0x14019c055` |
| 82 | 1 | `extern_mem_probe` | `R8,W9,EXT3,jmp_rax` | `0x140a4688d` |
| 83 | 1 | `extern_mem_probe` | `R9,W5,EXT16,jmp_r9` | `0x140195abc` |
| 84 | 1 | `extern_mem_probe` | `R10,W7,EXT14,jmp_rcx` | `0x141949124` |
| 85 | 1 | `extern_mem_probe` | `R5,W0,EXT11,fallthrough` | `0x14190e013` |
| 86 | 1 | `extern_mem_probe` | `R2,W3,EXT1,jmp_rdx` | `0x14007d341` |
| 87 | 1 | `extern_mem_probe` | `R7,W8,EXT2,jmp_rcx` | `0x1415b2fef` |
| 88 | 1 | `extern_mem_probe` | `R19,W0,EXT8,fallthrough` | `0x1425a8da4` |
| 89 | 1 | `extern_mem_probe` | `R10,W7,EXT11,jmp_rdi` | `0x1428b48cc` |
| 90 | 1 | `extern_mem_probe` | `R13,W10,EXT25,jmp_rdx` | `0x14294036b` |
| 91 | 1 | `extern_mem_probe` | `R14,W12,EXT20,jmp_rax` | `0x141caa02c` |
| 92 | 1 | `extern_mem_probe` | `R9,W6,EXT19,jmp_rsi` | `0x142847a9e` |
| 93 | 1 | `extern_mem_probe` | `R21,W0,EXT3,fallthrough` | `0x141e344c8` |
| 94 | 1 | `extern_mem_probe` | `R18,W0,EXT6,fallthrough` | `0x14224f168` |
| 95 | 1 | `extern_mem_probe` | `R7,W7,EXT1,jmp_rcx` | `0x14015ed2e` |
| 96 | 1 | `extern_mem_probe` | `R1,W3,EXT1,jmp_rbp` | `0x14042a99a` |
| 97 | 1 | `extern_mem_probe` | `R9,W7,EXT10,jmp_rsi` | `0x14142ba98` |
| 98 | 1 | `extern_mem_probe` | `R2,W2,EXT7,jmp_rcx` | `0x1401b15e8` |
| 99 | 1 | `extern_mem_probe` | `R12,W8,EXT24,jmp_rax` | `0x141a55d20` |
| 100 | 1 | `extern_mem_probe` | `R4,W10,EXT3,jmp_rdx` | `0x1413be3f8` |
| 101 | 1 | `extern_mem_probe` | `R11,W7,EXT15,jmp_rdx` | `0x14274abdd` |
| 102 | 1 | `extern_mem_probe` | `R12,W10,EXT22,jmp_r11` | `0x142814f4c` |
| 103 | 1 | `extern_mem_probe` | `R12,W0,EXT2,jmp_imm` | `0x141e0b5a6` |
| 104 | 1 | `extern_mem_probe` | `R11,W10,EXT18,jmp_rcx` | `0x1426ff08e` |
| 105 | 1 | `extern_mem_probe` | `R11,W7,EXT12,jmp_rcx` | `0x141a0b0d8` |
| 106 | 1 | `extern_mem_probe` | `R10,W5,EXT9,jmp_rax` | `0x14004da33` |
| 107 | 1 | `extern_mem_probe` | `R13,W8,EXT13,jmp_r9` | `0x140237323` |
| 108 | 1 | `extern_mem_probe` | `R15,W11,EXT18,jmp_r11` | `0x1400dc995` |
| 109 | 1 | `extern_mem_probe` | `R14,W10,EXT15,jmp_rax` | `0x140f53b7e` |
| 110 | 1 | `extern_mem_probe` | `R12,W10,EXT21,jmp_r8` | `0x14283a816` |
| 111 | 1 | `extern_mem_probe` | `R11,W8,EXT12,jmp_r11` | `0x141a34013` |
| 112 | 1 | `extern_mem_probe` | `R12,W7,EXT11,jmp_rsi` | `0x1429aed9e` |
| 113 | 1 | `extern_mem_probe` | `R13,W10,EXT18,jmp_rax` | `0x142b03bce` |
| 114 | 1 | `extern_mem_probe` | `R10,W5,EXT10,jmp_rdi` | `0x1400b593d` |
| 115 | 1 | `extern_mem_probe` | `R14,W10,EXT19,jmp_rax` | `0x141da8f9c` |
| 116 | 1 | `extern_mem_probe` | `R6,W2,EXT11,jmp_rax` | `0x14216fe88` |
| 117 | 1 | `extern_mem_probe` | `R12,W6,EXT8,jmp_rsi` | `0x141f58c17` |
| 118 | 1 | `extern_mem_probe` | `R11,W8,EXT10,jmp_r9` | `0x1410267b5` |
| 119 | 1 | `extern_mem_probe` | `R9,W6,EXT9,jmp_rcx` | `0x141112d74` |
| 120 | 1 | `extern_mem_probe` | `R11,W7,EXT13,jmp_rdi` | `0x141c49b25` |
| 121 | 1 | `extern_mem_probe` | `R13,W8,EXT13,jmp_rcx` | `0x1400c4064` |
| 122 | 1 | `extern_mem_probe` | `R11,W9,EXT15,jmp_rcx` | `0x1428cfece` |
| 123 | 1 | `extern_mem_probe` | `R8,W4,EXT20,jmp_rdx` | `0x140014fc8` |
| 124 | 1 | `extern_mem_probe` | `R9,W10,EXT18,jmp_rcx` | `0x140192a6e` |
| 125 | 1 | `extern_mem_probe` | `R9,W6,EXT14,jmp_rcx` | `0x1412c7950` |
| 126 | 1 | `extern_mem_probe` | `R11,W8,EXT10,jmp_rdx` | `0x14155fc58` |
| 127 | 1 | `extern_mem_probe` | `R10,W6,EXT12,jmp_r11` | `0x14006d963` |
| 128 | 1 | `extern_mem_probe` | `R12,W8,EXT22,jmp_rax` | `0x14003bbb5` |
| 129 | 1 | `extern_mem_probe` | `R14,W10,EXT20,jmp_r11` | `0x1400d1f58` |
| 130 | 1 | `extern_mem_probe` | `R4,W8,EXT2,jmp_rax` | `0x14169c104` |
| 131 | 1 | `extern_mem_probe` | `R14,W12,EXT11,jmp_r11` | `0x14170c105` |
| 132 | 1 | `extern_mem_probe` | `R12,W11,EXT9,jmp_rcx` | `0x142ae68f6` |
| 133 | 1 | `extern_mem_probe` | `R14,W14,EXT20,jmp_rax` | `0x1400d47b2` |
| 134 | 1 | `extern_mem_probe` | `R4,W0,EXT27,fallthrough` | `0x14267594b` |
| 135 | 1 | `extern_mem_probe` | `R17,W13,EXT19,jmp_rax` | `0x1423a31aa` |
| 136 | 1 | `extern_mem_probe` | `R12,W7,EXT15,jmp_rsi` | `0x14006c5b1` |
| 137 | 1 | `extern_mem_probe` | `R13,W9,EXT11,jmp_rsi` | `0x1401be88e` |
| 138 | 1 | `extern_mem_probe` | `R14,W12,EXT14,jmp_rax` | `0x1413b6d1e` |
| 139 | 1 | `extern_mem_probe` | `R6,W3,EXT9,jmp_r9` | `0x1410e65ef` |
| 140 | 1 | `extern_mem_probe` | `R14,W13,EXT18,jmp_rax` | `0x14136cb62` |
| 141 | 1 | `extern_mem_probe` | `R12,W7,EXT16,jmp_r11` | `0x1428e679e` |
| 142 | 1 | `extern_mem_probe` | `R15,W12,EXT22,jmp_rax` | `0x14016da77` |
| 143 | 1 | `extern_mem_probe` | `R13,W11,EXT11,jmp_rdi` | `0x140176b90` |
| 144 | 1 | `extern_mem_probe` | `R10,W8,EXT13,jmp_rcx` | `0x140f8daf2` |
| 145 | 1 | `extern_mem_probe` | `R8,W6,EXT11,jmp_rsi` | `0x140133148` |
| 146 | 1 | `extern_mem_probe` | `R14,W11,EXT17,jmp_r11` | `0x1414e7107` |
| 147 | 1 | `extern_mem_probe` | `R13,W11,EXT19,jmp_rax` | `0x1418163c2` |
| 148 | 1 | `extern_mem_probe` | `R10,W4,EXT13,jmp_rdx` | `0x142485db0` |
| 149 | 1 | `extern_mem_probe` | `R8,W3,EXT7,jmp_rdi` | `0x1401336b9` |
| 150 | 1 | `extern_mem_probe` | `R12,W7,EXT11,jmp_rax` | `0x1420679de` |
| 151 | 1 | `extern_mem_probe` | `R9,W5,EXT9,jmp_r11` | `0x1411ad3d3` |
| 152 | 1 | `extern_mem_probe` | `R14,W12,EXT18,jmp_r11` | `0x142461912` |
| 153 | 1 | `extern_mem_probe` | `R10,W8,EXT20,jmp_rax` | `0x142aa1fd1` |
| 154 | 1 | `extern_mem_probe` | `R11,W9,EXT12,jmp_r11` | `0x1429cb464` |
| 155 | 1 | `extern_mem_probe` | `R10,W6,EXT13,jmp_r9` | `0x141aa0ece` |
| 156 | 1 | `extern_mem_probe` | `R11,W9,EXT16,jmp_rdi` | `0x14231a310` |

## Full handler table

| handler_va | body_B | family | fingerprint | tag |
|---|---:|---|---|---|
| `0x140014fc8` | 580 | `extern_mem_probe` | `R8,W4,EXT20,jmp_rdx` | `CMOV,CMP,SHIFT,MEM(32)` |
| `0x14003bbb5` | 567 | `extern_mem_probe` | `R12,W8,EXT22,jmp_rax` | `CMOV,CMP,SHIFT,MEM(55)` |
| `0x140042432` | 1049 | `extern_mem_probe` | `R8,W8,EXT3,jmp_rax` | `MUL,MEM(39)` |
| `0x14004da33` | 653 | `extern_mem_probe` | `R10,W5,EXT9,jmp_rax` | `CMOV,CMP,SHIFT,MEM(37)` |
| `0x14006c5b1` | 553 | `extern_mem_probe` | `R12,W7,EXT15,jmp_rsi` | `CMOV,CMP,SHIFT,MEM(38)` |
| `0x14006d963` | 570 | `extern_mem_probe` | `R10,W6,EXT12,jmp_r11` | `CMOV,CMP,SHIFT` |
| `0x14007d341` | 872 | `extern_mem_probe` | `R2,W3,EXT1,jmp_rdx` | `CMOV,CMP,MUL,SHIFT,MEM(21)` |
| `0x140097e66` | 1667 | `extern_mem_probe` | `R8,W7,EXT5,jmp_rcx` | `CMP,MUL,SHIFT,MEM(28)` |
| `0x14009abea` | 1424 | `extern_mem_probe` | `R2,W0,EXT4,CALL3,jmp_imm` | `CALL(32),CMP,MUL,SHIFT,MEM(59)` |
| `0x14009ac20` | 1370 | `extern_mem_probe` | `R1,W0,EXT1,CALL3,jmp_imm` | `CALL(32),CMP,MUL,SHIFT,MEM(56)` |
| `0x1400b593d` | 603 | `extern_mem_probe` | `R10,W5,EXT10,jmp_rdi` | `CMOV,CMP,MUL,SHIFT,MEM(30)` |
| `0x1400c4064` | 584 | `extern_mem_probe` | `R13,W8,EXT13,jmp_rcx` | `CALL(1),CMOV,CMP,MUL,SHIFT` |
| `0x1400cefeb` | 1442 | `extern_mem_probe` | `R9,W6,EXT2,jmp_rdx` | `CMOV,CMP,MUL,SHIFT,MEM(39)` |
| `0x1400cf5d5` | 1338 | `extern_mem_probe` | `R7,W6,EXT2,jmp_rdx` | `CMP,MUL,SHIFT,MEM(30)` |
| `0x1400d1f58` | 567 | `extern_mem_probe` | `R14,W10,EXT20,jmp_r11` | `CMOV,CMP,SHIFT,MEM(44)` |
| `0x1400d47b2` | 560 | `extern_mem_probe` | `R14,W14,EXT20,jmp_rax` | `CMOV,SHIFT,MEM(49)` |
| `0x1400dc995` | 649 | `extern_mem_probe` | `R15,W11,EXT18,jmp_r11` | `CMOV,CMP,SHIFT,MEM(34)` |
| `0x1400eca61` | 959 | `arith_combine` | `R7,W4,jmp_rdx` | `CMOV,CMP,MUL,SHIFT` |
| `0x140114864` | 1581 | `extern_mem_probe` | `R6,W0,EXT16,jmp_rax` | `CMP,MUL,SHIFT,MEM(48)` |
| `0x140133148` | 530 | `extern_mem_probe` | `R8,W6,EXT11,jmp_rsi` | `CMOV,CMP,SHIFT` |
| `0x1401336b9` | 522 | `extern_mem_probe` | `R8,W3,EXT7,jmp_rdi` | `CMOV,CMP,SHIFT,MEM(27)` |
| `0x140156dd4` | 1381 | `extern_mem_probe` | `R2,W0,EXT2,CALL3,jmp_imm` | `CALL(32),CMP,MUL,SHIFT,MEM(61)` |
| `0x140156e12` | 1319 | `extern_mem_probe` | `R1,W0,EXT1,CALL3,jmp_imm` | `CALL(32),CMP,MUL,SHIFT,MEM(56)` |
| `0x14015ed2e` | 739 | `extern_mem_probe` | `R7,W7,EXT1,jmp_rcx` | `CMP,MUL,SHIFT,MEM(23)` |
| `0x14016da77` | 536 | `extern_mem_probe` | `R15,W12,EXT22,jmp_rax` | `CMOV,SHIFT,MEM(39)` |
| `0x140176b90` | 536 | `extern_mem_probe` | `R13,W11,EXT11,jmp_rdi` | `CMOV,CMP,SHIFT,MEM(32)` |
| `0x140192a6e` | 580 | `extern_mem_probe` | `R9,W10,EXT18,jmp_rcx` | `CMOV,CMP,MEM(42)` |
| `0x140195abc` | 891 | `extern_mem_probe` | `R9,W5,EXT16,jmp_r9` | `CMOV,CMP,SHIFT,MEM(68)` |
| `0x14019c055` | 952 | `extern_mem_probe` | `R3,W10,EXT9,jmp_rcx` | `CMOV,CMP,SHIFT,MEM(23)` |
| `0x1401b15e8` | 721 | `extern_mem_probe` | `R2,W2,EXT7,jmp_rcx` | `MUL,MEM(26)` |
| `0x1401be88e` | 547 | `extern_mem_probe` | `R13,W9,EXT11,jmp_rsi` | `CMOV,CMP,SHIFT,MEM(21)` |
| `0x1401d85ed` | 1403 | `extern_mem_probe` | `R14,W9,EXT15,jmp_r11` | `CMOV,CMP,SHIFT,MEM(112)` |
| `0x1401e80c9` | 1075 | `extern_mem_probe` | `R1,W0,EXT1,jmp_imm` | `CALL(3),CMOV,CMP,MUL,SHIFT,MEM(75)` |
| `0x14020f74d` | 1589 | `extern_mem_probe` | `R9,W11,EXT5,jmp_rcx` | `CMP,MUL,SHIFT,MEM(59)` |
| `0x14022aa6a` | 654 | `extern_mem_probe` | `R4,W5,EXT2,jmp_rdx` | `CMP,MUL,SHIFT` |
| `0x140237323` | 653 | `extern_mem_probe` | `R13,W8,EXT13,jmp_r9` | `CMOV,CMP,SHIFT,MEM(41)` |
| `0x14042a99a` | 737 | `extern_mem_probe` | `R1,W3,EXT1,jmp_rbp` | `CALL(26),MEM(32)` |
| `0x1406ab287` | 1313 | `extern_mem_probe` | `R3,W1,EXT12,jmp_rax` | `MUL,MEM(57)` |
| `0x1406c9d15` | 1751 | `extern_mem_probe` | `R10,W4,EXT14,jmp_rax` | `CMP,MUL,SHIFT,MEM(74)` |
| `0x14071e7a2` | 1345 | `extern_mem_probe` | `R2,W10,EXT4,jmp_rax` | `MUL,SHIFT,MEM(52)` |
| `0x140983959` | 1958 | `extern_mem_probe` | `R8,W12,EXT7,jmp_rax` | `MUL,SHIFT,MEM(109)` |
| `0x140a30fff` | 1931 | `extern_mem_probe` | `R8,W10,EXT12,jmp_rax` | `CMP,MUL,SHIFT,MEM(95)` |
| `0x140a4688d` | 936 | `extern_mem_probe` | `R8,W9,EXT3,jmp_rax` | `CMP,MUL,SHIFT,MEM(27)` |
| `0x140a935b8` | 1628 | `extern_mem_probe` | `R2,W0,EXT11,jmp_rax` | `CMP,MUL,SHIFT,MEM(79)` |
| `0x140b3051a` | 954 | `extern_mem_probe` | `R3,W0,EXT10,jmp_rax` | `CMP,MUL,SHIFT,MEM(35)` |
| `0x140d9bf74` | 1410 | `extern_mem_probe` | `R11,W12,EXT2,jmp_rax` | `CMP,MUL,SHIFT,MEM(55)` |
| `0x140f53b7e` | 649 | `extern_mem_probe` | `R14,W10,EXT15,jmp_rax` | `CMOV,CMP,SHIFT,MEM(51)` |
| `0x140f8daf2` | 533 | `extern_mem_probe` | `R10,W8,EXT13,jmp_rcx` | `CMOV,CMP,MUL,MEM(32)` |
| `0x1410267b5` | 597 | `extern_mem_probe` | `R11,W8,EXT10,jmp_r9` | `CMOV,CMP,SHIFT,MEM(34)` |
| `0x14104f6f0` | 1435 | `extern_mem_probe` | `R12,W7,EXT4,jmp_rdx` | `CMP,MUL,SHIFT,MEM(29)` |
| `0x1410947c1` | 1145 | `extern_mem_probe` | `R4,W10,EXT3,jmp_rcx` | `MUL,MEM(44)` |
| `0x1410e65ef` | 545 | `extern_mem_probe` | `R6,W3,EXT9,jmp_r9` | `CMOV,CMP,SHIFT` |
| `0x141112d74` | 597 | `extern_mem_probe` | `R9,W6,EXT9,jmp_rcx` | `CMOV,CMP,MEM(36)` |
| `0x14119aa6a` | 1384 | `extern_mem_probe` | `R8,W11,EXT5,jmp_rcx` | `CMP,MUL,SHIFT,MEM(73)` |
| `0x14119b8b1` | 1411 | `extern_mem_probe` | `R7,W3,EXT10,jmp_rdx` | `CMP,MUL,SHIFT,MEM(51)` |
| `0x1411ad3d3` | 516 | `extern_mem_probe` | `R9,W5,EXT9,jmp_r11` | `CMOV,CMP,SHIFT,MEM(32)` |
| `0x141246798` | 1270 | `extern_mem_probe` | `R4,W8,EXT3,jmp_rcx` | `CMP,MUL,SHIFT,MEM(34)` |
| `0x141258f8c` | 1174 | `extern_mem_probe` | `R4,W3,EXT9,jmp_rax` | `MUL,SHIFT,MEM(45)` |
| `0x1412b0595` | 1963 | `extern_mem_probe` | `R9,W11,EXT8,jmp_rax` | `CMP,MUL,SHIFT,MEM(86)` |
| `0x1412c7950` | 576 | `extern_mem_probe` | `R9,W6,EXT14,jmp_rcx` | `CMOV,CMP,MEM(45)` |
| `0x14136cb62` | 543 | `extern_mem_probe` | `R14,W13,EXT18,jmp_rax` | `CMOV,SHIFT,MEM(43)` |
| `0x1413b0334` | 1701 | `extern_mem_probe` | `R14,W7,EXT3,jmp_rax` | `CMP,MUL,SHIFT,MEM(41)` |
| `0x1413b6d1e` | 547 | `extern_mem_probe` | `R14,W12,EXT14,jmp_rax` | `CMOV,CMP,SHIFT,MEM(43)` |
| `0x1413be3f8` | 685 | `extern_mem_probe` | `R4,W10,EXT3,jmp_rdx` | `CMP,MUL,SHIFT,MEM(34)` |
| `0x14141e2e4` | 954 | `extern_mem_probe` | `R12,W8,EXT20,jmp_r9` | `CMOV,CMP,SHIFT,MEM(87)` |
| `0x14142ba98` | 729 | `extern_mem_probe` | `R9,W7,EXT10,jmp_rsi` | `CMOV,CMP,SHIFT,MEM(43)` |
| `0x14142f6d6` | 1344 | `extern_mem_probe` | `R6,W0,EXT13,jmp_rcx` | `CMOV,CMP,MUL,SHIFT,MEM(56)` |
| `0x1414a8da9` | 1119 | `extern_mem_probe` | `R9,W9,EXT1,jmp_rcx` | `CMP,MUL,SHIFT,MEM(43)` |
| `0x1414e7107` | 530 | `extern_mem_probe` | `R14,W11,EXT17,jmp_r11` | `CMOV,SHIFT,MEM(27)` |
| `0x14155fc58` | 571 | `extern_mem_probe` | `R11,W8,EXT10,jmp_rdx` | `CMOV,CMP,SHIFT,MEM(34)` |
| `0x14159ee68` | 1976 | `extern_mem_probe` | `R6,W0,EXT21,jmp_rcx` | `CMP,MUL,SHIFT,MEM(74)` |
| `0x1415b2fef` | 867 | `extern_mem_probe` | `R7,W8,EXT2,jmp_rcx` | `CMP,MUL,SHIFT,MEM(25)` |
| `0x14169c104` | 567 | `extern_mem_probe` | `R4,W8,EXT2,jmp_rax` | `CMP,MUL,SHIFT` |
| `0x1416d8e29` | 962 | `extern_mem_probe` | `R8,W3,EXT2,jmp_rax` | `CMP,MUL,SHIFT` |
| `0x14170c105` | 567 | `extern_mem_probe` | `R14,W12,EXT11,jmp_r11` | `CMOV,CMP,SHIFT,MEM(40)` |
| `0x14172a8f2` | 1592 | `extern_mem_probe` | `R3,W3,EXT14,jmp_rcx` | `MUL,SHIFT,MEM(82)` |
| `0x141775d64` | 1031 | `extern_mem_probe` | `R11,W7,EXT14,jmp_rsi` | `CMOV,CMP,SHIFT,MEM(72)` |
| `0x1417943cd` | 1947 | `extern_mem_probe` | `R1,W2,EXT25,jmp_rax` | `MUL,SHIFT,MEM(109)` |
| `0x1417c38b6` | 1397 | `extern_mem_probe` | `R6,W11,EXT3,jmp_rdx` | `CMP,MUL,SHIFT,MEM(46)` |
| `0x1417df69b` | 1678 | `extern_mem_probe` | `R11,W6,EXT8,jmp_r11` | `CMOV,CMP,MUL,SHIFT,MEM(104)` |
| `0x1418163c2` | 524 | `extern_mem_probe` | `R13,W11,EXT19,jmp_rax` | `CMOV,CMP,SHIFT,MEM(39)` |
| `0x14190e013` | 886 | `extern_mem_probe` | `R5,W0,EXT11,fallthrough` | `CMP,MUL,SHIFT,MEM(50)` |
| `0x141949124` | 891 | `extern_mem_probe` | `R10,W7,EXT14,jmp_rcx` | `CMOV,CMP,MUL,SHIFT,MEM(57)` |
| `0x141968b63` | 1644 | `extern_mem_probe` | `R6,W11,EXT5,jmp_rax` | `CMP,MUL,SHIFT,MEM(68)` |
| `0x141a0b0d8` | 656 | `extern_mem_probe` | `R11,W7,EXT12,jmp_rcx` | `CMOV,CMP,MEM(46)` |
| `0x141a34013` | 635 | `extern_mem_probe` | `R11,W8,EXT12,jmp_r11` | `CMOV,CMP,SHIFT,MEM(36)` |
| `0x141a55d20` | 689 | `extern_mem_probe` | `R12,W8,EXT24,jmp_rax` | `CMOV,MEM(64)` |
| `0x141aa0ece` | 503 | `extern_mem_probe` | `R10,W6,EXT13,jmp_r9` | `CMOV,CMP,SHIFT,MEM(28)` |
| `0x141aa4e9a` | 1968 | `extern_mem_probe` | `R12,W15,EXT5,jmp_rax` | `CMP,MUL,SHIFT,MEM(91)` |
| `0x141aace03` | 1805 | `extern_mem_probe` | `R10,W15,EXT2,jmp_rdx` | `CMP,MUL,SHIFT,MEM(67)` |
| `0x141c49b25` | 593 | `extern_mem_probe` | `R11,W7,EXT13,jmp_rdi` | `CMOV,CMP,SHIFT,MEM(32)` |
| `0x141c8e966` | 1938 | `extern_mem_probe` | `R2,W0,EXT15,jmp_rdx` | `CMP,MUL,SHIFT,MEM(43)` |
| `0x141caa02c` | 819 | `extern_mem_probe` | `R14,W12,EXT20,jmp_rax` | `CMOV,CMP,MUL,SHIFT,MEM(67)` |
| `0x141cf7f48` | 1138 | `extern_mem_probe` | `R7,W7,EXT4,jmp_rax` | `CMP,MUL,SHIFT,MEM(38)` |
| `0x141d9285d` | 1540 | `extern_mem_probe` | `R6,W10,EXT6,jmp_rax` | `CMP,MUL,SHIFT,MEM(65)` |
| `0x141d99953` | 1712 | `extern_mem_probe` | `R10,W0,EXT14,jmp_rcx` | `CMP,MUL,SHIFT,MEM(81)` |
| `0x141da8f9c` | 603 | `extern_mem_probe` | `R14,W10,EXT19,jmp_rax` | `CMOV,CMP,SHIFT,MEM(48)` |
| `0x141e0b5a6` | 666 | `extern_mem_probe` | `R12,W0,EXT2,jmp_imm` | `CMOV,CMP,SHIFT,MEM(41)` |
| `0x141e344c8` | 798 | `extern_mem_probe` | `R21,W0,EXT3,fallthrough` | `CMP,MUL,MEM(30)` |
| `0x141e4ec27` | 1983 | `extern_mem_probe` | `R3,W0,EXT15,jmp_rcx` | `CMP,MUL,SHIFT,MEM(66)` |
| `0x141e6bb79` | 1044 | `extern_mem_probe` | `R20,W0,EXT8,fallthrough` | `CMP,MUL,MEM(34)` |
| `0x141f4b09e` | 1800 | `extern_mem_probe` | `R14,W13,EXT6,jmp_rdx` | `CMP,MUL,SHIFT,MEM(67)` |
| `0x141f58c17` | 599 | `extern_mem_probe` | `R12,W6,EXT8,jmp_rsi` | `CMOV,CMP,MEM(28)` |
| `0x1420618b2` | 1346 | `extern_mem_probe` | `R9,W0,EXT11,jmp_rcx` | `CMP,MUL,SHIFT,MEM(30)` |
| `0x1420679de` | 520 | `extern_mem_probe` | `R12,W7,EXT11,jmp_rax` | `CMOV,SHIFT,MEM(39)` |
| `0x14212cb8d` | 1183 | `extern_mem_probe` | `R5,W2,EXT7,jmp_rax` | `CMP,MUL,SHIFT,MEM(49)` |
| `0x1421500eb` | 1995 | `extern_mem_probe` | `R12,W0,EXT16,jmp_rax` | `CMP,MUL,SHIFT,MEM(55)` |
| `0x14216fe88` | 602 | `extern_mem_probe` | `R6,W2,EXT11,jmp_rax` | `CMP,MUL,SHIFT,MEM(22)` |
| `0x142192062` | 1670 | `extern_mem_probe` | `R7,W0,EXT11,jmp_rax` | `CMP,MUL,SHIFT,MEM(75)` |
| `0x1421a416b` | 527 | `extern_mem_probe` | `R4,W5,EXT2,jmp_rdx` | `CMOV,SHIFT` |
| `0x14224f168` | 765 | `extern_mem_probe` | `R18,W0,EXT6,fallthrough` | `CMP,MUL,MEM(25)` |
| `0x1422a0e95` | 1729 | `extern_mem_probe` | `R11,W0,EXT12,jmp_rcx` | `CMP,MUL,SHIFT,MEM(49)` |
| `0x14231a310` | 501 | `extern_mem_probe` | `R11,W9,EXT16,jmp_rdi` | `CMOV,CMP,SHIFT,MEM(36)` |
| `0x1423a31aa` | 555 | `extern_mem_probe` | `R17,W13,EXT19,jmp_rax` | `CMOV,SHIFT,MEM(44)` |
| `0x1423a7490` | 1523 | `extern_mem_probe` | `R9,W14,EXT4,jmp_rcx` | `MUL,SHIFT,MEM(67)` |
| `0x1423a7cb2` | 1202 | `extern_mem_probe` | `R5,W10,EXT3,jmp_rcx` | `CMOV,CMP,MUL,SHIFT,MEM(29)` |
| `0x1423f1442` | 1423 | `extern_mem_probe` | `R10,W11,EXT12,jmp_r9` | `CMOV,CMP,SHIFT,MEM(82)` |
| `0x1424134e6` | 1263 | `extern_mem_probe` | `R7,W9,EXT3,jmp_rdx` | `CMP,MUL,SHIFT,MEM(60)` |
| `0x14242ca66` | 1601 | `extern_mem_probe` | `R8,W0,EXT9,jmp_rax` | `CMP,MUL,SHIFT,MEM(38)` |
| `0x142441527` | 1008 | `extern_mem_probe` | `R4,W5,EXT7,jmp_rax` | `MUL,SHIFT,MEM(32)` |
| `0x142441c11` | 1184 | `extern_mem_probe` | `R4,W7,EXT2,jmp_rdx` | `CMP,MUL,SHIFT,MEM(24)` |
| `0x142461912` | 516 | `extern_mem_probe` | `R14,W12,EXT18,jmp_r11` | `CMOV,CMP,MEM(24)` |
| `0x142485db0` | 524 | `extern_mem_probe` | `R10,W4,EXT13,jmp_rdx` | `CMOV,CMP,SHIFT,MEM(30)` |
| `0x1424cfa52` | 1096 | `extern_mem_probe` | `R12,W8,EXT19,jmp_rax` | `CMOV,CMP,SHIFT,MEM(102)` |
| `0x142539b90` | 1618 | `extern_mem_probe` | `R9,W0,EXT11,jmp_rcx` | `CMP,MUL,SHIFT,MEM(61)` |
| `0x142542a09` | 1200 | `extern_mem_probe` | `R3,W8,EXT2,jmp_rdx` | `CMP,MUL,SHIFT,MEM(31)` |
| `0x142558663` | 1565 | `extern_mem_probe` | `R13,W0,EXT5,fallthrough` | `CMP,MUL,SHIFT,MEM(50)` |
| `0x1425a8da4` | 858 | `extern_mem_probe` | `R19,W0,EXT8,fallthrough` | `CMP,MUL,MEM(36)` |
| `0x1426458d1` | 1087 | `extern_mem_probe` | `R3,W0,EXT9,jmp_rax` | `CMP,MUL,SHIFT,MEM(46)` |
| `0x14267594b` | 557 | `extern_mem_probe` | `R4,W0,EXT27,fallthrough` | `CMP,MUL,SHIFT,MEM(44)` |
| `0x14269d51b` | 980 | `extern_mem_probe` | `R11,W14,EXT3,jmp_rcx` | `CMOV,CMP,MUL,SHIFT,MEM(65)` |
| `0x1426ff08e` | 663 | `extern_mem_probe` | `R11,W10,EXT18,jmp_rcx` | `CMOV,CMP,MEM(57)` |
| `0x14274abdd` | 669 | `extern_mem_probe` | `R11,W7,EXT15,jmp_rdx` | `CMOV,CMP,SHIFT,MEM(48)` |
| `0x14274b0ea` | 1428 | `extern_mem_probe` | `R19,W0,EXT7,fallthrough` | `CMP,MUL,SHIFT,MEM(59)` |
| `0x14276d990` | 1136 | `extern_mem_probe` | `R5,W8,EXT4,jmp_rcx` | `CMOV,CMP,MUL,SHIFT,MEM(40)` |
| `0x1427a3224` | 1379 | `extern_mem_probe` | `R5,W10,EXT5,jmp_rax` | `CMP,MUL,SHIFT,MEM(64)` |
| `0x1427daeb1` | 1373 | `arith_mul_const` | `R8,W6,EXT10,IMUL1,jmp_rax` | `CMP,MUL,SHIFT,MEM(49)` |
| `0x1427fa7be` | 892 | `arith_combine` | `R7,W4,jmp_rdx` | `CMP,MUL,SHIFT` |
| `0x142814f4c` | 669 | `extern_mem_probe` | `R12,W10,EXT22,jmp_r11` | `CMOV,CMP,SHIFT,MEM(58)` |
| `0x14283799b` | 1775 | `extern_mem_probe` | `R21,W0,EXT7,fallthrough` | `CMP,MUL,SHIFT,MEM(65)` |
| `0x14283a816` | 647 | `extern_mem_probe` | `R12,W10,EXT21,jmp_r8` | `CMOV,CMP,SHIFT,MEM(53)` |
| `0x142847a9e` | 803 | `extern_mem_probe` | `R9,W6,EXT19,jmp_rsi` | `CMOV,CMP,MEM(69)` |
| `0x14284b09f` | 1877 | `extern_mem_probe` | `R2,W9,EXT11,jmp_rax` | `CMP,MUL,SHIFT,MEM(61)` |
| `0x14289a6d0` | 1655 | `extern_mem_probe` | `R3,W11,EXT5,jmp_rax` | `MUL,SHIFT,MEM(81)` |
| `0x1428b48cc` | 847 | `extern_mem_probe` | `R10,W7,EXT11,jmp_rdi` | `CMOV,CMP,SHIFT,MEM(46)` |
| `0x1428cfece` | 583 | `extern_mem_probe` | `R11,W9,EXT15,jmp_rcx` | `CMOV,CMP,MEM(36)` |
| `0x1428e679e` | 541 | `extern_mem_probe` | `R12,W7,EXT16,jmp_r11` | `CMOV,CMP,MEM(40)` |
| `0x14294036b` | 842 | `extern_mem_probe` | `R13,W10,EXT25,jmp_rdx` | `CMOV,CMP,SHIFT,MEM(75)` |
| `0x1429a6432` | 1480 | `extern_mem_probe` | `R11,W0,EXT14,fallthrough` | `CMP,MUL,SHIFT,MEM(59)` |
| `0x1429aed9e` | 633 | `extern_mem_probe` | `R12,W7,EXT11,jmp_rsi` | `CMOV,SHIFT,MEM(36)` |
| `0x1429cb464` | 510 | `extern_mem_probe` | `R11,W9,EXT12,jmp_r11` | `CMOV,SHIFT,MEM(34)` |
| `0x1429dc45a` | 1386 | `extern_mem_probe` | `R6,W8,EXT2,jmp_rdx` | `CMP,MUL,SHIFT,MEM(45)` |
| `0x142aa1fd1` | 516 | `extern_mem_probe` | `R10,W8,EXT20,jmp_rax` | `CMOV,CMP,SHIFT,MEM(51)` |
| `0x142ae68f6` | 563 | `extern_mem_probe` | `R12,W11,EXT9,jmp_rcx` | `CMOV,CMP,MUL,SHIFT,MEM(25)` |
| `0x142af5514` | 1088 | `extern_mem_probe` | `R6,W8,EXT1,jmp_rax` | `CMP,MUL,SHIFT` |
| `0x142af599d` | 1450 | `extern_mem_probe` | `R10,W6,EXT5,jmp_rdx` | `CMOV,CMP,MUL,SHIFT,MEM(31)` |
| `0x142b03bce` | 612 | `extern_mem_probe` | `R13,W10,EXT18,jmp_rax` | `CMOV,MUL,SHIFT,MEM(49)` |
| `0x142b60693` | 1256 | `extern_mem_probe` | `R3,W0,EXT22,jmp_rax` | `CMP,MUL,SHIFT,MEM(63)` |
| `0x142b91e77` | 1483 | `extern_mem_probe` | `R12,W7,EXT3,jmp_rax` | `CMP,MUL,SHIFT,MEM(21)` |
| `0x142ba4f1f` | 1152 | `extern_mem_probe` | `R1,W0,EXT8,jmp_rdx` | `CMP,MUL,SHIFT,MEM(25)` |
| `0x142bd0c31` | 1176 | `extern_mem_probe` | `R6,W14,EXT4,jmp_rcx` | `MUL,SHIFT,MEM(48)` |

## Hash-family handlers (fmix64 / murmur / known mix-constants)

_None detected via known 64-bit mix constants._

## Hardware-fingerprint handlers (CPUID / RDMSR / SGDT / SIDT / RDTSC / XCR)

_None detected._

## Handlers with inner CALL (helper fan-out) — 4

| handler_va | call_count | family | signature |
|---|---:|---|---|
| `0x14009abea` | 3 | `extern_mem_probe` | `R2,W0,EXT4,CALL3,jmp_imm` |
| `0x140156dd4` | 3 | `extern_mem_probe` | `R2,W0,EXT2,CALL3,jmp_imm` |
| `0x14009ac20` | 3 | `extern_mem_probe` | `R1,W0,EXT1,CALL3,jmp_imm` |
| `0x140156e12` | 3 | `extern_mem_probe` | `R1,W0,EXT1,CALL3,jmp_imm` |

## Methodology

- Each handler VA is resolved to a file offset by walking `pefile` sections 
  (covers the main `.text` and the anonymous VMP exec blob near 0x14038d000).
- capstone AMD64 (detail mode) decodes up to 2048 B until `ret`/`jmp`/`syscall`/`int`.
- r12-relative `[r12+disp]` accesses are tracked as VM-slot reads / writes.
- `[reg+disp]` with reg not in {r12, rsp, rbp, rip} is counted as external memory deref.
- `imul rX, imm64` immediates are matched against known hash-mix constants 
  (12 constants) to detect fmix64 / murmur / splitmix / FNV / city.
- Special instructions (CPUID/RDMSR/SGDT/SIDT/RDTSC/XSETBV/XGETBV/IN/OUT/SYSCALL/...) 
  escalate the handler into a hardware-probe family regardless of other shape.
- Exit kind captures how the handler leaves (`jmp rax` = VMP dispatch tail, `ret`, `syscall`, ...).
