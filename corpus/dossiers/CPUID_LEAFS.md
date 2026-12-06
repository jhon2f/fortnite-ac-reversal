# EAC CPUID Leaves Queried

Generated: 2026-11-23 14:45:55

For every `cpuid` instruction in every PE, resolved the preceding `mov eax, imm32` (or `xor eax,eax`) to get the CPUID leaf queried.

| binary | cpuid w/ resolved leaf | distinct leaves |
|---|---:|---:|
| driver | 1 | 1 |
| bdll | 0 | 0 |
| adll | 1 | 1 |
| eossdk | 0 | 0 |
| launcher | 0 | 0 |
| svc | 1 | 1 |

## Union of all distinct CPUID leaves across EAC

| leaf | total count across EAC | known meaning |
|---|---:|---|
| `0x0` | 3 | Basic Info (vendor + max leaf) |

## driver — 1 CPUID calls

| leaf | count | meaning |
|---|---:|---|
| `0x0` | 1 | Basic Info (vendor + max leaf) |

## adll — 1 CPUID calls

| leaf | count | meaning |
|---|---:|---|
| `0x0` | 1 | Basic Info (vendor + max leaf) |

## svc — 1 CPUID calls

| leaf | count | meaning |
|---|---:|---|
| `0x0` | 1 | Basic Info (vendor + max leaf) |

