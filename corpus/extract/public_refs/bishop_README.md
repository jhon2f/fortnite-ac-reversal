# All about EAC

## I reversed Easy Anti-Cheat's Fortnite driver from outside the VM

I wanted to know what `EasyAntiCheat_EOS.sys` actually does.

So I captured one exact Fortnite EAC build from outside a Windows VM.

## The major findings

### The exact driver

The raw driver I recovered is `44,666,520` bytes:

```text
SHA-256  020d5da6b881408ced33be09b92dc45e12e641b8b3c91f3a327429e5027fef74
Machine  x86-64
Signer   Epic Games Inc.
Timestamp 2026-08-27T15:24:33Z
```

The captured loaded image is `44,986,368` bytes. Three executable sections stayed byte-identical to the signed raw image after I normalized 6,015 relocations. Across five complete loaded-image captures from two launches, I found no executable-section mutation. The later temporal differences were confined to fourteen writable `.data` pages plus the loader-populated IAT state.

That matters because the protector is loud in layout but quiet in observed code mutation. The giant protected section is not unpacking into a constantly rewritten code blob in these captures. It is a stable protected machine with mutable data around it.

### What EAC watches

I recovered the following registered kernel surfaces from two independent physical-memory acquisitions:

| Surface | What I proved |
| --- | --- |
| Process notifications | One active EAC process callback, with create/exit split and recovered exit bookkeeping |
| Thread notifications | One active EAC thread callback, with process/thread lookups, a lock-free publication slot, and separate create/exit paths |
| Image-load notifications | One active EAC image callback, including final-component parsing, main-image discrimination, and system-image exclusions |
| Process-handle policy | Active pre/post Object Manager callbacks for handle creation and duplication |
| Thread-handle policy | Active pre/post Object Manager callbacks for handle creation and duplication |
| Registry policy | One callback at altitude `327530`, handling pre-set, pre-query, and pre-open operations |
| File-system policy | A Filter Manager minifilter for CREATE, SET_INFORMATION, and acquire-for-section-synchronization |
| Bugcheck integration | Two active bugcheck-reason records, including a secondary-dump path that walks page-table state |
| Private callback contexts | Fourteen active per-current-thread contexts on a private EAC list, each tied to a captured System-thread dispatch |
| Device IPC | A named `FILE_DEVICE_UNKNOWN` device with CREATE, CLOSE, DEVICE_CONTROL, and a Win32-visible symbolic link |

That is already a much better description than “it scans for cheats.” EAC watches how processes appear, how threads attach to them, what images enter them, who requests handles, how selected registry areas behave, and what executable files are being opened or mapped. It also maintains private per-thread callback state and crash-time integration.

### The process detector is also crash telemetry

The process callback is not just a create/exit notification veneer. On the recovered exit path, EAC finds its internal process record, marks multiple fields, and conditionally writes eight crash-report values when the tracked game process exits abnormally:

```text
ErrRpt_GameState
ErrRpt_GameCrashProductId
ErrRpt_GameCrashPID
ErrRpt_GameCrashCreateTime
ErrRpt_GameCrashExitTime
ErrRpt_GameCrashExitStatus
ErrRpt_GameCrashInfo01
ErrRpt_GameCrashInfo12
```

I recovered the value types, source fields, and sizes. That gives EAC a structured postmortem view of the protected process instead of a single “process died” bit.

### The thread callback tracks object identity and publishes state lock-free

The thread callback receives the normal `(ProcessId, ThreadId, Create)` tuple, looks up both objects, and releases the outer references on the recovered paths. The interesting part is an exact `lock cmpxchg` against an internal slot at `record+0x4e8`.

On success, the replacement reference is published and a reference-like kernel routine is called. On failure, EAC keeps the previous slot. Create and exit take different internal paths. I can describe the ownership transitions around that slot; I cannot yet name every protected object behind it.

### Image loads are normalized before policy

The image callback receives the standard `FullImageName`, `ProcessId`, and `ImageInfo` inputs. EAC checks the extended-image-information bit before treating `ImageInfo+0x28` as a file object. It can replace the name through an owned buffer, then extracts the final non-empty UTF-16 component.

The final-component helper is strict. It rejects null descriptors, null buffers, short lengths, trailing separators, embedded NULs, colons, and invalid candidate components. For a process image, EAC compares the current process section base with the reported image base so it can distinguish the main image from another mapped module.

The system-image branch explicitly excludes the drivers directory and five graphics-related images before handing the rest to protected bookkeeping and policy helpers.

### The obvious handle-rights story was wrong

The process and thread Object Manager callbacks are registered for both handle creation and handle duplication. The pre callback selects the appropriate requested-access field and replaces `DesiredAccess` with the result of an internal policy helper.

I expected that helper to strip rights. It does not—not on the paths I closed for this build. Both the process and thread transforms return the incoming access mask unchanged. The process mask `0x000e0eba` selects extra association and audit bookkeeping, not access removal. The ordinary post-callback access-delta event path is consequently infeasible because the helper result equals the granted mask.

That correction matters. These callbacks still give EAC object-access visibility and maintain policy context, but the bytes do not support the usual claim that this build's recovered helpers remove handle rights. Runtime-populated tables outside the image still block a universal caller-to-audit-decision map, so I am not inventing one.

### The registry policy is specific

The registry callback handles three classes in the recovered dispatcher:

- `RegNtPreSetValueKey`
- `RegNtPreQueryValueKey`
- `RegNtPreOpenKeyEx`

The pre-set policy covers persistence and system-control areas such as Run/RunOnce, SafeBoot, Active Setup, shell extensions, browser helper objects, Task Scheduler, services, font drivers, KnownDLLs, credential providers, and the Winsock catalogs. A separate predicate recognizes an active blocking firewall rule with a GUID-shaped value name.

The pre-query policy can return `STATUS_OBJECT_NAME_NOT_FOUND` for selected AppCompat, Software Restriction Policy, debugger, Image File Execution Options, AppInit, and Winsock-related paths or values. One `RequireSignedAppInit_DLLs` path synthesizes a DWORD result with exact class- and buffer-length-dependent behavior.

The pre-open policy depends on previous mode and a tracked thread identity. Different protected-name groups apply to the equal-thread and other-thread branches.

This is not a vague “EAC checks the registry” conclusion. It is a set of exact callback information classes, field reads, string constructors, predicates, statuses, and bounded output writes.

### The minifilter watches creation, rename/link operations, and executable mapping

The Filter Manager registration covers:

- `IRP_MJ_CREATE`
- `IRP_MJ_SET_INFORMATION`
- acquire-for-section-synchronization

The rename/link path handles information classes `10`, `11`, `65`, and `72`. The section-synchronization path is especially useful: for an executable mapping request at PASSIVE_LEVEL, the recovered body queries standard file information, applies a normal `8 MiB` cap, reads file bytes from offset zero, runs an internal classifier, releases its allocations, and can complete the request with `STATUS_ACCESS_DENIED`.

The name policy owns a 41-record extension table. I recovered all table rows, their callback veneers, record layout, mutable counters, Startup fallback, and deny-snapshot helper. Four protected delegate bodies remain behind the VM bridge; I know exactly which records they own, but not every inner return predicate.

### The launch chain stages the entire driver through writable shared memory

The service and the EAC-suffixed Fortnite wrapper hold two views of the same 96 MiB pagefile-backed section:

```text
EasyAntiCheat_EOSBin
```

The complete signed driver begins at section offset `0x1c`. Both observed section handles include write access. The section has no backing file pointer, and its exact non-image `_SEGMENT` union state identifies the EAC service as the creator in the captured run.

The launch chain also uses three named events:

```text
EasyAntiCheat_EOSEventModule
EasyAntiCheat_EOSEventDriver
EasyAntiCheat_EOSEventGame
```

Module and driver were already signaled in both physical epochs. Game moved from unsignaled—with one EAC service thread waiting on the exact event object—to signaled with an empty wait list. The wrapper held modify rights to the same object.

I proved the object graph and transition. The exact user-mode creation and signal callsites are still open.

### The device is reachable, but it does not build per-handle state on CREATE

The exact namespace is:

```text
\Driver\EasyAntiCheat_EOSSys
\Device\EasyAntiCheat_EOS
\GLOBAL??\EasyAntiCheat_EOS -> \Device\EasyAntiCheat_EOS
```

The symbolic-link DACL grants limited access to Everyone and All Application Packages, and broader access to SYSTEM and Administrators. The driver object has its own distinct security descriptor. The captured device object itself has a null security fast-reference, which makes the link/object-manager decision path worth treating separately from the link ACL.

CREATE and CLOSE share one EAC dispatcher. The exact protected trace is only thirteen nodes long: it writes success and zero information into the IRP, completes the request with `IO_NO_INCREMENT`, and returns. It does not read the device object, file object, current stack location, caller, token, or request parameters. It allocates no per-handle state.

The four captured wrapper/game file objects agree: `FsContext`, `FsContext2`, and `FileObjectExtension` are null. `IRP_MJ_CLEANUP` is routed to `IopInvalidDeviceRequest`, while CLOSE still completes normally.

That means any meaningful session authorization is either deeper in DEVICE_CONTROL or in an out-of-band global structure. It is not established during CREATE in this build.

### The device-control surface is real, protected, and still the biggest open boundary

The dispatcher yields fifteen distinct `METHOD_NEITHER`-shaped control-flow classes in the bounded model. Fourteen delegate to separate handler entries; one remains inline. I recovered handler ABIs, stack-location register assignments, several exact length splits, null-pointer behavior, `IRP.UserBuffer` identity on one path, and one exact four-byte output write.

What I do not have is a naturally retained accepted request. Neither physical sweep caught an EAC-device IRP in flight. So these values are candidates that separate control flow, not a promise that every one is accepted by the live driver.

The unresolved part is the important part: live packet layouts, caller authentication, state gates, final statuses, and downstream effects. Anyone presenting those fifteen values as a finished protocol is skipping the hard bit.

### The private callback records were not work items

One of my own early classifications was wrong in a useful way. Sixteen physical records had this tempting shape:

```text
LIST_ENTRY
callback pointer
parameter pointer
```

That looks like a worker item if you stop at the first `0x20` bytes. I did not stop there.

The records split exactly into two kernel bugcheck-reason records and fourteen EAC-owned `0x78`-byte per-current-thread contexts. The private object contains its list entry, callback, associated context, flags, current `KTHREAD`, two embedded notification events, a queryable byte, and two unresolved tail qwords.

I recovered its allocator, list insertion, lookup-by-thread, unlink/free path, one lifecycle-only removal, and the active dispatcher stack pairing for every one of the fourteen callback-bearing nodes. The correct private list-head RVA is `0x30cb90`; an earlier `0x2fcb90` normalization is retired.

This is the kind of correction I care about. Layout similarity is a lead. It is not ownership.

### EAC has deep platform machinery, but instruction presence is not execution proof

I closed every conservatively reachable site in these low-level families:

- 20 CPUID and 2 XGETBV sites
- 15 RDMSR, 18 WRMSR, and 1 RDPMC site
- 22 RDTSC sites
- SIDT and SGDT
- WBINVD and INVD
- four keyed OUT sites
- XBEGIN/XEND
- VMREAD
- SLDT, SMSW, and STR

Some are ordinary runtime dispatch plumbing. The SHA-NI and scalar SHA-256 selection paths are a good example. Others are protected-machine micro-operations whose register numbers, ports, VMCS fields, or operands come from live protected state.

The distinction matters. I can prove exact opcodes, data flow, exception edges, state fields, and continuations. I cannot claim a VMREAD or WRMSR executed during the game just because the instruction is reachable in the binary.

### Crypto and decompression are substantial subsystems

The image contains closed or bounded implementations for SHA-1, SHA-256, SHA-512, MD5, an MD4-family decoder-key path, CRC32, memcmp, memmove, memset, and large fills.

I also recovered a substantial Kraken/Oodle-family entropy decoder. The type-0 Huffman, type-2 binary, and type-4 unary paths are semantically closed through their final seam checks, with exact scratch-size boundaries and table hashes. Type-1 TANS, type-3 RLE, and type-5 recursive branches remain named and edge-closed but not fully expanded.

I did not find a captured live blob that would let me attribute a product feature to one of those paths. The implementation is real; the captured use case is still unknown.

### TPM and network evidence belongs to the companion until proven otherwise

The EAC service retained exact TPM 2.0 request buffers for:

```text
GetCapability(TPM_CAP_HANDLES, 0x810eac00, 1)
ReadPublic(0x810eac00)
```

`GetCapability` persisted across both launches. `ReadPublic` was present in the first. I did not recover a response buffer or completion record, so I will not quietly promote resident request bytes into “the driver queried and consumed the TPM key.” This is user-mode companion evidence.

I also rebuilt the service's handle-rooted IPv4/443 AFD endpoint in the early capture and a surviving wrapper endpoint in the steady capture. The peer value stays out of the public data. A socket object proves connection state; it does not identify every application message or bind it to the TPM buffer.

### The two hardening findings I would review first

First, one live page-table sample marked `43,864,064` of `44,986,368` driver-image bytes writable and executable: `97.505235%` W+X. I found no executable mutation, but this layout broadens the consequences of any independent kernel write primitive.

Second, the complete signed raw driver sits in two writable user-mode views during staging. I have not proved that modified bytes would pass the later integrity/load path, so I am not making a TOCTOU exploit claim. I am saying the post-staging integrity consumer deserves a very close look.

## How EAC fights cheaters in this build

The design is layered.

1. **Observe lifecycle.** Process, thread, and image callbacks give EAC a live view of who appears and what code enters an address space.
2. **Correlate object access.** Pre/post callbacks observe process/thread handle creation and duplication and maintain association/audit state; the closed helpers preserve access rather than stripping it.
3. **Police persistence and policy surfaces.** Registry callbacks cover autoruns, services, debugger and AppCompat controls, shell injection surfaces, firewall rules, and Winsock configuration.
4. **Inspect executable file transitions.** The minifilter sees creates, rename/link activity, and executable section synchronization, with a path that reads and classifies up to 8 MiB before permitting a mapping.
5. **Correlate platform state.** CPU identity, timing, MSR, descriptor-table, VMCS, cache, and I/O-port machinery provides ingredients for platform and virtualization judgments.
6. **Maintain private per-thread execution state.** The private callback contexts tie active protected callbacks to exact System threads and give EAC its own lifecycle/synchronization layer outside the standard registration records.
7. **Retain crash and dump visibility.** Exit telemetry and bugcheck-reason callbacks preserve information when the protected process or the machine fails.
8. **Coordinate a protected launch.** Shared memory, named events, a named device, a wrapper process, and the service form a staged bootstrapping channel around the kernel driver.

The strength is not any single signal. It is the correlation. A suspicious image load means more when the process record, thread history, handle-access context, file classification, registry state, and platform profile all disagree with the expected launch.

The cost is complexity. The same system also exposes a huge protected audit surface, extensive W+X mapping, a writable staging channel, and a privileged `METHOD_NEITHER` boundary whose live protocol is still unresolved.

## How I reversed it

### I stayed outside the guest

I used memflow from the Linux host against a Celestial Windows VM. The observation path did not inject into EAC, hook callbacks, load a helper driver, open the EAC device, generate privileged requests, or upload the binary.

I did use the VM normally: launch Fortnite, let EAC initialize, and capture the machine from outside it. That gave me useful behavior without making the target tell me what I wanted to hear.

### I captured the lifecycle at two speeds

The first watcher followed module, process, range, and page changes around startup. Its active loop was much slower than its nominal target because reading process memory is expensive. That taught me an important lesson: a timestamped poller is not an instruction trace.

I then built a focused 500 Hz lifecycle observer. It collected `210,001` contiguous samples over roughly `420` seconds:

```text
median interval  1.954 ms
p95 interval     1.984 ms
maximum gap      11.866 ms
effective rate   500.005 samples/s
```

I also found and corrected a collector bug where a partial aggregate read suppressed individually successful records. The corrected path preserved successful items and rejected failed ranges one by one.

### I reconstructed the raw file from memory

The service and wrapper exposed multiple copies or fragments of the staged driver. I did not trust a sparse zero-filled convenience image. I built an offset-labelled union from exact source fragments, excluded conflicting observations, recovered every raw byte, and verified the Authenticode structures from the resulting original-length file.

The independent second launch produced the same raw SHA-256. That was the point where offsets and semantic claims could be bound to one exact build instead of “whatever EAC was installed that day.”

### I matched the running Windows kernel before naming structures

The live kernel's CodeView record selected the exact public PDB. I used that build's offsets for `_EPROCESS`, `_ETHREAD`, `_KTHREAD`, `_IRP`, `_IO_STACK_LOCATION`, `_OBJECT_HEADER`, `_KAPC`, `_KDPC`, `_KTIMER`, Filter Manager objects, and callback lists.

This caught real mistakes. `_KAPC.Header.Size` is the byte size `0x58`, not an eleven-qword count. The timer header's adjacent bytes are union fields, not a generic size tuple. When the PDB, six live APC records, and the parser disagreed with my first assumption, the assumption lost.

### I combined static code with live object ownership

Static analysis told me that a function reads `stack_location+0x10`. The matched ABI told me that is `InputBufferLength`. A physical snapshot told me whether the object exists and who owns it. A thread stack told me whether a callback pointer was part of active dispatch. Cross-capture topology told me whether a record persisted or was removed.

None of those is enough alone. Together they turn “looks plausible” into a defensible claim.

### I modeled protected paths instead of pretending the protector was gone

The driver uses short native veneers, context-save stubs, keyed transitions, a large protected executable region, mutable resolver state, and state-dependent indirect calls. I built bounded interpreters around exact entry states and varied one input or external return at a time.

That is how I recovered field touches, status returns, access-mask transforms, length boundaries, cleanup paths, and control-flow classes without executing the driver natively.

The word “bounded” appears often in this repository for a reason. A model over lengths `0..32` proves those 33 cases. It does not prove all 4,294,967,296 possible values. A forced external return proves the branch depending on that return. It does not prove the external routine naturally returned it during the capture.

### I treated negative evidence like evidence, not wishful thinking

I walked all 32 executive worker lists, both DPC queues on all 16 processors, thousands of APC heads, and every timer-wheel slot. I also scanned every aligned qword in both 19.33 GB physical images for pointers into EAC executable code.

No EAC-owned queued executive work item, DPC, APC, or timer survived either capture. That is exact sampled absence, not “EAC never used a DPC.” Anything transient could have existed between or outside the sweeps.

The physical images themselves are sequential acquisitions while the VM continues running. A backlink mismatch may be a torn list observed across two instants. I kept those rejects with their exact stage and link values instead of throwing them away to make the summary cleaner.

### I made every correction public inside the analysis

The private callback list is the best example. The early scanner called its records `WORK_QUEUE_ITEM`-shaped, which was fair as a shape description and wrong as an ownership conclusion. The later allocator, list head, embedded events, current-thread field, lifecycle change, and dispatcher stack proof forced a new type classification.

The corrected machine ledger now says what the evidence says: two bugcheck records and fourteen private per-thread contexts.

That is what good reversing looks like. The goal is not to be right on the first pass. The goal is to make it difficult for a wrong first pass to survive.

## The evidence model

Every serious claim uses one of four labels:

| Label | Meaning |
| --- | --- |
| **Observed** | The bytes, field, handle, object, link, PTE, or timestamp are in a captured artifact |
| **Derived** | A deterministic ABI, instruction, paging, PE, PDB, or cross-artifact interpretation of observed data |
| **Inferred** | Multiple independent observations support one explanation, but one decisive private value or event is missing |
| **Unknown** | The required state was not retained, is epoch-incoherent, is runtime-keyed, or remains behind protected control flow |

I do not use “unknown” as an apology. It is a coordinate for the next capture.

## The overload

The rest of the repository is the part for people who want the receipts.

### Narrative deep dives

- [Detection surfaces](docs/detection-surfaces.md)
- [Kernel architecture and execution](docs/kernel-architecture.md)
- [The memflow-only reversing process](docs/methodology.md)
- [Device namespace, IPC, and authorization](docs/device-and-ipc.md)
- [Registry and file-system policy](docs/registry-and-filesystem.md)
- [Platform, timing, crypto, and decompression](docs/platform-and-crypto.md)
- [Process staging and launch lifecycle](docs/process-staging-and-lifecycle.md)
- [Evidence rules and limitations](docs/evidence-rules.md)
- [What remains and how to resume](docs/remaining-work.md)

### Technical appendices

- [Retiring the work-item false positive](appendices/callback-family.md)
- [Driver runtime and integration](appendices/kernel-runtime.md)
- [Process timeline and byte recovery](appendices/process-timeline.md)
- [Early interface and data flow](appendices/interface-dataflow.md)
- [Process, thread, and image callbacks](appendices/ps-callbacks.md)
- [Object-access policy](appendices/object-access-policy.md)
- [Minifilter name policy](appendices/name-policy.md)
- [Device namespace and authorization](appendices/device-namespace-auth.md)
- [Device-control handler semantics](appendices/device-control.md)
- [Deferred execution ownership](appendices/deferred-execution.md)
- [Function census](appendices/function-census.md)
- [Kernel callback inventory](appendices/kernel-callbacks.md)
- [TPM command-buffer recovery](appendices/tpm.md)
- [CPUID and XGETBV](appendices/cpuid-xgetbv.md)
- [MSR and PMC operations](appendices/msr-pmc.md)
- [RDTSC timing paths](appendices/rdtsc.md)
- [Privileged and transition instructions](appendices/privileged-sites.md)
- [Crypto primitives](appendices/crypto.md)
- [Kraken entropy decoder](appendices/kraken.md)
- [Secondary bugcheck path](appendices/secondary-bugcheck.md)
- [Context-resolver sites](appendices/context-resolvers.md)
- [Native resolver census](appendices/native-resolver-census.md)
- [Native resolver lifecycle](appendices/native-resolver-lifecycle.md)
- [Fast lifecycle analysis](appendices/fast-lifecycle-analysis.md)
- [Live minifilter capture findings](appendices/minifilter-live-capture.md)
- [Minifilter PDB and register boundary](appendices/minifilter-pdb-layout.md)
- [Minifilter collector tests and coverage](appendices/minifilter-testing.md)

### Machine-readable release evidence

- [Normalized public summary](evidence/public-summary.json)
- [Publication and package validation summary](evidence/validation-summary.json)
- [Generated appendix inventory](evidence/generated-appendices.txt)
- `evidence/SHA256SUMS` binds every published file after the final release build.

### Repository boundaries

This repository contains analysis, normalized layouts, hashes, diagrams, and sanitized ledgers. It does not contain:

- the proprietary EAC binaries;
- guest physical-memory images;
- full process dumps;
- reusable credentials, session secrets, or peer addresses;
- an EAC-device request client;
- exploit, tampering, suppression, or bypass code.

The reason is simple: none of those are necessary to explain what I found.

## Current status

I know an extreme amount about this exact build. I can describe the registered surfaces, major enforcement paths, launch object graph, protected callback context, crash and bugcheck integration, device namespace, CREATE/CLOSE behavior, bounded DEVICE_CONTROL classes, platform machinery, and a large set of exact policy predicates.

I am not claiming omniscience. The largest remaining gaps are the naturally accepted IOCTL protocol and deep authorization state, exact readiness-event creators/signalers, the shared-section post-staging integrity consumer, four protected minifilter delegates, coherent bugcheck invocation data, TPM response ownership, and complete teardown/error-unwind ordering.

Those gaps are documented as a continuation plan rather than buried in a conclusion. If this investigation gets picked up again, [start there](docs/remaining-work.md).
