# DriverEntry +0x1B0 producer — validated arithmetic lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x141644A01`  
**Final dispatch:** `0x141646AC6: jmp rax`  
**Input state:** `extract/driverentry_producer_state.bin` (complete VM context and all 16 GPRs)

## Result

For the captured concrete path, with `input0 = qword [initial_r12 + 0x00]`, the
1,965 instructions before the final jump reduce to:

```text
qword [r12 + 0x1B0] = input0 + 0x29622B1EBC25E053  (mod 2^64)
next_target         = input0 + 0x2F3513C05A33816E  (mod 2^64)
```

The actual store is visible at `0x141646A3D: mov [rsi+0x1B0], rcx` after `rsi`
has been made to address the active context. The formulas come from symbolic
execution of the complete handler, not from the final store alone.

Machine output, including raw Triton SMT and Z3 simplifications:
`extract/driverentry_producer_formula.json`.

## Differential validation

Every expression result below also matched an independent full-state Unicorn
replay. The baseline matches the original VMPLift trace exactly.

| `input0` | Produced `+0x1B0` | Next target | Result |
|---:|---:|---:|---|
| `0xD0CAEC40E608D7EE` (captured) | `0xFA2D175FA22EB841` | `0x1403C595C` | MATCH |
| `0x0000000000000000` | `0x29622B1EBC25E053` | `0x2F3513C05A33816E` | MATCH |
| `0x0000000000000001` | `0x29622B1EBC25E054` | `0x2F3513C05A33816F` | MATCH |
| `0x0000000000000002` | `0x29622B1EBC25E055` | `0x2F3513C05A338170` | MATCH |
| `0x0102030405060708` | `0x2A642E22C12BE75B` | `0x303716C45F398876` | MATCH |
| `0x7FFFFFFFFFFFFFFF` | `0xA9622B1EBC25E052` | `0xAF3513C05A33816D` | MATCH |
| `0x8000000000000000` | `0xA9622B1EBC25E053` | `0xAF3513C05A33816E` | MATCH |
| `0xFFFFFFFFFFFFFFFF` | `0x29622B1EBC25E052` | `0x2F3513C05A33816D` | MATCH |

## Loop-control consequence

Eliminating `input0` gives a direct relation between the two outputs:

```text
qword [r12 + 0x1B0] = next_target + 0xFA2D175E61F25EE5  (mod 2^64)
```

Thus, on this captured path, `+0x1B0` cannot be changed independently while
preserving the producer's next target. Selecting the observed loop trampoline
`next_target=0x1403C595C` necessarily produces the observed
`+0x1B0=0xFA2D175FA22EB841`.

This supersedes any interpretation of the earlier direct `+0x1B0` mutations as
states reachable through this producer path. Escaping or explaining the outer
loop now requires a different upstream path/state or same-epoch live state; it
cannot be achieved by varying only this producer's rolling key and retaining the
same successor.

## Scope

- Exact for the legacy captured context/GPR path with a zero-initialized replay
  stack and eight validated inputs; not a claim about untaken branches, other
  producer instances, or live DriverEntry state.
- The earlier incomplete byte/qword producer ASTs remain invalid and were not
  used. These formulas use the complete captured context and GPR state and are
  independently checked by Unicorn.
- Handler 230's separate affine formulas are in
  `DRIVERENTRY_HANDLER230_FORMULA.md`. The outer loop's zero-stack formulas are in
  `DRIVERENTRY_LOOP_FORMULA.md`. A current full-stack producer capture preserves
  `+0x1B0`/next but changes `+0x198`; see `DRIVERENTRY_PRODUCER_STACK_FORMULA.md`.
  DriverEntry is not complete.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_driverentry_producer.py
```

Expected: `PASS steps=1965 differentials=8`, zero mismatches. The script exits
nonzero if a non-faulting Unicorn replay disagrees with either formula.
