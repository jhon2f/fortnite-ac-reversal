# EAC Driver — Murmur fmix64 constant register distribution

Each of the 1176 sites that load constant `0xFF51AFD7ED558CCD` via `movabs` loads it into a target register. Distribution:

| Target register | Count | % |
|---|---|---|
| `rax` | 619 | 52.64% |
| `r8` | 163 | 13.86% |
| `rdx` | 158 | 13.44% |
| `r9` | 111 | 9.44% |
| `r10` | 63 | 5.36% |
| `r11` | 37 | 3.15% |
| `rsi` | 12 | 1.02% |
| `rdi` | 10 | 0.85% |
| `rcx` | 2 | 0.17% |
| `rbx` | 1 | 0.09% |

**1176 total sites** across all target registers.
