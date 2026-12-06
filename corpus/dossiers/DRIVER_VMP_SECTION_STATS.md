# EAC Driver — VMP executable section stats

The unnamed executable section at 0x14038d000 is the main VMP code region.

- VA: 0x14038d000
- Size: 42,700,800 bytes (40.7 MB)

## Instruction-pattern counts

| Pattern | Count |
|---|---|
| Murmur fmix64 const (0xFF51AFD7ED558CCD) | 0 |
| splitmix64 m2 const (0x94D049BB133111EB) | 1 |
| movdqa xmm reg-reg | 0 |
| `jmp rax` terminators | 15,998 |
| lea rsp,-0x1c0 exit prologue | 13,317 |
| calls to primary dispatcher 0x14038d063 | 9191 |
