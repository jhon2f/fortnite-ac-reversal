# Current DriverEntry outer loop — stack-captured lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x140BFC0CD`  
**Final jump:** `0x140BFE06C`  
**Capture:** internal VMPLift index 273, `extract/driverentry_loop_stack_state.bin` plus `.stack.bin`

## Verified result

Captured-stack Unicorn replay exactly matches the current VMPLift branch to
`0x1403C595C`. With initial `input0 = qword [r12+0x1B0]`, full Triton execution
covers 2,074 instructions before the final jump and produces expressions for
`slot_198`, `control_after` (`slot_1B0`), and `next`.

Baseline:

```text
input0       = 0xFA2D175FA22EB841
slot_198     = 0xE683095232CE7390
control_after= 0xFA2D175FA22EB841
next         = 0x1403C595C
```

The raw `control_after` and `next` Triton SMT expressions are **byte-identical**
to the legacy zero-stack formulas in `extract/driverentry_loop_formula.json`.
The current stack therefore does not alter those two expressions on this captured
path. `slot_198` now also has an exact 1,878-character raw SMT expression; it does
not reduce to concise affine C.

All outputs match independent captured-stack Unicorn replay for ten completed
inputs. Eight low/equal-threshold inputs fault before final dispatch and are not
counted as valid comparisons or exits. There are zero mismatches.

Machine output: `extract/driverentry_loop_stack_formula.json`.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_driverentry_loop_stack.py
```

Expected: `PASS steps=2074 validated=10 faulting=8 outputs=3`.

## Scope and next action

This is exact for the current captured synthetic context/GPR/stack path only. It
does not establish live-driver behavior, concise source-level predicates, or an
escape from the observed self-loop. The same `+0x1B0` sweep is now closed for both
legacy and current stack captures. Further progress requires another path/handler
or real same-epoch delegated-entry state, not another repetition of these inputs.
