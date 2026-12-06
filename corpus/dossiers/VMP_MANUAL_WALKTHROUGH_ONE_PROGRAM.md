# VMP manual walkthrough — one complete VM program end-to-end

Byte-verified semantic interpretation of chain `0x14046f73c`.

## Chain identity

- VMENTER VA: `0x14046f73c`
- VIP seed: `0x8ea2345f65759de4`
- First handler: `0x1416d9281`
- Total instructions: 683
- Handler transitions: 2
- Reached natural VMEXIT: True

## VM program structure (by handler segment)

### Handler segment 1: `0x1416d9281` (steps 1..13, 13 insns)

**Slots read**: ['0x0', '0xc0']

**Slots written** (with values):
- `0x0` = `0x76beec79c45d4a04`
- `0x198` = `0x7e985fb74f1213d4`
- `0x1a0` = `0x22abc2e62e8f76c3`

**Instruction types**: [('mov', 4), ('movabs', 4), ('add', 4), ('jmp', 1)]

**SEMANTIC**: writes_primary_operand, writes_secondary_operand, advances_VIP, reads_dispatcher_base, control_flow

### Handler segment 2: `0x1403beb2e` (steps 14..649, 636 insns)

**Slots read**: ['0x1a0', '0xa8', '0xf0']

**Slots written** (with values):
- `0x0` = `0xe4687ac06092dc1`
- `0x198` = `0x1c3f3c63a6d2fe38`
- `0x1a0` = `0x14040458a`
- `0x50` = `0x10000000`
- `0x8` = `0x10000000`
- `0xf0` = `-0xc6ddebbbb17e9f2`

**Instruction types**: [('mov', 166), ('xor', 77), ('shr', 69), ('imul', 68), ('movabs', 66), ('add', 59), ('sub', 29), ('and', 24), ('or', 19), ('cmp', 13), ('sete', 8), ('lea', 7), ('seta', 6), ('shl', 6), ('movzx', 6), ('adc', 3), ('jmp', 2), ('mul', 2), ('push', 1), ('setb', 1), ('sbb', 1), ('not', 1), ('setne', 1), ('pop', 1)]

**SEMANTIC**: writes_primary_operand, writes_secondary_operand, advances_VIP, control_flow, multiplication, xor_mix, shifting

### Handler segment 3: `0x140436f50` (steps 650..683, 34 insns)

**Slots read**: ['0x10', '0x18', '0x20', '0x28', '0x30', '0x38', '0x40', '0x48', '0x8']

**Slots written** (with values):

**Instruction types**: [('mov', 16), ('movups', 16), ('call', 1), ('ret', 1)]

**SEMANTIC**: control_flow

## Overall VM program interpretation

Chain `0x14046f73c` executes 683 instructions across 3 handler segments.

- All slots read: `['0x0', '0x10', '0x18', '0x1a0', '0x20', '0x28', '0x30', '0x38', '0x40', '0x48', '0x8', '0xa8', '0xc0', '0xf0']`
- All slots written: `['0x0', '0x198', '0x1a0', '0x50', '0x8', '0xf0']`

### Final VM state

- Final VIP: `0xe4687ac06092dc1`
- Final primary operand: `0x1c3f3c63a6d2fe38`
- Final secondary operand: `0x14040458a`

### Semantic purpose (inferred from behavior)

This chain:
1. Entered with seed `0x8ea2345f65759de4` and advanced VIP through 3 handler steps
2. Touched context slots `['0x0', '0x198', '0x1a0', '0x50', '0x8', '0xf0']...` (likely operand setup)
3. Performed mixed arithmetic (68 imul, 77 xor, 63 add)
4. Exited via `ret` (natural VMEXIT = True)
5. Final primary operand `0x1c3f3c63a6d2fe38` is the computed result returned to caller

This is a short arithmetic-mix chain — possibly a HASH_STEP or a per-handler state-update function. The lack of external memory touches (all reads/writes stay in r12 context) means it is pure computation, not memory-scanning.
