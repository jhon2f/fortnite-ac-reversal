# EAC DEVICE_CONTROL inner-handler semantics

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Scope and evidence boundary

This package evaluates the fourteen delegated handler entries and preserves the fifteenth inline path for the exact loaded image `cfc623de01a9c436c239c56a016d936a9070cdd2432596c06f75a3d88ae68081`. Captured bytes are decoded and interpreted offline. No driver instruction is executed natively, no device is opened, and no request or payload generator is produced. Results are exact only within the declared seeded-memory and differential probe domains.

The Phase-2 candidate set remains a set of fifteen distinct `METHOD_NEITHER` dispatcher classes, not a claim that all fifteen are accepted live controls. This package advances the inner ABI, exact field-touch sites, adjacent length/pointer transitions, call targets, returns, and writes without weakening that boundary.

## Handler ABI and seeded-path field surface

| Candidate | Entry RVA | stack-location register | exact modeled accesses |
|---|---:|---:|---|
| `0x0022e007` | `0xc79c0` | r9 | stack_location 0x10/4B x1, stack_location 0x20/8B x1 |
| `0x0022e00f` | `0xca4a3` | r8 | stack_location 0x10/4B x1, stack_location 0x20/8B x2, synthetic_irp 0x70/8B x1 |
| `0x0022e017` | `0xcaec2` | rdx | stack_location 0x10/4B x1, stack_location 0x20/8B x1 |
| `0x0022e01b` | `0xcb391` | rdx | stack_location 0x10/4B x1, stack_location 0x20/8B x1 |
| `0x0022e01f` | `0xcb637` | r9 | stack_location 0x8/4B x1, stack_location 0x10/4B x1, stack_location 0x20/8B x1, synthetic_irp 0x70/8B x1 |
| `0x0022e023` | `0xcc32f` | r9 | stack_location 0x10/4B x1, stack_location 0x20/8B x1 |
| `0x0022e043` | inline | - | top-level `+0x10/+0x20` evidence retained from Phase 2 |
| `0x0022e047` | `0xcc729` | r8 | none in seeded path |
| `0x0022e04b` | `0x576e6` | r9 | none in seeded path |
| `0x0022e04f` | `0xcd26c` | - | none in seeded path |
| `0x0022e053` | `0xcd4fa` | rcx | stack_location 0x10/4B x1, stack_location 0x20/8B x1 |
| `0x0022e05b` | `0xcd89e` | r9 | stack_location 0x10/4B x1, stack_location 0x20/8B x1 |
| `0x0022e063` | `0xcdd2e` | r8 | none in seeded path |
| `0x0022e067` | `0xce12d` | rcx | none in seeded path |
| `0x0022e06b` | `0xce405` | rcx | none in seeded path |

The top-level call records prove that the stack-location sentinel rotates across `RCX`, `RDX`, `R8`, and `R9` by handler. `0x22e04f` delegates to `0xcd26c` without carrying that sentinel in the four register arguments; the missing location is not guessed. Exact instruction RVAs and bytes for every modeled region access are in `analysis.json`.

The same top-level record also preserves the deterministic synthetic IRP pointer in seven delegated ABIs: `0x22e00f`/`0x22e01f` in `RCX`, `0x22e023`/`0x22e04b` in `RDX`, `0x22e053`/`0x22e06b` in `R8`, and `0x22e063` in `R9`.

## Newly closed bounded predicates

- `0x22e007` / `0xc79c0` reads `Type3InputBuffer` at stack-location `+0x20` and `InputBufferLength` at `+0x10`, with the stack location in `R9`.
- A null Type3 pointer takes a distinct early control-flow class. For every tested non-null pointer class, the adjacent probes `0x237` and `0x238` take different classes; the same transition was found by adaptive bisection and frozen here as `[567, 568]`. This states the exact tested boundary, not acceptance or a symbolic proof over all 32-bit lengths.
- The inline `0x22e043` path retains the earlier complete contiguous `0..32` length observation: values `0..8` and `9..32` occupy two exact classes.
- `0x22e01f` / `0xcb637` additionally reads output length at stack-location `+0x08` and a caller-context qword at `+0x70` in the distinct-argument model.
- The exact pointer identity proves that caller-context is the modeled IRP for `0x22e01f`; x64 ABI assignment identifies `IRP+0x70` as `UserBuffer`. The handler forwards `(InputBufferLength, Type3InputBuffer)` and `(OutputBufferLength, UserBuffer)` to the same state-derived callee and returns the zero-extended input length for every listed 32-bit probe.
- Complete contiguous `0..32` probes show a `0x22e00f` split at `15/16`, a single selected `0x22e01b` length of `12`, and a single selected `0x22e05b` length of `28`. These are handler-path predicates, not accepted packet-size claims.
- In the seeded `0x22e067` / `0xce12d` path, the second argument receives an exact four-byte zero write at offset `0`. Its higher-level field name is unknown because no accepted live packet was retained.

## Call and pointee boundary

The ledgers preserve every reached target identity and vary unmodeled call returns while holding context-return infrastructure fixed. Several paths reach internal RVAs `0x655fe`, `0xdff43`, `0xe0314`, and `0x3626c3`; other state-derived targets remain unresolved. None of the seeded baseline paths dereferenced the separate Type3 pointee region. That is a bounded negative for these modeled states only: it does not prove an accepted live request never dereferences a user pointer.

## Remaining blockers

Live acceptance, caller/handle authentication, complete packet layouts, accepted-state predicates, statuses at the IRP completion boundary, and the semantic ownership of state-derived callees remain unknown without retained real request state. The machine ledger records the first exact boundary rather than filling it with product-purpose inference.
