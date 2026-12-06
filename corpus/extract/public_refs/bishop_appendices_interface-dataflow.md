# EAC early-boot interface and data-flow forensic report

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Scope and conclusion

This report is limited to read-only, offline memflow analysis of the two sealed guest-physical acquisitions in `eac-memflow-second-20260913T235113Z`. No guest command, hook, launch, replay, or live instrumentation was used.

The recoverable integration path is unusually concrete:

1. **[OBSERVED + DERIVED MEMBER SELECTION]** `EasyAntiCheat_EOS.exe` (PID 9396) retained a 96 MiB pagefile-backed section named `EasyAntiCheat_EOSBin`; the exact non-image `_SEGMENT` union interpretation conditionally selects PID 9396 as `CreatingProcessId`. The historical create call itself was not observed.
2. **[OBSERVED]** the full-path EAC-suffixed process `FortniteClient-Win64-Shipping_EAC_EOS.exe` (PID 2184) held the same section object and the same `EasyAntiCheat_EOSEventGame` event object. This is the process containing the second recovered EOSBin view; it is not the protected PID 8592 process.
3. **[OBSERVED]** the section's committed prefix held an envelope followed by the complete raw `EasyAntiCheat_EOS.sys`, including its PE Security Directory. The two process views were byte-identical and their embedded raw bytes matched all four independent watchdog captures.
4. **[OBSERVED]** PID 2184 and the protected/memflow-skeletal `FortniteClient` (PID 8592) each held a distinct `FILE_OBJECT` to the same `EasyAntiCheat_EOS` device and `EasyAntiCheat_EOSSys` driver object. Both device handles and their access masks were invariant across early and steady acquisitions.
5. **[OBSERVED]** early `EventGame` was unsignaled and had EAC thread 5644 on its wait list; at steady state the same event object was signaled and had no waiter. `EventModule` and `EventDriver` were already signaled at both phases.
6. **[OBSERVED]** EAC, PID 2184, and later PID 8592 held file/device surfaces to ACPI/TPM, CNG, KsecDD, NSI, AFD, certificate stores, named pipes, and the filesystem. **[BOUNDARY]** an open handle proves object reachability and granted rights, not a completed query, its parameters, or returned data.
7. **[OBSERVED]** two valid steady-state IRPs survived in protected PID 8592: an NPFS named-pipe listen and an NTFS directory-change notification on the user's `My` certificate-store directory. Neither targeted the EAC device. No valid EAC-device IRP remained in an ETHREAD list, `DEVICE_OBJECT.CurrentIrp`, or its device queue.

There is no evidence in these two acquisitions of executable-section mutation after relocation normalization: five recovered loaded images matched the raw executable sections byte-for-byte. Four temporal loaded-image snapshots changed only 14 writable `.data` pages and zero executable pages.

## Claim vocabulary

- **[OBSERVED]**: bytes or fields read from the sealed image, or an exact equality/hash over those bytes.
- **[DERIVED]**: deterministic interpretation of observed bytes using the exact-build structure layout or PE format.
- **[INFERRED]**: a lifecycle/data-flow explanation that fits the observations but is not itself stored as a historical record.
- **[UNKNOWN]**: not retained in the sampled state or outside the resolver's coverage.

## Evidence set and acquisition boundary

| Phase | Physical image | Acquisition-metadata SHA-256 | Size | Failed pages | Filesystem mtime (UTC) |
|---|---|---:|---:|---:|---|
| early/raw-complete | `physical-raw-complete/guest-physical.raw` | `4b8fc07340473e6148d1032d5e388fa2c80de646b01c9edb984f667ab292a03a` | 19,327,352,832 | 0 | 2026-09-14 00:00:19.014774 |
| steady-state | `physical-steady-state/guest-physical.raw` | `f6952b001bbd3b1e0762731c8b3cf07173dcef1274e3a2ab60e6ff2c8c8ea13b` | 19,327,352,832 | 0 | 2026-09-14 00:03:05.462407 |

**[OBSERVED]** the collector was armed at `2026-09-13T23:58:24Z`, the raw-complete marker was observed at `23:59:47Z`, and acquisition stopped/completed at `2026-09-14T00:04:29Z`.

**[BOUNDARY]** each physical image is a sequential sweep of the guest-physical address space, not an atomic VM snapshot. The file mtime gives ordering, not one exact guest instruction boundary. Pointer/value invariance across both sweeps therefore carries more weight than a transient single-list field. The two invalid steady System-thread IRP-list targets discussed below are treated as torn/inconsistent candidates for this reason.

Build-matched offsets came from the live kernel's CodeView GUID `BEA4BE7B-19EE-F0C9-7610-A5ECE65CAE0C`, image age 1, and the corresponding stripped Microsoft public PDB type graph. The public PDB has Info-stream age 6 and DBI-stream age 1; the GUID and DBI age match the image, while the Info age satisfies the public-PDB validation rule of being at least the image age. The complete field ledger is `ledgers/symbol-offsets.json`; raw identity, age, and type-record evidence is in `ledgers/io-stack-layout-pdb.json`.

## Process roles: keep the two Fortnite identities separate

| Role in this evidence | PID | EPROCESS | memflow name/path visibility | Early state | Steady state |
|---|---:|---:|---|---|---|
| EAC service | 9396 | `KVA-0038` | `EasyAntiCheat_EOS.exe`, full path visible | 449 handles; 10 active / 11 linked threads | 398 handles; 3 active / 4 linked threads |
| Full-path EAC-suffixed wrapper/launcher-side process | 2184 | `KVA-0039` | `FortniteClient-Win64-Shipping_EAC_EOS.exe`, full path visible | 431 handles; 11 active / 12 linked threads | 431 handles; 7 active / 8 linked threads |
| Protected game process | 8592 | `KVA-0040` | skeletal `FortniteClient`; empty path/command line; DTB `PA-0004` yielded no memflow modules or ranges | 2 handles; 1 active / 2 linked threads | 6,672 handles; 153 active / 159 linked threads |

**[OBSERVED]** kernel object-table and ETHREAD evidence for PID 8592 remained readable even though its protected address space did not. **[BOUNDARY]** this permits kernel-object claims for PID 8592, but no PID-8592 user-space mapping, module, or EOSBin-view claim.

The linked-thread count exceeded `EPROCESS.ActiveThreads` in every process/phase. **[DERIVED]** this is a list-versus-counter state difference during a sequential sweep; it is not sufficient by itself to identify the extra linked entries as hidden or malicious.

## Named-object synchronization and exact linkage

### Invariant handles

| Owning process | Handle | Type/name | Object body | Access | Early -> steady |
|---|---:|---|---:|---:|---|
| EAC PID 9396 | `0x2d8` | Section `EasyAntiCheat_EOSBin` | `KVA-0041` | `0xf0007` | exact invariant |
| PID 2184 | `0x6d4` | Section `EasyAntiCheat_EOSBin` | `KVA-0041` | `0x6` | exact invariant |
| EAC PID 9396 | `0x2dc` | Event `EasyAntiCheat_EOSEventModule` | `KVA-0042` | `0x1f0003` | exact invariant |
| EAC PID 9396 | `0x2e0` | Event `EasyAntiCheat_EOSEventDriver` | `KVA-0043` | `0x1f0003` | exact invariant |
| EAC PID 9396 | `0x2e4` | Event `EasyAntiCheat_EOSEventGame` | `KVA-0044` | `0x1f0003` | exact invariant |
| PID 2184 | `0x6d0` | Event `EasyAntiCheat_EOSEventGame` | `KVA-0044` | `0x100002` | exact invariant |
| PID 2184 | `0x1e4` | Semaphore `EasyAntiCheatLauncherSemaphore` | `KVA-0045` | `0x1f0003` | exact invariant |

**[DERIVED]** the section rights decode as:

- EAC `0xf0007`: standard object rights plus `SECTION_QUERY`, `SECTION_MAP_WRITE`, and `SECTION_MAP_READ`.
- PID 2184 `0x6`: `SECTION_MAP_WRITE` and `SECTION_MAP_READ`.

The exact shared body pointers prove that the EAC and PID-2184 handles refer to the same kernel section and event, not merely same-named objects.

### Event state transition

| Event | Early | Steady |
|---|---|---|
| `EventModule` body `KVA-0042` | signal state 1; empty wait list | signal state 1; empty wait list |
| `EventDriver` body `KVA-0043` | signal state 1; empty wait list | signal state 1; empty wait list |
| `EventGame` body `KVA-0044` | signal state 0; one waiter | signal state 1; empty wait list |

The early `EventGame` wait entry is exact:

- `KWAIT_BLOCK`: `KVA-0046`
- `ETHREAD`: `KVA-0047`; PID 9396; TID 5644
- wait type 1; block state 4; wait key 2
- wait object's body: `KVA-0044`, equal to both processes' `EventGame` body
- thread start: `ntdll.dll+0x8c510`; Win32 start: `sechost.dll+0x1e2b0`; trap RIP: `wow64cpu.dll+0x1f83`

**[INFERRED, high confidence]** the observed ordering is consistent with EAC having completed its module and driver stages, then waiting for the PID-2184/game-stage handshake; the steady sweep captures that final event signaled. The event names and transition do not expose the code path that signaled them.

## EOSBin section graph and recovered content

### Kernel object graph

**[OBSERVED]** both section handles resolve to one graph:

```text
SECTION KVA-0041, Size 0x6000000 (96 MiB)
  -> CONTROL_AREA KVA-0048
       SectionRefs 1, PfnRefs 0, MappedViews 2, UserRefs 3
       FilePointer 0x0
       -> SEGMENT KVA-0049
            TotalPtes 0x6000, Size 0x6000000
            u1 raw 0x24b4 -> CreatingProcessId 9396
            u2 raw 0x45a0000 -> FirstMappedVa 0x45a0000
            PrototypePte KVA-0050
```

**[EXACT STRUCTURE, DERIVED MEMBER SELECTION]** the matched public PDB defines `SEGMENT.u1` at `+0x30` as the `ImageCommitment/CreatingProcessId` union and `SEGMENT.u2` at `+0x38` as the `ImageInformation/FirstMappedVa` union. The resolver preserves both raw values. Here `_MMSECTION_FLAGS.Image=0` and `CONTROL_AREA.FilePointer=0`, so it selects the non-image, null-file-pointer members rather than naming the unions unconditionally.

The two matching VADs are:

- EAC PID 9396: `0x45a0000..0xa59ffff`, full 96 MiB reserve.
- PID 2184: `0x1e8b0100000..0x1e8b60fffff`, full 96 MiB reserve.

**[DERIVED]** the null `CONTROL_AREA.FilePointer`, two mapped views, and matching segment support a pagefile-backed shared-memory classification. There is no file-backed section path to recover from this control area.

### Exact content recovery

The offline memory-map walker found a readable/writable, non-executable committed prefix of `0x2a99000` bytes in each view:

- EAC: `0x45a0000..0x7038fff`
- PID 2184: `0x1e8b0100000..0x1e8b2b98fff`

Both recovered view files have SHA-256 `3f1f4f15421ae324849ba4856ce4eaf4c606f42edac3a3775168bc699111b6ae`.

At view offset `0x18`, the envelope records raw length `0x2a98e98`; raw PE bytes begin at `0x1c`, followed by 332 trailing bytes in the committed view. The embedded raw PE is:

- SHA-256: `020d5da6b881408ced33be09b92dc45e12e641b8b3c91f3a327429e5027fef74`
- machine `0x8664`, PE32+ `0x20b`, timestamp `0x6a9054fa`
- 9 sections, preferred image base `0x140000000`
- `SizeOfImage 0x2ae7000`, entry RVA `0x2594f8`
- Security Directory file offset `0x2a93c00`, size `0x5298`, end `0x2a98e98` -- exactly the recorded raw length

**[OBSERVED]** the EAC and PID-2184 embedded raw bytes are identical, all four watchdog raw captures are identical, and the offline raw hash equals the watchdog hash. This ties the named shared section directly to the exact loaded kernel image identity without reconstructing a file from sparse pages.

**[BOUNDARY]** only the `0x2a99000` readable committed prefix was copied. The remainder of the 96 MiB reserve was not claimed as resident content.

## Driver device interface

### Two independent file handles, one device

| Process | Handle | FILE_OBJECT | Access | DEVICE_OBJECT | DRIVER_OBJECT | Stability |
|---|---:|---:|---:|---:|---:|---|
| PID 2184 full-path EAC-suffixed process | `0x6d8` | `KVA-0051` | `0x12019f` | `KVA-0052` | `KVA-0053` | exact invariant |
| PID 8592 protected `FortniteClient` | `0x8` | `KVA-0054` | `0x12019f` | `KVA-0052` | `KVA-0053` | exact invariant |

**[OBSERVED]** the two `FILE_OBJECT` bodies are distinct, while both point to the same named device `EasyAntiCheat_EOS` and driver `\Driver\EasyAntiCheat_EOSSys`. The PID-8592 device handle already existed when that process had only two allocated handles, making it the earliest recoverable protected-process integration object.

The common device and driver fields are:

- device type 34 (`FILE_DEVICE_UNKNOWN`), flags `0x40` (`DO_DEVICE_HAS_NAME`), characteristics `0x100` (`FILE_DEVICE_SECURE_OPEN`), stack size 1, no attached device
- driver base `KVA-0055`, size `0x2ae7000`
- `DriverInit KVA-0056` = EAC RVA `0x2594f8`
- `IRP_MJ_DEVICE_CONTROL KVA-0057` = EAC RVA `0xccaaf`
- `IRP_MJ_INTERNAL_DEVICE_CONTROL KVA-0058` = `ntoskrnl.exe+0x3ab220`
- `DriverUnload KVA-0059` = `FLTMGR.SYS+0x510c0`

**[DERIVED]** access `0x12019f` includes synchronization/read-control plus file read, write, append, EA, and attribute rights. **[BOUNDARY]** this is the granted file-object mask, not an IOCTL allow-list.

**[INFERRED, moderate confidence]** a `DriverUnload` target inside FLTMGR is consistent with filter-manager registration replacing/wrapping the unload path. This runtime resolver did not enumerate private `_FLT_FILTER` or `_FLT_INSTANCE` objects. The separate static Phase-2 analysis has since recovered an exact `FLT_REGISTRATION` at EAC RVA `0x2ea4a0`, with CREATE, SET_INFORMATION, and ACQUIRE_FOR_SECTION_SYNCHRONIZATION pre-operation registrations; that static structure strengthens the minifilter-registration interpretation but does not fill the missing live `_FLT_FILTER`/instance graph.

## File, network, ACPI/TPM, and crypto surfaces

### Early inventory across all three processes

The resolver retained 26 File handles: 13 in EAC, 12 in PID 2184, and the single EAC-device handle in PID 8592. Categories were:

| Category | Count |
|---|---:|
| ACPI/TPM stack | 1 |
| EAC driver device | 2 |
| EAC log files | 2 |
| filesystem/volume | 8 |
| CNG/KsecDD crypto devices | 6 |
| AFD/NSI network surfaces | 4 |
| Null device | 3 |

High-value exact rows:

- EAC handle `0x2b8`, access `0x12019f`, `FILE_OBJECT KVA-0060` -> ACPI device `KVA-0061` named `00000019` -> attached TPM device `KVA-0062`.
- EAC KsecDD handles `0x34c` (`0x100003`) and `0x62c` (`0x100001`); CNG handle `0x358` (`0x100001`).
- EAC NSI handle `0x3cc` (`0x100080`) and AFD `\Endpoint` handle `0x51c` (`0x16019f`).
- PID 2184 CNG handle `0x298`; KsecDD handles `0x334`/`0x380`; AFD `\AsyncConnectHlp` `0x3c4`; NSI `0x3e0`; EAC device `0x6d8`.
- EAC log `\Windows\SysWOW64\config\systemprofile\AppData\Roaming\EasyAntiCheat\service.log`, handle `0x288`, with non-null shared-cache and image-section objects.
- PID 2184 log `\Users\<redacted:class=user_profile_path_component,length=5>\AppData\Roaming\EasyAntiCheat\prod-fn\<redacted:class=high_entropy_id,length=32>\anticheatlauncher.log`, handle `0x26c`, with non-null shared-cache and image-section objects.

The volume-attached stack reachable from those file objects is exact: `volmgr -> fvevol -> iorate -> volume -> volsnap`. This establishes the reachable device chain, not which layer completed a historical request.

### Steady protected-process expansion

**[OBSERVED]** PID 8592 expanded from 2 to 6,672 allocated handles and from 1 to 150 File handles while retaining exact device handle `0x8`. Its 150 steady File handles resolve by direct driver to:

- `volmgr`: 117
- `AFD`: 12
- `Npfs`: 9
- `DeviceApi`: 6
- `KSecDD`: 2
- `CNG`, `EasyAntiCheat_EOSSys`, `nsiproxy`, and `pcw`: 1 each

**[OBSERVED]** EAC's early AFD `\Endpoint` handle `0x51c` was closed by steady state; the rest of the EAC/PID-2184 high-value file graph remained stable. **[INFERRED, moderate confidence]** closure of that AFD endpoint and the two EAC Winsock catalog keys below is consistent with completion of an early network/bootstrap phase. Peer addresses, DNS names, TLS material, request bytes, and responses are not encoded in the retained handle graph.

**[OBSERVED + ABI-DERIVED]** the corrected v5 handle-rooted AFD parse recovers an early service-owned endpoint with signature `0xafd2`, state `4`, flags `0x100`, and a stable `AF_INET` remote structure on port `443`; the exact peer bytes remain sealed in the restricted ledger. The same early image has one PID-2184 wrapper endpoint with no remote pointer. At steady state, 13 handle-rooted endpoints are admitted: one PID-2184 wrapper endpoint and 12 PID-8592 protected-game endpoints. Both global-list walks fail node/backlink validation, so their zero global-list count is not absence evidence and the admitted handle-rooted set is not a system-wide endpoint census.

**[UNKNOWN]** the exact ACPI/TPM method, CNG/KsecDD operation, AFD initiating call, connect/send completion, packets, payloads, DNS/TLS behavior, and returned data: no matching valid in-flight IRP survived.

## Registry KCB names

All resolver-visible `CM_KEY_BODY -> CM_KEY_CONTROL_BLOCK -> NameBlock` parent chains resolved. The ledger preserves both:

- `raw_parent_components`: exact recursive KCB names as stored, including duplicated hive-root naming where present;
- `full_path`: a deterministic canonical collapse to `\REGISTRY\...`.

Counts:

| Phase/process | Resolved Key handles |
|---|---:|
| early EAC PID 9396 | 53 |
| early PID 2184 | 47 |
| early PID 8592 | 0 |
| steady EAC PID 9396 | 51 |
| steady PID 2184 | 47 |
| steady PID 8592 | 97 |

The early-to-steady total is 100 -> 195: 97 PID-8592 additions and two EAC removals. The two removed EAC KCBs are exact:

- handle `0x388`, body `KVA-0063`, KCB `KVA-0064`, access `0xf003f`: `\REGISTRY\MACHINE\SYSTEM\CONTROLSET001\SERVICES\WINSOCK2\PARAMETERS\PROTOCOL_CATALOG9`
- handle `0x390`, body `KVA-0065`, KCB `KVA-0066`, access `0xf003f`: `\REGISTRY\MACHINE\SYSTEM\CONTROLSET001\SERVICES\WINSOCK2\PARAMETERS\NAMESPACE_CATALOG5`

Other directly observed families include:

- EAC: Image File Execution Options, TCPIP/TCPIP6 interface roots, Cryptography OID configuration, Crypt32, machine/default-user certificate stores, policies, NLS, Explorer folder descriptions.
- steady PID 8592: Winsock catalogs, TCPIP/TCPIP6 interface roots, Internet Settings/policies, machine and user certificate stores (`Root`, `AuthRoot`, `CA`, `Trust`, `Disallowed`, `TrustedPeople`, `SmartCardRoot`, `My`), Cryptography OID configuration, audio MMDevices, WindowsRuntime, MediaFoundation, and package-deployment keys.

**[BOUNDARY]** KCB existence plus access rights shows a live registry surface. It does not prove a particular value was read or set, preserve the value returned, or establish that EAC rather than a linked Windows library opened the key.

## Threads, stacks, and retained IRPs

### Thread inventory and EAC range attribution

The resolver walked all linked ETHREAD lists with exact start, Win32-start, trap-frame, stack-bound, state, wait-reason, and IRP-list fields. It also walked 216 System threads early and 220 steady.

- No System thread had an exact `StartAddress`, `Win32StartAddress`, or trap RIP inside the EAC module in either acquisition.
- Raw aligned qwords within active `KernelStack..StackBase` storage fell inside EAC's declared module range on 15 System threads early and 18 steady.
- **[BOUNDARY]** these are address-range candidates, not unwind-proven return addresses. They may include arguments, data pointers, or stale-but-still-active stack storage. They must not be promoted to “EAC-owned system threads.”

The complete per-thread candidates and exact RVAs are in `ledgers/threads-irps.json`.

### Two valid protected-process IRPs at steady state

**[OBSERVED]** PID 8592 TID 6728 (`ETHREAD KVA-0067`) retained IRP `KVA-0068`:

- valid type 6, size `0x160`, requestor mode 1, one-entry complete IRP list
- original file `[redacted account-derived pipe component]\Fortnite`
- current major `IRP_MJ_FILE_SYSTEM_CONTROL`
- exact current-stack `FsControlCode 0x110008`, which decodes to `FSCTL_PIPE_LISTEN`; `Type3InputBuffer` at `+0x20` is null
- device stack NPFS `NamedPipe` -> attached FLTMGR device
- one raw active-stack candidate at EAC RVA `0x15a05d`

**[OBSERVED]** PID 8592 TID 7092 (`ETHREAD KVA-0069`) retained IRP `KVA-0070`:

- valid type 6, size `0x508`, requestor mode 1, one-entry complete IRP list
- original file `\Users\<redacted:class=user_profile_path_component,length=5>\AppData\Roaming\Microsoft\SystemCertificates\My`
- current major/minor `IRP_MJ_DIRECTORY_CONTROL / 2`
- **[DERIVED]** minor 2 is `IRP_MN_NOTIFY_CHANGE_DIRECTORY`; output length `0x20`; completion filter `0x1b`, requesting file-name, directory-name, size, and last-write changes
- device stack NTFS -> attached FLTMGR device
- one raw active-stack candidate at EAC RVA `0x15a05d`

Neither IRP's current device stack contains the EAC device or driver. **[BOUNDARY]** the identical raw EAC-range qword on both threads is not enough to claim EAC issued either IRP.

### EAC-device queue and invalid System-list candidates

- EAC `DEVICE_OBJECT.CurrentIrp` was null at both phases.
- Its `KDEVICE_QUEUE` walked complete with zero entries at both phases.
- EAC, PID 2184, and early PID 8592 ETHREAD IRP lists contained no valid entry.
- Two steady System threads with raw EAC-range stack candidates had one list target each, but both targets failed `_IRP.Type == 6` / size validation. They are retained as inconsistent/torn candidates and are not counted as IRPs.

**[UNKNOWN]** completed EAC IOCTLs, requests between physical sweeps, and historical IRP stack locations are not recoverable from empty/current lists.

## FLTMGR/minifilter evidence

**[OBSERVED]** FLTMGR attached-device objects are present above both NPFS and NTFS in the two valid PID-8592 IRPs. **[OBSERVED]** the EAC `DRIVER_OBJECT.DriverUnload` pointer resolves into FLTMGR. **[INFERRED]** together these are consistent with normal Filter Manager participation and EAC filter registration. **[CORRELATED STATIC EVIDENCE]** the separately recovered exact `FLT_REGISTRATION` at EAC RVA `0x2ea4a0` registers CREATE, SET_INFORMATION, and ACQUIRE_FOR_SECTION_SYNCHRONIZATION pre-operations.

**[UNKNOWN]** the private `_FLT_FILTER`, `_FLT_INSTANCE`, altitude, operation-registration table, and callback-data history were not enumerated by this resolver. The presence of a FLTMGR device in an IRP stack does not identify which registered minifilter, if any, processed that request.

## Exact image correlation and mutation boundary

The shared-section raw image is the same exact file used for raw-to-loaded normalization. `analysis/second_capture/raw-loaded-comparison.json` compares five loaded images after applying 6,015 relocation entries:

- `.text`, both unnamed executable sections, `.rsrc`, `.reloc`, `.pdata`, and the other immutable section match the raw mapped bytes across all five images.
- `.text` normalized SHA-256 is `fab345a8f621e95647a41485c7abe7820a06636fba9e58af86c417a6503609f9` in every image.
- `analysis/second_capture/live-phase-diff.json` compares four complete loaded-memory phases and finds 14 changed pages, all writable `.data`; executable changed pages: 0.

**[DERIVED]** this is strong integrity evidence for the observed loaded executable ranges and exact raw identity. **[BOUNDARY]** it does not prove that no transient patch existed between captures, nor does it validate pages outside the declared PE image.

## Defensible findings

1. **High confidence -- staged raw driver transfer.** Exact same section body, two mapped views, creator PID 9396, full raw file including signature, matching independent hashes, and named synchronization objects jointly establish a raw driver staging/transfer channel between EAC and PID 2184.
2. **High confidence -- two client-side device connections.** PID 2184 and protected PID 8592 own distinct file objects to the same EAC device/driver, both stable across phases. PID 8592's handle exists before its main handle table and thread population expands.
3. **High confidence -- observable lifecycle boundary.** Module/driver events are already signaled; `EventGame` changes from unsignaled with an EAC waiter to signaled without one; PID 8592 concurrently grows from skeletal to full process state.
4. **High confidence -- executable integrity across sampled phases.** All normalized executable sections match exact raw bytes; only writable `.data` pages vary.
5. **High confidence -- stored AFD endpoint state and ownership.** The early service endpoint contains an exact stable `AF_INET`/443 remote structure, while corrected role labels separate the full-path PID-2184 EAC wrapper from the truncated-name protected PID 8592. The peer value is retained only in restricted evidence.
6. **Moderate confidence -- early networking/bootstrap completion.** EAC's AFD endpoint and two Winsock catalog KCB handles disappear by steady state. This is a lifecycle inference, not traffic reconstruction.
7. **Moderate confidence -- Filter Manager registration.** EAC's unload pointer is in FLTMGR and FLTMGR attached devices occur in recoverable file IRPs; private filter identity/altitude remains unenumerated.
8. **Reliability boundary -- no historical operation census.** Handle rights, callbacks, empty queues, and open KCBs cannot yield every past query or response. The report therefore separates interfaces that were reachable from operations that were actually retained in-flight.

## Coverage and unresolved blockers

| Requested surface | Result | Confidence / boundary |
|---|---|---|
| EAC/PID-2184/PID-8592 handle tables | all three phases/tables incorporated | observed; PID 8592 address space still inaccessible |
| named section/events | exact body/access/state/waiter graph | observed, phase-invariant except EventGame signal state |
| exact driver device handles/access | both PID 2184 `0x6d8` and PID 8592 `0x8` | observed and phase-invariant |
| section/control-area backing | full SECTION/CA/SEGMENT/VAD graph | observed plus pagefile-backed classification derived |
| section content | both committed views and complete embedded raw PE | exact bytes and hashes |
| registry KCB full names | 100 early and 195 steady key handles | all resolved; operations/values unknown |
| ACPI/TPM/CNG/KsecDD/network surfaces | file objects, access, device stacks | observed; completed calls/results unknown |
| EAC-relevant IRPs | two valid protected-process file IRPs; none to EAC device | exact retained state; history absent |
| thread starts/stacks | all target ETHREADs; System starts and raw range candidates | starts exact; stack candidates not unwound |
| file/minifilter objects | FILE_OBJECT/SectionObjectPointers/device chains; FLTMGR attachments | private FLT globals not enumerated |
| PID 8592 memory modules/mappings | no memflow ranges/modules | blocked by protected/skeletal DTB |
| network peers/payloads | exact early service `AF_INET`/443 stored remote structure; wrapper/protected endpoint ownership corrected | peer bytes restricted; connect/send completion, payloads, DNS/TLS, and initiating call unknown; global lists torn |
| completed IOCTL/ACPI/CNG results | not retained without an in-flight IRP | unknown |

The machine-readable status ledger is `ledgers/coverage.json`; corrected AFD process-role supersedence, handle-rooted counts, admitted records, and torn-list boundaries are in `ledgers/afd-endpoint-supersedence-v5.json`.

## Artifacts and reproduction

Primary artifacts:

- `ledgers/phase-timeline.json`: ordered acquisition metadata and non-atomicity boundary
- `ledgers/object-linkage.json`: named handles, exact cross-process bodies, event states/waiters, invariance
- `ledgers/protected-game.json`: PID-8592 object-table lifecycle and invariant EAC device handle
- `ledgers/sections.json`: SECTION/CONTROL_AREA/SEGMENT/VAD graph, PE metadata, hashes
- `ledgers/registry-keys.json`: every resolved KCB path and access mask
- `ledgers/file-surfaces.json`: every resolved File handle, SectionObjectPointers, and attached device stack
- `ledgers/threads-irps.json`: target/System thread evidence, valid and invalid IRP-list rows, derived operation names
- `ledgers/symbol-offsets.json`: build-matched field offsets and complete public-PDB age provenance
- `ledgers/io-stack-layout-pdb.json`: live CodeView identity, public-PDB type records, aligned union offsets, and validation predicates
- `ledgers/artifact-hashes.json`: SHA-256 ledger of source and derived artifacts
- `section-view-eac.bin` and `section-view-game.bin`: exact committed shared-section views

Read-only resolver invocation shape:

```text
offline_interface_resolver <guest-physical.raw> \
  <handles-eac.json> <handles-game.json> <handles-protected-game.json> \
  <output.json>
```

The resolver is `<private-analysis>/memflow-process-dump/src/bin/offline_interface_resolver.rs`; compact ledgers are regenerated by `analysis/physical-early-interface/derive_interface_ledgers.py` with the local restricted source-page map supplied through `--restricted-source-map`. Public section ledgers retain stable source-page ordinals and content-group predicates while withholding raw page digests. All acquisition inputs are ordinary sealed files, and the physical images are opened read-only by memflow's file connector.
