# DriverEntry handler at internal index 209 — exact lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x140A1F89E`  
**Final jump:** `0x140A20C19`  
**Capture:** `extract/driverentry_handler209_stack_state.bin` plus `.stack.bin`

## Result

For `input0 = qword [initial_r12+0x00]`, the 1,171 instructions before the final
jump reduce to these modulo-2^64 operations:

```text
slot_198 = 0xA25E9ABDACB3E7BA
slot_1B0 = input0 + 0x33123F026F5D4CC2
next     = input0 + 0xFF5B12ABA03B03A8
```

The raw Z3 form of `slot_1B0` splits high and low bytes. A QF_BV solver proved
that expression equal to the ordinary 64-bit addition above (`expr != sum` is
UNSAT), so the split form is not a distinct operation.

Baseline:

```text
input0   = 0x00A4ED55A00812A5
slot_198 = 0xA25E9ABDACB3E7BA
slot_1B0 = 0x33B72C580F655F67
next     = 0x14043164D
```

`next=0x14043164D` is the previously verified unconditional trampoline to handler
`0x141B3533F`. This capture therefore covers the transition from the preceding
handler-`0x140A1F89E` loop into handler 230.

## Validation and reusable tooling

All three outputs pass 8/8 captured-stack Unicorn differentials with zero faults
or mismatches. Machine output: `extract/driverentry_handler209_formula.json`.

This run uses new generic `extract/lift_captured_handler.py`, which derives its
baseline from Unicorn rather than hardcoding expected outputs and requires either
captured stack input or explicit `--zero-stack`. As a regression, the generic
lifter reproduced every raw expression from the current producer lift exactly.

Reproduce handler 209:

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_captured_handler.py `
  --entry 0x140A1F89E --final-jmp 0x140A20C19 `
  --state extract/driverentry_handler209_stack_state.bin `
  --input-offset 0 --output extract/driverentry_handler209_formula.json
```

Expected: `PASS steps=1171 validated=8 faulting=0 outputs=3`.

## Scope

Exact for the captured synthetic context/GPR/stack path only. Other instances of
`0x140A1F89E` can select other paths; this is one transition, not exhaustive
handler coverage or live-driver evidence. Continue backward through unresolved
handlers with captured stack validation, or obtain real delegated-entry state for
IOCTL work.
