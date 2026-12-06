# bdll — VM step-2 ISA (byte-verified)

Chain-walking + jump-table enumeration.

- Dispatcher base: `0x17fffb669`
- Step-1 handlers: 2758
- **Step-2 unique handlers: 5183** ← REAL VM OPS

## Operation frequency

| Op | Count |
|---|---|
| ADD | 3839 |
| XOR | 3695 |
| MUL | 3569 |
| SUB | 3135 |
| CMP | 3013 |
| SHIFT | 2568 |
| AND | 847 |
| MEM_DEREF | 674 |
| OR | 322 |
| XCHG | 18 |
| ROTATE | 17 |
| CTRL_FLOW | 1 |
