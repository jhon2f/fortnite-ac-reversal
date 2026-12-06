# EAC kernel runtime and integration report

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

> **Historical broad-pass warning.** This report preserves the first complete kernel survey, including hypotheses later corrected. For current semantics, the focused process/thread/image, object-access, device-namespace, name-policy, and callback-family appendices take precedence.

Capture authority: `<private-capture-01>`

This report is a read-only reduction of the sealed, host-side memflow capture. It covers linked-module lifecycle, the recovered resident image, Windows kernel objects, dispatch pointers, the three surveyed Ps callback arrays, System-process thread starts, page-table permissions, and outside-module executable mappings. It does not convert sampled states into an execution trace.

## Confidence language

- **Observed**: directly present in a sealed file or derived arithmetically from directly captured bytes/addresses.
- **Strongly inferred**: one explanation is well supported by multiple observed facts, but the decisive structure or event was not captured.
- **Tentative**: correlation exists, but attribution is not established.
- **Unknown**: the collector did not acquire the surface required to decide the claim.

Every conclusion below uses one of those labels. An absence means only “not present in the enumerated structure at that sample,” never “could not have existed between samples.”

## Executive findings

1. **Observed:** a single valid module, `EasyAntiCheat_EOS.sys`, appeared at `2026-09-13T23:23:04.649Z`, linked at `KVA-0001` with size `0x2ae7000` (44,986,368 bytes). It was present in the live survey and absent from the final linked-module survey.
2. **Observed:** the live survey recovered all 44,986,368 resident bytes with SHA-256 `cfc623de01a9c436c239c56a016d936a9070cdd2432596c06f75a3d88ae68081`. This is a loaded-memory layout, not an authenticated copy of the disk file.
3. **Observed:** the live kernel state added exactly one named EAC driver object, one named EAC device object, and three EAC callbacks—process, thread, and image. All three object/callback sets returned byte-for-byte to their detected-survey state in the final survey.
4. **Observed:** only `IRP_MJ_CREATE`, `IRP_MJ_CLOSE`, and `IRP_MJ_DEVICE_CONTROL` point into EAC. The other 25 slots share the kernel invalid-request routine, which completes the IRP with `STATUS_INVALID_DEVICE_REQUEST` (`0xc0000010`).
5. **Observed:** no surveyed System-process thread began directly inside EAC, and no captured EAC driver, callback, or thread-start pointer fell outside a linked module. This is useful negative evidence over the surveyed fields, not proof that no worker, DPC, timer, stack frame, or transient code existed.
6. **Observed:** 43,864,064 of 44,986,368 image bytes (97.505235%) were simultaneously executable and writeable in the live page-table sample. This is a consequential hardening condition; it is not, by itself, evidence of exploitation.
7. **Tentative:** a live-only executable/writeable 4 KiB mapping at `KVA-0002`, exactly `0x2000` after EAC’s image end, contains executable register/return thunks. Proximity is exact, but no captured pointer or literal reference attributes the page to EAC.
8. **Observed + strongly inferred provenance:** the `kernel-survey-final` directory is composite. An EAC image file written at `23:28:16.960Z` remains in its `kernel-images` subdirectory, while the later final JSON written from `23:28:23.904Z` onward says EAC was absent and does not list that image. The survey implementation does not clear an existing output directory. Therefore the orphan image is earlier-pass evidence, not proof EAC remained linked in the final snapshot. The invocation path for the earlier pass is unknown from the sealed capture.

## Capture integrity and acquisition boundary

### Integrity

- **Observed:** the capture was armed at `2026-09-13T23:22:27Z`, stopped at `2026-09-13T23:28:32Z`, and contains 46,405 SHA-256 manifest entries.
- **Observed:** `sha256sum -c --quiet SHA256SUMS` completed successfully for the full capture during this analysis.
- **Observed:** the acquisition mode in `session.json` (`private evidence: <private-capture-01>/session.json`) is “host-only memflow KVM to Win32”; guest commands and guest agents are false.
- **Observed:** `kernel-module-watch/errors.jsonl` (`private evidence: <private-capture-01>/kernel-module-watch/errors.jsonl`) is empty.

### What the watchdog actually measured

- Module-link sampling interval: **25 ms**.
- Baseline module records: **162**, of which 161 were valid named/nonzero records and one was a nameless size-zero parser record.
- Module event records: **114**: 58 `appeared`, 56 `disappeared`.
- **Observed:** 113/114 events concern the changing nameless size-zero record. They are enumeration noise, not 113 real driver loads/unloads.
- **Observed:** the sole valid named event is the EAC appearance. No EAC disappearance event exists.
- **Unknown:** exact unload time. It is bracketed by the earlier EAC image at `23:28:16.960Z` and the EAC-absent final module list at `23:28:23.904Z`, but those are not a watcher disappearance event.

The earlier `eac-detected-utc.txt` (`private evidence: <private-capture-01>/eac-detected-utc.txt`) marker contains `2026-09-13T23:23:03Z`. It is not the driver-load time: the detected module list written at `23:23:04.265Z` still lacks EAC, and the module watcher first observes EAC at `23:23:04.649Z`. The marker reflects the broader selector trigger, not a linked-kernel-module observation.

## Snapshot distinction and exact lifecycle

| UTC | Evidence | EAC state | Confidence |
|---|---|---|---|
| 23:22:27.378 | `kernel-module-watch/session.json` | watchdog started | Observed |
| 23:23:03 | `eac-detected-utc.txt` | broader selector detected; not yet proof of driver load | Observed marker; interpretation strongly inferred |
| 23:23:04.265 | detected `kernel-modules.json` | absent from 161 valid linked modules | Observed |
| 23:23:04.649 | module event sequence 1485, elapsed 37,266 ms | appeared at `KVA-0001`, size `0x2ae7000` | Observed |
| 23:23:59.942 | live `kernel-modules.json` | present | Observed |
| 23:24:09.876 | live loaded image mtime | complete resident image acquired | Observed |
| 23:28:16.960 | orphan image under `kernel-survey-final/kernel-images` | EAC bytes readable in an earlier pass | Observed bytes; pass provenance strongly inferred |
| 23:28:23.904 | final `kernel-modules.json` | absent | Observed |
| 23:28:32 | `stopped-utc.txt` | capture sealed | Observed |

Phase counts:

| Surface | Detected | Live | Final | EAC delta |
|---|---:|---:|---:|---|
| module records / valid records | 162 / 161 | 163 / 162 | 162 / 161 | absent → present → absent |
| driver objects | 116 | 117 | 116 | +1 then removed |
| device objects | 168 | 169 | 168 | +1 then removed |
| surveyed callbacks | 13 | 16 | 13 | +3 then removed |
| System-process threads | 190 | 207 | 190 | churn; no direct EAC start |
| unlinked driver objects by collector rule | 0 | 0 | 0 | none enumerated |
| drivers with pointers outside linked modules | 0 | 0 | 0 | none enumerated |
| callbacks outside linked modules | 0 | 0 | 0 | none enumerated |

The valid detected and final module tuples `(name, path, base, size)` are identical. The raw module JSON is not byte-identical because the invalid nameless record’s low base changed. In contrast, these detected/final artifacts are byte-identical:

- `driver-objects.json`: `f0108eb7cb21ad780f4fbb7a355d1c7790a1e1d8576c326cf30ad69e4bebb7e6`
- `device-objects.json`: `df7e44efada9c561297b8938f47a5a4ca2cf134eea0fc2cb6461279419e3c528`
- `kernel-callbacks.json`: `f92a1268452f6f28c4bb9aae34c046e82be8eaed2a63cb295ae03c496372b033`

That is strong sampled-state evidence of object and surveyed callback cleanup after unload.

### Why the final directory must not be read as one instantaneous snapshot

The orphan file `KVA-0003-EasyAntiCheat_EOS.sys-2ae7000.loaded.bin` (`private evidence: <private-capture-01>/kernel-survey-final/kernel-images/KVA-0003-EasyAntiCheat_EOS.sys-2ae7000.loaded.bin`) was written 6.944 seconds before the final module list. The later `kernel-image-analysis.json` (`private evidence: <private-capture-01>/kernel-survey-final/kernel-image-analysis.json`) does not list EAC. The implementation writes `kernel-modules.json` near the start of a survey and image files near the end, so that ordering cannot come from the same survey pass. It also calls `create_dir_all` without clearing old files. At least one earlier pass therefore wrote the orphan file before the later post-unload pass overwrote the JSON. The sealed capture does not preserve the earlier invocation record, so its cause is **unknown**.

## Exact module and image identity

### Linked-module identity

- Name: `EasyAntiCheat_EOS.sys`
- Kernel path: `\??\C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`
- module-list entry address / `DriverSection`: `KVA-0004`
- load base: `KVA-0001`
- size and image end: `0x2ae7000` bytes, end-exclusive `KVA-0005`
- architecture from memflow: `X86(64, false)`

### Complete live resident image

Evidence: `kernel-survey-live/...loaded.bin` (`private evidence: <private-capture-01>/kernel-survey-live/kernel-images/KVA-0003-EasyAntiCheat_EOS.sys-2ae7000.loaded.bin`)

- bytes requested/read: 44,986,368 / 44,986,368
- unreadable pages: 0
- SHA-256: `cfc623de01a9c436c239c56a016d936a9070cdd2432596c06f75a3d88ae68081`
- PE format / machine: PE32+ / `0x8664` x86-64 native subsystem (`1`)
- preferred image base: `KVA-0001`, equal to captured load base
- `SizeOfImage`: `0x2ae7000`
- entry RVA / VA: `0x2594f8` / `KVA-0006`
- COFF timestamp: `1787843834` → `2026-08-27T15:17:14Z`
- checksum: `0x2a9a3f1`
- DLL characteristics: `0x01e0` (high-entropy VA, dynamic base, force integrity, NX-compatible bits)
- RSDS at RVA `0x2f4cd0`: GUID `79f520b6-91fd-c8e0-4c4c-44205044422e`, age 1, PDB basename `Core.pdb`

PE section table as captured in loaded-memory layout:

| Index | Name | VA | Virtual size | Characteristics |
|---:|---|---:|---:|---:|
| 0 | `.text` | `0x1000` | `0x258524` | `0x68000020` |
| 1 | `.rdata` | `0x25a000` | `0xa2628` | `0x48000040` |
| 2 | `.data` | `0x2fd000` | `0x50bd0` | `0xc8000040` |
| 3 | unnamed | `0x34e000` | `0x7818` | `0x48000040` |
| 4 | `.rsrc` | `0x356000` | `0x330` | `0x48000040` |
| 5 | `.reloc` | `0x357000` | `0x2ffc` | `0x42000040` |
| 6 | unnamed | `0x35a000` | `0x7a00` | `0x68000020` |
| 7 | unnamed | `0x362000` | `0x2774000` | `0x68000000` |
| 8 | `.pdata` | `0x2ad6000` | `0x11000` | `0x48000000` |

The enormous executable unnamed section and entry/callback/dispatch trampolines into it are direct protection/obfuscation indicators. They do not disclose runtime intent without reconstruction or tracing.

### Embedded version claims

The following UTF-16 strings are observed in the resource region:

| RVA | Embedded value |
|---:|---|
| `0x356118` | `EasyAntiCheat Oy` |
| `0x356160` | `Copyright Epic Games, Inc. All Rights Reserved.` |
| `0x3561e0` | `Easy Anti-Cheat (EOS)` |
| `0x356230` | `3.2.0` |
| `0x356264` | `Easy Anti-Cheat (EOS) driver` |
| `0x3562c0` | `EasyAntiCheat_EOS.sys` |

These are **observed embedded claims**, not independently authenticated publisher/version facts. The PE security directory header names file offset `0x2a93c00`, size `0x5298`, but a memory-layout image cannot establish the original on-disk certificate table or Authenticode result. On-disk identity/signature is **unknown**.

### Appearance-time page recovery

The appearance event attempted 10,983 pages:

- read: 58 pages / 237,568 bytes
- unreadable: 10,925 pages
- full image: incomplete
- of the 58 read pages, 57 are byte-identical to the later full live image
- page 765, RVA `0x2fd000`, changed by 223 bytes between appearance and live; this is the non-executable/writeable data range

The page-level capture locators, public source-page ordinals, and exact live-match predicates are in `module-appearance-pages.csv` (`private evidence: analysis/kernel/module-appearance-pages.csv`). Raw page digests and content-addressed blob paths remain in the restricted source mapping. The partial result proves the header and 57 other sampled pages were already resident; it is not a complete load-time version.

### Earlier-pass image under the final directory

- SHA-256: `c97c85dcf8354c2ee0dfadf41c0727ea67fe9a1a9e3b7f23d3b768f94c00c220`
- full length: 44,986,368 bytes
- difference from live: 142 bytes in 11 pages and 28 contiguous runs
- every observed difference lies between RVA `0x2fd758` and `0x34db9b`, inside the sampled non-executable/writeable data span
- no executable-image byte difference was observed between these two complete captures

Exact runs and per-page hashes are in `live-prior-final-diff-runs.csv` (`private evidence: analysis/kernel/live-prior-final-diff-runs.csv`) and `live-prior-final-diff-pages.csv` (`private evidence: analysis/kernel/live-prior-final-diff-pages.csv`). The changed data are consistent with live state mutation or non-atomic acquisition; their semantic owners are **unknown**.

## DRIVER_OBJECT and unload integration

Observed live object fields from `driver-objects.json` (`private evidence: <private-capture-01>/kernel-survey-live/driver-objects.json`):

| Field | Value | Attribution |
|---|---|---|
| object | `KVA-0007` | EAC driver object |
| directory name | `EasyAntiCheat_EOSSys` | `\Driver` directory entry |
| `DriverName` | `\Driver\EasyAntiCheat_EOSSys` | EAC |
| service key | `EasyAntiCheat_EOSSys` | EAC |
| `DriverStart` | `KVA-0001` | EAC base |
| `DriverSize` | `44,986,368` | EAC image size |
| `DriverSection` | `KVA-0004` | exact EAC module-list entry |
| `DriverInit` | `KVA-0006` | EAC + `0x2594f8` |
| `DriverUnload` | `KVA-0008` | `FLTMGR.SYS` + `0x510c0` |
| `DeviceObject` | `KVA-0009` | named EAC device |
| pointers outside linked modules | empty | none in parsed fields |

`DriverUnload` does not point into EAC. It points to a nontrivial FLTMGR routine. The captured prologue saves nonvolatile registers, allocates `0xd0` stack bytes, initializes two 0x48-byte buffers, and continues through FLTMGR globals and ntoskrnl calls. **Strong inference:** Filter Manager owns the unload path, which is consistent with a registered minifilter. This pointer alone does not prove a specific minifilter name, altitude, volume instance, or callback-operation table; those registrations were not enumerated.

## Initialization and protected transition points

All addresses below are exact correlations to the captured live image:

| Role | EAC RVA | VA | First transition |
|---|---:|---:|---|
| `DriverEntry` wrapper | `0x2594f8` | `KVA-0006` | calls `0x2594c8`, then `0xe4cfc` |
| protected initializer | `0xe4cfc` | `KVA-0010` | `E9` to RVA `0x39624d` / VA `KVA-0011` |
| process notify | `0x6787c` | `KVA-0012` | `E9` to RVA `0x3cd7f0` |
| thread notify | `0x67f68` | `KVA-0013` | `E9` to RVA `0x3a372b` |
| image notify | `0x684c6` | `KVA-0014` | `E9` to RVA `0x3bfa3c` |
| create/close dispatch | `0xcca29` | `KVA-0015` | `E9` to RVA `0x420bef` |
| device-control dispatch | `0xccaaf` | `KVA-0016` | `E9` to RVA `0x39e76d` |

Observed `DriverEntry` behavior is narrow and conventional: it preserves the two incoming arguments, calls the RVA `0x2594c8` security-cookie helper, then passes the saved arguments to RVA `0xe4cfc`. The cookie helper reads the global at RVA `0x2fd188`, compares it to zero and `0x2b992ddfa232`, fail-fasts with interrupt `0x29` subcode 6 for an invalid/default cookie, and writes the complemented cookie to RVA `0x2fd190` otherwise. The protected initializer immediately jumps into the large protected executable section. Semantics beyond that transition are **unknown from runtime sampling** and belong to static reconstruction.

## Device object, naming, and attachment evidence

Observed live object from `device-objects.json` (`private evidence: <private-capture-01>/kernel-survey-live/device-objects.json`):

| Field | Value | Meaning |
|---|---:|---|
| object | `KVA-0009` | EAC `DEVICE_OBJECT` |
| `\Device` directory name | `EasyAntiCheat_EOS` | native device name |
| driver object | `KVA-0007` | exact EAC `DRIVER_OBJECT` |
| `DeviceType` | `34` / `0x22` | `FILE_DEVICE_UNKNOWN` |
| flags | `64` / `0x40` | `DO_DEVICE_HAS_NAME` |
| characteristics | `256` / `0x100` | `FILE_DEVICE_SECURE_OPEN` |
| `AttachedDevice` | `0x0` | no device attached above this object |

The collector did not parse `DeviceObjectExtension->AttachedTo`, `NextDevice`, the driver-defined device extension, object security descriptor/DACL, `GLOBAL??` symbolic links, interface GUIDs, or minifilter volume instances. Therefore:

- **Observed:** no device is attached above the captured named object.
- **Unknown:** whether it attaches to a lower object through the extension.
- **Unknown:** any DOS/Win32 symbolic link, device interface, or caller ACL.
- **Unknown:** whether a non-admin process can open it. `FILE_DEVICE_SECURE_OPEN` is not a substitute for inspecting the object DACL.

## Complete MajorFunction table

The full machine-readable table, including first 32 bytes and direct-jump targets, is `major-functions.csv` (`private evidence: analysis/kernel/major-functions.csv`).

| Slot | Name | Pointer | Module + RVA | Disposition |
|---:|---|---:|---|---|
| 0 | `IRP_MJ_CREATE` | `KVA-0015` | EAC + `0xcca29` | protected EAC dispatch → `0x420bef` |
| 1 | `IRP_MJ_CREATE_NAMED_PIPE` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 2 | `IRP_MJ_CLOSE` | `KVA-0015` | EAC + `0xcca29` | same EAC dispatch as create |
| 3 | `IRP_MJ_READ` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 4 | `IRP_MJ_WRITE` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 5 | `IRP_MJ_QUERY_INFORMATION` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 6 | `IRP_MJ_SET_INFORMATION` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 7 | `IRP_MJ_QUERY_EA` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 8 | `IRP_MJ_SET_EA` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 9 | `IRP_MJ_FLUSH_BUFFERS` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 10 | `IRP_MJ_QUERY_VOLUME_INFORMATION` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 11 | `IRP_MJ_SET_VOLUME_INFORMATION` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 12 | `IRP_MJ_DIRECTORY_CONTROL` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 13 | `IRP_MJ_FILE_SYSTEM_CONTROL` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 14 | `IRP_MJ_DEVICE_CONTROL` | `KVA-0016` | EAC + `0xccaaf` | protected EAC dispatch → `0x39e76d` |
| 15 | `IRP_MJ_INTERNAL_DEVICE_CONTROL` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 16 | `IRP_MJ_SHUTDOWN` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 17 | `IRP_MJ_LOCK_CONTROL` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 18 | `IRP_MJ_CLEANUP` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 19 | `IRP_MJ_CREATE_MAILSLOT` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 20 | `IRP_MJ_QUERY_SECURITY` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 21 | `IRP_MJ_SET_SECURITY` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 22 | `IRP_MJ_POWER` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 23 | `IRP_MJ_SYSTEM_CONTROL` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 24 | `IRP_MJ_DEVICE_CHANGE` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 25 | `IRP_MJ_QUERY_QUOTA` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 26 | `IRP_MJ_SET_QUOTA` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |
| 27 | `IRP_MJ_PNP` | `KVA-0017` | ntoskrnl + `0x3ab220` | invalid request |

The shared ntoskrnl routine has the exact core sequence:

```text
mov dword ptr [rdx+0x30], 0xc0000010
xor edx, edx
call KVA-0018
mov eax, 0xc0000010
ret
```

This writes `IoStatus.Status`, completes the IRP through the nearby kernel routine, and returns the same status. **Observed:** the named device exposes a create/close path and a device-control path, not read/write IRPs. **Unknown:** IOCTL codes, transfer methods, buffer validation, authorization rules, and side effects; no IRP arguments or calls were traced. `IRP_MJ_CLEANUP` using the invalid-request default despite create/close support is an unusual reliability point worth exercising with benign open/duplicate/close lifecycle tests, but no failure was observed in this capture.

## Registered process, thread, and image callbacks

Exactly three EAC callback blocks were added in the live survey:

| Array / slot | Fast ref / block | Callback VA | EAC RVA | Context | First protected jump |
|---|---|---:|---:|---:|---|
| `PspCreateProcessNotifyRoutine[10]` | `KVA-0019` / `KVA-0020` | `KVA-0012` | `0x6787c` | `0x2` | RVA `0x3cd7f0`, VA `KVA-0021` |
| `PspCreateThreadNotifyRoutine[2]` | `KVA-0022` / `KVA-0023` | `KVA-0013` | `0x67f68` | `0x0` | RVA `0x3a372b`, VA `KVA-0024` |
| `PspLoadImageNotifyRoutine[1]` | `KVA-0025` / `KVA-0026` | `KVA-0014` | `0x684c6` | `0x0` | RVA `0x3bfa3c`, VA `KVA-0027` |

Evidence and first bytes: `callbacks.csv` (`private evidence: analysis/kernel/callbacks.csv`).

- **Observed:** each captured function pointer lies inside the exact live EAC image.
- **Observed:** all three begin with direct `E9` transfers into the protected executable section.
- **Observed:** detected and final callback arrays are byte-identical, so all three EAC blocks were absent after unload.
- **Unknown:** semantic behavior inside the protected targets. The capture records registrations, not callback invocations or arguments.
- **Unknown:** Object Manager (`ObRegisterCallbacks`), Registry (`CmRegisterCallbackEx`), Filter Manager operation callbacks, WFP callouts, NDIS filters, ETW providers, power/PnP notifications, and other registration families. The collector only enumerated these three Ps arrays.

## System-process threads

Observed counts and deltas:

- detected → live: 17 thread objects added, 0 removed
- live → final: 2 added, 19 removed
- detected → final: 3 added, 3 removed
- no phase contains a `StartAddress` or `Win32StartAddress` inside EAC
- no phase contains a surveyed start address outside a linked module
- all 17 live-added starts resolve into `ntoskrnl.exe`

The exact ETHREADs, IDs, addresses, module offsets, and transition sets are in `system-thread-diff.csv` (`private evidence: analysis/kernel/system-thread-diff.csv`).

This supports only a narrow statement: **no dedicated System thread with a directly EAC-owned start address was observed**. It does not rule out ntoskrnl worker-thread stubs, queued work items, transient threads between surveys, thread stacks executing EAC, APCs, DPCs, timers, or non-System process threads because those were not captured.

## Page-table permission state

The live page map covers the EAC image exactly in five ranges:

| VA | EAC RVA | Size | Captured page type | Executable |
|---:|---:|---:|---|---|
| `KVA-0001` | `0x0` | `0x1000` | `WRITEABLE | NOEXEC` | no |
| `KVA-0028` | `0x1000` | `0x259000` | `WRITEABLE` | yes |
| `KVA-0029` | `0x25a000` | `0x100000` | `WRITEABLE | NOEXEC` | no |
| `KVA-0030` | `0x35a000` | `0x277c000` | `WRITEABLE` | yes |
| `KVA-0031` | `0x2ad6000` | `0x11000` | `WRITEABLE | NOEXEC` | no |

Totals:

- executable + writeable: 43,864,064 bytes
- writeable + non-executable: 1,122,304 bytes
- executable fraction: 97.505235%

This is **observed PTE state at the live sample**. It materially broadens the consequences of any kernel memory-corruption or arbitrary-write defect because executable EAC code pages were also writeable. It is not proof such a primitive exists, not proof code was modified, and not evidence of an active attack. The exact live/prior complete-image diff found only non-executable data mutations.

## Linked, unlinked, and outside-module execution evidence

### Linked/unlinked object state

- **Observed:** EAC is conventionally linked in the live module list and its `DriverSection` points to the same loader entry.
- **Observed:** `\Driver\EasyAntiCheat_EOSSys` and `\Device\EasyAntiCheat_EOS` are enumerated through the normal object directories live.
- **Observed:** collector-defined unlinked driver count is 0 in detected, live, and final.
- **Observed:** no parsed EAC driver pointer, surveyed callback, or System-thread start falls outside linked modules.
- **Unknown:** whether any allocation, callback family, work item, or executable mapping not reachable through those enumerators belongs to EAC.

### Outside-module executable scan

| Phase | Records | Virtual bytes | Bytes read | Unreadable pages |
|---|---:|---:|---:|---:|
| detected | 227 | 74,219,520 | 7,045,120 | 16,400 |
| live | 231 | 74,285,056 | 6,623,232 | 16,519 |
| final | 228 | 74,223,616 | 6,561,792 | 16,519 |

Two small MZ-prefixed mappings exist identically in all three phases and are therefore not EAC-load-specific:

- `KVA-0032`, 8 KiB, SHA-256 `a5cb2048bd3009054464433aafbe40d18f8b5a3803ec0a1b2b6821878736cce4`
- `KVA-0033`, 12 KiB, SHA-256 `63b2a03772ed70c3e0aff4aa3805d2752d406ba413efc328375ca605b959d223`

No new MZ record appears only in the live phase. Raw `vmx`, `svm`, or `ept` substring hits in these broad memory dumps are not function or ownership attribution.

Twelve `(base,size,hash)` outside-executable records are live-only relative to both detected and final. Some reflect map coalescing/splitting or ordinary allocation churn; four 32 KiB records are all-zero. No captured ownership metadata ties them to EAC.

The one proximity candidate is:

- VA `KVA-0002`, 4 KiB, `WRITEABLE` and executable
- SHA-256 `11c775a3621cab991104dcbb753e4b39c1f9ab4dc4a2ce08163a09863f4432cc`
- gap from EAC image end: `0x2000`
- contents: a short integer-offset header followed by aligned executable thunks, including `mov r10, KVA-0034; call ...` and register-to-return-slot stubs
- no literal 64-bit reference to the page base occurs in the recovered EAC image
- no surveyed callback, driver dispatch field, unload/init pointer, or thread start targets the page

Classification: **tentative EAC association, ownership unknown**. Proximity and temporal lifetime justify preserving it; they do not justify calling it an EAC allocation. Relative branches, dynamically stored pointers, and uncollected ownership structures remain possible.

The large unreadable-page count is an explicit coverage limit: the outside-executable scan cannot prove the absence of executable code in unreadable portions.

## Defensive security and reliability findings

### KR-01 — predominantly executable/writeable image mapping

- Priority: high hardening review
- Evidence: 97.505235% of the exact EAC image is W+X in the live PTE sample.
- Impact: an independent write primitive could alter executable code without a permission transition; W+X also complicates integrity monitoring.
- Claim limit: no write primitive, malicious modification, or exploitation was observed.
- Defensive validation: repeat page-table acquisition across clean boots and supported Windows builds; compare with expected protector behavior and any platform code-integrity policy.

### KR-02 — active device-control surface with unknown authorization and contract

- Priority: high audit gap
- Evidence: named `FILE_DEVICE_UNKNOWN` object, create/close dispatcher, and protected `IRP_MJ_DEVICE_CONTROL` dispatcher.
- Impact: IOCTL parsers are a privileged input boundary; caller authorization, methods, lengths, and integer/pointer validation determine exposure.
- Claim limit: the capture has no security descriptor, symbolic link, IOCTL codes, requests, or handler reconstruction. No vulnerability is claimed.
- Defensive validation: acquire the object DACL and `GLOBAL??` links through memflow, reconstruct the dispatcher statically, and test only benign malformed-length/error paths in a rollback-capable VM.

### KR-03 — live-only executable page adjacent to image

- Priority: medium attribution gap
- Evidence: exact live-only 4 KiB W+X thunk page `0x2000` beyond image end.
- Impact: an owned code allocation outside the module list would need separate integrity and lifetime accounting.
- Claim limit: EAC ownership is unproven; no captured pointer targets it.
- Defensive validation: correlate pool headers/allocation tags and page-table/PFN ownership from a future read-only capture; sample the page continuously through load/unload.

### KR-04 — cleanup slot defaults to invalid request

- Priority: low reliability review
- Evidence: create and close share an EAC dispatcher, but `IRP_MJ_CLEANUP` uses ntoskrnl’s invalid-request routine.
- Impact: unusual handle lifecycle behavior can expose cleanup/resource-retention edge cases.
- Claim limit: no leak, hang, or incorrect cleanup was observed.
- Defensive validation: inspect the create/close protected target and collect object/reference counts across benign open, duplicate, process-exit, and close sequences.

### KR-05 — composite final-output directory

- Priority: medium evidence-reliability issue
- Evidence: orphan EAC image predates later EAC-absent final JSON; collector output directories are not cleared.
- Impact: analysts can falsely claim a module persisted into the final snapshot by reading directory contents without cross-checking `kernel-image-analysis.json` and mtimes.
- Claim limit: the prior pass’s invocation source is unknown.
- Defensive remediation: use a unique immutable subdirectory per survey pass or clear/stage-and-rename the destination, then embed a survey ID and start/end timestamps in every JSON record.

### KR-06 — module-event noise and missing unload event

- Priority: low collector reliability
- Evidence: 113/114 events are nameless zero-size record churn; EAC appearance exists but disappearance does not.
- Impact: event counts are misleading and unload timing cannot be recovered precisely.
- Defensive remediation: suppress invalid module keys, record parser errors separately, and preserve a final watcher sample before shutdown.

### Positive cleanup evidence

The final snapshot contains no linked EAC module, named EAC driver/device object, or EAC process/thread/image callback. The detected/final object and callback JSON are byte-identical. This is good evidence that the enumerated state was removed cleanly. It is not a blanket statement about freed memory, unenumerated callbacks, residual allocations, or transient execution.

## Coverage ledger and unresolved blockers

| Surface | Status | Exact evidence | Remaining blocker |
|---|---|---|---|
| linked module appearance | observed | watcher event sequence 1485 | none for appearance |
| linked module disappearance | observed only by final absence | earlier-pass bytes + final module list | no watcher disappearance event |
| complete live resident image | observed | 44,986,368/44,986,368 bytes | memory layout is not disk file |
| appearance-time image | partial | 58/10,983 pages | 10,925 unreadable pages |
| exact PE/section/debug identity | observed | live image bytes | embedded metadata unauthenticated |
| on-disk signature/certificate/hash | unknown | not acquired | requires disk-file capture |
| core `DRIVER_OBJECT` fields | observed | live driver JSON | fixed-field parser only |
| all 28 MajorFunction pointers | observed | major-function ledger | no call/IRP trace |
| IOCTL codes and semantics | unknown-runtime/static | handler pointer only | protected target reconstruction or sampled benign IRPs |
| named `DEVICE_OBJECT` | observed | live device JSON | lower attachment/extension absent |
| DACL, DOS link, interface GUID | unknown | not enumerated | security descriptor and `GLOBAL??`/PnP interface parsing |
| process/thread/image registrations | observed and removed | three Ps arrays | invocation arguments not traced |
| Ob/Cm/minifilter/WFP/NDIS registrations | unknown | not enumerated | additional read-only parsers |
| System-process thread starts | observed snapshots | 190→207→190 | no stacks; other processes not covered |
| work items/timers/DPCs/APCs | unknown | not enumerated | queue/list/stack capture |
| image page permissions | observed live | five exact ranges | one snapshot only |
| outside-module executable mappings | observed partial | 227/231/228 records | no ownership; many unreadable pages |
| filesystem/registry/network queries | unknown-runtime | no call/event tracing | execution trace or subsystem-specific telemetry |
| unload cleanup of enumerated state | observed | final state and byte-identical baseline sets | unenumerated/freed state remains unknown |

The phrase “capture everything that happens” exceeds what a 25 ms module watcher plus three point-in-time surveys can establish. This acquisition exactly preserves selected resident states and bytes; it does not preserve every call, query, IRP, callback invocation, stack, allocation, filesystem operation, registry operation, or network operation between polls.

## Reproducible analysis artifacts

- `build_kernel_runtime_ledgers.py` (`private evidence: analysis/kernel/build_kernel_runtime_ledgers.py`): read-only reducer for the sealed capture.
- `kernel-runtime-ledger.json` (`private evidence: analysis/kernel/kernel-runtime-ledger.json`): machine-readable full reduction.
- `module-timeline.csv` (`private evidence: analysis/kernel/module-timeline.csv`): lifecycle timeline.
- `module-appearance-pages.csv` (`private evidence: analysis/kernel/module-appearance-pages.csv`): all 10,983 appearance-time page attempts and live comparisons.
- `major-functions.csv` (`private evidence: analysis/kernel/major-functions.csv`): all 28 dispatch entries, addresses, RVAs, bytes, and direct-jump targets.
- `callbacks.csv` (`private evidence: analysis/kernel/callbacks.csv`): exact EAC callback blocks/functions and protected jumps.
- `system-thread-diff.csv` (`private evidence: analysis/kernel/system-thread-diff.csv`): exact thread-object phase deltas.
- `live-prior-final-diff-runs.csv` (`private evidence: analysis/kernel/live-prior-final-diff-runs.csv`) and `live-prior-final-diff-pages.csv` (`private evidence: analysis/kernel/live-prior-final-diff-pages.csv`): complete-image mutation ledger.
- `coverage-ledger.csv` (`private evidence: analysis/kernel/coverage-ledger.csv`): observed/inferred/unknown coverage matrix.
- `analysis-artifact-sha256.csv` (`private evidence: analysis/kernel/analysis-artifact-sha256.csv`): sizes and hashes for the report, reducer, and generated ledgers.

Rebuild command:

```bash
python3 analysis/kernel/build_kernel_runtime_ledgers.py \
  --capture <private-capture-01> \
  --restricted-source-map <private-analysis>/captures/eac-process-source-maps-restricted-v2/launch-1/source-blob-map.json \
  --output analysis/kernel
```

Integrity command:

```bash
(cd <private-capture-01> && sha256sum -c --quiet SHA256SUMS)
```
