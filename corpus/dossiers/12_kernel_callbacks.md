---
title: Kernel Callbacks
layer: kernel
status: final
last_updated: 2026-12-05
---
# Kernel Callbacks

## Overview

The pinned-build driver `EasyAntiCheat_EOS.sys` (pre-EOS title name:
`EasyAntiCheat.sys`, used here only as history) sits on the documented
Windows notification-callback surface rather than hooking SSDT entries.
This document catalogues which callbacks it uses, what it does from
each, and what the behavioural signature of each looks like. SSDT /
inline-hook details belong to the historical bypass doc.

**Important build-specific note.** On this build the object callbacks
on `PsProcessType` and `PsThreadType` perform an **identity
access-rights transform** (auditing / record-linking), not VM-rights
stripping — see [`./13_handle_stripping.md`](./13_handle_stripping.md)
and `CORRECTIONS.md` §4. The generic "handle strip" language used
below in the Object pre-operation section describes the
historically-documented public model; the byte-verified behaviour on
this pinned driver is the identity transform.

## Internals

### Callbacks in use (byte-verified for the pinned build)

Full callback suite from `ARCHITECTURAL_FACTS.md` §10 /
`EAC_MASTER_DOSSIER.md` §introduction. The generic "handle strip"
column language is kept where the mechanism matches the public model;
the Ob callbacks on this build are specifically **identity access-rights
transforms** (not strippers) — see
[`./13_handle_stripping.md`](./13_handle_stripping.md).

| Callback                                   | Registered via                            | Purpose on this build                                      |
|--------------------------------------------|-------------------------------------------|------------------------------------------------------------|
| Process create / exit                      | `PsSetCreateProcessNotifyRoutineEx`       | See every spawn/exit system-wide **[byte]**                |
| Thread create / exit                       | `PsSetCreateThreadNotifyRoutine`          | Catch remote-thread injection attempts **[byte]**          |
| Image load                                 | `PsSetLoadImageNotifyRoutine`             | Watch every user-mode + kernel-mode image load **[byte]**  |
| Object pre/post operation ×2               | `ObRegisterCallbacks` on `PsProcessType` + `PsThreadType`, **altitude 327530** | **Identity access-rights transform** / audit / record-linking (NOT access-mask stripping) **[byte]** (`CORRECTIONS.md` §4) |
| Registry                                   | `CmRegisterCallbackEx`                    | Dispatches to **11 subkey-specific helpers** (inferred); cheat-tooling install signatures **[byte]** (dispatch shape) / **[inf]** (helper-by-helper semantics) |
| Minifilter                                 | `FltRegisterFilter`                       | File filter — `FileInformationClass` `{10, 11, 65, 72}`, 8 MiB section-sync cap, 41-entry extension table **[byte]**. This is why `FLTMGR.SYS!FltRegisterFilter` is the driver's only import. |
| Bugcheck reason ×2                         | `KeRegisterBugCheckReasonCallback`        | **Reason=1** (flush) + **Reason=2** (anti-dump — scrubs driver pages from secondary dump data) **[byte]** |
| Debug print                                | `DbgPrint` callback                       | `DbgPrint` output callback **[byte]** |
| System-time change                         | `ExRegisterCallback` on `\Callback\SetSystemTime` | Catch coarse time tampering **[inf]** (public-model class, not isolated in the corpus for this build) |
| Power state                                | `PoRegisterPowerSettingCallback`          | Reconcile scan-worker state across sleep/resume **[inf]** (same caveat) |

The driver additionally maintains a **14-slot per-thread private
callback-context table** (0x78 bytes/slot) that centralises per-thread
detection state across these callbacks (`ARCHITECTURAL_FACTS.md` §10;
`EAC_MASTER_DOSSIER.md` §introduction). **[byte]**

### Process create — `PsSetCreateProcessNotifyRoutineEx`

Per-callback work on `PS_CREATE_NOTIFY_INFO`:

- Resolve `CreatingThreadId`, `ParentProcessId`, image path, command line.
- Normalise the image path (device-path → DOS-path) and hash the full
  tail (`\FortniteClient-Win64-Shipping_EAC.exe`) against a watchlist.
- If the created process is the game: install the per-process state
  (shared section, APC registration, handle-strip exceptions for the game
  itself where appropriate), then signal the scan worker.
- If the created process matches a public cheat-loader hash / name
  pattern: record the event into the report blob (NOT block — EAC
  historically prefers report-and-ban over block-and-alert).
- If parent is a non-signed image that then spawns the game: note it in
  the report.

Thread create and image load callbacks do mirror work for thread start
addresses and module loads.

### Object pre-operation callback

The pre-operation callback is the heart of the handle strip. For every
new handle to a process-object or thread-object, the callback inspects
the requested access mask. If the target is the Fortnite process and the
caller is not on an allow-list (EAC itself, csrss, the kernel), the mask
is stripped down to a benign subset. Full detail in
[`./13_handle_stripping.md`](./13_handle_stripping.md).

### Registry callback

`CmRegisterCallbackEx` fires for most registry operations. EAC filters to
a small keyset:

- `HKLM\System\CurrentControlSet\Services\*` — cheat-driver service
  creations.
- `HKLM\Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers` —
  injector shim installs.
- `HKLM\System\CurrentControlSet\Control\CI\*` — code-integrity policy
  tampering.
- Specific product keys for known public injectors.

Matches are recorded, not blocked (blocking a registry write requires
`PreNotifyBlock` semantics and a return of `STATUS_ACCESS_DENIED`; EAC
avoids this since a block is itself a strong, trivially-detected signal).

### Image-load callback

Called for every image mapped into every process (including kernel). For
kernel loads this is the primary pipeline for BYOVD detection: path,
PE header, signer, authenticode hash, and the first-page bytes all land
in the report blob. See
[`./22_kernel_module_integrity.md`](./22_kernel_module_integrity.md) for
the hash cache.

### Order and dependency notes

- Callbacks that need the global scan-worker state are registered **after**
  the worker starts, so a notification firing at register-time already has a
  valid queue to post to.
- The object callback is registered **first** so that even the first
  observed spawn has handle protection in place.

## Expansion (deep pass 2026-12-05) — context-slot fan-out

Row 11 of the callback-suite table mentions a "14-slot per-thread
private callback-context table (0x78 bytes/slot)." That table is
not kernel-registered — it is invoked **from inside** every public
callback above as the centralized per-thread state carrier. Full
byte-anchored layout, publish primitive (`lock cmpxchg` into
`+0x4e8`), and interaction with the scan-worker reader now live
in [`./29_per_thread_context_table.md`](./29_per_thread_context_table.md).

The per-callback slot-usage map at a glance:

| Callback (row above) | Slots consumed | Purpose |
|---|---|---|
| Process create / exit | 1–2 | Attach per-EPROCESS record on child slot |
| Thread create / exit | 2–4 | Stack-walk accumulation; bind shadow record |
| Image load | 5–7 | Module-provenance correlation |
| Ob pre/post ×2 | 8–9 | Handle-audit record linking |
| Registry (`CmRegisterCallbackEx`) | 10 | Per-helper policy evaluation (11 subkey helpers) |
| Minifilter (`FltRegisterFilter`) | 11–12 | Rename/link intercept; see [`./28_minifilter_extension_table.md`](./28_minifilter_extension_table.md) |
| Bugcheck ×2 | 13–14 | Flush + anti-dump staging |

Slot numbering above is representative, not byte-literal — the
14-slot table is keyed by a private sentinel pointer rather than
numeric index. The byte-literal row count (14) is from
`ARCHITECTURAL_FACTS.md §10`.

## Detection Vectors

- **Callback entry walk.** EAC periodically re-reads
  `PspCreateProcessNotifyRoutine` / `PspLoadImageNotifyRoutine` etc. and
  recomputes the expected pointer. A mismatch means someone unregistered
  or DKOM'd its callback entries.
- **Pre-op short-circuit.** If a handle to Fortnite is observed without
  having transited the object callback (verified by a per-handle magic
  value threaded through the posture structure), that is a strong
  tampering signal.
- **Callback object self-check.** EAC verifies its `CALLBACK_OBJECT` hasn't
  had its `SignalCount` zeroed or its function pointer swapped.

## Known Bypass Surface (historical/public)

- **DKOM unlink of `PspCreateProcessNotifyRoutine` entry.** Blocked by
  PatchGuard on a random interval; survived short-lived cheats. Several
  UC threads from the 2018-2020 era discuss it.
- **Spoofed callback target via inline hook on EAC's callback function.**
  Dies to DSE/HVCI on modern OS unless BYOVD is used.
- **Suspending the scan worker.** Covered in
  [`./14_memory_integrity_scans.md`](./14_memory_integrity_scans.md).

## References

- Local corpus: `CORRECTIONS.md` §4 (object callbacks on this build are
  identity access-rights transforms, not strippers);
  `ARCHITECTURAL_FACTS.md`.
- Microsoft Docs — `PsSetCreateProcessNotifyRoutineEx`,
  `ObRegisterCallbacks`, `CmRegisterCallbackEx`,
  `PsSetLoadImageNotifyRoutine`.
  <https://learn.microsoft.com/windows-hardware/drivers/>
- Alex Ionescu — *Windows Internals* (7th ed.), kernel notification
  mechanics chapter.
- vmcall, "CVEAC-2020: Bypassing EasyAntiCheat integrity checks"
  (secret.club, 2020-04-08) — the public write-up on EAC's
  `ObRegisterCallbacks` pre-operation callback surface and the
  specific patch that re-enables handle creation:
  <https://secret.club/2020/04/08/eac_integrity_check_bypass.html>
- UnknownCheats — EAC subforum "callback walker" threads
  (see partner [`./45_references_and_sources.md`](./45_references_and_sources.md)
  for the index; individual titles not re-cited to avoid
  unverifiable attribution).
