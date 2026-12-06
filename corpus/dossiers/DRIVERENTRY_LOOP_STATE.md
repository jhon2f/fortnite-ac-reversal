# DriverEntry VMP Loop-State Proof

Driver SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

## Result

The repeated `0x140BFC0CD -> 0x1403C595C -> 0x140BFC0CD` transition is
a stable self-loop under the captured synthetic state. The handler has
2,075 native instructions and ends at `0x140BFE06C: jmp rax`.

Triton produced a next-target AST; Z3 evaluated that AST against the
first concrete loop context from `extract/vmplift_driver_entry_ctx.log`.
The recovered target is `0x1403c595c`, exactly matching the emulator.

| Context slot | Actual value | AST-only target with slot=0 | AST-only target with slot=1 |
|---:|---:|---:|---:|
| `r12+0x0` | `0x7FE88900BF9A23A9` | `0x8017770080A235B3` | `0x8017770080A235B4` |
| `r12+0xC0` | `0x0000000140003DC3` | `0x3C1B99` | `0x3C1B9A` |
| `r12+0xF0` | `0x6CB7A4986C93C000` | `0x1403C595C` | `0x1403C595C` |
| `r12+0x128` | `0x1111111111111111` | `0x1403C595C` | `0x1403C595C` |
| `r12+0x1A8` | `0xB499EAB3E21136CC` | `0x1403C595C` | `0x1403C595C` |
| `r12+0x1B0` | `0xFA2D175FA22EB841` | `0x140492618` | `0x140492618` |

## Interpretation and mutation boundary

- `[r12+0x1B0]` is a controlling input in the baseline AST. The earlier
  prediction that zero/one cleanly selects `0x140492618` is **retracted**:
  full-state Unicorn replay faults at `0x140BFC3A5` for those inputs.
  Triton does not enforce Unicorn's mapped-memory fault boundary here.
- `[r12+0xF0]` changes between traced iterations but does not affect the
  AST target. The junk-looking `[r12+0x128]` also does not affect it.
- `[r12+0x00]` is the rolling dispatch key. `[r12+0xC0]` is the
  dispatcher base. Its hardcoded value is correct: the VMENTER nested
  helper at `0x14038D171` computes `0x14038D0D7 - 0x389314 =
  0x140003DC3` and writes it to the context slot.
- The final pre-loop write to `+0x1B0` is at `0x141646A3D`, in the
  handler beginning at `0x141644A01`; the write value is the recorded
  `0xFA2D175FA22EB841`.

The older context-only AST above is retained as historical analysis. A newer
full-state lift covers both `control_after` and `next_target`: ten completed
Unicorn comparisons match exactly, while eight low/equal-threshold mutations
fault before dispatch and are not valid exits. See `DRIVERENTRY_LOOP_FORMULA.md`
and `DRIVERENTRY_STATE_REPLAY.md`. The valid DriverObject/RegistryPath A/B run
still reached the same loop, ruling out missing native argument pointers.

Reproduce: `python extract/analyze_driverentry_loop.py`.
