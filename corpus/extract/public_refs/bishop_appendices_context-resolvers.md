# EAC context-keyed native resolver sites

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Result

Both sites are completely recovered through the indirect call instruction, including exact instruction boundaries, PDATA extents, unwind programs, frame-relative sources, rotating resident operands, resolver-key semantics, and post transforms. Neither decoded callee can be named from the retained evidence because the runtime frame keys were never captured.

The strongest provenance supported by bytes is **termination-funclet-shaped**, not an active callback claim. RVA `0xd46f6` appears as `HandlerAddress` in three zero-`JumpTarget` scope-record-shaped rows; RVA `0x11f93b` appears in three more. Those rows are orphan protector metadata: no static PDATA entry covers their protected ranges, no target parent unwind record points at them, and their first row is not preceded by the required scope count. A valid in-image control at xdata RVA `0x2aba258` has the complete `UNW_FLAG_EHANDLER -> EAC 0xb8c3b -> Count -> SCOPE_TABLE` chain, and `0xb8c3b` resolves exactly through the native resolver to `ntoskrnl.exe!__C_specific_handler`.

## Exact site equations

| Site | Resolver key RCX | Resolver RDX | Resolver R8 | Decoded-call RCX | Target equation |
|---|---|---|---|---|---|
| `0xd4728` | `[entry_RDX+0xe0]` | `[EAC+0x34d8b8]` | `[EAC+0x34d8b0]` | `[entry_RDX+0xc8]` | `(resolver_return * 0x5c7b8940f788d7cd) XOR 0x84184fd3e7dd24fd` |
| `0x11f971` | `[entry_RDX+0x188]` | `[EAC+0x30d848]` | `[EAC+0x30d840]` | `[entry_RDX+0x180]` | `(resolver_return * 0x82cf57bd0a96400d) XOR 0x341f3feb620ac73c` |

All multiplication is modulo `2^64`. At each target call, RCX is the only argument explicitly authored after the resolver returns. RDX/R8/R9 are volatile resolver residues, and no stack arguments are authored.

## Frame and unwind proof

Both entries home RDX at `[entry_RSP+0x10]`, save the same eight nonvolatile GPRs, and set `RBP=entry_RDX+0x80`. The first allocates `0x48` bytes (`RSP` delta `0x88` including pushes). The second allocates `0x68` bytes (`RSP` delta `0xa8`) and saves XMM6 at post-prolog `[RSP+0x50]`. Their PDATA entries have `UNW_FLAG_NHANDLER`; neither handler has its own language-specific callback metadata.

The missing parent unwind record matters: it is the only authority that maps the unwinder's `EstablisherFrame` (entry RDX) to protected-parent locals. Without it, nearby same-offset stores cannot be promoted to proven frame provenance.

## Caller/callback provenance

There is no direct call/jump to either handler in the Phase-1 CFG, no bytewise direct transfer candidate in `.text`, and no absolute handler VA stored in either loaded image. The only RVA references outside PDATA are the six orphan scope rows. Canonical Phase-3 callback ledgers contain no target linkage, and all saved thread-stack ledgers have zero attributions in the handlers or protected scope ranges.

The protected bodies do have exact jump-island predecessors: `0x37edbc -> 0xd40ab` and `0x3877f1 -> 0x11f336`. These are protected-dispatch entry links, not handler-call edges.

## Rejected producer hypothesis

The second protected body writes `R9` to `[R12+0x108]` and `RAX` to `[R12+0x100]`. Those addresses equal the handler's key/argument fields only if `R12 == entry_RDX+0x80`. No active parent unwind record establishes that equality. Moreover, R9 is an eight-byte `00/ff` comparison mask; enumerating all 256 masks selects zero canonical modulus addresses in each of the two exact loaded resolver states. The offset resemblance is therefore not valid provenance.

## Physical and lifecycle cross-check

Two full linked-state raw captures and one after-stop raw capture were searched. Every scope-pattern hit is an exact copy of the original metadata page, none has the required immediately preceding scope count, and there are zero candidate dynamic `RUNTIME_FUNCTION` pairs or handler/resolver-return absolute addresses. This excludes a retained standard registration or active/stale target stack in those captures; it does not prove the thunks never execute.

## Exact closure requirement

An exact target name requires one passive, host-side memflow sample that captures handler-entry RDX (or an equivalent contemporaneous trap/vCPU context), the two frame qwords, the resident resolver operands, selected modulus, and module ledger in the same resolver epoch. If the connector cannot expose vCPU registers and no trap frame exists during the transient call, passive memory alone cannot reconstruct RDX after return.

No sample instruction was executed, no guest instrumentation was installed, and no bypass/client artifact is included.
