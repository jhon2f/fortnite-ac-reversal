# EAC live native-resolver validation

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Result

The completed memflow capture contains **204650** contiguous samples over **420.000630 seconds**. All **165890** stable loaded-state samples resolved all eight invariant pipelines to their exact build-matched NT export RVAs. There were **815** recorded errors and **3** resolver-state epochs.

The arithmetic was recomputed independently from the raw epoch operands and modulus. All eight results imply one common, non-persisted live NT base, and every normalized RVA and alias agrees with the current canonical census.
Across every resolver-state epoch and binding generation with a stable state, the eight normalized NT target RVAs, exact export aliases, and indirect dispatch forms are byte-for-byte equal.

## Integrity closure

Every payload file is covered by the self-excluding manifest; `SHA256SUMS` is the exact ordered projection of those entries plus the manifest digest; `run.complete.json` commits the manifest and summary digests; `run.incomplete.json` is absent; no extra payload files, symlinks, or group/world permissions exist.

This is mutation-detection closure, not an external signature or trusted timestamp.

## Binding lifecycle

The event/sample state machine closed exactly across **6** binding transitions, **1** fail-closed invalidations, **4** binding generations, and **3** resolver-state epochs.

Driver absence observed: **YES**. Unload/reload observed: **YES**. Refresh failure observed: **YES**.

## Address privacy audit

The measurement streams contain **0** textual absolute guest-VA literals, so the normalized measurement-stream property passes.

The complete sealed package also contains no textual canonical x64 guest-VA literals, so its package-level no-VA claim passes.

## Timing

- Observed first-to-last sample span: `419993385 us`
- Inter-sample gap p50/p95/p99/max: `2052` / `2343` / `2483` / `14552 us`
- Sample work p50/p95/p99/max: `12` / `303` / `441` / `12512 us`

## Evidence boundaries

- Paired equality bounds torn reads but cannot exclude an ABA state change wholly between the two snapshots.
- Exact decoded targets are passive loaded-state arithmetic; no call-site execution is asserted.
- The two caller-frame-keyed sites remain unresolved because their runtime RCX keys were not captured.
- The 3 observed resolver-state epoch(s) characterize only the captured lifecycle and do not establish behavior for unobserved future loads or game states.
- Manifest closure is self-consistency and mutation detection, not third-party attestation.

## Validation status

Integrity and semantic checks: **PASS**. Package privacy claim: **PASS**. Overall: **pass**.
