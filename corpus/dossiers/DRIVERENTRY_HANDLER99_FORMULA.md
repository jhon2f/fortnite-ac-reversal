# DriverEntry handlers 99–100 — exact transition

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler 99:** `0x1404D5D66`  
**Final instruction:** `0x1404D6DEA: jmp rcx`  
**Capture:** `extract/driverentry_handler99_full_state.bin` plus stack, image, and extra-page companions

## Handler 99 result

For `input0 = qword [initial_r12+0x00]`, the 945 instructions before the final
jump reduce to these modulo-2^64 operations:

```text
slot_198 = input0 + 0xB7F5059EC9091BE5
slot_1B0 = 0
next/RCX = input0 + 0x058AE7034E7EB4D1
```

Baseline:

```text
input0   = 0xFA7518FDF1C6DEEA
slot_198 = 0xB26A1E9CBACFFACF
slot_1B0 = 0
next/RCX = 0x1404593BB
```

The RCX result exactly matches the logged VMPLift successor.

## Handler 100 classification

`0x1404593BB` is only:

```asm
jmp 0x1421E060E
```

It needs no semantic lifter. Its target is the previously recovered handler 101.
No separate state transition is claimed for this trampoline.

## Validation

Handler 99's three outputs pass 8/8 complete-capture Unicorn differentials with
zero faults or mismatches. Machine output:
`extract/driverentry_handler99_formula.json`.

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_captured_handler.py `
  --entry 0x1404D5D66 --final-jmp 0x1404D6DEA --next-reg rcx `
  --state extract/driverentry_handler99_full_state.bin `
  --input-offset 0 --expected-next 0x1404593BB `
  --output extract/driverentry_handler99_formula.json
```

Expected: `PASS steps=945 validated=8 faulting=0 outputs=3`.

## Scope

Exact for this captured synthetic transition only. No other handler-99 instances
or live-driver states are claimed. Continue backward through unresolved semantic
handlers with verified final registers, skipping proven unconditional trampolines.
