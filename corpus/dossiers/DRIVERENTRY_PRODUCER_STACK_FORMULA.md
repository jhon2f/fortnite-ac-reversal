# Current DriverEntry producer — stack-captured lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x141644A01`  
**Final jump:** `0x141646AC6`  
**Capture:** internal VMPLift index 271, `extract/driverentry_producer_stack_state.bin` plus `.stack.bin`

## Verified result

Captured-stack Unicorn replay matches the current VMPLift producer branch to
`0x1403C595C`. For `input0 = qword [initial_r12+0x00]`, the 1,965 instructions
before the final jump reduce to:

```text
slot_198 = 0xE683095232CE7390
slot_1B0 = input0 + 0x29622B1EBC25E053  (mod 2^64)
next     = input0 + 0x2F3513C05A33816E  (mod 2^64)
```

All three outputs match independent captured-stack Unicorn replay on the baseline
and seven input mutations (8/8, zero faults, zero mismatches). Machine output:
`extract/driverentry_producer_stack_formula.json`.

The baseline is:

```text
input0   = 0xD0CAEC40E608D7EE
slot_198 = 0xE683095232CE7390
slot_1B0 = 0xFA2D175FA22EB841
next     = 0x1403C595C
```

## Difference from the legacy capture

The legacy context/GPR-only replay uses a zero-initialized stack and leaves
`slot_198=0xD7A2BD917B619159`. The current captured stack instead produces
`0xE683095232CE7390`, independent of `input0` on this path. The `+0x1B0` and next
formulas are unchanged.

This independently confirms the handler-230 finding that stack/local bytes can
change semantic outputs even when the context rolling key is unchanged. The
current producer's `+0x1B0 = next + 0xFA2D175E61F25EE5` relation remains valid.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_driverentry_producer_stack.py
```

Expected: `PASS steps=1965 validated=8 faulting=0 outputs=3`.

## Scope and next action

Exact for the current captured synthetic context/GPR/stack path only; no other
memory states or live DriverEntry coverage are claimed. The next target is the
current outer-loop capture at internal index 273 with its full stack. Do not apply
legacy zero-stack formulas to new captures without validation.
