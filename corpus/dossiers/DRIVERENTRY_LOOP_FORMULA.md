# DriverEntry loop handler — full-state symbolic lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x140BFC0CD`  
**Final dispatch:** `0x140BFE06C: jmp rax`  
**Input state:** `extract/driverentry_loop_state.bin`  
**Symbolic input:** initial qword `[r12+0x1B0]`, named `input0`

## Result

Full captured-state Triton execution completes the 2,074 instructions before the
final jump and produces exact path-specific bitvector expressions for both:

```text
control_after = qword [r12+0x1B0] after the handler
next_target   = RAX at 0x140BFE06C
```

The raw unrolled Triton SMT and Z3 simplifications are preserved in
`extract/driverentry_loop_formula.json`. Unlike handler 230 and the producer,
these expressions do **not** currently reduce to concise affine C. They contain
comparison-derived predicates and low-byte masks, including thresholds
`0x795DEE658E7DB537` and `0xCA885DB977BA783D`. No simplified universal branch
classifier is claimed.

At the captured input `0xFA2D175FA22EB841`, the exact formulas evaluate to:

```text
control_after = 0xFA2D175FA22EB841
next_target   = 0x1403C595C
```

This independently reproduces the observed self-loop trampoline.

## Validated non-faulting differentials

Every prediction in this table exactly matches Unicorn for both `control_after`
and `next_target`:

| Initial `+0x1B0` | `control_after` | Next target |
|---:|---:|---:|
| `0xFA2D175FA22EB841` (captured) | `0xFA2D175FA22EB841` | `0x1403C595C` |
| `0x7FFFFFFFFFFFFFFF` | `0x1C92B7F571FCD009` | `0x14043E38E` |
| `0x8000000000000000` | `0x1C92B7F571FCD009` | `0x140492618` |
| `0xFFFFFFFFFFFFFFFF` | `0xFA2D175FA22EB841` | `0x1403C595C` |
| `0x795DEE658E7DB538` | `0x1C92B7F571FCD009` | `0x140492618` |
| `0xCA885DB977BA783C` | `0x1C92B7F571FCD009` | `0x140492618` |
| `0xCA885DB977BA783D` | `0x1C92B7F571FCD009` | `0x14043E38E` |
| `0xCA885DB977BA783E` | `0xFA2D175FA22EB841` | `0x1403C595C` |
| `0xFA2D175FA22EB840` | `0xFA2D175FA22EB841` | `0x1403C595C` |
| `0xFA2D175FA22EB842` | `0xFA2D175FA22EB841` | `0x1403C595C` |

## Faulting mutations — not valid exit evidence

The following inputs fault at `0x140BFC3A5` with an Unicorn invalid memory write
before the final jump:

```text
0x0000000000000000  0x0000000000000001
0x0000000000000002  0x00000000000000FF
0x0000000000010000  0x0000000100000000
0x795DEE658E7DB536  0x795DEE658E7DB537
```

Triton's path expression evaluates `next_target=0x140492618` for these inputs,
but there is no corresponding completed Unicorn dispatch. They therefore remain
faulting mutations, **not** verified transitions to `0x140492618`. This preserves
the retraction of the earlier incomplete-state zero/one escape claim.

## Scope and interpretation

- Exact formulas cover the legacy captured context/GPR path with a
  zero-initialized replay stack and all state other than initial `+0x1B0` fixed.
  A current full-stack capture produces byte-identical `control_after` and `next`
  SMT expressions and adds an exact `slot_198` expression; see
  `DRIVERENTRY_LOOP_STACK_FORMULA.md`.
- Ten completed Unicorn runs validate both outputs; eight faulting runs are
  reported separately and never counted as matches.
- Untaken branches, arbitrary live states, and other handler instances are not
  covered. The two threshold constants identify embedded predicates, not a fully
  recovered source-level condition.
- Combined with `DRIVERENTRY_PRODUCER_FORMULA.md`, the observed producer/loop
  self-cycle is now reproduced by exact formulas. Escaping it still requires a
  different upstream path or same-epoch live state, not another low-value
  `+0x1B0` sweep.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_driverentry_loop.py
```

Expected: `PASS steps=2074 validated=10 faulting=8`. The script exits nonzero on
any mismatch in a completed Unicorn comparison.
