# EAC driver — Step 2 unlocked via jump-table enumeration

Byte-verified extraction of jump-table entries at each step-1 handler.

## Summary

- Step-1 handlers analyzed: 5007
- Total unique step-2 targets: **9468**

## Jump-table size distribution

- 1 entries: 2091 step-1 handlers
- 2 entries: 1228 step-1 handlers
- 3 entries: 717 step-1 handlers
- 4 entries: 391 step-1 handlers
- 5 entries: 246 step-1 handlers
- 6 entries: 122 step-1 handlers
- 7 entries: 100 step-1 handlers
- 8 entries: 112 step-1 handlers

## Step-2 operation frequency

| Op | Count | % of 9468 |
|---|---|---|
| ADD | 6870 | 72.6% |
| XOR | 6792 | 71.7% |
| MUL | 6579 | 69.5% |
| SUB | 5641 | 59.6% |
| CMP | 5499 | 58.1% |
| SHIFT | 4444 | 46.9% |
| MEM_DEREF | 1992 | 21.0% |
| AND | 1363 | 14.4% |
| OR | 556 | 5.9% |
| ROTATE | 27 | 0.3% |
| XCHG | 13 | 0.1% |
| CTRL_FLOW | 6 | 0.1% |
| DIV | 2 | 0.0% |
| INVLPG | 1 | 0.0% |
| RDMSR | 1 | 0.0% |
