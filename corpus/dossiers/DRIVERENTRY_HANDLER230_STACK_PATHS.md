# DriverEntry handler 230 — stack-selected paths

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x141B3533F`  
**Final jump:** `0x141B36D6F`

## Why stack capture was required

The original saved state contains a 0x1C0-byte context and 16 GPRs, but replay
zero-initializes the synthetic stack. A new current capture at internal index 229
actually branches to `0x14043164D` in VMPLift, while context/GPR replay with a
zeroed stack incorrectly selects `0x14040FECD`.

Writing back the captured 2 MiB stack makes Unicorn match VMPLift exactly:

| Replay memory | Produced `+0x198` | Next target |
|---|---:|---:|
| Zeroed stack | `0xD7A2BD917B619159` | `0x14040FECD` |
| Captured stack | `0xA25E9ABDACB3E7BA` | `0x14043164D` |

The target `0x14043164D` is only `jmp 0x141B3533F`; it is a trampoline into the
same handler, not a separate semantic handler. Exported VIP-trace indices and
internal capture indices differ by one in this run.

## Two exact paths

For `input0 = qword [initial_r12+0x00]`, arithmetic is modulo 2^64:

| Path | Stack/state | `+0x198` result | Next target |
|---|---|---|---|
| Exit-to-producer path | Original saved context/GPR, zero-initialized replay stack | `input0 + 0x8B0035CBF584168C` | `input0 + 0xB35D783BBA638400` |
| Self-loop path | Current captured context/GPR plus captured stack | `0xA25E9ABDACB3E7BA` on the tested path | `input0 + 0xB35D783BBA659B80` |

The next-target constants differ by:

```text
0xB35D783BBA659B80 - 0xB35D783BBA638400 = 0x21780
```

Both paths execute 1,509 instructions before the final jump and both pass 8/8
independent full-state Unicorn differentials. The loop path has zero faulting
cases in that test set.

The self-loop result does not mean every current iteration must have identical
memory. It proves that stack/local memory can select the path even when the
rolling key is unchanged, so context/GPR-only formulas must not be applied to
new captures without their stack.

## Generic capture support

VMPLift now accepts:

```powershell
$env:VMP_CAPTURE_INDEX = "229"
$env:VMP_CAPTURE_PATH = "extract/driverentry_stack229_state.bin"
.\extract\tools\VMPLift\build\vmp-lift.exe devirt .\EasyAntiCheat_EOS.sys `
  --vmenter 0x14046E812 --max-handlers 500 --mode chain `
  --out-dir extract\vmplift_stack229
```

It writes context/GPR state and `<capture-path>.stack.bin`, containing the
synthetic stack based at `0x7FE00000`, size `0x200000`. New captures append EFLAGS
(state size 0x248), the full mapped image (`.image.bin`), and all known/dynamically
mapped auxiliary pages (`.extra.bin`, format `EACXTR1`). Setting
`VMP_CAPTURE_TRACE=1` also writes pre-instruction register rows to `.trace.txt`.
Invalid arguments and read/write failures are reported. The MinGW runtime directory
documented in `AI_STATE.md` must be on `PATH` when running `vmp-lift.exe`.

`HandlerReplayer.run` accepts optional stack, image, and extra-page mappings and
restores EFLAGS when present. Its default zero-stack/static-image behavior remains
for regression compatibility with original captures. Generic lifting supports the
actual final register through `--next-reg`; handler 127's `jmp rcx` case is documented
in `DRIVERENTRY_HANDLER127_FORMULA.md`.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_driverentry_handler230_loop.py
python extract/lift_driverentry_handler230.py
```

Expected results:

```text
loop: PASS steps=1509 validated=8 faulting=0 next=0x14043164D
exit: PASS steps=1509 differentials=8 next=0x14040FECD
```

Machine formulas: `extract/driverentry_handler230_loop_formula.json` and
`extract/driverentry_handler230_formula.json`.

## Path selector isolated

`extract/isolate_handler230_stack_selector.py` binary-search/replay isolated the
selector to address `0x7FFFFA32`. This is UTF-16 code-unit index 9 (`e`) in the
synthetic buffer `\\DosDevices\\EasyAntiCheat_EOS` at `0x7FFFFA20`; context qword
`+0x88` holds that buffer pointer.

Zeroing the other seven bytes in the containing qword has no effect. At the
selector, zero produces the producer path; every tested nonzero value (`1`, `a`,
`d`, original `e`, `f`, `x`, `0xFF`) produces the self-loop. This is a
zero/nonzero behavioral split, not an exact-`e` comparison.

`extract/trace_handler230_selector.py` independently proves the read:

```asm
0x141B354A8  movzx ebx, word ptr [rax + rcx]  ; reads 0x7FFFFA32, size 2
```

Captured-stack replay reaches `0x14043164D` and exactly one memory read covers
the selector. The observed split is consistent with zero-termination-dependent
string processing, but the higher-level intent remains unproven. Machine outputs:
`extract/driverentry_handler230_stack_selector.json` and
`extract/driverentry_handler230_selector_read.json`.

Reproduce both probes:

```powershell
python extract/isolate_handler230_stack_selector.py
python extract/trace_handler230_selector.py
```

## Selector semantics proven over the full uint16 domain

`extract/lift_handler230_selector.py` symbolizes the complete 16-bit code unit,
not just its low byte. The resulting expressions match ten Unicorn runs,
including `0x0000`, `0x0100`, and `0xFFFF`.

`extract/prove_handler230_selector.py` then asks a QF_BV solver for any
counterexample to the following forms:

```text
slot_198 = selector == 0 ? 0xD7A2BD917B619159
                         : 0xA25E9ABDACB3E7BA

next     = selector == 0 ? 0x14040FECD
                         : 0x14043164D
```

Both negated equivalences are **UNSAT**, proving these forms for all 65,536
selector values in the captured synthetic memory state. Proof output:
`extract/driverentry_handler230_selector_proof.json` (109.1s and 98.1s solver
runs). Ten Unicorn samples independently validate the underlying expressions.

Reproduce:

```powershell
python extract/lift_handler230_selector.py
python extract/prove_handler230_selector.py
```

The proof command takes approximately 3.5 minutes on this machine.

## Scope and next action

The selector's contribution is closed for the captured context/GPR/stack state.
This is not exhaustive coverage of other memory states or a live-driver claim.
Higher-level string-processing intent remains unproven, so no detection rule is
inferred. Move to another unresolved DriverEntry path with full stack capture or
recover real delegated-entry state for IOCTLs; further selector sweeps are not
needed.
