# EAC driver — VMP vector output slots full enumeration

Byte-verified via strict template-matched extraction of 10,752 handlers.

## Discovery

The VM has **MULTIPLE VECTOR OUTPUT SLOTS**, not just the single
`[r12+0x198]` we documented earlier. Different handler families write
their computed result (K2 + old_VIP) to DIFFERENT context slots.

## Slot distribution (10,752 handlers total)

| Slot `[r12+off]` | Handler count | Percentage |
|------------------|---------------|------------|
| 0x198            | 8,334         | 77.5% |
| 0x1a0            |   940         | 8.7% |
| 0x1b0            |   854         | 7.9% |
| 0x1a8            |   444         | 4.1% |
| 0x1ac            |    98         | 0.9% |
| 0x1a4            |    33         | 0.3% |
| 0x1a9            |    13         | 0.1% |
| 0x19c            |    13         | 0.1% |
| 0x199            |    10         | 0.1% |
| 0x1b8            |     5         | 0.0% |
| 0x1aa            |     3         | 0.0% |
| 0x1a2            |     2         | 0.0% |
| 0x1a1            |     2         | 0.0% |
| 0x19a            |     1         | 0.0% |

## Interpretation

This matches a real VM instruction set with multiple output
registers / destinations:

- **0x198 (primary)**: default result register — 77.5% of handlers
  dump their K2-derived output here. This is the "main VM register."
- **0x1a0**: secondary result — 8.7%. Like a "status register" or
  a second destination for 2-output opcodes.
- **0x1b0 (alt-dispatch)**: 7.9% — matches our earlier finding that
  alt-dispatcher chains use this slot.
- **0x1a8, 0x1ac, 0x1a4**: tertiary destinations — specialized
  opcodes (perhaps compare results, flag registers, condition codes).
- **Rare slots (0x19c, 0x199, 0x19a, 0x1b8, 0x1aa, 0x1a1, 0x1a2)**:
  1-13 handlers each. These are likely **sub-byte addressing** into
  the primary vector register — the VM can write to:
  - 0x198 (whole 8 bytes)
  - 0x199 (byte 1 of same register)
  - 0x19a (byte 2)
  - 0x19c (byte 4 — maybe a 32-bit write into the lower half)
  - 0x1a1, 0x1a2 (bytes into the next register)
  - etc.

This is like x86's AX / AL / AH / EAX / RAX — different bit-width
accesses to the same physical register. The VM simulates this at
the slot-offset level.

## Dispatcher base slot — single invariant

**ALL 10,752 handlers read dispatcher base from `[r12+0xc0]`.**
Confirmed 100% invariant. The dispatcher base slot is universal
across the driver's primary and alt chains.

## Updated handler count

- 10,752 handlers match the full template with variable vector slot
- vs. 8,334 if we require `[r12+0x198]` strictly
- vs. 9,064 from the original less-strict extraction

The 10,752 figure is the most accurate — counting all handlers that
conform to the VMP template with any valid output slot.

## Slot group interpretation

Grouping slots by probable opcode class:

| Group | Slots | Count | Meaning |
|-------|-------|-------|---------|
| Main 8-byte write | 0x198 | 8,334 | VM "add/sub/load/store" result |
| Sub-byte-1 | 0x199, 0x19a, 0x19c | 24 | Byte/word/dword write into slot 0x198 |
| Register 2 | 0x1a0 | 940 | Second output register (8-byte) |
| Reg2 sub | 0x1a1, 0x1a2, 0x1a4, 0x1a8, 0x1a9, 0x1aa, 0x1ac | 595 | Bytes/words into register 2 |
| Register 3 (alt) | 0x1b0 | 854 | Third register / alt-chain output |
| Reg3 sub | 0x1b8 | 5 | Byte into register 3 |

Roughly: **3 "VM output registers"** at 0x198, 0x1a0, 0x1b0,
each 8 bytes wide, with sub-byte addressing for certain opcodes.

## Reproducibility

```python
import pefile, re
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); raw = open(P,'rb').read()
# Template: 49 8B 04 24 48 B9 <K1> 48 01 C1 49 89 0C 24
#           48 BA <K2> 48 01 C2 49 89 94 24 <SLOT:4>
#           49 03 8C 24 C0 00 00 00 48 B8 <K3>
#           48 01 C8 FF E0
# SLOT varies; everything else is fixed.
```

Every slot count is bit-exact from on-disk bytes.
