# DriverEntry captured-transition coverage

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

Internal indices below belong to the current synthetic VMPLift run; they are not
stable handler IDs. Every formula is scoped to its captured memory state, not all
instances or live DriverEntry.

## Semantic transitions recovered

| Internal index | Handler | Final target register | Result | Evidence |
|---:|---|---|---|---|
| 97 | `0x1401145A2` | RAX | Ten-instruction native dispatcher; rolling key, `+0x198`, next | `DRIVERENTRY_HANDLER97_FORMULA.md` |
| 99 | `0x1404D5D66` | RCX | Affine `+0x198`, zero `+0x1B0`, affine next | `DRIVERENTRY_HANDLER99_FORMULA.md` |
| 101 | `0x1421E060E` | RAX | Affine `+0x198`, zero `+0x1B0`, affine next | `DRIVERENTRY_HANDLER101_FORMULA.md` |
| 127 | `0x140725A60` | RCX | Constant `+0x198`, top-byte `+0x1B0`, affine next | `DRIVERENTRY_HANDLER127_FORMULA.md` |
| 157 | `0x140FE5E77` | RAX | Constant `+0x198`, top-byte `+0x1B0`, affine next | `DRIVERENTRY_HANDLER157_FORMULA.md` |
| 209 | `0x140A1F89E` | RAX | Constant `+0x198`, affine `+0x1B0` and next | `DRIVERENTRY_HANDLER209_FORMULA.md` |
| 229 | `0x141B3533F` | RAX | Two stack-selected affine paths; selector proven over uint16 | `DRIVERENTRY_HANDLER230_STACK_PATHS.md` |
| 271 | `0x141644A01` | RAX | Current stack-captured producer; three exact outputs | `DRIVERENTRY_PRODUCER_STACK_FORMULA.md` |
| 273 | `0x140BFC0CD` | RAX | Current stack-captured outer-loop expressions | `DRIVERENTRY_LOOP_STACK_FORMULA.md` |

The generic replayer/lifter is `extract/lift_captured_handler.py`. Captures can
include context, 16 GPRs, EFLAGS, full stack, mapped driver image, auxiliary pages,
and pre-instruction traces. `--next-reg` and `--expected-next` are mandatory
correctness controls for new targets.

## Pure trampolines excluded

- Internal 98: `0x140392047: jmp 0x1404D5D66`.
- Internal 100: `0x1404593BB: jmp 0x1421E060E`.
- `0x14043164D: jmp 0x141B3533F`.

These have no separate semantic operation and need no capture.

## Nested-VM boundary reached

The backward walk has reached the already-documented nested-VM segment. In
particular, internal 96 at `0x14043AFC9` is the nested epilogue:

```asm
mov rsp, r12
call 0x14038D3D8
lea rsp, [rsp+0x1C0]
ret
```

It is not a standalone `jmp`-dispatch handler. Indices 93–96 correspond to the
known nested tail `0x14038EFB6 -> 0x14048FA79 -> 0x142971FB4 -> 0x14043AFC9`.
All three nested calls already have matched returns, native RAX=0, side effects,
and resumed outer chains in `DRIVERENTRY_NESTED_VM.md`.

Do not duplicate this segment with the generic final-jump lifter. The backward
transition walk is closed at this bridge, not complete for DriverEntry.

## Next useful work

Select a different unresolved non-nested detection path, or recover real
same-epoch delegated-entry state for IOCTL semantics. Repeating closed selector
sweeps, identical `+0x1B0` mutations, trampolines, or the nested epilogue is not
useful coverage.
