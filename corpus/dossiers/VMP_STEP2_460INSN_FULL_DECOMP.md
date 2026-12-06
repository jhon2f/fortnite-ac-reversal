# Full decomposition of large step-2 handler @ 0x141daf25c

Byte-verified per-instruction disassembly and semantic grouping.

- Total instructions: 666
- Unique mnemonics: 19
- 64-bit arithmetic constants: 87
- Functional blocks: 617

## Instruction frequency

| Mnemonic | Count |
|---|---|
| mov | 181 |
| xor | 101 |
| movabs | 87 |
| imul | 79 |
| shr | 72 |
| add | 49 |
| sub | 28 |
| or | 18 |
| and | 11 |
| sete | 10 |
| cmp | 8 |
| lea | 6 |
| movzx | 5 |
| setne | 4 |
| seta | 3 |
| push | 1 |
| setb | 1 |
| test | 1 |
| neg | 1 |

## Semantic block distribution

| Block type | Occurrence count |
|---|---|
| XOR | 96 |
| MOV | 88 |
| LOAD_IMM64 | 87 |
| MUL | 79 |
| STACK_FRAME | 65 |
| SHIFT | 48 |
| ADD | 40 |
| SUB | 25 |
| SETxx | 18 |
| OR | 16 |
| LOAD_SLOT | 12 |
| AND | 11 |
| STORE_SLOT | 10 |
| CMP | 8 |
| LEA | 6 |
| MOVZX | 5 |
| PUSH | 1 |
| TEST | 1 |
| NEG | 1 |

## 64-bit constants used (87)

- `0x607df48cd69046c`
- `0x8182bd638602b57`
- `0x8828e36caf4f443`
- `0x99854fc49c26a0f`
- `0xa1aa0fa23c421f6`
- `0x12e5dce65ce2d777`
- `0x137e6fcbfb61cccd`
- `0x159190d4d82176b7`
- `0x193fa723df41e0c6`
- `0x1974a44cb29cba29`
- `0x1a3d19fb03fa08ca`
- `0x1d29f1e13880464e`
- `0x1f13877910ec69ad`
- `0x221b7f0b0a0e4ec0`
- `0x2235b638fe58c0b2`
- `0x24c729e1d2158e7f`
- `0x28a3ba8bdf9047a1`
- `0x2ad4aa4b6cd5338b`
- `0x2c28c1a1fc8641c3`
- `0x2d1ca172f4d0a949`
- `0x3048ae1e003b4b1b`
- `0x3065b18566fd4fcf`
- `0x3299916688b4a293`
- `0x3758c0f7d1d08ff9`
- `0x3899797761638d1f`
- `0x3899797761638d20`
- `0x3a749280ed9d0696`
- `0x3bcc973cf05dec03`
- `0x40c1f65f37c76fd3`
- `0x44a5e042a64b88d9`
- `0x467e23da1fdd558d`
- `0x495aacb71d65c65d`
- `0x55d736548b5ad8c7`
- `0x566717223b1d265d`
- `0x5dbc7bf3f8e57a2a`
- `0x5f850d6bd0895722`
- `0x609a4ab21651d09d`
- `0x63b0cbbb3b50a2a4`
- `0x6889cc974c5553a5`
- `0x6a594b89db68c735`
- `0x6a5d84eca75165d9`
- `0x6bb793e7eb5f723e`
- `0x712a9362c64e5b33`
- `0x71cc48066eebaf0d`
- `0x756dddfc2d368fb9`
- `0x75f73c7d39d99e96`
- `0x77269734b32d5191`
- `0x77bf5b0caa4f7648`
- `0x7de204ed4828a956`
- `0x7fb03b05f2bda987`
- `0x8840a4f355b089b8`
- `0x8b010ad67f055bc9`
- `0x8b8dd5ab2516a5dd`
- `0x8e33b7f9911450f4`
- `0x9380bfafa2776aac`
- `0x99f4035e50437af4`
- `0x9b28ac93ac63658d`
- `0x9b4a3262d5b976d1`
- `0x9c4d115918dd762b`
- `0x9ecd5e405c7bbf80`
- `0xa07af2942f76a8de`
- `0xa2d88e1ee9423d26`
- `0xa584dda1621eb326`
- `0xa631e5f03d40ccce`
- `0xa775395768e72299`
- `0xab196975697514bb`
- `0xad0f2b7e57c77b96`
- `0xb473a289d629934f`
- `0xbb5a1fbd59b47727`
- `0xbb9418199d8d4a65`
- `0xc3a11f196711d32b`
- `0xc8a73f082e2f7007`
- `0xca7e826df29e18ab`
- `0xd4a45b293511446d`
- `0xd5a559b5c4dceddd`
- `0xd916698c98a4c5ab`
- `0xda3149d2b62dff51`
- `0xdc9adab717528949`
- `0xddca2d7669a5164b`
- `0xddca49c701a73f4e`
- `0xdde480f4f5f1b141`
- `0xe0ec7886ef139653`
- `0xe5d36e945775d491`
- `0xec819034049e3333`
- `0xf01b2a1eeab288c6`
- `0xf4e627d125bf4f40`
- `0xf7e7d429c79fd4a9`

## Semantic block flow


### Block 1: `PUSH` (1 insn) — 0x141daf25c..0x141daf25c

```asm
141daf25c: push         rbp
```

### Block 2: `STACK_FRAME` (1 insn) — 0x141daf25d..0x141daf25d

```asm
141daf25d: mov          rbp, rsp
```

### Block 3: `SUB` (1 insn) — 0x141daf260..0x141daf260

```asm
141daf260: sub          rsp, 0x108
```

### Block 4: `LOAD_SLOT` (1 insn) — 0x141daf267..0x141daf267

```asm
141daf267: mov          rdi, qword ptr [r12 + 0xf0]
```

### Block 5: `STACK_FRAME` (1 insn) — 0x141daf26f..0x141daf26f

```asm
141daf26f: mov          qword ptr [rbp - 0x48], rdi
```

### Block 6: `LOAD_SLOT` (1 insn) — 0x141daf273..0x141daf273

```asm
141daf273: mov          rsi, qword ptr [r12 + 0x120]
```

### Block 7: `STACK_FRAME` (1 insn) — 0x141daf27b..0x141daf27b

```asm
141daf27b: mov          qword ptr [rbp - 0x60], rsi
```

### Block 8: `LOAD_SLOT` (1 insn) — 0x141daf27f..0x141daf27f

```asm
141daf27f: mov          r15, qword ptr [r12 + 0x198]
```

### Block 9: `LOAD_IMM64` (1 insn) — 0x141daf287..0x141daf287

```asm
141daf287: movabs       r14, 0x3bcc973cf05dec03
```

### Block 10: `XOR` (1 insn) — 0x141daf291..0x141daf291

```asm
141daf291: xor          r14, r15
```

### Block 11: `LOAD_IMM64` (1 insn) — 0x141daf294..0x141daf294

```asm
141daf294: movabs       rax, 0x3899797761638d20
```

### Block 12: `XOR` (1 insn) — 0x141daf29e..0x141daf29e

```asm
141daf29e: xor          edx, edx
```

### Block 13: `CMP` (1 insn) — 0x141daf2a0..0x141daf2a0

```asm
141daf2a0: cmp          r15, rax
```

### Block 14: `SETxx` (1 insn) — 0x141daf2a3..0x141daf2a3

```asm
141daf2a3: setb         dl
```

### Block 15: `STACK_FRAME` (1 insn) — 0x141daf2a6..0x141daf2a6

```asm
141daf2a6: mov          qword ptr [rbp - 0x40], rdx
```

### Block 16: `LOAD_IMM64` (1 insn) — 0x141daf2aa..0x141daf2aa

```asm
141daf2aa: movabs       rax, 0x3899797761638d1f
```

### Block 17: `XOR` (1 insn) — 0x141daf2b4..0x141daf2b4

```asm
141daf2b4: xor          edx, edx
```

### Block 18: `CMP` (1 insn) — 0x141daf2b6..0x141daf2b6

```asm
141daf2b6: cmp          r15, rax
```

### Block 19: `SETxx` (1 insn) — 0x141daf2b9..0x141daf2b9

```asm
141daf2b9: seta         dl
```

### Block 20: `STACK_FRAME` (1 insn) — 0x141daf2bc..0x141daf2bc

```asm
141daf2bc: mov          qword ptr [rbp - 0x80], rdx
```

### Block 21: `LEA` (1 insn) — 0x141daf2c0..0x141daf2c0

```asm
141daf2c0: lea          rax, [rbp - 0x108]
```

### Block 22: `SUB` (1 insn) — 0x141daf2c7..0x141daf2c7

```asm
141daf2c7: sub          rax, rsi
```

### Block 23: `STACK_FRAME` (1 insn) — 0x141daf2ca..0x141daf2ca

```asm
141daf2ca: mov          qword ptr [rbp - 0x18], rax
```

### Block 24: `SUB` (1 insn) — 0x141daf2ce..0x141daf2ce

```asm
141daf2ce: sub          rax, r14
```

### Block 25: `LOAD_IMM64` (1 insn) — 0x141daf2d1..0x141daf2d1

```asm
141daf2d1: movabs       rcx, 0x8182bd638602b57
```

### Block 26: `ADD` (1 insn) — 0x141daf2db..0x141daf2db

```asm
141daf2db: add          rcx, rax
```

### Block 27: `MUL` (1 insn) — 0x141daf2de..0x141daf2de

```asm
141daf2de: imul         rcx, rdx
```

### Block 28: `ADD` (2 insn) — 0x141daf2e2..0x141daf2e5

```asm
141daf2e2: add          r14, rsi
141daf2e5: add          r14, rcx
```

### Block 29: `MOVZX` (1 insn) — 0x141daf2e8..0x141daf2e8

```asm
141daf2e8: movzx        ecx, dil
```

### Block 30: `LOAD_IMM64` (1 insn) — 0x141daf2ec..0x141daf2ec

```asm
141daf2ec: movabs       rax, 0x77269734b32d5191
```

### Block 31: `MOV` (2 insn) — 0x141daf2f6..0x141daf2f9

```asm
141daf2f6: mov          rdx, rcx
141daf2f9: mov          r9, rcx
```

### Block 32: `XOR` (1 insn) — 0x141daf2fc..0x141daf2fc

```asm
141daf2fc: xor          rdx, rax
```

### Block 33: `MUL` (1 insn) — 0x141daf2ff..0x141daf2ff

```asm
141daf2ff: imul         rdx, rax
```

### Block 34: `MOV` (1 insn) — 0x141daf303..0x141daf303

```asm
141daf303: mov          rcx, rdx
```

### Block 35: `SHIFT` (1 insn) — 0x141daf306..0x141daf306

```asm
141daf306: shr          rcx, 0x3c
```

### Block 36: `MOV` (1 insn) — 0x141daf30a..0x141daf30a

```asm
141daf30a: mov          r8, rdx
```

### Block 37: `SHIFT` (2 insn) — 0x141daf30d..0x141daf311

```asm
141daf30d: shr          r8, 0x20
141daf311: shr          r8, cl
```

### Block 38: `LOAD_IMM64` (1 insn) — 0x141daf314..0x141daf314

```asm
141daf314: movabs       rsi, 0x9b4a3262d5b976d1
```

### Block 39: `MOV` (1 insn) — 0x141daf31e..0x141daf31e

```asm
141daf31e: mov          rdi, r9
```

### Block 40: `XOR` (1 insn) — 0x141daf321..0x141daf321

```asm
141daf321: xor          rdi, rsi
```

### Block 41: `MUL` (1 insn) — 0x141daf324..0x141daf324

```asm
141daf324: imul         rdi, rsi
```

### Block 42: `MOV` (1 insn) — 0x141daf328..0x141daf328

```asm
141daf328: mov          rcx, rdi
```

### Block 43: `SHIFT` (1 insn) — 0x141daf32b..0x141daf32b

```asm
141daf32b: shr          rcx, 0x3c
```

### Block 44: `MOV` (1 insn) — 0x141daf32f..0x141daf32f

```asm
141daf32f: mov          r10, rdi
```

### Block 45: `SHIFT` (2 insn) — 0x141daf332..0x141daf336

```asm
141daf332: shr          r10, 0x20
141daf336: shr          r10, cl
```

### Block 46: `XOR` (1 insn) — 0x141daf339..0x141daf339

```asm
141daf339: xor          r8, rdx
```

### Block 47: `MUL` (1 insn) — 0x141daf33c..0x141daf33c

```asm
141daf33c: imul         r8, rax
```

### Block 48: `XOR` (1 insn) — 0x141daf340..0x141daf340

```asm
141daf340: xor          r10, rdi
```

### Block 49: `MOV` (1 insn) — 0x141daf343..0x141daf343

```asm
141daf343: mov          eax, r15d
```

### Block 50: `XOR` (1 insn) — 0x141daf346..0x141daf346

```asm
141daf346: xor          al, 0x5c
```

### Block 51: `ADD` (1 insn) — 0x141daf348..0x141daf348

```asm
141daf348: add          al, 0xa7
```

### Block 52: `STACK_FRAME` (1 insn) — 0x141daf34a..0x141daf34a

```asm
141daf34a: mov          byte ptr [rbp - 1], al
```

### Block 53: `MUL` (1 insn) — 0x141daf34d..0x141daf34d

```asm
141daf34d: imul         r10, rsi
```

### Block 54: `XOR` (1 insn) — 0x141daf351..0x141daf351

```asm
141daf351: xor          r10, r8
```

### Block 55: `LOAD_IMM64` (1 insn) — 0x141daf354..0x141daf354

```asm
141daf354: movabs       rax, 0x3048ae1e003b4b1b
```

### Block 56: `XOR` (2 insn) — 0x141daf35e..0x141daf360

```asm
141daf35e: xor          ecx, ecx
141daf360: xor          rax, r10
```

### Block 57: `STACK_FRAME` (1 insn) — 0x141daf363..0x141daf363

```asm
141daf363: mov          qword ptr [rbp - 0x38], rax
```

### Block 58: `SETxx` (1 insn) — 0x141daf367..0x141daf367

```asm
141daf367: setne        cl
```

### Block 59: `STACK_FRAME` (1 insn) — 0x141daf36a..0x141daf36a

```asm
141daf36a: mov          qword ptr [rbp - 0x20], rcx
```

### Block 60: `LOAD_IMM64` (1 insn) — 0x141daf36e..0x141daf36e

```asm
141daf36e: movabs       rax, 0x495aacb71d65c65d
```

### Block 61: `STACK_FRAME` (1 insn) — 0x141daf378..0x141daf378

```asm
141daf378: mov          qword ptr [rbp - 0x10], r9
```

### Block 62: `MOV` (1 insn) — 0x141daf37c..0x141daf37c

```asm
141daf37c: mov          rdx, r9
```

### Block 63: `XOR` (1 insn) — 0x141daf37f..0x141daf37f

```asm
141daf37f: xor          rdx, rax
```

### Block 64: `MUL` (1 insn) — 0x141daf382..0x141daf382

```asm
141daf382: imul         rdx, rax
```

### Block 65: `MOV` (1 insn) — 0x141daf386..0x141daf386

```asm
141daf386: mov          rcx, rdx
```

### Block 66: `SHIFT` (1 insn) — 0x141daf389..0x141daf389

```asm
141daf389: shr          rcx, 0x3c
```

### Block 67: `MOV` (1 insn) — 0x141daf38d..0x141daf38d

```asm
141daf38d: mov          rsi, rdx
```

### Block 68: `SHIFT` (2 insn) — 0x141daf390..0x141daf394

```asm
141daf390: shr          rsi, 0x20
141daf394: shr          rsi, cl
```

### Block 69: `XOR` (1 insn) — 0x141daf397..0x141daf397

```asm
141daf397: xor          rsi, rdx
```

### Block 70: `MUL` (1 insn) — 0x141daf39a..0x141daf39a

```asm
141daf39a: imul         rsi, rax
```

### Block 71: `STACK_FRAME` (1 insn) — 0x141daf39e..0x141daf39e

```asm
141daf39e: mov          qword ptr [rbp - 0xf0], r8
```

### Block 72: `XOR` (1 insn) — 0x141daf3a5..0x141daf3a5

```asm
141daf3a5: xor          rsi, r8
```

### Block 73: `LOAD_IMM64` (1 insn) — 0x141daf3a8..0x141daf3a8

```asm
141daf3a8: movabs       rax, 0x159190d4d82176b7
```

### Block 74: `XOR` (2 insn) — 0x141daf3b2..0x141daf3b4

```asm
141daf3b2: xor          ecx, ecx
141daf3b4: xor          rax, rsi
```

### Block 75: `STACK_FRAME` (1 insn) — 0x141daf3b7..0x141daf3b7

```asm
141daf3b7: mov          qword ptr [rbp - 0x30], rax
```

### Block 76: `SETxx` (1 insn) — 0x141daf3bb..0x141daf3bb

```asm
141daf3bb: setne        cl
```

### Block 77: `STACK_FRAME` (1 insn) — 0x141daf3be..0x141daf3be

```asm
141daf3be: mov          qword ptr [rbp - 0x50], rcx
```

### Block 78: `LOAD_IMM64` (1 insn) — 0x141daf3c2..0x141daf3c2

```asm
141daf3c2: movabs       rax, 0x2ad4aa4b6cd5338b
```

### Block 79: `MOV` (1 insn) — 0x141daf3cc..0x141daf3cc

```asm
141daf3cc: mov          rdx, r9
```

### Block 80: `XOR` (1 insn) — 0x141daf3cf..0x141daf3cf

```asm
141daf3cf: xor          rdx, rax
```

### Block 81: `MUL` (1 insn) — 0x141daf3d2..0x141daf3d2

```asm
141daf3d2: imul         rdx, rax
```

### Block 82: `MOV` (1 insn) — 0x141daf3d6..0x141daf3d6

```asm
141daf3d6: mov          rcx, rdx
```

### Block 83: `SHIFT` (1 insn) — 0x141daf3d9..0x141daf3d9

```asm
141daf3d9: shr          rcx, 0x3c
```

### Block 84: `MOV` (1 insn) — 0x141daf3dd..0x141daf3dd

```asm
141daf3dd: mov          rdi, rdx
```

### Block 85: `SHIFT` (2 insn) — 0x141daf3e0..0x141daf3e4

```asm
141daf3e0: shr          rdi, 0x20
141daf3e4: shr          rdi, cl
```

### Block 86: `XOR` (1 insn) — 0x141daf3e7..0x141daf3e7

```asm
141daf3e7: xor          rdi, rdx
```

### Block 87: `MUL` (1 insn) — 0x141daf3ea..0x141daf3ea

```asm
141daf3ea: imul         rdi, rax
```

### Block 88: `XOR` (1 insn) — 0x141daf3ee..0x141daf3ee

```asm
141daf3ee: xor          rdi, r8
```

### Block 89: `LOAD_IMM64` (1 insn) — 0x141daf3f1..0x141daf3f1

```asm
141daf3f1: movabs       rax, 0x1a3d19fb03fa08ca
```

### Block 90: `XOR` (2 insn) — 0x141daf3fb..0x141daf3fd

```asm
141daf3fb: xor          ecx, ecx
141daf3fd: xor          r11d, r11d
```

### Block 91: `CMP` (1 insn) — 0x141daf400..0x141daf400

```asm
141daf400: cmp          rdi, rax
```

### Block 92: `SETxx` (1 insn) — 0x141daf403..0x141daf403

```asm
141daf403: sete         cl
```

### Block 93: `STACK_FRAME` (1 insn) — 0x141daf406..0x141daf406

```asm
141daf406: mov          qword ptr [rbp - 0x28], rcx
```

### Block 94: `SETxx` (1 insn) — 0x141daf40a..0x141daf40a

```asm
141daf40a: setne        r11b
```

### Block 95: `LOAD_IMM64` (1 insn) — 0x141daf40e..0x141daf40e

```asm
141daf40e: movabs       rax, 0x756dddfc2d368fb9
```

### Block 96: `XOR` (1 insn) — 0x141daf418..0x141daf418

```asm
141daf418: xor          r13d, r13d
```

### Block 97: `CMP` (1 insn) — 0x141daf41b..0x141daf41b

```asm
141daf41b: cmp          r15, rax
```

### Block 98: `SETxx` (1 insn) — 0x141daf41e..0x141daf41e

```asm
141daf41e: seta         r13b
```

### Block 99: `LOAD_SLOT` (1 insn) — 0x141daf422..0x141daf422

```asm
141daf422: mov          rcx, qword ptr [r12 + 0x170]
```

### Block 100: `LOAD_IMM64` (1 insn) — 0x141daf42a..0x141daf42a

```asm
141daf42a: movabs       rax, 0xd5a559b5c4dceddd
```

### Block 101: `MOV` (2 insn) — 0x141daf434..0x141daf437

```asm
141daf434: mov          rdx, rcx
141daf437: mov          rsi, rcx
```

### Block 102: `XOR` (1 insn) — 0x141daf43a..0x141daf43a

```asm
141daf43a: xor          rdx, rax
```

### Block 103: `MUL` (1 insn) — 0x141daf43d..0x141daf43d

```asm
141daf43d: imul         rdx, rax
```

### Block 104: `MOV` (1 insn) — 0x141daf441..0x141daf441

```asm
141daf441: mov          rcx, rdx
```

### Block 105: `SHIFT` (1 insn) — 0x141daf444..0x141daf444

```asm
141daf444: shr          rcx, 0x3c
```

### Block 106: `MOV` (1 insn) — 0x141daf448..0x141daf448

```asm
141daf448: mov          r8, rdx
```

### Block 107: `SHIFT` (2 insn) — 0x141daf44b..0x141daf44f

```asm
141daf44b: shr          r8, 0x20
141daf44f: shr          r8, cl
```

### Block 108: `LOAD_IMM64` (1 insn) — 0x141daf452..0x141daf452

```asm
141daf452: movabs       rdi, 0xa775395768e72299
```

### Block 109: `MOV` (1 insn) — 0x141daf45c..0x141daf45c

```asm
141daf45c: mov          r10, rsi
```

### Block 110: `XOR` (1 insn) — 0x141daf45f..0x141daf45f

```asm
141daf45f: xor          r10, rdi
```

### Block 111: `MUL` (1 insn) — 0x141daf462..0x141daf462

```asm
141daf462: imul         r10, rdi
```

### Block 112: `MOV` (1 insn) — 0x141daf466..0x141daf466

```asm
141daf466: mov          rcx, r10
```

### Block 113: `SHIFT` (1 insn) — 0x141daf469..0x141daf469

```asm
141daf469: shr          rcx, 0x3c
```

### Block 114: `STORE_SLOT` (2 insn) — 0x141daf46d..0x141daf471

```asm
141daf46d: mov          qword ptr [rbp - 0x70], r12
141daf471: mov          r12, r10
```

### Block 115: `SHIFT` (2 insn) — 0x141daf474..0x141daf478

```asm
141daf474: shr          r12, 0x20
141daf478: shr          r12, cl
```

### Block 116: `XOR` (1 insn) — 0x141daf47b..0x141daf47b

```asm
141daf47b: xor          r8, rdx
```

### Block 117: `MUL` (1 insn) — 0x141daf47e..0x141daf47e

```asm
141daf47e: imul         r8, rax
```

### Block 118: `XOR` (1 insn) — 0x141daf482..0x141daf482

```asm
141daf482: xor          r12, r10
```

### Block 119: `MUL` (1 insn) — 0x141daf485..0x141daf485

```asm
141daf485: imul         r12, rdi
```

### Block 120: `XOR` (1 insn) — 0x141daf489..0x141daf489

```asm
141daf489: xor          r12, r8
```

### Block 121: `LOAD_IMM64` (1 insn) — 0x141daf48c..0x141daf48c

```asm
141daf48c: movabs       rax, 0x193fa723df41e0c6
```

### Block 122: `XOR` (1 insn) — 0x141daf496..0x141daf496

```asm
141daf496: xor          rax, r12
```

### Block 123: `LOAD_IMM64` (1 insn) — 0x141daf499..0x141daf499

```asm
141daf499: movabs       rdx, 0x9c4d115918dd762b
```

### Block 124: `STACK_FRAME` (1 insn) — 0x141daf4a3..0x141daf4a3

```asm
141daf4a3: mov          qword ptr [rbp - 0x88], rsi
```

### Block 125: `MOV` (1 insn) — 0x141daf4aa..0x141daf4aa

```asm
141daf4aa: mov          rdi, rsi
```

### Block 126: `XOR` (1 insn) — 0x141daf4ad..0x141daf4ad

```asm
141daf4ad: xor          rdi, rdx
```

### Block 127: `MUL` (1 insn) — 0x141daf4b0..0x141daf4b0

```asm
141daf4b0: imul         rdi, rdx
```

### Block 128: `MOV` (1 insn) — 0x141daf4b4..0x141daf4b4

```asm
141daf4b4: mov          rcx, rdi
```

### Block 129: `SHIFT` (1 insn) — 0x141daf4b7..0x141daf4b7

```asm
141daf4b7: shr          rcx, 0x3c
```

### Block 130: `MOV` (1 insn) — 0x141daf4bb..0x141daf4bb

```asm
141daf4bb: mov          r10, rdi
```

### Block 131: `SHIFT` (2 insn) — 0x141daf4be..0x141daf4c2

```asm
141daf4be: shr          r10, 0x20
141daf4c2: shr          r10, cl
```

### Block 132: `XOR` (1 insn) — 0x141daf4c5..0x141daf4c5

```asm
141daf4c5: xor          r10, rdi
```

### Block 133: `MUL` (1 insn) — 0x141daf4c8..0x141daf4c8

```asm
141daf4c8: imul         r10, rdx
```

### Block 134: `STACK_FRAME` (1 insn) — 0x141daf4cc..0x141daf4cc

```asm
141daf4cc: mov          qword ptr [rbp - 0x98], r8
```

### Block 135: `XOR` (1 insn) — 0x141daf4d3..0x141daf4d3

```asm
141daf4d3: xor          r10, r8
```

### Block 136: `LOAD_IMM64` (1 insn) — 0x141daf4d6..0x141daf4d6

```asm
141daf4d6: movabs       rcx, 0x99854fc49c26a0f
```

### Block 137: `XOR` (1 insn) — 0x141daf4e0..0x141daf4e0

```asm
141daf4e0: xor          rcx, r10
```

### Block 138: `MOV` (1 insn) — 0x141daf4e3..0x141daf4e3

```asm
141daf4e3: mov          edx, r15d
```

### Block 139: `AND` (1 insn) — 0x141daf4e6..0x141daf4e6

```asm
141daf4e6: and          edx, r13d
```

### Block 140: `STACK_FRAME` (1 insn) — 0x141daf4e9..0x141daf4e9

```asm
141daf4e9: mov          qword ptr [rbp - 0x58], rdx
```

### Block 141: `OR` (1 insn) — 0x141daf4ed..0x141daf4ed

```asm
141daf4ed: or           rcx, rax
```

### Block 142: `SETxx` (1 insn) — 0x141daf4f0..0x141daf4f0

```asm
141daf4f0: sete         al
```

### Block 143: `LOAD_IMM64` (1 insn) — 0x141daf4f3..0x141daf4f3

```asm
141daf4f3: movabs       rdx, 0xdc9adab717528949
```

### Block 144: `MOV` (1 insn) — 0x141daf4fd..0x141daf4fd

```asm
141daf4fd: mov          rdi, rsi
```

### Block 145: `XOR` (1 insn) — 0x141daf500..0x141daf500

```asm
141daf500: xor          rdi, rdx
```

### Block 146: `MUL` (1 insn) — 0x141daf503..0x141daf503

```asm
141daf503: imul         rdi, rdx
```

### Block 147: `MOV` (1 insn) — 0x141daf507..0x141daf507

```asm
141daf507: mov          rcx, rdi
```

### Block 148: `SHIFT` (1 insn) — 0x141daf50a..0x141daf50a

```asm
141daf50a: shr          rcx, 0x3c
```

### Block 149: `MOV` (1 insn) — 0x141daf50e..0x141daf50e

```asm
141daf50e: mov          r10, rdi
```

### Block 150: `SHIFT` (2 insn) — 0x141daf511..0x141daf515

```asm
141daf511: shr          r10, 0x20
141daf515: shr          r10, cl
```

### Block 151: `XOR` (1 insn) — 0x141daf518..0x141daf518

```asm
141daf518: xor          r10, rdi
```

### Block 152: `MUL` (1 insn) — 0x141daf51b..0x141daf51b

```asm
141daf51b: imul         r10, rdx
```

### Block 153: `AND` (1 insn) — 0x141daf51f..0x141daf51f

```asm
141daf51f: and          al, r13b
```

### Block 154: `XOR` (1 insn) — 0x141daf522..0x141daf522

```asm
141daf522: xor          r10, r8
```

### Block 155: `LOAD_IMM64` (1 insn) — 0x141daf525..0x141daf525

```asm
141daf525: movabs       rcx, 0x28a3ba8bdf9047a1
```

### Block 156: `CMP` (1 insn) — 0x141daf52f..0x141daf52f

```asm
141daf52f: cmp          r10, rcx
```

### Block 157: `MOV` (1 insn) — 0x141daf532..0x141daf532

```asm
141daf532: mov          ebx, 0
```

### Block 158: `SETxx` (1 insn) — 0x141daf537..0x141daf537

```asm
141daf537: sete         bl
```

### Block 159: `MOVZX` (1 insn) — 0x141daf53a..0x141daf53a

```asm
141daf53a: movzx        eax, al
```

### Block 160: `AND` (1 insn) — 0x141daf53d..0x141daf53d

```asm
141daf53d: and          ebx, eax
```

### Block 161: `STACK_FRAME` (1 insn) — 0x141daf53f..0x141daf53f

```asm
141daf53f: mov          qword ptr [rbp - 0x78], rbx
```

### Block 162: `LOAD_IMM64` (1 insn) — 0x141daf543..0x141daf543

```asm
141daf543: movabs       rax, 0x7fb03b05f2bda987
```

### Block 163: `CMP` (1 insn) — 0x141daf54d..0x141daf54d

```asm
141daf54d: cmp          r15, rax
```

### Block 164: `SETxx` (1 insn) — 0x141daf550..0x141daf550

```asm
141daf550: seta         r10b
```

### Block 165: `LOAD_IMM64` (1 insn) — 0x141daf554..0x141daf554

```asm
141daf554: movabs       r8, 0x3299916688b4a293
```

### Block 166: `STACK_FRAME` (1 insn) — 0x141daf55e..0x141daf55e

```asm
141daf55e: mov          r9, qword ptr [rbp - 0x48]
```

### Block 167: `STORE_SLOT` (1 insn) — 0x141daf562..0x141daf562

```asm
141daf562: mov          r12, r9
```

### Block 168: `XOR` (1 insn) — 0x141daf565..0x141daf565

```asm
141daf565: xor          r12, r8
```

### Block 169: `MUL` (1 insn) — 0x141daf568..0x141daf568

```asm
141daf568: imul         r12, r8
```

### Block 170: `STORE_SLOT` (1 insn) — 0x141daf56c..0x141daf56c

```asm
141daf56c: mov          rcx, r12
```

### Block 171: `SHIFT` (1 insn) — 0x141daf56f..0x141daf56f

```asm
141daf56f: shr          rcx, 0x3c
```

### Block 172: `STORE_SLOT` (1 insn) — 0x141daf573..0x141daf573

```asm
141daf573: mov          rax, r12
```

### Block 173: `SHIFT` (2 insn) — 0x141daf576..0x141daf57a

```asm
141daf576: shr          rax, 0x20
141daf57a: shr          rax, cl
```

### Block 174: `LOAD_IMM64` (1 insn) — 0x141daf57d..0x141daf57d

```asm
141daf57d: movabs       rsi, 0x8b8dd5ab2516a5dd
```

### Block 175: `MOV` (1 insn) — 0x141daf587..0x141daf587

```asm
141daf587: mov          rdx, r9
```

### Block 176: `XOR` (1 insn) — 0x141daf58a..0x141daf58a

```asm
141daf58a: xor          rdx, rsi
```

### Block 177: `MUL` (1 insn) — 0x141daf58d..0x141daf58d

```asm
141daf58d: imul         rdx, rsi
```

### Block 178: `MOV` (1 insn) — 0x141daf591..0x141daf591

```asm
141daf591: mov          rcx, rdx
```

### Block 179: `SHIFT` (1 insn) — 0x141daf594..0x141daf594

```asm
141daf594: shr          rcx, 0x3c
```

### Block 180: `MOV` (1 insn) — 0x141daf598..0x141daf598

```asm
141daf598: mov          rdi, rdx
```

### Block 181: `SHIFT` (2 insn) — 0x141daf59b..0x141daf59f

```asm
141daf59b: shr          rdi, 0x20
141daf59f: shr          rdi, cl
```

### Block 182: `XOR` (1 insn) — 0x141daf5a2..0x141daf5a2

```asm
141daf5a2: xor          rax, r12
```

### Block 183: `MUL` (1 insn) — 0x141daf5a5..0x141daf5a5

```asm
141daf5a5: imul         rax, r8
```

### Block 184: `XOR` (1 insn) — 0x141daf5a9..0x141daf5a9

```asm
141daf5a9: xor          rdi, rdx
```

### Block 185: `MUL` (1 insn) — 0x141daf5ac..0x141daf5ac

```asm
141daf5ac: imul         rdi, rsi
```

### Block 186: `XOR` (1 insn) — 0x141daf5b0..0x141daf5b0

```asm
141daf5b0: xor          rax, rdi
```

### Block 187: `MOV` (1 insn) — 0x141daf5b3..0x141daf5b3

```asm
141daf5b3: mov          r8, rdi
```

### Block 188: `LOAD_IMM64` (1 insn) — 0x141daf5b6..0x141daf5b6

```asm
141daf5b6: movabs       rdx, 0x40c1f65f37c76fd3
```

### Block 189: `XOR` (1 insn) — 0x141daf5c0..0x141daf5c0

```asm
141daf5c0: xor          rdx, rax
```

### Block 190: `LOAD_IMM64` (1 insn) — 0x141daf5c3..0x141daf5c3

```asm
141daf5c3: movabs       rax, 0x1974a44cb29cba29
```

### Block 191: `MOV` (1 insn) — 0x141daf5cd..0x141daf5cd

```asm
141daf5cd: mov          rsi, r9
```

### Block 192: `XOR` (1 insn) — 0x141daf5d0..0x141daf5d0

```asm
141daf5d0: xor          rsi, rax
```

### Block 193: `MUL` (1 insn) — 0x141daf5d3..0x141daf5d3

```asm
141daf5d3: imul         rsi, rax
```

### Block 194: `MOV` (1 insn) — 0x141daf5d7..0x141daf5d7

```asm
141daf5d7: mov          rcx, rsi
```

### Block 195: `SHIFT` (1 insn) — 0x141daf5da..0x141daf5da

```asm
141daf5da: shr          rcx, 0x3c
```

### Block 196: `MOV` (1 insn) — 0x141daf5de..0x141daf5de

```asm
141daf5de: mov          rdi, rsi
```

### Block 197: `SHIFT` (2 insn) — 0x141daf5e1..0x141daf5e5

```asm
141daf5e1: shr          rdi, 0x20
141daf5e5: shr          rdi, cl
```

### Block 198: `XOR` (1 insn) — 0x141daf5e8..0x141daf5e8

```asm
141daf5e8: xor          rdi, rsi
```

### Block 199: `MUL` (1 insn) — 0x141daf5eb..0x141daf5eb

```asm
141daf5eb: imul         rdi, rax
```

### Block 200: `XOR` (1 insn) — 0x141daf5ef..0x141daf5ef

```asm
141daf5ef: xor          rdi, r8
```

### Block 201: `STACK_FRAME` (1 insn) — 0x141daf5f2..0x141daf5f2

```asm
141daf5f2: mov          qword ptr [rbp - 0xb8], r8
```

### Block 202: `LOAD_IMM64` (1 insn) — 0x141daf5f9..0x141daf5f9

```asm
141daf5f9: movabs       rcx, 0xda3149d2b62dff51
```

### Block 203: `XOR` (1 insn) — 0x141daf603..0x141daf603

```asm
141daf603: xor          rcx, rdi
```

### Block 204: `MOV` (1 insn) — 0x141daf606..0x141daf606

```asm
141daf606: mov          eax, r15d
```

### Block 205: `AND` (1 insn) — 0x141daf609..0x141daf609

```asm
141daf609: and          al, r10b
```

### Block 206: `OR` (1 insn) — 0x141daf60c..0x141daf60c

```asm
141daf60c: or           rcx, rdx
```

### Block 207: `SETxx` (1 insn) — 0x141daf60f..0x141daf60f

```asm
141daf60f: sete         dl
```

### Block 208: `LOAD_IMM64` (1 insn) — 0x141daf612..0x141daf612

```asm
141daf612: movabs       rsi, 0x566717223b1d265d
```

### Block 209: `XOR` (1 insn) — 0x141daf61c..0x141daf61c

```asm
141daf61c: xor          r9, rsi
```

### Block 210: `MUL` (1 insn) — 0x141daf61f..0x141daf61f

```asm
141daf61f: imul         r9, rsi
```

### Block 211: `MOV` (1 insn) — 0x141daf623..0x141daf623

```asm
141daf623: mov          rcx, r9
```

### Block 212: `SHIFT` (1 insn) — 0x141daf626..0x141daf626

```asm
141daf626: shr          rcx, 0x3c
```

### Block 213: `STORE_SLOT` (1 insn) — 0x141daf62a..0x141daf62a

```asm
141daf62a: mov          r12, r9
```

### Block 214: `SHIFT` (2 insn) — 0x141daf62d..0x141daf631

```asm
141daf62d: shr          r12, 0x20
141daf631: shr          r12, cl
```

### Block 215: `XOR` (1 insn) — 0x141daf634..0x141daf634

```asm
141daf634: xor          r12, r9
```

### Block 216: `MUL` (1 insn) — 0x141daf637..0x141daf637

```asm
141daf637: imul         r12, rsi
```

### Block 217: `AND` (1 insn) — 0x141daf63b..0x141daf63b

```asm
141daf63b: and          dl, r10b
```

### Block 218: `XOR` (1 insn) — 0x141daf63e..0x141daf63e

```asm
141daf63e: xor          r12, r8
```

### Block 219: `LOAD_IMM64` (1 insn) — 0x141daf641..0x141daf641

```asm
141daf641: movabs       rcx, 0x467e23da1fdd558d
```

### Block 220: `CMP` (1 insn) — 0x141daf64b..0x141daf64b

```asm
141daf64b: cmp          r12, rcx
```

### Block 221: `MOV` (1 insn) — 0x141daf64e..0x141daf64e

```asm
141daf64e: mov          esi, 0
```

### Block 222: `SETxx` (1 insn) — 0x141daf653..0x141daf653

```asm
141daf653: sete         sil
```

### Block 223: `MOVZX` (1 insn) — 0x141daf657..0x141daf657

```asm
141daf657: movzx        ecx, dl
```

### Block 224: `AND` (1 insn) — 0x141daf65a..0x141daf65a

```asm
141daf65a: and          esi, ecx
```

### Block 225: `STACK_FRAME` (1 insn) — 0x141daf65c..0x141daf65c

```asm
141daf65c: mov          qword ptr [rbp - 0x90], rsi
```

### Block 226: `OR` (1 insn) — 0x141daf663..0x141daf663

```asm
141daf663: or           r11, qword ptr [rbp - 0x20]
```

### Block 227: `STACK_FRAME` (1 insn) — 0x141daf667..0x141daf667

```asm
141daf667: mov          rcx, qword ptr [rbp - 0x50]
```

### Block 228: `OR` (1 insn) — 0x141daf66b..0x141daf66b

```asm
141daf66b: or           rcx, r11
```

### Block 229: `MOVZX` (1 insn) — 0x141daf66e..0x141daf66e

```asm
141daf66e: movzx        eax, al
```

### Block 230: `STACK_FRAME` (1 insn) — 0x141daf671..0x141daf671

```asm
141daf671: mov          qword ptr [rbp - 0x20], rax
```

### Block 231: `OR` (1 insn) — 0x141daf675..0x141daf675

```asm
141daf675: or           rax, qword ptr [rbp - 0x58]
```

### Block 232: `STACK_FRAME` (1 insn) — 0x141daf679..0x141daf679

```asm
141daf679: mov          qword ptr [rbp - 0xe0], rax
```

### Block 233: `STORE_SLOT` (1 insn) — 0x141daf680..0x141daf680

```asm
141daf680: mov          r12, qword ptr [rbp - 0x40]
```

### Block 234: `OR` (2 insn) — 0x141daf684..0x141daf687

```asm
141daf684: or           rax, r12
141daf687: or           rbx, rsi
```

### Block 235: `STACK_FRAME` (1 insn) — 0x141daf68a..0x141daf68a

```asm
141daf68a: mov          qword ptr [rbp - 0xd8], rbx
```

### Block 236: `OR` (1 insn) — 0x141daf691..0x141daf691

```asm
141daf691: or           rax, rbx
```

### Block 237: `STACK_FRAME` (1 insn) — 0x141daf694..0x141daf694

```asm
141daf694: mov          qword ptr [rbp - 0xc8], rax
```

### Block 238: `OR` (1 insn) — 0x141daf69b..0x141daf69b

```asm
141daf69b: or           rcx, rax
```

### Block 239: `STACK_FRAME` (1 insn) — 0x141daf69e..0x141daf69e

```asm
141daf69e: mov          qword ptr [rbp - 0x50], rcx
```

### Block 240: `LOAD_IMM64` (1 insn) — 0x141daf6a2..0x141daf6a2

```asm
141daf6a2: movabs       rax, 0x221b7f0b0a0e4ec0
```

### Block 241: `MUL` (1 insn) — 0x141daf6ac..0x141daf6ac

```asm
141daf6ac: imul         rax, rcx
```

### Block 242: `LOAD_IMM64` (1 insn) — 0x141daf6b0..0x141daf6b0

```asm
141daf6b0: movabs       rcx, 0xdde480f4f5f1b141
```

### Block 243: `ADD` (1 insn) — 0x141daf6ba..0x141daf6ba

```asm
141daf6ba: add          rcx, rax
```

### Block 244: `STACK_FRAME` (1 insn) — 0x141daf6bd..0x141daf6bd

```asm
141daf6bd: mov          rax, qword ptr [rbp - 0x70]
```

### Block 245: `MUL` (1 insn) — 0x141daf6c1..0x141daf6c1

```asm
141daf6c1: imul         rcx, qword ptr [rax + 0x30]
```

### Block 246: `STACK_FRAME` (1 insn) — 0x141daf6c6..0x141daf6c6

```asm
141daf6c6: mov          qword ptr [rbp - 0xb0], rcx
```

### Block 247: `LOAD_IMM64` (1 insn) — 0x141daf6cd..0x141daf6cd

```asm
141daf6cd: movabs       rcx, 0x137e6fcbfb61cccd
```

### Block 248: `ADD` (1 insn) — 0x141daf6d7..0x141daf6d7

```asm
141daf6d7: add          rcx, qword ptr [rax + 0x88]
```

### Block 249: `STACK_FRAME` (1 insn) — 0x141daf6de..0x141daf6de

```asm
141daf6de: mov          qword ptr [rbp - 0xc0], rcx
```

### Block 250: `MOV` (1 insn) — 0x141daf6e5..0x141daf6e5

```asm
141daf6e5: mov          rcx, qword ptr [rax]
```

### Block 251: `STACK_FRAME` (1 insn) — 0x141daf6e8..0x141daf6e8

```asm
141daf6e8: mov          qword ptr [rbp - 0xa0], rcx
```

### Block 252: `MOV` (1 insn) — 0x141daf6ef..0x141daf6ef

```asm
141daf6ef: mov          rcx, qword ptr [rax + 0x50]
```

### Block 253: `STACK_FRAME` (1 insn) — 0x141daf6f3..0x141daf6f3

```asm
141daf6f3: mov          qword ptr [rbp - 0xa8], rcx
```

### Block 254: `MOV` (1 insn) — 0x141daf6fa..0x141daf6fa

```asm
141daf6fa: mov          rcx, qword ptr [rax + 0xc0]
```

### Block 255: `STACK_FRAME` (1 insn) — 0x141daf701..0x141daf701

```asm
141daf701: mov          qword ptr [rbp - 0xf8], rcx
```

### Block 256: `MOV` (1 insn) — 0x141daf708..0x141daf708

```asm
141daf708: mov          rcx, qword ptr [rax + 0xf8]
```

### Block 257: `STACK_FRAME` (1 insn) — 0x141daf70f..0x141daf70f

```asm
141daf70f: mov          qword ptr [rbp - 0xd0], rcx
```

### Block 258: `MOV` (1 insn) — 0x141daf716..0x141daf716

```asm
141daf716: mov          rcx, qword ptr [rax + 0x100]
```

### Block 259: `STACK_FRAME` (1 insn) — 0x141daf71d..0x141daf71d

```asm
141daf71d: mov          qword ptr [rbp - 0xe8], rcx
```

### Block 260: `LOAD_IMM64` (1 insn) — 0x141daf724..0x141daf724

```asm
141daf724: movabs       rax, 0xf7e7d429c79fd4a9
```

### Block 261: `STACK_FRAME` (1 insn) — 0x141daf72e..0x141daf72e

```asm
141daf72e: mov          cl, byte ptr [rbp - 1]
```

### Block 262: `MOV` (1 insn) — 0x141daf731..0x141daf731

```asm
141daf731: mov          byte ptr [rax + r14], cl
```

### Block 263: `LOAD_IMM64` (1 insn) — 0x141daf735..0x141daf735

```asm
141daf735: movabs       rax, 0xbb9418199d8d4a65
```

### Block 264: `XOR` (1 insn) — 0x141daf73f..0x141daf73f

```asm
141daf73f: xor          rax, r15
```

### Block 265: `STACK_FRAME` (1 insn) — 0x141daf742..0x141daf742

```asm
141daf742: mov          r10, qword ptr [rbp - 0x18]
```

### Block 266: `MOV` (1 insn) — 0x141daf746..0x141daf746

```asm
141daf746: mov          rcx, r10
```

### Block 267: `SUB` (1 insn) — 0x141daf749..0x141daf749

```asm
141daf749: sub          rcx, rax
```

### Block 268: `LOAD_IMM64` (1 insn) — 0x141daf74c..0x141daf74c

```asm
141daf74c: movabs       rdx, 0x8840a4f355b089b8
```

### Block 269: `ADD` (1 insn) — 0x141daf756..0x141daf756

```asm
141daf756: add          rdx, rcx
```

### Block 270: `MUL` (1 insn) — 0x141daf759..0x141daf759

```asm
141daf759: imul         rdx, qword ptr [rbp - 0x80]
```

### Block 271: `STACK_FRAME` (1 insn) — 0x141daf75e..0x141daf75e

```asm
141daf75e: mov          r9, qword ptr [rbp - 0x60]
```

### Block 272: `ADD` (2 insn) — 0x141daf762..0x141daf765

```asm
141daf762: add          rax, r9
141daf765: add          rax, rdx
```

### Block 273: `MOV` (1 insn) — 0x141daf768..0x141daf768

```asm
141daf768: mov          ecx, r15d
```

### Block 274: `XOR` (1 insn) — 0x141daf76b..0x141daf76b

```asm
141daf76b: xor          ecx, 0x715054ee
```

### Block 275: `ADD` (1 insn) — 0x141daf771..0x141daf771

```asm
141daf771: add          ecx, 0x46926a16
```

### Block 276: `LOAD_IMM64` (1 insn) — 0x141daf777..0x141daf777

```asm
141daf777: movabs       rdx, 0x77bf5b0caa4f7648
```

### Block 277: `MOV` (1 insn) — 0x141daf781..0x141daf781

```asm
141daf781: mov          dword ptr [rdx + rax], ecx
```

### Block 278: `LOAD_IMM64` (1 insn) — 0x141daf784..0x141daf784

```asm
141daf784: movabs       rax, 0x609a4ab21651d09d
```

### Block 279: `XOR` (1 insn) — 0x141daf78e..0x141daf78e

```asm
141daf78e: xor          rax, r15
```

### Block 280: `LEA` (1 insn) — 0x141daf791..0x141daf791

```asm
141daf791: lea          rcx, [rbp - 0x100]
```

### Block 281: `SUB` (1 insn) — 0x141daf798..0x141daf798

```asm
141daf798: sub          rcx, r9
```

### Block 282: `LOAD_IMM64` (1 insn) — 0x141daf79b..0x141daf79b

```asm
141daf79b: movabs       rdx, 0x2235b638fe58c0b2
```

### Block 283: `SUB` (1 insn) — 0x141daf7a5..0x141daf7a5

```asm
141daf7a5: sub          rdx, rax
```

### Block 284: `XOR` (1 insn) — 0x141daf7a8..0x141daf7a8

```asm
141daf7a8: xor          esi, esi
```

### Block 285: `STACK_FRAME` (1 insn) — 0x141daf7aa..0x141daf7aa

```asm
141daf7aa: mov          rdi, qword ptr [rbp - 0x30]
```

### Block 286: `OR` (1 insn) — 0x141daf7ae..0x141daf7ae

```asm
141daf7ae: or           rdi, qword ptr [rbp - 0x38]
```

### Block 287: `SETxx` (1 insn) — 0x141daf7b2..0x141daf7b2

```asm
141daf7b2: sete         sil
```

### Block 288: `STACK_FRAME` (1 insn) — 0x141daf7b6..0x141daf7b6

```asm
141daf7b6: mov          rdi, qword ptr [rbp - 0x28]
```

### Block 289: `AND` (1 insn) — 0x141daf7ba..0x141daf7ba

```asm
141daf7ba: and          edi, esi
```

### Block 290: `STORE_SLOT` (1 insn) — 0x141daf7bc..0x141daf7bc

```asm
141daf7bc: mov          rbx, r12
```

### Block 291: `OR` (1 insn) — 0x141daf7bf..0x141daf7bf

```asm
141daf7bf: or           bl, r13b
```

### Block 292: `LEA` (1 insn) — 0x141daf7c2..0x141daf7c2

```asm
141daf7c2: lea          rsi, [rdx + rcx]
```

### Block 293: `MUL` (1 insn) — 0x141daf7c6..0x141daf7c6

```asm
141daf7c6: imul         rsi, rdi
```

### Block 294: `STORE_SLOT` (1 insn) — 0x141daf7ca..0x141daf7ca

```asm
141daf7ca: mov          r12, rdi
```

### Block 295: `ADD` (1 insn) — 0x141daf7cd..0x141daf7cd

```asm
141daf7cd: add          rdx, r10
```

### Block 296: `SUB` (1 insn) — 0x141daf7d0..0x141daf7d0

```asm
141daf7d0: sub          rdx, rsi
```

### Block 297: `ADD` (2 insn) — 0x141daf7d3..0x141daf7d6

```asm
141daf7d3: add          rax, r9
141daf7d6: add          rax, rsi
```

### Block 298: `MOVZX` (1 insn) — 0x141daf7d9..0x141daf7d9

```asm
141daf7d9: movzx        esi, bl
```

### Block 299: `MUL` (1 insn) — 0x141daf7dc..0x141daf7dc

```asm
141daf7dc: imul         rdx, rsi
```

### Block 300: `ADD` (1 insn) — 0x141daf7e0..0x141daf7e0

```asm
141daf7e0: add          rax, rdx
```

### Block 301: `LOAD_IMM64` (1 insn) — 0x141daf7e3..0x141daf7e3

```asm
141daf7e3: movabs       rdx, 0x75f73c7d39d99e96
```

### Block 302: `MOV` (1 insn) — 0x141daf7ed..0x141daf7ed

```asm
141daf7ed: mov          r8, r15
```

### Block 303: `STACK_FRAME` (1 insn) — 0x141daf7f0..0x141daf7f0

```asm
141daf7f0: mov          qword ptr [rbp - 0x68], r15
```

### Block 304: `XOR` (1 insn) — 0x141daf7f4..0x141daf7f4

```asm
141daf7f4: xor          rdx, r15
```

### Block 305: `STACK_FRAME` (1 insn) — 0x141daf7f7..0x141daf7f7

```asm
141daf7f7: mov          qword ptr [rbp - 0x38], rdx
```

### Block 306: `LOAD_IMM64` (1 insn) — 0x141daf7fb..0x141daf7fb

```asm
141daf7fb: movabs       rdi, 0xc8a73f082e2f7007
```

### Block 307: `ADD` (1 insn) — 0x141daf805..0x141daf805

```asm
141daf805: add          rdi, rdx
```

### Block 308: `LOAD_IMM64` (1 insn) — 0x141daf808..0x141daf808

```asm
141daf808: movabs       rdx, 0xddca49c701a73f4e
```

### Block 309: `MOV` (2 insn) — 0x141daf812..0x141daf816

```asm
141daf812: mov          qword ptr [rdx + rax], rdi
141daf816: mov          r15, rdi
```

### Block 310: `STACK_FRAME` (1 insn) — 0x141daf819..0x141daf819

```asm
141daf819: mov          qword ptr [rbp - 0x30], rdi
```

### Block 311: `LOAD_IMM64` (1 insn) — 0x141daf81d..0x141daf81d

```asm
141daf81d: movabs       rax, 0x5dbc7bf3f8e57a2a
```

### Block 312: `XOR` (1 insn) — 0x141daf827..0x141daf827

```asm
141daf827: xor          rax, r8
```

### Block 313: `LOAD_IMM64` (1 insn) — 0x141daf82a..0x141daf82a

```asm
141daf82a: movabs       rdx, 0x1f13877910ec69ad
```

### Block 314: `SUB` (1 insn) — 0x141daf834..0x141daf834

```asm
141daf834: sub          rdx, rax
```

### Block 315: `ADD` (2 insn) — 0x141daf837..0x141daf83a

```asm
141daf837: add          rcx, rdx
141daf83a: add          rdx, r10
```

### Block 316: `MUL` (1 insn) — 0x141daf83d..0x141daf83d

```asm
141daf83d: imul         rcx, r12
```

### Block 317: `SUB` (1 insn) — 0x141daf841..0x141daf841

```asm
141daf841: sub          rdx, rcx
```

### Block 318: `MUL` (1 insn) — 0x141daf844..0x141daf844

```asm
141daf844: imul         rdx, rsi
```

### Block 319: `ADD` (3 insn) — 0x141daf848..0x141daf84e

```asm
141daf848: add          rax, r9
141daf84b: add          rax, rcx
141daf84e: add          rax, rdx
```

### Block 320: `LOAD_IMM64` (1 insn) — 0x141daf851..0x141daf851

```asm
141daf851: movabs       rdx, 0x12e5dce65ce2d777
```

### Block 321: `STACK_FRAME` (1 insn) — 0x141daf85b..0x141daf85b

```asm
141daf85b: mov          r8, qword ptr [rbp - 0x48]
```

### Block 322: `MOV` (1 insn) — 0x141daf85f..0x141daf85f

```asm
141daf85f: mov          rsi, r8
```

### Block 323: `XOR` (1 insn) — 0x141daf862..0x141daf862

```asm
141daf862: xor          rsi, rdx
```

### Block 324: `MUL` (1 insn) — 0x141daf865..0x141daf865

```asm
141daf865: imul         rsi, rdx
```

### Block 325: `MOV` (1 insn) — 0x141daf869..0x141daf869

```asm
141daf869: mov          rcx, rsi
```

### Block 326: `SHIFT` (1 insn) — 0x141daf86c..0x141daf86c

```asm
141daf86c: shr          rcx, 0x3c
```

### Block 327: `MOV` (1 insn) — 0x141daf870..0x141daf870

```asm
141daf870: mov          r10, rsi
```

### Block 328: `SHIFT` (2 insn) — 0x141daf873..0x141daf877

```asm
141daf873: shr          r10, 0x20
141daf877: shr          r10, cl
```

### Block 329: `XOR` (1 insn) — 0x141daf87a..0x141daf87a

```asm
141daf87a: xor          r10, rsi
```

### Block 330: `LOAD_IMM64` (1 insn) — 0x141daf87d..0x141daf87d

```asm
141daf87d: movabs       rsi, 0xab196975697514bb
```

### Block 331: `MOV` (2 insn) — 0x141daf887..0x141daf88a

```asm
141daf887: mov          rdi, r8
141daf88a: mov          r13, r8
```

### Block 332: `XOR` (1 insn) — 0x141daf88d..0x141daf88d

```asm
141daf88d: xor          rdi, rsi
```

### Block 333: `MUL` (1 insn) — 0x141daf890..0x141daf890

```asm
141daf890: imul         rdi, rsi
```

### Block 334: `MOV` (1 insn) — 0x141daf894..0x141daf894

```asm
141daf894: mov          rcx, rdi
```

### Block 335: `SHIFT` (1 insn) — 0x141daf897..0x141daf897

```asm
141daf897: shr          rcx, 0x3c
```

### Block 336: `MOV` (1 insn) — 0x141daf89b..0x141daf89b

```asm
141daf89b: mov          r8, rdi
```

### Block 337: `SHIFT` (2 insn) — 0x141daf89e..0x141daf8a2

```asm
141daf89e: shr          r8, 0x20
141daf8a2: shr          r8, cl
```

### Block 338: `MUL` (1 insn) — 0x141daf8a5..0x141daf8a5

```asm
141daf8a5: imul         r10, rdx
```

### Block 339: `XOR` (1 insn) — 0x141daf8a9..0x141daf8a9

```asm
141daf8a9: xor          r8, rdi
```

### Block 340: `MUL` (1 insn) — 0x141daf8ac..0x141daf8ac

```asm
141daf8ac: imul         r8, rsi
```

### Block 341: `LOAD_IMM64` (1 insn) — 0x141daf8b0..0x141daf8b0

```asm
141daf8b0: movabs       rdx, 0xd4a45b293511446d
```

### Block 342: `MOV` (1 insn) — 0x141daf8ba..0x141daf8ba

```asm
141daf8ba: mov          rsi, r13
```

### Block 343: `XOR` (1 insn) — 0x141daf8bd..0x141daf8bd

```asm
141daf8bd: xor          rsi, rdx
```

### Block 344: `MUL` (1 insn) — 0x141daf8c0..0x141daf8c0

```asm
141daf8c0: imul         rsi, rdx
```

### Block 345: `MOV` (1 insn) — 0x141daf8c4..0x141daf8c4

```asm
141daf8c4: mov          rcx, rsi
```

### Block 346: `SHIFT` (1 insn) — 0x141daf8c7..0x141daf8c7

```asm
141daf8c7: shr          rcx, 0x3c
```

### Block 347: `MOV` (1 insn) — 0x141daf8cb..0x141daf8cb

```asm
141daf8cb: mov          rdi, rsi
```

### Block 348: `SHIFT` (2 insn) — 0x141daf8ce..0x141daf8d2

```asm
141daf8ce: shr          rdi, 0x20
141daf8d2: shr          rdi, cl
```

### Block 349: `XOR` (1 insn) — 0x141daf8d5..0x141daf8d5

```asm
141daf8d5: xor          rdi, rsi
```

### Block 350: `MUL` (1 insn) — 0x141daf8d8..0x141daf8d8

```asm
141daf8d8: imul         rdi, rdx
```

### Block 351: `XOR` (1 insn) — 0x141daf8dc..0x141daf8dc

```asm
141daf8dc: xor          rdi, r10
```

### Block 352: `LOAD_IMM64` (1 insn) — 0x141daf8df..0x141daf8df

```asm
141daf8df: movabs       r14, 0x3a749280ed9d0696
```

### Block 353: `XOR` (1 insn) — 0x141daf8e9..0x141daf8e9

```asm
141daf8e9: xor          r14, rdi
```

### Block 354: `LOAD_IMM64` (1 insn) — 0x141daf8ec..0x141daf8ec

```asm
141daf8ec: movabs       rdx, 0xddca2d7669a5164b
```

### Block 355: `MOV` (1 insn) — 0x141daf8f6..0x141daf8f6

```asm
141daf8f6: mov          rsi, r13
```

### Block 356: `XOR` (1 insn) — 0x141daf8f9..0x141daf8f9

```asm
141daf8f9: xor          rsi, rdx
```

### Block 357: `MUL` (1 insn) — 0x141daf8fc..0x141daf8fc

```asm
141daf8fc: imul         rsi, rdx
```

### Block 358: `MOV` (1 insn) — 0x141daf900..0x141daf900

```asm
141daf900: mov          rcx, rsi
```

### Block 359: `SHIFT` (1 insn) — 0x141daf903..0x141daf903

```asm
141daf903: shr          rcx, 0x3c
```

### Block 360: `MOV` (1 insn) — 0x141daf907..0x141daf907

```asm
141daf907: mov          rdi, rsi
```

### Block 361: `SHIFT` (2 insn) — 0x141daf90a..0x141daf90e

```asm
141daf90a: shr          rdi, 0x20
141daf90e: shr          rdi, cl
```

### Block 362: `XOR` (1 insn) — 0x141daf911..0x141daf911

```asm
141daf911: xor          rdi, rsi
```

### Block 363: `MUL` (1 insn) — 0x141daf914..0x141daf914

```asm
141daf914: imul         rdi, rdx
```

### Block 364: `XOR` (1 insn) — 0x141daf918..0x141daf918

```asm
141daf918: xor          rdi, r10
```

### Block 365: `LOAD_IMM64` (1 insn) — 0x141daf91b..0x141daf91b

```asm
141daf91b: movabs       rcx, 0xa584dda1621eb326
```

### Block 366: `XOR` (2 insn) — 0x141daf925..0x141daf928

```asm
141daf925: xor          rcx, rdi
141daf928: xor          r8, r10
```

### Block 367: `STACK_FRAME` (1 insn) — 0x141daf92b..0x141daf92b

```asm
141daf92b: mov          qword ptr [rbp - 0x40], r8
```

### Block 368: `LOAD_IMM64` (1 insn) — 0x141daf92f..0x141daf92f

```asm
141daf92f: movabs       rdx, 0x99f4035e50437af4
```

### Block 369: `ADD` (1 insn) — 0x141daf939..0x141daf939

```asm
141daf939: add          rdx, r8
```

### Block 370: `XOR` (1 insn) — 0x141daf93c..0x141daf93c

```asm
141daf93c: xor          ebx, ebx
```

### Block 371: `OR` (1 insn) — 0x141daf93e..0x141daf93e

```asm
141daf93e: or           rcx, r14
```

### Block 372: `SETxx` (1 insn) — 0x141daf941..0x141daf941

```asm
141daf941: sete         bl
```

### Block 373: `LOAD_IMM64` (1 insn) — 0x141daf944..0x141daf944

```asm
141daf944: movabs       rsi, 0xb473a289d629934f
```

### Block 374: `MOV` (1 insn) — 0x141daf94e..0x141daf94e

```asm
141daf94e: mov          rdi, r13
```

### Block 375: `XOR` (1 insn) — 0x141daf951..0x141daf951

```asm
141daf951: xor          rdi, rsi
```

### Block 376: `MUL` (1 insn) — 0x141daf954..0x141daf954

```asm
141daf954: imul         rdi, rsi
```

### Block 377: `MOV` (1 insn) — 0x141daf958..0x141daf958

```asm
141daf958: mov          rcx, rdi
```

### Block 378: `SHIFT` (1 insn) — 0x141daf95b..0x141daf95b

```asm
141daf95b: shr          rcx, 0x3c
```

### Block 379: `MOV` (1 insn) — 0x141daf95f..0x141daf95f

```asm
141daf95f: mov          r9, rdi
```

### Block 380: `SHIFT` (2 insn) — 0x141daf962..0x141daf966

```asm
141daf962: shr          r9, 0x20
141daf966: shr          r9, cl
```

### Block 381: `LOAD_IMM64` (1 insn) — 0x141daf969..0x141daf969

```asm
141daf969: movabs       rcx, 0xe0ec7886ef139653
```

### Block 382: `MOV` (1 insn) — 0x141daf973..0x141daf973

```asm
141daf973: mov          qword ptr [rcx + rax], r15
```

### Block 383: `XOR` (1 insn) — 0x141daf977..0x141daf977

```asm
141daf977: xor          r9, rdi
```

### Block 384: `MUL` (1 insn) — 0x141daf97a..0x141daf97a

```asm
141daf97a: imul         r9, rsi
```

### Block 385: `XOR` (1 insn) — 0x141daf97e..0x141daf97e

```asm
141daf97e: xor          r9, r10
```

### Block 386: `LOAD_IMM64` (1 insn) — 0x141daf981..0x141daf981

```asm
141daf981: movabs       rax, 0xc3a11f196711d32b
```

### Block 387: `XOR` (1 insn) — 0x141daf98b..0x141daf98b

```asm
141daf98b: xor          ecx, ecx
```

### Block 388: `CMP` (1 insn) — 0x141daf98d..0x141daf98d

```asm
141daf98d: cmp          r9, rax
```

### Block 389: `SETxx` (1 insn) — 0x141daf990..0x141daf990

```asm
141daf990: sete         cl
```

### Block 390: `MOV` (1 insn) — 0x141daf993..0x141daf993

```asm
141daf993: mov          rdi, rcx
```

### Block 391: `LOAD_IMM64` (1 insn) — 0x141daf996..0x141daf996

```asm
141daf996: movabs       rax, 0x55d736548b5ad8c7
```

### Block 392: `MOV` (1 insn) — 0x141daf9a0..0x141daf9a0

```asm
141daf9a0: mov          rsi, r13
```

### Block 393: `XOR` (1 insn) — 0x141daf9a3..0x141daf9a3

```asm
141daf9a3: xor          rsi, rax
```

### Block 394: `MUL` (1 insn) — 0x141daf9a6..0x141daf9a6

```asm
141daf9a6: imul         rsi, rax
```

### Block 395: `MOV` (1 insn) — 0x141daf9aa..0x141daf9aa

```asm
141daf9aa: mov          rcx, rsi
```

### Block 396: `SHIFT` (1 insn) — 0x141daf9ad..0x141daf9ad

```asm
141daf9ad: shr          rcx, 0x3c
```

### Block 397: `MOV` (1 insn) — 0x141daf9b1..0x141daf9b1

```asm
141daf9b1: mov          r10, rsi
```

### Block 398: `SHIFT` (2 insn) — 0x141daf9b4..0x141daf9b8

```asm
141daf9b4: shr          r10, 0x20
141daf9b8: shr          r10, cl
```

### Block 399: `AND` (1 insn) — 0x141daf9bb..0x141daf9bb

```asm
141daf9bb: and          edi, ebx
```

### Block 400: `MOV` (1 insn) — 0x141daf9bd..0x141daf9bd

```asm
141daf9bd: mov          r14, rdi
```

### Block 401: `STACK_FRAME` (1 insn) — 0x141daf9c0..0x141daf9c0

```asm
141daf9c0: mov          qword ptr [rbp - 0x18], rdi
```

### Block 402: `XOR` (1 insn) — 0x141daf9c4..0x141daf9c4

```asm
141daf9c4: xor          r10, rsi
```

### Block 403: `MUL` (1 insn) — 0x141daf9c7..0x141daf9c7

```asm
141daf9c7: imul         r10, rax
```

### Block 404: `LOAD_IMM64` (1 insn) — 0x141daf9cb..0x141daf9cb

```asm
141daf9cb: movabs       rax, 0x712a9362c64e5b33
```

### Block 405: `MOV` (1 insn) — 0x141daf9d5..0x141daf9d5

```asm
141daf9d5: mov          rsi, r13
```

### Block 406: `XOR` (1 insn) — 0x141daf9d8..0x141daf9d8

```asm
141daf9d8: xor          rsi, rax
```

### Block 407: `MUL` (1 insn) — 0x141daf9db..0x141daf9db

```asm
141daf9db: imul         rsi, rax
```

### Block 408: `MOV` (1 insn) — 0x141daf9df..0x141daf9df

```asm
141daf9df: mov          rcx, rsi
```

### Block 409: `SHIFT` (1 insn) — 0x141daf9e2..0x141daf9e2

```asm
141daf9e2: shr          rcx, 0x3c
```

### Block 410: `MOV` (1 insn) — 0x141daf9e6..0x141daf9e6

```asm
141daf9e6: mov          rdi, rsi
```

### Block 411: `SHIFT` (2 insn) — 0x141daf9e9..0x141daf9ed

```asm
141daf9e9: shr          rdi, 0x20
141daf9ed: shr          rdi, cl
```

### Block 412: `XOR` (1 insn) — 0x141daf9f0..0x141daf9f0

```asm
141daf9f0: xor          rdi, rsi
```

### Block 413: `MUL` (1 insn) — 0x141daf9f3..0x141daf9f3

```asm
141daf9f3: imul         rdi, rax
```

### Block 414: `XOR` (1 insn) — 0x141daf9f7..0x141daf9f7

```asm
141daf9f7: xor          rdi, r10
```

### Block 415: `LOAD_IMM64` (1 insn) — 0x141daf9fa..0x141daf9fa

```asm
141daf9fa: movabs       rbx, 0xa631e5f03d40ccce
```

### Block 416: `XOR` (1 insn) — 0x141dafa04..0x141dafa04

```asm
141dafa04: xor          rbx, rdi
```

### Block 417: `LOAD_IMM64` (1 insn) — 0x141dafa07..0x141dafa07

```asm
141dafa07: movabs       rax, 0xe5d36e945775d491
```

### Block 418: `MOV` (2 insn) — 0x141dafa11..0x141dafa14

```asm
141dafa11: mov          rsi, r13
141dafa14: mov          rdi, r13
```

### Block 419: `XOR` (1 insn) — 0x141dafa17..0x141dafa17

```asm
141dafa17: xor          rsi, rax
```

### Block 420: `MUL` (1 insn) — 0x141dafa1a..0x141dafa1a

```asm
141dafa1a: imul         rsi, rax
```

### Block 421: `MOV` (1 insn) — 0x141dafa1e..0x141dafa1e

```asm
141dafa1e: mov          rcx, rsi
```

### Block 422: `SHIFT` (1 insn) — 0x141dafa21..0x141dafa21

```asm
141dafa21: shr          rcx, 0x3c
```

### Block 423: `MOV` (1 insn) — 0x141dafa25..0x141dafa25

```asm
141dafa25: mov          r15, rsi
```

### Block 424: `SHIFT` (2 insn) — 0x141dafa28..0x141dafa2c

```asm
141dafa28: shr          r15, 0x20
141dafa2c: shr          r15, cl
```

### Block 425: `XOR` (1 insn) — 0x141dafa2f..0x141dafa2f

```asm
141dafa2f: xor          r15, rsi
```

### Block 426: `MUL` (1 insn) — 0x141dafa32..0x141dafa32

```asm
141dafa32: imul         r15, rax
```

### Block 427: `XOR` (1 insn) — 0x141dafa36..0x141dafa36

```asm
141dafa36: xor          r15, r10
```

### Block 428: `LOAD_IMM64` (1 insn) — 0x141dafa39..0x141dafa39

```asm
141dafa39: movabs       rax, 0x6a594b89db68c735
```

### Block 429: `XOR` (1 insn) — 0x141dafa43..0x141dafa43

```asm
141dafa43: xor          rdi, rax
```

### Block 430: `MUL` (1 insn) — 0x141dafa46..0x141dafa46

```asm
141dafa46: imul         rdi, rax
```

### Block 431: `MOV` (1 insn) — 0x141dafa4a..0x141dafa4a

```asm
141dafa4a: mov          rcx, rdi
```

### Block 432: `SHIFT` (1 insn) — 0x141dafa4d..0x141dafa4d

```asm
141dafa4d: shr          rcx, 0x3c
```

### Block 433: `MOV` (1 insn) — 0x141dafa51..0x141dafa51

```asm
141dafa51: mov          r9, rdi
```

### Block 434: `SHIFT` (2 insn) — 0x141dafa54..0x141dafa58

```asm
141dafa54: shr          r9, 0x20
141dafa58: shr          r9, cl
```

### Block 435: `LOAD_IMM64` (1 insn) — 0x141dafa5b..0x141dafa5b

```asm
141dafa5b: movabs       r8, 0x7de204ed4828a956
```

### Block 436: `XOR` (1 insn) — 0x141dafa65..0x141dafa65

```asm
141dafa65: xor          r8, r15
```

### Block 437: `OR` (1 insn) — 0x141dafa68..0x141dafa68

```asm
141dafa68: or           r8, rbx
```

### Block 438: `XOR` (1 insn) — 0x141dafa6b..0x141dafa6b

```asm
141dafa6b: xor          r9, rdi
```

### Block 439: `MUL` (1 insn) — 0x141dafa6e..0x141dafa6e

```asm
141dafa6e: imul         r9, rax
```

### Block 440: `XOR` (1 insn) — 0x141dafa72..0x141dafa72

```asm
141dafa72: xor          r9, r10
```

### Block 441: `MUL` (1 insn) — 0x141dafa75..0x141dafa75

```asm
141dafa75: imul         rdx, r14
```

### Block 442: `LOAD_IMM64` (1 insn) — 0x141dafa79..0x141dafa79

```asm
141dafa79: movabs       rax, 0xca7e826df29e18ab
```

### Block 443: `XOR` (2 insn) — 0x141dafa83..0x141dafa86

```asm
141dafa83: xor          r13d, r13d
141dafa86: xor          rax, r9
```

### Block 444: `SETxx` (1 insn) — 0x141dafa89..0x141dafa89

```asm
141dafa89: sete         r13b
```

### Block 445: `XOR` (1 insn) — 0x141dafa8d..0x141dafa8d

```asm
141dafa8d: xor          ecx, ecx
```

### Block 446: `OR` (1 insn) — 0x141dafa8f..0x141dafa8f

```asm
141dafa8f: or           rax, r8
```

### Block 447: `SETxx` (1 insn) — 0x141dafa92..0x141dafa92

```asm
141dafa92: setne        cl
```

### Block 448: `MOV` (1 insn) — 0x141dafa95..0x141dafa95

```asm
141dafa95: mov          rdi, rcx
```

### Block 449: `LOAD_IMM64` (1 insn) — 0x141dafa98..0x141dafa98

```asm
141dafa98: movabs       rax, 0x9b28ac93ac63658d
```

### Block 450: `STACK_FRAME` (1 insn) — 0x141dafaa2..0x141dafaa2

```asm
141dafaa2: mov          rsi, qword ptr [rbp - 0x10]
```

### Block 451: `XOR` (1 insn) — 0x141dafaa6..0x141dafaa6

```asm
141dafaa6: xor          rsi, rax
```

### Block 452: `MUL` (1 insn) — 0x141dafaa9..0x141dafaa9

```asm
141dafaa9: imul         rsi, rax
```

### Block 453: `MOV` (1 insn) — 0x141dafaad..0x141dafaad

```asm
141dafaad: mov          rcx, rsi
```

### Block 454: `SHIFT` (1 insn) — 0x141dafab0..0x141dafab0

```asm
141dafab0: shr          rcx, 0x3c
```

### Block 455: `MOV` (1 insn) — 0x141dafab4..0x141dafab4

```asm
141dafab4: mov          rbx, rsi
```

### Block 456: `SHIFT` (2 insn) — 0x141dafab7..0x141dafabb

```asm
141dafab7: shr          rbx, 0x20
141dafabb: shr          rbx, cl
```

### Block 457: `STACK_FRAME` (1 insn) — 0x141dafabe..0x141dafabe

```asm
141dafabe: mov          rcx, qword ptr [rbp - 0x80]
```

### Block 458: `AND` (1 insn) — 0x141dafac2..0x141dafac2

```asm
141dafac2: and          edi, ecx
```

### Block 459: `STACK_FRAME` (1 insn) — 0x141dafac4..0x141dafac4

```asm
141dafac4: mov          qword ptr [rbp - 0x10], rdi
```

### Block 460: `AND` (1 insn) — 0x141dafac8..0x141dafac8

```asm
141dafac8: and          r12d, ecx
```

### Block 461: `STORE_SLOT` (1 insn) — 0x141dafacb..0x141dafacb

```asm
141dafacb: mov          qword ptr [rbp - 0x28], r12
```

### Block 462: `XOR` (1 insn) — 0x141dafacf..0x141dafacf

```asm
141dafacf: xor          rbx, rsi
```

### Block 463: `MUL` (1 insn) — 0x141dafad2..0x141dafad2

```asm
141dafad2: imul         rbx, rax
```

### Block 464: `XOR` (1 insn) — 0x141dafad6..0x141dafad6

```asm
141dafad6: xor          rbx, qword ptr [rbp - 0xf0]
```

### Block 465: `LOAD_IMM64` (1 insn) — 0x141dafadd..0x141dafadd

```asm
141dafadd: movabs       rax, 0x24c729e1d2158e7f
```

### Block 466: `SUB` (1 insn) — 0x141dafae7..0x141dafae7

```asm
141dafae7: sub          rax, rdx
```

### Block 467: `MUL` (1 insn) — 0x141dafaea..0x141dafaea

```asm
141dafaea: imul         rax, rdi
```

### Block 468: `ADD` (1 insn) — 0x141dafaee..0x141dafaee

```asm
141dafaee: add          rax, rdx
```

### Block 469: `MOV` (1 insn) — 0x141dafaf1..0x141dafaf1

```asm
141dafaf1: mov          rcx, rbx
```

### Block 470: `SUB` (1 insn) — 0x141dafaf4..0x141dafaf4

```asm
141dafaf4: sub          rcx, rax
```

### Block 471: `LOAD_IMM64` (1 insn) — 0x141dafaf7..0x141dafaf7

```asm
141dafaf7: movabs       rsi, 0x3065b18566fd4fcf
```

### Block 472: `ADD` (1 insn) — 0x141dafb01..0x141dafb01

```asm
141dafb01: add          rsi, rcx
```

### Block 473: `MUL` (1 insn) — 0x141dafb04..0x141dafb04

```asm
141dafb04: imul         rsi, r12
```

### Block 474: `ADD` (1 insn) — 0x141dafb08..0x141dafb08

```asm
141dafb08: add          rsi, rax
```

### Block 475: `LOAD_IMM64` (1 insn) — 0x141dafb0b..0x141dafb0b

```asm
141dafb0b: movabs       rax, 0xd916698c98a4c5ab
```

### Block 476: `STACK_FRAME` (1 insn) — 0x141dafb15..0x141dafb15

```asm
141dafb15: mov          rdi, qword ptr [rbp - 0x88]
```

### Block 477: `XOR` (1 insn) — 0x141dafb1c..0x141dafb1c

```asm
141dafb1c: xor          rdi, rax
```

### Block 478: `MUL` (1 insn) — 0x141dafb1f..0x141dafb1f

```asm
141dafb1f: imul         rdi, rax
```

### Block 479: `MOV` (1 insn) — 0x141dafb23..0x141dafb23

```asm
141dafb23: mov          rcx, rdi
```

### Block 480: `SHIFT` (1 insn) — 0x141dafb26..0x141dafb26

```asm
141dafb26: shr          rcx, 0x3c
```

### Block 481: `MOV` (1 insn) — 0x141dafb2a..0x141dafb2a

```asm
141dafb2a: mov          r9, rdi
```

### Block 482: `SHIFT` (2 insn) — 0x141dafb2d..0x141dafb31

```asm
141dafb2d: shr          r9, 0x20
141dafb31: shr          r9, cl
```

### Block 483: `XOR` (1 insn) — 0x141dafb34..0x141dafb34

```asm
141dafb34: xor          r9, rdi
```

### Block 484: `MUL` (1 insn) — 0x141dafb37..0x141dafb37

```asm
141dafb37: imul         r9, rax
```

### Block 485: `XOR` (1 insn) — 0x141dafb3b..0x141dafb3b

```asm
141dafb3b: xor          r9, qword ptr [rbp - 0x98]
```

### Block 486: `LOAD_IMM64` (1 insn) — 0x141dafb42..0x141dafb42

```asm
141dafb42: movabs       r11, 0x8b010ad67f055bc9
```

### Block 487: `SUB` (1 insn) — 0x141dafb4c..0x141dafb4c

```asm
141dafb4c: sub          r11, rsi
```

### Block 488: `MUL` (1 insn) — 0x141dafb4f..0x141dafb4f

```asm
141dafb4f: imul         r11, qword ptr [rbp - 0x58]
```

### Block 489: `MOV` (1 insn) — 0x141dafb54..0x141dafb54

```asm
141dafb54: mov          r15, r9
```

### Block 490: `SUB` (2 insn) — 0x141dafb57..0x141dafb5a

```asm
141dafb57: sub          r15, rsi
141dafb5a: sub          r15, r11
```

### Block 491: `LOAD_IMM64` (1 insn) — 0x141dafb5d..0x141dafb5d

```asm
141dafb5d: movabs       rdi, 0x6889cc974c5553a5
```

### Block 492: `STACK_FRAME` (1 insn) — 0x141dafb67..0x141dafb67

```asm
141dafb67: mov          r10, qword ptr [rbp - 0x48]
```

### Block 493: `MOV` (1 insn) — 0x141dafb6b..0x141dafb6b

```asm
141dafb6b: mov          rdx, r10
```

### Block 494: `XOR` (1 insn) — 0x141dafb6e..0x141dafb6e

```asm
141dafb6e: xor          rdx, rdi
```

### Block 495: `MUL` (1 insn) — 0x141dafb71..0x141dafb71

```asm
141dafb71: imul         rdx, rdi
```

### Block 496: `MOV` (1 insn) — 0x141dafb75..0x141dafb75

```asm
141dafb75: mov          rcx, rdx
```

### Block 497: `SHIFT` (1 insn) — 0x141dafb78..0x141dafb78

```asm
141dafb78: shr          rcx, 0x3c
```

### Block 498: `MOV` (1 insn) — 0x141dafb7c..0x141dafb7c

```asm
141dafb7c: mov          rax, rdx
```

### Block 499: `SHIFT` (2 insn) — 0x141dafb7f..0x141dafb83

```asm
141dafb7f: shr          rax, 0x20
141dafb83: shr          rax, cl
```

### Block 500: `LOAD_IMM64` (1 insn) — 0x141dafb86..0x141dafb86

```asm
141dafb86: movabs       rcx, 0xa1aa0fa23c421f6
```

### Block 501: `ADD` (1 insn) — 0x141dafb90..0x141dafb90

```asm
141dafb90: add          rcx, r15
```

### Block 502: `XOR` (1 insn) — 0x141dafb93..0x141dafb93

```asm
141dafb93: xor          rax, rdx
```

### Block 503: `MUL` (1 insn) — 0x141dafb96..0x141dafb96

```asm
141dafb96: imul         rax, rdi
```

### Block 504: `XOR` (1 insn) — 0x141dafb9a..0x141dafb9a

```asm
141dafb9a: xor          rax, qword ptr [rbp - 0xb8]
```

### Block 505: `MUL` (1 insn) — 0x141dafba1..0x141dafba1

```asm
141dafba1: imul         rcx, qword ptr [rbp - 0x78]
```

### Block 506: `LEA` (1 insn) — 0x141dafba6..0x141dafba6

```asm
141dafba6: lea          rdx, [r11 + rcx]
```

### Block 507: `ADD` (1 insn) — 0x141dafbaa..0x141dafbaa

```asm
141dafbaa: add          rdx, rsi
```

### Block 508: `SUB` (3 insn) — 0x141dafbad..0x141dafbb3

```asm
141dafbad: sub          rax, rsi
141dafbb0: sub          rax, r11
141dafbb3: sub          rax, rcx
```

### Block 509: `LOAD_IMM64` (1 insn) — 0x141dafbb6..0x141dafbb6

```asm
141dafbb6: movabs       rcx, 0x6bb793e7eb5f723e
```

### Block 510: `SUB` (1 insn) — 0x141dafbc0..0x141dafbc0

```asm
141dafbc0: sub          rcx, rdx
```

### Block 511: `MUL` (1 insn) — 0x141dafbc3..0x141dafbc3

```asm
141dafbc3: imul         rcx, qword ptr [rbp - 0x20]
```

### Block 512: `SUB` (1 insn) — 0x141dafbc8..0x141dafbc8

```asm
141dafbc8: sub          rax, rcx
```

### Block 513: `LOAD_IMM64` (1 insn) — 0x141dafbcb..0x141dafbcb

```asm
141dafbcb: movabs       rsi, 0xa2d88e1ee9423d26
```

### Block 514: `ADD` (1 insn) — 0x141dafbd5..0x141dafbd5

```asm
141dafbd5: add          rsi, rax
```

### Block 515: `STACK_FRAME` (1 insn) — 0x141dafbd8..0x141dafbd8

```asm
141dafbd8: mov          rdi, qword ptr [rbp - 0xa0]
```

### Block 516: `ADD` (2 insn) — 0x141dafbdf..0x141dafbe2

```asm
141dafbdf: add          rdx, rdi
141dafbe2: add          rdx, rcx
```

### Block 517: `LOAD_IMM64` (1 insn) — 0x141dafbe5..0x141dafbe5

```asm
141dafbe5: movabs       r14, 0x2d1ca172f4d0a949
```

### Block 518: `ADD` (1 insn) — 0x141dafbef..0x141dafbef

```asm
141dafbef: add          r14, rdx
```

### Block 519: `MUL` (1 insn) — 0x141dafbf2..0x141dafbf2

```asm
141dafbf2: imul         rsi, qword ptr [rbp - 0x90]
```

### Block 520: `ADD` (1 insn) — 0x141dafbfa..0x141dafbfa

```asm
141dafbfa: add          r14, rsi
```

### Block 521: `STORE_SLOT` (1 insn) — 0x141dafbfd..0x141dafbfd

```asm
141dafbfd: mov          r12, qword ptr [rbp - 0x70]
```

### Block 522: `LOAD_SLOT` (1 insn) — 0x141dafc01..0x141dafc01

```asm
141dafc01: mov          qword ptr [r12], r14
```

### Block 523: `STACK_FRAME` (1 insn) — 0x141dafc05..0x141dafc05

```asm
141dafc05: mov          rax, qword ptr [rbp - 0xb0]
```

### Block 524: `LOAD_SLOT` (1 insn) — 0x141dafc0c..0x141dafc0c

```asm
141dafc0c: mov          qword ptr [r12 + 0x30], rax
```

### Block 525: `STACK_FRAME` (1 insn) — 0x141dafc11..0x141dafc11

```asm
141dafc11: mov          rcx, qword ptr [rbp - 0xa8]
```

### Block 526: `SUB` (1 insn) — 0x141dafc18..0x141dafc18

```asm
141dafc18: sub          rcx, qword ptr [rbp - 0x38]
```

### Block 527: `LOAD_IMM64` (1 insn) — 0x141dafc1c..0x141dafc1c

```asm
141dafc1c: movabs       rax, 0x3758c0f7d1d08ff9
```

### Block 528: `ADD` (1 insn) — 0x141dafc26..0x141dafc26

```asm
141dafc26: add          rax, rcx
```

### Block 529: `XOR` (1 insn) — 0x141dafc29..0x141dafc29

```asm
141dafc29: xor          edx, edx
```

### Block 530: `TEST` (1 insn) — 0x141dafc2b..0x141dafc2b

```asm
141dafc2b: test         r8, r8
```

### Block 531: `SETxx` (1 insn) — 0x141dafc2e..0x141dafc2e

```asm
141dafc2e: sete         dl
```

### Block 532: `AND` (1 insn) — 0x141dafc31..0x141dafc31

```asm
141dafc31: and          r13d, edx
```

### Block 533: `STACK_FRAME` (1 insn) — 0x141dafc34..0x141dafc34

```asm
141dafc34: mov          r8, qword ptr [rbp - 0x28]
```

### Block 534: `OR` (2 insn) — 0x141dafc38..0x141dafc3b

```asm
141dafc38: or           r13, r8
141dafc3b: or           r13, qword ptr [rbp - 0xc8]
```

### Block 535: `MUL` (1 insn) — 0x141dafc42..0x141dafc42

```asm
141dafc42: imul         rax, r13
```

### Block 536: `ADD` (1 insn) — 0x141dafc46..0x141dafc46

```asm
141dafc46: add          rax, qword ptr [rbp - 0x30]
```

### Block 537: `LOAD_SLOT` (1 insn) — 0x141dafc4a..0x141dafc4a

```asm
141dafc4a: mov          qword ptr [r12 + 0x50], rax
```

### Block 538: `STACK_FRAME` (1 insn) — 0x141dafc4f..0x141dafc4f

```asm
141dafc4f: mov          rcx, qword ptr [rbp - 0xc0]
```

### Block 539: `MUL` (1 insn) — 0x141dafc56..0x141dafc56

```asm
141dafc56: imul         rcx, r13
```

### Block 540: `LOAD_IMM64` (1 insn) — 0x141dafc5a..0x141dafc5a

```asm
141dafc5a: movabs       rax, 0xec819034049e3333
```

### Block 541: `ADD` (1 insn) — 0x141dafc64..0x141dafc64

```asm
141dafc64: add          rax, rcx
```

### Block 542: `LOAD_SLOT` (1 insn) — 0x141dafc67..0x141dafc67

```asm
141dafc67: mov          qword ptr [r12 + 0x88], rax
```

### Block 543: `LOAD_IMM64` (1 insn) — 0x141dafc6f..0x141dafc6f

```asm
141dafc6f: movabs       rax, 0x6a5d84eca75165d9
```

### Block 544: `MUL` (1 insn) — 0x141dafc79..0x141dafc79

```asm
141dafc79: imul         rax, qword ptr [rbp - 0x60]
```

### Block 545: `MOV` (1 insn) — 0x141dafc7e..0x141dafc7e

```asm
141dafc7e: mov          rsi, r10
```

### Block 546: `SUB` (1 insn) — 0x141dafc81..0x141dafc81

```asm
141dafc81: sub          rax, r10
```

### Block 547: `LOAD_IMM64` (1 insn) — 0x141dafc84..0x141dafc84

```asm
141dafc84: movabs       rdx, 0xf4e627d125bf4f40
```

### Block 548: `ADD` (1 insn) — 0x141dafc8e..0x141dafc8e

```asm
141dafc8e: add          rdx, rax
```

### Block 549: `STACK_FRAME` (1 insn) — 0x141dafc91..0x141dafc91

```asm
141dafc91: mov          r10, qword ptr [rbp - 0x10]
```

### Block 550: `MUL` (1 insn) — 0x141dafc95..0x141dafc95

```asm
141dafc95: imul         rdx, r10
```

### Block 551: `LOAD_IMM64` (1 insn) — 0x141dafc99..0x141dafc99

```asm
141dafc99: movabs       rax, 0x63b0cbbb3b50a2a4
```

### Block 552: `MUL` (1 insn) — 0x141dafca3..0x141dafca3

```asm
141dafca3: imul         rax, rsi
```

### Block 553: `SUB` (1 insn) — 0x141dafca7..0x141dafca7

```asm
141dafca7: sub          rax, rdx
```

### Block 554: `MUL` (1 insn) — 0x141dafcaa..0x141dafcaa

```asm
141dafcaa: imul         rax, r8
```

### Block 555: `ADD` (1 insn) — 0x141dafcae..0x141dafcae

```asm
141dafcae: add          rax, rdx
```

### Block 556: `STACK_FRAME` (1 insn) — 0x141dafcb1..0x141dafcb1

```asm
141dafcb1: mov          rcx, qword ptr [rbp - 0xd8]
```

### Block 557: `OR` (1 insn) — 0x141dafcb8..0x141dafcb8

```asm
141dafcb8: or           rcx, qword ptr [rbp - 0xe0]
```

### Block 558: `ADD` (1 insn) — 0x141dafcbf..0x141dafcbf

```asm
141dafcbf: add          rsi, rax
```

### Block 559: `NEG` (1 insn) — 0x141dafcc2..0x141dafcc2

```asm
141dafcc2: neg          rax
```

### Block 560: `MUL` (1 insn) — 0x141dafcc5..0x141dafcc5

```asm
141dafcc5: imul         rax, rcx
```

### Block 561: `ADD` (1 insn) — 0x141dafcc9..0x141dafcc9

```asm
141dafcc9: add          rax, rsi
```

### Block 562: `LOAD_SLOT` (1 insn) — 0x141dafccc..0x141dafccc

```asm
141dafccc: mov          qword ptr [r12 + 0xf0], rax
```

### Block 563: `LOAD_IMM64` (1 insn) — 0x141dafcd4..0x141dafcd4

```asm
141dafcd4: movabs       rax, 0xf01b2a1eeab288c6
```

### Block 564: `STACK_FRAME` (1 insn) — 0x141dafcde..0x141dafcde

```asm
141dafcde: mov          rcx, qword ptr [rbp - 0x68]
```

### Block 565: `XOR` (1 insn) — 0x141dafce2..0x141dafce2

```asm
141dafce2: xor          rax, rcx
```

### Block 566: `STACK_FRAME` (1 insn) — 0x141dafce5..0x141dafce5

```asm
141dafce5: mov          rsi, qword ptr [rbp - 0xd0]
```

### Block 567: `SUB` (1 insn) — 0x141dafcec..0x141dafcec

```asm
141dafcec: sub          rsi, rax
```

### Block 568: `LOAD_IMM64` (1 insn) — 0x141dafcef..0x141dafcef

```asm
141dafcef: movabs       rdx, 0x44a5e042a64b88d9
```

### Block 569: `ADD` (1 insn) — 0x141dafcf9..0x141dafcf9

```asm
141dafcf9: add          rdx, rsi
```

### Block 570: `LOAD_IMM64` (1 insn) — 0x141dafcfc..0x141dafcfc

```asm
141dafcfc: movabs       rsi, 0xbb5a1fbd59b47727
```

### Block 571: `ADD` (1 insn) — 0x141dafd06..0x141dafd06

```asm
141dafd06: add          rsi, rax
```

### Block 572: `MUL` (1 insn) — 0x141dafd09..0x141dafd09

```asm
141dafd09: imul         rdx, r13
```

### Block 573: `ADD` (1 insn) — 0x141dafd0d..0x141dafd0d

```asm
141dafd0d: add          rsi, rdx
```

### Block 574: `LOAD_SLOT` (1 insn) — 0x141dafd10..0x141dafd10

```asm
141dafd10: mov          qword ptr [r12 + 0xf8], rsi
```

### Block 575: `LOAD_IMM64` (1 insn) — 0x141dafd18..0x141dafd18

```asm
141dafd18: movabs       rax, 0x1d29f1e13880464e
```

### Block 576: `XOR` (1 insn) — 0x141dafd22..0x141dafd22

```asm
141dafd22: xor          rax, rcx
```

### Block 577: `STACK_FRAME` (1 insn) — 0x141dafd25..0x141dafd25

```asm
141dafd25: mov          rcx, qword ptr [rbp - 0xe8]
```

### Block 578: `SUB` (1 insn) — 0x141dafd2c..0x141dafd2c

```asm
141dafd2c: sub          rcx, rax
```

### Block 579: `LOAD_IMM64` (1 insn) — 0x141dafd2f..0x141dafd2f

```asm
141dafd2f: movabs       rdx, 0x5f850d6bd0895722
```

### Block 580: `ADD` (1 insn) — 0x141dafd39..0x141dafd39

```asm
141dafd39: add          rdx, rcx
```

### Block 581: `MUL` (1 insn) — 0x141dafd3c..0x141dafd3c

```asm
141dafd3c: imul         rdx, r13
```

### Block 582: `LOAD_IMM64` (1 insn) — 0x141dafd40..0x141dafd40

```asm
141dafd40: movabs       rsi, 0xa07af2942f76a8de
```

### Block 583: `ADD` (2 insn) — 0x141dafd4a..0x141dafd4d

```asm
141dafd4a: add          rsi, rax
141dafd4d: add          rsi, rdx
```

### Block 584: `LOAD_SLOT` (1 insn) — 0x141dafd50..0x141dafd50

```asm
141dafd50: mov          qword ptr [r12 + 0x100], rsi
```

### Block 585: `LOAD_IMM64` (1 insn) — 0x141dafd58..0x141dafd58

```asm
141dafd58: movabs       rax, 0x8e33b7f9911450f4
```

### Block 586: `MUL` (1 insn) — 0x141dafd62..0x141dafd62

```asm
141dafd62: imul         rax, qword ptr [rbp - 0x50]
```

### Block 587: `LOAD_IMM64` (1 insn) — 0x141dafd67..0x141dafd67

```asm
141dafd67: movabs       rdx, 0x71cc48066eebaf0d
```

### Block 588: `ADD` (1 insn) — 0x141dafd71..0x141dafd71

```asm
141dafd71: add          rdx, rax
```

### Block 589: `MUL` (1 insn) — 0x141dafd74..0x141dafd74

```asm
141dafd74: imul         rdx, qword ptr [rbp - 0x88]
```

### Block 590: `LOAD_SLOT` (1 insn) — 0x141dafd7c..0x141dafd7c

```asm
141dafd7c: mov          qword ptr [r12 + 0x170], rdx
```

### Block 591: `LOAD_IMM64` (1 insn) — 0x141dafd84..0x141dafd84

```asm
141dafd84: movabs       rax, 0x8828e36caf4f443
```

### Block 592: `MOV` (1 insn) — 0x141dafd8e..0x141dafd8e

```asm
141dafd8e: mov          rcx, rdi
```

### Block 593: `SUB` (1 insn) — 0x141dafd91..0x141dafd91

```asm
141dafd91: sub          rax, rdi
```

### Block 594: `MUL` (1 insn) — 0x141dafd94..0x141dafd94

```asm
141dafd94: imul         rax, qword ptr [rbp - 0x18]
```

### Block 595: `LOAD_IMM64` (1 insn) — 0x141dafd99..0x141dafd99

```asm
141dafd99: movabs       rdi, 0x9380bfafa2776aac
```

### Block 596: `SUB` (1 insn) — 0x141dafda3..0x141dafda3

```asm
141dafda3: sub          rdi, rax
```

### Block 597: `MUL` (1 insn) — 0x141dafda6..0x141dafda6

```asm
141dafda6: imul         rdi, r10
```

### Block 598: `LEA` (1 insn) — 0x141dafdaa..0x141dafdaa

```asm
141dafdaa: lea          r11, [rax + rdi]
```

### Block 599: `SUB` (1 insn) — 0x141dafdae..0x141dafdae

```asm
141dafdae: sub          rbx, r11
```

### Block 600: `LOAD_IMM64` (1 insn) — 0x141dafdb1..0x141dafdb1

```asm
141dafdb1: movabs       r8, 0x607df48cd69046c
```

### Block 601: `ADD` (1 insn) — 0x141dafdbb..0x141dafdbb

```asm
141dafdbb: add          r8, rbx
```

### Block 602: `STACK_FRAME` (1 insn) — 0x141dafdbe..0x141dafdbe

```asm
141dafdbe: mov          r13, qword ptr [rbp - 0xf8]
```

### Block 603: `LEA` (1 insn) — 0x141dafdc5..0x141dafdc5

```asm
141dafdc5: lea          rdx, [rcx + r13]
```

### Block 604: `LOAD_IMM64` (1 insn) — 0x141dafdc9..0x141dafdc9

```asm
141dafdc9: movabs       r15, 0xad0f2b7e57c77b96
```

### Block 605: `ADD` (1 insn) — 0x141dafdd3..0x141dafdd3

```asm
141dafdd3: add          r15, rdx
```

### Block 606: `STACK_FRAME` (1 insn) — 0x141dafdd6..0x141dafdd6

```asm
141dafdd6: mov          rsi, qword ptr [rbp - 0x58]
```

### Block 607: `MUL` (1 insn) — 0x141dafdda..0x141dafdda

```asm
141dafdda: imul         r15, rsi
```

### Block 608: `SUB` (1 insn) — 0x141dafdde..0x141dafdde

```asm
141dafdde: sub          rdx, r15
```

### Block 609: `LOAD_IMM64` (1 insn) — 0x141dafde1..0x141dafde1

```asm
141dafde1: movabs       rbx, 0x2c28c1a1fc8641c3
```

### Block 610: `ADD` (2 insn) — 0x141dafdeb..0x141dafdee

```asm
141dafdeb: add          rbx, rdx
141dafdee: add          rbx, r9
```

### Block 611: `STACK_FRAME` (1 insn) — 0x141dafdf1..0x141dafdf1

```asm
141dafdf1: mov          rdx, qword ptr [rbp - 0x78]
```

### Block 612: `MUL` (1 insn) — 0x141dafdf5..0x141dafdf5

```asm
141dafdf5: imul         rbx, rdx
```

### Block 613: `OR` (1 insn) — 0x141dafdf9..0x141dafdf9

```asm
141dafdf9: or           rdx, rsi
```

### Block 614: `LOAD_IMM64` (1 insn) — 0x141dafdfc..0x141dafdfc

```asm
141dafdfc: movabs       rsi, 0x9ecd5e405c7bbf80
```

### Block 615: `XOR` (1 insn) — 0x141dafe06..0x141dafe06

```asm
141dafe06: xor          rsi, qword ptr [rbp - 0x68]
```

### Block 616: `STACK_FRAME` (1 insn) — 0x141dafe0a..0x141dafe0a

```asm
141dafe0a: mov          r10, qword ptr [rbp - 0x28]
```

### Block 617: `MUL` (1 insn) — 0x141dafe0e..0x141dafe0e

```asm
141dafe0e: imul         r8, r10
```
