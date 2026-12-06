# b.dll — VM instruction set CLASSIFIED (byte-verified)

Chain-walking formula: `next_VA = K3 + K1 + VIP + 0x17FFFB669`

## Summary

- Primary VMENTER sites: 5,025
- Unique step-1 VM opcodes: 2758
- Dispatcher base: `0x17fffb669`

## Operation frequency

| Op | Handler count | % |
|---|---|---|
| AND | 2680 | 97.2% |
| SUB | 2669 | 96.8% |
| MEM_DEREF | 131 | 4.7% |
| SYSCALL | 119 | 4.3% |
| XOR | 71 | 2.6% |
| XCHG | 58 | 2.1% |
| CTRL_FLOW | 45 | 1.6% |
| CPUID | 7 | 0.3% |
| CMP | 4 | 0.1% |
| ADD | 3 | 0.1% |
| RDTSC | 2 | 0.1% |
| MUL | 1 | 0.0% |

## Top 30 tag combinations

- `SUB,AND`: 2367
- `SYSCALL,SUB,AND`: 114
- `SUB,AND,MEM_DEREF`: 62
- `XCHG,SUB,AND`: 47
- `CTRL_FLOW`: 45
- `SUB,XOR,AND`: 27
- `SUB,XOR,AND,MEM_DEREF`: 26
- `MEM_DEREF`: 15
- `AND`: 10
- `XOR,MEM_DEREF`: 10
- `XCHG,SUB,AND,MEM_DEREF`: 8
- `CPUID,SUB,AND`: 7
- `XOR`: 4
- `ADD,SUB,AND,CMP,MEM_DEREF`: 2
- `RDTSC,SUB,AND`: 2
- `AND,MEM_DEREF`: 2
- `SYSCALL,SUB,AND,MEM_DEREF`: 2
- `SYSCALL,SUB,XOR,AND`: 1
- `XOR,AND`: 1
- `XCHG,MEM_DEREF`: 1
- `SUB,MUL,XOR,CMP`: 1
- `ADD,SUB,CMP,MEM_DEREF`: 1
- `SYSCALL,MEM_DEREF`: 1
- `XCHG,SUB,XOR,AND,MEM_DEREF`: 1
- `SYSCALL,XCHG,SUB,AND`: 1
