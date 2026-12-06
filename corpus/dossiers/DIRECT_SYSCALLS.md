# EAC Direct-Syscall (Hell's Gate / plain) Byte-Pattern Scan

Generated: 2026-11-23 14:43:25

Byte-pattern scan for direct syscalls with static SSN:

- **Hellgate**: `b8 <SSN32> 4c 8b d1 0f 05` = `mov eax, SSN; mov r10, rcx; syscall`
- **Plain**:   `b8 <SSN32> 0f 05` = `mov eax, SSN; syscall`

| binary | hellgate | plain | total direct-SSN sites |
|---|---:|---:|---:|
| driver | 0 | 0 | 0 |
| bdll | 0 | 0 | 0 |
| adll | 0 | 0 | 0 |
| eossdk | 0 | 0 | 0 |
| launcher | 0 | 0 | 0 |
| **TOTAL** | — | — | **0** |

