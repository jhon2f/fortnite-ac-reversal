# a.dll — VM instruction set CLASSIFIED (byte-verified)

Chain-walking formula: `next_VA = K3 + K1 + VIP + 0x17FFFBD3D`

## Summary

- Primary VMENTER: 629
- Step 0 template handlers: 629
- Unique step-1 VM opcodes: 233

## Operation frequency

| Op | Count |
|---|---|
| SUB | 233 |
| AND | 232 |
| ADD | 4 |
| MEM_DEREF | 4 |
| MUL | 1 |
| XOR | 1 |
