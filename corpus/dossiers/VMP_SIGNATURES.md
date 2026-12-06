# EAC VMProtect Handler/Dispatcher Byte-Signature Scan

Generated: 2026-11-23 15:15:30

Byte-grep known VMProtect byte-level patterns across every PE.

| signature | driver | bdll | adll | eossdk | launcher | svc |
|---|---:|---:|---:|---:|---:|---:|
| `lea rsp,[rsp-0x1c0] VMENTER` | 13317 | 6369 | 670 | 0 | 0 | 0 |
| `movabs ...fmix64 M1` | 1176 | 0 | 0 | 0 | 0 | 0 |
| `movabs ...fmix64 M2` | 0 | 0 | 0 | 0 | 0 | 0 |
| `movabs ...xxHash64 PRIME1` | 0 | 0 | 0 | 0 | 0 | 0 |
| `jmp qword ptr [r13+rcx*8+disp]` | 0 | 0 | 0 | 0 | 0 | 0 |
| `movabs rax,0xff51afd7ed558ccd (fmix M1 load)` | 619 | 0 | 0 | 0 | 0 | 0 |
| `imul rax, rcx  VMP mixer` | 11385 | 6291 | 441 | 157 | 28 | 0 |
| `shr rax, 0x3c VMP opcode-extract` | 3379 | 1733 | 6 | 4 | 4 | 0 |
| `shl ecx, 0x15 VMP VIP-pack` | 596 | 245 | 18 | 44 | 40 | 0 |
| `shr r13, 0x15 VMP VIP-unpack` | 66 | 24 | 2 | 0 | 0 | 0 |
| `and dl, 0x3f VMP 6-bit opcode` | 334 | 373 | 8 | 1 | 1 | 2 |
| `ret 0 (handler exit)` | 149 | 121 | 27 | 592 | 194 | 28 |

