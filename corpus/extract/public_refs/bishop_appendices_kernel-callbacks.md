# EAC matched-kernel callback inventory

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Scope and executable identity

Two independently sealed, host-only, read-only memflow acquisitions enumerated the live callback registrations. In each acquisition, the collector committed every declared executable section immediately before and after enumeration using paired 64 KiB reads. Every pre/post executable commitment is complete and equal within its acquisition, and the aggregate and all three section hashes are equal across both acquisitions.

Executable aggregate SHA-256: `99802a5bf982dc329e6ff57685360f5743d06c29dcacea0812ac795d6963dad1`.

| Executable section | RVA | Virtual bytes | SHA-256 |
|---|---:|---:|---|
| `.text` | `0x1000` | `2458916` | `fab345a8f621e95647a41485c7abe7820a06636fba9e58af86c417a6503609f9` |
| `unnamed` | `0x35a000` | `31232` | `576fa921da82da4c84ef234daaf560b31a2f5877dd895a205cd2d1fbf9869a21` |
| `unnamed` | `0x362000` | `41369600` | `2cbc7606491bb9fbd08dff5b5d1a58b4eee9393f1640af41ae4670c38917abe4` |

This is executable-section identity, not a full loaded-image equality claim. Each acquisition had one unavailable or unstable pre-enumeration 64 KiB full-image chunk in mutable/non-executable image state; the post full-image read completed, with a different post hash between acquisitions. The collector therefore records the full-image bracket as unmatched and does not promote either post hash to a whole-image identity claim.

The live kernel PE/CodeView record exactly matched the `ntkrnlmp.pdb` GUID and age used for all kernel-symbol RVAs. Ps slot values and registration blocks, OB payloads, Cm payloads, and bugcheck records were all accepted only after immediate paired reads matched. Sequential paired reads are not an atomic guest snapshot.

## Exact EAC registrations reproduced across both acquisitions

| Family | Exact EAC fields |
|---|---|
| Process notify array | slot `9`, callback RVA `0x6787c`, context scalar `2` |
| Thread notify array | slot `2`, callback RVA `0x67f68`, null context |
| Image notify array | slot `1`, callback RVA `0x684c6`, null context |
| Process OB list | active, operations `3` (create and duplicate), altitude `327530`, pre RVA `0xea9b9`, post RVA `0xebd81` |
| Thread OB list | active, operations `3` (create and duplicate), altitude `327530`, pre RVA `0xea9b9`, post RVA `0xebd81` |
| Registry callback list | callback RVA `0x225088`, altitude `327530`, null context; current-build primary list entry at node `+0x00` |
| Bugcheck-reason list | callback RVA `0x58b45`, raw reason `1`, state `1`, empty component at EAC RVA `0x2f3fb2` |
| Bugcheck-reason list | callback RVA `0xa1120`, raw reason `2`, state `1`, empty component at EAC RVA `0x2f3fb2` |

After excluding only the captured bugcheck checksum DWORD, the complete EAC registration projection is byte-for-byte identical across the two acquisitions. The checksum DWORD changed on both bugcheck records:

| Callback RVA | Reason | Acquisition 1 | Acquisition 2 |
|---|---:|---:|---:|
| `0x58b45` | `1` | `1992346360` | `1990118136` |
| `0xa1120` | `2` | `1992642772` | `1990414548` |

Those DWORD values and changes are exact observations. Their formula and semantic meaning remain unknown; no causal interpretation is asserted. The raw reason values map to `KbCallbackReserved1` (`1`) and `KbCallbackSecondaryDumpData` (`2`). List membership does not prove either callback ran.

## Enumerated families in acquisition 1

| Family | Stable | Structural closure | Total observed | EAC observed |
|---|---:|---:|---:|---:|
| `Ps.ProcessNotifyRoutine` | `true` | `opaque` | `10` | `1` |
| `Ps.ThreadNotifyRoutine` | `true` | `opaque` | `3` | `1` |
| `Ps.LoadImageNotifyRoutine` | `true` | `opaque` | `2` | `1` |
| `Ob.PsProcessType.CallbackList` | `true` | `true` | `2` | `1` |
| `Ob.PsThreadType.CallbackList` | `true` | `true` | `2` | `1` |
| `Cm.CallbackListHead` | `true` | `true` | `4` | `1` |
| `Ke.BugCheckReasonCallbackListHead` | `true` | `true` | `166` | `2` |
| `Ke.BugCheckCallbackListHead` | `true` | `true` | `1` | `0` |
| `Ke.BugCheckAddRemovePagesCallbackListHead` | `true` | `true` | `2` | `0` |
| `Io.NotifyShutdownQueueHead` | `true` | `true` | `8` | `0` |
| `Io.NotifyLastChanceShutdownQueueHead` | `true` | `true` | `2` | `0` |
| `Iommu.InterfaceStateChangeCallbackListHead` | `true` | `true` | `0` | `0` |
| `Pop.ShutdownNotificationCallbackList` | `true` | `opaque` | `opaque` | `0` |
| `Emp.CallbackListHead` | `true` | `opaque` | `opaque` | `0` |
| `Se.FileSystemNotifyRoutinesHead` | `true` | `opaque` | `opaque` | `0` |
| `Se.FileSystemNotifyRoutinesExHead` | `true` | `opaque` | `opaque` | `0` |
| `Ki.NmiCallbackListHead` | `true` | `opaque` | `opaque` | `0` |

Current-build `CmRegisterCallbackEx` disassembly establishes that `CallbackListHead` links the allocation base at node `+0x00`; Context, Callback, altitude descriptor/buffer, and the separate secondary list are at `+0x20/+0x28/+0x30/+0x38/+0x40`. Under that exact layout, all current records have coherent module callbacks and readable altitudes, and EAC is present at callback RVA `0x225088`, altitude `327530`, null context. Payload fields were independently paired and stable; topology closure alone would not validate them.

The decoded standard bugcheck, add/remove-pages, shutdown, last-chance shutdown, and IOMMU lists had no EAC-attributed payload in the sampled acquisitions under their stated layouts. Opaque Pop/Emp/Se/NMI heads are structural observations only and cannot support record-absence claims.

## Provenance

- Acquisition 1 input manifest SHA-256: `fad0ada0f7451ec104b6b872233a1fbe0fb5fea20914e6b963d83df855b8282a`.
- Acquisition 2 input manifest SHA-256: `1ad54af6945447792d1916a2389c7363b96cff51908e0c830f164fa73ec38ab3`.

Only module-relative callback identities, layout fields, counts, hashes, and structural booleans are persisted: no absolute kernel address, payload bytes, guest instrumentation, IOCTL, or guest mutation. Snapshot absence is bounded to these acquisitions, and membership is bounded to registration—not invocation, predicates, queried values, mutations, or side effects inside the callback bodies.
