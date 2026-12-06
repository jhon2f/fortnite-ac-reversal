# EAC VMP Lift Results — Full Path Completion

**Date:** 2026-12-05
**Tool:** VMPLift + Unicorn, with EAC-specific fixes in `extract/tools/VMPLift/`.

## Completed paths

| Target | VMENTER | Seed | Steps | Result |
|---|---|---|---:|---|
| IOCTL dispatcher | `0x140433822` | `0x8686BA577AE3B6A8` | 27 | Reaches top-level `ret` |
| Minifilter PreOperation (CREATE/SET_INFO) | `0x1403F55B7` | `0x374ACC68CABBC9C5` | 21 | Reaches top-level `ret` |
| Custom `0xFF` minifilter body | `0x14038D940` | `0xC16B54338D570354` | 18 | Reaches top-level `ret` |

## Evidence files

- `extract/vmplift_ioctl_dispatcher/vip_trace.txt`
- `extract/vmplift_flt_dispatcher/vip_trace.txt`
- `extract/vmplift_flt_0xff/vip_trace.txt`
- `VMP_HANDLER_SEMANTICS.md` — per-instruction summaries for the IOCTL path.
- `VMP_FLT_HANDLER_SEMANTICS.md` — per-instruction summaries for the minifilter path.
- `VMP_0FF_HANDLER_SEMANTICS.md` — per-instruction summaries for the custom `0xFF` path.

## What this establishes

- The current EAC VMENTER format is fully emulatable with VMPLift after the fixes.
- Computed dispatch resolves correctly with a realistic r12 frame.
- The custom `0xFF` body terminates normally, consistent with the decoy/no-op classification in `DRIVER_FLT_0xFF_MAJOR_DEVIRT.md`.

## What is still missing

- The traces are **control-flow paths**, not full C-level devirtualization.
- **Semantic devirt now works**:
  - IOCTL dispatcher: **26/26 operations classified, 0 unknown** (`extract/vmplift_ioctl_devirt/devirt.vasm`).
  - FLT PreOperation: **20/20 operations classified, 0 unknown** (`extract/vmplift_flt_devirt/devirt.vasm`).
  - Custom `0xFF`: **17/17 operations classified, 0 unknown** (`extract/vmplift_0ff_devirt/devirt.vasm`).
- Recovering the exact detection logic still requires input-dependent VM state.
- **DriverEntry initialization is not complete.** The semantic engine classifies 4,096/4,096 operations but the full run loops between `0x140BFC0CD` and `0x1403C595C` until the 10,000-step cap. `DRIVERENTRY_LOOP_STATE.md` proves that `r12+0x1B0` controls the loop and identifies its producer at `0x141646A3D`; valid DriverObject/RegistryPath pointers do not change the trap. The dispatcher-base value is confirmed correct, so no further base or argument-pointer guessing is needed.

## Toolchain fixes retained

- Empty section names accepted as VMP payload sections.
- r12 VM context mapping and seed/dispatcher-base initialization.
- Native-entry detection suppresses fabricated VMENTER seeding for native bodies;
  a known callback still returns 2 after the change. Runtime-global calls remain
  a live-state boundary for the outer name-policy body.
- Call-depth-aware `ret` handling, including persistent depth across nested-VM handlers.
- Four native bridge initializers execute directly; all three `0x1400CB753` nested-VMP calls return zero and resume the outer chain (`DRIVERENTRY_NESTED_VM.md`).
- Sentinel-only path termination; jumps into `.text` handlers are no longer misclassified as VM exits.

## IOCTL direct-handler runs quarantined

The separate `extract/vmplift_handler_*/` runs are not valid IOCTL devirtualization:
they start at protected continuation labels with fabricated VM state. Eleven of
14 source labels are mid-instruction relative to their PDATA parent, two have no
PDATA parent, and only `0x22E047` is a normal instruction start. The `0x22E017+1`
claim was wrong. See `IOCTL_ENTRY_ALIGNMENT_AUDIT.md` and the quarantine notice in
`IOCTL_HANDLER_PATHS.md`.

## Protected name-policy callbacks recovered

`NAME_POLICY_PROTECTED_CALLBACKS.md` reacquires the current 41-record table and
all four current delegate VMENTERs. With native helpers executed, 56/56 controlled
cases pass: common/db/txt return 1 iff the word at `arg0+2` has bit `0x8`; empty
returns 2 for every tested input. The incremented `arg3+0x10` dword does not affect
the result. This is concrete callback return evidence, not a skipped-helper guess.

## DriverEntry handler 230 and producer semantically lifted

`DRIVERENTRY_HANDLER230_FORMULA.md` reduces handler 230's 1,509 pre-dispatch
instructions to affine `+0x198` and next-target operations.
`DRIVERENTRY_PRODUCER_FORMULA.md` likewise reduces producer `0x141644A01`'s 1,965
pre-dispatch instructions to:

```text
+0x1B0 = input0 + 0x29622B1EBC25E053  (mod 2^64)
next   = input0 + 0x2F3513C05A33816E  (mod 2^64)
```

Both handlers match independent Unicorn replay on their baselines and seven
mutations. Eliminating the producer input proves
`+0x1B0 = next + 0xFA2D175E61F25EE5`, so this path cannot independently alter loop
control while retaining the same successor.

`DRIVERENTRY_LOOP_FORMULA.md` adds exact full-state `control_after` and next-target
bitvector expressions for loop handler `0x140BFC0CD`. Ten completed Unicorn
comparisons match; eight low/equal-threshold mutations fault before dispatch and
are not claimed as exits. The expression retains comparison/low-byte predicates,
so concise source-level loop logic and live-driver state remain unresolved.
DriverEntry is not complete.

`DRIVERENTRY_HANDLER230_STACK_PATHS.md` adds a second, stack-captured handler-230
path. Zeroed-stack replay selected the producer while VMPLift actually looped;
restoring the 2 MiB captured stack restores the real branch. The loop path is
`next = input0 + 0xB35D783BBA659B80`, versus the earlier exit path's
`input0 + 0xB35D783BBA638400`, a `0x21780` constant difference. Both paths pass
8/8 Unicorn differentials. Generic VMPLift capture now includes full stack bytes.

The selector is closed: context `+0x88` points to synthetic UTF-16
`\\DosDevices\\EasyAntiCheat_EOS`, and `0x141B354A8` reads code-unit index 9.
Full 16-bit symbolic formulas match ten Unicorn samples. QF_BV proofs show
`slot_198` and `next` each equal their zero/nonzero piecewise forms for all 65,536
selector values (UNSAT on negated equivalence). See the stack path dossier and
`extract/driverentry_handler230_selector_proof.json`.

`DRIVERENTRY_PRODUCER_STACK_FORMULA.md` adds the current full-stack producer path.
Captured-stack replay matches VMPLift and all three outputs pass 8/8 Unicorn
checks. `+0x1B0`/next retain their affine formulas; `+0x198` becomes the constant
`0xE683095232CE7390`, demonstrating another stack-selected output. Reproduce with
`python extract/lift_driverentry_producer_stack.py`.

`DRIVERENTRY_LOOP_STACK_FORMULA.md` completes the current full-stack outer-loop
capture at internal index 273. Captured-stack replay matches VMPLift; all three
outputs pass ten completed comparisons, with eight faults excluded. Control/next
raw SMT is byte-identical to the legacy lift, and `slot_198` now has an exact
expression. Reproduce with `python extract/lift_driverentry_loop_stack.py`.

`DRIVERENTRY_HANDLER209_FORMULA.md` lifts the previous transition into handler
230: 1,171 instructions become three exact operations, with 8/8 captured-stack
Unicorn checks. New reusable `extract/lift_captured_handler.py` derives replay
baselines dynamically and reproduced every current-producer raw expression during
regression. Handler 209's split high/low +0x1B0 expression is also solver-proven
to be ordinary 64-bit addition.

`DRIVERENTRY_HANDLER157_FORMULA.md` adds the preceding transition: 1,092
instructions reduce to constant `+0x198`, top-byte extraction into `+0x1B0`, and
affine next dispatch. All outputs pass 8/8 captured-stack checks; the top-byte
form is solver-proven equivalent to `(input0 + constant) >> 56`.

`DRIVERENTRY_HANDLER127_FORMULA.md` adds the previous transition with exact
constant/top-byte/affine outputs and 8/8 Unicorn checks. Its initial wrong-next
result was a generic-tool RAX assumption, not missing memory: complete trace rows
are identical and the final instruction is `jmp rcx`. Generic capture now includes
image, auxiliary pages, EFLAGS, and optional full register traces; generic lifting
has `--next-reg` and optional observed-successor enforcement. Handler 209/157 were
byte-checked to use `jmp rax` and remain valid.

`DRIVERENTRY_HANDLER101_FORMULA.md` adds the preceding non-looping transition:
1,108 instructions reduce to affine `+0x198`, zero `+0x1B0`, and affine next.
All three outputs pass 8/8 complete-capture Unicorn checks, with the observed
successor enforced. Reproduce through `extract/lift_captured_handler.py`.

`DRIVERENTRY_HANDLER99_FORMULA.md` adds the preceding transition: 945 instructions
become affine `+0x198`, zero `+0x1B0`, and affine RCX next. It passes 8/8 complete-
capture checks with observed-successor enforcement. Handler 100 is byte-proven as
an unconditional jump to handler 101 and needs no separate semantic lift.

`DRIVERENTRY_HANDLER97_FORMULA.md` resolves the preceding native ten-instruction
dispatcher, including its rolling-key store, +0x198 update, and affine next. It
passes 8/8 complete-capture Unicorn checks and has exact static instruction proof.
Handler 98 is only an unconditional jump to handler 99 and needs no semantic lift.

`DRIVERENTRY_TRANSITION_COVERAGE.md` indexes all recovered transitions,
trampolines, tooling controls, and scope. The backward walk has reached internal
96's nested epilogue `0x14043AFC9`, which is already covered by
`DRIVERENTRY_NESTED_VM.md`; do not re-lift it as a standalone dispatch handler.

`IOCTL_NATIVE_BRIDGES.md` resolves the valid top-level IOCTL native wrapper at
`0x14014FF6F` and its two native callees. The first callee is execution-proven as
`pow(base,3,modulus) & 0xFFFFFFFF` (31/31 cases). Six complete wrapper runs prove
its captured zero-input terminal state; applying that state does not change the
later non-image bridge target. Current baseline remains 27 VIP steps / 26
classified operations. The second target is now traced to stack `0x7FFFFB58`,
writer `0x140EA4008`, and controlling context `+0x1A8`; the packaged writer and
threshold probe passes 11/11. Arbitrary mutations are not live coverage.

## Next highest-value action

Recover real same-epoch delegated-entry/request state, or select a different
non-nested detection path. The backward DriverEntry walk into the nested bridge is
closed. Do not repeat closed selector/`+0x1B0` sweeps, trampolines, nested returns,
the first wrapper, or the second target's producer sweep. Quarantined direct-handler
IOCTL runs remain invalid.

`FLT_CONTROLLED_PREOP_BASELINE.md` records WDK-verified ABI/layout and controlled
CREATE/SET_INFORMATION inputs. The current fixtures now include Data.Thread.
Under the explicit default skipped-native-bridge policy, corrected NUL/WinPmem
runs return 0 and each passes 8/8 terminal differentials; this is not a native
allow verdict. Direct native execution with historical zero Thread returns 1;
with Thread supplied it reaches the shared modular-cube wrapper and then a
non-image second target. Separately, static native analysis now proves two
helper-result-gated `STATUS_ACCESS_DENIED` writes and a `FLT_PREOP_COMPLETE` path;
`probe_flt_native_deny.py` passes 30/30 checks. `probe_flt_name_policy_chain.py`
adds 29/29 checks proving the FLT helper is outer `0x1400AC77B`, callback 1 passes
its concrete keyed gate and yields outer result 1, and helper `0x1400AD108` is
resolved. This is the static callback→deny chain; live activation still requires
same-epoch/native FltMgr evidence.
