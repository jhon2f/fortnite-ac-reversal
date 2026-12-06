# EAC Every `int <imm8>` Interrupt Trap

Generated: 2026-11-23 14:07:10

Every INT instruction across every EAC PE.  Interrupt vectors are system-level traps: int3=debug-break, int 0x29=RtlFailFast2, int 0x2d=kernel debugger prompt, int 0x2e=legacy NT syscall.

| binary | total int sites | int3 | int 0x29 | int 0x2d | int 0x2e | other |
|---|---:|---:|---:|---:|---:|---:|
| driver | 1,306 | 1,157 | 149 | 0 | 0 | 0 |
| bdll | 81 | 41 | 40 | 0 | 0 | 0 |
| adll | 349 | 347 | 2 | 0 | 0 | 0 |
| eossdk | 145 | 145 | 0 | 0 | 0 | 0 |
| launcher | 5,468 | 5,468 | 0 | 0 | 0 | 0 |
| svc | 4,792 | 4,791 | 0 | 0 | 0 | 1 |
| **TOTAL** | **12,141** | — | — | — | — | — |

## driver — 1,306 int sites

| vector | count | semantic |
|---|---:|---|
| `0x3` | 1,157 | breakpoint |
| `0x29` | 149 | RtlFailFast2 (Windows anti-tamper) |

### int 0x29 sites (RtlFailFast2 — anti-tamper bugcheck)

| VA |
|---|
| `0x14038d05f` |
| `0x14038d5b3` |
| `0x14038d9df` |
| `0x14038ffa5` |
| `0x140395143` |
| `0x14039f6da` |
| `0x1403a82c0` |
| `0x1403aa895` |
| `0x1403ab824` |
| `0x1403abab3` |
| `0x1403ac960` |
| `0x1403acf92` |
| `0x1403ad21d` |
| `0x1403ae6b6` |
| `0x1403aefd7` |
| `0x1403afd7d` |
| `0x1403aff4d` |
| `0x1403b0ed9` |
| `0x1403b1e8e` |
| `0x1403b2c2f` |
| `0x1403b8212` |
| `0x1403bacc5` |
| `0x1403bcfe7` |
| `0x1403befb1` |
| `0x1403bf632` |
| `0x1403c0989` |
| `0x1403c1914` |
| `0x1403c317e` |
| `0x1403c64fa` |
| `0x1403c8608` |

## bdll — 81 int sites

| vector | count | semantic |
|---|---:|---|
| `0x3` | 41 | breakpoint |
| `0x29` | 40 | RtlFailFast2 (Windows anti-tamper) |

### int 0x29 sites (RtlFailFast2 — anti-tamper bugcheck)

| VA |
|---|
| `0x180008cec` |
| `0x180393fc6` |
| `0x18039b8d0` |
| `0x1803a2671` |
| `0x1803a49bc` |
| `0x1803a69c9` |
| `0x1803a8951` |
| `0x1803ac494` |
| `0x1803acc70` |
| `0x1803b7770` |
| `0x1803b8818` |
| `0x1803b9950` |
| `0x1803baeb6` |
| `0x1803bef29` |
| `0x1803beff9` |
| `0x1803c01aa` |
| `0x1803c718d` |
| `0x1803cee3e` |
| `0x1803d5243` |
| `0x1803d6f02` |
| `0x1803da363` |
| `0x1803df87b` |
| `0x1803e301e` |
| `0x1803e8ec1` |
| `0x1803ea303` |
| `0x1803efbf2` |
| `0x1803f84e5` |
| `0x1803f8d2f` |
| `0x1803f9eaa` |
| `0x1803fb15f` |

## adll — 349 int sites

| vector | count | semantic |
|---|---:|---|
| `0x3` | 347 | breakpoint |
| `0x29` | 2 | RtlFailFast2 (Windows anti-tamper) |

### int 0x29 sites (RtlFailFast2 — anti-tamper bugcheck)

| VA |
|---|
| `0x18005cc45` |
| `0x18005cd02` |

## eossdk — 145 int sites

| vector | count | semantic |
|---|---:|---|
| `0x3` | 145 | breakpoint |

## launcher — 5,468 int sites

| vector | count | semantic |
|---|---:|---|
| `0x3` | 5,468 | breakpoint |

## svc — 4,792 int sites

| vector | count | semantic |
|---|---:|---|
| `0x3` | 4,791 | breakpoint |
| `0x81` | 1 | unknown |

