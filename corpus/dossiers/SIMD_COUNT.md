# EAC SIMD Instruction Count per PE

Generated: 2026-11-23 14:41:36

Count every SSE/AVX/AVX-512/SHA-ext SIMD instruction across each PE.  SIMD code in anti-cheat matters because many emulators/sandboxes don't support newer vector extensions.

| binary | total SIMD insns |
|---|---:|
| driver | 150,325 |
| bdll | 75,038 |
| adll | 9,539 |
| eossdk | 98 |
| launcher | 12,639 |
| svc | 6,172 |
| **TOTAL** | **253,811** |

## driver — 150,325 SIMD insns

| mnemonic | count |
|---|---:|
| `cmp` | 143,802 |
| `movups` | 2,209 |
| `movq` | 1,806 |
| `movdqu` | 1,558 |
| `pshufd` | 620 |
| `punpcklqdq` | 271 |
| `movaps` | 20 |
| `paddd` | 7 |
| `paddq` | 4 |
| `psubq` | 4 |
| `vpxor` | 3 |
| `vmovdqu` | 3 |
| `vmovq` | 3 |
| `mulpd` | 3 |
| `pxor` | 3 |
| `movdqa` | 2 |
| `cvtsi2sd` | 2 |
| `cvtsi2ss` | 2 |
| `addpd` | 2 |
| `cvttss2si` | 1 |

## bdll — 75,038 SIMD insns

| mnemonic | count |
|---|---:|
| `cmp` | 69,005 |
| `movups` | 2,445 |
| `movq` | 1,379 |
| `movdqu` | 1,027 |
| `pshufd` | 465 |
| `punpcklqdq` | 230 |
| `movaps` | 149 |
| `cvtsi2ss` | 110 |
| `cvttss2si` | 46 |
| `movdqa` | 25 |
| `sha1rnds4` | 20 |
| `sha1nexte` | 20 |
| `sha1msg1` | 16 |
| `sha1msg2` | 16 |
| `cvttsd2si` | 8 |
| `psrlq` | 7 |
| `cvtss2sd` | 7 |
| `cvtsi2sd` | 7 |
| `packuswb` | 6 |
| `pxor` | 5 |

## adll — 9,539 SIMD insns

| mnemonic | count |
|---|---:|
| `cmp` | 8,281 |
| `movaps` | 337 |
| `movups` | 311 |
| `movq` | 119 |
| `movdqu` | 80 |
| `movdqa` | 61 |
| `pshufd` | 39 |
| `cvttss2si` | 34 |
| `movapd` | 26 |
| `sha1rnds4` | 20 |
| `sha1nexte` | 20 |
| `movd` | 18 |
| `pxor` | 18 |
| `punpcklwd` | 18 |
| `sha1msg1` | 16 |
| `sha1msg2` | 16 |
| `punpcklqdq` | 15 |
| `paddd` | 13 |
| `pand` | 10 |
| `pextrw` | 7 |

## eossdk — 98 SIMD insns

| mnemonic | count |
|---|---:|
| `cmp` | 79 |
| `movups` | 13 |
| `movaps` | 3 |
| `movq` | 3 |

## launcher — 12,639 SIMD insns

| mnemonic | count |
|---|---:|
| `cmp` | 8,025 |
| `movaps` | 1,481 |
| `movups` | 1,309 |
| `movdqa` | 764 |
| `movapd` | 418 |
| `movdqu` | 125 |
| `pxor` | 100 |
| `pextrw` | 78 |
| `movd` | 35 |
| `packssdw` | 27 |
| `cvtsi2sd` | 26 |
| `psrad` | 25 |
| `paddd` | 25 |
| `cvttsd2si` | 21 |
| `por` | 20 |
| `punpcklwd` | 15 |
| `punpcklbw` | 15 |
| `pandn` | 13 |
| `pand` | 13 |
| `movq` | 13 |

## svc — 6,172 SIMD insns

| mnemonic | count |
|---|---:|
| `cmp` | 4,306 |
| `movups` | 1,271 |
| `movdqu` | 151 |
| `pextrw` | 66 |
| `movdqa` | 61 |
| `pxor` | 58 |
| `movq` | 54 |
| `movaps` | 44 |
| `movd` | 32 |
| `paddd` | 19 |
| `pshuflw` | 13 |
| `pshufd` | 12 |
| `pinsrw` | 12 |
| `psrad` | 10 |
| `punpcklwd` | 10 |
| `por` | 8 |
| `pand` | 7 |
| `packssdw` | 6 |
| `pslldq` | 6 |
| `punpckhwd` | 4 |

