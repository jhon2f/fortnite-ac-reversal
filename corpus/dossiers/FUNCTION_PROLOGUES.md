# EAC Function-Prologue Byte-Pattern Count

Generated: 2026-11-23 14:56:59

Byte-grep common x64 function-prologue sequences per PE.  Each hit = a candidate function start.  Lower bound on function count.

| binary | total prologue hits |
|---|---:|
| driver | 9,564 |
| bdll | 5,895 |
| adll | 724 |
| eossdk | 37,727 |
| launcher | 6,930 |

## driver

| prologue pattern | count |
|---|---:|
| `push rbp; mov rbp, rsp` | 8,067 |
| `mov [rsp+?], rbx (saveregs-style)` | 553 |
| `sub rsp, 0x28 (jmp thunk)` | 380 |
| `push rbx; push rbp; push rsi` | 223 |
| `push rbp; push rdi` | 135 |
| `push rbx; sub rsp, 0x20` | 96 |
| `push rbx; sub rsp, 0x30` | 72 |
| `push rbx; sub rsp, 0x40` | 36 |
| `mov [rsp+8], rbx; push rdi` | 2 |
| `mov [rsp+8], rbx; push rbx` | 0 |
| `push rbp; push rdi; push rsi` | 0 |
| `push r12; push rbp` | 0 |
| `push r14; push rbx` | 0 |

## bdll

| prologue pattern | count |
|---|---:|
| `push rbp; mov rbp, rsp` | 4,144 |
| `mov [rsp+?], rbx (saveregs-style)` | 779 |
| `sub rsp, 0x28 (jmp thunk)` | 443 |
| `push rbx; push rbp; push rsi` | 199 |
| `push rbx; sub rsp, 0x20` | 196 |
| `push rbp; push rdi` | 69 |
| `push rbx; sub rsp, 0x30` | 50 |
| `push rbx; sub rsp, 0x40` | 13 |
| `mov [rsp+8], rbx; push rdi` | 1 |
| `push r14; push rbx` | 1 |
| `mov [rsp+8], rbx; push rbx` | 0 |
| `push rbp; push rdi; push rsi` | 0 |
| `push r12; push rbp` | 0 |

## adll

| prologue pattern | count |
|---|---:|
| `push rbp; mov rbp, rsp` | 261 |
| `mov [rsp+?], rbx (saveregs-style)` | 221 |
| `sub rsp, 0x28 (jmp thunk)` | 119 |
| `push rbx; sub rsp, 0x20` | 60 |
| `push rbx; push rbp; push rsi` | 27 |
| `push rbx; sub rsp, 0x30` | 17 |
| `push rbx; sub rsp, 0x40` | 9 |
| `push rbp; push rdi` | 9 |
| `mov [rsp+8], rbx; push rdi` | 1 |
| `mov [rsp+8], rbx; push rbx` | 0 |
| `push rbp; push rdi; push rsi` | 0 |
| `push r12; push rbp` | 0 |
| `push r14; push rbx` | 0 |

## eossdk

| prologue pattern | count |
|---|---:|
| `mov [rsp+?], rbx (saveregs-style)` | 20,805 |
| `sub rsp, 0x28 (jmp thunk)` | 4,508 |
| `push rbx; sub rsp, 0x20` | 4,012 |
| `mov [rsp+8], rbx; push rdi` | 3,750 |
| `push rbx; push rbp; push rsi` | 2,511 |
| `push rbp; push rdi` | 867 |
| `push rbx; sub rsp, 0x30` | 682 |
| `push rbx; sub rsp, 0x40` | 469 |
| `push rbp; mov rbp, rsp` | 123 |
| `mov [rsp+8], rbx; push rbx` | 0 |
| `push rbp; push rdi; push rsi` | 0 |
| `push r12; push rbp` | 0 |
| `push r14; push rbx` | 0 |

## launcher

| prologue pattern | count |
|---|---:|
| `mov [rsp+?], rbx (saveregs-style)` | 3,775 |
| `sub rsp, 0x28 (jmp thunk)` | 948 |
| `push rbx; sub rsp, 0x20` | 859 |
| `mov [rsp+8], rbx; push rdi` | 676 |
| `push rbx; push rbp; push rsi` | 348 |
| `push rbx; sub rsp, 0x30` | 156 |
| `push rbp; push rdi` | 113 |
| `push rbx; sub rsp, 0x40` | 55 |
| `push rbp; mov rbp, rsp` | 0 |
| `mov [rsp+8], rbx; push rbx` | 0 |
| `push rbp; push rdi; push rsi` | 0 |
| `push r12; push rbp` | 0 |
| `push r14; push rbx` | 0 |

