# DriverEntry chain — DYNAMIC EMULATION (unicorn)

Byte-verified VMP execution starting from first handler 0x142517718.

## Execution statistics

- Instructions emulated: 1018
- Handler-to-handler transitions (jmp rax): 2
- Unique handlers visited: 2

## Formula verified

- Step 0 @ `0x142517718` jumped to `0x1404405d8`
- Formula predicted: `0x1404405d8`
- MATCH: YES

## Handler transition trace (first 200)

| # | From VA | → | To VA |
|---|---|---|---|
| 1 | `0x142517757` | → | `0x1404405d8` |
| 2 | `0x14242a1cb` | → | `0x1403ca54b` |
