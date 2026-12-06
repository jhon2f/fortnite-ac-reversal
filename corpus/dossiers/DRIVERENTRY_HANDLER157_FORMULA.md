# DriverEntry handler at internal index 157 — exact lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x140FE5E77`  
**Final jump:** `0x140FE70D1`  
**Capture:** `extract/driverentry_handler157_stack_state.bin` plus `.stack.bin`

## Result

For `input0 = qword [initial_r12+0x00]`, the 1,092 instructions before the final
jump reduce to:

```text
slot_198 = 0xCF838C15A670938A
slot_1B0 = (input0 + 0xDD2471D491230CBD) >> 56
next     = input0 + 0xA3F579CDC16607D9  (mod 2^64)
```

The addition inside `slot_1B0` wraps modulo 2^64 before the logical top-byte
shift. Its raw Z3 expression zero-extends `Extract(63,56,input0+constant)`;
a QF_BV solver proved that form equivalent to the right shift above (`UNSAT` on
`expr != expected`).

Baseline:

```text
input0   = 0x5C0A86337ED583CC
slot_198 = 0xCF838C15A670938A
slot_1B0 = 0x39
next     = 0x1403B8BA5
```

The next trampoline leads to `0x140A1F89E`, whose later captured transition into
handler 230 is documented in `DRIVERENTRY_HANDLER209_FORMULA.md`.

## Validation

All three outputs pass 8/8 captured-stack Unicorn differentials with zero faults
or mismatches. Machine output: `extract/driverentry_handler157_formula.json`.

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_captured_handler.py `
  --entry 0x140FE5E77 --final-jmp 0x140FE70D1 `
  --state extract/driverentry_handler157_stack_state.bin `
  --input-offset 0 --output extract/driverentry_handler157_formula.json
```

Expected: `PASS steps=1092 validated=8 faulting=0 outputs=3`.

## Scope

Exact for this captured synthetic context/GPR/stack transition only. Earlier
instances of `0x140FE5E77` loop through `0x1403E3289`; this is the captured exit
toward the next handler, not exhaustive handler coverage or live-driver evidence.
