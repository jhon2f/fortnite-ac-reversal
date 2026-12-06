# DriverEntry handler at internal index 101 — exact lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x1421E060E`  
**Final instruction:** `0x1421E188B: jmp rax`  
**Capture:** `extract/driverentry_handler101_full_state.bin` plus stack, image, and extra-page companions

## Result

For `input0 = qword [initial_r12+0x00]`, the 1,108 instructions before the final
jump reduce to these modulo-2^64 operations:

```text
slot_198 = input0 + 0x75FFE94D104B48E8
slot_1B0 = 0
next     = input0 + 0x52CA7FE735F3979D
```

Baseline:

```text
input0   = 0xAD35801A0A46AA19
slot_198 = 0x233569671A91F301
slot_1B0 = 0
next     = 0x1403A41B6
```

The baseline next exactly matches the logged VMPLift successor. That trampoline
leads to handler `0x140725A60`, documented in `DRIVERENTRY_HANDLER127_FORMULA.md`.

## Validation

All three outputs pass 8/8 captured-state Unicorn differentials with zero faults
or mismatches. The capture includes 49 auxiliary pages and EFLAGS. Machine output:
`extract/driverentry_handler101_formula.json`.

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_captured_handler.py `
  --entry 0x1421E060E --final-jmp 0x1421E188B --next-reg rax `
  --state extract/driverentry_handler101_full_state.bin `
  --input-offset 0 --expected-next 0x1403A41B6 `
  --output extract/driverentry_handler101_formula.json
```

Expected: `PASS steps=1108 validated=8 faulting=0 outputs=3`.

## Scope

Exact for this captured synthetic transition only. No other instances or live
DriverEntry states are claimed. Continue backward through unresolved handlers with
complete captures and verified final registers, or obtain real delegated-entry
state for IOCTL semantics.
