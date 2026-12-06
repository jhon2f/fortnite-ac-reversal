# EAC driver — per-instruction semantics for ALL step-1 + step-2 handlers

Byte-verified line-by-line across the complete driver VM instruction set.

## Scope

- Handlers annotated: **14475** (step-1 dispatchers + step-2 operations)
- Total instructions tagged: **2,786,298**
- Coverage: every statically-reachable handler in driver's VMP code

## Aggregate semantic tag frequency

| Tag | Count | % |
|---|---|---|
| MOV | 737,658 | 26.47% |
| XOR | 329,089 | 11.81% |
| LOAD_IMM64 | 284,244 | 10.20% |
| SHIFT | 273,730 | 9.82% |
| IMUL | 223,299 | 8.01% |
| ADD | 193,488 | 6.94% |
| AND | 110,142 | 3.95% |
| SUB | 109,508 | 3.93% |
| LOAD_SLOT | 75,811 | 2.72% |
| LEA | 70,301 | 2.52% |
| CMP | 63,681 | 2.29% |
| OR | 53,593 | 1.92% |
| JMP | 41,733 | 1.50% |
| SETE | 33,989 | 1.22% |
| CALL | 33,141 | 1.19% |
| STORE_SLOT | 31,472 | 1.13% |
| SETA | 23,385 | 0.84% |
| MOVZX | 16,339 | 0.59% |
| ADC | 13,790 | 0.49% |
| SETNE | 9,819 | 0.35% |
| SETB | 9,439 | 0.34% |
| TEST | 8,220 | 0.30% |
| JMP_REG_EXIT | 8,164 | 0.29% |
| PUSH | 6,200 | 0.22% |
| CMOV | 6,162 | 0.22% |
| NEG | 5,208 | 0.19% |
| SBB | 2,256 | 0.08% |
| MOVUPS | 1,469 | 0.05% |
| MUL | 1,322 | 0.05% |
| MOVDQU | 1,287 | 0.05% |
| NOT | 1,262 | 0.05% |
| POP | 1,005 | 0.04% |
| RET | 924 | 0.03% |
| MOVQ | 832 | 0.03% |
| INC | 779 | 0.03% |
| DEC | 753 | 0.03% |
| PUSHFQ | 383 | 0.01% |
| BTR | 287 | 0.01% |
| PUNPCKLQDQ | 265 | 0.01% |
| LOCK CMPXCHG16B | 262 | 0.01% |
| SHLD | 182 | 0.01% |
| PSHUFD | 159 | 0.01% |
| INT | 125 | 0.00% |
| PAUSE | 121 | 0.00% |
| MOVSD | 119 | 0.00% |
| XCHG | 86 | 0.00% |
| XORPS | 67 | 0.00% |
| MOVSX | 60 | 0.00% |
| MOVLHPS | 59 | 0.00% |
| LOCK CMPXCHG | 58 | 0.00% |
| SETBE | 56 | 0.00% |
| JE | 51 | 0.00% |
| BT | 46 | 0.00% |
| LOCK INC | 41 | 0.00% |
| SETAE | 39 | 0.00% |
| JNE | 32 | 0.00% |
| SETNS | 31 | 0.00% |
| PRIV_WRMSR | 29 | 0.00% |
| PRIV_CPUID | 29 | 0.00% |
| NOP | 19 | 0.00% |
