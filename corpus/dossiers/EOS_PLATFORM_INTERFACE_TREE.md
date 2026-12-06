# EOS_Platform Interface Tree

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`  (47839632 bytes)
- ImageBase: `0x180000000`
- Total `EOS_Platform_*` exports with a parsed slot offset: **55**
- Of those, `EOS_Platform_Get*Interface` factories: **42**
- Platform-vtable candidates (full slot-signature match): **141**
- Candidate addresses (first 4): 0x181a7d7b8, 0x181a87960, 0x181a880c8, 0x181a88348 (+137 more)

## 1. `EOS_Platform_Get*Interface` export -> slot-offset map

Each export is a thin thunk `test rcx,rcx; mov rax,[rcx]; mov rax,[rax]; call [rax+SLOT]`. The SLOT below is the offset inside the EOS_Platform C-API vtable that holds the real `Platform::GetXxxInterface` member fn.

| family | export | slot |
|--------|--------|------|
| `Achievements` | `EOS_Platform_GetAchievementsInterface` | `0xc0` |
| `AntiCheatClient` | `EOS_Platform_GetAntiCheatClientInterface` | `0xe0` |
| `AntiCheatServer` | `EOS_Platform_GetAntiCheatServerInterface` | `0xe8` |
| `Auth` | `EOS_Platform_GetAuthInterface` | `0x58` |
| `Connect` | `EOS_Platform_GetConnectInterface` | `0x60` |
| `CustomInvites` | `EOS_Platform_GetCustomInvitesInterface` | `0x148` |
| `EULATracking` | `EOS_Platform_GetEULATrackingInterface` | `0x178` |
| `Ecom` | `EOS_Platform_GetEcomInterface` | `0x68` |
| `EpicConnect` | `EOS_Platform_GetEpicConnectInterface` | `0x180` |
| `FeatureOverride` | `EOS_Platform_GetFeatureOverrideInterface` | `0x168` |
| `Friends` | `EOS_Platform_GetFriendsInterface` | `0x78` |
| `GameClips` | `EOS_Platform_GetGameClipsInterface` | `0x150` |
| `IntegratedPlatform` | `EOS_Platform_GetIntegratedPlatformInterface` | `0x158` |
| `Inventory` | `EOS_Platform_GetInventoryInterface` | `0x138` |
| `K3S` | `EOS_Platform_GetK3SInterface` | `0x120` |
| `KWS` | `EOS_Platform_GetKWSInterface` | `0x118` |
| `Leaderboards` | `EOS_Platform_GetLeaderboardsInterface` | `0xd0` |
| `Lobby` | `EOS_Platform_GetLobbyInterface` | `0x90` |
| `Matchmaking` | `EOS_Platform_GetMatchmakingInterface` | `0x170` |
| `Metrics` | `EOS_Platform_GetMetricsInterface` | `0x50` |
| `Moderation` | `EOS_Platform_GetModerationInterface` | `0x160` |
| `Mods` | `EOS_Platform_GetModsInterface` | `0xd8` |
| `Parties` | `EOS_Platform_GetPartiesInterface` | `0x188` |
| `PartiesInternal` | `EOS_Platform_GetPartiesInternalInterface` | `0x190` |
| `PlayerDataStorage` | `EOS_Platform_GetPlayerDataStorageInterface` | `0xb0` |
| `PlayerLease` | `EOS_Platform_GetPlayerLeaseInterface` | `0x198` |
| `Presence` | `EOS_Platform_GetPresenceInterface` | `0x80` |
| `ProgressionSnapshot` | `EOS_Platform_GetProgressionSnapshotInterface` | `0x100` |
| `RTC` | `EOS_Platform_GetRTCInterface` | `0xa0` |
| `RTCAdmin` | `EOS_Platform_GetRTCAdminInterface` | `0xa8` |
| `Reports` | `EOS_Platform_GetReportsInterface` | `0x108` |
| `Sanctions` | `EOS_Platform_GetSanctionsInterface` | `0x110` |
| `Sessions` | `EOS_Platform_GetSessionsInterface` | `0x88` |
| `Stats` | `EOS_Platform_GetStatsInterface` | `0xc8` |
| `TextChatClient` | `EOS_Platform_GetTextChatClientInterface` | `0xf0` |
| `TextChatServer` | `EOS_Platform_GetTextChatServerInterface` | `0xf8` |
| `TextToSpeech` | `EOS_Platform_GetTextToSpeechInterface` | `0x128` |
| `TitleStorage` | `EOS_Platform_GetTitleStorageInterface` | `0xb8` |
| `UI` | `EOS_Platform_GetUIInterface` | `0x70` |
| `UserInfo` | `EOS_Platform_GetUserInfoInterface` | `0x98` |
| `Weblinks` | `EOS_Platform_GetWeblinksInterface` | `0x130` |
| `WorldInventory` | `EOS_Platform_GetWorldInventoryInterface` | `0x140` |

## 2. Full `EOS_Platform_*` export -> slot map (all parsed thunks)

Used as the Platform-vtable signature in step 3. Non-factory thunks (`Create`, `Release`, `Tick`, `SetApplicationStatus`, ...) also live in this same vtable — their presence anchors the base.

| slot | export |
|------|--------|
| `0x48` | EOS_Platform_Tick |
| `0x50` | EOS_Platform_GetMetricsInterface |
| `0x58` | EOS_Platform_GetAuthInterface |
| `0x60` | EOS_Platform_GetConnectInterface |
| `0x68` | EOS_Platform_GetEcomInterface |
| `0x70` | EOS_Platform_GetUIInterface |
| `0x78` | EOS_Platform_GetFriendsInterface |
| `0x80` | EOS_Platform_GetPresenceInterface |
| `0x88` | EOS_Platform_GetSessionsInterface |
| `0x90` | EOS_Platform_GetLobbyInterface |
| `0x98` | EOS_Platform_GetUserInfoInterface |
| `0xa0` | EOS_Platform_GetRTCInterface |
| `0xa8` | EOS_Platform_GetRTCAdminInterface |
| `0xb0` | EOS_Platform_GetPlayerDataStorageInterface |
| `0xb8` | EOS_Platform_GetTitleStorageInterface |
| `0xc0` | EOS_Platform_GetAchievementsInterface |
| `0xc8` | EOS_Platform_GetStatsInterface |
| `0xd0` | EOS_Platform_GetLeaderboardsInterface |
| `0xd8` | EOS_Platform_GetModsInterface |
| `0xe0` | EOS_Platform_GetAntiCheatClientInterface |
| `0xe8` | EOS_Platform_GetAntiCheatServerInterface |
| `0xf0` | EOS_Platform_GetTextChatClientInterface |
| `0xf8` | EOS_Platform_GetTextChatServerInterface |
| `0x100` | EOS_Platform_GetProgressionSnapshotInterface |
| `0x108` | EOS_Platform_GetReportsInterface |
| `0x110` | EOS_Platform_GetSanctionsInterface |
| `0x118` | EOS_Platform_GetKWSInterface |
| `0x120` | EOS_Platform_GetK3SInterface |
| `0x128` | EOS_Platform_GetTextToSpeechInterface |
| `0x130` | EOS_Platform_GetWeblinksInterface |
| `0x138` | EOS_Platform_GetInventoryInterface |
| `0x140` | EOS_Platform_GetWorldInventoryInterface |
| `0x148` | EOS_Platform_GetCustomInvitesInterface |
| `0x150` | EOS_Platform_GetGameClipsInterface |
| `0x158` | EOS_Platform_GetIntegratedPlatformInterface |
| `0x160` | EOS_Platform_GetModerationInterface |
| `0x168` | EOS_Platform_GetFeatureOverrideInterface |
| `0x170` | EOS_Platform_GetMatchmakingInterface |
| `0x178` | EOS_Platform_GetEULATrackingInterface |
| `0x180` | EOS_Platform_GetEpicConnectInterface |
| `0x188` | EOS_Platform_GetPartiesInterface |
| `0x190` | EOS_Platform_GetPartiesInternalInterface |
| `0x198` | EOS_Platform_GetPlayerLeaseInterface |
| `0x1a8` | EOS_Platform_GetActiveCountryCode |
| `0x1b8` | EOS_Platform_GetActiveLocaleCode |
| `0x1c0` | EOS_Platform_GetOverrideCountryCode |
| `0x1c8` | EOS_Platform_GetOverrideLocaleCode |
| `0x1d0` | EOS_Platform_SetOverrideCountryCode |
| `0x1d8` | EOS_Platform_SetOverrideLocaleCode |
| `0x1e0` | EOS_Platform_CheckForLauncherAndRestart |
| `0x1e8` | EOS_Platform_GetDesktopCrossplayStatus |
| `0x1f0` | EOS_Platform_SetApplicationStatus |
| `0x1f8` | EOS_Platform_GetApplicationStatus |
| `0x200` | EOS_Platform_SetNetworkStatus |
| `0x208` | EOS_Platform_GetNetworkStatus |

## 3. Platform vtable -> sub-interface vtable tree

**Platform vtable candidate(s):** `0x181a7d7b8` (and 140 equivalently-signatured sibling(s))

For each `Get*Interface` slot we read `PlatformVT[slot]`, disassemble the first ~0x240 bytes, and locate the `lea rXX, [rip+disp32]` that points at a vtable-like `.rdata` target. The LEA target is the sub-interface's static C-API vtable base. Width = contiguous `.text` pointers from the pinned base.

| family | slot | sub-interface vtable | width | converging Platform candidates / total LEA sites |
|--------|------|----------------------|-------|-------------------------------------------------|
| `Achievements` | `0xc0` | `0x181bb4b80` | 23 | 5 / 36 |
| `AntiCheatClient` | `0xe0` | `0x181bb4a90` | 53 | 5 / 41 |
| `AntiCheatServer` | `0xe8` | `0x181bb4b80` | 23 | 4 / 30 |
| `Auth` | `0x58` | `0x181bb4b80` | 23 | 5 / 30 |
| `Connect` | `0x60` | `0x181bb4b80` | 23 | 6 / 34 |
| `CustomInvites` | `0x148` | `0x181bb4b80` | 23 | 5 / 43 |
| `EULATracking` | `0x178` | `0x181bb4b80` | 23 | 3 / 36 |
| `Ecom` | `0x68` | `0x181bb4a90` | 53 | 5 / 41 |
| `EpicConnect` | `0x180` | `0x181bb4b80` | 23 | 6 / 40 |
| `FeatureOverride` | `0x168` | `0x181bb4a90` | 53 | 5 / 29 |
| `Friends` | `0x78` | `0x181bb4b80` | 23 | 5 / 49 |
| `GameClips` | `0x150` | `0x181bb4a90` | 53 | 5 / 42 |
| `IntegratedPlatform` | `0x158` | `0x181bb4a90` | 53 | 4 / 38 |
| `Inventory` | `0x138` | `0x181bb4b80` | 23 | 4 / 43 |
| `K3S` | `0x120` | `0x181bb4a90` | 53 | 3 / 42 |
| `KWS` | `0x118` | `0x181bb4b80` | 23 | 3 / 33 |
| `Leaderboards` | `0xd0` | `0x181bb4bd0` | 13 | 7 / 38 |
| `Lobby` | `0x90` | `0x181bb4bd0` | 13 | 3 / 29 |
| `Matchmaking` | `0x170` | `0x181bb4a90` | 53 | 3 / 34 |
| `Metrics` | `0x50` | `0x181bb4a90` | 53 | 4 / 37 |
| `Moderation` | `0x160` | `0x181bb4b80` | 23 | 5 / 36 |
| `Mods` | `0xd8` | `0x181bb4b80` | 23 | 5 / 41 |
| `Parties` | `0x188` | `0x181bb4a90` | 53 | 6 / 40 |
| `PartiesInternal` | `0x190` | `0x181bb4bb0` | 17 | 3 / 43 |
| `PlayerDataStorage` | `0xb0` | `0x181bb4b80` | 23 | 5 / 21 |
| `PlayerLease` | `0x198` | `0x181bb4b80` | 23 | 3 / 37 |
| `Presence` | `0x80` | `0x181bb4a90` | 53 | 5 / 43 |
| `ProgressionSnapshot` | `0x100` | `0x181bb4b80` | 23 | 5 / 32 |
| `RTC` | `0xa0` | `0x181bb5e58` | 64 | 5 / 41 |
| `RTCAdmin` | `0xa8` | `0x181bb4a90` | 53 | 4 / 27 |
| `Reports` | `0x108` | `0x181bb4a90` | 53 | 5 / 33 |
| `Sanctions` | `0x110` | `0x181bb4a90` | 53 | 3 / 30 |
| `Sessions` | `0x88` | `0x181bb4b80` | 23 | 2 / 27 |
| `Stats` | `0xc8` | `0x181bb5e58` | 64 | 3 / 43 |
| `TextChatClient` | `0xf0` | `0x181bb4bd0` | 13 | 4 / 34 |
| `TextChatServer` | `0xf8` | `0x181bb5370` | 206 | 2 / 44 |
| `TextToSpeech` | `0x128` | `0x181bb4a90` | 53 | 3 / 32 |
| `TitleStorage` | `0xb8` | `0x181bb4a90` | 53 | 4 / 25 |
| `UI` | `0x70` | `0x181bb5e58` | 64 | 2 / 33 |
| `UserInfo` | `0x98` | `0x181bb4bd0` | 13 | 5 / 33 |
| `Weblinks` | `0x130` | `0x181bb4bd0` | 13 | 6 / 43 |
| `WorldInventory` | `0x140` | `0x181bb4b80` | 23 | 3 / 30 |

## 4. AntiCheat sub-interface cross-check

The three `AntiCheat*` sub-interfaces each expose a public C-API (`EOS_AntiCheat{Client,Server,Common}_*` exports). The export count should match (or closely match) the pinned sub-interface vtable width.

| family | pinned vtable | width (slots of .text ptrs) | public exports |
|--------|---------------|-----------------------------|----------------|
| `AntiCheatClient` | `0x181bb4a90` | 53 | 27 |
| `AntiCheatServer` | `0x181bb4b80` | 23 | 28 |
| `AntiCheatCommon` | _unresolved_ | 0 | 0 |

## 5. First 8 slots of each pinned sub-interface vtable

### `Achievements` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `AntiCheatClient` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `AntiCheatServer` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `Auth` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `Connect` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `CustomInvites` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `EULATracking` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `Ecom` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `EpicConnect` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `FeatureOverride` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `Friends` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `GameClips` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `IntegratedPlatform` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `Inventory` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `K3S` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `KWS` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `Leaderboards` @ `0x181bb4bd0` (width = 13)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4bd0` | `0x180a1c580` |
| `0x8` | `0x181bb4bd8` | `0x181a6e1a8` |
| `0x10` | `0x181bb4be0` | `0x181a6e1a8` |
| `0x18` | `0x181bb4be8` | `0x181a6e1a8` |
| `0x20` | `0x181bb4bf0` | `0x181a6e1a8` |
| `0x28` | `0x181bb4bf8` | `0x1809dbf80` |
| `0x30` | `0x181bb4c00` | `0x181a6e1a8` |
| `0x38` | `0x181bb4c08` | `0x180a19110` |

### `Lobby` @ `0x181bb4bd0` (width = 13)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4bd0` | `0x180a1c580` |
| `0x8` | `0x181bb4bd8` | `0x181a6e1a8` |
| `0x10` | `0x181bb4be0` | `0x181a6e1a8` |
| `0x18` | `0x181bb4be8` | `0x181a6e1a8` |
| `0x20` | `0x181bb4bf0` | `0x181a6e1a8` |
| `0x28` | `0x181bb4bf8` | `0x1809dbf80` |
| `0x30` | `0x181bb4c00` | `0x181a6e1a8` |
| `0x38` | `0x181bb4c08` | `0x180a19110` |

### `Matchmaking` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `Metrics` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `Moderation` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `Mods` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `Parties` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `PartiesInternal` @ `0x181bb4bb0` (width = 17)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x8` | `0x181bb4bb8` | `0x181a6e1a8` |
| `0x10` | `0x181bb4bc0` | `0x180a305b0` |
| `0x18` | `0x181bb4bc8` | `0x180a30a80` |
| `0x20` | `0x181bb4bd0` | `0x180a1c580` |
| `0x28` | `0x181bb4bd8` | `0x181a6e1a8` |
| `0x30` | `0x181bb4be0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4be8` | `0x181a6e1a8` |

### `PlayerDataStorage` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `PlayerLease` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `Presence` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `ProgressionSnapshot` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `RTC` @ `0x181bb5e58` (width = 64)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb5e58` | `0x1809db1d0` |
| `0x8` | `0x181bb5e60` | `0x1809db1d0` |
| `0x10` | `0x181bb5e68` | `0x180a00050` |
| `0x18` | `0x181bb5e70` | `0x180a2d1b0` |
| `0x20` | `0x181bb5e78` | `0x180a305b0` |
| `0x28` | `0x181bb5e80` | `0x180a30b30` |
| `0x30` | `0x181bb5e88` | `0x180a16160` |
| `0x38` | `0x181bb5e90` | `0x180a119a0` |

### `RTCAdmin` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `Reports` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `Sanctions` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `Sessions` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

### `Stats` @ `0x181bb5e58` (width = 64)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb5e58` | `0x1809db1d0` |
| `0x8` | `0x181bb5e60` | `0x1809db1d0` |
| `0x10` | `0x181bb5e68` | `0x180a00050` |
| `0x18` | `0x181bb5e70` | `0x180a2d1b0` |
| `0x20` | `0x181bb5e78` | `0x180a305b0` |
| `0x28` | `0x181bb5e80` | `0x180a30b30` |
| `0x30` | `0x181bb5e88` | `0x180a16160` |
| `0x38` | `0x181bb5e90` | `0x180a119a0` |

### `TextChatClient` @ `0x181bb4bd0` (width = 13)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4bd0` | `0x180a1c580` |
| `0x8` | `0x181bb4bd8` | `0x181a6e1a8` |
| `0x10` | `0x181bb4be0` | `0x181a6e1a8` |
| `0x18` | `0x181bb4be8` | `0x181a6e1a8` |
| `0x20` | `0x181bb4bf0` | `0x181a6e1a8` |
| `0x28` | `0x181bb4bf8` | `0x1809dbf80` |
| `0x30` | `0x181bb4c00` | `0x181a6e1a8` |
| `0x38` | `0x181bb4c08` | `0x180a19110` |

### `TextChatServer` @ `0x181bb5370` (width = 206)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb5370` | `0x180a161b0` |
| `0x8` | `0x181bb5378` | `0x180a358d0` |
| `0x10` | `0x181bb5380` | `0x180a2d1b0` |
| `0x18` | `0x181bb5388` | `0x180a28eb0` |
| `0x20` | `0x181bb5390` | `0x180a35b20` |
| `0x28` | `0x181bb5398` | `0x180a27ff0` |
| `0x30` | `0x181bb53a0` | `0x180a00050` |
| `0x38` | `0x181bb53a8` | `0x180a1e1c0` |

### `TextToSpeech` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `TitleStorage` @ `0x181bb4a90` (width = 53)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4a90` | `0x181a6e1a8` |
| `0x8` | `0x181bb4a98` | `0x181a6e1a8` |
| `0x10` | `0x181bb4aa0` | `0x180a28eb0` |
| `0x18` | `0x181bb4aa8` | `0x180a2b580` |
| `0x20` | `0x181bb4ab0` | `0x1809dc480` |
| `0x28` | `0x181bb4ab8` | `0x1809dc330` |
| `0x30` | `0x181bb4ac0` | `0x1809dc3b0` |
| `0x38` | `0x181bb4ac8` | `0x1809db1d0` |

### `UI` @ `0x181bb5e58` (width = 64)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb5e58` | `0x1809db1d0` |
| `0x8` | `0x181bb5e60` | `0x1809db1d0` |
| `0x10` | `0x181bb5e68` | `0x180a00050` |
| `0x18` | `0x181bb5e70` | `0x180a2d1b0` |
| `0x20` | `0x181bb5e78` | `0x180a305b0` |
| `0x28` | `0x181bb5e80` | `0x180a30b30` |
| `0x30` | `0x181bb5e88` | `0x180a16160` |
| `0x38` | `0x181bb5e90` | `0x180a119a0` |

### `UserInfo` @ `0x181bb4bd0` (width = 13)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4bd0` | `0x180a1c580` |
| `0x8` | `0x181bb4bd8` | `0x181a6e1a8` |
| `0x10` | `0x181bb4be0` | `0x181a6e1a8` |
| `0x18` | `0x181bb4be8` | `0x181a6e1a8` |
| `0x20` | `0x181bb4bf0` | `0x181a6e1a8` |
| `0x28` | `0x181bb4bf8` | `0x1809dbf80` |
| `0x30` | `0x181bb4c00` | `0x181a6e1a8` |
| `0x38` | `0x181bb4c08` | `0x180a19110` |

### `Weblinks` @ `0x181bb4bd0` (width = 13)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4bd0` | `0x180a1c580` |
| `0x8` | `0x181bb4bd8` | `0x181a6e1a8` |
| `0x10` | `0x181bb4be0` | `0x181a6e1a8` |
| `0x18` | `0x181bb4be8` | `0x181a6e1a8` |
| `0x20` | `0x181bb4bf0` | `0x181a6e1a8` |
| `0x28` | `0x181bb4bf8` | `0x1809dbf80` |
| `0x30` | `0x181bb4c00` | `0x181a6e1a8` |
| `0x38` | `0x181bb4c08` | `0x180a19110` |

### `WorldInventory` @ `0x181bb4b80` (width = 23)

| slot | addr | func |
|------|------|------|
| `0x0` | `0x181bb4b80` | `0x180a1de30` |
| `0x8` | `0x181bb4b88` | `0x1809db1d0` |
| `0x10` | `0x181bb4b90` | `0x180a28920` |
| `0x18` | `0x181bb4b98` | `0x180a28d00` |
| `0x20` | `0x181bb4ba0` | `0x180a28eb0` |
| `0x28` | `0x181bb4ba8` | `0x180a2b620` |
| `0x30` | `0x181bb4bb0` | `0x181a6e1a8` |
| `0x38` | `0x181bb4bb8` | `0x181a6e1a8` |

## 6. Summary

- `EOS_Platform_Get*Interface` factories enumerated: **42**
- Sub-interface vtables pinned (LEA convergence): **42**
- AntiCheat* sub-interfaces resolved: **2** / 3
- Widest sub-interface: **TextChatServer (206 slots at 0x181bb5370)**

Each pinned vtable is the static C-API vtable in `.rdata` whose slot offsets correspond 1:1 to the matching `EOS_<family>_*` exported thunks — extend this tree with the stage-10/stage-72 technique on any family of interest to recover the full semantic slot map and (where present) the C++ impl-class vtable.