# FLTMGR layout proof and live-register boundary

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Exact inputs

- Captured-build FLTMGR PDB: `<private-evidence-root>/<private-analysis>/memflow-process-dump/symbols/fltMgr-0D6729746A2247003272842381B0B618-1.pdb`
- PDB SHA-256: `b2258c4d743d5aff6007ebd659dbd919b1523d8af0bb34d3a4bd12ea749c1047`
- CodeView identity: `fltMgr.pdb`, GUID `0D6729746A2247003272842381B0B618`, age `1`
- Exact EAC raw PE SHA-256: `020d5da6b881408ced33be09b92dc45e12e641b8b3c91f3a327429e5027fef74`
- EAC PE binding: AMD64, timestamp `0x6a9054fa`, entry RVA `0x2594f8`, image size `0x2ae7000`, nine sections, security directory `0x2a93c00`/`0x5298`

## Captured-build type layouts

The following were read directly from the exact FLTMGR PDB with `llvm-pdbutil dump --types --type-index=<index> --dependents`.

| Type index | Type | Size | Fields used by the collector |
| --- | --- | ---: | --- |
| `0x17a2` | `_FLT_INSTANCE` | `0x3c0` | `Filter +0x48`, `FilterLink +0x78` |
| `0x18e0` | `_FLT_CALLBACK_DATA` | `0x58` | `Thread +0x08`, `Iopb +0x10`, `IoStatus +0x18`, `RequestorMode +0x50` |
| `0x1abe` | `_FLT_IO_PARAMETER_BLOCK` | `0x48` | `MajorFunction +0x04`, `TargetFileObject +0x08`, `TargetInstance +0x10`, `Parameters +0x18` |

This rules out an FLTMGR-layout mismatch as the reason the final six registered/body-compatible candidates failed EAC `TargetInstance` validation.

## Exact EAC register data flow at the recurring anchor

Disassembly of the exact PE at native body RVA `0x215cdd` establishes this sequence:

```text
0x215cdd  push r15
...
0x215ce6  push rdi
...
0x215d28  test r8,r8
0x215d31  mov  rdi,r8
0x215d34  mov  rax,[r8+0x10]
...
0x215d5b  cmp  byte ptr [rdi+0x50],0
0x215d65  mov  r15,[rdi+0x08]
...
0x215f00  call r8
0x215f03  test rax,rax
```

The three dereferences line up exactly with the captured-build `_FLT_CALLBACK_DATA` layout. Therefore the wrapper-transformed incoming `R8`, copied to nonvolatile `RDI`, is CallbackData in this native body. At RVA `0x215f03`, which dominated the final live anchors, CallbackData remains in `RDI`; the instruction is the return point after an indirect internal context-selection call, not a memory load of CallbackData.

The prologue saves the caller's incoming `RDI` before assigning CallbackData to `RDI`. It does not create a guaranteed outer-frame stack slot containing the new CallbackData value before `0x215f03`. A callee may temporarily preserve nonvolatile `RDI` in its own frame while the call is active, but a sampled return-address-bearing or saved KTHREAD stack is not sufficient on its own to prove that a nearby canonical qword is that live register value.

## Memflow-only register boundary

The collector is built against memflow `0.2.4`. Its `ConnectorCpuState` supplies `cpu_state`/`into_cpu_state`, but the `CpuState` trait implements only `pause` and `resume`. The source lists `read_register(s)` as TODO. Source file identity:

```text
<private-home>/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/memflow-0.2.4/src/connector/cpu_state.rs
SHA-256 0a5b2ceed76f506c30130020a12b26879f7ca74cda4cca3cee7d01da1b02633a
```

Consequently, the passive memflow-only collector cannot read live vCPU `RDI`. It instead observes paired-stable KPRCB `CurrentThread` values and bounded KTHREAD stack memory. For a currently executing thread, `KTHREAD.KernelStack` can describe scheduler-saved state rather than the instantaneous live vCPU stack/register state.

## Classification of the final near-hits

Observed exactly:

- Six paired-stable `_FLT_CALLBACK_DATA`/IOPB shapes were registered-major and body-compatible `IRP_MJ_CREATE` candidates one qword from the recurring `0x215f03` anchor.
- All six failed the bound exact EAC instance set.
- All six triggered an immediate exact EAC instance-list rewalk.
- All six were absent from that refreshed exact list.
- All six also failed the independent `_FLT_INSTANCE.Filter == exact EAC filter` relational check.

Therefore none is accepted as EAC CallbackData. Shared, nested, reused, or stale FLT state and an accidental structural match remain possible explanations; the capture does not distinguish among them. The exact conclusion is the failed EAC instance relationship, not a claim about which alternative produced the bytes.

## Explicit unobserved boundary

The following remain unobserved by this collector:

- Callback lifetimes entirely between samples.
- Instantaneous vCPU `RDI` and other live register values.
- Stack state outside the current-thread set, selected windows, anchor radius, or caps.
- Data that changed during any sequential read stage and was rejected by paired stability.
- A callback whose EAC execution existed but whose CallbackData pointer was never resident in a selected stack slot.

Zero validated rows is exact for the sampled, paired-stable, exact-instance-gated evidence. It is not evidence that EAC received zero minifilter callbacks during the run.
