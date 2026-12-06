# EAC — VMP opcode tables are per-binary private

Byte-verified via K1/K3 set-intersection analysis.

## The result

| Binary pair | Shared K1 | Shared K3 |
|-------------|-----------|-----------|
| driver + b.dll | **0** | **0** |
| driver + a.dll | **0** | **0** |
| b.dll + a.dll | **0** | **0** |
| All 3 | **0** | **0** |

## Verified count

- Unique K3 across driver's 10,752 handlers: 4,058
- Unique K3 across b.dll's 772 double-write handlers: 465
- Unique K3 across a.dll's 782 handlers: 238
- **Total unique K3 across all 3 binaries: 4,761** = 4,058 + 465 + 238
  (no overlap)
- K1 per binary all unique within binary, **zero overlap across binaries**

## Interpretation

**Each binary was VMProtect-compiled independently** with its own
CSPRNG seed. The VMP engine generates K1/K2/K3 as compile-time
secrets per binary, so:

1. **Driver's K3=0xd0e899d0ba13a537 (opcode "ADD" say) ≠ b.dll's K3**
   for the same semantic operation
2. A symbolic lift of driver's VM does NOT help understand b.dll's VM
3. Each binary must be lifted/labeled from scratch

This is a well-known VMProtect property: VMs are compiled to have
no shared opcode table between protected modules. Even if EAC has
the "same" instruction set conceptually (ADD, MUL, LOAD, STORE,
JMP...), the K3 identifier for each is per-binary.

## Consequence for RE strategy

**Option A: lift each binary's VM independently** (expensive but
correct):
- Symbolic execution per handler body
- Infer operation per K3 group
- ~4,058 handlers for driver + 465 for b.dll + 238 for a.dll
- Each binary needs its own semantic map

**Option B: fingerprint handlers across binaries** (cheaper):
- Group handlers by body shape (what memory ops, what arithmetic)
- A handler body saying "mov rcx, [r12+slotX]; add rcx, <imm>; mov
  [r12+slotY], rcx" is semantically "ADD immediate" regardless of K3
- Match driver's "ADD immediate" group to b.dll's group with same body
- Transfer labels structurally even though K3 differs

**Option C: use cross-binary code sharing** (limited):
- 103 byte-identical native (non-VMP) functions exist across binaries
- But those are the NON-virtualized shared code — doesn't help with
  VM opcodes

The current analysis has proven:
- Structural VMP architecture IS shared (2 dispatchers, 448B frame,
  same template)
- VM OPCODE TABLE is private per binary

## Why VMProtect does this

Security property: even if an adversary fully reverses one binary's
VM, they cannot "replay" that knowledge against another. The protection
is per-image. This defeats the "build one lifter, run it against
anything VMProtect-compiled" attack.

## Reproducibility

```python
import json
d1 = json.load(open('extract/primary_handler_full_keys_v2.json'))
d2 = json.load(open('extract/bdll_handler_keys_v2.json'))
d3 = json.load(open('extract/adll_handler_keys.json'))
k3_d1 = set(h['k3'] for h in d1)
k3_d2 = set(h['k3'] for h in d2)
k3_d3 = set(h['k3'] for h in d3)
assert len(k3_d1 & k3_d2) == 0
assert len(k3_d1 & k3_d3) == 0
assert len(k3_d2 & k3_d3) == 0
```
