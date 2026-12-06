# EAC Every-Instruction Census — full linear-sweep count

Generated: 2026-11-23 12:59:21

Capstone linear-sweep over every byte of every executable-flagged section in every EAC PE.  Each byte position is treated as a potential instruction start.  Over normal .text, aligned sweep is close to the true instruction count; over VMP'd blobs (driver `0x14038d000+0x28b9000`, bdll `0x180390000+...`) the sweep over-counts because handler bodies are intentionally mis-aligned relative to the dispatcher chain.  For those we treat the mnemonic count as a **byte-level statistical population**, not a 1:1 instruction count.

## Totals per PE

| binary | exec sections | linear-sweep insns |
|---|---:|---:|
| driver | 3 | 6,757,548 |
| bdll | 2 | 3,298,947 |
| adll | 2 | 379,875 |
| eossdk | 3 | 1,729 |
| launcher | 1 | 118,276 |
| svc | 1 | 71,691 |
| **TOTAL** | — | **10,628,066** |

## Top-30 mnemonics across all EAC PEs

| rank | mnemonic | count |
|---:|---|---:|
| 1 | `mov` | 3,071,268 |
| 2 | `add` | 1,039,218 |
| 3 | `imul` | 978,119 |
| 4 | `xor` | 972,617 |
| 5 | `movabs` | 931,787 |
| 6 | `shr` | 800,565 |
| 7 | `sub` | 611,060 |
| 8 | `and` | 496,724 |
| 9 | `or` | 305,396 |
| 10 | `cmp` | 233,498 |
| 11 | `lea` | 222,555 |
| 12 | `shl` | 119,100 |
| 13 | `sete` | 114,226 |
| 14 | `jmp` | 99,428 |
| 15 | `seta` | 88,547 |
| 16 | `movzx` | 77,696 |
| 17 | `call` | 75,545 |
| 18 | `adc` | 57,349 |
| 19 | `test` | 48,026 |
| 20 | `setne` | 33,883 |
| 21 | `neg` | 33,221 |
| 22 | `push` | 28,395 |
| 23 | `pop` | 25,310 |
| 24 | `setb` | 18,327 |
| 25 | `sbb` | 17,954 |
| 26 | `mul` | 13,657 |
| 27 | `int3` | 11,949 |
| 28 | `je` | 9,434 |
| 29 | `movups` | 7,558 |
| 30 | `cmovne` | 7,531 |

## driver — 6,757,548 insns across 3 exec sections

### `..text` @ `0x140001000`  size=2,602,496  insns=17,633

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 5,054 |
| `int3` | 1,152 |
| `xor` | 953 |
| `add` | 951 |
| `test` | 945 |
| `pop` | 918 |
| `push` | 786 |
| `je` | 600 |
| `jmp` | 558 |
| `call` | 474 |
| `lea` | 466 |
| `cmp` | 449 |
| `movzx` | 409 |
| `jne` | 402 |
| `movabs` | 402 |
| `sub` | 385 |
| `imul` | 369 |
| `shr` | 318 |
| `or` | 185 |
| `ret` | 179 |
| `and` | 177 |
| `jb` | 156 |
| `nop` | 142 |
| `shrx` | 121 |
| `cmove` | 114 |
| `movups` | 93 |
| `ja` | 89 |
| `shl` | 80 |
| `andn` | 75 |
| `inc` | 69 |

### `.<anon>` @ `0x140385000`  size=31,744  insns=141

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 27 |
| `movabs` | 24 |
| `push` | 20 |
| `jmp` | 11 |
| `pop` | 9 |
| `lea` | 8 |
| `xchg` | 4 |
| `call` | 4 |
| `cmp` | 4 |
| `cmovne` | 4 |
| `and` | 3 |
| `xor` | 3 |
| `shr` | 2 |
| `imul` | 2 |
| `cmove` | 2 |
| `test` | 2 |
| `dec` | 1 |
| `xlatb` | 1 |
| `lock or` | 1 |
| `in` | 1 |
| `fistp` | 1 |
| `cmovg` | 1 |
| `sub` | 1 |
| `jp` | 1 |
| `rdmsr` | 1 |
| `bt` | 1 |
| `cmovae` | 1 |
| `fiadd` | 1 |

### `.<anon>` @ `0x14038d000`  size=42,697,728  insns=6,739,774

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 1,929,650 |
| `add` | 679,581 |
| `imul` | 639,386 |
| `xor` | 623,099 |
| `movabs` | 600,222 |
| `shr` | 527,462 |
| `sub` | 395,673 |
| `and` | 325,175 |
| `or` | 200,007 |
| `cmp` | 143,349 |
| `lea` | 136,511 |
| `shl` | 79,107 |
| `sete` | 75,178 |
| `jmp` | 61,721 |
| `seta` | 60,104 |
| `movzx` | 47,876 |
| `adc` | 37,185 |
| `call` | 36,983 |
| `test` | 26,188 |
| `setne` | 21,230 |
| `neg` | 20,432 |
| `sbb` | 11,630 |
| `setb` | 11,504 |
| `mul` | 6,112 |
| `pop` | 5,737 |
| `push` | 5,646 |
| `cmovne` | 5,459 |
| `cmove` | 4,667 |
| `not` | 4,250 |
| `inc` | 3,250 |

## bdll — 3,298,947 insns across 2 exec sections

### `..text` @ `0x180001000`  size=2,694,144  insns=14,057

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 4,340 |
| `xor` | 1,540 |
| `movabs` | 1,417 |
| `imul` | 1,027 |
| `add` | 774 |
| `pop` | 499 |
| `push` | 450 |
| `cmp` | 421 |
| `sub` | 410 |
| `call` | 401 |
| `shr` | 381 |
| `lea` | 316 |
| `rol` | 224 |
| `jmp` | 193 |
| `and` | 189 |
| `je` | 176 |
| `jbe` | 157 |
| `test` | 138 |
| `or` | 112 |
| `jne` | 108 |
| `shl` | 80 |
| `ret` | 75 |
| `movzx` | 51 |
| `movaps` | 42 |
| `int3` | 41 |
| `neg` | 31 |
| `jae` | 27 |
| `inc` | 26 |
| `movdqa` | 25 |
| `cmova` | 23 |

### `.<anon>` @ `0x180390000`  size=20,975,104  insns=3,284,890

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 961,619 |
| `add` | 318,524 |
| `xor` | 304,719 |
| `imul` | 302,022 |
| `movabs` | 287,643 |
| `shr` | 252,034 |
| `sub` | 189,218 |
| `and` | 162,679 |
| `or` | 98,819 |
| `cmp` | 68,584 |
| `lea` | 65,054 |
| `shl` | 37,344 |
| `sete` | 36,449 |
| `jmp` | 27,906 |
| `seta` | 27,313 |
| `movzx` | 25,755 |
| `adc` | 19,506 |
| `call` | 18,086 |
| `test` | 13,340 |
| `setne` | 11,865 |
| `neg` | 11,494 |
| `mul` | 7,452 |
| `setb` | 6,312 |
| `sbb` | 6,107 |
| `pop` | 3,050 |
| `not` | 3,036 |
| `push` | 2,803 |
| `movups` | 2,442 |
| `cmovne` | 1,710 |
| `cmove` | 1,609 |

## adll — 379,875 insns across 2 exec sections

### `..text` @ `0x180001000`  size=951,808  insns=173,008

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 57,547 |
| `movabs` | 17,913 |
| `xor` | 17,348 |
| `imul` | 14,237 |
| `call` | 6,703 |
| `add` | 6,610 |
| `lea` | 6,459 |
| `sub` | 6,286 |
| `cmp` | 5,395 |
| `shr` | 4,175 |
| `pop` | 3,710 |
| `push` | 3,333 |
| `test` | 2,499 |
| `je` | 2,352 |
| `jne` | 2,329 |
| `and` | 1,940 |
| `jmp` | 1,913 |
| `jbe` | 1,614 |
| `shl` | 1,121 |
| `or` | 1,078 |
| `movzx` | 983 |
| `rol` | 785 |
| `neg` | 676 |
| `ret` | 555 |
| `jb` | 546 |
| `int3` | 347 |
| `movaps` | 337 |
| `inc` | 277 |
| `ja` | 268 |
| `nop` | 210 |

### `.<anon>` @ `0x18221a000`  size=926,208  insns=206,867

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 56,596 |
| `movabs` | 23,901 |
| `add` | 23,523 |
| `xor` | 21,348 |
| `imul` | 20,772 |
| `shr` | 15,708 |
| `sub` | 14,205 |
| `and` | 5,891 |
| `or` | 4,565 |
| `lea` | 3,273 |
| `cmp` | 2,886 |
| `jmp` | 2,743 |
| `sete` | 2,153 |
| `call` | 1,911 |
| `movzx` | 1,560 |
| `seta` | 1,077 |
| `shl` | 945 |
| `adc` | 532 |
| `neg` | 508 |
| `setne` | 421 |
| `test` | 410 |
| `setb` | 379 |
| `push` | 279 |
| `pop` | 273 |
| `not` | 127 |
| `movups` | 125 |
| `sbb` | 120 |
| `cmove` | 117 |
| `cmovne` | 108 |
| `mul` | 58 |

## eossdk — 1,729 insns across 3 exec sections

### `..text` @ `0x180001000`  size=27,740,672  insns=1,211

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 405 |
| `int3` | 145 |
| `call` | 95 |
| `lea` | 81 |
| `push` | 59 |
| `pop` | 57 |
| `cmp` | 50 |
| `add` | 47 |
| `jmp` | 40 |
| `jb` | 28 |
| `sub` | 26 |
| `xor` | 26 |
| `test` | 22 |
| `je` | 22 |
| `ret` | 20 |
| `movups` | 13 |
| `jae` | 12 |
| `movabs` | 6 |
| `shr` | 6 |
| `or` | 5 |
| `and` | 5 |
| `jne` | 5 |
| `js` | 4 |
| `cmova` | 4 |
| `lock dec` | 4 |
| `inc` | 3 |
| `nop` | 3 |
| `movaps` | 3 |
| `movq` | 3 |
| `movzx` | 2 |

### `.malloc_h` @ `0x181a76000`  size=2,048  insns=511

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 143 |
| `lea` | 60 |
| `add` | 35 |
| `call` | 33 |
| `cmp` | 29 |
| `test` | 21 |
| `pop` | 20 |
| `push` | 18 |
| `xor` | 16 |
| `jmp` | 14 |
| `jne` | 12 |
| `jb` | 10 |
| `ud2` | 10 |
| `and` | 9 |
| `je` | 8 |
| `jae` | 7 |
| `nop` | 7 |
| `inc` | 6 |
| `sub` | 5 |
| `or` | 5 |
| `lock cmpxchg` | 5 |
| `jle` | 5 |
| `xchg` | 5 |
| `neg` | 4 |
| `shr` | 4 |
| `ja` | 4 |
| `dec` | 3 |
| `ret` | 3 |
| `jbe` | 2 |
| `movsxd` | 2 |

### `..rodata` @ `0x181a77000`  size=2,560  insns=7

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `add` | 6 |
| `or` | 1 |

## launcher — 118,276 insns across 1 exec sections

### `..text` @ `0x140001000`  size=3,030,528  insns=118,276

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 34,060 |
| `cmp` | 8,025 |
| `push` | 7,997 |
| `pop` | 7,888 |
| `lea` | 7,275 |
| `call` | 6,916 |
| `int3` | 5,468 |
| `add` | 4,512 |
| `je` | 4,319 |
| `sub` | 2,932 |
| `test` | 2,913 |
| `jmp` | 2,828 |
| `xor` | 2,794 |
| `jb` | 2,271 |
| `jne` | 2,082 |
| `nop` | 1,817 |
| `ret` | 1,522 |
| `movaps` | 1,481 |
| `movups` | 1,309 |
| `jae` | 971 |
| `movdqa` | 764 |
| `movzx` | 540 |
| `xorps` | 463 |
| `and` | 422 |
| `lock dec` | 422 |
| `movapd` | 418 |
| `shr` | 378 |
| `shl` | 373 |
| `or` | 338 |
| `inc` | 288 |

## svc — 71,691 insns across 1 exec sections

### `..text` @ `0x401000`  size=716,800  insns=71,691

Top-30 mnemonics:

| mnemonic | count |
|---|---:|
| `mov` | 21,827 |
| `push` | 7,004 |
| `int3` | 4,791 |
| `add` | 4,655 |
| `cmp` | 4,306 |
| `call` | 3,939 |
| `pop` | 3,149 |
| `lea` | 3,052 |
| `sub` | 1,919 |
| `je` | 1,816 |
| `test` | 1,548 |
| `jb` | 1,501 |
| `jmp` | 1,501 |
| `movups` | 1,271 |
| `ret` | 1,238 |
| `jne` | 951 |
| `xor` | 771 |
| `nop` | 715 |
| `jae` | 715 |
| `movsd` | 570 |
| `xorps` | 520 |
| `movzx` | 520 |
| `inc` | 442 |
| `or` | 281 |
| `and` | 234 |
| `movdqu` | 151 |
| `ja` | 133 |
| `jbe` | 128 |
| `setne` | 114 |
| `sete` | 114 |

