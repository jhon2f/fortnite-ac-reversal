# Detection Surfaces

I do not think of this build as one detector. I think of it as a set of sensors and enforcement points feeding protected policy state.

The table below is the compact map. The sections after it show what I actually recovered.

| Surface | Exact input | Recovered action | What is still unknown |
| --- | --- | --- | --- |
| Process callback | `Process`, `ProcessId`, `CreateInfo` | Create/exit split, internal record lookup, exit markers, crash telemetry | Several protected helper meanings and one stack-derived object identity |
| Thread callback | `ProcessId`, `ThreadId`, `Create` | Object lookups, lock-free reference publication, create/exit split | Some protected context fields and final reference owner |
| Image callback | `FullImageName`, `ProcessId`, `ImageInfo` | Extended info gate, final component extraction, main-image detection, system exclusions | Several downstream protected classifiers |
| Process/thread Object Manager callbacks | create/duplicate parameters | Run identity access transforms and maintain association/audit context; closed transforms preserve access | Runtime table population and universal caller-to-audit-decision matrix |
| Registry callback | operation class and class-specific structure | Deny, hide, synthesize, or bypass selected operations | Invocation frequency and protected helper context ownership |
| Minifilter | CREATE, SET_INFORMATION, acquire-for-section | Name normalization, rename/link policy, executable file read/classify/deny | Four protected extension delegate predicates and live callback instances |
| Device IPC | IRP and current stack | Fifteen candidate classes, handler-specific fields and boundaries | Accepted protocol, deep authentication, complete packets and effects |
| Platform probes | protected/interpreter state | CPU, timing, MSR, descriptor, VMCS, cache, and port operations | Exact live operands and which sites executed |
| Crash/bugcheck | process exit or bugcheck reason | Registry telemetry, atomic state, secondary-dump page walk | Real reason-specific data and final output |
| TPM companion path | TPM request buffer | Persistent-handle capability/public query construction | Completion, response consumer, and network relation |

## Process lifecycle

The process callback uses the normal ABI:

```text
(PEPROCESS Process, HANDLE ProcessId, PPS_CREATE_NOTIFY_INFO CreateInfo)
```

`CreateInfo != NULL` is create. `CreateInfo == NULL` is exit.

The recovered exit path resolves an internal record from a process-derived PID, marks byte and atomic state fields, passes through a protected helper chain, and finalizes through a shared internal routine. When the tracked game record matches the current process and the exit status is nonzero, EAC writes eight structured crash values.

This gives EAC at least three useful dimensions:

- process identity and lifecycle;
- expected game-record correlation;
- abnormal-exit telemetry with create/exit times and product state.

I do not have a complete model of the create-side protected record population. The live callback registration is exact; full execution coverage is not.

## Thread lifecycle

The thread callback receives:

```text
(HANDLE ProcessId, HANDLE ThreadId, BOOLEAN Create)
```

It looks up the process, passes create state plus looked-up/current process objects into protected policy, separately looks up the original thread, and releases the recovered outer references.

The most concrete internal state transition is:

```text
lock cmpxchg [record+0x4e8], replacement
```

Success publishes the replacement reference and calls a reference-like native address. Failure preserves the old slot. Create reaches a create-only record path; exit reaches a distinct handler and releases the looked-up thread.

That is enough to say EAC maintains thread-linked process state, not just a counter. The exact meaning of every protected field is still open.

## Image loads

The image callback receives:

```text
(PUNICODE_STRING FullImageName, HANDLE ProcessId, PIMAGE_INFO ImageInfo)
```

It checks `ImageInfo.Properties & 0x400` before reading `ImageInfo+0x28` as the extended `FileObject`. An optional helper can produce an owned replacement-name buffer, which is later released.

The recovered final-component helper:

- validates the input descriptor and buffer;
- walks in-bounds UTF-16 code units;
- selects the final non-empty path component;
- rejects NUL, colon, backslash, empty, and trailing-component cases;
- writes a normalized output `UNICODE_STRING` on success.

For process images, EAC calls per-process policy and compares the current process section base with `ImageInfo.ImageBase`. That gives it a clean main-image test.

For system images, it excludes `\System32\Drivers\` plus five exact graphics-related image names before invoking the remaining protected bookkeeping and policy chain.

## Process and thread handle policy

Both process-type and thread-type Object Manager registrations use altitude `327530` and cover handle create plus duplicate.

The pre callback:

1. identifies create versus duplicate;
2. selects the target/current process as required by that operation;
3. distinguishes process objects from thread objects;
4. locates the class-specific desired-access field;
5. calls the internal process or thread access helper;
6. stores EAX back into `DesiredAccess`;
7. returns `OB_PREOP_SUCCESS`.

The normal recovered helper paths preserve the input access mask, but the process helper also maintains context/list state and tests a side-effect mask. The post callback gates on successful status, operation type, object equality, handle mode, and granted-access-like state. Its normal event/delta tail is infeasible under the closed path conditions.

The remaining caller-dependent association and audit decisions rely on runtime table/list slots outside the image. I know where that state plugs in. I do not have every live policy entry, and I found no access-bit removal in the closed helpers.

## Registry enforcement

The dispatcher handles only raw classes corresponding to pre-set, pre-query, and pre-open in its recovered native body. Other classes return success there.

The string matcher performs `0xffdf` masking on UTF-16 code units. For the ASCII policy literals in this build, that is case-insensitive comparison. It is not general Unicode folding.

### Pre-set

The pre-set path reads:

```text
Object      +0x00
ValueName   +0x08
Type        +0x14
Data        +0x18
DataSize    +0x20
```

It queries the object name, tests 25 persistence/system-control substrings, and returns `STATUS_ACCESS_DENIED` on a match in the bounded model. The exact set spans:

- Run and RunOnce;
- SafeBoot;
- Active Setup;
- shell context-menu, drag/drop, and overlay handlers;
- browser helper objects;
- Task Scheduler;
- services and font drivers;
- HTML open-command handling;
- KnownDLLs;
- credential providers;
- Winsock protocol and namespace catalogs.

A separate firewall predicate requires a string value, a GUID-shaped value name, `Action=Block`, `Active=TRUE`, and the exact firewall-rules key. That path returns `STATUS_CALLBACK_BYPASS` without writing the set-information structure.

### Pre-query

The pre-query path reads the complete callback structure through `ResultLength`. It can return `STATUS_OBJECT_NAME_NOT_FOUND` for selected AppCompat, Software Restriction Policy, debugger, Image File Execution Options, AppInit, and Winsock paths or values.

The `RequireSignedAppInit_DLLs` case is more interesting. For `KeyValuePartialInformation`, its result changes at exact output-length boundaries. Depending on length, the path returns success without output, buffer-too-small with required size, or callback-bypass with a synthesized DWORD value of one.

### Pre-open

The pre-open path reads `CompleteName`, previous mode, current thread ID, and an internal context thread field. Kernel-mode callers return success on the closed path. User-mode policy differs when the current thread equals the tracked context thread versus when it does not.

This is a caller-context gate, not a flat list of forbidden keys.

## File-system enforcement

The minifilter has no post-operation callbacks and no registered stream/file/instance contexts. Its action is concentrated in the pre-operation bodies and EAC's own records.

### CREATE

The outer path acquires and parses normalized name information, reads desired access, checks internal context state, and reaches the recovered name/access policy. It owns all cleanup for the name information and temporary state on the modeled exits.

### SET_INFORMATION

The recovered path recognizes the rename/link information classes:

```text
FileRenameInformation        10
FileLinkInformation          11
FileRenameInformationEx      65
FileLinkInformationEx        72
```

It handles source and destination name state and can deny the operation through the shared policy machinery.

### Executable section synchronization

At PASSIVE_LEVEL and under the executable-protection branch, EAC:

1. queries standard file information;
2. validates the returned structure size;
3. inspects the signed file length;
4. applies a normal 8 MiB cap;
5. allocates a buffer;
6. reads from offset zero;
7. invokes an internal classifier;
8. frees the buffer;
9. permits or completes with `STATUS_ACCESS_DENIED`.

That is a direct file-content policy point on the executable mapping path.

## Device communication

The device-control dispatcher reads the current stack location and the control code before delegated handler entry. The common prefix does not read the file object, `FsContext`, caller token, or caller process in the recovered path.

The CTL-shaped candidates require both read and write access, and both captured game/wrapper handles have enough granted access to pass that coarse I/O-manager gate.

Deep authorization could still occur in a handler or through a global process/file-object map. Without a naturally captured accepted IRP, I cannot collapse “candidate handler” into “public protocol.”

## Platform and virtualization signals

The static reachable inventory includes:

- CPU vendor and feature tuples;
- ISA dispatch and SHA acceleration selection;
- CPUID timing against adjacent RDTSC baselines;
- dynamic MSR reads/writes and performance-counter reads;
- descriptor-table and selector reads;
- VMREAD status behavior;
- cache invalidation operations;
- keyed I/O-port writes;
- RTM transaction probing.

Some paths have explicit exception fallbacks. Others have no local handler. Most operands come from protected runtime state, so the binary does not expose a tidy list of fixed MSRs, ports, or VMCS fields.

I treat these as platform-observation capability. I do not claim each instruction ran during the capture.

## Crash and bugcheck state

The process exit path preserves structured game crash information. Separately, EAC registers two bugcheck-reason callbacks.

Reason 1 performs a reason-insensitive atomic state transition in the closed model. Reason 2 enters a protected path that derives a kernel offset, computes paging self-map bases, checks present and large-page state, reads and reloads CR3, and iterates candidate addresses by 4 KiB.

That is consistent with secondary dump-data preparation. A real invocation and output buffer were not captured, so the final emitted content is still unknown.

## How the surfaces combine

The useful mental model is a correlation engine:

```text
process identity
  + thread history
  + loaded-image identity
  + handle-access context
  + registry policy state
  + file classification
  + platform profile
  + launch-stage state
  + crash/dump evidence
```

I can prove the sensors and several enforcement paths. The complete scoring or policy-combination layer remains protected.
