# DriverEntry handler at internal index 127 — exact lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x140725A60`  
**Final instruction:** `0x140726D7D: jmp rcx`  
**Capture:** `extract/driverentry_handler127_trace_state.bin` plus stack, image, and extra-page companions

## Result

For `input0 = qword [initial_r12+0x00]`, the 1,098 instructions before the final
jump reduce to:

```text
slot_198 = 0xC4DA8C6A5C02C387
slot_1B0 = (input0 + 0xBC9C8AF45BC57C9F) >> 56
next     = input0 + 0x836D92ED8C0B1E9F  (mod 2^64)
```

The addition inside `slot_1B0` wraps modulo 2^64 before the logical shift. A QF_BV
solver proved the zero-extended high-byte expression equivalent to that shift
(`expr != expected` is UNSAT).

Baseline:

```text
input0   = 0x7C926D13B43313EA
slot_198 = 0xC4DA8C6A5C02C387
slot_1B0 = 0x39
RCX/next = 0x1403E3289
```

All three outputs pass 8/8 captured-state Unicorn differentials, zero faults or
mismatches, and the baseline RCX exactly matches the logged VMPLift successor.
Machine output: `extract/driverentry_handler127_formula.json`.

## Root-cause correction

The initial generic run incorrectly sampled RAX and produced
`0x2087E6E17561BEB4`. This was **not** accepted as handler semantics. Full-stack,
full-image, auxiliary-page, and EFLAGS captures all retained that wrong RAX result,
which prompted a complete pre-instruction register trace.

`extract/diff_captured_trace.py` found all 1,098 shared VMPLift/replay rows exactly
identical. Static disassembly then proved the final instruction is `jmp rcx`.
There was no memory-path divergence. The generic lifter now supports
`--next-reg` and both its Unicorn and Triton paths use that register. Handler 209
and handler 157 were independently checked to end in `jmp rax`, so their existing
RAX formulas remain applicable.

The replay tracer omits the terminal row because the replayer's stop hook runs
before its logging hook; the shared-row comparison is unaffected.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_captured_handler.py `
  --entry 0x140725A60 --final-jmp 0x140726D7D --next-reg rcx `
  --state extract/driverentry_handler127_trace_state.bin `
  --input-offset 0 --expected-next 0x1403E3289 `
  --output extract/driverentry_handler127_formula.json
```

Expected: `PASS steps=1098 validated=8 faulting=0 outputs=3`.

## Scope

Exact for this captured synthetic transition only. Earlier handler instances loop
through `0x1403A41B6`; this capture exits toward handler `0x140FE5E77`. No other
instances or live-driver states are claimed.
