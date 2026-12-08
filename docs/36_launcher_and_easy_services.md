---
title: Launcher and EasyAntiCheat Services
layer: user
status: final
last_updated: 2026-12-05
---

# Launcher and EasyAntiCheat Services

## Overview

Fortnite's EAC bootstrap has two halves: the **game-side launcher**
(`FortniteClient-Win64-Shipping_EAC_EOS.exe`, x64, 5,210,040 bytes,
SHA-256 `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b`)
and the **system service** (`EasyAntiCheat_EOS.exe`, "svc", i386,
1,041,336 bytes, LocalSystem). This document covers the launch pipeline,
the service lifecycle, and the module-update channel. Source dossiers:
`LAUNCHER_STRINGS.md`, `DETECTION_module_sig_verify.md`,
`EAC_VERSION_TIMELINE_AND_INSTALLATION.md`,
`ANTICHEATLAUNCHER_LOG_CATALOG.md`, `SVC_MAIN_LOOP_27_HELPERS.md`,
`SVC_WATCHDOG_PATTERN.md`. All claims **[byte]** unless marked.

## Internals

### Launcher (`FortniteClient-Win64-Shipping_EAC_EOS.exe`)

Self-identifies as `Easy Anti-Cheat EOS Bootstrapper/2.0.0` (User-Agent
string) / `Bootstrapper/2.0.0`. **[byte]** (`LAUNCHER_STRINGS.md`)

Pipeline, from byte-verified strings and confirmed xrefs:

1. **Single instance** — named semaphore `EasyAntiCheatLauncherSemaphore`;
   error: *"Only a single instance of Easy Anti-Cheat launcher is allowed
   to run at any given time."* **[byte]**
2. **Settings parse** — reads `Settings.json` / `DefaultSettings.json`
   (game-side copies pinned in `fortnite_side/`); failure:
   *"Failed to parse the settings file with: 0x%X."* Contains EOS
   `"DeploymentId"` etc. **[byte]**
3. **Module acquisition** — CDN URL templates, product/deployment/system
   parameterized: **[byte]**
   - `https://modules-cdn.eac-gamedev.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`
   - `https://modules-cdn.eac-prod.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`
4. **Module signature verification** — mandatory, with a deliberate
   operator override path: format string
   `"Module signature verification failed but is being overridden by '%s'."`
   (`.rdata 0x41662a`, VA `0x14041722a`, xref-confirmed). Code-signature
   identity string:
   `~Code signature EasyAntiCheat OyEpic Games, Inc.# DigiCert Trusted Root G4`.
   **[byte]** (`DETECTION_module_sig_verify.md`)
5. **Service check/start** — ensures `EasyAntiCheat_EOS` service; failure
   surfaces: *"Failed at essential procedures, please run the system
   repair."* **[byte]**
6. **Game process creation** — *"Failed to create the game process: {0}"*,
   Wine path note *"Failed to locate the game binary (Wine)"*; success log
   *"Easy Anti-Cheat successfully loaded in-game"*; the launch handshake
   surfaces as `Easy Anti-Cheat Launch Info` / `Launch Error` dialogs and
   the `ANTICHEATLAUNCHER_LOG_CATALOG.md` log keys. **[byte]**
7. **Pre-flight gate** — the launcher's environment checks (debuggers,
   DSE, safe mode, Driver Verifier, DTrace, `.local` hijack, path
   properties) run before/at process creation; 62 byte-verified
   `launcher_error.error_*` keys enumerate the failure taxonomy
   (`EAC_COMPLETE_DETECTION_MAP.md`). The launcher also runs the active
   process scan for `DS4Windows.exe`/`InputMapper.exe`
   (fn `0x1400d0f50`). **[byte]**

### Service (`EasyAntiCheat_EOS.exe`, "svc")

- **Architecture**: 32-bit I386 deliberately brokering the 64-bit
  game-side pair and the 64-bit driver cross-architecture via named pipes +
  shared sections. **[byte]** (`CORRECTIONS_V3.md`)
- **Install root**: `C:\Program Files (x86)\EasyAntiCheat_EOS\`
  (`svc_inst` pin in `DETECTION_*` target tables).
- **Service identity**: `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS`;
  installer verbs `install` / `uninstall` / `verify-and-install` / `repair`
  / `qa-factory-reset`. **[byte: strings]**
- **Runtime shape**: normal service IAT (245 imports, 215 reachable) + 56
  runtime-linking sites; main loop + 27 helpers, periodic worker
  `0x4253C0`, watchdog pattern, named events, SEH helpers
  (`SVC_MAIN_LOOP_27_HELPERS.md`, `SVC_WATCHDOG_PATTERN.md`,
  `SVC_IAT_BY_CATEGORY.md`). **[byte]**
- **Duties**: driver image delivery via the 96 MiB section
  `Global\EasyAntiCheat_EOSBin` (image at `+0x1C`); driver IOCTL session
  broker (`\Device\EasyAntiCheat_EOS`, 0x22E0xx code class — see
  [./21_ioctl_surface.md](./21_ioctl_surface.md)); TPM-backed attestation
  (tbs.dll + ncrypt.dll static imports; the only TPM2 command assembled
  in-process is `TPM2_EvictControl` (`0x120`) — quotes/certify/PCR work is
  delegated to the Microsoft Platform Crypto Provider via NCrypt, EK cert
  via `TpmCoreProvisioning!TpmRetrieveEkCertificate`;
  `DETECTION_tpm_attestation.md`); telemetry sender (see
  [./39_telemetry_channel.md](./39_telemetry_channel.md)). **[byte]**
- **Identity GUIDs** (EOS ProductId/SandboxId/DeploymentId/ClientId shape):
  `1f676c76-80e1-4239-95bb-83d0f6d0da78`,
  `35138b9a-5d96-4fbd-8e2d-a2440225f93a`,
  `4a2f28e3-53b9-4441-ba9c-d69d4a4a6e38`,
  `e2011457-1546-43c5-a5fe-008deee3d3f0`. **[byte]**
  (`ARCHITECTURAL_FACTS.md` §5)
- **Persisted error-report state**: service loader `0x407A00` reads 14
  `ErrRpt_GameCrash*` values plus 11 other `ErrRpt_*` values; layout and
  composer handoff pass 100/100 checks (`SVC_ERROR_REPORT_STATE.md`). Writer,
  write timing, and per-field upload remain **[unverified]**.

### Update model

Modules are pulled per `{{productid}}/{{deploymentid}}/{{system}}` from the
CDN templates above and verified against the private **Anti-Cheat Integrity
CA11** chain before load; the embedded launcher certificate is pinned
(`embedded_launcher_cert.der`, `epic_games_cert.der` in the corpus).
Version behavior is tracked in `EAC_VERSION_TIMELINE_AND_INSTALLATION.md`.
**[byte]**

## Expansion (deep pass 2026-12-05) — launcher error-key catalog

This doc references the 62 `launcher_error.error_*` keys the
launcher refuses to launch on. The full catalog — every key mapped
to its refusal condition and detection vector, grouped into eight
categories (kernel/env integrity, driver/tool blacklist, game
binary/path, architecture/platform, launcher/process mgmt, CDN,
crypto/signing, resource/internal) — now lives in
[`./48_launcher_strings_and_errors.md`](./48_launcher_strings_and_errors.md).

Also carried forward from the launcher PE's `.rdata`: the two
module-CDN endpoint templates (`modules-cdn.eac-gamedev` dev vs
`modules-cdn.eac-prod` prod) and the telemetry schema keys
(`AntiCheat.Info.BootstrapperResult`, `BootstrapperInitPerf`,
`BootstrapperDownloadPerf`). See doc 48 for the byte-anchored
list.

## Detection Vectors

- Pre-flight environment gates (62 `launcher_error.error_*` keys) — see
  [./32_process_environment_scans.md](./32_process_environment_scans.md). **[byte]**
- Module signature enforcement + private CA11 trust anchor. **[byte]**
- Single-instance and settings tamper errors. **[byte]**
- Process scan (DS4Windows/InputMapper) at launch time. **[byte]**
- Service tampering (stopped/removed service) surfaces through the
  launcher's "essential procedures" error and backend heartbeat absence
  ([./40_backend_verdict_pipeline.md](./40_backend_verdict_pipeline.md)). **[inf]**

## Known Bypass Surface (historical/public)

Conceptual only:

- **Settings/argument tampering** — modified `Settings.json` to alter
  launch parameters; answered by signature checks and backend-side config
  validation. **[ext]**
- **Module replacement between download and load** — answered by the CA11
  signature verification above; the override string is an operator/QA
  facility, not a user-reachable switch. **[byte]** (mechanism) **[ext]**
  (abuse history)
- **Service impersonation / fake-svc shims** — answered by pipe/session
  authentication (`0x22E04B` SESSION_AUTH, per-EPROCESS authorization at
  the driver; see [./21_ioctl_surface.md](./21_ioctl_surface.md)). **[inf]**
- **Blocking the CDN** — produces only a clean launch failure; not a
  bypass. **[ext]**

## References

- Local corpus (byte-verified): `LAUNCHER_STRINGS.md`,
  `DETECTION_module_sig_verify.md`,
  `EAC_VERSION_TIMELINE_AND_INSTALLATION.md`,
  `ANTICHEATLAUNCHER_LOG_CATALOG.md`, `SVC_MAIN_LOOP_27_HELPERS.md`,
  `SVC_WATCHDOG_PATTERN.md`, `SVC_TPM_MANUAL_WALKTHROUGH.md`,
  `ARCHITECTURAL_FACTS.md` §5/§10, `CORRECTIONS_V3.md`
- Cross-links: [./30_usermode_module_layout.md](./30_usermode_module_layout.md),
  [./37_eos_sdk_touchpoints.md](./37_eos_sdk_touchpoints.md),
  [./39_telemetry_channel.md](./39_telemetry_channel.md),
  [./21_ioctl_surface.md](./21_ioctl_surface.md),
  [./19_driver_signature_and_cert_chain.md](./19_driver_signature_and_cert_chain.md)
- Official EOS Anti-Cheat service docs:
  <https://dev.epicgames.com/docs/game-services/anti-cheat>
