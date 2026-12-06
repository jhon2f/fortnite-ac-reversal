---
title: Handle Stripping
layer: kernel
status: final
last_updated: 2026-12-05
---
# Handle Stripping

## Overview

> **Build-specific correction (Fortnite EAC-EOS, Nov 2026 pinned build).**
> Local byte-level analysis in this corpus (`CORRECTIONS.md` §4, referenced
> from [`./44_historical_bypass_surface_usermode.md`](./44_historical_bypass_surface_usermode.md))
> finds that the two `ObRegisterCallbacks` registrations in the pinned
> `EasyAntiCheat_EOS.sys` (altitude 327530, on `PsProcessType` and
> `PsThreadType`) apply an **identity access-rights transform** —
> i.e. the pre/post callbacks are wired for **auditing and record-linking**
> (which process obtained a handle to the protected game) rather than for
> active access-mask reduction. The widely-repeated public claim that
> "EAC strips `PROCESS_VM_READ` at kernel level" is therefore **not
> accurate for this build**. The rest of this document describes the
> historically-documented, generically-published handle-stripping model
> (which EAC has used in other titles and prior builds, and which the
> public EAC literature continues to describe); treat the model below as
> the generic reference, and the Correction note above as the
> byte-verified truth for the current pinned Fortnite build.

Handle stripping is the blunt and (where deployed) extremely effective
defence against the easiest cheat pattern: a user-mode tool opening a
handle to the game process with `PROCESS_VM_READ` / `PROCESS_VM_WRITE` /
`PROCESS_VM_OPERATION` and reading/writing memory. The published model
has EAC register an object pre-operation callback that intercepts every
new handle to the game's `_EPROCESS` / `_ETHREAD` and reduces the
requested access mask to a harmless subset unless the caller is on an
allow-list.

## Internals

### Mechanism

- Registered via `ObRegisterCallbacks` with an `OB_OPERATION_REGISTRATION`
  array containing entries for both `*PsProcessType` and `*PsThreadType`.
- The `PreOperation` callback receives
  `OB_PRE_OPERATION_INFORMATION`; the interesting field is
  `Parameters->CreateHandleInformation.DesiredAccess` (or
  `DuplicateHandleInformation.DesiredAccess`).
- If the **target** `Object` corresponds to the Fortnite process/threads:
  the callback rewrites `DesiredAccess` down to a minimum set
  (`PROCESS_QUERY_LIMITED_INFORMATION | SYNCHRONIZE`, no VM access).
- If the **caller** is on the allow-list (EAC itself, specific trusted
  system processes), the mask is returned unchanged.

### Allow-list policy

Allow-listing is based on the caller process's `_EPROCESS` identity, not on
image name alone — name is spoofable. Identity is checked by:

- Matching the caller process's protected-process level (system processes
  only).
- Matching the caller image's authenticode hash against a baked-in set
  (very short — kernel, csrss, and EAC's own runtime processes).
- For the game itself opening its own threads: `PsGetCurrentProcess()`
  equal to the target process is the check.

### Thread-object stripping

Same mechanism for threads. Stripped access removes
`THREAD_SUSPEND_RESUME`, `THREAD_GET_CONTEXT`, `THREAD_SET_CONTEXT`,
`THREAD_TERMINATE`, `THREAD_SET_INFORMATION`. The remaining set is
query-only.

### Handle-duplication path

`NtDuplicateObject` fires the same pre-op callback with
`ObjectOperationType = OB_OPERATION_HANDLE_DUPLICATE`. EAC strips the
duplicated access the same way; this closes the "duplicate a privileged
handle from a trusted process" dodge.

### Section objects

Handle stripping extends by analogy to section objects when they are
mapped into the game. The callback only fires for the object types
registered, but when a cheat tries to `NtOpenSection` an EAC-owned
section, the native security descriptor on the section does the work.

## Detection Vectors

- **Access mask bypass attempts.** When a cheat obtains a full-access handle
  via kernel means (e.g. `ZwOpenProcess` from a signed driver), it did NOT
  transit the callback. EAC tags Fortnite's `_EPROCESS` at init with a
  per-handle magic that survives into the handle table entry; handles
  without it are flagged.
- **Kernel-forged handles.** DKOM-ing an entry into the handle table of a
  non-allow-listed process is detectable by comparing the handle-table
  snapshot with the trail of callback events.
- **Handle leak from legitimate tools.** Known-benign process environments
  (debuggers attached by developers, etc.) are not fully allow-listed on
  Fortnite — the game refuses to run with them attached anyway.

## Known Bypass Surface (historical/public)

- **Obtain a handle before EAC's callback registers.** Not viable — the
  callback is registered before the user-mode runtime signals the game to
  continue past the splash gate.
- **Kernel-mode read without a handle.** Various memory-acquisition
  drivers (write-what-where primitives) sidestep handles entirely by
  mapping the target's physical pages. Covered in
  [`./20_physical_memory_paths.md`](./20_physical_memory_paths.md).
- **DMA.** Reading via PCIe DMA (Screamer/PCILeech-class) is a complete
  handle-strip bypass; the counter here is the hypervisor / IOMMU posture
  checks in [`./16_hypervisor_detection.md`](./16_hypervisor_detection.md)
  and host-side protections, not the strip itself.
- **Signed-driver handle broker.** Load a benign-looking signed driver,
  use `ObOpenObjectByPointer` to get a kernel handle, duplicate to
  user-mode: the duplicate IS pre-op intercepted, so this doesn't work
  cleanly; most variants used direct physical-memory routes instead.

## References

- **Local corpus (byte-verified, pinned Nov 2026 EAC-EOS Fortnite build):**
  `CORRECTIONS.md` §4 — "Ob callbacks do NOT strip process access rights"
  (identity access-rights transform; auditing/record-linking only).
  Cross-cite: [`./44_historical_bypass_surface_usermode.md`](./44_historical_bypass_surface_usermode.md)
  §C ("Handle and access classes") byte-refutes the generic stripping
  claim for this build.
- Microsoft Docs — `ObRegisterCallbacks`, `OB_PRE_OPERATION_INFORMATION`,
  `OB_OPERATION_REGISTRATION`.
- Microsoft Docs — `OBJECT_TYPE` filtering sample.
- vmcall, "CVEAC-2020: Bypassing EasyAntiCheat integrity checks"
  (secret.club, 2020-04-08) — the authoritative public write-up
  touching EAC's `ObRegisterCallbacks` pre-operation callbacks,
  including the ObCallback-side patch to allow new handles to the
  protected process: <https://secret.club/2020/04/08/eac_integrity_check_bypass.html>
- vmcall, "BattlEye reverse engineer tracking" (secret.club,
  2020-03-31) — handle-enumeration + access-level detection pattern,
  conceptually adjacent to the generic strip model:
  <https://secret.club/2020/03/31/battleye-developer-tracking.html>
- UnknownCheats — EAC "stripped handle" threads (various 2017-2024;
  generic model).
- Project Zero #1859 — object-callback semantics deep dive.
