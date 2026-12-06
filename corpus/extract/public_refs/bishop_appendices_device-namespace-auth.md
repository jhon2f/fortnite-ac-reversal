# EasyAntiCheat EOS device namespace and authorization boundary

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Result

I closed the device namespace, live object fields, link and driver-object ACLs, dispatch assignments, `IRP_MJ_CREATE`/`CLOSE` status path, `IRP_MJ_CLEANUP`, and captured per-handle `FILE_OBJECT` state for the exact second-capture image. I also bounded the part that is still not recoverable from the retained state: the historical device-creation API/security inputs, the effective object-manager decision that admitted each open, deeper IOCTL-handler authentication, any out-of-band state table, and exact global teardown/error-unwind order.

The authoritative loaded image is `EasyAntiCheat_EOS.sys` at capture base `KVA-0055`, size `0x2ae7000`, SHA-256 `779254e58f0c5881281af07a3afbd369af1824670d8cdb1fb7dd81ea7ae0e90a`. I performed this work offline over the frozen memflow acquisition. I did not instrument the guest, open the device, issue requests, execute sample code, or retain request/secret payloads.

Evidence labels in this report mean:

- **Observed exact**: bytes or object fields present in a retained capture.
- **ABI-derived**: a matched public kernel PDB or public Windows ABI names an exact captured offset/value.
- **Derived exact bounded static model**: exact captured instructions interpreted inside the declared offline model; not native execution.
- **Strongly inferred**: exact evidence converges, but a cross-capture or internal boundary remains.
- **Unknown**: the evidence does not prove the claim.

## Native namespace and device construction state

I re-walked all 37 buckets of the captured root, `GLOBAL??`, `Device`, and `Driver` object directories through offline memflow reads. The following names and relationships are **observed exact**:

| Object | Exact native name or target |
|---|---|
| Driver | `\Driver\EasyAntiCheat_EOSSys` |
| Device | `\Device\EasyAntiCheat_EOS` |
| Symbolic link | `\GLOBAL??\EasyAntiCheat_EOS` |
| Link target | `\Device\EasyAntiCheat_EOS` |

The captured `DEVICE_OBJECT` is **observed exact**, with the flag names **ABI-derived**:

| Field | Value | Meaning |
|---|---:|---|
| `DeviceType` | `0x22` | `FILE_DEVICE_UNKNOWN` |
| `Flags` | `0x40` | `DO_DEVICE_HAS_NAME` |
| `Characteristics` | `0x100` | `FILE_DEVICE_SECURE_OPEN` |
| `StackSize` | `1` | single device stack location |
| `DeviceExtension` | `0` | no device extension pointer |
| `AttachedDevice` | `0` | no attached upper device |
| `CurrentIrp` | `0` | no current IRP pointer in this snapshot |
| object-header security fast-reference | `0` | no security descriptor referenced by the captured device header |

The `0x40` flag is not buffered I/O; `DO_BUFFERED_IO` is `0x4`. The device instead exposes a method-neither control surface in the recovered dispatcher work.

I could not recover an exact call chain identifying `IoCreateDevice`, `IoCreateDeviceSecure`, a WDF equivalent, or the symbolic-link creation call. Those APIs are not ordinary imports in this image, and the protected DriverEntry closure does not reach a trustworthy dynamic resolver identity for them. Consequently, the creation API, original SDDL, class GUID, symbolic-link creation API, and provenance of the null device security reference are all **unknown**. I do not reconstruct an SDDL string from the later ACL bytes and call it the original input.

## ACLs and the object-manager open boundary

The symbolic-link object has a self-relative descriptor (`Control=0x8004`) with this **observed-exact** DACL:

| ACE | SID | Allow mask |
|---:|---|---:|
| 0 | Everyone (`S-1-1-0`) | `0x00020001` |
| 1 | Local System (`S-1-5-18`) | `0x000f0001` |
| 2 | Built-in Administrators (`S-1-5-32-544`) | `0x000f0001` |
| 3 | All Application Packages (`S-1-5-12`) | `0x00020001` |

The driver object has a separate self-relative descriptor with this **observed-exact** DACL:

| ACE | SID | Allow mask |
|---:|---|---:|
| 0 | Local System (`S-1-5-18`) | `0x001f01ff` |
| 1 | Built-in Administrators (`S-1-5-32-544`) | `0x001200a9` |

These descriptors apply to the link object and driver object respectively. Neither is evidence of the target device's effective DACL. `FILE_DEVICE_SECURE_OPEN` is relevant to security checks for opens in a device namespace, but it cannot supply the missing target descriptor or creation-time access state. Because the captured target `DEVICE_OBJECT` header security fast-reference is exactly null, the effective object-manager ACL decision, caller token evaluation, requested `DesiredAccess`, and share-access arguments for the historical successful opens remain **unknown**.

Two successful handles are nevertheless **observed exact** and stable from the early to steady snapshots:

| Process role | PID | Handle | Granted access | Stability |
|---|---:|---:|---:|---|
| EAC-suffixed game wrapper | 2184 | `0x6d8` | `0x0012019f` | same handle, file object, and grant in both phases |
| protected game | 8592 | `0x8` | `0x0012019f` | same handle, file object, and grant in both phases |

The grant contains `READ_CONTROL`, `SYNCHRONIZE`, and the file-specific read/write/data/EA/attribute bits listed in the machine ledger. Presence of these handles proves successful opens occurred; it does not recover the original requested mask or the exact object-manager access-check path.

## `IRP_MJ_CREATE` and `IRP_MJ_CLOSE`

The captured `DRIVER_OBJECT.MajorFunction` table assigns both CREATE (`0x00`) and CLOSE (`0x02`) to EAC RVA `0xcca29`. I rebound the existing protected-code interpreter to the exact second-capture base and image hash, verified the dispatch and save-context stubs byte-for-byte, and ran alternating CREATE/CLOSE trials with distinct initial `IoStatus`, `Information`, stack major code, `FILE_OBJECT` context sentinels, and randomized VM context.

The full common route is **derived exact bounded static model** evidence:

```text
0x2392537 -> 0x43e238 -> 0x28d7d08 -> 0x362005 -> 0x4251b7
-> 0x243d1de -> 0x43e238 -> 0x28d7d08 -> 0x37987b
-> 0x11ff73c -> 0x43e238 -> 0x28d7d08 -> 0x39d4e9
-> 0x2893bf9 -> 0x43e238 -> 0x28d7d08 -> 0x36287b
-> 0x3a0b9f -> 0x1dfdde -> 0x43e238 -> 0x28d7d08 -> 0x384135
```

Only two request writes occur:

| Instruction RVA | IRP offset | Exact effect |
|---:|---:|---|
| `0x28d839a` | `+0x30` | `IoStatus.Status = STATUS_SUCCESS (0)` |
| `0x28d83a9` | `+0x38` | `IoStatus.Information = 0` |

The path resolves and calls `ntoskrnl!IofCompleteRequest` at matched-kernel RVA `0x3ab770` with the exact IRP pointer and priority boost zero. The final restore/return stub at EAC RVA `0x384135` restores `RAX=0`, so the dispatch routine also returns `STATUS_SUCCESS`.

Across the bounded model, I observed no reads from the IRP, `DEVICE_OBJECT`, `FILE_OBJECT`, or current stack location; no CREATE/CLOSE branch predicate; no process/token query; and no write to a per-handle field. This closes the direct CREATE/CLOSE driver path as status-only. It does not prove that object-manager access checks before driver dispatch were permissive, nor does it exclude an out-of-band global map maintained somewhere outside this path.

## `IRP_MJ_CLEANUP`

`IRP_MJ_CLEANUP` (`0x12`) is not assigned an EAC handler. Its exact captured dispatch pointer resolves through the matched second-capture kernel to `ntoskrnl!IopInvalidDeviceRequest` at RVA `0x3ab220`.

That exact routine:

1. writes `0xc0000010` (`STATUS_INVALID_DEVICE_REQUEST`) to `IRP.IoStatus.Status` at `+0x30`;
2. calls `IofCompleteRequest(Irp, IO_NO_INCREMENT)`;
3. returns `0xc0000010`.

It does not write `IoStatus.Information`. Therefore this driver has no custom cleanup path and no cleanup-time release of a `FILE_OBJECT` context. CLOSE still runs through the shared success path described above.

## Captured `FILE_OBJECT` and per-handle state

I parsed four exact 0xd8-byte `FILE_OBJECT` bodies using the captured kernel's matched public PDB (`_FILE_OBJECT` type index `0x13cf`). The early and steady images are byte-identical per role:

| Role | SHA-256 (early = steady) | Flags |
|---|---|---|
| wrapper | `0cb2e0c9766007deba7e98ba6d4c9c8797e767bd63c91125c2792fe802c51104` | `0x00040002` = `FO_HANDLE_CREATED | FO_SYNCHRONOUS_IO` |
| protected game | `b92bff055de9e4159e783326b3285f15370100655919821d6bedebc2a57da221` | `0x00040000` = `FO_HANDLE_CREATED` |

For all four snapshots, these fields are exactly zero or empty:

- `FsContext`
- `FsContext2`
- `FileObjectExtension`
- `SectionObjectPointer`
- `PrivateCacheMap`
- `CompletionContext`
- `RelatedFileObject`
- `FileName.Length`, `FileName.MaximumLength`, and `FileName.Buffer`

The IRP list is empty/self-linked for each object. The `ReadAccess`, `WriteAccess`, `DeleteAccess`, and share booleans are also zero in the retained bodies; I do not reinterpret those zeros as the handle table's granted mask.

The exact conclusion is narrower than “there is no authentication”: no cookie or state exists in the captured `FILE_OBJECT` fields, neither direct CREATE nor CLOSE allocates or releases one, and CLEANUP is generic invalid-request handling. A separately allocated process/session table keyed by some other identity remains **unknown**.

## DEVICE_CONTROL authorization boundary

The `DRIVER_OBJECT` assigns DEVICE_CONTROL to EAC RVA `0xccaaf`. In the exact recovered common prefix, the only request-side reads before candidate-specific delegation are:

| Instruction RVA | ABI-derived field |
|---:|---|
| `0x1d7202a` | `IRP.CurrentStackLocation` at `IRP+0xb8` |
| `0x1d722b2` | `IO_STACK_LOCATION.Parameters.DeviceIoControl.IoControlCode` at stack `+0x18` |

There is no common-prefix read of `IO_STACK_LOCATION.FileObject`, `FILE_OBJECT.FsContext`, `FsContext2`, caller process, requestor mode, or token, and no recovered process/token resolver call before delegation. This is a **bounded negative**, not a claim that every descendant lacks authorization.

The 15 distinct dispatcher candidates recovered in the previously swept `DeviceType=0x22`, access-bits `3`, 12-bit function, all-method domain encode `FILE_READ_ACCESS | FILE_WRITE_ACCESS`. Both captured handle grants contain the required low access bits, so the public CTL_CODE/I/O-manager access gate is **ABI-derived satisfied** for those handles. This does not prove any candidate is accepted after driver-specific checks.

The inner-handler package closes several stack length/pointer reads and first call boundaries, but it does not close real caller/handle authentication, packet acceptance, state predicates, or completion statuses. Those deeper decisions are **unknown**. I preserve that boundary instead of turning absence from a synthetic common-prefix trace into a bypass claim.

## Per-handle and global lifecycle

The per-handle lifecycle is closed as follows:

| Phase | Exact result |
|---|---|
| CREATE | shared EAC path; `IoStatus.Status=0`, `Information=0`, completion priority 0, return 0; no object/request reads |
| CLEANUP | kernel invalid-request path; status/return `0xc0000010`; no custom state cleanup |
| CLOSE | same shared EAC path as CREATE; status/information/return 0; no custom context teardown |
| final reclamation | Windows object-manager reference lifecycle (**ABI-derived**) |

In the exact second frozen snapshot, `DriverUnload` points into `FLTMGR.SYS+0x510c0`; the private target identity is not assigned without a matching symbol identity.

I also correlated a separate passive memflow lifecycle capture with the same PE machine/timestamp/size/entry tuple. It is not cryptographically bound to this exact loaded-image snapshot, so I label the binding **strongly inferred** and keep it supplemental. Within that supplemental capture, the state transitions themselves are **observed exact**:

- normal state: unload target `FLTMGR.SYS+0x510c0`, three process/thread/image registrations, four minifilter instances;
- teardown sample: the same driver/device objects have unload target EAC RVA `0xce846`, callback registrations are empty, and minifilter instances are zero;
- the filter disappears 4,236.984 ms after the unload-pointer transition;
- the driver/device disappear 4,532.664 ms after that transition, 295.680 ms after filter disappearance;
- reload produces fresh driver/device/filter identities, three registrations, and four instances.

Sampling is non-atomic, so these timestamps establish observed state order, not causal call order. The exact unload invocation, link/device deletion call chain, callback removal order inside the unload routine, and partial-initialization rollback remain **unknown**.

## Closure matrix

| Question | Result | Evidence class |
|---|---|---|
| exact driver/device/link names and target | closed | observed exact |
| device type, flags, characteristics, stack/extension | closed | observed exact + ABI-derived names |
| link and driver-object ACLs | closed | observed exact |
| target device DACL/effective object-manager open check | open | unknown |
| creation API, original SDDL/class GUID, link API | open | unknown |
| CREATE status, information, completion, return, predicates | closed in exact bounded model | derived exact bounded static model |
| CLEANUP status/completion/return | closed | observed exact + ABI-derived kernel identity |
| CLOSE status, information, completion, return, teardown | closed in exact bounded model | derived exact bounded static model |
| captured `FILE_OBJECT` contexts/cookies | closed: absent in all retained fields/phases | observed exact + ABI-derived layout |
| IOCTL coarse CTL access gate for captured handles | closed: satisfied | ABI-derived |
| common-prefix FILE_OBJECT/process/token gate | closed: none recovered before delegation | derived exact bounded static model |
| deeper handler caller/token/global-state authorization | open | unknown |
| global teardown state transitions | supplemental closure | observed exact in supplemental capture; binding strongly inferred |
| exact global deletion/unwind call order | open | unknown |

## Explicit remaining-work ledger

| ID | Unresolved question | First exact boundary | Evidence that would close it |
|---|---|---|---|
| `DNA-U1` | Which creation/link APIs and security inputs were used? | protected DriverEntry dynamic resolver/call chain | exact resolver closure or retained creation-time call context |
| `DNA-U2` | Which object-manager ACL decision admitted each open? | null captured device SD and absent historical access state | creation-time security provenance plus open access-state capture |
| `DNA-U3` | Do delegated handlers authenticate process/token/global state? | opaque/state-derived calls and return-dependent descendants | passively retained real request state or broader exact symbolic closure |
| `DNA-U4` | Is state stored out of band rather than in `FILE_OBJECT`? | no recovered map ownership/key relation | exact map update/lookup tied to a captured file object or process |
| `DNA-U5` | What is the exact global teardown and partial-init rollback order? | non-atomic transitions and unresolved unload body | exact unload/error-unwind closure or passive call-context evidence |

These are capture/closure blockers, not requests for a privileged client or active request generator. No such artifact is included.

## Reproduction and validation

The machine-readable authority is `device-namespace-auth-ledger.json`. `input-provenance.json` binds every external source by path, size, and SHA-256; `raw/namespace-extraction.json` binds every retained namespace/object artifact. The RED baseline is retained in `red-baseline.txt`. Ten unit tests pass, and Python's standard-library line tracer reports 93.5% implementation coverage, above the required 80% threshold. `validation.py`, `validation.json`, and `manifest.json` independently re-check source hashes, raw structures, image identity, ledger regeneration, tests, coverage, syntax, report markers, and package membership before `COMPLETE` is created.
