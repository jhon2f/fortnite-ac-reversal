# adll — VM step-2 ISA (byte-verified)

Chain-walking + jump-table enumeration.

- Dispatcher base: `0x17fffbd3d`
- Step-1 handlers: 233
- **Step-2 unique handlers: 406** ← REAL VM OPS

## Operation frequency

| Op | Count |
|---|---|
| ADD | 299 |
| SUB | 282 |
| MUL | 276 |
| XOR | 275 |
| CMP | 199 |
| SHIFT | 154 |
| MEM_DEREF | 30 |
| AND | 25 |
| OR | 7 |
| XCHG | 3 |
