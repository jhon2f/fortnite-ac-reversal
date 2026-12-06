# EAC driver — DEEP semantic classification of 5,007 VM opcodes

Byte-verified via disassembly of each step-1 handler body (first 50 insns).

## Operation presence (each handler can have multiple tags)

| Operation category | Handler count | % of 5007 |
|---|---|---|
| AND | 4648 | 92.8% |
| SUB | 4610 | 92.1% |
| XOR | 970 | 19.4% |
| MEM_DEREF | 491 | 9.8% |
| XCHG | 109 | 2.2% |
| CPUID | 45 | 0.9% |
| CTRL_FLOW_ONLY | 38 | 0.8% |
| WRMSR | 32 | 0.6% |
| RDMSR | 25 | 0.5% |
| INVLPG | 7 | 0.1% |
| OUT | 6 | 0.1% |
| IN | 3 | 0.1% |
| ADD_HEAVY | 1 | 0.0% |
| COMPARE | 1 | 0.0% |
| COND_BR | 1 | 0.0% |

## Top 50 combined tag patterns

- `SUB,AND`: 3747
- `SUB,XOR,AND`: 421
- `SUB,XOR,AND,MEM_DEREF`: 212
- `XOR,MEM_DEREF`: 173
- `XOR`: 96
- `XCHG,SUB,AND`: 73
- `SUB,AND,MEM_DEREF`: 40
- `CTRL_FLOW_ONLY`: 38
- `CPUID,SUB,AND`: 34
- `WRMSR,SUB,AND`: 22
- `MEM_DEREF`: 16
- `RDMSR,SUB,AND`: 13
- `XCHG,SUB,AND,MEM_DEREF`: 12
- `AND`: 12
- `XOR,AND,MEM_DEREF`: 12
- `XOR,AND`: 10
- `XCHG,XOR,MEM_DEREF`: 8
- `WRMSR,SUB,XOR,AND`: 7
- `OUT,SUB,AND`: 6
- `RDMSR,SUB,XOR,AND`: 6
- `RDMSR,XOR`: 6
- `INVLPG,SUB,AND`: 5
- `XCHG,XOR`: 5
- `AND,MEM_DEREF`: 4
- `CPUID`: 4
- `XCHG,MEM_DEREF`: 3
- `XCHG`: 3
- `XCHG,SUB,XOR,AND,MEM_DEREF`: 3
- `CPUID,XOR`: 3
- `IN,SUB,AND`: 2
- `CPUID,XOR,MEM_DEREF`: 2
- `WRMSR,XOR,MEM_DEREF`: 2
- `CPUID,SUB,XOR,AND,MEM_DEREF`: 1
- `CPUID,IN,SUB,AND`: 1
- `XCHG,SUB,XOR,AND`: 1
- `INVLPG,SUB,AND,MEM_DEREF`: 1
- `INVLPG,SUB,XOR,AND,MEM_DEREF`: 1
- `WRMSR,XCHG,SUB,AND`: 1
- `ADD_HEAVY,SUB,XOR,AND,COMPARE,COND_BR,MEM_DEREF`: 1
