# EAC native resolver census

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Result

The native `.text` census contains exactly **10** direct calls to the encoded-pointer primitive at RVA `0x16a9a0`. Eight have invariant RCX/RDX/R8 inputs and two load RCX from caller-frame state. In the primary captured resolver state, the eight invariant sites collapse to **5** exact NT export addresses.

This extends the earlier four protected-prefix mappings; it does not replace them. No sample instruction was executed and no guest instrumentation was used.

## Exact primary-state native mappings

| Target | Native resolver call RVAs | Runtime execution seen? |
|---|---:|---|
| `ntoskrnl.exe!IoGetCurrentProcess`, `ntoskrnl.exe!PsGetCurrentProcess` | `0x1e9ddb` | no; exact loaded-state arithmetic only |
| `ntoskrnl.exe!ExGetPreviousMode`, `ntoskrnl.exe!PsGetCurrentThreadPreviousMode` | `0x1e9da4` | no; exact loaded-state arithmetic only |
| `ntoskrnl.exe!__C_specific_handler` | `0xb8c71` | no; exact loaded-state arithmetic only |
| `ntoskrnl.exe!_vsnwprintf` | `0xa5fd1`, `0xa9294`, `0xfa27e`, `0x15b96e` | no; exact loaded-state arithmetic only |
| `ntoskrnl.exe!_vsnprintf` | `0xe9d9d` | no; exact loaded-state arithmetic only |

The four repeated wide-format sites resolve to `_vsnwprintf`; the other invariant sites resolve to `__C_specific_handler`, `_vsnprintf`, the `ExGetPreviousMode`/`PsGetCurrentThreadPreviousMode` alias address, and the `IoGetCurrentProcess`/`PsGetCurrentProcess` alias address.

## Context-keyed calls

- `0xd4728` in PDATA function `0xd46f6..0xd475f` loads the resolver key from `qword ptr [rbp + 0x60]` and invokes the decoded target with `call rax` at `0xd474b`. The key value and callee identity remain exact capture blockers.
- `0x11f971` in PDATA function `0x11f93b..0x11f9b1` loads the resolver key from `qword ptr [rbp + 0x108]` and invokes the decoded target with `call rax` at `0x11f998`. The key value and callee identity remain exact capture blockers.

## Cross-load result

The two loaded images have the same exact EAC PE tuple, and the two NT images have the same PE and CodeView identity. All ten call instructions, their argument-source RVAs, and their multiply/XOR transforms are fixed. All 20 logical resident RDX/R8 operand values rotate across the loads (14 unique source RVAs), as does the modulus state. Recomputing each pipeline with the state captured from its own load produces the same normalized NT module RVA and exact export identity for all eight invariant sites. This establishes exact two-load decoded equality, but it remains loaded-state arithmetic rather than call-execution evidence; a lifecycle sampler is still needed to bind state epochs to actual use.
The fixed-code claim is byte-backed: the complete PDATA ranges for RVA `0x16a9a0` and both modular-arithmetic helpers, plus every recovered RCX/RDX/R8 setup and post-transform instruction through the indirect dispatch, are equal across both loaded images. Their range hashes and instruction bytes are retained in `native-resolver-ledger.json`.

## Resident pointer census

There are **1627** aligned pointers in non-executable EAC sections whose `(module, module RVA)` projection is exactly equal across both loads. Their module counts are:

- `EasyAntiCheat_EOS.sys`: 1541
- `FLTMGR.SYS`: 1
- `mouclass.sys`: 1
- `ntoskrnl.exe`: 84

These rows are stored in `cross-load-resident-pointers.jsonl`. Presence is not treated as a call, dereference, or behavior claim.

## Evidence boundaries

- A primary loaded-state target that equals an export is an exact arithmetic mapping for that captured state, not proof that the call site executed during capture.
- Across two independent loads, all 20 logical resident RDX/R8 operands rotate while their 14 source RVAs remain fixed; using each load's own captured state reproduces the same normalized NT export identity for all eight invariant sites.
- Cross-load decoded equality establishes deterministic loaded-state arithmetic for two observed boots, not proof that any native call site executed during either capture.
- The two frame-keyed sites cannot be named until their runtime RCX keys are captured or derived from all callers.
- Aligned resident pointers establish exact stored values only; they do not establish dereference, execution, or purpose.
- The protected ledger covers recovered entry, dispatch, and notify prefixes only; it is not every protected resolver invocation in the 42 MiB virtualized section.

## Reproduce

Run `python3 build_native_resolver_census.py` with the two captured EAC images, their module ledgers, both NT images, and the phase-1/phase-2 evidence paths shown by `--help`. Then run `python3 -m unittest -v test_build_native_resolver_census.py`.
