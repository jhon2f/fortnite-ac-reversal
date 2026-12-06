# adll natural-consumer export probe

**Pinned adll SHA-256:** `28B0756D2BE21386AE826511DEAFEC906976CF7E10DB6E34856AD3B863ECD6E7`  
**Host:** disposable Python process; no game process access, injection, or debugger.

## Result

`tools/probe_adll_natural_consumers.py` loads adll, supplies a valid 64 KiB input
buffer to `b`, and independently runs control, `a`, `e`, and sequential `a→e`
processes. All complete:

```text
b(valid_pointer) = 0x94D049BB133111EB
a(valid_pointer) = 0
e(valid_pointer) = 0
```

An initial no-argument `b()` probe failed with an access violation reading
`0x0000007F00000001`; it was not treated as valid export behavior. Supplying a
valid pointer fixed that input error. No test was changed to hide a crash.

## Memory-diff results

The probe hashes every readable committed region before/after the selected calls.
Runtime and allocator churn is substantial even in the control process, so changed
regions are not automatically causal.

| Mode | Changed/new regions | New regions | New bytes | New bytes containing MZ | New bytes containing `PE\0\0` |
|---|---:|---:|---:|---:|---:|
| control | 38 | 7 | 163,840 | 0 | 0 |
| a | 37 | 5 | 94,208 | 0 | 0 |
| e | 37 | 5 | 593,920 | 0 | 0 |
| a→e | 36 | 5 | 20,480 | 0 | 0 |

The table's MZ/PE columns are counts of new **regions** containing those byte
patterns, not counts of pattern occurrences. No mode produced a new region with
either pattern. The `e` run allocated more new bytes than control, but without a
causal write trace that difference is noise, not plaintext evidence.

Machine outputs are `extract/adll_natural_consumer_probe_{control,a,e,a_e}.json`.
Progress is written after each phase so a crash cannot be mistaken for a clean run.

## Argument field recovery

`extract/probe_adll_export_inputs.py` uses VMPLift's argument-memory read logging
to prove that both `a` and `e` read a 32-bit value at `arg0+0`:

```text
a: reader 0x1800538AE, offset 0x1000, size 4
e: reader 0x180054502, offset 0x1000, size 4
```

Controlled values produce:

| Export | 0 | 1 | 2 | 0x7FFFFFFF | 0xFFFFFFFF |
|---|---|---|---|---|---|
| `a` | return 0 | return 0 | UC_EXCEPTION | return 0 | return 0 |
| `e` | UC_EXCEPTION | UC_EXCEPTION | return 0 | return 0 | UC_EXCEPTION |

All cases have the same 19 VIP steps for `a` and 34 for `e`; the difference is
therefore data-dependent behavior, not an input-read misidentification.

The loop-level log reports the enclosing native handler at `0x18005394A`, but full
pre-instruction tracing places the actual exception at:

```asm
0x180006220  div r11    ; r11 = 0 in both terminal traces
```

The `a(2)` and `e(0)` traces have 161 rows and identical terminal RIP/denominator.
This is a zero-divisor exception, not a stack-boundary guess, detection,
invalid-input verdict, or product return code. It remains a synthetic VMPLift
execution result; no live exception is claimed. Verify with
`python extract/analyze_adll_exception_trace.py`; proof output is
`extract/adll_exception_trace_proof.json`.

A separate full-path lift from the preceding valid handler (`0x1822237DB`) covers
196 instructions to the divide. Treating R11 as the generic output register proves
`r11 = 0` on that path, with 8/8 Unicorn checks across rolling-key mutations. See
`extract/adll_a2_divisor_formula.json`. The terminal handler itself has already
destroyed the VM context and cannot be captured with the generic context reader;
that failed capture was not used.

The generic replayer/lifter now accepts `--binary`; adll's image hash is recorded
as `28B0756D2BE21386AE826511DEAFEC906976CF7E10DB6E34856AD3B863ECD6E7`, while the
driver remains the default for existing regressions. Reproduce the divisor lift:

```powershell
python extract/lift_captured_handler.py `
  --binary "EasyAntiCheat.packed (1).dll" `
  --entry 0x1822237DB --final-jmp 0x180006220 --next-reg r11 `
  --state extract/adll_a2_divisor_state.bin --input-offset 0 `
  --output extract/adll_a2_divisor_formula.json
```

Machine results and per-case logs: `extract/adll_export_input_matrix.json` and
`extract/vmplift_adll_input_*.log`. Reproduce with:

```powershell
python extract/probe_adll_export_inputs.py
```

This narrows the required argument contract but still does not identify a natural
primary-blob consumer.

## Boundary

This probe finds no positive natural-consumer or out-of-place plaintext evidence.
It does not disprove later consumption, non-PE plaintext, asynchronous work missed
by the immediate capture, or behavior requiring more specific argument objects.
The primary blob's purpose remains unresolved.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python tools/probe_adll_natural_consumers.py --mode control
python tools/probe_adll_natural_consumers.py --mode a
python tools/probe_adll_natural_consumers.py --mode e
python tools/probe_adll_natural_consumers.py --mode a_e
```

All four runs passed on 2026-12-05. The natural-consumer search should now use a
more specific input contract or targeted write trace, not another undifferentiated
whole-process churn measurement.
