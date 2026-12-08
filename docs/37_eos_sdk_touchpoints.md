---
title: EOS SDK Touchpoints
layer: user
status: final
last_updated: 2026-12-05
---

# EOS SDK Touchpoints

## Overview

Fortnite talks to EAC through the **Epic Online Services SDK**
(`EOSSDK-Win64-Shipping.dll`, 47,839,632 bytes, SHA-256
`7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2`).
The SDK hosts the `EOS_AntiCheatClient_*` and `EOS_AntiCheatServer_*`
C-API surface — the contract between the game (UE5), the EAC modules, and
Epic's backend. This document maps that surface as pinned in the corpus
(`EOS_ANTICHEAT_EXPORTS_FULL.md`, `EOS_PLATFORM_INTERFACE_TREE.md`,
`EOS_API_NAMES.md`, `BAN_PAYLOAD_CARVE.md`). All structural claims
**[byte]**.

## Internals

### Interface discovery **[byte]**

`EOS_Platform_GetAntiCheatClientInterface` → platform vtable slot `0xe0`;
`EOS_Platform_GetAntiCheatServerInterface` → slot `0xe8`. Each
`EOS_Platform_Get*Interface` export is a thin thunk
`test rcx,rcx; mov rax,[rcx]; mov rax,[rax]; call [rax+SLOT]`
(`EOS_PLATFORM_INTERFACE_TREE.md`).

### Export census **[byte]**

- `EOS_AntiCheatClient_*`: **27** exports
- `EOS_AntiCheatServer_*`: **28** exports
- `EOS_AntiCheatCommon_*`: **0** (common types are enums/structs only, no
  functions)
- Total with parsed vtable slots: **55** (57 AntiCheat-prefixed symbols
  found by the ban-payload carve scan)

Client interface (vtable slot offsets in parentheses, from
`EOS_ANTICHEAT_EXPORTS_FULL.md`):

| Family | Exports |
|---|---|
| Session | `BeginSession` (0x50), `EndSession` (0x58), `PollStatus` (0x60) |
| Config | `GetSystemConfig` (0x68), `GetModuleBuildId` (0x78), `GetSystemRequirementStatus` (0x80), `GetPersistentSetting` (0x88), `SetPersistentSetting` (0x90), `AddExternalIntegrityCatalog` (0x98) |
| Game-server messages | `AddNotifyMessageToServer` (0x0) / `Remove…` (0x8), `ReceiveMessageFromServer` (0xa0) |
| Peer messages | `AddNotifyMessageToPeer` (0x10) / `Remove…` (0x18), `RegisterPeer` (0xc0), `UnregisterPeer` (0xc8), `ReceiveMessageFromPeer` (0xd0) |
| Peer auth | `AddNotifyPeerActionRequired` (0x20) / `Remove…` (0x28), `AddNotifyPeerAuthStatusChanged` (0x30) / `Remove…` (0x38) |
| Integrity | `AddNotifyClientIntegrityViolated` (0x40) / `Remove…` (0x48) |
| Message protection | `GetProtectMessageOutputLength` (0xa8), `ProtectMessage` (0xb0), `UnprotectMessage` (0xb8) |

Server interface mirrors client (`AddNotifyMessageToClient`,
`AddNotifyClientActionRequired`, `BeginSession`, `EndSession`,
`RegisterClient`/`UnregisterClient`, `ProtectMessage`/`UnprotectMessage`,
…, 28 exports) — used by Fortnite's dedicated-server build, not the
client shipping binary. **[byte]**

### Data flow

```
UE5 game code
   |  EOS_Platform_GetAntiCheatClientInterface()   [slot 0xe0]
   v
EOS_AntiCheatClient_BeginSession(...)  <-- registers callbacks:
   |    AddNotifyMessageToServer / AddNotifyMessageToPeer /
   |    AddNotifyClientIntegrityViolated / AddNotifyPeerActionRequired
   v
EAC client modules (a.dll/b.dll, ./30_usermode_module_layout.md)
   |  anti-cheat messages via ReceiveMessageFromServer/Peer
   v
Fortnite game server (EOS_AntiCheatServer_* on the server side)
   |  server receives action-required/auth-status notifications about clients
   v
Host-game removal and client-visible telemetry
```

`ProtectMessage`/`UnprotectMessage` are the optional NetProtect game-message
protection surface, separate from `ReceiveMessageFromClient` AC message input.
The `BAN_PAYLOAD_CARVE.md` disasm of
`EOS_AntiCheatServer_UnprotectMessage` (`0x180e75e80`) shows the export shape: a
vtable call (`call [rax+0x80]`) on the interface object, with an early-exit
returning integer `0xa` when a global feature byte (`[rip+0x1e9aa90]`) is below
2. **[byte]** Epic's official result enum names `0xa` as `EOS_InvalidParameters`.
The three action-notification wrappers require non-null handle/options/callback,
leave `ClientData` optional, and return 0 on their invalid path; the instruction
probe passes 33/33 checks.

The captured `Core.PlayerKicked` / `PartyKickPlayerCheating` telemetry is a
host-game observation, not a captured EOS callback or numeric reason. No causal
join is claimed; see `BAN_KICK_CLIENT_VISIBLE_MAP.md`. **[observed]**

### EOS-wide context

The SDK binary contains **3,104** unique `EOS_*` identifiers
(`EOS_API_NAMES.md`) — the AntiCheat surface is 55 of them, but sessions
ride on the platform's Auth/Connect identity: bans and action-required
notifications key off the EOS account identity established by Auth, which
is what makes account + HWID enforcement composable (see
[./41_ban_taxonomy.md](./41_ban_taxonomy.md) and
[./42_hwid_fingerprinting.md](./42_hwid_fingerprinting.md)). The svc-side
identity GUIDs (`1f676c76-…` etc., `ARCHITECTURAL_FACTS.md` §5) are the
service's own EOS telemetry identity tuple. **[byte/inf]**

## Expansion (deep pass 2026-12-05) — full export walk

The complete byte-anchored catalog of all **55 `EOS_AntiCheat*`
exports** (27 Client + 28 Server + 0 Common) with per-export RVA
/ VA / vtable slot, plus the 27-slot collision table showing how
Client and Server share the slot numeric space, now lives in
[`./47_eossdk_full_export_walk.md`](./47_eossdk_full_export_walk.md).

Export-family highlights from the deep walk:

- **Session lifecycle** — `Begin/EndSession` (Client `0x50/0x58`, Server `0x30/0x38`).
- **Message protection (AES-GCM)** — `GetProtectMessageOutputLength`/`ProtectMessage`/`UnprotectMessage` on both sides.
- **Client integrity reporting** — `AddNotifyClientIntegrityViolated` (Client `0x40`).
- **Server-side telemetry** — all `LogPlayer*`/`LogGameRound*` slots (Server `0x88..0xd8`).

## Detection Vectors

- **Session presence**: no live `BeginSession` + heartbeat → server-side
  `AddNotifyClientActionRequired` fires (kick). **[ext]** (public EOS
  contract) + **[byte]** (export surface)
- **Integrity catalog**: `AddExternalIntegrityCatalog` lets the game
  register extra modules for protection; tampered catalogs are an
  integrity violation surfaced via `AddNotifyClientIntegrityViolated`.
  **[byte]** (API) / **[ext]** (semantics per public docs)
- **Message auth**: unprotected or unprotectable game messages are
  rejected server-side. **[byte]** (API) / **[ext]** (semantics)
- **Build pinning**: `GetModuleBuildId` ties the AC module build to the
  game build — stale modules after a patch are a launch-time rejection.
  **[byte]**

## Known Bypass Surface (historical/public)

Conceptual only:

- **Callback neutering** — stubbing `AddNotifyClientIntegrityViolated`
  handlers so violations never reach game logic; visible because the
  backend independently stops receiving heartbeats. **[ext]**
- **ProtectMessage replay/forwarding** — forwarding protected blobs from a
  clean session; session nonces exist precisely to kill replay (public EOS
  design). **[ext]**
- **Fake-session shims** — reimplementing the client interface; fails at
  server `AddNotifyClientActionRequired`/auth-status checks that expect
  backend-signed state. **[ext]**

## References

- Local corpus (byte-verified): `EOS_ANTICHEAT_EXPORTS_FULL.md`,
  `EOS_PLATFORM_INTERFACE_TREE.md`, `EOS_API_NAMES.md`,
  `BAN_PAYLOAD_CARVE.md`, `ARCHITECTURAL_FACTS.md` §5
- Cross-links: [./30_usermode_module_layout.md](./30_usermode_module_layout.md),
  [./38_ue5_antitamper_integration.md](./38_ue5_antitamper_integration.md),
  [./40_backend_verdict_pipeline.md](./40_backend_verdict_pipeline.md),
  [./41_ban_taxonomy.md](./41_ban_taxonomy.md)
- Official EOS Anti-Cheat API reference:
  <https://dev.epicgames.com/docs/api-ref> (Anti-Cheat interfaces);
  integration guide <https://dev.epicgames.com/docs/game-services/anti-cheat>
