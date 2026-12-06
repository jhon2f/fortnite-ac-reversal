# EAC driver - FINAL total VM opcode classification

Byte-verified across ALL step-1 + step-2 handlers.

## Summary

- Step-1 handlers: 5007
- Step-2 handlers: 9468
- Total unique handlers: 14475
- Classification coverage: **100.0%** (14474/14475)
- Pure control-flow (gateway only): 1

## Operation tag frequency

| Tag | Handler count |
|---|---|
| SUB | 10962 |
| XOR | 8585 |
| ADD | 7202 |
| MUL | 7046 |
| AND | 6499 |
| COMPARE | 5975 |
| SHIFT | 5209 |
| CALL_NATIVE | 4731 |
| VMEXIT_GATEWAY | 4540 |
| MEM_DEREF | 2685 |
| CMOV | 1885 |
| OR | 752 |
| CAS128 | 627 |
| PUSHFQ | 585 |
| NEG | 313 |
| XCHG | 142 |
| CAS64 | 79 |
| CAS32 | 76 |
| CPUID | 51 |
| WRMSR | 37 |
| ROTATE | 33 |
| RDMSR | 30 |
| NOT | 28 |
| IN | 13 |
| INVLPG | 10 |
| OUT | 9 |
| SIDT | 5 |
| DIV | 5 |
| FP_SSE | 4 |
| SGDT | 2 |
| RDPMC | 2 |
| CAS8 | 1 |
| WBINVD | 1 |
| PURE_CTRL | 1 |
