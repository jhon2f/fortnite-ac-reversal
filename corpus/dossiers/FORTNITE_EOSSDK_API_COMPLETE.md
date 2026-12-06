# EOSSDK-Win64-Shipping.dll — complete EAC SDK API surface

The bridge between Fortnite and EAC. 45.6 MB, x86-64, located at
`C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`.

## Totals (byte-verified)

- **1,086 total exports**
- **57 `EOS_AntiCheat*` exports** (the complete anti-cheat API)
- 29 import DLLs, 505 import functions total
- Statically linked with MSVCP140 + VCRUNTIME140

## Complete EAC_SDK API surface (57 exports)

### Platform interface getters (2)

```c
EOS_Platform_GetAntiCheatClientInterface(EOS_HPlatform) → EOS_HAntiCheatClient
EOS_Platform_GetAntiCheatServerInterface(EOS_HPlatform) → EOS_HAntiCheatServer
```

### Client-side API (28 exports)

#### Session lifecycle
- `EOS_AntiCheatClient_BeginSession` — start anti-cheat session
- `EOS_AntiCheatClient_EndSession` — end session

#### Peer registration (P2P mode)
- `EOS_AntiCheatClient_RegisterPeer` — register a connected peer
- `EOS_AntiCheatClient_UnregisterPeer`

#### Status polling / event callbacks
- `EOS_AntiCheatClient_PollStatus` — periodic status check
- `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` — **CHEAT DETECTION CALLBACK**
- `EOS_AntiCheatClient_AddNotifyPeerActionRequired` — peer action required (kick/report)
- `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` — peer auth state change
- `EOS_AntiCheatClient_AddNotifyMessageToPeer` — outbound peer message
- `EOS_AntiCheatClient_AddNotifyMessageToServer` — outbound server message
- Each has a `Remove*` counterpart

#### Message protection (encryption/authentication)
- `EOS_AntiCheatClient_ProtectMessage` — encrypt+sign outbound game message
- `EOS_AntiCheatClient_UnprotectMessage` — verify+decrypt inbound game message
- `EOS_AntiCheatClient_GetProtectMessageOutputLength` — size computation

#### Inbound messages
- `EOS_AntiCheatClient_ReceiveMessageFromPeer`
- `EOS_AntiCheatClient_ReceiveMessageFromServer`

#### Configuration
- `EOS_AntiCheatClient_GetPersistentSetting` / `SetPersistentSetting`
- `EOS_AntiCheatClient_GetSystemConfig`
- `EOS_AntiCheatClient_GetSystemRequirementStatus` — **HW requirements check**
- `EOS_AntiCheatClient_GetModuleBuildId` — EAC module build identifier

#### External integrity
- `EOS_AntiCheatClient_AddExternalIntegrityCatalog` — add custom cheat signatures

#### Reserved
- `EOS_AntiCheatClient_Reserved02`

### Server-side API (28 exports)

#### Session lifecycle
- `EOS_AntiCheatServer_BeginSession`
- `EOS_AntiCheatServer_EndSession`

#### Client registration
- `EOS_AntiCheatServer_RegisterClient` / `UnregisterClient`
- `EOS_AntiCheatServer_SetClientDetails`
- `EOS_AntiCheatServer_SetClientNetworkState`

#### Game event logging (the "evidence trail")

These are called every game tick / event — EAC accumulates evidence
server-side to detect cheats via server-side telemetry:

- `EOS_AntiCheatServer_LogEvent` — generic event log
- `EOS_AntiCheatServer_LogGameRoundStart` / `LogGameRoundEnd`
- `EOS_AntiCheatServer_LogPlayerSpawn` / `LogPlayerDespawn`
- `EOS_AntiCheatServer_LogPlayerRevive`
- `EOS_AntiCheatServer_LogPlayerTakeDamage`
- `EOS_AntiCheatServer_LogPlayerTick` — **called EVERY PLAYER TICK**
- `EOS_AntiCheatServer_LogPlayerUseAbility`
- `EOS_AntiCheatServer_LogPlayerUseWeapon`
- `EOS_AntiCheatServer_RegisterEvent` — register custom event type

#### Session identity
- `EOS_AntiCheatServer_SetGameSessionId`

#### Message protection
- `EOS_AntiCheatServer_ProtectMessage` / `UnprotectMessage`
- `EOS_AntiCheatServer_GetProtectMessageOutputLength`

#### Status callbacks
- `EOS_AntiCheatServer_AddNotifyClientActionRequired` — kick/ban action
- `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged`
- `EOS_AntiCheatServer_AddNotifyMessageToClient`
- Each has `Remove*` counterpart

#### Inbound
- `EOS_AntiCheatServer_ReceiveMessageFromClient`

## What this tells us about EAC architecture

Fortnite's anti-cheat loop through the EOSSDK:

### Game startup
1. `EOS_Platform_GetAntiCheatClientInterface` → get client handle
2. `EOS_AntiCheatClient_BeginSession` → start session
3. Register callbacks:
   - `AddNotifyClientIntegrityViolated` (fires when CHEAT detected)
   - `AddNotifyPeerActionRequired`
   - `AddNotifyMessageToServer`/`ToPeer`

### Every frame
4. `EOS_AntiCheatClient_PollStatus` → periodic check
5. For each outbound game message to peer/server:
   - `EOS_AntiCheatClient_ProtectMessage` → wraps in anti-cheat envelope
6. For each inbound message:
   - `EOS_AntiCheatClient_UnprotectMessage` → unwrap/verify

### Server side
7. `BeginSession` → start server-side anti-cheat
8. For each connecting player: `RegisterClient` + `SetClientDetails`
9. Every player tick: `LogPlayerTick` (kinematic state capture)
10. On weapon use: `LogPlayerUseWeapon` (which gun, target, hit/miss)
11. On ability: `LogPlayerUseAbility` (powerup, skill use)
12. On damage: `LogPlayerTakeDamage` (attacker, victim, amount)
13. On round transitions: `LogGameRoundStart` / `LogGameRoundEnd`

### If cheat detected
14. Server receives evidence from telemetry logs
15. EAC backend analyzes (ML + heuristics)
16. Server signals: `NotifyClientActionRequired` (kick/ban)
17. Client receives: `NotifyClientIntegrityViolated`

## Key architectural insights

1. **Server-side logging is PERVASIVE**: every player tick + every damage
   + every weapon use + every ability use is logged. EAC gets an exhaustive
   evidence trail to detect cheats via statistical anomalies (aim
   patterns, impossible movement, etc.).

2. **Message protection = authenticated encryption**: Both client-to-server
   and peer-to-peer messages are wrapped by EAC. Prevents message
   replay, modification, or spoofing.

3. **System requirement status check** — `GetSystemRequirementStatus`
   validates the player's hardware meets EAC requirements (likely:
   Secure Boot enabled, TPM present, modern Windows build). This is
   the 2024/2025 EAC requirement that gates Fortnite play.

4. **External integrity catalogs** — games can add their own anti-cheat
   signatures via `AddExternalIntegrityCatalog`. Fortnite likely uses
   this for Fortnite-specific hooks/cheat patterns beyond EAC's
   generic set.

5. **Peer-to-peer support** — EAC also works in P2P game modes
   (RegisterPeer, MessageToPeer, PeerAuthStatusChanged). Not just
   client-server.

## Static linking

EOSSDK is statically linked with:
- MSVC runtime (MSVCP140, VCRUNTIME140)
- crypto (CRYPT32 + WINTRUST for sig verification)
- network (WS2_32 + WINHTTP for HTTP to Epic)
- windows API (KERNEL32 + USER32 + ADVAPI32)

## Section layout

| Section | VSize | Role |
|---------|-------|------|
| .text | 0x1a74901 (27 MB) | code |
| malloc_h | 0x7d9 | heap metadata |
| .rodata | 0x8c0 | read-only data |
| .rdata | 0x11e9932 (18 MB) | import tables, strings, constants |
| .data | 0x11b788 (1.1 MB) | mutable data |
| .pdata | 0xec5ec | exception unwind |
| **.eos** | **0xa4** | **custom EOS section** (164 B) |
| _RDATA | 0x2308 | extra read-only |
| .rsrc | 0x68a8 | resources |
| .reloc | 0x1bec4 | relocations |

**Custom `.eos` section** (164 B) — EOS SDK metadata/identifier.

## FortniteClient-Win64-Shipping.exe (the real game, 508 MB)

**Fully packed/protected**:
- 4 sections, ALL with NULL names (8 zero bytes each)
- NO imports visible in PE header
- EntryPoint = 0x140000000 (directly at PE header — unusual)
- TLS callback at 0x15e4f4800 does runtime API resolution
- TLS callback builds DLL names ("kernelbase.dll", "ntdll.dll") on
  stack byte-by-byte (anti-static-analysis technique)

**Static analysis of EAC integration in the game exe itself is
blocked by packer**. The game's EAC calls only materialize at runtime
after the packer unpacks the real code.

**But EOSSDK-Win64-Shipping.dll (this file) exports the complete
anti-cheat API surface** — so we know EXACTLY what the game can do
with EAC, even without disassembling the game's unpacked code.
