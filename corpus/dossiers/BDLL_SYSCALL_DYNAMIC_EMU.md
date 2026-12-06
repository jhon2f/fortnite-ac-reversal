# b.dll syscall arithmetic — DYNAMIC emulation (byte-verified)

## Setup

Unicorn CPU emulator executes the exact byte range
0x1800273eb..0x180027410 (the SSN-computation arithmetic before the syscall at 0x180027410).

## Byte-verified arithmetic sequence

```asm
0x1800273eb: imul   ecx, esi, 0xc2957e66
0x1800273f1: xor    ecx, 0xc183ecff
0x1800273f7: imul   ecx, ebx
0x1800273fa: imul   eax, esi, 0x978a3752
0x180027400: xor    eax, ecx
0x180027402: xor    eax, 0xc13e8e7d
; syscall @ 0x180027410 (with the computed eax)
```

## Emulation results (various inputs)

| esi input | ebx input | Computed SSN (eax) |
|---|---|---|
| `0x12345678` | `0x0001` | `0x3ffb9b22` |
| `0x12345678` | `0x0100` | `0x7b56db0d` |
| `0x12345678` | `0xffff` | `0x515564dc` |
| `0xdeadbeef` | `0x0001` | `0xf1715636` |
| `0xdeadbeef` | `0x0100` | `0x81e5caf3` |
| `0xdeadbeef` | `0xffff` | `0xd74ba9c8` |
| `0x55667788` | `0x0001` | `0x12bd7322` |
| `0x55667788` | `0x0100` | `0x9792c0ed` |
| `0x55667788` | `0xffff` | `0x62958cdc` |
| `0x41424344` | `0x0001` | `0xcefe0052` |
| `0x41424344` | `0x0100` | `0xd6c24eb5` |
| `0x41424344` | `0xffff` | `0x5f3affac` |

## Conclusion

The arithmetic is deterministic. Once the runtime values of `esi` and `ebx`
are known (set by the preceding hash-lookup call sequence), the final SSN is
exactly computable. To recover real SSNs at runtime, intercept the input
registers via a kernel-level hook OR dynamically emulate the full call chain
from the function entry.
