# EOS_AntiCheat Exports — Full Catalog + Caller Fanout

Generated: 2026-11-24 22:25:52

Binary: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
Image base: `0x0000000180000000`

- Total EOS_AntiCheat* exports: **55**
- Unique vtable slot offsets: **28**
- Interfaces identified (non-empty prefix groups): **2** / 3
- `EOS_AntiCheatClient_*`: **27**
- `EOS_AntiCheatServer_*`: **28**
- `EOS_AntiCheatCommon_*`: **0**
- Total pointer-value hits across all exports: **0**

## Full export table

| export | rva | va | pattern | slot | prefix | ptr_hits | e8_callers |
|---|---|---|---|---|---|---:|---:|
| `EOS_AntiCheatClient_AddNotifyMessageToServer` | 0xe74c00 | 0x180e74c00 | call-return | 0x0 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_RemoveNotifyMessageToServer` | 0xe74c70 | 0x180e74c70 | call-return-nostd | 0x8 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_AddNotifyMessageToPeer` | 0xe74cd0 | 0x180e74cd0 | call-return | 0x10 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` | 0xe74d40 | 0x180e74d40 | call-return-nostd | 0x18 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | 0xe74da0 | 0x180e74da0 | call-return | 0x20 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` | 0xe74e10 | 0x180e74e10 | call-return-nostd | 0x28 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | 0xe74e70 | 0x180e74e70 | call-return | 0x30 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` | 0xe74ee0 | 0x180e74ee0 | call-return-nostd | 0x38 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | 0xe74f40 | 0x180e74f40 | call-return | 0x40 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` | 0xe74fb0 | 0x180e74fb0 | call-return-nostd | 0x48 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_BeginSession` | 0xe75010 | 0x180e75010 | call-return | 0x50 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_EndSession` | 0xe75080 | 0x180e75080 | call-return | 0x58 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_PollStatus` | 0xe750f0 | 0x180e750f0 | call-return | 0x60 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_GetSystemConfig` | 0xe75160 | 0x180e75160 | call-return | 0x68 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_Reserved02` | 0xe751d0 | 0x180e751d0 | call-return | 0x70 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_GetModuleBuildId` | 0xe75240 | 0x180e75240 | call-return | 0x78 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_GetSystemRequirementStatus` | 0xe752b0 | 0x180e752b0 | call-return | 0x80 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_GetPersistentSetting` | 0xe75330 | 0x180e75330 | call-return | 0x88 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_SetPersistentSetting` | 0xe753a0 | 0x180e753a0 | call-return | 0x90 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_AddExternalIntegrityCatalog` | 0xe75410 | 0x180e75410 | call-return | 0x98 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_ReceiveMessageFromServer` | 0xe75480 | 0x180e75480 | call-return | 0xa0 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_GetProtectMessageOutputLength` | 0xe754f0 | 0x180e754f0 | call-return | 0xa8 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_ProtectMessage` | 0xe75560 | 0x180e75560 | call-return | 0xb0 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_UnprotectMessage` | 0xe755e0 | 0x180e755e0 | call-return | 0xb8 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_RegisterPeer` | 0xe75660 | 0x180e75660 | call-return | 0xc0 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_UnregisterPeer` | 0xe756d0 | 0x180e756d0 | call-return | 0xc8 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatClient_ReceiveMessageFromPeer` | 0xe75740 | 0x180e75740 | call-return | 0xd0 | EOS_AntiCheatClient_ | 0 | 0 |
| `EOS_AntiCheatServer_AddNotifyMessageToClient` | 0xe757b0 | 0x180e757b0 | call-return | 0x0 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_RemoveNotifyMessageToClient` | 0xe75820 | 0x180e75820 | call-return-nostd | 0x8 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_AddNotifyClientActionRequired` | 0xe75880 | 0x180e75880 | call-return | 0x10 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` | 0xe758f0 | 0x180e758f0 | call-return-nostd | 0x18 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | 0xe75950 | 0x180e75950 | call-return | 0x20 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` | 0xe759c0 | 0x180e759c0 | call-return-nostd | 0x28 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_BeginSession` | 0xe75a20 | 0x180e75a20 | call-return | 0x30 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_EndSession` | 0xe75a90 | 0x180e75a90 | call-return | 0x38 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_RegisterClient` | 0xe75b00 | 0x180e75b00 | call-return | 0x40 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_UnregisterClient` | 0xe75b70 | 0x180e75b70 | call-return | 0x48 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_ReceiveMessageFromClient` | 0xe75be0 | 0x180e75be0 | call-return | 0x50 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_SetClientDetails` | 0xe75c50 | 0x180e75c50 | call-return | 0x58 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_SetGameSessionId` | 0xe75cc0 | 0x180e75cc0 | call-return | 0x60 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_SetClientNetworkState` | 0xe75d30 | 0x180e75d30 | call-return | 0x68 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_GetProtectMessageOutputLength` | 0xe75da0 | 0x180e75da0 | call-return | 0x70 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_ProtectMessage` | 0xe75e10 | 0x180e75e10 | call-return | 0x78 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_UnprotectMessage` | 0xe75e80 | 0x180e75e80 | call-return | 0x80 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_RegisterEvent` | 0xe75f00 | 0x180e75f00 | call-return | 0x88 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogEvent` | 0xe75f70 | 0x180e75f70 | call-return | 0x90 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogGameRoundStart` | 0xe75fe0 | 0x180e75fe0 | call-return | 0x98 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogGameRoundEnd` | 0xe76050 | 0x180e76050 | call-return | 0xa0 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogPlayerSpawn` | 0xe760c0 | 0x180e760c0 | call-return | 0xa8 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogPlayerDespawn` | 0xe76130 | 0x180e76130 | call-return | 0xb0 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogPlayerRevive` | 0xe761a0 | 0x180e761a0 | call-return | 0xb8 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogPlayerTick` | 0xe76210 | 0x180e76210 | call-return | 0xc0 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogPlayerUseWeapon` | 0xe76280 | 0x180e76280 | call-return | 0xc8 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogPlayerUseAbility` | 0xe762f0 | 0x180e762f0 | call-return | 0xd0 | EOS_AntiCheatServer_ | 0 | 0 |
| `EOS_AntiCheatServer_LogPlayerTakeDamage` | 0xe76360 | 0x180e76360 | call-return | 0xd8 | EOS_AntiCheatServer_ | 0 | 0 |

## Interface groupings

### `EOS_AntiCheatClient_*` (27 exports, 27 unique slots)

Slots: 0x0, 0x8, 0x10, 0x18, 0x20, 0x28, 0x30, 0x38, 0x40, 0x48, 0x50, 0x58, 0x60, 0x68, 0x70, 0x78, 0x80, 0x88, 0x90, 0x98, 0xa0, 0xa8, 0xb0, 0xb8, 0xc0, 0xc8, 0xd0

| export | slot | pattern |
|---|---|---|
| `EOS_AntiCheatClient_AddNotifyMessageToServer` | 0x0 | call-return |
| `EOS_AntiCheatClient_RemoveNotifyMessageToServer` | 0x8 | call-return-nostd |
| `EOS_AntiCheatClient_AddNotifyMessageToPeer` | 0x10 | call-return |
| `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` | 0x18 | call-return-nostd |
| `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | 0x20 | call-return |
| `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` | 0x28 | call-return-nostd |
| `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | 0x30 | call-return |
| `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` | 0x38 | call-return-nostd |
| `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | 0x40 | call-return |
| `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` | 0x48 | call-return-nostd |
| `EOS_AntiCheatClient_BeginSession` | 0x50 | call-return |
| `EOS_AntiCheatClient_EndSession` | 0x58 | call-return |
| `EOS_AntiCheatClient_PollStatus` | 0x60 | call-return |
| `EOS_AntiCheatClient_GetSystemConfig` | 0x68 | call-return |
| `EOS_AntiCheatClient_Reserved02` | 0x70 | call-return |
| `EOS_AntiCheatClient_GetModuleBuildId` | 0x78 | call-return |
| `EOS_AntiCheatClient_GetSystemRequirementStatus` | 0x80 | call-return |
| `EOS_AntiCheatClient_GetPersistentSetting` | 0x88 | call-return |
| `EOS_AntiCheatClient_SetPersistentSetting` | 0x90 | call-return |
| `EOS_AntiCheatClient_AddExternalIntegrityCatalog` | 0x98 | call-return |
| `EOS_AntiCheatClient_ReceiveMessageFromServer` | 0xa0 | call-return |
| `EOS_AntiCheatClient_GetProtectMessageOutputLength` | 0xa8 | call-return |
| `EOS_AntiCheatClient_ProtectMessage` | 0xb0 | call-return |
| `EOS_AntiCheatClient_UnprotectMessage` | 0xb8 | call-return |
| `EOS_AntiCheatClient_RegisterPeer` | 0xc0 | call-return |
| `EOS_AntiCheatClient_UnregisterPeer` | 0xc8 | call-return |
| `EOS_AntiCheatClient_ReceiveMessageFromPeer` | 0xd0 | call-return |

### `EOS_AntiCheatServer_*` (28 exports, 28 unique slots)

Slots: 0x0, 0x8, 0x10, 0x18, 0x20, 0x28, 0x30, 0x38, 0x40, 0x48, 0x50, 0x58, 0x60, 0x68, 0x70, 0x78, 0x80, 0x88, 0x90, 0x98, 0xa0, 0xa8, 0xb0, 0xb8, 0xc0, 0xc8, 0xd0, 0xd8

| export | slot | pattern |
|---|---|---|
| `EOS_AntiCheatServer_AddNotifyMessageToClient` | 0x0 | call-return |
| `EOS_AntiCheatServer_RemoveNotifyMessageToClient` | 0x8 | call-return-nostd |
| `EOS_AntiCheatServer_AddNotifyClientActionRequired` | 0x10 | call-return |
| `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` | 0x18 | call-return-nostd |
| `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | 0x20 | call-return |
| `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` | 0x28 | call-return-nostd |
| `EOS_AntiCheatServer_BeginSession` | 0x30 | call-return |
| `EOS_AntiCheatServer_EndSession` | 0x38 | call-return |
| `EOS_AntiCheatServer_RegisterClient` | 0x40 | call-return |
| `EOS_AntiCheatServer_UnregisterClient` | 0x48 | call-return |
| `EOS_AntiCheatServer_ReceiveMessageFromClient` | 0x50 | call-return |
| `EOS_AntiCheatServer_SetClientDetails` | 0x58 | call-return |
| `EOS_AntiCheatServer_SetGameSessionId` | 0x60 | call-return |
| `EOS_AntiCheatServer_SetClientNetworkState` | 0x68 | call-return |
| `EOS_AntiCheatServer_GetProtectMessageOutputLength` | 0x70 | call-return |
| `EOS_AntiCheatServer_ProtectMessage` | 0x78 | call-return |
| `EOS_AntiCheatServer_UnprotectMessage` | 0x80 | call-return |
| `EOS_AntiCheatServer_RegisterEvent` | 0x88 | call-return |
| `EOS_AntiCheatServer_LogEvent` | 0x90 | call-return |
| `EOS_AntiCheatServer_LogGameRoundStart` | 0x98 | call-return |
| `EOS_AntiCheatServer_LogGameRoundEnd` | 0xa0 | call-return |
| `EOS_AntiCheatServer_LogPlayerSpawn` | 0xa8 | call-return |
| `EOS_AntiCheatServer_LogPlayerDespawn` | 0xb0 | call-return |
| `EOS_AntiCheatServer_LogPlayerRevive` | 0xb8 | call-return |
| `EOS_AntiCheatServer_LogPlayerTick` | 0xc0 | call-return |
| `EOS_AntiCheatServer_LogPlayerUseWeapon` | 0xc8 | call-return |
| `EOS_AntiCheatServer_LogPlayerUseAbility` | 0xd0 | call-return |
| `EOS_AntiCheatServer_LogPlayerTakeDamage` | 0xd8 | call-return |

### `EOS_AntiCheatCommon_*` — (none)

## Slot collisions (multiple exports sharing a slot)

- `0x0`: EOS_AntiCheatClient_AddNotifyMessageToServer, EOS_AntiCheatServer_AddNotifyMessageToClient
- `0x8`: EOS_AntiCheatClient_RemoveNotifyMessageToServer, EOS_AntiCheatServer_RemoveNotifyMessageToClient
- `0x10`: EOS_AntiCheatClient_AddNotifyMessageToPeer, EOS_AntiCheatServer_AddNotifyClientActionRequired
- `0x18`: EOS_AntiCheatClient_RemoveNotifyMessageToPeer, EOS_AntiCheatServer_RemoveNotifyClientActionRequired
- `0x20`: EOS_AntiCheatClient_AddNotifyPeerActionRequired, EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged
- `0x28`: EOS_AntiCheatClient_RemoveNotifyPeerActionRequired, EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged
- `0x30`: EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged, EOS_AntiCheatServer_BeginSession
- `0x38`: EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged, EOS_AntiCheatServer_EndSession
- `0x40`: EOS_AntiCheatClient_AddNotifyClientIntegrityViolated, EOS_AntiCheatServer_RegisterClient
- `0x48`: EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated, EOS_AntiCheatServer_UnregisterClient
- `0x50`: EOS_AntiCheatClient_BeginSession, EOS_AntiCheatServer_ReceiveMessageFromClient
- `0x58`: EOS_AntiCheatClient_EndSession, EOS_AntiCheatServer_SetClientDetails
- `0x60`: EOS_AntiCheatClient_PollStatus, EOS_AntiCheatServer_SetGameSessionId
- `0x68`: EOS_AntiCheatClient_GetSystemConfig, EOS_AntiCheatServer_SetClientNetworkState
- `0x70`: EOS_AntiCheatClient_Reserved02, EOS_AntiCheatServer_GetProtectMessageOutputLength
- `0x78`: EOS_AntiCheatClient_GetModuleBuildId, EOS_AntiCheatServer_ProtectMessage
- `0x80`: EOS_AntiCheatClient_GetSystemRequirementStatus, EOS_AntiCheatServer_UnprotectMessage
- `0x88`: EOS_AntiCheatClient_GetPersistentSetting, EOS_AntiCheatServer_RegisterEvent
- `0x90`: EOS_AntiCheatClient_SetPersistentSetting, EOS_AntiCheatServer_LogEvent
- `0x98`: EOS_AntiCheatClient_AddExternalIntegrityCatalog, EOS_AntiCheatServer_LogGameRoundStart
- `0xa0`: EOS_AntiCheatClient_ReceiveMessageFromServer, EOS_AntiCheatServer_LogGameRoundEnd
- `0xa8`: EOS_AntiCheatClient_GetProtectMessageOutputLength, EOS_AntiCheatServer_LogPlayerSpawn
- `0xb0`: EOS_AntiCheatClient_ProtectMessage, EOS_AntiCheatServer_LogPlayerDespawn
- `0xb8`: EOS_AntiCheatClient_UnprotectMessage, EOS_AntiCheatServer_LogPlayerRevive
- `0xc0`: EOS_AntiCheatClient_RegisterPeer, EOS_AntiCheatServer_LogPlayerTick
- `0xc8`: EOS_AntiCheatClient_UnregisterPeer, EOS_AntiCheatServer_LogPlayerUseWeapon
- `0xd0`: EOS_AntiCheatClient_ReceiveMessageFromPeer, EOS_AntiCheatServer_LogPlayerUseAbility

## Pointer-value hits per export

Counts of 64-bit occurrences of each export's VA anywhere in the DLL (indirect-dispatch tables, .rdata refs).

| export | hit_count | first_offsets |
|---|---:|---|
| `EOS_AntiCheatClient_AddExternalIntegrityCatalog` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyMessageToPeer` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyMessageToServer` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | 0 |  |
| `EOS_AntiCheatClient_BeginSession` | 0 |  |
| `EOS_AntiCheatClient_EndSession` | 0 |  |
| `EOS_AntiCheatClient_GetModuleBuildId` | 0 |  |
| `EOS_AntiCheatClient_GetPersistentSetting` | 0 |  |
| `EOS_AntiCheatClient_GetProtectMessageOutputLength` | 0 |  |
| `EOS_AntiCheatClient_GetSystemConfig` | 0 |  |
| `EOS_AntiCheatClient_GetSystemRequirementStatus` | 0 |  |
| `EOS_AntiCheatClient_PollStatus` | 0 |  |
| `EOS_AntiCheatClient_ProtectMessage` | 0 |  |
| `EOS_AntiCheatClient_ReceiveMessageFromPeer` | 0 |  |
| `EOS_AntiCheatClient_ReceiveMessageFromServer` | 0 |  |
| `EOS_AntiCheatClient_RegisterPeer` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyMessageToServer` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` | 0 |  |
| `EOS_AntiCheatClient_Reserved02` | 0 |  |
| `EOS_AntiCheatClient_SetPersistentSetting` | 0 |  |
| `EOS_AntiCheatClient_UnprotectMessage` | 0 |  |
| `EOS_AntiCheatClient_UnregisterPeer` | 0 |  |
| `EOS_AntiCheatServer_AddNotifyClientActionRequired` | 0 |  |
| `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | 0 |  |
| `EOS_AntiCheatServer_AddNotifyMessageToClient` | 0 |  |
| `EOS_AntiCheatServer_BeginSession` | 0 |  |
| `EOS_AntiCheatServer_EndSession` | 0 |  |
| `EOS_AntiCheatServer_GetProtectMessageOutputLength` | 0 |  |
| `EOS_AntiCheatServer_LogEvent` | 0 |  |
| `EOS_AntiCheatServer_LogGameRoundEnd` | 0 |  |
| `EOS_AntiCheatServer_LogGameRoundStart` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerDespawn` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerRevive` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerSpawn` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerTakeDamage` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerTick` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerUseAbility` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerUseWeapon` | 0 |  |
| `EOS_AntiCheatServer_ProtectMessage` | 0 |  |
| `EOS_AntiCheatServer_ReceiveMessageFromClient` | 0 |  |
| `EOS_AntiCheatServer_RegisterClient` | 0 |  |
| `EOS_AntiCheatServer_RegisterEvent` | 0 |  |
| `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` | 0 |  |
| `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` | 0 |  |
| `EOS_AntiCheatServer_RemoveNotifyMessageToClient` | 0 |  |
| `EOS_AntiCheatServer_SetClientDetails` | 0 |  |
| `EOS_AntiCheatServer_SetClientNetworkState` | 0 |  |
| `EOS_AntiCheatServer_SetGameSessionId` | 0 |  |
| `EOS_AntiCheatServer_UnprotectMessage` | 0 |  |
| `EOS_AntiCheatServer_UnregisterClient` | 0 |  |

## E8 rel32 intra-module callers (per thunk)

| export | caller_count | caller_rvas (first 5) |
|---|---:|---|
| `EOS_AntiCheatClient_AddExternalIntegrityCatalog` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyMessageToPeer` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyMessageToServer` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | 0 |  |
| `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | 0 |  |
| `EOS_AntiCheatClient_BeginSession` | 0 |  |
| `EOS_AntiCheatClient_EndSession` | 0 |  |
| `EOS_AntiCheatClient_GetModuleBuildId` | 0 |  |
| `EOS_AntiCheatClient_GetPersistentSetting` | 0 |  |
| `EOS_AntiCheatClient_GetProtectMessageOutputLength` | 0 |  |
| `EOS_AntiCheatClient_GetSystemConfig` | 0 |  |
| `EOS_AntiCheatClient_GetSystemRequirementStatus` | 0 |  |
| `EOS_AntiCheatClient_PollStatus` | 0 |  |
| `EOS_AntiCheatClient_ProtectMessage` | 0 |  |
| `EOS_AntiCheatClient_ReceiveMessageFromPeer` | 0 |  |
| `EOS_AntiCheatClient_ReceiveMessageFromServer` | 0 |  |
| `EOS_AntiCheatClient_RegisterPeer` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyMessageToServer` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` | 0 |  |
| `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` | 0 |  |
| `EOS_AntiCheatClient_Reserved02` | 0 |  |
| `EOS_AntiCheatClient_SetPersistentSetting` | 0 |  |
| `EOS_AntiCheatClient_UnprotectMessage` | 0 |  |
| `EOS_AntiCheatClient_UnregisterPeer` | 0 |  |
| `EOS_AntiCheatServer_AddNotifyClientActionRequired` | 0 |  |
| `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | 0 |  |
| `EOS_AntiCheatServer_AddNotifyMessageToClient` | 0 |  |
| `EOS_AntiCheatServer_BeginSession` | 0 |  |
| `EOS_AntiCheatServer_EndSession` | 0 |  |
| `EOS_AntiCheatServer_GetProtectMessageOutputLength` | 0 |  |
| `EOS_AntiCheatServer_LogEvent` | 0 |  |
| `EOS_AntiCheatServer_LogGameRoundEnd` | 0 |  |
| `EOS_AntiCheatServer_LogGameRoundStart` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerDespawn` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerRevive` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerSpawn` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerTakeDamage` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerTick` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerUseAbility` | 0 |  |
| `EOS_AntiCheatServer_LogPlayerUseWeapon` | 0 |  |
| `EOS_AntiCheatServer_ProtectMessage` | 0 |  |
| `EOS_AntiCheatServer_ReceiveMessageFromClient` | 0 |  |
| `EOS_AntiCheatServer_RegisterClient` | 0 |  |
| `EOS_AntiCheatServer_RegisterEvent` | 0 |  |
| `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` | 0 |  |
| `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` | 0 |  |
| `EOS_AntiCheatServer_RemoveNotifyMessageToClient` | 0 |  |
| `EOS_AntiCheatServer_SetClientDetails` | 0 |  |
| `EOS_AntiCheatServer_SetClientNetworkState` | 0 |  |
| `EOS_AntiCheatServer_SetGameSessionId` | 0 |  |
| `EOS_AntiCheatServer_UnprotectMessage` | 0 |  |
| `EOS_AntiCheatServer_UnregisterClient` | 0 |  |

_No intra-EOSSDK E8 calls to any AntiCheat thunk — thunks are externally dispatched only._

## Most-referenced export

- **EOS_AntiCheatClient_AddExternalIntegrityCatalog** — 0 pointer-value hits, slot=0x98

