---
title: UE5 Anti-Tamper Integration (Fortnite Shipping Build)
layer: user
status: final
last_updated: 2026-12-05
---

# UE5 Anti-Tamper Integration (Fortnite Shipping Build)

## Overview

Fortnite's UE5 shipping binary is not merely "a process EAC scans" — the
engine is built against the EOS Anti-Cheat interfaces, and anti-tamper
behavior is woven into startup, pak/asset trust, and session management.
This document covers the **integration surface**: where UE5 meets EAC.
Honest tiering matters here: the corpus pins the *EAC-side* and
*EOS-SDK-side* bytes, but `FortniteClient-Win64-Shipping.exe` itself is
not in the pinned sample set — engine-internal call sites are therefore
**[inf]/[ext]** from the public EOS integration contract, and are marked.

## Internals

### Integration points (public EOS contract + local byte anchors)

1. **Process split at the binary level** — Epic ships a separate launcher
   (`FortniteClient-Win64-Shipping_EAC_EOS.exe`) rather than linking the
   bootstrap into the game exe; the launcher creates the game process and
   the AC modules arrive via a.dll/b.dll
   ([./30_usermode_module_layout.md](./30_usermode_module_layout.md)).
   **[byte]**
2. **EOS platform initialization** — the game initializes EOS with
   product/sandbox/deployment IDs (the settings JSON in `fortnite_side/`
   carries lowercase keys `productid` = `prod-fn`, `sandboxid` = `fn`,
   `deploymentid` = `62a9473a2dca46b29ccf17577fcf42d7`; the launcher's
   format-string template uses `"DeploymentId":"` — `LAUNCHER_STRINGS.md`
   `0x35cc30`), then obtains the
   AntiCheatClient interface via `EOS_Platform_GetAntiCheatClientInterface`
   (platform vtable slot `0xe0`). **[byte]** for the SDK side
   (`EOS_PLATFORM_INTERFACE_TREE.md`, `fortnite_side/Settings.json`);
   **[ext]** for the engine call site.
3. **Session lifecycle** — engine calls
   `EOS_AntiCheatClient_BeginSession`/`EndSession` around online play and
   registers the notification callbacks (`AddNotifyMessageToServer`,
   `AddNotifyClientIntegrityViolated`, `AddNotifyPeerActionRequired`, …) —
   these callbacks are how backend verdicts become in-game kicks
   (see [./37_eos_sdk_touchpoints.md](./37_eos_sdk_touchpoints.md) for the
   full table). **[byte]** (API) / **[ext]** (engine wiring).
4. **Integrity catalog** — `EOS_AntiCheatClient_AddExternalIntegrityCatalog`
   lets the game declare additional files/modules as protected; the public
   EOS design signs the catalog and has the AC verify listed content.
   **[byte]** (export) / **[ext]** (semantics per official docs).
5. **Message protection** — game traffic that must be client-authentic is
   wrapped with `ProtectMessage`/`UnprotectMessage` (vtable call shape
   byte-verified in `BAN_PAYLOAD_CARVE.md`). **[byte/inf]**

### UE5-specific surface **[ext]**

- **Pak trust**: UE5 pak/IoStore signing (`.utoc`/`.ucas` + pak signatures)
  is Epic's asset-side anti-tamper; EAC's role is process-side. The two are
  complementary and independently enforceable — asset mods that never
  execute code still face pak-signature rejection.
- **Shipping-build stripping**: the shipping exe carries no editor/dev
  cheat-manager surface (`god`, `fly`, stat unit debugging hooks compiled
  out), so in-process abuse requires external memory manipulation — which
  lands in the scanner's remit
  ([./14_memory_integrity_scans.md](./14_memory_integrity_scans.md)).
- **Anti-cheat bootstrap ordering**: AC session start precedes online
  session join; joining without a live AC session fails server-side
  (EOS_AntiCheatServer expects registered clients). This ordering is the
  core of "can't just not load it".

### What the corpus does NOT pin

`FortniteClient-Win64-Shipping.exe` internals: no per-function disasm of
the game binary exists in the corpus; every engine-side claim above is
anchored to the SDK bytes that *must* be called, not to the engine's call
sites. **[gap — stated per `_AUDIT_REPORT.md` discipline]**

## Expansion (deep pass 2026-12-05) — protection-tier byte evidence

The game-side bytes are not statically dissected, but the AC-side
protection posture that interacts with UE5 is byte-anchored in two
companion deep docs:

- **VMProtect coverage** of the three protected binaries that UE5
  interacts with (driver, b.dll, a.dll) — 18,844 VMENTER sites,
  100%-unique seeds, Themida-negative: see
  [`./49_vmp_themida_coverage_map.md`](./49_vmp_themida_coverage_map.md).
- **EOSSDK export surface** that UE5 integrations must call —
  55 `EOS_AntiCheat*` exports with slot layout: see
  [`./47_eossdk_full_export_walk.md`](./47_eossdk_full_export_walk.md).

The UE5-side gap remains: closing it would require per-function
disasm of `FortniteClient-Win64-Shipping.exe`, which is NOT in the
pinned binary set and is explicitly out of scope.

## Detection Vectors

| Vector | Where enforced | Tier |
|---|---|---|
| Missing/late AC session | game server via EOS_AntiCheatServer | **[byte]** (API) **[ext]** (flow) |
| Integrity-catalog mismatch | AC client + backend | **[byte]** (API) **[ext]** |
| Pak/asset tamper | UE5 signing, engine-side | **[ext]** |
| Unprotected message from client | server `UnprotectMessage` path | **[byte]** (carve) |
| Build/module skew (`GetModuleBuildId`) | launcher + AC | **[byte]** |

## Known Bypass Surface (historical/public)

Conceptual only:

- **Offline/creative-mode scoping** — tooling that only touches
  never-networked sessions; the historical answer is that session
  requirements are server-driven, not mode-driven, in matchmaking paths.
  **[ext]**
- **Pak-only modifications** — cosmetic pak edits that execute no code;
  answered by asset signing rather than EAC. **[ext]**
- **Interface shimming** — faking `BeginSession` against the game; fails
  at backend-anchored auth status (see
  [./37_eos_sdk_touchpoints.md](./37_eos_sdk_touchpoints.md)). **[ext]**

## References

- Local corpus (byte-verified): `EOS_ANTICHEAT_EXPORTS_FULL.md`,
  `EOS_PLATFORM_INTERFACE_TREE.md`, `BAN_PAYLOAD_CARVE.md`,
  `fortnite_side/Settings.json`, `fortnite_side/DefaultSettings.json`,
  `LAUNCHER_STRINGS.md`
- Cross-links: [./37_eos_sdk_touchpoints.md](./37_eos_sdk_touchpoints.md),
  [./30_usermode_module_layout.md](./30_usermode_module_layout.md),
  [./36_launcher_and_easy_services.md](./36_launcher_and_easy_services.md),
  [./40_backend_verdict_pipeline.md](./40_backend_verdict_pipeline.md)
- Official: EOS Anti-Cheat integration guide
  <https://dev.epicgames.com/docs/game-services/anti-cheat>; UE pak
  signing docs <https://dev.epicgames.com/documentation/unreal-engine>
  (IoStore/pak signing sections)
