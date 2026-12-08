---
title: EAC Architecture Overview (Fortnite)
layer: kernel
status: final
last_updated: 2026-12-05
---
# EAC Architecture Overview (Fortnite)

## Overview

EasyAntiCheat as shipped with Fortnite on the Nov-2026 pinned build is an
EAC-EOS deployment. Byte-verified components
(`BINARIES_PIN_MANIFEST.md`, `ARCHITECTURAL_FACTS.md`):

- Kernel driver: **`EasyAntiCheat_EOS.sys`** (~46 MiB).
- LocalSystem service (i386): **`EasyAntiCheat_EOS.exe`** ("svc").
- Pre-flight loader in the game process: `EasyAntiCheat.packed (1).dll`
  ("a.dll").
- Scanner mapped into the game process (manual-mapped, no IAT):
  **`EasyAntiCheat_EOS.dll`** ("b.dll").
- 21 KiB user-mode inline-hook stub dropped to `C:\Windows\System32`:
  `eac_usermode_<13-digit>.dll`.
- EOS SDK alongside AC in the game process:
  `EOSSDK-Win64-Shipping.dll`.
- Backend verdict pipeline on Epic's side.

Classic names (`EasyAntiCheat.sys`, `EasyAntiCheat.exe`,
`EasyAntiCheat_x64.dll`) are retained in community write-ups about
pre-EOS EAC titles and are used here only as historical labels — on
this build, the `_EOS` names above are what is pinned. This document
maps the layers and their boundaries; layer-specific details live in
their own files.

## Internals

### Component inventory (kernel-adjacent view)

1. **Launcher + svc** —
   `FortniteClient-Win64-Shipping_EAC_EOS.exe` (bootstrap launcher,
   x64) and `EasyAntiCheat_EOS.exe` (service, **i386**, LocalSystem).
   - Launcher starts on game launch and installs / starts the
     `EasyAntiCheat_EOS` service if absent.
   - The service (`svc`) opens a handle to the driver's device object
     `\\.\EasyAntiCheat_EOS` and issues `SESSION_AUTH` as described in
     [`./21_ioctl_surface.md`](./21_ioctl_surface.md). svc is the sole
     `AuthorizedEprocess` for IOCTL calls into the driver on this
     build.

2. **`EasyAntiCheat_EOS.sys`** — kernel-mode component (**46,171,808 B
   / 46 MiB**, `EAC_FINAL_DOSSIER.md` §binaries). Byte-verified facts:
   - Import table contains **exactly one entry** —
     `FLTMGR.SYS!FltRegisterFilter` (IAT VA `0x14031de78`) — a
     minifilter-framework handshake. Every other kernel API is resolved
     at runtime via **custom Murmur fmix64 hash dispatch** (constant
     `0xFF51AFD7ED558CCD`, **1,176 dispatch sites**).
     `ARCHITECTURAL_FACTS.md` §1. **[byte]**
   - **Delivered via a 96 MiB named section**, not a disk-only load:
     `Global\EasyAntiCheat_EOSBin`, driver image at offset `+0x1C`,
     magic check `*(DWORD*)mapped XOR r15d == 0x9B9BDCD5`
     (`ARCHITECTURAL_FACTS.md` §10; `EAC_MASTER_DOSSIER.md` §introduction;
     `EAC_IPC_ARCHITECTURE_CRACKED.md`). **[byte]**
   - Signature chain: public DigiCert Trusted Root G4 Authenticode
     chain (pinned SHA-256 thumbprint
     `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`) **plus** a private
     two-tier "Anti-Cheat Integrity CA11" PKI for operational artifacts
     (`game.bin`, pushed scanner modules); see
     [`./19_driver_signature_and_cert_chain.md`](./19_driver_signature_and_cert_chain.md).
   - Callback suite registered at `DriverEntry`:
     `PsSetCreateProcessNotifyRoutineEx`,
     `PsSetCreateThreadNotifyRoutine`,
     `PsSetLoadImageNotifyRoutine`, two `ObRegisterCallbacks`
     (`PsProcessType` + `PsThreadType`; mask effects unresolved),
     `CmRegisterCallbackEx` (old entry label rejected; dispatch unresolved),
     `FltRegisterFilter` minifilter (`FileInformationClass`
     `{10, 11, 65, 72}`; the cumulative 8 MiB cap is unverified), and two
     `KeRegisterBugCheckReasonCallback` registrations whose old entry labels
     and flush/anti-dump claims are unverified. A reported 14-slot per-thread
     callback-context table remains outside the current controlled proofs.
     See `OBJECT_CALLBACK_EVIDENCE_BOUNDARY.md`,
     `REGISTRY_CALLBACK_EVIDENCE_BOUNDARY.md`, and
     `BUGCHECK_CALLBACK_EVIDENCE_BOUNDARY.md`.
     See [`./12_kernel_callbacks.md`](./12_kernel_callbacks.md).
   - Exposes the 15-handler `0x22E0xx` IOCTL surface for svc
     ([`./21_ioctl_surface.md`](./21_ioctl_surface.md)).
   - Runs memory-integrity scans
     ([`./14_memory_integrity_scans.md`](./14_memory_integrity_scans.md))
     and hypervisor-presence heuristics
     ([`./16_hypervisor_detection.md`](./16_hypervisor_detection.md)).

3. **Game-process modules** — `a.dll`
   (`EasyAntiCheat.packed (1).dll`), `b.dll`
   (`EasyAntiCheat_EOS.dll`, manual-mapped scanner), the
   `eac_usermode_<13-digit>.dll` hook stub, and the EOS SDK. Partner
   docs cover this layer: see
   [`./30_usermode_module_layout.md`](./30_usermode_module_layout.md)
   through
   [`./38_ue5_antitamper_integration.md`](./38_ue5_antitamper_integration.md).

4. **Backend** — partner
   [`./40_backend_verdict_pipeline.md`](./40_backend_verdict_pipeline.md).

### Trust boundaries

| From → To                  | Mechanism                                                           | Threat model (pinned build) |
|----------------------------|---------------------------------------------------------------------|------------------------------|
| svc → Driver               | `DeviceIoControl` on `\\.\EasyAntiCheat_EOS`                        | Device SD restricts open; the IOCTL prologue checks `PsGetCurrentProcess() == session.AuthorizedEprocess` for every handler (set by `SESSION_AUTH`, `0x22E04B`) |
| Game runtime ↔ svc         | Named section `Global\EasyAntiCheat_EOSBin` + named pipes / events  | Section carries driver image at offset `0x1C` with magic check `*(DWORD*)mapped XOR r15d == 0x9B9BDCD5` (`EAC_IPC_ARCHITECTURE_CRACKED.md`) |
| Game runtime → Driver      | Indirect: game ↔ svc ↔ driver; game is **not** the `AuthorizedEprocess` | svc is the only caller the IOCTL prologue accepts on this build |
| svc → Epic backend         | **Direct** HTTPS POST from svc (statically linked libcurl + Schannel) to the two DataRouter endpoints (`SVC_TELEMETRY_ENDPOINTS.md`) | No proxy via game runtime; report blobs are drained from the driver by svc and POSTed to `api.epicgames.dev/.../datarouter` (`AppID=EOSSDK.Anticheat`) and `datarouter.ol.epicgames.com/datarouter` (`AppID=easyanticheat`). Partner [`./39_telemetry_channel.md`](./39_telemetry_channel.md). |

### Runtime lifecycle

1. Launcher starts, service installs if needed, driver loads at boot or on
   demand (`SERVICE_DEMAND_START`).
2. Launcher does initial-posture queries against the driver: VBS state,
   HVCI, test-signing flag, debugger presence, TSC calibration seed.
3. Game process launches; the launcher loads `a.dll` into it, which
   manual-maps `b.dll` (`EasyAntiCheat_EOS.dll`) and drops the
   `eac_usermode_<13-digit>.dll` stub into
   `C:\Windows\System32`.
4. Driver installs its kernel callbacks (process-create, object, registry,
   image-load) and begins its scan loop.
5. On exit the driver tears callbacks down; the service stays loaded until
   the launcher closes.

### Where this doc sits

This file is the index. Every other kernel-layer doc assumes the terminology
established here and in [`./00_glossary.md`](./00_glossary.md).

## Detection Vectors

Overview only — a cheat that (a) blocks the service from starting, (b) causes
the driver's device-object creation to fail, (c) refuses the handshake IOCTL,
or (d) returns inconsistent posture answers between queries will fail an
early-stage check. None of those individually names a cheat; combined with
signals from downstream docs they shape the verdict.

## Known Bypass Surface (historical/public)

Not meaningful at architecture level. See
[`./23_historical_bypass_surface_kernel.md`](./23_historical_bypass_surface_kernel.md)
for the per-component surface.

## References

- Local corpus (byte-verified): `ARCHITECTURAL_FACTS.md` §1 (binaries +
  imports), §4 (DataRouter endpoints), §9 (two trust roots);
  `BINARIES_PIN_MANIFEST.md`; `SVC_TELEMETRY_ENDPOINTS.md`;
  `EAC_IPC_ARCHITECTURE_CRACKED.md`.
- Microsoft Docs — Windows services, kernel-mode driver installation.
  <https://learn.microsoft.com/windows-hardware/drivers/>
- UnknownCheats — EAC subforum index (general background; see partner
  [`./45_references_and_sources.md`](./45_references_and_sources.md)
  for per-topic threads).
